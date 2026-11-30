import Fejer3

/-!
# Negative test — off-by-one bridge ceiling (T9)

`Fejer3.bridge_ceiling_12` certifies
`(2^13 − 2)·2^61 + 4·10^18 = 18888854245460153466880`.
A certificate with the last digit changed is false; the kernel must reject it
(exit code 1).
-/

namespace Fejer3.Negative.BadT9OffByOne

/-- FALSE (and must be rejected): the `K = 12` ceiling, off by one. -/
theorem bad_ceiling_12 :
    (2 ^ 13 - 2) * 2 ^ 61 + 4000000000000000000 = 18888854245460153466881 := by
  decide

end Fejer3.Negative.BadT9OffByOne
