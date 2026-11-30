# Wave 6A：二进峰剥离试探 GRH 全范围 K=11 × 零 Mathlib 高性能 SWAR/CEL Lean 4 工具库

> 作业：`job_m78_wave6a_dyadic_peak_k11_and_cel_swar`（MiniMax-M78 max）
> 日期：2026-11-30　　上游：`buchstab-switching@feat/one-plus-one-v436` 的 `1+1/scripts/certify_linnik_r.py`（**只读**，本轮零修改）
> 脚本：`research_hub/explorations/scripts/wave6a_k11_dyadic.py`（独立纯标准库实验，1,073 行）
> 输出：`research_hub/experiments/wave6a/`（本 Attempt 的 `work/out/` 同步副本）
> Lean 库：`research_hub/lean_tools/cel_swar/`（Lean 4.36.0，零 Mathlib / 零 sorry / 零 native_decide）

---

## 0. 结论摘要（TL;DR）

| # | 结论 | 状态 |
|---|---|---|
| 1 | **先验检索闸门**（23 次检索/抓取，见 §1）：Linnik–Goldbach 的 2026 纪录（Li–Liu K=6 无条件 / K=5 GRH；Johnston–Trudgian）**全是渐近的，abs 页无任何显式 N₀**；Visio 的 K=12 是**唯一**公开的全范围显式产物（且是 **GRH + `EmpiricalGoldbachBase` 条件**）；**显式 K=11/10/8 全网无先验**。"二进峰剥离"**无先验**（最近的邻居是 Heath-Brown–Puchta 的"大值集测度界"与 Aistleitner 等的 lacunary LDP/MGF；**二进速率函数 I₂ 已是发表量**）。Lean 侧 SWAR 素数筛有强先验（PlummersSoftwareLLC/Primes #1086：`Array UInt64` 装箱墙、striping 1.38×、dense marking 1.16×），**零 Mathlib 内核完备性证书无先验**。 | ✅ |
| 2 | **K=11 二进峰剥离（有限板）**：独立实验脚本在 L=70（K=11 最差板）上做 21 组 (K₀, M) 严格区间算术扫描。**最优 K₀=46, M=35：余量 −0.1612**（上游 K₀=36, M=35：−0.1667），**仅改善 0.0055**。把二进峰**全部**剥离（K₀=L=70）时 H₀ 降到 0.15566（−7.6%），但二进弧 L² 误差达 2.17×10⁴ ⇒ 余量 −2.2×10⁴。**即使把二进弧误差理想化为 0，H₀ ≥ 0.15566 ⇒ rhs ≥ 1.100 ⇒ 余量 ≤ −0.100**：该杠杆在 L=70 最多能补上 0.167 缺口中的 **0.066**。全范围基线（28 板 + 尾）：**K=11 在 L ∈ [70, 109] 与尾段 L ≥ 140 失败，仅 L ∈ [110, 139] 通过（最好 +0.0486）**。 | ❌ 未闭合 |
| 3 | **"全 L M_dyad"被一个单调性障碍封死**：二进弧 L² 误差比 **随 N 增长**（`vert_L2 ∝ √N·2^{−2M}·polylog`），固定孔 (K₀, M) 无法服务 L ≥ L_tail 的**一致尾**。实测 (0,52)：L=140 时 2.9×10⁻³，L=150 时 0.113，L=160 时 4.26，L=180 时 5.9×10³。同时前向 CW 界对峰值剥离**不敏感**（ln C_u 由体态决定）：K₀=0,M=52 的孔只把 ln C 从 62.634 降到 62.634（界不动），K₀=60,M=52 降到 62.265（Δ=0.37）。尾段余量：纯 −0.0755，孔 (0,52) −0.0948，孔 (60,52) −0.0878，**全部更差**，且一致尾本身非法。 | ❌ 结构性封死 |
| 4 | **F2 陷阱已根治**：新脚本对每个 28 方向多边形**先做精确有理顶点断言**（多边形 ⊆ 闭单位圆盘且 ⊆ D(1/5,4/5)，凸性 ⇒ 顶点检验充要），通过后才允许任何 `|z|² ≤ 1` / `|(z−1/5)/(4/5)|² ≤ 1` 截断；违例直接抛 `F2Violation`。本轮共 **9,928 次**断言（扫描 9,408 + 尾 520），最大顶点 |z|² = 0.9097，**违例 0**。 | ✅ |
| 5 | **零 Mathlib / 零 sorry / 零 native_decide 的 SWAR 素数包络库 `cel_swar`**：位掩码 + 字并行（SWAR）检查，`lake clean && lake build` **34.0 s / 17 jobs / exit 0**；`Cert4096` 与 `Cert16384` 各 **28 s**（含**完备性**内核复核）；`#print axioms` 25 条声明**全部 ⊆ [propext, Classical.choice, Quot.sound]**；禁用词扫描（去注释/字符串）**0 命中**；四个负向测试**全部 exit 1**。朴素 `List.contains` 基线：P=1024 35.0 s、P=2048 139.6 s（×4.0/翻倍）、**P=4096 在 900 s 上限内未完成（timeout，RSS 6.5–7.6 GB）**——本库 28 s，差距 >32×。 | ✅ |

