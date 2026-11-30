# Wave 5B：certify_linnik_r.py 审计、GRH 下 K<12 / 中央例外集桥接与零 sorry Fejér-3 工具库

> 作业：`job_m78_wave5b_fejer3_and_central_es_bridge`（MiniMax-M78 max，第 2 并发槽）
> 日期：2026-11-30　　上游快照：`buchstab-switching@feat/one-plus-one-v436` 的 `1+1/`（**只读**，未修改）
> 脚本与输出：`research_hub/explorations/scripts/wave5b_*.py`、`research_hub/experiments/wave5b/`

---

## 0. 结论摘要（TL;DR）

| # | 结论 | 状态 |
|---|---|---|
| 1 | **先验检索闸门**：GRH 下 Linnik–Goldbach 纪录是 **K=5**（Li–Liu arXiv:2610.15784），无条件 **K=6**；Fejér-3 圆盘恒等式**全网无先验**（plausibly new）；中央例外集四阶矩路线**已被 Li–Liu arXiv:2610.26756 做完**（quasi-RH，N^{1/2}log^{100}），GRH 下 X^{1/2}log³X 是经典（Goldston）。因此 Visio 的 K=12 **不是纪录性声明而是"全范围显式"声明**——这正是 K<12 唯一仍有新意的生态位。 | ✅ |
| 2 | **certify_linnik_r.py 审计**：数值层面**严谨**（13 项独立复核全部通过，含 Q[c] 精确多项式恒等式、W_L(s) L∈[10,400]、DP 计数暴力对照、零浮点 AST 扫描、转移自动机 vs 暴力 MGF）。但它是**数值证书而非自包含证明**：解析不等式链（Group-1 恒等式、H_mult、unsplittable 误差）只在 5 页稿件里**概述**，Lean 侧把 `Circle_12` 作为显式 `Prop` 前提。 | ✅ |
| 3 | **发现 1 个高危潜在漏洞（当前未触发）**：`polygon_max_Q_and_R2_rigorous` 对 \|z\|² 与 \|(z−1/5)/(4/5)\|² 施加**静默 `min(1,·)` 截断**，其正确性依赖"28 方向多边形 ⊆ 闭单位圆盘"，而代码**既不断言也不保证**该不变量；28 边形的最大外接半径是 sec(17.1°)=**1.0463**（方向 (4,3,5) 与 (12,35,37) 之间有 34.2° 空隙），故需全部 c_m ≤ 0.9557。实测 c_m = 1（代码自身的 clamp 允许）时函数返回 H=1 而真值 max\|Q\|=**41.37**（`wave5b_polygon_cap_test.py`）。**出厂 K=12 运行实测 cap 触发 0 次、全部多边形顶点 max\|z\|²=0.8318（\|z\|≤0.912），安全**，但无断言保护。 | ⚠️ |
| 4 | **K<12 定量预算（同一引擎、同一 c=101/800、d_list 下调到 K−2）**：K=11 差 **0.167**（L=70，rhs 1.1667）、K=10 差 **0.396**（L=69）、K=8 差 **1.018**（L=67）；尾段（L≥140）分别差 0.076 / 0.337 / 1.052。瓶颈**唯一**是 `H0·H_mult`（K=11：0.8745，其中 H0=0.1686、H_mult=5.19≈(C_Sel−1)·C0R0）。关闭 K=11 需要 **C_Sel 4.84→≤4.28（−11.6%）或 H0 0.169→≤0.136（−19%）**；作者自己预告的 K_S2≤0.94 只能把 ln S2 降 1.0，Δc≈0.002–0.02，**远远不够**。**K=10/8 在当前架构下不可达**（K=8 的 H0·H_mult=1.67 单项已超全部预算）。 | ✅ |
| 5 | **中央例外集桥接（T2-L2/L3）**：Fejér-3 **lacunary 圆盘核不迁移**（例外集生成函数是素数和 S_j(α)=Σ_{p∈I_j}log p·e(pα)，没有 2^m 轨道）。可迁移的是**姊妹工具 sin² 自卷积权**（ρ_j(β)=M_w(β)²e(−(a+b)β)/E₂ ≥ 0 的精确概率密度）。用脚本的 restricted-δ Mellin 引擎把 δ 从 [0,101/800] 扩到 **[0,1/2]**：(M0,M1,M2) ≤ (0.6108, 1.6189, 7.3198)。GRH 预算（**修正后**，含 q^{1/2}(1+\|β\|X)^{1/2} 因子）：U=sup_m\|S_w\| ≤ C₁X^{3/4}log²X ⇒ \|E_c∩块\| ≤ **2787·X^{1/2}(log X)^5**（C₁=8）——**只是复现** Goldston 的 GRH 界（且 log 幂更差），**无净空**。→ **死路**（记入 DEAD_ENDS）。 | ❌ |
| 6 | **零 Mathlib / 零 sorry Lean 4 工具库** `research_hub/lean_tools/fejer3_bridge/`：T1–T9 共 10 条定理（Fejér-3 SOS 整数缩放恒等式 + 非负性 + 模平方恒等式 + 有理版圆盘不等式 + 二进制桥梁放大器 + K=12 桥顶），`lake clean && lake build` 11 jobs **exit 0**，`#print axioms` 全部 ⊆ `[propext, Classical.choice, Quot.sound]`，禁用词扫描 0 命中（我方独立复跑确认）。**子代理发现原定 T7 陈述为假**（K=2,M=1 时 2^61 不能写成两个指数 ≥61 的幂），已加最小假设 `K ≤ M` 修正。 | ✅ |

