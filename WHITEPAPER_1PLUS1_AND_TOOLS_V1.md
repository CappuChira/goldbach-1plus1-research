# 哥德巴赫 1+1 与新工具白皮书 v1.0

> **面向人类数学家** · 2026-11-30 · Wave 7C（`job_m78_wave7c_unified_toolkit_and_whitepaper_v1`）
> 覆盖范围：Track A / Track B + Wave 2–7A 共 **15 轮已验收研究**（Wave 7B 进行中，未纳入）
> 资料根目录：`D:/hajimi/research_hub/` · 工具库：`research_hub/lean_tools/` · 审计仪：`research_hub/tools/parity_auditor.py`

---

## 0. 摘要

**1+1 仍未被证明。** 本项目 15 轮研究的净产出不是"更接近 1+1 的证明"，而是三样东西：

1. **把 1+2 → 1+1 的障碍量化成可计算的刻度**，并证明其中若干条是**结构性**的（不依赖任何解析输入）：
   临界系数 `c* = 0.6556 < 1`（假想破缺上界时 `c*_perfU = 1.1874 > 1`）、奇偶预算 `σ₂* = 0.0246`
   （Selberg 地板是 2）、`(1+a)` 家族的固定预算上限 `a* = 1.742262`、1+a 的 Ramanujan 相图
   `T_*(θ) = 5/8 − θ/6`（价格地板 `96/(15−4θ)`，即使完全假设 Ramanujan，`a` 也只能到 1.7205）。
2. **一套可复用的"死路与伪证明图谱"**：约 75 条带复活条件的死路（E1–E21、W3-E1–E8、F1–F6、G1–G5、
   5C-E1–E7、6A-E1–E6、6B-E1–E5、6C-E1–E7、7A-E1–E6 及 §1–§2、§7 各条），33 条伪证明特征登记，
   以及对 6 个外部社区项目的四级审计榜。**2026 年所有声称 1+1 / 1+a 突破的预印本（arXiv + Zenodo 合计
   十余条）无一成立**；本项目的通用奇偶体检仪对每一条都给出精确有理的 NO-GO 判定。
3. **四套零 Mathlib、零 `sorry`、仅标准公理的原创 Lean 4 工具库**（62 条 `#print axioms` 审计的导出定理）
   加一台通用预印本奇偶体检仪 `parity_auditor.py`，以及 FSS / FFSS / ADG / CEL / ZAEH / CLPF 等
   数学工具原型。本轮（Wave 7C）把它们总装成一键回归：**26/26 项检查全绿**（4 个工程 × 禁用词扫描 /
   `lake build` / 公理审计 / 负向拒绝 + 审计仪自检），并把 `cel_swar` 的素数位掩码证书压测到
   **P = 65536：含完备性内核复核 99.2 s 通过，峰值工作集 28.5 MB**（朴素 `List.contains` 基线在
   P = 4096 上 900 s 未完、RSS 7 GB）。

**十条核心结论**

| # | 结论 | 证据 |
|---|---|---|
| 1 | 线性筛切换架构下，1+1 的缺口**精确等价于**对切换序列 `A_q` 的奇偶性破缺上界（同构于 Huang–Li 的 `EH_μ(θ' > 1/2)`）；`c* = 0.6556 < 1`，而假想 `F ≡ 1` 时 `c*_perfU = 1.1874 > 1` | ⚫ Lean `cStar_lt_one`；🧮 Track A 脚本① |
| 2 | 具体切换锥是 **1+1-盲**的：平衡半素数集 `U₂` 上逐点惩罚恒为 0；Ω ≥ 2 版 No-Go 必须先扩锥（加 `B₂`）并归结到有理预算 | ⚫ Lean `concretePenalty_eq_zero_of_balancedSemiprime`、`exists_adversarial_nu_omega_two`、`one_plus_one_linear_sieve_nogo` |
| 3 | 奇偶预算 `σ₂* = Φ₀/T̂₂`：K2 架构 `0.0246`（Wave 3 修正模型 `0.0165`），Selberg 地板 `2`——差 **81.21× / 121.47×**；2026 年全部 `(1+a)` 新预印本差 **23,339×–139,664×** | 🧮 `parity_auditor.py`（精确有理 LP + 对偶证书，⚫ 内核复核） |
| 4 | 「GRH + Type-I/II」推不出单侧符号聚合 `Z(N;K*) ≤ (1−ε)G(N)`：伪 Möbius `M1′` 保持乘法性、GRH 级特征和与 Type-I 指标，却给 `Z*/G ∈ [2.97, 6.32]` | 🧮 定理 4A.3（`wave4a_parity_adversary.py`） |
| 5 | 零点对相消路线的墙不在 T 方向而在 N 方向：锐对角双重级数是 `ℓ² \ ℓ¹`，`η* = 1/2` 自动成立；相消后的地板是**非零概周期函数** `D(log N)`（CLPF 原理），真实 ζ×χ₃ 前 40 对零点给出 `sup\|D\| ≥ 0.059322`（`N ≥ 5.705×10⁷`） | 🧮 命题 5C.1–5C.4；⚫ Lean `clpf_floor`（有限 Walsh 模型） |
| 6 | 全范围显式 Linnik–Goldbach 的精确预算：K=12 余量 `+0.0255`，K=11 `−0.1667`（二进峰剥离最优 `−0.1612`），K=10 `−0.3955`，K=8 `−1.0177`；K=11 的缺口**不能**由二进峰剥离或"全 L `M_dyad`"补上（结构性封死） | 🧮 `wave6a_k11_dyadic.py`；死路 6A-E1、6A-E2 |
| 7 | 短 Hecke 矩 + Fricke 对合不能改善 B13 远乘积硬核：中图相容需 `t > 81/1280` 而仓内 `q ≤ n^{1/16} = 80/1280`，**恰差 1/1280**；硬核的真实对象是 **Kloosterman 分数和** `Σ w_g e(kn·ḡ/h)` | ⚫ 精确有理扫描（99,330 格 × 12 指派）；死路 6B-E1、6B-E2 |
| 8 | 2026 年 Kloosterman 分数文献群（Pascadi 2611.34917、DRZ 2601.00292、Wright 2604.25177 / 2608.27732）**打不开 B13 硬核**：障碍是**指标** `k·n`（顶块 `κ₀ = λ+μ−1` 饱和 `\|ϑ\|A ≲ MN`）；4,151 个远区格中任何单条定理 0 格可行，混合只打开 S2 区 `2λ+3μ < 1361/512` 的 1,085 格，硬核 0 格 | ⚫ 精确有理账本；死路 7A-E1 |
| 9 | 外部社区最高价值的已核验资产是 **subfish 陈氏 1+2 链**（L2 独立构建 4,401 jobs / 0 error / 三条标准公理）；`goldbach-frontier` 的 29/225 外壳干净但**数学未验证**（L2 未执行，29 GB/证书）；`FrontierNoSiegelZero`（"无 Siegel 零点"）条件于 OpenAI 2026-10 未评审手稿 | ⚫ 本库四级审计（Wave 2A / 6C / 7A） |
| 10 | 没有任何外部或内部工作触及奇偶墙本身：分布水平（哪怕 `θ' = 9/10`）、GRH、Ramanujan、异常谱**都不改变指数**；`parity_auditor` 对 Huang–Li 切换算例的结论是 "`Phi0 ≤ 0`：没有任何 P2 项分布水平能救" | 🧮 审计仪；死路 6B-E3、6B-E4、7A-E5 |

**本白皮书的证据标记**（全库统一，另加 🧮）

| 标记 | 含义 |
|---|---|
| ⚫ | 本地 Lean 4.36.0 内核已证（附 `#print axioms`，仅标准三公理） |
| 🧮 | 本库纯标准库脚本**精确可复算**（有理数 / 整数运算，无浮点进入任何报告数值） |
| 🟢 | 已发表 / 同行评审 |
| 🟡 | 预印本，未经同行评审 |
| 🟠 | 项目自述 / AI 生成，未评审 |
| 🔴 | 未验证 / 已撤回（**不得作为证据**） |

---

## 1. 1+1 障碍全景与精确量化刻度

### 1.1 终点与组织工具

取素数权 `w(p) = log p`（非素数处为 0），`R(n) = Σ_{p<n} w(p) w(n−p)`。每项非负，1+1 **精确等价于**
`R(n) > 0` 对每个偶数 `n ≥ 4` 成立。对应的 Lean 终点缺口是 `goldbach-proofs` 研究台唯一的
`role=endpoint` 命题 `L-goldbach-binary-pointwise-positivity`（来源 arXiv:2607.27282v2，
Grimmelt–Bhowmik）。本项目所有路线都把自己的中间结果表述为"`R(n)` 的某个下界"。

### 1.2 奇偶障碍的四个等价刻度（Track A）

对 Visio-Vanitas `buchstab-switching` 的 k2（纯 Dirichlet GRH 下全范围 1+2）做预算级拆解后，
1+2 → 1+1 的卡点可写成四个等价命题，每个都被本库复算到具体数值：

