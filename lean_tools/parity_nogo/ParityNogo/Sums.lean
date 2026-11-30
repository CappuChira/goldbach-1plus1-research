/-!
# ParityNogo.Sums — finite sums over lists with rational values

Zero-Mathlib toolkit.  Every "Finset sum" of the Wave 2B interface draft is
re-implemented as a `List` sum (`sumMap`), together with exactly the Fubini /
indicator / monotonicity lemmas the Ω ≥ 2 barrier needs.  Nothing here uses
`Classical.choice`: all sums are computable functions of lists.
-/

universe u v

namespace ParityNogo

/-! ## Sums over a list -/

/-- Sum of `f` over the list `l` (the `Finset.sum` of the draft). -/
def sumMap {α : Type u} (l : List α) (f : α → Rat) : Rat := (l.map f).sum

theorem sumMap_nil {α : Type u} (f : α → Rat) : sumMap [] f = 0 := List.sum_nil

theorem sumMap_cons {α : Type u} (a : α) (l : List α) (f : α → Rat) :
    sumMap (a :: l) f = f a + sumMap l f := by
  simp [sumMap, List.sum_cons]

theorem sumMap_map {α : Type u} {β : Type v} (l : List α) (f : α → β) (g : β → Rat) :
    sumMap (l.map f) g = sumMap l (fun a => g (f a)) := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [List.map_cons, sumMap_cons, sumMap_cons, ih]

theorem sumMap_append {α : Type u} (l₁ l₂ : List α) (f : α → Rat) :
    sumMap (l₁ ++ l₂) f = sumMap l₁ f + sumMap l₂ f := by
  induction l₁ with
  | nil => rw [List.nil_append, sumMap_nil, Rat.zero_add]
  | cons a l ih => rw [List.cons_append, sumMap_cons, sumMap_cons, ih]; grind

theorem sumMap_congr {α : Type u} {l : List α} {f g : α → Rat}
    (h : ∀ a ∈ l, f a = g a) : sumMap l f = sumMap l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [sumMap_cons, sumMap_cons, h a List.mem_cons_self,
      ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem sumMap_eq_zero {α : Type u} {l : List α} {f : α → Rat}
    (h : ∀ a ∈ l, f a = 0) : sumMap l f = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [sumMap_cons, h a List.mem_cons_self,
      ih (fun x hx => h x (List.mem_cons_of_mem a hx))]
    grind

theorem sumMap_add_distrib {α : Type u} (l : List α) (f g : α → Rat) :
    sumMap l (fun a => f a + g a) = sumMap l f + sumMap l g := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil, sumMap_nil]; grind
  | cons a l ih => rw [sumMap_cons, sumMap_cons, sumMap_cons, ih]; grind

theorem sumMap_sub_distrib {α : Type u} (l : List α) (f g : α → Rat) :
    sumMap l (fun a => f a - g a) = sumMap l f - sumMap l g := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil, sumMap_nil]; grind
  | cons a l ih => rw [sumMap_cons, sumMap_cons, sumMap_cons, ih]; grind

theorem mul_sumMap {α : Type u} (c : Rat) (l : List α) (f : α → Rat) :
    c * sumMap l f = sumMap l (fun a => c * f a) := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil, Rat.mul_zero]
  | cons a l ih => rw [sumMap_cons, Rat.mul_add, ih, sumMap_cons]

theorem sumMap_mul {α : Type u} (c : Rat) (l : List α) (f : α → Rat) :
    sumMap l f * c = sumMap l (fun a => f a * c) := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil, Rat.zero_mul]
  | cons a l ih =>
    rw [sumMap_cons, Rat.add_mul, ih, sumMap_cons]

/-! ## Order -/

theorem rat_add_le_add {a b c d : Rat} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d := by
  grind

theorem sumMap_le_sumMap {α : Type u} {l : List α} {f g : α → Rat}
    (h : ∀ a ∈ l, f a ≤ g a) : sumMap l f ≤ sumMap l g := by
  induction l with
  | nil => rw [sumMap_nil, sumMap_nil]; exact Rat.le_refl
  | cons a l ih =>
    rw [sumMap_cons, sumMap_cons]
    exact rat_add_le_add (h a List.mem_cons_self)
      (ih (fun x hx => h x (List.mem_cons_of_mem a hx)))

theorem sumMap_nonneg {α : Type u} {l : List α} {f : α → Rat}
    (h : ∀ a ∈ l, 0 ≤ f a) : 0 ≤ sumMap l f := by
  have hz : sumMap l (fun _ => (0 : Rat)) = 0 := sumMap_eq_zero (fun _ _ => rfl)
  have hle : sumMap l (fun _ => (0 : Rat)) ≤ sumMap l f := sumMap_le_sumMap h
  rw [hz] at hle
  exact hle

/-! ## Indicator sums

