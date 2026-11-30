# Wave 9C：第五套零 Mathlib Lean 库 `signed_sieve_cert` × `verify_all` 扩编 × `θ_I ≥ 0.6536` 分布壁垒剖析

> **作业**：`job_b5a8a775_att_1`（Wave 9C，MiniMax-M78 max）· 2026-11-30
> **新库**：`research_hub/lean_tools/signed_sieve_cert/`（第五套零 Mathlib / 零 `sorry` / 零 `native_decide` Lean 4.36.0 库，69 条定理，5 条负向测试）
> **工具扩编**：`lean_tools/verify_all.py`（5 套库 + 2 个研究工具自检 + 证书 Python 复算）、`verify_baseline.json`、`lean_tools/README.md`
> **工具扩展**：`tools/kloosterman_fraction_budget.py`（+`LIT_LEVELS` / `theta_i_req` / `theta_i_scan` / `theta_i_infimum` / `hard_core_cells` / `--theta-i` / `--theta-i-point`；`--selftest` 仍 21/21）
> **实验台修正**：`tools/signed_divisor_sieve_lab.py` v1.1.0（`marker_price` 在 `p = q` 时重复计入 `λ_p`，见 §2.3）
> **驱动 / 输出**：`explorations/scripts/wave9c_theta_i.py` → `experiments/wave9c_theta_i.{out,json,svg}`
> **死路追加**：`explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §25

---

## 0. TL;DR

<!-- TLDR_START -->
1. **第五套零 Mathlib Lean 4 库建成并入一键回归**。`signed_sieve_cert`（Lean 4.36.0，`lake build` 19 jobs ≈ 92 s，`LEAN_NUM_THREADS=4`）把 Wave 8C 原型工程化：69 条 `#print axioms` 全部落在 `[propext, Classical.choice, Quot.sound]` 之内，禁用词 0 命中，**5 条负向测试全部被内核以 `Tactic decide proved that the proposition … is false` 拒绝（exit 1）**。覆盖契约三项要求：① 精确拟多项式分解 `L·W(n) = n·Aint(n) − Eint(n)`（4 个标记 × `1 ≤ n ≤ 48`，外加逐对格点余项证书 `pair_count`、双重和展开、周期性）；② 平衡 `Ω=2` 带价格矩阵 vs K2 阈值 `σ₂* = 357500000/14515587609`（6 个标记全部 `> σ₂*`，且 `> 23·σ₂*`、`> 575/1000`）；③ M1′ 翻转的均方隐形 vs 逐点过冲（`Σ shift·100 < 85·Σ W` 而 `n = 16` 处过冲 `> 200%`，逐点/L² `> 2.38`）。**构造性部分**（对一切 `n`、一切翻转表成立）：`slot_flip`（单槽翻转恒等式）、`two_flip`（双槽翻转恒等式）、`flip_energy`（ℓ² 能量精确不变）、`flipLam_natAbs`、有限和的代数规则与区间反射 `m ↦ n − m`。
2. **`verify_all.py` 扩编为「5 套库 + 审计仪 + 2 个研究工具」**：新增 `signed_sieve_cert`（scan / `lake clean && lake build` / 公理审计 / 5 条负向测试）、`signed_divisor_sieve_lab.py --selftest`（13/13）、`kloosterman_fraction_budget.py --selftest`（21/21）、`signed_sieve_cert/tools/emit_markers.py --check`（Python 侧独立复算全部 `decide` 见证）。全套在 `LEAN_NUM_THREADS=4`、`shell=False` 下实跑绿灯，新基线写入 `verify_baseline.json`。
3. **发现并修正 Wave 8C 实验台的一个价格 bug**：`marker_price` 在平衡带 `p = q`（`p²`）时把 `λ_p` 计了两次（除数 `p` 在 `p²` 中只出现一次）。修正后（R = 8 → 64）GPY-1 ℓ² 价格 `0.5756 → 0.6892`（原报 `0.4950 → 0.6684`）、纯 Möbius `0.7906 → 0.9309`（原报 `1.0000`）、带符号价格 `−0.625 → −0.867`（原报 `−1`）。**定性结论不变**：所有标记的 Ω=2 价格都是 Θ(1)，距 `σ₂*` 差 **23.4×–28.0×**（最好的 GPY-1）；TRAP（负价格喂进只跟踪 Ω ≤ 2 的截断 FSS 模型）在修正后的实测价格 `−13/15` 下仍 FEASIBLE（余额 `+0.2070`）。Lean 库的价格矩阵用**精确除数和**独立复算，与修正后的实验台逐位一致。
4. **先验检索纠错了契约里的三处文献归属**（均经 arXiv API / 全文 HTML 核对）：`66/107 ≈ 0.617` 是 **Lichtman**（arXiv:2309.08522，triply well-factorable，2023），不是 Maynard；`3/5 = 0.60` 是 **Maynard**（arXiv:2006.07088）的旧纪录；`2011.09427` 是一篇计算机视觉论文，不是 Maynard 的预印本。`1/2 + 1/66` 出自 **Wright I**（arXiv:2604.25177 Cor 2.2(i)），`207/389` 出自 **Pascadi**（arXiv:2611.34917 Cor 1.4），而非 `2608.27732`（Wright II，`δ < 1/68`）。Polymath8b 的光滑模数水平是 `1/2 + 7/300`（arXiv:1402.0811），`7/12` 是其 well-factorable（MPZ）变体；Zhang 原始 `1/2 + 1/584`。2026-11-21 的 **Runbo Li arXiv:2611.29075** 把 >1/2 水平推广到「素数 + 多线性权」（双线性 `8/15`、三线性 `145/266`、四线性 `457/814`、五线性 `3614/6353` → `4/7`）。
5. **`8C-N2`（`θ_I ≥ 0.6536`）的系统结论：单参数 B13 剥离下 `0/3,066`，差 3.48–3.68 个百分点**。逐格最弱需求 `θ_I^req(λ, μ) = (μ − 1/16)/λ`：网格最小 **0.6536**、中位 0.8737、最大 1.1150（185 格 `> 1`）；硬核上的**连续下确界** `333/511 = 0.651663`（`λ → 511/768`、`μ → 127/256⁺`）。在已知最高光滑模数水平 `66/107 = 0.616822` 下开 **0 格**，差 **3.68 pp（网格）/ 3.48 pp（连续）**；即使假设 Selberg 特征值猜想（`5/8`）仍差 2.67 pp。`θ_I` 每多 0.01 的累积收益：`0.66 → 8 格`、`0.70 → 95 格`、`0.80 → 418 格`、`0.90 → 1,084 格`、`1.00 → 1,627 格`（其余 1,254 格因剥离后行界仍 `≥ 1`，任何 `θ_I` 都打不开）。
6. **关键结构判断：`θ_I` 目标的难度类别与文献里的素数水平不同**。`> 1/2` 的分布水平（BFI `4/7`、Polymath8b `7/12`、Maynard `3/5`、Lichtman `66/107`）全部是**关于素数（Λ/π）在（多重）良因子模数下的陈述**；而 B13 左步长权 `w_g = μ_{>U} * 1`（`U = n^{1/16}`）对 `n > 1` 等于 `−(μ_{≤U} * 1)(n)`，即**负的 Selberg 筛权**。它的分布水平 `> 1/2` 等价于「Selberg 筛权的分布水平超过 1/2」，也就是 Möbius 型权的 Elliott–Halberstam 型陈述——按 Tao / Polymath8b §8 的奇偶障碍，这类输入不是线性筛方法能提供的；朴素 `max_a` 表述的 `EH_μ(θ > 1/2)` 还有初等的 `n = 1` 对角障碍（`Σ_{q∈(x/2,x]} max_a |Σ_{n≡a(q)} μ(n)| ≥ 2·#{q : μ(q+1) = 1} ≫ x`）。
7. **双参数 / 光滑因子分解 `μ = μ1 + μ2` 的精确阈值**（剥离一个良因子部分 `q ~ n^{μ1}`、余因子 `b ~ n^{μ2}`）：三条约束 `μ1 ≤ θ_smooth·λ`、`μ2 ≤ θ_I·λ`、`2λ + 3μ2 < 1361/512` 都对 `s = μ1` 单调，故 `s* = min(μ, θ_smooth λ)`，**精确阈值 `θ_I^req = max(0, μ/λ − θ_smooth)`**（权衡直线 `θ_I + θ_smooth ≥ μ/λ`）。硬核内 `μ/λ ∈ [0.7475, 1.2501]`，且 `θ_smooth ≥ 1/2` 时 S2 条件自动成立。数值上：`θ_smooth = 66/107` 时 3,066 格全部可表述，`θ_I^req` 最小 0.1307 / 中位 0.3138 / 最大 0.6333；配 `θ_I = 1/2`（BV）开 **2,856/3,066**，配 `θ_I = 66/107` 开 **3,061/3,066**。**但这只是把瓶颈从「水平」移到「剥离是否免费」**——剥离后的 q-和仍是模 b、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和（8C-E2），这才是真正的未解环节。
<!-- TLDR_END -->

