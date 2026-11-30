#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
stress_cel_swar.py -- kernel stress harness for the cel_swar certificate library.

For every range P in `--Ps` the harness

  1. emits the full certificate `Cert<P>.lean` with `cel_swar/tools/emit_cert.py`
     (primality bitmask of `[0, P)` as one `Nat` literal, the list `small` of
     primes `q` with `q*q < P`, the dyadic cell edges and the floor-scaled
     reciprocal-prime envelopes);
  2. runs a fresh `lean` process (LEAN_NUM_THREADS=4, shell=False) on the full
     certificate -- `checks` (soundness + completeness of the sieve) by `decide`,
     then `primes_exact` (the complete primality statement) via `sieve_sound`,
     then the five CEL envelope theorems;
  3. times each theorem separately in its own process (component breakdown), so
     that the scaling exponent of every kernel step can be fitted;
  4. runs one negative test at the same scale (a composite bit set in the mask),
     which the kernel must reject (exit code 1);
  5. records wall-clock time and peak memory (working set and commit charge) of
     every `lean` process.

The results are appended to a JSON file (default `cel_swar/Stress/stress_results.json`)
and printed as a table.  Pure standard library; `python -I` is recommended.

  python -I stress_cel_swar.py --Ps 4096,8192,16384,32768,65536
  python -I stress_cel_swar.py --Ps 65536 --timeout 7200 --keep
  python -I stress_cel_swar.py --Ps 65536 --skip-full --components neg_composite   # negatives only