---

## 1. 先验检索闸门（Prior-Art Search Gate）

> 由独立检索子代理完成（23 次 WebSearch/WebFetch）。只采信实际看到的页面；无法核实者标 UNVERIFIED。

### 1.1 Linnik–Goldbach 显式 / 全范围现状

| 条目 | 核实内容 | 出处 |
|---|---|---|
| Li–Liu《6 powers of 2 in the Linnik–Goldbach problem》 | abs 页只写 "sufficiently large even integers"；**无显式 N₀、无显式常数、无计算验证**。K=6（无条件）/ K=5（GRH） | arXiv:2610.15784（2026-10-11） |
| Johnston–Trudgian《An update on the Linnik–Goldbach problem》 | 综述；GRH K=6；**abs 页无显式常数/阈值**。"JT 无条件 K=7 / EH K=4"的说法**未在 abs 页出现**（UNVERIFIED，与我方内部记录冲突） | arXiv:2605.17825（v2 2026-07-22） |
| Visio-Vanitas `buchstab-switching@feat/one-plus-one-v436` 的 `1+1/` | 确认在线：K=12 全范围显式，Lean v4.36.0 + Mathlib；四个前提是显式 `Prop`（`EmpiricalGoldbachBase`、`FouradicLaplaceCirclePremise`、`FejerShortIntervalPositivityPremise`、`LinnikCircleAboveBridgePremise`）；margin 表与上游 `data/certify_linnik_r_output.txt` 一致（L=71 0.0255；L≥140 0.1245）。**修正**：K=12 全范围是 **GRH 条件**（`DirichletLNonvanishingRightOfHalf`）+ `EmpiricalGoldbachBase`，只有有限桥 `[28, (2¹³−2)·2⁶¹+4·10¹⁸]` 相对该前提无条件 | GitHub |
| 显式 K=11 / K=10 / K=8；其它 Linnik–Goldbach 形式化 | **NO PRIOR ART FOUND**（≥6 组检索）。`HasLinnikRep`/`certify_linnik_r`/`one-plus-one-v436` 无任何搜索索引足迹 | — |
| 相邻显式工作 | Bordignon–Johnston–Starichkova 显式陈氏定理（arXiv:2207.09452，N > exp(exp(32.7))）；subfish-zhou/goldbach-lean（陈 1+2 + Li–Liu 1+1.9）；calr3/ternary-goldbach（三元，零 sorry、零 native_decide，Comparator 于 2026-11-21 接受 `2301f04`） | — |

**闸门裁决 (1)：GO**——生态位（"全范围显式 K<12"）仍然空；本轮目标合法。

### 1.2 二进峰 / lacunary 峰剥离

- **NO PRIOR ART FOUND**（≥7 组检索）：没有工作把 a/2^k 的邻域从劣弧中剔除、没有工作从 lacunary MGF 中移除宽度 2^{−L} 的"0 峰"、没有工作在圆法预算里使用 Ruelle–Perron–Frobenius / Collatz–Wielandt 余弦势谱半径界。
- 最近的邻居（必须防御性引用）：
  - **Heath-Brown–Puchta**（math/0201299）："uses a new technique to bound the measure of the set on which the exponential sum formed from powers of 2 is large"——**测度界**，不是 MGF 界，无显式 N₀；
  - **Aistleitner–Gantert–Kabluchko–Prochno–Ramanan**（arXiv:2012.05281）：lacunary 和的 LDP；对 a_k = q^k 有速率函数 **I_q**——**二进速率函数 I₂ 已是发表量**，我方"压力 = log ρ"的表述必须相对 I₂ 定位，不得声称新；
  - **Aistleitner–Frühwirth–Hauke–Manskova**（arXiv:2502.20930）：Hadamard-gap 和的 MGF 与 moderate deviation，"sharp threshold where arithmetic effects start to play a role"；
  - Formica（*Axioms* 15(1):5）：Hadamard-gap 和的显式非渐近 Chernoff 常数。
- **闸门裁决 (2)：GO（新颖性成立）**，但须引用上述四篇并把 I₂ 作为已知量。

### 1.3 Lean 4 位掩码 / SWAR 素数核优化

