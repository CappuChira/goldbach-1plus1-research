# RAW AUDIT — `Conjectures.Goldbach.FrontierNoSiegelZero` (Lean 4.36.0)

- Target file: `D:\hajimi\goldbach-work\lean\Conjectures\Goldbach\FrontierNoSiegelZero.lean`
- Size: 429,900 bytes, **8,963 lines** (verified: `([IO.File]::ReadAllText(p) -split "`n").Count - 1 = 8963`)
- SHA-256 of the file: `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1`
- Repo HEAD: `6a54a836fc5fc1e1504fb6acc61fc926a0b52291` (verified with `git -C D:\hajimi\goldbach-work rev-parse HEAD`)
- Toolchain: `leanprover/lean4:v4.36.0`; `lean --version` → `Lean (version 4.36.0, x86_64-w64-windows-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- Mathlib: `.lake/packages/mathlib` at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (= the rev pinned in `lean/lake-manifest.json`), **working tree clean** (`git status --porcelain` empty; HEAD commit `fc4f59e577… "chore: bump toolchain to v4.36.0 (#46085)"`, Mon Nov 16 18:06:17 2026)
- Audit performed read-only; out-of-tree compile in `D:\w7a`; artifacts in `…\work\audit\`.

---

## 1. T1 — Statement fidelity (ladder ①)

### 1.1 Main theorem, verbatim (`FrontierNoSiegelZero.lean:8957-8963`)

```lean
theorem Conjectures.Goldbach.FrontierNoSiegelZero :
    ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ), χ ^ 2 = 1 → 1 - c / Real.log ((q : ℝ) + 2) < β → β < 1 → DirichletCharacter.LFunction χ (β : ℂ) ≠ 0 := by
  apply GoldbachResearch.PrimitiveSiegel.no_siegel_zero_of_primitive_gap
  obtain ⟨c, hc, hbound⟩ := OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof
  refine ⟨c, hc, ?_⟩
  intro q hq hthree χ hprim hne hreal β hpos hlt hzero
  exact hbound q hthree χ hprim hne hreal β ⟨hpos, hlt, hzero⟩
```

Elaboration as reported by the kernel (`#check @Conjectures.Goldbach.FrontierNoSiegelZero`, see `axioms.txt`):

```
Conjectures.Goldbach.FrontierNoSiegelZero : ∃ c,
  0 < c ∧
    ∀ (q : ℕ) [inst : NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ),
      χ ^ 2 = 1 → 1 - c / Real.log (↑q + 2) < β → β < 1 → DirichletCharacter.LFunction χ ↑β ≠ 0
```

This is **identical** to the statement recorded by Wave 6B, and identical to the `statement` field of the repo's own registry entry (`research/gaps.json:12218`).

### 1.2 Weakening / vacuity analysis

| Question | Finding | Evidence |
|---|---|---|
| Is `χ ^ 2 = 1` the right quadratic condition? | Yes. `DirichletCharacter ℂ q = (ZMod q)ˣ →* ℂ`; `χ^2 = 1` forces `χ a ∈ {±1}` on units, i.e. real-valued (order ≤ 2). It **includes the principal character** (handled separately, see below) and **imprimitive** characters. Satisfiable for every `q ≥ 1` (principal char); non-principal examples exist (e.g. Legendre mod 3/5). | `private theorem real_of_square_one` (`:8852-8859`) proves `(χ a).im = 0` from `χ^2=1` |
| Does it cover all `q`? | Yes — `∀ (q : ℕ) [NeZero q]`, i.e. **all `q ≥ 1`**, no "sufficiently large" quantifier, no `3 ≤ q`. The `3 ≤ q` restriction is only inside the upstream-style intermediate `dirichlet_real_zero_bound`. | `:8958` vs `:8792` |
| Is it the *full* "no Siegel zero"? | Yes. `1 - c/log(q+2) < β < 1 → L(β,χ) ≠ 0` for every real (quadratic) χ mod q, with an absolute `c > 0`, is exactly the classical "no Landau–Siegel zero" statement (in negation form). `0 < β` is not a hypothesis but is derived (`:8928`). | `:8958`, `:8912-8953` |
| Is `DirichletCharacter.LFunction` the analytic continuation, or only the Dirichlet series? | **Analytic continuation.** Mathlib source `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:52-60`: docstring "The unique meromorphic function ℂ → ℂ which agrees with `∑' n : ℕ, χ n / n ^ s` wherever the latter is convergent… Note that this is not the same as `LSeries χ`: they agree in the convergence range, but `LSeries χ s` is defined to be `0` if `re s ≤ 1`", and `noncomputable def LFunction (χ : DirichletCharacter ℂ N) (s : ℂ) : ℂ := ZMod.LFunction χ s`; `Mathlib/NumberTheory/LSeries/ZMod.lean:85-86`: `noncomputable def LFunction (Φ : ZMod N → ℂ) (s : ℂ) : ℂ := N ^ (-s) * ∑ j : ZMod N, Φ j * hurwitzZeta (toAddCircle j) s`. **Confirmed against the compiled oleans actually used** (`mathlibcheck.log`): `def DirichletCharacter.LFunction … := fun {N} [NeZero N] χ s => ZMod.LFunction (⇑χ) s`, `def ZMod.LFunction … := fun {N} [NeZero N] Φ s => ↑N ^ (-s) * ∑ j, Φ j * HurwitzZeta.hurwitzZeta (ZMod.toAddCircle j) s`. So the statement is **not** weakened to the half-plane of convergence. | `mathlibcheck.log`, Mathlib sources |
| Guarded by a typeclass / bundled hypothesis? | Only `[NeZero q]` (a Prop instance meaning `q ≠ 0`). **No `class`/`structure` is declared in the file at all** (`structure: 0`, `class: 0` in stripped code). The only `instance`s are 4 `scoped instance`s of *facts* about `CyclotomicField n ℚ` (`:1905-1923`), derived from Mathlib, carrying no hypotheses. The only `variable` declarations are `:29 variable {q : ℕ} [NeZero q]`, `:2306 variable (n : ℕ) [NeZero n] (K : Type*) [Field K] [NumberField K]`, `:4961 variable {K V : Type*} [DivisionRing K] [AddCommGroup V] [Module K V]` — all data/typeclass variables, **no Prop hypotheses**. | `declstats.txt`, `:1905-1923` |
| Trivially true / degenerate `c`? | No. `c` is existential (`∃ c : ℝ, 0 < c ∧ …`), not an explicit numeral; it is produced as `let c := min u (min 1 d * Real.log 2)` (`:8918`) from the upstream existential constant `u` and the continuity radius `d` of `principal_window`. So `c` is **not numerically effective** in this file, but it is a genuine positive constant. The statement would be false for a too-large `c` if a Siegel zero existed, so it is not vacuous. | `:8898-8920` |
| Principal character / small `q` handled? | Yes: `principal_window` (`:8898-8910`) gives `riemannZeta (β:ℂ) ≠ 0` on `1-d < β < 1` from `riemannZeta_residue_one`, then `LFunction_modOne_eq` + `changeLevel_nonzero` (`:8874-8893`) transfer to every level `q`; `level_lower_bound` (`:8861-8872`) handles `q ≤ 2` for non-principal χ. | `:8929-8934`, `:8935-8953` |

### 1.3 Other important public declarations (verbatim)

`def PrimitiveGap` (`:8846-8850`):
```lean
def PrimitiveGap : Prop :=
  ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q], 3 ≤ q →
    ∀ χ : DirichletCharacter ℂ q, χ.IsPrimitive → χ ≠ 1 →
      (∀ a : ZMod q, (χ a).im = 0) → ∀ β : ℝ, 0 < β → β < 1 →
        χ.LFunction (β : ℂ) = 0 → c ≤ (1 - β) * Real.log (q : ℝ)
```

`theorem no_siegel_zero_of_primitive_gap` (`:8912-8915`) — the primitive→arbitrary transfer:
```lean
theorem no_siegel_zero_of_primitive_gap (hgap : PrimitiveGap) :
    ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ),
      χ ^ 2 = 1 → 1 - c / Real.log ((q : ℝ) + 2) < β → β < 1 →
        DirichletCharacter.LFunction χ (β : ℂ) ≠ 0 := by
```

`theorem dirichlet_real_zero_bound` (`:8791-8796`) — the upstream-shaped core claim:
```lean
theorem dirichlet_real_zero_bound :
    ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q], 3 ≤ q →
      ∀ χ : DirichletCharacter ℂ q, χ.IsPrimitive → χ ≠ 1 →
        (∀ a : ZMod q, (χ a).im = 0) → ∀ β : ℝ,
          (0 < β ∧ β < 1 ∧ DirichletCharacter.LFunction χ (β : ℂ) = 0) →
            c ≤ (1 - β) * Real.log (q : ℝ) := by
```

`theorem WeightedTorusJets.dirichletRealZeroBound_proof` (`:8827-8834`, body `exact WeightedTorusJets.dirichlet_real_zero_bound`).

`theorem source_real_zero_uniform_master_bound` (`:8715-8727`) — note the `q ≠ 8` hypothesis (removed in the final step by `hqtop.eventually_ne_atTop 8` at `:8807-8808`):
```lean
theorem source_real_zero_uniform_master_bound :
    ∃ C : ℝ, 0 < C ∧ ∀ H : ℕ, 86713344 ≤ H → ∃ CH : ℝ,
      ∀ (q : ℕ) [NeZero q], 3 ≤ q → q ≠ 8 →
      ∀ χ : DirichletCharacter ℂ q,
        (∀ x : ZMod q, (χ x).im = 0) → χ.IsPrimitive → χ ≠ 1 →
      ∀ β : ℝ, 0 < β → β < 1 → DirichletCharacter.LFunction χ (β : ℂ) = 0 →
      ∀ N : ℕ, H ≤ N → 18818 ≤ N →
      let U : ℝ := (N : ℝ) ^ (4 / 3 : ℝ)
      let D : ℝ := (H : ℝ) ^ (2 / 3 : ℝ) / (4 * 97 ^ 2)
      1 ≤ 13 / 16 + (C + 13 / 24) * (Real.log (q : ℝ) / Real.log U) +
        C * ((1 - β) * Real.log (q : ℝ)) * (Real.log U / Real.log (q : ℝ)) +
        (CH + 13 / 12 * Real.log 8) / Real.log U +
        C / (D * Real.log U) + 3 / (2 * D * U) := by
```

