# Wave 11B：`tools/sieve_exponent_lp.py` —— 多阶段筛法指数格线性规划 × 精确顶点枚举 × 零 Mathlib Lean 4 `decide` 证书发射器

> 交付物：`D:\hajimi\research_hub\tools\sieve_exponent_lp.py`（2,869 行，纯标准库，`--selftest` 34/34 全绿）
> 实验产物：`D:\hajimi\research_hub\experiments\wave11b_*`（四族 `.out`/`.json`、自检输出、SVG、**16 份正向 + 27 份负向** Lean 4 证书）
> 本轮死路/发现：同步追加至 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md`（节号见 §6）

---

## 0. 摘要（TL;DR）

1. **工具已落地并通过全部自检**。`sieve_exponent_lp.py` 把「多阶段筛法的指数记账」统一成一个**精确有理线性规划平台**：
   - 声明式模型 DSL（变量 = 指数；行 = 命名方法族的线性不等式；`>=`/`<=`/`==`；状态标签；可松弛行）；
   - **方法族准入多胞形**——多族方法以**析取**方式给出时，用 **Balas 析取壳** `x = Σ_f x_f, A_f x_f ≥ b_f z_f, Σ z_f = 1` 精确建模（自检 30 组随机实例验证「壳最优值 = 各析取支最优值的最小者」）；
   - **线性分式目标**（如「所需 Type-I 水平 `θ_I = (μ−s)/λ`」）经 **Charnes–Cooper** 变换化为精确 LP；
   - **精确顶点枚举**（`enumerate_vertices`，用于独立复核 LP 最优值与「闭合法多面体」的顶点）；
   - **反事实反演**（`invert`）：用户给目标行 + 标记可松弛行及单位代价，LP 返回「最便宜的新引理」及其**对偶影子价格**与闭合法多面体顶点；
   - 每个最优解附**强对偶证书**（原始可行 + 对偶可行 + 目标值相等），每个不可行宣言附 **Farkas 见证**，每个无界宣言附**回退射线**；三类证书都在精确有理数下独立复核，并可发射为**自包含**的 Lean 4 文件（零 Mathlib、零 `native_decide`、零 `sorry`，仅标准三公理）。
2. **Lean 内核审计**：16 份正向证书全部 `exit 0` 且 `#print axioms` 只出现 `[propext, Quot.sound]`（标准三公理的子集）；27 份**故意篡改**（`phi+1` / 对偶乘子翻号）的负向证书全部被内核拒绝（`exit 1`）。
3. **四族实验的实质结论（全部精确有理、可复算）**：
   - **A（B13 远区）**：3,066 个硬核格中**只有 1,812 格**能被剥离账本本身打开（其余 1,254 格在最大剥离后行界仍 ≥ 1，等价于 `2λ+3μ > 1457/256`）；单参数 B13 剥离的连续下确界 **`θ_I ≥ 333/511`**（复现 Wave 9C），相对已知最高水平 66/107 差 `1905/54677 = 0.03484`；**双参数光滑剥离**（若 CRT 相位障碍可解）在 66/107 下可开 **3,061/3,066** 格、所需 `θ_I` 仅 `7041/54677 = 0.1288`；覆盖 LP 显示「把 Type-I 水平整体抬高 1.0」也只买到 **22.5/3,066** 格。
   - **B（(1+a) 中图）**：复现 `T_*(θ) = 5/8 − θ/6`（`7/64 → 233/384`，`0 → 5/8`）、价格地板 `6.592275 → 6.4`、`a* = 1.727380565 → 1.720457905`；**新结论**：即便完整 Elliott–Halberstam（`T = 1`）也只给 `a ≥ 1 + exp(−d/4) = 1.591798388`；`a = 1.5` 在任何分布水平下**不可行**（Farkas 证书），`a = 1` 需要 `κ = ∞`。
   - **C（例外集）**：状态过滤后「仅已证实方法族」的精确最优为 **`t ≥ 18/25`**（Pintz–Zhao）；GRH 链给 `1/2`；`29/225`、`19/150`、`6183/50000` 分别对应「未评审 GRH 形式化」「草图」「公告」状态；**抽象的 `loss` 参数**把「初等链 + Lichtman 水平」的乐观包络 `74/107` 与已证实纪录 `18/25` 的差距精确定位为 `loss < 76/2675 = 0.02841`。
   - **D（反事实）**：B13 角点的最便宜闭合法代价 `635/27392`（两条退化最优：抬高剥离上限 `1/16 → 2347/27392`，或把 Type-I 可用水平抬到 `333/511`；行账本影子价格为 0）；「初等 sup×L² 链在任何 `θ_I ≤ 1` 下都到不了 `t ≤ 2/5`」（Farkas，绝对地板 `t ≥ 1/2`）。
