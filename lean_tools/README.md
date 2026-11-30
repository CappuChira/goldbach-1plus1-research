# `research_hub/lean_tools` — 五套零 Mathlib 原创 Lean 4 工具库（总装）

> Wave 7C 总装（2026-11-30），Wave 9C 扩编。本目录是本项目「次目标：发明新数学工具」的**可执行载体**：
> 五套**零 Mathlib、零 `sorry`、零自定义 `axiom`、零 `native_decide`、仅标准三公理**的
> 原创 Lean 4 库，外加一套一键回归脚本 `verify_all.py`（库 + 审计仪 + 研究工具自检）与一条
> `cel_swar` 极限压测记录。
> 面向人类数学家的总说明见 `../WHITEPAPER_1PLUS1_AND_TOOLS_V1.md`。

## 0. 一分钟上手

```powershell
cd D:\hajimi\research_hub\lean_tools
python -I verify_all.py             # 全套回归：5 个工程 × (扫描 / lake build / 公理审计 / 负向测试) + 审计仪 + 2 个研究工具自检
python -I verify_all.py --stress    # 追加 cel_swar P=65536 内核压测（已有记录则跳过）
python -I stress_cel_swar.py --Ps 4096,8192,16384,32768,65536   # 重跑整条扩展曲线
```

`verify_all.py` 退出码 `0` ⇔ 全部检查通过；逐项结果写入 `verify_log.txt` / `verify_report.json`。
纯标准库（无 numpy / matplotlib / psutil）；Windows 下 `LEAN_NUM_THREADS=4`、`shell=False` 直接调 `lake` / `lean`。

## 1. 五套库一览

| 库 | Wave | 形式化的数学内容 | `#print axioms` 条目 | `lake build` jobs | 负向测试 | 外部依赖 |
|---|---|---|---|---|---|---|
| **`parity_nogo/`** | 4B | 切换筛的 **1+1-盲性**与 **Ω ≥ 2 障碍**：具体锥看不见平衡半素数；扩锥 No-Go；有理主项预算 `c* = 6556/10000 < 1`；精确有理 LP 弱对偶与整数缩放证书 | 20 | 17 | 3 | 无 |
| **`fejer3_bridge/`** | 5B | **Fejér-3 普适圆盘** SOS 证书 `\|F₃(θ)−1/5\|² ≤ (4/5)²`（多项式反射层）+ **二进制桥梁放大器**（把 ≤ 4·10¹⁸ 的核验放大到 `[2K+4, (2^{K+1}−2)·2⁶¹+4·10¹⁸]`） | 10 | 11 | 4 | 无 |
| **`cel_swar/`** | 6A | **位掩码（SWAR）素数证书**：用 P 位 `Nat` 掩码 + 字并行 `Nat.land/lor` 在内核里完成**完备性**校验，`sieve_sound` 证 `mask.testBit n ↔ PrimeN n`；CEL 包络格 | 25 | 17 | 4（+3 条朴素基线） | 无 |
| **`clpf_floor/`** | 6C | **CLPF 系数级奇偶地板**的有限模型：`(ℤ/2)^d` 上 Walsh 三角多项式的 Parseval 恒等式、地板 `sup\|D\| ≥ ‖c‖₂`、正密度地板、频率重复时地板消失（`dup_cancel`） | 7 | 9 | 3 | 无 |
| **`signed_sieve_cert/`** | 9C | **双槽带符号标记除数筛**：精确拟多项式分解 `L·W(n) = n·Aint(n) − Eint(n)`（4 个标记）、平衡 `Ω=2` 带价格矩阵 vs K2 阈值 `σ₂*`、M1′ 翻转的均方隐形 vs 逐点过冲；构造性 `slot_flip` / `two_flip` / `flip_energy` | 69 | 19 | 5 | 无 |

五套库的 `lean-toolchain` 均为 `leanprover/lean4:v4.36.0`，`lake-manifest.json` 的 `packages` 均为空
（**没有任何外部包，更没有 Mathlib**），`defaultTargets` 均为「库 + `AxiomsCheck`」。

## 2. 共同不变量（每套库都必须保持）

1. **零 Mathlib**：只用 Lean 4 核心（`Nat` / `Int` / `Rat` / `List` / `Poly` 反射等）。注意核心 Lean 4.36
   **没有** `Nat.Prime` / `Real` / `ring`，素性、对数与环恒等式都要自建（`signed_sieve_cert` 的
   `isPrime` / `logFuel` / `mul_sub_two` 即是）。
