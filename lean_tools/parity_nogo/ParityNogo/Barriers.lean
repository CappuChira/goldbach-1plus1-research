import ParityNogo.Sieve

/-!
# ParityNogo.Barriers — the 1+1-blindness and Ω ≥ 2 No-Go theorems

Wave 2B interface draft (`wave2_lean_draft/OnePlusOne.lean`) made compilable,
self-contained and zero-`sorry`:

* `weightedQuadSwitchingBalance_abstract_le_sum_good1` — the abstract Ω ≥ 2
  barrier (the `≤ 2 → ≤ 1` copy of the K2 theorem);
* `adversarial_quad_balance_nonpos_omega2` — dual-indistinguishability on the
  abstract cone;
* `concretePenalty_eq_zero_of_balancedSemiprime` and
  `exists_adversarial_nu_omega_two` — **1+1-blindness**: the concrete cone
  cannot see the balanced semiprimes, so the naive Ω ≥ 2 statement is *false*;
* `one_plus_one_linear_sieve_nogo` — the extended-cone No-Go theorem;
* `one_plus_one_cover_budget_contradiction` — the rational budget form:
  a strict budget `c* < 1` is incompatible with a weight-`≥ 1` cover of the
  Ω ≥ 2 survivors by the single-prime and balanced-pair terms.

No analytic input is used anywhere in this file; the only rational constants
are the certified `c* ≤ 6556/10000 < 1` and the hypothetical `c*_perfU = 1.1874`.
-/
namespace ParityNogo
namespace Barriers

/-! ## L3: the abstract Ω ≥ 2 barrier -/

/-- The abstract Ω ≥ 2 switching barrier: the balance of any admissible cone is
bounded by the `ν`-mass of the 1+1 target set. -/
theorem weightedQuadSwitchingBalance_abstract_le_sum_good1
    (C : Cone) (ν : Nat → Rat) (hν : ∀ n, 0 ≤ ν n)
    (hS1z : ∀ i q, C.S1z i q ⊆ C.U ∧ (C.S1z i q).Nodup)
    (hS1q : ∀ i q, C.S1q i q ⊆ C.U ∧ (C.S1q i q).Nodup)
    (hS2 : ∀ i j q₁ q₂, C.S2 i j q₁ q₂ ⊆ C.U ∧ (C.S2 i j q₁ q₂).Nodup)
    (hS3 : ∀ a b c q₁ q₂ q₃, C.S3 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S3 a b c q₁ q₂ q₃).Nodup)
    (hS4 : ∀ a b c q₁ q₂ q₃, C.S4 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S4 a b c q₁ q₂ q₃).Nodup)
    (hSB : ∀ a b c, C.SB a b c ⊆ C.U ∧ (C.SB a b c).Nodup)
    (hSSq : ∀ i q, C.SSq i q ⊆ C.U ∧ (C.SSq i q).Nodup)
    (hgood : ∀ p ∈ C.U, omegaMult (C.N - p) ≤ 1 → 0 < ν p → 0 ≤ C.penalty p)
    (hbad : ∀ p ∈ C.U, ¬ omegaMult (C.N - p) ≤ 1 → 0 < ν p → 1 ≤ C.penalty p) :
    C.balance ν ≤ sumMap (goodRepresentations1 C.N) ν := by
  rw [Cone.balance_eq_signedBalance]
  refine signedBalance_le_sum_good C.U C.N C.signedFams ν (nodup_sievedShifted C.N C.z)
    (sievedShifted_subset_shiftedCoprimePrimes C.N C.z) hν ?_ ?_ ?_
  · exact Cone.signedFams_subset C hS1z hS1q hS2 hS3 hS4 hSB hSSq
  · intro p hp hg hνp
    rw [← Cone.penalty_eq_signedPenalty]
    exact hgood p hp hg hνp
  · intro p hp hg hνp
    rw [← Cone.penalty_eq_signedPenalty]
    exact hbad p hp hg hνp