4. **先验检索闸门**确认本工具定位无先例：arXiv 上「sieve × linear programming」只有 Brady 的 **SDP** 框架（`2112.02722`）；MathOverflow 仅 2 条无关命中；GitHub 仓库检索 0 个解析数论筛法 LP 工具。我方既有工具（`parity_auditor.py` 的 FSS 权 LP、`kloosterman_fraction_budget.py` 的逐格账本、`goldbach-frontier` 的离散类型盒校验）都**没有**「参数化指数空间 + 方法族准入多胞形 + 对偶不可行见证 + 内核证书」这一层。

---

## 1. 先验检索闸门（动手前完成，2026-11-30 14:0x–15:0x CST）

| 检索 | 手段 | 结果 | 边界判定 |
|---|---|---|---|
| arXiv `2112.02722` | `curl https://arxiv.org/abs/2112.02722` | Zarathustra Brady《A Semidefinite Framework for the Sieve》：**半正定规划**给具体筛问题的上界，大筛是特例；与线性规划（组合筛/Selberg 筛）对比；「No new sieve-theoretic bounds are proved」 | 这是「连续权函数」层面的 LP/SDP，**不是**指数空间；与本工具正交 |
| arXiv 网页检索 `sieve "linear programming"` / `sieve linear program Selberg` / `Buchstab linear programming sieve optimization` / `Goldbach exceptional set linear programming` / `Maynard Tao sieve "linear program" weights` | `curl arxiv.org/search/?query=…` | 仅 4 条（3 条与筛无关的 LP 数值方法 + Brady）；其余查询 **0 结果** | 指数格 LP 无 arXiv 先例 |
| MathOverflow API `search/advanced?q=linear programming sieve` | `curl api.stackexchange.com/2.3/…` | 2 条，均无关（Jacobsthal 筛；整数分解的 LP/ILP） | 无先例 |
| GitHub `search/repositories?q=sieve linear programming / sieve LP goldbach / selberg sieve linear program` | `curl api.github.com/search/repositories` | `total_count = 3 / 0 / 0`，命中全部是社区检测、统计 MLE、朴素素数生成 | 无先例 |
| 我方既有资产 | 读 `tools/parity_auditor.py`、`tools/kloosterman_fraction_budget.py`、Wave 10A §5.3 | FSS = 有限单纯形**权** LP（对偶证书 + CEL 整数缩放 `decide`）；KFB = 逐格符号账本（无 LP、无对偶）；frontier = 离散类型盒四族硬编码准入（无推导、无 LP、无证书） | 本工具补的正是「指数空间 + 准入多胞形 + 对偶见证 + 自包含内核证书」 |

**定位陈述**：据上述检索，`sieve_exponent_lp.py` 是首个把「多阶段筛法的指数记账」写成**参数化指数格上的精确有理 LP**，并把「方法族准入」建模为**析取多胞形（Balas 壳）**、把「需要哪一类新估计」输出为**对偶不可行见证 / 影子价格**、把每个结论输出为**零 Mathlib Lean 4 内核 `decide` 证书**的通用工具。

---

## 2. 工具设计与实现

文件：`D:\hajimi\research_hub\tools\sieve_exponent_lp.py`（2,869 行；`VERSION = 1.0.0`）。纯标准库（`fractions`、`itertools`、`json`、`subprocess`），**任何判定都不经过浮点**（`q()` 显式拒绝 `float`）。

### 2.1 精确有理核心（§0–§1，`:56–:460`）