2. **零 `sorry` / `admit` / 自定义 `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` /
   `implemented_by` / `ofReduceBool` / `debug.skipKernelTC`**：`verify_all.py` 的 `[scan]` 步骤
   剥离注释与字符串后按词扫描全部库文件。
3. **仅标准公理**：`[ax]` 步骤对每个导出定理跑 `#print axioms`，公理集合必须是
   `{propext, Classical.choice, Quot.sound}` 的子集，且输出中不得出现 `sorryAx`。
4. **负向测试**：`Negative/` 下每条伪命题都必须被内核以
   ``Tactic `decide` proved that the proposition ... is false`` 拒绝（退出码 1）。
   负向测试故意去掉定理的某个前提或篡改证书数据——它们证明**定理不是空真**、**前提不可删**、
   **证书不可篡改**。
5. **可复现**：每个库 `lake clean && lake build`（`LEAN_NUM_THREADS=4`）在数秒到一分钟内完成。

## 3. `verify_all.py` 做了什么

| 步骤 | 作用 | 通过条件 |
|---|---|---|
| `[scan]` | 禁用词扫描（注释/字符串已剥离；排除 `.lake/`、`Negative/`） | 0 命中 |
| `[build]` | `lake clean` + `lake build`（`LEAN_NUM_THREADS=4`） | 退出码 0、`Build completed successfully (N jobs)`、无 `error` |
| `[ax]` | `lean AxiomsCheck.lean` | 全部 `#print axioms` 仅标准三公理；无 `sorryAx`；声明条数与基线一致 |
| `[neg]` | `Negative/*.lean`（排除 `Naive*` 基线） | 每条退出码 1 且输出含 `is false` |
| `[cert]` | 仅 `parity_nogo`：`lean certs/*.lean` | 8 份 LP 证书全部内核通过 |
| `[baseline]` | 与 `verify_baseline.json` 比对（定理条数 / 名字哈希 / 负向测试条数） | 无漂移 |
| 审计仪 `[list]` | `parity_auditor.py --list` | 9 个内置算例 |
| 审计仪 `[all]` | `--all --json` | 退出码 0；每个 LP 算例 `certificate_checked = True`；verdict / `c*` / LP 最优值 / 奇偶缺口与基线一致 |
| 审计仪 `[emit]` | 逐算例 `--emit-lean` 后与 `parity_nogo/certs/<case>.lean` **逐字节**比较 | 8/8 完全一致 |
| 审计仪 `[lean]` | 走审计仪自带的 `--lean-check`（`lake env lean`） | `lean exit code: 0` |
| 工具 `[selftest]` | `tools/signed_divisor_sieve_lab.py --selftest` | 退出码 0、13/13 |
| 工具 `[selftest]` | `tools/kloosterman_fraction_budget.py --selftest` | 退出码 0、21/21 |
| 工具 `[pycheck]` | `signed_sieve_cert/tools/emit_markers.py --check` | 退出码 0（Python 侧复算全部 `decide` 见证） |

可选开关：`--only <name[,name]>`、`--no-clean`（保留 `.lake/build`）、`--no-auditor`、`--no-tools`、
`--naive`（追加 `cel_swar` 的朴素 `List.contains` 基线，耗时约 15 分钟）、
`--stress`（追加 P=65536 压测）、`--update-baseline`（重写基线）。

## 4. 各库卡片

### 4.1 `parity_nogo` — 1+1-盲性与 Ω ≥ 2 No-Go（Wave 4B）

* 主定理
  * `weightedQuadSwitchingBalance_abstract_le_sum_good1` / `adversarial_quad_balance_nonpos_omega2`：
    任何可容许切换锥的余额 ≤ 1+1 目标集的 ν-质量；1+1-盲的非负权余额 ≤ 0。
  * `concretePenalty_eq_zero_of_balancedSemiprime` / `exists_adversarial_nu_omega_two`：
    **具体锥在平衡半素数集 `U₂` 上逐点惩罚为 0**（1+1-盲），且 `U₂` 的示性函数是显式正余额反例。
  * `one_plus_one_linear_sieve_nogo`：扩锥（加平衡对族 `B₂`）上的 No-Go——覆盖 + 预算 ⟹ 余额 ≤ 0。
  * `cStar_lt_one`（`6556/10000 < 1`）、`one_plus_one_budget_deficit_nonpos`、`exists_strict_budget`。
  * `lp_weak_duality(_int)` / `lp_optimum_certified(_int)`：精确有理 LP 弱对偶与整数缩放最优性证书
    （`parity_auditor.py` 发射的 `certs/*.lean` 就靠它）。
