# `goldbach-frontier` @ `5d25f215` — mathematical skeleton of the 29/225 chain

Repo root (all citations repo-relative to it):
`D:\hajimi\workspaces\job_m78_wave6c_frontier_audit_and_zaeh_clpf\job_m78_wave6c_frontier_audit_and_zaeh_clpf_att_1\work\audit_clones\goldbach-frontier`

Method: read-only. No `lake build`, no writes inside the repo. Scratch scripts (`closure.py`, `closure225.txt`, …) live in this directory. Labels: **CONFIRMED** = I read the exact Lean statement/proof; **SUSPECTED** = inferred from names/prose/indirect evidence.

---

## 0. TL;DR of the architecture (the thing to understand first)

The classical GRH bound `|E(X)| ≪ X^{1/2}` comes from a *pointwise* minor-arc bound on the prime exponential sum. This repo does something structurally different, in three moves:

1. **Replace Λ by a signed two-slot sieve weight with marked divisors.** The weight of an integer `n` is a table-driven sum over the *divisors* of `n`, where the *small* prime factors of `n` (relative size `log p / log n < 1/8 + t/4`) are "marked" and each marked prime `p` generates ordered cofactor–cofactor columns (`full`, `split`) over the nontrivial divisors `u` of `n/p`. Two slots (`left`/`right`) carry different tables, and the tables are chained in an *alternating* order (`D1` left, then `D2` right, `D3` left, `D4` right).
2. **A finite certificate on the exponent-vector simplex.** The chain's signed bilinear form `K(x,y)` on "rough types" (prime, or an exponent vector `u : Fin k → ℝ`, `Σu = 1`, `u_i ≥ t`) satisfies `K(x,y) ≤ 0` *pointwise* for every non-(prime,prime) pair (alternating telescoping + a terminal peak charge), while its *mean* over the simplex w.r.t. the Dirichlet-type density `∏u_i^{-1}` is `> 0`. The certificate is the exact rational/interval verification of that one inequality, for one fixed offline-chosen witness at `t = 29/225`.
3. **Contradiction via a large-spectrum Type-I² estimate.** Pointwise `≤ 0` at every Goldbach failure `n`, mean `> 0`, so the *centered* correlations must be `≤ -c·X` on the whole exceptional set. Summing over a hypothetical target set `A` of size `X^a` forces mass onto the structured large spectrum `{k : |Â_A(α_k)| ≥ η|A|, height B_k ≥ X^{ν/2}}`, where a large-values / fourth-moment estimate (`typeI2Grid`) caps the mass. Contradiction ⇒ `|E_dyad(X)| < X^a` for every `a ∈ (29/225, 1/6)`.

**Key structural fact (CONFIRMED):** the analytic input needed is only a *qualitative* power saving `∃δ>0` (see `Thin`, `DoubleSieve5Defs.lean:57-62`, and `ds5_typeI2_circle_of_bounds` which produces `δ = r/2` with `r = min(a,σ,ρ,1)/2000`). **The numerical exponent 29/225 does not come from the analytic saving at all** — it is the roughness cutoff `t` that the finite certificate can still afford. This is the actual "new lever" beyond `X^{1/2}`.

---

## 1. Exact statements

### 1.1 The exceptional sets (definitions, verbatim)

`lean/Goldbach/Defs.lean:117-119`
```lean
/-- Even `n ∈ [X, 2X]` that are not a sum of two primes. -/
noncomputable def sumFailures (X : ℕ) : Finset ℕ :=
  (Icc X (2 * X)).filter (fun n => Even n ∧ ¬ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n)
```

`lean/Goldbach/ClassicalForm.lean:9-11`
```lean
/-- Even `n ∈ [4, X]` that are not a sum of two primes. -/
def classicalFailures (X : ℕ) : Finset ℕ :=
  (Finset.Icc 4 X).filter (fun n => Even n ∧ ¬ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n)
```
Note: `p, q : ℕ` with `p.Prime`, so `p,q ≥ 2`; no distinctness, no ordering, no bound beyond `p+q=n` — this is the honest textbook set. **CONFIRMED**, no hidden restriction. `noncomputable` only because of `Finset.filter` on an unbounded existential; the defining predicate is the literal one.

`lean/Goldbach/DoubleSieveDefs.lean:247`
```lean
def dsTargetSet (X : ℕ) : Finset ℕ := (sumFailures X).filter fun n => X < n ∧ n ≤ X + X / 4
```
(the "exceptional quarter"; four such quarters cover `[X,2X]`, see §2.6)

`lean/Goldbach/EnergyKDefs.lean:24-27`
```lean
def energy (k : ℕ) (A : Finset ℕ) : ℕ :=
  ((Fintype.piFinset (fun _ : Fin k => A) ×ˢ Fintype.piFinset (fun _ : Fin k => A)).filter
    (fun q => ∑ i, q.1 i = ∑ i, q.2 i)).card
```

`lean/Goldbach/GeneralDefs.lean:24`
```lean
def primePairs (n : ℕ) : ℕ := ((Icc 1 n).filter fun p => p.Prime ∧ (n - p).Prime).card
```

### 1.2 The headline theorem — 29/225 CONFIRMED to mean `|E(X)| ≪ X^{29/225+ε}`

`lean/Goldbach/Unconditional/DoubleSieve.lean:151-156` (verbatim, complete):
```lean
/-- Headline unconditional textbook-form exceptional-set theorem: for every `θ > 29/225`,
at most `C·X^θ` even integers `n` with `4 ≤ n ≤ X` are not a sum of two primes. -/
theorem goldbach_unconditional_classical_twenty_nine_225ths :
    ∀ θ : ℝ, (29 / 225 : ℝ) < θ →
      ∃ C : ℝ, 0 < C ∧ ∀ X : ℕ, 1 ≤ X → ((classicalFailures X).card : ℝ) ≤ C * (X : ℝ) ^ θ :=
  Goldbach.goldbach_exceptional_classical_29_225 LFunction_eq_zero_re
```

Dyadic form, `lean/Goldbach/Unconditional/DoubleSieve.lean:158-162`:
```lean
theorem goldbach_unconditional_twenty_nine_225ths :
    ∀ θ : ℝ, (29 / 225 : ℝ) < θ →
      ∃ C : ℝ, 0 < C ∧ ∀ X : ℕ, 3 ≤ X → ((sumFailures X).card : ℝ) ≤ C * (X : ℝ) ^ θ :=
  Goldbach.goldbach_exceptional_double_sieve6 LFunction_eq_zero_re
```

**So yes: 29/225 means `#E(X) ≤ C·X^θ` for every `θ > 29/225 = 0.1288…`, i.e. `E(X) ≪_ε X^{29/225+ε}`.** It is far below the classical GRH bound `X^{1/2}` and below every exponent in the literature the README cites (best prior claimed: Alpha Squared Labs `69/200 = 0.345`; best unconditional classical `7/10`). The exponent is stated with `∀ θ > 29/225` and an untracked `∃ C > 0` — no numerical constant, no threshold.

Energy / small-energy companions: `Unconditional/DoubleSieve.lean:165-169`, `:172-175`, `:178-183`.

Conditional sources:
- `lean/Goldbach/ClassicalForm225.lean:7-10` — `goldbach_exceptional_classical_29_225 (H : DirichletLZerosOnLine)`, proved as `classical_bound_of_dyadic_bound (29/225) (by norm_num) (goldbach_exceptional_double_sieve6 H)`.
- `lean/Goldbach/DoubleSieve6Compact225.lean:10-13` — `goldbach_exceptional_double_sieve6 (H : DirichletLZerosOnLine)` := `goldbach_exceptional_double_sieve6_29_225 DS6.Finite.compact225_certificate H`.
- `lean/Goldbach/ClassicalForm.lean:14-84` — `classical_bound_of_dyadic_bound`: strong induction on `X` with `Y = (X+1)/2`, `classicalFailures X ⊆ classicalFailures Y ∪ sumFailures Y` (`:52`), geometric series with ratio `r = (1/2)^θ`, `D = C/(1-r)`. Correct and standard. **CONFIRMED.**

### 1.3 The whole level-1 exponent ladder that feeds the 29/225 chain

All in `lean/Goldbach/Unconditional/DoubleSieve.lean`, each literally `:= Goldbach.<cond> LFunction_eq_zero_re`:

