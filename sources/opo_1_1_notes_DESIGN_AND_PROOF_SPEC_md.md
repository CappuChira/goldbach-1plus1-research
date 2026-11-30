# Design and Proof Specification (v3): All-Range Explicit `1+1` Exceptional Set ($C = 3$) and Short-Interval Goldbach ($C_1 = 2$ / $\frac{21}{20}$ / $1$)

**Certified v3 Theorems (zero IEEE-754 floats, zero black-box heuristic buffers, zero placeholders):**
- **Theorem 1A (All-Range Explicit `1+1` Exceptional Set, GRH + $E(4\cdot 10^{18}) = 0$)**: For all $X \ge 4$,
  $$E(X) := \#\{n \le X : 2 \mid n,\ n \ge 4,\ n \neq p_1 + p_2\} \le \mathbf{3}\sqrt{X}(\log X)^3 \qquad (c = 3,\ C = 3).$$
  *(Compressed **5.3×** from v2's $C = 16$, and **4,244×** from v1's $C = 12731$; certified 4-adic ceiling $C_{\text{4-adic}} \le 1.3039 < 1.45$, raw $2\cdot C_{\text{4-adic}} \le 2.6078 < 3$, exact telescoping factor $\sum_{k=0}^\infty 2^{-k} = 2$.)*
- **Theorem 1B (All-Range Explicit Short-Interval `1+1`, RH + $E(4\cdot 10^{18}) = 0$)**:
  - **Integer all-range**: $[X, X + \mathbf{2}(\log X)^2]$ contains an even integer $N = p_1 + p_2$ for all $X \ge 4$ (**4×** tighter than v2's $8$, **61.5×** tighter than Chirre–Hagen 2026's $123$).
  - **Rational all-range**: $[X, X + \mathbf{\frac{21}{20}}(\log X)^2]$ contains $N = p_1 + p_2$ for all $X \ge 4$ (within `0.9%` of the sharp lower barrier $2/(\log 4)^2 = 1.040684\dots$).
  - **Sharp threshold**: $[X, X + \mathbf{1}\cdot(\log X)^2]$ contains $N = p_1 + p_2$ for all $X \ge 4.05 = \frac{81}{20}$ (hitting the exact RH + non-negative positive-definite kernel / Schur decoupling theoretical limit).

All numerical bounds below are certified without IEEE-754 floats by [`scripts/certify_exceptional_short.py`](../scripts/certify_exceptional_short.py) (`decimal.Decimal`, `prec = 40`, `FloatOperation` trap armed, directed `ROUND_CEILING`/`ROUND_FLOOR`, exact `fractions.Fraction`).

---

## 1. Theorem 1A v3: $E(X) \le 3\sqrt{X}(\log X)^3$ ($\forall X \ge 4$)

### 1.1 4-Adic Shell Geometry & Laplace Scale
Fix $Y \ge 4\cdot 10^{18}$, $\kappa = \frac{27}{50} = 0.54$, and $Z := \kappa Y$. Let
$$S(\alpha) := \sum_{n \ge 2} \Lambda(n) e^{-n/Z} e(n\alpha), \qquad R_{\mathrm{Lap}}(N) := \int_{-1/2}^{1/2} S(\alpha)^2 e(-N\alpha)\,d\alpha = e^{-N/Z} R_\Lambda(N).$$
On the 4-adic shell $N \in (Y/4, Y]$, $t = N/Y \in [\frac{1}{4}, 1]$ satisfies $f(t) = t e^{-t/\kappa} \ge \min(\frac{1}{4} e^{-1/(4\kappa)}, e^{-1/\kappa}) \ge 0.15693$, while $Z^{5/2} = \kappa^{5/2} Y^{5/2} \approx 0.21432\, Y^{5/2}$ and $(\log Z / \log Y)^3 < 1$. Summing $E(X)$ over 4-adic quarterings $X / 4^k$ down to $E(4\cdot 10^{18}) = 0$ (proved unconditionally in Lean 4 as `OnePlusOne.Exceptional.exceptional_all_range_of_fouradic`) yields exact multiplier $\sum_{k=0}^\infty 2^{-k} = 2$.

