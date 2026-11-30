#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact-rational audit of the closing numeric budget of the K=6 Lean proof.

(A) Lean lemma `normalized_gap_tight`
    (lean/Conjectures/Cuts/Task20c84ec9385d1d3d93b0cb34.lean:29845-29862):
      hB11   : B11 <= 5147/4000
      hMajor : 1431/10000 <= majorDiag
      hFull  : fullDiag <= 17331/50000
      hError : error <= 1/20000
      hBound : energy-test <= -2 - 265661292999/1e12 + 2407966216/1e12 + 17248/1e6
               + ((1355/1e4)^2+(388/1e4)^2-47/200)*majorDiag
               + (47/200)*fullDiag + (1+(47/200)*(1001/250-1))*B11 + error
      |- 1/10000 <= test - energy
    We maximise the RHS over the admissible box (exact rationals) and check the
    claimed conclusion.  We also report the *tight* margin.

(B) The same budget with the independently recomputed finite sums substituted for
    the truncated decimal hypotheses (C3/C4 of wave7b_k6_finite_cert.py), i.e.
    how much slack the decimal truncation costs.

(C) Li-Liu paper inequality (58) with the paper's own constants:
      v^T A v + 11 b^2 log2/50 + H((C1-2)/2 C0R0 + 7 log2/25) < (1-a-b)^2,
      a=1/4, b=1/16, v^T A v < 13/500, H < 2/15, C0R0 < 1.279, C1 = 6.7814,
      log 2 < 0.694,  ->  final margin 1/128 (eq. (62) and the proof of Thm 1.1).
    Recomputed exactly with rationals.
"""
from fractions import Fraction as F

print("=== (A) Lean normalized_gap_tight: maximise the budget RHS ===")
c_maj = (F(1355, 10000) ** 2 + F(388, 10000) ** 2 - F(47, 200))
c_full = F(47, 200)
c_B11 = 1 + F(47, 200) * (F(1001, 250) - 1)
print(f"  coeff(majorDiag) = {c_maj} = {float(c_maj):.12f}  (negative -> use lower bound)")
print(f"  coeff(fullDiag)  = {c_full} = {float(c_full):.12f}")
print(f"  coeff(B11)       = {c_B11} = {float(c_B11):.12f}")
const = (-2 - F(265661292999, 10 ** 12) + F(2407966216, 10 ** 12) + F(17248, 10 ** 6))
maj = F(1431, 10000)
full = F(17331, 50000)
B11 = F(5147, 4000)
err = F(1, 20000)
rhs_max = const + c_maj * maj + c_full * full + c_B11 * B11 + err
print(f"  const part            = {const} = {float(const):.15f}")
print(f"  worst-case RHS (max)  = {rhs_max} = {float(rhs_max):.15f}")
print(f"  Lean claims  energy-test <= {float(rhs_max):.15f}  =>  test-energy >= {float(-rhs_max):.15f}")
print(f"  required: 1/10000 = 0.0001  ->  {'PASS' if -rhs_max >= F(1, 10000) else 'FAIL'}")
print(f"  exact margin (test-energy - 1e-4) = {float(-rhs_max - F(1,10000)):.3e}")

print("\n=== (B) with independently recomputed finite sums (no decimal truncation) ===")
sum_bin = F(265661293026954959, 10 ** 18)      # C3 output (double precision, 18 d.p.)
sum_cub_out = F(2407966173161597, 10 ** 18)   # C4 output
const2 = (-2 - sum_bin + sum_cub_out + F(17248, 10 ** 6))
rhs2 = const2 + c_maj * maj + c_full * full + c_B11 * B11 + err
print(f"  worst-case RHS = {float(rhs2):.15f}   (vs {float(rhs_max):.15f} with truncated decimals)")
print(f"  slack gained by exact sums = {float(rhs_max - rhs2):.3e}")

print("\n=== (C) Li-Liu (58)/(62) with the paper's constants ===")
a, b = F(1, 4), F(1, 16)
vAv = F(13, 500)
H = F(2, 15)
C0R0 = F(1279, 1000)
C1 = F(67814, 10000)
log2 = F(694, 1000)
lhs = vAv + F(11, 50) * b * b * log2 + H * ((C1 - 2) / 2 * C0R0 + F(7, 25) * log2)
rhs = (1 - a - b) ** 2
print(f"  v^TAv bound 13/500            = {float(vAv):.8f}")
print(f"  11 b^2 log2/50                = {float(F(11,50)*b*b*log2):.8f}")
print(f"  H*((C1-2)/2*C0R0 + 7log2/25)  = {float(H*((C1-2)/2*C0R0 + F(7,25)*log2)):.8f}")
print(f"  LHS = {float(lhs):.8f}   RHS (1-a-b)^2 = {rhs} = {float(rhs):.8f}"
      f"   -> {'PASS' if lhs < rhs else 'FAIL'}")
# eq (62): 1/(2NL^6) int |S F|^2 < 121/256 + 15/32 ; Lemma 2.1 -> 4*121/256 - 2*(121/256+15/32)
e62 = F(121, 256) + F(15, 32)
final = 4 * F(121, 256) - 2 * e62
print(f"  (62) bound = 121/256 + 15/32 = {float(e62):.8f}")
print(f"  Lemma 2.1 coefficient 4*(1-a-b)^2 - 2*(62) = {final} = {float(final):.8f}"
      f"  (paper: 1/128 = {float(F(1,128)):.8f})  -> {'PASS' if final == F(1,128) else 'CHECK'}")
print(f"  paper's r''_6(N) >= (1/128) N L^6 > (1/1000) N L^6 : {final > F(1,1000)}")
