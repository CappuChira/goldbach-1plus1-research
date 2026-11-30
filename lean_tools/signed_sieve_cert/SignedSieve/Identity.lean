import SignedSieve.Defs

/-!
# T1 — the exact quasi-polynomial decomposition `L·W(n) = n·Aint(n) − Eint(n)`

For every marker and every `n ≥ 1` the two-slot weight is a quasi-polynomial in `n`:

```
two lam R n = n·A(n) − E(n),   A(n) = Σ_{(d,e): gcd(d,e) | n} lam_d lam_e / lcm(d,e),
                               E(n) = Σ_{(d,e): gcd(d,e) | n} lam_d lam_e ρ_{d,e}(n) / lcm(d,e),
```

with `ρ_{d,e}` the lattice-point remainder of the two congruence conditions `d | m`,
`e | n − m`.  Multiplying by `L = lcm(1..R)` makes everything integral.  The theorems below
are finite kernel `decide` certificates on the explicit window `1 ≤ n ≤ NMAX`:

* `pair_count` — the per-pair lattice count `C_{d,e}(n) = (n − ρ_{d,e}(n mod lcm(d,e)))/lcm(d,e)`
  (the only arithmetic input of the decomposition);
* `two_slot_expansion` — `two = Σ_{d,e} lam_d lam_e C_{d,e}` (rearrangement of the double sum);
* `two_slot_identity_*` — the decomposition itself, for four markers (Möbius, Liouville,
  GPY-1 and the machine-defined dyadic GPY marker);
* `Aint_periodic` / `Eint_periodic` — `A` and `E` only depend on `n mod L`;
* `two_slot_negative` — the signed weight is **not** a pointwise lower bound: `two lamM R 22 = −1`.
-/

namespace SignedSieve

set_option maxRecDepth 2000000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1000000

/-- Window of the finite certificates. -/
def NMAX : Nat := 48

/-- Pair count `C_{d,e}(n) = #{1 ≤ m < n : d | m, e | n − m}`. -/
def pairCount (d e n : Nat) : Int :=
  sumMap (fun m => if m != 0 && m % d == 0 && (n - m) % e == 0 then 1 else 0) (List.range n)

/-- **Lattice remainder certificate**: for every pair `(d,e)`, `1 ≤ d, e ≤ R`, and every
`n ≤ NMAX` with `gcd(d,e) | n`, `L·C_{d,e}(n) = (L/lcm(d,e))·(n − ρ_{d,e}(n mod lcm(d,e)))`. -/
theorem pair_count :
    (List.range (R + 1)).all (fun d => (List.range (R + 1)).all (fun e =>
      (List.range NMAX).all (fun k =>
        let n := k + 1
        !(d != 0 && e != 0 && n % Nat.gcd d e == 0) ||
        decide ((L : Int) * pairCount d e n
          = ((L / Nat.lcm d e : Nat) : Int) * ((n : Int) - rho d e (n % Nat.lcm d e)))))) = true := by
  decide

/-- **Double-sum expansion**: `two lam R n = Σ_{d,e ≤ R} lam_d lam_e C_{d,e}(n)` on the window. -/
theorem two_slot_expansion :
    (List.range (NMAX + 1)).all (fun n => !(n != 0) ||
      decide (two lamM R n = sumMap (fun d => sumMap (fun e => lamM d * lamM e * pairCount d e n)
        (List.range (R + 1))) (List.range (R + 1)))) = true := by
  decide

/-- **T1 (Möbius marker)**: `L·W(n) = n·Aint(n) − Eint(n)` for `1 ≤ n ≤ NMAX`. -/
theorem two_slot_identity_mobius :
    (List.range NMAX).all (fun k =>
      decide ((L : Int) * two lamM R (k + 1)
        = ((k + 1 : Nat) : Int) * Aint lamM R L (k + 1) - Eint lamM R L (k + 1))) = true := by
  decide

/-- **T1 (Liouville marker)**. -/
theorem two_slot_identity_liouville :
    (List.range NMAX).all (fun k =>
      decide ((L : Int) * two lamL R (k + 1)
        = ((k + 1 : Nat) : Int) * Aint lamL R L (k + 1) - Eint lamL R L (k + 1))) = true := by
  decide

/-- **T1 (GPY-1 marker)**. -/
theorem two_slot_identity_gpy1 :
    (List.range NMAX).all (fun k =>
      decide ((L : Int) * two lamG1 R (k + 1)
        = ((k + 1 : Nat) : Int) * Aint lamG1 R L (k + 1) - Eint lamG1 R L (k + 1))) = true := by
  decide

/-- **T1 (dyadic GPY marker, machine-defined)**. -/
theorem two_slot_identity_dyadic :
    (List.range NMAX).all (fun k =>
      decide ((L : Int) * two lamD R (k + 1)
        = ((k + 1 : Nat) : Int) * Aint lamD R L (k + 1) - Eint lamD R L (k + 1))) = true := by
  decide

/-- `A` is periodic with period `L = lcm(1..R)`. -/
theorem Aint_periodic :
    (List.range 12).all (fun k =>
      decide (Aint lamM R L (k + 1) = Aint lamM R L (k + 1 + L))) = true := by
  decide

/-- `E` is periodic with period `L = lcm(1..R)`. -/
theorem Eint_periodic :
    (List.range 12).all (fun k =>
      decide (Eint lamM R L (k + 1) = Eint lamM R L (k + 1 + L))) = true := by
  decide

/-- The signed two-slot weight is **not** a pointwise lower bound for the prime-pair indicator:
`two lamM R 16 = −2` and `two lamM R 22 = −1`. -/
theorem two_slot_negative :
    decide (two lamM R 16 = -2 ∧ two lamM R 22 = -1 ∧ two lamM R 46 = -3) = true := by
  decide

/-- …and the negative values are not rare: 17 of the 48 values are negative, 4 of the 24 even
ones (`n = 16, 22, 26, 46`). -/
theorem two_slot_negative_count :
    ((List.range NMAX).filter (fun k => decide (two lamM R (k + 1) < 0))).length = 17 ∧
    ((List.range NMAX).filter (fun k =>
      decide ((k + 1) % 2 == 0 ∧ two lamM R (k + 1) < 0))).length = 4 := by
  decide

end SignedSieve
