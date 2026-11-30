import ParityNogo.Sums

namespace ParityNogo

/-! ## FSS-0: the switched semiprime cost is the total mass -/

/-- **FSS-0** (Track B / Wave 3 lemma, zero Mathlib): for every occurring pair
`(q₁, q₂)` the double sieve needs `w q₁ + w q₂ ≥ 1`, so with non-negative
representation counts the switched semiprime sum is at least the total mass. -/
theorem fss0_switching_cost {S : List (Nat × Nat)} (w : Nat → Rat) (r : Nat → Nat → Rat)
    (hr : ∀ p q, 0 ≤ r p q)
    (hadm : ∀ pr ∈ S, 1 ≤ w pr.1 + w pr.2) :
    sumMap S (fun pr => r pr.1 pr.2) ≤ sumMap S (fun pr => (w pr.1 + w pr.2) * r pr.1 pr.2) := by
  refine sumMap_le_sumMap (fun pr hpr => ?_)
  have h1 : (1 : Rat) ≤ w pr.1 + w pr.2 := hadm pr hpr
  have hm := Rat.mul_le_mul_of_nonneg_right h1 (hr pr.1 pr.2)
  rw [Rat.one_mul] at hm
  exact hm

/-! ## Exact rational LP duality certificate

The auditor solves `max cᵀx  s.t.  A x ≥ b, x ≥ 0` and emits

* a primal witness `x ≥ 0` with `A x ≥ b` and `cᵀ x = φ`;
* a dual witness `lam ≥ 0` with `c + Aᵀlam ≤ 0` and `-bᵀlam = φ`.

The two theorems below turn those witnesses into a kernel-checked statement
that `φ` is the exact optimum of the LP (weak duality), so that the emitted
Lean file only has to `decide` finitely many rational inequalities. -/

/-- `x` is primal feasible for `max cᵀx  s.t.  A x ≥ b, x ≥ 0`. -/
def PrimalFeasible (m n : Nat) (A : Nat → Nat → Rat) (b : Nat → Rat) (x : Nat → Rat) : Prop :=
  (∀ i, i < m → b i ≤ sumMap (List.range n) (fun j => A i j * x j)) ∧
  (∀ j, j < n → 0 ≤ x j)

/-- `lam` is dual feasible for `max cᵀx  s.t.  A x ≥ b, x ≥ 0` (multipliers of the
`≥` rows are non-negative and `c + Aᵀlam ≤ 0`). -/
def DualFeasible (m n : Nat) (A : Nat → Nat → Rat) (c : Nat → Rat) (lam : Nat → Rat) : Prop :=
  (∀ j, j < n → c j + sumMap (List.range m) (fun i => A i j * lam i) ≤ 0) ∧
  (∀ i, i < m → 0 ≤ lam i)

/-- Boolean certificate form of `PrimalFeasible` (what the auditor emits). -/
def primalCheck (m n : Nat) (A : Nat → Nat → Rat) (b : Nat → Rat) (x : Nat → Rat) : Bool :=
  (List.range m).all (fun i => decide (b i ≤ sumMap (List.range n) (fun j => A i j * x j))) &&
  (List.range n).all (fun j => decide (0 ≤ x j))

/-- Boolean certificate form of `DualFeasible`. -/
def dualCheck (m n : Nat) (A : Nat → Nat → Rat) (c : Nat → Rat) (lam : Nat → Rat) : Bool :=
  (List.range n).all (fun j => decide (c j + sumMap (List.range m) (fun i => A i j * lam i) ≤ 0)) &&
  (List.range m).all (fun i => decide (0 ≤ lam i))

theorem primalFeasible_of_check (m n : Nat) (A : Nat → Nat → Rat) (b x : Nat → Rat)
    (h : primalCheck m n A b x = true) : PrimalFeasible m n A b x := by
  unfold primalCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun i hi => of_decide_eq_true (h.1 i (List.mem_range.mpr hi)),
    fun j hj => of_decide_eq_true (h.2 j (List.mem_range.mpr hj))⟩

theorem dualFeasible_of_check (m n : Nat) (A : Nat → Nat → Rat) (c lam : Nat → Rat)
    (h : dualCheck m n A c lam = true) : DualFeasible m n A c lam := by
  unfold dualCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun j hj => of_decide_eq_true (h.1 j (List.mem_range.mpr hj)),
    fun i hi => of_decide_eq_true (h.2 i (List.mem_range.mpr hi))⟩