---

## 1. 先验检索闸门（本轮，动手前完成）

| # | 检索 | 结论 | 对本轮的影响 |
|---|---|---|---|
| S1 | arXiv abs `2011.09427` | **不是 Maynard**——标题「A Dynamic Vision Sensor (DVS) based system…」，cs.CV | 契约中的 Maynard 编号错误；以 API 检索为准 |
| S2 | arXiv API `ti:"Primes in arithmetic progressions to large moduli"` | Maynard I `2006.06572`（fixed residue classes）、**II `2006.07088`（well-factorable，`x^{3/5−ε}`）**、III `2006.08250`；Lichtman `2309.08522`；Wright `2507.10780`；Runbo Li `2602.20917`、`2611.29075` | `3/5` = Maynard II；`66/107` = Lichtman |
| S3 | Lichtman `2309.08522` 全文 HTML | 摘要与 §1.1 逐字：「primes have level of distribution `66/107 ≈ 0.617` using triply well-factorable weights … improving on the prior record level `3/5 = 0.60` of Maynard」；「For a quarter century, the well-factorable result (1.3) [BFI `4/7`] constituted the largest level」；Selberg 特征值猜想下 `5/8`；§1 另有 Proposition 3.1「Well-factorable Type II estimate」 | 全部 `> 1/2` 水平都是**素数**的分布水平；`66/107` 需 triply well-factorable 权 |
| S4 | Polymath8b `1402.0811`（LaTeXML HTML） | 摘要：「exponent of distribution `1/2 + 7/300`」于「large smooth squarefree moduli」；§5.1「the restriction to smooth moduli is essentially a ‘well-factorable’ weight」 | 光滑模数水平 `1/2 + 7/300 = 0.5233`；`7/12` 为 well-factorable（MPZ）变体（契约所引，本轮未逐字复核到该数字在 HTML 中的出现，标 🟡） |
| S5 | Wright I `2604.25177` / Wright II `2608.27732` / Pascadi `2611.34917` 摘要 | Wright I：「`Q ≤ X^{1/2+1/66−δ}`」，或 `Q ≤ X^{45/89−ε}`；Wright II：`δ < 1/68`；Pascadi：「improved level of distribution for unbalanced convolutions」 | 契约把 `1/2 + 1/66` 归给 `2608.27732`、把 `207/389` 与之并列；实际 `1/2+1/66` 是 Wright I，`207/389` 是 Pascadi Cor 1.4 |
| S6 | arXiv API `ti:"Bounded gaps between primes"`、`au:Zhang_Yitang` | Zhang 的原始预印本未在本次 API 检索中命中（`1305.4939` 是暗物质综述）；Polymath8b `1407.4897` 摘要确认 `H₁ ≤ 246` 与奇偶障碍 §8 | Zhang `1/2 + 1/584` 按二手引用登记（🟡） |
| S7 | arXiv API `all:"Elliott-Halberstam" AND all:"Möbius"` | Huang–Li `2005.03811`（EH + EH_μ 水平之和 > 1 ⟹ 1+1）；Cantarini `2607.09110`（对角 `EH_μ` 的加权平均，GRH 下） | `EH_μ` 在 1+1 文献里是「条件输入」而非定理；与本轮 `θ_I` 目标的难度类别判断一致 |
| S8 | Tao 博客 `tag/parity-problem`、`254A Notes 4`、Polymath8b `1407.4897` §8 | Polymath8b §8「The parity problem」：线性筛公理（`f = 1, Λ, α⋆β` 的分布）**不能**给出比 `H₁ ≤ 6` 更好的界；用 `ω(n) = Π(1 − λ(n+i)λ(n+i′))` 论证（自述「somewhat informal and heuristic」） | 「Selberg 筛权水平 `> 1/2`」是奇偶障碍意义下的输入；`w_g` 恰是 Selberg 筛权（负号） |
| S9 | arXiv API `all:"Selberg sieve" AND all:"level of distribution"` | 0 条（元数据检索）；`abs:"Selberg sieve" AND abs:"level of distribution"` 0 条 | 「Selberg 筛权的分布水平 ≤ 1/2」在 arXiv 元数据里没有直接条目；本轮按推导给出等价性说明（§4.3），不作为文献定理引用 |
| S10 | Runbo Li `2611.29075`（2026-11-21） | 「primes in APs to large moduli with multilinear weights」：双线性权 `8/15`、三线性 `145/266`、四线性 `457/814`、五线性 `3614/6353`，趋向 BFI `4/7` | 2026 年最新的 `> 1/2` 水平仍是**素数**（带多线性权），不是 Type-I 权在 AP 中的分布水平 |

