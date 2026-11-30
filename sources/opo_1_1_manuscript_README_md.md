# Manuscript: Explicit All-Range Linnik–Goldbach Reduction (`K = 12`, v3)

- **LaTeX Source**: [`linnik_goldbach_all_range.tex`](linnik_goldbach_all_range.tex)
- **Compiled PDF**: [`linnik_goldbach_all_range.pdf`](linnik_goldbach_all_range.pdf)

## Build Command

```sh
cd 1+1/manuscript
pdflatex -interaction=nonstopmode linnik_goldbach_all_range.tex
pdflatex -interaction=nonstopmode linnik_goldbach_all_range.tex
```

## Summary of v3 Upgrades Reflected in This Manuscript (vs. v2 `K = 18` & v1 `K = 22`)

1. All-range explicit Linnik–Goldbach reduced from **`K = 22`** (v1) and **`K = 18`** (v2) to **`K = 12`** (`N ≥ 28` exact, `N ≥ 4` with `0 ≤ s ≤ 12` and `k_j ≥ 1`); bridge threshold `N_br(12) = (2^13 - 2) * 2^61 + 4 * 10^18 ≈ 1.888885e22` with alignment `c = 101/800` (`L ≥ 71` for all `N > N_br(12)`).
2. Unconditional Lean 4 formalization of the general binary bridge (`binary_goldbach_bridge_of_K`, `1 ≤ K ≤ 61`) and the **Fejér-3 Universal Disk SOS Identity** (`fejer3_universal_disk`: `|F_3(θ) - 1/5|^2 ≤ (4/5)^2` for all `θ ∈ ℝ`, zero `O(1/L)` boundary loss).
3. Elementary zero-float circle-method engine (`scripts/certify_linnik_r.py`, 100% deterministic stdout, zero `import math`, zero `import time`): Weil–Cosine + exact joint-sign `h_T(U)` + `M_Y^{glob}` (`K_S2 ≤ 2.535` / `2.486`), Amberger (2026) `C_E2 ≤ 19.8665`, exact Binet geometric-sum dyadic `Re(s)=1/4` `L^2`, strict Group-1 zero-double-counting splitting identity (`full vA_Sex + 1.0 * T11`), and shoulder-rebalanced (`super_R3`) 28-direction `B = 12` scaled-`int` automaton covering `L ∈ [71, 139]` (`margin ≥ 0.0255`) + uniform Collatz–Wielandt tail `L ≥ 140` (`growth ≤ 0.985001 < 1`, `margin ≥ 0.1245`).
4. Documents companion v3 upgrades in `1+1/`: Theorem 1A `E(X) ≤ 3 √X (log X)^3` (`∀ X ≥ 4`) and Theorem 1B `[X, X + 2(log X)^2]` / `[X, X + (21/20)(log X)^2]` (`∀ X ≥ 4`) / `[X, X + (log X)^2]` (`∀ X ≥ 4.05`).