| 刻度 | 精确内容 | 数值 | 复现 |
|---|---|---|---|
| **A 临界系数** | `c* = main(A)/main(U)`；`c* < 1` 时单素数权抬到 1 的 A 项付不起覆盖 | `c* = 0.618711`（k2 自身），`max_α c* = 0.6556`（恰在 α = 1/11）；`c*_perfU = 1.1874 > 1`（假想 `F ≡ 1`）。扩锥后 `Main(A−U) ≥ −0.6105·N·V(z) < 0` | `explorations/scripts/track_a_sieve_budget.py`；⚫ Lean `cStar_lt_one`、`one_plus_one_budget_deficit_nonpos` |
| **B 线性筛下界极限** | 1+1 需 `z ≈ N^{1/2}`，`s_A = log D_A/log z → 1`，而 `f(s) = 0 (s ≤ 2)` | 即使 Elliott–Halberstam（θ = 1）也只给 `s = 2, f(2) = 0`；BFI 需 `z ≤ D^{1/2} ⇒ D ≥ N`；Polymath8b `θ = 1/2 + 7/300 ⇒ s ≈ 1.047` | `track_a_typeII_barrier.py` |
| **C 平衡 Type-II 空缺带** | `μ ∈ [1/3, 1/2]` 上 `B₂` 无筛上界 | 平衡点 `μ = 1/2`：GRH 给 `N^{5/4}`、BV 给 `N^{1.0}`（= 主项）、大筛给 `N^{5/4}`——`o(N)` 不可达 | 同上 |
| **D (1+a) 家族** | 固定预算下把 `a` 压向 1 的代价 | 固定预算 `0.14488`：`a* = 1.742262`；`a = 1.5` 时代价 `5.24`（预算的 36 倍），`a = 1.01` 时 `40.5`；`t₃(τ) ~ −2/(1−τ)` | `track_a_switching_1plusa.py` |

> **刻度 A 的精确含义**：把上界筛换成假想的"完美上界筛"（`F ≡ 1`）时 `c*_perfU = 1.1874 > 1`，
> 即 1+1 的缺口**唯一**地归结为对切换序列 `A_q` 的奇偶性破缺上界——这与 Huang–Li 路线要求的
> `EH_μ(θ' > 1/2)` 是同一个东西。

### 1.3 奇偶预算 `σ₂*`（FSS 有限单纯形筛）

`parity_auditor.py` 对任意切换筛架构求解精确有理 LP `max Φ₀(u, v)` 并抽取对偶证书，给出

```
σ₂* = Φ₀ / T̂₂   （T̂₂ = 切换半素数质量的上包络；奇偶地板 σ₂ ≥ 2）
```

| 算例 | `Φ₀` | `σ₂*` | 距地板 2 的倍数 | 判定 |
|---|---|---|---|---|
| K2（Track B 记账） | `143/25000 = 0.005720` | `0.0246287` | **81.21×**（完美上界 40.60×） | NO-GO |
| K2（Wave 3 修正模型） | `143/25000` | `0.0164650–0.0164653` | **121.47×**（60.74×） | NO-GO |
| K2（单素数权抬到 1） | `−1221/2000 = −0.610500` | — | `c* = 0.618723 < 1` | NO-GO |
| Li–Liu 1+1.9 | `Φ = 1811/12500` | `a = 1.745` 时 `1.549`；`a = 1.001` 时 `0.002458` | `a* = 1.742262` | NO-COST（`a = 1.9` 无代价） |
| Huang–Li `EH_μ` | `−0.525440` | — | `c* = 0.655331 < 1`，`θ'` 扫描无解 | NO-GO |
| Huang–Li 切换记账 | `+0.164794` | `10.34083` | 地板不紧（0.19×），但声明规则 `s ≤ 1` | NO-GO（无上界筛） |
| 完美 Type-II（`σ₂ = 1`） | `0.005720` | `0.3589307` | 5.57×（2.79×） | NO-GO（余额 `−0.010216`） |
| Selberg 地板（`σ₂ = 2`） | `0.005720` | `0.3589307` | — | NO-GO（余额 `−0.026152`） |
| Su–ChatGPT 1+1.73789 / 1.74695 / 1.73808 / 1.738173 | `1.95e-5 / 2.03e-6 / 4.69e-6 / 3.18e-6` | `8.569e-5 / 3.557e-5 / 2.099e-5 / 1.432e-5` | **23,339× / 56,224× / 95,304× / 139,664×** | 全部 NO-GO |

`σ₂*` 的模型敏感性：Wave 3 发现 Track B 原型漏乘 `c_V·e^γ ≈ 1.4958`，修正后 `σ₂*` 从 `0.0246` 降到
`0.0165`、尖锐区 `σ_U` 从 `1.0713` 降到 `0.9216 < 1`；而 `A₀ ± 10%` 会让 `σ₂*` 在 `0.4546 / −0.4053`
之间摆动——所以 `σ₂*` 只能作**定性/半定量**诊断，但"`σ₂* ≤ 0.45 ≪ 1 ≪ 2`"这一结论对所有扰动稳健。

### 1.4 Ω ≥ 2 No-Go（Lean 定理）

Wave 2B 的草案把 `buchstab-switching` 的 Ω ≥ 3 障碍直接改成 Ω ≥ 2 是**错的**：具体锥在平衡半素数集
`U₂ = {p ∈ sievedShifted N z : Ω(N−p) = 2, spf(N−p) ≥ y}` 上逐点惩罚恒为 0。正确路线是
"抽象 Ω ≥ 2 障碍 + 1+1-盲性反例 → 扩锥（加 `B₂`）→ 有理预算"，已在 `parity_nogo` 中零 Mathlib 证出：

* `weightedQuadSwitchingBalance_abstract_le_sum_good1`：任何可容许锥的余额 ≤ 1+1 目标集的 ν-质量；
* `adversarial_quad_balance_nonpos_omega2`：1+1-盲的非负权余额 ≤ 0；
* `concretePenalty_eq_zero_of_balancedSemiprime` + `exists_adversarial_nu_omega_two`：
  **1+1-盲性**与显式正余额反例（`ν = 1_{U₂}`）；
* `one_plus_one_linear_sieve_nogo`：扩锥上"覆盖 + 预算 ⟹ 余额 ≤ 0"；
* `one_plus_one_budget_deficit_nonpos`、`cStar_lt_one`、`exists_strict_budget`：有理主项预算 No-Go。

> ⚠️ **表述红线（死路 F2）**：No-Go 的真实内容是"余额 ≤ 0"，**不是**"覆盖 + 预算 ⟹ 矛盾"——
> 两个假设可以同时成立。任何"矛盾式" No-Go 表述都应被拒绝。

### 1.5 单侧符号聚合 `Z(N;K*)`

2026-11 的文献（Moya、Lee P1/P2、Aoki R11、Lichtman 2611.28392）关闭了 Huang–Li 路线上
"带符号移动尾项"的障碍（无条件 `O_M(N L^{−M})`），把剩余瓶颈压缩为一个**单侧、无绝对值**的
符号聚合不等式

```
Z(N;K*) = Σ_{k<√N·L¹², (k,N)=1} μ(k) log(K*/k) Δ₀(N;k) ≤ (1−ε) G(N),   G = 𝔖(N)(1−𝒜)N,  1−𝒜 = 0.252088.
```

本库的精确分解（定理 4A.1，误差 ≤ 3×10⁻⁹）：`Z(N;K) = T₁ + T₂ − C(N)·T_N(K)`，其中
`T₁ ≈ −𝔖N` 是负的 Goldbach 权和，`T₂` 是小除子 Möbius–Λ 双线性余项（期望 `+𝔖N`）。单侧条件等价于
`T₂ − E[T₂] ≤ 0.25·𝔖N`——**一个带 25% 余量的单侧双线性估计**。

**决定性负面结果（定理 4A.3）**：伪 Möbius `M1′`（仅在 `p > N/K` 的 Goldbach 素数上把 `μ(p)` 翻号，
其余 −1，并保持乘法性）满足 `|μ*| ≤ 1`、`R_GRH ≤ 1.75`（真 μ 约 0.19；Wave 4A 原文的 `0.65`
是笔误，见 P29）、Type-I 指标 `R_I ≤ 0.21`（真 μ 0.02），却给出 `Z*/G = 4.40, 5.45, 2.97, 6.32`。
因此**任何只假设"μ 的 GRH 级特征和界 + Type-I/II 界"与"Λ 的 BV"的定理都是假的**。Λ 侧的 Selberg
翻转则无害（`Z(Λ*) − Z(Λ) ≤ 0.018·G`）：奇偶障碍锁定在 **μ 侧大移位 Möbius–Λ 相关**上，
且真 μ 是该翻号族中 `Z` 的极小元（命题 4A.5）。

### 1.6 零点侧：锐对角双重和与 CLPF 地板

Wave 2B 的死路 E4 说"锐对角双重和 `Σ_{ρ,ρ_χ} K e^{i(γ+γ_χ)log N}` 发散，需要零点对相消"。Wave 5C 修正了它：

* **命题 5C.1**：该双重级数是 `ℓ² \ ℓ¹`——`S₁(T) ≍ T^{1/2}log³T` 只是取绝对值的产物，`S₂² < ∞`
  （真实 ζ×χ₃ 在 T = 200 时 `S₂² = 0.00754`，94.3% 质量来自 `γ+γ_χ ≤ 200`）。