`theorem source_analytic_lemma` (`:3134-3150`) — prime-bias estimate (abridged statement quoted in full in the file; hypotheses are `χ.IsPrimitive`, `χ ≠ 1`, `(∀ a, (χ a).im = 0)`, `0 < β < 1`, `LFunction χ β = 0`, `3 ≤ X`):
```lean
theorem source_analytic_lemma :
    ∃ C : ℝ, 0 < C ∧
      (∀ (q : ℕ) [NeZero q], 3 ≤ q → ∀ χ : DirichletCharacter ℂ q,
        χ.IsPrimitive → χ ≠ 1 → (∀ a : ZMod q, (χ a).im = 0) →
        ∀ β : ℝ, 0 < β → β < 1 → DirichletCharacter.LFunction χ (β : ℂ) = 0 →
        ∀ X : ℝ, 3 ≤ X →
        (∑ p ∈ Nat.primesLE ⌊X⌋₊ with χ ((p : ℕ) : ZMod q) = 1, Real.log p / p) ≤
          C * Real.log q + C * (((1 - β) * Real.log q) * (Real.log X) ^ 2 / Real.log q)) ∧
      (∀ H : ℕ, 2 ≤ H → ∃ CH : ℝ, …)
```

`theorem combined_logDeriv_upper` (`:1190-1195`) — Landau-type log-derivative inequality:
```lean
theorem combined_logDeriv_upper :
    ∃ K : ℝ, 0 < K ∧ ∀ (q : ℕ) [NeZero q], 3 ≤ q →
      ∀ χ : DirichletCharacter ℂ q, χ.IsPrimitive → χ ≠ 1 → (∀ a : ZMod q, (χ a).im = 0) →
      ∀ s β : ℝ, 1 < s → s ≤ 2 → 0 < β → β < 1 → χ.LFunction (β : ℂ) = 0 →
        (-logDeriv riemannZeta (s : ℂ) - logDeriv χ.LFunction (s : ℂ)).re ≤
          K * Real.log q + 1 / (s - 1) - 1 / (s - β)
```

`theorem dirichlet_disk_expansion` (`:991-1000`) — the disk expansion:
```lean
theorem dirichlet_disk_expansion {q : ℕ} [NeZero q] (hq : 3 ≤ q)
    (χ : DirichletCharacter ℂ q) (hχ : χ ≠ 1) :
    ∃ Z : Finset ℂ,
      (∀ ρ ∈ Z, ρ.re < 1) ∧
      (∀ β : ℝ, 1 / 2 ≤ β → β < 1 → χ.LFunction (β : ℂ) = 0 →
        (β : ℂ) ∈ Z ∧ 0 < analyticOrderNatAt χ.LFunction (β : ℂ)) ∧
      ∀ s : ℝ, 1 < s → s ≤ 2 →
        ‖logDeriv χ.LFunction (s : ℂ) -
          ∑ ρ ∈ Z, (analyticOrderNatAt χ.LFunction ρ : ℂ) / ((s : ℂ) - ρ)‖ ≤
            (130200 * 2501 : ℝ) * Real.log q
```

`theorem logDeriv_partial_fraction_disk` (`:862-870`) — Borel–Carathéodory/Jensen partial fraction on a disk (generic `f`, hypothesis is only an analytic bound on a slightly smaller disk):
```lean
theorem logDeriv_partial_fraction_disk {f : ℂ → ℂ} {c : ℂ} {R B : ℝ} (hR : 0 < R)
    (hf : AnalyticOnNhd ℂ f (closedBall c R)) (hf0 : f c ≠ 0) (hB : 2 ≤ B)
    (hfB : ∀ w ∈ closedBall c (24 / 25 * R), ‖f w‖ ≤ B * ‖f c‖) :
    ∃ Z : Finset ℂ, …  ∀ s ∈ closedBall c (83 / 100 * R), f s ≠ 0 →
        ‖logDeriv f s - ∑ ρ ∈ Z, (analyticOrderNatAt f ρ : ℂ) / (s - ρ)‖ ≤ 130200 / R * Real.log B
```

`theorem source_character_global_greedy_determinant_master_bounds` (`:8189-8276`) — the deepest hypothesis-carrying statement. Its hypothesis bundle is: `(hreal : ∀ x, (χ x).im = 0)`, `(hprim : χ.IsPrimitive)`, `(hne : χ ≠ 1)`, and
```lean
    (hfield : characterField (8 * q) (CyclotomicField (8 * q) ℚ) ℂ
      (DirichletCharacter.changeLevel (dvd_mul_left q 8) χ) ≠
        sourceSqrtTwoField q (CyclotomicField (8 * q) ℚ))
```
and the conclusion's last clause (`:8261-8276`) delivers the master inequality `1 ≤ 3/4*(1+S₂/S₁) + …` under `18818 ≤ N`. The `hfield` hypothesis is discharged in `source_real_zero_uniform_master_bound` by `characterField_ne_sourceSqrtTwoField_of_ne_eight` (`:8684-8699`) together with `q ≠ 8`.

`Lemma3.interpolation` (`:7720-7729`) — the jmreilly1113 interpolation lemma (hypotheses `hA : Function.Surjective A`, `hker : LinearMap.ker A = Submodule.span ℂ {c}`, `hc : LinearIndependent ℚ c`, `1 ≤ N`, `∀ j, 3*(N-1) ≤ t j`, `hbudget : (4*(N-1)+1)^4 < ∏ j, (t j - 3*(N-1) + 1)`).

`theorem exists_contrary_sequence` (`:3299-3311`) — from the negation of the target, produce a sequence `q n → ∞`, primitive real `χ n`, real zeros `β n` with `(1-β n)·log q n → 0`.

`theorem prime_log_div_bounded_error` (`:2982-2984`, namespace `OAI.SiegelZeros.WeightedTorusJets.Mertens`) — Mertens:
```lean
theorem prime_log_div_bounded_error :
    ∃ C > 0, ∀ x : ℝ, 1 ≤ x →
      |∑ p ∈ Nat.primesLE ⌊x⌋₊, log p / p - log x| ≤ C
```

`theorem normalized_master_bound` (`:6523-6532`) — the arithmetic core of the final contradiction (pure `linarith`/`ring` after `field_simp`).

### 1.4 Constants and ranges actually produced

- Constants in the final statement: a single **existential** `c > 0` (`∃ c : ℝ, 0 < c`), not an explicit numeral. Inside, the upstream constant is also existential (`dirichlet_real_zero_bound`, `:8791`), and the explicit numeric literals that do appear are *parameters*, not the constant: `H = 86713344` (`:8629`, `:8641`), `18818` (`:8721`), `4*97^2` (`:8723`), `13/16`, `13/24`, `13/12` (`:8724-8726`), `130200`, `2501` (`:1000`, `:1197`).
- Range of validity: **all `q ≥ 1`** (`[NeZero q]`), all `χ : DirichletCharacter ℂ q` with `χ ^ 2 = 1` (principal, imprimitive and primitive), all real `β` with `1 - c/log(q+2) < β < 1`.
- Effectivity: `c` is *not* given explicitly and is obtained by classical `obtain` from existence lemmas (`:8916-8920`, `:8799`), so no effective numerical bound is produced by this file.

---

## 2. T2 — Hidden assumptions / black boxes (ladder ① and ④)

### 2.1 Token scan of the target file (comments **and** string literals stripped)

Script: `work\audit\scan.py` (run with `python -I`); raw output `work\audit\scan_target.txt`.

| token | count in target file |
|---|---|
| `sorry` | **0** |
| `admit` | **0** |
| `axiom` | **0** |
| `opaque` | **0** |
| `unsafe` | **0** |
| `partial` | **0** |
| `native_decide` | **0** |
| `ofReduceBool` | **0** |
| `implemented_by` | **0** |
| `extern` | **0** |
| `debug.skipKernelTC` | **0** |
| `sorryAx` / `sorry_` | **0** |
| `Classical.arbitrary` / `Classical.choice` (as tactic/term) | **0** |
| `set_option` | **0** |
| `by_contra` | 29 (legitimate; listed in `scan_target.txt`) |

Keyword census of the stripped code (`declstats.txt`): `theorem 350`, `lemma 27`, `def 37`, `abbrev 3`, `instance 4` (all `scoped instance`, facts only), `structure 0`, `class 0`, `axiom 0`, `opaque 0`, `inductive 0`, `example 0`, `noncomputable 23`.
Declarations: **398 public**, **19 private** (full public list with line numbers: Appendix A / `declstats.txt`).

### 2.2 Import closure

- The file's **only** import is `import Mathlib` (`FrontierNoSiegelZero.lean:1`; verified by grep `^\s*import` → single hit).
- Therefore the project-file transitive closure of imports is **just this file** (verified by `deps.py`: `IMPORT LINES OF TARGET: ['Mathlib']`).
- No project module is imported, so no hidden project-level hypothesis can enter.
- The Mathlib side: every Mathlib declaration in the transitive dependency cone is sorry-free, because `#print axioms` on the main theorem reports only `[propext, Classical.choice, Quot.sound]` (no `sorryAx`) — see §3.3.

### 2.3 `class`/`structure`/hypothesis-carrying `variable`s

- **No `class` and no `structure` is declared in the file** (0 hits in stripped code).
- Hypothesis-like `variable`s: **none**. The three `variable` lines (`:29`, `:2306`, `:4961`) are data/typeclass variables only.
- The only "bundled" hypotheses anywhere are ordinary explicit hypotheses of intermediate lemmas (`χ.IsPrimitive`, `χ ≠ 1`, `hfield`, `hreal`, `hbudget`, …), and the main theorem has **no** hypotheses at all (`theorem Conjectures.Goldbach.FrontierNoSiegelZero : … := by`, `:8957`).