- `q()` 解析 `'a/b'`/`'a'`/`int`/`Fraction`，**拒绝 `float`**（自检项 `floats refused`）。
- `Iv` 有理区间 + `log_encl`（`2·atanh` 级数 + 严格尾界 + 2 的幂约化）、`exp_encl`（Taylor + 尾界 + 平方放大）：给 `log`/`exp` 的**认证有理包络**（自检验证 `log 2`、`exp(−1)`、`log(1/100)` 包络宽度 < 10⁻²⁰）。
- `solve_min(c, A, b)`：标准形 `min cᵀx s.t. A x ≥ b, x ≥ 0`。两阶段 Bland 单纯形（精确 `Fraction`）：
  - 列布局 `[x | 剩余 s | 人工 a]`；`b_i > 0` 用人工变量作初始基，`b_i ≤ 0` 把行翻号后用剩余变量作初始基（保证初始基可行且基本列系数为 +1）；
  - 相位 1 最优 > 0 ⇒ **不可行**，并从剩余列的检验数直接读出 **Farkas 见证** `y ≥ 0, Aᵀy ≤ 0, bᵀy > 0`；
  - 相位 2 无离基行 ⇒ **无界**，从入基列读出**回退射线** `d ≥ 0, A d ≥ 0, cᵀd < 0`；
  - 最优时 `y_i =` 剩余列 `s_i` 的检验数（`π = c_BᵀB⁻¹` 的第 i 分量）。
- `check_optimum` / `check_farkas` / `check_unbounded`：**与单纯形无关**的独立复核（自检在 120 组随机 LP 上全部通过，其中 211 类最优实例与 `enumerate_vertices` 的顶点最小值逐一相等）。
- `enumerate_vertices(A, b)`：枚举所有 `n×n` 活跃集、精确高斯消元、去重（`max_comb` 上限保护）。

### 2.2 声明式模型 DSL（§2，`:461–:960`）

```python
m = Model("name")
m.var("s", nonneg=True); m.var("lam"); m.var("mu")
m.row("peel-cap", {"s": 1}, "<=", "1/16", family="peel", status="proven")
m.alternative("peel-two-param-smooth", status="proven-level")      # 析取支（方法族）
m.alt_row("peel-two-param-smooth", "s<=theta*lam", {"s": 1, "lam": "-66/107"}, "<=", 0)
m.fractional({"mu": 1, "s": -1}, 0, {"lam": 1}, 0)                  # min (mu - s) / lam
```

- `Row`：`name, coeffs, op, rhs, family, status, relax, note`；`Family`：析取支（状态标签 + 行集）；`Model`：`var / row / alternative / alt_row / objective / fractional / filter_status / submodel / solve / solve_per_family / best_per_family / to_json / from_json`。
- `Model.to_lp()` 规范化：
  - 自由变量拆成 `v+ / v-`；`nonneg` 变量单列；
  - `<=` 行翻号、`==` 行拆成两条；`bound` 族行由 `var(lo=, hi=)` 自动生成；
  - **可松弛行** `relax=w` ⇒ 追加松弛列 `u ≥ 0`，目标加 `w·u`（多析取支时每支一份）；
  - **析取支** ⇒ Balas 壳：每个析取支复制全部用户变量与公共行，`a·x_f − b·z_f ≥ 0`，`Σ z_f = 1`（两条不等式）；
  - **线性分式目标** ⇒ Charnes–Cooper：`y = t·x`，`t = 1/(q·x+β)`，行变为 `a·y − b·t ≥ 0`，归一化 `q·y + β·t = 1`；解回 `x = y/t`（`t = 0` 时报 `fractional-unbounded`）。
- `Solution`：把规范形解映射回 DSL——用户变量值、各行**影子价格**（按原始 `rhs` 的符号校正；公共行在析取模型中取各支之和）、松弛量、活跃行；`certificate_ok()` 复核证书。

### 2.3 Lean 4 证书发射器（§3，`:961–:1520`）

发射的 `.lean` 文件**完全自包含**（不 import 任何模块，`lean file.lean` 直接编译）：

