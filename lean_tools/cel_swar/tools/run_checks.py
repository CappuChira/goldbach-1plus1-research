#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cel_swar verification harness (pure standard library).

  1. forbidden-token scan (comments and strings stripped) over every .lean source;
  2. clean `lake build` with wall-clock timing (LEAN_NUM_THREADS=4);
  3. `#print axioms` audit;
  4. negative tests: four tampered certificates / false claims, each of which MUST be
     rejected by the kernel (exit code 1);
  5. the Wave 3 naive `List.contains` completeness baseline at P = 1024 / 2048 / 4096
     (with a hard timeout) for comparison with the SWAR check.

Usage:  python -I tools/run_checks.py            (run from the cel_swar root)
"""
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ENV = dict(os.environ)
ENV["LEAN_NUM_THREADS"] = "4"

FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe", "opaque", "extern",
             "implemented_by", "ofReduceBool", "debug.skipKernelTC", "sorryAx"]


def strip_comments_strings(src):
    out = []
    i = 0
    n = len(src)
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


def scan():
    hits = []
    files = []
    for base, _, names in os.walk(ROOT):
        if ".lake" in base:
            continue
        for nm in names:
            if nm.endswith(".lean") and "Negative" not in base:
                files.append(os.path.join(base, nm))
    for f in sorted(files):
        src = open(f, encoding="utf-8").read()
        code = strip_comments_strings(src)
        for tok in FORBIDDEN:
            for m in re.finditer(r"\b" + re.escape(tok) + r"\b", code):
                line = code[:m.start()].count("\n") + 1
                hits.append((os.path.relpath(f, ROOT), line, tok))
    return hits, len(files)


LEAN = os.path.join(os.path.dirname(sys.executable), "lean.exe")
if not os.path.exists(LEAN):
    LEAN = "lean"
LIB = os.path.join(ROOT, ".lake", "build", "lib", "lean")
ENV["LEAN_PATH"] = LIB


def run(cmd, timeout=None):
    """Run a command list directly (shell=False) so that a timeout kill actually
    terminates `lean.exe` (with shell=True on Windows the grandchild survives and
    keeps the pipe open, which hangs communicate())."""
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=ENV, shell=False)
        return r.returncode, time.time() - t0, (r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        return "timeout", time.time() - t0, ""


def main():
    print("=" * 78)
    print("cel_swar verification harness")
    print("=" * 78)
    hits, nfiles = scan()
    print(f"[1] forbidden-token scan over {nfiles} library files (comments/strings stripped): "
          f"{len(hits)} hits")
    for h in hits:
        print("    HIT", h)
    print("[2] lake clean && lake build (LEAN_NUM_THREADS=4)")
    run(["lake", "clean"])
    code, sec, out = run(["lake", "build"])
    print(f"    exit={code}  wall={sec:.1f}s")
    for line in out.splitlines():
        if "Built CelSwar" in line or "Build completed" in line or "error" in line:
            print("    " + line.strip())
    sys.stdout.flush()
    print("[3] axiom audit")
    code, sec, out = run([LEAN, "AxiomsCheck.lean"])
    bad = [l for l in out.splitlines() if "depends on axioms" in l and
           not re.search(r"\[(propext|Classical\.choice|Quot\.sound)(, (propext|Classical\.choice|Quot\.sound))*\]$", l.strip())]
    nax = sum(1 for l in out.splitlines() if "depends on axioms" in l)
    print(f"    exit={code}  {nax} declarations audited, {len(bad)} non-standard")
    for l in bad:
        print("    " + l)
    print("[4] negative tests (each must exit 1)")
    for nm in sorted(os.listdir(os.path.join(ROOT, "Negative"))):
        if not nm.endswith(".lean") or nm.startswith("Naive"):
            continue
        code, sec, out = run([LEAN, os.path.join("Negative", nm)], timeout=900)
        verdict = "PASS (rejected)" if code == 1 else ("FAIL" if code == 0 else f"exit {code}")
        print(f"    {nm:28s} exit={code}  {sec:6.1f}s  {verdict}")
    print("[5] naive List.contains completeness baseline (Wave 3 form)")
    for P in (1024, 2048, 4096):
        f = os.path.join("Negative", f"NaiveCompleteness_{P}.lean")
        if not os.path.exists(f):
            continue
        tmo = 300 if P < 4096 else 900
        code, sec, out = run([LEAN, f], timeout=tmo)
        print(f"    P={P:6d}: exit={code}  wall={sec:7.1f}s  (timeout cap {tmo}s)"
              + ("  -> naive scan feasible" if code == 0 else "  -> naive scan TIMED OUT"))


if __name__ == "__main__":
    main()