**排雷结论**：(i) 文献里所有 `> 1/2` 的分布水平都是素数（Λ/π）+（多重）良因子模数权；(ii) B13 需要的 `θ_I` 是**左步长权 `w_g = μ_{>U}*1`** 的 Type-I 分布水平，文献中不存在 `> 1/2` 的结果；(iii) 因此「`θ_I ≥ 0.6536`」不是「比文献最好水平高一点点」，而是**换对象**——从素数换成 Möbius 型筛权。

---

## 2. 第五套零 Mathlib Lean 4 库 `signed_sieve_cert`

### 2.1 结构与规模

| 项 | 值 |
|---|---|
| 路径 | `D:\hajimi\research_hub\lean_tools\signed_sieve_cert\` |
| 工具链 | `leanprover/lean4:v4.36.0`，`lake-manifest.json` 的 `packages` 为空（零外部依赖） |
| 模块 | `SignedSieve/{Sum,Defs,Identity,Price,M1Prime,Cert}.lean` + `SignedSieve.lean` + `AxiomsCheck.lean` |
| `lake build` | 19 jobs，≈ 92 s（`LEAN_NUM_THREADS=4`） |
| `#print axioms` | 69 条声明，0 条非标准（`propext` 52、`propext + Classical.choice + Quot.sound` 5、`propext + Quot.sound` 4、8 条无公理） |
| 负向测试 | `Negative/` 5 条，全部 exit 1 且含 `is false` |
| 证书数据 | `SignedSieve/Cert.lean` 在内核里重新导出每张表；`tools/emit_markers.py --check` 在 Python 侧独立复算全部 `decide` 见证 |

### 2.2 定理清单（按契约三项要求）

**① 精确拟多项式分解（`Identity.lean`）**

