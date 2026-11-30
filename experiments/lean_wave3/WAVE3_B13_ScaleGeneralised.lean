import Mathlib

/-!
# Wave 3 / T1 -- generalised two-parameter scale lemma for the B13 Weil row

`B13InnerLowFarShortLeftSaving.lean` proves the exponent bookkeeping

```
M*D*(S*sqrt A + A*sqrt S*sqrt(sqrt M*sqrt G)) <= 4*N^(2047/2048)
```

under the *product cap* `S*M*D^2 <= 2*N^(1+1/512-x)`, which the window lemma
derives from the short-left hypothesis `u <= n^(217/512)` together with
`h <= n^(37/64)`.  In the far product region with a long left step the product
cap is false (u*h reaches n^(1.24)), so the lemma has to be re-proved with the
*actual* exponent of `S*M*D^2` as a free parameter `ρ` and the exponent of
the modulus `M` as a free parameter `μ`.

This file proves that generalisation (pure real exponent bookkeeping, no
analytic input), recovers the original 2047/2048 statement as a corollary, and
records the phase-diagram example used by the Wave 3 stress test.

* diag term  `<= N^(ρ + x/2 + 17/8192)`
* off  term  `<= N^(x + 17/4096 + ρ/2 + 3μ/4 + 1/8192)`

so the far region is closed by the existing Weil-row architecture exactly when
both exponents are `< 1` (the `S2` scenario of `wave3_b13_far_region.py`).
-/

noncomputable section

open Real

namespace Wave3.B13

/-- Generalised scale lemma: the product exponent `ρ = log_N (S M D²)` and the
modulus exponent `μ = log_N M` are free parameters. -/
theorem scale_generalised {N M D A S G x ρ μ : ℝ}
    (N1 : 1 ≤ N) (M0 : 0 ≤ M) (A0 : 0 ≤ A) (S0 : 0 ≤ S) (D1 : 1 ≤ D) (G0 : 0 ≤ G)
    (x0 : 0 ≤ x) (μ0 : 0 ≤ μ)
    (aCap : A ≤ N ^ (x + (17 : ℝ) / 4096))
    (prodCap : S * M * D ^ 2 ≤ N ^ ρ)
    (mCap : M ≤ N ^ μ)
    (gCap : G ≤ N ^ ((1 : ℝ) / 2048)) :
    M * D * (S * Real.sqrt A + A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G)) ≤
      N ^ (ρ + x / 2 + (17 : ℝ) / 8192) +
        N ^ (x + (17 : ℝ) / 4096 + ρ / 2 + 3 * μ / 4 + (1 : ℝ) / 8192) := by
  have N0 : 0 < N := zero_lt_one.trans_le N1
  have D0 : 0 ≤ D := zero_le_one.trans D1
  have sqrtPow (t : ℝ) : Real.sqrt (N ^ t) = N ^ (t / 2) := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_mul N0.le]
    congr 1
    ring
  have sqrtA : Real.sqrt A ≤ N ^ ((x + (17 : ℝ) / 4096) / 2) := by
    rw [← sqrtPow]
    exact Real.sqrt_le_sqrt aCap
  -- diagonal term
  have diag : M * D * S * Real.sqrt A ≤ N ^ (ρ + x / 2 + (17 : ℝ) / 8192) := by
    have factor : M * D * S ≤ S * M * D ^ 2 := by
      have Dsq : D ≤ D ^ 2 := by
        rw [pow_two]
        simpa only [mul_one] using mul_le_mul_of_nonneg_left D1 D0
      calc
        _ = (S * M) * D := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left Dsq (mul_nonneg S0 M0)
    calc
      _ ≤ N ^ ρ * N ^ ((x + (17 : ℝ) / 4096) / 2) :=
        mul_le_mul (factor.trans prodCap) sqrtA (Real.sqrt_nonneg _) (by positivity)
      _ = N ^ (ρ + (x + (17 : ℝ) / 4096) / 2) := by rw [← Real.rpow_add N0]
      _ = N ^ (ρ + x / 2 + (17 : ℝ) / 8192) := by
        congr 1
        ring
  -- off-diagonal term
  have rootProduct : M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) =
      A * Real.sqrt (S * M * D ^ 2) * (M ^ (3 / 4 : ℝ)) * (G ^ (1 / 4 : ℝ)) := by
    have quarter {y : ℝ} (hy : 0 ≤ y) : Real.sqrt (Real.sqrt y) = y ^ (1 / 4 : ℝ) := by
      rw [Real.sqrt_eq_rpow, Real.sqrt_eq_rpow, ← Real.rpow_mul hy]
      norm_num
    have mThree : Real.sqrt M * M ^ (3 / 4 : ℝ) = M * M ^ (1 / 4 : ℝ) := by
      calc
        _ = M ^ (1 / 2 : ℝ) * M ^ (3 / 4 : ℝ) := by rw [Real.sqrt_eq_rpow]
        _ = M ^ ((1 : ℝ) / 2 + 3 / 4) := by
          rw [Real.rpow_add_of_nonneg M0 (by norm_num) (by norm_num)]
        _ = M ^ ((1 : ℝ) + 1 / 4) := by congr 1 <;> norm_num
        _ = _ := by rw [Real.rpow_add_of_nonneg M0 (by norm_num) (by norm_num), Real.rpow_one]
    rw [Real.sqrt_mul (mul_nonneg S0 M0), Real.sqrt_mul S0, Real.sqrt_sq D0,
      Real.sqrt_mul (Real.sqrt_nonneg M), quarter M0, quarter G0]
    calc
      _ = A * Real.sqrt S * D * (M * M ^ (1 / 4 : ℝ)) * G ^ (1 / 4 : ℝ) := by ring
      _ = _ := by rw [← mThree]; ring
  have mp : M ^ (3 / 4 : ℝ) ≤ N ^ (3 * μ / 4) := by
    calc
      _ ≤ (N ^ μ) ^ (3 / 4 : ℝ) := Real.rpow_le_rpow M0 mCap (by norm_num)
      _ = _ := by rw [← Real.rpow_mul N0.le]; ring_nf
  have gp : G ^ (1 / 4 : ℝ) ≤ N ^ ((1 : ℝ) / (2048 * 4)) := by
    calc
      _ ≤ (N ^ ((1 : ℝ) / 2048)) ^ (1 / 4 : ℝ) :=
        Real.rpow_le_rpow G0 gCap (by norm_num)
      _ = _ := by rw [← Real.rpow_mul N0.le]; ring_nf
  have sqrtP : Real.sqrt (S * M * D ^ 2) ≤ N ^ (ρ / 2) := by
    rw [← sqrtPow]
    exact Real.sqrt_le_sqrt prodCap
  have off : M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) ≤
      N ^ (x + (17 : ℝ) / 4096 + ρ / 2 + 3 * μ / 4 + (1 : ℝ) / 8192) := by
    rw [rootProduct]
    calc
      _ ≤ N ^ (x + (17 : ℝ) / 4096) * N ^ (ρ / 2) * N ^ (3 * μ / 4) *
          N ^ ((1 : ℝ) / (2048 * 4)) := by
        gcongr
      _ = N ^ (x + (17 : ℝ) / 4096 + ρ / 2 + 3 * μ / 4 + (1 : ℝ) / (2048 * 4)) := by
        calc
          _ = N ^ (x + (17 : ℝ) / 4096) * N ^ (ρ / 2) * N ^ (3 * μ / 4) *
              N ^ ((1 : ℝ) / (2048 * 4)) := by ring
          _ = _ := by
            rw [← Real.rpow_add N0, ← Real.rpow_add N0, ← Real.rpow_add N0]
      _ = N ^ (x + (17 : ℝ) / 4096 + ρ / 2 + 3 * μ / 4 + (1 : ℝ) / 8192) := by
        congr 1
        ring
  calc
    _ = M * D * S * Real.sqrt A +
        M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) := by ring
    _ ≤ _ := add_le_add diag off

