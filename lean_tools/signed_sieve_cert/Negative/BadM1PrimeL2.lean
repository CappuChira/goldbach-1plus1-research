import SignedSieve

/-!
# Negative test — "the M1′ flip is controlled by its mean square"

If the overshoot of the M1′ adversary were bounded by twice the weight on the whole window,
the L² (mean-square) analysis would control the pointwise value.  FALSE: at `n = 16` the
shift is `2.01×` the weight (`SignedSieve.m1prime_pointwise_overshoot_gpy1`).
The kernel must reject it (exit code 1).
-/

namespace SignedSieve.Negative.BadM1PrimeL2

set_option maxRecDepth 2000000

theorem bad_m1prime_l2 :
    winEven.all (fun n =>
      decide (two (flipLam (goldbachFlip n 2 R) lamG1) R n <= 2 * two lamG1 R n)) = true := by
  decide

end SignedSieve.Negative.BadM1PrimeL2
