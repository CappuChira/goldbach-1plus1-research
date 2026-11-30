import CelSwar.Bits

/-!
# CelSwar.Sieve — kernel-checkable completeness of a primality bitmask

Given a `Nat` bitmask `X` (bit `n` set = "n is claimed prime"), a list `small` of
small primes and a range `P`, the Boolean check `checkAll X small P` verifies, in
a word-parallel way,

* `checkRange`  : `X < 2^P`  (no bits outside `[0, P)`);
* `checkLow`    : bits 0 and 1 are clear;
* `checkNoMarkedMultiple` : for every `q ∈ small`, no multiple `m ≥ q*q` of `q`
  below `P` is marked — one `Nat.land` per small prime;
* `checkAllMarked` : every `n < P` is 0, 1, marked, or a multiple `m ≥ q*q` of
  some `q ∈ small` — one `Nat.lor` fold plus one comparison with `2^P - 1`;
* `checkSmall`  : `small` consists of marked numbers `q ≥ 2` with `q*q < P`, and
  contains every marked `q` with `q*q < P`.

`sieve_sound` proves that these finite checks imply the **complete** primality
statement `X.testBit n = true ↔ PrimeN n` for all `n < P` (strong induction).
The expensive part — "the list of primes below `P` is complete" — is therefore
decided by `decide` in `O(P · log log P)` word operations instead of the
`O(P · π(P))` `List.contains` scan.
-/
namespace CelSwar

