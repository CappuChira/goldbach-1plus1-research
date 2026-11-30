# Wave 8A：`FrontierNoSiegelZero` 双二次域插值核心逐行红队解剖 × 无 Siegel 零点红利边界

> **作业**：`job_m78_wave8a_siegel_interpolation_and_dividend_att_1`（MiniMax-M78 max）· 2026-11-30
> **上游只读对象**：`D:/hajimi/goldbach-work/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`（8,963 行，SHA-256 前缀 `bdc406db680a0d18`，**未做任何修改**）
> **配套脚本**：`research_hub/explorations/scripts/wave8a_siegel_verify.py`（纯标准库）
> **输出**：`research_hub/explorations/scripts/wave8a_siegel_verify.out`（默认 40/40 PASS，54 s）、`wave8a_siegel_verify_full.out`（`--full`）
> **死路追加**：`research_hub/explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §19

---

## 0. 一页结论

| 项 | 结论 |
|---|---|
| **承重链是否可被人类读懂** | **是**。`:7720 Lemma3.interpolation` → `rectangle`（Cor 4）→ `bridge_main` → `actual_biquadratic_rectangle_span` → `global_source_rectangle_pivot_bounds` → **`:8189` 主界** → `uniform_master_bound` → `not_eventually_master` → `source_real_zero_uniform_master_bound` → `dirichlet_real_zero_bound` → `no_siegel_zero_of_primitive_gap` → **`:8957` 主定理**。全链已逐行还原成人类可读证明（§2），每步标注 Lean 行号。 |
| **Lemma 3 是否正确** | **正确，且是经典型的"矩形插值/零点估计"**（Philippon–Fischler–Laurent 谱系）。陈述与论文 Lemma 3 / Banks Prop 3.4 **逐字一致**；证明 16 步全部核对（最近点 → 支撑面 → Carathéodory → 整数超平面 → Lagrange 插值 → 平移乘积），无隐蔽退化。数值上 16 个 d 的 N=2 实例给出**严格**满秩证书（有限域约化，char 0 秩的下界），并测出其次数界相对经验最小值松弛 5.5–6.0 倍（无害）。 |
| **双二次域插值行列式是否正确** | **正确**。`:8189` 的三块内容（Archimedean 上界、Frobenius 素数幂整除、有限位下界）各自被独立复核；`det(R̃)=det(R)` 的"下三角幺模替换"在 `Z[a,b]` 上是精确恒等式（`:4422`+`:4395`），**不依赖 L 的整性**（与论文一致）。N=3 精确算例（10 个 (d,H) 实例）给出 **E₇=26 / E₁₁=31 / E₁₃=21 / E₁₇=9 / E₁₉=7 / E₂₃=3** 等非平凡指数，`p^{E_p}｜Δ` 与 `p^{4E_p}｜Nm Δ` **精确成立**（|Nm Δ| 达 824–1741 位十进制），七项标志全过。 |
| **红队发现的真实问题** | ① 机器验证版的常数**没有显式值**（定理只写 `∃c>0`）；按其内部常数推算 `C ≥ e(K+1)+3 ≈ 8.85×10⁸`、`γ = 12(C+1) ≈ 1.06×10¹⁰`，若把误差压到 1/64 只能给出 `δ ≳ 1.4×10⁻²⁰`（Banks 人类版给 `3.0×10⁻³`）——**差 17 个数量级**，但这是常数浪费不是逻辑缺口。② 解析输入**不是** Banks 用的经典 Hadamard 乘积，而是仓内自证的**局部圆盘部分分式展开**（`:693/:862`，Borel–Carathéodory，致谢 Anthropic），误差常数 `130200·2501·log q`；另加 Mathlib 的 `LFunction_ne_zero_of_one_le_re`。二者都是经典结论，但"非论文路线"的成分比 Wave 7A 记录的**多两处**。③ L3（独立 comparator）/L4（多内核）对**本适配版**仍未执行（沿用 Wave 7A 结论）。 |
| **全网质疑点对照** | 全部 9 条质疑（§1.2）逐项对照：**无一条构成对本仓版本的反例**；Tao 的三处"cheat"（D<0、排除 D=−1、辅助多项式不可约）在本仓版本中**都不需要**；`q=8` 只在 `q→∞` 的尾段被排除（`:8809 hqtop.eventually_ne_atTop 8`），未从最终命题中剔除；上游 openai/math 解析路线所依赖的"改编版 PrimeNumberTheoremAnd 子树"风险**不适用**（本文件唯一 `import Mathlib`）。 |
| **无 Siegel 零点（NSZ）红利** | **(a) 真实但有限**：有效 `L(1,χ) ≫ c/log q`、负判别式类数 `h(D) ≫ c√|D|/(π log|D|)` 变为无条件有效；哥德巴赫例外集常数由**无效变有效**（指数不变：Pintz 0.72 → Zhao 7/10 仍受零点密度/劣弧限制）；显式 1+2 阈值 `exp(exp(32.7))` **早已无条件有效**（BJS 2025 自带例外零点记账），NSZ 只改内部常数；**B13/Titchmarsh 不受益**（Drappeau 方向是"幂节省 ⟹ NSZ"，反向仅 GRH 已知）。**(b) 不触及奇偶障碍**：NSZ ⊊ GRH，而 Wave 4A 的 M1′ 对抗模型已证伪"GRH + Type-I/II ⟹ 单侧 Goldbach"；`parity_auditor` 复跑 `c* = 0.655331 < 1` 与 Selberg 地板 `σ₂=2` 均与 NSZ 无关。**反直觉副作用**：Siegel 零点若存在，Deuring–Heilbronn 反而给出更强的例外集界（Bhowmik–Grimmelt §6），NSZ 使该分支成为空集。 |
| **对主目标 1+1** | **零推进**。NSZ 不蕴含 1+1，不缩短任何已知 1+1 路线；它只把"例外零点"从 Siegel–Walfisz / Bombieri–Vinogradov 型误差项中删除。 |

---

## 1. 先验检索闸门（Prior-Art Search Gate）

> 依据组织决策 `ctx_decision_c6ff71b8`：**动手前先全网检索**。本轮检索时间 2026-11-30，原始抓取存于 `work/net/*.txt`（curl + 纯标准库 `h2t.py`）。

### 1.1 检索到的全部一手/二手来源

| # | 来源 | 性质 | 与本轮的关系 |
|---|---|---|---|
| S1 | **OpenAI, *Uniform exclusion of Landau–Siegel zeros***，2026-10-01，9 页（`openai/math` Apache-2.0；TeX→HTML 镜像 `wcook04.github.io/plectis-atlas/papers/…`） | 原始手稿 | 本仓 `FrontierNoSiegelZero` 的**唯一非经典数学来源**。Theorem 1 = `∃c>0` 使每个本原非主实特征（q≥3）的实零点满足 `(1−β)log q ≥ c`。Lemma 3 = 投影整数盒上的矩形插值。 |
| S2 | **W. D. Banks, arXiv:2610.15483**（2026-10-11，19 页） | 人类逐行重写 + 显式常数 | 论文 Prop 3.4 = 本仓 `:7720` 的假设（条件 (3.1)）；给出 `q₀=10¹⁰, δ₀=3.0×10⁻³`，并借 Lu–Zaman–Zhao（arXiv:2602.03626）对 `q≤10¹⁰` 的计算得到 `q≥3` 全域 `c=3.0×10⁻³`。自述"a computation that we have not verified"。 |
| S3 | **B. Kerr, arXiv:2610.21099**（2026-10-15） | 简化证明 | 用**鸽巢 + Masser** 替换插值行列式；即 Lemma 3 与 `:8189` 的行列式分析**可被绕过**——这是"该步非唯一路线"的独立证据。 |
| S4 | **B. Green, Hexagon 2610.00311v2**（2026-10-17，5 页） | 变体重写 | "mathematical arguments are all due to ChatGPT, prompted in various ways by the author. The text is entirely human-written."；v2 解耦两个参数以改进常数。 |
| S5 | **T. Tao, terrytao.wordpress.com 2026-10-19** | Green 版的公开草图 + 专家评论 | 明确"minor assumptions and cheats"：① 限制 D<0；② 排除 D=−1；③ 假装高次辅助多项式不可约。并指出**奇偶障碍**："the parity problem blocks such methods … said input comes from the polynomial method"。 |
| S6 | **V. Z. Guo, arXiv:2610.30476**；Hexagon 2610.00409（Frobenius 行列式版）、2610.00461（显式初等版） | 独立路线 | 全部未评审；Guo 给 `c=1/100`。 |
| S7 | **J. M. Reilly, Zenodo 10.5281/zenodo.23269527（reviewer-packet-v3）** | 机器核验包 | comparator + nanoda 双内核接受 openai/math 的 challenge；**独立形式化论文 Lemma 3**（`lean-checks/Lemma3.lean`）；把 OAI 的 Cor 4 换成论文 Lemma 3 路线后 challenge 定理仍被双内核接受（"rerouted proof"）；Arb 认证常数 `4.467×10⁻³`（配 LZZ）或 `3.399×10⁻³`（配 Platt）。**自述**："It is not a proof of the theorem, and none of the works above, this one included, has been refereed."；网络封锁说明（AF_VSOCK 未禁）。 |
| S8 | **grwtsk/openai-math#40 `[AUDIT.35]`** | 第三方审计需求单 | 给出**精确形式陈述**（与本仓主定理同形）；要求审计两条路线（几何/Bezout 与 解析/反序列）的闭包分离、`q=8` 处理、bounded-conductor 论证、c 的量词位置、hostile 变体。记录：解析路线依赖一个**本地改编的 PrimeNumberTheoremAnd 子树**（6,754 行，"semantic equivalence unreviewed"）。 |
| S9 | **newruntime.com 综述**（2026-11-08）+ MathWorld `Landau-SiegelZero` | 二手汇总 | "none are refereed"；"formal statement is narrower than the headline"；结果只排除 **1 附近的窗口**内的实零点，不排除 (0,1) 内全部实零点。 |
| S10 | **Bhowmik–Grimmelt, arXiv:2607.27282**（Analysis Mathematica 待刊） | 例外集综述 + 新结果 | §5.1 给出 **Gallagher Prop 5.2**（有/无 Siegel 零点两分支）；§6 "Throughout this section we assume that no Siegel zero exists"；§8 在稀疏 Hardy–Littlewood 猜想下推出无例外零点。 |
| S11 | **G. Zhao, arXiv:2511.05631v2** | 例外集当前最优 | `E(X)=O(X^{7/10})`，**常数无效**；同法给 `P(q)=O(q⁵)`。 |
| S12 | **Bordignon–Johnston–Starichkova, arXiv:2207.09452**（IJNT 2025）；Bordignon–Starichkova（Ramanujan J. 2024） | 显式 1+2 | 无条件 `N > exp(exp(32.7))`（摘要已核）；GRH 下 `N > exp(exp(15.85))`（**二手汇总，本轮未独立核验原文**）。 |
| S13 | **Drappeau, PLMS 2017（arXiv:1504.05549）**；Blomer–Drappeau arXiv:2005.13915；Drappeau–Fiorilli arXiv:2003.02201 | Titchmarsh / 色散 | "any better error term would immediately improve our knowledge on Siegel zeros"；GRH ⟹ 幂节省；Drappeau–Fiorilli 明确"把上界变成渐近需要排除 Landau–Siegel 零点"。 |
| S14 | **Matomäki–Merikoski, IMRN 2023（arXiv:2112.11412）** | 零点存在时的奇偶信息 | 若 Siegel 零点存在，则 `Σ_{n≤X}Λ(n)Λ(n±h)` 对 `h=O(X)` 一致有渐近；Cor 1.2：单个偶数倍数的弱 Goldbach 渐近即可排除零点。 |

### 1.2 质疑点清单（红队对照表，结论见 §3.3）

| Q# | 质疑（出处） | 本轮核对结论 |
|---|---|---|
| Q1 | 形式陈述比标题窄？（S9） | 本仓主定理（`:8957`）**比论文更宽**：全体 `q≥1`、全体 `χ²=1`（含主特征、非本原），窗口 `1−c/log(q+2)<β<1`。收窄风险不在陈述。 |
| Q2 | 只排除 1 附近窗口，不排除全部实零点（S9） | 属实且**与经典表述一致**；Lean's `LFunction_ne_zero_of_one_le_re` 已排除 `Re s ≥ 1`，故"无 Siegel 零点"= 经典含义。 |
| Q3 | `q=8`（即 `Q(√d)=Q(√2)`）被排除？（S8） | 仅在反序列 `q→∞` 的尾段排除（`:8809`），最终命题**含 q=8**。 |
| Q4 | Tao 的三处 cheat（S5） | 本仓版本**都不需要**：域构造对 d 的两种符号统一处理（`norm_of_sq_eq_real` + `|d|≤q`）；`d=−1` 不被排除（唯一排除是 `Q(√d)=Q(√2)`，即 `d=2, q=8`）；全程**不假设任何辅助多项式不可约**（插值走论文 Lemma 3 路线，不走 Bezout/resultant 路线）。 |
| Q5 | Banks 的小模数计算未独立验证（S2） | 属实。本仓版本**不使用任何数值计算**，`q<q₀` 由 `exists_gap_bounded_moduli`（`:3247`，有限多个模数 + `L(1,χ)≠0` 的紧性）处理，与 LZZ 无关。 |
| Q6 | 常数无效/不可计算（S2, S9） | 本仓定理**只断言存在性**；内部常数可推算（§4.1），量级 `10⁻²⁰`，比 Banks 差 17 个数量级。 |
| Q7 | 解析路线依赖改编版 PNTAnd 子树（S8） | **不适用**：`FrontierNoSiegelZero` 唯一 `import Mathlib`；Mertens 段（`:2792-2993`）注明改编自 `PrimeNumberTheoremAnd/IEANTN/Mertens.lean@c39a751`，但在仓内自包含。 |
| Q8 | "尚无人类数论学家审阅"（S7, S9） | 属实。本轮把承重链**完整还原成人类可读证明**（§2），并对可判定断言做独立数值抽检（§3.4），但这**不等于**同行评审。 |
| Q9 | 两条证明路线是否只是重复包装（S8） | 本仓只保留**解析/反序列**路线；openai/math 的几何/Bezout 路线（`exists_absolute_real_zero_gap`）**不在本文件内**。多样性因此低于上游（单路线）。 |

---

## 2. 人类可读数学还原：从 `:7720` / `:8189` 到主定理

### 2.0 承重链依赖图

```
[解析输入]  :1190 combined_logDeriv_upper  ──►  :2741 positive_prime_mass_of_logDeriv_upper
                 │                                   │
                 ▼                                   ▼
        :3134 source_analytic_lemma  ──►  :6364 source_given_determinant_finite_lower_of_real_zero
                 │                                   │
                 ▼                                   ▼
        :3247-3322 有限模数/反序列  ──►  :8189 source_character_global_greedy_determinant_master_bounds
                                                     ▲
[代数输入]  :2536 Frobenius 符号  ──►  :4271/:4348 双二次算术  ──►  :5553 固定贪心行列式整除
                                                     │
[插值输入]  :7720 Lemma3.interpolation ──► :7973 rectangle ──► :8068 bridge_main ──► :8164
                                                     │                                   │
                                                     ▼                                   ▼
                                          :6723 global_source_rectangle_pivot_bounds（用 :8164）
                                                     │
                                                     ▼
                              :6523 normalized_master_bound ──► :8595 uniform_master_bound
                                                     ▲                       ▲
                              :8628 exists_fixed_parameters_not_eventually_uniform_bound（选 H,γ）
                                                     │
                                                     ▼
                    :8715 source_real_zero_uniform_master_bound ──► :8791 dirichlet_real_zero_bound
                                                     │
                                                     ▼
                    :8912 no_siegel_zero_of_primitive_gap ──► :8957 Conjectures.Goldbach.FrontierNoSiegelZero
```

**关键观察**：`:8189` 是**汇聚点**——它的陈述同时包含（i）Archimedean 上界、（ii）Frobenius 整除、（iii）有限位下界、（iv）`S₁`/`S₂` 主元界、（v）主不等式。**Lemma 3 只进入 (iv)**：它提供"矩形内的行张成 `⊤`"，从而迫使所有贪心主元都落在矩形里（权重 ≤ `96H^{2/3}U`）。其余四块来自经典解析数论 + 双二次域 Frobenius。

### 2.1 解析输入：实零点强制的素数偏置

**定理 2.1（`:1190 combined_logDeriv_upper`）** 存在绝对常数 `K>0`，对 `q≥3`、本原非主实特征 `χ`、实零点 `β∈(0,1)`、`1<s≤2`：
```
Re( −ζ′/ζ(s) − L′/L(s,χ) ) ≤ K log q + 1/(s−1) − 1/(s−β).
```
*Lean 实现*：`dirichlet_disk_expansion`（`:991`）给出**局部**展开：存在 `Z ⊂ closedBall(2, 22/25·15/8)` 含全部零点，
```
‖ L′/L(s,χ) − Σ_{ρ∈Z} ord(ρ)/(s−ρ) ‖ ≤ (130200·2501)·log q   （1<s≤2）
```
配合（a）`χ.LFunction_ne_zero_of_one_le_re` ⟹ `Re ρ < 1`；（b）`logDeriv_re_lower`（`:1090`）：每个极点项实部非负，`β∈(1/2,1)` 时 `β∈Z` 且阶 ≥1；`β<1/2` 时 `(s−β)^{-1} ≤ 2` 给出更松但仍成立的界；（c）`exists_upper_bound_zeta_logDeriv_re`（`:1171`）`−ζ′/ζ(s) ≤ 1/(s−1)+C`。取 `K = 130200·2501 + C + 2`。
> **与 Banks 的差别**：Banks 用**全平面 Hadamard 乘积**（Davenport Ch.12）；本仓用**圆盘内 Blaschke 分解 + Borel–Carathéodory**（`:693 logDeriv_partial_fraction_unit`：在 `closedBall(0,1)` 上 `f = P·g`，`P` 为零点因子积，Jensen 给 `Σ ord ≤ log B/log(12/11)`，边界估计 `‖g‖ ≤ B(25/2)^K`，再对无零点的 `g` 用 `norm_logDeriv_of_zeroFree_ball`（常数 4200）得 `|g′/g| ≤ 4200·31 log B = 130200 log B`）。**结论经典，证明是新的**（仓内致谢 Anthropic, PBC）。

**推论 2.2（`:3134 source_analytic_lemma`）** 存在 `C>0`：对 `X≥3`，
```
Σ_{p≤X, χ(p)=1} log p / p  ≤  C log q + C·(1−β)(log X)²,
Σ_{H<p≤X, p∤2q, χ(p)=−1} log p / p  ≥  log X − C log q − C·(1−β)(log X)² − C_H.
```
证明：取 `s = 1+1/log X`，`−ζ′/ζ − L′/L = Σ Λ(n)(1+χ(n))/n^s ≥ (2/e)Σ_{p≤X,χ(p)=1} log p/p`（`:2636`+`:2684`），`1/(s−1) − 1/(s−β) ≤ (1−β)(log X)²`（`:2718`）；再减去 `p|q` 的贡献（`Σ_{p|q} log p/p ≤ log q`，`:3018/:3025`）与 `p≤H` 的贡献（Mertens，`:2982`）。

**推论 2.3（`:3234–3322`）** 若不存在 `c>0` 使 `(1−β)log q ≥ c` 对所有本原非主实特征成立，则存在序列 `q_n→∞`、`χ_n`、`β_n`（本原、非主、实、零点）使 `δ_n := (1−β_n)log q_n → 0`。
证明：固定模数 `q` 的情形由 `exists_radius_LFunction_ne_zero_fixed_modulus`（`:3215`，`L(1,χ)≠0` + 有限多个 `χ`）给出正下界；对 `Q` 归纳取最小值（`:3247`）；再用 `exists_small_gap_large_modulus`（`:3270`）对每个 `n` 取 `q_n > n` 且 `δ_n < 1/(n+1)`。

### 2.2 Lemma 3（`:7720`）——人类可读还原

**引理 2.4（插值）** 设 `A: ℂ⁴ → ℂ³` 满射，`ker A = ℂc`，`c` 的四个坐标在 `ℚ` 上线性无关。`N≥1`，整数 `t₁,t₂,t₃` 满足
```
t_j ≥ 3(N−1),        ∏_{j=1}^{3} (t_j − 3(N−1) + 1) > (4N−3)⁴.            (3.1)
```
记 `E_N = {0,…,N−1}⁴`，`𝒫_t = {B ∈ ℂ[z₁,z₂,z₃] : deg_{z_j} B ≤ t_j}`。则求值映射 `B ↦ (B(An))_{n∈E_N}` 从 `𝒫_t` 到 `ℂ^{E_N}` **满射**。

**证明（逐步对应 Lean）** 反设不满射。

1. **对偶权**（`:7734` → `exists_annihilator :7527`）：存在 `v ≠ 0` 使 `Σ_n v_n B(An) = 0` 对所有 `B∈𝒫_t`。令 `S = {n : v_n ≠ 0} ≠ ∅`。
2. **多面体**（`:7739-7742`）：`P = conv S ⊂ [0,N−1]⁴`，`𝒦 = 4P ⊂ [0,4(N−1)]⁴`，故 `#(𝒦∩ℤ⁴) ≤ (4N−3)⁴`（`:7756-7768`，**计数步**）。
3. **消失多项式**（`:7769` → `exists_vanishing :7586`）：由 (3.1)，`dim{deg_j ≤ b_j} = ∏(b_j+1) > (4N−3)⁴ ≥ #(𝒦∩ℤ⁴)`（`b_j = t_j − 3(N−1)`），故存在 `R ≠ 0`，`deg_j R ≤ b_j`，`R(Am)=0` 对 `m∈𝒦∩ℤ⁴`。
4. **最近格点**（`:7790-7806` → `exists_lattice_nonvanishing :7643`、`exists_nearest :6996`）：`R∘A ≠ 0`（`A` 满射），非零多项式在 `ℤ⁴` 上不恒零（`funext_set` + `MvPolynomial.funext`），取 `W = {m∈ℤ⁴ : R(Am)≠0}`。取 `m∈W` 使 `dist(m,𝒦)` **最小**，`y∈𝒦` 为最近点，`h = m−y ≠ 0`（否则 `R(Am)=0`）。变分不等式 `h·(x−y) ≤ 0`（`∀x∈𝒦`）由 `p1_var_ineq`（`:6964`）给出。
5. **支撑面**（`:7810` → `quarter_mem_face :7058`）：对 `v∈P` 取 `x=4v` 得 `h·v ≤ h·(y/4)`，故 `y/4 ∈ G := {v∈P : h·v = max_P h·}`。`h≠0` ⟹ `G` 含于一张超平面，`dim ≤ 3`。
6. **重顶点**（`:7814-7820` → `exists_heavy_vertex :7133`）：Carathéodory（`eq_pos_convex_span_of_mem_convexHull` + `finrank ≤ 3` ⟹ `≤4` 个顶点）给 `y/4 = Σλ_j u_j`，`u_j∈S∩G`，某 `λ_j ≥ 1/4`；取 `u := u_j`，则 `y − u = Σ(4λ_j − [j])u_j ∈ 3P`。
7. **面外消灭**（`:7822-7843` → `closer_point :7209`）：对 `n∈S∖G`，令 `y′ = y+n−u ∈ 3P+P = 4P`，`m′ = m+n−u = y′+h ∈ ℤ⁴`。由 `h·(u−n)>0`，取 `z_η = y′+η(y−y′)∈𝒦`，`‖m′−z_η‖² = ‖h‖² − 2η h·(u−n) + η²‖u−n‖² < ‖h‖²`，故 `dist(m′,𝒦) < dist(m,𝒦)`，由 `m` 的极小性得 `R(A(m+n−u)) = 0`。
8. **整数超平面**（`:7845-7848` → `exists_int_hyperplane :7279`）：`S∩G` 的整点差向量张成 `ℚ`-空间 `V ≤ ker(v ↦ Σh_i v_i)`，`V ≠ ℚ⁴`（`h≠0`），取 `f ≠ 0` 使 `V ≤ ker f`，清分母得 `0≠r∈ℤ⁴`、`k∈ℤ` 使 `r·s = k`（`∀s∈S∩G`）。由 `c` 的 `ℚ`-线性无关得 `r·c ≠ 0`（`int_comb_ne_zero :7341`）。
9. **Lagrange 插值**（`:7850-7851` → `exists_lagrange :7380`）：`A|_{ℋ}`（`ℋ={r·v=k}`）是仿射双射（`r·c≠0` ⟹ 每条平行于 `ker A` 的仿射直线恰交 `ℋ` 一次）。取 `i₀` 使 `r_{i₀}≠0`，令 `λ_i(z)`（`i≠i₀`）为 `(A|_{ℋ})^{-1}` 的坐标函数，则 `λ_i(An)=n_i`（`n∈ℋ`）。令
   ```
   Q(z) = ∏_{i≠i₀} ∏_{0≤a<N, a≠u_i} (λ_i(z) − a)/(u_i − a).
   ```
   `totalDegree Q ≤ 3(N−1)`；`Q(Au)=1`；对 `n∈(S∩G)∖{u}`，若所有 `i≠i₀` 坐标相同则 `r·(n−u)=r_{i₀}(n_{i₀}−u_{i₀})=0` 迫使 `n=u`，故存在 `i≠i₀` 使 `n_i≠u_i`，对应因子为零。
10. **乘积与矛盾**（`:7853-7889`）：`B(z) := Q(z)·R(z + A(m−u))`（`exists_translate :7675`）满足 `deg_j B ≤ 3(N−1) + b_j = t_j`，故 `B∈𝒫_t`。代入对偶关系：面外项由第 7 步为零，面内非 `u` 项由第 9 步为零，仅剩 `v_u·R(Am) ≠ 0`。矛盾。∎

**推论 2.5（Cor 4 / `:7973 rectangle`）** 对 `1≤H≤N`，置 `U = N^{4/3}`，`T₁ = 32H^{2/3}U`，`T₂=T₃=32H^{-1/3}U`，则 `α_j ≤ T_j` 的单项式行 `((An)^α)_{n∈E_N}` 张成 `ℂ^{E_N}`。
证明（`cor4_real :7909` + `cor4_budget :7947`）：`H≤N` ⟹ `T_j ≥ 32N`；`T₁T₂T₃ = 32³N⁴`；`⌊T_j⌋+1−3(N−1) > T_j−3(N−1) ≥ T_j/2`，故 `∏(⌊T_j⌋−3(N−1)+1) > T₁T₂T₃/8 = 4096N⁴ > (4N−3)⁴`。∎
> **常数 32 的来源**：`4096 = 32³/8`；真正需要的是 `∏(b_j+1) > (4N−3)⁴ ≈ 256N⁴`，即每方向次数至少 `4^{4/3} ≈ 6.35·N^{4/3}`。32 是 `H`-权重比 `T₁/T₂ = H` 的**人为余量**，对最终矛盾无害（只用到 `S₂/S₁ ≤ 1/12`）。

**桥接（`:8068 bridge_main` → `:8164 actual_biquadratic_rectangle_span`）** 取 `K = ℚ(a,b)`，`v = (1,a,b,ab)` 为 `ℚ`-基，`σ(a)=−a, σ(b)=b, τ(a)=a, τ(b)=−b`。令 `A` 为三行矩阵 `(1,a,b,ab), (1,−a,b,−ab), (1,−a,−b,ab)`（`:6878 source_same_witness_hyperplane` 给出 `D : Basis (Fin 3) ℂ (ker biquadraticForm)`，其核向量 `c = biquadraticCoefficients = (1, a⁻¹, −b⁻¹, −(ab)⁻¹)`，与论文 `ξ=(ab,b,−a,−1)` 相差常数因子 `ab`）。`A` 的行在 `ℂ` 上线性无关（`hrows.rank_matrix`），`finrank range = 3` ⟹ 满射；`ker A = ℂc`；`c` 的坐标 `ℚ`-线性无关（`biquadraticCoefficients_linearIndependent_map :6857`）。`bridge_descent`（`:8021`）把"`ℂ` 上张成 `⊤`"降为"`K` 上张成 `⊤`"（若 `K`-张成 ≠ `⊤`，取 `F ≠ 0` 使张成 ⊆ `ker F`，构造 `G = Σ_j φ(λ_j)·proj_{ν(j)}` 消去 `f '' S` 但在 `e_{ν(j₀)}` 上非零，矛盾）。于是对**任意**单射 `n : κ ↪ (Fin 4 → Fin N)`，
```
span_K { (θ_j^{α₀} σ(θ_j)^{α₁} στ(θ_j)^{α₂})_j : α_j ≤ T_j } = ⊤,   θ_j = Σ_i n_{j,i}·(1,a,b,ab)_i.
```

### 2.3 加权贪心行列式与 Frobenius 素数幂整除

**构造（`:5505`、`:5553`、`:5741`）** 令 `w(α) = α₀ + Hα₁ + Hα₂`，`s = weightedJetIndices H (N⁴−1) = {α : w(α) ≤ N⁴−1}`（`:5133`）。取 `e : ℕ ≃ (Fin 3 → ℕ)` 使 `w∘e` 单调（`exists_global_weight_sorted_jet_equiv :8400`）。按序保留使 `K`-张成增大的行（`greedyPivots :4962`）。因 `θ` 单射，`Vandermonde(θ)` 非零（`jet_weight_ball_span_eq_top :5430`），故前 `s.card` 行张成 `⊤`，恰得 `M := N⁴` 个主元 `α_1,…,α_M`，每个 `w(α_i) ≤ N⁴−1`，且 **权重更小的行落在更早主元的张成中**（`smaller_weight_mem_span_earlier_retained_rows :5419`）。记
```
Δ = det(R_{α_i})_{i≤M} ∈ 𝒪_K∖{0},   S₁ = Σα_{i,0},   S₂ = Σ(α_{i,1}+α_{i,2}).
```
`Δ ≠ 0` 由 `det_ne_zero_of_linearIndepOn_rows`（`:5286`）；`Δ∈𝒪_K` 由 `integral_jet_matrix_lift`（`:4574`，`θ_j` 整性来自 `biquadratic_monomials_integral :1241`）。

**引理 2.6（Frobenius 合同；`:2536` + `:1837/:1872` + `:4271`）** 设 `p` 素、`p ∤ 2q`、`χ(p) = −1`，`p > H`。则 `∀t∈𝒪_K: t^p ≡ g_p(t) (mod p𝒪_K)`，其中 `g_p = σ`（若 `(2/p)=1`）或 `στ`（若 `(2/p)=−1`）。
*Lean*：在 `L = ℚ(ζ_{8q})` 中 `p` 非分歧（`cyclotomic_isUnramifiedIn :1864`），`exists_integer_frobenius_congruence`（`:1837`，Galois 交换 ⟹ 各素理想上的算术 Frobenius 是同一元素 `arithFrobAt`，且 `prime_dvd_pow_sub_arithFrobAt`）给 `σ_p` 使 `t^p ≡ σ_p(t) (mod p𝒪_L)`；`arithFrob_map_character_eigenvector`（`:2519`）+ `galEquivZMod_arithFrob`（`:2496`）给 `σ_p(a) = χ(p)·a = −a`；限制到 `K`（`sqrtPair_frobenius_directions :1712`）后 `σ_p|_K ∈ {1,σ,τ,στ}`，而 `a ↦ −a` 排除 `1` 与 `τ`，故 `σ_p|_K ∈ {σ, στ}`；`frobenius_congruence_descends`（`:1684`）把同余降到 `𝒪_K`。
> **要点**：正是"χ(p)=−1 ⟹ Frobenius ∈ {σ,στ}"使替换后的因子仍落在**三个变量** `{θ, σθ, στθ}` 之内；若 `χ(p)=1`，Frobenius ∈ `{1,τ}`，而 `τ(θ)` **不是**变量之一（数值已验证，§3.4 C 节），该素数不可用（与 Banks Remark 7.2(ii) 一致）。

**引理 2.7（素数幂整除；`:4482/:4516/:4539/:4615`）** 对上述 `p`，`Δ ∈ p^{E_p}𝒪_K`，`E_p = Σ_i ⌊α_{i,0}/p⌋`。
证明：写 `α_{i,0} = pk + r`（`0≤r<p`），把第 `i` 行的第一个因子 `θ^{pk}` 换成 `θ^r(θ^p − g_pθ)^k`。二项式展开（`replacement_row_expansion :4445`）给出**精确恒等式**
```
R̃_i = R_i + Σ_{m=1}^{k} (−1)^m C(k,m)·R_{α_i − pm e₁ + m e_j},      j = 2 或 3（依 g_p）.
```
右端各行的权重为 `w(α_i) − m(p−H) < w(α_i)`（`p>H`，`replacement_row_sub_mem :4461`），故落在更早主元的 `K`-张成中；于是 `(R̃_i) = L·(R_i)`，`L` 下三角、对角 1（`exists_lower_triangular_replacement :4395`），`det(R̃) = det(R) = Δ`（`determinant_dvd_of_earlier_row_replacement :4422`，在 `𝒪_K → K` 的单射下比较行列式，**不需要 L 的整性**）。另一方面 `R̃_i` 的每个元素 ∈ `p^k𝒪_K`，提出 `p^{Σk}` 得证。∎
> **红队确认**：`det(R̃)=det(R)` 的论证在**非主理想环**上仍成立：等式先在域 `K` 中成立（`Matrix.det_mul` + 下三角行列式），再用 `RingOfIntegers.coe_injective` 拉回 `𝒪_K`；整除性则直接由 `R̃` 的元素给出。与论文 (5.5) 及其脚注一致。

### 2.4 两条界与主不等式（`:8189`）

**(A) Archimedean 上界**（`:6059/:6086/:6116` + `:5903`）：对每个嵌入 `ν:K↪ℂ` 与 `n∈E_N`，`|ν(θ_n)| ≤ (N−1)(1+√|d|)(1+√2) ≤ 8N√q`（`norm_biquadratic_box_le :5961`，用 `|d|≤q`）。行范数 ≤ `√M (8N√q)^{|α|}`，Hadamard（`norm_det_le_prod_norm :5841`）+ 四嵌入平均：
```
¼ log|Nm Δ| ≤ ½ M log M + (S₁+S₂)(log N + ½ log q + log 8).                 (5.1)
```
**(B) 有限位下界**（`:6197/:6327/:6364`）：`p^{4E_p} | Nm Δ ∈ ℤ∖{0}`，`⌊x⌋ ≥ x−1`，Chebyshev `Σ_{p≤U} log p ≤ (log 4)U`：
```
¼ log|Nm Δ| ≥ Σ_{p≤U adm} E_p log p ≥ S₁·Σ_{p≤U adm} log p/p − (log 4)·M·U.   (5.6)
```
代入推论 2.2（取 `X=U`，`δ=(1−β)log q`）：
```
¼ log|Nm Δ| ≥ S₁(log U − C log q − Cδ (log U)²/log q − C_H) − C·M·U.        (5.7)
```
**(C) 主元界**（`:6723` → `weighted_pivot_bounds :4917`）：由 `bridge_main`，矩形内的行张成 `⊤`，且矩形行权重 ≤ `96H^{2/3}U`；`finiteGreedyPivots_weight_le_of_spanning_cutoff`（`:6631`，分 `B₀≤B` 与 `B≤B₀` 两种情形）⟹ **所有主元都在矩形内**，故 `α_{i,1}, α_{i,2} ≤ ⌊96t⌋`（`t = H^{-1/3}U`）。重数界 `Q₀ = (⌊96t⌋+1)² ≤ 97²t²`；对第一坐标计数（`card_sq_le_twice_mul_sum_add :4840` ⟹ `sum_lower_of_bounded_multiplicity :4877`）给 `S₁ ≥ M²/(2Q₀) − M/2`；`2Q₀ ≤ M`（`pivot_floor_count_eventually :4786`，`N≥18818`）⟹
```
S₁ ≥ M·H^{2/3}·U/(4·97²),        S₂ ≤ 192·M·H^{-1/3}·U.                   (4.4)
```
**(D) 归一化**（`:6523 normalized_master_bound`，纯环恒等式）：把 (5.1)(5.7) 相除并用 `log N = ¾ log U`、`M = U³`：
```
1 ≤ ¾(1+S₂/S₁) + (C + ½(1+S₂/S₁))·ℓ/log U + Cδ·log U/ℓ
      + (C_H + (1+S₂/S₁)log 8)/log U + (C·M·U + ½M log M)/(S₁ log U),      (6.2)
```
其中 `ℓ = log q`。再（`:8595 uniform_master_bound`）用 `S₂/S₁ ≤ 1/12`（`pivot_ratio_le_one_twelfth :8540`，`H ≥ 12·192·4·97² = 86713344`）与 `determinant_error_le`（`:8577`）：
```
1 ≤ 13/16 + (C+13/24)·ℓ/log U + Cδ·log U/ℓ + (C_H + 13/12·log 8)/log U
      + C/(D log U) + 3/(2DU),           D = H^{2/3}/(4·97²) ≈ 5.205.      (6.3)
```

### 2.5 终局（`:8628` → `:8715` → `:8791` → `:8912` → `:8957`）

1. 取 `H = 86713344`（`:8628`）。
2. 取 `γ = 12(|C|+1)`（`exists_gamma_second_term_bound :8499`），则 `(C+13/24)/(4γ/3) < 1/16`。
3. 对反序列取 `N = ⌈q^γ⌉`，`U = N^{4/3}`：沿 `q→∞` 有 `log U/log q → 4γ/3`（`tendsto_log_scale_natCeil_rpow_div_log :8477`），`δ→0`，`1/log U → 0`，`1/U → 0`。代入 (6.3) 得 `1 ≤ 13/16 + 1/16 + 0 = 7/8`（`not_eventually_master :8430`），矛盾。⟹ **`:8791`**：存在 `c>0` 使所有本原非主实特征（`q≥3`）的实零点满足 `c ≤ (1−β)log q`。
   - `q=8` 的处理：`hfield`（`Q(√d) ≠ Q(√2)`）由 `characterField_ne_sourceSqrtTwoField_of_ne_eight`（`:8684`）在 `q≠8` 时给出，而反序列 `q→∞` Eventually `q≠8`（`:8809`）。
   - `N ≥ H` 与 `N ≥ 18818` 由 `hNtop.eventually_ge_atTop` 保证。
4. **降到任意模数与主特征**（`:8912 no_siegel_zero_of_primitive_gap`）：`χ²=1` ⟹ `χ` 取实值（`real_of_square_one :8852`）；`χ=1` 时用 `principal_window`（`:8898`，`ζ` 在 1 附近无零点）经 `LFunction_modOne_eq` 处理；`χ≠1` 时取本原化 `χ.primitiveCharacter`（`changeLevel_primitiveCharacter`），其模数 ≥3（`level_lower_bound :8861`），并用 `LFunction_changeLevel`（`changeLevel_nonzero :8874`：因子 `1−χ(p)p^{−β} ≠ 0`，因 `|χ(p)p^{−β}| ≤ p^{−β} < 1`）把非零点性传回原模数。常数取 `c := min u (min 1 d · log 2)`（`u` 为本原常数，`d` 为 `ζ` 的零点自由半径），并用 `log(q+2) ≥ log 2`、`q ≥ χ.conductor` 处理模数。
5. **`:8957`**：与上式合并（`hbound` 的量词顺序与 `PrimitiveGap` 一致）。∎

---

## 3. 红队逐项验真

### 3.1 命题保真（Lean ↔ 论文 ↔ Banks）

| 断言 | Lean | 论文 / Banks | 判定 |
|---|---|---|---|
| Lemma 3 假设 | `:7721-7726`（`A` 满射、`ker A = ℂc`、`c` 的坐标 `ℚ`-线性无关、`t_j ≥ 3(N−1)`、`(4N−3)⁴ < ∏(t_j−3(N−1)+1)`） | 论文 Lemma 3；Banks Prop 3.4 (3.1) | **逐字一致** |
| Lemma 3 结论 | `Function.Surjective (fun B : Pt t => fun n => eval (A (cast n)) B)` | "evaluation map … is surjective" | **一致**（`Pt` = `degreeOf j ≤ t j`） |
| 矩形常数 | `:7983-7985`：`32 H^{2/3}N^{4/3}`、`32 H^{-1/3}N^{4/3}` | 论文 Cor 4 / Banks Cor 3.5 | **一致** |
| 核向量 | `c = (1, a⁻¹, −b⁻¹, −(ab)⁻¹)`（`:6779`） | `ξ = (ab, b, −a, −1)` | **相差常数因子 `ab`**（同一核） |
| 主元权重上界 | `96 H^{2/3}U`（`:8267` 上下文） | 论文 Lemma 6 / Banks Lemma 4.1(b) | **一致** |
| `S₁,S₂` 界与常数 | `1/(4·97²)`、`192`（`:8267-8268`） | Banks Lemma 4.2 `(4·97²)^{-1}`、`192` | **一致** |
| `H` 的阈值 | `86713344`（`:8540`） | Banks `9216·97² = 86713344` | **一致** |
| Archimedean 常数 | `8N√q`（`:5971`） | Banks Lemma 5.1 `8N√q` | **一致** |
| Chebyshev 常数 | `log 4`（`:8251`） | Banks 用 `2` | Lean 版**略优**（`log 4 ≈ 1.386 < 2`） |
| 主不等式常数 | `13/16, 13/24, 13/12`（`:8595`） | Banks (7.3) `13/12` | **一致** |
| 终局矛盾 | `13/16 + 1/16 = 7/8`（`:8430`） | 论文 `7/8`；Banks `3/16 ≤ … + 3/32` | **一致**（Banks 走更紧的 `3/16` 路线） |

### 3.2 逐项红队审问（潜在退化 / 边界 / 常数 / 语义）

| R# | 审问 | 结论 | 证据 |
|---|---|---|---|
| R1 | `Pt t` 是否真的等价于"各变量次数 ≤ t_j"？零多项式的 `degreeOf` 为 0 会不会造成假满射？ | **无风险**：`t_j ≥ 3(N−1) ≥ 0`；`degreeOf` 对 0 取 0 只使 `0 ∈ Pt`，而 `0` 的求值向量为 0，不影响满射。 | `:6948` |
| R2 | `hbudget` 的 `(4N−3)⁴` 是否与 `Z.card` 的上界一致？ | **一致**：`Z ⊆ {0..4(N−1)}⁴` 逐坐标，`Int.card_Icc` 给出 `(4N−3)⁴`；Lean 用 `(4*(N:ℤ)−3).toNat ^ 4` 且 `4N−3 > 0`（`N≥1`）。 | `:7753-7768` |
| R3 | 最近点 `m` 的存在性：`W` 非空但 `dist(·,𝒦)` 是否有最小值？ | **成立**：`exists_nearest` 用 `W' = {m∈W : sqd m g(m) ≤ D}` 有限（`hfin`，坐标有界 `≤ r+1+D`）与非空（`m₀∈W`）取最小。 | `:6996-7055` |
| R4 | `y/4 ∈ G` 需要 `𝒦 = 4P` 恰为 `P` 的 4 倍缩放；`hmax` 中 `x=4v` 的用法 | **正确**：`h·(4v − y) ≤ 0 ⟹ h·v ≤ h·(y/4)`，而 `y/4∈P`。 | `:7073-7079` |
| R5 | Carathéodory 步：`exists_heavy_vertex` 是否真在**面**上做（而非整个 `P`）？ | **是**：输入 `hT` 保证 `T=F`（`S` 中使 `h·` 最大的点）全在超平面 `h·=const` 上，`vectorSpan ≤ ker f`，`finrank ≤ 3` ⟹ `card ≤ 4`。 | `:7133-7167` |
| R6 | `y − u ∈ 3P` 的系数非负性 | **正确**：`v_j = (4w_j − [j=i])/3 ≥ 0`（`w_i ≥ 1/4`），`Σv_j = 1`。 | `:7178-7205` |
| R7 | 第 7 步的严格下降是否用了 `u∈G` 与 `n∉G`？ | **是**：`hpos : 0 < h·(u−n)` 由 `huF.2` 与 `¬(∀s', h·p n < h·p s')` 推出。 | `:7824-7832` |
| R8 | 整数超平面：`T` 为空时？ | **已处理**（`T.eq_empty_or_nonempty`，空时取 `r=(1,1,1,1), k=0`）。 | `:7283-7286` |
| R9 | `r·c ≠ 0` 是否用到 `ℚ`-线性无关（而非 `ℝ`）？ | **是**：`Fintype.linearIndependent_iff` 在 `ℚ` 上。 | `:7341-7349` |
| R10 | Lagrange 的分母 `u_i − a` 非零？ | **是**：`a ∈ (range N).erase (u_i)`。 | `:7458-7462` |
| R11 | `Q` 的 `totalDegree ≤ 3(N−1)` 是否被误用为"各变量次数 ≤ 3(N−1)"？ | **正确**：`degreeOf_le_totalDegree` 给 `deg_j Q ≤ totalDegree Q`。 | `:7856-7865` |
| R12 | `R(z + A(m−u))` 的各变量次数是否不增？ | **是**：`exists_translate` 逐项证明 `degreeOf j ≤ degreeOf j R`。 | `:7675-7715` |
| R13 | 矩形行的 `α_j ≤ T_j` 与 `monomial_le_degreeOf` 的衔接 | **正确**：`d ∈ B.support ⟹ d_j ≤ degreeOf j B ≤ ⌊T_j⌋ ≤ T_j`。 | `:8014-8019` |
| R14 | `bridge_descent`：从 `ℂ`-满射降到 `K`-满射是否用了 `φ : K →+* ℂ` 单射？ | **是**：`map_eq_zero_iff φ φ.injective`。 | `:8061` |
| R15 | 贪心主元是否可能落在矩形之外（`S₁` 界的核心）？ | **不可能**：`finite_sorted_greedy_weight_le_of_spanning_cutoff`（`:6596`）显式分 `B₀ ≤ B` 与 `B ≤ B₀` 两种情形；`span_cutoff_eq_top_of_rectangle`（`:5266`）把矩形张成转成权重球张成。 | `:6646-6672` |
| R16 | `E_p = Σ⌊α_{i,0}/p⌋` 的整除是否在**环** `𝒪_K` 中（而非仅在 `K`）？ | **是**：`galois_derivative_determinant_mem_prime_power`（`:4539`）结论是 `∈ (span {p})^{Σ}`（理想成员），`Ideal.mem_span_singleton` 拉回元素整除。 | `:4539-4573` |
| R17 | `det(R̃) = det(R)` 是否需要 `L` 的整性？ | **不需要**（域中比较 + 单射拉回）。与论文脚注一致。 | `:4422-4444` |
| R18 | Frobenius 是否对 `𝒪_L` 的**所有**素理想 `𝔭|p` 是同一元素？ | **是**：`hcomm`（交换）⟹ `arithFrobAt_eq_of_under_eq`；`prime_dvd_pow_sub_arithFrobAt` 给 `p | t^p − σ•t`。 | `:1837-1863` |
| R19 | `σ_p(a) = χ(p)·a` 的推导是否依赖 `χ` 本原？ | **是**：`exists_squarefree_generator_frobenius_sign`（`:2536`）取 `hprim`、`hχ : χ.IsQuadratic`、`hne`。本原性在 `:8192` 作为假设传入。 | `:2536-2559` |
| R20 | Archimedean 界中的 `|d| ≤ q` 是否对**非本原**特征也成立？ | 不适用：`hfield` 分支只用于本原 `χ`（`hprim`），且 `discr(adjoin ℚ {a}).natAbs = q`（`:8201`）。 | `:8201` |
| R21 | `log|Nm Δ|` 是否可能为 0（`Δ` 为单位）？ | 不影响：两条界对任意非零整数成立；`Δ ≠ 0` 由线性无关保证。 | `:5286` |
| R22 | 解析输入：`β<1/2` 的回退是否削弱了 `1/(s−β)` 的贡献？ | **不削弱**：`logDeriv_re_lower` 给出 `(s−β)^{-1} − (E+2) ≤ Re L′/L`，对 `β<1/2` 用 `(s−β)^{-1} ≤ 2` 得同一形状（更松但成立），最终 `combined_logDeriv_upper` 形式不变。 | `:1090-1123` |
| R23 | 圆盘展开的假设 `‖L(w)‖ ≤ 2500q‖L(2)‖` 在 `closedBall(2, 24/25·15/8)` 上是否成立？ | **成立**：`Re w ≥ 2 − 1.44 = 0.56 ≥ 1/8`，`1+‖w‖ ≤ 5`，`norm_regularizedLFunction_le` 给 `≤ 25q(1+‖w‖)² ≤ 625q`，而 `‖L(2)‖ ≥ 1/4`（`one_fourth_le_norm_LFunction_anchor :483`）⟹ `625q ≤ 2500q·‖L(2)‖`。 | `:1009-1031` |
| R24 | `Z` 是否漏掉实轴上 `β∈(1/2,1)` 的零点？ | **不漏**：`closedBall(2, 1.65) ⊇ [0.35, 3.65] ⊃ (1/2,1)`；`hselected`（`:1039-1052`）显式断言 `β∈Z` 且阶 >0。 | `:1039-1052` |
| R25 | `q=8` 是否被永久排除？ | **否**：仅在 `q→∞` 尾段（`:8809`）。 | `:8806-8812` |
| R26 | 主特征 `χ=1`（`χ²=1` 的情形）是否被遗漏？ | **否**：`principal_window`（`:8898`）+ `LFunction_modOne_eq` + `changeLevel_nonzero`。 | `:8898-8911` |
| R27 | 非本原 `χ` 的处理是否要求 `β` 落在同一窗口？ | **是**：`changeLevel_nonzero` 对 `β<1`（`s≠1`）成立；窗口宽度用 `log(q+2)` 统一。 | `:8874-8894` |
| R28 | `hreal` 与 `χ²=1` 的等价方向 | `real_of_square_one`（`:8852`）把 `χ²=1` 化为实值；反向（实值 ⟹ 二次）由 `real_values_iff_quadratic`（`:2770`）在需要时使用。 | — |
| R29 | `hne : χ ≠ 1` 是否等价于"非主"？ | **是**（本原化后 `χ.primitiveCharacter ≠ 1`，否则 `χ=1`）。 | `:8935` |
| R30 | `c` 是否与 `q, χ, β` 无关？ | **是**：`c := min u (min 1 d · log 2)` 为闭项；量词顺序 `∃c, ∀q χ β`（`:8957`）。 | `:8917` |
| R31 | 结论是否被 `NeZero q` 之类的类型类守卫悄悄加强？ | `NeZero q` 对 `q=0` 排除；`q=0` 时 `ZMod 0 = ℤ` 无 DirichletCharacter 的标准语义，`DirichletCharacter ℂ 0` 在 Mathlib 中是平凡结构。**无实质影响**（经典命题对 `q≥1` 叙述）。 | `:8957` |
| R32 | `LFunction` 语义 | `DirichletCharacter.LFunction` 是 **Hurwitz-ζ 解析延拓**（Wave 7A 已双向核对）；`LFunction_eq_LSeries` 在 `Re s>1` 成立（`:2611` 用到）；非零性用 `LFunction_ne_zero_of_one_le_re`（`Re ≥ 1`）。**无级数/延拓混淆**。 | — |

### 3.3 全网质疑点逐项对照

见 §1.2 表 Q1–Q9：**全部通过**。需要强调的两点：
- **Q4（Tao 的 cheats）**：本仓版本的"三处 cheat"都不存在，但**替代成本**是引入了论文 Lemma 3 路线（OpenAI 原始的 `Cor 4` 走的是几何/Bezout 路线，见 Zenodo "rerouted proof"）。
- **Q9（路线多样性）**：本文件是**单路线**（解析/反序列），没有 openai/math 的第二条几何路线，因此"两条独立路线"这一上游卖点在本仓**不适用**。

### 3.4 数值抽检（纯标准库 Python）

脚本：`research_hub/explorations/scripts/wave8a_siegel_verify.py`（约 900 行，仅 `math/fractions/itertools`）。
输出：`wave8a_siegel_verify.out`（默认）——**40/40 PASS，54.3 s**；`wave8a_siegel_verify_full.out`（`--full`）——**47/47 PASS，220.5 s**（追加 N=3 满秩证书 6 个 + D2 全部 10 个实例）。

| 节 | 检查内容 | 结果 |
|---|---|---|
| **A** | `97²=9409`、`192·4·97²=7226112`、`12×=86713344=H=9216·97²`、`2·97²=18818`；`∀N≥18818` 的 `2(⌊96t⌋+1)² ≤ N⁴`；真实最小阈值 `N_min=1582`（Lean 的 18818 是**充分**条件）；`442.6 < H^{1/3} < 442.7`、`D ∈ (5.2050, 5.2073)`；Banks `ω=22`、`δ₀=81/(5888e^{3/2})=3.069556×10⁻³`、`C₁=0.99593`、`C₂=1.12042`；Lean `K ≥ 130200·2501+2 = 325630202` | 14/14 PASS |
| **B** | Lemma 3 预算：`(4N−3)⁴ < 4096N⁴`（N≤59 穷举）、`T_j ≥ 32N`；**满秩证书**：16 个 d（3,5,−1,−3,6,7,13,−5,10,15,17,21,−7,−11,33,−15）在 N=2, t=(11,11,11) 全部 `rank=16/16`（有限域约化，`√d,√2∈F_p`，如 `p=1000033`）；非对称 `t=(40,11,11)` 满秩；**锐性**：N=2 最小立方次数 `k_min=2`（要求 11），N=3 `k_min=4`（要求 24）⟹ 松弛 5.5–6.0 倍；维数障碍 `∏(k+1)<N⁴ ⟹ 秩<N⁴` 成立；`#(4P∩ℤ⁴)=(4N−3)⁴` 在 `P=[0,N−1]⁴` 时**取等**（计数步的界是精确的） | 11/11 PASS |
| **C** | `θ^p ≡ Frob(θ) (mod p)` 在 `Z[a,b]` 上：17 个 d × p<300，**6090 次基元检验全过**；`χ(p)=−1` 的 538 个素数 Frobenius ∈{σ,στ}，`χ(p)=1` 的 477 个 ∈{1,τ}；`τ(θ)∉{θ,σθ,στθ}`；Euler 判据 | 3/3 PASS |
| **D1** | N=2, H=1：10 个 d 全部 `|P|=16`、权重 ≤15、`Δ∈Z[a,b]∖{0}`、`Nm Δ∈ℤ∖{0}`（45–88 位），且 `下界 ≤ ¼log|Nm Δ| ≤ 上界`（此时 `E_p=0`，Frobenius 部分平凡） | PASS |
| **D2** | **N=3 精确算例**（Bareiss 无分式消元，char 0）：10 个实例 (d,H) = (3,5),(3,10),(5,5),(−1,5),(6,10),(7,5),(−3,10),(13,5),(−5,10),(15,5)，全部 `|P|=81`、七项标志全 1；非平凡指数 **`E₇=26, E₁₁=31, E₁₃=21, E₁₇=9, E₁₉=7, E₂₃=3`**；**`p^{E_p}｜Δ` 与 `p^{4E_p}｜Nm Δ` 精确成立**（`|Nm Δ|` 824–1741 位十进制）；替换行恒等式 (5.4) 逐元素精确成立、权重严格下降、`R̃` 元素 ∈ `p^kZ[a,b]`；`det(R̃)=det(R)`（首个非平凡素数用 Bareiss 精确比较，其余用 mod-q 一致性） | PASS |
| **B′（`--full`）** | N=3, t=(24,24,24) 满秩证书：d = 3, 5, −1, 6, 7, −3 全部 `rank=81/81`（p ≈ 10⁶，每例 ~8 s） | 6/6 PASS |
| **E** | `card² ≤ 2QΣa₀ + Q·card`（406,104 个子集穷举/抽样）；`pivot_lower_bound_quarter`；N=2 真实主元集的 `S₁,S₂` 界（**注：N=2 时右端远大于左端，非压力测试**） | 4/4 PASS |
| **F** | `normalized_master_bound` 环恒等式（精确有理数 300 组）；`13/16, 13/24, 13/12`；`13/16+1/16=7/8`；`γ=12(|C|+1) ⟹ (C+13/24)/(4γ/3) < 1/16` | 6/6 PASS |

**数值抽检的边界（诚实声明）**：
- `S₁ ≥ MH^{2/3}U/(4·97²)` 与 `S₂ ≤ 192MH^{-1/3}U` 的**真实非平凡区间是 `N ≫ H ≫ 1`**（`N⁴ > 181H`），在 N=2,3 的可计算规模下右端比左端大若干数量级，**不构成压力测试**；其正确性由 E 节的纯组合不等式 + B 节的矩形张成证书 + §2.4(C) 的逐步推导共同支撑。
- D2 的 `det(R̃)=det(R)` 对首个非平凡素数做**精确**比较，其余素数做 mod-q 一致性检验（可严格证伪，非证明）。
- 未做的事：N=4 的满秩证书（单项式数 64,000 × 256 点，纯 Python 超出时间预算）；对 8,963 行证明体的逐行人工重证（本轮只对**承重链**逐行还原）。

---

## 4. 无 Siegel 零点（NSZ）红利的定量边界

### 4.1 常数：机器版 vs 人类版

| 版本 | `c`（`(1−β)log q ≥ c`） | 适用范围 | 备注 |
|---|---|---|---|
| **Lean `FrontierNoSiegelZero`** | **无显式值**（`∃c>0`） | `q≥1`，全体 `χ²=1` | 内部常数：`K = 130200·2501 + C_ζ + 2 ≥ 325,630,202` → `C_b = (e/2)(K+1)+1` → `C = max(C_b, 2C_b+1) = e(K+1)+3 ≥ 8.85×10⁸` → `γ = 12(C+1) ≥ 1.06×10¹⁰`。若把 (6.3) 的误差项压到 `≤1/64`，得 `δ ≥ (3/16−1/64)·3/(4γC) ≈ 1.37×10⁻²⁰`（float）。 |
| **Banks arXiv:2610.15483** | `δ₀ = 3.0×10⁻³`（`81/(5888e^{3/2}) = 3.0696×10⁻³`） | `q ≥ 10¹⁰`；配 LZZ 计算得 `q≥3` | `H = 9216·97²`（与 Lean 相同）、`ω = 22`、`C₁ = 2e^{3/2}/9`、`C₂ = e^{3/2}/4`（本轮独立复算一致）。 |
| **Reilly（Arb 认证）** | `4.467×10⁻³`（配 LZZ）/ `3.399×10⁻³`（配 Platt） | 条件于论文证明 | H 留自由。 |
| **Lu–Zaman–Zhao arXiv:2602.03626** | `β < 1 − 1/(5 log q)` 排除 | `q ≤ 10¹⁰` | Banks 称"未独立验证"。 |

**结论**：机器验证版与人类版**差约 17 个数量级**（`10⁻²⁰` vs `3×10⁻³`），原因是解析常数 `130200·2501`（圆盘展开）经 `e(K+1)` 与 `γ = 12(C+1)` 两次放大。这是**常数浪费，不是逻辑缺口**；对下游"例外集有效常数"与"显式 1+2 阈值"的红利因此**几乎全部来自人类版**（Banks/LZZ），机器版的价值在于**定理本身被内核接受**。

### 4.2 (a) 对 B13 / Titchmarsh 的真实增益

| 方向 | 现状（文献） | NSZ 之后 | 判定 |
|---|---|---|---|
| **Titchmarsh 除数问题幂节省** | Drappeau 2017：**无条件幂节省 ⟹ 改进对 Siegel 零点的认识**（Siegel 零点贡献恒为负）；**GRH ⟹ 幂节省**。Blomer–Drappeau：无条件 `O(x(log x)^{-A})` "in a sense the best we can hope for"。 | **不自动获得幂节省**：反向蕴含只在 GRH 下已知。NSZ 只把"必须先跨过的那道墙"的一半移除。 | **B13 硬核零增益**（B13 需要的是固定模数双线性 Kloosterman 分数的幂节省，Siegel 零点从不是其障碍）。 |
| **Drappeau–Fiorilli 一阶矩** | 无条件给出 `a=1` 的负偏（`N ≤ e^{δ√log x}`），但"把上界变成渐近需要排除 Landau–Siegel 零点"。 | **渐近成立**。 | **正面红利**（具体常数需重做他们的证明）。 |
| **B13 / Kloosterman 分数** | Wave 7A：障碍是"指标 = 哥德巴赫数"（`|ϑ|A = MN` 饱和），与例外零点无关。 | 无变化。 | **零增益**。 |

### 4.3 (a′) 例外集有效常数与显式 1+2

| 目标 | 现状 | NSZ 之后 | 判定 |
|---|---|---|---|
| **哥德巴赫例外集 `E(X)`** | Pintz `X^{0.72}`（Acta Arith. 210, 2023）→ **Zhao `X^{7/10}`（arXiv:2511.05631v2），常数无效**。Bhowmik–Grimmelt §5.1：MV/Pintz 的幂节省需要零点密度估计，且**必须单独处理可能的 Siegel 零点**（Gallagher Prop 5.2 两分支）。 | **常数变为有效**；Prop 5.2 的第二分支（次主项 `𝔖(N,χ̃,χ̃)Γ(β̃)²/Γ(2β̃)N^{2β̃−1}`，其量级可与主项相当）**整支消失**。**指数不变**（限制来自零点密度估计与劣弧，GRH 才给 `X^{1/2+ε}`）。 | **中等红利**：有效性是实打实的（把"无效常数"变成"可计算常数"），但**不推进指数**。 |
| **反直觉副作用** | Bhowmik–Grimmelt §6："already in Pintz's work the Siegel zero case yields numerically stronger bounds for the exceptional set, since the Deuring–Heilbronn phenomenon forces all other L-functions to have their zeros away from 1"；Matomäki–Merikoski（IMRN 2023）：零点存在 ⟹ `ΣΛ(n)Λ(n±h)` 对 `h=O(X)` 一致渐近、Goldbach 计数可达期望主项的 ~2 倍。 | 这些"零点存在分支"的**更强界**成为空集。 | **NSZ 关闭了一条（以零点存在为前提的）可能更强的路**。 |
| **显式 1+2（Chen）** | **无条件**：`N > exp(exp(32.7)) ≈ 10^{6.9×10¹³}`（Bordignon–Johnston–Starichkova, IJNT 2025，摘要已核）；**GRH**：`N > exp(exp(15.85))`（Bordignon–Starichkova 2024，二手汇总，未独立核验）。现代显式证明自带例外零点记账。 | 阈值**内部常数**改善（不再需要最坏情形 Siegel 零点分支），**量级不变**（`exp(exp(·))`）。 | **小红利**。 |
| **本仓下游** | `ChenCoprimeShiftProducts`（37,621 行）`:1005-1027 quadratic_gap_at_level` 把 NSZ 转成 Grimmelt–Teräväinen §8.1 所需的"层 `P` 上的零点自由区"（`∃η>0, ∀P≥4, ∀κ≤η, ∀q≤P, χ²=1, 1−κ/log P ≤ β < 1 → L(β,χ)≠0`），**GT §8.1 本身未处理例外零点**。 | 该缺口**被 NSZ 填上**（`FixedModulusZeroClassSquare` 40,784 行 + 11 个传递依赖同样解条件）。 | **本仓最直接的红利**——但全部**条件于** NSZ（= 未评审手稿的机器验证版）。 |

### 4.4 (b) NSZ 能否触及奇偶障碍？—— `parity_auditor` 与 M1′ 检验

1. **逻辑强度**：NSZ（"无实零点"）⊊ GRH（"无零点"）⊊ "所有零点"；NSZ 甚至不排除 `Re s = 1` 附近的其他零点。
2. **M1′ 对抗模型（Wave 4A 定理 4A.3）**：存在伪 Möbius `M1′`（只在 `p > N/K` 的 Goldbach 素数上翻号），保持乘法性、GRH 级特征和与 Type-I 指标，却给出 `Z*/G ∈ [2.97, 6.32]`。⟹ **"GRH + Type-I/II" 推不出单侧 `Z ≤ (1−ε)G`**。NSZ 弱于 GRH，故**更不可能**。
3. **`parity_auditor.py` 复跑**（本轮）：
   - `--case huang_li_ehmu`（Huang–Li `EH(θ)+EH_μ(θ')` under GRH, θ=1/2）：`Phi0 = −0.525440`，`c* = 0.655331 < 1`，**"没有任何 P2 项分布水平能救"**，`θ'* = None`。
   - `--case selberg_floor`：`σ₂* ∈ [0.3589, 0.3589]`（`Phi0/T2`），Selberg 地板 `σ₂=2` 差 5.57 倍，**"即使完美的 `σ₂=1` 上界也差 2.79 倍"**，`c* = 0.618723`。
   NSZ 不改变上述任何输入：它们只依赖**筛权价格 `4/T` 与有限 `d`**（Wave 6B 的 `T_*(θ)=5/8−θ/6` 相图），与零点自由区无关。
4. **唯一被 NSZ 移除的"类奇偶"输入是例外零点本身**：Tao 明确指出"the parity problem blocks such methods … in this case, said input comes from the polynomial method"；Heath-Brown / Matomäki–Merikoski 表明**零点存在时**才有额外的奇偶信息。NSZ 恰恰宣布这个输入**不存在**。
5. **结论**：**NSZ 不触及奇偶墙**。1+1 仍需新的奇偶破缺机制（多项式法 / 自守移位卷积 / 函数域 Frobenius 等）。

### 4.5 红利边界总表

| 下游 | NSZ 的真实增益 | 量级 |
|---|---|---|
| 有效 `L(1,χ)`、类数 | `L(1,χ) ≫ c/log q`、`h(D) ≫ c√|D|/(π log|D|)` **无条件有效** | 从 `q^{-1/2}`（平凡有效）/ `q^{-ε}`（无效）到 `1/log q`（有效）——**质变** |
| 素数在 AP 中的分布 | 零点自由区 `1 − c/log q` 的一致形式 ⟹ Siegel–Walfisz 型估计常数有效 | 常数级 |
| 哥德巴赫例外集 | 常数**无效 → 有效**；Gallagher 第二分支消失 | 常数级（指数不变） |
| 显式 1+2 | 阈值内部常数改善 | 常数级（量级不变） |
| Titchmarsh / B13 | **零**（反向蕴含需 GRH） | — |
| Drappeau–Fiorilli 一阶矩 | 上界 → 渐近 | 质变（局部） |
| 奇偶障碍 / 1+1 | **零** | — |
| 本仓 `ChenCoprimeShiftProducts` 等 12 模块 / 70,832 行 | 从"条件于未处理例外零点"变为"条件于 NSZ" | 依赖链前移 |

---

## 5. 本轮新增死路 / 审计疑点（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §19）

| # | 死路 / 疑点 | 精确障碍 | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **8A-E1** | "机器验证版 `FrontierNoSiegelZero` 的常数可直接用于下游显式结果" | 常数**没有显式值**；按内部常数推算 `δ ≳ 1.4×10⁻²⁰`（Banks 人类版 `3.0×10⁻³`），差 17 个数量级。放大链：`130200·2501`（圆盘展开）→ `C = e(K+1)+3` → `γ = 12(C+1)` | ⚫ 源码常数逐级复算 | 显式下游应引用 Banks/LZZ 常数；机器版只用于"定理被内核接受"这一事实 |
| **8A-E2** | "承重链里唯一的非经典成分只有 `Lemma3.interpolation` + `:8189`" | **还有两处**：(i) 解析输入是**仓内自证的局部圆盘部分分式展开**（`:693/:862`，Borel–Carathéodory，致谢 Anthropic），**不是** Banks 的经典 Hadamard 乘积；(ii) `WeightedTorusJets.Mertens`（`:2792-2993`）改编自 `PrimeNumberTheoremAnd/IEANTN/Mertens.lean@c39a751`。二者都是经典结论且被内核检查，但"非论文路线成分"比 Wave 7A 记录的多两处 | ⚫ 源码 + 致谢段 | 引用时按"论文路线 + 仓内自证解析引理"表述 |
| **8A-E3** | "数值抽检可以压力测试 `S₁ ≥ MH^{2/3}U/(4·97²)`" | **不能**：该界的非平凡区间是 `N ≫ H ≫ 1`（`N⁴ > 181H`），N=2,3 时右端比左端大若干数量级。N=3 可算实例中 `E_p>0` 的指数（`E₇=26`）已是非平凡的 Frobenius 检验，但主元界本身在可算规模下**平凡** | ⚫ 实跑 | 主元界的正确性由组合不等式（E 节）+ 矩形张成证书（B 节）+ 逐步推导支撑 |
| **8A-E4** | "本仓版本有两条独立证明路线（几何/Bezout + 解析/反序列）" | **不成立**：本文件只含**解析/反序列**单路线；openai/math 的几何路线（`exists_absolute_real_zero_gap`，201 模块）不在本文件内。上游 issue #40 的"路线分离"卖点**不适用** | ⚫ 源码（`:8422-8840` 只有一条链） | 如需多样性，须另引入几何路线模块 |
| **8A-E5** | "Tao 的三处 cheat 意味着本仓版本也有隐藏假设" | **不成立**：D 的符号统一处理（`norm_of_sq_eq_real` + `|d|≤q`）；`d=−1` 不排除（唯一排除 `Q(√d)=Q(√2)`）；**全程无不可约性假设**（不走 resultant/Bezout） | ⚫ 源码 | — |
| **8A-E6** | "NSZ 会推进 1+1 / 奇偶墙" | **不成立**：NSZ ⊊ GRH；M1′ 对抗模型（Wave 4A）已证伪"GRH + Type-I/II ⟹ 单侧 Goldbach"；`parity_auditor` 复跑 `c*=0.655331<1`、Selberg 地板差 5.57 倍，均与 NSZ 无关。NSZ 还**关闭**了"零点存在 ⟹ Deuring–Heilbronn 给出更强例外集界"这条分支 | ⚫ 工具实跑 + 逻辑强度 | 1+1 仍需新的奇偶破缺机制 |
| **8A-E7** | "NSZ 给出 Titchmarsh 幂节省 / 打开 B13" | **不成立**：Drappeau 方向是"幂节省 ⟹ 无 Siegel 零点"，反向仅 GRH 已知；B13 障碍是指标饱和（Wave 7A），与例外零点无关 | ⚫ 文献（Blomer–Drappeau 2021） | B13 仍需 `|ϑ|A/MN` 远小于 1 的新界 |
| **8A-N1**（正面） | **`Lemma3.interpolation` 是可复用的新工具** | 矩形插值/零点估计（Philippon–Fischler–Laurent 谱系），**常数与线性映射 `A` 无关**（只要求核向量坐标 `ℚ`-线性无关），允许任意固定长宽比；数值测得相对经验最小次数松弛 5.5–6.0 倍 | ⚫ 源码 + 数值 | 可直接迁移到任何"投影整数盒 + 矩形次数"的插值/零点估计场景 |
| **8A-N2**（正面） | **Frobenius 替换行的素数幂提取机制** | `det(R̃)=det(R)` 在 `𝒪_K` 上精确成立且**不需要替换矩阵的整性**；`p>H` 保证权重严格下降；`χ(p)=−1 ⟹ Frobenius∈{σ,στ}` 是可用性的充要条件（`τ` 不在变量中） | ⚫ 源码 + 数值（N=3 精确） | 任何"插值行列式 + Frobenius"的算术 Bézout 型论证 |
| **8A-N3**（正面） | **NSZ 的红利边界表（§4.5）** | 有效类数/有效 `L(1,χ)` 是**质变**；例外集与显式 1+2 是**常数级**；B13/Titchmarsh/奇偶墙**零增益**；副作用是关闭 Deuring–Heilbronn 分支 | ⚫ 文献 + 工具 | 下游规划据此排序 |

---

## 6. 交付物与复现

| 文件 | 内容 |
|---|---|
| `research_hub/explorations/WAVE8A_SIEGEL_INTERPOLATION_AND_DIVIDEND.md` | 本报告 |
| `research_hub/explorations/scripts/wave8a_siegel_verify.py` | 纯标准库数值抽检（A–G 七节） |
| `research_hub/explorations/scripts/wave8a_siegel_verify.out` | 默认运行输出（40/40 PASS，54.3 s） |
| `research_hub/explorations/scripts/wave8a_siegel_verify_full.out` | `--full` 输出（含 N=3 满秩证书与 10 个 D2 实例） |
| `research_hub/explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §19 | 本轮死路/疑点（8A-E1..E7, 8A-N1..N3） |

复现：`cd research_hub/explorations/scripts && python -I wave8a_siegel_verify.py`（Windows / Linux 通用；无第三方依赖；确定性随机种子）。

---

## 7. 参考

1. OpenAI, *Uniform exclusion of Landau–Siegel zeros*, 2026-10-01（`openai/math`，Apache-2.0）。
2. W. D. Banks, *On the OpenAI proof that Landau–Siegel zeros do not exist*, arXiv:2610.15483。
3. B. Kerr, *A simpler proof that there are no Landau–Siegel zeros*, arXiv:2610.21099。
4. B. Green, *On Landau–Siegel zeros*, Hexagon 2610.00311v2。
5. V. Z. Guo, arXiv:2610.30476；Hexagon 2610.00409、2610.00461。
6. T. Tao, *A sketch of the proof of non-existence of Siegel zeroes*, 2026-10-19。
7. J. M. Reilly, *Verification package for openai/math family 003*, Zenodo 10.5281/zenodo.23269527。
8. grwtsk/openai-math#40 `[AUDIT.35] Independently audit the uniform Landau–Siegel real-zero gap`。
9. R. F. Lu, A. Zaman, H. Zhao, arXiv:2602.03626。
10. G. Bhowmik, L. Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282。
11. G. Zhao, arXiv:2511.05631v2；J. Pintz, arXiv:1804.09084 / Acta Arith. 210 (2023)。
12. Bordignon–Johnston–Starichkova, arXiv:2207.09452；Bordignon–Starichkova, Ramanujan J. 2024。
13. S. Drappeau, PLMS 114 (2017)（arXiv:1504.05549）；Blomer–Drappeau, arXiv:2005.13915；Drappeau–Fiorilli, arXiv:2003.02201。
14. K. Matomäki, J. Merikoski, IMRN 2023（arXiv:2112.11412）。
15. 仓内：`goldbach-work/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`（`:7720`、`:8189`、`:8957`）；`WAVE7A_KLOOSTERMAN_FRACTIONS_AND_SIEGEL_AUDIT.md`；`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md`（M1′）；`tools/parity_auditor.py`。
