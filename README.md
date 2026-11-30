# Goldbach 1+1 Barrier Research, Zero-Mathlib Lean 4 Tools & Audits

> **Honest Status:** **The Binary Goldbach Conjecture (`1+1`) remains OPEN / UNPROVEN.**
> What this repository provides is: (0) a **referee-audited research paper (`papers/carmichael_shifted_primes_2026/main.tex`) + machine certificates** deriving new exponents for shifted primes ($\beta > \frac{7}{15\sqrt{e}} = 0.2830476\ldots$), Carmichael numbers ($C(x) > x^{0.340695}$ / $x^{0.339548}$), and Euler's totient multiplicity ($m^{0.71695}$) from Runbo Li's recent `arXiv:2611.29075` $\theta = 8/15$ bilinear level (alongside an exact structural barrier past $8/15$); (1) a **quantified, machine-checked `1+1` barrier map**, **5 zero-Mathlib Lean 4.36.0 tool libraries**, **6 pure-stdlib rational/analytic engines**, **independent 4-level audits** of contemporary 2026 Goldbach claims, and an **explicit Dead-Ends & Explorations Atlas** (31+ sections).

**哥德巴赫 1+1 障碍分析、三项无条件世界纪录论文与机器证书（Wave 13B/14A）、五套零 Mathlib Lean 4 工具库、六台纯标准库数学诊断实验台与社区形式化审计总仓（截至 2026-11-30，累计 32 轮已验收研究）。**

---

## Core Achievements (Ranked by Impact / 按重要性排序)

### 0. Referee-Audited Paper & Machine Certificates: Shifted Primes ($\beta = 0.2831$), Carmichael Numbers ($0.340695$), and Euler $\varphi$ ($0.71695$) (`papers/carmichael_shifted_primes_2026/`)
- **Full arXiv-Ready Manuscript**: [`papers/carmichael_shifted_primes_2026/main.tex`](papers/carmichael_shifted_primes_2026/main.tex) + **Self-Contained AI Peer-Review Dossier**: [`AI_PEER_REVIEW_BRIEF.md`](papers/carmichael_shifted_primes_2026/AI_PEER_REVIEW_BRIEF.md) + Hostile Referee Audit Log: [`explorations/WAVE14A_REFEREE_AUDIT_AND_PAPER_V1.md`](explorations/WAVE14A_REFEREE_AUDIT_AND_PAPER_V1.md).
- **Headline Theorems (Transparent Dependencies)**:
  - **Shifted Primes**: $\sum_{x < p \le 2x,\, P^+(p-a) \le p^\beta} 1 \gg_{a,\beta} x/(\log x)^{16}$ for all $\beta > \frac{7}{15\sqrt{e}} = 0.2830476\ldots$ (beating Lichtman 2022 `0.2844`), proved via an **$H=2$ $m$-Factorization & Fine-Interval Decoupling Lemma** strictly embedding into Runbo Li `arXiv:2611.29075` Thm 1.1 ($\theta = 8/15$; Sections 2–6 independently line-audited).
  - **Carmichael Numbers**: $C(x) > x^{0.340695}$ (with Li `arXiv:2308.04458v8` Thm 7, beating `0.34`), and $C(x) > x^{0.339548}$ (with peer-reviewed Harman 2008 Thm 1.2, beating Lichtman `0.3389`).
  - **Euler Totient Multiplicity**: $\#\{n : \varphi(n) = m_i\} \ge m_i^{0.71695}$ (beating `0.7156`).
  - **Exact Structural Barrier Past $8/15$**: Proves `2611.29075` Prop 7.1 fails for any unsplittable prime $p_0 \ge x^{1/3}$ and certified Buchstab 2-prime lower bounds block `145/266`, `457/814`, and `4/7` without a stronger `TripleDivisor` estimate.
- **Machine Certificates**: [`tools/wave13b_carmichael_cert.py`](tools/wave13b_carmichael_cert.py) (`--selftest` **13/13 PASS**, pure stdlib) & [`tools/wave13b_carmichael_cert.lean`](tools/wave13b_carmichael_cert.lean) (**Lean 4.36.0 `exit 0`**, 20 theorems, 0 `sorry` / `native_decide` / Mathlib).

