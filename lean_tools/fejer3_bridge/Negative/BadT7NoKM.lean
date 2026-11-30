import Fejer3

/-!
# Negative test — the binary bridge amplifier without `K ≤ M` (T7)

`Fejer3.binary_bridge_amplifier` carries the hypothesis `K ≤ M`; without it the
statement is false.  For `K = 2`, `M = 1` the padded list is
`padN 61 (2 − 1) (bridgeList 3 1 61)`, and `bridgeList 3 1 61 = [61]` has no
exponent above the floor `61`, so `splitFirst` cannot split anything: the list
stays of length `1`, and its sum `2^61` is smaller than `K·2^61 = 2·2^61`.

The kernel must reject both claims below (exit code 1).
-/

namespace Fejer3.Negative.BadT7NoKM

/-- FALSE (and must be rejected): the padding hypothesis of `exists_pad` for `K = 2`, `M = 1`. -/
theorem bad_pad_hypothesis :
    2 * 2 ^ 61 ≤ ((bridgeList 3 1 61).map (fun k => 2 ^ k)).sum := by
  decide

/-- FALSE (and must be rejected): padding to length `K = 2` without `K ≤ M`. -/
theorem bad_pad_length :
    (padN 61 (2 - (bridgeList 3 1 61).length) (bridgeList 3 1 61)).length = 2 := by
  decide

end Fejer3.Negative.BadT7NoKM