### 2.4 Proof skeleton (dependency order) with the mathematical input of each stage

| # | Stage | Key declarations (file:line) | Mathematical input | Unconditional / classical? |
|---|---|---|---|---|
| 1 | Growth + anchor for `L(s,χ)` | `GoldbachGrhGrowth.norm_regularizedLFunction_le` (`:392`), `one_fourth_le_norm_LFunction_anchor` (`:483`), `LFunction_eq_remainderMellin` (`:357`) | Mellin representation of `L` for `1 < Re s` (proved locally from Mathlib `LFunction_eq_LSeries` + integrals); `‖L(w)‖ ≤ 25 q (1+‖w‖)²` for `Re w ≥ 1/8`; `‖L(2,χ)‖ ≥ 1/4` | Classical (elementary) |
| 2 | Landau / Borel–Carathéodory disk expansion | `GoldbachGrhLogDerivative.logDeriv_partial_fraction_unit` (`:693`), `logDeriv_partial_fraction_disk` (`:862`), `Goldbach.Siegel.dirichlet_disk_expansion` (`:991`), `logDeriv_re_lower` (`:1090`) | Jensen/Borel–Carathéodory partial fraction of `L'/L` on the disc of radius `15/8` about `2`; uses Mathlib `DirichletCharacter.differentiable_LFunction` and `LFunction_ne_zero_of_one_le_re` (Hadamard–de la Vallée Poussin non-vanishing for `Re s ≥ 1`) | Classical, unconditional |
| 3 | Prime bias | `OAI…combined_logDeriv_upper` (`:1190`), `primebias_sampling_point` (`:2730`), `positive_prime_mass_of_logDeriv_upper` (`:2741`), `good_mass_of_estimates` (`:3081`), `source_analytic_lemma` (`:3134`), `source_good_prime_mass_all_parameters` (`:3413`) | `-ζ'/ζ - L'/L` bound + Euler-product identity ⇒ `∑_{p≤X, χ(p)=1} log p / p` small, `∑_{p≤X, χ(p)=-1} log p / p ≈ log X` | Classical (Landau/Mertens), unconditional |
| 4 | Mertens | `WeightedTorusJets.Mertens.prime_log_div_bounded_error` (`:2982`) with `E₁Λ`, `E₁p`, `E₁` (`:2853-2979`) | `∑_{p≤x} log p / p = log x + O(1)` | Classical, unconditional (adapted from PrimeNumberTheoremAnd) |
| 5 | Cyclotomic Frobenius / Gauss sums / discriminants | `exists_cyclotomic_frobenius_congruence` (`:1872`), `arithFrobAt_*` (`:1781-1837`), `cyclotomic_gaussSum_action` (`:2282`), `characterField_*` (`:2309-2400`), `isFundamentalDiscr_quadratic` (`:3686`), `characterField_discr_eq_signed_conductor` (`:4089`) | Explicit Frobenius action in `Q(ζ_{8q})`, quadratic Gauss sums, fundamental discriminants | Classical, unconditional |
| 6 | Biquadratic field + jet determinant (the *new* mathematics) | `source_biquadratic_arithmetic_of_field_ne` (`:4271`), `weighted_interpolation_determinant_dvd` (`:4482`), `exists_integral_jet_determinant_divisible` (`:4615`), `source_character_global_greedy_determinant_divisibility` (`:5741`), `archimedean_jet_determinant_bound` (`:6059`), `finite_place_bounds_of_source_determinant` (`:6197`), `source_character_global_greedy_determinant_full_local_bounds` (`:6419`), `normalized_master_bound` (`:6523`), `uniform_master_bound` (`:8595`), `source_character_global_greedy_determinant_master_bounds` (`:8189`) | Builds `B = ℚ(√d, √2)`, a weight-sorted "jet" matrix over `𝓞 B` whose determinant `Δ ≠ 0` is divisible by `p^{∑ α_i0/p}` for primes with `χ(p) = -1` and bounded above at the archimedean place ⇒ `1 ≤ 13/16 + (small)` | **New / unrefereed** (upstream openai/math argument) |
| 7 | Interpolation (jmreilly1113) | `Lemma3.exists_annihilator` (`:7527`), `exists_vanishing` (`:7586`), `exists_lattice_nonvanishing` (`:7643`), `Lemma3.interpolation` (`:7720`), `Lemma3.rectangle` (`:7973`), `Lemma3.bridge_descent` (`:8021`), `Lemma3.bridge_main` (`:8068`), `actual_biquadratic_rectangle_span` (`:8164`) | Polynomial interpolation on the lattice `{0..N-1}^4` under a degree budget | New; formalized independently by jmreilly1113 (Lean, standard axioms) |
| 8 | Contradiction | `exists_contrary_sequence` (`:3299`), `exists_fixed_parameters_not_eventually_uniform_bound` (`:8628`, `H = 86713344`), `source_real_zero_uniform_master_bound` (`:8715`), `dirichlet_real_zero_bound` (`:8791`) | Limits: with `N = ⌈q^γ⌉`, the master inequality's RHS → `13/16 + C·δ·(4γ/3) + …` < 1, contradicting `1 ≤ …` | Elementary real analysis |
| 9 | Transfer primitive → arbitrary quadratic | `real_of_square_one` (`:8852`), `level_lower_bound` (`:8861`), `changeLevel_nonzero` (`:8874`), `principal_window` (`:8898`), `no_siegel_zero_of_primitive_gap` (`:8912`) | `χ = ψ ∘ (conductor → level)`; `L(s, χ) = L(s, ψ)·∏_{p∣q, p∤m}(1-ψ(p)p^{-s})` (Mathlib `LFunction_changeLevel`), each factor `≠ 0` for `0 < s < 1`; principal case via `riemannZeta_residue_one` + `LFunction_modOne_eq` | Classical, unconditional |

**Single deepest step:** stage 6 (`source_character_global_greedy_determinant_master_bounds`, `:8189-8331`, fed by `:4271-6390` and by `Lemma3.interpolation` `:7720`). It is the only place where a genuinely new (non-classical) mathematical argument is used; everything else is classical analytic number theory re-proved from Mathlib.

---

## 3. T3 — Independent out-of-tree compile + axiom check (ladder ②)

### 3.1 Compile

- Copy: `D:\w7a\Conjectures\Goldbach\FrontierNoSiegelZero.lean` (429,900 bytes, identical to the repo file).
- Command (script `work\audit\compile.ps1`, run from `D:\w7a`):
  `lean -o Conjectures\Goldbach\FrontierNoSiegelZero.olean Conjectures\Goldbach\FrontierNoSiegelZero.lean`
  with `LEAN_PATH` = goldbach-work `.lake/build/lib/lean` + the package build dirs (`mathlib`, `batteries`, `aesop`, `Qq`, `proofwidgets`, `importGraph`, `LeanSearchClient`, `plausible`) + `D:/w7a`. (`Cli` has no build dir — reported `MISSING`, harmless: nothing in the import cone needs it.)
- **Result: exit code 0, wall time 186.5 s**, output olean `D:\w7a\Conjectures\Goldbach\FrontierNoSiegelZero.olean` (33,462,400 bytes).
- Memory: the `lean` process showed ≈13.8 GB private memory / 3.5 GB working set when sampled mid-run (not a measured peak).
- Diagnostics: **only 6 warnings, no errors, and in particular no `declaration uses 'sorry'` warning**:
  - `:1025:8` `if_neg` deprecated; `:1997:9` `MonoidHom.coe_coe` deprecated; `:2371:31` `IntermediateField.le_iff_le` deprecated; `:5295:5` `Matrix.linearIndependent_rows_iff_isUnit` deprecated; `:7536:13` unused simp arg `coe_aeval_eq_eval`; `:7618:10` `if_neg` deprecated; `:7702:22` unused simp arg `degreeOf_X`.
- Full log: `work\audit\compile.log`.

### 3.2 Axiom check

- File `D:\w7a\AxiomCheck.lean` = `import Conjectures.Goldbach.FrontierNoSiegelZero` + `#check @…` / `#print axioms …` (note: `D:/w7a` must come **first** in `LEAN_PATH`, otherwise this Lean build reports the first path entry and fails to find the olean).
- **Result: exit code 0, wall time 50.1 s.** Full output: `work\audit\axioms.txt` (also `D:\w7a\axiomcheck.log`).

Verbatim axiom output:

```
'Conjectures.Goldbach.FrontierNoSiegelZero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachResearch.PrimitiveSiegel.no_siegel_zero_of_primitive_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichlet_real_zero_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_real_zero_uniform_master_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_character_global_greedy_determinant_master_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_analytic_lemma' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.exists_contrary_sequence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Lemma3.interpolation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.Siegel.combined_logDeriv_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.Siegel.dirichlet_disk_expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachGrhLogDerivative.logDeriv_partial_fraction_disk' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachGrhGrowth.LFunction_eq_remainderMellin' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.Mertens.prime_log_div_bounded_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx`, no `Lean.ofReduceBool`, no `Lean.trustCompiler`.

### 3.3 Mathlib-side soundness spot checks

- Mathlib package is the pinned commit with a **clean working tree** (`git status --porcelain` empty), so the sources are the official ones.
- From the compiled environment (`work\audit\mathlibcheck.log`):
  - `DirichletCharacter.LFunction` / `ZMod.LFunction` reduce to the Hurwitz-zeta continuation (quoted in §1.2).
  - `'DirichletCharacter.LFunction_ne_zero_of_one_le_re' depends on axioms: [propext, Classical.choice, Quot.sound]` (statement `χ ≠ 1 ∨ s ≠ 1 → 1 ≤ s.re → LFunction χ s ≠ 0`).
  - Same for `LFunction_apply_one_ne_zero`, `differentiable_LFunction`, `LFunction_changeLevel`, `LFunction_modOne_eq`, `riemannZeta_ne_zero_of_one_le_re`.
