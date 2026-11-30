#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 3 / FSS -- emit a Lean 4 certificate for the finite simplex sieve.

All quantities that enter the FSS budget at the K2 calibration are *rationals*:
the log / Li2 / Euler-product constants only enter through outward-rounded
enclosures, and the LP optimum is attained by the constant weight profile
u = v = 1/2, so the calibrated balance is the exact rational

    Phi2 = A0 - ERR0 - sigma_U * (sum U)/2 - sigma_B * (sum B)/2 = 143/25000 .

This script writes  lean/FSS_Cert.lean  with

  * FSS-0 (the switched semiprime cost is the total mass), proved in general;
  * the calibrated balance, the critical slack  sigma_2* = Phi2 / T2  pinned
    between two rationals, and the corollaries  sigma_2* < 1/40  and
    1/41 < sigma_2*  ("a sharp upper bound is 40x too weak");
  * the sharp-sieve regime: with sigma_B = sigma_2 = 1 the constant-weight
    balance is >= 0 as soon as  sigma_U <= (A0 - ERR0 - sumB_hi/2 - T2_hi) / (sumU_hi/2).
"""
from fractions import Fraction as Fr
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fss_parity_budget import FSS, cV_encl
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "wave3_fss_stress", os.path.join(os.path.dirname(os.path.abspath(__file__)), "wave3_fss_stress.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def q(fr):
    return f"({fr.numerator} : ℚ) / {fr.denominator}"


def main():
    fss = FSS(M=8)
    sumU_hi = sum(fss.Uv(i) for i in range(fss.M))
    sumB_hi = sum(fss.Bv(i) for i in range(fss.M))
    sumB_lo = sum(fss.U[i][0] * 0 + fss.B[i][0] for i in range(fss.M))
    T2_lo, T2_hi = fss.T2_total
    sigU = Fr(8006, 10000) / (sumU_hi / 2)
    sigB = Fr(18438, 100000) * 2 / sumB_hi
    Phi2 = fss.A0 - fss.ERR0 - sigU * (sumU_hi / 2) - sigB * (sumB_hi / 2)
    s2_lo = Phi2 / T2_hi
    s2_hi = Phi2 / T2_lo
    sigU_safe = (fss.A0 - fss.ERR0 - sumB_hi / 2 - T2_hi) / (sumU_hi / 2)
    # ---- corrected model (Wave 3 part 6): log-weighted hits, factor c_V e^gamma
    cV = cV_encl()
    eg_lo = Fr(56145948356688510, 10 ** 17)
    eg_hi = Fr(56145948356688520, 10 ** 17)
    hitw = (cV[0] / eg_hi, cV[1] / eg_lo)
    J = _mod.J_encl()
    T2_c = (T2_lo * hitw[0], T2_hi * hitw[1])
    B_c = (sumB_lo * hitw[0] * J[0] / Fr(11542, 10000), sumB_hi * hitw[1] * J[1] / Fr(11542, 10000))
    s2_c = Phi2 / T2_c[0]
    sigU_c = (fss.A0 - fss.ERR0 - B_c[1] / 2 - T2_c[1]) / (sumU_hi / 2)
    print("corrected: T2 in", f"[{float(T2_c[0]):.6f}, {float(T2_c[1]):.6f}]",
          " sigma_2* <=", f"{float(s2_c):.6f}", " sharp sigma_U <=", f"{float(sigU_c):.6f}")
    assert s2_c < Fr(1, 60)
    assert sigU_c < 1
    print("Phi2 =", Phi2, "=", float(Phi2))
    print("T2 in", f"[{float(T2_lo):.9f}, {float(T2_hi):.9f}]")
    print("sigma_2* in", f"[{float(s2_lo):.9f}, {float(s2_hi):.9f}]")
    print("sharp-regime safe sigma_U <=", f"{float(sigU_safe):.6f}")
    assert Phi2 == Fr(143, 25000)
    assert s2_hi < Fr(1, 40)
    assert s2_lo > Fr(1, 41)
    assert sigU_safe > 1

    lean = f"""import Mathlib

/-!
# FSS -- finite simplex sieve: certified rational budget (Wave 3 interface draft)

Emitted by `wave3_fss_lean_emit.py` from the Track B prototype
(`research_hub/experiments/fss_parity_budget.py`, M = 8 cells).

Model (A-units = multiples of the main term `N * V_N(z)`, `z = N^(1/11)`, `y = N^(1/3)`):

* `U_i = int_{{cell i}} dx/x`, `B_i = (1/kappa) int_{{cell i}} log(3(1-x)) dx/x`,
  `T2 = (1/kappa) int_{{1/11}}^{{1/2}} log((1-x)/x) dx/x` with `kappa = 11 c_V`;
  every constant is enclosed by rationals with explicit tail bounds.
* K2 v2 East-Track calibration: `A0 = 0.9986`, `ERR0 = 0.0079`,
  `sigma_U * (sum U)/2 = 0.8006`, `sigma_B * (sum B)/2 = 0.18438`.

The calibrated balance of the 1+2 target is therefore the *exact* rational
`Phi2 = 143/25000`, and the 1+1 target needs the switched semiprime sum to be
bounded by `sigma_2 * T2` with `sigma_2 <= Phi2 / T2`, i.e. `sigma_2* < 1/40`,
while the parity floor of an upper-bound sieve is `sigma_2 >= 2`.
-/

namespace Wave3.FSS

open scoped BigOperators