* 负向测试（`Negative/`，Wave 7C 新增）
  * `BadCStar.lean`：`1 ≤ cStar`、`cStarPerfU ≤ 1`（翻转两个已证不等式）。
  * `TamperedT2.lean`：把 `visio_vanitas_k2` 证书的 `T2Z` 缩小 100 倍（声称上界筛强 100 倍），
    `sigma2_star_below_parity_floor` 与 `sharp_bound_insufficient` 必须被拒绝（诚实缺口是 81.2 倍）。
  * `TamperedPrimal.lean`：把原始 LP 见证 `xvec` 的第一坐标减 1，`primal_check` 必须被拒绝。
* 复现：`LEAN_NUM_THREADS=4 lake build`；`lean certs/visio_vanitas_k2.lean`（需 `LEAN_PATH=.lake/build/lib/lean`）。

### 4.2 `fejer3_bridge` — Fejér-3 圆盘证书与二进制桥梁（Wave 5B）

* `Fejer3/Sos.lean`（T1–T6）：`512·P(c) = (1−c)·[192(1−c)(8c+5)² + (32c+27)² + 103]`（T1）、
  `c ≤ 1 → 0 ≤ 512·P(c)`（T2）、`225·|F₃−1/5|²` 的 Chebyshev 展开（T3）、缺口恒等式（T4）、
  整数形式普适圆盘（T5）与有理形式（T6，`≤ 16/25`）。证明用自带的 `Poly`/`Expr` 反射层；
  `Rat` 的 `add/mul` 在核心是 `@[irreducible]`，故有理陈述沿 `Int → Rat` 环同态搬运。
* `Fejer3/Bridge.lean`（T7–T9）：`binary_bridge_amplifier`（`1 ≤ K`、`1 ≤ M ≤ 2^{K+1}−2`、**`K ≤ M`** ⟹ `M·2⁶¹`
  是恰 `K` 个指数 ≥ 61 的 2 的幂之和）、`binary_goldbach_bridge`（把 ≤ 4·10¹⁸ 的核验放大到全范围）、
  `bridge_ceiling_12`（`(2¹³−2)·2⁶¹+4·10¹⁸ = 18888854245460153466880`）。
* 负向测试（Wave 7C 新增）：`BadT1Tampered`（常数 103→104）、`BadT5Strict`（`c=1` 处取严格不等式，
  圆盘是紧的）、`BadT7NoKM`（去掉 `K ≤ M`：`K=2, M=1` 无法填充）、`BadT9OffByOne`（上限差 1）。

### 4.3 `cel_swar` — 位掩码素数证书（Wave 6A）

* 解决的问题：Wave 3 的朴素完备性检验 `∀ n ≤ P, primes.contains n = isPrimeTrial n`
  是 `O(P·π(P))` 步，**P ≥ 4096 时 15 分钟内无法完成**；`cel_swar` 换成位掩码 + 字并行位运算，
  `checkAll mask small P` 一次 OR-fold 加一次比较即完成完备性，`sieve_sound`（强归纳）把它提升为
  `∀ n < P, mask.testBit n = true ↔ PrimeN n`。
* 关键实现经验：`decide` 不展开良基递归（改用 fuel 结构递归）；`2 ^ P` 需
  `set_option exponentiation.threshold 100000000`；`maxRecDepth 8000000` + `maxHeartbeats 0`；
  `Nat.land/lor/beq` 是内核原语（GMP），`Nat.sqrt` 不是。
* 负向测试：`BadComposite`（标了一个合数）、`MissingPrime`（漏掉最大素数）、`BadEnvelope`（包络减 1）、
  `FalseClaim`（`mask.testBit 4095 = true`，4095 = 3²·5·7·13）；另有三条 `NaiveCompleteness_*` 朴素基线。
* 压测见 §5。

### 4.4 `clpf_floor` — CLPF 有限 Bohr 地板（Wave 6C）

