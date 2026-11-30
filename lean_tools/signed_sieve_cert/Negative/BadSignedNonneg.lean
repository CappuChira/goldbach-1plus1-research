import SignedSieve

/-!
# Negative test — "the signed two-slot weight is a pointwise lower bound"

The claim `W(n) ≥ 0` for every `n` would make the signed weight a certificate for the
prime-pair indicator.  It is FALSE: `two lamM R 16 = −2`, `two lamM R 22 = −1`
(`SignedSieve.two_slot_negative`).  The kernel must reject it (exit code 1).
-/

namespace SignedSieve.Negative.BadSignedNonneg

set_option maxRecDepth 2000000

theorem bad_signed_nonneg :
    (List.range 48).all (fun k => decide (two lamM R (k + 1) >= 0)) = true := by
  decide

end SignedSieve.Negative.BadSignedNonneg
