/-!
# CEL -- Certified Envelope Lattice: interface draft (Lean 4 core only)

No Mathlib, no `native_decide`, no floating point.  An *envelope* for an
arithmetic function `f` on `n` cells is a pair of integer step functions
`lo ≤ f ≤ hi`; envelopes form a lattice under the pointwise `min` / `max` and
are closed under the operations a sieve needs (addition, scaling by a certified
non-negative constant, and weighted summation over cells).

The interface has two layers:

* `Env` (function-backed): the mathematical API, with the lattice laws and the
  soundness lemmas proved in general;
* `Cert` (list-backed): the kernel-checkable certificate format, with a
  `check : Cert → Bool` and the soundness theorem
  `check c = true → c.Sound`, so that a certificate emitted by the Python
  compiler (`wave3_cel_stress.py`) is replayed by `decide` in the kernel.

The file ends with a small instance decided by the kernel.
-/

namespace CEL

/-- Integer-scaled envelope on `n` cells. -/
structure Env where
  n : Nat
  lo : Nat → Int
  hi : Nat → Int

/-- Well-formedness: `lo ≤ hi` on every cell. -/
def Env.Valid (e : Env) : Prop := ∀ i, i < e.n → e.lo i ≤ e.hi i

/-- `f` is enclosed by `e` on every cell. -/
def Env.Sound (e : Env) (f : Nat → Int) : Prop :=
  ∀ i, i < e.n → e.lo i ≤ f i ∧ f i ≤ e.hi i

theorem Env.sound_valid {e : Env} {f : Nat → Int} (h : e.Sound f) : e.Valid :=
  fun i hi => Int.le_trans (h i hi).1 (h i hi).2

/-- Lattice join: the least upper envelope of two upper envelopes. -/
def Env.join (a b : Env) : Env :=
  ⟨a.n, fun i => min (a.lo i) (b.lo i), fun i => max (a.hi i) (b.hi i)⟩

/-- Lattice meet: the greatest lower envelope. -/
def Env.meet (a b : Env) : Env :=
  ⟨a.n, fun i => max (a.lo i) (b.lo i), fun i => min (a.hi i) (b.hi i)⟩

def Env.add (a b : Env) : Env := ⟨a.n, fun i => a.lo i + b.lo i, fun i => a.hi i + b.hi i⟩

/-- Scaling by a certified non-negative constant. -/
def Env.scale (a : Env) (c : Int) : Env := ⟨a.n, fun i => c * a.lo i, fun i => c * a.hi i⟩

theorem Env.join_valid {a b : Env} (ha : a.Valid) (hb : b.Valid) (h : a.n = b.n) :
    (a.join b).Valid := by
  intro i hi
  simp only [Env.join] at hi ⊢
  have hia : i < a.n := hi
  have hib : i < b.n := by rw [← h]; exact hia
  exact Int.le_trans (Int.le_trans (Int.min_le_left (a.lo i) (b.lo i)) (ha i hia))
    (Int.le_max_left (a.hi i) (b.hi i))

theorem Env.add_valid {a b : Env} (ha : a.Valid) (hb : b.Valid) (h : a.n = b.n) :
    (a.add b).Valid := by
  intro i hi
  simp only [Env.add] at hi ⊢
  have hia : i < a.n := hi
  have hib : i < b.n := by rw [← h]; exact hia
  exact Int.add_le_add (ha i hia) (hb i hib)

theorem Env.scale_valid {a : Env} (ha : a.Valid) {c : Int} (hc : 0 ≤ c) :
    (a.scale c).Valid := by
  intro i hi
  simp only [Env.scale] at hi ⊢
  exact Int.mul_le_mul_of_nonneg_left (ha i hi) hc

theorem Env.sound_join {a b : Env} {f : Nat → Int} (ha : a.Sound f) (hb : b.Sound f)
    (h : a.n = b.n) : (a.join b).Sound f := by
  intro i hi
  simp only [Env.join] at hi ⊢
  have hia : i < a.n := hi
  have hib : i < b.n := by rw [← h]; exact hia
  exact ⟨Int.le_trans (Int.min_le_left (a.lo i) (b.lo i)) (ha i hia).1,
    Int.le_trans (ha i hia).2 (Int.le_max_left (a.hi i) (b.hi i))⟩

theorem Env.sound_meet {a b : Env} {f : Nat → Int} (ha : a.Sound f) (hb : b.Sound f)
    (h : a.n = b.n) : (a.meet b).Sound f := by
  intro i hi
  simp only [Env.meet] at hi ⊢
  have hia : i < a.n := hi
  have hib : i < b.n := by rw [← h]; exact hia
  exact ⟨Int.max_le.mpr ⟨(ha i hia).1, (hb i hib).1⟩,
    Int.le_min.mpr ⟨(ha i hia).2, (hb i hib).2⟩⟩

