/-!
# CelSwar.Bits — bitmask (SWAR) primitives, Lean 4 core only

No Mathlib, no `native_decide`, no `sorry`, no floating point.

The primality bitmask of `[0, P)` is a single `Nat` `X` (`X.testBit n = true` means
"n is claimed prime").  All the heavy checks are *word-parallel*: a single
`Nat.land` / `Nat.lor` on the mask processes 64 (in fact `P/64`) numbers at once,
which is exactly the SWAR idea ("SIMD within a register") applied to the Lean
kernel's GMP-backed `Nat` primitives.

The central object is the *multiples mask*

```
multMask q P = OR of 2^m  over all m < P with q | m and q*q ≤ m
```

built by a tail-recursive loop over the multiples of `q` (one pass per small
prime, `P/q` steps), together with the kernel-checked characterisation
`testBit_multMask`.
-/

namespace CelSwar

/-! ## Multiples mask -/

/-- `multMaskAux q P m acc fuel` ORs `2^k` into `acc` for the multiples `k` of `q`
with `m ≤ k < P`, at most `fuel` of them, stepping `k ↦ k + q`.  (`m` is assumed to be a
multiple of `q`.)  Structural recursion on `fuel` keeps the definition reducible by the
elaborator's `decide` (well-founded recursion is not). -/
def multMaskAux (q P m acc : Nat) : Nat → Nat
  | 0 => acc
  | f + 1 => if m < P then multMaskAux q P (m + q) (acc ||| 2 ^ m) f else acc

/-- The mask of the multiples of `q` in `[q*q, P)`. -/
def multMask (q P : Nat) : Nat :=
  multMaskAux q P (q * q) 0 P

/-- A positive multiple of `q` is at least `q`. -/
theorem le_of_dvd_pos {q t : Nat} (hq : 0 < q) (hd : q ∣ t) (ht : 0 < t) : q ≤ t := by
  obtain ⟨s, hs⟩ := hd
  have hs0 : 0 < s := by
    cases s with
    | zero => rw [Nat.mul_zero] at hs; omega
    | succ s' => exact Nat.succ_pos s'
  have h1 : 1 ≤ s := hs0
  have h2 : q * 1 ≤ q * s := Nat.mul_le_mul_left q h1
  have _ := hq
  omega