/-- Weak duality: every primal feasible `x` satisfies `cᵀ x ≤ -bᵀ lam`. -/
theorem lp_weak_duality (m n : Nat) (A : Nat → Nat → Rat) (b c : Nat → Rat)
    (x lam : Nat → Rat) (hx : PrimalFeasible m n A b x) (hlam : DualFeasible m n A c lam) :
    sumMap (List.range n) (fun j => c j * x j) ≤ -(sumMap (List.range m) (fun i => b i * lam i)) := by
  let S : Nat → Rat := fun j => sumMap (List.range m) (fun i => A i j * lam i)
  have hsplit : sumMap (List.range n) (fun j => c j * x j)
      = sumMap (List.range n) (fun j => (c j + S j) * x j)
        - sumMap (List.range n) (fun j => S j * x j) := by
    rw [← sumMap_sub_distrib]
    exact sumMap_congr (fun j _ => by grind)
  have hpos : sumMap (List.range n) (fun j => (c j + S j) * x j) ≤ 0 := by
    have hz : sumMap (List.range n) (fun _ => (0 : Rat)) = 0 := sumMap_eq_zero (fun _ _ => rfl)
    rw [← hz]
    refine sumMap_le_sumMap (fun j hj => ?_)
    have hcj : c j + S j ≤ 0 := hlam.1 j (List.mem_range.mp hj)
    have hm := Rat.mul_le_mul_of_nonneg_right hcj (hx.2 j (List.mem_range.mp hj))
    rw [Rat.zero_mul] at hm
    exact hm
  have hmid : sumMap (List.range n) (fun j => S j * x j)
      = sumMap (List.range m) (fun i => lam i * sumMap (List.range n) (fun j => A i j * x j)) := by
    have h1 : sumMap (List.range n) (fun j => S j * x j)
        = sumMap (List.range n) (fun j => sumMap (List.range m) (fun i => A i j * lam i * x j)) := by
      refine sumMap_congr (fun j _ => ?_)
      rw [sumMap_mul]
    rw [h1]
    have h2 : sumMap (List.range n) (fun j => sumMap (List.range m) (fun i => A i j * lam i * x j))
        = sumMap (List.range m) (fun i => sumMap (List.range n) (fun j => A i j * lam i * x j)) :=
      dsum_comm (List.range n) (List.range m) (fun j i => A i j * lam i * x j)
    rw [h2]
    refine sumMap_congr (fun i _ => ?_)
    rw [mul_sumMap]
    refine sumMap_congr (fun j _ => ?_)
    grind
  have hlow : sumMap (List.range m) (fun i => b i * lam i)
      ≤ sumMap (List.range m) (fun i => lam i * sumMap (List.range n) (fun j => A i j * x j)) := by
    refine sumMap_le_sumMap (fun i hi => ?_)
    have hrow : b i ≤ sumMap (List.range n) (fun j => A i j * x j) := hx.1 i (List.mem_range.mp hi)
    have hm := Rat.mul_le_mul_of_nonneg_left hrow (hlam.2 i (List.mem_range.mp hi))
    grind
  have hfin : sumMap (List.range n) (fun j => c j * x j)
      ≤ 0 - sumMap (List.range n) (fun j => S j * x j) := by
    rw [hsplit]
    grind
  rw [hmid] at hfin
  grind

