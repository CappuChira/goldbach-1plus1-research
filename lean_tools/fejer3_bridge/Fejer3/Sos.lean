/-!
# Fejer3.Sos — the Fejér-3 universal-disc sum-of-squares certificate

With `c = cos (2πθ)` the Fejér-3 kernel `F₃(θ) = (e(θ) + e(2θ) + e(4θ))/3` satisfies

```
(4/5)² − |F₃(θ) − 1/5|² = (2/45)(1−c)·[24(1−c)(c+5/8)² + 2(c+27/32)² + 103/512]  ≥ 0
```

for every `c ≤ 1`.  Lean core has no reals, so everything is stated over `Int` (and, in
the last section, over `Rat`) with exact integer scaling.  The polynomial identities
T1, T3, T4 are proved by **reflection**: a tiny polynomial normaliser (`Poly`/`Expr`
below) is proved correct once and for all over an abstract ring, and each concrete
identity is then discharged by kernel computation of the two normal forms
(`by decide`).

No Mathlib and no additional assumptions: every proof term below is checked by the kernel.
-/

namespace Fejer3

/-! ## 1. A minimal polynomial reflection layer -/

/-- Polynomials over `R`, coefficients stored low-to-high. -/
abbrev Poly (R : Type) := List R

namespace Poly

variable {R : Type} [Add R] [Mul R] [Neg R] [OfNat R 0] [OfNat R 1]

/-- Horner evaluation of a low-to-high coefficient list. -/
def eval : Poly R → R → R
  | [], _ => 0
  | a :: p, x => a + x * eval p x

/-- Coefficient-wise addition (truncating at the longer list). -/
def add : Poly R → Poly R → Poly R
  | [], q => q
  | a :: p, [] => a :: p
  | a :: p, b :: q => (a + b) :: add p q

/-- `(a + x·p)·q = a·q + x·(p·q)`. -/
def mul : Poly R → Poly R → Poly R
  | [], _ => []
  | a :: p, q => add (q.map (fun b => a * b)) (0 :: mul p q)

/-- Coefficient-wise negation. -/
def neg (p : Poly R) : Poly R := p.map (fun a => -a)

/-- Subtraction. -/
def sub (p q : Poly R) : Poly R := add p (neg q)

/-- Monotone power. -/
def pow (p : Poly R) : Nat → Poly R
  | 0 => [1]
  | n + 1 => mul p (pow p n)

end Poly

/-- Drop trailing zero coefficients (the canonical form used in certificates). -/
def Poly.trim {R : Type} [DecidableEq R] [OfNat R 0] : Poly R → Poly R
  | [] => []
  | a :: p => if a = 0 ∧ Poly.trim p = [] then [] else a :: Poly.trim p

/-- Expression trees: the syntax of the polynomial identities we certify. -/
inductive Expr (R : Type) where
  | lit : R → Expr R
  | var : Expr R
  | add : Expr R → Expr R → Expr R
  | sub : Expr R → Expr R → Expr R
  | mul : Expr R → Expr R → Expr R
  | neg : Expr R → Expr R
  | pow : Expr R → Nat → Expr R

instance {R : Type} : Add (Expr R) := ⟨Expr.add⟩
instance {R : Type} : Sub (Expr R) := ⟨Expr.sub⟩
instance {R : Type} : Mul (Expr R) := ⟨Expr.mul⟩
instance {R : Type} : Neg (Expr R) := ⟨Expr.neg⟩
instance {R : Type} : Pow (Expr R) Nat := ⟨Expr.pow⟩

/-- Semantics of `Expr` in the ambient ring. -/
def Expr.eval {R : Type} [Add R] [Mul R] [Sub R] [Neg R] [Pow R Nat] : Expr R → R → R
  | .lit a, _ => a
  | .var, x => x
  | .add a b, x => a.eval x + b.eval x
  | .sub a b, x => a.eval x - b.eval x
  | .mul a b, x => a.eval x * b.eval x
  | .neg a, x => -a.eval x
  | .pow a n, x => (a.eval x) ^ n

/-- Normalisation of `Expr` to a coefficient list. -/
def Expr.norm {R : Type} [Add R] [Mul R] [Neg R] [OfNat R 0] [OfNat R 1] : Expr R → Poly R
  | .lit a => [a]
  | .var => [0, 1]
  | .add a b => Poly.add a.norm b.norm
  | .sub a b => Poly.sub a.norm b.norm
  | .mul a b => Poly.mul a.norm b.norm
  | .neg a => Poly.neg a.norm
  | .pow a n => Poly.pow a.norm n

