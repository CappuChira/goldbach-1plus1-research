import Clpf

/-!
# Negative test — the floor theorem without `NodupMask`

`Clpf.sup_floor` says that some sample point satisfies
`Σ c_m² ≤ D(t)²`.  The hypothesis that the frequencies are pairwise distinct is
necessary: for `l = [(m, 1), (m, −1)]` the polynomial vanishes identically
(`Clpf.dup_cancel`), so no sample point reaches `Σ c_m² = 2`.

The kernel must reject the claim below (exit code 1).
-/

namespace Clpf.Negative.BadSupFloorDup

open Clpf

def m : Bit 2 := fun _ => true

def l : List (Bit 2 × Int) := [(m, 1), (m, -1)]

/-- FALSE (and must be rejected): the sup floor for a list with a repeated frequency. -/
theorem bad_sup_floor_dup :
    ∃ t ∈ allVecs 2, (l.map (fun p => p.2 * p.2)).sum ≤ D l t * D l t := by
  decide

end Clpf.Negative.BadSupFloorDup