---

## 1. 先验检索闸门（Prior-Art Search Gate）

> 铁律：动手前先全网检索。以下由独立检索子代理完成（23 次 WebSearch/WebFetch），只采信实际看到的页面；无法核实者标 UNVERIFIED。

### 1.1 Linnik–Goldbach 纪录表（K = N = p₁+p₂+Σ_{i≤K}2^{k_i}, k_i ≥ 1）

| 年份 | 作者 | 无条件 K | GRH K | 关键常数 | 出处 |
|---|---|---|---|---|---|
| 1951/53 | Linnik | 存在性 | 存在性 | — | 转引 Li–Liu 表 1 |
| 1998–99 | Liu–Liu–Wang | 54000 | 770→200 | — | JTNB 11 (1999) 133–147 |
| 2002 | Heath-Brown–Puchta | 13 | 7 | C₁=8 | math/0201299；Asian J. Math. 6 (2002) |
| 2003/2020 | Pintz–Ruzsa I/II | 8 (2020) | 7 | C₁=8 | Acta Arith. 109；Acta Math. Hungar. 161 |
| 2026-05 | Johnston–Trudgian | （7 有争议，见下） | **6** | C₁=6.7814 | arXiv:2605.17825 |
| 2026-10 | **Li–Liu** | **6** | **5** | C₁=6.7814（经 JT Prop.2） | **arXiv:2610.15784** |

- **C₁ 的确切定义**（重要，Visio 文档把它叫"GRH 常数"是**错的**）：C₁ 是**无条件**素数对筛上界常数
  R(N,h)=#{p₁,p₂≤N: p₁−p₂=h} ≤ (C₁+ε)·C₀·N/(log N)²·∏_{p\|h}(p−1)/(p−2)，C₀=∏_{p>2}(1−(p−1)⁻²)=0.66016…
  取值：8（经典 Bombieri–Vinogradov）、7.8342（Chen）、7.8209（Wu）、**6.7814（Lichtman arXiv:2309.08522 Thm 1.2，分布水平 66/107）**、猜想 2、EH ⇒ 4。
- **JT 表 1 的 C₁ 阈值**：GRH：K=6←7.589，K=5←5.859，K=4←4.608，K=3←3.613，K=2←3.020；无条件：K=7←6.737，K=6←5.672，K=5←4.782，K=4←4.069，K=3←3.398，K=2←3.020。
- **障碍**：未检索到任何针对 K≤2/K≤3 的奇偶/覆盖同余/密度障碍；K=1（p₁+p₂+2^k）无人研究。猜想 C₁=2 ⇒ K=2 可达。
- **两个文献警示**：(i) JT 自己的表 1 说无条件 K=7 需 C₁≤6.737"差一点"，而 Li–Liu 表 1 把 7 记在 JT 名下——**不一致**；(ii) JT **Prop. 3**（把 Lichtman 界推广到固定差 + 剩余类）自称"minor and routine"但未证，第三方评审（pith.science）把结果标为**条件性**。

### 1.2 Fejér-3 / 零边界损失

- **Fejér-3 lacunary 权（w₁=w_L=1/3, w₂=w_{L−1}=2/3）、"零 O(1/L) 边界损失"、恒等式
  (4/5)²−\|F₃−1/5\|²=(2/45)(1−c)[24(1−c)(c+5/8)²+2(c+27/32)²+103/512]、"F₃ 值域凸包 = D(1/5,4/5)"：全网 NO PRIOR ART FOUND**（很可能是新的）。
- 最接近的先验（构造不同）：Goldbach 圆方法中的经典 Fejér 权 L(N,α)=Σ_{\|n\|≤N}(N−\|n\|)e(nα)，并注明"such a function was also used by Linnik"（arXiv:1011.3198）；Helfgott 的 Gaussian 平滑（arXiv:1305.2897）；Fejér 核 + lacunary Λ(p)-集（Cilleruelo–Granville–Pintz / Bombieri–Zannier）。
- **Li–Liu arXiv:2610.15784 不含 Fejér 核、不含边界权**，但其自述"主要创新是把**带符号表示函数与联合矩估计**结合"，用 Q(z)=z²−az−b、F(z)=L²zQ(z/L)、F₃(z)=z³−aLz²−bL²z 加指数矩/熵引理 5.1——这是"带符号多项式"思想最近的先验。

### 1.3 相邻显式常数（事实核对）

| 项 | 结论 |
|---|---|
| Oliveira e Silva–Herzog–Pardi | **确认 4·10¹⁸**，Math. Comp. 83 (2014) 288, 2033–2060；无同行评议的更大范围 |
| Chirre–Hagen 2026 | **确认**：RH 下 ∀x≥2，(x, x+123 log²x] 含偶 Goldbach 数（arXiv:2512.23534，Res. Number Theory 12 (2026) art. 82） |
| "Amberger 2026 C_{E2}≤19.8664" | **引用标签错误**：arXiv:2510.27444 是 Victor Amberger《Estimating the number of zeros of Dedekind zeta-functions》，给出 (C₁,C₂,C₃)=(0.194,7.806,1.808) 与 ζ 误差 0.097 log T+4.807。脚本用的 `2N_ζ(T) ≤ (T/π)ln(T/2πe)+0.194 ln T+9.614` 正是 **2×** 该界（自洽）；但 **C_{E2}=19.8665 是脚本自己推导的 Bochner 常数，不是 Amberger 的**。检索 "19.8664"/"C_{E2}" 无结果。 |

