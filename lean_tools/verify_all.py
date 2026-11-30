#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_all.py -- one-click regression for the five in-house zero-Mathlib Lean 4 tool
libraries, the parity auditor and the two Wave 8C / 9C research tools.

    research_hub/lean_tools/
        parity_nogo/        Wave 4B  1+1-blindness / Omega>=2 No-Go, exact rational LP certificates
        fejer3_bridge/      Wave 5B  Fejer-3 universal-disc SOS certificate + binary bridge amplifier
        cel_swar/           Wave 6A  SWAR bitmask primality certificates (completeness in the kernel)
        clpf_floor/         Wave 6C  finite Bohr / Walsh floor of the CLPF principle
        signed_sieve_cert/  Wave 9C  two-slot signed-marker divisor sieve (quasi-polynomial
                                    decomposition, Omega=2 price matrix, M1' flip)
    research_hub/tools/parity_auditor.py              Wave 4B  FSS + CEL parity / No-Go auditor
    research_hub/tools/signed_divisor_sieve_lab.py    Wave 8C  two-slot signed-marker sieve lab
    research_hub/tools/kloosterman_fraction_budget.py Wave 7A/8C/9C  Kloosterman fraction budget

For every Lean project the script runs, with LEAN_NUM_THREADS=4 and shell=False
(so that a timeout really kills lean.exe on Windows):

  [scan]  forbidden-token scan (comments and strings stripped) over every library
          .lean file: sorry / admit / axiom / native_decide / unsafe / opaque /
          extern / implemented_by / ofReduceBool / debug.skipKernelTC / sorryAx
  [build] lake clean (unless --no-clean) && lake build
  [ax]    `lean AxiomsCheck.lean`: every `#print axioms` line must list only
          [propext, Classical.choice, Quot.sound] (or no axioms at all)
  [neg]   every Negative/*.lean must be REJECTED by the kernel (exit 1) with
          "`decide` proved that the proposition ... is false"
  [cert]  parity_nogo only: every emitted certs/*.lean is re-checked by the kernel

For the tools:

  [selftest] signed_divisor_sieve_lab.py --selftest       13/13 checks
  [selftest] kloosterman_fraction_budget.py --selftest    21/21 checks
  [check]    signed_sieve_cert/tools/emit_markers.py --check   (python re-check of the decide
             witnesses of the fifth library)

For the auditor:

  [list]  --list
  [all]   --all --json: exit 0, every LP case has a re-checked exact certificate,
          and verdict / c* / LP optimum / parity gap match the recorded baseline
  [emit]  every LP case is re-emitted and compared byte-for-byte with the shipped
          parity_nogo/certs/<case>.lean
  [lean]  one case goes through the auditor's own --lean-check path (lake env lean)

Exit code 0 iff every check is green.  A machine-readable report is written to
verify_report.json, a transcript to verify_log.txt, both next to this script.

  python -I verify_all.py                  # full regression (about 8 min)
  python -I verify_all.py --no-clean       # keep .lake/build (faster)
  python -I verify_all.py --only cel_swar  # one project (+ auditor / tools unless --no-auditor / --no-tools)
  python -I verify_all.py --stress         # additionally: cel_swar kernel stress at P=65536
  python -I verify_all.py --naive          # additionally: naive List.contains baselines
  python -I verify_all.py --update-baseline
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(ROOT)
AUDITOR = os.path.join(HUB, "tools", "parity_auditor.py")

ENV = dict(os.environ)
ENV["LEAN_NUM_THREADS"] = "4"
LEAN = shutil.which("lean") or "lean"
LAKE = shutil.which("lake") or "lake"
PY = sys.executable

FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe", "opaque", "extern",
             "implemented_by", "ofReduceBool", "debug.skipKernelTC", "sorryAx"]
STD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

PROJECTS = [
    {"name": "parity_nogo", "lib": "ParityNogo", "cert_dir": "certs", "neg": 3},
    {"name": "fejer3_bridge", "lib": "Fejer3", "neg": 4},
    {"name": "cel_swar", "lib": "CelSwar", "neg": 4},
    {"name": "clpf_floor", "lib": "Clpf", "neg": 3},
    {"name": "signed_sieve_cert", "lib": "SignedSieve", "neg": 5},
]

# research_hub/tools/*.py self-tests: (project label, script, expected number of checks, token)
TOOL_SELFTESTS = [
    ("signed_divisor_sieve_lab", "signed_divisor_sieve_lab.py", 13, "[OK]"),
    ("kloosterman_fraction_budget", "kloosterman_fraction_budget.py", 21, "END"),
]

# Built-in auditor cases that emit an LP certificate (the budget-mode case li_liu_1p9 does not).
AUDITOR_CERT_CASES = ["visio_vanitas_k2", "visio_vanitas_k2_u1", "visio_vanitas_k2_corrected",
                      "huang_li_ehmu", "huang_li_ehmu_switching", "perfect_type2",
                      "perfect_type2_u1", "selberg_floor"]

BASELINE_PATH = os.path.join(ROOT, "verify_baseline.json")


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

class Report:
    def __init__(self):
        self.checks = []
        self.lines = []

    def say(self, msg):
        print(msg, flush=True)
        self.lines.append(msg)

    def check(self, project, name, ok, detail=""):
        self.checks.append({"project": project, "check": name, "ok": bool(ok), "detail": detail})
        self.say("    [%s] %-10s %s" % ("PASS" if ok else "FAIL", name, detail))
        return ok

    @property
    def ok(self):
        return all(c["ok"] for c in self.checks)


def strip_comments_strings(src):
    out = []
    i, n = 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth = 1
            i += 2
            while i < n and depth > 0:
                if src.startswith("/-", i):
                    depth += 1
                    i += 2
                elif src.startswith("-/", i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
            out.append(" ")
        elif src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        elif src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                i += 2 if src[i] == "\\" else 1
            i += 1
            out.append('""')
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def scan_project(path):
    hits, files = [], []
    for base, dirs, names in os.walk(path):
        dirs[:] = [d for d in dirs if d not in (".lake", "Negative", "__pycache__")]
        for nm in names:
            if nm.endswith(".lean"):
                files.append(os.path.join(base, nm))
    for f in sorted(files):
        code = strip_comments_strings(open(f, encoding="utf-8").read())
        for tok in FORBIDDEN:
            for m in re.finditer(r"\b" + re.escape(tok) + r"\b", code):
                hits.append((os.path.relpath(f, path), code[:m.start()].count("\n") + 1, tok))
    return hits, len(files)


def run(cmd, cwd=None, timeout=None, env=None):
    """Run a command list directly (shell=False) so that a timeout kill actually terminates
    lean.exe / lake.exe (with shell=True on Windows the grandchild survives)."""
    t0 = time.perf_counter()
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout, env=env or ENV, shell=False)
        return r.returncode, time.perf_counter() - t0, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return "timeout", time.perf_counter() - t0, ""
    except FileNotFoundError as e:
        return "missing", 0.0, str(e)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Lean projects
# ---------------------------------------------------------------------------

def check_project(rep, proj, args, baseline):
    name = proj["name"]
    path = os.path.join(ROOT, name)
    rep.say("\n=== %s ===" % name)
    env = dict(ENV)
    env["LEAN_PATH"] = os.path.join(path, ".lake", "build", "lib", "lean")

    # [scan]
    hits, nfiles = scan_project(path)
    rep.check(name, "scan", not hits,
              "%d library files, %d forbidden-token hits%s"
              % (nfiles, len(hits), "" if not hits else "  " + str(hits[:5])))

    # [build]
    if not args.no_clean:
        run([LAKE, "clean"], cwd=path, timeout=600)
    code, sec, out = run([LAKE, "build"], cwd=path, timeout=args.timeout)
    m = re.search(r"Build completed successfully \((\d+) jobs\)", out)
    jobs = int(m.group(1)) if m else 0
    errs = [l for l in out.splitlines() if re.search(r"\berror\b", l)]
    rep.check(name, "build", code == 0 and jobs > 0 and not errs,
              "exit=%s  %.1fs  %d jobs%s" % (code, sec, jobs, "" if not errs else "  " + errs[0][:120]))

    # [ax]   (Lean's `#print axioms` wraps long axiom lists across lines, so the
    #         declarations are matched against the whole output, not line by line)
    code, sec, out = run([LEAN, "AxiomsCheck.lean"], cwd=path, timeout=args.timeout, env=env)
    decls, bad = [], []
    for m in re.finditer(r"^'(.+?)' depends on axioms: \[([^\]]*)\]", out, re.M):
        decls.append(m.group(1))
        ax = {a.strip() for a in m.group(2).replace("\n", " ").split(",") if a.strip()}
        if not ax <= STD_AXIOMS:
            bad.append(" ".join(m.group(0).split()))
    for m in re.finditer(r"^'(.+?)' does not depend on any axioms", out, re.M):
        decls.append(m.group(1))
    if "sorryAx" in out:
        bad.append("sorryAx appears in the axiom audit")
    digest = sha("\n".join(sorted(decls)))
    rep.check(name, "axioms", code == 0 and not bad and len(decls) > 0,
              "%d declarations, %d non-standard, sha=%s%s"
              % (len(decls), len(bad), digest, "" if not bad else "  " + bad[0][:120]))

    # [neg]
    negdir = os.path.join(path, "Negative")
    negs = sorted(f for f in os.listdir(negdir)
                  if f.endswith(".lean") and not f.startswith("Naive")) if os.path.isdir(negdir) else []
    nfail = []
    for f in negs:
        code, sec, out = run([LEAN, os.path.join("Negative", f)], cwd=path,
                             timeout=args.timeout, env=env)
        if not (code == 1 and "is false" in out):
            nfail.append("%s: exit=%s %s" % (f, code, out.strip().splitlines()[:1]))
    rep.check(name, "negative", bool(negs) and not nfail,
              "%d/%d tampered claims rejected by the kernel%s"
              % (len(negs) - len(nfail), len(negs), "" if not nfail else "  " + "; ".join(nfail)[:200]))

    # [cert]
    if proj.get("cert_dir"):
        cdir = os.path.join(path, proj["cert_dir"])
        certs = sorted(f for f in os.listdir(cdir) if f.endswith(".lean"))
        cfail = []
        for f in certs:
            code, sec, out = run([LEAN, os.path.join(proj["cert_dir"], f)], cwd=path,
                                 timeout=args.timeout, env=env)
            if code != 0:
                cfail.append("%s: exit=%s" % (f, code))
        rep.check(name, "certs", bool(certs) and not cfail,
                  "%d/%d emitted LP certificates kernel-checked%s"
                  % (len(certs) - len(cfail), len(certs), "" if not cfail else "  " + "; ".join(cfail)))

    # [naive] optional
    if args.naive and name == "cel_swar":
        for P, tmo in ((1024, 300), (2048, 300), (4096, 900)):
            f = os.path.join("Negative", "NaiveCompleteness_%d.lean" % P)
            code, sec, out = run([LEAN, f], cwd=path, timeout=tmo, env=env)
            rep.say("    [info] naive List.contains P=%d: exit=%s  %.1fs" % (P, code, sec))

    baseline.setdefault("projects", {}).setdefault(name, {})
    b = baseline["projects"][name]
    cur = {"decls": len(decls), "decls_sha256": digest, "neg": len(negs)}
    if args.update_baseline:
        b.update(cur)
    elif b:
        drift = [k for k, v in cur.items() if b.get(k) != v]
        rep.check(name, "baseline", not drift,
                  "no drift vs recorded baseline" if not drift
                  else "drift in %s (recorded %s, now %s)" % (drift, b, cur))
    return cur


# ---------------------------------------------------------------------------
# research tools (pure standard library)
# ---------------------------------------------------------------------------

def check_tools(rep, args, baseline):
    rep.say("\n=== research tools ===")
    cur = {}
    for name, script, n, token in TOOL_SELFTESTS:
        path = os.path.join(HUB, "tools", script)
        code, sec, out = run([PY, "-I", path, "--selftest"], cwd=HUB, timeout=900)
        if token == "END":
            cnt = sum(1 for l in out.splitlines() if l.rstrip().endswith(("OK", "True")))
        else:
            cnt = out.count(token)
        cur[name] = cnt
        rep.check(name, "selftest", code == 0 and cnt == n,
                  "exit=%s  %.1fs  %d/%d checks" % (code, sec, cnt, n))
    # python re-check of the decide witnesses of the fifth library
    emit = os.path.join(ROOT, "signed_sieve_cert", "tools", "emit_markers.py")
    code, sec, out = run([PY, "-I", emit, "--check"], cwd=HUB, timeout=900)
    rep.check("signed_sieve_cert", "pycheck", code == 0 and "OK" in out,
              "emit_markers.py --check: %s  %.1fs" % ("OK" if code == 0 else out[-160:], sec))
    cur["emit_markers"] = code
    if args.update_baseline:
        baseline["tools"] = cur
    else:
        old = baseline.get("tools", {})
        drift = [k for k in cur if old.get(k) != cur[k]]
        rep.check("tools", "baseline", bool(old) and not drift,
                  "tool self-test counts match the recorded baseline" if not drift
                  else "drift in %s (recorded %s, now %s)" % (drift, old, cur))


# ---------------------------------------------------------------------------
# parity auditor
# ---------------------------------------------------------------------------

def check_auditor(rep, args, baseline):
    rep.say("\n=== parity_auditor.py ===")
    work = os.path.join(args.work_dir, "auditor_emit")
    os.makedirs(work, exist_ok=True)

    code, sec, out = run([PY, "-I", AUDITOR, "--list"], cwd=HUB, timeout=300)
    cases = [l.split()[0] for l in out.splitlines() if l.strip()]
    rep.check("auditor", "list", code == 0 and len(cases) == 9, "%d built-in cases" % len(cases))

    code, sec, out = run([PY, "-I", AUDITOR, "--all", "--json"], cwd=HUB, timeout=900)
    ok = code == 0
    try:
        reports = json.loads(out)
    except Exception:
        reports, ok = [], False
    checked = [r for r in reports if "certificate_checked" in r]
    rep.check("auditor", "all", ok and len(reports) == 9 and all(r["certificate_checked"] for r in checked)
              and all(r.get("verdict") for r in reports),
              "exit=%s  %.1fs  %d reports, %d exact LP certificates re-checked"
              % (code, sec, len(reports), len(checked)))

    # per-case key/value baseline (one run per case, so the keys are the real case names)
    cur = {}
    for key in cases:
        c, s, o = run([PY, "-I", AUDITOR, "--case", key, "--json"], cwd=HUB, timeout=300)
        try:
            r = json.loads(o)[0]
        except Exception:
            cur[key] = {"error": "no report (exit %s)" % c}
            continue
        cur[key] = {"verdict": r.get("verdict"), "c_star": r.get("c_star"),
                    "lp_objective": r.get("lp_objective"), "gap_multiple": r.get("gap_multiple"),
                    "sigma2_star": r.get("sigma2_star")}
    if args.update_baseline:
        baseline["auditor"] = cur
    else:
        old = baseline.get("auditor", {})
        drift = [k for k in cur if old.get(k) != cur[k]]
        rep.check("auditor", "baseline", bool(old) and not drift,
                  "verdicts / c* / LP optima / parity gaps match the recorded baseline"
                  if not drift else "drift in %s" % drift[:4])

    # [emit] byte-identity with the shipped certificates
    ident, diff = 0, []
    for case in AUDITOR_CERT_CASES:
        tmp = os.path.join(work, case + ".lean")
        code, sec, out = run([PY, "-I", AUDITOR, "--case", case, "--emit-lean", tmp, "--json"],
                             cwd=HUB, timeout=300)
        shipped = os.path.join(ROOT, "parity_nogo", "certs", case + ".lean")
        if code == 0 and os.path.exists(tmp) and os.path.exists(shipped):
            a = open(tmp, "rb").read()
            b = open(shipped, "rb").read()
            if a == b:
                ident += 1
            else:
                diff.append(case)
        else:
            diff.append("%s (exit %s)" % (case, code))
    rep.check("auditor", "emit", ident == len(AUDITOR_CERT_CASES),
              "%d/%d re-emitted certificates byte-identical to parity_nogo/certs%s"
              % (ident, len(AUDITOR_CERT_CASES), "" if not diff else "  differing: " + ", ".join(diff)))

    # [lean] the auditor's own kernel-check path
    tmp = os.path.join(work, "lean_check_case.lean")
    code, sec, out = run([PY, "-I", AUDITOR, "--case", "visio_vanitas_k2", "--emit-lean", tmp,
                          "--lean-check", "--lean-project", os.path.join(ROOT, "parity_nogo"), "--json"],
                         cwd=HUB, timeout=args.timeout)
    rep.check("auditor", "lean", code == 0 and "lean exit code: 0" in out,
              "auditor --lean-check: %s" % ("kernel accepted the certificate"
                                            if "lean exit code: 0" in out else out[-200:]))


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None, help="comma list of projects (default: all five)")
    ap.add_argument("--no-auditor", action="store_true")
    ap.add_argument("--no-tools", action="store_true")
    ap.add_argument("--no-clean", action="store_true", help="skip `lake clean` before building")
    ap.add_argument("--timeout", type=float, default=1800.0, help="per lean/lake process, seconds")
    ap.add_argument("--stress", action="store_true", help="also run the cel_swar P=65536 kernel stress")
    ap.add_argument("--naive", action="store_true", help="also run the naive List.contains baselines")
    ap.add_argument("--update-baseline", action="store_true")
    ap.add_argument("--work-dir", default=os.path.join(ROOT, "_verify_tmp"))
    ap.add_argument("--json", default=os.path.join(ROOT, "verify_report.json"))
    ap.add_argument("--log", default=os.path.join(ROOT, "verify_log.txt"))
    a = ap.parse_args()

    only = set(x for x in a.only.split(",")) if a.only else None
    baseline = {}
    if os.path.exists(BASELINE_PATH):
        baseline = json.load(open(BASELINE_PATH, encoding="utf-8"))

    rep = Report()
    rep.say("=" * 96)
    rep.say("verify_all.py  |  %s  |  LEAN_NUM_THREADS=4  |  %s"
            % (run([LEAN, "--version"], timeout=60)[2].strip().splitlines()[0] if shutil.which("lean")
               else "lean not found", time.strftime("%Y-%m-%d %H:%M:%S")))
    rep.say("=" * 96)
    t0 = time.perf_counter()

    for proj in PROJECTS:
        if only and proj["name"] not in only:
            continue
        check_project(rep, proj, a, baseline)

    if not a.no_tools:
        check_tools(rep, a, baseline)

    if not a.no_auditor:
        check_auditor(rep, a, baseline)

    if a.stress:
        rep.say("\n=== cel_swar stress (P=65536) ===")
        code, sec, out = run([PY, "-I", os.path.join(ROOT, "stress_cel_swar.py"), "--Ps", "65536",
                              "--skip-existing", "--timeout", "3600"], cwd=ROOT, timeout=7200)
        rep.say(out)
        rec = [r for r in json.load(open(os.path.join(ROOT, "cel_swar", "Stress",
                                                     "stress_results.json"), encoding="utf-8"))["runs"]
               if r["P"] == 65536]
        ok = code == 0 and any(r["component"] == "full" and r["exit"] == 0 for r in rec)
        rep.check("stress", "P=65536", ok, "%d records, full run exit %s"
                  % (len(rec), next((r["exit"] for r in rec if r["component"] == "full"), None)))

    if a.update_baseline:
        with open(BASELINE_PATH, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(baseline, fh, indent=1, sort_keys=True)
        rep.say("\nbaseline written to %s" % BASELINE_PATH)

    n_ok = sum(1 for c in rep.checks if c["ok"])
    rep.say("\n" + "=" * 96)
    rep.say("SUMMARY: %d/%d checks passed in %.1fs" % (n_ok, len(rep.checks), time.perf_counter() - t0))
    for c in rep.checks:
        if not c["ok"]:
            rep.say("  FAILED  %-14s %-10s %s" % (c["project"], c["check"], c["detail"]))
    rep.say("=" * 96)

    with open(a.log, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(rep.lines) + "\n")
    with open(a.json, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"ok": rep.ok, "checks": rep.checks, "baseline": baseline}, fh, indent=1)
    shutil.rmtree(a.work_dir, ignore_errors=True)
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main())