| exponent | line | conditional source |
|---|---|---|
| `2/15` | `:30-33` | `goldbach_exceptional_double_sieve` |
| `11/84` | `:59-62` | `goldbach_exceptional_double_sieve2` |
| `17/131` | `:97-100` | `goldbach_exceptional_double_sieve3` |
| `83/641` | `:124-127` | `goldbach_exceptional_double_sieve4` |
| `29/225` | `:153-162` | `goldbach_exceptional_classical_29_225` / `goldbach_exceptional_double_sieve6` |

Each family also exports energy (`…_energy_…`), two-fold energy, small-energy, and (from DS2 on) "few pairs" forms, e.g. `:141-147` (`83/641`, `#pairs < n/(768000 log²n)`). These are *superseded* milestones of the same DS1→DS6 chain (each DS_k module family is the previous one with a bigger/better certificate), **not** separate routes. They are listed in `STATEMENTS.md` §2 and in `Goldbach.Challenge`.

### 1.4 Level 2 (`19/150`) — one published hypothesis

`lean/Goldbach/Published/Spectral150.lean:20-24`:
```lean
theorem goldbach_nineteen_150ths_of_published_bound
    (hP : Goldbach.DS7.PublishedKloostermanBoundWith (1 / 2)) :
    ∀ θ : ℝ, (19 / 150 : ℝ) < θ →
      ∃ C : ℝ, 0 < C ∧ ∀ X : ℕ, 3 ≤ X → ((sumFailures X).card : ℝ) ≤ C * (X : ℝ) ^ θ :=
  fun θ hθ => Goldbach.goldbach_exceptional_double_sieve7_19_150 hP LFunction_eq_zero_re θ hθ
```
This is a **separate** chain (`DoubleSieve7*`, Kloosterman). **CONFIRMED: `DoubleSieve7*`/`Kloosterman` are unreachable from `DoubleSieve6Compact225`** (0 hits for `Kloosterman` in the 2,247-module closure of the 29/225 chain).

### 1.5 Level 3 — no Lean at all

`6183/50000` (spectral) and `64209/500000` (Dirichlet-only) appear **only** in `certificates/*.json` and `certificates/README.md`. Repo-wide grep over `lean/**/*.lean` for `6183`, `64209`, `last66c`, `d128418`: **zero matches**. `certificates/README.md:3` says "proved on paper with an independently verified exact rational certificate; Lean kernel replay not yet run"; README:30 says the analytic part "is in working notes that are not part of this release". **CONFIRMED: the level-3 exponents have no Lean statement, hence no Lean proof.** Their Python verifiers (`scripts/level3/*.py`) check only the finite certificate arithmetic, not the analytic lift.

### 1.6 Linnik K=4 (short)

`lean/Goldbach/Unconditional/Companions.lean:368-373`:
```lean
theorem linnik_four_powers_grh_unconditional :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, Even N →
      ∃ p q ν₁ ν₂ ν₃ ν₄ : ℕ,
        Nat.Prime p ∧ Nat.Prime q ∧ 1 ≤ ν₁ ∧ 1 ≤ ν₂ ∧ 1 ≤ ν₃ ∧ 1 ≤ ν₄ ∧
          p + q + 2 ^ ν₁ + 2 ^ ν₂ + 2 ^ ν₃ + 2 ^ ν₄ = N :=
  Goldbach.linnik_four_powers_grh LFunction_eq_zero_re
```
Hypothesis-free at top; GRH enters at depth 3 via `Linnik4Pairs.lean:81` (`offdiag_bound H`, `diag_bound H`) and is discharged by `LFunction_eq_zero_re`. Primes/exponents need not be distinct; proof witnesses actually satisfy `1 ≤ νᵢ ≤ ell N` (`LinnikDefs.lean:21,39`), so the exported statement is strictly stronger. Core step: `Linnik4Assembly.lean:141-144` `main_X` — `(margin4 (cls (Y X)) − ε)·scale (Y X) ≤ TW (Y X)` with `scale N = N·ℓ(N)⁴` and `margin4 = 2C₂·mainFloor4 − pairCost4` (certified rationals, `Linnik4Defs.lean:235-242`). `linnik_five_powers_unconditional` (`Unconditional/Core.lean:89-95`) is likewise just `Goldbach.linnik_five_powers LFunction_eq_zero_re`, i.e. Li–Liu's *GRH* five relabelled — README:82 does not flag this.

---

## 2. The dependency chain (top ~25 modules)

| # | module | lines | role |
|---|---|---:|---|
| 1 | `Unconditional/DoubleSieve.lean` | 185 | unconditional entry points; plugs `LFunction_eq_zero_re` into the DS1–DS6 conditional theorems |
| 2 | `ClassicalForm225.lean` | 12 | dyadic ⇒ textbook transfer at `29/225` |
| 3 | `ClassicalForm.lean` | 88 | `classicalFailures`, `classical_bound_of_dyadic_bound` (geometric-series induction) |
| 4 | `DoubleSieve6Compact225.lean` | 37 | plugs the concrete certificate `DS6.Finite.compact225_certificate` into the generic DS6 lift |
| 5 | `DoubleSieve6.lean` | 45 | `compact225_cutoff : (compact225.exponent:ℝ) = 29/225` (`norm_num`), the generic `…_29_225` theorems |
| 6 | **`DoubleSieve6Analytic.lean`** | 57 | **the bridge**: `ds6_analyticInputs_of_grid` (certificate + GRH + `typeI2Grid` ⇒ branches), `ds6_target_of_certificate` |
| 7 | **`DoubleSieve6Closing.lean`** | 100 | `ds6_target_of_certificate_of`: certificate ⇒ `|E_dyad| ≪ X^θ` (picks `a ∈ (t,1/6)`, `ds6_no_subset_of`, `ds5_cover_of`) |
| 8 | **`DoubleSieve6Defs.lean`** | 302 | **the whole DS6 interface**: `Grid`, `Grid.Valid`, `RoughType`, `openType`, `Key`, `Table.score`, `sortedSlice`, `typeMean`, `Witness`, `Witness.net`, `Certificate`, `analyticInputs` |
| 9 | `DoubleSieve6Compare.lean` | 251 | **alternating compensation**: `ds6_alternating_comparison`, `ds6_certificate_comparison`, `ds6_physical_comparison_of_pointwise`, `ds6_mixed_test` |
| 10 | `DoubleSieve6GapModel.lean` | 195 | spends `hc.margin.2`; `guarded_coefficients`, `guarded_modelLowerBound`, `guarded_centeredGap` |
| 11 | `DoubleSieve6GapAssembly.lean` | 206 | `witness_stage2B`: builds the branch family `B : w.GuardedIndex → Branch` |
| 12 | `DoubleSieve6GapGuard.lean` | 232 | boundary-box guards; proves the arithmetic types used are `openType` (`:223-227`) |
| 13 | `DoubleSieve6Gap.lean` | — | `modelLowerBound_of_coefficients` (`:27`): mean certificate ⇒ per-`n` model lower bound |
| 14 | `DoubleSieve6Mean.lean` | 220 | `sharpScore_mean (H)` (`:180`): arithmetic weight has subinterval mean = `typeMean` (**GRH**) |
| 15 | `DoubleSieve6MeanClasses.lean` | 229 | `sharpScore` (`:22`), `sharpScore_classEstimate` (`:212`), `sharpWeight_classEstimate` (`:222`) |
| 16 | **`DoubleSieve6PiecesColumns.lean`** | 233 | **the marked-divisor sieve**: `markCells`, `typeIMark`, `markedPrimes`, `splitMark`, `scoreByDivisors`, `score_arithmetic_eq` |
| 17 | `DoubleSieve6ProfilesScore.lean` | 139 | `Grid.wallTests`, `Grid.chamberTag`, `ChamberScore` (piecewise-constant on chambers) |
| 18 | `DoubleSieve6Chambers*.lean` (Mesh/Partition/Cover/Volume/Check/Packet) | 193+136+… | simplex mesh, disjointness, coverage of `sortedSlice`, exact volumes, `ChamberPacket.check` |
| 19 | `DoubleSieve6Mass*.lean` | 210 | exact rational simplex-mass enclosure (Grundmann–Möller cubature + tail), `massRow_sound` |
| 20 | `DoubleSieve6FiniteNet.lean` | 120 | `Interval`, `NetBounds`, `net_sound` (interval arithmetic → `margin ≤ net`) |
| 21 | `DoubleSieve6Data225Tables.lean` | 144 | **the witness data**: `compactGrid`, `compactD1..D4`, `compact225` (`exponent := 29/225`) |
| 22 | `DoubleSieve6Data225.lean` / `…Certificate.lean` | 136 / 137 | `Compact225Intervals`, `compact225_certificate_of_checks`, `compact225_certificate` |
| 23 | `DoubleSieve6Data225*` shards (1,621 modules, 112k lines) | — | `Geometry*` (833), `Charges*` (360), `Samples*` (296), `Rule*` (57), `Mass*` (52), `Degree*` |
| 24 | **`DoubleSieve5Defs.lean`** | 661 | **the analytic contracts**: `theta := 29/225`, `Params`, `HasMaskedTwists`, `spectrum`, `typeI2Circle`, `typeI2Grid`, `principalEstimates`, `projectedL2`, `topFourth`, `shortFourthMoment`, `Layout`, `leftLayout := ⟨225,29,…⟩` |
| 25 | `DoubleSieve5TypeI2Shell*.lean` (Shell 275, Large 170, Spectrum 121, Retained 190) + `DoubleSieve5TypeI2Grid.lean` (282) | — | **the large-spectrum engine**: `ds5_spectrum_measure` (Parseval), `ds5_large_side`, `ds5_retained_shell`, `ds5_typeI2_circle`, `ds5_grid_transfer`, `ds5_typeI2_grid` |
| 26 | `DoubleSieve5Closing.lean` / `DoubleSieveClosing.lean` | 231 / — | `ds5_branch_of` (generic branch estimate), `ds5_cover_of`, `ds_cover_of` (four-quarter cover) |
| 27 | `DoubleSieve5LFunction.lean` / `…LFunctionAuxLocal.lean` / `DoubleSieve5Perron*.lean` / `DoubleSieveTwist*.lean` | 187 / — / 187 / — | **GRH entry**: non-vanishing, `L'/L` strip bound, `ds5_lfunction_subpower`, `prefix_bound`, `ds_twisted_prefix` |
| 28 | `SieveRangeDefs.lean` / `PowerSavingDefs.lean` / `Defs.lean` / `DoubleSieveDefs.lean` | 419 / 554 / 132 / 812 | scaffolding: `srAhat`, `srSpec`, `srUpper`, `srMarks`, `srW`, `x X = X`, `Y X = 2X`, `Q X = ⌊√X⌋`, `P X = 16X²+1`, `B X d = q(1+X|β|)`, `gridMean`, `dsTargetSet`, `ds_cover` |

