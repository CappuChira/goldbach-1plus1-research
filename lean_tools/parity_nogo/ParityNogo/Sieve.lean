import ParityNogo.Arith

/-!
# ParityNogo.Sieve — the switching cone of the Wave 2B draft, zero Mathlib

Everything the Ω ≥ 2 barrier talks about is defined here:

* the shifted-prime sets `shiftedCoprimePrimes`, `sievedShifted`, the concrete
  penalty sets `divisibleSievedShifted`, `divisiblePairCofactorSieved`,
  `divisibleTripleCofactorSieved`, `divisibleSquareSieved`, `bTriples`,
  and the 1+1 target set `goodRepresentations1` / blind set
  `balancedSemiprimeShifted`;
* the strip index sets `stripCoprimePrimes`, `stripOrderedPairs`,
  `stripOrderedTriples`;
* the abstract penalty family `Fam`, the pointwise penalty sum and the
  switching balance of a `Cone` (the seven families `S1z, S1q, S2, S3, S4,
  SB, SSq` of the draft, packaged field by field).

The definitions mirror `k2/BuchstabSwitchingK2/Sieve/WeightedQuadraticSwitching.lean`
as it appears in the Wave 2B interface draft; `Finset` sums become `List` sums
and `ℚ` is the core `Rat`.
-/
namespace ParityNogo

theorem not_and_eq_true {b c : Bool} : !(b && c) = true ↔ ¬(b = true ∧ c = true) := by
  cases b <;> cases c <;> decide

theorem filter_subset_self {α : Type} (p : α → Bool) (l : List α) :
    l.filter p ⊆ l := by
  intro x hx
  rw [List.mem_filter] at hx
  exact hx.1

/-! ## Shifted primes and concrete sieve sets -/

/-- Odd/coprime primes `p < N` not dividing `N` (`shiftedCoprimePrimes`). -/
def shiftedCoprimePrimes (N : Nat) : List Nat :=
  (List.range N).filter (fun p => primeB p && decide (¬ p ∣ N))

/-- Shifted primes `p < N` whose shift `N - p` has no prime divisor `< z`. -/
def sievedShifted (N z : Nat) : List Nat :=
  (shiftedCoprimePrimes N).filter (fun p =>
    (List.range z).all (fun r => !(primeB r && decide (r ∣ N - p))))

/-- `p ∈ sievedShifted N z` with a prescribed divisor `q ∣ N - p`. -/
def divisibleSievedShifted (N z q : Nat) : List Nat :=
  (sievedShifted N z).filter (fun p => decide (q ∣ N - p))

/-- `p ∈ sievedShifted N z` with `q₁ ∣ N - p` and `q₂ ∣ (N - p) / q₁`. -/
def divisiblePairCofactorSieved (N z q₁ q₂ : Nat) : List Nat :=
  (sievedShifted N z).filter (fun p => decide (q₁ ∣ N - p) && decide (q₂ ∣ (N - p) / q₁))

/-- `p ∈ sievedShifted N z` with the cofactor chain `q₁, q₂, q₃`. -/
def divisibleTripleCofactorSieved (N z q₁ q₂ q₃ : Nat) : List Nat :=
  (sievedShifted N z).filter (fun p =>
    decide (q₁ ∣ N - p) && decide (q₂ ∣ (N - p) / q₁) && decide (q₃ ∣ ((N - p) / q₁) / q₂))

/-- `p ∈ sievedShifted N z` with `q ^ 2 ∣ N - p`. -/
def divisibleSquareSieved (N z q : Nat) : List Nat :=
  (sievedShifted N z).filter (fun p => decide (q ^ 2 ∣ N - p))

/-- The 1+1 target set: `p < N` prime with `Ω(N - p) ≤ 1`. -/
def goodRepresentations1 (N : Nat) : List Nat :=
  (List.range N).filter (fun p => primeB p && decide (omegaMult (N - p) ≤ 1))

/-- The blind set `U₂`: `p ∈ sievedShifted N z` with `Ω(N - p) = 2` and no
prime `< y` dividing `N - p` (balanced semiprimes). -/
def balancedSemiprimeShifted (N z y : Nat) : List Nat :=
  (sievedShifted N z).filter (fun p =>
    decide (omegaMult (N - p) = 2) &&
      (List.range y).all (fun r => !(primeB r && decide (r ∣ N - p))))

/-! ## Membership and duplicate-freeness -/

theorem nodup_shiftedCoprimePrimes (N : Nat) : (shiftedCoprimePrimes N).Nodup :=
  nodup_filter List.nodup_range

theorem nodup_sievedShifted (N z : Nat) : (sievedShifted N z).Nodup :=
  nodup_filter (nodup_shiftedCoprimePrimes N)

theorem nodup_goodRepresentations1 (N : Nat) : (goodRepresentations1 N).Nodup :=
  nodup_filter List.nodup_range

theorem nodup_balancedSemiprimeShifted (N z y : Nat) :
    (balancedSemiprimeShifted N z y).Nodup := nodup_filter (nodup_sievedShifted N z)

theorem mem_shiftedCoprimePrimes {N p : Nat} (h : p ∈ shiftedCoprimePrimes N) :
    p < N ∧ Prime p ∧ ¬ p ∣ N := by
  unfold shiftedCoprimePrimes at h
  rw [List.mem_filter] at h
  rcases h with ⟨hp, hq⟩
  rw [Bool.and_eq_true, decide_eq_true_iff] at hq
  exact ⟨List.mem_range.mp hp, prime_of_primeB hq.1, hq.2⟩

theorem mem_sievedShifted {N z p : Nat} (h : p ∈ sievedShifted N z) :
    p ∈ shiftedCoprimePrimes N ∧ ∀ r ∈ List.range z, Prime r → ¬ r ∣ N - p := by
  unfold sievedShifted at h
  rw [List.mem_filter] at h
  rcases h with ⟨hp, hall⟩
  rw [List.all_eq_true] at hall
  refine ⟨hp, ?_⟩
  intro r hr hpr hdv
  exact not_and_eq_true.mp (hall r hr)
    ⟨(primeB_iff r).mpr hpr, decide_eq_true_iff.mpr hdv⟩