| 定理 | 内容 |
|---|---|
| `pair_count` | 逐对格点余项证书：`∀ 1 ≤ d,e ≤ R, ∀ 1 ≤ n ≤ 48`，`gcd(d,e) | n` 时 `L·C_{d,e}(n) = (L/lcm(d,e))·(n − ρ_{d,e}(n mod lcm(d,e)))` |
| `two_slot_expansion` | 双重和展开 `W(n) = Σ_{d,e ≤ R} λ_d λ_e C_{d,e}(n)` |
| `two_slot_identity_{mobius,liouville,gpy1,dyadic}` | `L·W(n) = n·Aint(n) − Eint(n)`，`1 ≤ n ≤ 48` |
| `Aint_periodic` / `Eint_periodic` | `A`、`E` 以 `L = lcm(1..8) = 840` 为周期 |
| `two_slot_negative` / `two_slot_negative_count` | `W(16) = −2`、`W(22) = −1`、`W(46) = −3`；48 个值中 17 个为负（24 个偶数值中 4 个） |

**② 平衡 `Ω=2` 带价格矩阵 vs K2 阈值（`Price.lean`）**

带 `bandProd`（核内重算的 8 个乘积 `9, 10, 14, 15, 21, 25, 35, 49`）、`bandS2 = Σ w(pq)²`、`bandS1 = Σ w(pq)`；
阈值 `σ₂* = sigP/sigQ = 357500000/14515587609`（`k2_threshold`：`gcd = 1` 且 `40·sigP < sigQ`，即 `σ₂* < 1/40`）。

| 定理 | 内容 |
|---|---|
| `price_l2_gt_k2_{mobius,liouville,gpy1,gpy2,abs1,dyadic}` | `bandS2·Q² > cnt·w₁²·P²`（即 `√(bandS2/cnt)/w₁ > σ₂*`） |
| `price_matrix_gt_575` | 6 个标记全部 `> 575/1000` |
| `price_gap_23x` | 6 个标记全部 `> 23·σ₂*` |
| `price_signed_negative` | Möbius / Liouville 带符号价格为负（`bandS1 = −5`），GPY-1 / abs1 为正 |
| `mobius_omega3_negative` | `w(2·5·7) = w(3·5·7) = −2`、`w(2·3·5) = w(2·3·7) = −1`（Ω=3 价格也为负 → TRAP 不可用） |
| `price_matrix_values` | 精确带和：Möbius `(5, −5)`、GPY-1 `(12014496, 8714)`、GPY-2 `(104268841803060, 28210530)`、abs1 `(82850584, 25350)` |

**③ M1′ 翻转：均方隐形 vs 逐点过冲（`M1Prime.lean`）**

| 定理 | 内容 | 方式 |
|---|---|---|
| `slot_flip` | `w*(m) = w(m) − 2·Σ_{p ∈ F, p | m} λ_p`（一切 `m`、一切无重复翻转表 `F ⊆ [1, R]`） | 构造性 |
| `two_flip` | `W*(n) = W(n) − 4·Σ_m u(m) w(n−m) + 4·Σ_m u(m) u(n−m)`，`u(m) = Σ_{p∈F, p|m} λ_p`（一切 `n`） | 构造性 |
| `flip_energy` / `flipLam_natAbs` | `Σ λ*_d² = Σ λ_d²`、`|λ*_d| = |λ_d|`（一切 `R`、一切 `F`） | 构造性 |
| `flip_set_22` | `goldbachFlip 22 2 8 = [3, 5]` | `decide` |
| `m1prime_overshoot_mobius` | `W(22) = −1 → W*(22) = 19` | `decide` |
| `m1prime_flip_formula` + `_value` | 构造性 `two_flip` 在 `(n, F) = (22, {3,5})` 的实例，其右端 = `19` | 构造性 + `decide` |
| `m1prime_l2_invisible_gpy1` | 偶数窗口 `4 ≤ n ≤ 48`：`Σ shift·100 < 85·Σ W`（均方侧 < 85%） | `decide` |
| `m1prime_pointwise_overshoot_gpy1` | `n = 16`：`W* − W > 2·W`（`40930824 > 2·20353016`） | `decide` |
| `m1prime_ratio_gpy1` | 逐点/L² `> 2.38` | `decide` |
| `m1prime_max_shift_gpy1` | 窗口最大位移在 `n = 46` 且 `> 1.8·W(46)` | `decide` |

**证书模块（`Cert.lean`）**：`lamM_is_mobius`（表 = 从零试除计算的 `mu`）、`lamL_is_liouville`（= `(−1)^Ω`）、`lamL_is_square_sum`（= `Σ_{r²|d} μ(d/r²)`）、`lamA1_is_unsigned_twin`、`lamG_signs`、`lamD_is_dyadic_gpy`（表 = `μ(d)·Nat.log 2 (8^1024/d^1024)`，**机器定义的二进制 GPY 标记**）、`L_is_lcm`、`isPrime_sanity`。

### 2.3 实验台修正（Wave 8C §2.2 的数字被更正）

`signed_divisor_sieve_lab.py` 的 `marker_price` 逐对计算 `w = λ_1 + [p ≤ R]λ_p + [q ≤ R]λ_q + [pq ≤ R]λ_{pq}`；当 `p = q` 时除数 `p` 在 `p²` 里只出现一次，代码却加了两次。平衡带含 `(3,3) (5,5) (7,7)`（R = 8 时占 8 对中的 3 对，R = 64 时占 105 对中的 13 对）。修正为按精确除数和计算（v1.1.0），自检仍 13/13。