Closure size: `DoubleSieve6Compact225` + `ClassicalForm225` = **2,247 modules**; the `DoubleSieve6Data225*` certificate shards alone are **1,621 modules / 112,083 lines**; all `DoubleSieve6*` = 1,741 modules / 130,691 lines.

### 2.6 The eight-step logical skeleton, with citations

1. **Certificate ⇒ pointwise sign.** `DoubleSieve6Compare.lean:79-84` `ds6_alternating_comparison`: for a chain `first, pairs, lastRight` of tables, the tensor value of the *corrected* chain is `≤ 0` on every off-(prime,prime) pair, given `terminalBound`. Proof is a telescoping `max 0 (·−D)` argument (`:18-75`). Specialised: `:114-119` `ds6_certificate_comparison` using `hc.terminal`.
2. **Pointwise sign ⇒ physical sign at each failure.** `DoubleSieve6Compare.lean:159-176` `ds6_physical_comparison_of_pointwise`: at `n ∈ dsTargetSet X`, every pair `(j, n−j)` has a composite member (`DoubleSieve3Gap.target_mem`), so `Σ_i coef_i · corr_i(whole)(n) ≤ 0` (= `physicalComparison`).
3. **Certificate mean ⇒ model lower bound.** `DoubleSieve6GapModel.lean:111-116` spends `hc.margin.2` (`margin ≤ net`), `:140-148` `guarded_modelLowerBound` gives `c = margin/8`, via `DoubleSieve6Gap.lean:27` `modelLowerBound_of_coefficients` and the GRH-dependent `sharpScore_mean` / `sharpScore_classEstimate`.
4. **2+3 ⇒ centered gap.** `DoubleSieve6Compare.lean:180-189` `ds6_centered_gap_of`: `Σ_i coef_i · corr_i(center)(n) ≤ −c·X` for all `n ∈ dsTargetSet X`.
5. **Centered gap ⇒ mixed test.** `DoubleSieve6Compare.lean:226-247` `ds6_mixed_test`: for any `A ⊆ dsTargetSet X`, `c·X·|A| ≤ Σ_i |coef_i|·Mixed_i(A)` with `Mixed_i(A) = (1/P)Σ_k |F_i(α_k)|·|W_i(α_k)|·|Â_A(α_k)|` (`:213-222`).
6. **Analytic branch bound.** `branchBound` (`DoubleSieve6Defs.lean:289-291`): `Mixed_i(A) < ε·X·|A|`. Supplied by `DoubleSieve5Closing.lean:20` `ds5_branch_of : DS5Plan.branch`, which consumes `WholeOK F St` (`DoubleSieve5Defs.lean:96-113`), `Decomp`, `Thin T p`, `Thin E p`, `BoxDim`, `Modes`.
7. **Contradiction.** `DoubleSieve6Closing.lean:24-52` `ds6_no_subset_of` with `ε := c/(total+1)`: no target set `A ⊆ dsTargetSet X` of size `⌈X^a⌉` exists.
8. **Cover + exponent.** `DoubleSieve6Closing.lean:71-78`: `|dsTargetSet X| < ⌈X^a⌉` for all `X ≥ X₀` ⇒ `DoubleSieveClosing.lean:190-…` `ds_cover_of` (`ds_cover`, `DoubleSieveDefs.lean:732-734`) ⇒ `|sumFailures X| ≤ C X^a`; then `Real.rpow_le_rpow_of_exponent_le` with `a ≤ θ`.

The certificate-to-exponent bridge is literally two lines: `DoubleSieve6.lean:9-11` (`compact225_cutoff`, `norm_num`) and `DoubleSieve6.lean:22` (`simpa only [compact225_cutoff] using hθ`).

### (a) "Large spectrum" / large values — where it lives

- Definition: `DoubleSieve5Defs.lean:208-210`
  ```lean
  def spectrum (X : ℕ) (A : Finset ℕ) (level R : ℝ) (arc : ℝ → ArcData) : Set ℝ :=
    {α ∈ Set.Ico (0 : ℝ) 1 | level * srEta X * m A ≤ ‖srAhat A α‖ ∧ R ≤ B X (arc α)}
  ```
  i.e. large values of the *target set's* exponential sum `Â_A(α) = Σ_{n∈A} e(nα)` (`SieveRangeDefs.lean:66`), **intersected with a height/arc condition** `B X (arc α) = q(1+X|β|) ≥ R` (`PowerSavingDefs.lean:138`). The grid version: `DoubleSieve5Defs.lean:213-215` `assignedGridSpectrum`; the engine's version `SieveRangeDefs.lean:67-74` `srSpec` / `srUpper X A b = {k ∈ srSpec : b ≤ B_k X k}`.
- Measure bound: `DoubleSieve5TypeI2ShellSpectrum.lean:91-119` `ds5_spectrum_measure` — pure Parseval (`ahat_parseval`, `:38-40`): `meas{spectrum} ≤ 1/((level·η)²|A|)`, with `srEta X = 1/L(X)^5` (`SieveRangeDefs.lean:33`).
- Large-values estimates: `DoubleSieve5TypeI2ShellLarge.lean:104-167` `ds5_large_side` (major/large side: pointwise height bound `‖boxSum‖² ≤ 2E²V² + 2E²(X/B)²` integrated against the arc-height chart) and `DoubleSieve5TypeI2ShellRetained.lean:177` `ds5_retained_shell` (the "retained Poisson shell" — the genuine large-values content). Combined: `DoubleSieve5TypeI2Shell.lean:215-272` `ds5_typeI2_circle_of_bounds` ⇒ `typeI2Circle` (`DoubleSieve5Defs.lean:222-232`): `∫_{spectrum} ‖boxSum‖² ≤ C X^{1−δ}` with `δ = r/2`, `r = min(a,σ,ρ,1)/2000`. Then `DoubleSieve5TypeI2Grid.lean:174` `ds5_grid_transfer` ⇒ `typeI2Grid` (`:234-242`), and `:277-278` `ds5_typeI2_grid : DS5Plan.typeI2Grid` — **hypothesis-free**.
- Budget bookkeeping: `DoubleSieve5TypeI2Shell.lean:22-29` (`largeSideBudget`, `retainedBudget`), `:78-88` and `:90-133` proving both are `≤ 3X^{1−r}` / `≤ 7X^{1−r}`; `:137-201` `retainedSides_of_cutoff`, which **derives `a < 1/6`** from `b.short ≤ X^{1/8+a/4−σ}` and `max(left,right) ≤ X^{(1−a)/2+r}` (`:172-176`).

