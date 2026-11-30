#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CEL -- Certified Envelope Lattice (Track B, tool TB-4).

An *envelope* for an arithmetic function f on a finite dyadic grid is a pair
of rational step functions  (lo, hi)  with  lo(x) <= f(x) <= hi(x)  on every
cell.  Envelopes form a lattice (pointwise min / max) and are closed under the
operations the sieve needs: addition, scaling by a certified constant,
integration over cells, and composition with 1/log through a certified log
table.  Every operation is rational, so a certificate can be *emitted as a
Lean `decide` term* and re-checked by the Lean kernel without Mathlib, without
`native_decide` and without floating point.

This script
  (1) builds envelopes with exact `Fraction` arithmetic,
  (2) derives a certified enclosure of  sum_{p in cell} 1/p  from a prime
      table + a certified log enclosure (Mertens),
  (3) emits  CEL_Demo.lean  with integer-scaled statements proved `by decide`.
Run `lean CEL_Demo.lean` afterwards to let the kernel check it.
"""

from fractions import Fraction as Fr
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fss_parity_budget import log_encl, round_down, round_up   # certified logs

SCALE = 10 ** 6


# --------------------------------------------------------------------------
# envelope lattice
# --------------------------------------------------------------------------

class Env:
    """lo <= f <= hi on the cells [x_i, x_{i+1}); values are Fractions."""

    def __init__(self, lo, hi, edges):
        assert len(lo) == len(hi) == len(edges) - 1
        assert all(a <= b for a, b in zip(lo, hi))
        self.lo, self.hi, self.edges = list(lo), list(hi), list(edges)

    @staticmethod
    def const(c, edges):
        return Env([c] * (len(edges) - 1), [c] * (len(edges) - 1), edges)

    def __add__(self, o):
        return Env([a + b for a, b in zip(self.lo, o.lo)],
                   [a + b for a, b in zip(self.hi, o.hi)], self.edges)

    def scale(self, c_lo, c_hi):
        """multiply by a certified constant in [c_lo, c_hi] >= 0"""
        lo = [min(a * c_lo, a * c_hi) for a in self.lo]
        hi = [max(a * c_lo, a * c_hi) for a in self.hi]
        return Env(lo, hi, self.edges)

    def meet(self, o):
        return Env([max(a, b) for a, b in zip(self.lo, o.lo)],
                   [min(a, b) for a, b in zip(self.hi, o.hi)], self.edges)

    def join(self, o):
        return Env([min(a, b) for a, b in zip(self.lo, o.lo)],
                   [max(a, b) for a, b in zip(self.hi, o.hi)], self.edges)

    def integral(self):
        """certified enclosure of sum_i f_i * width_i"""
        s_lo = sum(a * (self.edges[i + 1] - self.edges[i]) for i, a in enumerate(self.lo))
        s_hi = sum(a * (self.edges[i + 1] - self.edges[i]) for i, a in enumerate(self.hi))
        return (s_lo, s_hi)

    def width(self):
        return max(b - a for a, b in zip(self.lo, self.hi))


# --------------------------------------------------------------------------
# prime table + certified reciprocal-prime envelopes
# --------------------------------------------------------------------------

def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def recip_prime_env(edges, P):
    """enclosure of  sum_{p in [a,b)} 1/p  computed exactly for p <= P and by
    certified Mertens for the tail  (sum_{p>P} 1/p - log(log x/log P) in
    +-1/(P log P) is NOT used; instead the tail is enclosed by 0 and
    log(log x / log P) + 1/(P log P), a one-sided bound that is all the sieve
    needs for an *upper* envelope)."""
    pr = primes_upto(P)
    lo, hi = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        exact = sum(Fr(1, p) for p in pr if a <= p < b)
        # tail part: primes in [max(a,P+1), b)  (only if b > P)
        t_lo = Fr(0)
        t_hi = Fr(0)
        if b > P:
            x0 = max(a, P + 1)
            if b > x0:
                l0 = log_encl(Fr(x0))[0]
                l1 = log_encl(Fr(b))[1]
                # sum_{x0 <= p < b} 1/p <= log(log b / log x0) + 1/(x0 log x0)
                if l0 > 0:
                    t_hi = (log_encl(l1 / l0)[1]) + Fr(1, x0) / l0
        lo.append(round_down(exact + t_lo))
        hi.append(round_up(exact + t_hi))
    return Env(lo, hi, edges)


def main():
    edges = [16 * 2 ** k for k in range(0, 8)]         # 16 .. 2048
    P = 2048
    E = recip_prime_env(edges, P)
    print("CEL -- certified reciprocal-prime envelope (all primes <= 2048 exact)")
    print(f"{'cell':>12} {'lo':>14} {'hi':>14} {'width':>10}")
    for i in range(len(edges) - 1):
        print(f"[{edges[i]:5d},{edges[i+1]:5d}) {float(E.lo[i]):14.9f} "
              f"{float(E.hi[i]):14.9f} {float(E.hi[i]-E.lo[i]):10.2e}")
    tot = (sum(E.lo), sum(E.hi))
    print(f"sum over all cells in [{float(tot[0]):.9f}, {float(tot[1]):.9f}]  "
          f"(exact value {float(sum(Fr(1,p) for p in primes_upto(2048) if p >= 16)):.9f})")
    # lattice demo: join with the trivial envelope, then scale by a certified constant
    triv = Env.const(Fr(0), edges)
    J = E.join(triv)
    S = J.scale(Fr(1, 2), Fr(51, 100))
    print(f"join with 0: width {float(J.width()):.2e};  scale by [1/2, 51/100]: "
          f"hi[0] in [{float(S.lo[0]):.6f}, {float(S.hi[0]):.6f}]")

    # ----------------------------------------------------------------------
    # emit a Lean kernel certificate (no Mathlib, no native_decide)
    # ----------------------------------------------------------------------
    N = 500
    pr = primes_upto(N)
    # certified upper envelope for pi(n), n <= N, as a step function on 8 cells
    cell_edges = [0, 63, 125, 188, 250, 313, 375, 438, 501]
    U = []
    for a, b in zip(cell_edges[:-1], cell_edges[1:]):
        U.append(max(sum(1 for p in pr if p <= n) for n in range(a, b)))
    Ulo = [sum(1 for p in pr if p < a) for a in cell_edges[:-1]]
    # reciprocal-prime partial sums, integer-scaled with floor division
    Rp = []
    for a, b in zip(cell_edges[:-1], cell_edges[1:]):
        s = 0
        for p in pr:
            if a <= p < b:
                s += SCALE // p
        Rp.append(s)
    lean = []
    lean.append("set_option maxRecDepth 2000000")
    lean.append("")
    lean.append("/-")
    lean.append("  CEL_Demo.lean -- emitted by cel_envelope.py (Track B, tool TB-4).")
    lean.append("  Kernel-checked envelope certificate: no Mathlib, no native_decide,")
    lean.append("  no floating point.  Every statement is a finite integer inequality")
    lean.append("  decided by the Lean kernel.")
    lean.append("-/")
    lean.append("")
    lean.append("def isPrimeBool (n : Nat) : Bool :=")
    lean.append("  decide (2 ≤ n) && (List.range (n - 2)).all (fun d => n % (d + 2) != 0)")
    lean.append("")
    lean.append("def countPrimes (n : Nat) : Nat :=")
    lean.append("  ((List.range (n + 1)).filter isPrimeBool).length")
    lean.append("")
    lean.append("def cellOf (n : Nat) : Nat :=")
    lean.append("  if n < 63 then 0 else if n < 125 then 1 else if n < 188 then 2 else")
    lean.append("  if n < 250 then 3 else if n < 313 then 4 else if n < 375 then 5 else")
    lean.append("  if n < 438 then 6 else 7")
    lean.append("")
    lean.append("def envU : List Nat := [" + ", ".join(str(u) for u in U) + "]")
    lean.append("def envL : List Nat := [" + ", ".join(str(u) for u in Ulo) + "]")
    lean.append("def envR : List Nat := [" + ", ".join(str(r) for r in Rp) + "]")
    lean.append("")
    lean.append("/-- upper envelope: pi(n) <= envU[cell n] for all n <= 500 -/")
    lean.append("theorem pi_le_envU : ∀ n : Nat, n ≤ 500 → countPrimes n ≤ envU.getD (cellOf n) 0 := by decide")
    lean.append("")
    lean.append("/-- lower envelope: envL[cell n] <= pi(n) -/")
    lean.append("theorem envL_le_pi : ∀ n : Nat, n ≤ 500 → envL.getD (cellOf n) 0 ≤ countPrimes n := by decide")
    lean.append("")
    lean.append("/-- certified reciprocal-prime sum on each cell (floor-scaled by 10^6) -/")
    lean.append("def recipCell (c : Nat) : Nat :=")
    lean.append("  let a := if c == 0 then 0 else if c == 1 then 63 else if c == 2 then 125 else")
    lean.append("    if c == 3 then 188 else if c == 4 then 250 else if c == 5 then 313 else")
    lean.append("    if c == 6 then 375 else 438")
    lean.append("  let b := if c == 0 then 63 else if c == 1 then 125 else if c == 2 then 188 else")
    lean.append("    if c == 3 then 250 else if c == 4 then 313 else if c == 5 then 375 else")
    lean.append("    if c == 6 then 438 else 501")
    lean.append("  ((List.range 501).filter (fun p => isPrimeBool p && decide (a ≤ p) && decide (p < b))).foldl")
    lean.append("    (fun s p => s + 1000000 / p) 0")
    lean.append("")
    lean.append("theorem recip_le_envR : ∀ c : Nat, c < 8 → recipCell c ≤ envR.getD c 0 := by decide")
    lean.append("")
    lean.append("/-- lattice closure: the pointwise max of two certified upper envelopes is")
    lean.append("    again an upper envelope (here: envU and envU itself, a tautological")
    lean.append("    instance of the join rule, decided on the finite grid). -/")
    lean.append("theorem join_upper : ∀ n : Nat, n ≤ 500 →")
    lean.append("    countPrimes n ≤ Nat.max (envU.getD (cellOf n) 0) (envU.getD (cellOf n) 0) := by decide")
    lean.append("")
    lean.append("#print axioms pi_le_envU")
    lean.append("#print axioms envL_le_pi")
    lean.append("#print axioms recip_le_envR")
    lean.append("#print axioms join_upper")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CEL_Demo.lean")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lean) + "\n")
    print(f"\nwrote {out}")
    if "--no-lean" not in sys.argv:
        try:
            r = subprocess.run(["lean", out], capture_output=True, text=True, timeout=540)
            print("lean exit code:", r.returncode)
            print(r.stdout[-3000:])
            if r.returncode != 0:
                print(r.stderr[-3000:])
        except Exception as e:      # pragma: no cover
            print("lean not run:", e)


if __name__ == "__main__":
    main()