### 1. Five Zero-Mathlib, Zero-`sorry` Lean 4.36.0 Tool Libraries (`lean_tools/`)
All 5 libraries compile standalone **without Mathlib**, use **zero `sorry` / custom `axiom` / `native_decide`**, and export **131 `#print axioms`-verified theorems** depending only on `[propext, Classical.choice, Quot.sound]`. Unified one-click regression ([`lean_tools/verify_all.py`](lean_tools/verify_all.py)) passes **35/35 checks** (214.7s) including **19/19 kernel negative tests** (`Tactic decide proved that the proposition ... is false`) and all pure-stdlib engine self-tests.

| Library | Role | Key Verified Result | Axioms / Jobs / Negative Tests |
|---|---|---|---|
| [`lean_tools/cel_swar/`](lean_tools/cel_swar/) | Word-parallel SWAR bitmask prime completeness certificates | **`P = 65536` full completeness + envelope kernel-checked in `99.2 s` (`28.5 MB` peak WS)**; >120× faster than naive `List.contains` | 25 theorems / 17 jobs / 4 negative tests |
| [`lean_tools/parity_nogo/`](lean_tools/parity_nogo/) | Structural 1+1 linear-sieve No-Go & LP duality certificates | Formalizes **1+1-blindness** on balanced semiprimes `U₂`, Ω ≥ 2 cone extension No-Go, `c* = 6556/10000 < 1`, and 8 byte-exact LP certs | 20 theorems / 17 jobs / 3 negative tests |
| [`lean_tools/signed_sieve_cert/`](lean_tools/signed_sieve_cert/) | Kernel certificates for two-slot signed marked-divisor weights | Exact quasi-polynomial decomposition `L·W = n·A_int - E_int` (n≤48), Ω=2 parity prices vs K2 `σ₂*`, and `M1'` `L^2`/`L^∞` bifurcation | 69 theorems / 19 jobs / 5 negative tests |
| [`lean_tools/fejer3_bridge/`](lean_tools/fejer3_bridge/) | Reflective SOS & binary-bridge certificates | Fejér-3 disk SOS (`512·P(c) = (1−c)[192(1−c)(8c+5)²+(32c+27)²+103]`) & binary amplifier `K ≤ M` | 10 theorems / 11 jobs / 4 negative tests |
| [`lean_tools/clpf_floor/`](lean_tools/clpf_floor/) | Finite Walsh model of Coefficient-Level Parity Floor | Parseval, Bohr sup-floor `‖D‖_∞ ≥ ‖c‖₂`, positive density floor, duplicate-frequency cancellation | 7 theorems / 9 jobs / 3 negative tests |

![cel_swar kernel verification scaling](docs/previews/cel_swar_stress_scaling.png)

### 2. Six Pure-Stdlib Mathematical & Diagnostic Engines (`tools/`)
Zero third-party dependencies (runs on stock Python 3):
- [`tools/sieve_exponent_lp.py`](tools/sieve_exponent_lp.py) (2,869 lines, `--selftest` **33/33 PASS**): Declarative exponent-polytope LP solver using exact rational Simplex + Balas disjunctive hull + Charnes–Cooper + Farkas infeasibility witness + zero-Mathlib Lean 4 `decide` certificate emitter (proves under full Elliott–Halberstam $1+a$ stays $a \ge 1.5918$ and $a \le 3/2$ is Farkas-infeasible at any distribution level).
- [`tools/wave13b_carmichael_cert.py`](tools/wave13b_carmichael_cert.py) (`--selftest` **13/13 PASS**): Symbolic exponent verifier for `arXiv:2611.29075` & certified rational interval arithmetic for $\frac{7}{15\sqrt{e}}$, Buchstab 2-prime lower bounds, and AGP margins.
- [`tools/parity_auditor.py`](tools/parity_auditor.py) (1,280 lines): Generic linear/switching-sieve preprint parity auditor using exact rational Simplex LP, emitting kernel-checkable Lean 4 `decide` certificates across 9 benchmark cases.
- [`tools/signed_divisor_sieve_lab.py`](tools/signed_divisor_sieve_lab.py) (v1.1.0, `--selftest 13/13`): First-principles quasi-polynomial decomposition $W(n) = nA(n) - E(n)$ for two-slot signed marked-divisor weights, exposing the quantitative bifurcation between $L^2$ mean-square coherence ($\rho_2 \in [0.023, 0.087]$) and pointwise `1+1` $L^\infty$ failure.
- [`tools/kloosterman_fraction_budget.py`](tools/kloosterman_fraction_budget.py) (`--selftest 21/21`): Exact rational exponent ledger across 10 classical + 2026 Kloosterman fraction bounds, 5 counterfactual schemes, and single-parameter/smooth-factor `θ_I` peel thresholds over all 3,066 B13 hard-core cells (`θ_I >= 333/511 = 0.6517` vs best known smooth-modulus level `66/107` opening `0/3,066`).
- [`tools/hlc_z_conjugacy_lab.py`](tools/hlc_z_conjugacy_lab.py) (2,415 lines, `--selftest 25/25`, with `sing_series` factorization fix): HLC-critical lab for $Z(N; K^*) = T_1 + T_2 - C\cdot T_N(K^*)$ + near-diagonal determinant criteria `ND1–ND4` vs `bmn - ars = N`.