### (b) The "marked divisor sieve" — actual name and definition

There is no single def named "marked sieve"; the device is the **`Table.score` + `scoreByDivisors` decomposition**, whose marked object is `markedPrimes`.

`lean/Goldbach/DoubleSieve6PiecesColumns.lean:26-48` (verbatim):
```lean
def markCells (g : Grid) (n : ℝ) (d : ℕ) : List ℕ :=
  (d.primeFactorsList.map fun q => g.primeCell (relative n q)).insertionSort (· ≤ ·)

def aggregateCell (g : Grid) (n : ℝ) (d : ℕ) : Option ℕ :=
  if d.primeFactorsList.length = 1 ∨ g.aggregateKnots = [] then none
  else some (g.bin g.aggregateKnots (relative n d))

def typeIMark (g : Grid) (D : Table) (n d : ℕ) : ℤ :=
  if below g g.typeILimit n d then D.coeff (.typeI (markCells g n d) (aggregateCell g n d))
  else 0

def markedPrimes (g : Grid) (n : ℕ) : Finset ℕ :=
  n.primeFactors.filter fun p => below g g.shortLimit n p

def orderedSides (l : ℕ) : Finset ℕ :=
  l.divisors.filter fun u => 1 < u ∧ 1 < l / u

def splitCoeff (D : Table) (cell a b : ℕ) : ℤ :=
  D.coeff (.split cell (min a b) none) + D.coeff (.split cell (min a b) (some (max a b)))

def splitMark (g : Grid) (D : Table) (n : ℝ) (p u v : ℕ) : ℤ :=
  splitCoeff D (g.primeCell (relative n p)) (g.bin g.sideKnots (relative n u))
    (g.bin g.sideKnots (relative n v))
```
with `relative n d = log d / log n` (`:17`) and `below g knot n d : (denominator:ℝ)·relative n d < knot` (`:23-24`).

The divisor-sum form of the score, `DoubleSieve6PiecesColumns.lean:183-188`:
```lean
def scoreByDivisors (g : Grid) (D : Table) (n : ℕ) : ℝ :=
  let old := ∑ d ∈ n.divisors.filter (fun d => 1 < d ∧ d < n), typeIMark g D n d
  let full := ∑ p ∈ markedPrimes g n, ∑ _u ∈ orderedSides (n / p),
    D.coeff (.full (g.primeCell (relative n p)))
  let split := ∑ p ∈ markedPrimes g n, ∑ u ∈ orderedSides (n / p), splitMark g D n p u (n / p / u)
  (((D.coeff .constant + old + full : ℤ) : ℝ) + (split : ℝ) / 2) / D.scale
```
and the theorem that this equals the type-level score: `:208-229` `score_arithmetic_eq` (via `typeI_columns` `:115-125` and `paired_columns` `:173-181`, i.e. subsets of prime labels ↔ divisors, and marked labels ↔ `markedPrimes`).

In words: **the sieve weight of `n` is a sum over divisors `d | n` of table coefficients keyed by the "exponent vector" `(log q/log n)_{q | n}` sorted into grid cells; the *marked* primes are the small ones (`relative < shortLimit ≤ 1/8 + t/4`), and each marked prime contributes (i) a `full` column for the whole cofactor and (ii) a `split` column for each ordered factorisation `n/p = u·v` into two nontrivial parts, with the `1/2` accounting for the two orientations.** The DS5 ancestor has the richer four-column version (`DoubleSieve5PiecesColumns.lean:14-38`: `ordinaryMark`, `markedPrimes`, `bandMark`, `jointMark`, plus `coverMark` at `DoubleSieve5PiecesPhysical.lean:156`).

The *physical* weight actually summed over integers is `sharpScore` (`DoubleSieve6MeanClasses.lean:22-26`): `log X · f (arithmeticType n)` if `n` is in the slot's interval, `> 1`, squarefree, and `srPhi (sr2Z (Y X) t) n = 1` (all prime factors `≥ X^t`) — i.e. a **t-rough, squarefree** weight. `arithmeticType n = .composite n.primeFactorsList.length (fun i => relative n (labelPrime n i))` (`DoubleSieve6PiecesColumns.lean:19-21`).

Also relevant: the older `srMarks`/`srW` (`SieveRangeDefs.lean:48-53`) is exactly the same idea in the DS1–DS4 world:
```lean
def srMarks (X : ℕ) (p : SRParams) (n : ℕ) : Finset ℕ :=
  n.primeFactors.filter fun q => srZ X p ≤ q ∧ q ≤ (X / 2).sqrt

def srW (X : ℕ) (p : SRParams) (n : ℕ) : ℝ :=
  if n ∈ srI X then Real.log (x X) *
    (srPhi (srZ X p) n - ∑ q ∈ srMarks X p n, srPhi (srZ X p) (n / q)) else 0
```
= "rough indicator minus the rough indicator of the cofactor after removing one marked prime" — a one-step Buchstab/Rosser–Iwaniec identity.

### (c) The finite certificate (the "DS6 96-cell table", chambers, simplices)

There is **no LP in Lean** — no primal/dual, no solver, no optimality claim. The certificate is a *primal value certificate* for one fixed witness.

`DoubleSieve6Defs.lean:203-235` (verbatim):
```lean
structure Witness where
  exponent : ℚ
  leftGrid : Grid
  rightGrid : Grid
  tables : Chain Table Table
  terminalSlot : Slot
  peak : ℚ
  margin : ℚ

def Witness.state (w : Witness) : ResidualState RoughType RoughType :=
  w.tables.eval .prime .prime (Table.score w.leftGrid) (Table.score w.rightGrid)

def Witness.terms (w : Witness) : List (Term RoughType RoughType) :=
  w.state.corrected w.terminalSlot w.peak

def allowance : ℝ := 1 / 10 ^ 12

def Witness.net (w : Witness) : ℝ :=
  tensorMean (typeMean w.exponent) (typeMean w.exponent) w.terms - allowance

structure Certificate (w : Witness) : Prop where
  range : (1 / 8 : ℚ) < w.exponent ∧ w.exponent < 1 / 7
  leftGrid : w.leftGrid.Valid w.exponent
  rightGrid : w.rightGrid.Valid w.exponent
  firstScale : w.tables.first.Valid
  pairScales : ∀ pair ∈ w.tables.pairs, pair.1.Valid ∧ pair.2.Valid
  lastScale : ∀ D ∈ w.tables.lastRight.toList, D.Valid
  prime : Table.score w.leftGrid w.tables.first .prime = 1
  peak : 0 ≤ w.peak
  terminal : w.state.terminalBound w.terminalSlot w.peak w.leftGrid.openType w.rightGrid.openType
  margin : 0 < w.margin ∧ (w.margin : ℝ) ≤ w.net
```

The concrete witness, `DoubleSieve6Data225Tables.lean:135-142`:
```lean
def compact225 : Witness where
  exponent := 29 / 225
  leftGrid := compactGrid
  rightGrid := compactGrid
  tables := ⟨compactD1.table, [(compactD2.table, compactD3.table)], some compactD4.table⟩
  terminalSlot := .left
  peak := 6 / 1
  margin := 23195005217329561118692999615427526220862146050379 / 2000000000000000000000000000000000000000000000000000000000
```
with `compactGrid := ⟨3600, 464, 2032, 566, [464,566,928,1104,1466,1800,1916], [1104,1568,1800,2032], [1104,1568,1800], [1104,1568,1800,2032]⟩` (`:5-6`); `464/3600 = 29/225`, `2032/3600 = (1+t)/2`, `566/3600 = 1/8 + t/4` — **exactly on both walls**. `margin ≈ 1.159750260866478e-5 > 1/87000`.

The certificate, `DoubleSieve6Data225Certificate.lean:133-134`:
```lean
theorem compact225_certificate : Certificate compact225 :=
  compact225_certificate_of_checks compact225_intervals compact225_terminal
```
— a **closed term, no hypotheses, no `axiom`, no `native_decide`** (0 `native_decide` in the whole repo; the shards use `decide +kernel` 10,588 times, plain `decide` 6,310 times).

What is actually asserted, in maths: with `typeMean t f = f .prime + Σ_{k=1}^{⌈1/t⌉−2} ∫_{sortedSlice t k} f(.composite (k+1) (closeSlice u)) / ∏ u_i du` (`DoubleSieve6Defs.lean:193-201`; for `t = 29/225`, `⌈1/t⌉−2 = 6`, so composite degrees 2..7), the signed mean of the alternating 4-table score over the continuous sorted simplex, minus `peak`-correction and a `10^{-12}` allowance, is `≥ 1.1597…e-5`; and the terminal left residual is pointwise `≤ 6` on open types.

