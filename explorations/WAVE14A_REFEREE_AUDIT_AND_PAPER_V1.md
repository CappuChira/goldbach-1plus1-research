# Wave 14A — Hostile *Annals / PLMS* Referee Audit (Gates H1–H4) & arXiv Paper Finalization for Wave 13B

> **Assignment**: `job_90f4eaee_att_1` (`antigravity:gemini-4-neon:default`, Wave 14A) · 2026-11-30  
> **Contract**: [wave14a.md](file:///D:/hajimi/research_hub/contracts/wave14a.md)  
> **Audited Target**: [WAVE13B_CARMICHAEL_WORLD_RECORD_PROOF.md](file:///D:/hajimi/research_hub/explorations/WAVE13B_CARMICHAEL_WORLD_RECORD_PROOF.md)  
> **Final arXiv Manuscript**: [main.tex](file:///D:/hajimi/research_hub/papers/carmichael_shifted_primes_2026/main.tex)  
> **Updated Machine Certificates**:
> - [wave13b_carmichael_cert.py](file:///D:/hajimi/research_hub/tools/wave13b_carmichael_cert.py) (`--selftest` 13/13 PASS)
> - [wave13b_carmichael_cert.lean](file:///D:/hajimi/research_hub/tools/wave13b_carmichael_cert.lean) (`Lean 4.36.0`, exit code 0, 20 theorems, 0 warnings, 0 `sorry`, 0 `native_decide`)

---

## 0. Executive Verdict Summary (Zero Confirmation Bias)

We independently re-downloaded the verbatim arXiv LaTeX e-print sources of Runbo Li `arXiv:2611.29075v1` (`main.tex`, 1,180 lines), Jared Duker Lichtman `arXiv:2211.09641v1` (`2211.09641v1.tex`, 2,002 lines), and Runbo Li `arXiv:2308.04458v8` (`main.tex`, 1,673 lines), and subjected Wave 13B to a hostile line-by-line referee audit across all four gates **H1–H4**.

**Overall Ruling**: **ALL FOUR GATES CLOSED (1 PASS + 3 FIXED) — NO FATAL MATHEMATICAL COUNTEREXAMPLE FOUND; THREE REAL PROOF DEFECTS (INCLUDING ONE CRITICAL PARAMETER-SCALING FAILURE IN §5.2) IDENTIFIED AND COMPLETELY REPAIRED.**  
All three headline theorems stand **100% intact** (with the exponent $C$ in Theorem 1 sharpened from $C = 17$ to $C = 16$), and the fully repaired, publication-ready English manuscript has been compiled as [main.tex](file:///D:/hajimi/research_hub/papers/carmichael_shifted_primes_2026/main.tex).

| Gate | Scope | Defects Found in Wave 13B | Final Verdict | Impact on Headline Constants |
|---|---|---|---|---|
| **H1** | `2611.29075v1` Thm 1.1 verbatim hypotheses (`(q_1, q_2) = 1`, $\mu^2$, boxes, endpoints, multiplicity) | **(1)** Coprimality/squarefree: *None* (Thm 1.1 & all internal dependencies allow $(q_1, q_2) > 1$ and $\mu^2 = 0$). **(2)** Case A omitted canonical uniqueness constraint $d / P^+(d) < x^{10\delta} \le d$ from $\lambda_2(q_2)$. **(3)** Case A used $P^-(m') \ge Z_s$ (endpoint overlap) and $\Delta = (\log x)^{-1}$ (boundary annulus needs Selberg sieve unless $\Delta = (\log x)^{-2}$). | **FIXED** | None ($\beta > \frac{7}{15\sqrt{e}}$ unchanged) |
| **H2** | Lemma 3.1 Regime I/II, Case A/B/C, Top Tail, Cauchy–Schwarz exponent $C$ | **(1)** Case A/B overlap proofs omitted repeated primes $r^2 \mid m$ ($r = r'$) and Case A multiplicity $\tau(m_{I_s})$. **(2)** Case B boundary annulus breaks when $M_1 / P_s = O(1)$ unless $p_1 > M_1 / (\log x)^4$ is split off. **(3)** Case C omitted explicit $L_0$- and $a$-coprimality cancellation in $\frac{L_0 m}{\varphi(L_0 m)}$. **(4)** Top Tail applied eq. (3.4) near $p_0 \sim x^{1-\theta}$ where $M_2 - M_1 < 1$. **(5)** Cauchy–Schwarz cited Shiu (integers in APs) instead of Nair–Tenenbaum (shifted primes), and gave $C = 17$ whereas $C = 16$ holds via $\tau_4(n)^2 \le \tau_{16}(n)$. | **FIXED** | Improved $C = 17 \to \mathbf{C = 16}$ |
| **H3** | §5.2 Line 305 AGP parameter scaling, `2308.04458v8` Thm 7, Corollary 3 (Euler $\varphi$) | **(1) CRITICAL**: Wave 13B L305 set $\log x = y^{1+\beta+2\varepsilon}$, $t = \lfloor y^{1+\varepsilon} \rfloor$, then falsely claimed $t \gg y \cdot n(G)$ despite $n(G) \approx \exp(y^\beta/\beta) \gg t$. **(2) MAJOR**: Wave 13B L299 claimed $O_\varepsilon(1)$ exceptional moduli $d \le X^B$ for the $(\log q)^{-3/4}$ zero-free region (false for $d > \exp(c_1(\log X)^{3/4})$; requires Gallagher log-free zero-density). **(3) MINOR**: Unproved $(k_0, L) = 1$, loose $|G|^{-1}$ instead of AGP Prop 1.2 $\binom{r}{t}/\binom{r}{n}$, and `2308.04458v8` Thm 7 proof-sketch transparency note needed. | **FIXED** | None ($x^{0.340695}$, $x^{0.339548}$, $m^{0.71695}$ all hold rigorously) |
| **H4** | Python & Lean 4 certificate parity | Upgraded `wave13b_carmichael_cert.py` (10 $\to$ 13 checks) and `wave13b_carmichael_cert.lean` (17 $\to$ 20 theorems, removed `Int` floor division in `k1_caseA_and_caseC_bounds`, added `h2_brun_titchmarsh_constant`, `h2_caseC_selberg_sieve_universal`, `h3_agp_scaling_margins`). | **PASS (ENHANCED)** | 100% parity verified (`--selftest` PASS, `lean` exit 0) |

---

## 1. Detailed Audit of Gate H1 — `arXiv:2611.29075v1` Theorem 1.1 Verbatim Match

### 1.1 Coprimality $(q_1, q_2) = 1$ and Squarefree $\mu^2(q_1 q_2) = 1$ Check — **PASS**

We inspected the verbatim LaTeX of `arXiv:2611.29075v1/main.tex` and `arXiv:2211.09641v1/2211.09641v1.tex` across the entire dependency tree of Theorem 1.1:

1. **Theorem 1.1 (`thm:main`, `2611.29075v1` L194–203)**:
   $$\sum_{\substack{q_1 \leqslant Q_1 \\ q_2 \leqslant Q_2 \\ (q_1 q_2, a) = 1}} \lambda_1(q_1) \lambda_2(q_2) \left( \pi(x; q_1 q_2, a) - \frac{\pi(x)}{\varphi(q_1 q_2)} \right) \ll_{a, \varepsilon, A, B_0} \frac{x}{(\log x)^A},$$
   for arbitrary complex sequences $|\lambda_i(q)| \leqslant \tau(q)^{B_0}$. **Neither $(q_1, q_2) = 1$ nor $\mu^2(q_1 q_2) = 1$ is assumed.**
2. **Theorem 1.3 (`thm:typeII`, `2611.29075v1` L282–293)** and **Proof of Theorem 1.3 (L757–789)**:
   The sum $\sum_{q \sim Q} \sum_{r \sim R, (qr, a) = 1} \lambda_q \nu_r \Delta(qr)$ imposes **no** coprimality or squarefree condition on $(q, r)$. Writing $r = d r'$ with $d = \mathrm{sm}(r; z_0)$ and $P^-(r') > z_0$, `prop:dispersion` (L452–503) explicitly notes at L490:
   > *"We do not discard the terms with $(q d, r_2) > 1$. In `[MaynardLargeModuliI]` this is done only in order to apply the Chinese remainder theorem in the form of Lemma `lem:bezout`; we use Lemma `lem:reciprocity` instead."*
   Indeed, `lem:reciprocity` (L354–377) only requires $(r_1, r_2) = 1$ (from the dispersion diagonal/off-diagonal split on $z_0$-rough variables $r_1, r_2$), NOT $(q d, r_i) = 1$ and NOT $\mu^2(q d) = 1$.
3. **Section 6 Propositions (`prop:71`–`prop:74`, L817–929)** and **External Inputs**:
   - `lem:smallfactor` (L871–905) invokes `FouvryA2 Thm(C.4)`, `FouvryA1 Thm 1`, and `Lichtman2 Prop 11.1` (`prpstn:Fouvry`, `2211.09641v1` L1413–1428), none of which assume $(q, r) = 1$ or $\mu^2(qr) = 1$.
   - `prop:74` (L927–929) invokes `Lichtman2 Prop 12.2` (`prpstn:TripleDivisor`, `2211.09641v1` L1742–1758), whose sum is $\sum_{q \sim Q, (q, a) = 1} \sum_{r \sim R, (r, a) = 1} |\Delta_{\mathcal{K}}(qr)|$, with **no** $(q, r) = 1$ and **no** $\mu^2(qr) = 1$ condition.

**Ruling on H1.1**: Wave 13B's non-coprime, non-squarefree variables $(l_1, l_2, m, d, m')$ are **100% admissible** in `2611.29075v1` Theorem 1.1 without needing to restrict $\mathcal{N}$ to squarefree or pairwise coprime tuples.

### 1.2 Short Multiplicative Boxes, Varying $Y = Y_i^{\pm}$, and Weight Multiplicity — **FIXED (3 Defects Repaired)**

1. **Box Summation & Endpoint Uniformity (`Y_i^{\pm}`)**:
   - `2611.29075v1` Theorem 1.1 sums over $q_1 \leqslant Q_1', q_2 \leqslant Q_2'$, so restricting $q_i$ to $(Q_i, (1+\Delta)Q_i]$ is encoded exactly by multiplying $\lambda_i(q_i)$ by $\mathbf{1}_{Q_i < q_i \le (1+\Delta)Q_i}$ and setting $Q_i' = (1+\Delta)Q_i$.
   - On each box, the four endpoints $Y_1^-, Y_1^+, Y_2^-, Y_2^+$ lie in $[1.2 x, 1.95 x]$ for large $x$. Since every subcase embeds $(\theta_1, \theta_2)$ into the interior of \eqref{eq:region} with slack $\ge \delta$ on all four inequalities (`k1_h2_polytope_universal`), replacing $x$ by $Y \in [1.2 x, 1.95 x]$ and $Q_i$ by $(1+\Delta)Q_i$ changes each monomial by a factor $O(1) \le Y^{\delta/2}$ for large $x$. Thus Theorem 1.1 applies at each $Y \in \{Y_1^{\pm}, Y_2^{\pm}\}$ with $\varepsilon = \delta/2$, $B_0 = 4$ (since $|\lambda_i(q)| \le \tau_4(q) \le \tau(q)^4$ across all regimes and subcases), and $A = 100$, yielding uniform error $O_{a,\delta}(x/(\log x)^{100})$ per box.
2. **Defect H1-A (FIXED — Missing Canonical Uniqueness Condition in Case A)**:
   - *Finding*: Wave 13B L209 defines $d = r_1 \cdots r_j$ as the minimal prefix $\ge x^{10\delta}$, but L210–213 only imposes $d \in [x^{10\delta}, x^{20\delta})$ and $P^+(d) \in (Z_s, (1+\Delta)Z_s]$ when decoupling $(d, m')$. Without the condition **$d / P^+(d) < x^{10\delta} \le d$**, a single integer $m \in M_A$ admits multiple factorizations $(d, m')$ (whenever $d \cdot r_{j+1} < x^{20\delta}$), causing $O(1)$-factor overcounting on $M_A$!
   - *Fix*: Include $\mathbf{1}_{d/P^+(d) < x^{10\delta} \le d}$ explicitly inside $\lambda_2(q_2)$ (it depends solely on $d$, preserving $|\lambda_2(q_2)| \le \tau_3(q_2) \le \tau(q_2)^3$). With this indicator, $m = d m'$ with $d / P^+(d) < x^{10\delta} \le d$, $P^+(d) \le x^{10\delta}$, and $P^-(m') \ge P^+(d)$ is an **exact 1-to-1 bijection** with $M_A$.
3. **Defect H1-B (FIXED — Strict Inequality $P^-(m') > Z_s$ and Upgrading $\Delta := (\log x)^{-2}$)**:
   - *Finding*: Wave 13B L211 used $P^-(m') \ge Z_s$ (allowing boundary overlap at $r = Z_s$) and $\Delta = (\log x)^{-1}$. When boxing $d \in (D_i, (1+\Delta)D_i]$, the decoupled interval for $m'$ differs from $(M_1/d, M_2/d]$ by a boundary annulus of width $\Delta M_1/D_i$. Dropping $P^-(m') > Z_s$ trivially in that annulus gives $\sum_{d \le x^{20\delta}} \frac{1}{\varphi(d)} \cdot \Delta M_1 \ll \Delta (\log x) M_1$, which is $O(1) M_1$ (not $o(M_1)$!) if $\Delta = (\log x)^{-1}$.
   - *Fix*: Set **$\Delta := (\log x)^{-2}$** and raise the exact-prime cutoff in Case A to **$r \le (\log x)^4$** (at most $(\log x)^4$ exact primes, zero overlap error). Then:
     - For every interval $I_s = (Z_s, (1+\Delta)Z_s]$ with $Z_s > (\log x)^4$, we have $\Delta Z_s = Z_s / (\log x)^2 \ge Z_s^{1/2}$, so Montgomery–Vaughan Brun–Titchmarsh yields $\sum_{r \in I_s} \frac{1}{r} \le \frac{2\Delta}{\log(\Delta Z_s)} \le \frac{4\Delta}{\log Z_s}$.
     - Using **$P^-(m') > Z_s$** (strict, since $P^+(d) \in (Z_s, (1+\Delta)Z_s] \implies P^-(m') \ge P^+(d) > Z_s$) eliminates endpoint overlap.
     - The boundary annulus error for $d \in (D_i, (1+\Delta)D_i]$ is trivially $\ll \Delta (\log x) M_1 = (\log x)^{-1} M_1 = o(M_1)$ without needing Selberg's sieve on the annulus!
     - Total number of boxes in Case A is $O((\log x)^4 \cdot (\log x)^3 \cdot (\log x)^2 \cdot (\log x)^2) = O((\log x)^{11})$ (or $O((\log x)^{10})$ since $Z_s$ has $O((\log x)^3)$ intervals and exact primes have $O((\log x)^4)$ values), so $A = 100$ gives total error $O(x/(\log x)^{89})$.

---

## 2. Detailed Audit of Gate H2 — Lemma 3.1 Arithmetic & Cauchy–Schwarz

### 2.1 Case A & Case B Repeated Prime Factors ($r^2 \mid m$) and Multiplicity — **FIXED**

1. **Case A (Repeated Primes $r^2 \mid m$ and Multiplicity $\tau(m_{I_s})$)**:
   - *Finding*: Wave 13B L211–212 stated that the upper-minus-lower difference "counts integers $m$ having two prime factors in $(Z_s, (1+\Delta)Z_s]$," neglecting both (a) repeated prime factors $r^2 \mid m$ ($r = r' \in I_s$) and (b) the fact that in the relaxed upper bound ($P^+(d) \in I_s$, $P^-(m') > Z_s$), an integer $m$ with $k \ge 2$ prime factors in $I_s$ can be counted with multiplicity up to $\tau(m_{I_s})$ (not $1$).
   - *Complete Fix*: Every pair $(d, m')$ contributing to the upper-minus-lower difference on $I_s = (Z_s, (1+\Delta)Z_s]$ ($Z_s > (\log x)^4$) has $r := P^+(d) \in I_s$ and $r' := P^-(m') \in I_s$ (explicitly allowing **$r = r'$**, i.e., $r^2 \mid m$). Writing $m = r r' k$ with $k = \tilde{d} \tilde{m}'$, every prime factor of $k$ that is $\le Z_s$ must divide $\tilde{d}$ and every prime factor $> (1+\Delta)Z_s$ must divide $\tilde{m}'$; hence for fixed $(r, r', k)$ the number of splits $(\tilde{d}, \tilde{m}')$ is at most $\tau(k_{I_s})$, where $k_{I_s}$ is the $I_s$-part of $k$. Writing $\tau(k_{I_s}) = \sum_{u \mid k_{I_s}} 1$ and $k = u v$ gives
     $$\sum_{k \le M_2/(r r')} \frac{k}{\varphi(k)} \tau(k_{I_s}) \;\le\; \sum_{\substack{u \ge 1 \\ p \mid u \implies p \in I_s}} \frac{u}{\varphi(u)} \sum_{v \le M_2/(r r' u)} \frac{v}{\varphi(v)} \;\le\; \frac{2 M_2}{r r'} \prod_{p \in I_s} \left(1 + \frac{p}{(p-1)^2}\right) \;\ll\; \frac{M_2}{r r'},$$
     using the elementary bound $\sum_{v \le Y} \frac{v}{\varphi(v)} \le \frac{\zeta(2)\zeta(3)}{\zeta(6)} Y < 2Y$ (valid for all $Y \ge 0$, with zero $+1$ error term!) and $\prod_{p \in I_s} (1 + \frac{p}{(p-1)^2}) = \exp(O(\Delta)) = O(1)$. Summing over all $(r, r') \in I_s^2$ (including $r = r'$) and all $Z_s > (\log x)^4$ yields total overcount + undercount weight
     $$\ll \frac{L_0}{\varphi(L_0)} M_2 \sum_{Z_s > (\log x)^4} \left(\sum_{r \in I_s} \frac{1}{r}\right)^2 \ll \frac{L_0}{\varphi(L_0)} M_2 \frac{\Delta}{\log\log x} = o\left(\frac{L_0}{\varphi(L_0)} M_1\right).$$

2. **Case B (Repeated Primes $p_1^2 \mid m$, $p_1 p_2 > M_2$, and Small $M_1 / P_s$ Boundary Annulus)**:
   - *Finding A*: In Case B ($p_1 = P^-(m_{\mathrm{rough}}) \in (x^{10\delta}, x^{11/90 - 3\delta}]$), Wave 13B L216 bounded the overlap by $\sum_{q \in J_s} 1/q$ without summing over $s$ and without addressing $p_1^2 \mid m$ or $p_1 p_2 > M_2$.
   - *Fix A*: Replace $P^-(m'_{\mathrm{rough}}) \ge p_1$ by $> P_s$ (upper) and $> (1+\Delta)P_s$ (lower). For every $(p_1, m')$ in the difference on $J_s = (P_s, (1+\Delta)P_s]$, $p_2 := P^-(m'_{\mathrm{rough}}) \in J_s$ (allowing $p_2 = p_1$) and $k := m'/p_2$ uniquely determine $(p_1, m')$, so the map $(p_1, m') \mapsto (p_1, p_2, k)$ is **injective**. Applying $\sum_{k \le M_2/(p_1 p_2)} \frac{k}{\varphi(k)} \le 2 \frac{M_2}{p_1 p_2}$ (which holds identically even when $p_1 p_2 > M_2$, where the LHS is $0$!) and summing over $s$ gives
     $$\ll \frac{L_0}{\varphi(L_0)} M_2 \sum_s \left(\sum_{p_1 \in J_s} \frac{1}{p_1}\right)^2 \ll \frac{L_0}{\varphi(L_0)} M_2 \frac{\Delta}{\delta \log x} = O\left(\frac{M_2}{\delta (\log x)^3}\right) \frac{L_0}{\varphi(L_0)} = o\left(\frac{L_0}{\varphi(L_0)} M_1\right).$$
   - *Finding B (Subtle Boundary Bug Caught!)*: When $b = \log_x M_1$ lies just above $\frac{11}{90} - 3\delta$ and $P_s$ lies near $x^{11/90 - 3\delta}$, the ratio $M_1 / P_s$ can be $O(1)$, making the decoupled boundary annulus $(\frac{M_1}{(1+\Delta)P_s}, \frac{M_1}{P_s}]$ have length $< 1$, which could still contain an integer!
   - *Fix B*: Split Case B at $p_1 \le \min(x^{11/90 - 3\delta},\; M_1 / (\log x)^4)$:
     - For $p_1 \le \min(x^{11/90 - 3\delta}, M_1/(\log x)^4)$: $M_1 / P_s \ge (\log x)^4$, so the annulus width is $\Delta M_1/P_s \ge (\log x)^2 \gg 1$ (no $+1$ rounding error!), and summing over $p_1$ gives total annulus weight $O(\Delta \log(1/\delta) M_1) = o(M_1)$.
     - For $M_1 / (\log x)^4 < p_1 \le x^{11/90 - 3\delta}$ (empty unless $M_1 \le x^{11/90 - 3\delta} (\log x)^4$): drop in the lower bound and bound by Montgomery–Vaughan Brun–Titchmarsh in the upper bound; since $\sum_{M_1/(\log x)^4 < p_1 \le M_2} \frac{1}{p_1} \ll \frac{\log\log x}{\log x}$, this contributes $O\left(\frac{\log\log x}{\log x}\right) = o(1)$ of the main term!

### 2.2 Case C and Top Tail Arithmetic — **FIXED**

1. **Montgomery–Vaughan Brun–Titchmarsh (Wave 13B L221)**: **PASS**.
   With $y_{\mathrm{MV}} = 0.20 q x^{1-\theta}$ and $q = l_1 l_2 p_0 m$, we have $y_{\mathrm{MV}}/q = 0.20 x^{7/15 + \delta}$. Since $\frac{7}{15} - \frac{2}{5} = \frac{1}{15} > \frac{\log 5}{50}$, for all $x > e^{50}$ we have $\log(0.20 x^{7/15 + \delta}) > \frac{2}{5}\log x$, whence Montgomery–Vaughan (1973, Theorem 2) gives
   $$\pi(a + 1.25 q x^{1-\theta}; q, a) - \pi(a + 1.05 q x^{1-\theta}; q, a) \;\le\; \frac{2 (0.20 q x^{1-\theta})}{\varphi(q) \log(0.20 x^{1-\theta})} \;\le\; 5 \cdot \frac{0.20\, x^{1-\theta}}{\log x} \cdot \frac{q}{\varphi(q)},$$
   certified in Lean 4 as `h2_brun_titchmarsh_constant` ($\frac{2}{7/15} = \frac{30}{7} < 5$).

2. **Case C Regime II Condition & Uniform Selberg Sieve (Wave 13B L222–228)**: **FIXED**.
   - In Regime II, $b > \frac{11}{90} - 3\delta$ (note that when $p_0$ is close to $x^{7/15 - 9\delta}$, $M_1 \le x^{11/90 - 3\delta}$ falls in **Regime I**, never Regime II!). Hence for every $m_{\mathrm{sm}} < x^{10\delta}$,
     $$Y_2 - Y_1 := \frac{M_2 - M_1}{m_{\mathrm{sm}}} \ge \frac{0.05 M_1}{m_{\mathrm{sm}}} > 0.05\, x^{11/90 - 13\delta} > x^{0.11}$$
     for all $\delta \in (0, 10^{-4})$ (certified in Lean 4 as `h2_caseC_selberg_sieve_universal`).
   - Taking fixed Selberg sieve level $z_{\mathrm{sieve}} := x^{0.03} < \min(x^{11/90 - 3\delta}, (Y_2 - Y_1)^{1/3})$, every $r \in (Y_1, Y_2]$ with $P^-(r) > x^{11/90 - 3\delta}$ has $\frac{r}{\varphi(r)} \le 2$ and $P^-(r) > x^{0.03}$, so Selberg's upper-bound sieve yields
     $$\sum_{\substack{Y_1 < r \le Y_2 \\ P^-(r) > x^{11/90 - 3\delta}}} \frac{r}{\varphi(r)} \;\le\; 2 \left(\frac{2(Y_2 - Y_1)}{\log(x^{0.03})} + O(x^{0.06})\right) \;\ll\; \frac{M_2 - M_1}{m_{\mathrm{sm}} \log x},$$
     uniformly in ALL of Regime II (both $\mathcal{P}_0 = \{1\}$ and $\mathcal{P}_0 \neq \{1\}$!).
   - **Explicit $L_0$- and $a$-Coprimality Closure**: Let $L_0 := l_1 l_2 p_0$. Using sub-multiplicativity $\frac{uv}{\varphi(uv)} \le \frac{u}{\varphi(u)}\frac{v}{\varphi(v)}$ twice and keeping $(m_{\mathrm{sm}}, a) = 1$,
     $$\sum_{m \in M_C} \frac{L_0 m}{\varphi(L_0 m)} \;\le\; \frac{L_0}{\varphi(L_0)} \sum_{\substack{m_{\mathrm{sm}} < x^{10\delta} \\ P^+(m_{\mathrm{sm}}) \le x^{10\delta} \\ (m_{\mathrm{sm}}, a) = 1}} \frac{m_{\mathrm{sm}}}{\varphi(m_{\mathrm{sm}})} \cdot O\left(\frac{M_2 - M_1}{m_{\mathrm{sm}} \log x}\right) \;\ll\; \frac{L_0}{\varphi(L_0)} \frac{M_2 - M_1}{\log x} \prod_{\substack{p \le x^{10\delta} \\ p \nmid a}} \left(1 - \frac{1}{p}\right)^{-1}\left(1 + \frac{1}{p(p-1)}\right),$$
     where we verified the exact Euler factor identity $1 + \frac{1}{p-1}\sum_{k=0}^\infty p^{-k} = (1 - \frac{1}{p})^{-1}(1 + \frac{1}{p(p-1)})$. Pulling out $\prod_{p \mid a}(1 - 1/p) = \frac{\varphi(|a|)}{|a|}$ (for $x^{10\delta} > |a|$) gives $\ll \delta \frac{\varphi(|a|)}{|a|} (M_2 - M_1) \frac{L_0}{\varphi(L_0)}$. Conversely, since $\frac{L_0 m}{\varphi(L_0 m)} \ge \frac{L_0}{\varphi(L_0)}$ for every $m \ge 1$,
     $$\sum_{\substack{M_1 < m \le M_2 \\ (m, a) = 1}} \frac{L_0 m}{\varphi(L_0 m)} \;\ge\; \frac{L_0}{\varphi(L_0)} \left(\frac{\varphi(|a|)}{|a|}(M_2 - M_1) + O(\tau(|a|))\right) \;\gg\; \frac{\varphi(|a|)}{|a|}(M_2 - M_1)\frac{L_0}{\varphi(L_0)}.$$
     Both $\frac{L_0}{\varphi(L_0)}$ AND $\frac{\varphi(|a|)}{|a|}$ cancel identically, giving $\sum_{m \in M_C} \frac{L_0 m}{\varphi(L_0 m)} \ll \delta \sum_{M_1 < m \le M_2, (m, a)=1} \frac{L_0 m}{\varphi(L_0 m)}$ with an **absolute** implied constant!

3. **Top Tail (Wave 13B L247–248)**: **FIXED**.
   - *Finding*: Near $p_0 \sim 1.25\, x^{7/15 + \delta}$, $M_2(p_0) - M_1(p_0) = 0.20 x^{1-\theta}/p_0 < 1$, so the asymptotic formula \eqref{eq:Gl} has error $O(\tau(|a|) \log M_2)$ exceeding the main term $M_2 - M_1$.
   - *Fix*: Split the Top Tail $x^{7/15 - 9\delta} < p_0 \le 1.25\, x^{7/15 + \delta}$ at $x^{7/15 + \delta}/(\log x)^2$:
     - For $x^{7/15 - 9\delta} < p_0 \le x^{7/15 + \delta}/(\log x)^2$: $M_2(p_0) - M_1(p_0) \ge 0.20 (\log x)^2 \gg \tau(|a|) \log x$, so \eqref{eq:Gl} holds with $(1 + o_a(1))$ relative error, contributing $\ll \log\left(\frac{7/15 + \delta}{7/15 - 9\delta}\right) \frac{x^{2-2\theta}}{\log x} W_L = O(\delta) \frac{x^{2-2\theta}}{\log x} W_L$ (absolute implied constant).
     - For $x^{7/15 + \delta}/(\log x)^2 < p_0 \le 1.25\, x^{7/15 + \delta}$: drop the lower bound $m' > M_1(p_0)$ and use $\sum_{1 \le m' \le M_2(p_0)} \frac{m'}{\varphi(m')} \le 2 M_2(p_0) = \frac{2.5 x^{1-\theta}}{p_0}$ together with $\sum_{x^{7/15+\delta}/(\log x)^2 < p_0 \le 1.25 x^{7/15+\delta}} \frac{1}{p_0} \ll \frac{\log\log x}{\log x}$, contributing $O_a\left(\frac{\log\log x}{\log x}\right) \frac{x^{2-2\theta}}{\log x} W_L = o_a(1) \frac{x^{2-2\theta}}{\log x} W_L$.

### 2.3 Cauchy–Schwarz Exponent $C = 17 \to C = 16$ — **FIXED & SHARPENED**

- *Finding*: Wave 13B L163–167 cited "Shiu's theorem" (which applies to integers in arithmetic progressions, not shifted primes) and wrote $(\log x)^{16}$ instead of the sharp $(\log x)^{15}$.
- *Fix*: Since $\Gamma(p) \le \tau_4(p - a)$ and $\tau_4(p^\nu)^2 = \binom{\nu+3}{3}^2 \le \binom{\nu+15}{15} = \tau_{16}(p^\nu)$ (with $\tau_4(p)^2 = 16$ and $\tau_4(p^\nu) \le 4^\nu$), **Nair–Tenenbaum (1998, *Acta Math.* 180, Theorem 1 / Corollary 2)** directly yields
  $$\sum_{x < p \le 2x} \Gamma(p)^2 \;\le\; \sum_{x < p \le 2x} \tau_4(p - a)^2 \;\ll_a\; \frac{x}{(\log x)^2} \exp\left(\sum_{p \le x} \frac{16}{p}\right) \;\ll_a\; \frac{x}{\log x} (\log x)^{15}.$$
  Hence Cauchy–Schwarz gives $\sum_{x < p \le 2x,\, P^+(p-a) \le p^\beta} 1 \gg_{a,\beta} \frac{|\mathcal{N}'|^2}{(x/\log x)(\log x)^{15}} \gg_{a,\beta} \frac{x}{(\log x)^{16}}$, sharpening Theorem 1 from $C = 17$ to **$C = 16$** (independent of $\beta$).

---

## 3. Detailed Audit of Gate H3 — Critical Fix of §5.2 AGP Parameter Scaling & `2308.04458v8` Theorem 7

### 3.1 Critical Defect Identified in Wave 13B §5.2 Line 305

In Wave 13B §5.2 (lines 298–306), **three distinct errors** were found:
1. **FATAL SCALING BUG (L305)**: Setting $X := \exp(y^{\beta+\varepsilon})$, $\log x = y^{1+\beta+2\varepsilon}$, and $t := \lfloor \frac{\log x}{\log X} \rfloor = \lfloor y^{1+\varepsilon} \rfloor$ makes $t$ **polynomial** in $y$, whereas the Davenport constant bound $n((\mathbb{Z}/L\mathbb{Z})^\times) \le \lambda(L)(1 + \log L) \le \exp((1+o(1)) y^\beta/\beta)$ is **exponential** in $y^\beta$. Hence $t \ll n((\mathbb{Z}/L\mathbb{Z})^\times)$, contradicting the claim "$t \gg y \cdot n((\mathbb{Z}/L\mathbb{Z})^\times)$" and completely invalidating the subset-product step!
2. **EXCEPTIONAL MODULI ERROR (L299)**: Wave 13B claimed that there are at most $O_\varepsilon(1)$ exceptional moduli $d \le X^B$ violating the zero-free region $\mathrm{Re}\, s > 1 - (\log q)^{-3/4}$, $|t| \le \exp(\varepsilon (\log q)^{3/4})$. In fact, Landau–Page gives at most one exceptional modulus only for $d \le D_0 := \exp(c_1 (\log X)^{3/4})$; for $D_0 < d \le X^B$, zero-density bounds allow up to $\exp(O((\log X)^{1/4}))$ exceptional moduli, which exceeds $M = \omega(L) \approx y$ and therefore **cannot** be eliminated by deleting primes from $L$!
3. **OMITTED $(k_0, L) = 1$ PROOF & LOOSE DENOMINATOR (L304–306)**: Wave 13B asserted $(k, L) = 1$ without subtracting $\sum_{r \mid L} \pi(X; dr, 1)$, and wrote $\binom{|\mathcal{P}|}{t} / |(\mathbb{Z}/L\mathbb{Z})^\times|$ instead of the sharp AGP Proposition 1.2 bound $\binom{|\mathcal{P}|}{t} / \binom{|\mathcal{P}|}{n(G)}$ (which also guarantees $|S| > t - n(G) \ge 3$, ensuring compositeness!).

### 3.2 Complete Repaired AGP / Harman / Li Assembly Proof

Fix $B \in \{0.4752, 0.4736\}$, fix $\beta \in \left(\frac{7}{15\sqrt{e}},\; 0.283048\right)$, and fix arbitrarily small $\varepsilon \in (0, 10^{-3})$. Put $\eta := \varepsilon/2$. For any sufficiently large real $x$, set:
$$y \;:=\; (\log\log x)^{\frac{1}{\beta + \eta}}, \qquad X \;:=\; \exp\left(y^{\beta + 2\eta}\right), \qquad t \;:=\; \left\lfloor \frac{\log x}{\log X} \right\rfloor.$$

We verify every link of the asymptotic chain:
1. **Asymptotic hierarchy of $(n(G), t, \log X, \log x)$**:
   - $\log X = y^{\beta + 2\eta} = (\log\log x)^{1 + \frac{\eta}{\beta+\eta}} = o(\log x)$, so $t = (1 - o(1))\frac{\log x}{\log X}$, $X^t \le x$, and $t \log X = (1 - o(1)) \log x$.
   - $\log t = \log\log x - \log\log X + O(1) = y^{\beta + \eta} - (\beta + 2\eta)\log y + O(1) \sim y^{\beta + \eta}$, whence $\frac{\log t}{\log X} \sim y^{-\eta} = o(1)$.
2. **Construction of $L$ and Davenport constant $n(G)$**:
   - Let $D_0 := \exp(c_1 (\log X)^{3/4})$, where $c_1 > 0$ is small enough that $2 c_1 < c_0$ ($c_0$ being the absolute constant in the Landau–Page zero-free region $\mathrm{Re}\, s > 1 - \frac{c_0}{\log(d(|t|+2))}$). Taking $\varepsilon < c_1$, there is at most **one** modulus $d_1 \le D_0$ admitting a primitive character $\chi \pmod{d_1}$ with a zero in $\mathrm{Re}\,s > 1 - (\log(X^{B/2}))^{-3/4}$, $|t| \le \exp(\varepsilon (\log X)^{3/4})$. Choose a prime $q_{\mathrm{exc}} \mid d_1$ (if $d_1 > 1$).
   - Define $L := \prod_{\substack{y/2 < q \le y \\ P^+(q-1) \le y^\beta,\; q \neq q_{\mathrm{exc}}}} q$. By Theorem 1 (since $q \in (y/2, y] \implies q^\beta \le y^\beta$), $M := \omega(L) \gg_\beta \frac{y}{(\log y)^{16}}$, $\log L \le 2 y$, and
     $$\lambda(L) = \operatorname{lcm}_{q \mid L}(q-1) \;\le\; \prod_{r \le y^\beta} y \;=\; \exp\left((1+o(1)) \frac{y^\beta}{\beta}\right).$$
   - For $G := (\mathbb{Z}/L\mathbb{Z})^\times$, AGP (1994, Theorem 1.1) gives $n(G) \le \lambda(L)(1 + \log L) \le \exp\left((1+o(1))\frac{y^\beta}{\beta}\right)$. Comparing with $\log t \sim y^{\beta + \eta}$ yields
     $$\frac{\log n(G)}{\log t} \;\le\; (1 + o(1)) \frac{y^{-\eta}}{\beta} \;=\; o(1) \quad \Longrightarrow \quad n(G) = t^{o(1)} = o(t)!$$
3. **Divisor family $\mathcal{D}$ and Gallagher zero-density filtering**:
   - Set $r_0 := \lfloor B \log X / \log y \rfloor \asymp y^{\beta + 2\eta}/\log y = o(M)$ (since $\beta + 2\eta < 1$). Let $\mathcal{D}$ be the set of all products $d = q_1 \cdots q_{r_0}$ of $r_0$ distinct prime factors of $L$. Every $d \in \mathcal{D}$ satisfies $X^{B - o(1)} < (y/2)^{r_0} < d \le y^{r_0} \le X^B$, $P^+(d) \le y = (\log X)^{\frac{1}{\beta+2\eta}} \ll (\log d)^4 \ll d^C$ (for every $C > 0$), and
     $$\#\mathcal{D} = \binom{M}{r_0} \ge \left(\frac{M}{r_0}\right)^{r_0} = \exp\left(B(1 - \beta - 2\eta - o(1)) \log X\right) = X^{B(1 - \beta - \varepsilon - o(1))}.$$
   - By construction, no $d \in \mathcal{D}$ is divisible by any exceptional modulus $\le D_0$. For any exceptional modulus $u \in (D, 2D]$ ($D_0 \le D \le X^B$) with $u \mid L$, we have $k := \omega(u) \ge \frac{\log D}{\log y}$, so the fraction of $d \in \mathcal{D}$ divisible by $u$ is at most $\binom{M-k}{r_0 - k}/\binom{M}{r_0} \le (r_0/M)^k \le D^{-(1 - \beta - 2\varepsilon)}$. By Gallagher's log-free zero-density estimate $N(\sigma, T; 2D) \ll (D^2 T)^{c_2(1-\sigma)}$ with $1 - \sigma \le 2(\log X)^{-3/4}$ and $T = \exp(\varepsilon (\log X)^{3/4})$, the number of exceptional $u \in (D, 2D]$ is $\ll e^{2 c_2 \varepsilon} D^{4 c_2 (\log X)^{-3/4}} \ll D^{0.01}$ for large $X$. Summing over dyadic $D \in [D_0, X^B]$ eliminates at most a fraction $\ll \sum_{D \ge D_0} D^{0.01 - (1 - \beta - 2\varepsilon)} \ll D_0^{-0.70} = o(1)$ (certified as `h3_agp_scaling_margins`). Thus $\mathcal{D}_{\mathrm{good}}$ (those $d \in \mathcal{D}$ with no exceptional divisor) satisfies $\#\mathcal{D}_{\mathrm{good}} \ge \frac{1}{2} \#\mathcal{D} \ge X^{B(1 - \beta - \frac{3}{2}\varepsilon)}$.
4. **Ensuring $(k_0, L) = 1$ and constructing $\mathcal{P}$**:
   - Every $d \in \mathcal{D}_{\mathrm{good}}$ satisfies all hypotheses of Harman (2008, Theorem 1.2, $B = 0.4736$) and Runbo Li (`2308.04458v8` Theorem 7, $B = 0.4752$), giving $\pi(X; d, 1) \gg \frac{X}{\varphi(d)\log X}$.
   - By Brun–Titchmarsh, since every prime $r \mid L$ lies in $(y/2, y]$ (so $dr \le X^{B + o(1)}$ and $\sum_{r \mid L} \frac{1}{r-1} \le \frac{2\pi(y)}{y} \ll \frac{1}{\log y}$),
     $$\#\{p \le X : p \equiv 1 \pmod d,\; ((p-1)/d, L) = 1\} \;\ge\; \pi(X; d, 1) - \sum_{r \mid L} \pi(X; dr, 1) \;\gg\; \frac{X}{\varphi(d)\log X}.$$
   - Since $d > X^{B - o(1)}$, every such prime $p = dk + 1 \le X$ has $k < X^{1 - B + o(1)}$ and $(k, L) = 1$. By pigeonhole over $k$, there exists $k_0 < X^{1 - B + o(1)}$ with $(k_0, L) = 1$ such that $\mathcal{P} := \{p = k_0 d + 1 \le X : d \in \mathcal{D}_{\mathrm{good}},\; p \text{ prime}\}$ satisfies $r := |\mathcal{P}| \ge X^{B(1 - \beta - 2\varepsilon)}$. Notice every $p \in \mathcal{P}$ has $p > X^{B - o(1)} > y$, so $(p, L) = 1$.
5. **Subset-product counting via AGP Proposition 1.2**:
   - Notice $n := n(G) = o(t)$ and $\log t \sim y^{\beta+\eta} = o(y^{\beta+2\eta}) = o(\log r)$, so $n < t < r/2$ for large $x$.
   - Given any $t$-element subset $T \subseteq \mathcal{P}$, repeatedly extract disjoint non-empty subsets of size $\le n$ whose product is $\equiv 1 \pmod L$ until fewer than $n$ elements remain; the union $S \subseteq T$ has $\prod_{p \in S} p \equiv 1 \pmod L$ and $t - n < |S| \le t$. Each such $S$ lies in $\binom{r - |S|}{t - |S|} \le \binom{r}{n}$ subsets $T$ of size $t$.
   - Since $|S| > t - n \ge t/2 \ge 3$, every resulting product $m_S := \prod_{p \in S} p \le X^t \le x$ is squarefree and composite, distinct for distinct $S$ by unique factorization, satisfies $m_S \equiv 1 \pmod{k_0}$ and $m_S \equiv 1 \pmod L$, hence $p - 1 = k_0 d_p \mid k_0 L \mid (m_S - 1)$ for all $p \in S$ (using $(k_0, L) = 1$). By Korselt's criterion, $m_S$ is a Carmichael number $\le x$, and
     $$C(x) \;\ge\; \frac{\binom{r}{t}}{\binom{r}{n}} \;\ge\; r^{t - n} t^{-t} \;=\; \exp\big((1 - o(1)) t \log r - t \log t\big) \;\ge\; \exp\big(B(1 - \beta - 2\varepsilon - o(1)) \log x\big) \;\ge\; x^{B(1 - \beta - 3\varepsilon)}.$$

### 3.3 Verbatim Audit of `2308.04458v8` Theorem 7 & Corollary 3 (Euler $\varphi$)

- **`arXiv:2308.04458v8` Theorem 7 (`\label{t7}`, L1364–1374)**: Verified verbatim. Smoothness hypothesis is *"all prime factors of $q$ is less than $q^C$"* (for some $C > 0$), satisfied overwhelmingly since $P^+(d) \le y \ll (\log d)^4$. Zero-free hypothesis is $L(s, \chi) \neq 0$ for $\mathrm{Re}\, s > 1 - (\log q)^{-3/4}$, $|t| \le \exp(\varepsilon (\log q)^{3/4})$ for every $d \mid q$ with $\chi$ primitive mod $d$, matched identically by $\mathcal{D}_{\mathrm{good}}$.
- **Referee Transparency Note**: On L1350 of `2308.04458v8`, Runbo Li states that Theorem 7 (`t7`) is deduced via a slight modification of his Theorem 1 calculations rather than writing out a standalone proof. Therefore, our paper states **both** Corollary 1.2(a) ($C(x) > x^{0.340695}$, using `2308.04458v8` Theorem 7) and Corollary 1.2(b) ($C(x) > x^{0.339548}$, using Harman's peer-reviewed 2008 Theorem 1.2) explicitly.
- **Corollary 3 (Euler $\varphi$ multiplicity)**: Verified via Pomerance's (1980) 6-line argument using $\mathcal{Q} = \{q \in (y/2, y] : P^+(q-1) \le y^\beta\}$ and subsets $S \subseteq \mathcal{Q}$ of size $k \in [\lfloor y^{\beta+\varepsilon} \rfloor, \lfloor y^{\beta+2\varepsilon} \rfloor]$, yielding $N_\varphi(m) \ge \binom{|\mathcal{Q}|}{k} / (1 + k\log y)^{\pi(y^\beta)} \ge m^{1 - \beta - 2\varepsilon} > m^{0.71695}$ with $\lim \frac{\log m_{i+1}}{\log m_i} = 1$.

---

## 4. Detailed Audit of Gate H4 — Machine Certificates

Both machine-verified certificates were audited, strengthened with the new H2/H3 checks, and executed cleanly:
1. **Python Rational & Interval Certifier** ([wave13b_carmichael_cert.py](file:///D:/hajimi/research_hub/tools/wave13b_carmichael_cert.py)):
   - Added `verify_h2_h3_referee_checks()`: certifies $30/7 < 5$, $\frac{\log 5}{50} < \frac{7}{15} - \frac{2}{5}$ (rational interval for $\log 5$), Case C Selberg sieve slack $3/100 < 11/90 - 3\delta$ and $9/100 < 11/100 < 11/90 - 13\delta$, $\tau_4(p^\nu)^2 \le \tau_{16}(p^\nu)$ and $\tau_4(p^\nu) \le 4^\nu$ ($0 \le \nu \le 20$), and AGP zero-density exponent $> 0.70$.
   - Command: `python D:\hajimi\research_hub\tools\wave13b_carmichael_cert.py --selftest` $\longrightarrow$ **`SELFTEST PASS: all 13 certified rational & symbolic checks succeeded.`**
2. **Zero-Mathlib Lean 4 Certificate** ([wave13b_carmichael_cert.lean](file:///D:/hajimi/research_hub/tools/wave13b_carmichael_cert.lean)):
   - Replaced integer division in `k1_caseA_and_caseC_bounds` with exact cleared denominators.
   - Added three new theorems: `h2_brun_titchmarsh_constant`, `h2_caseC_selberg_sieve_universal`, and `h3_agp_scaling_margins` (total **20 theorems**).
   - Command: `lean D:\hajimi\research_hub\tools\wave13b_carmichael_cert.lean` (`Lean 4.36.0`) $\longrightarrow$ **exit code 0, 0 warnings, 0 errors, 0 `sorry`, 0 `native_decide`, 0 external imports**.
