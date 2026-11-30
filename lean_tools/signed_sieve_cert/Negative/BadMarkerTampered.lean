import SignedSieve

/-!
# Negative test — a tampered marker table

`SignedSieve.lamM_is_mobius` certifies the Möbius marker table against `mu` computed from
scratch.  A table with `λ_6` changed from `+1` to `−1` is not the Möbius function.
The kernel must reject it (exit code 1).
-/

namespace SignedSieve.Negative.BadMarkerTampered

set_option maxRecDepth 2000000

def lamBad : Nat → Int := ofList [0, 1, -1, -1, 0, -1, -1, -1, 0]

theorem bad_marker_tampered :
    (List.range (R + 1)).all (fun d => decide (lamBad d = mu d)) = true := by
  decide

end SignedSieve.Negative.BadMarkerTampered