"""
import argparse
import ctypes
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
CEL = os.path.join(ROOT, "cel_swar")
LIB = os.path.join(CEL, ".lake", "build", "lib", "lean")

ENV = dict(os.environ)
ENV["LEAN_NUM_THREADS"] = "4"
ENV["LEAN_PATH"] = LIB

LEAN = shutil.which("lean") or "lean"
LAKE = shutil.which("lake") or "lake"


# ---------------------------------------------------------------------------
# peak-memory sampler (Windows: GetProcessMemoryInfo; POSIX: resource.getrusage)
# ---------------------------------------------------------------------------

class _PMC(ctypes.Structure):
    _fields_ = [("cb", ctypes.c_uint32), ("PageFaultCount", ctypes.c_uint32),
                ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]


def _win_sampler(handle, out, stop):
    try:
        psapi = ctypes.WinDLL("psapi.dll")
        gpmi = psapi.GetProcessMemoryInfo
        gpmi.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PMC), ctypes.c_uint32]
        gpmi.restype = ctypes.c_int
    except Exception:                                        # pragma: no cover
        return
    while not stop.is_set():
        pmc = _PMC()
        pmc.cb = ctypes.sizeof(_PMC)
        try:
            if gpmi(handle, ctypes.byref(pmc), pmc.cb):
                out["peak_ws"] = max(out.get("peak_ws", 0), pmc.PeakWorkingSetSize)
                out["peak_commit"] = max(out.get("peak_commit", 0), pmc.PeakPagefileUsage)
        except Exception:                                    # pragma: no cover
            return
        stop.wait(0.1)


def run_lean(path, timeout):
    """Run `lean <path>` with shell=False (so that a kill really terminates lean.exe),
    sampling the peak working set / commit charge of the child process."""
    t0 = time.perf_counter()
    proc = subprocess.Popen([LEAN, path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            env=ENV, shell=False, text=True, encoding="utf-8", errors="replace")
    out, stop = {}, threading.Event()
    th = None
    if os.name == "nt":
        th = threading.Thread(target=_win_sampler, args=(proc._handle, out, stop), daemon=True)
        th.start()
    try:
        text, _ = proc.communicate(timeout=timeout)
        code = proc.returncode
        timed_out = False
    except subprocess.TimeoutExpired:
        proc.kill()
        text, _ = proc.communicate()
        code = None
        timed_out = True
    stop.set()
    if th is not None:
        th.join(timeout=2.0)
    wall = time.perf_counter() - t0
    rec = {"exit": code, "timeout": timed_out, "wall_s": round(wall, 3),
           "peak_ws_mb": round(out.get("peak_ws", 0) / 2 ** 20, 1),
           "peak_commit_mb": round(out.get("peak_commit", 0) / 2 ** 20, 1),
           "output": text}
    if code != 0 and not timed_out:
        rec["error_head"] = "\n".join(text.strip().splitlines()[:6])
    return rec


# ---------------------------------------------------------------------------
# certificate pieces
# ---------------------------------------------------------------------------

def load_emitter():
    spec = importlib.util.spec_from_file_location(
        "emit_cert", os.path.join(CEL, "tools", "emit_cert.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def split_defs(src):
    """Header + definitions of an emitted certificate (everything before the first theorem)."""
    lines = src.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("/-- All finite sieve checks"):
            return "\n".join(lines[:i])
    raise RuntimeError("unexpected certificate layout")


THEOREMS = {
    "checks": "theorem checks : checkAll mask small P = true := by decide",
    "recip_lo": "theorem recip_ge_envLo : ∀ c : Nat, c < C → envLo.getD c 0 ≤ "
                "recipCell mask P edges c S := by decide",
    "recip_hi": "theorem recip_le_envHi : ∀ c : Nat, c < C → recipCell mask P edges c S "
                "≤ envHi.getD c 0 := by decide",
    "join": "theorem join_upper : ∀ c : Nat, c < C → recipCell mask P edges c S ≤ "
            "Nat.max (envHi.getD c 0) (envHi.getD c 0) := by decide",
    "meet": "theorem meet_lower : ∀ c : Nat, c < C → Nat.min (envLo.getD c 0) (envLo.getD c 0) "
            "≤ recipCell mask P edges c S := by decide",
    "count0": "theorem count_cell_0 : primeCountCell mask P edges 0 = 6 := by decide",
}


def probe_source(defs, ns, body):
    head = re.sub(r"namespace CelSwar\.Cert\d+", "namespace " + ns, defs)
    return head + "\n" + body + "\n\nend " + ns + "\n"


def tampered_defs(P, emit, defs):
    """Honest definitions with ONE extra bit set at `P - 2` (an even number, hence composite
    for every P >= 6).  (`emit_cert.py --tamper composite` sets bit `P - 1`, which is odd and
    happens to be prime for P = 8192: 8191 = 2^13 - 1 is a Mersenne prime, so that tamper is
    not a tamper there.)"""
    pr = emit.primes_upto(P)
    mask = 0
    for p in pr:
        mask |= 1 << p
    mask |= 1 << (P - 2)
    return re.sub(r"def mask : Nat := 0x[0-9a-f]+",
                  "def mask : Nat := 0x%0*x" % (P // 4, mask), defs, count=1)


def fit_exponent(points):
    """least-squares slope of log(wall) against log(P)"""
    pts = [(math.log(p), math.log(w)) for p, w in points if w and w > 0]
    if len(pts) < 2:
        return None
    n = len(pts)
    mx = sum(x for x, _ in pts) / n
    my = sum(y for _, y in pts) / n
    den = sum((x - mx) ** 2 for x, _ in pts)
    return round(sum((x - mx) * (y - my) for x, y in pts) / den, 3) if den else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--Ps", default="4096,8192,16384,32768,65536")
    ap.add_argument("--timeout", type=float, default=3600.0, help="per lean process, seconds")
    ap.add_argument("--components", default="checks,recip_lo,recip_hi,join,meet,count0",
                    help="comma list of per-theorem probes ('' to skip); `neg_composite` is a "
                         "pseudo-component running the tampered mask instead")
    ap.add_argument("--no-negative", action="store_true")
    ap.add_argument("--skip-full", action="store_true", help="do not (re)run the full certificate")
    ap.add_argument("--axioms", action="store_true",
                    help="also run a copy of the full certificate with `#print axioms` appended "
                         "(records the axiom footprint at that scale)")
    ap.add_argument("--out-dir", default=os.path.join(CEL, "Stress"),
                    help="where the full certificates are written")
    ap.add_argument("--json", default=None, help="results JSON (default <out-dir>/stress_results.json)")
    ap.add_argument("--log", default=None, help="text log (default <out-dir>/stress_log.txt)")
    ap.add_argument("--work-dir", default=None, help="scratch dir for the probes (default: temp)")
    ap.add_argument("--keep", action="store_true", help="keep the scratch directory")
    ap.add_argument("--skip-existing", action="store_true",
                    help="skip a P whose full run is already recorded in the JSON")
    a = ap.parse_args()

    Ps = [int(x) for x in a.Ps.split(",") if x.strip()]
    comps = [c for c in a.components.split(",") if c.strip()]
    os.makedirs(a.out_dir, exist_ok=True)
    jpath = a.json or os.path.join(a.out_dir, "stress_results.json")
    lpath = a.log or os.path.join(a.out_dir, "stress_log.txt")
    work = a.work_dir or tempfile.mkdtemp(prefix="cel_swar_stress_")
    os.makedirs(work, exist_ok=True)

    emit = load_emitter()
    ver = subprocess.run([LEAN, "--version"], capture_output=True, text=True, env=ENV).stdout.strip()

    data = {"lean": ver, "threads": 4, "runs": []}
    if os.path.exists(jpath):
        try:
            old = json.load(open(jpath, encoding="utf-8"))
            if old.get("lean") == ver:
                data = old
        except Exception:
            pass

    def log(msg):
        print(msg, flush=True)
        with open(lpath, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(msg + "\n")

    log("=" * 100)
    log("cel_swar stress harness  |  %s  |  LEAN_NUM_THREADS=4  |  %s"
        % (ver, time.strftime("%Y-%m-%d %H:%M:%S")))
    log("P        component    exit   wall[s]   peakWS[MB]  peakCommit[MB]")

    def record(P, name, rec, extra=None):
        row = {"P": P, "component": name}
        row.update(rec)
        if extra:
            row.update(extra)
        data["runs"] = [r for r in data["runs"] if not (r["P"] == P and r["component"] == name)]
        data["runs"].append(row)
        data["runs"].sort(key=lambda r: (r["P"], r["component"]))
        with open(jpath, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, indent=1)
        log("%-8d %-12s %-6s %9.1f %12.1f %14.1f%s"
            % (P, name, "timeout" if rec["timeout"] else rec["exit"], rec["wall_s"],
               rec["peak_ws_mb"], rec["peak_commit_mb"],
               "   " + (rec.get("error_head", "").splitlines() or [""])[0] if rec["exit"] not in (0, None) else ""))

    for P in Ps:
        if (a.skip_existing and not a.skip_full
                and any(r["P"] == P and r["component"] == "full" and r["exit"] == 0
                        for r in data["runs"])):
            log("%-8d full         (already recorded, skipped)" % P)
            continue
        t0 = time.perf_counter()
        src = emit.emit(P)
        t_emit = time.perf_counter() - t0
        full = os.path.join(a.out_dir, "Cert%d.lean" % P)
        with open(full, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(src)
        defs = split_defs(src)
        # Python-side facts (independent of Lean)
        pr = emit.primes_upto(P)
        npr = len(pr)
        if not a.skip_full:
            record(P, "full", run_lean(full, a.timeout),
                   {"emit_s": round(t_emit, 3), "pi_P": npr,
                    "small_len": sum(1 for q in pr if q * q < P),
                    "file_bytes": len(src.encode("utf-8"))})
        if a.axioms:
            names = ["checks", "primes_exact", "recip_ge_envLo", "recip_le_envHi", "join_upper",
                     "meet_lower", "count_cell_0"]
            tail = "\n".join("#print axioms CelSwar.Cert%d.%s" % (P, n) for n in names)
            p = os.path.join(work, "P%d_full_axioms.lean" % P)
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(src + "\n" + tail + "\n")
            rec = run_lean(p, a.timeout)
            text = " ".join(rec.pop("output", "").split("\n"))
            lines = [m.group(0) for m in re.finditer(
                r"'(?:[^']+)' (?:depends on axioms: \[[^\]]*\]|does not depend on any axioms)", text)]
            bad = [l for l in lines
                   if not re.search(r"\[(propext|Classical\.choice|Quot\.sound)"
                                    r"(, (propext|Classical\.choice|Quot\.sound))*\]$", l)
                   and "does not depend on any axioms" not in l]
            record(P, "axioms", rec,
                   {"declarations": len(lines), "non_standard": bad,
                    "output": [" ".join(l.split()) for l in lines]})
        for c in comps:
            if c == "neg_composite":
                continue
            p = os.path.join(work, "P%d_%s.lean" % (P, c))
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(probe_source(defs, "CelSwar.Probe%d" % P, THEOREMS[c]))
            record(P, c, run_lean(p, a.timeout))
        if not a.no_negative or "neg_composite" in comps:
            p = os.path.join(work, "P%d_badcomposite.lean" % P)
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(probe_source(tampered_defs(P, emit, defs), "CelSwar.ProbeBad%d" % P,
                                      THEOREMS["checks"]))
            rec = run_lean(p, a.timeout)
            rec["expected_exit"] = 1
            record(P, "neg_composite", rec)

    # scaling summary
    log("-" * 100)
    summary = {}
    for comp in ["full"] + comps:
        pts = [(r["P"], r["wall_s"]) for r in data["runs"]
               if r["component"] == comp and r.get("exit") == 0]
        if pts:
            e = fit_exponent(pts)
            summary[comp] = {"points": pts, "exponent": e}
            log("scaling %-10s exponent ~ %s   (wall ~ P^%s)   points %s"
                % (comp, e, e, ", ".join("P=%d:%.1fs" % p for p in pts)))
    data["scaling"] = summary
    full_fail = [r for r in data["runs"] if r["component"] == "full" and r.get("exit") != 0]
    neg_bad = [r for r in data["runs"] if r["component"] == "neg_composite" and r.get("exit") != 1]
    data["verdict"] = {"full_runs": sum(1 for r in data["runs"] if r["component"] == "full"),
                       "full_failures": len(full_fail), "negative_probes": sum(
                           1 for r in data["runs"] if r["component"] == "neg_composite"),
                       "negative_not_rejected": len(neg_bad)}
    log("verdict: %d full runs (%d failures), %d negative probes (%d not rejected)"
        % (data["verdict"]["full_runs"], len(full_fail), data["verdict"]["negative_probes"],
           len(neg_bad)))
    with open(jpath, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=1)
    log("results: %s" % jpath)
    if not a.keep:
        shutil.rmtree(work, ignore_errors=True)
    return 1 if (full_fail or neg_bad) else 0


if __name__ == "__main__":
    sys.exit(main())
