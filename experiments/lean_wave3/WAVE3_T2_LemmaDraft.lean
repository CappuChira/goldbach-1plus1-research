import Mathlib

/-!
# Wave 3 / T2 -- central Goldbach exceptional set: lemma design

**STATUS: statement draft.**  `T2_L1` (the block lower bound) is proved in this
file.  Everything else is a *statement* with a `sorry` placeholder and is **not**
a proof; the file only checks that the designed statements type-check against
Mathlib and that the definitions match the goldbach-work source.

The design (see `research_hub/explorations/WAVE3_B13_AND_CENTRAL_ES.md` §3):

* `H n` is the central representation count of
  `goldbach-work/lean/Conjectures/Goldbach/BeaumontCentralGapDensity.lean:10714`
  (both primes in `[n/3, 2n/3]`).
* `T2_L1` : on a geometric block `[X r^j, X r^(j+1))` the central count dominates
  the Goldbach count with both summands in the *fixed* interval
  `I_j = [⌈X r^(j+1)/3⌉, ⌊2 X r^j/3⌋]` — elementary, no analytic input.
* `T2_L2` (hypothesis `MajorLower`): the major arcs of the block generating
  function give `≥ c X` for every even `n` in the block.
* `T2_L3` (hypothesis `MinorFourth`): the minor-arc fourth moment is
  `≤ U² · ∑ w²` (Bessel + Parseval, as in `AlmostAllExceptionDensity.lean`).
* `T2_L4` : assembly — the block exceptional set is `≤ U² ∑ w² / (c X)²`.
* `T2_target` : the power-saving statement for the central exceptional set.
-/

noncomputable section

open scoped BigOperators

namespace Wave3.T2

/-- Central representation count, verbatim from goldbach-work. -/
def H (n : ℕ) : ℕ :=
  ((Finset.range (n + 1)).filter
    (fun p => p.Prime ∧ p ≤ n ∧ (n - p).Prime ∧ n ≤ 3 * p ∧ 3 * p ≤ 2 * n)).card

/-- The summand interval of block `j` with ratio `r`. -/
def blockLo (X r j : ℕ) : ℕ := (X * r ^ (j + 1) + 2) / 3
def blockHi (X r j : ℕ) : ℕ := (2 * (X * r ^ j)) / 3

/-- **T2-L1 (proved).**  On the block, `H` dominates the number of Goldbach
representations with both summands in the fixed interval `I_j`. -/
theorem T2_L1 {X r j n : ℕ} (hr : 2 ≤ r) (hX : 0 < X)
    (hnlo : X * r ^ j ≤ n) (hnhi : n < X * r ^ (j + 1)) :
    ((Finset.Icc (blockLo X r j) (blockHi X r j)).filter
      (fun p => Nat.Prime p ∧ Nat.Prime (n - p))).card ≤ H n := by
  have hr0 : 0 < r := by omega
  -- membership of the block interval implies the central window conditions
  have key : ∀ p ∈ (Finset.Icc (blockLo X r j) (blockHi X r j)).filter
      (fun p => Nat.Prime p ∧ Nat.Prime (n - p)),
      p ∈ (Finset.range (n + 1)).filter
        (fun p => p.Prime ∧ p ≤ n ∧ (n - p).Prime ∧ n ≤ 3 * p ∧ 3 * p ≤ 2 * n) := by
    intro p hp
    have hp' := Finset.mem_filter.mp hp
    have hI := Finset.mem_Icc.mp hp'.1
    have hlo : blockLo X r j ≤ p := hI.1
    have hhi : p ≤ blockHi X r j := hI.2
    have h1 : n ≤ 3 * p := by
      have : 3 * blockLo X r j ≥ X * r ^ (j + 1) := by
        unfold blockLo
        omega
      omega
    have h2 : 3 * p ≤ 2 * n := by
      have hA : 3 * p ≤ 2 * (X * r ^ j) := by
        have hpt : p ≤ (2 * (X * r ^ j)) / 3 := hhi
        omega
      have hB : 2 * (X * r ^ j) ≤ 2 * n := by omega
      omega
    have h3 : p ≤ n := by
      have : 3 * p ≤ 2 * n := h2
      omega
    refine Finset.mem_filter.mpr ⟨?_, hp'.2.1, h3, hp'.2.2, h1, h2⟩
    exact Finset.mem_range.mpr (by omega)
  exact Finset.card_le_card key