| 标记 | R=8 | R=16 | R=32 | R=64 | 带符号（R=64） | 原报（R=8→64） |
|---|---:|---:|---:|---:|---:|---|
| gpy1 | **0.5756** | 0.6564 | 0.6457 | **0.6892** | +0.6650 | 0.4950 → 0.6684 |
| gpy2 | 0.7965 | 0.8884 | 0.8704 | 0.9117 | +0.9085 | 0.7646 → 0.9057 |
| mobius | **0.7906** | 0.7746 | 0.9045 | **0.9309** | **−0.8667** | 1.0000（带符号 −1） |
| liouville | 0.7906 | 0.7746 | 0.9045 | 0.9309 | −0.8667 | 1.0000（带符号 −1） |
| abs1（无符号孪生） | 1.5116 | 1.3835 | 1.4179 | 1.3472 | +1.3350 | 1.6060 → 1.3720 |
| abs2 | 1.2339 | 1.1185 | 1.1447 | 1.0941 | +1.0915 | 1.2694 → 1.1011 |

- 距 `σ₂* = 0.0246287`：最好的标记（GPY-1）`0.5756/0.0246 = 23.4×`（R = 8）、`28.0×`（R = 64）；最差 abs1 `61.4×`。**结论「Ω=2 价格 Θ(1)，无标记可压到 1 以下」不变**。
- TRAP：把实测的带符号价格 `−13/15`（R = 64）喂进 `parity_auditor --case visio_vanitas_k2` 仍得 `balance = 64688379639/312500000000 = +0.2070`（FEASIBLE）——截断模型的假象不变。
- Ω=3 价格并非统一的 `−2`：`w(30) = w(42) = −1`、`w(70) = w(105) = −2`（R = 8）。
- 同一 bug 的副本 `tools/hlc_z_conjugacy_lab.py::marker_price`（Wave 9B 工具，自检含「与兄弟工具逐位一致」一项）已同步修正，其 `--selftest` 仍 25/25（价格行变为 `0.6892`）。Wave 9B 报告里引用的价格数字（`0.668`）同受影响。

### 2.4 负向测试（每条必须 exit 1 + `is false`）

| 文件 | 伪命题 | 反例 |
|---|---|---|
| `BadSignedNonneg.lean` | 带符号双槽权逐点非负 | `W(16) = −2` |
| `BadPriceBelowSigma.lean` | GPY-1 的 Ω=2 价格 `≤ σ₂*` | `0.5756 = 23.4·σ₂*` |
| `BadM1PrimeL2.lean` | M1′ 过冲被均方控制（`W* ≤ 2W`） | `n = 16`：`W*/W = 3.01` |
| `BadIdentityAtZero.lean` | 分解在 `n = 0` 也成立 | `W(0) = 0` 但 `Eint(0) ≠ 0` |
| `BadMarkerTampered.lean` | 篡改表（`λ_6 = −1`）是 Möbius | `μ(6) = +1` |

---

## 3. `verify_all.py` / `verify_baseline.json` / `README.md` 扩编

| 检查 | 通过条件 | 结果 |
|---|---|---|
| 5 套库 `[scan]` | 剥离注释/字符串后禁用词 0 命中 | ✅ |
| 5 套库 `[build]` | `lake clean && lake build`，exit 0、`Build completed successfully`、无 `error` | ✅ |
| 5 套库 `[ax]` | `#print axioms` 仅标准三公理、无 `sorryAx`、条数与基线一致 | ✅ |
| 5 套库 `[neg]` | 每条 exit 1 且含 `is false` | ✅（新库 5/5） |
| `[cert]` | `parity_nogo/certs/*.lean` 8 份内核通过 | ✅ |
| `[selftest]` | `signed_divisor_sieve_lab.py --selftest` 13/13 | ✅ |
| `[selftest]` | `kloosterman_fraction_budget.py --selftest` 21/21 | ✅ |
| `[pycheck]` | `signed_sieve_cert/tools/emit_markers.py --check`（Python 复算 decide 见证） | ✅ |
| 审计仪 `[list]/[all]/[baseline]/[emit]/[lean]` | 9 算例、8 份证书逐字节一致、`--lean-check` exit 0 | ✅ |

新增开关 `--no-tools`；`--only` 接受 `signed_sieve_cert`。基线新增 `projects.signed_sieve_cert = {decls: 69, decls_sha256: 6a8f23eb8c425540, neg: 5}` 与 `tools = {signed_divisor_sieve_lab: 13, kloosterman_fraction_budget: 21, emit_markers: 0}`。

**最终实跑（2026-11-30 13:03，`LEAN_NUM_THREADS=4`、`shell=False`）：`SUMMARY: 35/35 checks passed in 214.7s`**，逐项见 `lean_tools/verify_log.txt` / `verify_report.json`（五套库全部 `no drift vs recorded baseline`；新库 `build exit=0 89.8s 19 jobs`、`axioms 69 declarations, 0 non-standard`、`negative 5/5`；工具 `13/13`、`21/21`、`pycheck OK`；审计仪 9 算例 / 8 份证书逐字节一致）。

---

## 4. `8C-N2`：`θ_I ≥ 0.6536` 与光滑模数 Type-I 分布水平的系统对比