* 形式化 CLPF 原理的引理核：有限群 `(ℤ/2)^d` 上 Walsh 特征的正交性、**有限 Parseval 恒等式**
  `Σ_t D_l(t)² = 2^d·Σ_m c_m²`（频率互异）、**地板** `∃ t, Σc² ≤ D(t)²`、**正密度地板**
  `#{t : 2D(t)² ≥ S}·(2L²−S+1) ≥ 2^d(S+1)`、**必要性** `dup_cancel`（频率重复时 `D ≡ 0`）、
  **不能处处小** `no_small`。
* 负向测试（Wave 7C 新增）：`BadParsevalDup`（去掉频率互异）、`BadSupFloorDup`（去掉 `NodupMask` 的地板）、
  `BadNoSmallDup`（去掉 `NodupMask` 的「不能处处小」）——三者都以 `[(m,1),(m,−1)]` 为反例。

### 4.5 `signed_sieve_cert` — 双槽带符号标记除数筛（Wave 9C）

* `SignedSieve/Sum.lean`：有限整数和 `sumMap` 的代数规则（加 / 减 / 常数因子 / append / reverse / map /
  双重和交换 / 区间反射 `m ↦ n−m` / 单点指示子）与核心恒等式 `(a−2b)(c−2d) = ac − 2(ad+bc) + 4bd`。
* `SignedSieve/Defs.lean`：标记表（Möbius / Liouville / GPY-1 / GPY-2 / 无符号孪生 / **机器定义的二进制
  GPY** `μ(d)·Nat.log 2 (8^1024/d^1024)`）、`slot`、`two`、`rho`、`Aint`、`Eint`、M1′ 翻转；
  **构造性引理**（对一切 `n`、一切无重复翻转表）：`slot_flip`、`two_flip`、`flip_energy`、`flipLam_natAbs`。
* `SignedSieve/Identity.lean`（T1）：`pair_count`（逐对格点余项）、`two_slot_expansion`（双重和展开）、
  `two_slot_identity_{mobius,liouville,gpy1,dyadic}`（`1 ≤ n ≤ 48`）、`Aint_periodic` / `Eint_periodic`、
  `two_slot_negative`（`W(16) = −2`、`W(22) = −1`、`W(46) = −3`；48 个值中 17 个为负）。
* `SignedSieve/Price.lean`（T2）：核内重算平衡 `Ω=2` 带（8 个乘积），6 个标记的 ℓ² 价格全部
  `> σ₂* = 357500000/14515587609`、`> 23·σ₂*`、`> 575/1000`；带符号价格符号；Ω=3 价格也为负（TRAP）。
* `SignedSieve/M1Prime.lean`（T3）：`W(22) = −1 → W*(22) = 19`；GPY-1 偶数窗口 `Σ shift·100 < 85·Σ W`
  （均方隐形）而 `n = 16` 处 `W* − W > 2·W`（逐点过冲）、逐点/L² `> 2.38`；构造性 `two_flip` 的实例。
* `SignedSieve/Cert.lean`：标记表 = 从零计算的 `mu` / `(−1)^Ω`、无符号孪生 = `|GPY-1|`、二进制 GPY 表
  = 其整数定义、`L = lcm(1..8)`、素性检验。
* 负向测试：`BadSignedNonneg`（权逐点非负）、`BadPriceBelowSigma`（价格 `≤ σ₂*`）、`BadM1PrimeL2`
  （过冲被均方控制）、`BadIdentityAtZero`（`n = 0`）、`BadMarkerTampered`（篡改标记表）。
* 复现：`LEAN_NUM_THREADS=4 lake build`（19 jobs ≈ 92 s）；`python -I tools/emit_markers.py --check`。

## 5. `cel_swar` 压测：P = 65536（含完备性内核复核）

**结果：通过。** 完整证书 `Stress/Cert65536.lean`（18,794 字节：65,536 位素数掩码 + 54 个小素数
+ 14 个二进胞腔 + 两条包络）由单个 `lean` 进程（Lean 4.36.0，`LEAN_NUM_THREADS=4`）在
**99.2 s** 内核复核通过；峰值工作集 **28.5 MB**、提交量 17.3 MB（朴素 `List.contains` 基线在
P = 4096 上 900 s 未完、RSS 6.5–7.6 GB）。复核内容：

* `checks : checkAll mask small 65536 = true`（`by decide`）——其中 `checkAllMarked` 就是**完备性**：
  每个未标记的 `n < P` 都被某个 `q ∈ small` 的倍数掩码覆盖；
