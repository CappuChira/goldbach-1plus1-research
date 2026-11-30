import SignedSieve.Defs

/-!
# T3 — the M1′ adversarial flip: mean-square invisibility vs pointwise overshoot

The M1′ adversary (Wave 4A) negates the marker on the Goldbach primes `p ∈ (D, R]` of `n`.
Constructive part (proved in `Defs.lean`, valid for all `n` and all flip lists):

* `flipLam_natAbs`  — `|lam*_d| = |lam_d|`  (the marker is only re-signed);
* `flip_energy`     — `Σ_{d ≤ R} (lam*_d)² = Σ_{d ≤ R} lam_d²`  (the ℓ² energy is **exactly** invariant);
* `slot_flip`       — `w*(m) = w(m) − 2·Σ_{p ∈ F, p | m} lam_p`;
* `two_flip`        — `W*(n) = W(n) − 4·Σ_m u(m) w(n−m) + 4·Σ_m u(m) u(n−m)`.

Finite kernel `decide` witnesses:

* `m1prime_overshoot_mobius` — `W(22) = −1` becomes `W*(22) = 19` (flip set `{3, 5}`);
* `m1prime_l2_invisible_gpy1` — on the window of even `n ∈ [4, 48]` the mean of the shift is
  below `85%` of the mean weight (the L²-visible part);
* `m1prime_pointwise_overshoot_gpy1` — yet at `n = 16` the shift exceeds `200%` of the weight;
* `m1prime_ratio_gpy1` — pointwise / L² `> 2.38`.
-/

namespace SignedSieve

set_option maxRecDepth 2000000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1000000

/-- Even window `4 ≤ n ≤ 48`. -/
def winEven : List Nat := (List.range 49).filter (fun n => n >= 4 && n % 2 == 0)

/-- The shift `W*(n) − W(n)` of the GPY-1 marker flipped on the Goldbach primes of `n`. -/
def shiftG1 (n : Nat) : Int :=
  two (flipLam (goldbachFlip n 2 R) lamG1) R n - two lamG1 R n

/-- The flip set of `n = 22` is `{3, 5}` (the Goldbach primes of 22 inside `(2, 8]`). -/
theorem flip_set_22 : goldbachFlip 22 2 R = [3, 5] := by decide

/-- **Pointwise overshoot (Möbius marker)**: `W(22) = −1` becomes `W*(22) = 19`. -/
theorem m1prime_overshoot_mobius :
    two lamM R 22 = -1 ∧ two (flipLam [3, 5] lamM) R 22 = 19 := by
  decide

/-- The constructive two-slot flip identity, instantiated at `n = 22`, `F = {3, 5}`. -/
theorem m1prime_flip_formula :
    two (flipLam [3, 5] lamM) R 22
      = two lamM R 22
        - 4 * sumMap (fun m => flipU lamM 22 m [3, 5] * slotNZ lamM R 22 (22 - m)) (List.range 23)
        + 4 * sumMap (fun m => flipU lamM 22 m [3, 5] * flipU lamM 22 (22 - m) [3, 5]) (List.range 23) :=
  two_flip lamM R 22 (by decide) (by decide)

/-- …and its right-hand side is the number `19` (so the general identity reproduces the witness). -/
theorem m1prime_flip_formula_value :
    two lamM R 22
      - 4 * sumMap (fun m => flipU lamM 22 m [3, 5] * slotNZ lamM R 22 (22 - m)) (List.range 23)
      + 4 * sumMap (fun m => flipU lamM 22 m [3, 5] * flipU lamM 22 (22 - m) [3, 5]) (List.range 23) = 19 := by
  decide

/-- **ℓ² energy invariance** for the Möbius marker under the flip `{3, 5}` (constructive). -/
theorem m1prime_energy :
    sumMap (fun d => flipLam [3, 5] lamM d * flipLam [3, 5] lamM d) (List.range (R + 1))
      = sumMap (fun d => lamM d * lamM d) (List.range (R + 1)) :=
  flip_energy [3, 5] lamM R

/-- …and the common value is `6`. -/
theorem m1prime_energy_value :
    sumMap (fun d => lamM d * lamM d) (List.range (R + 1)) = 6 := by
  decide

/-- `|lam*_d| = |lam_d|` for every divisor `d` (constructive). -/
theorem m1prime_natAbs (d : Nat) : (flipLam [3, 5] lamM d).natAbs = (lamM d).natAbs :=
  flipLam_natAbs [3, 5] lamM d

/-- **Mean-square invisibility (GPY-1)**: on the even window the mean shift is `< 85%` of the
mean weight — `Σ shift · 100 < 85 · Σ W`. -/
theorem m1prime_l2_invisible_gpy1 :
    sumMap shiftG1 winEven * 100 < 85 * sumMap (fun n => two lamG1 R n) winEven := by
  decide

/-- **Pointwise overshoot (GPY-1)**: at `n = 16` the shift exceeds `200%` of the weight. -/
theorem m1prime_pointwise_overshoot_gpy1 :
    two (flipLam [3, 5] lamG1) R 16 - two lamG1 R 16 > 2 * two lamG1 R 16 := by
  decide

/-- **Pointwise / L² ratio `> 2.38`**: the overshoot at `n = 16` divided by the mean-square
overshoot. -/
theorem m1prime_ratio_gpy1 :
    (two (flipLam [3, 5] lamG1) R 16 - two lamG1 R 16)
        * sumMap (fun n => two lamG1 R n) winEven * 100
      > 238 * two lamG1 R 16 * sumMap shiftG1 winEven := by
  decide

/-- The overshoot is not an artefact of one `n`: the maximum of the shift over the window is
attained at `n = 46` and exceeds `1.8` times the weight there. -/
theorem m1prime_max_shift_gpy1 :
    10 * shiftG1 46 > 18 * two lamG1 R 46 ∧
    winEven.all (fun n => decide (shiftG1 n ≤ shiftG1 46)) = true := by
  decide

end SignedSieve