### 1.4 中央例外集

- **GRH 下最优**：E(X) ≪ X^{1/2+ε}（Hardy–Littlewood 1924）；**Goldston** 精化到 **E(X) ≪ X^{1/2}log³X**。
- **无条件**：X^{0.72}（Pintz arXiv:1804.09084）；**X^{7/10}**（Zhao arXiv:2511.05631，**隐常数无效**）；X^{7/12+ε}（Pintz–Althöfer arXiv:2610.15559，**条件**于固定无零点半平面 Re s>θ₀）。
- **四阶矩路线已被做完**：Li–Liu《Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes》**arXiv:2610.26756**（quasi-RH：E_±(N) ≪_Θ N^{1/2}(log N)^{100}，用的正是**光滑权素数指数和的劣弧四阶矩**）。

### 1.5 闸门裁决

| 方向 | 裁决 |
|---|---|
| (a) GRH 下 K<12 | **渐近意义已被超越 7 个单位**（K=5）；Visio 的 K=12 是**有效性/全范围**声明。K=10/8 全范围显式仍属**新领地**（所有已发表纪录都是"充分大"+无效 N₀），值得做——但见 §3：当前引擎差 0.17–1.02 预算。 |
| (b) Fejér-3 圆盘技巧 | **无先验**，可能新。但 2026 年的绑定约束是 **C₁（筛/分布水平）**，不是 O(1/L) 边界损失；最有价值的用法是与 Li–Liu 的带符号表示法结合，而非经典 HB–Puchta 路线。 |
| (c) 中央例外集四阶矩 | **已做完/死路**：arXiv:2610.26756 正是此路线；GRH 下 X^{1/2}log³ 经典，**无净空**。 |

---

## 2. certify_linnik_r.py 只读审计

### 2.1 范围与方法

- 目标：`1+1/scripts/certify_linnik_r.py`（166,099 字节 / 3,114 行 PowerShell 计数），配套 `data/certify_linnik_r_output.txt`、`notes/LINNIK_GOLDBACH_SPEC.md`、`notes/DESIGN_AND_PROOF_SPEC.md`、`manuscript/linnik_goldbach_all_range.tex`。
- 方法：逐段通读（1–3,496 行）＋ 5 个独立探针脚本（见 §7），全部在 `work/` 副本上运行，**未触碰受保护仓库**。

### 2.2 独立复核（全部通过，`wave5b_audit_checks.py`）

| 编号 | 内容 | 结果 |
|---|---|---|
| C1 | (4/5)²−\|F₃−1/5\|² = (2/45)(1−c)[24(1−c)(c+5/8)²+2(c+27/32)²+103/512] 作为 **Q[c] 精确多项式恒等式**（我方独立 Chebyshev 代入实现） | PASS（两边均为 4 次，差为零多项式） |
| C1b | 整数缩放形式 512·P(c) = (1−c)(192(1−c)(8c+5)²+(32c+27)²+103)，P(c)=24c⁴−20c³−28c²+13c+11 | PASS |
| C1c | 脚本"11 个有理点采样"是否构成证明：deg(gap−rhs)=4 ≤ 8 < 11 | PASS（采样论证成立） |
| C2 | 225·\|F₃−1/5\|² = −240c⁴+200c³+280c²−130c+34 | PASS |
| C3 | W_L(s) 相关权引理 **L∈[10,400]**（脚本只查 [10,140]）：Σw=L−2、Σw²=L_eff−8/9、W_L(1)=L_eff−11/9、W_L(s)=L_eff−s (2≤s≤L−4)、尾 (10/9,4/9,1/9) | PASS |
| C4 | unsplittable DP 计数 vs **有序**元组暴力枚举（K=12/11/10/8，j≤5） | PASS（[1,4,13,35,70,117] 等逐一吻合） |
| C5 | 可分裂性等价：Σ2^{m_i} ≥ 2K ⟺ 可改写为**恰好 K 个正指数 2 的幂**（K≤6, j≤7 暴力） | PASS（脚本的充分条件实为充要） |
| C6 | AST 静态扫描：零 float 字面量、零 `Decimal(<float>)`、imports 仅 {decimal, fractions} | PASS |
| P1 | **转移自动机 vs 暴力 MGF**（`wave5b_automaton_probe.py`，纯分支 B=8、φ=0、L=14..19、t=0.8..6.4）：J_DP ≥ E_θ[exp(tΣ w_m cos(2^mθ−φ))] | PASS，比值 1.02–1.33（余弦 bin 上确界 + 外向舍入） |

### 2.3 区间算术与舍入（逐函数结论）