* `primes_exact : ∀ n < 65536, mask.testBit n = true ↔ PrimeN n`（`sieve_sound checks`）；
* 5 条 CEL 包络定理（`recip_ge_envLo` / `recip_le_envHi` / `join_upper` / `meet_lower` / `count_cell_0`）；
* **公理足迹**（`--axioms` 追加 `#print axioms` 后重跑，110.9 s）：`primes_exact` 仅
  `[propext, Classical.choice, Quot.sound]`，其余 6 条仅 `[propext]`；
* **同尺度负向测试**：把掩码第 `P−2` 位（偶数，必为合数）置 1 后，`checks` 被内核在 10.9 s 内拒绝
  （退出码 1，`Tactic decide proved that the proposition ... is false`）。

### 5.1 扩展曲线（每个数字都是一次独立 `lean` 进程的 wall time）

| P | π(P) | `small` | 完整证书 | 仅 `checks` | 单条包络定理 | 负向（应 exit 1） | 峰值工作集 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4,096 | 564 | 18 | 7.4 s | 5.1 s | 4.0 s | 2.8 s ✓ | 28.2 MB |
| 8,192 | 1,028 | 24 | 15.4 s | 7.4 s | 5.2 s | 3.0 s ✓ | 28.4 MB |
| 16,384 | 1,900 | 31 | 23.5 s | 23.3 s | 10.0 s | 3.6 s ✓ | 28.4 MB |
| 32,768 | 3,512 | 42 | 48.6 s | 31.5 s | 14.1 s | 5.7 s ✓ | 28.2 MB |
| **65,536** | **6,542** | **54** | **99.2 s** | **52.3 s** | **26.8 s** | **10.9 s ✓** | **28.5 MB** |

（`count0` 探针——只做一次 16 个数的位扫描——在所有 P 上都是 2.6–3.8 s，这就是每个进程的
固定开销：import + 反射 + 大十六进制字面量的 elaboration。）

### 5.2 精确扩展律与外推

* 最小二乘拟合（log–log）：完整证书 `wall ~ P^0.915`，`checks ~ P^0.879`，单条包络定理 `~ P^0.69`。
* 扣除固定开销（`count0` ≈ 2.6–3.8 s）后，`checks` 的净耗时是 2.5 → 49.7 s（P 增大 16 倍，净耗时
  增大 19.9 倍），即**近似线性** `≈ 0.8 ms × P`；包络定理净耗时 `≈ 0.36 ms × P`。
  这与位掩码复杂度 `O(P·log log P)` 次字并行位运算一致。
* 外推（线性）：P = 2²⁰（1,048,576）完整证书 ≈ 26 min，P = 2²⁴ ≈ 7 h；内存不随 P 增长
  （掩码在 P = 2²⁰ 时也只有 128 KB）。
* 与 Wave 3 的对比：Wave 3 朴素列表基线 P = 4096 时 900 s 未完（RSS 7 GB）；Wave 3 的 CEL 原型
  （列表 + 试除，**仅包络、不含完备性**）在 P = 65536 上测得 194.4 s，而本轮 `cel_swar` 的
  完整证书（含完备性）99.2 s、单条包络定理 26.8 s。SWAR 相对朴素基线在 P = 4096 上已 > 120×。

### 5.3 压测中发现并修正的问题

* `emit_cert.py --tamper composite` 置位的是 `P−1`，而 `P−1` 是**奇数**——在 P = 8192 时
  `8191 = 2¹³−1` 是梅森素数，于是「篡改」后的证书其实是诚实证书，内核正确地接受了它（exit 0）。
  压测脚本因此改为置位 `P−2`（偶数，对一切 P ≥ 6 必为合数）；已交付的
  `Negative/BadComposite.lean` 用的是 P = 4096（4095 = 3²·5·7·13，合数），不受影响。
* 负向探针最初因命名空间闭合名不一致（`end CelSwar.ProbeBad8192` vs `namespace CelSwar.Probe8192`）
  而以「语法错误」退出 1——退出码对但理由错。已修正为按探针命名空间闭合，并要求输出必须含
  `is false`（`verify_all.py` 的 `[neg]` 同样检查这一点）。

复现：

```powershell
cd D:\hajimi\research_hub\lean_tools
python -I stress_cel_swar.py --Ps 4096,8192,16384,32768,65536 --axioms      # 约 8 分钟
python -I stress_cel_swar.py --Ps 65536 --skip-full --components neg_composite   # 只重跑负向
```

