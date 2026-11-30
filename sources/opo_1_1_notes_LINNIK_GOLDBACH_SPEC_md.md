# All-Range Explicit Linnik–Goldbach Theorem (v3, $K = 12$) under GRH + Goldbach ($\le 4\cdot 10^{18}$)

## 1. Exact Theorem Statements (v3 — Elementary Zero-Float, Zero Heuristic Buffers, Strict Group-1)

Let $\mathbb{P}$ denote the primes and $k_i \ge 1$ ($2^{k_i} \ge 2$ even). For any fixed $r \ge 1$, every sum $p_1 + p_2 + \sum_{i=1}^r 2^{k_i}$ with $k_i \ge 1$ satisfies $p_1 + p_2 + \sum_{i=1}^r 2^{k_i} \ge 2r + 4$.

- **Theorem 3A & 3 (v3 — All-Range Explicit $K = 12$)**: Assume the Generalized Riemann Hypothesis (`DirichletLNonvanishingRightOfHalf`) and Oliveira e Silva–Herzog–Pardi's binary Goldbach verification ($E(4\cdot 10^{18}) = 0$). Then:
  1. Every even integer $N \ge 28$ ($= 2\cdot 12 + 4$) satisfies `HasExactPosLinnikRep 12 N`:
     $$N = p_1 + p_2 + \sum_{i=1}^{12} 2^{k_i} \qquad (p_1, p_2 \in \mathbb{P},\quad k_1, \dots, k_{12} \ge 1).$$
  2. Every even integer $N \ge 4$ satisfies `HasLinnikRep 12 N`: $N = p_1 + p_2 + \sum_{j=1}^s 2^{k_j}$ with $0 \le s \le 12$ and **strictly positive exponents** $k_j \ge 1$ (for $4 \le N \le 26$, $s = 0$ directly from $E(4\cdot 10^{18}) = 0$).
  - Compared to v2 ($K = 18$) and v1 ($K = 22$), v3 cuts **6 additional powers of $2$** over v2 (and **10 powers of $2$** over v1) across the entire all-range domain $\forall N \ge 4$, using a 100% elementary circle-method engine (no complex steepest-descent contour deformation required) with strict zero-float certification (`Decimal` at `PREC = 40` with `FloatOperation` trap armed, `Fraction`, and exact outward-rounded scaled `int`; zero `import math`, zero `import time`, 100% deterministic stdout).
- **Effective Asymptotic GRH Benchmark ($K = 6$, Zero Siegel Dependence)**: Preserved with the exact Li–Liu (`arXiv:2610.15784v1`) signed-polynomial circle method on $\mathcal{D}_{25/32}$, explicit 460-pair zero-float directional net (`C_net <= 2.259e3`), and self-contained odd squarefree $q \le 105$ singular-series table (`T_11 <= 0.02476`): pure effective GRH (`C_1 = 8.0`) certifies $K = 6$ with `margin >= 0.07983` (`lhs <= 0.51307 < rhs >= 0.59290`).
- **Informational Lichtman Benchmark ($K = 5$)**: Plugging Lichtman's ineffective $C_1 = 6.7814$ into the same net reproduces Li–Liu's asymptotic GRH $K = 5$ (`lhs <= 2.40181 < rhs >= 2.40625`, `margin >= 0.00444`).

---

## 2. Regime 1: Constructive Binary Goldbach Bridge $[28, N_{\mathrm{br}}(12)]$ (100% Proved in Lean 4)

Define the exact bridge ceiling for $K = 12$ with $E_0 = 61$ ($2^{61} = 2{,}305{,}843{,}009{,}213{,}693{,}952 \le 4\cdot 10^{18} - 4$):
$$N_{\mathrm{br}}(12) := (2^{13} - 2)\cdot 2^{61} + 4\cdot 10^{18} = 18{,}888{,}854{,}245{,}460{,}153{,}466{,}880 \approx 1.888885 \cdot 10^{22}.$$

