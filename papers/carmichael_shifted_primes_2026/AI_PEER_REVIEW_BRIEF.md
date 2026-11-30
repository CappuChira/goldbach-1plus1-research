# Adversarial Peer-Review Dossier: Shifted Primes ($\beta > \frac{7}{15\sqrt{e}} = 0.2830476\ldots$), Carmichael Numbers ($C(x) > x^{0.340695}$), and Euler Totient Multiplicity ($m^{0.71695}$)

> **How to use this document with another AI**: Copy-paste this entire Markdown document directly into another AI (e.g., Claude, GPT, Gemini, DeepSeek) — it is completely self-contained and also includes direct public GitHub links to our full LaTeX paper, Python interval certifier, and Lean 4.36.0 formal certificate.

---

## Copy-Paste Prompt for Receiving AI Referee

> Act as a **strict, hostile referee for *Annals of Mathematics* / *Proceedings of the London Mathematical Society***. Zero flattery, zero confirmation bias. Audit the mathematical proof, dependency chain, parameter scalings, error terms, and machine certificates below line-by-line. Look specifically for: hidden hypotheses, circularity, coprimality or multiplicity omissions, off-by-one constants, endpoint/boundary annulus bugs, or invalid asymptotic hierarchies. Report every concrete flaw or verified step using the structured verdict format at the end (`PASS / MINOR / MAJOR / FATAL`).

---

## 1. Public GitHub Links (Verification & Full Source)

- **Repository Home**: https://github.com/CappuChira/goldbach-1plus1-research
- **Full arXiv-Ready LaTeX Paper (`62 KB`)**: https://github.com/CappuChira/goldbach-1plus1-research/blob/main/papers/carmichael_shifted_primes_2026/main.tex
- **Certified Rational/Interval Checker (`13/13 --selftest PASS`, pure stdlib)**: https://github.com/CappuChira/goldbach-1plus1-research/blob/main/tools/wave13b_carmichael_cert.py
- **Zero-Mathlib Lean 4.36.0 Certificate (`20` theorems, `exit 0`, zero `sorry`/`native_decide`)**: https://github.com/CappuChira/goldbach-1plus1-research/blob/main/tools/wave13b_carmichael_cert.lean
- **Internal Adversarial Referee Report (Waves 13B $\to$ 14A fixes)**: https://github.com/CappuChira/goldbach-1plus1-research/blob/main/explorations/WAVE14A_REFEREE_AUDIT_AND_PAPER_V1.md

---

## 2. Headline Claims Under Audit

1. **Theorem 1 (Shifted primes without large prime factors — beats Lichtman 2022 `0.2844`)**:
   For any fixed $a \in \mathbb{Z} \setminus \{0\}$ and any real $\beta > \frac{7}{15\sqrt{e}} = 0.2830476412\ldots$ (e.g., $\beta = 0.283048$ or $0.2831$), for all sufficiently large $x$,
   $$\sum_{\substack{x < p \le 2x \\ P^+(p-a) \le p^\beta}} 1 \;\gg_{a,\beta}\; \frac{x}{(\log x)^{16}}.$$
2. **Corollary 1.2 (Carmichael numbers lower bound)**:
   - **(1.2a — beats Runbo Li 2025 `0.34`)**: Combining Theorem 1 with Runbo Li (`arXiv:2308.04458v8` Theorem 7, $B = 0.4752$), $C(x) > x^{0.340695}$ for all sufficiently large $x$.
   - **(1.2b — peer-reviewed AP input, beats Lichtman `0.3389`)**: Combining Theorem 1 with Harman (2008, *J. Number Theory*, Theorem 1.2, $B = 0.4736$), $C(x) > x^{0.339548}$ for all sufficiently large $x$.
3. **Corollary 1.3 (Euler totient multiplicity — beats Lichtman `0.7156`)**:
   There exists an infinite sequence $(m_i)$ with $\lim_{i\to\infty} \frac{\log m_{i+1}}{\log m_i} = 1$ such that $\#\{n \ge 1 : \varphi(n) = m_i\} \ge m_i^{0.71695}$.