/-- Dual-indistinguishability barrier for the Ω ≥ 2 cone (draft name). -/
theorem adversarial_quad_balance_nonpos_omega2
    (C : Cone) (ν : Nat → Rat) (hν : ∀ n, 0 ≤ ν n)
    (hzero : ∀ p ∈ goodRepresentations1 C.N, ν p = 0)
    (hS1z : ∀ i q, C.S1z i q ⊆ C.U ∧ (C.S1z i q).Nodup)
    (hS1q : ∀ i q, C.S1q i q ⊆ C.U ∧ (C.S1q i q).Nodup)
    (hS2 : ∀ i j q₁ q₂, C.S2 i j q₁ q₂ ⊆ C.U ∧ (C.S2 i j q₁ q₂).Nodup)
    (hS3 : ∀ a b c q₁ q₂ q₃, C.S3 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S3 a b c q₁ q₂ q₃).Nodup)
    (hS4 : ∀ a b c q₁ q₂ q₃, C.S4 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S4 a b c q₁ q₂ q₃).Nodup)
    (hSB : ∀ a b c, C.SB a b c ⊆ C.U ∧ (C.SB a b c).Nodup)
    (hSSq : ∀ i q, C.SSq i q ⊆ C.U ∧ (C.SSq i q).Nodup)
    (hgood : ∀ p ∈ C.U, omegaMult (C.N - p) ≤ 1 → 0 < ν p → 0 ≤ C.penalty p)
    (hbad : ∀ p ∈ C.U, ¬ omegaMult (C.N - p) ≤ 1 → 0 < ν p → 1 ≤ C.penalty p) :
    C.balance ν ≤ 0 := by
  calc C.balance ν ≤ sumMap (goodRepresentations1 C.N) ν :=
        weightedQuadSwitchingBalance_abstract_le_sum_good1 C ν hν
          hS1z hS1q hS2 hS3 hS4 hSB hSSq hgood hbad
    _ = 0 := sumMap_eq_zero hzero

/-! ## L2: 1+1-blindness of the concrete cone -/

/-- The concrete quadratic switching cone: the seven families are the concrete
sieve sets of the draft. -/
def concreteCone (N z y k : Nat) (q₀ q₁ : Nat → Nat) (w1z w1q : Nat → Rat)
    (z1q : Nat → Nat) (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat) : Cone :=
  { N := N, z := z, k := k, q₀ := q₀, q₁ := q₁, w1z := w1z, w1q := w1q
    S1z := fun _ q => divisibleSievedShifted N z q
    S1q := fun i q => divisibleSievedShifted N (z1q i) q
    w2 := w2, S2 := fun i j q₁ q₂ => divisiblePairCofactorSieved N (z2 i j) q₁ q₂
    w3 := w3, S3 := fun a b c q₁ q₂ q₃ => divisibleTripleCofactorSieved N (z3 a b c) q₁ q₂ q₃
    w4 := w4, S4 := fun a b c q₁ q₂ q₃ => divisibleTripleCofactorSieved N (z4 a b c) q₁ q₂ q₃
    wB := wB, SB := fun _ _ _ => bTripleShifted N z y
    wSq := wSq, SSq := fun i q => divisibleSquareSieved N (zSq i) q }

/-- `Ω = 2` and `Ω ≤ 1` are mutually exclusive. -/
theorem balancedSemiprime_disjoint_good1 (N z y : Nat) :
    ∀ p ∈ balancedSemiprimeShifted N z y, p ∉ goodRepresentations1 N := by
  intro p hp hgp
  have h2 := (mem_balancedSemiprimeShifted hp).2.1
  have h1 := (mem_goodRepresentations1 hgp).2.2
  omega

/-- A divisor `q < y` of `N - p` contradicts membership in the blind set. -/
theorem not_dvd_of_mem_balancedSemiprime {N z y p r : Nat}
    (hp : p ∈ balancedSemiprimeShifted N z y) (hr : Prime r) (hry : r < y) :
    ¬ r ∣ N - p :=
  (mem_balancedSemiprimeShifted hp).2.2 r (List.mem_range.mpr hry) hr

theorem pen_concrete_1z_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro i _ q hq
  rcases mem_stripCoprimePrimes hq with ⟨ha, hb, hpr, hnd⟩
  have hle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ i ≤ y := hq₁ i
  intro hmem
  rcases mem_divisibleSievedShifted hmem with ⟨_, hdv⟩
  exact not_dvd_of_mem_balancedSemiprime hp hpr (by omega) hdv

theorem pen_concrete_1q_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1q p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro i _ q hq
  rcases mem_stripCoprimePrimes hq with ⟨ha, hb, hpr, hnd⟩
  have hle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ i ≤ y := hq₁ i
  intro hmem
  rcases mem_divisibleSievedShifted hmem with ⟨_, hdv⟩
  exact not_dvd_of_mem_balancedSemiprime hp hpr (by omega) hdv

theorem pen_concrete_2_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam2 p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro ij _ pr hpr
  rcases mem_stripOrderedPairs hpr with ⟨h1, h2, hle⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  have hqle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ ij.1 ≤ y := hq₁ ij.1
  intro hmem
  rcases mem_divisiblePairCofactorSieved hmem with ⟨_, hdv, _⟩
  exact not_dvd_of_mem_balancedSemiprime hp hp1 (by omega) hdv