- `ceil_*/floor_*` 族：`localcontext` 内 prec=40 + 定向舍入，**单步正确**。
- `enclose_atan_rational` / `enclose_pi`：Machin 公式 + 交错级数，`s_even < atan < s_odd` 夹逼正确。
- `enclose_atan_dec`：用的是 **Euler 变换级数** y=x²/(1+x²) ≤ 1/2（不是朴素交错级数），尾项 ≤ term·y/(1−y) ≤ term，故 `slack=2·term+1e-28` **充分**（初读时我曾误判 x≈1 会失效——不成立，因为 y≤1/2）。
- `cos_point_enclosure` / `sin_point_enclosure` / `enclose_cos_interval`：交错 Taylor + 端点 + 2πk/(2k+1)π 命中检查，**严谨**。
- `enclose_euler_gamma`：Euler–Maclaurin 1/(120N⁴) 夹逼，N=1000，**正确**。
- `exact_Czero_mellin_*`：包络 min(M0,M1/r₁,M2/(r₁r₂)) 关于 T 单调递减 + Stieltjes 分段和 + 尾项（尾项常数比标准 Stieltjes 估计**保守一个 Te 因子**）。
- `cert_weil_u0_envelope` / `certify_weil_K_at_U`：h_T(U) 的联合符号包络 + Weil–Cosine 大子，`tail_ratio_lo > 0.96` 的覆盖率膨胀 `alpha_tail_req = 1/tail_ratio_lo` **保守**。
- `verify_slab_fejer3` 的 Abel 层蛋糕：嵌套多边形 K₁⊆…⊆K₂₈，E_env 单调包络，末层用 max(0,1−H0)，**结构正确**。

### 2.4 发现清单（按严重度）

| 编号 | 严重度 | 发现 | 证据 / 修复 |
|---|---|---|---|
| **F1** | **结构（最重要）** | 脚本**不是自包含证明**。`rhs_tot` 各项（Group-1 零双重计数恒等式、`H_mult=(C_Sel−1)(C0R0+fejer3_exc)+diag_excess+sing_trunc+odd_tot·fejer3_exc`、unsplittable 误差 (4/3)(lnN)²/L_eff^j、vA_{S_ex}+1.0·T₁₁ 的"不打折"）只在 5 页稿件里**概述**，无逐行推导；Lean 侧把 `Circle_12(N_br(12))` 作为显式 `Prop` 前提。数值证书再严谨，也只证明了"一组不等式成立"，没有证明"这组不等式就是圆方法不等式"。 | 稿件 §3.1–3.4；`OnePlusOne/External/Premises.lean` |
| **F2** | **高（潜在，当前未触发）** | `polygon_max_Q_and_R2_rigorous` 对两因子施加**静默 `min(1,·)`**（L2187–2188）与 `max_R2=min(1,·)`（L2195–2196）。正确性要求 28 方向多边形 ⊆ 闭单位圆盘。28 方向中 (4,3,5)→(12,35,37) 有 **34.2° 空隙**，外接半径 sec(17.1°)=**1.0463**，故**充分条件**是全部 c_m ≤ 0.9557。代码却允许 c_m=1（`if best_c > 1: best_c = 1`、`if num_c > 100000: num_c = 100000`）。 | `wave5b_polygon_cap_test.py`：c_m=1/0.995/0.99 时函数返回 H=1，真值 max\|Q\|=41.37/39.64/37.98。**出厂 K=12 运行实测：cap 触发 0 次，全部多边形顶点 max\|z\|² = 0.83175521（\|z\|≤0.912），xmax ≤ 0.8464/0.800 ⇒ 当前安全**（`K12_diag_out.txt`）。**修复：加 `assert max_R2 <= 1`（或在顶点出盘时令该段 q2=+∞）**。 |
| **F3** | 低（1 ulp 级） | 两处把"向上舍入的乘积"当**下界**用：`bmor_N_up` 与 `_bmor_N_div_lnY_fn` 中 `two_pi_e_lo = const.two_pi_lo * const.e_lo`（ROUND_CEILING 上下文）；`_enclose_gp_go_pair` 在 u=ceil(2T) 处取 (1+u²)^{1/4} 作分母下界。相对误差 ~1e-34，对 9.614/0.22737 等常数**完全无影响**，但与"strict outward rounding"口号不符。 | L828、L1027、L948–960 |
| **F4** | 低（引用/标签） | (i) "Amberger (2026) zero-black-box C_E2 ≤ 19.8665"：Amberger 给的是零点计数界，**C_E2 是脚本自推**；(ii) "Pure Effective GRH K=6 (C₁=8.0, zero Siegel)"：C₁ 是**无条件筛常数**，Li–Liu 的 K=6 是**无条件**结果、K=5 才是 GRH+Lichtman。§1 实质是对 **Li–Liu 已发表渐近定理的数值再推导**，不是新基准。 | §1.3、§1.1 |
| **F5** | 低（保守但误导） | dyadic-excluded DP 把进入"运行状态"的质量**全部留在 sink 并计入总和**（`s0 = sum(fdp0[1:])`，`tot_fin *= 2`），因此 J_dyad ≈ 2×**全** MGF（并非"排除后"的 MGF）；纯分支则恰为 1×（`u=[2*x…]` 补偿了 L−1 次转移的因子 2 与 L 个 1/2 权）。结论：两者都是合法上界，但"dyadic-excluded"命名与 2× 松弛未被文档说明。 | `wave5b_automaton_probe.py` 证实纯分支比值 1.02–1.33 |
| **F6** | 中（数学，不可本地核实） | §1 渐近基准把 Li–Liu 的常数硬编码（K=6：a=3/20, b=2/25；K=5：a=1/4, b=1/16, c=1/8, τ=2）并引用"Prop 5.2 / Lem 4.2"，但仓库内**没有** Li–Liu 原文；转写正确性无法在此核实。 | `run_asymptotic_grh_section` |
| **F7** | 信息 | `unsplittable_err_bound` 的 (4/3)(lnN)² 系数、`diag_excess` 的 lnN/ln(Q₀+1) 系数等来自未公开推导；脚本内仅有注释。 | — |