4. **Proposition 2.1 (Structural K1/K2 Barrier Past $\theta = 8/15$)**:
   Higher multilinear levels in `arXiv:2611.29075` Section 7 (trilinear `145/266`, quadrilinear `457/814`, quintilinear `3614/6353`, $\to 4/7$) **cannot** be naively substituted into Lichtman's $\beta = (1-\theta)/\sqrt{e}$:
   - **Polytope Barrier (`K1`)**: Every Section 7 theorem relies on Prop 7.1 covering $[1/3 - \delta, 1/2 + \delta]$ by Type-II estimates only, which fails whenever an unsplittable prime $p_0 \ge x^{1/3}$ sits in the modulus ($Q_{1,\max} < 1/3 < 1-\theta$).
   - **Sieve-Integral Wall (`K2`)**: Without `TripleDivisor` exceeding $8/15$, Buchstab's 2-prime lower bound gives $I_2(145/266) > 0.581330 > 1/2$, $I_2(457/814) > 0.476315$ ($I_{23} > 0.500$), and $\beta(4/7) > 0.304644 > 0.2844$.

---

## 3. Transparent Dependency Ledger (No Hidden Unconditional Claims)

| Component | Exact Reference | Publication / Review Status | Notes |
|---|---|---|---|
| **Bilinear level $\theta = 8/15$** (`thm:main`) | Runbo Li, `arXiv:2611.29075v1` (2026-11-21) Theorem 1.1 | **Recent preprint** (not yet peer-reviewed; `L1172` notes AI assistance on parts of Thm 1.3) | We audited Sections 2–6 line-by-line (all exponents, coprimality steps, and `thm:DI` vs Lichtman `2309.08522` Thm 1.8 match verbatim); `Thm 1.1` requires **neither** $(q_1,q_2)=1$ **nor** $\mu^2(q_1 q_2)=1$. |
| **Lower-bound PNT in AP** ($B = 0.4752$) | Runbo Li, `arXiv:2308.04458v8` (2025-10-16) Theorem 7 (`t7`) | **Preprint** (`L1350` gives a modification note rather than standalone proof) | Only used in **Corollary 1.2(a)**; independent of $\theta = 17/32$. |
| **Lower-bound PNT in AP** ($B = 0.4736$) | Harman (2008), *J. Number Theory* (Theorem 1.2) | **Peer-reviewed** | Used in **Corollary 1.2(b)** as a peer-reviewed AP fallback. |
| **Carmichael combinatorics & Davenport** | Alford–Granville–Pomerance (1994, *Ann. of Math.* 139) | **Peer-reviewed** | Exact Prop 1.2 $\binom{r}{t}/\binom{r}{n(G)}$ and Gallagher log-free zero-density. |
| **Shifted-prime Brun–Titchmarsh & CS** | Montgomery–Vaughan (1973); Nair–Tenenbaum (1998, *Acta Math.* 180) | **Peer-reviewed** | Nair–Tenenbaum handles $\sum_{x<p\le 2x}\tau_4(p-a)^2 \ll_a \frac{x}{\log x}(\log x)^{15}$ cleanly ($C=16$). |
| **Totient multiplicity** | Erdős (1935); Pomerance (1980); Lichtman (`2211.09641` Cor 1.3) | **Peer-reviewed / Preprint** | Standard 6-line product argument over $q \in (y/2,y]$ with $P^+(q-1) \le y^\beta$. |

*(Transparency note: We also already caught and fixed 7 internal defects in Wave 14A, including a critical AGP parameter-scaling bug in the initial draft plus Case A canonical uniqueness, $\Delta = (\log x)^{-2}$ boundary annulus control, Case B small-$M_1/P_s$ split, Case C uniform Selberg sieve, Top Tail extreme-$p_0$ split, and Nair–Tenenbaum replacing Shiu.)*

---

## 4. Self-Contained Proof Blueprint (Audit Directly Without External Files)

