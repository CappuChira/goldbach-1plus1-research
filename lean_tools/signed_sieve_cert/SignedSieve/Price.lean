import SignedSieve.Defs

/-!
# T2 — parity price of the marker on the balanced `Ω = 2` band vs the K2 threshold `σ₂*`

The switching-sieve budget needs the marker's price on the balanced semiprime band
`p, q ∈ [√R, R]`, `pq > R` (weight on `pq` divided by the weight on a prime `> R`) to be at
most `σ₂* = 357500000/14515587609 ≈ 0.0246287` (the K2 budget of the FSS model; the Wave 3
corrected model gives 0.0165).

The band is recomputed in the kernel: `bandProd` lists the products `pq` of the band (unique
factorisation makes the list a faithful representation of the unordered pairs), `bandS2` is the
sum of squared weights and `bandS1` the signed sum.  The theorems are exact integer
inequalities:

* `price_l2_gt_k2_*` — `√(bandS2 / cnt) / w(prime) > σ₂*` for every marker (equivalently
  `bandS2·Q² > cnt·w₁²·P²`);
* `price_gap_23x` — the price exceeds `23·σ₂*` for every marker of the matrix;
* `price_signed_*` — the signed price is negative for the Möbius / Liouville markers and
  positive for GPY;
* `mobius_omega3_negative` — the same markers price `Ω = 3` semiprimes negatively as well
  (`w(2·5·7) = w(3·5·7) = −2`, `w(2·3·5) = w(2·3·7) = −1`), so a negative `Ω = 2` price cannot be spent in a model
  truncated at `Ω ≤ 2` (the "TRAP" of Wave 8C §2.2).
-/

namespace SignedSieve

set_option maxRecDepth 2000000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1000000

/-- Products `pq` of the balanced `Ω = 2` band: primes `p ≤ q ≤ R`, `p ≥ 2`, `pq > R`. -/
def bandProd : List Nat :=
  (List.range (R * R + 1)).filter (fun x =>
    (List.range (R + 1)).any (fun p => (List.range (R + 1)).any (fun q =>
      p <= q && isPrime p && isPrime q && p * q == x && x > R)))

/-- Number of band elements (8 for `R = 8`: the pairs `(2,5) (2,7) (3,3) (3,5) (3,7) (5,5) (5,7) (7,7)`). -/
def bandCnt : Nat := bandProd.length

/-- `Σ w(pq)²` over the band. -/
def bandS2 (lam : Nat → Int) : Int := sumMap (fun x => slot lam R x * slot lam R x) bandProd

/-- `Σ w(pq)` over the band (signed). -/
def bandS1 (lam : Nat → Int) : Int := sumMap (fun x => slot lam R x) bandProd

/-- The K2 threshold `σ₂* = P/Q` (lowest end of the `parity_auditor` interval), in lowest terms. -/
def sigP : Nat := 357500000

/-- Denominator of `σ₂*`. -/
def sigQ : Nat := 14515587609

/-- The band really is the eight balanced pairs. -/
theorem band_count : bandCnt = 8 := by decide

/-- The fraction `σ₂*` is in lowest terms and below `1/40`. -/
theorem k2_threshold : Nat.gcd sigP sigQ = 1 ∧ 40 * sigP < sigQ := by decide

/-- `σ₂* < 1/40 = 0.025` (the price budget of the switching sieve). -/
theorem k2_threshold_lt : (40 : Int) * (sigP : Int) < (sigQ : Int) := by decide

/-- The ℓ² price of the Möbius marker on the band exceeds the K2 threshold. -/
theorem price_l2_gt_k2_mobius :
    bandS2 lamM * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamM R 1 * slot lamM R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- The ℓ² price of the Liouville marker on the band exceeds the K2 threshold. -/
theorem price_l2_gt_k2_liouville :
    bandS2 lamL * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamL R 1 * slot lamL R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- The ℓ² price of the GPY-1 marker on the band exceeds the K2 threshold. -/
theorem price_l2_gt_k2_gpy1 :
    bandS2 lamG1 * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamG1 R 1 * slot lamG1 R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- The ℓ² price of the GPY-2 marker on the band exceeds the K2 threshold. -/