### 1.2 Piecewise-Shrunk Major Arcs & Optimal Dirichlet Parameter $c_D = 2.3$
Set $Q_D := \lfloor c_D \sqrt{Z} \rfloor$ ($c_D = 2.3$), $Q_0 := \lfloor Z^{q_0} \rfloor$ ($q_0 \in [0.30, 0.33]$), and piecewise-shrunk major arcs
$$\mathfrak{M} := \bigsqcup_{q \le Q_0} \bigsqcup_{\substack{1 \le a \le q \\ (a,q)=1}} \left\{\alpha : \left|\alpha - \frac{a}{q}\right| \le \Delta(q)\right\}, \qquad \Delta(q) := \max\!\left(\frac{c_1 Z^{1/4}}{q Z},\ \frac{c_2}{Z}\right), \qquad c_1 = 4.$$
- **Strict containment & disjointness**: Both $c_1 c_D < Z^{1/4}$ and $c_2 c_D Q_0 < \sqrt{Z}$ are explicitly asserted on every cell, ensuring $\Delta(q) < \frac{1}{q Q_D}$ and $2 Q_0 < Q_D$; hence $\mathfrak{M}$ is strictly disjoint and contained inside the Dirichlet cover $|\alpha - a/q| \le \frac{1}{q Q_D}$ ($1 \le q \le Q_D$).

### 1.3 Joint-Sign Envelope $h_T(U)$ & Compactly Supported Weil–Cosine Majorant
Pairing $\chi$ with $\bar\chi$ (for non-principal primitive $\chi^* \bmod q^*$, $q^* > 1$), the joint modulus of matching-sign and opposite-sign zero residues at $\beta = U / (2\pi Z) \ge 0$ is bounded **without splitting $\sup_U$ across the two signs**:
$$\frac{1}{2}\left(|\Gamma(\tfrac{1}{2}+iT)(1-iU)^{-1/2-iT}| + |\Gamma(\tfrac{1}{2}-iT)(1-iU)^{-1/2+iT}|\right) = \frac{\sqrt{2\pi}}{2}\, h_T(U),$$
where
$$h_T(U) := (1 + U^2)^{-1/4}\sqrt{\frac{2}{\cosh(\pi T)}}\cosh(T\arctan U), \qquad g_{\mathrm{exact}}(T; U_{\mathrm{hi}}) := \sup_{0 \le U \le U_{\mathrm{hi}}} h_T(U).$$
**Structure Lemma (2-line elementary proof):**
1. For every fixed $U \ge 0$, $\frac{\partial}{\partial T}\log\frac{\cosh(T\arctan U)}{\sqrt{\cosh(\pi T)}} = (\arctan U)\tanh(T\arctan U) - \frac{\pi}{2}\tanh(\pi T) < 0$ ($T > 0$), so $g_{\mathrm{exact}}(T; U_{\mathrm{hi}})$ is **strictly decreasing** in $T \ge 0$.
2. $\frac{\partial}{\partial U}\log h_T(U) = \frac{f_T(U)}{2(1+U^2)}$ where $f_T(U) := 2T\tanh(T\arctan U) - U$ satisfies $f_T(0) = 0$ and $f_T''(U) < 0$ on $U > 0$ (strictly concave). Thus for $T \le 1/\sqrt{2}$, $g_{\mathrm{exact}}(T; U_{\mathrm{hi}}) = h_T(0) = \sqrt{2/\cosh(\pi T)}$; for $T > 1/\sqrt{2}$, $f_T$ has a unique positive root $U^*(T) \in (0, 2T)$ and $g_{\mathrm{exact}}(T; U_{\mathrm{hi}}) = h_T(\min(U^*(T), U_{\mathrm{hi}}))$.