- 前言 `namespace SieveLPCert`（约 330 行，已在 Lean 4.36.0 本机编译通过）：
  - `sumR : Nat → (Nat → Int) → Int`（结构递归，核可展开）及 `sumR_congr/add/const_zero/le/mul/comm/select`；
  - `int_mul_nonneg`、`int_mul_le_mul_of_nonneg_left/right`、`int_le_of_mul_le_mul_left`（纯 `Int` 辅助引理，`omega`/`grind` 级别）；
  - `structure LP`（`m, n, D, A, b, c`）+ `rowDot/colDot/obj/dualObj` + `PrimalFeasible/DualFeasible` 及其 **Bool 检验形式** `primalCheck/dualCheck/farkasCheck/rayCheck`；
  - **四条主定理**：
    - `LP.weak_duality`：`D·cᵀx ≥ D·bᵀy`；
    - `LP.optimum_certified`：原始 + 对偶见证同时取到 `phi` ⇒ `(∀ x, PrimalFeasible x → obj x ≥ phi) ∧ PrimalFeasible xw ∧ obj xw = phi`；
    - `LP.bound_certified`：仅对偶一半的**下界**证书；
    - `LP.infeasible_certified`（Farkas）与 `LP.unbounded_certified`（可行点 + 回退射线）。
- 数据按公共分母 `D` 整数缩放（`A = a/D, b = b'/D, c = c'/D, x = x'/D, y = y'/D`，`phi = D²·opt`）；文件头注释列出**每一行的命名族 + 缩放后的整数不等式**、每一列名、`phi/D²` 的原始有理值。
- 发射的定理只有两类：`by decide` 的有限检验（`D_pos / primal_check / dual_check / value_primal / value_dual / farkas_check / farkas_value / ray_check / ray_decrease`），以及由前言定理拼出的 `lp_optimum` / `lp_infeasible` / `lp_unbounded`；末尾 `#print axioms`。
- 负向测试：`emit_lean(..., mutate="phi"|"dual"|"primal"|"farkas")` 生成**故意篡改**的副本（`phi+1`、对偶乘子翻号、原始见证翻号、Farkas 乘子扰动），内核必须拒绝。
- 规模保护：`m·n > --max-cells`（默认 4,000）时拒绝发射并给出明确信息（实测内核成本见 §5）。

### 2.4 CLI（§7）

```
python sieve_exponent_lp.py --selftest [--lean]
python sieve_exponent_lp.py --list
python sieve_exponent_lp.py --family A|B|C|D|all [--emit-lean DIR] [--lean-check] [--no-negative]
                            [--out FILE] [--json FILE] [--svg FILE] [--max-cells N]
python sieve_exponent_lp.py --model model.json [--emit-lean DIR] [--lean-check]
```

`--lean-check` 以 `LEAN_NUM_THREADS=4`、`shell=False` 直接调用 `lean`（不经 `lake`），解析退出码与 `#print axioms` 输出。

---

## 3. 自检（`experiments/wave11b_selftest.out`，34/34 全绿）

| 组 | 检查 | 结果 |
|---|---|---|
| 有理/包络 | 解析、**拒绝浮点**、`log 2`/`exp(−1)`/`log(1/100)` 包络宽度 < 10⁻²⁰、`exp(0) = [1,1]` | 5/5 |
| LP 核心 | 120 组随机 LP：最优证书、Farkas 证书、回退射线证书、**与顶点枚举逐一相等**、三种状态均出现 | 5/5 |
| DSL | JSON 往返、**Balas 壳 = 各析取支最小值**（30 组随机）、Charnes–Cooper（`min x/y = 1/4`） | 3/3 |
| 内置闭式 | `T_*(7/64) = 233/384`、`T_*(0) = 5/8`、联合 LP、价格地板 `κ = 5/32`、`κ ≥ 1` 不可行、B13 `333/511`、无剥离 `508/599`、3,066 格、逐格 LP = 闭式、A3 光滑剥离 `7041/54677`、C 族 `18/25`/`74/107`/`1/2`/`loss = 76/2675` | 12/12 |
| 反事实 | D1 代价 `635/27392`、闭合法多面体顶点 ≥ 2、背包覆盖原始 = 对偶 | 3/3 |
| 证书文本 | 无 `sorry`/`native_decide`/`Mathlib`/`axiom`、负向副本与正向不同 | 2/2 |
| **Lean 内核** | 3 份正向（最优/不可行/无界）+ 1 份负向 | 4/4 |

---

## 4. 四大内置研究家族的实验结果

### 4.1 家族 A —— B13 远区全参数最优分配与缺口量化