/-- The ring laws needed to prove the normaliser correct.  Bundled as plain data
(Lean's core has no ring typeclass). -/
structure RingLaws (R : Type) [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] where
  add_zero : ∀ a : R, a + 0 = a
  zero_add : ∀ a : R, 0 + a = a
  add_comm : ∀ a b : R, a + b = b + a
  add_assoc : ∀ a b c : R, a + b + c = a + (b + c)
  add_left_comm : ∀ a b c : R, a + (b + c) = b + (a + c)
  mul_zero : ∀ a : R, a * 0 = 0
  zero_mul : ∀ a : R, 0 * a = 0
  mul_one : ∀ a : R, a * 1 = a
  one_mul : ∀ a : R, 1 * a = a
  mul_comm : ∀ a b : R, a * b = b * a
  mul_assoc : ∀ a b c : R, a * b * c = a * (b * c)
  mul_left_comm : ∀ a b c : R, a * (b * c) = b * (a * c)
  mul_add : ∀ a b c : R, a * (b + c) = a * b + a * c
  add_mul : ∀ a b c : R, (a + b) * c = a * c + b * c
  neg_mul : ∀ a b : R, -a * b = -(a * b)
  mul_neg : ∀ a b : R, a * -b = -(a * b)
  neg_add : ∀ a b : R, -(a + b) = -a + -b
  neg_zero : -(0 : R) = 0
  sub_eq_add_neg : ∀ a b : R, a - b = a + -b
  pow_zero : ∀ a : R, a ^ 0 = 1
  pow_succ : ∀ (a : R) (n : Nat), a ^ (n + 1) = a ^ n * a

/-! ### Correctness of the normaliser -/

/-- Interchange of the middle two summands. -/
theorem add_shuffle {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) (a b c d : R) :
    (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [S.add_assoc a b (c + d), ← S.add_assoc b c d, S.add_comm b c, S.add_assoc c b d,
    ← S.add_assoc a c (b + d)]

theorem Poly.eval_add {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) :
    ∀ (p q : Poly R) (x : R), Poly.eval (Poly.add p q) x = Poly.eval p x + Poly.eval q x := by
  intro p
  induction p with
  | nil => intro q x; simp [Poly.add, Poly.eval, S.zero_add]
  | cons a p ih =>
    intro q x
    cases q with
    | nil => simp [Poly.add, Poly.eval, S.add_zero]
    | cons b q =>
      simp only [Poly.add, Poly.eval, ih, S.mul_add]
      rw [add_shuffle S]

theorem Poly.eval_map_mul {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) (a : R) :
    ∀ (q : Poly R) (x : R), Poly.eval (q.map (fun b => a * b)) x = a * Poly.eval q x := by
  intro q
  induction q with
  | nil => intro x; simp [Poly.eval, S.mul_zero]
  | cons b q ih =>
    intro x
    simp only [List.map, Poly.eval, ih, S.mul_add]
    rw [S.mul_left_comm]

theorem Poly.eval_mul {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) :
    ∀ (p q : Poly R) (x : R), Poly.eval (Poly.mul p q) x = Poly.eval p x * Poly.eval q x := by
  intro p
  induction p with
  | nil => intro q x; simp [Poly.mul, Poly.eval, S.zero_mul]
  | cons a p ih =>
    intro q x
    simp only [Poly.mul, Poly.eval_add S, Poly.eval, Poly.eval_map_mul S, ih,
      S.zero_add, S.add_mul, S.mul_assoc]

theorem Poly.eval_neg {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) :
    ∀ (p : Poly R) (x : R), Poly.eval (Poly.neg p) x = -(Poly.eval p x) := by
  intro p
  induction p with
  | nil => intro x; simp [Poly.neg, Poly.eval, S.neg_zero]
  | cons a p ih =>
    intro x
    change Poly.eval ((-a) :: Poly.neg p) x = -(Poly.eval (a :: p) x)
    simp only [Poly.eval, ih x, S.mul_neg, S.neg_add]

theorem Poly.eval_sub {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) (p q : Poly R) (x : R) :
    Poly.eval (Poly.sub p q) x = Poly.eval p x - Poly.eval q x := by
  simp [Poly.sub, Poly.eval_add S, Poly.eval_neg S, S.sub_eq_add_neg]

theorem Poly.eval_pow {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) (p : Poly R) :
    ∀ (n : Nat) (x : R), Poly.eval (Poly.pow p n) x = (Poly.eval p x) ^ n := by
  intro n
  induction n with
  | zero => intro x; simp [Poly.pow, Poly.eval, S.mul_zero, S.add_zero, S.pow_zero]
  | succ n ih =>
    intro x
    simp only [Poly.pow, Poly.eval_mul S, ih]
    rw [S.mul_comm, ← S.pow_succ]

theorem Poly.eval_trim {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [DecidableEq R] [OfNat R 0] [OfNat R 1] (S : RingLaws R) :
    ∀ (p : Poly R) (x : R), Poly.eval (Poly.trim p) x = Poly.eval p x := by
  intro p
  induction p with
  | nil => intro x; rfl
  | cons a p ih =>
    intro x
    rw [Poly.trim]
    split
    · rename_i h
      obtain ⟨ha, hp⟩ := h
      have hp0 : Poly.eval p x = 0 := by rw [← ih x, hp]; rfl
      simp [Poly.eval, ha, hp0, S.mul_zero, S.zero_add]
    · rename_i h
      simp only [Poly.eval, ih x]

/-- The normaliser is correct in any ring. -/
theorem eval_norm {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) (e : Expr R) (x : R) :
    Poly.eval (Expr.norm e) x = e.eval x := by
  induction e with
  | lit a => simp [Expr.norm, Expr.eval, Poly.eval, S.mul_zero, S.add_zero]
  | var => simp [Expr.norm, Expr.eval, Poly.eval, S.mul_zero, S.add_zero, S.mul_one, S.zero_add]
  | add a b iha ihb => simp [Expr.norm, Expr.eval, Poly.eval_add S, iha, ihb]
  | sub a b iha ihb => simp [Expr.norm, Expr.eval, Poly.eval_sub S, iha, ihb]
  | mul a b iha ihb => simp [Expr.norm, Expr.eval, Poly.eval_mul S, iha, ihb]
  | neg a iha => simp [Expr.norm, Expr.eval, Poly.eval_neg S, iha]
  | pow a n iha => simp [Expr.norm, Expr.eval, Poly.eval_pow S, iha]

/-- Reflection: equal (trimmed) normal forms give equal values. -/
theorem expr_eq_of_norm_eq {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [DecidableEq R] [OfNat R 0] [OfNat R 1] (S : RingLaws R) {e₁ e₂ : Expr R}
    (h : Poly.trim (Expr.norm e₁) = Poly.trim (Expr.norm e₂)) (x : R) :
    e₁.eval x = e₂.eval x := by
  have h1 : Poly.eval (Poly.trim (Expr.norm e₁)) x = e₁.eval x := by
    rw [Poly.eval_trim S, eval_norm S]
  have h2 : Poly.eval (Poly.trim (Expr.norm e₂)) x = e₂.eval x := by
    rw [Poly.eval_trim S, eval_norm S]
  rw [← h1, ← h2, h]

/-- Reflection without trimming (for rings whose normal forms already agree
syntactically, e.g. `Rat`). -/
theorem expr_eq_of_norm_eq' {R : Type} [Add R] [Mul R] [Neg R] [Sub R] [Pow R Nat]
    [OfNat R 0] [OfNat R 1] (S : RingLaws R) {e₁ e₂ : Expr R}
    (h : Expr.norm e₁ = Expr.norm e₂) (x : R) : e₁.eval x = e₂.eval x := by
  rw [← eval_norm S, ← eval_norm S, h]

/-! ### The rings we use -/

/-- `Int` is a ring. -/
theorem intLaws : RingLaws Int where
  add_zero := Int.add_zero
  zero_add := Int.zero_add
  add_comm := Int.add_comm
  add_assoc := Int.add_assoc
  add_left_comm := Int.add_left_comm
  mul_zero := Int.mul_zero
  zero_mul := Int.zero_mul
  mul_one := Int.mul_one
  one_mul := Int.one_mul
  mul_comm := Int.mul_comm
  mul_assoc := Int.mul_assoc
  mul_left_comm := Int.mul_left_comm
  mul_add := Int.mul_add
  add_mul := Int.add_mul
  neg_mul := Int.neg_mul
  mul_neg := Int.mul_neg
  neg_add := fun a b => Int.neg_add (a := a) (b := b)
  neg_zero := Int.neg_zero
  sub_eq_add_neg := fun a b => Int.sub_eq_add_neg (a := a) (b := b)
  pow_zero := Int.pow_zero
  pow_succ := Int.pow_succ

/-! ## 2. The integer certificate -/

private def lit (n : Int) : Expr Int := .lit n
private def vx : Expr Int := .var

private def sosLhs : Expr Int :=
  lit 512 * (lit 24 * vx ^ 4 - lit 20 * vx ^ 3 - lit 28 * vx ^ 2 + lit 13 * vx + lit 11)

private def sosRhs : Expr Int :=
  (lit 1 - vx) *
    (lit 192 * (lit 1 - vx) * (lit 8 * vx + lit 5) ^ 2 + (lit 32 * vx + lit 27) ^ 2 + lit 103)

/-- **T1** — the Fejér-3 sum-of-squares identity, integer-scaled:
`512·P(c) = (1−c)·[192(1−c)(8c+5)² + (32c+27)² + 103]`. -/
theorem fejer3_sos_identity (c : Int) :
    512 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11) =
      (1 - c) * (192 * (1 - c) * (8 * c + 5) ^ 2 + (32 * c + 27) ^ 2 + 103) :=
  expr_eq_of_norm_eq intLaws (e₁ := sosLhs) (e₂ := sosRhs) (by decide) c

private theorem sq (a : Int) : a ^ 2 = a * a := by
  rw [show (2 : Nat) = 1 + 1 from rfl, Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem mul_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -a := by omega
    have hEq : a * a = -a * -a := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hEq]; exact Int.mul_nonneg h' h'

/-- **T2** — the certificate is nonnegative for every `c ≤ 1`. -/
theorem fejer3_sos_nonneg (c : Int) (h : c ≤ 1) :
    0 ≤ 512 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11) := by
  rw [fejer3_sos_identity]
  have h1 : 0 ≤ 1 - c := Int.sub_nonneg.mpr h
  have h2 : 0 ≤ (8 * c + 5) ^ 2 := by rw [sq]; exact mul_sq_nonneg _
  have h3 : 0 ≤ (32 * c + 27) ^ 2 := by rw [sq]; exact mul_sq_nonneg _
  have h4 : 0 ≤ 192 * (1 - c) * (8 * c + 5) ^ 2 :=
    Int.mul_nonneg (Int.mul_nonneg (by decide) h1) h2
  have h5 : 0 ≤ 192 * (1 - c) * (8 * c + 5) ^ 2 + (32 * c + 27) ^ 2 + 103 :=
    Int.add_nonneg (Int.add_nonneg h4 h3) (by decide)
  exact Int.mul_nonneg h1 h5

private def modLhs : Expr Int :=
  (lit 5 * (lit 8 * vx ^ 4 - lit 6 * vx ^ 2 + vx) - lit 3) ^ 2 +
    lit 25 * (lit 1 - vx ^ 2) * (lit 8 * vx ^ 3 - lit 2 * vx + lit 1) ^ 2

private def modRhs : Expr Int :=
  lit (-240) * vx ^ 4 + lit 200 * vx ^ 3 + lit 280 * vx ^ 2 - lit 130 * vx + lit 34

/-- **T3** — `225·|F₃(θ) − 1/5|²` in terms of `c = cos θ`, via the Chebyshev
polynomials `cos 2θ = 2c²−1`, `cos 4θ = 8c⁴−8c²+1`, `sin 2θ = s·2c`,
`sin 4θ = s(8c³−4c)` and `s² = 1−c²`. -/
theorem fejer3_modulus_identity (c : Int) :
    (5 * (8 * c ^ 4 - 6 * c ^ 2 + c) - 3) ^ 2 + 25 * (1 - c ^ 2) * (8 * c ^ 3 - 2 * c + 1) ^ 2 =
      -240 * c ^ 4 + 200 * c ^ 3 + 280 * c ^ 2 - 130 * c + 34 :=
  expr_eq_of_norm_eq intLaws (e₁ := modLhs) (e₂ := modRhs) (by decide) c

private def gapLhs : Expr Int := lit 144 - modRhs

private def gapRhs : Expr Int :=
  lit 10 * (lit 24 * vx ^ 4 - lit 20 * vx ^ 3 - lit 28 * vx ^ 2 + lit 13 * vx + lit 11)

/-- **T4** — the gap: `144 − 225·|F₃ − 1/5|² = 10·P(c)`. -/
theorem fejer3_gap_identity (c : Int) :
    144 - (-240 * c ^ 4 + 200 * c ^ 3 + 280 * c ^ 2 - 130 * c + 34) =
      10 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11) :=
  expr_eq_of_norm_eq intLaws (e₁ := gapLhs) (e₂ := gapRhs) (by decide) c

/-- `0 ≤ 10·P(c)` for `c ≤ 1`, obtained from T2 by cancelling the positive factor `512`. -/
private theorem ten_mul_P_nonneg (c : Int) (h : c ≤ 1) :
    0 ≤ 10 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11) := by
  have h512 : 0 ≤ 512 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11) :=
    fejer3_sos_nonneg c h
  have hmul : 512 * (10 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11)) =
      10 * (512 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11)) := by
    rw [← Int.mul_assoc, Int.mul_comm 512 10, Int.mul_assoc]
  have hpos : 0 ≤ 512 * (10 * (24 * c ^ 4 - 20 * c ^ 3 - 28 * c ^ 2 + 13 * c + 11)) := by
    rw [hmul]; exact Int.mul_nonneg (by decide) h512
  exact Int.le_of_mul_le_mul_left (by simpa [Int.mul_zero] using hpos) (by decide)