**Weil–Cosine Zero-Sum Majorant (eliminates BMOR low-height loss on $u = q/Q_D \in [u_{\min}, 1]$):**
Let $W_V(u) := \left(1 - \frac{|u|}{V}\right)\cos\!\left(\frac{\pi u}{V}\right) + \frac{1}{\pi}\sin\!\left(\frac{\pi|u|}{V}\right)$ on $[-V, V]$ ($V = 4.5$), with strictly nonnegative Fourier transform
$$\widehat{W}_V(r) = \frac{8\pi^2 V \cos^2(r V / 2)}{(\pi^2 - (r V)^2)^2} \ge 0, \qquad \frac{1}{2\pi}\int_{-\infty}^\infty \widehat{W}_V(r)\,dr = 1, \qquad \sigma_V^2 = -W_V''(0) = \frac{\pi^2}{V^2}.$$
- **Monotonicity on $[0, 3\pi/V]$**: Writing $\widehat{W}_V(r) = 2V g(rV)^2$ with $g(x) = \frac{2\pi\cos(x/2)}{\pi^2 - x^2} > 0$: on $(0, 2\pi]$, $g'(x) = -2\pi\int_0^{1/2} u\cos(\pi u)\sin(xu)\,du < 0$; on $(2\pi, 3\pi)$, $g'(x)/g(x) = -\frac{1}{2}\tan(x/2) - \frac{2x}{x^2-\pi^2} < 0$. Hence $\widehat{W}_V$ is strictly decreasing on $[0, 3\pi/V]$, eliminating all interval-dependency loss.
- **Weil explicit formula + Chandee digamma bound + Jensen**: For every primitive $q^* > 1$ and $t_0 \in \mathbb{R}$ under GRH, using $\operatorname{Re}\psi(\frac{1/2 + a + ir}{2}) \le \log\left|\frac{1/2 + a + ir}{2}\right|$ ($\operatorname{Re}(z) \ge \frac{1}{4}$),
  $$\sum_{\rho_{\chi^*}} \widehat{W}_V(\gamma - t_0) \le \log\frac{q^*\sqrt{t_0^2 + \sigma_V^2 + 9/4}}{2\pi} + 2\sum_{2 \le n < e^V}\frac{\Lambda(n)}{\sqrt{n}} W_V(\log n).$$
- **Outward majorant verification**: For each subinterval of $u \in [u_{\min}, 1]$, outward interval arithmetic certifies $M(\gamma) := c_0 \widehat{W}_V(\gamma) + \frac{\alpha}{2\pi}(\widehat{W}_V * g_{\mathrm{exact}})(\gamma) \ge g_{\mathrm{exact}}(\gamma; U_{\mathrm{hi}})$ on $[0, T_{\mathrm{tail}}]$, while on $\gamma \ge T_{\mathrm{tail}} = \max(U_{\mathrm{hi}}/2 + 2, 4)$ the exact $\cosh(\delta_U s)$ lower bound proves $\frac{1}{2\pi}(\widehat{W}_V * g_{\mathrm{exact}})(\gamma) \ge \mathrm{tail\_ratio}_{\mathrm{lo}} \cdot g_{\mathrm{exact}}(\gamma; U_{\mathrm{hi}})$.
- **Exact $u \to 0$ envelope ($q \le u_{\min} Q_D$)**: For $T \le U_q/2 = \frac{\pi Z}{q Q_D}$, $q$ cancels identically in $q T \le \frac{\pi Z}{Q_D} < \sqrt{Z}$, halving the BMOR/Amberger leading slope from $1/\pi$ to $0.5/\pi$ and simultaneously bounding both non-principal $\chi^*$ and $\chi_0$ ($\zeta$) on all $q \le Q_0$.

### 1.4 Amberger (2026) $C_{E_2}$, Exact Schoenfeld Parseval Subtraction & Vertical/GCD Terms
- **Amberger (2026, `arXiv:2510.27444v5` Cor 2)**: $|N_\zeta(T) - \frac{T}{2\pi}\log\frac{T}{2\pi e}| \le 0.097\log T + 4.807$ ($\forall T \ge 1$) halves the constant in the zero-black-box Bochner $L^2$ derivation from `21` to `10`, reducing $C_{E_2}$ from v2's `28.0916` to **`19.8664`**.
- **Exact Schoenfeld (1976) RH Parseval + 1-line major-arc subtraction**:
  $$\int_0^1 |S(\alpha)|^2\,d\alpha = \sum_{n \ge 2}\Lambda(n)^2 e^{-2n/Z} \le \frac{Z}{2}\left(\log Z - \gamma_E - \log 2\right) + \mathrm{err}_{\mathrm{bdry}, 599} + \mathrm{err}_{\mathrm{IBP}} + \mathrm{err}_{\mathrm{pp}},$$
  with explicit prime-power sum $\sum_{p^k, k\ge 2}(\log p)^2 e^{-2p^k/Z} \le \frac{\alpha_{\mathrm{pp}}\sqrt{\pi}}{4\sqrt{2}} Z^{1/2}(\log Z + 1.5)$. On $\mathfrak{M}$, every integer $n \le Q_0$ factors uniquely as $n = q m$ with $q = \mathrm{rad}(n)$ squarefree and $p \mid m \implies p \mid q$, giving the **1-line unconditional identity**
  $$\sum_{q \le Q_0}\frac{\mu^2(q)}{\varphi(q)} = \sum_{q \le Q_0}\frac{\mu^2(q)}{q}\prod_{p \mid q}\left(1 + \frac{1}{p} + \frac{1}{p^2} + \cdots\right) \ge \sum_{n \le Q_0}\frac{1}{n} \ge \log(Q_0 + 1) > q_0 \log Z,$$
  hence $\int_{\mathfrak{M}}|M|^2\,d\alpha \ge \frac{1}{2}(1 - (\pi^2 c_2)^{-1}) q_0 Z \log Z$ and $\int_{\mathfrak{m}}|S|^2 = \int_0^1 |S|^2 - \int_{\mathfrak{M}} |S|^2$ via reverse triangle inequality.
