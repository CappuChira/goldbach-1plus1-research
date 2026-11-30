import CelSwar.Sieve

/-!
# CelSwar.Envelope — CEL (Certified Envelope Lattice) on top of a bitmask

Two layers:

* `Env` (function-backed): the lattice API with the soundness lemmas proved in
  general (join / meet / add / scale / weighted sum), following the Wave 3
  `CEL_Interface` design;
* `recipCell`: the floor-scaled reciprocal-prime sum of one dyadic cell, read
  off the bitmask by a *bit scan* (no prime list, no `List.contains`).

The cell sums are the objects the certificate bounds: `envLo c ≤ recipCell c ≤
envHi c` for every cell `c`, decided by the kernel.
-/
namespace CelSwar

/-! ## The lattice (function-backed) -/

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

/-- Lattice join: the least upper envelope of two envelopes. -/
def Env.join (a b : Env) : Env :=
  ⟨a.n, fun i => min (a.lo i) (b.lo i), fun i => max (a.hi i) (b.hi i)⟩

/-- Lattice meet: the greatest lower envelope. -/
def Env.meet (a b : Env) : Env :=
  ⟨a.n, fun i => max (a.lo i) (b.lo i), fun i => min (a.hi i) (b.hi i)⟩

def Env.add (a b : Env) : Env := ⟨a.n, fun i => a.lo i + b.lo i, fun i => a.hi i + b.hi i⟩

/-- Scaling by a certified non-negative constant. -/
def Env.scale (a : Env) (c : Int) : Env := ⟨a.n, fun i => c * a.lo i, fun i => c * a.hi i⟩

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
  exact ⟨Int.mul_le_mul_of_nonneg_left (ha i hi).1 hc, Int.mul_le_mul_of_nonneg_left (ha i hi).2 hc⟩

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

/-- The weighted sum of an enclosed function lies between the weighted sums of the envelopes. -/
theorem Env.sum_sound {e : Env} {f : Nat → Int} (h : e.Sound f) {w : Nat → Int}
    (hw : ∀ i, 0 ≤ w i) :
    isum e.n (fun i => e.lo i * w i) ≤ isum e.n (fun i => f i * w i) ∧
      isum e.n (fun i => f i * w i) ≤ isum e.n (fun i => e.hi i * w i) := by
  constructor
  · refine isum_mono_on (fun i hi => ?_)
    exact Int.mul_le_mul_of_nonneg_right (h i hi).1 (hw i)
  · refine isum_mono_on (fun i hi => ?_)
    exact Int.mul_le_mul_of_nonneg_right (h i hi).2 (hw i)

/-! ## Bit-scan cell sums -/

/-- `recipCell X P edges c S` = `Σ_{p} S / p` (floor division) over the primes `p` of the
cell `[edges[c], edges[c+1]) ∩ [0, P)`, read off the bitmask `X` by a bit scan. -/
def recipCell (X P : Nat) (edges : List Nat) (c S : Nat) : Nat :=
  let a := edges.getD c 0
  let b := edges.getD (c + 1) 0
  let hi := min b P
  if a < hi then
    (List.range (hi - a)).foldl
      (fun acc k => if X.testBit (a + k) then acc + S / (a + k) else acc) 0
  else 0

/-- Number of primes in the cell (SWAR-friendly: one bit test per number). -/
def primeCountCell (X P : Nat) (edges : List Nat) (c : Nat) : Nat :=
  let a := edges.getD c 0
  let b := edges.getD (c + 1) 0
  let hi := min b P
  if a < hi then
    (List.range (hi - a)).foldl (fun acc k => if X.testBit (a + k) then acc + 1 else acc) 0
  else 0

end CelSwar
