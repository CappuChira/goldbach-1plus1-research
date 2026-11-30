/-!
# Clpf.Walsh -- the finite Bohr almost-periodic floor (the formalizable core of CLPF)

Wave 5C proposed the "coefficient-level parity floor" (CLPF) No-Go principle:

> for a Dirichlet series whose non-trivial poles all sit on `Re s = sigma_0`, the sharp
> coefficient is `a_N = N^{sigma_0} * D(log N) + o(N^{sigma_0})` with `D` a nonzero
> almost-periodic (trigonometric-polynomial) function; hence `a_N = o(N^{sigma_0})`
> is impossible unless every Bohr coefficient cancels exactly.

The engine is one lemma: the mean square of a trigonometric polynomial equals the
sum of the squared absolute values of its Bohr coefficients, so

    sup |D| >= sqrt(sum |c_k|^2),   and   |D| >= sqrt(sum |c_k|^2 / 2)
    on a set of positive density,

unless all coefficients cancel.  This file proves a *finite, exact, integer* model of
that lemma with **zero Mathlib** (Lean 4 core only): Walsh trigonometric polynomials on
the finite group `(Z/2)^d`, whose characters `chi_m(t) = (-1)^{|m \ t|}` take only the
values `+1, -1`.  The finite-group Parseval identity

    sum_{t in (Z/2)^d} D(t)^2 = 2^d * sum_m c_m^2      (distinct frequencies)

is an exact integer identity, so the floor theorem is kernel-checkable without any
limit process, real number or square root.

Relation to the continuous statement (see `README.md` and `wave6c_clpf_floor.py`):
* `mean_t |2 Re sum_j c_j e^{i w_j t}|^2 = 2 sum_j |c_j|^2` is the continuous analogue;
  here "discrete time + finite group" replaces "long window";
* the hypothesis "distinct frequencies" (`NodupMask`) is exactly the statement that
  equal frequencies add *coherently*; without it the floor can vanish, and
  `dup_cancel` is the explicit counterexample.  This is the formal counterpart of the
  "unless D is identically zero" exception in the CLPF principle.

Every theorem below depends only on Lean's three standard axioms.
-/

namespace Clpf

/-! ## 1. The sampling group (Z/2)^d and its +-1 characters -/

/-- Elements of `(Z/2)^d`: boolean vectors of length `d`. -/
abbrev Bit (d : Nat) := Fin d → Bool

/-- All `2^d` boolean vectors. -/
def allVecs : (d : Nat) → List (Bit d)
  | 0 => [fun i => Fin.elim0 i]
  | d + 1 =>
    (allVecs d).map (fun t i => Fin.cases false t i) ++
    (allVecs d).map (fun t i => Fin.cases true t i)

theorem allVecs_succ (d : Nat) :
    allVecs (d + 1) =
      (allVecs d).map (fun t i => Fin.cases false t i) ++
      (allVecs d).map (fun t i => Fin.cases true t i) := rfl

theorem length_allVecs : ∀ d : Nat, (allVecs d).length = 2 ^ d
  | 0 => rfl
  | d + 1 => by
    rw [allVecs_succ, List.length_append, List.length_map, List.length_map, length_allVecs d,
      Nat.pow_succ]
    omega

/-- The sign contributed by one bit: `-1` exactly when the frequency bit is set and the
sample bit is not. -/
def sgn (m0 t0 : Bool) : Int := if m0 = true ∧ t0 = false then -1 else 1

/-- The Walsh character `chi_m(t) = prod_i sgn(m_i, t_i)`, defined by recursion on `d`. -/
def chi : {d : Nat} → Bit d → Bit d → Int
  | 0, _, _ => 1
  | d + 1, m, t => sgn (m 0) (t 0) * chi (fun i => m i.succ) (fun i => t i.succ)

theorem sgn_sq (a b : Bool) : sgn a b * sgn a b = 1 := by
  cases a <;> cases b <;> decide