/-- **Exact LP optimum**: if the primal witness `x` and the dual witness `lam`
both attain the value `φ`, then `φ` is the optimum of `max cᵀx s.t. Ax ≥ b, x ≥ 0`. -/
theorem lp_optimum_certified (m n : Nat) (A : Nat → Nat → Rat) (b c : Nat → Rat)
    (x lam : Nat → Rat) (φ : Rat)
    (hx : PrimalFeasible m n A b x) (hlam : DualFeasible m n A c lam)
    (hprimal : sumMap (List.range n) (fun j => c j * x j) = φ)
    (hdual : -(sumMap (List.range m) (fun i => b i * lam i)) = φ) :
    (∀ x', PrimalFeasible m n A b x' → sumMap (List.range n) (fun j => c j * x' j) ≤ φ) ∧
    PrimalFeasible m n A b x ∧ sumMap (List.range n) (fun j => c j * x j) = φ := by
  refine ⟨?_, hx, hprimal⟩
  intro x' hx'
  have h := lp_weak_duality m n A b c x' lam hx' hlam
  rw [hdual] at h
  exact h

/-! ## Integer-scaled certificates (the form the auditor emits)

`Rat.add` / `Rat.mul` do not reduce in the kernel, so the emitted certificate
carries the LP data scaled by a common denominator `D`:

    A = a / D,  b = b' / D,  c = c' / D,  x = x' / D,  lam = lam' / D,

and every condition becomes an `Int` inequality that `decide` checks:

    rows     sum_j a i j * x' j  >=  D * b' i
    dual     D * c' j + sum_i a i j * lam' i  <=  0
    value    sum_j c' j * x' j  =  D * D * phi.

The theorem below is the weak-duality statement for that scaled system. -/

/-- Sum of an `Int`-valued function over a list. -/
def sumZ (l : List Nat) (f : Nat → Int) : Int := (l.map f).sum

theorem sumZ_nil (f : Nat → Int) : sumZ [] f = 0 := List.sum_nil

theorem sumZ_cons (a : Nat) (l : List Nat) (f : Nat → Int) :
    sumZ (a :: l) f = f a + sumZ l f := by
  simp [sumZ, List.sum_cons]

theorem sumZ_congr {l : List Nat} {f g : Nat → Int} (h : ∀ a ∈ l, f a = g a) :
    sumZ l f = sumZ l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [sumZ_cons, sumZ_cons, h a List.mem_cons_self,
      ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem sumZ_add_distrib (l : List Nat) (f g : Nat → Int) :
    sumZ l (fun a => f a + g a) = sumZ l f + sumZ l g := by
  induction l with
  | nil => rw [sumZ_nil, sumZ_nil, sumZ_nil]; grind
  | cons a l ih => rw [sumZ_cons, sumZ_cons, sumZ_cons, ih]; grind

theorem mul_sumZ (c : Int) (l : List Nat) (f : Nat → Int) :
    c * sumZ l f = sumZ l (fun a => c * f a) := by
  induction l with
  | nil => rw [sumZ_nil, sumZ_nil, Int.mul_zero]
  | cons a l ih => rw [sumZ_cons, Int.mul_add, ih, sumZ_cons]

theorem sumZ_mul (c : Int) (l : List Nat) (f : Nat → Int) :
    sumZ l f * c = sumZ l (fun a => f a * c) := by
  induction l with
  | nil => rw [sumZ_nil, sumZ_nil, Int.zero_mul]
  | cons a l ih => rw [sumZ_cons, Int.add_mul, ih, sumZ_cons]

theorem sumZ_comm (L M : List Nat) (f : Nat → Nat → Int) :
    sumZ L (fun a => sumZ M (fun b => f a b)) = sumZ M (fun b => sumZ L (fun a => f a b)) := by
  induction L with
  | nil =>
    rw [sumZ_nil]
    symm
    rw [sumZ_congr (l := M) (f := fun b => sumZ [] (fun a => f a b)) (g := fun _ => (0 : Int))
      (fun b _ => by rw [sumZ_nil])]
    induction M with
    | nil => rfl
    | cons b M' ih => rw [sumZ_cons, ih]; grind
  | cons a L' ih =>
    rw [sumZ_cons, ih, ← sumZ_add_distrib]
    refine sumZ_congr (fun b _ => ?_)
    rw [sumZ_cons]

theorem int_add_le_add {a b c d : Int} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d := by
  rcases h1.dest with ⟨n, hn⟩
  rcases h2.dest with ⟨m, hm⟩
  exact Int.le.intro (n + m) (by omega)

theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  rcases ha.dest with ⟨n, hn⟩
  rcases hb.dest with ⟨m, hm⟩
  refine Int.le.intro (n * m) ?_
  have h1 : a = (n : Int) := by omega
  have h2 : b = (m : Int) := by omega
  rw [h1, h2, Int.natCast_mul]
  omega

theorem int_mul_le_mul_of_nonneg_left {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    c * a ≤ c * b := by
  rcases h.dest with ⟨n, hn⟩
  rcases hc.dest with ⟨m, hm⟩
  have hc' : c = (m : Int) := by omega
  refine Int.le.intro (m * n) ?_
  have hb : b = a + (n : Int) := by omega
  rw [hb, Int.mul_add, hc', Int.natCast_mul]

theorem int_mul_le_mul_of_nonneg_right {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    a * c ≤ b * c := by
  rw [Int.mul_comm a c, Int.mul_comm b c]
  exact int_mul_le_mul_of_nonneg_left h hc

theorem int_le_of_mul_le_mul_left {a b c : Int} (h : c * a ≤ c * b) (hc : 0 < c) : a ≤ b := by
  by_cases hle : a ≤ b
  · exact hle
  · exfalso
    have hba : b < a := Int.lt_of_not_ge hle
    rcases hba.dest with ⟨n, hn⟩
    rcases hc.dest with ⟨m, hm⟩
    have hc' : c = ((m + 1 : Nat) : Int) := by omega
    have ha : a = b + ((n + 1 : Nat) : Int) := by omega
    have hpos : 0 < c * ((n + 1 : Nat) : Int) := by
      refine Int.lt.intro (n := m * (n + 1) + n) ?_
      rw [hc', ← Int.natCast_mul, Nat.succ_mul, Int.natCast_add, Int.natCast_add,
        Int.natCast_add]
      omega
    have hlt' : c * b < c * a := by
      rw [ha, Int.mul_add]
      rcases hpos.dest with ⟨k, hk⟩
      refine Int.lt.intro (n := k) ?_
      omega
    exact Int.not_le_of_gt hlt' h

theorem sumZ_le_sumZ {l : List Nat} {f g : Nat → Int} (h : ∀ a ∈ l, f a ≤ g a) :
    sumZ l f ≤ sumZ l g := by
  induction l with
  | nil => rw [sumZ_nil, sumZ_nil]; exact Int.le_refl 0
  | cons a l ih =>
    rw [sumZ_cons, sumZ_cons]
    exact int_add_le_add (h a List.mem_cons_self)
      (ih (fun x hx => h x (List.mem_cons_of_mem a hx)))

/-- Scaled primal feasibility (`A = a/D`, `b = b'/D`, `x = x'/D`, `D > 0`). -/
def PrimalFeasibleZ (m n : Nat) (D : Int) (a : Nat → Nat → Int) (b' x' : Nat → Int) : Prop :=
  (∀ i, i < m → D * b' i ≤ sumZ (List.range n) (fun j => a i j * x' j)) ∧
  (∀ j, j < n → 0 ≤ x' j)

/-- Scaled dual feasibility. -/
def DualFeasibleZ (m n : Nat) (D : Int) (a : Nat → Nat → Int) (c' lam' : Nat → Int) : Prop :=
  (∀ j, j < n → D * c' j + sumZ (List.range m) (fun i => a i j * lam' i) ≤ 0) ∧
  (∀ i, i < m → 0 ≤ lam' i)

/-- Boolean certificate form of `PrimalFeasibleZ` (what the auditor emits). -/
def primalCheckZ (m n : Nat) (D : Int) (a : Nat → Nat → Int) (b' x' : Nat → Int) : Bool :=
  (List.range m).all (fun i => decide (D * b' i ≤ sumZ (List.range n) (fun j => a i j * x' j))) &&
  (List.range n).all (fun j => decide (0 ≤ x' j))

/-- Boolean certificate form of `DualFeasibleZ`. -/
def dualCheckZ (m n : Nat) (D : Int) (a : Nat → Nat → Int) (c' lam' : Nat → Int) : Bool :=
  (List.range n).all (fun j =>
    decide (D * c' j + sumZ (List.range m) (fun i => a i j * lam' i) ≤ 0)) &&
  (List.range m).all (fun i => decide (0 ≤ lam' i))

theorem primalFeasibleZ_of_check (m n : Nat) (D : Int) (a : Nat → Nat → Int) (b' x' : Nat → Int)
    (h : primalCheckZ m n D a b' x' = true) : PrimalFeasibleZ m n D a b' x' := by
  unfold primalCheckZ at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun i hi => of_decide_eq_true (h.1 i (List.mem_range.mpr hi)),
    fun j hj => of_decide_eq_true (h.2 j (List.mem_range.mpr hj))⟩

theorem dualFeasibleZ_of_check (m n : Nat) (D : Int) (a : Nat → Nat → Int) (c' lam' : Nat → Int)
    (h : dualCheckZ m n D a c' lam' = true) : DualFeasibleZ m n D a c' lam' := by
  unfold dualCheckZ at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun j hj => of_decide_eq_true (h.1 j (List.mem_range.mpr hj)),
    fun i hi => of_decide_eq_true (h.2 i (List.mem_range.mpr hi))⟩

/-- Weak duality for the scaled system. -/
theorem lp_weak_duality_int (m n : Nat) (D : Int) (a : Nat → Nat → Int)
    (b' c' x' lam' : Nat → Int) (hD : 0 < D)
    (hx : PrimalFeasibleZ m n D a b' x') (hlam : DualFeasibleZ m n D a c' lam') :
    sumZ (List.range n) (fun j => c' j * x' j) ≤ -(sumZ (List.range m) (fun i => b' i * lam' i)) := by
  have h1 : D * sumZ (List.range n) (fun j => c' j * x' j)
      = sumZ (List.range n) (fun j => (D * c' j) * x' j) := by
    rw [mul_sumZ]
    exact sumZ_congr (fun j _ => by rw [Int.mul_assoc])
  have h2 : sumZ (List.range n) (fun j => (D * c' j) * x' j)
      ≤ sumZ (List.range n) (fun j => -(sumZ (List.range m) (fun i => a i j * lam' i)) * x' j) := by
    refine sumZ_le_sumZ (fun j hj => ?_)
    have hd := hlam.1 j (List.mem_range.mp hj)
    have hle : D * c' j ≤ -(sumZ (List.range m) (fun i => a i j * lam' i)) := by omega
    exact int_mul_le_mul_of_nonneg_right hle (hx.2 j (List.mem_range.mp hj))
  have hneg : ∀ (l : List Nat) (g : Nat → Int), -(sumZ l g) = sumZ l (fun j => -g j) := by
    intro l g
    induction l with
    | nil => rw [sumZ_nil, sumZ_nil]; grind
    | cons a l ih =>
      rw [sumZ_cons, sumZ_cons, Int.neg_add, ih]
  have h3 : sumZ (List.range n) (fun j => -(sumZ (List.range m) (fun i => a i j * lam' i)) * x' j)
      = -(sumZ (List.range m) (fun i => lam' i * sumZ (List.range n) (fun j => a i j * x' j))) := by
    have h3a : sumZ (List.range n) (fun j => -(sumZ (List.range m) (fun i => a i j * lam' i)) * x' j)
        = -(sumZ (List.range n) (fun j => sumZ (List.range m) (fun i => a i j * lam' i * x' j))) := by
      rw [hneg]
      refine sumZ_congr (fun j _ => ?_)
      rw [Int.neg_mul, sumZ_mul]
    rw [h3a, sumZ_comm]
    congr 1
    refine sumZ_congr (fun i _ => ?_)
    rw [mul_sumZ]
    exact sumZ_congr (fun j _ => by
      rw [Int.mul_assoc, Int.mul_comm (a i j) (lam' i * x' j), Int.mul_assoc,
        Int.mul_comm (x' j) (a i j)])
  have h4 : D * sumZ (List.range m) (fun i => b' i * lam' i)
      ≤ sumZ (List.range m) (fun i => lam' i * sumZ (List.range n) (fun j => a i j * x' j)) := by
    rw [mul_sumZ]
    refine sumZ_le_sumZ (fun i hi => ?_)
    have hr := hx.1 i (List.mem_range.mp hi)
    have hm := int_mul_le_mul_of_nonneg_left hr (hlam.2 i (List.mem_range.mp hi))
    have hcomm : lam' i * (D * b' i) = D * (b' i * lam' i) := by
      rw [← Int.mul_assoc (lam' i) D (b' i), Int.mul_comm (lam' i) D,
        Int.mul_assoc D (lam' i) (b' i), Int.mul_comm (lam' i) (b' i)]
    rw [hcomm] at hm
    exact hm
  have h5 : D * sumZ (List.range n) (fun j => c' j * x' j)
      ≤ D * (-(sumZ (List.range m) (fun i => b' i * lam' i))) := by
    rw [h1, Int.mul_neg]
    calc sumZ (List.range n) (fun j => (D * c' j) * x' j)
        ≤ sumZ (List.range n) (fun j => -(sumZ (List.range m) (fun i => a i j * lam' i)) * x' j) := h2
      _ = -(sumZ (List.range m) (fun i => lam' i * sumZ (List.range n) (fun j => a i j * x' j))) := h3
      _ ≤ -(D * sumZ (List.range m) (fun i => b' i * lam' i)) := by omega
  exact int_le_of_mul_le_mul_left h5 hD

/-- **Exact optimum, integer-scaled form**: with a primal and a dual witness
both attaining `phiZ`, every primal feasible vector has value `≤ phiZ`. -/
theorem lp_optimum_certified_int (m n : Nat) (D : Int) (a : Nat → Nat → Int)
    (b' c' x' lam' : Nat → Int) (phiZ : Int) (hD : 0 < D)
    (hx : PrimalFeasibleZ m n D a b' x') (hlam : DualFeasibleZ m n D a c' lam')
    (hprimal : sumZ (List.range n) (fun j => c' j * x' j) = phiZ)
    (hdual : -(sumZ (List.range m) (fun i => b' i * lam' i)) = phiZ) :
    (∀ x2, PrimalFeasibleZ m n D a b' x2 → sumZ (List.range n) (fun j => c' j * x2 j) ≤ phiZ) ∧
    PrimalFeasibleZ m n D a b' x' ∧ sumZ (List.range n) (fun j => c' j * x' j) = phiZ := by
  refine ⟨?_, hx, hprimal⟩
  intro x2 hx2
  have h := lp_weak_duality_int m n D a b' c' x2 lam' hD hx2 hlam
  rw [hdual] at h
  exact h

end ParityNogo
