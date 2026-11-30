import Clpf

/-!
# Negative test — "not all coefficients zero ⟹ `|D| ≥ 1` somewhere" without `NodupMask`

`Clpf.no_small` is the integer form of "the almost-periodic floor cannot be
`o(1)`"; it needs the distinct-frequency hypothesis.  Dropping it is FALSE:
`l = [(m, 1), (m, −1)]` has non-zero coefficients but `D l ≡ 0`.

The kernel must reject the claim below (exit code 1).
-/

namespace Clpf.Negative.BadNoSmallDup

open Clpf

def m : Bit 2 := fun _ => true

def l : List (Bit 2 × Int) := [(m, 1), (m, -1)]

/-- FALSE (and must be rejected): `|D|` is at least `1` at every sample point. -/
theorem bad_no_small_dup : ∀ t ∈ allVecs 2, 1 ≤ (D l t).natAbs := by
  decide

end Clpf.Negative.BadNoSmallDup