theorem sgn_true (a : Bool) : sgn a true = 1 := by
  cases a <;> decide

theorem sgn_false (a : Bool) : sgn a false = if a = true then -1 else 1 := by
  cases a <;> decide

theorem sgn_false_mul_of_ne {a b : Bool} (h : a ≠ b) : sgn a false * sgn b false = -1 := by
  cases a <;> cases b <;> simp_all [sgn]

theorem natAbs_sgn (a b : Bool) : (sgn a b).natAbs = 1 := by
  cases a <;> cases b <;> decide

theorem chi_cons {d : Nat} (m : Bit (d + 1)) (b : Bool) (t : Bit d) :
    chi m (fun i => Fin.cases b t i) = sgn (m 0) b * chi (fun i => m i.succ) t := by
  rw [chi]
  have h0 : Fin.cases b t 0 = b := rfl
  have hs : (fun i => Fin.cases b t i.succ) = t := by
    funext i
    rfl
  rw [h0, hs]

theorem natAbs_chi : ∀ {d : Nat} (m t : Bit d), (chi m t).natAbs = 1
  | 0, _, _ => rfl
  | d + 1, m, t => by
    rw [chi, Int.natAbs_mul, natAbs_sgn,
      natAbs_chi (fun i => m i.succ) (fun i => t i.succ), Nat.one_mul]

theorem sgn_sq_chi : ∀ {d : Nat} (m t : Bit d), chi m t * chi m t = 1
  | 0, _, _ => rfl
  | d + 1, m, t => by
    have h1 : chi m t * chi m t =
        (sgn (m 0) (t 0) * sgn (m 0) (t 0)) *
          (chi (fun i => m i.succ) (fun i => t i.succ) *
            chi (fun i => m i.succ) (fun i => t i.succ)) := by
      rw [chi]
      ac_rfl
    rw [h1, sgn_sq, sgn_sq_chi (fun i => m i.succ) (fun i => t i.succ), Int.mul_one]

/-! ## 2. Small list helpers (core Lean only) -/