几何与账本沿用 `tools/kloosterman_fraction_budget.py`（Wave 3/6B/7A/8C/9C）：远区 `27/64 < λ ≤ 511/768`、`127/256 < μ ≤ 37/64`、`λ+μ > 1+3/8192`；硬核 `2λ+3μ ≥ 1361/512`；行账本 `row(λ, μ_eff) = 3λ/4 + 9μ_eff/8 + 26/8192`；剥离账本：模数 `h = bq` 的 `q` 部分剥掉（指数 `s`），余因子 `b ~ n^{μ−s}` 须落在 Type-I 范围 `n^{θ_I λ}`。

| 编号 | LP | 精确结果 | 说明 |
|---|---|---|---|
| A0 | 网格统计 | 硬核 **3,066** 格；**可被剥离账本打开 1,812** 格；**1,254 格不可开**（最大剥离后行界仍 ≥ 1 ⟺ `2λ+3μ > 1457/256`） | 新定量：硬核中约 41% 的格**与 Type-I 水平无关地**被行界封死 |
| A1 | 逐格 LP（`s, θ_I, δ`；5 行） | 27 个抽样格 **0 失配**，全部证书 OK；网格下确界 `21375/32704 = 0.653590`（`(511/768, 8149/16384)`），上确界 `2376/2131 = 1.114969` | 复现 Wave 9C 的网格值 `0.6536` |
| A2 | 连续硬核 LP（Charnes–Cooper，`min (μ−s)/λ`） | 无剥离 `508/599 = 0.848080`；**B13 单素数剥离 `333/511 = 0.651663`**；双参数光滑剥离（66/107）`7041/54677 = 0.128774` | `333/511` 与 Wave 9C 连续下确界逐位一致；绑定行：`μ ≥ 127/256`、`s ≤ cap`、`λ ≤ 511/768` |
| A3 | 剥离方法作为**析取方法族** | 逐族最优 `508/599` / `333/511` / `7041/54677`，最优族 = 双参数光滑剥离 | 三族各自带证书 |
| A4 | 已知水平下的开格数 | 七档已知水平（含 66/107 Lichtman、5/8 Lichtman+Selberg）**全部开 0/1,812**；双参数光滑剥离下分别开 `2856 / 3021 / 2925 / 3036 / 3052 / 3061 / 3064`（共 3,066） | **CRT 相位障碍是双参数剥离路线唯一剩余缺口**，且在 5/8 下仍剩 2 格 |
| A5 | 覆盖 LP `max Σ z_c, Σ w_c z_c ≤ B, 0 ≤ z ≤ 1`（`w_c = θ_I^req − 66/107`，精确贪心 + 对偶） | 预算 `1/100 → 0.272` 格、`1/10 → 2.625`、`1/2 → 11.964`、`1 → 22.465` 格（边际影子价格 `1/w = 20.18`） | 「整体抬高 Type-I 水平」对硬核几乎无效 |
| A6/D1 | 反事实反演（角点 `(511/768, 127/256)`，目标 `θ_I ≤ 66/107` 且 `δ ≤ 0`） | 最小代价 **`635/27392 = 0.023182`**；两条退化最优：(a) 剥离上限 `1/16 → 2347/27392 = 0.085682`；(b) Type-I 可用水平 `66/107 → 333/511`（增益 `1905/54677`）；**行账本影子价格 0** | 闭合法多面体 9 个顶点（投影到松弛坐标） |

### 4.2 家族 B —— 条件/无条件 (1+a) 切换筛指数与价格极限

模型 = Zhu–Chan 中图九检验（Wave 6B §3.1 的精确转写）：`x = (n,q,s,r) ≥ 0`，`h₁ = θ`、`h₂ = θ + 1/4`，`T = q+s+r`，价格 `k = 4/T`，认证系数 `d_m = 209835705480041/10¹⁴`。

