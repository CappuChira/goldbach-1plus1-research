# 文献调研报告：二元哥德巴赫 1+1、奇偶性障碍、Buchstab 转换、显式验算

> 调研时间：2026-11-29 · 调研者：job_hub_collect_index_att_1（子任务：文献调研）
> **本报告所有 arXiv ID / 标题 / 作者 / 日期 / 摘要均经 `arxiv.org/abs/<id>` 或 arXiv API 直接抓取核验**，
> 除非在文末"方法说明"中明确标为来自二手报道。
> 状态标记：**[REF]** 已发表/同行评审 · **[PRE]** 预印本 · **[COND]** 条件性 · **[UNVERIFIED]** 未获社区接受 · **[WITHDRAWN]** 已撤回

---

## 0. 头条结论

> **二元哥德巴赫 1+1 仍然开放。** 没有任何被接受的证明。
> 2026 年唯一一篇显眼的 arXiv 1+1 证明宣称（**arXiv:2611.09007**）在**两周内被作者自行撤回**。

当前最强的**无条件**结果仍是：
- **(a)** 陈氏 1+2（充分大偶数）；
- **(b)** 例外集上界 —— 最好的**无条件、有效**指数是 **Pintz 2018 的 $E(X)<X^{0.72}$**；
- **(c)** 计算验证至 **$4\times10^{18}$**（Oliveira e Silva–Herzog–Pardi 2014）。

---

## 1. 例外集 $E(X)=\#\{$偶数 $n\le X: n\ne p+q\}$