theorem pen_concrete_3_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam3 p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro t _ tr htr
  rcases mem_stripOrderedTriples htr with ⟨h1, h2, h3, hle1, hle2⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  have hqle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ t.1 ≤ y := hq₁ t.1
  intro hmem
  rcases mem_divisibleTripleCofactorSieved hmem with ⟨_, hdv, _, _⟩
  exact not_dvd_of_mem_balancedSemiprime hp hp1 (by omega) hdv

theorem pen_concrete_4_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam4 p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro t _ tr htr
  rcases mem_stripOrderedTriples htr with ⟨h1, h2, h3, hle1, hle2⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  have hqle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ t.1 ≤ y := hq₁ t.1
  intro hmem
  rcases mem_divisibleTripleCofactorSieved hmem with ⟨_, hdv, _, _⟩
  exact not_dvd_of_mem_balancedSemiprime hp hp1 (by omega) hdv

theorem pen_concrete_B_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).famB p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro t _ q hq
  intro hmem
  rcases mem_bTripleShifted hmem with ⟨tr, htr, heq⟩
  rcases mem_bTriples htr with ⟨ht1, ht2, ht3, hle12, hle23, hlt, hpr, hnd, hrough⟩
  rcases mem_stripCoprimePrimes ht1 with ⟨hz1, hy1, hpr1, hnd1⟩
  have hdv : tr.1 ∣ N - p := by
    rw [← heq, Nat.sub_sub_self (Nat.le_of_lt hlt)]
    exact ⟨tr.2.1 * tr.2.2, by grind⟩
  exact not_dvd_of_mem_balancedSemiprime hp hpr1 hy1 hdv

theorem pen_concrete_Sq_eq_zero {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ balancedSemiprimeShifted N z y) (hq₁ : ∀ i, q₁ i ≤ y) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).famSq p = 0 := by
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro i _ q hq
  rcases mem_stripCoprimePrimes hq with ⟨ha, hb, hpr, hnd⟩
  have hle : (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).q₁ i ≤ y := hq₁ i
  intro hmem
  rcases mem_divisibleSquareSieved hmem with ⟨_, hdv⟩
  have hq1 : q ∣ N - p := by
    have hqq : q ∣ q ^ 2 := ⟨q, by rw [Nat.pow_two, Nat.mul_comm]⟩
    exact Nat.dvd_trans hqq hdv
  exact not_dvd_of_mem_balancedSemiprime hp hpr (by omega) hq1

/-- **1+1-blindness** (Lemma 4.1 of the Wave 2B note): on the blind set `U₂`
the concrete pointwise penalty vanishes, whatever the weights are. -/
theorem concretePenalty_eq_zero_of_balancedSemiprime
    (N z y k : Nat) (q₀ q₁ : Nat → Nat) (w1z w1q : Nat → Rat) (z1q : Nat → Nat)
    (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat)
    (hq₁ : ∀ i, q₁ i ≤ y) (p : Nat) (hp : p ∈ balancedSemiprimeShifted N z y) :
    (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).penalty p = 0 := by
  refine Cone.penalty_eq_zero_of_pen_eq_zero _ p ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · exact pen_concrete_1z_eq_zero hp hq₁
  · exact pen_concrete_1q_eq_zero hp hq₁
  · exact pen_concrete_2_eq_zero hp hq₁
  · exact pen_concrete_3_eq_zero hp hq₁
  · exact pen_concrete_4_eq_zero hp hq₁
  · exact pen_concrete_B_eq_zero hp
  · exact pen_concrete_Sq_eq_zero hp hq₁

/-- **Corollary 4.2** (the naive Ω ≥ 2 statement is *false* on the concrete
cone): the indicator of the blind set is a non-negative weight supported on
`Ω(N - p) ≥ 2`, vanishing on the 1+1 target set, with positive total mass. -/
theorem exists_adversarial_nu_omega_two
    (N z y : Nat) (hU : 0 < (balancedSemiprimeShifted N z y).length) :
    ∃ ν : Nat → Rat,
      (∀ n, 0 ≤ ν n) ∧
      (∀ p, ν p ≠ 0 → 2 ≤ omegaMult (N - p)) ∧
      (∀ p ∈ goodRepresentations1 N, ν p = 0) ∧
      0 < sumMap (balancedSemiprimeShifted N z y) ν := by
  refine ⟨fun p => if p ∈ balancedSemiprimeShifted N z y then 1 else 0, ?_, ?_, ?_, ?_⟩
  · intro n
    by_cases h : n ∈ balancedSemiprimeShifted N z y
    · simp [h, rat_zero_le_one]
    · simp [h, Rat.le_refl]
  · intro p hp
    by_cases h : p ∈ balancedSemiprimeShifted N z y
    · have h2 := (mem_balancedSemiprimeShifted h).2.1
      omega
    · simp [h] at hp
  · intro p hp
    by_cases h : p ∈ balancedSemiprimeShifted N z y
    · exact absurd (mem_goodRepresentations1 hp).2.2 (by
        have h2 := (mem_balancedSemiprimeShifted h).2.1; omega)
    · simp [h]
  · have hcong : sumMap (balancedSemiprimeShifted N z y)
        (fun p => if p ∈ balancedSemiprimeShifted N z y then 1 else 0)
        = sumMap (balancedSemiprimeShifted N z y) (fun _ => (1 : Rat)) :=
      sumMap_congr (fun p hp => by simp [hp])
    rw [hcong]
    cases hl : balancedSemiprimeShifted N z y with
    | nil => rw [hl] at hU; simp at hU
    | cons a l =>
      rw [sumMap_cons]
      have hnn : 0 ≤ sumMap l (fun _ => (1 : Rat)) :=
        sumMap_nonneg (fun _ _ => rat_zero_le_one)
      grind

