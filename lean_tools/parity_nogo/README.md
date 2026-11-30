# parity_nogo

Self-contained, **zero-Mathlib**, **zero-`sorry`** Lean 4 formalisation of the
Wave 2B parity-barrier results for switching sieves (Wave 4B).

* toolchain: `leanprover/lean4:v4.36.0`
* no dependencies (Lake 5.0.0, `lake-manifest.json` is empty of packages)

```bat
set LEAN_NUM_THREADS=4
lake clean
lake build            :: ParityNogo + AxiomsCheck (17 jobs)
lake env lean certs\visio_vanitas_k2.lean
```

## Layout

| file | content |
|---|---|
| `ParityNogo/Sums.lean` | finite sums over `Rat` (`sumMap`), monotonicity, indicator lemma, Fubini, `imageNat` |
| `ParityNogo/Arith.lean` | `Prime`, `smallestFactorFrom` (well-founded), `omegaMult` (computable Ω), `omegaMult_le_one_iff` |
| `ParityNogo/Sieve.lean` | concrete sieve sets, `Fam` / `SignedFam` / `Cone`, generic barrier `signedBalance_le_sum_good` |
| `ParityNogo/Barriers.lean` | `exists_adversarial_nu_omega_two`, `adversarial_quad_balance_nonpos_omega2`, `one_plus_one_linear_sieve_nogo`, budget No-Go (`cStar = 6556/10000 < 1`) |
| `ParityNogo/LPCert.lean` | `fss0_switching_cost`, exact rational LP weak duality (`Rat` and integer-scaled variants) |
| `AxiomsCheck.lean` | `#print axioms` for every theorem (must show only `[propext, Classical.choice, Quot.sound]`) |
| `certs/` | `decide` certificates emitted by `research_hub/tools/parity_auditor.py` |

## Main theorems

* `ParityNogo.Barriers.weightedQuadSwitchingBalance_abstract_le_sum_good1` —
  the balance of any admissible cone is bounded by the ν-mass of the 1+1 target set.
* `ParityNogo.Barriers.adversarial_quad_balance_nonpos_omega2` — hence any
  1+1-blind non-negative weight has non-positive balance.
* `ParityNogo.Barriers.exists_adversarial_nu_omega_two` — explicit positive-mass
  counterexample supported on `Ω(N − p) ≥ 2` (balanced semiprimes).
* `ParityNogo.Barriers.one_plus_one_linear_sieve_nogo` — the concrete extended
  cone: cover + blindness ⇒ balance ≤ 0.
* `ParityNogo.Barriers.one_plus_one_budget_deficit(_nonpos)`, `cStar_lt_one`,
  `exists_strict_budget` — the rational main-term budget No-Go.
* `ParityNogo.lp_optimum_certified_int` — kernel-checkable LP optimality
  certificate (used by the emitted `certs/*.lean`).

See `research_hub/explorations/WAVE4B_LEAN_NOGO_AND_AUDITOR.md` for the full
report, the axiom audit and the deviations from the Wave 2B draft.