* **命题 5C.2**：平方根相消 `η* = 1/2` **自动成立且免费**（Bohr 均方 `mean|D_T|² = 2S₂²` 有界）。
* **命题 5C.3（CLPF 原理）**：相消后的地板是**非零概周期函数** `D(log N)`，由前 ~30 个低阶零点对决定
  （真实 ζ×χ₃：RMS 0.123，`|D|` 均值 0.086、最大 0.352，k = 1..60 不衰减）。因此锐对角系数
  `a_N = Ω(N)`，`o(N)` 不可能。推广为**系数级奇偶地板（CLPF）No-Go 原理**：极点全在 `Re s = σ₀`
  的 Dirichlet 级数，其锐系数 `a_N = N^{σ₀}·D(log N) + o(N^{σ₀})`，除非按频率聚合后的 Bohr 系数
  全部精确为零。
* **真实零点实例**（ζ×χ₃ 前 40 对）：`S = 2ΣK² = 7.038150e-03`，`C = 6.284900e-02`，
  `L₀ = 2C/S = 17.8595` ⟹ `sup|D| ≥ 0.059322`（`√S = 0.083894`）对 `N ≥ e^{L₀} = 5.705×10⁷` 成立。
* **命题 5C.4**：Bohr 均方恒等式对零点两点/高阶统计量**完全盲**；Montgomery 配对相关（PCC）是
  差坐标统计量，而双重和在和坐标 `γ+γ_χ`——**PCC 是错误输入**。

### 1.7 Linnik–Goldbach K 的精确预算与 Ramanujan 相图

`certify_linnik_r.py`（Visio `1+1/` 的 K=12 全范围显式证书）经 13 项独立核查全过，本库并给出
同引擎下 K < 12 的精确预算（余量以主项 1 为单位）：

| K | 起始 L | 最差板余量 | 尾余量 | `H₀·H_mult` |
|---:|---:|---:|---:|---:|
| 12 | 71 | **+0.0255** | +0.1245 | 0.6993 |
| 11 | 70 | **−0.1667**（二进峰剥离最优 −0.1612） | −0.0755 | 0.8745 |
| 10 | 69 | −0.3955 | −0.3369 | 1.0866 |
| 8 | 67 | −1.0177 | −1.0515 | 1.6712 |

K=11 的唯一够量级杠杆是把二进峰 `α ≈ a/2^j` 从转移矩阵剔除并把 `M_dyad` 推到全 L；Wave 6A 证明
该杠杆**结构性封死**（死路 6A-E1、6A-E2）：21 组 `(K₀, M)` 扫描最优 `(46, 35)` 只把余量从 −0.1667
改善到 −0.1612；全剥离 `K₀ = 70` 时二进弧 L² 误差 `2.17×10⁴` 崩盘；即使把二进弧误差理想化为 0，
余量仍 `≤ −0.0998`；"全 L `M_dyad`"因 `vert_L2 ∝ √N·2^{−2M}` 随 N 指数增长、而尾段绑定谱半径 λ
不受有限孔影响而不可能。

**Ramanujan/GRH 下 1+a 的精确极限**（Wave 6B，精确有理 LP）：`h₁ = θ`、`h₂ = θ + 1/4` 给出中图上确界
`T_*(θ) = 5/8 − θ/6`（θ = 7/64 → `233/384`，θ = 0 → `5/8`），价格地板 `4/T_* = 96/(15−4θ)`
（6.5923 → 6.4），最小可达 `a`：`1.727381 → 1.720458`（乐观包络 1.7150）。**`a = 1.5` 需
`T_eff = 1.3213 > 1`，在任何分布水平下都不可能**；GRH 不进指数（全文零点输入只有 Siegel–Walfisz）。
墙是线性筛价格 `4/T ×` 有限 `d`（奇偶障碍），不是异常谱。

### 1.8 B13 远乘积硬核与 Kloosterman 分数

`goldbach-proofs` 研究台 B13 链的第一个未证环节是"远乘积长左步长余项"（`g > ⌊n^{217/512}⌋`）。
Wave 3 证出双参数广义尺度引理（Lean，零 sorry）并把可达域推到 `2λ+3μ < 2.6582`；Wave 6B 精确化为
**S2 边界 `2λ+3μ < 1361/512 = 2.658203125`**，硬核 `λ ∈ (27/64, 511/768]`、`μ ∈ (127/256, 37/64]`。
硬核的真实对象是 **Kloosterman 分数和** `Σ_{g≤G₀} w_g e(kn·ḡ/h)`（左步长 `g` 模 `h` 完备）。

* 短 Hecke 矩 + Fricke 对合（Pascadi–Zhu 武器）**不能**改善硬核：中图相容需 `t > 81/1280` 而仓内
  `q ≤ n^{1/16} = 80/1280`，恰差 `1/1280`；99,330 格 × 12 指派的最大松弛 `−0.001254`。
* 2026 年 Kloosterman 分数文献群**也打不开**：障碍是**指标**——相位 `e(k·n·ḡ/h)` 的指标是 `k·n`
  （移动留数 = 哥德巴赫数本身），节省随 `|ϑ|A/(MN)`、`|ϑ|A²` 衰减或要求 `A ≤ X^{1/10}`；
  指标预算 `|ϑ|A ≲ MN` 恰被承担全部平凡质量的顶块 `κ₀ = λ+μ−1` 饱和。4,151 个远区格（3,066 硬核格）
  中任何单条定理 0 格可行；混合（每块取 2026 最优 + 仓内 Weil 行界）打开 1,085 格——**恰好是 S2 区，
  硬核 0 格**。缺口内最优已证指数从 `1.0000` 到 `1.1176`（中位 1.0554）。
* 需要的输入：**指标稳健**的双线性 Kloosterman 分数界，在 `|a| ≍ MN` 处有 `n^{λ+μ−1}` 节省——
  文献空白，等价于 Titchmarsh 型幂节省（Drappeau：任何幂节省都会改进对 Siegel 零点的认识）。

### 1.9 刻度汇总

| 刻度 | 数值 | 含义 | 证据 | 复现 |
|---|---|---|---|---|
| `c*` | 0.6556（α=1/11）/ 0.655331（Huang–Li） | 线性筛下 A 项付不起覆盖 | ⚫ + 🧮 | `parity_nogo`、`parity_auditor.py --case huang_li_ehmu` |
| `c*_perfU` | 1.1874 | 假想完美上界筛可越过 | ⚫ | `parity_nogo` |
| `σ₂*` | 0.0246 / 0.0165 | 需把切换半素数和压到真值的 2.5% | 🧮 | `parity_auditor.py --case visio_vanitas_k2` |
| `a*` | 1.742262 | 固定预算下 (1+a) 的下限 | 🧮 | `parity_auditor.py --case li_liu_1p9` |
| `T_*(θ)` | `5/8 − θ/6` | 1+a 价格地板 `96/(15−4θ)` | 🧮 精确有理 LP | `wave6b_ramanujan_phase.py` |
| `Z*/G`（M1′） | [2.97, 6.32] | GRH + Type-I/II 推不出单侧聚合 | 🧮 | `wave4a_parity_adversary.py` |
| `η*` | 1/2 | 零点对平方根相消免费 | 🧮 | `wave5c_zero_pair_real.py` |
| CLPF 地板 | `sup\|D\| ≥ 0.059322`（N ≥ 5.705e7） | 锐系数 Ω(N) | 🧮 + ⚫ | `wave6c_clpf_floor.py`、`clpf_floor` |
| K 预算 | 12: +0.0255；11: −0.1667；10: −0.3955 | 全范围显式 Linnik–Goldbach | 🧮 | `wave6a_k11_dyadic.py` |
| S2 边界 | `2λ+3μ < 1361/512` | B13 可达域 | ⚫ 精确有理 | `wave6b_b13_hecke_fricke.py` |
| `θ'*` | 9/10 | Huang–Li 切换记账的临界分布水平 | 🧮 | `parity_auditor.py --case huang_li_ehmu_switching` |

---

## 2. 死路与伪证明图谱（含复活条件）

完整档案：`explorations/DEAD_ENDS_AND_EXPLORATIONS.md`（666 行，§1–§17）。下面按主题压缩，
每条给出"墙"与"复活条件"；`—` 表示档案未给出复活条件（结构性封死）。

### 2.1 三道结构性障碍（新提案应先过这三道筛）

1. **奇偶性**：任何只依赖线性筛 `(F, f)` 与分布水平 `θ ≤ 1/2` 的架构都给出 1+1-盲的锥
   （⚫ Lean 定理）。GRH / Ramanujan / 分布水平都不改变指数。
2. **密度转换**：筛法需要 `z ≤ D^{1/2}`，而 1+1 需要 `z ≈ N^{1/2}`，于是 `s_A → 1`、`f(s) = 0`。
3. **逐点带符号劣弧余量**：单侧符号聚合等价于 `T₂ − E[T₂] ≤ 0.25·𝔖N`，需要 Hardy–Littlewood–Chowla
   型输入；`M1′` 反例证明 GRH + Type-I/II 不够。

### 2.2 筛法与切换架构