- Additional tamper check: the two most load-bearing Mathlib modules were **re-compiled from the pristine pinned source** (copies of `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` and `Nonvanishing.lean` with `#print`/`#print axioms` appended), out of tree, both exit 0 — see Appendix D and `work\audit\mlcheck_DCCheck.log`, `work\audit\mlcheck_NVCheck.log`. The re-derived definition and axiom sets agree with what the prebuilt oleans report.

---

## 4. T4 — Downstream impact

### 4.1 Dependents inside `D:\hajimi\goldbach-work\lean` (script `deps.py`, output `dependents.txt`)

- Total project modules scanned: 6,206.
- **Direct dependents: 1** — `Conjectures.Goldbach.FixedModulusZeroClassSquare` (40,784 lines), `lean\Conjectures\Goldbach\FixedModulusZeroClassSquare.lean:9` `import Conjectures.Goldbach.FrontierNoSiegelZero`.
- **Transitive dependents: 12**, total **70,832 lines** (excluding the target):

| module | lines |
|---|---|
| `Conjectures.Goldbach.FixedModulusZeroClassSquare` | 40,784 |
| `Conjectures.Goldbach.BinaryShiftExceptionUnion` | 21,647 |
| `Conjectures.Goldbach.DigitalMirrorExceptions` | 2,912 |
| `Conjectures.Cuts.Taskc498ad5f91db46b6f87b2554` | 2,493 |
| `Conjectures.Cuts.Taskaeb44c032e36f43f6c81b588` | 846 |
| `Conjectures.Cuts.Task16efd0237886da3bd13ba9b9` | 706 |
| `Conjectures.Cuts.Task285759be9e2b5cf718930dc7` | 382 |
| `Conjectures.Cuts.Task6a36501918cc942706aaab91` | 298 |
| `Conjectures.Goldbach.GoldbachTuplesDensityOne` | 291 |
| `Conjectures.Cuts.Taskc498ad5f91db46b6f87b2554` (see above) | — |
| `Conjectures.Cuts.Task36be5cd937a02576f000cc6b` | 244 |
| `Conjectures.Cuts.Task3c38d8424d0c1d1166c1e09d` | 127 |
| `Conjectures.Goldbach.GoldbachTwinsDensityOne` | 102 |

- Direct dependent's use site and main theorem:
  - `FixedModulusZeroClassSquare.lean:40523-40526` — `theorem fixedModulusClassBound_of_no_siegel (hNS : ∃ c : ℝ, 0<c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ), χ^2=1 → 1-c/Real.log ((q:ℝ)+2)<β → β<1 → χ.LFunction (β:ℂ)≠0) : ∃ θ : ℝ, 0≤θ ∧ θ<1 ∧ FixedModulusClassBound θ`
  - `FixedModulusZeroClassSquare.lean:40691-40700` — main theorem `Conjectures.Goldbach.FixedModulusZeroClassSquare : ∃ θ : ℝ, 0 ≤ θ ∧ θ < 1 ∧ ∀ (K : ℕ) (H T : ℝ), ∃ q₀ : ℕ, ∀ q ≥ q₀, ∀ [NeZero q] (S : Finset (DirichletCharacter ℂ q × ℂ)), (… zeros with (1-Re ρ)·log q ≤ H …) → (class-mass-square of S) ≤ θ`, proved at `:40702` by `fixedModulusClassBound_of_no_siegel Conjectures.Goldbach.FrontierNoSiegelZero`.
  - In one line: it claims an eventual (`q ≥ q₀`) bound `< 1` on a weighted double sum over exceptional zeros of all characters of a fixed modulus, i.e. a "density of zeros" estimate that feeds the minor/major-arc machinery.
  - Note: `FixedModulusZeroClassSquare.lean` has 197 `set_option maxHeartbeats 0 in` occurrences (all `maxHeartbeats 0`, no soundness-relevant options) and 0 `sorry`/`axiom`/`native_decide` (`scan_fixedmodulus.txt`).

### 4.2 External dependent `ChenCoprimeShiftProducts.lean` (downloaded)

- URL: `https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/492cd471141c44e895cda56b2ba45c88febf563e/lean/Conjectures/Goldbach/ChenCoprimeShiftProducts.lean`
- Saved: `work\audit\ChenCoprimeShiftProducts.lean`, 2,096,352 bytes, **37,621 lines**. Download OK.
- **Confirmed**: it imports the module — line 4: `import Conjectures.Goldbach.FrontierNoSiegelZero` (import list = `Mathlib`, `Conjectures.TwinPrimes.PowerCount`, `Conjectures.Goldbach.FareyInitialSieveLower`, `Conjectures.Goldbach.FrontierNoSiegelZero`, `Conjectures.Cuts.Refute381823bab84c203ff962aeb2`, `Conjectures.Goldbach.MultiplicativeLargeSieve`, `Conjectures.Goldbach.UnconditionalMinorFiveSixths`, `Conjectures.Cuts.Taske724d7d203de1af512de02c5`, `Conjectures.Goldbach.FiniteMajorPhaseReducedParseval`, `Conjectures.Goldbach.QuarticSquareSlice`, `Conjectures.Goldbach.GmSmoothedExplicitFormula`, `Conjectures.Goldbach.GmDirichletZeroCount`, `Conjectures.Goldbach.B13BilateralVaughanReduction`, `Conjectures.Goldbach.BinaryShiftShortMixedEnergy`).
- Use site: **line 1010** `obtain ⟨c, hc, hgap⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`, inside `private theorem quadratic_gap_at_level` (`:1005-1027`), which converts the `log(q+2)` window into a `κ/log P` window at an arbitrary level `P ≥ 4`. (Also a docstring reference at `:9773`.) Not built (per instructions).

### 4.3 Registries

- `D:\hajimi\goldbach-work\research\gaps.json:12214-12234` — the repo's own task registry entry:
  - `"id": "L-goldbach-frontier-no-siegel-zero"`, `"file"`, `"module"`, `"statement"` = the exact theorem statement (`:12218`),
  - `"plain_statement": {"en": "Classic open frontier (no Landau-Siegel zeros): real Dirichlet L-functions have no real zeros in (1 − c/log(q+2), 1)."}`,
  - `"program": "grh"`, `"track": "frontier-grh-and-zero-chains"`, **`"role": "target"`**, **`"challenge_only": true`**.
  So the repo's own research registry classifies this module as an **open target / challenge**, not as a proved lemma.
- `research/gaps.json:15530-15546` — the dependent task lists `"depends_on": ["L-goldbach-frontier-no-siegel-zero"]` and `"imports": [… "Conjectures.Goldbach.FrontierNoSiegelZero"]`.
- `D:\hajimi\unproved_gaps.json` — no mention of the module (only an unrelated "Siegel–Walfisz" brief at `:1693-1694`).
- `D:\hajimi\status_snapshot.json` — no mention.
- Online trusted-module index `https://www.goldbach.tech/verified-imports.json` (downloaded to `work\audit\verified-imports.json`, 719,091 bytes, 6,192 entries): **contains** `Conjectures.Goldbach.FrontierNoSiegelZero → "bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1"`, which is **exactly the SHA-256 of the local file** (computed: `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1`). `Conjectures.Goldbach.FixedModulusZeroClassSquare` is also listed (`551cc2c1…`). So the file in the repo is byte-identical to the module that the online index lists as importable/verified, while the local research registry still describes it as an open "target".

---

## 5. T5 — Upstream provenance

**Method note:** §5 was produced by a delegated sub-agent (clones + token scans + web search) and I then **spot-verified** the items marked [verified by me]. Clones are in `work\audit\upstream\`.

### 5.1 Repos and revisions

| source | result |
|---|---|
| `github.com/openai/math` | cloned; default HEAD **is** `3344da59991ed94f9ba711217b29c1d760badfa6` (the cited rev) |
| `github.com/jmreilly1113/siegel-zeros-audit` | cloned; HEAD **is** `24bcdd89ad7bc09b228cf8437831520632686de9` |
| `github.com/IEANTN/Mertens.lean` | **404 / "Repository not found"**. The cited SHA `c39a751132c88b6e8080b74c74023fd95b3d8be0` is in fact a commit of `AlexKontorovich/PrimeNumberTheoremAnd` (path `PrimeNumberTheoremAnd/IEANTN/Mertens.lean`); fetched and checked out successfully. `openai/math`'s `lean/lakefile.lean:87-88` requires exactly that repo at that SHA. |
| "Goldbach PRs 43 and 2486, source revision `f3613cf846dfb3e7fe7d04fe6ce51c6ee25e7d4f`" | **not verifiable**: `fatal: bad object` in the local `D:\hajimi\goldbach-work` repo |

### 5.2 Upstream statements (verbatim)

**openai/math** — the challenge statement (a `sorry` stub by design), `lean/ComparatorChallenges/SiegelZeros.lean:8-15` [verified by me]:

```lean
theorem exists_absolute_real_zero_gap :
    ∃ c : ℝ, 0 < c ∧
      ∀ (q : ℕ) [NeZero q], 3 ≤ q →
      ∀ χ : DirichletCharacter ℂ q,
        χ.IsPrimitive → χ ≠ 1 → (∀ a : ZMod q, (χ a).im = 0) →
        ∀ β : ℝ, 0 < β → β < 1 → χ.LFunction (β : ℂ) = 0 →
          c ≤ (1 - β) * Real.log (q : ℝ) := by
  sorry
