import Fejer3

/-!
# Audit of the assumptions used

Every theorem of the Fejér-3 bridge development, with the list of assumptions its
proof term depends on.  Only Lean's three standard ones may appear (`propext`,
`Classical.choice`, `Quot.sound`); an incomplete proof would show up here as an
extra entry and must never appear.
-/

-- File 1: Fejer3.Sos
#print axioms Fejer3.fejer3_sos_identity
#print axioms Fejer3.fejer3_sos_nonneg
#print axioms Fejer3.fejer3_modulus_identity
#print axioms Fejer3.fejer3_gap_identity
#print axioms Fejer3.fejer3_universal_disk_int
#print axioms Fejer3.fejer3_universal_disk_rat
#print axioms Fejer3.fejer3_universal_disk_rat_scaled

-- File 2: Fejer3.Bridge
#print axioms Fejer3.binary_bridge_amplifier
#print axioms Fejer3.binary_goldbach_bridge
#print axioms Fejer3.bridge_ceiling_12