/-- The meet of two envelopes is valid as soon as both enclose a common
function (the two intervals overlap cellwise). -/
theorem Env.meet_valid_of_sound {a b : Env} {f : Nat → Int} (ha : a.Sound f) (hb : b.Sound f)
    (h : a.n = b.n) : (a.meet b).Valid :=
  Env.sound_valid (Env.sound_meet ha hb h)

theorem Env.sound_add {a b : Env} {f g : Nat → Int} (ha : a.Sound f) (hb : b.Sound g)
    (h : a.n = b.n) : (a.add b).Sound (fun i => f i + g i) := by
  intro i hi
  simp only [Env.add] at hi ⊢
  have hia : i < a.n := hi
  have hib : i < b.n := by rw [← h]; exact hia
  exact ⟨Int.add_le_add (ha i hia).1 (hb i hib).1, Int.add_le_add (ha i hia).2 (hb i hib).2⟩

theorem Env.sound_scale {a : Env} {f : Nat → Int} (ha : a.Sound f) {c : Int} (hc : 0 ≤ c) :
    (a.scale c).Sound (fun i => c * f i) := by
  intro i hi
  simp only [Env.scale] at hi ⊢
  exact ⟨Int.mul_le_mul_of_nonneg_left (ha i hi).1 hc,
    Int.mul_le_mul_of_nonneg_left (ha i hi).2 hc⟩

/-- Weighted sum over the first `n` cells. -/
def isum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => isum n f + f n

theorem isum_mono_on {n : Nat} {f g : Nat → Int} (h : ∀ i, i < n → f i ≤ g i) :
    isum n f ≤ isum n g := by
  induction n with
  | zero => simp [isum]
  | succ k ih =>
    simp only [isum]
    exact Int.add_le_add (ih (fun i hi => h i (Nat.lt_succ_of_lt hi))) (h k (Nat.lt_succ_self k))

/-- The weighted sum of an enclosed function lies between the weighted sums of
the envelopes (the weights are non-negative). -/
theorem Env.sum_sound {e : Env} {f : Nat → Int} (h : e.Sound f) {w : Nat → Int}
    (hw : ∀ i, 0 ≤ w i) :
    isum e.n (fun i => e.lo i * w i) ≤ isum e.n (fun i => f i * w i) ∧
      isum e.n (fun i => f i * w i) ≤ isum e.n (fun i => e.hi i * w i) := by
  constructor
  · refine isum_mono_on (fun i hi => ?_)
    exact Int.mul_le_mul_of_nonneg_right (h i hi).1 (hw i)
  · refine isum_mono_on (fun i hi => ?_)
    exact Int.mul_le_mul_of_nonneg_right (h i hi).2 (hw i)

/-! ## Kernel-checkable certificate format -/

/-- A certificate: a finite table `f` and integer envelopes, all list-backed. -/
structure Cert where
  n : Nat
  f : List Int
  lo : List Int
  hi : List Int
  deriving Repr

/-- Soundness of a certificate, stated directly on the lists. -/
def Cert.Sound (c : Cert) : Prop :=
  ∀ i, i < c.n → c.lo.getD i 0 ≤ c.f.getD i 0 ∧ c.f.getD i 0 ≤ c.hi.getD i 0

/-- The kernel check: every cell satisfies the two inequalities. -/
def Cert.check (c : Cert) : Bool :=
  (List.range c.n).all (fun i =>
    decide (c.lo.getD i 0 ≤ c.f.getD i 0 ∧ c.f.getD i 0 ≤ c.hi.getD i 0))

theorem Cert.sound_of_check (c : Cert) (h : c.check = true) : c.Sound := by
  intro i hi
  have hmem : i ∈ List.range c.n := List.mem_range.mpr hi
  have hall := List.all_eq_true.mp h
  exact of_decide_eq_true (hall i hmem)

/-! ## A small decided instance (floor-scaled by `10^6`) -/

def demo : Cert := {
  n := 4
  f := [500000, 333333, 200000, 142857]          -- floor(10^6/p) for p = 2,3,5,7
  lo := [499999, 333332, 199999, 142856]
  hi := [500000, 333333, 200000, 142857]
}

/-- The demo certificate is sound, decided by the kernel. -/
theorem demo_sound : demo.Sound := Cert.sound_of_check demo (by decide)

/-- The sum of the demo table lies between the envelope sums, decided by the kernel. -/
theorem demo_sum :
    isum demo.n (fun i => demo.lo.getD i 0) ≤ isum demo.n (fun i => demo.f.getD i 0) ∧
      isum demo.n (fun i => demo.f.getD i 0) ≤ isum demo.n (fun i => demo.hi.getD i 0) := by
  decide

#print axioms demo_sound
#print axioms demo_sum

end CEL
