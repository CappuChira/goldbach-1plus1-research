import Mathlib

/-!
# FSS -- finite simplex sieve: certified rational budget (Wave 3 interface draft)

Emitted by `wave3_fss_lean_emit.py` from the Track B prototype
(`research_hub/experiments/fss_parity_budget.py`, M = 8 cells).

Model (A-units = multiples of the main term `N * V_N(z)`, `z = N^(1/11)`, `y = N^(1/3)`):

* `U_i = int_{cell i} dx/x`, `B_i = (1/kappa) int_{cell i} log(3(1-x)) dx/x`,
  `T2 = (1/kappa) int_{1/11}^{1/2} log((1-x)/x) dx/x` with `kappa = 11 c_V`;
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
theorem fss0_switching_cost {S : Finset (ℕ × ℕ)} (w : ℕ → ℚ) (r : ℕ → ℕ → ℚ)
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
noncomputable def sumU_hi : ℚ := (649641492067 : ℚ) / 500000000000
noncomputable def sumB_hi : ℚ := (124945190827 : ℚ) / 1000000000000
noncomputable def sumB_lo : ℚ := (3904537213 : ℚ) / 31250000000
noncomputable def T2_lo : ℚ := (116124700869 : ℚ) / 500000000000
noncomputable def T2_hi : ℚ := (232249401739 : ℚ) / 1000000000000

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
value is `1.071326 > 1`. -/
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

noncomputable def cVeGamma_lo : ℚ := (2099571957219866154971702409 : ℚ) / 1403648708917213000000000000
noncomputable def cVeGamma_hi : ℚ := (1049806974750866263741948501 : ℚ) / 701824354458606375000000000
noncomputable def T2c_lo : ℚ := (243812165485097822110306139404811693421 : ℚ) / 701824354458606500000000000000000000000
noncomputable def T2c_hi : ℚ := (243817041827318168326065726835397843239 : ℚ) / 701824354458606375000000000000000000000
noncomputable def Bc_lo : ℚ := (4464792597999957948064219632704000293762991617029 : ℚ) / 50627854369757726393750000000000000000000000000000
noncomputable def Bc_hi : ℚ := (12043258232211441530588853479413249137688910727277 : ℚ) / 135007611652687246337500000000000000000000000000000

theorem fss_sigma2_star_corrected_lt_one_sixtieth :
    (143 / 25000) / T2c_lo < 1 / 60 := by
  unfold T2c_lo
  norm_num

theorem fss_sharp_sigmaU_corrected_lt_one :
    (9986 / 10000 - 79 / 10000 - Bc_hi / 2 - T2c_hi) / (sumU_hi / 2) < 1 := by
  unfold Bc_hi T2c_hi sumU_hi
  norm_num

end Wave3.FSS