- For $28 \le N \le 4\cdot 10^{18} + 24$, take $k_1 = \dots = k_{12} = 1$ ($\sum 2^{k_i} = 24$), so $N - 24 \in [4, 4\cdot 10^{18}]$ is an even Goldbach sum.
- For $4\cdot 10^{18} + 24 < N \le N_{\mathrm{br}}(12)$, set $M = \lfloor (N - 4\cdot 10^{18} + 2^{61} - 1) / 2^{61} \rfloor$. Then $1 \le M \le 2^{13} - 2$ (popcount $\le 12$) and $N - M\cdot 2^{61} \in [4, 4\cdot 10^{18}]$ is even; shifting all binary exponents of $M$ by $+61$ and iteratively splitting $2^e = 2^{e-1} + 2^{e-1}$ pads to exact length $12$ with all exponents $\ge 1$.
- Verified unconditionally (zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` only) in [`OnePlusOne/Linnik/Reduction.lean`](../OnePlusOne/Linnik/Reduction.lean) via the general theorem `binary_goldbach_bridge_of_K` ($1 \le K \le 61$) and specializations `binary_goldbach_bridge_12`, `all_even_exact_linnik_12`, and `all_even_linnik_12`.

---

## 3. Regime 2: Elementary Zero-Float v3 Circle-Method Architecture for ALL $N > N_{\mathrm{br}}(12)$

### 3.1 Bridge Alignment $c = 101/800$
Fix $c = \frac{101}{800}$ and $L = \lfloor \log_2(c N) \rfloor$. Since
$$c \cdot N_{\mathrm{br}}(12) = 2{,}384{,}717{,}848{,}489{,}344{,}375{,}193.6 > 2^{71} = 2{,}361{,}183{,}241{,}434{,}822{,}606{,}848,$$
every $N > N_{\mathrm{br}}(12)$ satisfies $L \ge \mathbf{71}$ (gaining a full $+1$ bit over $c = 1/8$). On geometric sub-slabs $[N_{\mathrm{lo}}, N_{\mathrm{hi}}]$ of $L \in [71, 95]$, we use the exact per-sub-slab upper bound $c_{\mathrm{sub}} = \min(c, \lceil 10^4 \cdot 2^L / N_{\mathrm{lo}} \rceil / 10^4) \ge 2^L / N_{\mathrm{lo}}$.

### 3.2 Fejér-3 Weighted Sum $\widetilde{G}_L(\alpha)$ & Unconditional Universal Disk SOS Identity
Define the Fejér-3 weighted lacunary sum on $\{2^1, \dots, 2^L\}$ with $L_{\mathrm{eff}} := L - 2$:
$$\widetilde{G}_L(\alpha) := \frac{1}{L - 2} \sum_{m=1}^{L-2} F_3(2^m \alpha) = \frac{1}{L_{\mathrm{eff}}} \sum_{m=1}^L w_m e(2^m \alpha), \qquad F_3(\theta) := \frac{e(\theta) + e(2\theta) + e(4\theta)}{3},$$
with weights $w_1 = w_L = 1/3$, $w_2 = w_{L-1} = 2/3$, and $w_3 = \dots = w_{L-2} = 1$.

- **Fejér-3 Universal Disk Identity (proved unconditionally in `OnePlusOne/Linnik/Reduction.lean` as `fejer3_universal_disk` and verified identically over $\mathbb{Q}$ in `scripts/certify_linnik_r.py`)**: Setting $c = \cos(2\pi\theta) \in [-1, 1]$,
  $$\left(\frac{4}{5}\right)^2 - \left|F_3(\theta) - \frac{1}{5}\right|^2 = \frac{2}{45}(1 - c)\left[24(1 - c)\left(c + \frac{5}{8}\right)^2 + 2\left(c + \frac{27}{32}\right)^2 + \frac{103}{512}\right] \ge 0.$$
  By convexity of the Euclidean disk $D_{1/5} := \{z \in \mathbb{C} : |z - 1/5| \le 4/5\} \subset \{|z| \le 1\}$,
  $$\left|\frac{\widetilde{G}_L(\alpha) - 1/5}{4/5}\right| \le \mathbf{1} \qquad (\forall \alpha \in \mathbb{R},\ \text{ZERO } O(1/L)\text{ boundary error}).$$
- **Signed Polynomial**: For $d \in \{7, 8, 9, 10\}$ (optimized per slab), define
  $$P(z) := z^{12 - d}\left(\frac{z - 1/5}{4/5}\right)^d = z^2 Q(z), \qquad P(1) = Q(1) = 1, \qquad M_{\mathrm{unit}} := \sup_{z \in D_{1/5}} |Q(z)| = 1.$$
- **Unsplittable-Tuple Remainder**: Under $\neg\mathrm{HasExactPosLinnikRep}\ 12\ N$, every $j$-tuple $(m_1, \dots, m_j)$ with $\sum_{i=1}^j 2^{m_i - 1} \ge 12$ splits into $12$ positive powers of $2$ and contributes $0$. The remaining tuples satisfy $j = 12 - r \ge 2$ and have elementary (zero-sieve) upper bound $\mathrm{unspl}(L, d) \le 6.2\cdot 10^{-8}$, strictly decreasing in $L$.
- **Exact Discrete Fourier-Space Shift Loss**: Because $w(n) = \sin^2(\pi n/N)$ satisfies $w(N) = 0$ and $w(N-n) = w(n)$ ($1 \le n \le N-1$), $\rho_N(\beta) := \frac{M_w(\beta)^2 e(-N\beta)}{E_2} = \frac{|M_w(\beta)|^2}{\frac{3}{8}N} \ge 0$ is an exact probability density on $[-1/2, 1/2]$ with $\mathbb{E}_{\rho_N}[|e(\beta)-1|^2] = \frac{4}{3}\sin^2(\pi/N) \le \frac{4\pi^2}{3 N^2}$. With $\sum_{m=1}^L w_m 4^m < \frac{7}{12} 4^L$ and $\sum_{m=1}^L w_m 2^m < \frac{7}{6} 2^L$:
  $$\mathrm{shift\_loss} \le P'(1)\,\frac{7\pi^2 c_{\mathrm{sub}}^2}{18 L_{\mathrm{eff}}} + \frac{1}{2} P''(1)\,\frac{49\pi^2 c_{\mathrm{sub}}^2}{27 L_{\mathrm{eff}}^2}.$$
- **Exact Fejér-3 Correlation Weights**: $W_L(s) := \sum_{m=1}^{L-s} w_m w_{m+s}$ satisfies $W_L(1) = L_{\mathrm{eff}} - \frac{11}{9}$, $W_L(s) = L_{\mathrm{eff}} - s$ ($2 \le s \le L - 4$), and $W_L(L-3, L-2, L-1) = (\frac{10}{9}, \frac{4}{9}, \frac{1}{9})$ (total tail excess $\frac{2}{3}$, bounded explicitly by $\mathrm{fejer3\_exc}(L)$), while $\sum_{m=1}^L w_m^2 = L_{\mathrm{eff}} - \frac{8}{9} < L_{\mathrm{eff}}$.

### 3.3 Strict Group-1 Zero-Double-Counting Splitting Identity
Let $I_{\mathrm{all}} = \frac{1}{2E_2}\int_0^1 |S_w|^2 |\widetilde{G}_L|^2$ and $I_{\mathfrak{M}} = \frac{1}{2E_2}\int_{\mathfrak{M}_1^{\mathrm{odd}}} |M_w|^2 |\widetilde{G}_L|^2 = I_{1,2} + I_{S_{\mathrm{ex}}} + I_{\mathrm{rem}}$. Because $H_0 \cdot H_{\mathrm{mult}}$ already bounds $H_0 (I_{\mathrm{all}} - I_{\mathfrak{M}})$ (subtracting **all** of $I_{\mathfrak{M}}$, including both $I_{S_{\mathrm{ex}}}$ and $I_{\mathrm{rem}}$), the exact identity
$$\frac{1}{2E_2}\int_{\mathfrak{M}_{S_{\mathrm{ex}}} \cup \mathfrak{M}_{\mathrm{rem}}} |M_w|^2 |P(\widetilde{G}_L)| + H_0\bigl(I_{\mathrm{all}} - I_{\mathfrak{M}}\bigr)$$
adds **full** $vA_{S_{\mathrm{ex}}}$ (with no $-H_0|z|^2$ subtraction on $S_{\mathrm{ex}}$) and **full** $1 \cdot T_{1,1}$ (with no $(1 - H_0)$ factor on $T_{1,1}$), while the major-arc replacement error is $\mathrm{maj\_all} + H_0 \mathrm{maj}_{q=1}$ (exact since $\bigl||P(z)| - H_0|z|^2\bigr| \le \max(H_0, 1 - H_0) \le 1$ on $\mathfrak{M}_1^{\mathrm{odd}} \setminus \mathfrak{M}_{1,2}$).

### 3.4 Weil–Cosine + $h_T(U)$ + $M_Y^{\mathrm{glob}}$, Amberger $C_{E_2}$, Exact Binet Dyadic `vert_L2`, & $B = 12$ Automaton
- **Minor-Arc Sup-Norm (`K_S2 <= 2.535` mid / `2.486` tail)**: Using $w(n) = e^{-n/Y}\phi(n/N)$ ($a = 6/5$, $\|\hat\phi_{6/5}\|_1 \le 2.006924$) and pairwise-disjoint global major-arc approximant $M_Y^{\mathrm{glob}}(\theta)$ up to $Q_{\mathrm{glob}} = 25 N^{1/4}$, Weil–Cosine + exact joint-sign $h_T(U)$ certifies $K_\chi \le \mathbf{0.7577}$ monotonically for all $L \ge 71$.
- **Major-Arc & Dyadic $L^2$ Error**: Amberger (`arXiv:2510.27444v5` Cor 2) yields $C_{E_2} \le \mathbf{19.8665}$ (zero buffers); for $|v| > 16$, the exact algebraic inequality $\sqrt{1+x}(1 + \frac{1}{6}\ln(1+x)) \le 1 + \frac{5}{3}x^{1/2} + \frac{2}{3}x^{3/4}$ ($\forall x \ge 0$) bounds both $x^{1/2}$ and $x^{3/4}$ tails of $\hat\phi_{6/5}$ cleanly; on $\mathfrak{M}_{\mathrm{dyad}}$, the $\operatorname{Re}(s) = 1/4$ vertical contour $L^2$ integral uses exact Binet constants summed geometrically over $q = 2^k$ ($\sum_{k \ge 0} 2^{-k} = 2$).
- **Exact 1D Selberg Sieve**: Exact $|\lambda_d| \le 1 \implies \mathrm{cnt}(z)^2$ remainder ($z \le 220{,}000$) + restricted-$\delta$ Mellin constants $(M_0, M_1, M_2) \le (0.5789, 1.4814, 6.6966)$ gives $C_{\mathrm{Sel}} \le 4.822$ at $L = 71$ and $C_{\mathrm{Sel,tail}} \le 7.5945$ uniformly for all $L \ge 140$ ($z = \lfloor N^{1/5}\rfloor$, $G_1(z) \ge \frac{1}{2}\ln z$).
- **28-Direction $B = 12$ Scaled-`int` Automaton**: Shoulder-rebalanced rational weights `super_R3` (`[350, 220, 160, 80, 35, 12, 3, 1, 1, 1, 1, 1, 2, 6, 15]`), exact `2^60`-scaled integer DP (`M_dyad(36, 35)` on $L \in [71, 75]$, `M_dyad(35, 40)` on $L \in [76, 85]$, pure $B = 12$ with zero `M_dyad` on $L \in [86, 139]$), 24-subsegment convex edge maxima on each rational polygon, exact $(|P| - H_0|z|^2)_+ \le R_s^2 (H_s - H_0)_+$ Abel layer-cake summation, and pure Fejér-3 Collatz–Wielandt tail for all $L \ge 140$.

---

## 4. Machine-Certified Coverage Summary (`data/certify_linnik_r_output.txt`, Exit Code `0`)

| Range in $N$ | Method | Certified Bounds (Outward Rounded) | Status |
| :--- | :--- | :--- | :---: |
| $4 \le N \le 26$ (even) | Goldbach $\le 4\cdot 10^{18}$ | $s = 0$ (`HasLinnikRep 12 N`, $k_j \ge 1$) | **PASS** |
| $28 \le N \le 1.888885\cdot 10^{22}$ | Lean 4 Binary Goldbach Bridge | $E_0 = 61$, $M \le 2^{13}-2$, exact $r = 12$, $k_i \ge 1$ | **PASS** |
| $L = 71$ ($N > N_{\mathrm{br}}(12)$, worst finite) | 6 sub-slabs, $B=12$, $M_{\mathrm{dyad}}(36, 35)$, $Q_{\mathrm{ex}}=2000$ | $d^*=9$, $C_{\mathrm{Sel}} \le 4.822$, `lhs >= 1.0000 > rhs <= 0.9745` (**`margin >= 0.0255`**) | **PASS** |
| $L \in [72, 75]$ | Dyadic-excluded $M_{\mathrm{dyad}}(36, 35)$, $Q_{\mathrm{ex}}=2000$ | Margin rises from `0.0344` ($L=72$) to `0.0562` ($L=74$) | **PASS** |
| $L \in [76, 85]$ | Dyadic-excluded $M_{\mathrm{dyad}}(35, 40)$, $Q_{\mathrm{ex}}=500$ | Margin rises monotonically from `0.0326` ($L=76$) to `0.1539` ($L=85$) | **PASS** |
| $L \in [86, 139]$ | Pure $B = 12$ Fejér-3 automaton (zero $M_{\mathrm{dyad}}$) | Margin rises from `0.0773` ($L=86$) to `0.2177` ($L=139$) | **PASS** |
| $L \ge 140$ ($N \ge \frac{800}{101}\cdot 2^{140}$) | Pure Fejér-3 Collatz–Wielandt tail | `growth/step <= 0.985001 < 1`, $d^*=8$, `lhs >= 1.0000 > rhs <= 0.8755` (**`margin >= 0.1245`**) | **PASS** |
| Asymptotic GRH (effective, no Siegel) | Li–Liu signed poly + 460-pair net, $C_1 = 8.0$ | **`K = 6`**: `lhs <= 0.51307 < rhs >= 0.59290` (`margin >= 0.07983`) | **PASS** |
| Asymptotic GRH (informational Lichtman) | Li–Liu signed poly + 460-pair net, $C_1 = 6.7814$ | `K = 5`: `lhs <= 2.40181 < rhs >= 2.40625` (`margin >= 0.00444`) | **PASS** |
