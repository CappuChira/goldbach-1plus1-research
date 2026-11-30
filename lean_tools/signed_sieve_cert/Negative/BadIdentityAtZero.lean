import SignedSieve

/-!
# Negative test — "the decomposition also holds at `n = 0`"

`SignedSieve.two_slot_identity_mobius` is stated for `1 ≤ n ≤ 48`.  The hypothesis `n ≥ 1`
cannot be dropped: at `n = 0` the two-slot weight is `0` while `Eint(0) ≠ 0` (the lattice
remainder `ρ_{d,e}(0)` is `lcm(d,e)` whenever the class `m ≡ 0` is the solution class).
The kernel must reject it (exit code 1).
-/

namespace SignedSieve.Negative.BadIdentityAtZero

set_option maxRecDepth 2000000

theorem bad_identity_at_zero :
    (List.range 49).all (fun k =>
      decide ((L : Int) * two lamM R k
        = ((k : Nat) : Int) * Aint lamM R L k - Eint lamM R L k)) = true := by
  decide

end SignedSieve.Negative.BadIdentityAtZero