- **PlummersSoftwareLLC/Primes PR #1086**（2026-09/10，已合并）："Bit packing is not a free win in Lean"；朴素 1-bit 打包比字节版**慢 20%**；**striping by `i % 8`** 贡献 1.38×，**dense marking**（p ∈ {3,5}）再贡献 1.16×；端到端 1.60–1.71×。
  **表示墙（关键）**："Lean has no packed word array to mark through"；`Array UInt64` 每元素一个装箱对象（64 位值不能是 tagged immediate）；`FloatArray` 模拟字存储 1.29 ns/store vs 字节 0.29 ns/store，整体**净亏**（作者放弃）。
  → 我方的设计选择因此是**内核侧**的 `Nat` 位掩码（GMP limb 即 64 位字），而不是运行时 `Array UInt64`。
- **LeanCert**（PrimeNumberTheoremAnd）：`.kernel` 模式"never falls back to native verification"；**"kernel reduction itself is not heartbeat-interruptible"**；内核/原生交叉点约 **10⁴ 有限和项**（超线性，+1.5 GiB RSS）。→ 我方 `set_option maxHeartbeats 0` + `maxRecDepth 8000000` 的做法与之一致。
- Lean 4 changelog 2026-10-30：`Nat.trailingZeros` 高效化、`BitVec.clz/ctz` 改写、`String.toList` 内核线性化。`BitVec w` 只是 `Fin (2^w)` 包装，**内核不比 `Nat` 快**。
- **NO PRIOR ART FOUND**：零 Mathlib、`decide`（非 `native_decide`）的素数/筛**完备性**内核证书。
- **闸门裁决 (3)：GO**；已知的死路（`Array UInt64` 装箱墙、FloatArray 模拟字、BitVec 无加速）已在我方设计前排除。

### 1.4 近两周 1+1 / Goldbach 动态（含 4 个红旗）

| 红旗 | 内容 |
|---|---|
| **A（硬）** | arXiv:2611.09007（Qazaqzeh–Rawashdeh《An Elementary Proof of the Binary Goldbach Conjecture》）**2026-11-21 撤稿**；作者留言 "A couple of flaws have been identified" |
| **B** | Zitai Qin 秦子泰：≥7 个 Zenodo "final" 版本的无条件 1+1（圆法 + von Mangoldt + Laplace–Mellin），自述 Lean 进度 ~85%（劣弧核心 70%），自承曾被 Annals 拒稿，无公开 Lean 仓、无独立核验 |
| **C** | "GPT-6 Astra proves Linnik's variant of the Goldbach conjecture"（KuCoin/BlockBeats 等）**是误称**：实为 Liouville–Goldbach（Shusterman/Mangerel），与 Linnik–Goldbach 无关；Mangerel Prop 4.1 被报告有争议（UNVERIFIED） |
| **D** | aiXiv《Theorem (1+1.75)》（Chan，署 "GPT-6 Astra Ultra"，2026-11-06）：r ≤ q^{0.75}，**阈值显式无效**，无完成的 Lean 形式化，非 arXiv 平台 |

另：arXiv math.NT 2026-11-26 新增 26 篇**无** Goldbach/圆法/Linnik（#19 是 Lindelöf，不是 Linnik）；4×10¹⁸ 仍是同行评议的验证纪录。

---

## 2. 独立实验脚本 `wave6a_k11_dyadic.py`

### 2.1 设计

- **只读加载**上游脚本作为模块（`importlib`），使用其已认证的解析引擎（Weil–Cosine `K_chi`、Selberg 筛、`S_ex` 表、主弧误差、`dyad_arc_error_ratio_exact`）；**上游文件与仓库零修改**。
- **N1 F2-safe 多边形**：`polygon_f2_assert` 用精确有理数检验每个顶点 `|z|² ≤ 1` 且 `|(z−1/5)/(4/5)|² ≤ 1`（两者在 ℝ² 上凸 ⇒ 顶点检验对凸多边形充要）；`polygon_max_Q_and_R2_F2safe` 在断言通过后**不再使用任何 `min(1,·)` 截断**（直接用凸性段端点最大值，仍是合法上界），并在每段再断言 `≤ 1`。违例抛 `F2Violation`。
- **N2 自由 (K₀, M) 的二进孔自动机**：`hole_transfer_sweep`（与上游同构的 2⁶⁰ 缩放整数 DP、外向舍入）。K₀=0 ⇒ 不剥离任何峰（数值上**精确等于**纯 MGF，纠正 Wave 5B 的 F5 记法：上游的 `tot_fin *= 2` 是初值质量约定，J_dyad(K₀=0) = 纯 MGF，**不是** 2×）；K₀ ≥ L ⇒ 剥离全部二进峰。
- **N3 前向密度 Collatz–Wielandt 尾界**：`cw_hole_tail` 计算 ρ = 带孔前向密度（L_tail 步，孔只作用于前 K₀ 步），π = 体算子左特征向量（幂迭代），给出对**所有 L ≥ L_tail** 成立的 `J_excl(L) ≤ max(ρ/π)·λ^{L−L_tail}·avg(π)`。
- **N4 账本**：逐板余量、逐项分解、`dyad_base` 显式计入 `maj_err`。