private theorem sum_map_mul_left' {α : Type} (c : Int) (f : α → Int) : ∀ l : List α,
    (l.map (fun x => c * f x)).sum = c * (l.map f).sum
  | [] => by simp
  | x :: l => by
    simp only [List.map_cons, List.sum_cons, sum_map_mul_left' c f l, Int.mul_add]

private theorem natCast_sum {α : Type} (f : α → Nat) : ∀ l : List α,
    ((l.map f).sum : Int) = (l.map (fun x => (f x : Int))).sum
  | [] => rfl
  | x :: l => by
    simp only [List.map_cons, List.sum_cons, natCast_sum f l, Int.natCast_add]

private theorem sum_map_add' {α : Type} (f g : α → Int) : ∀ l : List α,
    (l.map (fun x => f x + g x)).sum = (l.map f).sum + (l.map g).sum
  | [] => by simp
  | x :: l => by
    simp only [List.map_cons, List.sum_cons, sum_map_add' f g l]
    omega

private theorem sum_const' {α : Type} : ∀ (l : List α) (c : Int),
    (l.map (fun _ => c)).sum = (l.length : Int) * c
  | [], _ => by simp
  | _ :: l, c => by
    simp only [List.map_cons, List.sum_cons, sum_const' l c, List.length_cons]
    have hlen : ((l.length + 1 : Nat) : Int) = (l.length : Int) + 1 := by omega
    rw [hlen, Int.add_mul, Int.one_mul]
    omega

private theorem sum_le_const_of {α : Type} (f : α → Int) (c : Int) : ∀ l : List α,
    (∀ x ∈ l, f x ≤ c) → (l.map f).sum ≤ (l.length : Int) * c
  | [], _ => by simp
  | x :: l, h => by
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    have h1 := h x (List.mem_cons_self)
    have h2 := sum_le_const_of f c l (fun y hy => h y (List.mem_cons_of_mem x hy))
    have hlen : ((l.length + 1 : Nat) : Int) = (l.length : Int) + 1 := by omega
    rw [hlen, Int.add_mul, Int.one_mul]
    omega

private theorem sum_swap {α β : Type} (f : α → β → Int) : ∀ (l : List α) (l' : List β),
    (l.map (fun i => (l'.map (fun j => f i j)).sum)).sum =
      (l'.map (fun j => (l.map (fun i => f i j)).sum)).sum
  | [], l' => by
    simp only [List.map_nil, List.sum_nil]
    rw [sum_const']
    simp
  | a :: l, l' => by
    simp only [List.map_cons, List.sum_cons, sum_swap f l l']
    rw [sum_map_add']

private theorem sum_eq_zero_of {α : Type} (f : α → Int) : ∀ l : List α,
    (∀ x ∈ l, f x = 0) → (l.map f).sum = 0
  | [], _ => rfl
  | x :: l, h => by
    simp only [List.map_cons, List.sum_cons, h x (List.mem_cons_self)]
    rw [Int.zero_add]
    exact sum_eq_zero_of f l (fun y hy => h y (List.mem_cons_of_mem x hy))

/-! ## 3. Orthogonality of the characters -/

theorem bit_eq_iff {d : Nat} (m m' : Bit (d + 1)) :
    m = m' ↔ m 0 = m' 0 ∧
      (fun i : Fin d => m i.succ) = (fun i : Fin d => m' i.succ) := by
  constructor
  · intro h
    exact ⟨by rw [h], by rw [h]⟩
  · rintro ⟨h0, h1⟩
    funext i
    refine Fin.cases ?_ ?_ i
    · exact h0
    · intro j
      exact congrFun h1 j

/-- `sum_t chi_m(t)^2 = 2^d`. -/
theorem sum_chi_mul_eq : ∀ (d : Nat) (m : Bit d),
    ((allVecs d).map (fun t => chi m t * chi m t)).sum = (2 ^ d : Int)
  | 0, _ => by simp [allVecs, chi]
  | d + 1, m => by
    rw [allVecs_succ, List.map_append, List.sum_append, List.map_map, List.map_map]
    have hcomp : ∀ b : Bool,
        (allVecs d).map ((fun t => chi m t * chi m t) ∘ fun t i => Fin.cases b t i) =
          (allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
            chi m (fun i => Fin.cases b t i)) := fun b =>
      List.map_congr_left (fun t _ => rfl)
    rw [hcomp false, hcomp true]
    have hhalf : ∀ b : Bool,
        ((allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
          chi m (fun i => Fin.cases b t i))).sum =
        ((allVecs d).map (fun t => chi (fun i : Fin d => m i.succ) t *
          chi (fun i : Fin d => m i.succ) t)).sum := by
      intro b
      have hmap : (allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
          chi m (fun i => Fin.cases b t i)) =
          (allVecs d).map (fun t => chi (fun i : Fin d => m i.succ) t *
            chi (fun i : Fin d => m i.succ) t) :=
        List.map_congr_left (fun t _ => by
          rw [chi_cons]
          have h1 : sgn (m 0) b * chi (fun i : Fin d => m i.succ) t *
              (sgn (m 0) b * chi (fun i : Fin d => m i.succ) t) =
              (sgn (m 0) b * sgn (m 0) b) *
                (chi (fun i : Fin d => m i.succ) t *
                  chi (fun i : Fin d => m i.succ) t) := by ac_rfl
          rw [h1, sgn_sq, Int.one_mul])
      rw [hmap]
    rw [hhalf false, hhalf true, sum_chi_mul_eq d (fun i => m i.succ)]
    have hp : (2 : Int) ^ (d + 1) = 2 ^ d + 2 ^ d := by
      rw [Int.pow_succ]
      omega
    omega

/-- `sum_t chi_m(t) chi_{m'}(t) = 0` for distinct frequencies. -/
theorem sum_chi_mul_ne : ∀ (d : Nat) (m m' : Bit d), m ≠ m' →
    ((allVecs d).map (fun t => chi m t * chi m' t)).sum = 0
  | 0, m, m', h => by
    have heq : m = m' := by
      funext i
      exact Fin.elim0 i
    exact absurd heq h
  | d + 1, m, m', h => by
    rw [allVecs_succ, List.map_append, List.sum_append, List.map_map, List.map_map]
    have hcomp : ∀ b : Bool,
        (allVecs d).map ((fun t => chi m t * chi m' t) ∘ fun t i => Fin.cases b t i) =
          (allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
            chi m' (fun i => Fin.cases b t i)) := fun b =>
      List.map_congr_left (fun t _ => rfl)
    rw [hcomp false, hcomp true]
    have hhalf : ∀ b : Bool,
        ((allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
          chi m' (fun i => Fin.cases b t i))).sum =
        (sgn (m 0) b * sgn (m' 0) b) *
          ((allVecs d).map (fun t => chi (fun i : Fin d => m i.succ) t *
            chi (fun i : Fin d => m' i.succ) t)).sum := by
      intro b
      have hmap : (allVecs d).map (fun t => chi m (fun i => Fin.cases b t i) *
          chi m' (fun i => Fin.cases b t i)) =
          (allVecs d).map (fun t => (sgn (m 0) b * sgn (m' 0) b) *
            (chi (fun i : Fin d => m i.succ) t *
              chi (fun i : Fin d => m' i.succ) t)) :=
        List.map_congr_left (fun t _ => by
          rw [chi_cons, chi_cons]
          ac_rfl)
      rw [hmap, sum_map_mul_left' (sgn (m 0) b * sgn (m' 0) b)
        (fun t => chi (fun i : Fin d => m i.succ) t *
          chi (fun i : Fin d => m' i.succ) t) (allVecs d)]
    rw [hhalf false, hhalf true]
    by_cases hb : m 0 = m' 0
    · have htail : (fun i : Fin d => m i.succ) ≠ (fun i : Fin d => m' i.succ) := fun ht =>
        h ((bit_eq_iff m m').mpr ⟨hb, ht⟩)
      rw [sum_chi_mul_ne d _ _ htail]
      have hs1 : sgn (m 0) false * sgn (m' 0) false = 1 := by
        rw [hb]
        exact sgn_sq _ _
      have hs2 : sgn (m 0) true * sgn (m' 0) true = 1 := by
        rw [sgn_true, sgn_true, Int.mul_one]
      rw [hs1, hs2]
      omega
    · have hs1 : sgn (m 0) false * sgn (m' 0) false = -1 := sgn_false_mul_of_ne hb
      have hs2 : sgn (m 0) true * sgn (m' 0) true = 1 := by
        rw [sgn_true, sgn_true, Int.mul_one]
      rw [hs1, hs2]
      omega

/-! ## 4. Trigonometric polynomials and the finite Parseval identity -/

/-- The finite trigonometric polynomial `D_l(t) = sum_{(m,a) in l} a * chi_m(t)`. -/
def D {d : Nat} (l : List (Bit d × Int)) (t : Bit d) : Int :=
  (l.map (fun p => p.2 * chi p.1 t)).sum

/-- The frequencies (masks) occurring in `l` are pairwise distinct. -/
def NodupMask {d : Nat} (l : List (Bit d × Int)) : Prop :=
  (l.map Prod.fst).Nodup

theorem nodupMask_cons {d : Nat} {m : Bit d} {a : Int} {l : List (Bit d × Int)}
    (h : NodupMask ((m, a) :: l)) : NodupMask l ∧ m ∉ l.map Prod.fst := by
  unfold NodupMask at h ⊢
  unfold List.Nodup at h ⊢
  simp only [List.map_cons] at h
  rw [List.pairwise_cons] at h
  refine ⟨h.2, ?_⟩
  intro hm
  obtain ⟨p, hp, hpm⟩ := List.mem_map.mp hm
  exact h.1 p.1 (List.mem_map_of_mem hp) hpm.symm

/-- `sum_t D_l(t) chi_m(t) = 0` when `m` is not a frequency of `l`. -/
theorem sum_D_mul_chi {d : Nat} (l : List (Bit d × Int)) (m : Bit d)
    (h : m ∉ l.map Prod.fst) :
    ((allVecs d).map (fun t => D l t * chi m t)).sum = 0 := by
  have h1 : ∀ t, D l t * chi m t = (l.map (fun p => p.2 * (chi p.1 t * chi m t))).sum := by
    intro t
    unfold D
    induction l with
    | nil => simp
    | cons q l ih =>
      simp only [List.map_cons, List.sum_cons]
      rw [Int.add_mul, ih (fun hm => h (by simpa using List.mem_cons_of_mem (y := Prod.fst q) hm))]
      ac_rfl
  have h2 : ((allVecs d).map (fun t => D l t * chi m t)).sum =
      (l.map (fun p => p.2 * (((allVecs d).map (fun t => chi p.1 t * chi m t)).sum))).sum := by
    rw [List.map_congr_left (fun t _ => h1 t)]
    rw [sum_swap (fun t p => p.2 * (chi p.1 t * chi m t)) (allVecs d) l]
    congr 1
    refine List.map_congr_left (fun p _ => ?_)
    rw [sum_map_mul_left' p.2 (fun t => chi p.1 t * chi m t) (allVecs d)]
  rw [h2]
  refine sum_eq_zero_of _ l ?_
  intro p hp
  rw [sum_chi_mul_ne d p.1 m ?_, Int.mul_zero]
  intro heq
  exact h (heq ▸ List.mem_map_of_mem hp)

/-- **Finite Parseval identity**: for pairwise distinct frequencies the mean square
energy equals `2^d` times the sum of the squared Bohr coefficients. -/
theorem parseval {d : Nat} : ∀ l : List (Bit d × Int), NodupMask l →
    ((allVecs d).map (fun t => D l t * D l t)).sum =
      (2 ^ d : Int) * (l.map (fun p => p.2 * p.2)).sum
  | [], _ => by
    simp only [D, List.map_nil, List.sum_nil, Int.zero_mul]
    rw [sum_const']
    simp
  | (m, a) :: l, h => by
    obtain ⟨hnodup, hnot⟩ := nodupMask_cons h
    have hD : ∀ t, D ((m, a) :: l) t = a * chi m t + D l t := by
      intro t
      simp only [D, List.map_cons, List.sum_cons]
    have hsq : ∀ t, D ((m, a) :: l) t * D ((m, a) :: l) t =
        (a * chi m t) * (a * chi m t) + 2 * a * (D l t * chi m t) + D l t * D l t := by
      intro t
      rw [hD t]
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have h2 : (2 : Int) * a * (D l t * chi m t) =
          a * (D l t * chi m t) + a * (D l t * chi m t) := by
        rw [Int.mul_assoc, show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul]
      have h3 : a * chi m t * D l t = a * (D l t * chi m t) := by ac_rfl
      have h4 : D l t * (a * chi m t) = a * (D l t * chi m t) := by ac_rfl
      rw [h2, h3, h4]
      ac_rfl
    have hA : ((allVecs d).map (fun t => D ((m, a) :: l) t * D ((m, a) :: l) t)).sum =
        ((allVecs d).map (fun t => (a * chi m t) * (a * chi m t))).sum +
        ((allVecs d).map (fun t => 2 * a * (D l t * chi m t))).sum +
        ((allVecs d).map (fun t => D l t * D l t)).sum := by
      rw [List.map_congr_left (fun t _ => hsq t)]
      induction (allVecs d) with
      | nil => simp
      | cons t ts ih =>
        simp only [List.map_cons, List.sum_cons, ih]
        omega
    have hB : ((allVecs d).map (fun t => 2 * a * (D l t * chi m t))).sum =
        2 * a * (((allVecs d).map (fun t => D l t * chi m t)).sum) := by
      rw [sum_map_mul_left' (2 * a) (fun t => D l t * chi m t) (allVecs d)]
    have hC : ((allVecs d).map (fun t => (a * chi m t) * (a * chi m t))).sum =
        (2 ^ d : Int) * (a * a) := by
      have hfun : (fun t => (a * chi m t) * (a * chi m t)) =
          (fun t => (a * a) * (chi m t * chi m t)) := by
        funext t
        ac_rfl
      rw [hfun, sum_map_mul_left' (a * a) (fun t => chi m t * chi m t) (allVecs d),
        sum_chi_mul_eq d m]
      ac_rfl
    rw [hA, hB, hC, sum_D_mul_chi l m hnot, parseval l hnodup]
    simp only [List.map_cons, List.sum_cons]
    rw [Int.mul_zero, Int.add_zero, ← Int.mul_add]

/-! ## 5. The floor: sup >= l2, positive density, and the necessity of distinctness -/

/-- **Floor theorem**: some sample point has `D(t)^2 >= sum_m c_m^2`. -/
theorem sup_floor {d : Nat} (l : List (Bit d × Int)) (h : NodupMask l) :
    ∃ t ∈ allVecs d, (l.map (fun p => p.2 * p.2)).sum ≤ D l t * D l t := by
  apply Classical.byContradiction
  intro hcon
  have hlt : ∀ t ∈ allVecs d, D l t * D l t < (l.map (fun p => p.2 * p.2)).sum := by
    intro t ht
    have hge : ¬ ((l.map (fun p => p.2 * p.2)).sum ≤ D l t * D l t) :=
      fun hge => hcon ⟨t, ht, hge⟩
    omega
  have hle : ((allVecs d).map (fun t => D l t * D l t)).sum ≤
      ((allVecs d).map (fun _ => (l.map (fun p => p.2 * p.2)).sum - 1)).sum := by
    have hstep : ∀ (ts : List (Bit d)),
        (∀ t ∈ ts, D l t * D l t ≤ (l.map (fun p => p.2 * p.2)).sum - 1) →
        (ts.map (fun t => D l t * D l t)).sum ≤
          (ts.map (fun _ => (l.map (fun p => p.2 * p.2)).sum - 1)).sum := by
      intro ts
      induction ts with
      | nil => intro _; simp
      | cons t ts ih =>
        intro hh
        simp only [List.map_cons, List.sum_cons]
        have h1 := hh t (List.mem_cons_self)
        have h2 := ih (fun x hx => hh x (List.mem_cons_of_mem t hx))
        omega
    exact hstep (allVecs d) (fun t ht => by
      have := hlt t ht
      omega)
  rw [sum_const' (allVecs d), length_allVecs] at hle
  have hp := parseval l h
  rw [hp] at hle
  have hcast : ((2 ^ d : Nat) : Int) = (2 : Int) ^ d := Int.natCast_pow 2 d
  rw [hcast] at hle
  have hN : (1 : Int) ≤ (2 : Int) ^ d := by
    exact_mod_cast Nat.one_le_two_pow (n := d)
  have hexp : (2 : Int) ^ d * ((l.map (fun p => p.2 * p.2)).sum - 1) =
      (2 : Int) ^ d * (l.map (fun p => p.2 * p.2)).sum - (2 : Int) ^ d := by
    rw [Int.mul_sub, Int.mul_one]
  omega

/-- **Positive-density floor**: with `S = sum c_m^2` and `L = sum |c_m|`, the number of
sample points with `2 D(t)^2 >= S` is at least `2^d (S+1) / (2 L^2 - S + 1)`; in
particular it is positive. -/
theorem density_floor {d : Nat} (l : List (Bit d × Int)) (h : NodupMask l) :
    (((allVecs d).filter (fun t => decide (2 * (D l t * D l t) ≥
        (l.map (fun p => p.2 * p.2)).sum))).length : Int) *
        (2 * ((l.map (fun p => p.2.natAbs)).sum : Int) * ((l.map (fun p => p.2.natAbs)).sum : Int) -
          (l.map (fun p => p.2 * p.2)).sum + 1) ≥
      ((2 ^ d : Nat) : Int) * ((l.map (fun p => p.2 * p.2)).sum + 1) := by
  let S : Int := (l.map (fun p => p.2 * p.2)).sum
  let L : Int := (l.map (fun p => (p.2.natAbs : Int))).sum
  let P : Bit d → Bool := fun t => decide (2 * (D l t * D l t) ≥ S)
  have hsq : ∀ t, D l t * D l t ≤ L * L := by
    intro t
    have hnat : (D l t).natAbs ≤ (l.map (fun p => p.2.natAbs)).sum := by
      unfold D
      clear h S L P
      induction l with
      | nil => simp
      | cons p l ih =>
        simp only [List.map_cons, List.sum_cons]
        have h1 := Int.natAbs_add_le (p.2 * chi p.1 t)
          ((l.map (fun q => q.2 * chi q.1 t)).sum)
        have h2 : (p.2 * chi p.1 t).natAbs = p.2.natAbs := by
          rw [Int.natAbs_mul, natAbs_chi, Nat.mul_one]
        rw [h2] at h1
        exact Nat.le_trans h1 (Nat.add_le_add_left ih _)
    have hmul : (D l t).natAbs * (D l t).natAbs ≤
        (l.map (fun p => p.2.natAbs)).sum * (l.map (fun p => p.2.natAbs)).sum :=
      Nat.mul_le_mul hnat hnat
    have hcast : ((D l t).natAbs : Int) * ((D l t).natAbs : Int) = D l t * D l t := by
      exact_mod_cast Int.natAbs_mul_self (a := D l t)
    have hcast2 : (((l.map (fun p => p.2.natAbs)).sum *
        (l.map (fun p => p.2.natAbs)).sum : Nat) : Int) = L * L := by
      dsimp only [L]
      rw [Int.natCast_mul, natCast_sum]
    omega
  have hsplit : ∀ (ts : List (Bit d)),
      (ts.map (fun t => 2 * (D l t * D l t))).sum =
        ((ts.filter P).map (fun t => 2 * (D l t * D l t))).sum +
        ((ts.filter (fun t => !P t)).map (fun t => 2 * (D l t * D l t))).sum := by
    intro ts
    induction ts with
    | nil => simp
    | cons t ts ih =>
      by_cases hp : P t = true <;>
      · simp [List.filter, hp, ih]
        omega
  have hlen : ((allVecs d).filter P).length + ((allVecs d).filter (fun t => !P t)).length =
      (allVecs d).length := by
    induction (allVecs d) with
    | nil => simp
    | cons t ts ih =>
      by_cases hp : P t = true <;>
      · simp [List.filter, hp, ih]
        omega
  let A : Nat := ((allVecs d).filter P).length
  let B : Nat := ((allVecs d).filter (fun t => !P t)).length
  let N : Int := ((2 ^ d : Nat) : Int)
  have hgood : (((allVecs d).filter P).map (fun t => 2 * (D l t * D l t))).sum ≤
      (A : Int) * (2 * (L * L)) :=
    sum_le_const_of _ _ _ (fun t _ => by
      have := hsq t
      omega)
  have hbad : (((allVecs d).filter (fun t => !P t)).map
        (fun t => 2 * (D l t * D l t))).sum ≤
      (B : Int) * (S - 1) :=
    sum_le_const_of _ _ _ (fun t ht => by
      have hnp : P t = false := by
        have hmem := List.mem_filter.mp ht
        simpa using hmem.2
      have hlt : 2 * (D l t * D l t) < S := by
        dsimp only [P] at hnp
        simpa using hnp
      omega)
  have hp := parseval l h
  have htwo : (2 : Int) * (((allVecs d).map (fun t => D l t * D l t)).sum) =
      ((allVecs d).map (fun t => 2 * (D l t * D l t))).sum := by
    induction (allVecs d) with
    | nil => simp
    | cons t ts ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      omega
  rw [hp] at htwo
  have hN : N = (2 : Int) ^ d := Int.natCast_pow 2 d
  rw [← hN] at htwo
  have hsum := hsplit (allVecs d)
  rw [← htwo] at hsum
  have hAB : (A : Int) + (B : Int) = N := by
    have h := hlen
    rw [length_allVecs] at h
    dsimp only [A, B, N]
    omega
  have hS : 2 * (N * S) ≤ (A : Int) * (2 * (L * L)) + (B : Int) * (S - 1) := by
    rw [hsum]
    have hg := hgood
    have hb := hbad
    omega
  have hB : (B : Int) = N - (A : Int) := by omega
  rw [hB] at hS
  have hexpand : (N - (A : Int)) * (S - 1) = N * S - N - (A : Int) * S + (A : Int) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_one]
    omega
  rw [hexpand] at hS
  have hfin : N * (S + 1) ≤ (A : Int) * (2 * (L * L) - S + 1) := by
    have h1 : N * S + N = N * (S + 1) := by rw [Int.mul_add, Int.mul_one]
    have h2 : (A : Int) * (2 * (L * L)) - (A : Int) * S + (A : Int) =
        (A : Int) * (2 * (L * L) - S + 1) := by
      simp only [Int.mul_sub, Int.mul_add, Int.mul_one]
    omega
  have hassoc : 2 * (L * L) = 2 * L * L := by ac_rfl
  rw [hassoc] at hfin
  dsimp only [A, S, L, N, P] at hfin
  exact hfin

/-- The frequency hypothesis is necessary: with a repeated frequency the coefficients add
coherently and the floor can vanish. -/
theorem dup_cancel {d : Nat} (m : Bit d) (t : Bit d) : D [(m, 1), (m, -1)] t = 0 := by
  simp only [D, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Int.add_zero]
  omega

/-- **No-o(1) corollary**: if the Bohr coefficients are not all zero, `|D|` is at least
`1` somewhere (integers), so `D` cannot be small everywhere. -/
theorem no_small {d : Nat} (l : List (Bit d × Int)) (h : NodupMask l)
    (hS : 1 ≤ (l.map (fun p => p.2 * p.2)).sum) :
    ∃ t ∈ allVecs d, 1 ≤ (D l t).natAbs := by
  obtain ⟨t, ht, hle⟩ := sup_floor l h
  refine ⟨t, ht, ?_⟩
  have hpos : 1 ≤ D l t * D l t := by omega
  have hcast : ((D l t).natAbs : Int) * ((D l t).natAbs : Int) = D l t * D l t := by
    exact_mod_cast Int.natAbs_mul_self (a := D l t)
  have hnat : 1 ≤ ((D l t).natAbs : Int) := by
    apply Classical.byContradiction
    intro hc
    have : ((D l t).natAbs : Int) ≤ 0 := by omega
    have h0 : ((D l t).natAbs : Int) * ((D l t).natAbs : Int) ≤ 0 := by
      have hnn : (0 : Int) ≤ ((D l t).natAbs : Int) := Int.natCast_nonneg _
      have := Int.mul_nonpos_of_nonpos_of_nonneg this hnn
      exact this
    omega
  omega

end Clpf