/-- **T5** — the Fejér-3 universal disc, integer form:
`225·|F₃(θ) − 1/5|² ≤ 144 = 225·(4/5)²` for every `c ≤ 1`. -/
theorem fejer3_universal_disk_int (c : Int) (h : c ≤ 1) :
    (5 * (8 * c ^ 4 - 6 * c ^ 2 + c) - 3) ^ 2 + 25 * (1 - c ^ 2) * (8 * c ^ 3 - 2 * c + 1) ^ 2 ≤ 144 := by
  rw [fejer3_modulus_identity]
  have hgap := fejer3_gap_identity c
  have hP := ten_mul_P_nonneg c h
  omega

/-! ## 3. The rational form

Core marks `Rat.add`, `Rat.mul`, `Rat.sub`, `Rat.inv` as `@[irreducible]`, so the
reflection certificates of section 1 cannot be *computed* over `Rat`.  Instead the
integer certificate is transported along the ring homomorphism `Int → Rat`. -/

/-- `Rat` is a ring. -/
theorem ratLaws : RingLaws Rat where
  add_zero := Rat.add_zero
  zero_add := Rat.zero_add
  add_comm := Rat.add_comm
  add_assoc := Rat.add_assoc
  add_left_comm := Rat.add_left_comm
  mul_zero := Rat.mul_zero
  zero_mul := Rat.zero_mul
  mul_one := Rat.mul_one
  one_mul := Rat.one_mul
  mul_comm := Rat.mul_comm
  mul_assoc := Rat.mul_assoc
  mul_left_comm := fun a b c => by rw [← Rat.mul_assoc, Rat.mul_comm a b, ← Rat.mul_assoc]
  mul_add := Rat.mul_add
  add_mul := Rat.add_mul
  neg_mul := Rat.neg_mul
  mul_neg := Rat.mul_neg
  neg_add := fun a b => Rat.neg_add
  neg_zero := by simp
  sub_eq_add_neg := Rat.sub_eq_add_neg
  pow_zero := Rat.pow_zero
  pow_succ := Rat.pow_succ