### 2.2 交叉校验（全部通过）

| 校验 | 结果 |
|---|---|
| `hole_transfer_sweep(K₀=36,M=35)` vs 上游 `J_dyad`（L=70, key 0） | 9 个 t 值**逐位一致** |
| `hole_transfer_sweep(K₀=0)` vs 纯 MGF | 一致（ln J = 51.585 = 纯 MGF） |
| F2-safe 板验证 vs Wave 5B K=11 记录（L=70） | rhs 1.1667 / H₀ 0.16854 / xmax 0.8473 / d\*=8 / ci=4 / **margin −0.1667 完全一致** |
| 前向 CW vs 上游后向 CW（纯，L_tail=140，key 0） | ln C：t=0.8 31.709 vs 31.510；t=1.1 62.634 vs 62.245；λ 完全一致（1.2591 / 1.5764 / 2.1636） |
| F2-safe 尾验证（上游纯 CW） | xmax 0.7991、H₀ 0.08603、**margin −0.0755**（与 Wave 5B 一致） |

---

## 3. K=11 二进峰剥离：实测数据

### 3.1 最差板 L=70 的 (K₀, M) 扫描（严格区间算术，4 个子板取最差）

`lnJ` 为方向 0、t=1.45 的 ln J；`dyad_err` 为该子板的二进弧 L² 误差比；余量 = 1 − rhs。

| K₀ | M=33 | M=34 | M=35 |
|---|---|---|---|
| 0（不剥离） | lnJ 51.585 · dyad 1.12e−2 · H₀ 0.21361 · **−0.4805** | dyad 3.02e−3 · **−0.4700** | dyad 8.46e−4 · **−0.4672** |
| 20 | lnJ 50.055 · dyad 3.40e−2 · H₀ 0.18306 · **−0.2972** | dyad 1.07e−2 · **−0.2757** | dyad 3.54e−3 · **−0.2738** |
| 36（上游） | lnJ 49.081 · dyad 6.17e−2 · H₀ 0.16460 · **−0.2065** | dyad 2.04e−2 · **−0.1686** | lnJ 49.285 · dyad 7.17e−3 · H₀ 0.16854 · **−0.1667** |
| **46** | lnJ 48.925 · dyad 8.58e−2 · H₀ 0.16181 · **−0.2154** | dyad 2.98e−2 · **−0.1654** | lnJ 49.211 · dyad 1.13e−2 · H₀ 0.16723 · **−0.1612（最优）** |
| 56 | dyad 1.29 · H₀ 0.15566 · **−1.3865** | dyad 1.07 · **−1.1885** | dyad 9.76e−1 · **−1.1061** |
| 66 | dyad 1.23e3 · **−1229.9** | dyad 1.22e3 · **−1222.9** | dyad 1.22e3 · **−1219.4** |
| 70（全剥离） | lnJ 48.925 · dyad 2.17e4 · H₀ 0.15566 · **−21699** | dyad 2.17e4 · **−21668** | dyad 2.17e4 · **−21653** |

（F2 断言：9,408 次，最大顶点 |z|² = 0.9097，违例 0。）

**读数**

1. **剥离确实有效但迅速饱和**：K₀ 从 0 到 36 把 ln J 降 2.3（51.585 → 49.285），H₀ 降 21%；K₀ 从 36 到 70 只再降 0.36（49.285 → 48.925），H₀ 只再降 7.6%。
2. **二进弧误差是硬约束**：`dyad_err` 的头项 ∝ 2^{K₀}/N（K₀=66 时 ~1.2e3，K₀=70 时 ~2.2e4），竖直围道项 ∝ √N·2^{−2M}。M 每减 1 误差 ×4–16。
3. **最优配置只值 0.0055**：K₀=46, M=35 把余量从 −0.1667 提到 −0.1612。
4. **理想化上界**：若把二进弧误差**理想化为 0**，H₀ 的最低可达值是 0.15566（K₀ ≥ 56, M=33；ln J 48.925 是 K₀ ≥ 46 后的平台），
   于是 `H₀·H_mult ≥ 0.15566 × 5.1886 = 0.8076`，其余项（shift 0.00579 + vA+T11 0.14059 + exc 0.1259 + maj 0.0199 + unspl 1.3e−5）合计 0.2922，
   **rhs ≥ 1.0998 ⇒ 余量 ≤ −0.0998**。**结论：二进峰剥离这一杠杆在 L=70 最多补 0.067，K=11 的 0.167 缺口无法闭合。**