### 4.1 模型（行剥离账本）

右步长 `h = b·q`；剥离指数 `s = log_n q ≤ s_max`；余因子 `b ~ n^{μ−s}`。两条独立假设：

- **(H1)** 剥离部分免费，条件是左步长权 `w_g = μ_{>U}*1` 对被剥离模数有分布水平 `θ_q`（`s ≤ θ_q·λ`）；
- **(H2)** 余因子落在 Type-I 范围 `G^{θ_I} = n^{θ_I λ}` 内（`μ − s ≤ θ_I·λ`）。

剥离后的行界是 `s2_best(λ, μ − s) = 3λ/4 + 9(μ−s)/8 + 26/8192`，格被打开当且仅当它 `< 1`（最坏块在交叉块 `κ ≥ κ₀`，行界在那里是平的；2026 Kloosterman 界与平凡界在那里都不优于行界——与 Wave 8C 全相图扫描 `rowpeel` 计数 1,812 逐位一致）。三条约束都对 `s` 单调，故最优 `s* = min(μ, s_max)`。

- **单参数 B13 剥离**：`q` 是 B13 的素因子，`s ≤ 1/16`（`q ≤ n^{1/16} ≤ G^{1/2}`，BV 可达）。`θ_I^req(λ, μ) = (μ − 1/16)/λ`。
- **双参数 / 光滑因子分解** `μ = μ1 + μ2`：`q = q1·q2` 良因子，`s = μ1 ≤ θ_smooth·λ`，余因子 `μ2 = μ − s ≤ θ_I·λ`。精确阈值 **`θ_I^req = max(0, μ/λ − θ_smooth)`**，权衡直线 `θ_I + θ_smooth ≥ μ/λ`，S2 条件在 `s*` 处检验。

### 4.2 数值结果（3,066 个硬核格；`experiments/wave9c_theta_i.out`）

**单参数 B13 剥离（`s ≤ 1/16`）**：可打开 1,812 格；`θ_I^req` 最小 0.6536 / 5% 0.6981 / 25% 0.8067 / 中位 0.8737 / 75% 0.9425 / 95% 1.0334 / 最大 1.1150；185 格 `θ_I > 1`。连续下确界 `333/511 = 0.651663`。

| 水平 | θ | 打开格数 | 最小缺口（网格） | 差多少（连续） |
|---|---:|---:|---:|---:|
| Bombieri–Vinogradov | 0.5000 | 0 | +0.1536 | 15.17 pp |
| Zhang 2013（光滑） | 0.5017 | 0 | +0.1519 | 15.00 pp |
| Wright I Cor 2.2(i)（固定剩余类卷积） | 0.5152 | 0 | +0.1384 | 13.65 pp |
| Polymath8b（光滑，`1402.0811`） | 0.5233 | 0 | +0.1303 | 12.83 pp |
| Pascadi Cor 1.4（固定剩余类卷积） | 0.5321 | 0 | +0.1215 | 11.95 pp |
| BFI 1986（良因子，素数） | 0.5714 | 0 | +0.0822 | 8.02 pp |
| Polymath8b（良因子 MPZ） | 0.5833 | 0 | +0.0703 | 6.83 pp |
| Maynard（triply 良因子） | 0.6000 | 0 | +0.0536 | 5.17 pp |
| **Lichtman（triply 良因子）** | **0.6168** | **0** | **+0.0368** | **3.48 pp** |
| Lichtman + Selberg 特征值猜想 | 0.6250 | 0 | +0.0286 | 2.67 pp |

**地形图**：最容易的格在角点 `λ → 511/768 = 0.6654`、`μ → 127/256⁺ = 0.4961`；等值线 `θ_I = const` 是射线 `λ = (μ − 1/16)/θ`。沿 `μ` 增大，最小需求从 0.6536（`μ = 0.4974`）线性升到 0.9311（`μ = 0.5781`），缺口从 3.68 pp 增到 31.43 pp。累积收益：`θ_I = 0.66 → 8 格`、`0.67 → 32`、`0.70 → 95`、`0.75 → 214`、`0.80 → 418`、`0.90 → 1,084`、`1.00 → 1,627`（其余 1,254 格剥离后行界仍 `≥ 1`）。图见 `experiments/wave9c_theta_i.svg`（左：`(λ, μ)` 相图 + 等值线；右：累积曲线与各文献水平）。

**双参数 / 光滑剥离**（硬核内 `μ/λ ∈ [0.7475, 1.2501]`；`θ_smooth ≥ 1/2` 时 S2 自动成立）：

| θ_smooth | 可表述格 | `θ_I^req` 最小 / 中位 / 最大 | @θ_I = 1/2 | @7/12 | @3/5 | @66/107 |
|---:|---:|---|---:|---:|---:|---:|
| 0.5000（BV） | 3,066 | 0.2475 / 0.4306 / 0.7501 | 2,212 | 2,724 | 2,795 | 2,856 |
| 0.5833（Polymath8b） | 3,066 | 0.1642 / 0.3473 / 0.6668 | 2,724 | 2,985 | 3,014 | 3,036 |
| 0.6000（Maynard） | 3,066 | 0.1475 / 0.3306 / 0.6501 | 2,795 | 3,014 | 3,036 | 3,052 |
| **0.6168（Lichtman）** | 3,066 | 0.1307 / 0.3138 / 0.6333 | **2,856** | 3,036 | 3,052 | **3,061** |
| 0.6250（+Selberg） | 3,066 | 0.1225 / 0.3056 / 0.6251 | 2,882 | 3,044 | 3,058 | 3,064 |

