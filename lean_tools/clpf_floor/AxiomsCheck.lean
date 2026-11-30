import Clpf

/-!
# Audit of the assumptions used

Every theorem of the CLPF floor development, with the list of assumptions its proof
term depends on.  Only Lean's three standard ones may appear (`propext`,
`Classical.choice`, `Quot.sound`); an incomplete proof would show up here as an extra
entry and must never appear.
-/

#print axioms Clpf.sum_chi_mul_eq
#print axioms Clpf.sum_chi_mul_ne
#print axioms Clpf.parseval
#print axioms Clpf.sup_floor
#print axioms Clpf.density_floor
#print axioms Clpf.dup_cancel
#print axioms Clpf.no_small