### 3.2 尾段（L ≥ 140）与"全 L M_dyad"

| 配置 | ln C(t=1.1) | λ | dyad_err@N_min | xmax | H₀ | rhs | 余量 | 一致尾合法？ |
|---|---|---|---|---|---|---|---|---|
| 纯 CW（上游） | 62.245（后向）/ 62.634（前向） | 1.5764 | 0 | 0.7991 | 0.08603 | 1.0755 | **−0.0755** | ✅ |
| 孔 K₀=0, M=52 | 62.634 | 1.5764 | 2.94e−3 | 0.8017 | 0.08944 | 1.0948 | −0.0948 | ❌ |
| 孔 K₀=60, M=52 | 62.265 | 1.5764 | 7.29e−3 | 0.7993 | 0.08664 | 1.0878 | −0.0878 | ❌ |
| 孔 K₀=90, M=48 | 61.977 | 1.5764 | 2.70 | 0.7974 | 0.08518 | 3.7645 | −2.7645 | ❌ |
| 孔 K₀=36, M=35 | 61.955 | 1.5764 | 1.14e8 | 0.7972 | 0.08469 | 1.14e8 | −1.1e8 | ❌ |

**两个独立的封死机制**

1. **单调性障碍（决定性）**：二进弧 L² 误差比随 N **增长**（`vert_L2 ≈ 21.3·vert_C²·√N/2^{2M}`，`vert_C ∝ K₀`）。固定孔 (K₀, M) 的 `dyad_base(N)` 在 N ≥ N_min 上**无一致上界**：

   | L | N_lo | (36,35) | (35,40) | (0,52) | (60,52) |
   |---|---|---|---|---|---|
   | 86 | 6.13e26 | 4.35e−1 | 7.02e−4 | 5.41e−10 | 2.47e−4 |
   | 96 | 6.28e29 | 1.46e1 | 1.46e−2 | 1.45e−9 | 3.23e−7 |
   | 110 | 1.03e34 | 2.29e3 | 2.06 | 5.86e−8 | 3.97e−7 |
   | 140 | 1.10e43 | 1.14e8 | 1.03e5 | 2.94e−3 | 7.29e−3 |
   | 150 | 1.13e46 | 4.12e9 | 3.74e6 | 1.13e−1 | 2.61e−1 |
   | 160 | 1.16e49 | 1.48e11 | 1.35e8 | 4.26 | 9.31 |
   | 180 | 1.21e55 | 1.88e14 | 1.72e11 | 5.86e3 | 1.17e4 |
   | 200 | 1.27e61 | 2.33e17 | 2.15e14 | 7.77e6 | 1.44e7 |

   （每 +10 的 L 增长 ×2⁵ = √N 的因子。）要让误差在所有 N ≥ N_min 上一致有界，必须让 M 随 L 增长；但那样孔就随 L 变化，**CW 一致化要求固定孔**，两者不可兼得。任何基于"测度 × 劣弧上确界"的替代界（`meas(𝔄)·K_S2·√N·ln²N`）同样 ∝ √N。
   ⇒ **"把 M_dyad 推到全 L"在当前二进弧 L² 引擎下是结构性不可能**，不是调参问题。

2. **CW 界对峰值不敏感**：前向 CW 界 `ln C = ln(max ρ/π) + ln avg(π)` 的 `max ρ/π` 由体态决定；剥掉 |α| < 2^{−52} 的 0 峰只改变真实 MGF 0.4（62.245 → 61.84），但 CW 界**不动**（62.634）。只有 K₀=60 才降 0.37。换言之，**尾段的约束是谱半径（c₂ = (ln λ + κ)/t），不是 MGF**；λ 不受有限孔影响。

### 3.3 K=11 全范围基线（上游自动机配置 + F2 断言）

`baseline_K11.txt`（L=70..85 全取，L=86..139 每 5 取 + 139，共 28 板 + 尾；F2 断言 6,600 次，最大顶点 |z|² = 0.8496，违例 0）：