| ID | 路线 | 墙（关键数字） | 复活条件 | 证据 |
|---|---|---|---|---|
| §2.1 | 把筛直接推到 `z = N^{1/2}` | `s_A = 1`，`f(s) = 0 (s ≤ 2)`；EH(θ=1) 只给 `s = 2` | — | 🟢 线性筛理论 |
| §2.2 | 靠 GRH 把 `D_A` 提到 `N^{1/2}` 以上 | `q > √x` 时误差 `≥ x`，GRH 不给任何信息 | — | 🟢 |
| §2.3 | Kuhn–Richert 加权筛直接产素数 | `c*_max = 0.6556 < 1` | 必须破缺线性筛（`F ≡ 1`） | 🧮 |
| §2.4 | 平衡型 Type-II 和 | `μ = 1/2`：GRH `N^{5/4}`、BV `N^{1.0}`、大筛 `N^{5/4}` | H-C `EH_μ` | 🧮 |
| §2.5 | (1+a) 固定预算极限 | `a* = 1.742262`；`t₃(τ) ~ −2/(1−τ)` | — | 🧮 |
| §2.7 | 谱假设 R（Li–Liu 条件性证明） | `λ_max(H_w) → 1.89×10⁻³`；无权迹类失败 `λ_max ~ √K` | — | 🧮 |
| §7.1 | 带符号（Liouville）切换权 | 切换余额是线性泛函 ⟹ 带符号方案的最优下界 ≤ 无符号方案 | 只有非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何） | 🟢 FI / Tao |
| §7.3 | 只靠 LP 对偶 / 换筛权 | LP 最优 − 常权 = **0.000000**；需 `σ₂ < 0.0246` | 更锐的解析输入 | 🧮 |
| §7.5 | 朴素双筛 | `T̂₂ = 0.232249`、`Φ₂ = 0.005720` ⟹ `σ₂* = 0.0246`；`σ₂^{real} ≈ 1.38–1.52` | 改变分解方式或注入 Type-II / 渐近筛信息 | 🧮 |
| §7.2 | Gowers 范数对**逐点** 1+1 | `‖f−f̄‖_{U²}⁴ ≥ (Σ_{q≤Q}φ(q)^{−3})·m/log⁴m`，`Σφ(q)^{−3} > 2` ⟹ 空转 `c_Q·m` 倍 | 带符号的 Gowers 统计量（等价于圆法劣弧积分） | 🧮 |
| E5 | 把 `Barriers` 的 `Ω ≤ 2` 直接改成 `≤ 1` | `U₂` 不被任何具体集覆盖，`balance = \|U₂\| > 0`（7%–19%） | 先扩锥（加 `B₂`）+ 预算 `c* ≤ 0.6556` | 🧮 + ⚫ |
| E7 | "`c* ≈ 1−𝒜`：线性筛与 Huang–Li 共享同一奇偶损失常数" | `0.6556` vs `0.252088`，差 2.6 倍 | —（判为巧合） | 🧮 |
| E15 | Zhu–Chan 架构推到 1+1 | `k log(1/b)` 发散（4.68 → 245.93）；`a_max ≈ 1.7274`；`a = 1.5` 需 `T_eff = 1.32` | 把价格 `k` 压到 `O(1/log(1/b))` 或把 `d` 提到 `≫ log(1/b)` | 🟡 + 🧮 |
| E16 | Lichtman 素数区间分割给 `T₂` 节省 | 例外密度 0.57–1.00；例外 ℓ¹ 质量超 25% 余量 3.3–9.3 倍；`θ₂ > 1/2` 占 ≥ 0.996 | 长度 `N^{1/2+δ}`、移位 `≈ N`、模数 `≈ √N` 的一致 Möbius–Λ 相关 | 🧮 |
| E18 | Yi Yu 的"确定性权 / 整数模递推"是新方法 | 归一化质量被一维线性筛 `(F, f)` 夹住，`c*` 推不过 1 | 移植进 K2 锥并用审计仪扫 `c*`（先验：不变） | 🟡 + 🧮 |
| 6A-E1 | 二进峰剥离闭合全范围 K=11 | 最优 (46,35) 余量 −0.1612；理想化上界 ≤ −0.0998 | 体态 MGF 的新界或 `C_Sel/H_mult` 结构性改进 | 🧮 |
| 6A-E2 | "全 L `M_dyad`" | `vert_L2 ≈ 21.3·vert_C²·√N/2^{2M}`；L 每 +10 误差 ×2⁵ | 对 N 单调的二进弧 L² 界 | 🧮 |
| G2 | 用 Visio v3 引擎把全范围 K 压到 8 | 最差余量 −1.0177；`H₀·H_mult = 1.6712` 单项已超预算 | 全新的带符号多项式 / 联合矩方法 | 🧮 |
| G3 | `K_S2 ≤ 0.94` 足以把 K=12 压到 K=11 | K=11 差 0.167；`Δc ≈ 0.0023` ⟹ `ΔH₀` 仅 1–3% | 6A-E1 的杠杆（已封死） | 🧮 |
| G4 | K=10 全范围显式 | 最差余量 −0.3955 | G3 杠杆 + `C_Sel ≤ 3.7` 同时到位 | 🧮 |
| 6B-E3 | Ramanujan 把 1+a 压破 1.6 / 1.5 | `θ: 7/64 → 0` 只买 `Δa ≈ 0.0069`；`a = 1.5` 需 `T_eff = 1.3213 > 1` | 分布水平 > 5/8 的新输入或破奇偶的 `d` | 🧮 精确 |
| 6B-E4 | GRH 改善 Zhu–Chan 的 1+a 指数 | 全文零点输入只有 Siegel–Walfisz；`L = 1/4` 阻碍对 θ 免疫 | — | 🟢 依赖表 |
| 7A-E5 | 2026 固定剩余类卷积分布水平推进奇偶预算 | `Phi0 ≤ 0`：没有任何 P2 项分布水平能救；临界 `θ'* = 9/10 ≫ 207/389` | —（奇偶墙不是分布水平问题） | 🧮 |

### 2.3 显式公式、零点与函数域

| ID | 路线 | 墙 | 复活条件 | 证据 |
|---|---|---|---|---|
| E4 | 锐对角显式公式（Cantarini 平均版 `EH_μ` 插值） | Gamma 比从 `(γ+γ_χ)^{−5/2}` 退化为 `(γ+γ_χ)^{−1/2}`；最优 `N^{4/3}` > 平凡 `N` | 零点对之间的相消（已被 5C-E1 封死）或换工具 | 🟢 可复算；**Wave 5C 修正** |
| 5C-E1 | 零点对相消把锐对角压到 `o(N)` | 地板是非零概周期 `D(log N)`（真实 RMS 0.123）⟹ 系数 `Ω(N)` | 前 ~30 个零点对的 Bohr 系数**确定性**精确相消（概率 0） | 🟢 |
| 5C-E2 | Montgomery PCC 作为相消输入 | 均方恒等式对零点统计盲；PCC 是差坐标统计量 | ZAEH（和坐标统计量）——文献无先验 | 🟢 |
| 5C-E3 | 同特征零点对相消优于异特征 | 反向：SAME/CROSS = 1.41 ≈ √2 | — | 🟢 |
| 5C-E4 | 自守形式移位卷积（GL(2)/GL(3)） | GL(1) 接口退化；技术栈与经典哥德巴赫相同 | 仅作次凸性工具 | ⚪ 文献 |
| 5C-E5 | 熵方法 | 需 4 次独立结构升级（固定→移动移位、对数→锐平均、`μμ`→`Λμ`、`o(1)`→`L^{−4}`） | 跟踪 2026-09 未评审的普通两点 Chowla 声明 | ⚪ 文献 |
| 5C-E6 | Pretentious 距离作为奇偶墙不变量 | `M1′` 距离任意大却对"GRH + Type I/II"不可区分 | —（不变量选错） | 🟢 |
| 5C-E7 | 跨特征零点值（CC-GH） | 特征正交性把 χ-求和化回原和；地板 `N^{1/2}` 更苛刻 | 保留为假设语言，不作结论通道 | 🟢 |
| E12 | 函数域 Frobenius 破奇偶机制直接翻译到 ℤ | 无 Frobenius；Stickelberger 只给 `μ(f mod p) = χ₂(disc f)`；Burgess 1/4 障碍 | ZT-1 定量桥 / ZT-2 ℤ 版"消失圈" | 🟢 + 🧮 |
| E13 | 函数域对抗模型给 ℤ 式反例 | `Z*/G = −0.39, −1.25, −0.04, −0.45, −0.09, −0.32` | 大 d 或 `D_K > d/2` | 🧮 |
| E14 | （修正 E9）函数域 `deg K = 1` 无节省 | `wave2_ff_lab.py` μ 表漏 `found³ \| m`；修正后无定性差别 | —（**E9 撤销**） | 🧮 |
| E17 | ZT-1（Stickelberger–Weil 分层）作 ℤ 奇偶工具 | 桥相关 ≈ 0（最大 0.003）；Goldbach `disc = 1`，工具空转 | `Ω(f(n))` 与 `ω(f(n) mod p)` 的定量桥 | 🧮 |
| 6C-E5 | ZAEH 作为 1+1 的通道 | 真实零点无算术异常峰（真实/GUE-C 0.951–1.038；460 窗格无 5σ 孤立峰） | 保留为判据语言 | 🟢 |
| 6C-E6 | 共轭特征"零点集相同" | `max\|Δγ\| = 2.051 / 2.689 / 1.358` | 共轭对按 CROSS 处理 | 🟢 |

### 2.4 外部预印本与"突破"宣称