### Step A — $H = 2$ Factorization Setup (Eliminating Lichtman's `2211.09641` $Q_1^2 Q_2 = (m/n)x$ Obstruction)
Put $\theta := \frac{8}{15} - \delta$ ($0 < \delta < 10^{-4}$), $\Delta := (\log x)^{-2}$, $L := \{l \in (1.05 x^{1/30-\delta}, 1.10 x^{1/30-\delta}] : (l,a)=1\}$, $I_M := (1.05 x^{7/15+\delta}, 1.25 x^{7/15+\delta}]$.
Consider $\mathcal{N} := \{(p, l_1, l_2, m, n) : p-a = l_1 l_2 m n,\, l_i \in L,\, m,n \in I_M,\, (m,a)=1,\, p \text{ prime}\}$.
- Note $(1.05)^4 = 1.21550625 > 1$ and $(1.10)^2(1.25)^2 = 1.890625 < 2$, so every tuple gives a prime $p \in (x, 2x]$ and $x^\beta < p^\beta$ (automatically $(n,a)=1$ for $x>|a|$, giving exact $m \leftrightarrow n$ symmetry!).
- Any tuple in $\mathcal{N}$ with $P^+(p-a) > x^\beta$ must have a prime factor $p_0 \in (x^\beta, 1.25 x^{1-\theta}]$ dividing $m$ or $n$, giving $|\mathcal{N}'| \ge |\mathcal{N}| - 2|\mathcal{N}_1|$.
- By Nair–Tenenbaum (1998), $\sum_{x<p\le 2x} \tau_4(p-a)^2 \ll_a \frac{x}{\log x}(\log x)^{15}$, so $|\mathcal{N}'| \gg_{a,\beta} \frac{x}{\log x}$ yields Theorem 1 with $C = 16$.

### Step B — Lemma 3.1: Strict Bilinear Embedding into `2611.29075` Thm 1.1 via $m$-Factorization
Let $(M_1, M_2] \subseteq [x^{10\delta}, 1.25 x^{7/15+\delta}]$ ($M_2/M_1 \in [1.05, 3]$), $\mathcal{P}_0 = \{1\}$ or $(P_0, (1+\Delta)P_0]$ with $P_0 M_1 \asymp x^{7/15+\delta}$, $P_0 \le x^{7/15-9\delta}$. Put $b := \log_x M_1$.
- **Regime I ($10\delta \le b \le \frac{11}{90}-3\delta$)**: $m$ itself enters $(q_1, q_2)$ directly across 3 contiguous subcases:
  1. $u \in [10\delta, \frac{1}{18}-\delta]$: $q_2 = m l_1 l_2$, $q_1 = p_0$;
  2. $u \in (\frac{1}{18}-\delta, \frac{1}{15}+2\delta]$: $q_2 = m l_1$, $q_1 = p_0 l_2$;
  3. $u \in (\frac{1}{15}+2\delta, \frac{11}{90}-3\delta]$: $q_2 = m$, $q_1 = p_0 l_1 l_2$.
  All satisfy $\theta_1+\theta_2 = \frac{8}{15}-\delta$ and $\theta_2 \in [\frac{1}{15}+2\delta, \frac{11}{90}-3\delta]$, placing $(\theta_1,\theta_2)$ in the strict interior (slack $\ge \delta$) of all four polytope constraints of `2611.29075` Thm 1.1:
  $2\theta_1+\theta_2 \le 1-4\delta$, $8\theta_1+14\theta_2 \le 5-26\delta$, $16\theta_1+107\theta_2 \le \frac{1769}{90}-289\delta < \frac{41}{2}-\delta$.
  Boxing $q_1, q_2$ into $(Q_i, (1+\Delta)Q_i]$ decouples $Y_i^\pm \in [1.2 x, 1.95 x]$ with $|\lambda_i(q)| \le \tau_4(q) \le \tau(q)^4$.