| L | 自动机 | C_Sel | xmax | H₀ | rhs | 余量 |
|---|---|---|---|---|---|---|
| **70** | M_dyad(36,35) | 4.841 | 0.8473 | 0.16854 | 1.1667 | **−0.1667（最差）** |
| 71 | M_dyad(36,35) | 4.823 | 0.8464 | 0.16617 | 1.1463 | −0.1463 |
| 72 | M_dyad(36,35) | 4.827 | 0.8456 | 0.16400 | 1.1364 | −0.1364 |
| 73 | M_dyad(36,35) | 4.822 | 0.8447 | 0.16189 | 1.1227 | −0.1227 |
| 74 | M_dyad(36,35) | 4.812 | 0.8439 | 0.15987 | 1.1120 | −0.1120 |
| 75 | M_dyad(36,35) | 4.841 | 0.8432 | 0.15793 | 1.1173 | −0.1173 |
| 76 | M_dyad(35,40) | 4.833 | 0.8474 | 0.16441 | 1.1384 | −0.1384 |
| 77 | M_dyad(35,40) | 4.827 | 0.8466 | 0.16210 | 1.1223 | −0.1223 |
| 78 | M_dyad(35,40) | 4.820 | 0.8458 | 0.15987 | 1.1045 | −0.1045 |
| 79 | M_dyad(35,40) | 4.815 | 0.8451 | 0.15774 | 1.0912 | −0.0912 |
| 80 | M_dyad(35,40) | 4.828 | 0.8440 | 0.15570 | 1.0729 | −0.0729 |
| 81 | M_dyad(35,40) | 4.799 | 0.8427 | 0.15372 | 1.0589 | −0.0589 |
| 82 | M_dyad(35,40) | 4.803 | 0.8416 | 0.15183 | 1.0459 | −0.0459 |
| 83 | M_dyad(35,40) | 4.792 | 0.8404 | 0.15001 | 1.0300 | −0.0300 |
| 84 | M_dyad(35,40) | 4.782 | 0.8393 | 0.14825 | 1.0184 | −0.0184 |
| 85 | M_dyad(35,40) | 4.790 | 0.8382 | 0.14655 | 1.0056 | −0.0056 |
| 86 | 纯 B=12 | 4.772 | 0.8423 | 0.15660 | 1.0889 | −0.0889 |
| 90 | 纯 B=12 | 4.829 | 0.8379 | 0.14718 | 1.0708 | −0.0708 |
| 96 | 纯 B=12 | 5.118 | 0.8306 | 0.13270 | 1.0722 | −0.0722 |
| 100 | 纯 B=12 | 5.316 | 0.8272 | 0.12609 | 1.0423 | −0.0423 |
| 105 | 纯 B=12 | 5.570 | 0.8201 | 0.11360 | 1.0155 | −0.0155 |
| 110 | 纯 B=12 | 5.825 | 0.8167 | 0.10729 | 0.9944 | **+0.0056** |
| 115 | 纯 B=12 | 6.080 | 0.8135 | 0.10176 | 0.9780 | +0.0220 |
| 120 | 纯 B=12 | 6.336 | 0.8105 | 0.09689 | 0.9655 | +0.0345 |
| 125 | 纯 B=12 | 6.591 | 0.8078 | 0.09257 | 0.9558 | +0.0442 |
| 130 | 纯 B=12 | 6.847 | 0.8052 | 0.09017 | 0.9514 | **+0.0486** |
| 135 | 纯 B=12 | 7.102 | 0.8005 | 0.08772 | 0.9538 | +0.0462 |
| 139 | 纯 B=12 | 7.306 | 0.7988 | 0.08670 | 0.9597 | +0.0403 |
| **≥140（尾）** | 纯 CW | 7.5945 | 0.7991 | 0.08603 | 1.0755 | **−0.0755** |

**读数**：K=11 在 **L ∈ [70, 109] 与尾段 L ≥ 140 失败**，仅 L ∈ [110, 139] 通过（最好 +0.0486）。曲线呈**锯齿形**：每次自动机换挡（L=76 换 M_dyad(35,40)、L=86 换纯）余量都回跳（−0.1120→−0.1384，−0.0056→−0.0889），说明**换挡点的 (K₀, M) 选择不是最优**（例如 L=76 若沿用 (36,35)，xmax 会更低，但二进弧误差从 2.5×10⁻⁴ 升到 5.4×10⁻²）。即便把 L=76..85 的换挡损失全部消除（取 L=85 的 −0.0056），L=70..75 仍失败，**最差板 L=70 的 −0.1667 依旧主导**。

（脚本打印的 `[CHECK] hole DP with K0=0 vs pure MGF` 一行比较的是 L=70 的孔 DP 与 L=86 的纯 MGF，**L 不同，不可直接比较**；K₀=0 等于纯 MGF 的事实在 §2.2 的扫描中已逐位验证：K₀=0、M=35 时 ln J(t=1.45)=51.585 = 纯 MGF。）

---