theorem mem_sievedShifted' {N z p : Nat} (h : p ∈ sievedShifted N z) :
    p < N ∧ Prime p ∧ ¬ p ∣ N ∧ ∀ r ∈ List.range z, Prime r → ¬ r ∣ N - p := by
  rcases mem_sievedShifted h with ⟨hsc, hrough⟩
  rcases mem_shiftedCoprimePrimes hsc with ⟨hlt, hpr, hnd⟩
  exact ⟨hlt, hpr, hnd, hrough⟩

theorem sievedShifted_mono {N z z' : Nat} (h : z ≤ z') :
    sievedShifted N z' ⊆ sievedShifted N z := by
  intro p hp
  rcases mem_sievedShifted hp with ⟨hsc, hrough⟩
  unfold sievedShifted
  rw [List.mem_filter, List.all_eq_true]
  refine ⟨hsc, ?_⟩
  intro r hr
  refine not_and_eq_true.mpr (fun ⟨h1, h2⟩ => ?_)
  have hrlt : r < z := List.mem_range.mp hr
  have hrz : r ∈ List.range z' := List.mem_range.mpr (by omega)
  exact hrough r hrz ((primeB_iff r).mp h1) (decide_eq_true_iff.mp h2)

theorem sievedShifted_subset_shiftedCoprimePrimes (N z : Nat) :
    sievedShifted N z ⊆ shiftedCoprimePrimes N := filter_subset_self _ _

theorem divisibleSievedShifted_subset (N z q : Nat) :
    divisibleSievedShifted N z q ⊆ sievedShifted N z := filter_subset_self _ _

theorem divisiblePairCofactorSieved_subset (N z q₁ q₂ : Nat) :
    divisiblePairCofactorSieved N z q₁ q₂ ⊆ sievedShifted N z := filter_subset_self _ _

theorem divisibleTripleCofactorSieved_subset (N z q₁ q₂ q₃ : Nat) :
    divisibleTripleCofactorSieved N z q₁ q₂ q₃ ⊆ sievedShifted N z := filter_subset_self _ _

theorem divisibleSquareSieved_subset (N z q : Nat) :
    divisibleSquareSieved N z q ⊆ sievedShifted N z := filter_subset_self _ _

theorem nodup_divisibleSievedShifted (N z q : Nat) :
    (divisibleSievedShifted N z q).Nodup := nodup_filter (nodup_sievedShifted N z)

theorem nodup_divisiblePairCofactorSieved (N z q₁ q₂ : Nat) :
    (divisiblePairCofactorSieved N z q₁ q₂).Nodup := nodup_filter (nodup_sievedShifted N z)

theorem nodup_divisibleTripleCofactorSieved (N z q₁ q₂ q₃ : Nat) :
    (divisibleTripleCofactorSieved N z q₁ q₂ q₃).Nodup := nodup_filter (nodup_sievedShifted N z)

theorem nodup_divisibleSquareSieved (N z q : Nat) :
    (divisibleSquareSieved N z q).Nodup := nodup_filter (nodup_sievedShifted N z)

theorem mem_divisibleSievedShifted {N z q p : Nat} (h : p ∈ divisibleSievedShifted N z q) :
    p ∈ sievedShifted N z ∧ q ∣ N - p := by
  unfold divisibleSievedShifted at h
  rw [List.mem_filter, decide_eq_true_iff] at h
  exact h

theorem mem_divisiblePairCofactorSieved {N z q₁ q₂ p : Nat}
    (h : p ∈ divisiblePairCofactorSieved N z q₁ q₂) :
    p ∈ sievedShifted N z ∧ q₁ ∣ N - p ∧ q₂ ∣ (N - p) / q₁ := by
  unfold divisiblePairCofactorSieved at h
  rw [List.mem_filter, Bool.and_eq_true, decide_eq_true_iff, decide_eq_true_iff] at h
  exact h

theorem mem_divisibleTripleCofactorSieved {N z q₁ q₂ q₃ p : Nat}
    (h : p ∈ divisibleTripleCofactorSieved N z q₁ q₂ q₃) :
    p ∈ sievedShifted N z ∧ q₁ ∣ N - p ∧ q₂ ∣ (N - p) / q₁ ∧ q₃ ∣ ((N - p) / q₁) / q₂ := by
  unfold divisibleTripleCofactorSieved at h
  rw [List.mem_filter, Bool.and_eq_true, Bool.and_eq_true, decide_eq_true_iff,
    decide_eq_true_iff, decide_eq_true_iff] at h
  exact ⟨h.1, h.2.1.1, h.2.1.2, h.2.2⟩

theorem mem_divisibleSquareSieved {N z q p : Nat} (h : p ∈ divisibleSquareSieved N z q) :
    p ∈ sievedShifted N z ∧ q ^ 2 ∣ N - p := by
  unfold divisibleSquareSieved at h
  rw [List.mem_filter, decide_eq_true_iff] at h
  exact h

theorem mem_goodRepresentations1 {N p : Nat} (h : p ∈ goodRepresentations1 N) :
    p < N ∧ Prime p ∧ omegaMult (N - p) ≤ 1 := by
  unfold goodRepresentations1 at h
  rw [List.mem_filter, Bool.and_eq_true, decide_eq_true_iff] at h
  exact ⟨List.mem_range.mp h.1, prime_of_primeB h.2.1, h.2.2⟩