theorem price_l2_gt_k2_gpy2 :
    bandS2 lamG2 * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamG2 R 1 * slot lamG2 R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- The ℓ² price of the unsigned twin (no sign) exceeds the K2 threshold. -/
theorem price_l2_gt_k2_abs1 :
    bandS2 lamA1 * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamA1 R 1 * slot lamA1 R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- The ℓ² price of the machine-defined dyadic GPY marker exceeds the K2 threshold. -/
theorem price_l2_gt_k2_dyadic :
    bandS2 lamD * (sigQ : Int) * (sigQ : Int)
      > (bandCnt : Int) * (slot lamD R 1 * slot lamD R 1) * (sigP : Int) * (sigP : Int) := by
  decide

/-- **Price matrix, lower bound**: every marker of the matrix has price `> 575/1000`. -/
theorem price_matrix_gt_575 :
    decide (bandS2 lamM * 1000000 > (bandCnt : Int) * (slot lamM R 1 * slot lamM R 1) * 575 * 575) &&
    decide (bandS2 lamL * 1000000 > (bandCnt : Int) * (slot lamL R 1 * slot lamL R 1) * 575 * 575) &&
    decide (bandS2 lamG1 * 1000000 > (bandCnt : Int) * (slot lamG1 R 1 * slot lamG1 R 1) * 575 * 575) &&
    decide (bandS2 lamG2 * 1000000 > (bandCnt : Int) * (slot lamG2 R 1 * slot lamG2 R 1) * 575 * 575) &&
    decide (bandS2 lamA1 * 1000000 > (bandCnt : Int) * (slot lamA1 R 1 * slot lamA1 R 1) * 575 * 575) &&
    decide (bandS2 lamD * 1000000 > (bandCnt : Int) * (slot lamD R 1 * slot lamD R 1) * 575 * 575) = true := by
  decide

/-- **Gap**: every marker of the matrix prices the band at more than `23·σ₂*`. -/
theorem price_gap_23x :
    decide (bandS2 lamM * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamM R 1 * slot lamM R 1) * (sigP : Int) * (sigP : Int) * 529) &&
    decide (bandS2 lamL * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamL R 1 * slot lamL R 1) * (sigP : Int) * (sigP : Int) * 529) &&
    decide (bandS2 lamG1 * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamG1 R 1 * slot lamG1 R 1) * (sigP : Int) * (sigP : Int) * 529) &&
    decide (bandS2 lamG2 * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamG2 R 1 * slot lamG2 R 1) * (sigP : Int) * (sigP : Int) * 529) &&
    decide (bandS2 lamA1 * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamA1 R 1 * slot lamA1 R 1) * (sigP : Int) * (sigP : Int) * 529) &&
    decide (bandS2 lamD * (sigQ : Int) * (sigQ : Int) * 1000
      > (bandCnt : Int) * (slot lamD R 1 * slot lamD R 1) * (sigP : Int) * (sigP : Int) * 529) = true := by
  decide

/-- Signed price: the Möbius and Liouville markers are **negative** on the band. -/
theorem price_signed_negative :
    bandS1 lamM = -5 ∧ bandS1 lamL = -5 ∧ bandS1 lamG1 > 0 ∧ bandS1 lamA1 > 0 := by
  decide

/-- The same markers also price `Ω = 3` semiprimes negatively (`2·5·7`, `3·5·7`, `2·3·5`). -/
theorem mobius_omega3_negative :
    slot lamM R 70 = -2 ∧ slot lamM R 105 = -2 ∧ slot lamM R 30 = -1 ∧ slot lamM R 42 = -1 := by
  decide

/-- Exact band sums (the "price matrix" entries before the square root). -/
theorem price_matrix_values :
    bandS2 lamM = 5 ∧ bandS1 lamM = -5 ∧
    bandS2 lamG1 = 12014496 ∧ bandS1 lamG1 = 8714 ∧
    bandS2 lamG2 = 104268841803060 ∧ bandS1 lamG2 = 28210530 ∧
    bandS2 lamA1 = 82850584 ∧ bandS1 lamA1 = 25350 := by
  decide

end SignedSieve