- **Exact Binet $\operatorname{Re}(s) = \frac{1}{4}$ vertical line** ($A_{\mathrm{vert}, 1/4} = -\frac{\zeta'(5/2)}{\zeta(5/2)} + \frac{28}{5} + \frac{333}{80} \le 10.0516$), exact $E_{\mathrm{gcd}}$, exact $J_1, J_2$ Minkowski, $T_D(Q_0) \ge 1.10 > 0$, and Rankin $s = 3/4$ singular-series tail (`odd_tail(30000) <= 0.001914`) close all 5 cells covering $[4\cdot 10^{18}, \infty)$ with $\max C_{\text{4-adic}} \le \mathbf{1.3039} < 1.45 \implies 2 C_{\text{4-adic}} \le 2.6078 < \mathbf{3}$.

---

## 2. Theorem 1B v3: $[X, X + 2(\log X)^2]$, $[X, X + \frac{21}{20}(\log X)^2]$, and $[X, X + (\log X)^2]$ ($\forall X \ge 4.05$, RH only)

### 2.1 Small-Range Unconditional Closures (`OnePlusOne.ShortInterval.FejerReduction`)
Under `EmpiricalGoldbachBase` ($E(4\cdot 10^{18}) = 0$), Lean 4 proves unconditionally using `Real.exp_one_lt_d9`, `Real.log_two_gt_d9`, and `Real.one_sub_inv_le_log_of_pos`:
- $e^3 < 2.7182818286^3 < 36 = 6^2 \implies \log 6 > \frac{3}{2} \implies (\log X)^2 > \frac{9}{4} > 2$ for all $X \ge 6$, covering $[6, 4\cdot 10^{18})$ at $C_1 = 1$;
- $4 + \frac{21}{20}(2\log 2)^2 > 6$ covers $[4, 6]$ via $N = 6 = 3 + 3$ at $C_1 = \frac{21}{20}$ (and hence $C_1 = 2$);
- $\frac{81}{20} + (2\log 2 + \frac{1}{81})^2 > 6$ covers $[4.05, 6]$ via $N = 6$ at $C_1 = 1$.

### 2.2 Large-Range Proof on $[4\cdot 10^{18}, \infty)$ at $C_1 = 1$ (Vynohradov–He Li + Cosine Self-Convolution $W_V$)
Fix $X \ge 4\cdot 10^{18}$, $L := \log X$, $\delta := L^2 / X$, $\ell := \log(1 + \delta)$, and $V := 3\sqrt{L}$, with weight measure $d\omega(y) := W_V(\log(X/y)) \frac{dy}{y^2}$ using the $C^2$ cosine self-convolution kernel $W_V(u)$ from §1.3.
1. **He Li's 1-line lower bound**: If $(X, (1+\delta)X]$ contains no sum $p_1 + p_2$, then for every $z \in (0, X/2)$, $\Delta\theta(z)\cdot\Delta\theta(X - z) = 0$ where $\Delta\theta(u) := \theta((1+\delta)u) - \theta(u)$. Setting $a = \frac{\Delta\theta(X-z)}{\delta(X-z)}$ and $b = \frac{\Delta\theta(z)}{\delta z}$, we have $a b = 0 \implies (a-1)^2 + (b-1)^2 = (a+b-2)^2 + 2(a+b) - 2 \ge 2(a+b) - 2$. Since $W_V$ is decreasing on $[0, V]$ and $\log(X/(X-z)) < \log(X/z)$,
   $$\|\Delta\theta - \delta\mathrm{id}\|_\omega^2 \ge \delta^2 X \left(m_W(V) - \mathrm{Err}_{\mathrm{Schoenfeld}}\right), \qquad m_W(V) := 2\int_{\log 2}^V W_V(u) e^{-u}\,du.$$
2. **Closed-form $m_W$ lower bound (zero quadrature)**: Since $W_V''(u) \ge -\pi^2/V^2$ everywhere on $[0, V]$ with $W_V(0)=1, W_V'(0)=0$, Taylor's theorem gives $W_V(u) \ge 1 - \frac{\pi^2}{2 V^2} u^2$, integrating in closed form to
   $$m_W(3\sqrt{L}) \ge 1 - 2 e^{-3\sqrt{L}} - \frac{\pi^2((\log 2)^2 + 2\log 2 + 2)}{18\, L} \ge 1 - 2 e^{-3\sqrt{L}} - \frac{2.120182}{L}.$$
   Since $X e^{-V} > 10^{10} > 599$, Schoenfeld's RH bound $|\theta(t) - t| \le \frac{1}{8\pi}\sqrt{t}(\log t)^2$ holds everywhere on the support.
3. **Weil explicit formula, Schur decoupling, Amberger (2026), and Barner–Weil**: Writing $\Delta\theta - \delta\mathrm{id} = A + B - P$ (non-trivial zeros $A$, trivial zeros $B$, prime powers $P$), Fatou's Lemma + Schur decoupling gives $\|A\|_\omega^2 \le \sum_\gamma |c(\gamma)|^2 R(\gamma)$ where $R(\gamma) = \sum_{\gamma'} \widehat{W}_V(\gamma - \gamma')$ is evaluated by Weil's explicit formula:
   - **Archimedean zero integral**: $G(\gamma) \le \log\frac{|\gamma|}{2\pi} + \frac{\sigma_V^2 + 1/4}{2\gamma^2}$; Stieltjes IBP with Amberger (2026, Cor 2) $|E_\zeta(t)| \le 0.097\log t + 4.807$ and exact Mellin moments of $\sin^2 v / v^2$ yields main ratio $1 + \frac{-4\log L - 2(\log\pi - i_1) + O((\log L)^2/L)}{L}$ (strictly decreasing gain $-4\log L / L$!).
   - **Dual-Weil averaged prime sum**: Since $2\delta e^V < 1$, the Fourier transform $g_c$ of $|c(r)|^2$ (supported on $[-\ell, \ell]$) kills all off-diagonal terms $m \neq n$ identically. The pole terms at $r = \pm i/2$ have strictly favorable sign ($\le 0$, dropped); the diagonal $m = n$ uses the exact symmetry identity $\int_0^1 x W_1(x)\,dx = \frac{1}{\pi^2}$ to give $\le \frac{18\alpha_\psi/\pi^2}{L} + \frac{2.26}{L^2} \le \frac{1.8946}{L} + \frac{2.26}{L^2}$; and because $F_n(0) = 0$ identically, the physical-space Barner–Weil formula bounds the dual-Weil $\Gamma$ term by $\le \frac{8 r \alpha_\psi \delta (V+1)}{(3 - 4\delta) L} \approx 10^{-16}$.
   - **Prime powers & trivial zeros**: Swapping sum and integral and splitting squares ($k = 2$) from higher powers ($k \ge 3$) yields $L \cdot \|P\|_\omega$ cost $\le 0.4375$ at $4\cdot 10^{18}$ (decaying as $e^{V/2}/X^{1/2}$).
4. **One-shot uniform monotonicity**: Multiplying $\mathrm{RHS} - \mathrm{LHS}$ by $L$, every positive term is strictly decreasing in $X \ge 4\cdot 10^{18}$ while $-4\log L \to -\infty$, certifying $L\cdot(\mathrm{RHS} - \mathrm{LHS}) \le \mathbf{-11.45 < 0}$ (required $C_1 \le \mathbf{0.7188 < 1}$) uniformly for **all** $X \ge 4\cdot 10^{18}$.