### 2.5 可复现性

- 运行时长（Windows，5 个并行 Python 进程争用 CPU）：K=12 完整运行 ≈ **70–90 分钟**（L=71..139 共 69 板 + 尾）。
- **确定性比对：`python -I certify_linnik_r.py` 本机重跑 stdout 与上游 `data/certify_linnik_r_output.txt` 逐行完全一致（68 行，stderr 0 字节，exit 0）**——`experiments/wave5b/K12_baseline_repro_stdout.txt`。

---

## 3. K<12 定量评估（Fejér-3 零边界损失能否把全范围 K 压到 10 / 8？）

### 3.1 实验设计

`wave5b_make_variant.py` 对上游脚本做**纯文本**参数化（K_cert、d_list、L_start、有限板数），并把板/尾的 `assert margin > 0` **降级为记录**（否则负余量直接崩溃、拿不到数字）；同时加 §2.4-F2 的 cap 审计与逐板预算分解。**上游文件零修改**。

- 桥对齐保持 c=101/800：`c·N_br(K) > 2^{71−(12−K)}` 恰好成立 ⇒ **L_start(K) = 71 − (12−K)**（K=11→70，K=10→69，K=8→67；脚本内两个硬编码 assert 同步改写）。
- d_list 取 {K−6,…,K−3}（满足 `d ≤ K−2` 与 `p_exp=K−2−d ≥ 0`）。
- 每个 K 跑 L_start 起的 6 个有限板 + L≥140 尾。

### 3.2 结果（rhs 预算分解，单位：归一化主项 = 1）

| K | L_start | 最差有限板 | **余量** | 尾 L≥140 余量 | H0 | H0·H_mult | exc | vA+T11 | maj | shift | unspl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **12**（出厂） | 71 | L=71 | **+0.0255** | **+0.1245** | 0.1355 | 0.6993 | 0.1141 | 0.1363 | 0.0191 | 0.0057 | 4.5e-6 |
| **11** | 70 | L=70 | **−0.1667** | **−0.0755** | 0.1686 | 0.8745 | 0.1259 | 0.1406 | 0.0199 | 0.0058 | 1.3e-5 |
| **10** | 69 | L=69 | **−0.3955** | **−0.3369** | 0.2089 | 1.0866 | 0.1374 | 0.1457 | 0.0206 | 0.0052 | 3.7e-5 |
| **8** | 67 | L=67 | **−1.0177** | **−1.0515** | 0.3206 | 1.6712 | 0.1590 | 0.1593 | 0.0239 | 0.0040 | 2.9e-4 |

（K=11/10/8 的"最优 d\*"分别落在 8/7/5，即 d=K−3；尾部分别 d\*=7/6/5。）

**每降 1 个 K 的缺口**：12→11：0.192；11→10：0.229；10→8：0.311/个。

### 3.3 缺口分析：瓶颈唯一，是 `H0·H_mult`

以 K=11、L=70 为例：rhs=1.1667 = 0.0058(shift) + 1.3e-5(unspl) + 0.1406(vA+T11) + **0.8745(H0·H_mult)** + 0.1259(exc) + 0.0199(maj)。

- `H_mult ≈ (C_Sel−1)·C0R0 + (diag_excess + sing_trunc + odd_tot·fejer3_exc)` = 3.84·1.279 + 0.28 = 5.19；`C_Sel` 已在本筛族（z∈{12k,…,220k}）内取到最优（z=18000）。
- `H0 = max_{z∈K_ci}|z|^{K−2−d}|(z−1/5)/(4/5)|^d`（ci=4 层）从 K=12 的 0.1355 涨到 K=11 的 0.1686、K=8 的 0.3206——**带符号多项式次数降低使其在劣弧上的抑制力急剧变弱**。
- 关闭 K=11（并留 2.5% 安全余量）需削掉 **≥0.19**，等价于（固定其余项）：
  - **C_Sel：4.84 → ≤ 4.28（−11.6%）**；或
  - **H0：0.169 → ≤ 0.136（−19%）**；或两者线性组合。