### 3. Whitepaper v1.0 & Quantitative `1+1` Barrier Map
Start here for human mathematicians: **[`WHITEPAPER_1PLUS1_AND_TOOLS_V1.md`](WHITEPAPER_1PLUS1_AND_TOOLS_V1.md)** (Chinese, 55.8 KB) and **[`INDEX.md`](INDEX.md)**.

Key quantitative landmarks proved or verified across Tracks A/B and Waves 2–9A:
- **Linear switching barrier**: `c* = 0.6556 < 1` (`c*_perfU = 1.1874 > 1` only under hypothetical parity-breaking upper bound `F ≡ 1`), corrected FSS parity budget `σ₂* = 0.0165 < 2` (121× gap), and exact Ramanujan phase curve `T_*(θ) = 5/8 − θ/6` (limiting `(1+a)` to `a ≥ 1.7205` even under full Ramanujan).
- **`M1'` Parity Adversary**: Disproves `GRH + Type-I/II ⇒ Z(N;K*) ≤ (1−ε)G(N)` via multiplicative parity flip giving `Z*/G ∈ [2.97, 6.32]`.
- **CLPF Zero-Pair Floor & ZAEH**: Double zero-pair sum is `ℓ² \ ℓ¹` (`η* = 1/2` holds freely), hitting an almost-periodic Bohr floor `sup|D| ≥ 0.059322` (`N ≥ 5.705×10⁷` from 40 real `ζ × χ₃` zero pairs); first 24-pair real-zero sum-coordinate ZAEH benchmark recorded.
- **B13 Hard-Core Obstructions & Targets**: Short Hecke moments + Fricke (`1/1280` short), 2026 Kloosterman fractions (index saturation `|ϑ|A = MN`), Goldbach shift averaging, and Type-I² modulus decoupling all open `0/3,066` hard-core cells; surviving positive targets are narrowed to **index-robust Titchmarsh power saving** (`3,066/3,066` cells) and **counterfactual Type-I level `θ_I ≥ 0.6536`** (`1,812/3,066` cells).