Supporting data structures (all `decide`-checked):
- cells/points/comparisons: `DoubleSieve6Score.lean:13-16, 40-45, 160-171` (`Point`, `Comparisons`); `Point.signature` at `DoubleSieve6ChambersCheck.lean:15-17`.
- tags: `DoubleSieve6ProfilesScore.lean:14-31` (`Grid.wallTests`, `Grid.chamberTag`), `:91-93` (`ChamberScore`).
- simplices/chambers: `DoubleSieve6Chambers.lean:11,16-17,37-38` (`Simplex`, `Simplex.hull`, `Simplex.chamberCheck`); `DoubleSieve6ChambersLocal.lean:15-19,38-44` (`ChamberCode`, `coverCheck`); `DoubleSieve6ChambersPacket.lean:18-37` (`ChamberPacket`, `.check`).
- masses: `DoubleSieve6MassCompute.lean:54-59,108-115` (`MassInput`, `MassRow`, `MassRow.check`), soundness `massRow_sound` at `DoubleSieve6Mass.lean:181-207`; `volumeCheck` = exact integer determinant identity at `DoubleSieve6MassGeometry.lean:29-32`; `massUnit = 10^22`.
- intervals: `DoubleSieve6FiniteNet.lean:9-13,46-53` (`Interval`, `NetBounds`), `net_sound` `:105`.
- per-degree obligations: `DoubleSieve6Data225Finish.lean:32-39` (`CompactDegreePrices` for `1 ≤ n ≤ 6`, `CompactDegreePeaks` for `2 ≤ k ≤ 7`), discharged by `priceD2..priceD7`/`peakD2..peakD7` (`DoubleSieve6Data225Certificate.lean:18-106`).
- Coverage is **proved, not assumed**: `DoubleSieve6ChambersMesh.lean:102-134` (`partitionOfMesh`) + `simplex_partition` (`DoubleSieve6ChambersPartition.lean:65-76`) + `cover_of_volume` (`DoubleSieve6ChambersCover.lean:143-161`) + `volumeSumCheck`/`sortedSlice_volume`. Counts: 1,153 chambers and 9,996 simplices (independently recounted from the shards), 1,115 sample points.

### (d) The bridge from the finite certificate to 29/225