| # | 工作 | 状态 | 对 1+1 的意义 |
|---|---|---|---|
| 1 | van der Corput / Čudakov / Estermann (1937–38)，$E(X)\ll_A X(\log X)^{-A}$ | [REF] | 圆法"几乎所有"结果的起点 |
| 2 | **Montgomery–Vaughan**, "The exceptional set **in** Goldbach's problem," *Acta Arith.* 27 (1975) 353–370. DOI [10.4064/aa-27-1-353-370](https://doi.org/10.4064/aa-27-1-353-370) | [REF] | **首个真正的幂节省** $E(X)\ll X^{1-\delta}$；后续所有论文的模板 |
| 3 | **Pintz**, arXiv:[1804.09084](https://arxiv.org/abs/1804.09084) (2018) | [PRE] | **$E(X)<X^{0.72}$**（$\delta=0.28$）—— 长期保持的最好**无条件、有效**指数；靠保留 L-函数零点贡献的显式主弧公式 |
| 4 | **Zhao Genheng**, arXiv:[2511.05631](https://arxiv.org/abs/2511.05631) (2025-11-07; v2 2026-01-23) | [PRE] | 宣称 **$E(X)=O(X^{7/10})$**，无效（ineffective）。**未评审，视为未确认** |
| 5 | **Bhowmik–Grimmelt**, arXiv:[2607.27282](https://arxiv.org/abs/2607.27282) (v1 2026-07-29, v2 08-13)；*Analysis Mathematica* 待刊，DOI [10.1007/s10476-026-00191-z](https://doi.org/10.1007/s10476-026-00191-z)；献给 Pintz 75 岁 | [REF]/[PRE] | ⭐ **例外集问题的最佳综述**。含：(i) 推广 Pintz 的**完全显式主弧公式**；(ii) **稀疏版 HL 猜想 ⟹ 无 Siegel 零点**；(iii) 零点实部 $\le\Theta<3/4$ 时 $E(X)\ll_\varepsilon X^{2\Theta-1/2+\varepsilon}$。**本地 3 条开放缺口的 source** |
| 6 | **Pintz–Althöfer**, arXiv:[2610.15559](https://arxiv.org/abs/2610.15559) (2026-10-11) | **[COND]/[UNVERIFIED-input]** | **$E(X)\ll_\varepsilon X^{7/12+\varepsilon}$**，但**条件于所有 Dirichlet L-函数有固定零点自由半平面 $\operatorname{Re}s>\theta_0$** —— 该输入取自 OpenAI **未验证**的准黎曼猜想（见 §6）。另给 $E(X)\ll_{\theta,\varepsilon}X^{g(\theta)+\varepsilon}$，$g(\theta)=\theta(5-4\theta)/(2(2-\theta))$。**不要把 7/12 当作已证** |
| 7 | **Li Huixi–Liu Zhixin**, arXiv:[2610.26756](https://arxiv.org/abs/2610.26756) (2026-10-19) | [COND]/[PRE] | 准 RH（$\Theta<11/12$）下 **$E_\pm(N)\ll_\Theta N^{1/2}(\log N)^{100}$**（和与差两侧）。目前最锐的条件性陈述 |
| 8 | **Althöfer–Chen–Perelli–Pintz**, arXiv:[2611.09386](https://arxiv.org/abs/2611.09386) (2026-11-06) | [PRE] | 多项式值 $2\varphi(n)$ 上的哥德巴赫；例外指数 1/2 (deg 2)、5/8 (deg 3)、3/4 (deg 4)、$1-1/(k+1)$ ($k>4$)。**新工具方向**：素数四次矩 + 多项式序列均值 |
| 9 | **OpenAI 准黎曼猜想**（`openai/math` family 003） | **[UNVERIFIED]** | 见 §6 —— **本报告最重要的警示** |
| 10 | **Perelli–Pintz**, arXiv:[2610.29470](https://arxiv.org/abs/2610.29470) (2026-10-21) | [PRE] | 平方集内（$n=2m^2$）例外数 $\ll X^{19/24+o(1)}$ |
| 11 | **Matomäki–Merikoski**, *IMRN* 2023 no. 23, 20337–20384. DOI [10.1093/imrn/rnad069](https://doi.org/10.1093/imrn/rnad069) | [REF] | **Cor 1.2：单个偶数处的弱渐近哥德巴赫 ⟹ 无 Siegel 零点**（改进 FGIS 需要多个 $n$）。且 Siegel 零点会使哥德巴赫主项**翻倍** |
| 12 | **Friedlander–Goldston–Iwaniec–Suriajaya**, *J. Number Theory* 233 (2022) 78–86 | [REF] | #11 的前身 |
| 13 | **Friedlander–Iwaniec**, "Exceptional zeros, sieve parity, Goldbach," *Essential Number Theory* 1 (2023). DOI [10.2140/ENT.2022.1.13](https://doi.org/10.2140/ENT.2022.1.13) | [REF] | ⭐ 直接把**例外零点 ↔ 奇偶性现象 ↔ 哥德巴赫**三者连起来。**本库的必读概念参考** |
| 14 | **Huang Jing-Jing–Li Huixi**, arXiv:[2005.03811](https://arxiv.org/abs/2005.03811) | [REF]/[COND] | ⭐ **已知最干净的 1+1 条件性路线**：**EH + Möbius 扭 EH（两者分布水平之和 > 1）⟹ 充分大偶数的二元哥德巴赫**。推广 Pan (1982)。平行的孪生素数结果：Murty–Vatwani (2017) |
| 15 | **Chirre–Hagen**, arXiv:[2512.23534](https://arxiv.org/abs/2512.23534) (2025-12-29)；*Res. Number Theory* 12 (2026) art. 82 | [REF]/[COND] | RH 下 $(x, x+123\log^2 x]$ 内有哥德巴赫数，$\forall x\ge2$；比 Cully-Hugill–Dudek 的 9696 紧约 80× |
| 16 | **Cully-Hugill–Dudek**, arXiv:[2206.00433](https://arxiv.org/abs/2206.00433)；*J. Aust. Math. Soc.* 117 (2024) 1–15 | [REF]/[COND] | 首个显式 Montgomery–Vaughan 短区间结果（RH 下常数 9696） |
| 17 | **Harm**, arXiv:[2605.19566](https://arxiv.org/abs/2605.19566) (2026-05-19) | [PRE] | 带受限素数的三元哥德巴赫：无条件 $U=N^{4/49}e^{(\log N)^{2/3+\varepsilon}}$；GRH 下 $U=(\log N)^{4+\varepsilon}$ |
| 18 | **Akeno**, arXiv:[2606.29559](https://arxiv.org/abs/2606.29559) (2026-06-28) | [PRE] | 对**几乎所有**偶数 $N$，哥德巴赫素数集 $P\cap(N-P)$ 的**分布水平为 1/6**；给出 $N=p_1+p_2$ 且 $p_1-p_2+1\in P_4$。"哥德巴赫侧的 Bombieri–Vinogradov" |
| 19 | **Akeno**, arXiv:[2508.02769](https://arxiv.org/abs/2508.02769) (v3 2025-11-30) | [PRE] | Bombieri–Davenport vs Maynard–Tao 正面对比；对几乎所有偶数 $N$，最小间隙 ≤ 0.765×平均间隙 |
| 20 | **Grimmelt–Teräväinen**, arXiv:[2508.16400](https://arxiv.org/abs/2508.16400) (v2 2026-07-29) | [PRE] | $n\equiv4\pmod 6$ 几乎都是**两个陈素数之和**（幂节省例外集）。用高效筛构造陈素数的非负 Cramér 型模型 |
| 21 | **Gou–Wang–Xu**, arXiv:[2611.18825](https://arxiv.org/abs/2611.18825) (2026-11-13) | [PRE]/[COND] | Ratios 猜想下**四个 Landau 问题**的幂节省渐近；另给**无条件**的充分大固定奇数函数域上的哥德巴赫与素数对渐近 |

---

## 2. 分布水平机制（喂给 1+1 的输入）

| # | 工作 | 状态 | 关键数字 |
|---|---|---|---|
| 22 | **Lichtman**, arXiv:[2309.08522](https://arxiv.org/abs/2309.08522) (2023)，附录与 Drappeau 合作 | [PRE] | **分布水平 66/107 ≈ 0.617**（三重良可分解权），超过 Maynard 的 3/5；Selberg 特征值猜想下 5/8。**首次在哥德巴赫中用到超过平方根障碍的水平** |
| 23 | **Pascadi**, arXiv:[2505.00653](https://arxiv.org/abs/2505.00653) (v2 2025-06-29) | [PRE] | **无条件 5/8 − o(1)**（素数与光滑数），去掉对 Selberg 特征值猜想的依赖。**当前陈氏型常数的记录输入** |
| 24 | **Maynard**, arXiv:[2006.06572](https://arxiv.org/abs/2006.06572)，*Memoirs AMS* 305 (2025) no. 1539 | [REF] | 固定剩余类水平 3/5 |
| 25 | **Maynard**, arXiv:[2006.07088](https://arxiv.org/abs/2006.07088)，*Memoirs AMS* 306 (2025) no. 1543 | [REF] | 三重良可分解 $x^{3/5-\varepsilon}$；良可分解线性筛权 $x^{7/12-\varepsilon}$ |
| 26 | **Guth–Maynard**, arXiv:[2405.20552](https://arxiv.org/abs/2405.20552)；***Annals of Math.* 203 (2026) no. 2, 623–675** | [REF] | ⭐ **约 50 年来对 Ingham/Huxley 零点密度的首次改进**：$N(\sigma,T)\ll T^{30(1-\sigma)/13+o(1)}$；短区间素数 $y\ge x^{17/30+\varepsilon}$。**所有现代哥德巴赫/例外集工作都走这条路** |
| 27 | **Chen–Gupta–Li**, arXiv:[2507.08296](https://arxiv.org/abs/2507.08296) (v2 2026-07-27) | [PRE] | $\sum_{\chi\bmod q}N(\sigma,T,\chi)\ll(qT)^{7(1-\sigma)/3+\varepsilon}$，取代 Huxley 的 12/5。**带特征的 Guth–Maynard** —— 可用于 AP 素数 |
| 28 | **Maynard–Pandey–Radziwiłł**, arXiv:[2608.14777](https://arxiv.org/abs/2608.14777) (2026-08-14) | [PRE] | $\lvert\sum_{n<N}\Lambda(n)e(n\alpha)\rvert\le N^{o(1)}(N/B^{1/2}+N^{19/24})$，取代 Vinogradov 1937 的 $N^{4/5}$。**Pintz–Althöfer 的劣弧输入** |
| 29 | **Runbo Li**, arXiv:[2308.04458](https://arxiv.org/abs/2308.04458) (v8 2025-10-16) | [PRE] | **$[x-x^{0.52},x]$ 内有素数** —— 24 年来首次改进 Baker–Harman–Pintz 的 0.525；并补全了 Harman 筛的数值细节 |
| 30 | **Runbo Li**, arXiv:[2610.18923](https://arxiv.org/abs/2610.18923) (2026-10) | [PRE] | 用 Guth–Maynard / Chen–Gupta–Li 大值改进 BHP 三线性 |
| 31 | **Yang Zhiyuan**, arXiv:[2608.13299](https://arxiv.org/abs/2608.13299) (v2 2026-09-03) | [PRE] | 分布水平 $x^{5/8-o(1)}$（经 Pascadi）；Ding–Wang 常数 7/2 → 16/5 |
| 32 | **Turnage-Butterbaugh**, arXiv:[2607.04632](https://arxiv.org/abs/2607.04632) | [PRE]（综述） | JMM Current Events Bulletin 配套；理解 Guth–Maynard 影响的最佳导览 |

---

## 3. 奇偶性障碍（**本项目的核心约束**）

| # | 工作 | 状态 | 要点 |
|---|---|---|---|
| 33 | **Selberg**（1949 Trondheim 斯堪的纳维亚大会，1952 发表） | [REF] | **筛法停在 1+2 的结构性原因。** 筛权无法区分 $\Omega(n)$ 奇偶；Selberg 的例子：Brun/Selberg 筛对"偶-$\Omega$"集合（**空集**）与 $(x^{1/2},x]$ 中的素数**都**给出 $\ge(2+o(1))x/\log x$。$k$-tuple 上界差一个 $\ge2^{k-1}$ 的因子 |
| 34 | **Tao**, "Open question: The parity problem in sieve theory"（2007-06-05 博客） | [综述] | 非正式的标准参考 |
| 35 | **Ford–Maynard**, arXiv:[2407.14368](https://arxiv.org/abs/2407.14368) (2024-07-19)，107 页 | [PRE] | ⭐ **现代奇偶性问题的定论**。一个**一次性消耗全部 Type I + Type II 信息**的非迭代筛；**精确确定**哪些 Type I/II 范围能迫使 $\sum_p a_p$ 有渐近；证明**相当宽的 Type II 范围总是必要的**；最优界**跳跃式不连续**；构造性反例证明这些界不可改进。**任何 1+1 提案都必须先过这道关** |
| 36 | **Friedlander–Iwaniec**, "Asymptotic sieve for primes," *Annals* 148 (1998) 1041–1065 | [REF] | 引入**奇偶性敏感 / 渐近筛** —— 注入 Type II（双线性）信息以战胜奇偶性的**范本** |
| 37 | **Lichtman**, arXiv:[2611.28392](https://arxiv.org/abs/2611.28392) (2026-11-20) | [PRE] | $\sum_{n\le x}\mu(n)\mu(n+1)\ll_\varepsilon x/(\log x)^{1-\varepsilon}$；$\sum_{p\le x}\mu(p+2)\ll\pi(x)/(\log x)^{1/2-\varepsilon}$。**直接攻击 Huang–Li 路线（#14）所需的 Möbius/Λ 相关输入** |
| 38 | **Cantarini**, arXiv:[2607.09110](https://arxiv.org/abs/2607.09110) (2026-07-10) | [PRE] | 正是 #14 所需的 Möbius 扭 EH 方向的进展 |
| 39 | **Tian Caolin**, arXiv:[2611.29521](https://arxiv.org/abs/2611.29521)；与 **Yang Chenxi**, arXiv:[2611.10499](https://arxiv.org/abs/2611.10499) | [PRE] | 随机乘法函数的哥德巴赫型问题 —— 隔离"证明必须克服什么"的标准手法 |

---

## 4. 1+1 的宣称证明（**全部未验证或已撤回**）

| # | 工作 | 状态 | 判定 |
|---|---|---|---|
| 40 | **Qazaqzeh–Rawashdeh**, arXiv:[2611.09007](https://arxiv.org/abs/2611.09007) (v1 2026-11-06, v2 11-21) | **[WITHDRAWN]** | 宣称每个偶数 >4 是两个奇素数之和（$O(n/\ln^2n)$ 有序对界）。**作者自行撤回**："A couple of flaws have been identified, and we hope they can be fixed in the near future." v2 无 PDF。**2026 年唯一显眼的 arXiv 1+1 宣称，已死** |
| 41 | **South**, arXiv:[2206.01179](https://arxiv.org/abs/2206.01179) (v12–v15，至 2026-08) | [UNVERIFIED] | p-adic / Hensel / Catalan 路线；早期版本还宣称 Polignac。15+ 个版本，从未评审 |
| 42 | **Watanabe**, arXiv:[1811.02415](https://arxiv.org/abs/1811.02415) (v7, 2025-08) | [UNVERIFIED] | 启发式素数对计数 + $n>622$ 的误差分析 |
| 43 | **Mohammadi–Kolahdouz**, arXiv:[1909.13230](https://arxiv.org/abs/1909.13230) | [UNVERIFIED] | 半连续模型 |
| 44 | **Yin ZhengRong**, Zenodo [19587882](https://zenodo.org/records/19587882) / arXiv:2604.00102 | [UNVERIFIED] | 加法对称性守恒 + 对称筛 |
| 45 | 多条 Zenodo-only 记录（"Spectral–Entropy Framework v3.8" [18721172](https://zenodo.org/records/18721172)；"Goldbach Flow Program v3.4b" [17836952](https://zenodo.org/records/17836952)；"Guard Watch Proof" [19683445](https://zenodo.org/records/19683445)；"exponent 11/20" [23396431](https://zenodo.org/records/23396431)） | [UNVERIFIED] | 自出版、无评审、无专家跟进。**明确标注：均不构成 1+1 的证明** |
| 46 | **Li Jiamin–Liu Jianya**, arXiv:[2606.05224](https://arxiv.org/abs/2606.05224) (v1 2026-06-01, v2 08-08)，66 页 | [UNVERIFIED]/[PRE] | 定义命题 (1+a)：$N=p+rq$，$r\in\{1,\text{素数}\}$，$r\le q^{a-1}$；$a=1$ 即 1+1，$a=2$ 即陈氏。宣称**无条件 (1+1.9)** 与 EH 下 (1+1.4)。**若成立将取代陈氏定理 —— 这是一个未评审预印本上的极大宣称，视为未确认** |

---

## 5. 陈氏定理与现代精化

### 5.1 定理与常数阶梯

| # | 工作 | 状态 | 要点 |
|---|---|---|---|
| 47 | **Chen Jingrun**, *Scientia Sinica* 16 (1973) 157–176（1966 *Kexue Tongbao* 预告；Part II *Sci. Sinica* 21 (1978) 421–430） | [REF] | **1+2 定理**。同时证明孪生素数类似。常数 0.67。引入**陈氏转换原理**与**陈氏双重筛** |
| 48 | **Jurkat–Richert**, *Acta Arith.* 11 (1965) 217–240 | [REF] | **Jurkat–Richert 线性筛** —— 维数 1 的最优界，显式误差 $O((\log\log y)^{3/4}/(\log y)^{1/4})$ |
| 49 | **Halberstam–Richert**, *Sieve Methods*, LMS Monographs 4 (1974)（Dover 2011 重印） | [REF]（书） | Ch.7 组合恒等式、**Ch.8 线性筛**、**Ch.11 陈氏定理**。常数 0.689 |
| 50 | **Ross**, *J. London Math. Soc.* (2) 10 (1975) 500–506 | [REF] | 陈氏证明的标准简化 |
| 51 | **Wu Jie**, arXiv:[0705.1652](https://arxiv.org/abs/0705.1652)，*Acta Arith.* 114 (2004) 215–273 | [REF] | 命名并发展**陈氏双重筛**；上界 7.8342Θ(N) → 7.8209Θ(N)；下界 0.836 |
| 52 | **Wu Jie**, arXiv:[0709.3764](https://arxiv.org/abs/0709.3764) (2007-09-24) | [REF] | **$D_{1,2}(N)>0.899\,\Theta(N)$ —— 评审结果中的记录** |
| — | **常数阶梯** | — | 0.67 (Chen 1973) → 0.689 (Halberstam–Richert) → 0.7544 → 0.81 (Chen) → 0.8285 (Cai–Lu) → 0.836 (Wu) → 0.867 (Cai) → **0.899 (Wu 2007)**。Chen 曾宣布 0.9 但从未发表 |
| 53 | **Runbo Li**, arXiv:[2405.05727](https://arxiv.org/abs/2405.05727) (v4 2025-05-31) | **[PRE]** | 宣称 **$D_{1,2}(N)\ge1.9728\cdot C(N)N/(\log N)^2$** —— 逼近 HL 猜想的 2（早期版本 1.253 → 1.733）。用加权筛 + 陈氏转换 + Buchstab 恒等式 + 双重筛 + Harman 筛 + Lichtman/Pascadi 分布水平。**未评审** |
| 54 | **Liu Zihao**, arXiv:[2203.07871](https://arxiv.org/abs/2203.07871) (2022) | [PRE] | 修补 Pan–Ding–Wang 简化的漏洞；陈氏关键引理 $W(N)\ge2.6408\,\mathfrak{S}(N)N/\log^2N$ |
| 55 | **Iwaniec**, "The half dimensional sieve," *Acta Arith.* 29 (1976) 69–95 | [REF] | **$\kappa=1/2$（半维/β）筛**，对维数 1/2 最优 |
| 56 | **Friedlander–Iwaniec**, *Opera de Cribro*, AMS Colloquium 57 (2010) | [REF]（书） | **现代筛法参考书**。Ch.11 β-筛（§11.1 Buchstab 迭代、§11.5 与 Buchstab/Dickman 函数的联系）、Ch.12 线性筛、Ch.15、**Ch.16 渐近筛与奇偶性原理**、Ch.17 组合恒等式、Ch.25 殆素数筛。2017 AMS Doob 奖 |
| 57 | **Diamond–Halberstam**, *A Higher-Dimensional Sieve Method*, Cambridge Tracts 177 (2008) | [REF]（书） | 把 Jurkat–Richert 推广到 $\kappa>1$ |
| 58 | **Runbo Li**, arXiv:[2504.07974](https://arxiv.org/abs/2504.07974) (2025-03-26) | [PRE] | 见 §6 —— **新的 Buchstab 迭代规则** |

### 5.2 显式 / 计算型 1+2 与"全范围 1+k"

| # | 工作 | 状态 | 要点 |
|---|---|---|---|
| 59 | **Yamada**, arXiv:[1511.03409](https://arxiv.org/abs/1511.03409) | **[UNVERIFIED]/有争议** | 宣称每个偶数 $N>\exp\exp 36\approx1.7\times10^{1872344071119343}$ 是 $p+P_2$。**证明已知有错误**（见 #60） |
| 60 | **Bordignon–Johnston–Starichkova**, arXiv:[2207.09452](https://arxiv.org/abs/2207.09452) (v6 2025-06-25)；*Int. J. Number Theory* 21 (2025) 2497–2572. DOI [10.1142/S1793042125501192](https://doi.org/10.1142/S1793042125501192) | [REF] | ⭐ **首个完整的显式陈氏定理**：每个偶数 $N>\mathbf{\exp\exp 32.7}$ 是 $p+P_2$，$\pi_2(N)>2\times10^{-4}U_NN/\log^2N$。Cor 4：素因子可取**互异**。**Thm 5：每个偶数 $N\ge4$ 是素数加至多 $e^{29.3}$ 个素数之积**（"全范围 1+k"，未优化）。**记录了 Yamada 的错误**：式 (87)(104) 漏 log log 项；所用显式线性筛无证明且与文献不一致 |
| 61 | **Bordignon–Starichkova**, arXiv:[2211.08844](https://arxiv.org/abs/2211.08844) (2022-11-16)；*Ramanujan J.* 64 (2024) 1213–1242. DOI [10.1007/s11139-024-00866-x](https://doi.org/10.1007/s11139-024-00866-x) | [REF]/[COND] | GRH 下每个偶数 $N>\mathbf{\exp\exp 14}$（已发表版）是 $p+P_2$。**显式线性筛是继续降低阈值的瓶颈** |
| 62 | **Johnston–Starichkova**, arXiv:[2208.01229](https://arxiv.org/abs/2208.01229)；*Acta Math. Hungar.* 177 (2025) 163–192 | [REF] | 每个偶数 $N\ge4$ 是素数加至多 **369**（最新 395）个素因子；**GRH 下 89（最新 31）** |
| 63 | **Pandey**, arXiv:[2608.02381](https://arxiv.org/abs/2608.02381) | [PRE] | 介于哥德巴赫与孪生素数之间的猜想；Romanov + Selberg 筛给正密度条件结果；验证至 $10^{14}$ |
| 64 | ⚠️ **关于 "Global 1+2"** | — | **未找到任何标题为或确立 "Global 1+2" 定理的论文。** 最接近的已核验结果是 #60 Thm 5（每个偶数 $N\ge4$ 是 $p+P_{e^{29.3}}$）。**任何对 "Global 1+2" 定理的引用都应标为未验证** —— 本地 `Our-Proof` 的 Zenodo 预印本确有其文（本次已抓取），但**文献界尚无独立确认** |
| 65 | **Helfgott**, arXiv:[1501.05438](https://arxiv.org/abs/1501.05438) (v2 2015-01-27)，317 页 | [REF]（广泛接受） | 三元哥德巴赫的首个完整证明。解析部分覆盖 $n\ge10^{27}$。蕴含每个偶数 $N\ge10$ 是 4 个素数之和。**注：书版发表史漫长（约 2015 被 Annals of Math. Studies 接收后撤回重写，至 2024 年中仍未付印）** |

---

## 6. Buchstab 恒等式 / Buchstab 转换

### 6.1 技术内容

**Buchstab 恒等式** —— 按存活元素的最小素因子分解筛函数的精确组合恒等式。粗数形式：

$$\Phi(x,y)=\Phi(x,z)+\sum_{y<p\le z}\Phi(x/p,p^-)$$

其中 $\Phi(x,y)=\#\{n\le x:\ n\text{ 的所有素因子}>y\}$。等价地，对 $\Psi(x,y)=\#\{n\le x: P^+(n)\le y\}$ 有
$\Psi(x,y)=\Psi(x,z)-\sum_{y<p\le z}\Psi(x/p,p)$（$z>y$）。

**Buchstab 函数 $\omega(u)$** —— 延迟微分方程的唯一连续解：

$$\omega(u)=\frac1u\ (1\le u\le2);\qquad (u\omega(u))'=\omega(u-1)\ (u\ge2)$$

满足 $\Phi(x,x^{1/u})\sim\omega(u)\cdot x/\log(x^{1/u})$；**$\omega(u)\to e^{-\gamma}\approx0.5615$** 很快且规则振荡；
$\lvert\omega(u)-e^{-\gamma}\rvert\le\rho(u-1)/u$（$\rho$ 为 Dickman）。
$[2,3]$ 上闭式 $\omega(u)=(1+\log(u-1))/u$，故 $\omega(3)=(1+\log2)/3\approx\mathbf{0.56438}$；$[3,4]$ 需二重对数。
$[2,\infty)$ 上全局最大为 $\omega(1+1/W(1))=W(1)\approx\mathbf{0.56714}$，在 $u\approx2.7632$。

**"转换"（陈氏转换原理 / 角色互换）** —— 1+2 问题中危险的子计数是 $P_3$ 集合：$N-p=p_1p_2p_3$。
把它重组为 $r=p_1p_2$、$s=p_3$，把计数问题转成关于**素数 $p\equiv N\pmod r$** 的问题 ——
即一个**上界**问题，而上界筛是"奇偶合法"的（只损失有界因子）。
**这正是下界筛得以绕过奇偶性障碍一个 2 的因子的技巧。**
它在中间素数的各范围上迭代，反复应用 Buchstab 恒等式逐次消去小素因子。

**陈氏 1978 年的第二项创新**（较少被提及）：利用 Buchstab 恒等式与双线性结构
在**线性筛余项内部**取得抵消 —— 这是 Iwaniec 与 Bombieri–Friedlander–Iwaniec
良可分解权技术的先声。陈氏方法还需要对序列 $\{p_1p_2p_3\}$ 的 Bombieri–Vinogradov 型均值定理。

### 6.2 可引用文献

| # | 文献 | 状态 | 用途 |
|---|---|---|---|
| 66 | **Buchstab**, "Asymptotische Abschätzung einer allgemeinen zahlentheoretischen Funktion," *Mat. Sb.* 2(44) (1937) no. 6, 1239–1246 | [REF] | 同时引入恒等式与 $\omega(u)$ 的原始论文 |
| 67 | **Jurkat–Richert** (1965) 式 (5.13) | [REF] | Buchstab 恒等式的现代筛函数形式 |
| 68 | **Halberstam–Richert** (1974) Ch.7 p.204、Ch.8 pp.223–240 | [REF] | 标准教科书陈述 |
| 69 | **Friedlander–Iwaniec**, *Opera de Cribro* Ch.11 §11.1/§11.5/§11.6、Ch.17、App.B | [REF] | **Buchstab 迭代与 β-筛最完整的现代处理** |
| 70 | **Tenenbaum**, *Introduction to Analytic and Probabilistic Number Theory* Ch.III.6 | [REF]（书） | Thm III.6.7（$\hat\omega(s)=e^{J(s)}-1$）；Cor III.6.5（$\omega(u)=e^{-\gamma}+O(u^{-u/2})$）；III.6.2（一致 $\Phi(x,y)$） |
| 71 | **Moree**, "A generalization of the Buchstab equation," *Manuscripta Math.* 102 (2000) 241–254 | [REF] | 推广到 $\Psi_f(x,y)=\sum_{n\le x,P(n)\le y}f(n)$；Hildebrand 恒等式 |
| 72 | **Cheer–Goldston**, *Math. Comp.* 55 (1990) 129–141 | [REF] | $\omega(u)-e^{-\gamma}$ 数值极值 —— **数值的标准参考** |
| 73 | **de Bruijn** (1950/51) | [REF] | 用 $\omega$ 逼近 $\Phi$ 的原始工作 |
| 74 | **Hildebrand**, "Buchstab function," *Encyclopedia of Mathematics*（EMS） | [REF] | 权威短条目 |
| 75 | **Weingartner**, arXiv:[2607.21883](https://arxiv.org/abs/2607.21883) (v2 2026-07-28) | [PRE] | ⭐ **不数值求解 DDE 的 $\omega(u)$ 显式可计算上下界** —— 对任何显式陈氏型计算直接有用 |
| 76 | **Runbo Li**, arXiv:[2504.07974](https://arxiv.org/abs/2504.07974) (2025-03-26) | [PRE] | ⭐ **筛函数 $S(\mathcal{A},z)$ 的新迭代规则**，精化 Brady (2017 博士论文)。例：$S(\mathcal{A},z)\le S(\mathcal{A},w)-\frac23\sum_{w\le p_1<z}S(\mathcal{A}_{p_1},w)+\frac13\sum_{w\le p_2<p_1<z}S(\mathcal{A}_{p_1p_2},w)$，证明用 $1-\frac23n+\frac13\binom{n}{2}=(1-\frac n2)(1-\frac n3)$。另给 $\kappa>1$ 的更锐 $F_\kappa(s),f_\kappa(s)$。**这是次目标"发明新组合恒等式"最该看的工具** |
| 77 | Wikipedia "Buchstab function" | [综述] | 仅供定位，不作引用 |
| 78 | **Friedlander–Iwaniec**, arXiv:[2109.02851](https://arxiv.org/abs/2109.02851) | [PRE] | 明确同时点名并组合**转换原理（Chen）**与 **Buchstab 恒等式**的现代论文；很好的实例 |

---

## 7. 显式数值验证

| # | 工作 | 状态 | 界 |
|---|---|---|---|
| 79 | **Oliveira e Silva–Herzog–Pardi**, *Math. Comp.* 83 (2014) no. 288, 2033–2060. DOI [10.1090/S0025-5718-2013-02787-1](https://doi.org/10.1090/S0025-5718-2013-02787-1) | [REF] | ⭐ **每个偶数 $n\le\mathbf{4\times10^{18}}$ 是两个素数之和 —— 现行同行评审记录。** 2012-04 达成；复核至 $4\times10^{17}$；约 770 单核 CPU-年。经 Ramaré–Saouter 蕴含奇数哥德巴赫至 **$8.37\times10^{26}$** |
| 80 | **Helfgott–Platt**, *Experimental Mathematics* 22 (2013) 406–409 | [REF] | 三元哥德巴赫至 $8.875\times10^{30}$ 的有限部分 |
| 81 | Oliveira e Silva [bib/4.12](http://sweet.ua.pt/tos/bib/4.12.html) | [REF] | 作者自己的文献记录页 |
| 82 | **Gridbach**（gridbach.com，2025-04 发布的浏览器/WASM 志愿网格） | [UNVERIFIED] | 宣称扩展到 $\approx\mathbf{4.00051\times10^{18}}$。未经评审 |
| 83 | **"Goldbach-engine"**, Zenodo [10.5281/zenodo.23082138](https://doi.org/10.5281/zenodo.23082138) (2026-10)，P. S. Antony Raj | [UNVERIFIED] | 宣称 $[4\times10^{18},\,4.003\times10^{18})$ 全部验证（$1.5\times10^{15}$ 个整数，零例外），合计 **$4.003\times10^{18}$**；每个数由 ≥2 个独立程序检查并附最小分拆见证、检查点、SHA-256。**目前最可信的越界宣称，但自出版、未评审** |
| 84 | **Hu Nanfang**, Zenodo [21890253](https://doi.org/10.5281/zenodo.21890253) (2026-08) | [UNVERIFIED] | 4-GPU 工作站上推进 $[4\times10^{18},\,4.5\times10^{18})$；位图移位合取筛（不做素性测试），~$3\times10^{10}$ 整数/秒（约 96 核年等效）。存稿时完成 2.7%；预计 **2027-02** |
| 85 | **Llorente-Saguer**, arXiv:[2603.07850](https://arxiv.org/abs/2603.07850) (v2 2026-09)；配套 arXiv:[2603.02621](https://arxiv.org/abs/2603.02621) | [PRE] | ⚠️ **警示案例**：v1 宣称 $1.84\times10^{19}$；**v2 在修正两处并发缺陷后撤回四 GPU 结果**，并明确不再宣称新前沿。实际范围（~$10^{13}$）在既有记录之内 |

> **§7 结论**：同行评审前沿仍精确为 **$4\times10^{18}$**。三个 2026 年的独立努力在往前推，
> 最可信的到 $4.003\times10^{18}$；$4.5\times10^{18}$ 目标预计 2027 年初。
> **但 $4\times10^{18}$ 与最小显式陈氏阈值 $\exp\exp 32.7$（约 $7\times10^{13}$ 位数字）之间的鸿沟在计算上不可跨越**
> —— **"有限验证 + 显式定理"的 1+1 路线在可预见的未来不可行。**

---

## 8. 2025–2026 值得注意的 arXiv 预印本

来源：arXiv API（`all:"Goldbach"`、`abs:"sieve"`、`abs:"circle method"`，限 math.NT，按提交日降序）
与 `arxiv.org/list/math.NT/recent`。
**注**：2026-11-26/25 的 recent 列表（207 条中的前 50 条）**没有**任何关于哥德巴赫、圆法、筛法、
AP 素数或奇偶性的条目 —— 相关内容都在年内更早。

### 8.1 哥德巴赫专项（按相关度）

| arXiv ID | 标题 | 作者 | 日期 |
|---|---|---|---|
| [2611.09386](https://arxiv.org/abs/2611.09386) | The exceptional set of Goldbach numbers among polynomial values | Althöfer, Chen, Perelli, Pintz | 2026-11-06 |
| [2610.15559](https://arxiv.org/abs/2610.15559) | The Goldbach exceptional set: an exponent 7/12 and conditional refinement | Pintz, Althöfer | 2026-10-11 |
| [2610.26756](https://arxiv.org/abs/2610.26756) | Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes | H. Li, Z. Liu | 2026-10-19 |
| [2610.29470](https://arxiv.org/abs/2610.29470) | The exceptional set of Goldbach numbers within the set of squares | Perelli, Pintz | 2026-10-21 |
| [2607.27282](https://arxiv.org/abs/2607.27282) | The exceptional set of the Goldbach problem（综述） | Bhowmik, Grimmelt | 2026-07-29 |
| [2606.29559](https://arxiv.org/abs/2606.29559) | On the level of distribution of Goldbach primes and its applications | Akeno | 2026-06-28 |
| [2606.05224](https://arxiv.org/abs/2606.05224) | Theorem (1+1.9) on the Goldbach Conjecture | J. Li, J. Liu | 2026-06-01 |
| [2605.19566](https://arxiv.org/abs/2605.19566) | On the Goldbach problem with restricted primes | Harm | 2026-05-19 |
| [2605.17825](https://arxiv.org/abs/2605.17825) | An update on the Linnik–Goldbach problem | Johnston, Trudgian | 2026-05-18 |
| [2608.02381](https://arxiv.org/abs/2608.02381) | An intermediate conjecture between Goldbach and Dubner | Pandey | 2026-08-03 |
| [2511.05631](https://arxiv.org/abs/2511.05631) | The exceptional set of Goldbach problem and Linnik's constant | Zhao | 2025-11-07 |
| [2512.23534](https://arxiv.org/abs/2512.23534) | On Goldbach numbers in short intervals | Chirre, Hagen | 2025-12-29 |
| [2508.16400](https://arxiv.org/abs/2508.16400) | The Exceptional Set in Goldbach's Problem with two Chen Primes | Grimmelt, Teräväinen | 2025-08-22 |
| [2508.02769](https://arxiv.org/abs/2508.02769) | Small gaps between Goldbach primes | Akeno | 2025-08-04 |
| [2611.18825](https://arxiv.org/abs/2611.18825) | Landau's problems through ratios of L-functions | Gou, Wang, Xu | 2026-11-13 |
| **[2610.15784](https://arxiv.org/abs/2610.15784)** | **6 powers of 2 in the Linnik–Goldbach problem** | H. Li, Z. Liu | 2026-10-11 |
| [2605.14369](https://arxiv.org/abs/2605.14369) | A density version of quaternary Goldbach problem | Hu, Gao | 2026-05-14 |
| [2505.09648](https://arxiv.org/abs/2505.09648) | Density ternary Goldbach for primes in a fixed residue class | Alsetri | 2025-05-13 |
| [2605.21876](https://arxiv.org/abs/2605.21876) | The reverse Goldbach problem and a refined Zsiflaw–Legeis theorem | Harm, Johnston | 2026-05-21 |
| [2508.12139](https://arxiv.org/abs/2508.12139) | Additive Problems with Primes from a Thin Bohr Set | Jain | 2025-08-16 |
| [2611.29521](https://arxiv.org/abs/2611.29521) | A Goldbach-Type Problem for Random Multiplicative Functions | Tian | 2026-11-22 |
| [2611.10499](https://arxiv.org/abs/2611.10499) | A Goldbach-Type Problem for the Unitary Möbius Function | Tian, Yang | 2026-11-07 |

> ⭐ **`2610.15784`（Li–Liu，"6 powers of 2 in the Linnik–Goldbach problem"）直接对应
> `buchstab-switching` `1+1/` 分支的 Linnik $K=12$** —— 需在下一轮对比两者的假设与结论范围。

### 8.2 筛法 / 分布 / 圆法

| arXiv ID | 标题 | 作者 | 日期 |
|---|---|---|---|
| [2608.14777](https://arxiv.org/abs/2608.14777) | Exponential sums over primes（$N^{19/24}$） | Maynard, Pandey, Radziwiłł | 2026-08-14 |
| [2507.08296](https://arxiv.org/abs/2507.08296) | Large Value Estimates for Dirichlet Polynomials with Characters…（7/3） | Chen, Gupta, Li | 2025-07-11 |
| [2505.00653](https://arxiv.org/abs/2505.00653) | On the exponents of distribution of primes and smooth numbers（5/8） | Pascadi | 2025-05-01 |
| [2608.13299](https://arxiv.org/abs/2608.13299) | Convolution-type Bombieri–Vinogradov theorem with well-factorable weights | Yang | 2026-08-13 |
| [2611.28392](https://arxiv.org/abs/2611.28392) | Improved bounds for the binary Chowla conjecture | Lichtman | 2026-11-20 |
| [2407.14368](https://arxiv.org/abs/2407.14368) | On the theory of prime producing sieves | Ford, Maynard | 2024-07-19 |
| [2504.07974](https://arxiv.org/abs/2504.07974) | A note on variants of Buchstab's identity | R. Li | 2025-03-26 |
| [2607.21883](https://arxiv.org/abs/2607.21883) | Explicit bounds for Buchstab's function | Weingartner | 2026-07-24 |
| [2308.04458](https://arxiv.org/abs/2308.04458) | The number of primes in short intervals…（$x^{0.52}$） | R. Li | v8 2025-10 |
| [2610.18923](https://arxiv.org/abs/2610.18923) | Large value estimates for Dirichlet polynomials and trilinear sums over short intervals | R. Li | 2026-10 |
| [2610.09567](https://arxiv.org/abs/2610.09567) | Higher order uniformity of the primes and cancellation of the Möbius function in shorter intervals | — | 2026-10 |
| [2607.04632](https://arxiv.org/abs/2607.04632) | A decades-long breakthrough in zero-density estimates…（综述） | Turnage-Butterbaugh | 2026-07 |
| [2508.18786](https://arxiv.org/abs/2508.18786) | Effective short intervals containing primes | Visser | 2025-08 |
| [2610.11083](https://arxiv.org/abs/2610.11083) | Horizontal moments of Kloosterman sums and a density version of sieves | Xi | 2026-10-08 |
| [2607.09110](https://arxiv.org/abs/2607.09110) | Averages of diagonal Elliott–Halberstam problem twisted by Möbius function | Cantarini | 2026-07-10 |
| [2603.10241](https://arxiv.org/abs/2603.10241) | On the discrete convolution of the Liouville and Möbius functions | Cantarini, Gambini, Zaccagnini | 2026-03-10 |
| [2610.20242](https://arxiv.org/abs/2610.20242) | On the Hardy–Littlewood–Chowla conjecture | Lü, Wang, Wu | 2026-10-14 |
| [2610.17675](https://arxiv.org/abs/2610.17675) | A matching lower bound for the sextic large sieve and structured prime moments | Xu, Sang | 2026-10-13 |
| [2610.21655](https://arxiv.org/abs/2610.21655) | A prime plus a square: A conditional 11/20 upper bound | Pintz, Althöfer | 2026-10-15 |
| [2611.12467](https://arxiv.org/abs/2611.12467) | An asymptotic formula for primes of the form $u^2+v^2+1$ | Jiang, Lau, Lü | 2026-11-09 |
| [2604.19045](https://arxiv.org/abs/2604.19045) | Beyond the square-root barrier: cubic forms of Perazzo type | Browning, Munshi, Wang | 2026-04-21 |
| [2603.23250](https://arxiv.org/abs/2603.23250) | Short Exponential Sums and Ternary Correlations of Multiplicative Functions | Kim | 2026-03-24 |
| [2509.24152](https://arxiv.org/abs/2509.24152) | Short Interval Variance and Averaged Correlations of Arithmetic Functions | Kim | 2025-09-29 |
| [2602.11344](https://arxiv.org/abs/2602.11344) | The circle method and pointwise ergodic theorems | Mirek | 2026-02-11 |

---

## 9. 对本项目的跨领域结论

### 9.1 奇偶性障碍现在是**被精确定量**的约束

**Ford–Maynard（arXiv:2407.14368）** 精确确定了哪些 Type I/Type II 范围能迫使 $\sum_p a_p$ 有渐近，
并证明**相当宽的 Type II 范围总是必要的**，且最优界跳跃式不连续、构造性反例证明不可改进。

> 🎯 **任何 1+1 计划都应被表述为"我们能注入多少 Type II（双线性）信息"，
> 而不是"更好的筛法常数"。**

这与本库 `assets/barrier_crossref.md` 的结论一致，并把
`goldbach-work` 的 `frontier-type2-dyadic-matrix` track（(3,3) 格点 = 奇偶性障碍本源）
定位为**唯一正面硬碰的方向**。

### 9.2 已知最干净的 1+1 条件性路线

**Huang–Li（arXiv:2005.03811）**：**EH + Möbius 扭 EH（两者分布水平之和 > 1）
⟹ 充分大偶数的二元哥德巴赫**。

- Cantarini（arXiv:2607.09110）与 Lichtman（arXiv:2611.28392）都在推 Möbius 扭那一侧；
- 这是"新工具"计划**最具体的目标**。

### 9.3 ⚠️ 2026 年文献中最大的活体风险

**OpenAI 准黎曼猜想**（见 §1 #9 与 `sources/grh_bridge.md` §3）：

- Pintz–Althöfer 的头条指数 **7/12**（arXiv:2610.15559）与
  Li–Liu 的 **$N^{1/2}(\log N)^{100}$**（arXiv:2610.26756）
  **都依赖一份 199 页、未经人类验证的 AI 生成零点自由半平面证明**。
- **不要把 7/12 当作已证的例外集指数。**
- 最好的**无条件**指数仍是 **Pintz 2018 的 0.72**，其上叠加 Zhao 未评审的 7/10 宣称。

### 9.4 陈氏定理正从两端被推进

| 方向 | 记录 | 状态 |
|---|---|---|
| **无条件常数** | Wu 的 **0.899**（2007） | [REF] |
| **预印本常数** | Runbo Li 的 **1.9728**（arXiv:2405.05727） | [PRE]，逼近猜想值 2 |
| **无条件显式阈值** | **$\exp\exp 32.7$**（Bordignon–Johnston–Starichkova, *IJNT* 2025） | [REF] |
| **GRH 下显式阈值** | **$\exp\exp 14$**（Bordignon–Starichkova, *Ramanujan J.* 2024） | [REF] |
| **(1+1.9)** | Li–Liu（arXiv:2606.05224） | [UNVERIFIED]，若成立将**整体取代**陈氏定理 |

> 🎯 **Li–Liu (1+1.9) 是最值得请专家核查的高价值预印本。**
> 另注：**BJS / BS / JS 正是 `Our-Proof` 论文引用的三篇外部文献**
> （`2207.09452v6` = BJS、`2211.08844v1` = BS、`2208.01229v3` = JS），
> 本报告已确认它们的真实作者与发表状态 —— **全部是 [REF]**，这提升了 Our-Proof 外部引用的可靠性。

### 9.5 次目标"发明新工具"值得引入的现成工具

| 工具 | 出处 | 为什么 |
|---|---|---|
| **新的 Buchstab 迭代规则**（组合二项式恒等式） | Runbo Li, arXiv:2504.07974 | 直接对应 `buchstab-switching` 的核心机制 |
| **$\omega(u)$ 的无 DDE 显式界** | Weingartner, arXiv:2607.21883 | 显式陈氏型计算的直接输入 |
| **$N^{19/24}$ 素数指数和** | Maynard–Pandey–Radziwiłł, arXiv:2608.14777 | 劣弧输入 |
| **带特征的 Guth–Maynard**（7/3） | Chen–Gupta–Li, arXiv:2507.08296 | AP 素数的零点密度 |
| **5/8 良可分解卷积型 BV** | Yang, arXiv:2608.13299 | 分布水平输入 |
| **无条件 5/8 分布水平** | Pascadi, arXiv:2505.00653 | 陈氏型常数的当前记录输入 |
| **Möbius 扭 EH 均值** | Cantarini arXiv:2607.09110 + Lichtman arXiv:2611.28392 | Huang–Li 路线的缺失输入 |

---

## 10. 方法说明与局限

**已直接核验**（WebFetch `arxiv.org/abs/<id>` 或 arXiv API）：全部 arXiv ID、标题、作者、日期、摘要、comments 字段。

**以下条目来自二手报道，未直接核验原始文献**：
- Guth–Maynard 的 *Annals* 卷期页码；
- Maynard I/II 的 *Memoirs AMS* 卷号；
- Bordignon–Starichkova 的 *Ramanujan J.* 已发表阈值 $\exp\exp 14$；
- Bordignon–Johnston–Starichkova 的 *IJNT* 卷期页码；
- Chirre–Hagen 的 *Research in Number Theory* 文章编号；
- **OpenAI 准黎曼猜想的核验状态报道**（全部来自二手新闻/博客，未读原始手稿）。

**本报告未覆盖**：
- 中文文献（刘建亚团队除 arXiv:2606.05224 外的其他工作）；
- 函数域方向的完整文献；
- Lean/Mathlib 形式化现状（见 `sources/lean_landscape.md`，另一子任务的产出）。