/-! ## A1: the rational main-term budget -/

/-- The certified critical coefficient `c* ≤ 0.6556` (Track A script ①, `α = 1/11`). -/
def cStar : Rat := Rat.divInt 6556 10000

/-- The hypothetical "perfect upper-bound sieve" value `c*_perfU = 1.1874 > 1`. -/
def cStarPerfU : Rat := Rat.divInt 11874 10000

theorem cStar_lt_one : cStar < 1 := by decide

theorem one_lt_cStarPerfU : 1 < cStarPerfU := by decide

theorem cStar_pos : 0 < cStar := by decide

/-- 1+1 linear-sieve main-term budget (draft structure `OnePlusOneSieveBudget`). -/
structure OnePlusOneSieveBudget where
  mainA : Rat
  mainS1 : Rat
  mainB2 : Rat
  V : Rat
  hV : 0 < V
  hA : mainA ≤ cStar
  hS : 1 ≤ mainS1 + mainB2
  hbudget : mainA - mainS1 - mainB2 ≤ 0

/-- The budget inequality in additive form. -/
theorem OnePlusOneSieveBudget.le (b : OnePlusOneSieveBudget) :
    b.mainA ≤ b.mainS1 + b.mainB2 := by
  have := b.hbudget; grind

/-- The certified budget is inhabited: `c* = 6556/10000 < 1 = mainS1 + mainB2`. -/
theorem exists_strict_budget :
    ∃ b : OnePlusOneSieveBudget, b.mainA < b.mainS1 + b.mainB2 := by
  refine ⟨⟨cStar, 1, 0, 1, rat_one_pos, Rat.le_refl, ?_, ?_⟩, ?_⟩
  · show (1 : Rat) ≤ 1 + 0
    rw [Rat.add_zero]; exact Rat.le_refl
  · show cStar - 1 - 0 ≤ 0
    have := Rat.le_of_lt cStar_lt_one; grind
  · show cStar < 1 + 0
    rw [Rat.add_zero]; exact cStar_lt_one

/-! ## A2: the extended cone and the No-Go theorem -/

/-- The balanced-pair family `B₂` of the extended cone. -/
def famB2 (N k : Nat) (q₀' q₁' : Nat → Nat) (wB2 : Nat → Nat → Rat)
    (zB2 : Nat → Nat → Nat) : Fam (Nat × Nat) (Nat × Nat) :=
  { idx := idxPairs k
    strip := fun ij => stripOrderedPairs N q₀' q₁' ij.1 ij.2
    w := fun ij => wB2 ij.1 ij.2
    S := fun ij pr => divisiblePairCofactorSieved N (zB2 ij.1 ij.2) pr.1 pr.2 }

/-- The extended-cone balance (`weightedQuadSwitchingBalance1p1` of the draft):
the abstract balance minus the balanced-pair term. -/
def weightedQuadSwitchingBalance1p1 (C : Cone) (ν : Nat → Rat) (q₀' q₁' : Nat → Nat)
    (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat) : Rat :=
  C.balance ν - famSum (famB2 C.N C.k q₀' q₁' wB2 zB2) ν

theorem weightedQuadSwitchingBalance1p1_eq_signed (C : Cone) (ν : Nat → Rat)
    (q₀' q₁' : Nat → Nat) (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat) :
    weightedQuadSwitchingBalance1p1 C ν q₀' q₁' wB2 zB2
      = signedBalance C.U (C.signedFams ++
          [{ plus := false, ι := Nat × Nat, κ := Nat × Nat,
             F := famB2 C.N C.k q₀' q₁' wB2 zB2 }]) ν := by
  unfold weightedQuadSwitchingBalance1p1
  rw [Cone.balance_eq_signedBalance]
  unfold signedBalance
  rw [sumMap_append]
  simp only [sumMap_cons, sumMap_nil, Bool.false_eq_true, ↓reduceIte]
  grind

