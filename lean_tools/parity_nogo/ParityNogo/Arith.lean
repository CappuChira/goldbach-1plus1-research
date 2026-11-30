import ParityNogo.Sums

/-!
# ParityNogo.Arith — primality and `Ω(m)` without Mathlib

`Prime` is the usual characterisation (`2 ≤ n` and no divisor in `[2, n)`), with a
boolean mirror `primeB` used inside list filters.  `omegaMult` is the number of
prime factors of `m` counted with multiplicity, defined by the standard
recursion `Ω(m) = 1 + Ω(m / p(m))` where `p(m)` is the least divisor of `m`
that is `≥ 2`.  Only the properties needed by the 1+1 barrier are proved:
`Ω(m) ≤ 1 ↔ m = 1 ∨ m prime`.
-/
namespace ParityNogo

/-! ## Primality -/

/-- Primality (zero-Mathlib replacement of `Nat.Prime`). -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → ¬ d ∣ n

/-- Boolean mirror of `Prime` (trial division). -/
def primeB (n : Nat) : Bool :=
  decide (2 ≤ n) && (List.range (n - 2)).all (fun d => !(n % (d + 2) == 0))

theorem primeB_iff (n : Nat) : primeB n = true ↔ Prime n := by
  unfold primeB
  rw [Bool.and_eq_true, decide_eq_true_iff, List.all_eq_true]
  constructor
  · rintro ⟨h2, hall⟩
    refine ⟨h2, ?_⟩
    intro d hd2 hdn hdv
    have hlt : d - 2 < n - 2 := by omega
    have hm := hall (d - 2) (List.mem_range.mpr hlt)
    have heq : d - 2 + 2 = d := by omega
    rw [heq] at hm
    have hmod : n % d = 0 := (Nat.dvd_iff_mod_eq_zero).mp hdv
    simp [hmod] at hm
  · rintro ⟨h2, hprime⟩
    refine ⟨h2, ?_⟩
    intro d hd
    rw [List.mem_range] at hd
    have hd2 : 2 ≤ d + 2 := by omega
    have hdn : d + 2 < n := by omega
    have hnd : ¬ (d + 2) ∣ n := hprime (d + 2) hd2 hdn
    have hmod : n % (d + 2) ≠ 0 := fun h => hnd ((Nat.dvd_iff_mod_eq_zero).mpr h)
    simp [hmod]

theorem prime_of_primeB {n : Nat} (h : primeB n = true) : Prime n := (primeB_iff n).mp h

/-! ## Least divisor `≥ 2` -/

/-- Search upwards from `d` for the least divisor of `m` that is `≥ 2`; returns
`m` itself when none is found below `m`. -/
def smallestFactorFrom (m d : Nat) : Nat :=
  if d < m then (if 2 ≤ d ∧ d ∣ m then d else smallestFactorFrom m (d + 1)) else m
termination_by m - d

/-- `p(m)`: the least divisor of `m` that is `≥ 2` (`0` for `m < 2`). -/
def smallestFactor (m : Nat) : Nat := if m < 2 then 0 else smallestFactorFrom m 2

theorem smallestFactorFrom_dvd (m d : Nat) (hm : 2 ≤ m) (hd : 2 ≤ d) (_hdm : d ≤ m) :
    smallestFactorFrom m d ∣ m := by
  unfold smallestFactorFrom
  split
  · rename_i hlt
    split
    · rename_i hcond
      exact hcond.2
    · exact smallestFactorFrom_dvd m (d + 1) hm (by omega) (by omega)
  · exact Nat.dvd_refl m
termination_by m - d