| ID | 对象 | 墙 | 复活条件 | 证据 |
|---|---|---|---|---|
| §1 | **山东大学（李嘉旻–刘建亚）路线** | 判定 **DEAD END**（🟠 证据强度 = 未评审 AI 反驳）：Hexagon 2611.00788 声称"谱假设 R 在 Dirichlet GRH 下失败"；Li–Liu §8.1 自述"至今没有完全绕过切换原理的 (1+2) 证明" | 仅当 (a) `subfish-zhou/goldbach-lean` 的"无未证前提形式化"经独立审计成立，**且** (b) Hexagon 2611.00788 的反驳被独立复核为错误时，才重新评估 | §6.1 精确化：`GRH + R` 条件性 1+1 = DEAD END；无条件 1+1.9 = **NOT REFUTED / NOT REVIEWED** |
| E19 | Alpöge + Claude 的 Lean GRH 直接作无条件输入 | comparator 在 `9ddcda64` 404；REFERENCES 227 条仅 67 条确认；Tao："appears to use the full power of modern developments on the Langlands program" | 社区人工审计 / 完整 comparator / 可读版被独立审读 | 🟠 + 🧮 |
| 6B-E5 | `goldbach-proofs@492cd47` 的 `ChenCoprimeShiftProducts` 作"新数学" | 只是 Grimmelt–Teräväinen §8.1 的形式化；零点输入归约到 `FrontierNoSiegelZero`（"无 Siegel 零点"）；`δ = 7/(32000k⁸)`，`k ≥ 40200` ⟹ `δ ≲ 3×10^{−41}` | 仅复用 `rough_shared_factor_count` 等；定理本身不采信为无条件 | ⚫ 源码级 |
| 6C-E1 | `goldbach-frontier` 自述无假设例外集指数 29/225 & K=4 | L1 ✅、L3 部分 ✅（5,220 模块 / 711,393 行 0 禁用词；两份 level-3 证书独立重算通过）；**L2 未执行**（29 GB/证书）；29/225 无可读证明 | 专用构建机做 L2 + 人类可读论证 | 🟠 源码级 |
| 6C-E2 | Su–ChatGPT `(1+a)` 系列（1+1.73789 / 1.74695 / 1.73808 / 1.738173） | 主定理只是计数蕴含；`σ₂*` 距地板 2 差 23,339×–139,664×，全部 NO-GO | 新的筛输入（分布水平 > 2 或破奇偶） | 🔴 精确有理 |
| 6C-E3 | "宽弧带符号下界可无条件成立" | 无条件部分只控制 `1−η ≤ Re ρ ≤ 1−d(Y)` 的能量，不是"带内无零点"；新障碍 `n = 2p³`、`p ≡ 3 (4)`，`Re D_p/n → −e^{−6c}` | 先给补偿下界或排除该零点列 | 🟢 手算 + 源码级 |
| 7A-E6 | `Conjectures.Goldbach.FrontierNoSiegelZero` 作"已证的无 Siegel 零点" | 四级阶梯 ①② PASS、③ 部分、④ 未执行；唯一非经典步骤 = 双二次域插值行列式（`:8189`）+ `Lemma3.interpolation`（`:7720`），来自 OpenAI 2026-10 未评审手稿 | 登记为"条件于未评审手稿的机器验证版本" | ⚫ 源码级 + 内核 |
| E8 | 均方路线（`B₀`）比绝对值路线更近 | 需节省 `L^{10}` 或 `N^{1/2}L⁹`，绝对值路线只需 `L⁴` | 逐块对数节省；建议放弃 | 🟢 |
| E10 | 单侧符号聚合对奇偶免疫 | `M1′` 反例（见 §1.5） | Hardy–Littlewood–Chowla 型输入或 M2 单侧版本 | 🧮 |
| E11 | Lichtman 2026 定理 1.2 迁移到反射移位 / 窄带 | 单系数；行列式右端是变素数差；`max\|M_k\|·L^{1/2}/(N/k) ≈ 2.9–3.3` | 大移位一致的 Poisson–Dirichlet 律 + 新解耦 | 🟡 + 🧮 |
| E6 | Moya 的"移动尾项"是 1+1 的新障碍 | Aoki 注 7.1：该项已是无条件 `O_M(NL^{−M})` | 仅当改用绝对值尾项 | 🟠 |
| W3-E1 | B13 硬核走双线性 Kloosterman | Weil 行指数 1.052 > 1；KMS `n^{−0.035}`、BP 2026 `n^{−0.018}`，需要 `n^{−0.24}` | 猜想 BKS；或先做 W3-P1/P2 | 🟢 + 🧮 |
| W3-E2 | B13 硬核走 Titchmarsh（色散） | 无条件最优 `O_A(x log^{−A} x)`；Drappeau：幂节省会改进 Siegel 零点 | GRH + Drappeau 型 `O(x^{1−δ})` | 🟢 |
| W3-E3 | B13 硬核走 Chowla 型两点相关 | 奇偶障碍最纯形式，无条件开放 | 同 W3-E1 | 🟢 |
| W3-E4 | `AlmostAllExceptionDensity`（sup 型 Bessel）作中央例外集幂节省 | `U ≤ X^{1/2−ε}` 立刻给每个 `n` 的 `R(n) > 0` ⟹ 假设强度等价于 1+1 | 改用 `T2-L1…L4`（分块 + 四阶矩） | ⚫ 源码级 |
| G1 | Fejér-3 lacunary 圆盘核迁移到中央例外集四阶矩 | 圆盘约束完全依赖 `2^m` 轨道；`\|E_c∩块\| ≤ 2787·X^{1/2}(log X)^5` 劣于 Goldston | —（GRH 下无净空） | 🧮 + 🟢 |
| G5 | 把 Visio 的渐近基准当成新的 K=6/K=5 结果 | 就是 Li–Liu arXiv:2610.15784 的已发表纪录；脚本把无条件 `C₁` 标成"GRH 常数" | 取得原文后逐条核对常数 | 🟢 + 🟡 |
| §2.8 | 2026 年其他未验证 / 自述有漏洞的预印本 | 8 例（如秦子泰 Zenodo 24364735；arXiv:2611.09007 作者自述已发现漏洞） | —（不采信） | 🔴 ×4、🟠 ×3、🟡 ×1 |
| §2.9 | Keeble 撤回案 | 首要一条即"未处理奇偶性障碍"；经验表自反驳 | — | — |

### 2.5 工具与工程教训（可复用）

| ID | 教训 | 修正 |
|---|---|---|
| F1 | 在 Lean 4 核心对 `Rat` 算术用 `decide` 生成 LP 证书 | 核心 `Rat.add/mul` 经 `mkRat` 不可归约；改用整数缩放（`lp_weak_duality_int`） |
| F2 | 把 No-Go 写成"覆盖 + 预算 ⟹ 矛盾" | 两假设可同时成立；真实内容是"余额 ≤ 0" |
| F3 | 逐字复用 K2 的 Lean 定义 | 本机只有 k3；`Sieve.lean` 按草案重写 |
| F4 | 依赖 Mathlib 做形式化 | 受管环境要求可复现、无缓存、零网络；核心缺 `by_contra` / `set` / `List.dedup` 等，全部手写 |
| F5 | 体检仪内部用浮点 | 浮点让"σ₂* 是否低于地板"不可信；报告数值必须是有理数或认证包络 |
| F6 | Track A 脚本 `a → 1` 的发散点表述 | `τ = (a−1)/a` 下 `a → 1` 是 **τ → 0**；发散点在 τ → 1；数值结论不受影响 |
| W3-E5 | CEL 朴素"列表 + 试除"完备性内核复核 | 内核 ≈ 5×10⁴ Nat 加法/秒；P ≥ 4096 不可行 → SWAR 位掩码（见 §3.1） |
| W3-E6 | 一侧 Mertens 尾界作 CEL 尾包络 | P=4096 胞腔相对宽度 100%；需两侧显式 Meissel–Mertens |
| W3-E7 | 把 FSS 的 `σ₂*` 当精确定量常数 | 只能作定性/半定量诊断 |
| W3-E8 | CEL `meet` 默认保持良构 | `max lo > min hi` 时 `Valid` 为假；正确陈述是 `meet_valid_of_sound` |
| 6A-E3 | （纠正 Wave 5B F5）"dyadic-excluded DP ≈ 2× 全 MGF" | `tot_fin *= 2` 只是初值质量约定；`K₀ = 0` 时精确等于纯 MGF |
| 6A-E4 | Lean 4 `by decide` 可归约任意递归定义 | `decide` 不展开良基递归；证书里的循环写成结构递归 |
| 6A-E5 | Windows `subprocess.run(shell=True, timeout=…)` 能终止子进程 | 杀不掉孙进程；一律 `shell=False` |
| 6A-E6 | 负向测试"破坏一个数"就足够 | 必须使**被 `decide` 的命题**为假（Wave 3 的 `envHi[0] − 1` 当时被内核接受） |
| 6C-E4 | Wave 5C 基线 GUE-CROSS 0.26 / SAME 0.55 / POIS 1.17 | **无法复现**（重跑 1.747 / 2.186 / 3.567）；正确值 GUE-CROSS 0.39–0.62、SAME 0.77–1.25、POIS 0.92–1.03 |
| 6C-E7 | 无 `.gitattributes` 仓的跨平台复核 | `core.autocrlf=true` 致 sha256 / `curl` 假失败；用 `git show HEAD:<path>` 取 LF blob |
| 7A-E2 | （纠正 Wave 6B）"平方自由模数无大平方能级"迁移到 Kloosterman 分数 | 不成立：DRZ 称平方自由支撑是最容易的情形；真正障碍是指标 |
| E20 | 在长路径工作区构建 Mathlib 工程 | Windows `MAX_PATH` 写入失败；复制到短路径后成功 |
| E21 | MinGW 跑带 UBSan 的 C++ 证书 | 缺 `libubsan`；Zhu 的 `feedback-tables` 只在链接阶段失败 |
| §7.7 | 本项目原型自身的 7 处错误 | 半素数切换权只放 `w(q₁)` 低估 2 倍；`T̂₂` 高估 34%；`isPrimeBool` 试除到 n 致定理空真等 |

