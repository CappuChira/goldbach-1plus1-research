import SignedSieve

/-!
# Negative test — "the GPY-1 marker meets the K2 parity budget"

The switching-sieve budget needs the price of the marker on the balanced `Ω = 2` band to be
at most `σ₂* = 357500000/14515587609`.  The claim that the GPY-1 marker does so is FALSE
(`SignedSieve.price_l2_gt_k2_gpy1`): the price is `0.5756`, more than `23×` the budget.
The kernel must reject it (exit code 1).
-/

namespace SignedSieve.Negative.BadPriceBelowSigma

set_option maxRecDepth 2000000

theorem bad_price_below_sigma :
    bandS2 lamG1 * (sigQ : Int) * (sigQ : Int)
      <= (bandCnt : Int) * (slot lamG1 R 1 * slot lamG1 R 1) * (sigP : Int) * (sigP : Int) := by
  decide

end SignedSieve.Negative.BadPriceBelowSigma