theorem smallestFactorFrom_le (m d d' : Nat) (hm : 2 ≤ m) (hd : 2 ≤ d) (hdd' : d ≤ d')
    (hd'm : d' ≤ m) (hdv : d' ∣ m) : smallestFactorFrom m d ≤ d' := by
  unfold smallestFactorFrom
  split
  · rename_i hlt
    split
    · omega
    · rename_i hcond
      have hne : d ≠ d' := by
        intro heq; subst heq; exact hcond ⟨by omega, hdv⟩
      exact smallestFactorFrom_le m (d + 1) d' hm (by omega) (by omega) hd'm hdv
  · omega
termination_by m - d

theorem smallestFactor_eq (m : Nat) (hm : 2 ≤ m) :
    smallestFactor m = smallestFactorFrom m 2 := by
  unfold smallestFactor
  rw [if_neg (by omega)]

theorem smallestFactorFrom_ge_two (m d : Nat) (hd : 2 ≤ d) (hdm : d ≤ m) :
    2 ≤ smallestFactorFrom m d := by
  unfold smallestFactorFrom
  split
  · split
    · omega
    · exact smallestFactorFrom_ge_two m (d + 1) (by omega) (by omega)
  · omega
termination_by m - d

theorem smallestFactor_ge_two (m : Nat) (hm : 2 ≤ m) : 2 ≤ smallestFactor m := by
  rw [smallestFactor_eq m hm]
  exact smallestFactorFrom_ge_two m 2 (by omega) (by omega)

theorem smallestFactor_dvd (m : Nat) (hm : 2 ≤ m) : smallestFactor m ∣ m := by
  rw [smallestFactor_eq m hm]
  exact smallestFactorFrom_dvd m 2 hm (by omega) (by omega)

theorem smallestFactor_least (m d : Nat) (hm : 2 ≤ m) (hd : 2 ≤ d) (hdv : d ∣ m) :
    smallestFactor m ≤ d := by
  have hdm : d ≤ m := Nat.le_of_dvd (by omega) hdv
  rw [smallestFactor_eq m hm]
  exact smallestFactorFrom_le m 2 d hm (by omega) (by omega) hdm hdv

theorem smallestFactor_le_self (m : Nat) (hm : 2 ≤ m) : smallestFactor m ≤ m :=
  smallestFactor_least m m hm hm (Nat.dvd_refl m)

/-! ## `Ω(m)` -/

/-- `Ω(m)`: number of prime factors of `m` counted with multiplicity. -/
def omegaMult (m : Nat) : Nat :=
  if 2 ≤ m then 1 + omegaMult (m / smallestFactor m) else 0
termination_by m
decreasing_by
  have hsf : 2 ≤ smallestFactor m := smallestFactor_ge_two m ‹2 ≤ m›
  exact Nat.div_lt_self (by omega) (by omega)

theorem omegaMult_of_two_le {m : Nat} (hm : 2 ≤ m) :
    omegaMult m = 1 + omegaMult (m / smallestFactor m) := by
  rw [omegaMult]
  split
  · rfl
  · omega

theorem omegaMult_zero : omegaMult 0 = 0 := by
  rw [omegaMult]; rfl

theorem omegaMult_one : omegaMult 1 = 0 := by
  rw [omegaMult]; rfl

theorem one_le_omegaMult {m : Nat} (hm : 2 ≤ m) : 1 ≤ omegaMult m := by
  rw [omegaMult_of_two_le hm]; omega

theorem omegaMult_le_one_iff {m : Nat} (hm : 1 ≤ m) :
    omegaMult m ≤ 1 ↔ m = 1 ∨ Prime m := by
  constructor
  · intro h
    by_cases h2 : 2 ≤ m
    · rw [omegaMult_of_two_le h2] at h
      have hq0 : omegaMult (m / smallestFactor m) = 0 := by omega
      have hlt : m / smallestFactor m < 2 := by
        by_cases hge : 2 ≤ m / smallestFactor m
        · have := one_le_omegaMult hge
          omega
        · omega
      have hsf : smallestFactor m ∣ m := smallestFactor_dvd m h2
      have hmul : smallestFactor m * (m / smallestFactor m) = m := Nat.mul_div_cancel' hsf
      have hq1 : m / smallestFactor m = 1 := by
        have hne0 : m / smallestFactor m ≠ 0 := by
          intro hz; rw [hz, Nat.mul_zero] at hmul; omega
        have hpos : 0 < m / smallestFactor m := Nat.pos_of_ne_zero hne0
        omega
      have hsfm : smallestFactor m = m := by
        rw [hq1, Nat.mul_one] at hmul
        exact hmul
      right
      refine ⟨h2, ?_⟩
      intro d hd2 hdn hdv
      have := smallestFactor_least m d h2 hd2 hdv
      omega
    · left; omega
  · rintro (rfl | ⟨h2, hprime⟩)
    · rw [omegaMult_one]; omega
    · have hsf : smallestFactor m = m := by
        have hge2 : 2 ≤ smallestFactor m := smallestFactor_ge_two m h2
        have hdv : smallestFactor m ∣ m := smallestFactor_dvd m h2
        have hle : smallestFactor m ≤ m := smallestFactor_le_self m h2
        by_cases heq : smallestFactor m = m
        · exact heq
        · exact (hprime (smallestFactor m) hge2 (by omega) hdv).elim
      rw [omegaMult_of_two_le h2, hsf, Nat.div_self (by omega), omegaMult_one]
      omega

end ParityNogo