theorem mem_balancedSemiprimeShifted {N z y p : Nat}
    (h : p ∈ balancedSemiprimeShifted N z y) :
    p ∈ sievedShifted N z ∧ omegaMult (N - p) = 2 ∧
      ∀ r ∈ List.range y, Prime r → ¬ r ∣ N - p := by
  unfold balancedSemiprimeShifted at h
  rw [List.mem_filter, Bool.and_eq_true, decide_eq_true_iff, List.all_eq_true] at h
  refine ⟨h.1, h.2.1, ?_⟩
  intro r hr hpr hdv
  exact not_and_eq_true.mp (h.2.2 r hr)
    ⟨(primeB_iff r).mpr hpr, decide_eq_true_iff.mpr hdv⟩

theorem balancedSemiprime_subset_sieved (N z y : Nat) :
    balancedSemiprimeShifted N z y ⊆ sievedShifted N z := filter_subset_self _ _

/-! ## Strips -/

/-- Primes `q ∈ [a, b)` coprime to `N` (`stripCoprimePrimes`). -/
def stripCoprimePrimes (N a b : Nat) : List Nat :=
  (List.range N).filter (fun q => decide (a ≤ q) && decide (q < b) && primeB q && decide (¬ q ∣ N))

theorem mem_stripCoprimePrimes {N a b q : Nat} (h : q ∈ stripCoprimePrimes N a b) :
    a ≤ q ∧ q < b ∧ Prime q ∧ ¬ q ∣ N := by
  unfold stripCoprimePrimes at h
  rw [List.mem_filter, Bool.and_eq_true, Bool.and_eq_true, Bool.and_eq_true,
    decide_eq_true_iff, decide_eq_true_iff, decide_eq_true_iff] at h
  exact ⟨h.2.1.1.1, h.2.1.1.2, prime_of_primeB h.2.1.2, h.2.2⟩

/-- Ordered pairs `(q₁, q₂)` with `q₁` in strip `i`, `q₂` in strip `j`, `q₁ ≤ q₂`. -/
def stripOrderedPairs (N : Nat) (q₀ q₁ : Nat → Nat) (i j : Nat) : List (Nat × Nat) :=
  (stripCoprimePrimes N (q₀ i) (q₁ i)).flatMap (fun t1 =>
    ((stripCoprimePrimes N (q₀ j) (q₁ j)).filter (fun t2 => decide (t1 ≤ t2))).map
      (fun t2 => (t1, t2)))

/-- Ordered triples `(t₁, t₂, t₃)` with `t₁ ≤ t₂ ≤ t₃` in strips `a, b, c`. -/
def stripOrderedTriples (N : Nat) (q₀ q₁ : Nat → Nat) (a b c : Nat) : List (Nat × Nat × Nat) :=
  (stripCoprimePrimes N (q₀ a) (q₁ a)).flatMap (fun t1 =>
    ((stripCoprimePrimes N (q₀ b) (q₁ b)).filter (fun t2 => decide (t1 ≤ t2))).flatMap (fun t2 =>
      ((stripCoprimePrimes N (q₀ c) (q₁ c)).filter (fun t3 => decide (t2 ≤ t3))).map
        (fun t3 => (t1, t2, t3))))

theorem mem_stripOrderedPairs {N : Nat} {q₀ q₁ : Nat → Nat} {i j : Nat} {pr : Nat × Nat}
    (h : pr ∈ stripOrderedPairs N q₀ q₁ i j) :
    pr.1 ∈ stripCoprimePrimes N (q₀ i) (q₁ i) ∧
      pr.2 ∈ stripCoprimePrimes N (q₀ j) (q₁ j) ∧ pr.1 ≤ pr.2 := by
  unfold stripOrderedPairs at h
  rw [List.mem_flatMap] at h
  rcases h with ⟨t1, ht1, hmap⟩
  rw [List.mem_map] at hmap
  rcases hmap with ⟨t2, ht2, heq⟩
  rw [List.mem_filter, decide_eq_true_iff] at ht2
  cases heq
  exact ⟨ht1, ht2.1, ht2.2⟩

theorem mem_stripOrderedTriples {N : Nat} {q₀ q₁ : Nat → Nat} {a b c : Nat}
    {tr : Nat × Nat × Nat} (h : tr ∈ stripOrderedTriples N q₀ q₁ a b c) :
    tr.1 ∈ stripCoprimePrimes N (q₀ a) (q₁ a) ∧
      tr.2.1 ∈ stripCoprimePrimes N (q₀ b) (q₁ b) ∧
      tr.2.2 ∈ stripCoprimePrimes N (q₀ c) (q₁ c) ∧ tr.1 ≤ tr.2.1 ∧ tr.2.1 ≤ tr.2.2 := by
  unfold stripOrderedTriples at h
  rw [List.mem_flatMap] at h
  rcases h with ⟨t1, ht1, hrest⟩
  rw [List.mem_flatMap] at hrest
  rcases hrest with ⟨t2, ht2, hmap⟩
  rw [List.mem_map] at hmap
  rcases hmap with ⟨t3, ht3, heq⟩
  rw [List.mem_filter, decide_eq_true_iff] at ht2 ht3
  cases heq
  exact ⟨ht1, ht2.1, ht3.1, ht2.2, ht3.2⟩

/-! ## Index lists -/

/-- `{(i, j) : i < j < k}` (`Finset.range k ×ˢ Ico i k`). -/
def idxPairs (k : Nat) : List (Nat × Nat) :=
  (List.range k).flatMap (fun i =>
    ((List.range k).filter (fun j => decide (i < j))).map (fun j => (i, j)))

/-- `{(a, b, c) : a < b < c < k}`. -/
def idxTriples (k : Nat) : List (Nat × Nat × Nat) :=
  (List.range k).flatMap (fun a =>
    ((List.range k).filter (fun b => decide (a < b))).flatMap (fun b =>
      ((List.range k).filter (fun c => decide (b < c))).map (fun c => (a, b, c))))

/-! ## Penalty families -/

/-- One penalty family of the switching cone: a list of indices, each with a
weight `w i`, a strip of divisor tuples and, for every tuple, a set of shifted
primes that the tuple hits. -/
structure Fam (ι κ : Type) where
  idx : List ι
  strip : ι → List κ
  w : ι → Rat
  S : ι → κ → List Nat