`lean/Goldbach/DoubleSieve6Analytic.lean:15-49` `ds6_analyticInputs_of_grid` and `:52-55` `ds6_target_of_certificate`:
```lean
theorem ds6_target_of_certificate (hgrid : DS5Plan.typeI2Grid) {w : Witness}
    (hc : Certificate w) (H : DirichletLZerosOnLine) (θ : ℝ) (hθ : (w.exponent : ℝ) < θ) :
    ∃ C : ℝ, 0 < C ∧ ∀ X : ℕ, 3 ≤ X → ((sumFailures X).card : ℝ) ≤ C * (X : ℝ) ^ θ :=
  ds6_target_of_certificate_of hc (ds6_analyticInputs_of_grid hgrid w) H θ hθ
```
This is **exponent-generic**: `DoubleSieve6Analytic*.lean` contains zero occurrences of `29`, `225`, `twenty_nine`. The only links are `compact225_cutoff` (`DoubleSieve6.lean:9-11`, `norm_num`) and the `simpa`. **CONFIRMED: 29/225 is an input (the witness's exponent), not an output.** Nothing in Lean searches for, optimizes, or derives it; nothing asserts it is best. The certificate proves a value statement about one offline-chosen witness.

---

## 3. Where GRH enters and how

### 3.1 The hypothesis is the real GRH for Dirichlet L-functions — CONFIRMED

`lean/vendor/grh-compact/src/Statements.lean:10-12` (the **only** definition site in the repo):
```lean
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```
Every modulus `N ≥ 1`, **every** character (not only primitive), every `s` in the open critical strip. No modulus/height restriction, no primitive-only restriction. It is a `Prop`-valued `def`, not `noncomputable`; the repo proves the unfolding by `rfl` at `lean/Goldbach/CanonicalSanity.lean:11-15`.

Discharged by `lean/vendor/grh-compact/src/Main.lean:10`:
```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
```
with `New.grh : DirichletLNonvanishingRightOfHalf` at `lean/vendor/grh-compact/src/New/Main.lean:174` (a **proved lemma**, no hypotheses) and `New.zeros_on_line` at `:194-196` (functional equation + half-plane non-vanishing ⇒ `Re s = 1/2`). `Main` also exports `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re_of_isPrimitive`.

`import Main` resolves via `lakefile.toml:52-58` (`[[lean_lib]] name = "GRHCompact", srcDir = "lean/vendor/grh-compact/src", roots = ["Statements","Main"]`).

### 3.2 Depth of GRH consumption in the 29/225 chain — at the very bottom

155 declarations in the 2,247-module closure mention `DirichletLZerosOnLine` in their signature (149 with an explicit `(H : …)` binder, 7 as `DirichletLZerosOnLine → …` inside `Prop`-valued interface defs). Shortest path from the headline to a consumption: `DoubleSieve6Compact225 → DoubleSieve6 → DoubleSieve6Analytic → …EnergyJoin → …EnergyPieces → …EnergyBranch → DoubleSieve6Variance → DoubleSieve5Variance → …AuxComb → DoubleSieveBox → DoubleSieveTwist → Development.AbelianVarietyTheory.Proofs.IwasawaDecomposition.LogDerivSeriesOfExplicit`.

The analytic inputs GRH is turned into (all **CONFIRMED**):

1. **Non-vanishing right of 1/2** — `DoubleSieve5LFunctionAuxLocal.lean:13-23` `lFunction_ne_zero (H)`; `:58-62` `zero_re_le_half (H)`.
2. **`L'/L` on a fixed strip** — `DoubleSieve5LFunctionAuxLocal.lean:65-70`:
   ```lean
   theorem regularL_logDeriv_bound (H : DirichletLZerosOnLine) {δ : ℝ}
       (hδ : 0 < δ) (hδ' : δ ≤ 1 / 4) :
       ∃ C : ℝ, 0 < C ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q),
         χ.IsPrimitive → ∀ s : ℂ, 1 / 2 + δ ≤ s.re → s.re ≤ 2 →
         ‖logDeriv (regularL χ) s‖ ≤ C * Real.log ((q : ℝ) * (|s.im| + 2))
   ```
3. **Strip `L`-value bound** — `DoubleSieve5LFunction.lean:146-152` `ds5_lfunction_subpower (H)`: `|L(s,χ)| ≤ C(q(|Im s|+2))^ε` on `1/2+κ ≤ Re s ≤ 2`. (No `1/L` bound is used anywhere.)
4. **Square-root character-sum / prefix bound** — `DoubleSieve5PerronAuxBounds.lean:300-307` `prefix_bound (H)`: `‖Σ_{n≤u} Λ(n)χ(n)n^{-iτ} − (principal)‖ ≤ C√u·M^ε`; smoothed form `DoubleSieve5Perron.lean:63-80` `ds5_smooth_twist`.
5. **Lemma T (twisted prefix, the masked-twist engine)** — `DoubleSieveDefs.lean:567-576` `ds_twisted_prefix` (needs "a truncated Perron formula for `-L'/L(s+iτ,χ)` and a contour shift to `Re s = 1/4`"), proved at `DoubleSieveTwist.lean:125` `ds_twisted_prefix_of`; pieces `zero_far_quarter`/`logDeriv_quarter` (`DoubleSieveTwistLocal.lean:137,152`), `residue_identity` (`DoubleSieveTwistResidue.lean:100`), `left_side_bound`/`twisted_prefix_primitive` (`DoubleSieveTwistSides.lean:59,201`).
6. **PNT in AP, square-root error** — `lean/vendor/bridge/GRHCharacterSum.lean:195-201` `vonMangoldt_progression_bound (hGRH)`: `|Σ_{n≤u, n≡a (q)} Λ(n) − u/φ(q)| ≤ K√u log²(2qu)`; with `critical_zero_sum (hGRH)` (`:50-64`) doing the `|u^ρ| = √u` step.
7. **The sieve weights' means** — `DoubleSieve6Mean.lean:180` `sharpScore_mean (H)` proves `SubintervalMean (sharpScore s t F) s.support (typeMean t F)`; `DoubleSieve6MeanClasses.lean:212` `sharpScore_classEstimate` proves the class estimate for the same weight; `DoubleSieve6Gap.lean:27` `modelLowerBound_of_coefficients (H)` turns certificate coefficients + those means into the per-`n` model lower bound.

One-sentence answer: **GRH is used only as "`Re ρ = 1/2` for every strip zero", which (a) keeps every zero at distance `≥ δ` from the contour lines so the explicit local zero formula for `L'/L` gives `|L'/L| ≪ log(q(|t|+2))`, and (b) makes `|u^ρ| = √u` in the residue sum, converting the shifted explicit formula into square-root error terms for character sums and `ψ(x;q,a)`.**

### 3.3 Is 29/225 below the classical GRH bound, and what is the new lever?

Yes: `29/225 = 0.12888… < 1/2`. **The saving beyond 1/2 is obtained in the arithmetic weight, not in the analytic estimate**, and it is visible at exactly three places:

- `DoubleSieve5Defs.lean:57-62` `Thin` asks only for `∃ δ > 0, gridMean(P X)(srUpper X A (srBmin X p.primeSide))(T X p) ≤ C X^{1−δ}` — a *qualitative* power saving. `DoubleSieve5TypeI2Shell.lean:218-239` produces `δ = r/2` with `r = min(a,σ,ρ,1)/2000`.
- `DoubleSieve5Closing.lean:20` `ds5_branch_of` needs only `Thin`, `Thin E`, `BoxDim`, `Modes`, `WholeOK` to conclude `Mixed F W X p A < c·X·|A|` — an `o(X|A|)` statement, i.e. *any* power saving suffices.
- The exponent is then set by `Certificate.range` (`1/8 < t < 1/7`) plus `Params` (`DoubleSieve5Defs.lean:28-36`: `theta < a`, `a < 1/6`, `4r ≤ a − theta`, `r ≤ 1/60`) and by `retainedSides_of_cutoff` (`DoubleSieve5TypeI2Shell.lean:137-201`) which *derives* `a < 1/6` from `b.short ≤ X^{1/8 + a/4 − σ}`.

So the lever is: **replace the Λ-weighted circle method by a signed bilinear (two-slot) sieve weight with marked divisors whose pointwise value on non-prime pairs is `≤ 0` while its type-mean is `> 0`; then the *only* analytic requirement is a qualitative large-values saving on the structured spectrum, and the exponent is whatever roughness cutoff `t` the finite certificate can pay for.** The classical `X^{1/2}` is precisely what you get if you use the Λ-weight (equivalently `t → 0` with no marked-divisor compensation); the marked-divisor columns buy the drop to `t = 29/225`.

### 3.4 Unconditional parts

Everything except the seven items in §3.2: `compact225_certificate` (no hypotheses), `ds5_typeI2_grid` (no hypotheses, `DoubleSieve5TypeI2Grid.lean:277`), `ds5_large_side` (`…ShellLarge.lean:104`), `ds5_spectrum_measure`, `ds5_short_fourth_moment` (`DoubleSieve5ShortMoment.lean:229`, elementary), `ds5_poisson_bilinear`, `ds5_complete_bilinear`, `ds5_local_fourier`, `ds5_prefix_product`, `ds5_separated_modes`, `ds5_squareful_deletion`, `ds5_wall_count`, `ds5_grid_transfer`, `ds_cover_of`, `classical_bound_of_dyadic_bound`, all of `DoubleSieve6Compare`/`DoubleSieve6Closing`/`DoubleSieve6Analytic`'s combinatorics.

---

## 4. Red team

### 4.1 CONFIRMED findings

**R1 — The exponent is hard-coded twice, and the DS5 layer is not exponent-generic.**
`DoubleSieve5Defs.lean:20` `def theta : ℝ := 29 / 225` and `DoubleSieve6Data225Tables.lean:136` `exponent := 29 / 225`. The DS6 layer is generic in `w.exponent`, but `ds5_*` theorems are stated at `theta`. Consequence: to formalise the level-3 record `6183/50000` one would have to redo DS5, not merely supply a new witness. **CONFIRMED.**

**R2 — The Lean lift is only valid for `t ∈ (1/8, 1/7)`, which excludes the spectral level-3 exponent.**
`Certificate.range` (`DoubleSieve6Defs.lean:226`) demands `1/8 < w.exponent < 1/7`; `Pieces.choose_ramp_branches` demands `ht : 1/8 < (t:ℝ)`; `sharpScore_classEstimate` needs `1/8 < t`; `sharpScore_mean` needs `1/8 < t < 1/7`; `openType_degree` derives `2 ≤ k ≤ 7` from `1/8 < t`. The level-3 spectral claim `6183/50000 = 0.12366 < 1/8 = 0.125` **falls outside the window**. So the existing Lean lift could not be reused verbatim for the spectral level-3 record. **CONFIRMED** (statement-level; I did not attempt a proof that no variant works).

**R3 — `Certificate.prime` and `Certificate.peak` are dead fields.**
Grep for `hc.prime`, `hc.peak`, `Certificate.prime`, `Certificate.peak` over `lean/Goldbach/`: **0 matches**. The `0 ≤ w.peak` that is actually used is discharged locally by `norm_num` inside `compact225_net_of_intervals` (`DoubleSieve6Data225.lean:104`), not via `hc.peak`. The load-bearing normalisation is `compactPrime_value` (`DoubleSieve6Data225ChargeSound.lean:21-26`). Not unsound, but the interface over-states what is checked-and-used, and `compact225_prime` (`DoubleSieve6Data225.lean:37-40`) proves a field nobody consumes. **CONFIRMED.**

**R4 — `terminal` is asserted only off the grid walls, but this is properly discharged.**
`DoubleSieve6Defs.lean:144-150`: `openType (.composite k u)` requires `denominator·u_i ≠ b` for all `b ∈ shortLimit :: primeKnots` and `denominator·Σ_{i∈s} u_i ≠ b` for all `s ∈ properGroups`, `b ∈ groupKnots`. So `terminal : ∀ x, openType x → state.left x ≤ peak` says nothing on walls. Discharged at `DoubleSieve6GapGuard.lean:223-227` (`hOpen`: the arithmetic types in the support of `roughRamp` are open types) and `openType_degree` (`DoubleSieve6FiniteResidual.lean:76-77`, `2 ≤ k ≤ 7`). **CONFIRMED not a gap.**

**R5 — Coverage of the simplex by chambers is proved, not assumed.**
`DoubleSieve6ChambersMesh.lean:102-134` + `simplex_partition` (`…Partition.lean:65-76`) + `cover_of_volume` (`…Cover.lean:143-161`) + integer `volumeSumCheck` composed with the closed-form `sortedSlice_volume`. No partial-cover hole, no assumed LP feasibility. **CONFIRMED.**

**R6 — README self-contradiction on rebuild status.**
`README.md:15` "This tree has been rebuilt in full, and its entry points have been audited on the rebuilt environment." vs `README.md:114` "…full rebuild and replay of this cleaned tree are pending (see Verification status of this tree)." **CONFIRMED** (the later Provenance paragraph was not updated).

**R7 — README:17 "default build" is not lake's default target.**
`README.md:17` speaks of "All 6,675 modules of the default build"; `lakefile.toml:7` has `defaultTargets = ["GoldbachChallenge"]`, whose import closure is **128 modules** and contains **no theorems at all** (only `Prop`-valued `abbrev`s). The 6,675 figure corresponds to `scripts/build.sh --all`. **CONFIRMED.**

**R8 — The 29/225 chain depends on 481 Lean modules that are not in the repository.**
`lean/vendor/release-lib/` contains only `MANIFEST.sha256` and `ORIGIN.md` (**0 `.lean` files**). `lean/vendor/bridge/GRHCharacterSum.lean:2-3` imports `Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.{ChebyshevPsiProgressionRelativeError, ExplicitFormulaDirichletZerosRightHalf}`, and `Goldbach.DoubleSieveTwist{,Local,Perron,Residue,Sides,Zeros}` import 7 more `Development.AbelianVarietyTheory.Proofs.*` modules. These supply the truncated Perron formula, the residue identity, `zeroCount_holds`, `zsumR_recip_le`, `GlobalTheory.T.norm_psi0_add_zsum_le`, `GlobalTheory.Lin.PsiRel.orth` — i.e. **the entire explicit-formula backbone of the 29/225 argument is in unfetched code**, pinned only by a sha256 manifest living in the same repo, from a source with no licence file (`lean/vendor/release-lib/ORIGIN.md:14-16`). Moreover those modules are filed under namespaces (`AbelianVarietyTheory.Proofs.GlobalInterpolation`, `IwasawaDecomposition`) unrelated to their content, so an auditor cannot read, from this repo, the statements of the analytic inputs. **CONFIRMED** (file-level; the content of the 481 modules was not available to me).

**R9 — Two dead interface defs in the DS5 contract layer.**
`DS5Plan.smoothTwist` (`DoubleSieve5Defs.lean:295-307`) and `DS5Plan.lFunctionSubpower` (`:309-313`) are declared, never proved, never used (1 repo-wide hit each). The theorems actually used are `ds5_smooth_twist` (`DoubleSieve5Perron.lean:66`) and `ds5_lfunction_subpower` (`DoubleSieve5LFunction.lean:148`), with *different, more general* signatures. An auditor reading `DoubleSieve5Defs.lean` could mistake the dead defs for the contract. **CONFIRMED.**

**R10 — No `sorry`/`axiom`/`native_decide`/`unsafe`/`opaque`/`implemented_by`/`extern` anywhere in `lean/`** (0 non-comment hits), including the 2,247-module closure and the 795-module vendored GRH tree. `VERIFY.md:23` records `[propext, Classical.choice, Quot.sound]` for all 117 audited declarations. **CONFIRMED by grep** (I could not run the build).

**R11 — Level-3 exponents have no Lean presence at all** (see §1.5). The "analytic lift" (which estimate is admitted for each class of terms, and how the exponent follows) exists only in prose/working notes/Python. README:30 admits this. **CONFIRMED.**

**R12 — Docstring vs. field mismatch on "strict slack".** `DoubleSieve6Defs.lean:114-115` says "The analytic cutoffs leave strict slack…", but the fields are non-strict (`typeI ≤ (1+t)/2`, `short ≤ 1/8 + t/4`, `:119-120`) and `compactGrid` sits **exactly on both boundaries** (`2032/3600 = (1+29/225)/2`, `566/3600 = 1/8 + (29/225)/4`). I found no downstream step that needs strictness, but the prose is not what the witness satisfies. **CONFIRMED (prose mismatch), SUSPECTED (no consequence).**

**R13 — The certificate is not checkable under default Lean limits.** Shards set `set_option maxRecDepth 20000` and `set_option maxHeartbeats 0` (e.g. `DoubleSieve6Data225DegreeChargeD2.lean:7-8`, `DoubleSieve6Data225GeometryD2Part01.lean:6-7`). `VERIFY.md:25-30` records that the fresh-kernel replay of the 29/225 certificate was **not** re-run on this cleaned tree (only on the development tree, 3 h 16 m / 10 GiB). **CONFIRMED from VERIFY.md**; no soundness implication.

### 4.2 SUSPECTED / needs a referee's attention

**S1 — The load-bearing analytic theorem is `DS5Plan.typeI2Grid` (`DoubleSieve5Defs.lean:234-242`), and it is very strong.**
It asserts: for every `a, σ, ρ, K` with `ρ < min(a/2, 1/30)`, every masked-twist family, every `A ⊆ [X,2X]` with `|A| ≥ X^a`, every box with `b.short ≤ X^{1/8 + a/4 − σ}`, `gridMean(P X)(srUpper X A (X^ρ))(boxSum X b) ≤ C X^{1−δ}` for some `δ > 0` — i.e. a **power saving below the Parseval bound `X`** for a *three-variable* (Type-I²) bilinear exponential sum, uniformly over the admissible family, **on the large spectrum**. The whole 29/225 result rests on it. It is proved in the tree (`DoubleSieve5TypeI2Grid.lean:277` ← `ds5_typeI2_circle` ← `ds5_large_side` + `ds5_retained_shell`), but it is exactly the statement a referee must read line by line: the retained-shell budget `retainedBudget` (`DoubleSieve5TypeI2Shell.lean:26-29`) is a sum of five terms each of which is `≤ X^{1−r}`, and the argument's substance is that all five are genuinely `o(X)` **simultaneously and uniformly in `b` and `A`**. The `x^{1+90r}/√|A| · (1 + short²/x^{1/4})` term is the most delicate (`…Shell.lean:104-130`). **SUSPECTED (high priority).** Note also that this is where the certificate's freedom is spent: the weight family must satisfy `HasMaskedTwists` (`DoubleSieve5Defs.lean:189-198`), a masked character-twist bound with square-root cancellation in `√(short/d)` — which is what makes the family "admissible", and what the GRH-driven `ds5_prime_residual_twists` (`DoubleSieve5PiecesResidual.lean:322`) supplies for the prime-residual family only.

**S2 — No LP, hence no optimality and no dual certificate.**
The README's "finite LP certificate" is, in Lean, a *primal value check* of one witness. The ledger's own `F-EXP-022` ("What the obstruction is (exact LP dual)") is marked `BARRIER` with `[proved] W3 exhibits finite duals with no prime mass, semiprime excess ≈1.8–2.1, three-prime deficit ≈1.0–1.3…` — i.e. the project believes there is a dual obstruction near `a ≈ 0.10–0.126`, but that reasoning is in working notes, not in Lean, and not refereed. So "29/225 is optimal for this method" is **not** a formal claim, and "LP" in the README over-describes the artifact. **SUSPECTED** (the ledger entry is prose I read at `ledger/LEDGER-FAILED-ROUTES.md:514-520`).

**S3 — `ds5_cover_of` / `ds_cover_of` was read but the `X ≤ 9` branch is only `interval_cases`-verified.**
`DoubleSieveClosing.lean:203-208`: `hfour : 2*X ≤ Y3 + Y3/4` is proved by `by_cases h10 : 10 ≤ X` then `interval_cases X <;> omega`. The constant `C = X₀ + 1 + 1 + 4·2^a` handles small `X`. Looks fine; the enumeration is over `X ∈ {4..9}`. **SUSPECTED-benign.**

**S4 — The "mass concentration" step is a plain Cauchy–Schwarz/Parseval, not a new large-values theorem.**
`ds5_spectrum_measure` is Parseval; `assigned_spectrum_integral_le` (`…ShellLarge.lean:37-100`) is Fubini over a disjoint partition of the spectrum into wide cells plus a *hypothesis* `hheight` bounding `Σ_i ∫_{U_i} (X/chartHeight)²`; that hypothesis is discharged by `eventually_assigned_height_integral_le` in `DoubleSieve5TypeI2ShellHeight`. The genuinely new content is the `topFourth`/`shortFourthMoment` combination inside the retained shell. I did not read `DoubleSieve5TypeI2ShellHeight` or `…Fourth` in full. **SUSPECTED (incomplete audit).**

**S5 — Possible mismatch: README:80's description of the route.**
"an exceptional set forces mass of the prime exponential sum onto a structured large spectrum, and a sieve with marked divisors, closed by a finite linear-programming certificate, bounds that mass." The Lean structure is: exceptional set ⇒ (pointwise ≤ 0 from the marked-divisor tables) + (mean > 0) ⇒ centered gap ⇒ mixed test on the large spectrum ⇒ branch bound from `typeI2Grid`. So "mass concentration onto a large spectrum" is accurate; "linear-programming certificate" is not (R-S2); and the direction "sieve … bounds that mass" is really "sieve *creates* the sign, large-values *caps* the mass". Minor but worth correcting in any write-up.

**S6 — `Goldbach.Unconditional.Canonical` / `STATEMENTS.md` §4 restatements were not audited by me.**
README:19 claims 58 restatements with all project definitions expanded, axiom-clean. I verified `Challenge.lean` is statement-only `abbrev`s (via the closure analysis) but did not read `Unconditional/Canonical.lean` (262 lines). **SUSPECTED (unverified).**

**S7 — The claimed GRH proof itself is extraordinary and unverifiable here.**
`New.grh` derives the zero-free half-plane from a one-sided bound on a weighted non-split-prime error (`New/Endgame/OneSidedCriterion.lean:26-33`, a Landau-type argument), which in turn comes from `star_inequality` (`New/Main.lean:121-145`). If correct this is a proof of GRH. I can confirm only that the 795-module vendored tree contains no forbidden constructs and that `VERIFY.md:36` records a 206,407-declaration replay with the three standard axioms. **The mathematical validity of the GRH claim is unverified by this audit.** (Note also that the 29/225 chain, while it does *not* import `Main`, does use the explicit-formula library of the same claimed development via `release-lib`, so the two are not independent — `lean/vendor/release-lib/ORIGIN.md:8` asserts the contrary at the level of the GRH statement only.)

### 4.3 Not suspicious (checked and clean)

- No vacuous "sieve weight": `sharpScore` (`DoubleSieve6MeanClasses.lean:22-26`) is an explicit `log X · f(arithmeticType n)` on squarefree `t`-rough `n` in a dyadic interval; `scoreByDivisors` is proved equal to the type score (`DoubleSieve6PiecesColumns.lean:208-229`).
- No hidden restriction in `sumFailures` / `classicalFailures` / `dsTargetSet`.
- `analyticInputs` is **not** near-tautological: it is proved at `DoubleSieve6Analytic.lean:15-49` from `ds5_typeI2_grid` + `witness_stage2B` + `choose_ramp_branches`, with `c = margin/8 > 0` coming from `hc.margin.1`.
- `ds6_no_subset_of`'s `ε := c/(total+1)` budget argument is a genuine strict inequality (`DoubleSieve6Closing.lean:29-34`), not a `≤` that could be tight in the wrong direction.
- 0 hits for `Kloosterman`, `PublishedKloostermanBound`, `spectral` as a hypothesis in the 2,247-module 29/225 closure: the level-1 chain uses the **elementary** short-fraction fourth moment (`DoubleSieve5ShortMoment.lean:229`, "The elementary short-fraction fourth moment of K3H (1). The modulus can be composite, and the denominator interval may contain (1)"), with the classical `(1 + F⁴/q)` loss — no Weil/Kloosterman input.
- `lean/heavy/` is a separate lake lib (`lakefile.toml`, `GoldbachMilestones`, `srcDir = "lean/heavy"`), unreachable from `Goldbach.+`; **the 29/225 headline does not depend on the 29 GB modules.**

---

## 5. Transferable ideas (genuinely new devices visible in the source)

1. **Exponent-vector ("rough type") reduction of a sieve weight to a finite combinatorial object.** `DoubleSieve6Defs.lean:138-191` (`RoughType`, `Table.score`) + `DoubleSieve6PiecesColumns.lean:183-229` (`scoreByDivisors`, `score_arithmetic_eq`). The weight of `n` depends only on the *sorted vector of relative log-sizes* `u_i = log p_i / log n` of its prime factors; the whole weight is a finite table lookup keyed by which grid cell each `u_i` (and each partial sum `Σ_{i∈s} u_i`) falls into. This reduces "optimise a sieve weight" from an infinite-dimensional problem to a finite table problem, and it is what makes a finite certificate possible. Plain-language: replace `n` by its factorisation shape, discretise the shape on a grid of denominators `3600`, and let a table assign an integer coefficient to each cell.

2. **The mean of such a weight is an explicit integral over a simplex with density `∏u_i^{-1}`.** `DoubleSieve6Defs.lean:193-201` (`sortedSlice`, `typeMean`) and the GRH-dependent `sharpScore_mean` (`DoubleSieve6Mean.lean:180`). This is the Dickman/rough-number density in "exponent-vector chart" form; the repo's version is fully formalised, including the arithmetic-to-continuum transfer with error terms and the degree cut-off `2 ≤ k ≤ ⌈1/t⌉−1`. Plain-language: the average of a multiplicative weight over `t`-rough integers is an integral over the simplex of exponent vectors, with density `1/∏u_i`, and only degrees up to `1/t` occur.

3. **Alternating two-slot compensation with a terminal peak charge.** `DoubleSieve6Defs.lean:37-70` (`ResidualState.start/subtractRight/subtractLeft/corrected/terminalBound`) and `DoubleSieve6Compare.lean:18-104`. A chain of tables is applied alternately to the two convolution slots; each subtraction replaces a residual by `max 0 (residual − D)`, which preserves the invariant `tensor ≤ left·right`; paying a constant `peak` in the final slot kills the product. This is a clean, abstract, machine-checked version of the "two-sided linear sieve alternation" that is usually entangled with the arithmetic. Plain-language: build a bilinear form out of alternating one-sided minorants so that its value is `≤ 0` on every non-diagonal pair, and pay a fixed price at the end.

4. **"Mean positive, pointwise non-positive" as the contradiction engine.** `DoubleSieve6GapModel.lean:111-116` + `DoubleSieve6Compare.lean:180-189` + `DoubleSieve6Closing.lean:24-52`. The certificate supplies `margin ≤ net` (mean) and `terminal` (pointwise); their combination forces a strictly negative centered gap on *every* exceptional `n`, which is then incompatible with a large-values bound. This is a reusable template: any situation where you can certify a sign pointwise and the opposite sign on average gets you a "no large subset" conclusion for free.

5. **Boxed/guarded realisation of a continuum mean by a finite mesh, paid from a single allowance.** `DoubleSieve6GapModel.lean:28-73` (`Witness.boundaryPrice`, `witness_mesh_exists`): the continuous `typeMean` is replaced by a `J`-box discretisation; the total cost of the guard plus both label changes is `(2A + C)·boundaryMass`, and `J` is chosen large enough that this is `≤ allowance = 10^{-12}`. Plain-language: pay for the discretisation error out of the certificate's margin, with an explicit budget.

6. **Structured large spectrum = large values of `Â_A` ∩ arc-height condition.** `DoubleSieve5Defs.lean:208-215` + `SieveRangeDefs.lean:67-74`. The novel ingredient is not large values per se but the *conjunction* with the height parameter `B X d = q(1 + X|β|) ≥ X^ρ`, and the decomposition of the spectrum into "wide cells" with an integrated height cost (`DoubleSieve5TypeI2ShellLarge.lean:37-100`). Plain-language: only look at frequencies where the exceptional set is both strongly represented and the rational approximation is good; then the integral over that set is controlled by the height chart.

7. **Elementary short-fraction fourth moment with composite modulus and `1` allowed in the denominator interval.** `DoubleSieve5ShortMoment.lean:229` (`ds5_short_fourth_moment`), bound `≪ qF⁴(1+2K/F)⁵(1+F⁴/q)U⁴X^ε`, proved from additive orthogonality + a solution count + Mathlib's `harmonic_divisor_bound`. Plain-language: the Deshouillers–Iwaniec "Kloosterman without Weil" fourth moment in its elementary form, which is what lets the level-1 theorem avoid any spectral or Kloosterman input.

8. **Certificate as an interval-arithmetic enclosure of real simplex integrals.** `DoubleSieve6Data225.lean:56-107` (`Compact225Intervals`, `compact225_net_of_intervals`) + `DoubleSieve6FiniteNet.lean:46-117` (`NetBounds`, `net_sound`) + `DoubleSieve6Mass.lean:181-207` (`massRow_sound`). The real integrals in `net` are enclosed by *recorded rational intervals* whose containment is proved, then pushed through interval arithmetic. Plain-language: the continuum part of the certificate is certified by rational interval enclosures, with the enclosure soundness itself proved in Lean (exact determinant volumes + Grundmann–Möller cubature with explicit tail bounds).

9. **Guaranteed coverage from volume equality.** `DoubleSieve6ChambersCover.lean:143-161` (`cover_of_volume`): if finitely many compact convex pieces lie in a compact convex set, are a.e.-disjoint, and their volumes sum to the volume of the set, then their union *equals* the set pointwise. Plain-language: an elegant way to turn an integer volume check into a complete cover statement, avoiding any topological case analysis.

10. **`retainedSides_of_cutoff` as an automatic parameter-validity lemma.** `DoubleSieve5TypeI2Shell.lean:137-201`. From the two hypotheses `b.short ≤ X^{1/8+a/4−σ}` and `max(left,right) ≤ X^{(1−a)/2+r}` plus product comparability, the lemma *derives* `a < 1/6` and all four retained-scale conditions. Plain-language: the admissible region for the target exponent is a consequence of the box geometry, not an assumption — which is why `a < 1/6` appears as a *derived* cap.

---

## 6. What I did not audit (explicit gaps)

- `DoubleSieve5TypeI2ShellHeight.lean`, `…Fourth.lean`, `…Charts.lean`, `…Dual.lean`, `…Refinement.lean` (the internals of the retained shell) — only the top-level statements/budgets.
- `DoubleSieve5MeanAuxFibre.lean` (largest-prime fibre decomposition, 662+ lines) — only `ds5_classes_of`/`signed_table_classEstimate` names.
- `DoubleSieve6Variance*.lean`, `DoubleSieve6MeanBoundary.lean`, `DoubleSieve6Profiles*.lean` — only via the statements cited.
- `Goldbach.Unconditional.Canonical.lean` (58 restatements).
- The 481 modules of `lean/vendor/release-lib` (not present in the repo).
- The mathematical validity of the vendored GRH proof.
- `papers/goldbach-exceptional-set.tex` (the intended exposition) — not read; the README/papers are explicitly not peer reviewed.