### 2.6 伪证明特征登记（P1–P33、W3-P1–P4）

档案把"看起来像证明、实际不是"的结构归为 9 类 37 条，要点：

* **定义走私成定理**（P1、P12）：把待证对象定义成带所需性质的函数（`WeakS`、`M` 自由）。
* **前提已被同仓定理否定**（P2、E1）：`BeaumontCentralPredictionTransfer` 的前提被
  `BeaumontCentralLocalPredictionRefute` 无条件证伪。
* **归约停在等价式**（P3、P13）：`FullGoldbachFromMinor_aux.eventual_form` 的有限前提与结论的有限部分
  逻辑等价；`AlmostPrimeParityDetector` 是逐点恒等式。
* **可核验性缺口**（P6、P17、P20）：证书 ≠ 证明；`min(1,·)` 静默截断（`certify_linnik_r.py` 的 F2
  陷阱：需要多边形 ⊆ 闭单位圆盘，28 方向需 `c_m ≤ 0.9557`；出厂 K=12 运行触发 0 次，`max|z|² = 0.8318`）。
* **隐藏假设**（P15、P22、P24）："无假设"= GRH；`least multiple` 措辞；范围扩大。
* **量纲 / 归一化陷阱**（P7、P21、P32）：Aoki (36) 的 `B₀ ≪ N²Q·L⁸` 应为 `N²L^{−6}/Q`；
  `a*` 普适化；平方自由归一化。
* **审计者自身错误**（P19、P28、P29、P30、P33）：本库自己的误读与笔误，全部登记并更正。

### 2.7 外部社区四级审计榜

四级阶梯：① 命题保真（防弱化）② 第三方可复现编译 ③ 独立 comparator ④ 多内核 + 仅标准公理。

| 项目 | 审计对象 | ① | ② | ③ | ④ | 本库判定 |
|---|---|---|---|---|---|---|
| **Visio-Vanitas/buchstab-switching** | `main@f6a583f`（含 `c47c508` k2）、`feat/k2-pure-grh-v436@e30b263`、`feat/one-plus-one-v436@00452dc`（v3，K=12） | 源码级 | 未做 | v2 有第三方日志（作者协作方）；v3 无；comparator 只覆盖无条件部分 | 工具存在，未跑 | k2 1+2（GRH）⚫/🟠；`1+1/` 三条解析前提为显式 `Prop`，`certify_linnik_r.py`（3,495 行）是 K=12 唯一未形式化环节；**未独立构建 = 未采信** |
| **subfish-zhou/goldbach-lean** | `main@9d4c3a40` | ✅ 逐字用 Mathlib `Nat.Prime`/`Even`，无弱化 | **Chen 链 ✅** 4,401 jobs / 0 error / 三条标准公理；**1+1.9 链 ❌** 177/1,432 模块（12.4%）后因提交量天花板停止 | 🟠 Palomar 包在但**未注册** | 未复现 | 陈氏 1+2 **本库已独立构建通过**；1+1.9 待 ≥32 GB 机器；Harcos/Stepanov 常数需专家核对 |
| **Wenqi Zhu Zenodo 24653682（1+1.73307）** | 2026-11-29；关键输入 = Pascadi *Forum Math. Pi* 14 (2026) e8 = arXiv:2404.04239v3 | ✅ | 数值 ✅ 12 组 11 PASS；Lean `Checked` ✅ 7,563 jobs（**仅中间指数** 1.74387…，非标题指数） | ❌ | ❌ | 🟡 预印本，数值可复算、关键解析输入可追溯到同行评审；框架层（Chan aiXiv:2611.000001）🟠；**不采信为定理** |
| **Yi Yu Zenodo 24658308/09/13** | 2026-11-29；依赖 `riemann-hypothesis@9ddcda64` | 09 ✅；08 🟠（无条件性押在未审计的 Lean GRH 上）；13 ✅（比经典 Chen 更强） | 09/08 🟡（`SHA256SUMS` 26/26、732/732；249 盒最小余量 0.008139 复现）；13 🟠 未构建 | 🟠 自述"未经外部评审" | 🟠 nanoda 自述 | 核验层面看 kernel，数学层面 🟠；`main.tex:99` 自述"We did not run a second proof checker… and we did not audit the whole proof" |
| **goldbach-frontier / wide-signed / 1-plus-1.74695** | `@5d25f215` / `@02495b62` / `@3ad33a5` | ✅ | frontier ⬜（29 GB/证书）；wide-signed ⬜（自述阶段归档）；1.74695 ✅ 6 文件编译通过 | frontier 🟡 部分（0 禁用词 + 两份 level-3 证书独立重算成功）；wide-signed ✅；1.74695 🔴（奇偶 NO-GO） | ⬜ | frontier **🟠 外壳干净、数学未验证，不得作事实引用**；wide-signed 🟢 诚实归档；1.74695 🟢 Lean 干净 / 🔴 奇偶否决 |
| **CGandGameEngineLearner/goldbach-proofs** | `main@276a9e6`→`20c66ae`→`492cd47`；本地 HEAD `6a54a836` | ✅ | 未做（平台自身核验） | 部分 | — | 平台层 1,015 已证 / 146 开放；`RepresentationWeightBridge` 等工具模块 🟠 未入 `verified-imports.json`；**`FrontierNoSiegelZero` 审计预警见 7A-E6** |

其他被标记的仓库/预印本（不逐条展开）：`alpha-squared-labs/Lean-Goldbach` 🔴、`nisbenz/goldbach-grh-lean` 🔴
（7–11 条显式 axiom）、`addq0320-alt/goldbach-grh-lean4` 🔴、`UyNewNas/chen-theorem-lean` 🔴、
`CaptainSude/Liouville-Goldbach` ⚠️（不是哥德巴赫）、`kimihiro64/bombieri-vinogradov` 🟠、
`calr3/ternary-goldbach` 🟠（Hubbard 独立 comparator 通过）、`teorth/IEANTN` 🟢（Tao 维护）、
`AndrewVSutherland/schoenfeld-rh-lean` 🟢、`nil-commits/maynardlean4` 🟢、
`openai/math` 准 RH 🔴（7/12 的承重输入）、Qazaqzeh–Rawashdeh arXiv:2611.09007 🔴（两周内撤回）、
Zenodo 18075598（Keeble）🔴、Hexagon 2611.00415v1 / 2610.00560v4 🔴。

### 2.8 自纠错记录（节选）

| 位置 | 旧 | 新 |
|---|---|---|
| Wave 2B E4 → 5C | 双重级数"发散，需要零点对相消" | `ℓ² \ ℓ¹`；`η* = 1/2` 免费；墙在 N 方向（CLPF） |
| Wave 2B E9 → 4A E14 | 函数域 `deg K = 1` 无节省、`deg K ≥ 2` 有 | μ 表漏 `found³ \| m`；修正后无定性差别，**E9 撤销** |
| Track B 原型 → Wave 3 | `σ₂* = 0.0246`，尖锐 `σ_U = 1.0713` | 漏乘 `c_V·e^γ ≈ 1.4958`；`σ₂* = 0.0165`，`σ_U ≤ 0.9216 < 1` |
| Wave 3 → 6B | S2 边界 `2.6582` | 精确 `1361/512 = 2.658203125` |
| Wave 4A → 5A P28/P29 | `T_2` 公式；`R_GRH ≤ 0.65` | 公式更正（`Σ_{d<N/K}μ(d)Σ_{K<j<N/d}μ²(j)Λ(N−dj)log(j/K) + R₂`）；`R_GRH ≤ 1.75` |
| Wave 5B F5 → 6A-E3 | `J_dyad ≈ 2×` 全 MGF | `K₀ = 0` 时精确等于纯 MGF |
| Wave 5C → 6C-E4/E6 | GUE-CROSS 0.26 / SAME 0.55 / POIS 1.17；共轭特征零点集相同 | 0.39–0.62 / 0.77–1.25 / 0.92–1.03；共轭对按 CROSS |
| Wave 6B → 7A-E2 | "平方自由模数无大平方能级" | 不适用于 Kloosterman 分数；障碍是指标 |
| §6.1 | "山东大学路线已被证明无法走通" | 精确化：`GRH + R` 条件性 1+1 = DEAD END（🟠）；无条件 1+1.9 = NOT REFUTED / NOT REVIEWED |

---

## 3. 原创工具清单

### 3.1 四套零 Mathlib Lean 4 工具库

总目录 `research_hub/lean_tools/`；统一说明与一键回归见 `lean_tools/README.md`。

| 库 | Wave | 形式化内容 | `#print axioms` 条目 | jobs | 负向测试 |
|---|---|---|---:|---:|---:|
| `parity_nogo` | 4B | 1+1-盲性、Ω ≥ 2 障碍、扩锥 No-Go、有理预算 `c* = 6556/10000 < 1`、精确有理 LP 弱对偶与整数缩放证书 | 20 | 17 | 3 |
| `fejer3_bridge` | 5B | Fejér-3 普适圆盘 SOS（多项式反射层）、二进制桥梁放大器 | 10 | 11 | 4 |
| `cel_swar` | 6A | 位掩码（SWAR）素数证书：完备性在内核中复核；CEL 包络格 | 25 | 17 | 4 |
| `clpf_floor` | 6C | CLPF 有限 Bohr/Walsh 地板：Parseval、地板、正密度、必要性 | 7 | 9 | 3 |