配 `θ_I = 1/2` 时最易格只需 `θ_smooth ≥ 0.2475`、全部格需 `θ_smooth ≥ 0.7501`；配 `θ_I = 66/107` 时分别为 `0.1307` / `0.6333`。

### 4.3 读法与边界（哪些是定理、哪些是反事实）

1. **单参数剥离的结论是硬的**：`θ_I^req ≥ 333/511` 是精确有理下界，文献最高水平 `66/107` 差 3.48 pp，**`0/3,066`**。
2. **但 `66/107` 本身不是 `w_g` 的分布水平**。BFI / Polymath8b / Maynard / Lichtman 的定理都是「素数在（多重）良因子模数下的分布」；`w_g = μ_{>U}*1` 的 Type-I 分布水平 `> 1/2` 在文献中不存在（无条件只有 BV 的 1/2）。所以 `8C-N2` 的真实含义是「需要一条**关于 Möbius 型筛权**的、超过平方根屏障的分布水平」。
3. **`w_g` 就是（负的）Selberg 筛权**：对 `n > 1`，`(μ_{>U} * 1)(n) = −Σ_{d | n, d ≤ U} μ(d)`，即 `−(μ_{≤U} * 1)(n)`。它的分布水平 `> 1/2` 等价于「Selberg 筛权的分布水平 `> 1/2`」；展开 `Σ_{g ≡ a (b)} w_g = Σ_{d > U} μ(d)·(G/(db) + O(1))` 可见，改进到 `b > G^{1/2}` 需要 `Σ_{d > U} μ(d)·1_{d ≡ c (b)}` 的相消，即 **Möbius 函数本身的分布水平 `> 1/2`**。这与 Polymath8b §8 / Tao 的奇偶障碍一致：线性筛公理（`f = 1, Λ, α⋆β` 的分布）不能提供这类输入。朴素 `max_a` 表述的 `EH_μ(θ > 1/2)` 还有初等障碍：`Σ_{q ∈ (x/2, x]} max_a |Σ_{n ≤ x, n ≡ a (q)} μ(n)| ≥ Σ_q |μ(1) + μ(q+1)| = 2·#{q : μ(q+1) = 1} ≫ x`（`n = 1` 对角；`w_g` 因 `w(1) = 0` 不触发，但说明表述必须带二进/光滑截断）。
4. **双参数光滑剥离的阈值是精确的，但 (H1) 是反事实**。若良因子剥离部分真能按已知光滑模数水平免费吸收，则瓶颈从「水平」移到「剥离是否免费」：剥离后的 q-和仍是模 `b`、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和（8C-E2），且 `q` 现在是合数良因子模数，CRT 相位分析与多线性 Kloosterman 分数界（BC / DRZ / Wright / Pascadi）都不覆盖「指标 `≳ n`」的情形。**因此 9C 的正面结论是「地形」而非「可攻击」**：`θ_I + θ_smooth ≥ μ/λ` 给出精确权衡，但两端都还没有定理。

---

## 5. 本轮新增死路与边界（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §25；Wave 10A 并发占用了 §24）