记录：`cel_swar/Stress/stress_results.json`（全部记录）、`stress_log.txt`（逐次追加的表格）、
`Cert{4096,8192,16384,32768,65536}.lean`（各尺度的完整证书）、`cel_swar_stress_scaling.png`（曲线图）。

## 6. `parity_auditor.py` 与 `parity_nogo/certs/` 的关系

`research_hub/tools/parity_auditor.py`（1,280 行，纯标准库，精确有理数）是 FSS（有限单纯形筛）
与 CEL（可判定包络格）的融合仪器：给定任意切换筛架构的参数，它用**有理包围**重建有限格模型、
用 Bland 两阶段单纯形解精确有理 LP 并抽取**对偶证书**、报告奇偶预算 `σ₂*` 与缺口倍数，并可发射
零 Mathlib 的 Lean `decide` 证书。`parity_nogo/certs/` 下的 8 份证书就是它为内置算例发射的结果；
`verify_all.py` 的 `[emit]` 步骤保证**当前审计仪重新发射的证书与仓库中的证书逐字节一致**，
`[cert]` 步骤保证 8 份证书仍被内核接受。

```powershell
cd D:\hajimi\research_hub
python -I tools/parity_auditor.py --list
python -I tools/parity_auditor.py --all
python -I tools/parity_auditor.py --case visio_vanitas_k2 --emit-lean out.lean --lean-check --lean-project lean_tools/parity_nogo
python -I tools/parity_auditor.py --name adhoc --xz 1/11 --xy 1/3 --A0 9986/10000 --err 79/10000 --calib k2_east --sigma2 auto
```

## 7. 目录结构

```
lean_tools/
├── README.md                 本文件
├── verify_all.py             一键回归（纯标准库）
├── verify_baseline.json      回归基线（定理条数/名字哈希、审计仪关键数值）
├── verify_log.txt            最近一次回归的完整记录
├── verify_report.json        最近一次回归的机器可读结果
├── stress_cel_swar.py        cel_swar 压测与扩展曲线
├── parity_nogo/              Wave 4B  Lean 库 + certs/（8 份 LP 证书）+ Negative/
├── fejer3_bridge/            Wave 5B  Lean 库 + Negative/
├── cel_swar/                 Wave 6A  Lean 库 + Negative/ + tools/ + Stress/（压测证书与记录）
├── clpf_floor/               Wave 6C  Lean 库 + Negative/
└── signed_sieve_cert/        Wave 9C  Lean 库 + Negative/ + tools/（标记表来源与 Python 复算）
```

## 8. 工程红线（Windows）

* `LEAN_NUM_THREADS=4`：默认按逻辑核并发会因内存/提交量耗尽在 import 阶段报
  `failed to read file .olean`（大 Mathlib 工程尤其如此）。
* 子进程一律 `shell=False` 直接调 `lake.exe` / `lean.exe`：否则超时 kill 只会杀掉 `cmd.exe`，
  孙子进程继续占着管道，`communicate()` 永远不返回。
* 大型 Mathlib 工程放短路径（`MAX_PATH`），依赖用 `depth=1` 预置；本目录四套库零依赖，无此问题。
* 复核无 `.gitattributes` 的仓库时用 `git show HEAD:<path>` 取 LF blob，否则 `core.autocrlf=true`
  会造成 sha256 / `curl` 假失败。

## 9. 已知限制

* 五套库都是**有限/离散模型**上的精确陈述：它们证明的是「某个有限组合恒等式 / 某个有理不等式 /
  某个具体筛锥的 No-Go」，不是任何关于全体偶数的解析命题。连续版本（例如 CLPF 的
  `mean|D|² = 2Σ|c_j|²`）只以「连续类比」的形式出现在文档中。
* `parity_auditor.py` 的解析链（从论文参数到有限格模型）**未形式化**：Lean 侧只核验
  「给定 LP 数据与见证，最优值恰为 φ，且奇偶不等式成立」。
* `signed_sieve_cert` 的 GPY-1 / GPY-2 标记表由 `tools/signed_divisor_sieve_lab.py` 发射（含 `log`，
  核内无法复算）；`Cert.lean` 只核验其符号模式与无符号孪生关系，另给一个**完全机器定义**的二进制
  GPY 标记 `lamD` 作为可核验替代。
* `cel_swar` 的包络尾项使用 Rosser–Schoenfeld 型 Mertens 上界，发射时以 `decimal` 向外取整；
  它是**数值上严谨**的上界，但其解析证明在文献中，不在本库内。