**共同不变量**：Lean 4.36.0；`lake-manifest.json` 的 `packages` 为空（零外部依赖）；零 `sorry` /
`admit` / 自定义 `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` / `implemented_by` /
`ofReduceBool` / `debug.skipKernelTC`；所有导出定理仅依赖 `[propext, Classical.choice, Quot.sound]`
的子集；每个库都有 `Negative/` 目录，其中的伪命题必须被内核以
``Tactic `decide` proved that the proposition ... is false`` 拒绝。

**Wave 7C 总装验证（`python -I verify_all.py`，LEAN_NUM_THREADS=4，2026-11-30）**：**26/26 全绿**——
4 个工程 × （禁用词扫描 0 命中 / `lake clean && lake build` 退出码 0 / 公理审计 0 非标准 /
负向测试 14/14 被拒绝）+ 8 份 LP 证书内核复核 + 审计仪自检（9 算例、8 份重发射证书与仓库内证书
**逐字节一致**、`--lean-check` 通过）+ 基线无漂移。

**`cel_swar` 压测（P = 65536，含完备性内核复核）**：完整证书 99.2 s 通过，峰值工作集 28.5 MB；
`primes_exact`（`∀ n < 65536, mask.testBit n = true ↔ PrimeN n`）仅依赖三条标准公理；同尺度负向测试
10.9 s 被拒绝。扩展曲线（独立 `lean` 进程 wall time）：

| P | 4,096 | 8,192 | 16,384 | 32,768 | 65,536 |
|---|---:|---:|---:|---:|---:|
| 完整证书 | 7.4 s | 15.4 s | 23.5 s | 48.6 s | **99.2 s** |
| 仅 `checks` | 5.1 s | 7.4 s | 23.3 s | 31.5 s | 52.3 s |
| 单条包络定理 | 4.0 s | 5.2 s | 10.0 s | 14.1 s | 26.8 s |

拟合指数：完整证书 `~ P^0.915`；扣除 ~2.6–3.8 s 的固定开销后 `checks` 的净耗时近似线性
（`≈ 0.8 ms × P`），与位掩码复杂度 `O(P·log log P)` 次字并行位运算一致。外推：P = 2²⁰ ≈ 26 min，
P = 2²⁴ ≈ 7 h，内存不随 P 增长。对比：朴素 `List.contains` 完备性检验在 P = 4096 上 900 s 未完
（RSS 6.5–7.6 GB）——SWAR 加速 > 120×；Wave 3 的 CEL 原型（列表 + 试除，仅包络、不含完备性）在
P = 65536 上测得 194.4 s，而本轮含完备性的完整证书为 99.2 s。

> 压测中发现并修正的两个问题：(i) `emit_cert.py --tamper composite` 置位 `P−1`（奇数），在
> P = 8192 时 `8191 = 2¹³−1` 是素数，"篡改"证书其实诚实，内核正确接受——压测改用 `P−2`；
> (ii) 负向探针最初因命名空间闭合名不一致而以语法错误退出 1（退出码对、理由错），已修正并要求
> 输出必须含 `is false`。

### 3.2 `parity_auditor.py` —— 通用预印本奇偶体检仪

* 1,280 行纯标准库（`fractions` / `decimal` / `argparse`），**无浮点进入任何报告数值**；
* 融合 **FSS**（有限单纯形筛：Bland 两阶段单纯形 + 精确有理 LP + 对偶证书）与 **CEL**
  （可判定包络格 + 零 Mathlib `decide` 证书发射）；
* 9 个内置算例（Visio K2 三种记账、Li–Liu 1+1.9、Huang–Li 两种记账、完美 Type-II 两种、Selberg 地板），
  任意论文参数经 `--config` / 命令行参数输入；
* 输出 `Φ₀`、`σ₂*`、奇偶缺口倍数、`c*`、声明规则余额、`θ'` 扫描、`(1+a)` 扫描，以及可被 Lean 内核
  复核的证书；`--lean-check` 直接调 `lake env lean`。
* 局限：解析链（论文参数 → 有限格模型）**未形式化**；Lean 侧只核验"给定 LP 数据与见证，最优值恰为 φ
  且奇偶不等式成立"。模型层有 `trackb` / `corrected` 两种，`σ₂*` 是保守值（`Φ₀` 取下界、`T₂` 取上界）。

### 3.3 纯标准库数学工具原型

| 工具 | 作用 | 位置 |
|---|---|---|
| **FSS** 有限单纯形筛 | 切换筛的奇偶预算 `σ₂*` 与可行域 | `experiments/fss_parity_budget.py`、`wave3_fss_stress.py` |
| **FFSS** 函数域切换沙盒 | 在 `F_q[t]` 上零解析输入地检验切换架构（54 样本恒等式 0 违例） | `experiments/ffss_function_field.py` |
| **ADG** 反对角 Gowers 诊断 | 判定 `U^k` 判据对逐点 1+1 是否空转 | `experiments/adg_gowers_diagnostic.py` |
| **CEL** 可判定包络格 | 整数缩放包络 + `by decide` 证书（join / meet / add / scale / 加权和） | `experiments/cel_envelope.py`、`cel_swar/Envelope.lean` |
| **ZAEH** 零点可加能量假设 | 首个**和坐标**零点统计量（去趋势方差/均值），文献无先验；真实零点实测无异常峰 | `wave5c_zero_pair_*.py`、`wave6c_zaeh_real.py` |
| **CLPF** 系数级奇偶地板 | 概周期地板的精确有理/符号框架 + 真实零点显式窗口界 | `wave6c_clpf_floor.py`、`clpf_floor` |
| **L-函数零点引擎** | 自研 ζ（79 零点，偏差 1e-9）+ 34 个本原 Dirichlet L 函数零点；GUE 三对角（KS 0.0032） | `wave5c_lfun_zeros.py`、`wave5c_gue_heights.py` |
| **Kloosterman 分数预算计算器** | 10 条已知界（DFI 1997、BC 2018、DRZ 2026、Wright I/II、Pascadi Weil/谱、DFI 猜想）作为精确有理指数函数 `t(v,a,m,n)`；`--selftest` 10/10 | `tools/kloosterman_fraction_budget.py` |
| **`certify_linnik_r.py` 审计工具** | 13 项独立核查 + F2 陷阱复现 + 转移自动机 vs 暴力 MGF + `K` 变体生成 | `explorations/scripts/wave5b_*.py` |
| **Lean 审计脚本** | 禁用构造扫描、依赖锥、树外编译、公理检查 | `experiments/wave6c/audit/`、`wave7a_audit/` |

### 3.4 工具的适用范围与诚实边界

* 四套 Lean 库证明的是**有限/离散模型上的精确陈述**（有限恒等式、有理不等式、具体筛锥的 No-Go），
  不是任何关于全体偶数的解析命题。CLPF 的连续陈述 `mean|D|² = 2Σ|c_j|²` 只以"连续类比"出现。
* `parity_auditor.py` 的模型是 PNT + Mertens 一阶模型，不是证明；`σ₂*` 对 `A₀`、`ERR₀` 的敏感度
  可达 ±100%，只能作定性诊断。
* `cel_swar` 的包络尾项用 Rosser–Schoenfeld 型 Mertens 上界（发射时 `decimal` 向外取整），
  数值严谨但解析证明在文献中。
* 所有"NO-GO"都是**某类架构在某组假设下不可能**，不是"1+1 不可证"。

---

## 4. 下一步最有潜力的前沿突破口

每条给出：可判定的里程碑、现状、证据、复现路径、风险与判伪条件。

### 4.1 指标稳健的 Kloosterman 分数界（B13 远乘积硬核）

* **里程碑**：证明（或证伪）一个**指标稳健**的双线性 Kloosterman 分数界
  `Σ_{m~M} Σ_{n~N,(m,n)=1} Σ_{a~A} α_m β_n ν_a e(ϑ·a·m̄/n) ≪ ‖α‖‖β‖‖ν‖ (MNA)^{1/2−δ}`，
  在 `|ϑ|A ≍ MN`（即顶块 `κ₀ = λ+μ−1`）处仍有 `n^{λ+μ−1}` 量级节省；一旦成立，B13 可达域从
  `2λ+3μ < 1361/512` 扩到硬核内部，`goldbach-proofs` 研究台 B13 链的第一个未证环节即可闭合。
* **现状**：2026 文献群（Pascadi 2611.34917、DRZ 2601.00292、Wright 2604.25177 / 2608.27732）
  的节省随 `|ϑ|A/(MN)`、`|ϑ|A²` 衰减或要求 `A ≤ X^{1/10}`；4,151 个远区格中 0 格可行（7A-E1）。
  平方自由模数**不是**障碍（7A-E2）。
* **证据**：⚫ 精确有理账本；`tools/kloosterman_fraction_budget.py --selftest` 10/10，
  与实验脚本 5,250/5,250 一致。
* **复现**：`python -I explorations/scripts/wave7a_kloosterman_b13.py`；
  `python -I tools/kloosterman_fraction_budget.py --M 0.6 --N 0.5 --A 0.1 --theta 1`。