| ID | 路线 | 墙（关键数字） | 复活条件 |
|---|---|---|---|
| **9C-E1** | 「已知最高光滑模数 Type-I 分布水平（`≤ 0.6168`）已足以打开 B13 硬核」 | 单参数 B13 剥离下 `θ_I^req = (μ − 1/16)/λ`，网格最小 0.6536、连续下确界 `333/511 = 0.651663`；`66/107` 开 **0/3,066**，差 3.68 / 3.48 pp；`5/8`（Selberg 猜想）仍差 2.67 pp；1,254 格剥离后行界 `≥ 1`，任何 `θ_I` 无效 | `w_g = μ_{>U}*1` 的 Type-I 分布水平 `> 0.6517`（Möbius 型权的 EH 型陈述） |
| **9C-E2** | 「`θ_I` 目标与文献素数水平只差「一点点」」 | **换对象**：`> 1/2` 水平（BFI 4/7、Polymath8b 7/12、Maynard 3/5、Lichtman 66/107、Runbo Li 8/15…）全是**素数 +（多重）良因子模数权**；`w_g` 是负的 Selberg 筛权，其水平 `> 1/2` 等价于 Möbius 分布水平 `> 1/2`，受 Polymath8b §8 / Tao 奇偶障碍约束；朴素 `EH_μ(θ > 1/2)` 有 `n = 1` 对角障碍 | 非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何） |
| **9C-E3** | 「双参数光滑剥离 `μ = μ1 + μ2` 可用已知水平打开硬核」 | 精确阈值 `θ_I^req = max(0, μ/λ − θ_smooth)`：`θ_smooth = 66/107` 时 3,066 格全部可表述、`θ_I = 1/2` 开 2,856 格、`θ_I = 66/107` 开 3,061 格——**但 (H1)「剥离免费」是反事实**：剥离后的 q-和是模 `b`、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和（8C-E2），合数良因子模数下无对应界 | 指标鲁棒的（多线性）Kloosterman 分数界，或对 `w_g` 的良因子模数分布估计同时控制加性扭 |
| **9C-E4** | 「Wave 8C §2.2 的 Ω=2 价格表可直接引用」 | `marker_price` 在 `p = q` 时重复计入 `λ_p`；修正后 GPY-1 `0.4950 → 0.5756`（R = 8）、`0.6684 → 0.6892`（R = 64），Möbius `1.0000 → 0.7906 / 0.9309`，带符号 `−1 → −0.625 / −0.867`；TRAP 在 `−13/15` 下仍 FEASIBLE（`+0.2070`）。定性结论（价格 Θ(1)、差 23×–61×）不变 | 已修正（工具 v1.1.0）；Lean 库 `Price.lean` 用精确除数和独立复算 |
| **9C-N1**（正面） | 第五套零 Mathlib Lean 库 `signed_sieve_cert` | 69 条定理（公理仅标准三条）、5 条负向测试全被拒、`lake build` 19 jobs ≈ 92 s；构造性 `slot_flip` / `two_flip` / `flip_energy` 对一切 `n` 与翻转表成立；价格矩阵与 K2 阈值 `σ₂*` 的精确整数比较；`verify_all.py` 一键绿灯 | 可复用的「带符号筛权」证书语言 |
| **9C-N2**（正面） | `θ_I` 地形图与文献水平对照表 | `θ_I^req` 分位数、等值线、累积收益曲线；双参数权衡 `θ_I + θ_smooth ≥ μ/λ`；文献归属纠错（`66/107` = Lichtman `2309.08522`，`3/5` = Maynard `2006.07088`，`1/2+1/66` = Wright I `2604.25177`，`207/389` = Pascadi `2611.34917`） | 任何新分布水平结果可直接代入 `tools/kloosterman_fraction_budget.py --theta-i` |

---

## 6. 复现

```powershell
# 第五套库
cd D:\hajimi\research_hub\lean_tools\signed_sieve_cert
$env:LEAN_NUM_THREADS = "4"
lake clean; lake build                                  # 19 jobs, ~92 s
lake env lean AxiomsCheck.lean                          # 69 条 #print axioms
python -I tools/emit_markers.py --check                 # Python 侧复算

# 一键回归（5 套库 + 审计仪 + 2 个工具）
cd D:\hajimi\research_hub\lean_tools
python -I verify_all.py                                 # 约 8 分钟
python -I verify_all.py --only signed_sieve_cert --no-auditor

# θ_I 账本
python -I ..\tools\kloosterman_fraction_budget.py --theta-i
python -I ..\tools\kloosterman_fraction_budget.py --theta-i --theta-smooth 66/107
python -I ..\tools\kloosterman_fraction_budget.py --theta-i-point 3/5 1/2
python -I ..\explorations\scripts\wave9c_theta_i.py --svg ..\experiments\wave9c_theta_i.svg --json ..\experiments\wave9c_theta_i.json > ..\experiments\wave9c_theta_i.out
python -I ..\tools\signed_divisor_sieve_lab.py --selftest   # 13/13（v1.1.0）
```

## 7. 参考文献（本轮实际检索 / 引用）

- J. D. Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522（🟢 全文 HTML 核对：`66/107`、triply well-factorable、Selberg 猜想下 `5/8`）。
- J. Maynard, *Primes in arithmetic progressions to large moduli I/II/III*, arXiv:2006.06572 / 2006.07088 / 2006.08250（🟢 摘要核对：II 给 `x^{3/5−ε}`）。
- D. H. J. Polymath, *New equidistribution estimates of Zhang type*, arXiv:1402.0811（🟢 摘要：`1/2 + 7/300`）；*Variants of the Selberg sieve…*, arXiv:1407.4897（🟢 §8 奇偶障碍）。
- E. Bombieri, J. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986)（`4/7`，经 Lichtman §1.1 转引）。
- T. Wright, *Trilinear Kloosterman fractions I/II*, arXiv:2604.25177 / 2608.27732（🟢 摘要：`Q ≤ X^{1/2+1/66−δ}`；`δ < 1/68`）。
- A. Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917（🟢 摘要；Cor 1.4 `207/389`）。
- R. Li, *Primes in arithmetic progressions to large moduli with multilinear weights*, arXiv:2611.29075（🟢 摘要：双线性 `8/15`、三线性 `145/266`、四线性 `457/814`、五线性 `3614/6353`）。
- J.-J. Huang, H. Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811；M. Cantarini, arXiv:2607.09110（`EH_μ` 侧）。
- T. Tao, *Open question: The parity problem in sieve theory*（2007-06-05）、*A general parity problem obstruction*（2014-11-21）、*254A Notes 4: Some sieve theory*（2015-01-21）。
- 本仓：`WAVE8C_SIGNED_SIEVE_AND_INDEX_ROBUST_KLOOSTERMAN.md`（8C-N2）、`WAVE7A_KLOOSTERMAN_FRACTIONS_AND_SIEGEL_AUDIT.md`（行界与指标饱和）、`WAVE6B_HECKE_FRICKE_AND_SHIFT_TOOLS.md`（S2 区域 `1361/512`）。