/-- Correctness of the loop: bit `k` is set iff `k` is one of the (at most `fuel`)
multiples `m, m + q, m + 2q, …` that are `< P`. -/
theorem testBit_multMaskAux (q P m acc k fuel : Nat) (hq : 0 < q) :
    (multMaskAux q P m acc fuel).testBit k =
      (acc.testBit k || decide (∃ j, j < fuel ∧ m + j * q = k ∧ m + j * q < P)) := by
  induction fuel generalizing m acc with
  | zero =>
    simp only [multMaskAux]
    have hfalse : ¬ (∃ j, j < 0 ∧ m + j * q = k ∧ m + j * q < P) := by
      rintro ⟨j, hj, _, _⟩
      omega
    simp only [decide_eq_false hfalse, Bool.or_false]
  | succ f ih =>
    simp only [multMaskAux]
    split
    · next hm =>
      rw [ih, Nat.testBit_or, Nat.testBit_two_pow]
      have hiff :
          (decide (m = k) || decide (∃ j, j < f ∧ m + q + j * q = k ∧ m + q + j * q < P)) =
            decide (∃ j, j < f + 1 ∧ m + j * q = k ∧ m + j * q < P) := by
        apply Bool.eq_iff_iff.mpr
        simp only [Bool.or_eq_true, decide_eq_true_eq]
        constructor
        · rintro (h | ⟨j, hj, heq, hlt⟩)
          · exact ⟨0, by omega, by omega, by omega⟩
          · refine ⟨j + 1, by omega, ?_, ?_⟩
            · calc m + (j + 1) * q = m + (j * q + q) := by rw [Nat.succ_mul]
              _ = m + q + j * q := by omega
              _ = k := heq
            · have hsm : (j + 1) * q = j * q + q := Nat.succ_mul j q
              omega
        · rintro ⟨j, hj, heq, hlt⟩
          cases j with
          | zero => left; omega
          | succ j' =>
            right
            refine ⟨j', by omega, ?_, ?_⟩
            · calc m + q + j' * q = m + (j' * q + q) := by omega
              _ = m + (j' + 1) * q := by rw [Nat.succ_mul]
              _ = k := heq
            · have hsm : (j' + 1) * q = j' * q + q := Nat.succ_mul j' q
              omega
      rw [Bool.or_assoc, hiff]
    · next hm =>
      have hfalse : ¬ (∃ j, j < f + 1 ∧ m + j * q = k ∧ m + j * q < P) := by
        rintro ⟨j, _, heq, hlt⟩
        omega
      simp only [decide_eq_false hfalse, Bool.or_false]

/-- The multiples mask is exactly the set of multiples of `q` in `[q*q, P)`. -/
theorem testBit_multMask (q P k : Nat) (hq : 0 < q) :
    (multMask q P).testBit k = decide (q * q ≤ k ∧ k < P ∧ q ∣ k) := by
  rw [multMask, testBit_multMaskAux q P (q * q) 0 k P hq]
  have h0 : (0 : Nat).testBit k = false := by simp [Nat.testBit]
  rw [h0, Bool.false_or]
  apply Bool.eq_iff_iff.mpr
  simp only [decide_eq_true_eq]
  constructor
  · rintro ⟨j, _, hj, hjP⟩
    refine ⟨by omega, by omega, ?_⟩
    have hk : k = q * q + j * q := hj.symm
    rw [hk]
    exact ⟨q + j, (Nat.add_mul q j q).symm.trans (Nat.mul_comm (q + j) q)⟩
  · rintro ⟨h1, h2, h3⟩
    obtain ⟨t, ht⟩ := h3
    have hqt : q ≤ t := by
      have hh : q * q ≤ q * t := by omega
      exact Nat.le_of_mul_le_mul_left hh hq
    have h4 : q + (t - q) = t := Nat.add_sub_of_le hqt
    have hqeq : q * q + (t - q) * q = k := by
      calc q * q + (t - q) * q = (q + (t - q)) * q := (Nat.add_mul q (t - q) q).symm
        _ = t * q := by rw [h4]
        _ = q * t := Nat.mul_comm t q
        _ = k := ht.symm
    refine ⟨t - q, ?_, hqeq, by omega⟩
    have hqt' : q * t = t * q := Nat.mul_comm q t
    have h5 : (t - q) * q ≤ t * q := Nat.mul_le_mul_right q (Nat.sub_le t q)
    have h6 : (t - q) * q < P := by omega
    have h7 : (t - q) * q < P * q := by
      have h8 : P * 1 ≤ P * q := Nat.mul_le_mul_left P hq
      have h9 : P * 1 = P := Nat.mul_one P
      omega
    exact Nat.lt_of_mul_lt_mul_right h7

/-! ## OR-folds over a list of masks -/

/-- OR-fold of masks: bit `k` of the fold is the OR of the bits of the members. -/
theorem testBit_foldl_or (l : List Nat) (f : Nat → Nat) (k acc : Nat) :
    (l.foldl (fun a q => a ||| f q) acc).testBit k =
      (acc.testBit k || decide (∃ q, (q ∈ l) ∧ (f q).testBit k = true)) := by
  induction l generalizing acc with
  | nil =>
    simp only [List.foldl_nil, List.not_mem_nil, false_and, exists_false, decide_false,
      Bool.or_false]
  | cons a t ih =>
    rw [List.foldl_cons, ih, Nat.testBit_or, Bool.or_assoc]
    congr 1
    apply Bool.eq_iff_iff.mpr
    simp only [Bool.or_eq_true, decide_eq_true_eq]
    constructor
    · intro h
      exact Or.elim h
        (fun h1 => ⟨a, List.mem_cons_self, h1⟩)
        (fun h2 => by
          obtain ⟨q, hq, hbit⟩ := h2
          exact ⟨q, List.mem_cons_of_mem a hq, hbit⟩)
    · intro h
      obtain ⟨q, hq, hbit⟩ := h
      exact Or.elim (List.mem_cons.mp hq)
        (fun heq => by subst heq; exact Or.inl hbit)
        (fun hmem => Or.inr ⟨q, hmem, hbit⟩)

/-- Specialisation with zero accumulator. -/
theorem testBit_foldl_or_zero (l : List Nat) (f : Nat → Nat) (k : Nat) :
    (l.foldl (fun a q => a ||| f q) 0).testBit k = decide (∃ q, (q ∈ l) ∧ (f q).testBit k = true) := by
  rw [testBit_foldl_or]
  have h0 : (0 : Nat).testBit k = false := by simp [Nat.testBit]
  rw [h0, Bool.false_or]

/-! ## Chunked view (64-bit words): the same information, one word per 64 numbers -/

/-- The 64-bit chunk `w` of the mask. -/
def word (X w : Nat) : Nat := (X >>> (64 * w)) % 2 ^ 64

/-- Bit `i` of the chunk `w` is bit `64*w + i` of the mask. -/
theorem testBit_word (X w i : Nat) :
    (word X w).testBit i = (decide (i < 64) && X.testBit (64 * w + i)) := by
  rw [word, Nat.testBit_mod_two_pow, Nat.testBit_shiftRight]

end CelSwar