/-- The original K2-style statement is the special case `ρ = 1 + 1/512 - x`,
`μ = 37/64`, `31/512 ≤ x ≤ 31/256`. -/
theorem scale_short_left_recovered {N M D A S G x : ℝ}
    (N1 : 1 ≤ N) (M0 : 0 ≤ M) (A0 : 0 ≤ A) (S0 : 0 ≤ S) (D1 : 1 ≤ D) (G0 : 0 ≤ G)
    (xLo : (31 : ℝ) / 512 ≤ x) (xHi : x ≤ (31 : ℝ) / 256)
    (aCap : A ≤ N ^ (x + (17 : ℝ) / 4096))
    (prodCap : S * M * D ^ 2 ≤ 2 * N ^ (1 + (1 : ℝ) / 512 - x))
    (mCap : M ≤ N ^ ((37 : ℝ) / 64))
    (gCap : G ≤ N ^ ((1 : ℝ) / 2048)) :
    M * D * (S * Real.sqrt A + A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G)) ≤
      4 * N ^ ((2047 : ℝ) / 2048) := by
  have N0 : 0 < N := zero_lt_one.trans_le N1
  have D0 : 0 ≤ D := zero_le_one.trans D1
  have sqrtPow (t : ℝ) : Real.sqrt (N ^ t) = N ^ (t / 2) := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_mul N0.le]
    congr 1
    ring
  have factor : M * D * S ≤ S * M * D ^ 2 := by
    have Dsq : D ≤ D ^ 2 := by
      rw [pow_two]
      simpa only [mul_one] using mul_le_mul_of_nonneg_left D1 D0
    calc
      _ = (S * M) * D := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left Dsq (mul_nonneg S0 M0)
  have sqrtA : Real.sqrt A ≤ N ^ ((x + (17 : ℝ) / 4096) / 2) := by
    rw [← sqrtPow]
    exact Real.sqrt_le_sqrt aCap
  have diag : M * D * S * Real.sqrt A ≤ 2 * N ^ ((2047 : ℝ) / 2048) := by
    calc
      _ ≤ (2 * N ^ (1 + (1 : ℝ) / 512 - x)) * N ^ ((x + (17 : ℝ) / 4096) / 2) :=
        mul_le_mul (factor.trans prodCap) sqrtA (Real.sqrt_nonneg _) (by positivity)
      _ = 2 * N ^ (1 + (1 : ℝ) / 512 - x + (x + (17 : ℝ) / 4096) / 2) := by
        rw [mul_assoc, ← Real.rpow_add N0]
      _ = 2 * N ^ (1 + (1 : ℝ) / 512 - x + x / 2 + (17 : ℝ) / 8192) := by
        congr 2
        ring
      _ ≤ 2 * N ^ ((2047 : ℝ) / 2048) := by
        have hle : 1 + (1 : ℝ) / 512 - x + x / 2 + 17 / 8192 ≤ 2047 / 2048 := by linarith
        exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le N1 hle) (by norm_num)
  have off : M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) ≤
      2 * N ^ ((2047 : ℝ) / 2048) := by
    have quarter {y : ℝ} (hy : 0 ≤ y) : Real.sqrt (Real.sqrt y) = y ^ (1 / 4 : ℝ) := by
      rw [Real.sqrt_eq_rpow, Real.sqrt_eq_rpow, ← Real.rpow_mul hy]
      norm_num
    have mThree : Real.sqrt M * M ^ (3 / 4 : ℝ) = M * M ^ (1 / 4 : ℝ) := by
      calc
        _ = M ^ (1 / 2 : ℝ) * M ^ (3 / 4 : ℝ) := by rw [Real.sqrt_eq_rpow]
        _ = M ^ ((1 : ℝ) / 2 + 3 / 4) := by
          rw [Real.rpow_add_of_nonneg M0 (by norm_num) (by norm_num)]
        _ = M ^ ((1 : ℝ) + 1 / 4) := by congr 1 <;> norm_num
        _ = _ := by rw [Real.rpow_add_of_nonneg M0 (by norm_num) (by norm_num), Real.rpow_one]
    have rp : M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) =
        A * Real.sqrt (S * M * D ^ 2) * (M ^ (3 / 4 : ℝ)) * (G ^ (1 / 4 : ℝ)) := by
      rw [Real.sqrt_mul (mul_nonneg S0 M0), Real.sqrt_mul S0, Real.sqrt_sq D0,
        Real.sqrt_mul (Real.sqrt_nonneg M), quarter M0, quarter G0]
      calc
        _ = A * Real.sqrt S * D * (M * M ^ (1 / 4 : ℝ)) * G ^ (1 / 4 : ℝ) := by ring
        _ = _ := by rw [← mThree]; ring
    rw [rp]
    have mp : M ^ (3 / 4 : ℝ) ≤ N ^ (3 * ((37 : ℝ) / 64) / 4) := by
      calc
        _ ≤ (N ^ ((37 : ℝ) / 64)) ^ (3 / 4 : ℝ) := Real.rpow_le_rpow M0 mCap (by norm_num)
        _ = _ := by rw [← Real.rpow_mul N0.le]; ring_nf
    have gp : G ^ (1 / 4 : ℝ) ≤ N ^ ((1 : ℝ) / (2048 * 4)) := by
      calc
        _ ≤ (N ^ ((1 : ℝ) / 2048)) ^ (1 / 4 : ℝ) := Real.rpow_le_rpow G0 gCap (by norm_num)
        _ = _ := by rw [← Real.rpow_mul N0.le]; ring_nf
    have sqrtP : Real.sqrt (S * M * D ^ 2) ≤ Real.sqrt 2 * N ^ ((1 + (1 : ℝ) / 512 - x) / 2) := by
      calc
        _ ≤ Real.sqrt (2 * N ^ (1 + (1 : ℝ) / 512 - x)) := Real.sqrt_le_sqrt prodCap
        _ = Real.sqrt 2 * N ^ ((1 + (1 : ℝ) / 512 - x) / 2) := by
          rw [Real.sqrt_mul (by norm_num), sqrtPow]
    have two : Real.sqrt 2 ≤ (2 : ℝ) := Real.sqrt_le_self_iff.mpr (Or.inr (by norm_num))
    calc
      _ ≤ N ^ (x + (17 : ℝ) / 4096) * (Real.sqrt 2 * N ^ ((1 + (1 : ℝ) / 512 - x) / 2)) *
          N ^ (3 * ((37 : ℝ) / 64) / 4) * N ^ ((1 : ℝ) / (2048 * 4)) := by
        gcongr
      _ ≤ N ^ (x + (17 : ℝ) / 4096) * (2 * N ^ ((1 + (1 : ℝ) / 512 - x) / 2)) *
          N ^ (3 * ((37 : ℝ) / 64) / 4) * N ^ ((1 : ℝ) / (2048 * 4)) := by
        gcongr
      _ = 2 * N ^ (x + (17 : ℝ) / 4096 + (1 + (1 : ℝ) / 512 - x) / 2 +
            3 * ((37 : ℝ) / 64) / 4 + (1 : ℝ) / (2048 * 4)) := by
        calc
          _ = 2 * (N ^ (x + (17 : ℝ) / 4096) * N ^ ((1 + (1 : ℝ) / 512 - x) / 2) *
              N ^ (3 * ((37 : ℝ) / 64) / 4) * N ^ ((1 : ℝ) / (2048 * 4))) := by ring
          _ = _ := by
            rw [← Real.rpow_add N0, ← Real.rpow_add N0, ← Real.rpow_add N0]
      _ ≤ 2 * N ^ ((2047 : ℝ) / 2048) := by
        have hle : x + (17 : ℝ) / 4096 + (1 + (1 : ℝ) / 512 - x) / 2 +
            3 * ((37 : ℝ) / 64) / 4 + (1 : ℝ) / (2048 * 4) ≤ 2047 / 2048 := by linarith
        exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le N1 hle) (by norm_num)
  calc
    _ = M * D * S * Real.sqrt A +
        M * D * A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G) := by ring
    _ ≤ 2 * N ^ ((2047 : ℝ) / 2048) + 2 * N ^ ((2047 : ℝ) / 2048) := add_le_add diag off
    _ = 4 * N ^ ((2047 : ℝ) / 2048) := by ring