/-- Pointwise penalty of `p`: how many times (weighted) `p` is hit. -/
def pen {ι κ : Type} (F : Fam ι κ) (p : Nat) : Rat :=
  sumMap F.idx (fun i => F.w i * sumMap (F.strip i) (fun q => if p ∈ F.S i q then 1 else 0))

/-- Total penalty mass of the family against the weight `ν`. -/
def famSum {ι κ : Type} (F : Fam ι κ) (ν : Nat → Rat) : Rat :=
  sumMap F.idx (fun i => F.w i * sumMap (F.strip i) (fun q => sumMap (F.S i q) ν))

/-- The family mass is the `ν`-weighted pointwise penalty summed over the
universe `U` (the `sum_eq_sum_range_ite` / `Finset.sum_comm` step). -/
theorem famSum_eq {ι κ : Type} (F : Fam ι κ) (ν : Nat → Rat) (U : List Nat)
    (hU : U.Nodup) (hS : ∀ i q, (F.S i q).Nodup) (hsub : ∀ i q, F.S i q ⊆ U) :
    famSum F ν = sumMap U (fun p => ν p * pen F p) := by
  calc famSum F ν
      = sumMap F.idx (fun i => sumMap (F.strip i)
          (fun q => F.w i * sumMap (F.S i q) ν)) := by
        unfold famSum
        refine sumMap_congr (fun i _ => ?_)
        rw [mul_sumMap]
    _ = sumMap F.idx (fun i => sumMap (F.strip i)
          (fun q => sumMap U (fun p => ν p * (F.w i * (if p ∈ F.S i q then 1 else 0))))) := by
        refine sumMap_congr (fun i _ => sumMap_congr (fun q _ => ?_))
        rw [indicator_sumMap (hS i q) hU (hsub i q), mul_sumMap]
        refine sumMap_congr (fun p _ => ?_)
        by_cases hp : p ∈ F.S i q <;> simp [hp] <;> grind
    _ = sumMap U (fun p => sumMap F.idx (fun i => sumMap (F.strip i)
          (fun q => ν p * (F.w i * (if p ∈ F.S i q then 1 else 0))))) :=
        (fubini3 U F.idx F.strip _).symm
    _ = sumMap U (fun p => ν p * pen F p) := by
        refine sumMap_congr (fun p _ => ?_)
        unfold pen
        rw [mul_sumMap]
        refine sumMap_congr (fun i _ => ?_)
        rw [mul_sumMap, mul_sumMap]

/-! ## Signed combinations of pointwise penalties -/

/-- `linComb L p = 1 - (signed sum of the penalties in L)`; a `true` flag means
the family enters the balance with a `+` sign. -/
def linComb : List (Bool × (Nat → Rat)) → (Nat → Rat)
  | [] => fun _ => 1
  | (s, f) :: L => fun p => linComb L p + (if s then f p else -f p)

theorem sumMap_neg {α : Type} (l : List α) (f : α → Rat) :
    sumMap l (fun a => -f a) = -(sumMap l f) := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil]; grind
  | cons a l ih => rw [sumMap_cons, sumMap_cons, ih]; grind

