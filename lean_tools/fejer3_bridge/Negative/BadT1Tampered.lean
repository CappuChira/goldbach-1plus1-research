import Fejer3

/-!
# Negative test — tampered Fejér-3 sum-of-squares identity (T1)

`Fejer3.fejer3_sos_identity` is the integer-scaled certificate

```
512·P(c) = (1−c)·[192(1−c)(8c+5)² + (32c+27)² + 103]
```

with `P(c) = 24c⁴ − 20c³ − 28c² + 13c + 11`.  Changing the constant `103`
to `104` breaks the identity: at `c = 0` the two sides are `5632` and `5633`.
The kernel must reject the claim below (exit code 1).
-/

namespace Fejer3.Negative.BadT1Tampered

/-- FALSE (and must be rejected): the SOS identity with a tampered constant. -/
theorem bad_sos_identity_tampered :
    512 * (24 * (0 : Int) ^ 4 - 20 * 0 ^ 3 - 28 * 0 ^ 2 + 13 * 0 + 11) =
      (1 - 0) * (192 * (1 - 0) * (8 * 0 + 5) ^ 2 + (32 * 0 + 27) ^ 2 + 104) := by
  decide

end Fejer3.Negative.BadT1Tampered