/-- The block-restricted prime weight `w k = log k` for primes `k ∈ I_j`. -/
def blockWeight (X r j : ℕ) (k : ℕ) : ℝ :=
  if Nat.Prime k ∧ blockLo X r j ≤ k ∧ k ≤ blockHi X r j then Real.log (k : ℝ) else 0

/-- The block generating function. -/
def blockS (X r j : ℕ) (t : ℝ) : ℂ :=
  ∑ k ∈ Finset.range (2 * X + 1), (blockWeight X r j k : ℂ) *
    Complex.exp (((2 * Real.pi * (k : ℝ) * t : ℝ) : ℂ) * Complex.I)

/-- **T2-L2 (hypothesis).**  Major-arc lower bound on the block. -/
def MajorLower (X r j : ℕ) (A : Set ℝ) (c : ℝ) : Prop :=
  MeasurableSet A ∧ 0 < c ∧ ∀ n : ℕ, X * r ^ j ≤ n → n < X * r ^ (j + 1) → Even n →
    c * (X : ℝ) ≤ (∫ t in (0 : ℝ)..1,
      A.indicator (fun t => (blockS X r j t) ^ 2 *
        Complex.exp (((-(n : ℝ) * t * 2 * Real.pi : ℝ) : ℂ) * Complex.I)) t).re

/-- **T2-L3 (hypothesis).**  Minor-arc fourth moment (Bessel + Parseval). -/
def MinorFourth (X r j : ℕ) (A : Set ℝ) (U : ℝ) : Prop :=
  MeasurableSet A ∧ 0 ≤ U ∧ ∀ t ∈ Set.Icc (0 : ℝ) 1, t ∉ A → ‖blockS X r j t‖ ≤ U

/-- **T2-L4 (assembly, statement only).**  The block exceptional set is bounded
by `U² ∑ w² / (c X)²`.  The proof is a verbatim replay of
`Conjectures.Goldbach.AlmostAllExceptionDensity` with the weight `w` replaced by
`blockWeight` (its private lemmas `finiteParseval`, `maskedBessel`,
`minorFourthMoment`, `zero_from_pairs` are generic in the weight). -/
theorem T2_L4 {X r j : ℕ} (hr : 2 ≤ r) (hX : 2 ≤ X) {A : Set ℝ} {c U : ℝ}
    (hM : MajorLower X r j A c) (hm : MinorFourth X r j A U) :
    (((Finset.Ico (X * r ^ j) (X * r ^ (j + 1))).filter
      (fun n => Even n ∧ H n = 0)).card : ℝ) ≤
      U ^ 2 * (∑ k ∈ Finset.range (2 * X + 1), (blockWeight X r j k) ^ 2) / (c * (X : ℝ)) ^ 2 := by
  sorry

/-- **T2 target (statement only).**  Power saving for the central exceptional
set.  Best known unconditional exponents for the *full* exceptional set:
`δ = 0.28` (Pintz 2018, arXiv:1804.09084) and `7/10` (Zhao, arXiv:2511.05631). -/
theorem T2_target :
    ∃ δ C : ℝ, 0 < δ ∧ 0 < C ∧ ∀ X : ℕ, 2 ≤ X →
      (((Finset.Icc X (2 * X)).filter (fun n => Even n ∧ H n = 0)).card : ℝ) ≤
        C * (X : ℝ) ^ (1 - δ) := by
  sorry

end Wave3.T2

end