/-- Transport an expression along a map of its literals. -/
def Expr.map {R S : Type} (f : R → S) : Expr R → Expr S
  | .lit a => .lit (f a)
  | .var => .var
  | .add a b => .add (a.map f) (b.map f)
  | .sub a b => .sub (a.map f) (b.map f)
  | .mul a b => .mul (a.map f) (b.map f)
  | .neg a => .neg (a.map f)
  | .pow a n => .pow (a.map f) n

private theorem cast_zero : ((0 : Int) : Rat) = (0 : Rat) := rfl

private theorem cast_one : ((1 : Int) : Rat) = (1 : Rat) := rfl

private theorem cast_add (a b : Int) : ((a + b : Int) : Rat) = (a : Rat) + (b : Rat) := by
  rw [Rat.add_def']
  have h : (a : Rat).num * (b : Rat).den + (b : Rat).num * (a : Rat).den = a + b := by
    simp [Int.mul_one]
  have h2 : (a : Rat).den * (b : Rat).den = 1 := by simp
  rw [h, h2]
  exact (Rat.mkRat_self ((a + b : Int) : Rat)).symm

private theorem cast_mul (a b : Int) : ((a * b : Int) : Rat) = (a : Rat) * (b : Rat) := by
  rw [Rat.mul_def']
  have h : (a : Rat).num * (b : Rat).num = a * b := by simp
  have h2 : (a : Rat).den * (b : Rat).den = 1 := by simp
  rw [h, h2]
  exact (Rat.mkRat_self ((a * b : Int) : Rat)).symm

private theorem cast_neg (a : Int) : ((-a : Int) : Rat) = -(a : Rat) := rfl

private theorem map_add_cast : ∀ (p q : Poly Int),
    (Poly.add p q).map (Int.cast : Int → Rat) = Poly.add (p.map Int.cast) (q.map Int.cast)
  | [], _ => rfl
  | _ :: _, [] => rfl
  | a :: p, b :: q => by
    simp only [Poly.add, List.map]
    rw [cast_add, map_add_cast p q]

private theorem map_map_mul (a : Int) : ∀ (q : Poly Int),
    (q.map (fun b => a * b)).map (Int.cast : Int → Rat) =
      (q.map Int.cast).map (fun x => (a : Rat) * x)
  | [] => rfl
  | b :: q => by
    simp only [List.map]
    rw [cast_mul, map_map_mul a q]

private theorem map_mul_cast : ∀ (p q : Poly Int),
    (Poly.mul p q).map (Int.cast : Int → Rat) = Poly.mul (p.map Int.cast) (q.map Int.cast)
  | [], _ => rfl
  | a :: p, q => by
    simp only [Poly.mul, map_add_cast, map_map_mul, List.map, map_mul_cast p q, cast_zero]

private theorem map_neg_cast : ∀ (p : Poly Int),
    (Poly.neg p).map (Int.cast : Int → Rat) = Poly.neg (p.map Int.cast)
  | [] => rfl
  | a :: p => by
    have ih := map_neg_cast p
    simp only [Poly.neg, List.map] at ih ⊢
    rw [cast_neg, ih]

private theorem map_pow_cast (p : Poly Int) : ∀ (n : Nat),
    (Poly.pow p n).map (Int.cast : Int → Rat) = Poly.pow (p.map Int.cast) n
  | 0 => by simp [Poly.pow]
  | n + 1 => by simp only [Poly.pow, map_mul_cast, map_pow_cast p n]

private theorem norm_map_cast : ∀ (e : Expr Int),
    Expr.norm (e.map (Int.cast : Int → Rat)) = (Expr.norm e).map Int.cast
  | .lit _ => rfl
  | .var => rfl
  | .add a b => by
    simp only [Expr.map, Expr.norm, norm_map_cast a, norm_map_cast b, map_add_cast]
  | .sub a b => by
    simp only [Expr.map, Expr.norm, norm_map_cast a, norm_map_cast b, Poly.sub, map_add_cast,
      map_neg_cast]
  | .mul a b => by
    simp only [Expr.map, Expr.norm, norm_map_cast a, norm_map_cast b, map_mul_cast]
  | .neg a => by simp only [Expr.map, Expr.norm, norm_map_cast a, map_neg_cast]
  | .pow a n => by simp only [Expr.map, Expr.norm, norm_map_cast a, map_pow_cast]

/-- The gap identity over `Int`, padded with `0·c⁸` so that both normal forms have the
same length and the `Rat` certificate needs no trimming. -/
private def gapL : Expr Int := lit 256 * (lit 144 - modLhs) + lit 0 * vx ^ 8
private def gapR : Expr Int := lit 5 * sosRhs + lit 0 * vx ^ 8

private theorem gapL_norm : Expr.norm gapL = Expr.norm gapR := by decide

private theorem rat_sq (a : Rat) : a ^ 2 = a * a := by
  rw [show (2 : Nat) = 1 + 1 from rfl, Rat.pow_succ, Rat.pow_succ, Rat.pow_zero, Rat.one_mul]

private theorem rat_mul_self_nonneg (a : Rat) : 0 ≤ a * a := by
  rcases Rat.nonneg_total a with h | h
  · exact Rat.mul_nonneg h h
  · have hEq : a * a = -a * -a := by
      rw [Rat.neg_mul, Rat.mul_neg]
      simp
    rw [hEq]
    exact Rat.mul_nonneg h h

/-- **T6** — the Fejér-3 universal disc over `Rat`, in the scaled rational form:
`225·|F₃(θ) − 1/5|² ≤ 144` for every rational `c ≤ 1`. -/
theorem fejer3_universal_disk_rat_scaled (q : Rat) (h : q ≤ 1) :
    (5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
      25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2 ≤ 144 := by
  have hcert : Expr.norm (gapL.map (Int.cast : Int → Rat)) =
      Expr.norm (gapR.map (Int.cast : Int → Rat)) := by
    rw [norm_map_cast, norm_map_cast, gapL_norm]
  have hid := expr_eq_of_norm_eq' ratLaws (e₁ := gapL.map (Int.cast : Int → Rat))
    (e₂ := gapR.map (Int.cast : Int → Rat)) hcert q
  dsimp [gapL, gapR, modLhs, sosRhs, lit, vx, Expr.map, Expr.eval] at hid
  simp only [Rat.zero_mul, Rat.add_zero] at hid
  have hid' : 256 * (144 - ((5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
        25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2)) =
      5 * ((1 - q) * (192 * (1 - q) * (8 * q + 5) ^ 2 + (32 * q + 27) ^ 2 + 103)) := hid
  have hsos : 0 ≤ (1 - q) * (192 * (1 - q) * (8 * q + 5) ^ 2 + (32 * q + 27) ^ 2 + 103) := by
    have h1 : 0 ≤ 1 - q := (Rat.le_iff_sub_nonneg q 1).mp h
    have h2 : 0 ≤ (8 * q + 5) ^ 2 := by rw [rat_sq]; exact rat_mul_self_nonneg _
    have h3 : 0 ≤ (32 * q + 27) ^ 2 := by rw [rat_sq]; exact rat_mul_self_nonneg _
    have h4 : 0 ≤ 192 * (1 - q) * (8 * q + 5) ^ 2 :=
      Rat.mul_nonneg (Rat.mul_nonneg (by decide) h1) h2
    have h5 : 0 ≤ 192 * (1 - q) * (8 * q + 5) ^ 2 + (32 * q + 27) ^ 2 + 103 :=
      Rat.add_nonneg (Rat.add_nonneg h4 h3) (by decide)
    exact Rat.mul_nonneg h1 h5
  have hpos : 0 ≤ 256 * (144 - ((5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
      25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2)) := by
    rw [hid']
    exact Rat.mul_nonneg (by decide) hsos
  have hmul : (256 : Rat) * 0 ≤ 256 * (144 - ((5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
      25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2)) := by
    rw [Rat.mul_zero]
    exact hpos
  have hle : 0 ≤ 144 - ((5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
      25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2) :=
    Rat.le_of_mul_le_mul_left hmul (by decide)
  exact (Rat.le_iff_sub_nonneg _ _).mpr hle

/-! ### The clean rational form -/

private theorem rat_nat_mul (a b : Nat) : ((a * b : Nat) : Rat) = (a : Rat) * (b : Rat) := by
  rw [Rat.mul_def']
  have h : (a : Rat).num * (b : Rat).num = ((a * b : Nat) : Int) := by
    simp [Int.natCast_mul]
  have h2 : (a : Rat).den * (b : Rat).den = 1 := by simp
  rw [h, h2]
  exact (Rat.mkRat_self ((a * b : Nat) : Rat)).symm

private theorem rat_nat_ne_zero (n : Nat) (hn : n ≠ 0) : (n : Rat) ≠ 0 := by
  intro h
  have h' : ((n : Nat) : Rat).num = 0 := Rat.num_eq_zero.mpr h
  have h'' : (n : Int) = 0 := h'
  omega

/-- `225·A² = (15·A)²`, transported from the integer identity. -/
private theorem rat_sq_scale (A : Rat) : (225 : Rat) * A ^ 2 = (15 * A) ^ 2 := by
  have hcert : Expr.norm ((lit 225 * vx ^ 2).map (Int.cast : Int → Rat)) =
      Expr.norm (((lit 15 * vx) ^ 2).map (Int.cast : Int → Rat)) := by
    rw [norm_map_cast, norm_map_cast]
    decide
  exact expr_eq_of_norm_eq' ratLaws (e₁ := (lit 225 * vx ^ 2).map (Int.cast : Int → Rat))
    (e₂ := ((lit 15 * vx) ^ 2).map (Int.cast : Int → Rat)) hcert A

/-- `(5·A)² = 25·A²`, transported from the integer identity. -/
private theorem rat_sq_five (A : Rat) : (5 * A) ^ 2 = 25 * A ^ 2 := by
  have hcert : Expr.norm (((lit 5 * vx) ^ 2).map (Int.cast : Int → Rat)) =
      Expr.norm ((lit 25 * vx ^ 2).map (Int.cast : Int → Rat)) := by
    rw [norm_map_cast, norm_map_cast]
    decide
  exact expr_eq_of_norm_eq' ratLaws (e₁ := ((lit 5 * vx) ^ 2).map (Int.cast : Int → Rat))
    (e₂ := (lit 25 * vx ^ 2).map (Int.cast : Int → Rat)) hcert A

/-- **T6 (clean form)** — `|F₃(θ) − 1/5|² ≤ (4/5)²` for every rational `c = cos θ ≤ 1`. -/
theorem fejer3_universal_disk_rat (q : Rat) (h : q ≤ 1) :
    ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3 - 1 / 5) ^ 2 +
      (1 - q ^ 2) * ((8 * q ^ 3 - 2 * q + 1) / 3) ^ 2 ≤ 16 / 25 := by
  have h3 : (3 : Rat) ≠ 0 := rat_nat_ne_zero 3 (by decide)
  have h5 : (5 : Rat) ≠ 0 := rat_nat_ne_zero 5 (by decide)
  have h15a : (15 : Rat) = 3 * 5 := rat_nat_mul 3 5
  have h15b : (15 : Rat) = 5 * 3 := rat_nat_mul 5 3
  have hA : (15 : Rat) * ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3) = 5 * (8 * q ^ 4 - 6 * q ^ 2 + q) := by
    calc (15 : Rat) * ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3)
        = (5 * 3) * ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3) := by rw [h15b]
      _ = 5 * (3 * ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3)) := by rw [Rat.mul_assoc]
      _ = 5 * (((8 * q ^ 4 - 6 * q ^ 2 + q) / 3) * 3) := by
            rw [Rat.mul_comm 3 ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3)]
      _ = 5 * (8 * q ^ 4 - 6 * q ^ 2 + q) := by rw [Rat.div_mul_cancel h3]
  have hB : (15 : Rat) * (1 / 5) = 3 := by
    calc (15 : Rat) * (1 / 5) = (3 * 5) * (1 / 5) := by rw [h15a]
      _ = 3 * (5 * (1 / 5)) := by rw [Rat.mul_assoc]
      _ = 3 * ((1 / 5) * 5) := by rw [Rat.mul_comm 5 (1 / 5)]
      _ = 3 * 1 := by rw [Rat.div_mul_cancel h5]
      _ = 3 := by rw [Rat.mul_one]
  have hstep : (15 : Rat) * ((8 * q ^ 4 - 6 * q ^ 2 + q) / 3 - 1 / 5) =
      5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3 := by
    rw [Rat.sub_eq_add_neg, Rat.mul_add, Rat.mul_neg, hA, hB, ← Rat.sub_eq_add_neg]
  have hY : (15 : Rat) * ((8 * q ^ 3 - 2 * q + 1) / 3) = 5 * (8 * q ^ 3 - 2 * q + 1) := by
    calc (15 : Rat) * ((8 * q ^ 3 - 2 * q + 1) / 3)
        = (5 * 3) * ((8 * q ^ 3 - 2 * q + 1) / 3) := by rw [h15b]
      _ = 5 * (3 * ((8 * q ^ 3 - 2 * q + 1) / 3)) := by rw [Rat.mul_assoc]
      _ = 5 * (((8 * q ^ 3 - 2 * q + 1) / 3) * 3) := by
            rw [Rat.mul_comm 3 ((8 * q ^ 3 - 2 * q + 1) / 3)]
      _ = 5 * (8 * q ^ 3 - 2 * q + 1) := by rw [Rat.div_mul_cancel h3]
  have hclean : (225 : Rat) * (((8 * q ^ 4 - 6 * q ^ 2 + q) / 3 - 1 / 5) ^ 2 +
        (1 - q ^ 2) * ((8 * q ^ 3 - 2 * q + 1) / 3) ^ 2) =
      (5 * (8 * q ^ 4 - 6 * q ^ 2 + q) - 3) ^ 2 +
        25 * (1 - q ^ 2) * (8 * q ^ 3 - 2 * q + 1) ^ 2 := by
    rw [Rat.mul_add, rat_sq_scale, hstep,
      ← Rat.mul_assoc 225 (1 - q ^ 2) (((8 * q ^ 3 - 2 * q + 1) / 3) ^ 2),
      Rat.mul_comm 225 (1 - q ^ 2),
      Rat.mul_assoc (1 - q ^ 2) 225 (((8 * q ^ 3 - 2 * q + 1) / 3) ^ 2),
      rat_sq_scale, hY, rat_sq_five,
      ← Rat.mul_assoc (1 - q ^ 2) 25 ((8 * q ^ 3 - 2 * q + 1) ^ 2),
      Rat.mul_comm (1 - q ^ 2) 25]
  have h225' : (225 : Rat) = 9 * 25 := rat_nat_mul 9 25
  have h144' : (144 : Rat) = 9 * 16 := rat_nat_mul 9 16
  have h25 : (25 : Rat) ≠ 0 := rat_nat_ne_zero 25 (by decide)
  have h144 : (225 : Rat) * (16 / 25) = 144 := by
    calc (225 : Rat) * (16 / 25) = (9 * 25) * (16 / 25) := by rw [h225']
      _ = 9 * (25 * (16 / 25)) := by rw [Rat.mul_assoc]
      _ = 9 * ((16 / 25) * 25) := by rw [Rat.mul_comm 25 (16 / 25)]
      _ = 9 * 16 := by rw [Rat.div_mul_cancel h25]
      _ = 144 := by rw [h144']
  have hscaled := fejer3_universal_disk_rat_scaled q h
  have hle : (225 : Rat) * (((8 * q ^ 4 - 6 * q ^ 2 + q) / 3 - 1 / 5) ^ 2 +
      (1 - q ^ 2) * ((8 * q ^ 3 - 2 * q + 1) / 3) ^ 2) ≤ (225 : Rat) * (16 / 25) := by
    rw [hclean, h144]
    exact hscaled
  exact Rat.le_of_mul_le_mul_left hle (by decide)

end Fejer3