theorem signedPenalty_ext (C : Cone) (F : Fam (Nat × Nat) (Nat × Nat)) (p : Nat) :
    signedPenalty (C.signedFams ++
        [{ plus := false, ι := Nat × Nat, κ := Nat × Nat, F := F }]) p
      = C.penalty p + pen F p := by
  unfold signedPenalty Cone.penalty Cone.penaltyTerms
  rw [List.map_append, linComb_append]
  simp only [List.map, linComb, Bool.false_eq_true, ↓reduceIte]
  grind

/-- A good `p` (`Ω(N - p) ≤ 1`) is never hit by a cofactor chain. -/
theorem not_mem_cofactor_of_omega_le_one {N p q₁ q₂ : Nat} (hp : p < N)
    (hΩ : omegaMult (N - p) ≤ 1) (hq₁ : Prime q₁) (hq₂ : Prime q₂)
    (h₁ : q₁ ∣ N - p) (h₂ : q₂ ∣ (N - p) / q₁) : False := by
  have hm : 1 ≤ N - p := by omega
  rcases (omegaMult_le_one_iff hm).mp hΩ with h1 | hpr
  · have hle : q₁ ≤ 1 := Nat.le_of_dvd (by omega) (h1 ▸ h₁)
    have := hq₁.1
    omega
  · have hq₁le : q₁ ≤ N - p := Nat.le_of_dvd (by omega) h₁
    have hq₁ge : N - p ≤ q₁ := by
      by_cases hlt : q₁ < N - p
      · exact absurd h₁ (hpr.2 q₁ hq₁.1 hlt)
      · omega
    have heq : q₁ = N - p := by omega
    have hdiv : (N - p) / q₁ = 1 := by rw [← heq, Nat.div_self (by omega)]
    rw [hdiv] at h₂
    have hle : q₂ ≤ 1 := Nat.le_of_dvd (by omega) h₂
    have := hq₂.1
    omega