```

Proved twin: `lean/OAI/NumberTheory/SiegelZeros/Conclusions/Theorem.lean:11-19` (body `exact SiegelZerosAwei.W50.uniform_exclusion_of_local_isolated_bezout (W22.localIsolatedBezout_of_actual_regular_selection ℂ)`), plus `Characters/DirichletRealZeroBound.lean:14-19` (`dirichlet_real_zero_bound`, statement identical to goldbach `:8791-8796`) and `Characters/DirichletRealZeroBoundProof.lean:17-24` (`WeightedTorusJets.dirichletRealZeroBound_proof`).

Paper inside openai/math: `preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/build/paper.tex:34` `\title{Uniform exclusion of Landau--Siegel zeros}`; abstract (`:41-46`): "We prove the uniform exclusion of Landau--Siegel zeros. There is an absolute constant $c>0$ such that every real zero $\beta\in(0,1)$ of every primitive nonprincipal real Dirichlet $L$-function of conductor $q\ge3$ satisfies $(1-\beta)\log q\ge c$."

**jmreilly1113/siegel-zeros-audit** — contains **no** "no Siegel zero" theorem; it is a verification package for one lemma. `lean-checks/Lemma3.lean:816-826` is the `interpolation` theorem whose statement is **byte-identical** to goldbach `FrontierNoSiegelZero.lean:7719-7729` (sub-agent verified; statement text matches what I read in the goldbach file).

Caveats quoted from `siegel_zeros_audit/README.md` [verified by me at `:16` and `:25`]:
- `:16` "**It is not a proof of the theorem, and none of the works above, this one included, has been refereed.**"
- `:25` "**Conditional on the paper's proof**, (1 − β) log q > 4.467·10⁻³ with Lu–Zaman–Zhao, or > 3.399·10⁻³ with Platt only…"
- `:27` "These confirm the statements at those N only."
Also (sub-agent): `paper/arxiv/sec8-threats.tex:15-17` "Statement faithfulness is by reading…"; `docs/packet-v3/lemma3-scope.md` "The Lean Lemma 3 says nothing about the analytic input, the determinant, or the explicit constant."

### 5.3 Upstream token scan (sub-agent, comments+strings stripped)

- openai/math (`lean/`, 189,310 files): `sorry` 565 (**all** in `lean/ComparatorChallenges/**`), `admit` 182, `opaque` 1544, `partial` 58, `axiom` 0, `native_decide` 0, `ofReduceBool` 0, `implemented_by` 0, `extern` 0, `sorryAx` 0, `debug.skipKernelTC` 0. **Zero hits for all tokens under `lean/OAI/NumberTheory/**` (the whole SiegelZeros subtree).**
- siegel-zeros-audit (593 Lean files): `sorry` 20 (challenge stubs / skeletons; `lean-checks/Lemma3.lean` itself has 0), `axiom` 10 (all `·.isAxiom` inside audit metaprograms, no `axiom` declarations), everything else 0.
- PrimeNumberTheoremAnd @ c39a751: `sorry` 231, `native_decide` 83, `unsafe` 2, `partial` 1; **`IEANTN/Mertens.lean` has 0 hits for all 12 tokens.**

### 5.4 Comparison: goldbach statement vs upstream

| aspect | openai/math challenge | goldbach `FrontierNoSiegelZero` | direction |
|---|---|---|---|
| range of `q` | `3 ≤ q` | all `q` with `NeZero q` (q ≥ 1) | goldbach **stronger** |
| character class | `χ.IsPrimitive`, `χ ≠ 1`, `(∀ a, (χ a).im = 0)` | `χ ^ 2 = 1` (includes principal, imprimitive, and real-valued) | goldbach **stronger** |
| constant | `∃ c > 0` (existential) | `∃ c > 0` (existential) | same (non-effective in both) |
| window | `c ≤ (1-β)·log q` | `1 - c/log(q+2) < β` | equivalent up to the `log q` vs `log(q+2)` device (needed at `q = 1`); not a weakening, since `log(q+2) > log q` widens the forbidden window |
| `q ≠ 8` | only in the intermediate `source_real_zero_uniform_master_bound` | same, same place | same |
| L-function | `DirichletCharacter.LFunction` (analytic continuation) | same | same |

The adapted declarations are verbatim copies of upstream statements **and proof terms** (sub-agent diffed e.g. goldbach `:8791-8796` ≡ upstream `DirichletRealZeroBound.lean:14-19`; `:8715-8727` ≡ `RealZeroUniformMasterBound.lean:30-42`; `:3134-3150` ≡ `SumLogPrimeFactors.lean:146-162`; `:8189-8197` ≡ `CharacterGlobalGreedyDeterminantMasterBounds.lean:19-26`). The one substantive local change: `source_analytic_lemma`'s proof uses the goldbach-local `Goldbach.Siegel.combined_logDeriv_upper` (`:3152`) instead of upstream's `logDeriv_upper_of_completedL_lower` (which relies on openai/math's patched `PrimeNumberTheoremAnd.SiegelZeros.HadamardSupport`).

### 5.5 Web discussion of correctness (sub-agent)

- No documented refutation found. [newruntime.com, 8 Nov 2026](https://newruntime.com/analysis/research-openai-s-siegel-zero-proof-holds-up-in-three-expert-rewrites-and-lean-checks): "none reports a gap"; "Formal peer review has not started"; "the formal statement is narrower than the headline".
- Independent unrefereed reconstructions: Banks [arXiv:2610.15483](https://www.alphaxiv.org/pt/abs/2610.15483), Kerr [arXiv:2610.21099](https://www.alphaxiv.org/abs/2610.21099), Green [hexagon 2610.00311v2](https://hexagonmath.org/2610.00311v2), Guo arXiv:2610.30476.
- Open audit issue: [github.com/grwtsk/openai-math/issues/40](https://github.com/grwtsk/openai-math/issues/40) "[AUDIT.35] Independently audit the uniform Landau–Siegel real-zero gap" — owner: "Route independence, Comparator success, independent-kernel replay, and paper-statement equivalence **remain open**"; jmreilly1113: "Nothing here establishes that the paper's analytic sections are correct as written." / "No human number theorist has reviewed this yet." / "No specialist has reviewed it."
- Could not verify: no Lean Zulip thread found; the "Goldbach PRs 43/2486" source revision; exhaustive issue crawl.

---

## 6. Verdicts

**Ladder ① — statement fidelity: PASS (no weakening, no vacuity).**
The theorem at `:8957-8958` is the full classical "no Landau–Siegel zero" statement, for **all** `q ≥ 1` and **all** quadratic (order ≤ 2) characters including principal and imprimitive ones, about the **analytic continuation** `DirichletCharacter.LFunction` (verified in both the Mathlib source and the compiled oleans). It is strictly stronger than the upstream challenge statement. The constant is existential (`∃ c > 0`), not explicit. Nothing is hidden behind a typeclass other than `[NeZero q]`, and the file declares no `class`/`structure` and no hypothesis-valued `variable`.

**Ladder ② — independent kernel check: PASS.**
Out-of-tree compile of the unmodified file: exit 0 in 186.5 s, no `sorry` warning (only deprecation/unused-simp warnings). `#print axioms Conjectures.Goldbach.FrontierNoSiegelZero` = `[propext, Classical.choice, Quot.sound]`; the same for 13 intermediate public theorems. No `sorryAx`/`ofReduceBool`/`trustCompiler` anywhere in the cone.

**Ladder ③ — provenance / Mathlib integrity: PASS with a caveat.**
The file is self-contained (`import Mathlib` only). Mathlib is the pinned commit `fc4f59e577…` with a clean tree, and the compiled `LFunction` definition matches the source. The file's SHA-256 matches the hash published in `https://www.goldbach.tech/verified-imports.json`. **Caveat:** the audit compiled against *prebuilt* Mathlib oleans (Lean does not re-typecheck imported proofs), so a doctored Mathlib olean would not have been detected; a partial mitigation (recompiling `DirichletContinuation.lean` / `Nonvanishing.lean` from pristine source) was attempted — see "limits" below.

**Ladder ④ — hidden assumptions / black boxes: PASS on tokens, but the *mathematical* content is unvetted.**
Zero `sorry`/`admit`/`axiom`/`opaque`/`unsafe`/`partial`/`native_decide`/`ofReduceBool`/`implemented_by`/`extern`/`debug.skipKernelTC` in the file; no hypothesis-bundling structures. All analytic inputs are classical and unconditional (Hadamard–de la Vallée Poussin, Landau log-derivative, Mertens, explicit cyclotomic Frobenius, fundamental discriminants). The **single non-classical step** is the biquadratic jet-determinant argument (`source_character_global_greedy_determinant_master_bounds`, `:8189`, plus `Lemma3.interpolation`, `:7720`), adapted from openai/math's "Uniform exclusion of Landau–Siegel zeros" (Oct 2026) — which, by the upstream audit repo's own README (`:16`), "**is not a proof of the theorem, and none of the works above, this one included, has been refereed**", and per the open audit issue [grwtsk/openai-math#40](https://github.com/grwtsk/openai-math/issues/40) no number theorist has reviewed it. Consequently: the Lean kernel certifies the statement; the *mathematical* claim (a proof of an open problem) is **not** independently validated by this audit, and the repo's own `research/gaps.json` still lists the module as `"role": "target"`, `"challenge_only": true` ("Classic open frontier").

**Limits / failures encountered (stated plainly):**
1. `D:/w7a` must be the **first** `LEAN_PATH` entry for this Lean build to resolve `import Conjectures.Goldbach.FrontierNoSiegelZero`; with the repo build dir first, `lean` reported `object file '…\.lake\build\lib\lean\Conjectures\Goldbach\FrontierNoSiegelZero.olean' … does not exist` and failed (exit 1). Retried with the correct order: success.
2. `.lake/packages/Cli/.lake/build/lib/lean` does not exist; harmless (nothing in the import cone needs it).
3. The Mathlib-from-source re-verification (`mlrecheck.ps1`, `mlrecheck2.ps1`) initially failed twice: (a) with `D:/w7a/mlcheck` first in `LEAN_PATH` (imports of the copied module not found), (b) `input file … must be contained in root directory (D:\hajimi\goldbach-work\)` because the script did not `Set-Location`, and (c) a UTF-8 **BOM** written by `Set-Content` (Lean: `1:0: error: expected token`). The third attempt succeeded — see Appendix D.
4. `github.com/IEANTN/Mertens.lean` is a 404; the cited SHA belongs to `AlexKontorovich/PrimeNumberTheoremAnd`.
5. "Goldbach PRs 43 and 2486" (`f3613cf8…`) could not be verified (`fatal: bad object`).
6. `ChenCoprimeShiftProducts.lean` was downloaded and inspected but deliberately **not** built.

---

## 7. Artifacts (all under `D:\hajimi\workspaces\job_m78_wave7a_kloosterman_fractions_and_siegel_audit\job_m78_wave7a_kloosterman_fractions_and_siegel_audit_att_1\work\audit\`)

- `FRONTIER_NOSIEGELZERO_AUDIT_RAW.md` — this report
- `axioms.txt` — `#print axioms` / `#check` output (exit 0, 50.1 s)
- `compile.log` — compile output (exit 0, 186.5 s)
- `mathlibcheck.log` — `#print` of the Mathlib `LFunction` definitions + axioms of the Mathlib inputs
- `mlcheck_DCCheck.log`, `mlcheck_NVCheck.log` — Mathlib modules recompiled from pristine source (Appendix D)
- `scan_target.txt` — token scan + all 417 declarations of the target file
- `declstats.txt` — keyword census + the 398 public declarations (name, kind, line)
- `scan_fixedmodulus.txt` — token scan of the direct dependent
- `dependents.txt` — import-graph computation (direct + transitive dependents)
- `ChenCoprimeShiftProducts.lean` — downloaded external dependent (37,621 lines)
- `verified-imports.json`, `registry_entry.txt` — online trusted-module index + extracted entries
- `upstream\` — clones (`openai_math`, `siegel_zeros_audit`, `PrimeNumberTheoremAnd`, `teorth_IEANTN`) + raw scan outputs
- scripts: `scan.py`, `declstats.py`, `deps.py`, `reg.py`, `reg2.py`, `compile.ps1`, `axiomcheck.ps1`, `mlrecheck.ps1`, `mlrecheck2.ps1`

## 8. Verified by me vs. inferred

**Verified by me directly (file reads / commands in this session):** the main theorem text and line numbers; the elaborated statement; the full public declaration list; the token scan of the target and of the direct dependent; the import list and import closure; the absence of `class`/`structure`/hypothesis `variable`s; the Mathlib `LFunction` definition (source **and** compiled olean); the compile (exit 0, warnings, wall time); the `#print axioms` outputs; Mathlib git state (pinned + clean); the dependents and their line counts; the direct dependent's theorem statements and use site; the external file's import + use site; the `gaps.json` registry entry and the online `verified-imports.json` hash match; the openai/math challenge statement and the siegel-zeros-audit README caveats (spot-verified).

**Inferred / delegated (not independently re-verified by me):** the byte-identity of the adapted declarations with upstream proof terms; the full upstream token-scan counts; the identification of `IEANTN/Mertens.lean` with `PrimeNumberTheoremAnd`; all web findings and URLs in §5.5; the exact contents of the upstream paper.

---

## Appendix A — all 398 public declarations of FrontierNoSiegelZero.lean (line, kind, name)

PUBLIC COUNT: 398  PRIVATE COUNT: 19
32	def	charMean
36	theorem	charMean_eq
49	theorem	norm_charMean_le_one
58	def	charPartialSum
62	theorem	norm_charPartialSum_le
82	def	integerRemainder
85	theorem	integerRemainder_periodic
95	theorem	norm_integerRemainder_le
109	def	periodicRemainder
112	theorem	norm_periodicRemainder_le
147	theorem	measurable_periodicRemainder
152	def	remainderMellin
155	theorem	remainderMellin_eq_integral
192	theorem	norm_remainderMellin_le
204	theorem	differentiableAt_remainderMellin
258	theorem	LFunction_eq_centeredMellin_of_one_lt_re
357	theorem	LFunction_eq_remainderMellin
369	theorem	LFunctionTrivChar₁_eq_remainderMellin
392	theorem	norm_regularizedLFunction_le
483	theorem	one_fourth_le_norm_LFunction_anchor
571	theorem	norm_logDeriv_of_zeroFree_ball
693	theorem	logDeriv_partial_fraction_unit
862	theorem	logDeriv_partial_fraction_disk
991	theorem	dirichlet_disk_expansion
1079	theorem	poleTerm_re_nonneg
1090	theorem	logDeriv_re_lower
1134	lemma	riemannZeta₁_ne_zero_of_one_le_re
1143	lemma	logDeriv_riemannZeta₁
1152	theorem	exists_bound_zeta_logDeriv
1171	theorem	exists_upper_bound_zeta_logDeriv_re
1190	theorem	combined_logDeriv_upper
1221	theorem	finrank_sup_quadratic
1241	theorem	biquadratic_monomials_integral
1250	theorem	span_pair_sqrt
1259	theorem	span_biquadratic_monomials
1273	def	biquadraticBasis
1284	theorem	biquadraticBasis_apply
1292	theorem	finrank_adjoin_sqrt
1318	theorem	adjoin_pair_generators
1344	theorem	finrank_adjoin_pair_sqrt
1353	def	sqrtPairBasis
1367	theorem	coe_sqrtPairBasis_apply
1376	def	biquadraticLinearMap
1379	lemma	biquadraticLinearMap_basis
1383	lemma	biquadraticLinearMap_mul
1418	def	biquadraticSignEquiv
1444	lemma	biquadraticSignEquiv_basis
1453	lemma	biquadratic_algEquiv_ext
1463	lemma	quadratic_algEquiv_dichotomy
1469	lemma	biquadratic_automorphism_eq_sign
1491	lemma	biquadraticSignEquiv_injective
1517	lemma	biquadratic_card_automorphisms
1529	lemma	biquadratic_isGalois
1538	lemma	biquadraticSignEquiv_mul
1555	lemma	biquadratic_automorphisms_commute
1564	lemma	biquadraticSignEquiv_identity
1574	lemma	biquadratic_four_automorphisms
1587	lemma	sqrtPair_isGalois
1609	lemma	sqrtPair_four_automorphisms
1650	theorem	ringOfIntegers_map_dvd_iff
1684	theorem	frobenius_congruence_descends
1712	lemma	sqrtPair_frobenius_directions
1761	theorem	mem_map_of_forall_mem_primesOver
1781	theorem	arithFrobAt_eq_of_under_eq
1791	theorem	arithFrobAt_sub_pow_mem_map
1809	theorem	prime_dvd_pow_sub_arithFrobAt
1826	theorem	ringOfIntegers_isInvariant
1837	theorem	exists_integer_frobenius_congruence
1864	theorem	cyclotomic_isUnramifiedIn
1872	theorem	exists_cyclotomic_frobenius_congruence
1887	theorem	not_isSquare_rat_two
1890	theorem	real_character_inv
1897	theorem	real_character_isQuadratic
1927	theorem	quadratic_factorsThrough_of_odd_kernel
1942	theorem	card_unitsMap_kernel_mul_totient
1956	theorem	card_unitsMap_kernel_prime_mul
1964	theorem	primitive_quadratic_no_odd_prime_square
1988	theorem	unitsMap_sixteen_mul_kernel_square
2015	theorem	quadratic_factorsThrough_eight_mul
2029	theorem	primitive_quadratic_not_sixteen_dvd
2039	theorem	quadratic_factorsThrough_odd_two_mul
2050	theorem	primitive_quadratic_mod_four_ne_two
2064	theorem	square_divisor_of_primitive_quadratic
2085	theorem	primitive_quadratic_radicand_eq_or_four_mul
2106	theorem	odd_divisor_primitive_quadratic_squarefree
2117	theorem	primitive_quadratic_conductor_shape
2154	theorem	primitive_gaussSum_mul_inv
2183	theorem	primitive_quadratic_gaussSum_sq
2193	theorem	primitive_gaussSum_ne_zero
2202	theorem	primitive_quadratic_gaussSum_integer_square
2214	theorem	factorsThrough_ringHomComp_iff
2227	theorem	conductor_ringHomComp
2236	def	integerCharacter
2254	theorem	integerCharacter_cast
2259	theorem	integerCharacter_ringHomComp
2265	theorem	integerCharacter_isPrimitive
2273	theorem	integerCharacter_isQuadratic
2282	theorem	cyclotomic_gaussSum_action
2309	def	characterField
2312	theorem	characterField_finrank
2318	theorem	mem_characterField_fixingSubgroup
2334	theorem	characterField_changeLevel
2368	theorem	mem_adjoin_fixingSubgroup_iff
2377	theorem	gaussSum_adjoin_eq_characterField
2400	theorem	exists_squarefree_generator
2428	theorem	not_isSquare_of_quadratic_adjoin
2448	theorem	exists_squarefree_characterField_generator
2496	theorem	galEquivZMod_arithFrob
2519	theorem	arithFrob_map_character_eigenvector
2536	theorem	exists_squarefree_generator_frobenius_sign
2563	def	cyclotomicDivisorField
2568	theorem	cyclotomicDivisorField_isCyclotomicExtension
2576	theorem	primitive_eighth_root_difference_sq
2599	theorem	combined_vonMangoldt_LSeries
2616	theorem	combined_vonMangoldt_summable
2624	theorem	re_combined_vonMangoldt_term
2636	theorem	prime_sum_rpow_le_logDeriv
2665	theorem	log_rpow_compare
2684	theorem	positive_prime_mass_le_logDeriv_floor
2711	theorem	reciprocal_gap_identity
2718	theorem	reciprocal_gap_le
2730	theorem	primebias_sampling_point
2741	theorem	positive_prime_mass_of_logDeriv_upper
2770	theorem	real_values_iff_quadratic
2787	theorem	apply_prime_eq_zero_iff
2795	theorem	sum_log_le
2808	lemma	integral_log_le
2819	theorem	sum_log_ge
2848	theorem	sum_log_eq_sum_mangoldt
2853	abbrev	E₁Λ
2855	theorem	E₁Λ.ge
2871	theorem	E₁Λ.le
2892	abbrev	E₁p
2894	theorem	E₁p.le_E₁Λ
2903	abbrev	E₁
2905	lemma	E₁.summand_nonneg
2912	theorem	E₁.summable
2936	theorem	E₁.nonneg
2939	theorem	E₁Λ.le_E₁p_add_E₁
2982	theorem	prime_log_div_bounded_error
3006	theorem	sum_log_primeFactors_le
3018	theorem	sum_log_div_primeFactors_le
3025	theorem	sum_log_div_filter_dvd_le
3036	theorem	sum_log_div_filter_le_cutoff
3045	theorem	prime_mass_partition_le
3081	theorem	good_mass_of_estimates
3096	theorem	good_prime_mass_of_primebias
3134	theorem	source_analytic_lemma
3202	theorem	exists_radius_LFunction_ne_zero
3215	theorem	exists_radius_LFunction_ne_zero_fixed_modulus
3234	theorem	exists_gap_fixed_modulus
3247	theorem	exists_gap_bounded_moduli
3270	theorem	exists_small_gap_large_modulus
3299	theorem	exists_contrary_sequence
3336	theorem	source_good_prime_mass_with_chebyshev_constant
3374	theorem	good_prime_filter_max_two
3386	theorem	good_prime_mass_extend_small_parameters
3413	theorem	source_good_prime_mass_all_parameters
3453	theorem	trace_norm_quadratic_basis
3479	theorem	rat_int_of_squarefree_mul_sq_eq_int
3498	theorem	integral_quadratic_half_coordinates
3521	theorem	even_coordinates_of_four_dvd
3528	theorem	even_sub_coordinates_of_four_dvd
3535	theorem	integral_quadratic_eq_int_add_int_mul
3559	theorem	integral_quadratic_eq_int_add_int_mul_half
3580	theorem	integral_quadratic_half_generator
3593	theorem	exists_ringOfIntegers_pair_basis
3621	theorem	discr_quadratic_pair
3644	theorem	coe_discr_eq_pair_of_integer_basis
3656	theorem	numberField_discr_quadratic_eq_four_mul
3670	theorem	numberField_discr_quadratic_eq_self
3686	theorem	isFundamentalDiscr_quadratic
3701	theorem	isUnramifiedIn_two_iff_radical_mod_four
3724	theorem	isUnramifiedIn_of_numberField_extension
3734	theorem	quadratic_radical_mod_four_of_odd_cyclotomic_overfield
3745	def	quadraticAdjoinBasis
3753	theorem	quadraticAdjoinBasis_apply
3761	theorem	primitive_odd_quadratic_signed_level_mod_four
3817	def	crtUnits
3822	theorem	crtUnits_fst
3830	theorem	crtUnits_snd
3837	def	crtCharacterLeft
3842	def	crtCharacterRight
3848	theorem	crtCharacterLeft_apply_unit
3854	theorem	crtCharacterRight_apply_unit
3859	theorem	crtCharacter_decomposition
3877	theorem	crtCharacterLeft_isPrimitive
3891	theorem	crtCharacterRight_isPrimitive
3906	theorem	changeLevel_neg_one
3912	theorem	crtCharacter_neg_one
3934	theorem	primitive_mod_four_character_neg_one
3949	theorem	primitive_four_mul_exists_odd_part
3958	theorem	primitive_four_mul_quadratic_signed_part_mod_four
3971	theorem	fundamentalDiscr_eight_odd_case
3990	theorem	fundamentalDiscr_four_parity_case
4011	theorem	exists_signed_squarefree_characterField_generator
4071	theorem	normalized_signed_conductor_isFundamentalDiscr
4089	theorem	characterField_discr_eq_signed_conductor
4129	theorem	characterField_changeLevel_discr_eq_signed_conductor
4145	theorem	characterField_changeLevel_discr_natAbs
4159	theorem	quadraticAdjoin_discriminant
4197	def	sourceSqrtTwoField
4203	theorem	sourceSqrtTwoField_root_sq
4214	theorem	exists_auxiliary_sqrt_pair_of_field_ne
4271	theorem	source_biquadratic_arithmetic_of_field_ne
4348	theorem	source_biquadratic_arithmetic_canonical_of_field_ne
4395	theorem	exists_lower_triangular_replacement
4422	theorem	determinant_dvd_of_earlier_row_replacement
4445	theorem	replacement_row_expansion
4461	theorem	replacement_row_sub_mem
4482	theorem	weighted_interpolation_determinant_dvd
4516	theorem	weighted_interpolation_determinant_dvd_of_frobenius_choice
4539	theorem	galois_derivative_determinant_mem_prime_power
4574	theorem	integral_jet_matrix_lift
4615	theorem	exists_integral_jet_determinant_divisible
4657	theorem	frobenius_action_choice_iff_mapRingHom
4667	theorem	frobenius_action_choice_quotient
4702	theorem	pivot_floor_square_bound
4710	theorem	pivot_second_sum_bound
4719	theorem	pivot_lower_bound_quarter
4728	theorem	pivot_lower_constant
4742	theorem	pivot_scale_ge_one
4754	theorem	pivot_dimension_eq_cube
4759	theorem	pivot_scale_cube
4767	theorem	pivot_primary_scale
4774	theorem	pivot_count_threshold
4778	theorem	pivot_primary_scale_ge_N
4786	theorem	pivot_floor_count_eventually
4799	theorem	pivot_coordinates_of_weight
4813	theorem	pivot_weight_of_rectangle
4826	theorem	card_filter_lt_le_mul
4840	theorem	card_sq_le_twice_mul_sum_add
4877	theorem	sum_lower_of_bounded_multiplicity
4888	theorem	coordinate_fiber_card_le
4909	theorem	first_coordinate_sum_lower
4917	theorem	weighted_pivot_bounds
4962	def	greedyPivots
4971	theorem	greedyPivots_subset_range
4983	theorem	greedyPivots_linearIndepOn
4994	theorem	span_greedyPivots
5008	theorem	mem_greedyPivots_succ_self
5019	theorem	greedyPivots_mono
5028	theorem	mem_greedyPivots_iff
5051	theorem	card_greedyPivots
5060	theorem	earlier_row_mem_span_greedyPivots
5065	theorem	smaller_weight_row_mem_span_greedyPivots
5071	theorem	card_greedyPivots_of_span_eq_top
5076	theorem	greedyPivots_eq_of_span_eq_top
5089	def	extendFiniteFamily
5092	theorem	image_extendFiniteFamily_range
5103	theorem	monotone_extendFiniteFamily
5133	def	weightedJetIndices
5137	theorem	mem_weightedJetIndices_iff
5156	theorem	extendFiniteFamily_injOn_range
5166	def	finiteGreedyPivots
5173	theorem	finiteGreedyPivots_spec
5217	theorem	finiteGreedyPivots_sum
5230	theorem	sum_embedding_eq_sum_of_range
5247	theorem	weightedJetIndices_real_weight
5255	theorem	mem_weightedJetIndices_of_rectangle
5266	theorem	span_cutoff_eq_top_of_rectangle
5286	theorem	det_ne_zero_of_linearIndepOn_rows
5297	theorem	finite_weighted_greedy_package
5382	theorem	greedyPivots_filter_lt
5393	theorem	span_greedyPivots_eq_span_earlier_rows
5419	theorem	smaller_weight_mem_span_earlier_retained_rows
5430	theorem	jet_weight_ball_span_eq_top
5478	theorem	basis_nat_sum_injective
5487	theorem	basis_nat_sum_mul_injective
5497	theorem	basis_fin_sum_mul_injective
5505	theorem	exists_first_greedy_jet_rows_of_sorted_enumeration
5553	theorem	source_character_fixed_greedy_determinant_divisibility_of_field_ne
5632	theorem	greedyPivots_congr_prefix
5649	theorem	weight_sorted_equiv_mem_iff_lt_card
5672	def	restrictWeightSortedEquiv
5681	theorem	restrictWeightSortedEquiv_apply
5686	theorem	restrictWeightSortedEquiv_monotone
5693	theorem	extend_restrictWeightSortedEquiv_eq
5701	theorem	greedyPivots_restrictWeightSortedEquiv
5714	theorem	weight_sorted_equiv_image_range
5729	theorem	span_global_weight_cutoff_eq_top
5741	theorem	source_character_global_greedy_determinant_divisibility
5841	theorem	norm_det_le_prod_norm
5864	theorem	norm_det_le_of_entry_bound
5888	theorem	log_norm_det_le_of_entry_bound
5903	theorem	log_norm_det_archimedean
5919	theorem	log_norm_map_det_archimedean
5957	theorem	norm_of_sq_eq_real
5961	theorem	norm_biquadratic_box_le
5988	theorem	norm_embedding_biquadratic_box_le
6001	theorem	norm_three_powers_le
6008	theorem	norm_embedding_basis_sum_le
6018	theorem	norm_embedding_derivative_entry_le
6037	theorem	abs_field_norm_eq_prod_embeddings
6042	theorem	log_abs_field_norm_eq_sum_embeddings
6048	theorem	quarter_log_field_norm_le_of_embeddings
6059	theorem	archimedean_jet_determinant_bound
6086	theorem	archimedean_bound_of_integral_jet_determinant
6116	theorem	quarter_log_field_norm_lower
6143	theorem	prime_floor_sum_lower_raw
6167	theorem	finite_place_raw_norm_bounds
6181	theorem	prime_floor_sum_lower
6197	theorem	finite_place_bounds_of_source_determinant
6235	theorem	source_character_global_greedy_determinant_local_bounds
6327	theorem	finite_place_lower_of_source_determinant
6348	theorem	three_le_level_of_nonprincipal
6364	theorem	source_given_determinant_finite_lower_of_real_zero
6419	theorem	source_character_global_greedy_determinant_full_local_bounds
6523	theorem	normalized_master_bound
6560	theorem	greedyPivots_weight_le_of_low_span
6580	theorem	span_low_sequence_eq_top_of_coverage
6596	theorem	finite_sorted_greedy_weight_le_of_spanning_cutoff
6631	theorem	finiteGreedyPivots_weight_le_of_spanning_cutoff
6646	theorem	fixed_first_greedy_rectangle_weight_bound
6673	theorem	finiteGreedyPivots_restrictWeightSortedEquiv_map
6690	theorem	finiteGreedyPivots_restrictWeightSortedEquiv
6700	theorem	sum_embedding_eq_sum_finset_of_range
6723	theorem	global_source_rectangle_pivot_bounds
6776	def	biquadraticDirections
6779	def	biquadraticCoefficients
6782	def	biquadraticForm
6785	theorem	biquadraticForm_apply
6790	theorem	biquadraticForm_direction
6794	theorem	biquadraticDirections_linearIndependent
6811	theorem	finrank_ker_biquadraticForm
6821	theorem	span_biquadraticDirections_eq_ker
6833	theorem	biquadraticCoefficients_linearIndependent
6852	theorem	map_biquadraticCoefficients
6857	theorem	biquadraticCoefficients_linearIndependent_map
6865	def	biquadraticDirectionBasis
6871	theorem	coe_biquadraticDirectionBasis
6878	theorem	source_same_witness_hyperplane
6936	def	zR
6939	def	zC
6942	def	emb
6945	def	sqd
6948	def	Pt
6954	lemma	p1_dot_self_nonneg
6957	lemma	p1_coord_le_sqd
6964	lemma	p1_var_ineq
6996	theorem	exists_nearest
7058	theorem	quarter_mem_face
7119	theorem	p2_dot_expand
7126	theorem	p2_dot_self_nonneg
7133	theorem	exists_heavy_vertex
7209	theorem	closer_point
7250	def	p3_g
7260	theorem	p3_g_apply
7263	theorem	p3_clear
7279	theorem	exists_int_hyperplane
7341	theorem	int_comb_ne_zero
7353	def	p4_linP
7356	theorem	p4_eval_linP
7363	theorem	p4_deg_linP
7370	def	p4_rL
7373	theorem	p4_rL_apply
7380	theorem	exists_lagrange
7498	def	p5_PtSub
7517	theorem	p5_eval_aeval
7527	theorem	exists_annihilator
7566	theorem	four_hull_subset_cube
7586	theorem	exists_vanishing
7643	theorem	exists_lattice_nonvanishing
7675	theorem	exists_translate
7720	theorem	interpolation
7902	lemma	cor4_rpow_nat
7906	lemma	cor4_cube
7909	lemma	cor4_real
7947	lemma	cor4_budget
7973	theorem	rectangle
8021	theorem	bridge_descent
8068	theorem	bridge_main
8164	theorem	actual_biquadratic_rectangle_span
8189	theorem	source_character_global_greedy_determinant_master_bounds
8345	theorem	exists_weight_sorted_equiv
8400	theorem	exists_global_weight_sorted_jet_equiv
8430	theorem	not_eventually_master
8458	theorem	tendsto_log_natCeil_rpow_div_log
8477	theorem	tendsto_log_scale_natCeil_rpow_div_log
8490	theorem	tendsto_natCeil_rpow_atTop
8494	theorem	tendsto_scale_natCeil_rpow_atTop
8499	theorem	exists_gamma_second_term_bound
8506	theorem	log_degree_four_eq_three_log_scale
8511	theorem	log_eq_three_quarters_log_scale
8520	theorem	weight_rpow_shift
8525	theorem	pivot_ratio_le
8540	theorem	pivot_ratio_le_one_twelfth
8555	theorem	normalized_error_component_bounds
8577	theorem	determinant_error_le
8595	theorem	uniform_master_bound
8628	theorem	exists_fixed_parameters_not_eventually_uniform_bound
8684	theorem	characterField_ne_sourceSqrtTwoField_of_ne_eight
8715	theorem	source_real_zero_uniform_master_bound
8791	theorem	dirichlet_real_zero_bound
8827	theorem	WeightedTorusJets.dirichletRealZeroBound_proof
8846	def	PrimitiveGap
8912	theorem	no_siegel_zero_of_primitive_gap
8957	theorem	Conjectures.Goldbach.FrontierNoSiegelZero

---

## Appendix B — xioms.txt (verbatim, exit 0, 50.1 s)

``
Conjectures.Goldbach.FrontierNoSiegelZero : ∃ c,
  0 < c ∧
    ∀ (q : ℕ) [inst : NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ),
      χ ^ 2 = 1 → 1 - c / Real.log (↑q + 2) < β → β < 1 → DirichletCharacter.LFunction χ ↑β ≠ 0
'Conjectures.Goldbach.FrontierNoSiegelZero' depends on axioms: [propext, Classical.choice, Quot.sound]
GoldbachResearch.PrimitiveSiegel.no_siegel_zero_of_primitive_gap : GoldbachResearch.PrimitiveSiegel.PrimitiveGap →
  ∃ c,
    0 < c ∧
      ∀ (q : ℕ) [inst : NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ),
        χ ^ 2 = 1 → 1 - c / Real.log (↑q + 2) < β → β < 1 → DirichletCharacter.LFunction χ ↑β ≠ 0
'GoldbachResearch.PrimitiveSiegel.no_siegel_zero_of_primitive_gap' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichlet_real_zero_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_real_zero_uniform_master_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_character_global_greedy_determinant_master_bounds' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_analytic_lemma' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.exists_contrary_sequence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Lemma3.interpolation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.Siegel.combined_logDeriv_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.Siegel.dirichlet_disk_expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachGrhLogDerivative.logDeriv_partial_fraction_disk' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachGrhGrowth.LFunction_eq_remainderMellin' depends on axioms: [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.Mertens.prime_log_div_bounded_error' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
``

---

## Appendix C — compile.log (verbatim, exit 0, 186.5 s)

``
Conjectures\Goldbach\FrontierNoSiegelZero.lean:1025:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
Conjectures\Goldbach\FrontierNoSiegelZero.lean:1997:9: warning: `MonoidHom.coe_coe` has been deprecated: Use `MonoidHom.coe_ofClass` instead

Hint: Replace the deprecated name:
  M̵o̵n̵o̵i̵d̵H̵o̵m̵.̵c̵o̵e̵_̵c̵o̵e̵M̲o̲n̲o̲i̲d̲H̲o̲m̲.̲c̲o̲e̲_̲o̲f̲C̲l̲a̲s̲s̲
Conjectures\Goldbach\FrontierNoSiegelZero.lean:2371:31: warning: `IntermediateField.le_iff_le` has been deprecated: Use `IntermediateField.le_fixedField_iff_le_fixingSubgroup` instead

Hint: Replace the deprecated name:
  I̵n̵t̵e̵r̵m̵e̵d̵i̵a̵t̵e̵F̵i̵e̵l̵d̵.̵l̵e̵_̵i̵f̵f̵_̵l̵e̵I̲n̲t̲e̲r̲m̲e̲d̲i̲a̲t̲e̲F̲i̲e̲l̲d̲.̲l̲e̲_̲f̲i̲x̲e̲d̲F̲i̲e̲l̲d̲_̲i̲f̲f̲_̲l̲e̲_̲f̲i̲x̲i̲n̲g̲S̲u̲b̲g̲r̲o̲u̲p̲
Conjectures\Goldbach\FrontierNoSiegelZero.lean:5295:5: warning: `Matrix.linearIndependent_rows_iff_isUnit` has been deprecated: Use `Matrix.linearIndependent_row_iff_isUnit` instead

Hint: Replace the deprecated name:
  Matrix.linearIndependent_rows̵_iff_isUnit
Conjectures\Goldbach\FrontierNoSiegelZero.lean:7536:13: warning: This simp argument is unused:
  coe_aeval_eq_eval

Hint: Omit it from the simp argument list.
  [apply] simp [E]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
Conjectures\Goldbach\FrontierNoSiegelZero.lean:7618:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
Conjectures\Goldbach\FrontierNoSiegelZero.lean:7702:22: warning: This simp argument is unused:
  degreeOf_X

Hint: Omit it from the simp argument list.
  [apply] simp [degreeOf_C]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
``

---

## Appendix D — Mathlib re-verification from pristine source (third attempt, succeeded)

Method: copies of the pinned Mathlib sources Mathlib/NumberTheory/LSeries/DirichletContinuation.lean and Mathlib/NumberTheory/LSeries/Nonvanishing.lean (read from .lake/packages/mathlib, git-clean at c4f59e577…) with #print / #print axioms lines appended, compiled out of tree in `D:\w7a\mlcheck` (UTF-8 **without BOM**; two earlier attempts failed on a BOM and on a missing `Set-Location`).

``
@[expose] def DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ :=
fun {N} [NeZero N] χ s => LFunction (⇑χ) s
'DirichletCharacter.differentiable_LFunction' depends on axioms: [propext, Classical.choice, Quot.sound]
'DirichletCharacter.LFunction_changeLevel' depends on axioms: [propext, Classical.choice, Quot.sound]
'DirichletCharacter.LFunction_eq_LSeries' depends on axioms: [propext, Classical.choice, Quot.sound]
'DirichletCharacter.LFunction_ne_zero_of_one_le_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'DirichletCharacter.LFunction_apply_one_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
``

Result: `EXIT_DCCheck=0 WALL=18.7`, `EXIT_NVCheck=0 WALL=18.5`. The two most load-bearing Mathlib inputs are therefore reproducible from the pristine pinned source and are sorry-free: DirichletCharacter.LFunction is ZMod.LFunction (Hurwitz-zeta continuation), and LFunction_ne_zero_of_one_le_re, LFunction_apply_one_ne_zero, differentiable_LFunction, LFunction_changeLevel, LFunction_eq_LSeries each depend only on [propext, Classical.choice, Quot.sound]. (This checks these two modules only; the rest of Mathlib was consumed as prebuilt oleans.)