- **作者预告的 K_S2 ≤ 0.94（陡降 3 段围道）不够**：c_m = min_t (ln J(t)+ln(1/w_m)+ln S2−3.2+0.35s)/(t·L_eff)，ln S2 只降 ln 2.7 = 1.0，在 t≈6.4、L_eff=68 处 Δc ≈ 0.0023（t=0.8 处 0.018，但极小在 t 大处取到），对应 ΔH0 仅 1–3%。而且 `exc_err = S2_w·exc_mass` 中 exc_mass ∝ 1/S2_w，**exc 本身对 S2_w 一阶无关**。
- **真正的杠杆**是把**二进峰（α≈a/2^j）从转移矩阵里剔除**：当前纯分支（L≥86 与尾）的 MGF 被 α≈0 / 二进有理点主导，xmax 被顶到 0.80；若把 dyadic-excluded 自动机 + M_dyad 推到全 L（含尾），压力 P(t·cos) 的谱半径会从 ≈e^{0.8t} 降到非二进子移位的压力，H0 有望降 20%+。这是**唯一**看起来够量级的路线，但需要 K0_dyad≈L 的二进弧 L² 误差（`dyad_arc_error_ratio_exact` 随 K0 增长）——**未验证，需新实验**。
- **K=10** 需要削 0.40（H0→≤0.12 或 C_Sel→≤3.7），**K=8** 需要削 1.02（`H0·H_mult`=1.67 单项已超全部预算）——**当前架构下不可达**。
- **与桥对齐 c 无关的硬地板**：尾段（L≥140）的余量只依赖 K（与 c、L_start 无关），K=11/10/8 分别为 **−0.0755 / −0.3369 / −1.0515**。即使把 c 提到 1/4 使 K=11 的 L_start 回到 71（该板余量 −0.1463，仍为负），**尾段缺口也无法消除** ⇒ "调 c / 调 L_start" 不是出路。

### 3.4 裁决

| 目标 | 结论 |
|---|---|
| K=11（全范围显式） | **差 0.167**（尾 0.076，且尾与 c 无关）。参数调优不可达；需 C_Sel −12% 或 H0 −19%。**值得作为下一波的单点目标**，前提是"二进峰剔除的转移矩阵"实验成功。 |
| K=10 | **差 0.396**。需要质变（更好的 Selberg 筛 + 二进峰剔除同时到位）。 |
| K=8 | **差 1.018**。**死路**（本架构）。 |
| 与文献关系 | 即使做到 K=10/8 全范围，渐近上仍弱于已发表的 **K=5（GRH）/K=6（无条件）**；价值在"**显式 N₀ + 全范围**"，不在常数大小。 |

---

## 4. 中央例外集桥接（Wave 3 T2-L2/L3）：Fejér-3 能否加强四阶矩路线？

### 4.1 Fejér-3 lacunary 圆盘核**不迁移**

G̃_L(α)=(1/(L−2))Σ_{m≤L−2}F₃(2^mα) 的"值域 ⊆ D(1/5,4/5)"完全依赖 **2^m 轨道**。中央例外集的生成函数是素数和 S_j(α)=Σ_{p∈I_j}log p·e(pα)：没有 lacunary 轨道、没有可利用的圆盘。`fejer3_universal_disk` 对 T2-L2/L3 **没有直接着力点**。

### 4.2 可迁移的是**姊妹工具**：sin² 自卷积权 + restricted-δ Mellin 引擎

- 权 w_j(n)=sin²(π(n−a)/(b−a))·1_{[a,b]}（I_j=[⌈Xr^{j+1}/3⌉, ⌊2Xr^j/3⌋]，r∈[1,2)）：
  **ρ_j(β)=M_{w_j}(β)²e(−(a+b)β)/E₂ ≥ 0 是精确概率密度**（w 关于 (a+b)/2 对称、端点为零），
  E_{ρ_j}[\|e(β)−1\|²] = (4/3)sin²(π/(b−a)) ≤ 4π²/(3(b−a)²)——即 Visio Thm 1B / Linnik shift-loss 的同一"零边界损失"机制，**可迁移**。
- 中央块的相对移位 δ=1−r/2 ∈ (0,1/2]，**超出**上游引擎的 [0,101/800]。用 `_certify_mellin_sin2_restricted` 扩算（`wave5b_central_es_budget.py`）：

| δ 上界 | M0 | M1 | M2 |
|---|---|---|---|
| 0 | 0.559309 | 1.428385 | 6.467619 |
| 101/800（上游） | 0.578867 | 1.481318 | 6.696568 |
| 1/4 | 0.590262 | 1.530291 | 6.909794 |
| 1/3 | 0.596648 | 1.561336 | 7.050489 |
| 1/2（中央块所需） | **0.610812** | **1.618898** | **7.319779** |

  无条件零点计数路线下 C₀(q)=Σ_ρ\|M_w(ρ)\|：q=10⁴→15.18，10⁶→22.21，10⁸→29.13，10¹⁰→35.99，10¹²→42.80（GRH 下不需要）。

### 4.3 GRH 预算（**修正版**——初稿把 U 写成 X^{1/2}log²X 是错的）

在 α=a/q+β 上做特征展开：S_w = (μ(q)/φ(q))M_w(β) + (1/φ(q))Σ_χ τ(χ̄)χ(a)E_χ，
\|E_χ\| ≤ C₁X^{1/2}log²X·(1+\|β\|X)^{1/2}，\|τ(χ)\| ≤ q^{1/2}；取 q≤Q=X^{1/2−ε} 与 Dirichlet \|β\| ≤ 1/(qX^{1/2}) 得