theorem pen_concrete_2_eq_zero_of_good {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ sievedShifted N z) (hΩ : omegaMult (N - p) ≤ 1) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam2 p = 0 := by
  have hplt : p < N := (mem_sievedShifted' hp).1
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro ij _ pr hpr
  rcases mem_stripOrderedPairs hpr with ⟨h1, h2, hle⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  rcases mem_stripCoprimePrimes h2 with ⟨ha2, hb2, hp2, hnd2⟩
  intro hmem
  rcases mem_divisiblePairCofactorSieved hmem with ⟨_, hdv1, hdv2⟩
  exact not_mem_cofactor_of_omega_le_one hplt hΩ hp1 hp2 hdv1 hdv2

theorem pen_concrete_3_eq_zero_of_good {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ sievedShifted N z) (hΩ : omegaMult (N - p) ≤ 1) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam3 p = 0 := by
  have hplt : p < N := (mem_sievedShifted' hp).1
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro t _ tr htr
  rcases mem_stripOrderedTriples htr with ⟨h1, h2, h3, hle1, hle2⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  rcases mem_stripCoprimePrimes h2 with ⟨ha2, hb2, hp2, hnd2⟩
  intro hmem
  rcases mem_divisibleTripleCofactorSieved hmem with ⟨_, hdv1, hdv2, _⟩
  exact not_mem_cofactor_of_omega_le_one hplt hΩ hp1 hp2 hdv1 hdv2

theorem pen_concrete_4_eq_zero_of_good {N z y k : Nat} {q₀ q₁ : Nat → Nat}
    {w1z w1q : Nat → Rat} {z1q : Nat → Nat} {w2 : Nat → Nat → Rat} {z2 : Nat → Nat → Nat}
    {w3 w4 : Nat → Nat → Nat → Rat} {z3 z4 : Nat → Nat → Nat → Nat}
    {wB : Nat → Nat → Nat → Rat} {wSq : Nat → Rat} {zSq : Nat → Nat}
    {p : Nat} (hp : p ∈ sievedShifted N z) (hΩ : omegaMult (N - p) ≤ 1) :
    pen (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam4 p = 0 := by
  have hplt : p < N := (mem_sievedShifted' hp).1
  refine pen_eq_zero_of_forall_not_mem _ p ?_
  intro t _ tr htr
  rcases mem_stripOrderedTriples htr with ⟨h1, h2, h3, hle1, hle2⟩
  rcases mem_stripCoprimePrimes h1 with ⟨ha, hb, hp1, hnd1⟩
  rcases mem_stripCoprimePrimes h2 with ⟨ha2, hb2, hp2, hnd2⟩
  intro hmem
  rcases mem_divisibleTripleCofactorSieved hmem with ⟨_, hdv1, hdv2, _⟩
  exact not_mem_cofactor_of_omega_le_one hplt hΩ hp1 hp2 hdv1 hdv2

/-- **Theorem 4.3** (1+1 linear-sieve No-Go, Ω ≥ 2).  On the extended cone, any
non-negative weight that covers every `Ω ≥ 2` survivor (hypothesis `hcover`)
and satisfies the rational main-term budget has non-positive balance. -/
theorem one_plus_one_linear_sieve_nogo
    (N z y k : Nat) (ν : Nat → Rat) (q₀ q₁ q₀' q₁' : Nat → Nat)
    (w1z w1q : Nat → Rat) (z1q : Nat → Nat)
    (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat)
    (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat)
    (b : OnePlusOneSieveBudget)
    (hν : ∀ n, 0 ≤ ν n)
    (hzero : ∀ p ∈ goodRepresentations1 N, ν p = 0)
    (hz1q : ∀ i, z ≤ z1q i) (hz2 : ∀ i j, z ≤ z2 i j) (hz3 : ∀ a b c, z ≤ z3 a b c)
    (hz4 : ∀ a b c, z ≤ z4 a b c) (hzSq : ∀ i, z ≤ zSq i) (hzB2 : ∀ i j, z ≤ zB2 i j)
    (hw1 : ∀ i, 1 ≤ w1z i ∧ 1 ≤ w1q i) (hwB2 : ∀ i j, 1 ≤ wB2 i j)
    (_hw2 : ∀ i j, 0 ≤ w2 i j) (hw3 : ∀ a b c, 0 ≤ w3 a b c) (hw4 : ∀ a b c, 0 ≤ w4 a b c)
    (hwB : ∀ a b c, 0 ≤ wB a b c) (hwSq : ∀ i, 0 ≤ wSq i)
    (hcover : ∀ p ∈ sievedShifted N z, 2 ≤ omegaMult (N - p) → 0 < ν p →
      1 ≤ (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).penalty p
        + pen (famB2 N k q₀' q₁' wB2 zB2) p)
    (_hbudget : sumMap (sievedShifted N z) ν ≤ b.mainA * b.V ∧
      b.mainS1 * b.V ≤
        famSum (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z ν ∧
      b.mainB2 * b.V ≤ famSum (famB2 N k q₀' q₁' wB2 zB2) ν ∧
      b.mainA - b.mainS1 - b.mainB2 ≤ 0) :
    weightedQuadSwitchingBalance1p1
      (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq)
      ν q₀' q₁' wB2 zB2 ≤ 0 := by
  let C := concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq
  let F2 := famB2 N k q₀' q₁' wB2 zB2
  change weightedQuadSwitchingBalance1p1 C ν q₀' q₁' wB2 zB2 ≤ 0
  have hU : C.U.Nodup := nodup_sievedShifted N z
  have hS1z : ∀ i q, C.S1z i q ⊆ C.U ∧ (C.S1z i q).Nodup := by
    intro i q
    exact ⟨divisibleSievedShifted_subset N z q, nodup_divisibleSievedShifted N z q⟩
  have hS1q : ∀ i q, C.S1q i q ⊆ C.U ∧ (C.S1q i q).Nodup := by
    intro i q
    exact ⟨List.Subset.trans (divisibleSievedShifted_subset N (z1q i) q)
      (sievedShifted_mono (hz1q i)), nodup_divisibleSievedShifted N (z1q i) q⟩
  have hS2 : ∀ i j q₁ q₂, C.S2 i j q₁ q₂ ⊆ C.U ∧ (C.S2 i j q₁ q₂).Nodup := by
    intro i j q₁ q₂
    exact ⟨List.Subset.trans (divisiblePairCofactorSieved_subset N (z2 i j) q₁ q₂)
      (sievedShifted_mono (hz2 i j)), nodup_divisiblePairCofactorSieved N (z2 i j) q₁ q₂⟩
  have hS3 : ∀ a b c q₁ q₂ q₃, C.S3 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S3 a b c q₁ q₂ q₃).Nodup := by
    intro a b c q₁ q₂ q₃
    exact ⟨List.Subset.trans (divisibleTripleCofactorSieved_subset N (z3 a b c) q₁ q₂ q₃)
      (sievedShifted_mono (hz3 a b c)),
      nodup_divisibleTripleCofactorSieved N (z3 a b c) q₁ q₂ q₃⟩
  have hS4 : ∀ a b c q₁ q₂ q₃, C.S4 a b c q₁ q₂ q₃ ⊆ C.U ∧ (C.S4 a b c q₁ q₂ q₃).Nodup := by
    intro a b c q₁ q₂ q₃
    exact ⟨List.Subset.trans (divisibleTripleCofactorSieved_subset N (z4 a b c) q₁ q₂ q₃)
      (sievedShifted_mono (hz4 a b c)),
      nodup_divisibleTripleCofactorSieved N (z4 a b c) q₁ q₂ q₃⟩
  have hSB : ∀ a b c, C.SB a b c ⊆ C.U ∧ (C.SB a b c).Nodup := by
    intro a b c
    exact ⟨bTripleShifted_subset_sieved N z y, nodup_bTripleShifted N z y⟩
  have hSSq : ∀ i q, C.SSq i q ⊆ C.U ∧ (C.SSq i q).Nodup := by
    intro i q
    exact ⟨List.Subset.trans (divisibleSquareSieved_subset N (zSq i) q)
      (sievedShifted_mono (hzSq i)), nodup_divisibleSquareSieved N (zSq i) q⟩
  have hF2 : ∀ ij pr, F2.S ij pr ⊆ C.U ∧ (F2.S ij pr).Nodup := by
    intro ij pr
    exact ⟨List.Subset.trans (divisiblePairCofactorSieved_subset N (zB2 ij.1 ij.2) pr.1 pr.2)
      (sievedShifted_mono (hzB2 ij.1 ij.2)),
      nodup_divisiblePairCofactorSieved N (zB2 ij.1 ij.2) pr.1 pr.2⟩
  have hgood : ∀ p ∈ C.U, omegaMult (N - p) ≤ 1 → 0 < ν p →
      0 ≤ signedPenalty (C.signedFams ++
        [{ plus := false, ι := Nat × Nat, κ := Nat × Nat, F := F2 }]) p := by
    intro p hp hΩ _
    rw [signedPenalty_ext]
    have h2 := pen_concrete_2_eq_zero_of_good (N := N) (z := z) (y := y) (k := k) (q₀ := q₀) (q₁ := q₁) (w1z := w1z) (w1q := w1q) (z1q := z1q) (w2 := w2) (z2 := z2) (w3 := w3) (w4 := w4) (z3 := z3) (z4 := z4) (wB := wB) (wSq := wSq) (zSq := zSq) hp hΩ
    have h3 := pen_concrete_3_eq_zero_of_good (N := N) (z := z) (y := y) (k := k) (q₀ := q₀) (q₁ := q₁) (w1z := w1z) (w1q := w1q) (z1q := z1q) (w2 := w2) (z2 := z2) (w3 := w3) (w4 := w4) (z3 := z3) (z4 := z4) (wB := wB) (wSq := wSq) (zSq := zSq) hp hΩ
    have h4 := pen_concrete_4_eq_zero_of_good (N := N) (z := z) (y := y) (k := k) (q₀ := q₀) (q₁ := q₁) (w1z := w1z) (w1q := w1q) (z1q := z1q) (w2 := w2) (z2 := z2) (w3 := w3) (w4 := w4) (z3 := z3) (z4 := z4) (wB := wB) (wSq := wSq) (zSq := zSq) hp hΩ
    have hn1 : 0 ≤ pen C.fam1z p := pen_nonneg C.fam1z p (fun i => by
      show 0 ≤ w1z i
      have h : 1 ≤ w1z i := (hw1 i).1; grind)
    have hn2 : 0 ≤ pen C.fam1q p := pen_nonneg C.fam1q p (fun i => by
      show 0 ≤ w1q i
      have h : 1 ≤ w1q i := (hw1 i).2; grind)
    have hn3 : 0 ≤ pen C.fam3 p := pen_nonneg C.fam3 p (fun t => by
      show 0 ≤ w3 t.1 t.2.1 t.2.2; exact hw3 t.1 t.2.1 t.2.2)
    have hn4 : 0 ≤ pen C.fam4 p := pen_nonneg C.fam4 p (fun t => by
      show 0 ≤ w4 t.1 t.2.1 t.2.2; exact hw4 t.1 t.2.1 t.2.2)
    have hn5 : 0 ≤ pen C.famB p := pen_nonneg C.famB p (fun t => by
      show 0 ≤ wB t.1 t.2.1 t.2.2; exact hwB t.1 t.2.1 t.2.2)
    have hn6 : 0 ≤ pen C.famSq p := pen_nonneg C.famSq p (fun i => by
      show 0 ≤ wSq i; exact hwSq i)
    have hn7 : 0 ≤ pen F2 p := pen_nonneg F2 p (fun ij => by
      show 0 ≤ wB2 ij.1 ij.2
      have h : 1 ≤ wB2 ij.1 ij.2 := hwB2 ij.1 ij.2; grind)
    rw [Cone.penalty_eq, h2, h3, h4]
    grind
  have hbad : ∀ p ∈ C.U, ¬ omegaMult (N - p) ≤ 1 → 0 < ν p →
      1 ≤ signedPenalty (C.signedFams ++
        [{ plus := false, ι := Nat × Nat, κ := Nat × Nat, F := F2 }]) p := by
    intro p hp hΩ hνp
    rw [signedPenalty_ext]
    exact hcover p hp (by omega) hνp
  calc weightedQuadSwitchingBalance1p1 C ν q₀' q₁' wB2 zB2
      = signedBalance C.U (C.signedFams ++
          [{ plus := false, ι := Nat × Nat, κ := Nat × Nat, F := F2 }]) ν :=
        weightedQuadSwitchingBalance1p1_eq_signed C ν q₀' q₁' wB2 zB2
    _ ≤ sumMap (goodRepresentations1 N) ν := by
        refine signedBalance_le_sum_good C.U N _ ν hU
          (sievedShifted_subset_shiftedCoprimePrimes N z) hν ?_ hgood hbad
        intro sf hsf i q
        rw [List.mem_append] at hsf
        rcases hsf with hsf | hsf
        · exact Cone.signedFams_subset C hS1z hS1q hS2 hS3 hS4 hSB hSSq sf hsf i q
        · simp only [List.mem_singleton] at hsf
          subst hsf
          exact hF2 i q
    _ = 0 := sumMap_eq_zero hzero

/-- **The rational main-term budget** (the analytic half of the No-Go).  With
weights `≥ 1` on the single-prime and balanced-pair terms, the `ν`-mass of the
sieved universe cannot pay for the two penalties: the deficit is at least
`(mainA - mainS1 - mainB2) · V`, which is `≤ 0` for every certified budget
(`c* ≤ 6556/10000 < 1 ≤ mainS1 + mainB2`). -/
theorem one_plus_one_budget_deficit
    (N z y k : Nat) (ν : Nat → Rat) (q₀ q₁ q₀' q₁' : Nat → Nat)
    (w1z w1q : Nat → Rat) (z1q : Nat → Nat)
    (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat)
    (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat)
    (b : OnePlusOneSieveBudget)
    (hbudget : sumMap (sievedShifted N z) ν ≤ b.mainA * b.V ∧
      b.mainS1 * b.V ≤
        famSum (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z ν ∧
      b.mainB2 * b.V ≤ famSum (famB2 N k q₀' q₁' wB2 zB2) ν) :
    sumMap (sievedShifted N z) ν
      - famSum (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z ν
      - famSum (famB2 N k q₀' q₁' wB2 zB2) ν ≤ (b.mainA - b.mainS1 - b.mainB2) * b.V := by
  rcases hbudget with ⟨hA, hS1, hB2⟩
  grind

/-- Certified form of the budget No-Go: with the Track A constant
`c* ≤ 6556/10000 < 1 ≤ mainS1 + mainB2` the deficit is non-positive, i.e. the
weight-`1` cover of the `Ω ≥ 2` survivors is not payable by the A-term. -/
theorem one_plus_one_budget_deficit_nonpos
    (N z y k : Nat) (ν : Nat → Rat) (q₀ q₁ q₀' q₁' : Nat → Nat)
    (w1z w1q : Nat → Rat) (z1q : Nat → Nat)
    (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat)
    (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat)
    (b : OnePlusOneSieveBudget)
    (hbudget : sumMap (sievedShifted N z) ν ≤ b.mainA * b.V ∧
      b.mainS1 * b.V ≤
        famSum (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z ν ∧
      b.mainB2 * b.V ≤ famSum (famB2 N k q₀' q₁' wB2 zB2) ν) :
    sumMap (sievedShifted N z) ν
      - famSum (concreteCone N z y k q₀ q₁ w1z w1q z1q w2 z2 w3 w4 z3 z4 wB wSq zSq).fam1z ν
      - famSum (famB2 N k q₀' q₁' wB2 zB2) ν ≤ 0 := by
  have h := one_plus_one_budget_deficit N z y k ν q₀ q₁ q₀' q₁' w1z w1q z1q w2 z2
    w3 w4 z3 z4 wB wSq zSq wB2 zB2 b hbudget
  have hV := b.hV
  have hmul : (b.mainA - b.mainS1 - b.mainB2) * b.V ≤ 0 := by
    have h1 := Rat.mul_le_mul_of_nonneg_right b.hbudget (Rat.le_of_lt hV)
    rw [Rat.zero_mul] at h1
    exact h1
  exact Rat.le_trans h hmul

end Barriers
end ParityNogo