## 4. `cel_swar`：零 Mathlib 的 SWAR 素数 / 包络证书库

### 4.1 架构

| 层 | 内容 |
|---|---|
| `CelSwar/Bits.lean` | `multMaskAux`（**结构递归**于 fuel）/`multMask q P` = [q², P) 中 q 的倍数的位掩码；`testBit_multMask`：`bit k ↔ q² ≤ k ∧ k < P ∧ q ∣ k`；OR-fold 引理；64 位分块视图 `word`/`testBit_word` |
| `CelSwar/Sieve.lean` | `PrimeN`（自足素性 Prop）、`exists_prime_factor`；五项布尔检查 `checkRange / checkLow / checkNoMarkedMultiple / checkAllMarked / checkSmall`；`sieve_sound`（强归纳） |
| `CelSwar/Envelope.lean` | CEL 格（`Env`、`join`/`meet`/`add`/`scale`/`sum_sound`，承 Wave 3 `CEL_Interface`）+ 位扫描元胞和 `recipCell` / `primeCountCell` |
| `CelSwar/Cert4096.lean`、`Cert16384.lean` | 生成的证书：16 进制位掩码字面量、`small`、元胞边、包络（≤P 精确，>P 用 Rosser–Schoenfeld Mertens 尾 `log(log b/log x₀) + 1/(log x₀)²`） |

**完备性的 SWAR 形式化**：设 `X` 为 [0,P) 的素性位掩码、`small` 为 q² < P 的素数表。

- `checkNoMarkedMultiple`：`∀ q ∈ small, X &&& multMask q P == 0`（每个小素数**一次** `Nat.land`，在 P 位整数上一次性处理 P/q 个倍数）；
- `checkAllMarked`：`(OR_q multMask q P) ||| X ||| 3 == 2^P − 1`（每个 n < P 或被标记、或 0/1、或是某个 q ∈ small 且 q² ≤ n 的倍数）。

`sieve_sound` 证明这两条（加 `checkRange/checkLow/checkSmall`）⟹ `∀ n < P, X.testBit n = true ↔ PrimeN n`，即**完备 + 可靠**。朴素 `List.contains` 扫描的 `O(P·π(P))` 列表步被 `O(P·log log P)` 字操作取代。

### 4.2 实测（`build_log.txt`）

| 项 | 结果 |
|---|---|
| 禁用词扫描（7 个库文件，去注释/字符串） | **0 命中**（`sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`debug.skipKernelTC`） |
| `lake clean && lake build`（LEAN_NUM_THREADS=4） | **exit 0，34.0 s，17 jobs**；`Cert4096` **28 s**、`Cert16384` **28 s**（并行；两者均含完备性内核复核） |
| `#print axioms` | 25 条声明，**0 条非标准**；`checks`/`recip_*`/`join`/`meet`/`count` 仅 `[propext]`，`primes_exact` 为 `[propext, Classical.choice, Quot.sound]` |
| 负向 `BadComposite`（把合数 4095 标为素数） | **exit 1**，3.0 s |
| 负向 `MissingPrime`（抹掉最大素数 4093 的位） | **exit 1**，3.0 s |
| 负向 `BadEnvelope`（`envHi[0] − 1`，**破坏不等式本身**） | **exit 1**，4.8 s |
| 负向 `FalseClaim`（`mask.testBit 4095 = true`） | **exit 1**，1.0 s |

### 4.3 与 Wave 3 朴素基线的对比

| P | 朴素 `List.contains` 完备性（`Negative/NaiveCompleteness_P.lean`） | SWAR（本库） |
|---|---|---|
| 1024 | 35.0 s（exit 0） | — |
| 2048 | 139.6 s（exit 0；×4.0/翻倍） | — |
| 4096 | **900 s 超时**（exit=timeout；进程 RSS 达 6.5–7.6 GB） | **28 s**（整份证书：完备性 + 包络 + 格闭包） |
| 16384 | 未测（按 ×4/翻倍外推 ≈ 1 h，且内存超线性增长） | **28 s** |

朴素基线在 P=4096 上**本轮实测 900 s 仍未完成**（Wave 3 记录 >30 min），与本库 28 s 形成 >32× 的差距；且 SWAR 版把"列表完备"从 `O(P·π(P))` 列表步降到 `O(P·log log P)` 字操作，内存占用从 GB 级降到百 MB 级。

### 4.4 踩坑（可复用）