- **劣弧上确界 U := sup_m\|S_{w_j}\| ≤ C₁X^{3/4}log²X**（q^{1/2} 与 \|β\|X 因子正是经典 GRH 劣弧界 X^{3/4+ε} 的来源）；
- T2-L2（主弧下界）：交叉项 ≤ 2C₁X^{1/2}log³X·(∫\|M_w\|/(b−a)) ≪ X，平方项 ≤ C₁²X^{1/2−ε}log⁴X ≪ X ⇒ **GRH 下 T2-L2 成立**，主项 ≥ (2C₂−O(1/Q))·E₂；
- T2-L3：∫_m\|S_{w_j}\|⁴ ≤ U²·∫\|S_{w_j}\|² ≤ C₁²X^{3/2}log⁴X·(3/8)(b−a)log X；
- T2-L4：\|E_c∩块\| ≤ (3C₁²/(8c²))·X^{1/2}(log X)^5·(X/(3(b−a)))，c=2C₂(3/8)²/2 ≥ 0.092795：
  **C₁=8 ⇒ ≤ 2787·X^{1/2}(log X)^5**；C₁=6.7814 ⇒ ≤ 2003·X^{1/2}(log X)^5。

### 4.4 裁决：**死路**

- 结论只是**复现** GRH 下的经典界 E ≪ X^{1/2}log³X（Goldston；HL X^{1/2+ε}），且 log 幂更差（log⁵）；
- 四阶矩路线本身已被 **Li–Liu arXiv:2610.26756** 在 quasi-RH 下做到 N^{1/2}(log N)^{100}；
- 无条件方向瓶颈是**零点密度**而非光滑化，sin² 权只省边界项。
- ⇒ 记入 `DEAD_ENDS_AND_EXPLORATIONS.md`：**"Fejér-3/自卷积核 → 中央例外集幂节省"无净空**。Wave 3 的 T2-L2/L3 若继续推进，应把目标改为"**无条件**下用零点密度输入给出任意小 δ"，而不是 GRH 复现。

---

## 5. 零 Mathlib / 零 sorry Lean 4 工具库（`research_hub/lean_tools/fejer3_bridge/`）

独立工程，Lean `v4.36.0`，**零依赖**（无 Mathlib / batteries / Std），零 `sorry` / `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` / `implemented_by` / `ofReduceBool`（禁用词扫描 0 命中）。文件：`Fejer3/Sos.lean`(541 行)、`Fejer3/Bridge.lean`(381 行)、`Fejer3.lean`、`AxiomsCheck.lean`、`README.md`、`build_log.txt`。

### 5.1 定理清单

记 P(c)=24c⁴−20c³−28c²+13c+11（c=cos 2πθ）。

| tag | 定理 | 陈述 | 公理 |
|---|---|---|---|
| T1 | `fejer3_sos_identity` | `512·P(c) = (1−c)·[192(1−c)(8c+5)² + (32c+27)² + 103]`（Int） | `[propext]` |
| T2 | `fejer3_sos_nonneg` | `c ≤ 1 → 0 ≤ 512·P(c)` | `[propext, Quot.sound]` |
| T3 | `fejer3_modulus_identity` | `(5(8c⁴−6c²+c)−3)² + 25(1−c²)(8c³−2c+1)² = −240c⁴+200c³+280c²−130c+34` | `[propext]` |
| T4 | `fejer3_gap_identity` | `144 − (上式右端) = 10·P(c)` | `[propext]` |
| T5 | `fejer3_universal_disk_int` | `c ≤ 1 → (5(8c⁴−6c²+c)−3)² + 25(1−c²)(8c³−2c+1)² ≤ 144` | `[propext, Quot.sound]` |
| T6 | `fejer3_universal_disk_rat` | `c : Rat`, `c ≤ 1 → ((8c⁴−6c²+c)/3 − 1/5)² + (1−c²)((8c³−2c+1)/3)² ≤ 16/25`（即 \|F₃−1/5\|² ≤ (4/5)² 的有理形式） | `[propext, Classical.choice, Quot.sound]` |
| T6' | `fejer3_universal_disk_rat_scaled` | 同上缩放形式 `… ≤ 144` | 同上 |
| T7 | `binary_bridge_amplifier` | `1 ≤ K`, `1 ≤ M ≤ 2^(K+1)−2`, `K ≤ M` ⟹ `M·2^61` 是**恰好 K 个**指数 ≥61 的 2 的幂之和 | `[propext, Classical.choice, Quot.sound]` |
| T8 | `binary_goldbach_bridge` | Goldbach 基（≤4·10¹⁸，谓词 `IsPrimeN`）⟹ 每个偶 `N ∈ [2K+4, (2^(K+1)−2)·2^61+4·10^18]`（1≤K≤61）= p₁+p₂+**恰好 K 个**正指数 2 的幂 | 同上 |
| T9 | `bridge_ceiling_12` | `(2^13−2)·2^61 + 4·10^18 = 18888854245460153466880` | 无公理 |

### 5.2 构建与公理检查（我方独立复跑，`experiments/wave5b/lean_verify_build.txt`）

```
$env:LEAN_NUM_THREADS=4; lake clean; lake build      → exit 0
✔ [2/11] Built Fejer3.Bridge (2.8s)   ✔ [4/11] Built Fejer3.Sos (2.9s)
✔ [6/11] Built Fejer3 (939ms)         ℹ [9/11] Built AxiomsCheck (930ms)
Build completed successfully (11 jobs).
```
`lake env lean AxiomsCheck.lean` 十条全部只依赖 `[propext, Classical.choice, Quot.sound]` 的子集（T9 无公理）。

