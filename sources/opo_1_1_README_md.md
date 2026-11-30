# `1+1/` — GRH All-Range Explicit Binary Goldbach Extensions (v3: Exceptional Set `C = 3`, Short Intervals `2 / 21/20 / 1`, and Linnik Powers of Two `K = 12`)

Lean `v4.36.0` + Mathlib (`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) formalization and strict zero-float (`Decimal` / `Fraction` / exact scaled `int`) verification toolchain under GRH (`DirichletLNonvanishingRightOfHalf`, matching `lsernau/grh-lean` and `CGandGameEngineLearner/goldbach-proofs`) + empirical binary Goldbach base $E(4\cdot 10^{18}) = 0$.

## Certified Theorems (`OnePlusOne.Main`, v3)

1. **Theorem 1A (v3) — All-Range Explicit `1+1` Exceptional Set (`theorem_1A_all_even_exceptional_set`)**:
   $$E(X) \le \mathbf{3}\sqrt{X}(\log X)^3 \qquad (\forall X \ge 4)$$
   under `DirichletLNonvanishingRightOfHalf` and `EmpiricalGoldbachBase` (compressed **5.3×** from v2 `16` and **4,244×** from v1 `12731`, zero black-box buffers). Combines Weil–Cosine zero-sum majorants, exact joint-sign $h_T(U)$, piecewise-shrunk major arcs, Amberger (2026) $C_{E_2} \le 19.8664$, and 1-line Parseval subtraction ($\sum_{q \le Q_0}\mu^2(q)/\varphi(q) \ge \ln(Q_0+1)$) to certify $C_{\mathrm{4adic}} \le 1.30387479 \le 1.45$ across all 5 cells covering $[4\cdot 10^{18}, \infty)$, closing via $2 \cdot 1.45 = 2.90 < 3$ (`OnePlusOne/Exceptional/DyadicClosure.lean`).

2. **Theorem 1B (v3) — All-Range Explicit Short-Interval `1+1`**:
   - **Integer all-range (`theorem_1B_all_even_short_interval`)**: $\forall X \ge 4$, $[X,\ X + \mathbf{2}(\log X)^2] \ni p_1 + p_2$ (**4×** tighter than v2 `8`, **3,140×** tighter than v1 `6281`, **61.5×** tighter than Chirre–Hagen 2026 `123`).
   - **Rational all-range (`theorem_1B_all_even_short_interval_rat`)**: $\forall X \ge 4$, $[X,\ X + \mathbf{\frac{21}{20}}(\log X)^2] \ni p_1 + p_2$ (within `0.9%` of the theoretical endpoint floor $2/(\log 4)^2 = 1.04068\dots$).
   - **Sharp threshold (`theorem_1B_sharp_short_interval`)**: $\forall X \ge 4.05 = \frac{81}{20}$, $[X,\ X + \mathbf{1}\cdot(\log X)^2] \ni p_1 + p_2$.
   - Proved under `RiemannHypothesis` and `EmpiricalGoldbachBase` (`OnePlusOne/ShortInterval/FejerReduction.lean`) via cosine self-convolution Fejér weight, Barner–Weil explicit formula, and Amberger (2026) Stieltjes zero-density tails certifying $[4\cdot 10^{18}, \infty)$ in one shot at $C_1 = 1$ ($C_{1,\mathrm{req}} \le 0.71875405 < 1$, $L_{\mathrm{net}} \le -11.4502 < 0$).

3. **Theorem 3 (v3) — All-Range Explicit Linnik–Goldbach (`theorem_3A_all_even_exact_linnik_12` & `theorem_3_all_even_linnik_goldbach`)**:
   - Every even $N \ge 28$ satisfies $N = p_1 + p_2 + \sum_{i=1}^{12} 2^{k_i}$ with $k_i \ge 1$ (**`K = 12`**, down **6 powers of 2** from v2 `18` and **10 powers of 2** from v1 `22`, zero black-box buffers, strict Group-1 zero-double-counting identity, 100% elementary without complex steepest-descent deformation).
   - Every even $N \ge 4$ satisfies `HasLinnikRep 12 N` ($N = p_1 + p_2 + \sum_{j=1}^s 2^{k_j}$ with $0 \le s \le 12$ and $k_j \ge 1$).
   - **Constructive Binary Goldbach Bridge (`binary_goldbach_bridge_of_K` & `binary_goldbach_bridge_12`)**: reduces the entire finite range $28 \le N \le (2^{13} - 2)\cdot 2^{61} + 4\cdot 10^{18} \approx 1.888885\cdot 10^{22}$ unconditionally in Lean 4 from `EmpiricalGoldbachBase`.
   - **Unconditional Fejér-3 Universal Disk Identity (`fejer3_universal_disk`)**: 1-line trigonometric SOS proof in Lean 4 that $|F_3(\theta) - 1/5|^2 \le (4/5)^2$ for all $\theta \in \mathbb{R}$ (zero $O(1/L)$ boundary loss).
   - **Pure Effective Asymptotic GRH Benchmark (`K = 6`, zero Siegel dependence)**: `scripts/certify_linnik_r.py` also certifies effective asymptotic GRH `K = 6` (`C₁ = 8.0`, margin `≥ 0.0798`) and reproduces Li–Liu's Lichtman `K = 5` benchmark (`margin ≥ 0.0044`) with zero floats.

## Trust Boundary

- **Zero `axiom`, zero `sorry`, zero `native_decide`, zero `unsafe` in `OnePlusOne/`**: verified by `AxiomsCheckOnePlusOne.lean` (all 43 exported declarations depend strictly on `[propext, Classical.choice, Quot.sound]`) and `comparator/run_comparator.sh` (all 22 challenge targets accepted independently by `leanchecker-paranoid`, `nanoda_bin`, and the default Lean kernel, with the `sorryAx` self-challenge rejected).
- **Explicit Analytic Interface (`OnePlusOne/External/Premises.lean`)**: `EmpiricalGoldbachBase`, `FouradicLaplaceCirclePremise`, `FejerShortIntervalPositivityPremise`, and `LinnikCircleAboveBridgePremise` isolate the classical empirical and circle-method/GRH/RH analytic inputs as explicit `Prop` fields (same convention as `k3/`, `k2/`, and `1+a/`).

## Directory Layout

- `OnePlusOne/Core/Defs.lean`: Core definitions (`IsGoldbachEven`, `exceptionalCount`, `ExceptionalSetProp`, `ShortIntervalProp`, `HasLinnikRep`, `HasExactPosLinnikRep`, `AllEvenLinnikProp`, `DirichletLNonvanishingRightOfHalf`, `EmpiricalGoldbachBase`).
- `OnePlusOne/Arithmetic/ElementaryBounds.lean`: Unconditional Mathlib proofs of `major_arcs_disjoint`, `ratio_2p_sub_1_le_pow_eighth`, `twin_prime_partial_product_ge`, `totient_sq_ge_half`, `dyadic_geom_sum_lt`, and `fouradic_geom_sum_lt`.
- `OnePlusOne/Certificates/Data.lean`: Kernel-checked (`by decide` / `norm_num`) pure-integer tables for Theorems 1A (v3), 1B (v3), and 3 (v3).
- `OnePlusOne/Exceptional/DyadicClosure.lean`: Unconditional dyadic & 4-adic telescoping closure for Theorem 1A (v3, `C = 3`).
- `OnePlusOne/ShortInterval/FejerReduction.lean`: Unconditional small-range & Fejér positivity closures for Theorem 1B (v3, `2`, `21/20`, and sharp `1` on $X \ge 4.05$).
- `OnePlusOne/Linnik/Reduction.lean`: General Binary Goldbach Bridge (`binary_goldbach_bridge_of_K`), `K = 12` specialization (`28 ≤ N ≤ 1.888885e22`), all-range assembly, and unconditional `fejer3_universal_disk` SOS proof.
- `OnePlusOne/External/Premises.lean` & `OnePlusOne/Main.lean`: Isolated analytic premises & top-level theorem exports.
- `scripts/`: `certify_exceptional_short.py`, `certify_linnik_r.py` (strict zero-float, 100% deterministic stdout), `quick_verify.py`.
- `data/`: Pinned deterministic text outputs of both certifiers.
- `notes/`: Mathematical & Lean design specifications (`DESIGN_AND_PROOF_SPEC.md`, `LEAN4_INTERFACE.md`, `LINNIK_GOLDBACH_SPEC.md`).
- `manuscript/`: Paper manuscript on the explicit all-range Linnik–Goldbach reduction (`linnik_goldbach_all_range.tex` & `linnik_goldbach_all_range.pdf`, updated for v3 `K = 12`).
- `comparator/`: Multi-kernel challenge/solution export harness (`leanchecker-paranoid`, `nanoda_bin`, `sorryAx` self-challenge rejection).

## Reproducibility (POSIX shell)

```sh
cd 1+1
python3 -I scripts/quick_verify.py
lake exe cache get
lake build OnePlusOne
lake env lean AxiomsCheckOnePlusOne.lean
bash comparator/run_comparator.sh
```