| 编号 | LP | 精确结果 |
|---|---|---|
| B1 | `max T`（固定 θ） | `θ=7/64 → 233/384`；`7/128 → 473/768`；`7/256 → 953/1536`；`0 → 5/8` —— 与闭式 `5/8 − θ/6` **全部吻合**，证书 OK |
| B2 | 联合 LP（θ 为变量，`θ ≥ floor`） | `floor 7/64 → 233/384`（活跃 θ = 7/64）；`floor 0 → 5/8` |
| B3 | 价格 LP `max κ = 1/k, κ ≤ T/4` | `κ* = 233/1536`（价格地板 `6.592275`）、`5/32`（`6.4`）；`a* = 1 + exp(−d κ)` 认证包络 `[1.727380565, …]` / `[1.720457905, …]`（与 Wave 6B 的 `1.727381` / `1.720458` 一致） |
| B4 | 目标反演 `T_req = 4·log(1/(a−1))/d`（认证包络） | `1.73 → 0.599918`（图内可达）；`1.72 → 0.626212`；`1.70 → 0.679913`；`1.60 → 0.973763`；**`1.50 → 1.321314`（图外，且 > 1）**；`1.10 → 4.389310`；`1.01 → 8.778621`；**完整 EH（T = 1）也只给 `a ≥ 1.591798388`** |
| B5 | 不可行宣言 `κ ≥ 1` | **infeasible**，Farkas 证书 OK（乘子：`closing = 1`、`T = q+s+r = −1/4`、`price = −1/4`、`q ≤ n = −7/32`、`diagonal = −3/32`、`regular-h1 = −1/32`） |

### 4.3 家族 C —— 例外集多方法准入模型（**抽象账本**）

> **诚实声明**：这是对「例外集指数记账」的**抽象**（Bessel/Parseval 读出 `t + d4 ≥ 1`；`sup×L²` 给 `d4 ≤ 2η`；Vinogradov 给 `η ≤ Q/4`；GRH 给 `η ≤ Q/2`；主弧需求 `Q ≤ θ_I`；「平均主弧」读出的代价 `loss`），**不是**任何论文内部不等式的重建。各终端界按其公开陈述登记，并带**状态标签**。

| 方法族 | 状态 | LP 最优 `t ≥` |
|---|---|---|
| `siegel-walfisz`（逐点主弧仅到 `log^A X`） | proven | `1` |
| `bv-average`（BV 平均主弧，代价 `loss`） | loss-assumed | `3/4` |
| `lichtman-average`（66/107 平均主弧，代价 `loss`） | loss-assumed | `74/107 = 0.691589` |
| `grh-pointwise`（GRH 逐点主弧 + GRH 劣弧界） | grh | `1/2` |
| `pintz-zhao`（终端界） | proven | `18/25 = 0.72` |
| `frontier-225`（Droll 预印本 29/225） | grh-unreviewed | `29/225` |
| `frontier-150`（`eq:pkb` 下 19/150） | sketch | `19/150` |
| `frontier-level3`（公告 0.12366） | announcement | `6183/50000` |
| `frontier-parity`（单侧 Type-I 奇偶障碍 `33/250`） | sketch | `33/250` |

- **Balas 壳**（全体析取）：`t ≥ 6183/50000`，证书 OK。
- **状态过滤**：`proven` → **`18/25`**；`proven+loss-assumed` → `74/107`；`proven+grh` → `1/2`；`proven+grh+unreviewed` → `29/225`。
- **`loss` 参数**：`loss ≥ 0` → `74/107`；`loss ≥ 76/2675` → 恰与纪录 `18/25` 持平；`loss ≥ 1/4` → `18/25`。即「初等链 + Lichtman 水平」只有在 `loss < 18/25 − 74/107 = 76/2675 = 0.02841` 时才优于已证实纪录——这给出了「平均主弧论证」必须达到的定量目标（**未证明**的抽象参数）。

### 4.4 家族 D —— 反事实边界反演

| 编号 | 目标 | 结果 |
|---|---|---|
| D1 | B13 角点在 66/107 下打开 | 最小代价 `635/27392`；两条退化最优（抬高剥离上限 / 抬高 Type-I 水平）；行账本影子价格 0；闭合法多面体 9 顶点 |
| D2(a) | 例外集 `t ≤ 2/5`（所有行可松弛） | 最优：松弛 Pintz–Zhao 终端界 `8/25 = 0.32`（即「直接证 `t ≥ 2/5`」是最便宜的「新引理」） |
| D2(b) | 例外集 `t ≤ 2/5`，仅初等链 + 物理上限 `θ_I ≤ 1` | **infeasible**（Farkas 证书）：初等 sup×L² 链的**绝对地板是 `t ≥ 1/2`**（`θ_I = 1`） |
| D3 | `(1+a)` 达到 `a ≤ 3/2`（`κ ≥ log 2/d = 0.330329`） | **infeasible**（Farkas 证书）：中图任何分布水平都到不了；需要 `T = 4 log 2 / d = 1.321314 > 1` |