theorem sumMap_linComb (U : List Nat) (ν : Nat → Rat) (L : List (Bool × (Nat → Rat))) :
    sumMap U (fun p => ν p * linComb L p) = sumMap U ν +
      sumMap L (fun sf =>
        if sf.1 then sumMap U (fun p => ν p * sf.2 p) else -(sumMap U (fun p => ν p * sf.2 p))) := by
  induction L with
  | nil =>
    rw [linComb, sumMap_nil]
    have h1 : sumMap U (fun p => ν p * (fun _ => (1 : Rat)) p) = sumMap U ν :=
      sumMap_congr (fun p _ => Rat.mul_one (ν p))
    rw [h1]; grind
  | cons sf L' ih =>
    rcases sf with ⟨s, f⟩
    rw [linComb, sumMap_cons]
    have hsplit : sumMap U (fun p => ν p * (linComb L' p + (if s then f p else -f p)))
        = sumMap U (fun p => ν p * linComb L' p)
          + sumMap U (fun p => ν p * (if s then f p else -f p)) := by
      rw [← sumMap_add_distrib]
      refine sumMap_congr (fun p _ => ?_)
      grind
    rw [hsplit, ih]
    cases s with
    | false =>
      have hneg : sumMap U (fun p => ν p * -f p) = -(sumMap U (fun p => ν p * f p)) := by
        rw [← sumMap_neg]
        refine sumMap_congr (fun p _ => ?_)
        grind
      simp only [Bool.false_eq_true, ↓reduceIte]
      rw [hneg]
      grind
    | true =>
      simp only [↓reduceIte]
      grind

theorem pen_eq_zero_of_forall_not_mem {ι κ : Type} (F : Fam ι κ) (p : Nat)
    (h : ∀ i ∈ F.idx, ∀ q ∈ F.strip i, p ∉ F.S i q) : pen F p = 0 := by
  unfold pen
  refine sumMap_eq_zero (fun i hi => ?_)
  rw [sumMap_eq_zero (fun q hq => ?_), Rat.mul_zero]
  have hn := h i hi q hq
  simp [hn]

theorem pen_nonneg {ι κ : Type} (F : Fam ι κ) (p : Nat) (hw : ∀ i, 0 ≤ F.w i) :
    0 ≤ pen F p := by
  unfold pen
  refine sumMap_nonneg (fun i _ => ?_)
  refine Rat.mul_nonneg (hw i) ?_
  refine sumMap_nonneg (fun q _ => ?_)
  by_cases h : p ∈ F.S i q <;> simp [h, rat_zero_le_one, Rat.le_refl]

/-! ## Signed families and the generic Ω ≥ 2 barrier -/

/-- A penalty family together with its sign in the balance. -/
structure SignedFam where
  plus : Bool
  ι : Type
  κ : Type
  F : Fam ι κ

/-- Balance of a list of signed families over the universe `U`. -/
def signedBalance (U : List Nat) (L : List SignedFam) (ν : Nat → Rat) : Rat :=
  sumMap U ν + sumMap L (fun sf => if sf.plus then famSum sf.F ν else -(famSum sf.F ν))

/-- Pointwise penalty of a list of signed families. -/
def signedPenalty (L : List SignedFam) (p : Nat) : Rat :=
  1 - linComb (L.map (fun sf => (sf.plus, pen sf.F))) p

theorem linComb_append (A B : List (Bool × (Nat → Rat))) (p : Nat) :
    linComb (A ++ B) p = linComb A p + (linComb B p - 1) := by
  induction A with
  | nil =>
    rw [List.nil_append]
    simp only [linComb]
    grind
  | cons sf A' ih =>
    rw [List.cons_append, linComb]
    dsimp only
    rw [ih, linComb]
    grind

theorem signedBalance_eq_linComb (U : List Nat) (L : List SignedFam) (ν : Nat → Rat)
    (hU : U.Nodup) (hS : ∀ sf ∈ L, ∀ i q, sf.F.S i q ⊆ U ∧ (sf.F.S i q).Nodup) :
    signedBalance U L ν
      = sumMap U (fun p => ν p * linComb (L.map (fun sf => (sf.plus, pen sf.F))) p) := by
  unfold signedBalance
  have hfam : ∀ sf ∈ L, famSum sf.F ν = sumMap U (fun p => ν p * pen sf.F p) := by
    intro sf hsf
    exact famSum_eq sf.F ν U hU (fun i q => (hS sf hsf i q).2) (fun i q => (hS sf hsf i q).1)
  rw [sumMap_congr (l := L)
      (f := fun sf => if sf.plus then famSum sf.F ν else -(famSum sf.F ν))
      (g := fun sf => if sf.plus then sumMap U (fun p => ν p * pen sf.F p)
        else -(sumMap U (fun p => ν p * pen sf.F p)))
      (fun sf hsf => by rw [hfam sf hsf])]
  have hmap : sumMap L (fun sf => if sf.plus then sumMap U (fun p => ν p * pen sf.F p)
        else -(sumMap U (fun p => ν p * pen sf.F p)))
      = sumMap (L.map (fun sf => (sf.plus, pen sf.F)))
          (fun sf => if sf.1 then sumMap U (fun p => ν p * sf.2 p)
            else -(sumMap U (fun p => ν p * sf.2 p))) := by
    rw [sumMap_map]
  rw [hmap]
  exact (sumMap_linComb U ν (L.map (fun sf => (sf.plus, pen sf.F)))).symm

theorem sumMap_ite_filter (U : List Nat) (P : Nat → Prop) [DecidablePred P] (ν : Nat → Rat) :
    sumMap U (fun p => if P p then ν p else 0) = sumMap (U.filter (fun p => decide (P p))) ν := by
  induction U with
  | nil => rfl
  | cons a U' ih =>
    rw [sumMap_cons, ih, List.filter_cons]
    by_cases h : P a <;> simp [h, sumMap_cons, Rat.zero_add]

theorem mul_linComb_le_ite (L : List SignedFam) (N : Nat) (ν : Nat → Rat) (p : Nat)
    (hν : 0 ≤ ν p)
    (hgood : omegaMult (N - p) ≤ 1 → 0 < ν p → 0 ≤ signedPenalty L p)
    (hbad : ¬ omegaMult (N - p) ≤ 1 → 0 < ν p → 1 ≤ signedPenalty L p) :
    ν p * linComb (L.map (fun sf => (sf.plus, pen sf.F))) p ≤
      if omegaMult (N - p) ≤ 1 then ν p else 0 := by
  by_cases h0 : ν p = 0
  · simp [h0, Rat.zero_mul]
  · have hpos : 0 < ν p := Rat.lt_of_le_of_ne hν (Ne.symm h0)
    have hpen : signedPenalty L p = 1 - linComb (L.map (fun sf => (sf.plus, pen sf.F))) p := rfl
    by_cases hg : omegaMult (N - p) ≤ 1
    · have h1 : 0 ≤ 1 - linComb (L.map (fun sf => (sf.plus, pen sf.F))) p := by
        rw [← hpen]; exact hgood hg hpos
      have hle : linComb (L.map (fun sf => (sf.plus, pen sf.F))) p ≤ 1 :=
        (Rat.le_iff_sub_nonneg _ _).mpr h1
      have hm := Rat.mul_le_mul_of_nonneg_left hle (Rat.le_of_lt hpos)
      rw [Rat.mul_one] at hm
      simp [hg]
      exact hm
    · have h1 : 1 ≤ 1 - linComb (L.map (fun sf => (sf.plus, pen sf.F))) p := by
        rw [← hpen]; exact hbad hg hpos
      have hle : linComb (L.map (fun sf => (sf.plus, pen sf.F))) p ≤ 0 := by grind
      have hm := Rat.mul_le_mul_of_nonneg_left hle (Rat.le_of_lt hpos)
      rw [Rat.mul_zero] at hm
      simp [hg]
      exact hm

/-- The generic Ω ≥ 2 barrier: if every good `p` has non-negative penalty and
every bad `p` (with `ν p > 0`) has penalty `≥ 1`, the balance is bounded by the
`ν`-mass of the 1+1 target set. -/
theorem signedBalance_le_sum_good (U : List Nat) (N : Nat) (L : List SignedFam) (ν : Nat → Rat)
    (hU : U.Nodup) (hUsub : U ⊆ shiftedCoprimePrimes N) (hν : ∀ n, 0 ≤ ν n)
    (hS : ∀ sf ∈ L, ∀ i q, sf.F.S i q ⊆ U ∧ (sf.F.S i q).Nodup)
    (hgood : ∀ p ∈ U, omegaMult (N - p) ≤ 1 → 0 < ν p → 0 ≤ signedPenalty L p)
    (hbad : ∀ p ∈ U, ¬ omegaMult (N - p) ≤ 1 → 0 < ν p → 1 ≤ signedPenalty L p) :
    signedBalance U L ν ≤ sumMap (goodRepresentations1 N) ν := by
  rw [signedBalance_eq_linComb U L ν hU hS]
  calc sumMap U (fun p => ν p * linComb (L.map (fun sf => (sf.plus, pen sf.F))) p)
      ≤ sumMap U (fun p => if omegaMult (N - p) ≤ 1 then ν p else 0) := by
        refine sumMap_le_sumMap (fun p hp => ?_)
        exact mul_linComb_le_ite L N ν p (hν p) (hgood p hp) (hbad p hp)
    _ = sumMap (U.filter (fun p => decide (omegaMult (N - p) ≤ 1))) ν :=
        sumMap_ite_filter U (fun p => omegaMult (N - p) ≤ 1) ν
    _ ≤ sumMap (goodRepresentations1 N) ν := by
        have hsub : U.filter (fun p => decide (omegaMult (N - p) ≤ 1)) ⊆ goodRepresentations1 N := by
          intro p hp
          rw [List.mem_filter, decide_eq_true_iff] at hp
          rcases mem_shiftedCoprimePrimes (hUsub hp.1) with ⟨hlt, hpr, hnd⟩
          unfold goodRepresentations1
          rw [List.mem_filter, Bool.and_eq_true, decide_eq_true_iff]
          exact ⟨List.mem_range.mpr hlt, (primeB_iff p).mpr hpr, hp.2⟩
        rw [indicator_sumMap (nodup_filter hU) (nodup_goodRepresentations1 N) hsub]
        refine sumMap_le_sumMap (fun p _ => ?_)
        by_cases hp : p ∈ U.filter (fun p => decide (omegaMult (N - p) ≤ 1))
        · simp [hp]
        · simp [hp, hν p]

/-! ## The abstract switching cone -/

/-- The abstract quadratic switching cone of the draft: seven penalty
families over `sievedShifted N z`. -/
structure Cone where
  N : Nat
  z : Nat
  k : Nat
  q₀ : Nat → Nat
  q₁ : Nat → Nat
  w1z : Nat → Rat
  w1q : Nat → Rat
  S1z : Nat → Nat → List Nat
  S1q : Nat → Nat → List Nat
  w2 : Nat → Nat → Rat
  S2 : Nat → Nat → Nat → Nat → List Nat
  w3 : Nat → Nat → Nat → Rat
  S3 : Nat → Nat → Nat → Nat → Nat → Nat → List Nat
  w4 : Nat → Nat → Nat → Rat
  S4 : Nat → Nat → Nat → Nat → Nat → Nat → List Nat
  wB : Nat → Nat → Nat → Rat
  SB : Nat → Nat → Nat → List Nat
  wSq : Nat → Rat
  SSq : Nat → Nat → List Nat

namespace Cone

/-- The sieved universe of the cone. -/
def U (C : Cone) : List Nat := sievedShifted C.N C.z

def fam1z (C : Cone) : Fam Nat Nat :=
  { idx := List.range C.k
    strip := fun i => stripCoprimePrimes C.N (C.q₀ i) (C.q₁ i)
    w := C.w1z
    S := C.S1z }

def fam1q (C : Cone) : Fam Nat Nat :=
  { idx := List.range C.k
    strip := fun i => stripCoprimePrimes C.N (C.q₀ i) (C.q₁ i)
    w := C.w1q
    S := C.S1q }

def fam2 (C : Cone) : Fam (Nat × Nat) (Nat × Nat) :=
  { idx := idxPairs C.k
    strip := fun ij => stripOrderedPairs C.N C.q₀ C.q₁ ij.1 ij.2
    w := fun ij => C.w2 ij.1 ij.2
    S := fun ij pr => C.S2 ij.1 ij.2 pr.1 pr.2 }

def fam3 (C : Cone) : Fam (Nat × Nat × Nat) (Nat × Nat × Nat) :=
  { idx := idxTriples C.k
    strip := fun t => stripOrderedTriples C.N C.q₀ C.q₁ t.1 t.2.1 t.2.2
    w := fun t => C.w3 t.1 t.2.1 t.2.2
    S := fun t tr => C.S3 t.1 t.2.1 t.2.2 tr.1 tr.2.1 tr.2.2 }

def fam4 (C : Cone) : Fam (Nat × Nat × Nat) (Nat × Nat × Nat) :=
  { idx := idxTriples C.k
    strip := fun t => stripOrderedTriples C.N C.q₀ C.q₁ t.1 t.2.1 t.2.2
    w := fun t => C.w4 t.1 t.2.1 t.2.2
    S := fun t tr => C.S4 t.1 t.2.1 t.2.2 tr.1 tr.2.1 tr.2.2 }

def famB (C : Cone) : Fam (Nat × Nat × Nat) Nat :=
  { idx := idxTriples (C.k + 1)
    strip := fun _ => [0]
    w := fun t => C.wB t.1 t.2.1 t.2.2
    S := fun t _ => C.SB t.1 t.2.1 t.2.2 }

def famSq (C : Cone) : Fam Nat Nat :=
  { idx := List.range C.k
    strip := fun i => stripCoprimePrimes C.N (C.q₀ i) (C.q₁ i)
    w := C.wSq
    S := C.SSq }

/-- The seven families with their signs in the balance. -/
def signedFams (C : Cone) : List SignedFam :=
  [{ plus := false, ι := Nat, κ := Nat, F := C.fam1z },
   { plus := false, ι := Nat, κ := Nat, F := C.fam1q },
   { plus := true, ι := Nat × Nat, κ := Nat × Nat, F := C.fam2 },
   { plus := false, ι := Nat × Nat × Nat, κ := Nat × Nat × Nat, F := C.fam3 },
   { plus := true, ι := Nat × Nat × Nat, κ := Nat × Nat × Nat, F := C.fam4 },
   { plus := false, ι := Nat × Nat × Nat, κ := Nat, F := C.famB },
   { plus := false, ι := Nat, κ := Nat, F := C.famSq }]

/-- The seven families with their signs in the balance. -/
def penaltyTerms (C : Cone) : List (Bool × (Nat → Rat)) :=
  C.signedFams.map (fun sf => (sf.plus, pen sf.F))

/-- `pointwisePenaltySum` of the draft. -/
def penalty (C : Cone) (p : Nat) : Rat := 1 - linComb C.penaltyTerms p

/-- The abstract quadratic switching balance of the draft. -/
def balance (C : Cone) (ν : Nat → Rat) : Rat :=
  sumMap C.U ν
    - famSum C.fam1z ν - famSum C.fam1q ν
    + famSum C.fam2 ν - famSum C.fam3 ν + famSum C.fam4 ν
    - famSum C.famB ν - famSum C.famSq ν

theorem balance_eq_signedBalance (C : Cone) (ν : Nat → Rat) :
    C.balance ν = signedBalance C.U C.signedFams ν := by
  unfold balance signedBalance signedFams
  simp only [sumMap_cons, sumMap_nil, Bool.false_eq_true, ↓reduceIte]
  grind

theorem penalty_eq_signedPenalty (C : Cone) (p : Nat) :
    C.penalty p = signedPenalty C.signedFams p := rfl

theorem signedFams_subset (C : Cone)
    (hS1z : ∀ i q, C.S1z i q ⊆ C.U ∧ (C.S1z i q).Nodup)
    (hS1q : ∀ i q, C.S1q i q ⊆ C.U ∧ (C.S1q i q).Nodup)
    (hS2 : ∀ i j q₁ q₂, C.S2 i j q₁ q₂ ⊆ C.U ∧ (C.S2 i j q₁ q₂).Nodup)
    (hS3 : ∀ a b c q₁ q₂ q₃, C.S3 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S3 a b c q₁ q₂ q₃).Nodup)
    (hS4 : ∀ a b c q₁ q₂ q₃, C.S4 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S4 a b c q₁ q₂ q₃).Nodup)
    (hSB : ∀ a b c, C.SB a b c ⊆ C.U ∧ (C.SB a b c).Nodup)
    (hSSq : ∀ i q, C.SSq i q ⊆ C.U ∧ (C.SSq i q).Nodup) :
    ∀ sf ∈ C.signedFams, ∀ i q, sf.F.S i q ⊆ C.U ∧ (sf.F.S i q).Nodup := by
  intro sf hsf i q
  simp only [signedFams, List.mem_cons, List.not_mem_nil, or_false] at hsf
  rcases hsf with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> dsimp only
  · exact hS1z i q
  · exact hS1q i q
  · exact hS2 i.1 i.2 q.1 q.2
  · exact hS3 i.1 i.2.1 i.2.2 q.1 q.2.1 q.2.2
  · exact hS4 i.1 i.2.1 i.2.2 q.1 q.2.1 q.2.2
  · exact hSB i.1 i.2.1 i.2.2
  · exact hSSq i q

theorem penalty_eq (C : Cone) (p : Nat) :
    C.penalty p = pen C.fam1z p + pen C.fam1q p - pen C.fam2 p + pen C.fam3 p
      - pen C.fam4 p + pen C.famB p + pen C.famSq p := by
  unfold penalty penaltyTerms signedFams
  simp only [List.map, linComb, Bool.false_eq_true, ↓reduceIte]
  grind

theorem penalty_eq_zero_of_pen_eq_zero (C : Cone) (p : Nat)
    (h1 : pen C.fam1z p = 0) (h2 : pen C.fam1q p = 0) (h3 : pen C.fam2 p = 0)
    (h4 : pen C.fam3 p = 0) (h5 : pen C.fam4 p = 0) (h6 : pen C.famB p = 0)
    (h7 : pen C.famSq p = 0) : C.penalty p = 0 := by
  rw [penalty_eq, h1, h2, h3, h4, h5, h6, h7]
  grind

end Cone

/-! ## The B-triple family -/

/-- Primes `t ≥ y` coprime to `N`. -/
def bigPrimes (N y : Nat) : List Nat :=
  (List.range N).filter (fun t => primeB t && decide (y ≤ t) && decide (¬ t ∣ N))

theorem mem_bigPrimes {N y t : Nat} (h : t ∈ bigPrimes N y) :
    y ≤ t ∧ Prime t ∧ ¬ t ∣ N := by
  unfold bigPrimes at h
  rw [List.mem_filter, Bool.and_eq_true, Bool.and_eq_true, decide_eq_true_iff,
    decide_eq_true_iff] at h
  exact ⟨h.2.1.2, prime_of_primeB h.2.1.1, h.2.2⟩

/-- The B-triples: `(t₁, t₂, t₃)` with `t₁ ∈ [z, y)` a prime coprime to `N`,
`t₂, t₃ ≥ y` primes coprime to `N`, `t₂ ≤ t₃`, `t₁ t₂ t₃ < N`, the shifted value
`N - t₁ t₂ t₃` a prime coprime to `N`, and `t₁ t₂ t₃` without prime divisors `< z`. -/
def bTriples (N z y : Nat) : List (Nat × Nat × Nat) :=
  (stripCoprimePrimes N z y).flatMap (fun t1 =>
    ((bigPrimes N y).filter (fun t2 => decide (t1 ≤ t2))).flatMap (fun t2 =>
      (((bigPrimes N y).filter (fun t3 => decide (t2 ≤ t3))).filter (fun t3 =>
        decide (t1 * t2 * t3 < N) && primeB (N - t1 * t2 * t3) &&
        decide (¬ (N - t1 * t2 * t3) ∣ N) &&
        (List.range z).all (fun r => !(primeB r && decide (r ∣ t1 * t2 * t3))))).map
        (fun t3 => (t1, t2, t3))))

theorem mem_bTriples {N z y : Nat} {t : Nat × Nat × Nat} (h : t ∈ bTriples N z y) :
    t.1 ∈ stripCoprimePrimes N z y ∧ t.2.1 ∈ bigPrimes N y ∧ t.2.2 ∈ bigPrimes N y ∧
      t.1 ≤ t.2.1 ∧ t.2.1 ≤ t.2.2 ∧ t.1 * t.2.1 * t.2.2 < N ∧
      Prime (N - t.1 * t.2.1 * t.2.2) ∧ ¬ (N - t.1 * t.2.1 * t.2.2) ∣ N ∧
      ∀ r ∈ List.range z, Prime r → ¬ r ∣ t.1 * t.2.1 * t.2.2 := by
  rcases t with ⟨t1, t2, t3⟩
  change t1 ∈ stripCoprimePrimes N z y ∧ t2 ∈ bigPrimes N y ∧ t3 ∈ bigPrimes N y ∧
      t1 ≤ t2 ∧ t2 ≤ t3 ∧ t1 * t2 * t3 < N ∧
      Prime (N - t1 * t2 * t3) ∧ ¬ (N - t1 * t2 * t3) ∣ N ∧
      ∀ r ∈ List.range z, Prime r → ¬ r ∣ t1 * t2 * t3
  unfold bTriples at h
  rw [List.mem_flatMap] at h
  rcases h with ⟨t1', ht1, hrest⟩
  rw [List.mem_flatMap] at hrest
  rcases hrest with ⟨t2', ht2, hmap⟩
  rw [List.mem_map] at hmap
  rcases hmap with ⟨t3', ht3, heq⟩
  rw [List.mem_filter, decide_eq_true_iff] at ht2
  rw [List.mem_filter, Bool.and_eq_true, Bool.and_eq_true, Bool.and_eq_true,
    decide_eq_true_iff, decide_eq_true_iff, List.all_eq_true] at ht3
  have ht3' := ht3.1
  rw [List.mem_filter, decide_eq_true_iff] at ht3'
  cases heq
  refine ⟨ht1, ht2.1, ht3'.1, ht2.2, ht3'.2, ht3.2.1.1.1, prime_of_primeB ht3.2.1.1.2,
    ht3.2.1.2, ?_⟩
  intro r hr hpr hdv
  exact not_and_eq_true.mp (ht3.2.2 r hr)
    ⟨(primeB_iff r).mpr hpr, decide_eq_true_iff.mpr hdv⟩

/-- The shifted B-set `SB`: the duplicate-free image `t ↦ N - t₁ t₂ t₃`. -/
def bTripleShifted (N z y : Nat) : List Nat :=
  imageNat (fun t => N - t.1 * t.2.1 * t.2.2) (bTriples N z y)

theorem nodup_bTripleShifted (N z y : Nat) : (bTripleShifted N z y).Nodup :=
  nodup_imageNat _ _

theorem mem_bTripleShifted {N z y p : Nat} (h : p ∈ bTripleShifted N z y) :
    ∃ t ∈ bTriples N z y, N - t.1 * t.2.1 * t.2.2 = p := by
  unfold bTripleShifted at h
  rw [mem_imageNat] at h
  exact h

theorem bTripleShifted_subset_sieved (N z y : Nat) :
    bTripleShifted N z y ⊆ sievedShifted N z := by
  intro p hp
  rcases mem_bTripleShifted hp with ⟨t, ht, heq⟩
  rcases mem_bTriples ht with ⟨ht1, ht2, ht3, hle12, hle23, hlt, hpr, hnd, hrough⟩
  have hmpos : 0 < t.1 * t.2.1 * t.2.2 := by
    have hpr1 : Prime t.1 := (mem_stripCoprimePrimes ht1).2.2.1
    have hp2 : Prime t.2.1 := (mem_bigPrimes ht2).2.1
    have hp3 : Prime t.2.2 := (mem_bigPrimes ht3).2.1
    have h1 : 0 < t.1 := by have := hpr1.1; omega
    have h2 : 0 < t.2.1 := by have := hp2.1; omega
    have h3 : 0 < t.2.2 := by have := hp3.1; omega
    exact Nat.mul_pos (Nat.mul_pos h1 h2) h3
  have hple : t.1 * t.2.1 * t.2.2 ≤ N := Nat.le_of_lt hlt
  have hsub : N - (N - t.1 * t.2.1 * t.2.2) = t.1 * t.2.1 * t.2.2 :=
    Nat.sub_sub_self hple
  have hNp : N - p = t.1 * t.2.1 * t.2.2 := by
    rw [← heq, hsub]
  have hsublt : N - t.1 * t.2.1 * t.2.2 < N := Nat.sub_lt (by omega) hmpos
  have hplt : p < N := by
    rw [← heq]; exact hsublt
  have hpr' : Prime p := by
    rw [← heq]; exact hpr
  have hnd' : ¬ p ∣ N := by
    rw [← heq]; exact hnd
  unfold sievedShifted
  rw [List.mem_filter, List.all_eq_true]
  refine ⟨?_, ?_⟩
  · unfold shiftedCoprimePrimes
    rw [List.mem_filter, Bool.and_eq_true, decide_eq_true_iff]
    exact ⟨List.mem_range.mpr hplt, (primeB_iff p).mpr hpr', hnd'⟩
  · intro r hr
    refine not_and_eq_true.mpr (fun ⟨h1, h2⟩ => ?_)
    have hdv : r ∣ t.1 * t.2.1 * t.2.2 := by
      rw [← hNp]; exact decide_eq_true_iff.mp h2
    exact hrough r hr ((primeB_iff r).mp h1) hdv

end ParityNogo