/-- **FSS-0** (the switched semiprime cost is the total mass).
For every occurring pair `(q1, q2)` the double sieve needs `w q1 + w q2 >= 1`,
so with non-negative representation counts `r` the switched semiprime sum is
at least the total mass `sum r`. -/
theorem fss0_switching_cost {{S : Finset (ℕ × ℕ)}} (w : ℕ → ℚ) (r : ℕ → ℕ → ℚ)
    (hr : ∀ p q, 0 ≤ r p q)
    (hadm : ∀ p q, (p, q) ∈ S → 1 ≤ w p + w q) :
    (∑ pq ∈ S, r pq.1 pq.2) ≤ ∑ pq ∈ S, (w pq.1 + w pq.2) * r pq.1 pq.2 := by
  refine Finset.sum_le_sum ?_
  intro pq hpq
  have h1 : (1 : ℚ) ≤ w pq.1 + w pq.2 := hadm pq.1 pq.2 hpq
  calc
    r pq.1 pq.2 = 1 * r pq.1 pq.2 := by ring
    _ ≤ (w pq.1 + w pq.2) * r pq.1 pq.2 := mul_le_mul_of_nonneg_right h1 (hr pq.1 pq.2)

/-- The calibrated 1+2 balance is the exact rational `143/25000`. -/
theorem fss_phi2_exact :
    (9986 : ℚ) / 10000 - 79 / 10000 - 8006 / 10000 - 18438 / 100000 = 143 / 25000 := by
  norm_num

/-- Certified enclosures of the model masses (outward rounded rationals). -/
noncomputable def sumU_hi : ℚ := {q(sumU_hi)}
noncomputable def sumB_hi : ℚ := {q(sumB_hi)}
noncomputable def sumB_lo : ℚ := {q(sumB_lo)}
noncomputable def T2_lo : ℚ := {q(T2_lo)}
noncomputable def T2_hi : ℚ := {q(T2_hi)}

/-- The critical slack `sigma_2* = Phi2 / T2` is pinned between two rationals. -/
theorem fss_sigma2_star_bounds (T2 : ℚ) (hT : T2_lo ≤ T2 ∧ T2 ≤ T2_hi) :
    (143 / 25000) / T2_hi ≤ (143 / 25000) / T2 ∧
      (143 / 25000) / T2 ≤ (143 / 25000) / T2_lo := by
  have hlo : 0 < T2_lo := by unfold T2_lo; norm_num
  have hhi : 0 < T2_hi := by unfold T2_hi; norm_num
  have hT0 : 0 < T2 := lt_of_lt_of_le hlo hT.1
  constructor
  · exact div_le_div_of_nonneg_left (by norm_num) hT0 hT.2
  · exact div_le_div_of_nonneg_left (by norm_num) hlo hT.1

/-- `sigma_2* < 1/40`: a *sharp* upper bound on the switched semiprime sum
(`sigma_2 = 1`) is more than 40 times too weak, and the parity floor is 2. -/
theorem fss_sigma2_star_lt_one_fortieth :
    (143 / 25000) / T2_lo < 1 / 40 := by
  unfold T2_lo
  norm_num

theorem fss_sigma2_star_gt_one_fortyfirst :
    1 / 41 < (143 / 25000) / T2_hi := by
  unfold T2_hi
  norm_num

/-- Sharp-sieve regime: with `sigma_B = sigma_2 = 1` and the constant weight
profile the balance is non-negative as soon as
`sigma_U <= (A0 - ERR0 - sumB/2 - T2) / (sumU/2)`; the certified sufficient
value is `{(float(sigU_safe)):.6f} > 1`. -/
theorem fss_sharp_sigmaU_safe :
    1 ≤ (9986 / 10000 - 79 / 10000 - sumB_hi / 2 - T2_hi) / (sumU_hi / 2) := by
  unfold sumB_hi T2_hi sumU_hi
  norm_num

/-! ### Corrected model (Wave 3 part 6)

The finite-`N` check shows that the prototype masses for `B` and the switched
semiprime sum are off by the factor `c_V e^gamma` (a hit contributes
`Lambda(N - q1 q2) ~ log N` in the log-weighted A-units, and the hit
probability is `V_N(z) e^gamma log z / log N`).  The B-integrand is also
`log(2 - 3x)/(x(1-x))`, not `log(3(1-x))/x`.  With the correction the critical
slack drops below `1/60` and the sharp-sieve regime needs `sigma_U < 1`,
which is impossible (an upper-bound sieve cannot beat the true density). -/

noncomputable def cVeGamma_lo : ℚ := {q(hitw[0])}
noncomputable def cVeGamma_hi : ℚ := {q(hitw[1])}
noncomputable def T2c_lo : ℚ := {q(T2_c[0])}
noncomputable def T2c_hi : ℚ := {q(T2_c[1])}
noncomputable def Bc_lo : ℚ := {q(B_c[0])}
noncomputable def Bc_hi : ℚ := {q(B_c[1])}

theorem fss_sigma2_star_corrected_lt_one_sixtieth :
    (143 / 25000) / T2c_lo < 1 / 60 := by
  unfold T2c_lo
  norm_num

theorem fss_sharp_sigmaU_corrected_lt_one :
    (9986 / 10000 - 79 / 10000 - Bc_hi / 2 - T2c_hi) / (sumU_hi / 2) < 1 := by
  unfold Bc_hi T2c_hi sumU_hi
  norm_num

end Wave3.FSS
"""
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lean", "FSS_Cert.lean")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(lean)
    print("wrote", out)


if __name__ == '__main__':
    main()