### 4.5 用户模型 CLI 演示

`experiments/wave11b_model_example.json`（B13 角点 + 两个剥离析取支）→ 最优 `333/511`，Balas 壳同时给出两支的影子价格（`768/511`、`85248/64897`），证书 `wave11b_model.lean` 内核通过。

---

## 5. Lean 证书审计（`experiments/wave11b_lean/`，16 正向 + 27 负向）

| 族 | 正向证书 | 负向（篡改） | 结果 |
|---|---|---|---|
| A | `A2_b13_prime`、`A2_smooth_peel`、`A3_best_family`、`A6_counterfactual` | 各 2 份（`phi+1`、对偶乘子翻号） | 4 × `exit 0`（公理仅 `[propext, Quot.sound]`）；8 × `exit 1` |
| B | `B1_medium_KS`、`B1_medium_ramanujan`、`B3_price_grh`、`B3_price_ramanujan`、`B5_infeasible_kappa1` | 4 × 2 + 1 | 5 × `exit 0`；9 × `exit 1` |
| C | `C2_proven_only`、`C2_loss_assumed` | 各 2 份 | 2 × `exit 0`；4 × `exit 1` |
| D | `D1_b13_cell`、`D2_exceptional_2_5`、`D2b_chain_infeasible`、`D3_a_3_2_infeasible` | 2 × 2 + 2 | 4 × `exit 0`；6 × `exit 1` |
| 用户模型 | `model` | —（`--no-negative`） | `exit 0` |

**内核成本实测（决定规模上限的工程事实）**：`decide` 对 Int 数据的吞吐很低——20×20 稠密 LP 检验约 4 s；50×50 约 220 s；`>10⁴` 项的列表字面量在** elaboration** 阶段就触发 `maxHeartbeats`；`Array`/`List.getD` 的嵌套查找是主要成本。因此发射器默认 `m·n ≤ 4,000`，超出时给出明确报错；3,066 格的覆盖 LP 由**精确有理对偶复核 + 逐格小 LP 证书**保证，而不是单文件内核定理（见 DEAD_ENDS 11B-E5）。

---

## 6. 本轮新增死路 / 障碍（已同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md`）

| # | 伪命题 / 误用风险 | 精确障碍（工具给出的有理证书） | 替代方向 |
|---|---|---|---|
| **11B-E1** | 「只要把 Type-I 分布水平再抬高一点，就能打开 B13 硬核」 | **不成立**。连续下确界 `θ_I ≥ 333/511 = 0.651663`（A2，Charnes–Cooper LP + 对偶证书），已知最高 66/107 差 `1905/54677`；覆盖 LP：`w_c` 预算 1.0 也只开 `22.465/3,066` 格；且 3,066 格中 **1,254 格在最大剥离后行界仍 ≥ 1**（`2λ+3μ > 1457/256`），与 Type-I 水平无关 | 只能走「双参数光滑剥离 + CRT 相位」（11B-E2）或全新 Kloosterman 分数估计 |
| **11B-E2** | 「双参数光滑剥离已被 LP 证明能打开硬核」 | **不成立（模型内的条件结论）**。LP 只说明：**若** `q = q₁q₂` 的两参数剥离在 CRT 相位上成立（Wave 8C 的障碍），则 66/107 下可开 `3,061/3,066` 格、所需 `θ_I` 仅 `7041/54677`；5/8 下仍剩 2 格。**CRT 相位本身没有证明** | 把「CRT 相位」作为命名方法族加入模型并单独定价（`relax`） |
| **11B-E3** | 「初等链（Bessel + sup×L² + Vinogradov）配一个足够好的分布水平就能把例外集压到 `X^{0.4}`」 | **不成立**。D2(b) 的 Farkas 证书：任何 `θ_I ≤ 1` 下初等链的绝对地板是 `t ≥ 1/2`；要破 `1/2` 需要真正的四次矩节省（`d4 > 2η` 之外的新输入）或新终端界 | 目标应是「四次矩节省 `d4` 的新引理」而不是分布水平 |
| **11B-E4** | 「Ramanujan / 超越 √x 的分布水平能把 (1+a) 闭合到 1」 | **不成立**。`T_*(θ) = 5/8 − θ/6 ≤ 5/8`，价格地板 `k ≥ 6.4`，`a* ≥ 1.720457905`；`a = 1.5` 在任何水平下不可行（`T_req = 1.321314 > 1`，Farkas 证书）；完整 EH 只给 `a ≥ 1.591798388`；`a = 1` 需 `κ = ∞` | 只能靠破奇偶的 `d`（Track A），不是分布水平 |
| **11B-E5** | 「任意规模的 LP 都能发射单文件 Lean `decide` 证书」 | **不成立（工程边界）**。实测：Int 检验 20×20 ≈ 4 s、50×50 ≈ 220 s；`>10⁴` 项列表字面量在 elaboration 阶段 `maxHeartbeats` 超时；`List.getD` 嵌套查找是主成本 | 发射器默认 `m·n ≤ 4,000`；大 LP 用「精确有理对偶复核 + 逐格小证书」；稀疏/树编码数据是未来升级方向 |