* **风险**：等价于 Titchmarsh 型幂节省，而 Drappeau 指出任何幂节省都会改进对 Siegel 零点的认识——
  这可能是硬墙。**判伪条件**：任何新界在 `κ ≥ κ₀` 仍给出 `> n^1` 的指数（账本会立即显示）。

### 4.2 单侧符号聚合 `Z(N;K*)` 的 Hardy–Littlewood–Chowla 型输入

* **里程碑**：对 `K* = √N·L¹²` 证明 `T₂ − E[T₂] ≤ (1−ε)·0.25·𝔖N`（等价于 `Z ≤ (1−ε)G`），
  或证明其**单侧**版本 `Σ_k |Δ₀|` 的精确界。带符号移动尾项已被 2026 文献无条件关闭，剩余的只有这一项。
* **现状**：`M1′` 反例（定理 4A.3）证明"GRH + Type-I/II"不够；Lichtman 的素数区间分割给不出
  `T₂` 节省（E16：例外 ℓ¹ 质量超余量 3.3–9.3 倍）；典型性需要 `X ≳ 2^{8192}`。
* **证据**：🧮 定理 4A.1 / 4A.3 / 4A.5；`parity_auditor.py --case huang_li_ehmu_switching` 给出
  临界分布水平 `θ'* = 9/10`。
* **复现**：`python -I explorations/scripts/wave4a_z_structure.py`（约 1 分钟）、
  `wave4a_parity_adversary.py`（约 1.5 分钟）。
* **风险**：单侧 Möbius–Λ 相关是 Chowla 型问题的核心难点。**判伪条件**：构造另一个与 `M1′` 不同的、
  保持"GRH + Type-I/II"但 `Z*/G` 远离 1 的伪 Möbius——本库脚本可在分钟级完成检验。

### 4.3 函数域 → ℤ 的破奇偶机制解构（ZT-1 / ZT-2 / ZT-3）

* **里程碑**：把 Sawin–Shusterman（Annals 2022，`q > 685090p²`）移除奇偶障碍的机制逐层翻译到 ℤ：
  ZT-1（Stickelberger–Weil 分层的定量桥 `Ω(f(n)) ↔ ω(f mod p)`）、ZT-2（ℤ 版"消失圈"）、
  ZT-3（Euler 因子刚性判据，EFRT）。任一成立即给出一个**非线性**的奇偶破缺输入。
* **现状**：三道鸿沟已精确化——无 Frobenius；Stickelberger 只给局部信息；Burgess 1/4 障碍与
  `M(x,χ) = Ω(√x)`。ZT-1 桥检验为负（E17），ZT-3 的 EFRT 缺陷在 `T₂` 上对 `M1′` 精确不可见
  （`ΔT₂ = 0.0000`）；ZT-2 尚无候选。函数域沙盒在 `deg K ≥ 2` 有实质节省。
* **证据**：🧮 `wave4a_ff_frobenius.py`（五层解构，q = 3,5,7、d ≤ 8 逐点验证）、
  `wave5a_zt1_stickelberger.py`（9,772 个首一多项式 0 失配）、`wave5a_zt3_efrt.py`。
* **风险**：ℤ 上没有 Frobenius，机制可能根本不可翻译。**判伪条件**：给出 `Ω(f(n))` 与
  `ω(f(n) mod p)` 无定量桥的严格论证（本库的桥检验已给出强数值证据）。

### 4.4 社区形式化资产的审计与接驳（工程性、高确定性收益）

* **里程碑**（按可行性排序）：
  1. 在 ≥ 32 GB 内存 / 64 GB 页面文件的机器上完成 `subfish-zhou/goldbach-lean` 的
     `Goldbach.OnePlusOneNine`（1,432 模块）独立构建——本库已验证前 177 模块 0 error、9 模块/分钟，
     预计 ≈ 2.3 h；
  2. 在专用构建机上完成 `goldbach-frontier` 的 L2（29 GB/证书），把 29/225 从"外壳干净"推进到
     "可复现"；
  3. 审计 `FrontierNoSiegelZero` 的唯一非经典步骤（双二次域插值行列式 `:8189` +
     `Lemma3.interpolation` `:7720`），或至少用 nanoda / lean4lean / con-leche / con-ron 做独立内核重放；
  4. 把 `certify_linnik_r.py`（3,495 行）的 F2 陷阱（静默 `min(1,·)` 截断）修成
     `assert max_R2 ≤ 1`，并把 K=12 的数值证书接口化为 Lean 侧的显式 `Prop`。
* **证据**：⚫ 本库四级审计（Wave 2A / 4C / 6C / 7A）；复现命令见各报告。
* **风险**：这些工作不触及奇偶墙本身；它们的收益是**把社区的"已证"边界钉死**，避免在未验证的
  断言上继续搭楼。

### 4.5 工具侧：把审计链本身变成可判定对象

* **里程碑**：(a) 把 `parity_auditor.py` 的解析链（论文参数 → 有限格模型）至少在
  `c*` 与 `σ₂*` 两个量上形式化，使"某预印本奇偶不可行"成为一条 Lean 定理而非数值报告；
  (b) 把 `cel_swar` 推到 P = 2²⁰（外推 ≈ 26 min）与 2²⁴（≈ 7 h），并用它为 `certify_linnik_r.py`
  所需的素数表提供内核级完备性；(c) 把 ZAEH 与 CLPF 的判据语言接入审计仪，作为新预印本的
  "零点侧体检"。
* **证据**：⚫ 本轮总装 26/26 + P = 65536 压测。
* **风险**：低；收益是让后续每一轮研究的结论都自带可复核的证书。

> **没有列入的方向**（已封死，见 §2）：二进峰剥离 / 全 L `M_dyad`（6A-E1/E2）、Fejér-3 核迁移到
> 中央例外集（G1）、Ramanujan / GRH 改善 1+a（6B-E3/E4）、PCC 作为相消输入（5C-E2）、
> 熵方法（5C-E5）、Gowers 范数逐点 1+1（§7.2）。

---

## 5. 证据等级与复现总表

| 结论 | 证据 | 复现入口 |
|---|---|---|
| 四套库全部定理 | ⚫ Lean 4.36.0 内核 + `#print axioms` | `cd research_hub/lean_tools && python -I verify_all.py` |
| `parity_auditor` 9 算例 | 🧮 精确有理 + ⚫ 8 份证书 | `python -I tools/parity_auditor.py --all` |
| P = 65536 完备性复核 | ⚫ 99.2 s，峰值 28.5 MB | `python -I lean_tools/stress_cel_swar.py --Ps 65536` |
| Track A 四刻度 | 🧮 | `explorations/scripts/track_a_*.py` |
| 定理 4A.1 / 4A.3 / 4A.5 | 🧮 | `explorations/scripts/wave4a_*.py` |
| 命题 5C.1–5C.5、ZAEH | 🧮 | `explorations/scripts/wave5c_*.py`、`wave6c_zaeh_real.py` |
| CLPF 真实零点地板 | 🧮 + ⚫ | `wave6c_clpf_floor.py`、`lean_tools/clpf_floor` |
| K = 12/11/10/8 预算 | 🧮 | `wave6a_k11_dyadic.py`（需 `certify_linnik_r.py` 源文件） |
| `T_*(θ) = 5/8 − θ/6` | 🧮 精确有理 LP | `wave6b_ramanujan_phase.py` |
| B13 硬核 / Kloosterman 账本 | ⚫ 精确有理 | `wave6b_b13_hecke_fricke.py`、`wave7a_kloosterman_b13.py` |
| 外部项目四级审计 | ⚫ / 🟠 | `explorations/WAVE{2,4C,5A,6C,7A}*.md` |

主要文件：`INDEX.md`（总索引）、`NEWS_WATCH.md`（巡检日志）、`explorations/DEAD_ENDS_AND_EXPLORATIONS.md`
（死路档案）、`explorations/TRACK_A_PARITY_BARRIER.md`、`explorations/TRACK_B_NEW_TOOLS.md`、
`explorations/WAVE2…WAVE7A_*.md`（13 份报告）、`lean_tools/README.md`（工具库总装说明）。

---

## 6. 局限与诚实声明

1. **本项目没有证明 1+1，也没有证明任何"1+1 不可证"**。所有 NO-GO 都是"某类架构在某组假设下不可能"。
2. 本白皮书的数值来自本库脚本的精确有理/整数运算或 Lean 内核；凡引自外部的数值均标注原始出处，
   未经独立复算的外部结论按 🟠 / 🔴 处理，**不作为事实引用**。
3. `parity_auditor.py` 的模型层（PNT + Mertens 一阶模型）不是证明；`σ₂*` 的绝对值对模型参数敏感，
   只有"远低于奇偶地板"这一定性结论稳健。
4. 外部社区的最高价值资产（subfish 陈氏 1+2 链、Visio k2、Our-Proof 1+2）都**条件于 Dirichlet GRH**
   或未审计的机器证明；GRH 本身在 `lsernau/grh-lean@72fead1` 中有机器证明，但"尚无人类通读"。
5. Wave 7B（Linnik K=6 与 `goldbach-frontier` 29/225 解构）在本白皮书定稿时仍在进行，其结果未纳入。
6. 本白皮书引用的 2026 年文献（arXiv:2611.34917、2601.00292、2604.25177、2608.27732、2606.05224、
   2610.15784、2605.17825、2404.04239v3 等）均为预印本或新近发表，其正确性由原作者与同行评审负责；
   本库只核验了自己复算的部分。