### 4. Independent Four-Level Audits of 2026 Goldbach Formalizations
Strict 4-level protocol: `(L1) Statement fidelity → (L2) Independent local Lean build → (L3) Closure & axiom/tamper audit → (L4) External verification`.
- **Unconditional Lean 4 Builds Verified Locally (L1+L2+L3 PASS)**:
  - [`goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs)`@47a698f` **`Conjectures.Goldbach.LinnikSixUnconditional` ($K=6$)**: Built full 16-module / 232,073-line closure locally (18,281 jobs, 0 errors, 0 `sorry`, 44m37s, standard 3 axioms only, **no GRH / no `FrontierNoSiegelZero`**); Wave 8B closed remaining risk `R2` (`Task683c:9061` dyadic sparseness), noting the novel `-0.0388·conj z` cubic variant.
  - [`subfish-zhou/goldbach-lean`](https://github.com/subfish-zhou/goldbach-lean) **Chen `1+2` (`Goldbach.Theorem`)**: Independent local build passed (4,401 jobs, 0 errors, 3 standard axioms).
- **Frontier Conditional Claims Audited**:
  - `FrontierNoSiegelZero` (8,963 lines, built locally in `186.5 s`, 0 `sorry`): Wave 8A translated the biquadratic interpolation determinant (`:7720` / `:8189`) into human-readable proof + 32-point red-team + 47/47 exact Bareiss/Frobenius verification, confirming it adapts OpenAI's unreviewed 2026-10 manuscript (non-explicit $\delta \gtrsim 1.4\times 10^{-20}$) with zero direct gain for parity/B13/`1+1`. Wave 9A traced `ChenOppositeShifts`, `ChenSquareTargets`, and `ChenCubicResidueSummands` to load-bearing dependencies on it, while isolating **`B22ExtendedExteriorReduction`** and 4 self-contained unconditional utility modules.
  - `goldbach-frontier@5d25f215` / Andrew D. Droll ([Zenodo 24664004](https://doi.org/10.5281/zenodo.24664004), $O(X^{0.129})$ / `29/225`): Wave 8B/9A verified the 4-piece `typeI2Grid` decomposition, `sha256` 481/481 match of vendored release-lib modules against `riemann-hypothesis@40e56bab`, and pointwise `compact225` constraints (0 violations), while classifying it as conditional on Alpöge's unreviewed Lean GRH and lacking local L2 build.

![Wave 7B K=6 and Frontier 29/225 Scorecard](docs/previews/wave7b_scorecard.png)

### 5. Dead-Ends & Explorations Atlas (`explorations/DEAD_ENDS_AND_EXPLORATIONS.md`)
25 sections documenting over 120 failed/blocked routes (each tagged with explicit **revival conditions**), 37+ pseudo-proof signatures, and our own transparent self-correction log. Live ecosystem tracking is archived in [`NEWS_WATCH.md`](NEWS_WATCH.md).

---

## Quickstart Verification

```bash
# 1. Verify all 5 zero-Mathlib Lean 4 libraries + negative tests + tools self-tests (35/35, requires Lean 4.36.0)
python lean_tools/verify_all.py

# 2. Run pure-stdlib mathematical labs (requires Python 3 only, no pip packages)
python tools/parity_auditor.py --all
python tools/signed_divisor_sieve_lab.py --selftest
python tools/kloosterman_fraction_budget.py --selftest
python tools/hlc_z_conjugacy_lab.py --selftest
```

## Directory Layout

- `papers/carmichael_shifted_primes_2026/` — arXiv-ready paper `main.tex` & `AI_PEER_REVIEW_BRIEF.md`
- `WHITEPAPER_1PLUS1_AND_TOOLS_V1.md` — Synthesis whitepaper v1.0 for mathematicians
- `INDEX.md`, `NEWS_WATCH.md` — Dual-axis index & monitored ecosystem changelog
- `lean_tools/` — Standalone zero-Mathlib Lean 4.36.0 libraries + `verify_all.py` + `stress_cel_swar.py`
- `tools/` — Pure-stdlib Python diagnostics, LP/interval certifiers & Lean 4 theorem certificates
- `explorations/` — Wave-by-wave technical reports (`TRACK_A`, `TRACK_B`, `WAVE2`–`WAVE14A`) + `DEAD_ENDS_AND_EXPLORATIONS.md` + scripts
- `experiments/` — Reproducible numerical outputs, SVGs, JSON scans, and standalone Lean certificates
- `assets/`, `sources/`, `scripts/` — Literature snapshots, gap indexes, and indexing scripts
- `docs/previews/` — Visual audit scorecards & scaling charts

## License & Attribution

Released under the [MIT License](LICENSE). Research workflows and formal audits were orchestrated using automated director/worker pipelines (Antigravity + MiniMax-M78) under strict prior-art, verification-ladder, and dead-end-logging discipline; every machine-checked claim cites exact reproducible commands and axiom footprints.