1. **`decide` 需要结构递归**：初版 `multMaskAux` 用 `termination_by`（良基递归），`#eval`/`#reduce` 正常但 `by decide` 卡在 `(multMask 2 64).beq …`——elaborator 的 `decide` 不展开 `WellFounded.fix`。改成对 fuel 的结构递归后解决。
2. **`2 ^ P` 在 `decide` 目标里**需要 `set_option exponentiation.threshold 100000000`（默认 256："exponentiation operation was not evaluated"）。
3. `set_option maxRecDepth 8000000` + `set_option maxHeartbeats 0`：`P/q` 深的循环需要；**内核归约不受 heartbeat 打断**（与 LeanCert 的观察一致）。
4. 核心自带 `Nat.testBit_and/or/xor`、`testBit_two_pow`、`testBit_two_pow_sub_one`、`testBit_mod_two_pow`、`testBit_shiftRight`，位运算推理**无需 Mathlib**；`Nat.land/lor/beq` 是内核原语（GMP）。
5. `Nat.sqrt` 不是内核原语——`small` 完备性改述为"每个被标记且 q² < P 的 q ∈ small"（`List.range P` 扫描）。
6. **负向测试必须破坏不等式本身**：Wave 3 的 `envHi[0] − 1` 负向测试当时"内核接受"（FAIL），本轮改为对 `recip_le_envHi` 的真实不等式减 1（并额外加入位翻转与假命题），四个负向测试全部 exit 1。
7. **Windows 上 `subprocess.run(shell=True, timeout=…)` 杀不掉孙进程**（`lean.exe` 存活并占住管道 ⇒ `communicate()` 挂死；实测朴素基线占 6.5–7.6 GB）。harness 改为直接调用 `lean.exe`（`shell=False`，`LEAN_PATH` 指向 `.lake/build/lib/lean`）。

---

## 5. 死路与经验（已同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md` §15）

1. **6A-E1（死路，量化）**：二进峰剥离闭合 GRH 全范围 K=11。L=70 最优 (K₀,M)=(46,35) 只把 −0.1667 提到 −0.1612；理想化上界 −0.0998。
2. **6A-E2（结构性死路）**："全 L M_dyad"。二进弧 L² 误差比 ∝ √N·2^{−2M} 随 N 增长，固定孔不能服务一致尾；且尾段的绑定约束是谱半径 λ（对有限孔不敏感）。
3. **6A-E3（纠正）**：Wave 5B F5 的"J_dyad ≈ 2× 全 MGF"表述有误——上游 `tot_fin *= 2` 只是初值质量约定，K₀=0 时 J_dyad **精确等于**纯 MGF（数值逐位一致）。
4. **6A-E4（经验）**：`decide` 不展开良基递归；`exponentiation.threshold`；`maxRecDepth`；Windows `shell=True` 超时杀不掉孙进程。
5. **6A-E5（文献红旗）**：arXiv:2611.09007 撤稿；Zitai Qin Zenodo 链；"GPT-6 Astra proves Linnik's variant" 是 Liouville–Goldbach 误称；aiXiv 1+1.75 无效阈值。

---

## 6. 复现命令

```bash
# K=11 二进峰实验（只读加载上游脚本；上游仓库零修改）
S=research_hub/explorations/scripts/wave6a_k11_dyadic.py
python -I $S --src <certify_linnik_r.py> --mode sweep    --sweep-L 70 --sweep-K0 0,20,36,46,56,66,70 --sweep-M 33,34,35
python -I $S --src <certify_linnik_r.py> --mode tailhole --tail-configs "0,52;60,52;90,48;36,35"
python -I $S --src <certify_linnik_r.py> --mode dyadmono --tail-configs "36,35;35,40;0,52;60,52" --mono-L 86,96,110,140,150,160,180,200
python -I $S --src <certify_linnik_r.py> --mode baseline

# Lean 4 工具库
cd research_hub/lean_tools/cel_swar && LEAN_NUM_THREADS=4 python -I tools/run_checks.py
```

## 7. 输出文件清单

| 文件 | 内容 |
|---|---|
| `experiments/wave6a/sweep_L70.txt` | L=70 的 21 组 (K₀,M) 扫描（严格区间算术） |
| `experiments/wave6a/tailhole.txt` | 尾段前向 CW（纯 vs 4 组孔）+ 二进弧误差随 N 增长 |
| `experiments/wave6a/dyadmono.txt` | 二进弧 L² 误差比 vs L（单调性审计） |
| `experiments/wave6a/baseline_K11.txt` | K=11 全范围基线（L=70..139 逐板 + 尾，F2 断言） |
| `experiments/wave6a/previews/*.png` | 三张预览图（扫描余量、扫描二进弧误差、误差随 N 增长） |
| `lean_tools/cel_swar/build_log.txt` | 禁用词扫描 / 构建计时 / 公理审计 / 负向测试 / 朴素基线 |
| `lean_tools/cel_swar/` | 库源码、证书、负向测试、emitter、harness、README |