/-- Primality as a `Prop`, self-contained (no Mathlib `Nat.Prime`). -/
def PrimeN (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → ¬ (d ∣ n)

/-- Every number `≥ 2` has a prime factor. -/
theorem exists_prime_factor : ∀ d, 2 ≤ d → ∃ q, PrimeN q ∧ q ∣ d ∧ q ≤ d := by
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro hd
    by_cases hp : PrimeN d
    · exact ⟨d, hp, Nat.dvd_refl d, Nat.le_refl d⟩
    · have hex : ∃ e, 2 ≤ e ∧ e < d ∧ e ∣ d := by
        apply Classical.byContradiction
        intro hno
        apply hp
        refine ⟨hd, ?_⟩
        intro e he1 he2 hdvd
        exact hno ⟨e, he1, he2, hdvd⟩
      obtain ⟨e, he1, he2, hed⟩ := hex
      obtain ⟨q, hq, hqd, hqe⟩ := ih e he2 he1
      exact ⟨q, hq, Nat.dvd_trans hqd hed, Nat.le_trans hqe (Nat.le_of_lt he2)⟩

/-! ## The finite checks -/

def checkRange (X P : Nat) : Bool := decide (X < 2 ^ P)

def checkLow (X : Nat) : Bool := X &&& 3 == 0

def checkNoMarkedMultiple (X : Nat) (small : List Nat) (P : Nat) : Bool :=
  small.all (fun q => (X &&& multMask q P) == 0)

def checkAllMarked (X : Nat) (small : List Nat) (P : Nat) : Bool :=
  ((small.foldl (fun a q => a ||| multMask q P) 0) ||| X ||| 3) == 2 ^ P - 1

def checkSmall (X : Nat) (small : List Nat) (P : Nat) : Bool :=
  small.all (fun q => decide (2 ≤ q) && decide (q * q < P) && X.testBit q) &&
  (List.range P).all (fun q =>
    if decide (q * q < P) && X.testBit q then small.contains q else true)

def checkAll (X : Nat) (small : List Nat) (P : Nat) : Bool :=
  checkRange X P && checkLow X && checkNoMarkedMultiple X small P && checkAllMarked X small P &&
    checkSmall X small P

/-! ## From the checks to the statements -/

theorem testBit_low {X : Nat} (hL : X &&& 3 = 0) {n : Nat} (hn : n < 2) :
    X.testBit n = false := by
  have ht : (X &&& 3).testBit n = (0 : Nat).testBit n := by rw [hL]
  rw [Nat.testBit_and] at ht
  have h3 : (3 : Nat).testBit n = true := by
    cases n with
    | zero => decide
    | succ n' =>
      cases n' with
      | zero => decide
      | succ n'' => omega
  rw [h3, Bool.and_true] at ht
  simpa [Nat.testBit] using ht

theorem small_props {X : Nat} {small : List Nat} {P q : Nat} (hS : checkSmall X small P = true)
    (hq : q ∈ small) :
    2 ≤ q ∧ q * q < P ∧ X.testBit q = true := by
  have h1 : small.all (fun q => decide (2 ≤ q) && decide (q * q < P) && X.testBit q) = true :=
    (Bool.and_eq_true_iff.mp hS).1
  have hall := List.all_eq_true.mp h1 q hq
  obtain ⟨h2, hb⟩ := Bool.and_eq_true_iff.mp hall
  obtain ⟨h3, h4⟩ := Bool.and_eq_true_iff.mp h2
  exact ⟨of_decide_eq_true h3, of_decide_eq_true h4, hb⟩

theorem small_complete {X : Nat} {small : List Nat} {P q : Nat} (hS : checkSmall X small P = true)
    (hq2 : 2 ≤ q)
    (hqq : q * q < P) (hbit : X.testBit q = true) : q ∈ small := by
  have h2 : (List.range P).all (fun q =>
      if decide (q * q < P) && X.testBit q then small.contains q else true) = true :=
    (Bool.and_eq_true_iff.mp hS).2
  have hqP : q < P := by
    have h1 : q * 2 ≤ q * q := Nat.mul_le_mul_left q hq2
    omega
  have hall := List.all_eq_true.mp h2 q (List.mem_range.mpr hqP)
  have hcond : (decide (q * q < P) && X.testBit q) = true := by
    rw [decide_eq_true hqq, hbit, Bool.and_true]
  rw [hcond] at hall
  simp at hall
  exact hall

theorem no_marked_multiple {X : Nat} {small : List Nat} {P q n : Nat}
    (hA : checkNoMarkedMultiple X small P = true) (hqpos : 0 < q) (hq : q ∈ small)
    (hn : n < P) (hbit : X.testBit n = true) (hqq : q * q ≤ n) : ¬ (q ∣ n) := by
  have hall : ((X &&& multMask q P) == 0) = true := List.all_eq_true.mp hA q hq
  have hz : X &&& multMask q P = 0 := beq_iff_eq.mp hall
  have ht : (X &&& multMask q P).testBit n = false := by
    rw [hz]
    simp [Nat.testBit]
  rw [Nat.testBit_and, hbit, Bool.true_and] at ht
  rw [testBit_multMask q P n hqpos] at ht
  have hfalse : ¬ (q * q ≤ n ∧ n < P ∧ q ∣ n) := of_decide_eq_false ht
  exact fun hd => hfalse ⟨hqq, hn, hd⟩

theorem marked_or_covered {X : Nat} {small : List Nat} {P n : Nat}
    (hB : checkAllMarked X small P = true) (hS : checkSmall X small P = true)
    (hn : n < P) (h2 : 2 ≤ n) (hbit : X.testBit n = false) :
    ∃ q, q ∈ small ∧ q * q ≤ n ∧ q ∣ n := by
  have hb : (small.foldl (fun a q => a ||| multMask q P) 0) ||| X ||| 3 = 2 ^ P - 1 :=
    beq_iff_eq.mp hB
  have ht : ((small.foldl (fun a q => a ||| multMask q P) 0) ||| X ||| 3).testBit n =
      (2 ^ P - 1).testBit n := by rw [hb]
  rw [Nat.testBit_two_pow_sub_one, decide_eq_true hn, Nat.testBit_or, Nat.testBit_or,
    testBit_foldl_or_zero] at ht
  have h3 : (3 : Nat).testBit n = false := by
    have hsh : 3 >>> n = 0 := by
      rw [Nat.shiftRight_eq_div_pow]
      apply Nat.div_eq_of_lt
      have hpn : 4 ≤ 2 ^ n := by
        calc 4 = 2 ^ 2 := by decide
          _ ≤ 2 ^ n := Nat.pow_le_pow_right (by omega) h2
      omega
    simp [Nat.testBit, hsh]
  simp only [hbit, h3, Bool.or_false] at ht
  have hex : ∃ q, q ∈ small ∧ (multMask q P).testBit n = true := of_decide_eq_true ht
  obtain ⟨q, hqs, hmq⟩ := hex
  have hqpos : 0 < q := by
    have hp := small_props hS hqs
    omega
  rw [testBit_multMask q P n hqpos] at hmq
  have h := of_decide_eq_true hmq
  exact ⟨q, hqs, h.1, h.2.2⟩

/-! ## Completeness + soundness of the bitmask -/

theorem sieve_sound {X : Nat} {small : List Nat} {P : Nat} (h : checkAll X small P = true) :
    ∀ n, n < P → (X.testBit n = true ↔ PrimeN n) := by
  obtain ⟨h4, hS⟩ := Bool.and_eq_true_iff.mp h
  obtain ⟨h3, hB⟩ := Bool.and_eq_true_iff.mp h4
  obtain ⟨h2, hA⟩ := Bool.and_eq_true_iff.mp h3
  obtain ⟨hR, hL⟩ := Bool.and_eq_true_iff.mp h2
  have hL' : X &&& 3 = 0 := beq_iff_eq.mp hL
  have _hR' : X < 2 ^ P := of_decide_eq_true hR
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    constructor
    · intro hbit
      have hn2 : 2 ≤ n := by
        apply Classical.byContradiction
        intro hlt
        have hn01 : n < 2 := by omega
        have hfalse := testBit_low hL' hn01
        rw [hbit] at hfalse
        exact Bool.noConfusion hfalse
      refine ⟨hn2, ?_⟩
      intro d hd1 hd2 hdvd
      obtain ⟨e, he⟩ := hdvd
      have he2 : 2 ≤ e := by
        apply Classical.byContradiction
        intro hlt
        have hcases : e = 0 ∨ e = 1 := by omega
        exact Or.elim hcases
          (fun h0 => by rw [h0, Nat.mul_zero] at he; omega)
          (fun h1 => by rw [h1, Nat.mul_one] at he; omega)
      have hab : min d e * max d e = n := by
        by_cases hd : d ≤ e
        · simp [Nat.min_def, Nat.max_def, hd]; exact he.symm
        · simp [Nat.min_def, Nat.max_def, hd]; rw [Nat.mul_comm]; exact he.symm
      have ha2 : 2 ≤ min d e := by
        rw [Nat.min_def]
        by_cases hd : d ≤ e <;> simp [hd] <;> omega
      have hb2 : 2 ≤ max d e := by
        rw [Nat.max_def]
        by_cases hd : d ≤ e <;> simp [hd] <;> omega
      have hab_le : min d e ≤ max d e := by
        rw [Nat.min_def, Nat.max_def]
        by_cases hd : d ≤ e <;> simp [hd] <;> omega
      have ha_sq : min d e * min d e ≤ n := by
        calc min d e * min d e ≤ min d e * max d e := Nat.mul_le_mul_left (min d e) hab_le
          _ = n := hab
      have ha_lt : min d e < n := by
        have h1 : min d e * 2 ≤ min d e * max d e := Nat.mul_le_mul_left (min d e) hb2
        have h2 : min d e * 2 ≤ n := by rw [← hab]; exact h1
        omega
      obtain ⟨q, hqP, hqa, hqle⟩ := exists_prime_factor (min d e) ha2
      have hqq : q * q ≤ n := Nat.le_trans (Nat.mul_le_mul hqle hqle) ha_sq
      have hqlt : q < n := Nat.lt_of_le_of_lt hqle ha_lt
      have hqd : q ∣ n := Nat.dvd_trans hqa ⟨max d e, hab.symm⟩
      have hqP' : q < P := Nat.lt_of_lt_of_le hqlt (Nat.le_of_lt hn)
      have hbitq : X.testBit q = true := (ih q hqlt hqP').mpr hqP
      have hqs : q ∈ small := small_complete hS hqP.1 (Nat.lt_of_le_of_lt hqq hn) hbitq
      exact no_marked_multiple hA (Nat.lt_of_lt_of_le Nat.zero_lt_two hqP.1) hqs hn hbit hqq hqd
    · intro hp
      apply Classical.byContradiction
      intro hbit
      have hbit' : X.testBit n = false := by
        cases hb : X.testBit n
        · rfl
        · exact absurd hb hbit
      obtain ⟨q, hqs, hqq, hqd⟩ := marked_or_covered hB hS hn hp.1 hbit'
      have hqp := small_props hS hqs
      have hqlt : q < n := by
        apply Classical.byContradiction
        intro hlt
        have hnq : n ≤ q := Nat.le_of_not_gt hlt
        have h1 : q * n ≤ q * q := Nat.mul_le_mul_left q hnq
        have h2 : 2 * n ≤ q * n := Nat.mul_le_mul_right n hqp.1
        have h3 : 2 * n ≤ n := Nat.le_trans (Nat.le_trans h2 h1) hqq
        have h3' : 2 * n ≤ 1 * n := by rw [Nat.one_mul]; exact h3
        have h4 : 2 ≤ 1 := Nat.le_of_mul_le_mul_right h3' (Nat.lt_of_lt_of_le Nat.zero_lt_two hp.1)
        exact absurd h4 (by decide)
      have hqP' : q < P := Nat.lt_of_lt_of_le hqlt (Nat.le_of_lt hn)
      have hqP : PrimeN q := (ih q hqlt hqP').mp hqp.2.2
      exact hp.2 q hqp.1 hqlt hqd

end CelSwar