### 5.3 方法与踩坑（可复用经验）

- **多项式恒等式用反射**：`Poly`/`Expr`/`RingLaws`（核心无环类，故把环律打包为普通数据），正确性证一次，具体恒等式由 `decide` 判 `trim (norm e₁) = trim (norm e₂)`（**必须 trim**：`Poly.add` 会截断，等值多项式的正规形可能长度不同）。
- **核心把 `Rat.add/mul/sub/inv` 标为 `@[irreducible]`** ⇒ 任何 `Rat` 证书都**无法**由 `rfl`/`decide` 计算（`(3:Rat)*5 = 15` 都不是 `rfl`）。`Rat` 陈述是把 `Int` 证书沿 `Int → Rat` 环同态搬运（`Expr.map`、`norm_map_cast`、`Rat.mk_eq_divInt`、`Int.natCast_mul`）。
- 核心 4.36 缺 `Even`（自定义 `Even n := ∃ r, n = r + r`）、缺 `Int.mul_self_nonneg`（用 `Int.mul_nonneg` + `0 ≤ a ∨ 0 ≤ −a` 拆分）、缺 `by_contra`/`push_neg`/`Nat.pos_pow_of_pos`/`Nat.cast_mul`；`ac_rfl` 在抽象 typeclass 的 `+`/`*` 上失败（改用显式 `add_shuffle`）；`omega` 在含 `Nat.div_add_mod` 的大上下文里撞 `maxRecDepth`（把上取整界隔离成 `ceilDiv_bounds`）。
- **T7 的原始陈述是假的**（子代理发现并修正）：K=2, M=1 时 `2^61` 无法写成两个指数 ≥61 的 2 的幂之和（分裂会把指数降到 61 以下）。加上最小假设 `K ≤ M` 后成立；T8（指数 ≥1，与 Visio `hpos` 一致）不受影响。原稿"指数 ≥61"的说法应改为"指数 ≥ 61−(K−1) ≥ 1"。
- 规定的 `padPow2ToLen`（只分裂表头）并非总是可行；子代理证了更一般的 `exists_pad`（分裂第一个高于地板的指数），包含之。

---

## 6. 死路与经验（同步写入 DEAD_ENDS_AND_EXPLORATIONS.md）

1. **E-W5B-1（死路）**：Fejér-3 lacunary 圆盘核 → 中央例外集四阶矩。核依赖 2^m 轨道，不迁移；姊妹 sin² 自卷积权可迁移但只复现 GRH 经典界（X^{1/2}log³），且四阶矩路线已被 arXiv:2610.26756 做完。**无净空**。
2. **E-W5B-2（死路，本架构）**：全范围 K=8。`H0·H_mult`=1.67 单项即超全部预算（需削 1.02）。
3. **E-W5B-3（瓶颈，非死路）**：全范围 K=11 差 0.167、K=10 差 0.396；瓶颈唯一为 `H0·H_mult`。作者预告的 K_S2≤0.94 只带来 ΔH0≈1–3%，**不够**；唯一够量级的杠杆是"把二进峰从转移矩阵剔除并把 M_dyad 推到全 L"。
4. **经验（审计）**：`polygon_max_Q_and_R2_rigorous` 的静默 `min(1,·)` 截断是**危险模式**——凡"用凸性取端点最大值 + 截断到 1"的界，都必须显式断言截断前提（此处：多边形 ⊆ 闭单位圆盘 ⇔ 全部 c_m ≤ 0.9557）。
5. **经验（审计）**：Fejér-3 转移自动机的"每步 (1+e^{t w cos})/2 × 转移求和 ×2"的净因子为 1（纯分支）——审计时**必须先用暴力 MGF 校准**，否则极易把"权里的 1/2"误判为漏掉的 2^{L−1}（本轮我方初稿即犯此错，后由暴力探针证伪）。

---

## 7. 复现命令与文件清单

```bash
# 只读副本（work/audit/），上游受保护仓库零修改
python -I certify_linnik_r.py                         # K=12 出厂复跑（≈70–90 min）

# 审计探针（research_hub/explorations/scripts/）
python -I wave5b_audit_checks.py      <certify_linnik_r.py>   # C1–C6 独立复核
python -I wave5b_polygon_cap_test.py  <certify_linnik_r.py>   # F2 潜在漏洞复现
python -I wave5b_automaton_probe.py   <certify_linnik_r.py>   # 转移自动机 vs 暴力 MGF
python -I wave5b_central_es_budget.py <certify_linnik_r.py>   # δ∈[0,1/2] Mellin + GRH 预算
python -I wave5b_make_variant.py --src <...> --K 11 --L-start 70 --d-list 6,7,8,9 --n-slabs 6 --out certify_K11.py

# Lean 4 工具库
cd research_hub/lean_tools/fejer3_bridge && LEAN_NUM_THREADS=4 lake clean && lake build && lake env lean AxiomsCheck.lean
```

输出落盘：`research_hub/experiments/wave5b/`（`audit_checks_out.txt`、`polygon_cap_test_out.txt`、`automaton_probe_out.txt`、`central_es_budget_out.txt`、`K11_out.txt`、`K10_out.txt`、`K8_out.txt`、`K12_diag_out.txt`、`run1_stdout.txt`）。
