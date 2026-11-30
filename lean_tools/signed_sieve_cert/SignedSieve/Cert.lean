import SignedSieve.Defs

/-!
# Certificate module — the data of the finite model, re-derived by the kernel

Nothing in this library trusts the emitting script: every table is checked against an
independent definition inside Lean.

* `lamM_is_mobius` — the Möbius marker table equals `mu` computed from scratch (trial division);
* `lamL_is_liouville` — the Liouville marker equals `(−1)^Ω` computed from scratch;
* `lamL_is_square_sum` — …and equals the divisor-square sum `Σ_{r² | d} μ(d/r²)`;
* `lamA1_is_unsigned_twin` — the unsigned twin is the absolute value of the GPY-1 marker;
* `lamD_values` — the machine-defined dyadic GPY marker on `d ≤ R`;
* `L_is_lcm` — `L = lcm(1..8)`;
* `isPrime_sanity` — the primality test lists the primes below 20.
-/

namespace SignedSieve

set_option maxRecDepth 2000000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1000000

/-- The Möbius marker table is the Möbius function. -/
theorem lamM_is_mobius :
    (List.range (R + 1)).all (fun d => decide (lamM d = mu d)) = true := by
  decide

/-- The Liouville marker table is the Liouville function `(−1)^Ω`. -/
theorem lamL_is_liouville :
    (List.range (R + 1)).all (fun d => decide (d = 0 ∨ lamL d = liou d)) = true := by
  decide

/-- The Liouville marker is also the divisor-square sum `Σ_{r² | d} μ(d/r²)`. -/
theorem lamL_is_square_sum :
    (List.range (R + 1)).all (fun d =>
      decide (lamL d = sumMap (fun r => if r != 0 && d % (r * r) == 0 then mu (d / (r * r)) else 0)
        (List.range (d + 1)))) = true := by
  decide

/-- The unsigned twin is the absolute value of the GPY-1 marker. -/
theorem lamA1_is_unsigned_twin :
    (List.range (R + 1)).all (fun d => decide (mu d = 0 ∨ lamA1 d = (lamG1 d).natAbs)) = true := by
  decide

/-- The GPY-1 marker has the Möbius sign pattern. -/
theorem lamG_signs :
    (List.range (R + 1)).all (fun d => decide (lamG1 d = 0 ∨ (lamG1 d > 0) = (mu d > 0))) = true := by
  decide

/-- The machine-defined dyadic GPY marker on `d ≤ R`: the table is `μ(d)·⌊1024·log₂(8/d)⌋`,
computed as `Nat.log 2 (8^1024 / d^1024)`. -/
theorem lamD_is_dyadic_gpy :
    (List.range (R + 1)).all (fun d => decide (lamD d = lamD0 d)) = true := by
  decide

/-- …and its values. -/
theorem lamD_values :
    (List.range (R + 1)).map lamD = [0, 3072, -2048, -1448, 0, -694, 424, -197, 0] := by
  decide

/-- `L = lcm(1..8)`. -/
theorem L_is_lcm : ((List.range R).map (fun i => i + 1)).foldl Nat.lcm 1 = L := by
  decide

/-- The primality test is the usual one. -/
theorem isPrime_sanity : (List.range 20).filter isPrime = [2, 3, 5, 7, 11, 13, 17, 19] := by
  decide

end SignedSieve