`sumMap S f = sumMap U (fun p => if p ∈ S then f p else 0)` for duplicate-free
`S ⊆ U`.  This is the bridge between "sum over a subset" and "pointwise
coefficient", i.e. the `sum_eq_sum_range_ite` step of the K2 proof. -/

theorem sumMap_ite_eq_zero {l : List Nat} {a : Nat} {f : Nat → Rat}
    (h : a ∉ l) : sumMap l (fun p => if p = a then f p else 0) = 0 := by
  refine sumMap_eq_zero ?_
  intro p hp
  have hne : p ≠ a := by
    intro hpa; subst hpa; exact h hp
  simp [hne]

theorem sumMap_ite_self {a : Nat} {U : List Nat} {f : Nat → Rat}
    (hU : U.Nodup) (ha : a ∈ U) :
    sumMap U (fun p => if p = a then f p else 0) = f a := by
  induction U with
  | nil => cases ha
  | cons b U' ih =>
    rw [List.nodup_cons] at hU
    rcases List.mem_cons.mp ha with hba | hb
    · subst hba
      rw [sumMap_cons, if_pos rfl, sumMap_ite_eq_zero hU.1]
      grind
    · rw [sumMap_cons]
      have hne : b ≠ a := by
        intro hba; subst hba; exact hU.1 hb
      rw [if_neg hne]
      have := ih hU.2 hb
      grind

