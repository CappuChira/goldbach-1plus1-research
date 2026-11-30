import ParityNogo

/-!
# Negative test — the certified critical coefficients cannot be flipped

`ParityNogo.Barriers.cStar_lt_one` (`c* = 6556/10000 < 1`) is the analytic
constant that drives the budget No-Go, and `one_lt_cStarPerfU`
(`c*_perfU = 11874/10000 > 1`) is the hypothetical "perfect upper-bound sieve"
value.  Both are decided by the kernel; the reversed inequalities are FALSE and
must be rejected (exit code 1).
-/

namespace ParityNogo.Negative.BadCStar

open ParityNogo.Barriers

/-- FALSE (and must be rejected): `c* >= 1`. -/
theorem bad_cStar_ge_one : 1 ≤ cStar := by
  decide

/-- FALSE (and must be rejected): `c*_perfU <= 1`. -/
theorem bad_perfU_le_one : cStarPerfU ≤ 1 := by
  decide

end ParityNogo.Negative.BadCStar