---

## 6b. 预览图（`experiments/` 与 `out/previews/`）

| 文件 | 内容 |
|---|---|
| `wave11b_preview_b13_hardcore.png` / `wave11b_b13_hardcore.svg` | B13 硬核 `(λ, μ)` 热图：颜色 = 所需 Type-I 水平（单色顺序色阶，越深越大），灰色 = 剥离账本无法打开的 1,254 格；SVG 版每格带原生 `<title>` 悬停提示 |
| `wave11b_preview_1plusa_price.png` | `a = 1 + exp(−d·T/4)` 随分布水平 `T` 的曲线，标注 `T_*(7/64) = 233/384`、`T_*(0) = 5/8` 两条中图天花板与 `a = 1.73 / 1.72 / 1.70 / 1.60 / 1.50` 的等值点（`1.50` 落在 `T = 1.3213 > 1`） |
| `wave11b_preview_exceptional_ladder.png` | 例外集方法族阶梯（横条 = 各族 LP 最优 `t`，右侧状态标签为「圆点 + 文字」，不靠颜色单独承载语义；竖线 = 仅已证实族的最优 `18/25`） |

配色与标记遵循 dataviz 规范：单色顺序色阶（蓝，`#cce3fd → #0e3d7e`）、去强调灰 `#e7e7e7`、正文墨色 `#191919`/`#666666`、细网格 `#e7e7e7`、2px 线、≥8px 标记、直接标注；数值表见 §4（即「表格视图」）。

---

## 7. 复现命令

```bash
cd D:\hajimi\research_hub\tools
python sieve_exponent_lp.py --selftest --lean
python sieve_exponent_lp.py --family all --emit-lean ..\experiments\wave11b_lean --lean-check \
       --out ..\experiments\wave11b_familyX.out --json ..\experiments\wave11b_familyX.json
python sieve_exponent_lp.py --model ..\experiments\wave11b_model_example.json \
       --emit-lean ..\experiments\wave11b_lean --lean-check
# 单独核验任一证书（不经 lake，LEAN_NUM_THREADS=4）
set LEAN_NUM_THREADS=4 && lean ..\experiments\wave11b_lean\wave11b_A2_b13_prime.lean
```

## 8. 局限与诚实声明

1. 家族 C 是**抽象账本**，不是任何论文内部不等式的重建；`loss` 是未证明的抽象参数；`29/225`/`19/150`/`6183/50000` 仅作为带状态标签的**终端界**登记，不被我方采信为事实。
2. 家族 A 的几何、行账本、剥离账本沿用我方 `kloosterman_fraction_budget.py`；`keep-low` 条带（`λ ≤ 21/32` 且 `515/1024 < μ ≤ 535/1024`）是**非凸**排除，未进入 LP（连续下确界点不在该条带内）。
3. 家族 B 的价格模型 `k = 4/T` 与 `d_m` 取自 Wave 6B 的认证值；`T` 是中图模数指数，不是无条件的分布水平。
4. Lean 证书断言的是**整数缩放后的系统**（`phi = D²·opt`），含义由文件头注释给出；它们不形式化任何解析数论前提（BV、GRH 等只是模型中的命名行）。
5. 本轮**没有**推进 1+1 本身；所有结论都是「指数记账层面的可行性与代价」。