theorem indicator_sumMap {S U : List Nat} {f : Nat → Rat}
    (hS : S.Nodup) (hU : U.Nodup) (hsub : S ⊆ U) :
    sumMap S f = sumMap U (fun p => if p ∈ S then f p else 0) := by
  induction S with
  | nil =>
    rw [sumMap_nil]
    exact (sumMap_eq_zero (l := U) (f := fun p => if p ∈ ([] : List Nat) then f p else 0)
      (fun p _ => by simp)).symm
  | cons a S' ih =>
    rw [List.nodup_cons] at hS
    have haU : a ∈ U := hsub List.mem_cons_self
    have hS'U : S' ⊆ U := fun x hx => hsub (List.mem_cons_of_mem a hx)
    have hsplit : ∀ p : Nat,
        (if p ∈ a :: S' then f p else 0) =
          (if p = a then f p else 0) + (if p ∈ S' then f p else 0) := by
      intro p
      by_cases hpa : p = a
      · subst hpa
        have : p ∉ S' := hS.1
        simp [this]; grind
      · by_cases hpS : p ∈ S'
        · have : p ∈ a :: S' := List.mem_cons_of_mem a hpS
          simp [hpa, hpS, this]; grind
        · have : p ∉ a :: S' := by
            intro hm; rcases List.mem_cons.mp hm with h | h
            · exact hpa h
            · exact hpS h
          simp [hpa, hpS, this]; grind
    rw [sumMap_congr (l := U) (f := fun p => if p ∈ a :: S' then f p else 0)
        (g := fun p => (if p = a then f p else 0) + (if p ∈ S' then f p else 0))
        (fun p _ => hsplit p)]
    rw [sumMap_add_distrib, sumMap_ite_self hU haU, sumMap_cons, ih hS.2 hS'U]

theorem sumMap_eq_of_nodup_subset {l₁ l₂ : List Nat} {f : Nat → Rat}
    (h₁ : l₁.Nodup) (h₂ : l₂.Nodup) (hsub : l₁ ⊆ l₂) (hsub' : l₂ ⊆ l₁) :
    sumMap l₁ f = sumMap l₂ f := by
  have hmem : ∀ p, (if p ∈ l₁ then f p else 0) = (if p ∈ l₂ then f p else 0) := by
    intro p
    by_cases hp : p ∈ l₁
    · have : p ∈ l₂ := hsub hp
      simp [hp, this]
    · have : p ∉ l₂ := fun h => hp (hsub' h)
      simp [hp, this]
  calc sumMap l₁ f = sumMap l₂ (fun p => if p ∈ l₁ then f p else 0) :=
        indicator_sumMap h₁ h₂ hsub
    _ = sumMap l₂ (fun p => if p ∈ l₂ then f p else 0) := sumMap_congr (fun p _ => hmem p)
    _ = sumMap l₂ f := (indicator_sumMap (f := f) h₂ h₂ (fun _ h => h)).symm

/-! ## Double sums (Fubini) -/

/-- Rectangular double sum `∑_{a ∈ L} ∑_{b ∈ M} f a b`. -/
def dsum {α : Type u} {β : Type v} (L : List α) (M : List β) (f : α → β → Rat) : Rat :=
  sumMap L (fun a => sumMap M (fun b => f a b))

theorem dsum_comm {α : Type u} {β : Type v} (L : List α) (M : List β) (f : α → β → Rat) :
    dsum L M f = dsum M L (fun b a => f a b) := by
  induction L with
  | nil =>
    rw [dsum, sumMap_nil]
    symm
    rw [dsum]
    exact sumMap_eq_zero (fun b _ => by rw [sumMap_nil])
  | cons a L' ih =>
    simp only [dsum, sumMap_cons, sumMap_add_distrib] at *
    rw [ih]

theorem dsum_congr {α : Type u} {β : Type v} {L : List α} {M : List β} {f g : α → β → Rat}
    (h : ∀ a ∈ L, ∀ b ∈ M, f a b = g a b) : dsum L M f = dsum L M g := by
  rw [dsum, dsum]
  refine sumMap_congr (fun a ha => sumMap_congr (fun b hb => h a ha b hb))

/-- Fubini for three nested sums. -/
theorem fubini3 {ι κ : Type} (U : List Nat) (I : List ι) (strip : ι → List κ)
    (g : Nat → ι → κ → Rat) :
    sumMap U (fun p => sumMap I (fun i => sumMap (strip i) (fun q => g p i q)))
      = sumMap I (fun i => sumMap (strip i) (fun q => sumMap U (fun p => g p i q))) := by
  rw [← dsum, dsum_comm]
  refine sumMap_congr (fun i _ => ?_)
  rw [← dsum, dsum_comm]
  rfl

/-! ## Duplicate-free lists -/

theorem nodup_filter {α : Type u} {p : α → Bool} {l : List α} (h : l.Nodup) :
    (l.filter p).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a l' ih =>
    rw [List.nodup_cons] at h
    rw [List.filter_cons]
    cases hp : p a with
    | false => simp; exact ih h.2
    | true =>
      simp
      exact ⟨fun hmem => (h.1 hmem).elim, ih h.2⟩

theorem filter_eq_nil_of_forall_false {α : Type u} {p : α → Bool} {l : List α}
    (h : ∀ a ∈ l, p a = false) : l.filter p = [] := by
  induction l with
  | nil => rfl
  | cons a l' ih =>
    rw [List.filter_cons, h a List.mem_cons_self]
    exact ih (fun x hx => h x (List.mem_cons_of_mem a hx))

/-- Duplicate-free image of a list (the `Finset.image` of the draft). -/
def imageNat {α : Type u} (f : α → Nat) : List α → List Nat
  | [] => []
  | a :: l => if f a ∈ imageNat f l then imageNat f l else f a :: imageNat f l

theorem mem_imageNat {α : Type u} {f : α → Nat} {l : List α} {x : Nat} :
    x ∈ imageNat f l ↔ ∃ a ∈ l, f a = x := by
  induction l with
  | nil => simp [imageNat]
  | cons a l' ih =>
    rw [imageNat]
    by_cases h : f a ∈ imageNat f l'
    · rw [if_pos h]
      constructor
      · intro hx
        rcases ih.mp hx with ⟨b, hb, hfb⟩
        exact ⟨b, List.mem_cons_of_mem a hb, hfb⟩
      · rintro ⟨b, hb, hfb⟩
        rcases List.mem_cons.mp hb with hba | hb'
        · subst hba
          rw [hfb] at h
          exact h
        · exact ih.mpr ⟨b, hb', hfb⟩
    · rw [if_neg h]
      constructor
      · intro hx
        rcases List.mem_cons.mp hx with hxa | hx'
        · exact ⟨a, List.mem_cons_self, hxa.symm⟩
        · rcases ih.mp hx' with ⟨b, hb, hfb⟩
          exact ⟨b, List.mem_cons_of_mem a hb, hfb⟩
      · rintro ⟨b, hb, hfb⟩
        rcases List.mem_cons.mp hb with hba | hb'
        · subst hba
          exact List.mem_cons.mpr (Or.inl hfb.symm)
        · exact List.mem_cons.mpr (Or.inr (ih.mpr ⟨b, hb', hfb⟩))

theorem nodup_imageNat {α : Type u} (f : α → Nat) (l : List α) :
    (imageNat f l).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a l' ih =>
    rw [imageNat]
    by_cases h : f a ∈ imageNat f l'
    · rw [if_pos h]; exact ih
    · rw [if_neg h, List.nodup_cons]; exact ⟨h, ih⟩

theorem imageNat_subset {α : Type u} {f : α → Nat} {l : List α} {S : List Nat}
    (h : ∀ a ∈ l, f a ∈ S) : imageNat f l ⊆ S := by
  intro x hx
  rcases mem_imageNat.mp hx with ⟨a, ha, rfl⟩
  exact h a ha

/-! ## Rational helpers -/

theorem rat_zero_le_one : (0 : Rat) ≤ 1 := by
  rw [Rat.le_iff]; decide

theorem rat_one_pos : (0 : Rat) < 1 := by
  rw [Rat.lt_iff]; decide

end ParityNogo