- **Regime II ($\frac{11}{90}-3\delta < b \le \frac{7}{15}+\delta$)**: Partition $m \in (M_1, M_2] = M_A \sqcup M_B \sqcup M_C$ at $z = x^{10\delta}$:
  - **Case A ($M_A$: $\mathrm{sm}(m; z) \ge z$)**: Unique canonical prefix $m = d m'$ with $d/P^+(d) < z \le d$, $d \in [x^{10\delta}, x^{20\delta})$, $P^+(d) \le z$, $P^-(m') \ge P^+(d)$. Fix $r = P^+(d)$ exactly if $r \le (\log x)^4$; else box $r \in I_s = (Z_s, (1+\Delta)Z_s]$, replacing $P^-(m') \ge P^+(d)$ by $> Z_s$ (upper) and $> (1+\Delta)Z_s$ (lower). Difference has $r, r' \in I_s$ (including $r = r'$) with multiplicity $\le \tau(k_{I_s})$, bounded by $\ll \frac{L_0}{\varphi(L_0)} M_2 \frac{\Delta}{\log\log x} = o(1)$. Embed via Subcase 1 ($q_2 = d l_1 l_2$, $q_1 = p_0 m'$). Box annulus error $\ll \Delta (\log x) M_1 = (\log x)^{-1} M_1 = o(M_1)$ across $O((\log x)^{10})$ total boxes ($A=100$ absorbs all).
  - **Case B ($M_B$: $\mathrm{sm}(m; z) < z$ and $p_1 = P^-(m_{\mathrm{rough}}) \in (z, x^{11/90-3\delta}]$)**: Split off $p_1 > \min(x^{11/90-3\delta}, M_1/(\log x)^4)$ using Montgomery–Vaughan Brun–Titchmarsh ($O(\frac{\log\log x}{\log x})$ contribution). For remaining $p_1 \in J_s$, split $m = p_1 m'$ with $P^-(m'_{\mathrm{rough}}) \ge p_1$ replaced by $> P_s$ / $> (1+\Delta)P_s$; injective map $(p_1, m') \mapsto (p_1, p_2, k)$ gives $O(\frac{\Delta}{\delta \log x})$ error; annulus width $\ge (\log x)^2$ eliminates rounding error; embed via Subcases 1–3.
  - **Case C ($M_C$: $\mathrm{sm}(m; z) < z$ and $P^-(m_{\mathrm{rough}}) > x^{11/90-3\delta}$)**: Drop in lower bound; in upper bound apply Montgomery–Vaughan Brun–Titchmarsh ($\frac{2}{7/15} = \frac{30}{7} < 5$) plus uniform Selberg sieve at $z_{\mathrm{sieve}} = x^{0.03}$ on $Y_2 - Y_1 > 0.05 x^{11/90-13\delta} > x^{0.11}$, cancelling both $\frac{L_0}{\varphi(L_0)}$ and $\frac{\varphi(|a|)}{|a|}$ to give $O(\delta)$ relative error.

### Step C — Inclusion-Exclusion & Top Tail
- $|\mathcal{N}| \ge (1 - O(\delta))\frac{0.04 x^{2-2\theta}}{\log x} W_L$.
- $|\mathcal{N}_1|$ splits at $p_0 = x^{7/15-9\delta}$ (top tail further splits at $x^{7/15+\delta}/(\log x)^2$ so $M_2 - M_1 \gg (\log x)^2$ on the main tail), giving $|\mathcal{N}_1| \le (1 + O(\delta))\frac{0.04 x^{2-2\theta}}{\log x} W_L (\log(\frac{7/15}{\beta}) + o(1))$.
- Hence $|\mathcal{N}'|$ has leading coefficient $1 - 2\log(\frac{7/15}{\beta}) > 0 \iff \beta > \frac{7}{15\sqrt{e}}$.

### Step D — Repaired AGP Scaling for Carmichael Numbers (Corollaries 1.2a / 1.2b)
Fix $B \in \{0.4752, 0.4736\}$, $\beta \in (\frac{7}{15\sqrt{e}}, 0.283048)$, small $\varepsilon \in (0, 10^{-3})$, $\eta := \varepsilon/2$. Set
$$y := (\log\log x)^{\frac{1}{\beta+\eta}}, \qquad X := \exp\left(y^{\beta+2\eta}\right), \qquad t := \left\lfloor \frac{\log x}{\log X} \right\rfloor.$$
Check: $\log t \sim y^{\beta+\eta}$, so $\frac{\log n(G)}{\log t} \le (1+o(1))\frac{y^{-\eta}}{\beta} = o(1)$ (Davenport $n(G) \le \exp((1+o(1))y^\beta/\beta)$!), and $\frac{\log t}{\log X} \sim y^{-\eta} = o(1)$. Exclude $\le 1$ Landau–Page modulus $d_1 \le D_0 = \exp(c_1(\log X)^{3/4})$ by dropping one prime $q_{\mathrm{exc}}$ from $L = \prod_{y/2<q\le y,\, P^+(q-1)\le y^\beta,\, q\neq q_{\mathrm{exc}}} q$; eliminate exceptional moduli $u \in (D, 2D]$ on $[D_0, X^B]$ from $r_0$-prime squarefree divisors $\mathcal{D}$ via Gallagher's log-free zero-density ($D^{4c_2(\log X)^{-3/4}} \ll D^{0.01}$ vs $D^{-(1-\beta-2\varepsilon)}$); filter $((p-1)/d, L)=1$ via Brun–Titchmarsh $\sum_{r\mid L}\pi(X;dr,1)$; pick pigeonhole $k_0$ with $(k_0, L)=1$; apply AGP Prop 1.2 $\binom{r}{t}/\binom{r}{n(G)}$ with $|S| > t - n(G) \ge t/2 \ge 3$ to yield $C(x) \ge x^{B(1-\beta-3\varepsilon)}$.

---

## 5. Specific Attack Checklist for the Receiving AI

Please verify EVERY item below independently and cite line numbers or equations in `main.tex`:
1. Does `arXiv:2611.29075v1` `thm:main` truly allow $(q_1, q_2) > 1$, $\mu^2(q_1 q_2) = 0$, and $Y \in \{Y_1^\pm, Y_2^\pm\}$ varying across boxes with uniform $O_{a,\delta}(x/(\log x)^{100})$ error?
2. Is $m \leftrightarrow n$ symmetry in $\mathcal{N}$ exact even though $(n, a) = 1$ is omitted from $\mathcal{N}$'s definition?
3. Are the Case A canonical uniqueness ($\lambda_2(q_2) \le \tau_4(q_2)$), repeated primes $r^2 \mid m$, and multiplicity $\tau(k_{I_s})$ airtight?
4. Does the Case B split at $M_1/(\log x)^4$ and Case C Selberg sieve ($z_{\mathrm{sieve}} = x^{0.03}$) work uniformly in Regime II for both $\mathcal{P}_0 = \{1\}$ and $\mathcal{P}_0 \neq \{1\}$?
5. Is the Top Tail split at $x^{7/15+\delta}/(\log x)^2$ airtight where $M_2(p_0) - M_1(p_0) < 1$?
6. Does Nair–Tenenbaum (1998) apply to $\sum_{x<p\le 2x} \tau_4(p-a)^2$ cleanly with $C = 16$?
7. In the repaired AGP scaling $(y, X, t)$, verify all three exponents ($n(G) = o(t)$, Gallagher elimination $\sum_{D\ge D_0} D^{0.01-(1-\beta-2\varepsilon)} = o(1)$, and $dr \le X^{B+o(1)}$ vs `2308.04458v8` Thm 7 / Harman 2008).
8. Check Proposition 2.1 (`K1/K2` barrier past $8/15$): is there ANY loophole in `2611.29075` Section 7 or Buchstab that allows $\theta > 8/15$ without a new `TripleDivisor` estimate?

**Expected Output Format**:
1. Overall Verdict (`PUBLISHABLE_AS_IS` / `NEEDS_MINOR_FIXES` / `MAJOR_GAP` / `FATAL_FLAW`)
2. Item-by-item table (`PASS / MINOR / MAJOR / FATAL`) for Checks 1–8
3. Exact mathematical corrections or tightened bounds for anything marked below `PASS`.
