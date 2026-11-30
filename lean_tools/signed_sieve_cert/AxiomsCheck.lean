import SignedSieve

/-!
# Audit of the assumptions used

Every theorem of the two-slot signed-marker development, with the list of assumptions its proof
term depends on.  Only Lean's three standard ones may appear (`propext`, `Classical.choice`,
`Quot.sound`); an incomplete proof would show up here as an extra entry and must never appear.
-/

-- SignedSieve.Sum
#print axioms SignedSieve.sumMap_zero
#print axioms SignedSieve.sumMap_congr
#print axioms SignedSieve.sumMap_congr_on
#print axioms SignedSieve.sumMap_add
#print axioms SignedSieve.sumMap_sub
#print axioms SignedSieve.sumMap_mul_left
#print axioms SignedSieve.sumMap_mul_right
#print axioms SignedSieve.sumMap_append
#print axioms SignedSieve.sumMap_reverse
#print axioms SignedSieve.sumMap_map
#print axioms SignedSieve.sumMap_swap
#print axioms SignedSieve.sumMap_swap_mul
#print axioms SignedSieve.sumMap_range_complement
#print axioms SignedSieve.sumMap_range_ind
#print axioms SignedSieve.mul_sub_two
-- SignedSieve.Defs (constructive flip lemmas)
#print axioms SignedSieve.add_neg_two_mul
#print axioms SignedSieve.slot_flip_one
#print axioms SignedSieve.flipLam_of_not_mem
#print axioms SignedSieve.slot_flip
#print axioms SignedSieve.flipLam_natAbs
#print axioms SignedSieve.flipLam_sq
#print axioms SignedSieve.flip_energy
#print axioms SignedSieve.slotNZ_flip
#print axioms SignedSieve.two_flip_gen
#print axioms SignedSieve.two_flip
-- SignedSieve.Identity
#print axioms SignedSieve.pair_count
#print axioms SignedSieve.two_slot_expansion
#print axioms SignedSieve.two_slot_identity_mobius
#print axioms SignedSieve.two_slot_identity_liouville
#print axioms SignedSieve.two_slot_identity_gpy1
#print axioms SignedSieve.two_slot_identity_dyadic
#print axioms SignedSieve.Aint_periodic
#print axioms SignedSieve.Eint_periodic
#print axioms SignedSieve.two_slot_negative
#print axioms SignedSieve.two_slot_negative_count
-- SignedSieve.Price
#print axioms SignedSieve.band_count
#print axioms SignedSieve.k2_threshold
#print axioms SignedSieve.k2_threshold_lt
#print axioms SignedSieve.price_l2_gt_k2_mobius
#print axioms SignedSieve.price_l2_gt_k2_liouville
#print axioms SignedSieve.price_l2_gt_k2_gpy1
#print axioms SignedSieve.price_l2_gt_k2_gpy2
#print axioms SignedSieve.price_l2_gt_k2_abs1
#print axioms SignedSieve.price_l2_gt_k2_dyadic
#print axioms SignedSieve.price_matrix_gt_575
#print axioms SignedSieve.price_gap_23x
#print axioms SignedSieve.price_signed_negative
#print axioms SignedSieve.mobius_omega3_negative
#print axioms SignedSieve.price_matrix_values
-- SignedSieve.M1Prime
#print axioms SignedSieve.flip_set_22
#print axioms SignedSieve.m1prime_overshoot_mobius
#print axioms SignedSieve.m1prime_flip_formula
#print axioms SignedSieve.m1prime_flip_formula_value
#print axioms SignedSieve.m1prime_energy
#print axioms SignedSieve.m1prime_energy_value
#print axioms SignedSieve.m1prime_natAbs
#print axioms SignedSieve.m1prime_l2_invisible_gpy1
#print axioms SignedSieve.m1prime_pointwise_overshoot_gpy1
#print axioms SignedSieve.m1prime_ratio_gpy1
#print axioms SignedSieve.m1prime_max_shift_gpy1
-- SignedSieve.Cert
#print axioms SignedSieve.lamM_is_mobius
#print axioms SignedSieve.lamL_is_liouville
#print axioms SignedSieve.lamL_is_square_sum
#print axioms SignedSieve.lamA1_is_unsigned_twin
#print axioms SignedSieve.lamG_signs
#print axioms SignedSieve.lamD_is_dyadic_gpy
#print axioms SignedSieve.lamD_values
#print axioms SignedSieve.L_is_lcm
#print axioms SignedSieve.isPrime_sanity
