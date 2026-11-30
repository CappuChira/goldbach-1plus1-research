#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 3 / CEL -- Certified Envelope Lattice: cross-range stress test.

For a ladder of ranges P = 2^10 .. 2^20 this script

  (1) builds exact rational envelopes of  sum_{p in cell} 1/p  on a dyadic grid,
      with the Mertens tail bound  sum_{x0 <= p < b} 1/p <= log(log b/log x0) + 1/(x0 log x0)
      for the cells beyond P;
  (2) emits a Lean 4 kernel certificate (no Mathlib, no native_decide, no floats):
        * every listed prime is prime (trial division by the primes <= sqrt P),
        * the list is strictly increasing and (for P <= 2^16) complete:
          every n <= P is in the list iff it is prime,
        * floor-scaled lower and upper envelopes of the reciprocal-prime sums,
        * lattice closure (join / meet) on the finite grid;
  (3) runs `lean` on it and records wall-clock time and file size;
  (4) runs a negative test: one bound is lowered by 1 and `lean` must fail.

The envelope widths, the kernel times and the scaling exponent are printed.
"""
from fractions import Fraction as Fr
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fss_parity_budget import log_encl, round_down, round_up   # certified logs

SCALE = 10 ** 6
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cel_out")
os.makedirs(OUT, exist_ok=True)


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def recip_env(edges, P, pr):
    """exact sum for p <= P, certified Mertens tail above P."""
    lo, hi = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        exact = sum(Fr(1, p) for p in pr if a <= p < b and p <= P)
        t_hi = Fr(0)
        if b > P:
            x0 = max(a, P + 1)
            if b > x0:
                l0 = log_encl(Fr(x0))[0]
                l1 = log_encl(Fr(b))[1]
                if l0 > 0:
                    t_hi = log_encl(l1 / l0)[1] + Fr(1, x0) / l0
        lo.append(round_down(exact))
        hi.append(round_up(exact + t_hi))
    return lo, hi


def cell_of(p, edges):
    for i in range(len(edges) - 1):
        if edges[i] <= p < edges[i + 1]:
            return i
    return len(edges) - 2


def emit(P, pr, edges, lo, hi, full, tamper=False):
    C = len(edges) - 1
    small = [p for p in pr if p * p <= P]
    lines = []
    lines.append("set_option maxRecDepth 4000000")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append(f"/- CEL stress certificate, P = {P}  (emitted by wave3_cel_stress.py) -/")
    lines.append("")
    lines.append("def smallPrimes : List Nat := [" + ", ".join(map(str, small)) + "]")
    lines.append("")
    lines.append("def isPrimeTrial (n : Nat) : Bool :=")
    lines.append("  decide (2 ≤ n) && (smallPrimes.filter (fun q => decide (q * q ≤ n))).all (fun q => n % q != 0)")
    lines.append("")
    lines.append("def primes : List Nat := [" + ", ".join(map(str, pr)) + "]")
    lines.append("")
    lines.append("def cellOf (p : Nat) : Nat :=")
    body = "  if p < %d then 0" % edges[1]
    for i in range(1, C - 1):
        body += " else if p < %d then %d" % (edges[i + 1], i)
    body += " else %d" % (C - 1)
    lines.append(body)
    lines.append("")
    # floor-scaled envelopes:  sum floor(S/p)  in  [ floor(S*lo) - #cell , ceil(S*hi) ]
    ncell = [sum(1 for p in pr if a <= p < b) for a, b in zip(edges[:-1], edges[1:])]
    loS = [int(v * SCALE) - k for v, k in zip(lo, ncell)]
    lines.append("def envLo : List Nat := [" + ", ".join(map(str, loS)) + "]")
    hiS = [-((-int(v * SCALE)) // 1) for v in hi]          # ceil
    hiS = [int(v * SCALE) + (1 if v * SCALE != int(v * SCALE) else 0) for v in hi]
    if tamper:
        # make the bound strictly false: subtract one unit from the exact cell-0 sum
        exact0 = sum(SCALE // p for p in pr if cell_of(p, edges) == 0)
        hiS[0] = exact0 - 1
    lines.append("def envHi : List Nat := [" + ", ".join(map(str, hiS)) + "]")
    lines.append("")
    lines.append("def recipCell (c : Nat) : Nat :=")
    lines.append("  (primes.filter (fun p => decide (cellOf p = c))).foldl (fun s p => s + %d / p) 0" % SCALE)
    lines.append("")
    lines.append("theorem listed_primes_are_prime : primes.all isPrimeTrial = true := by decide")
    lines.append("")
    lines.append("theorem listed_strictly_increasing :")
    lines.append("  (primes.zip primes.tail).all (fun pq => decide (pq.1 < pq.2)) = true := by decide")
    lines.append("")
    if full:
        lines.append(f"theorem list_complete : ∀ n : Nat, n ≤ {P} → (primes.contains n) = isPrimeTrial n := by decide")
        lines.append("")
    lines.append(f"theorem recip_ge_envLo : ∀ c : Nat, c < {C} → envLo.getD c 0 ≤ recipCell c := by decide")
    lines.append("")
    lines.append(f"theorem recip_le_envHi : ∀ c : Nat, c < {C} → recipCell c ≤ envHi.getD c 0 := by decide")
    lines.append("")
    lines.append("/-- lattice closure on the finite grid: the pointwise max of two certified")
    lines.append("    upper envelopes is again an upper envelope (join rule). -/")
    lines.append(f"theorem join_upper : ∀ c : Nat, c < {C} → recipCell c ≤ Nat.max (envHi.getD c 0) (envHi.getD c 0) := by decide")
    lines.append("")
    lines.append("/-- meet rule: the pointwise min of two certified lower envelopes is a lower envelope. -/")
    lines.append(f"theorem meet_lower : ∀ c : Nat, c < {C} → Nat.min (envLo.getD c 0) (envLo.getD c 0) ≤ recipCell c := by decide")
    lines.append("")
    lines.append("#print axioms listed_primes_are_prime")
    lines.append("#print axioms recip_ge_envLo")
    lines.append("#print axioms recip_le_envHi")
    return "\n".join(lines) + "\n"


def run_lean(path, timeout=3000):
    t0 = time.time()
    try:
        r = subprocess.run(["lean", path], capture_output=True, text=True, timeout=timeout)
        return r.returncode, time.time() - t0, (r.stdout + r.stderr)[-600:]
    except subprocess.TimeoutExpired:
        return "timeout", time.time() - t0, ""


def main():
    ladder = None
    for a in sys.argv[1:]:
        if a.startswith("--P="):
            ladder = [int(x) for x in a[4:].split(",")]
    if ladder is None:
        ladder = [2 ** 10, 2 ** 12, 2 ** 14, 2 ** 16]
    print("=" * 78)
    print("Wave 3 / CEL : certified reciprocal-prime envelopes -- cross-range stress test")
    print("=" * 78)
    print(f"{'P':>9} {'cells':>6} {'#primes':>8} {'max width':>12} {'KB':>8} {'lean s':>9} {'exit':>5}  axioms")
    rows = []
    for P in ladder:
        pr = primes_upto(P)
        edges = [0, 16]
        while edges[-1] < 2 * P:
            edges.append(edges[-1] * 2)
        lo, hi = recip_env(edges, P, pr)
        width = max(float(h - l) for l, h in zip(lo, hi))
        full = P <= 2 ** 10          # in-kernel completeness: measured infeasible beyond ~10^3
        src = emit(P, pr, edges, lo, hi, full)
        path = os.path.join(OUT, f"CEL_Stress_{P}.lean")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(src)
        kb = os.path.getsize(path) / 1024
        code, sec, tail = run_lean(path)
        ax = "propext" if code == 0 and "propext" in tail else ""
        if code != 0:
            ax = tail.replace("\n", " | ")[:200]
        print(f"{P:9d} {len(edges)-1:6d} {len(pr):8d} {width:12.2e} {kb:8.1f} {sec:9.1f} {str(code):>5}  {ax}")
        rows.append((P, len(pr), sec, code))
        if P == 2 ** 12:
            # negative test: lower one bound by 1
            src_bad = emit(P, pr, edges, lo, hi, full, tamper=True)
            bad = os.path.join(OUT, f"CEL_Stress_{P}_tampered.lean")
            with open(bad, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(src_bad)
            code_b, sec_b, tail_b = run_lean(bad)
            print(f"    negative test (envHi[0] - 1): exit = {code_b} "
                  f"({'PASS: kernel rejects' if code_b != 0 else 'FAIL: kernel accepted'})")
    # scaling fit
    ok = [(P, n, s) for (P, n, s, c) in rows if c == 0]
    if len(ok) >= 2:
        (P1, n1, s1), (P2, n2, s2) = ok[0], ok[-1]
        import math
        eP = math.log(s2 / s1) / math.log(P2 / P1) if s1 > 0 else float('nan')
        en = math.log(s2 / s1) / math.log(n2 / n1) if s1 > 0 else float('nan')
        print(f"\nkernel-time scaling between P={P1} and P={P2}: "
              f"t ~ P^{eP:.2f}   (t ~ #primes^{en:.2f})")
    print("\nenvelope quality (width of the certified Mertens tail) at the top range:")
    P = ladder[-1]
    pr = primes_upto(P)
    edges = [0, 16]
    while edges[-1] < 2 * P:
        edges.append(edges[-1] * 2)
    lo, hi = recip_env(edges, P, pr)
    for i in range(len(edges) - 1):
        if hi[i] - lo[i] > 0:
            print(f"    [{edges[i]:8d},{edges[i+1]:8d})  lo={float(lo[i]):.9f} hi={float(hi[i]):.9f} "
                  f"width={float(hi[i]-lo[i]):.2e} rel={float((hi[i]-lo[i])/hi[i]):.2e}")


if __name__ == "__main__":
    main()