/-- Phase-diagram corollary (the `S2` scenario of the Wave 3 stress test):
at `(λ, μ) = (1/2, 21/40)` and `x = 1/6` the two exponents are
`ρ + x/2 + 17/8192 = 115967/122880 = 0.9437…` and
`x + 17/4096 + ρ/2 + 3μ/4 + 1/8192 = 24425/24576 = 0.9939…`
with `ρ = λ + μ - x`; both are `< 1`, so the far region is `o(n)` there. -/
theorem scale_far_example {N M D A S G : ℝ}
    (N1 : 1 ≤ N) (M0 : 0 ≤ M) (A0 : 0 ≤ A) (S0 : 0 ≤ S) (D1 : 1 ≤ D) (G0 : 0 ≤ G)
    (aCap : A ≤ N ^ ((1 : ℝ) / 6 + (17 : ℝ) / 4096))
    (prodCap : S * M * D ^ 2 ≤ N ^ ((1 : ℝ) / 2 + (21 : ℝ) / 40 - 1 / 6))
    (mCap : M ≤ N ^ ((21 : ℝ) / 40))
    (gCap : G ≤ N ^ ((1 : ℝ) / 2048)) :
    M * D * (S * Real.sqrt A + A * Real.sqrt S * Real.sqrt (Real.sqrt M * Real.sqrt G)) ≤
      N ^ ((1 : ℝ) / 2 + (21 : ℝ) / 40 - 1 / 6 + ((1 : ℝ) / 6) / 2 + (17 : ℝ) / 8192) +
        N ^ ((1 : ℝ) / 6 + (17 : ℝ) / 4096 + ((1 : ℝ) / 2 + (21 : ℝ) / 40 - 1 / 6) / 2 +
          3 * ((21 : ℝ) / 40) / 4 + (1 : ℝ) / 8192) := by
  exact scale_generalised (x := (1 : ℝ) / 6) (ρ := (1 : ℝ) / 2 + (21 : ℝ) / 40 - 1 / 6)
    (μ := (21 : ℝ) / 40) N1 M0 A0 S0 D1 G0 (by norm_num) (by norm_num) aCap prodCap mCap gCap

/-- The two exponents of `scale_far_example` are below `1` (pure arithmetic). -/
theorem scale_far_example_exponents :
    ((1 : ℝ) / 2 + 21 / 40 - 1 / 6 + ((1 : ℝ) / 6) / 2 + 17 / 8192) < 1 ∧
    ((1 : ℝ) / 6 + 17 / 4096 + (1 / 2 + 21 / 40 - 1 / 6) / 2 + 3 * (21 / 40 : ℝ) / 4 +
      1 / 8192) < 1 := by
  constructor
  · norm_num [div_eq_mul_inv]
  · norm_num [div_eq_mul_inv]

#print axioms scale_generalised
#print axioms scale_short_left_recovered
#print axioms scale_far_example

end Wave3.B13

end
