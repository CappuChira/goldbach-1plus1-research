import Fejer3

/-!
# Negative test — the universal disc is tight at `c = 1` (T5)

`Fejer3.fejer3_universal_disk_int` proves
`(5(8c⁴−6c²+c)−3)² + 25(1−c²)(8c³−2c+1)² ≤ 144` for every `c ≤ 1`.
The bound is attained at `c = 1` (the value is exactly `144 = 225·(4/5)²`), so the
strict inequality is FALSE there.  The kernel must reject the claim below
(exit code 1).
-/

namespace Fejer3.Negative.BadT5Strict

/-- FALSE (and must be rejected): strict inequality at the extremal point `c = 1`. -/
theorem bad_universal_disk_strict :
    (5 * (8 * (1 : Int) ^ 4 - 6 * 1 ^ 2 + 1) - 3) ^ 2 +
        25 * (1 - 1 ^ 2) * (8 * 1 ^ 3 - 2 * 1 + 1) ^ 2 < 144 := by
  decide

end Fejer3.Negative.BadT5Strict
