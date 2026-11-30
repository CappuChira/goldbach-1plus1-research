# Wave 12A — `goldbach-proofs#6782`（`lean/Migrated/`）四级测绘审计 & Visio `fix/k2-statement-m-gt-1` / PR `#20` / `#21` 核验

- 审计日期：2026-11-30（Wave 12A，job_71c3b750_att_1）
- 审计方式：**只读**。临时克隆 `C:\temp\w12a_gp`（`--filter=blob:none`，检出 `ab4ce21b`）、`C:\temp\w12a_visio`（检出 `08193098`）、`C:\temp\w12a_gp2` / `C:\temp\w12a_visio2`（子代理）。**未触碰** `D:\hajimi\buchstab-switching`、`goldbach-work*`、`our-proof-work`。
- 脚本（可复跑）：`workspaces/job_71c3b750/job_71c3b750_att_1/work/scripts/{scan_migrated.py,scan_hits.py,match_visio_snapshot.py,import_closure.py,pdf_text.py}`；扫描原始结果 `work/scripts/{scan_migrated.json,src_hits.tsv}`；子代理报告 `work/subagent_reports/{visio_pr20_pr21.md,gp_recent_prs.md}`（副本在 `out/`）。
- **本报告未做任何 Lean 构建**（L2 一律标"未复现"）：`grh_show_term` 需 24 GB / 1–2 h@12 核，k2 需 ~60 GB 峰值，本机 15.3 GB RAM 不可行。所有"0 sorry / 3 公理"结论要么来自本次源码级扫描（静态），要么来自上游/快照内的日志（转述）。

---

## 0. 结论摘要（TL;DR）

1. **`lean/Migrated/` 是 PEqualNP 平台 worktree 的整树快照**：8 个互不依赖的 Lean 工程 + `Adapter/` 桥接层，31,011 个文件（29,073 个 `.lean`），885 MB；其中**工程源码 19,013 个 `.lean` / 2,901,466 行**，另有 10,060 个 `.lean` 是死重量 `abc/.lean-packages`（内含 100 处 `sorry`、271 处 `axiom`，但 4 个 abc 工程的 `lakefile.toml`/`lake-manifest.json` 全部走 git rev，**无任何工程引用它**）。
2. **工具链完全统一**：14 个工程 `lean-toolchain` + 9 个 vendored 全部 `leanprover/lean4:v4.36.0`；13 个工程 manifest 的 Mathlib 全部锁 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`（`subfish/docbuild` 无 mathlib 项）。
3. **全树禁用构造扫描（工程源码，剥离注释/字符串后）**：`axiom` 声明、`admit`、`native_decide`、`opaque`、`implemented_by`、`extern`、`debug.skipKernelTC`、`maxHeartbeats 0` **全树 0 处**；`sorry` 共 33 处，全部落在 5 个 `Challenge.lean` / comparator 挑战文件 + 1 个明示的"义务占位"文件（`abc/.../Prologue/Obligations/Constructors.lean`，仅被 `Audit.lean` 引用）。`subfish` 的 `sorryAx`/`ofReduceBool`/`trustCompiler` 21/20/11 处**全部是审计脚本里的"禁用名清单"**，`partial`/`unsafe` 只在 tactic/工具/研究脚本里。**没有任何一个被声称的定理带 `sorryAx`。**
4. **最重要的事实**：`lean/Migrated/lsernau/grh-lean/grh_show_term`（803 模块 / 480,103 行）是一个**声称无条件证明 GRH（及 RH）的 Lean 工程**——"The proof is Levent Alpöge's, with Claude"（README:5），唯一来源是 Alpöge 的一页公告 <https://alpo.ge/remark.pdf>（"I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis… Claude and I have also formalized the arguments without assumptions"）。`Adapter/GRH.lean` 正是用它把 `calr3/ternary-goldbach` 的 `PlattGRH` 与 RSBounds 的 `FiniteRH` 全部兑现，得到 `ternary_goldbach_of_grh`（仅剩 `BinaryGoldbachInput` 一个前提）。**该 GRH 声明未评审**（见 §1.6 的 L1–L4 判定与 §1.10-R1 的公开争议）。
5. **没有任何 1+1 或例外集幂节省的新结果**：`Migrated` 里的筛法/圆法内容是（a）Visio k2/k3/k4 的 Buchstab 切换（GRH 条件 1+2 / Ω≤3 / 1+4）、（b）subfish 的无条件陈氏 1+2（存在阈值）+ Li–Liu 1+1.9 + Wu 1+1.8938、（c）calr3 的 Helfgott 三元哥德巴赫、（d）lixiang90 的解析数论百科（全部经典结果）。`abc/` 是 IUT4/abc 方向（与哥德巴赫无关）。
6. **`Adapter` 层没有把 GRH 接到 1+2**：`Adapter/SmallEvenInputBinaryGoldbach.lean` 只把 k2 的 `SmallEvenPremise` 转成 calr3 的 `BinaryGoldbachInput`；其 import 闭包只有 2 个本地模块（`SmallEven` + `Core.MultiplicativeOmega`），**不经过 `BuchstabSwitchingK2.Main`**，因此与 `0 < m` / `1 < m` 之争完全绝缘。
7. **`lean/Migrated/Visio-Vanitas/buchstab-switching` 逐字节等于上游 `feat/k2-pure-grh-v436` 分支尖端 `e30b263c`（2026-11-29），不是 `main`**：7,305 个树条目（path, mode, blob sha）全等；`k2/Challenge.lean:49` 是 `0 < m`。⇒ 合同问题成立：**Migrated 锁在 `08193098` 之前的旧 `0 < m` 版本**；且它比 `main@bf1bf3fa` 少 108 个文件的改动（含 PR #13 的复现报告、`CHECKSUMS.*`、以及 k3 的一批修补）。
8. **Visio `fix/k2-statement-m-gt-1`（`08193098`）的 `1 < m` 在主路径上真正闭合**，四段各有独立闭合机制（§2.2），**未引入任何新的数学假设**，唯一新增的是数值侧条件 `hδX : 1 < δ * X_LS`（δ=1/50, X_LS=10^k, k≥2，由新增引理 `one_lt_fiftieth_mul_pow10` 兑现）。旧 `0 < m` **没有**被当作捷径：细格/粗格/尾段三处的 `m ≥ 2` 之前就已隐含在见证结构里，只有尾段需要一条新论证（核在 `(1-δ,1]` 上消失 ⇒ `p = N-1` 权重为 0 ⇒ 与 `0 < w p` 矛盾）。
9. **但 `08193098` 没有 CI、也没有完成全量构建**：commit message 自述 "Full build in progress"；GitHub check-runs `total_count = 0`。其余 25 处 `0 < m` 仍在树里（`Main.lean` 的 `AllEvenPrimePlusAlmostPrimeWeak` + 旧前提参数化归约 + `PureGRHShowcaseK2` 里 14 条**非主路径**的展示射线）。⇒ 语义迁移影响面见 §2.6。
10. **PR #20 的 `indep-verifier` 只验证一个有限窗口上的浮点不等式**（`189 ≤ log N ≤ 4600`，910 格，`net = budget − main − rem − endpoint > 0`），不读对方任何证书文件，"net>0 ⟹ 1+2"的归约**不在仓内**（`switched.py:3` 指向不存在的 `README_indep.md`）；子代理实跑 2 格复现到 1e-11 相对误差，并实测出一处 `harm.py:41` 的"区间"在 float64-`longdouble` 平台上**不是真正的界**（真值低于返回区间下端 3.53×pad）。**PR #20 合并会打破仓内 `CHECKSUMS.md5`（`paper/k2/main.pdf` md5 `356c5025…` → `9d65dfd9…`）**，且新摘要**删掉了 `m > 0` 子句**（比定理 1.1 和两个 Lean 谓词都弱）。
11. **PR #21 是一份诚实且高质量的独立复现**（Rocky 8.10 / EPYC 9654×2 共享机，`ea6997f5cf`，`lake build Challenge BuchstabSwitchingK2` exit 0 / 21,731 jobs / 5 h 18 m，AxiomsCheck 250 条输出仅 1 条 `sorryAx`=挑战占位，`leanchecker` exit 0），但它（与 #17/#18 一样）引用的是**旧 `0 < m`**，且当前 `mergeable_state: dirty`（分支父提交是 `ea6997f5` 而非 `main`，冲突在 `k2/reproduction-reports/README.md`）。
12. **goldbach-proofs 近期 21 个未审计 PR 全部 0 禁用构造、全部不依赖 `FrontierNoSiegelZero`**；可迁移候选排序：`#6678`（Mertens 型乘积窗口 + 素数调和和渐近，**MIGRATE**）> `#6695`（维数 2 筛权 `∏2/(p−2)` 的 `(log z)^{2−η}` 下界 + 精确一二阶矩，MAYBE→MIGRATE 矩层）> `#6766`（三条通用正交性引理）> `#6677`（只取恒等式，RH 界是死路）。**`#6798`（合同点名）与其孪生 `#6784` 无条件但只有 `linarith` 级参数代数，迁移价值为 0**；`#6795` 声称"三条命题均已有完整 Lean 4 证明"但所指三个 `.lean` 文件在 PR head 与 `origin/main` **都不存在**（红旗）。

---

## 1. 核心目标 A：`CGandGameEngineLearner/goldbach-proofs#6782`（`ab4ce21b`）

### 1.1 PR 元数据（GitHub API 实取）

| 字段 | 值 |
|---|---|
| PR | `#6782`，**已合并**（`merged_at = 2026-11-30T07:36:25Z`） |
| 标题 | Migrated 适配快照：GRH 完成，筛法/圆法工具库就绪（仅 lean/Migrated + CI 归档适配） |
| 作者 / 分支 | `NanachiKyubey`（Ember Edison），`NanachiKyubey:YesGRHNow` → `main` |
| 规模 | 3 commits，**+8,439,024 / −6**，**31,017 个文件** |
| merge commit | `ab4ce21b048a4f15297ad0cc9ea93aa048d09c6b`（本报告的测绘基准） |
| 自述内容 | `lean/Migrated/**`（31,011 文件，与快照提交 `e0078bd` 逐字节相同）+ 6 个 CI 文件（归档超时 80 s→600 s、120 s→600 s；准备好的归档不再含 `lean/Migrated`，1.18 GB → 280 MB） |
| 自述验证 | Legacy namespace guard 通过；Jenkins `catalogue PR` / `website PR` 在 head `89844a8` 通过；`Lean advisory` **按预期拒绝**（非单文件证明 PR） |
| 自述未做 | "让权威判题接受引用 `Migrated` 的证明：需要把 `grh_show_term` 接入锁定包并给隔离流水线提供预编译缓存；**生产 GRH 核验目前仍关闭**" |

### 1.2 `lean/Migrated/` 目录构成（实测）

顶层 7 个子目录 + `编译报告.md`（17,875 B）。工程源码（`.lean`，已排除 vendored）统计：

| 子项目 | `.lean` 文件 | 行数 | 性质 |
|---|---:|---:|---|
| `Adapter/` | 2 | 135 | 桥接层（`GRH.lean`、`SmallEvenInputBinaryGoldbach.lean`） |
| `Visio-Vanitas/buchstab-switching/` | 7,138 | 666,108 | k2 6,961/607,031；k3 165/58,242；k4 12/835；`shared/`、`paper/` 无 `.lean` |
| `abc/LANA-Project/` | 101 | 25,883 | `formal-schemes` 21/4,026；`iut4-sec1` 12/2,015；`tate-curves-theta` 68/19,842（IUT4 §1 / 形式概形 / Tate 曲线） |
| `abc/NanachiKyubey/KirtiJoshi-abc/` | 1,269 | 165,985 | `ArithmeticTeichmullerSpaces`（算术 Teichmüller 空间） |
| `calr3/ternary-goldbach/` | 459 | 110,780 | Helfgott 三元哥德巴赫 + RSBounds 依赖 |
| `lixiang90/AnalyticNumberTheory-Lean/` | 1,118 | 237,344 | 解析数论库 + Verso 百科（10 个主题域） |
| `lsernau/grh-lean/` | 1,600 | 599,364 | `grh_show_term` 805/480,103；`grh-compact_show_term` 795/119,261 |
| `subfish-zhou/goldbach-lean/` | 7,326 | 1,095,867 | `MathlibNt` 1,743/220,024（陈氏 1+2 + Li–Liu 1+1.9）；`research/` 5,515/853,085（含 `wu2008` 1+1.8938 与 `history/` 快照）；`PrimeNumberTheoremAnd` 18/13,484；`AnalyticNumberTheory` 33/7,969；`Goldbach` 7/634 |
| **合计（工程源码）** | **19,013** | **2,901,466** | |
| `abc/.lean-packages/`（vendored，无工程引用） | 10,060 | — | Mathlib/Batteries/Aesop/Qq/… 的整包副本 |
| **合计（全部 `.lean`）** | **29,073** | — | 另有 1,938 个非 `.lean` 文件（618 json、369 log、261 py、212 md、…） |

工作树体积 `lean/Migrated` 885 MB。

### 1.3 Lean 版本与锁定 Mathlib（实测）

- **23 个 `lean-toolchain` 全部 `leanprover/lean4:v4.36.0`**（14 个工程 + 9 个 vendored；`编译报告.md` §3.1 说"15 个（含顶层 `lean/lean-toolchain`）"，与实测一致：Migrated 内 14 个 + 仓顶层 1 个）。
- **13 个工程 `lake-manifest.json` 的 mathlib 全部是 git rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`**（第 14 个 `subfish-zhou/goldbach-lean/docbuild` 无 mathlib 项）。vendored `.lean-packages` 内的 manifest 不计。
- `packagesDir` 布局：`Adapter` 与 `grh_show_term` 指向 `../../(.lake)/packages`（**即主仓 `lean/.lake/packages`，不在快照内**）；其余工程是各自的 `.lake/packages`；`goldbach-lean/research/wu2008` 指向 `../../.lake/packages`。
- `Adapter/lakefile.toml` 的 5 个 `[[require]]`：`mathlib`(rev) + 4 个 path 依赖 `GRH`(`../lsernau/grh-lean/grh_show_term`)、`TernaryGoldbach`(`../calr3/ternary-goldbach`)、`RSBounds`(`../calr3/ternary-goldbach/.lake/packages/RSBounds`)、`BuchstabSwitchingK2`(`../Visio-Vanitas/buchstab-switching/k2`)；`maxHeartbeats = 4000000`。
- ⚠️ **`RSBounds` 依赖路径落在 `calr3/ternary-goldbach/.lake/packages/` 下**——`.lake` 是构建产物目录且被 gitignore，所以**按当前快照内容 `Adapter` 无法直接 `lake build`**（需先在 `calr3` 侧 `lake update` 拉回 RSBounds `82d7a55`）。`编译报告.md` §3.1 说"依赖包统一走已构建好的共享包目录（`.lake/packages` 符号链接到 `lean/.lake/packages`，mathlib 8731 个 olean）"，即迁移环境里这些目录是**外部准备好的**，不在 PR 里。

### 1.4 到底导入了哪些筛法 / 圆法 / GRH 适应代码（映射）

| 能力 | 快照内的载体 | 入口定理 / 模块 | 条件 |
|---|---|---|---|
| **GRH（无条件声称）** | `lsernau/grh-lean/grh_show_term`（803 模块闭包） | `src/Main.lean`：`riemannHypothesis`、`riemannZeta_eq_zero_re`、`LFunction_ne_zero_of_half_lt_re`、`LFunction_eq_zero_re`、`LFunction_eq_zero_re_of_isPrimitive` | 自称仅 3 标准公理；**未评审** |
| GRH（紧凑版） | `lsernau/grh-lean/grh-compact_show_term`（795 文件，**无 `lakefile.toml`/`lean-toolchain`/`lake-manifest.json`**） | `GRHCompact/Statements.lean` + `GRHCompact.lean` | **740/795 已编，4 个报错模块**（`New/Columns/LocalStatement.lean`、`New/Exchange/RealPair.lean`、`New/Filling/FillingData.lean`、`New/Patching/OnePrimeTie.lean`），其余 55 个是其下游 |
| **GRH → 有限高度验证（适配）** | `Adapter/GRH.lean` | `plattGRH_of_grh`、`finiteRH_of_grh`、`finiteRH_rs75`（高度 `1894438.5122`） | 由上表 GRH 推出 |
| **圆法（三元哥德巴赫）** | `calr3/ternary-goldbach`（+ RSBounds 2439 模块） | `TernaryGoldbach.ternary_goldbach_large_of_hypotheses (hGRH : PlattGRH) : TernaryGoldbachFrom (10^27)`；`ternary_goldbach_of_hypotheses (hGRH) (hBG : BinaryGoldbachInput) : Statement`；Adapter 侧 `ternary_goldbach_of_grh (hBG)` | 大范围仅需 GRH；全范围另需 `BinaryGoldbachInput`（4·10¹⁸ 计算） |
| **筛法（切换，GRH 条件 1+2）** | `Visio-Vanitas/buchstab-switching/k2` | `chen_above_4e18_pure_grh`、`all_even_one_plus_two_pure_grh` | `DirichletLNonvanishingRightOfHalf` + `SmallEvenPremise`；**`0 < m`（旧版）** |
| 筛法（Ω≤3 全偶证书） | 同仓 `k3` | 条件 1+3 | 见 `k3/comparator/ChallengeK3Reduction.lean`（4 处 `sorry` 为挑战占位） |
| 筛法（1+4） | 同仓 `k4/lean/AllEvenOnePlusFour` | `all_even_one_plus_four_of_conditionalInputs`；`Challenge.lean` 谓词同样是 `0 < m`（且 docstring 自述 "η = 1 needs no exclusion"） | GRH 条件 |
| **筛法（无条件陈氏 1+2）** | `subfish-zhou/goldbach-lean`（`MathlibNt`） | `Goldbach.chen_theorem : ChenTheorem`（存在阈值）；`representation_lower_bound`（0.67·𝔖·N/log²N） | **无条件**（Wave 2 已本地 L2 构建过上游版本） |
| 筛法（1+1.9 / 1+1.8938） | 同上 `MathlibNt.SieveTheory` / `research/wu2008` | `Goldbach.one_plus_one_nine`（Li–Liu，`r^10 ≤ q^9`）；wu2008 1+1.8938 | 无条件（声称）；Wave 4C 已测过 1+1.9 链的物理构建上限 |
| 筛法/圆法百科 | `lixiang90/AnalyticNumberTheory-Lean` | `SieveMethods/`（Rosser/Selberg/Brun/Kuhn/大筛）、`AdditiveNumberTheory/`（圆法恒等式、奇异级数、Vinogradov 三素数、二素数例外集 `O_A(N/log^A N)`）、`PrimeDistribution/`（BV、PNT-VK、Linnik） | 全部经典、无 `Premise` 结构、0 禁用构造 |
| **与哥德巴赫无关** | `abc/LANA-Project/*`、`abc/NanachiKyubey/KirtiJoshi-abc` | IUT4 §1（Mochizuki）、形式概形、Tate 曲线、算术 Teichmüller 空间 | 10 个 comparator 目标中 5 个已有工程证明 |

### 1.5 禁用构造全树扫描（方法与结果）

**方法**（`scripts/scan_migrated.py` + `scripts/scan_hits.py`）：遍历全部 29,073 个 `.lean`；对每个文件用状态机剥离嵌套块注释 `/- -/`、行注释 `--` 与字符串字面量，然后对 14 类 token 做正则匹配（`axiom`/`opaque`/`extern`/`partial` 只认**声明位置**，避免把 `#print axioms`、`Lean.ofReduceBool` 之类的使用误判）。vendored 树（`.lake`、`.lean-packages`、`vendor`、`packages`、`build`、`.cache`）单独计数。运行 7 分 21 秒，0 读错误；symlink 0 个（上游报告提到的 `abc/LANA-Project/` 9 个符号链接在 Windows 检出后是普通文件）。

**结果（工程源码，注释/字符串已剥离）**：

| token | 命中 | 位置与判定 |
|---|---:|---|
| `axiom` 声明 / `admit` / `native_decide` / `opaque` / `implemented_by` / `extern` / `debug.skipKernelTC` / `maxHeartbeats 0` | **0 / 0 / 0 / 0 / 0 / 0 / 0 / 0** | 全树干净 |
| `sorry` | 33 | 见下表，**全部是挑战占位或明示义务占位** |
| `sorryAx` | 21 | 全部是 `subfish` 审计脚本里的**禁用名清单**（如 `MathlibNt/SieveTheory/LiLiuGoldbachFinalCoefficientsReachability.lean:32` `if n == \`sorryAx \|\| n == \`Lean.ofReduceBool …`）或 `research/wu2008/history/*` 快照里的同类清单 |
| `ofReduceBool` / `trustCompiler` | 20 / 11 | 同上，**仅作为被检查的禁用名出现**，无任何 `native_decide` 使用 |
| `partial` 声明 | 9 | 全在 tactic/工具：`MathlibNt/Tactic/{ElementaryDeriv,PolynomialDeriv}.lean`、`PrimeNumberTheoremAnd/Tactic/{AdditiveCombination,LinearCombinationPrime}.lean`、`research/chen-audit/TypeCensus.lean`、`tools/proofopt/{Extract,SourceSpan}.lean`（及其 `research/wu2008` 镜像） |
| `unsafe` | 14 | 全在 `research/chen-audit/TypeCensus.lean`、`tools/ProjectStructure.lean`、`tools/proofopt/{Compare,Extract}.lean`（IO/反射工具） |

**33 处 `sorry` 的逐条归属**：

| 位置 | 数量 | 性质 |
|---|---:|---|
| `Visio-Vanitas/.../k2/Challenge.lean:59` | 1 | 挑战声明（约定） |
| `Visio-Vanitas/.../k2/comparator/ChallengeK2Reduction.lean:164,171,178,184` | 4 | comparator 挑战侧 |
| `Visio-Vanitas/.../k3/comparator/ChallengeK3Reduction.lean:81,95,101,108` | 4 | comparator 挑战侧 |
| `Visio-Vanitas/.../k4/lean/AllEvenOnePlusFour/Challenge.lean:62` + `comparator/ChallengeReduction.lean:58,62` | 3 | 挑战侧 |
| `abc/LANA-Project/iut4-sec1/Comparator/Challenge.lean:27…133` | 10 | IUT4 §1 的 10 个 comparator 目标（其中 5 个有工程证明） |
| `abc/NanachiKyubey/KirtiJoshi-abc/ArithmeticTeichmullerSpaces/ArithmeticTeichmullerSpaces/Prologue/Obligations/Constructors.lean:12,19,27,34` | 4 | **不是 Challenge 文件**：`build_adelicThetaLink` 等 4 条"conditional interface; construction remains an Act2 obligation"，**只被 `Prologue/Obligations/Audit.lean` 引用**（义务清单，不是任何定理的前提） |
| `calr3/ternary-goldbach/Challenge.lean:68,73` | 2 | 挑战声明 |
| `lsernau/grh-lean/grh_show_term/Challenge.lean:8,11,14,17,20` | 5 | 挑战声明（`编译报告.md` §4.2 说"文本里 6 处 sorry 全部在 Challenge.lean"——第 6 处是 docstring 里的词（`Challenge.lean:3`），**代码级实为 5 处**，报告口径是"文本计数"，无矛盾） |

**vendored 树（`abc/.lean-packages`，10,060 个 `.lean`）**：`sorry` 100、`axiom` 声明 271、`native_decide` 19、`opaque` 43、`implemented_by` 21、`partial` 445、`unsafe` 295（按包粗分：mathlib 136 / batteries 18 / aesop 9 / LeanSearchClient 6 / importGraph 4 / Qq 1）。**这些不是工程代码**——4 个 abc 工程的 `lakefile.toml` 都 `require mathlib git … rev fc4f59e5…` 且 `packagesDir = .lake/packages`，无一处引用 `.lean-packages`（`编译报告.md` §2.4/§5.2 也说"现已无任何工程引用"）。结论：快照里有 ~300 MB 死重量，且**任何按目录粗扫 `sorry` 的审计都会得到假阳性**。

### 1.6 各子项目"证明了什么"与四级判定

| 子项目 | 主结论（原文签名） | L1 命题保真 | L2 独立构建 | L3 独立 comparator | L4 多内核 | 备注 |
|---|---|---|---|---|---|---|
| `lsernau/grh_show_term` | `theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf`（`src/Main.lean:13`）等 5 条 | ✅ 陈述只用 Mathlib 词汇（`src/Statements.lean` 仅 `import Mathlib`），与 `k2/Challenge.lean` 逐字一致 | **未复现**；`编译报告.md` §4.1 称 803/803 `lake build` exit 0（19855 jobs）；README（上游）称需 v4.35.0 / Mathlib `56a0058` / 24 GB / 1–2 h@12 核 | 上游 README 称 Comparator **v4.35.0** 通过（`comparator.json` 开了 `enable_nanoda`）；**迁移到 4.36.0 后未重跑** | 上游 README 称 `leanexport` 导出被 **nanoda / con-leche / con-ron** 接受；迁移后未重跑 | 闭包实测 **803 个本地模块**（`Main` 的 import 闭包），与报告一致；`Challenge.lean` 不在闭包内 |
| `lsernau/grh-compact_show_term` | 同上 5 条（`GRHCompact/Statements.lean`） | ✅ | ❌ **740/795**（4 个报错模块 + 55 个下游未编） | 未跑 | 未跑 | **无 `lakefile.toml` / `lean-toolchain` / `lake-manifest.json`**，快照内不可直接构建 |
| `calr3/ternary-goldbach` | `ternary_goldbach_of_hypotheses (hGRH : PlattGRH) (hBG : BinaryGoldbachInput) : Statement`（`TernaryGoldbach/MainTheorems.lean:28`） | ✅（Helfgott 2013 的忠实形式化；`HYPOTHESES.md` Finding 5 指出 Ramaré (3.9) 为假并绕开） | 未复现（需 30 GB 磁盘 / 16–32 GB 内存 / "a day or more"） | ❌ **自述未过 Comparator**（`MainTheorems.lean:8-10`："The current statements have not been through Comparator"） | 未跑 | 闭包实测 419 个本地模块（+ RSBounds/Mathlib） |
| `Adapter` | `plattGRH_of_grh`、`finiteRH_of_grh`、`finiteRH_rs75`、`ternary_goldbach_large_of_grh`、`ternary_goldbach_of_grh`、`binaryGoldbachInput_of_k2SmallEven(_Le)` | ✅ 见 §1.7 逐行核对 | ❌ **无任何构建证据**（PR 自述 Jenkins `Lean advisory` "按预期拒绝"） | — | — | 依赖 `calr3/.lake/packages/RSBounds`（不在快照内） |
| `Visio-Vanitas` k2 | `chen_above_4e18_pure_grh`、`all_even_one_plus_two_pure_grh`（**`0 < m` 版**） | ✅ 与 `Challenge.lean` `Iff.rfl` 对齐（`AxiomsCheckK2.lean:23`） | 快照内 `verification/v2/` 有 `leanchecker.log`（`replaying BuchstabSwitchingK2.AllEvenOnePlusTwo … status=0`）与 `AxiomsCheckK2.log`（149 条 `depends on axioms`，其中 125 条三公理、1 条 `sorryAx`=挑战占位）；本次未复现 | `comparator/` 存在但日志未在快照内 | `export.json`（lean4export 3.1.0，5.67 GB，`all_even_one_plus_two_pure_grh`）；`quick_verify.log` 4/4 PASS | **`stats.json` 自述 `axiom_lists_checked: 247`，而 `AxiomsCheckK2.log` 有 265 条 `depends on axioms`、PR #17/#18 报 265、PR #21 报 250、子代理在源码里数到 268 条 `#print axioms`** —— 四个数字互不相同（§3.3） |
| `Visio-Vanitas` k3 / k4 | 条件 1+3 / 1+4 | ✅ | 快照内无 k3/k4 验证日志（只有 k4 的 ladder/replay 数据日志） | comparator 挑战文件在 | — | k4 `Challenge.lean` 同样是 `0 < m` |
| `subfish-zhou/goldbach-lean` | `Goldbach.chen_theorem : ∃ N₀, ∀ N ≥ N₀, Even N → ∃ p q, p.Prime ∧ (q.Prime ∨ ∃ r s, r.Prime ∧ s.Prime ∧ q = r*s) ∧ N = p + q`（`Goldbach/Theorem.lean:15`） | ✅（字面陈述，不用项目自定义几乎素数谓词） | **快照自带** `build-port-round46.exit = 0` + 日志尾 "Build completed successfully (21880 jobs)"（v4.36.0 移植轮次 46；`build-v4.36.0.exit = 1` 是首轮） | — | 日志含 `FINAL_CONE_PASS Goldbach.one_plus_one_nine*`（锥审计） | Wave 2 已对上游 v1.0.0 陈氏链做过本地 L2；1+1.9 链的构建天花板见 Wave 4C |
| `lixiang90/AnalyticNumberTheory-Lean` | 10 个主题域的经典结果库（README 逐条列出） | ✅（README 与模块名一致） | 未复现（README 给出 `lake exe cache get && lake build`） | — | — | **0 `sorry`、0 `axiom`、0 `Premise` 结构**；结论全部是教科书/文献级（PNT-VK、Siegel–Walfisz、BV、Linnik、Kuhn 下界、Waring `G(k) ≤ 16k log k + 4k + 2`、二素数例外集 `O_A(N/log^A N)`）——**无 1+1、无例外集幂节省、无新筛法下界** |
| `abc/LANA-Project/iut4-sec1` | IUT4 §1 的 10 个目标（`Comparator/Challenge.lean`），5 个有工程证明 | ✅（README 明示"does **not** verify IUT"） | 未复现 | README 称 5 个目标已配置 comparator | — | 与哥德巴赫无关 |
| `abc/.../ArithmeticTeichmullerSpaces` | Joshi 的算术 Teichmüller 空间接口层 | ⚠️ 4 条"Act2 义务"用 `sorry` 占位（明示） | 未复现 | — | — | 与哥德巴赫无关 |

### 1.7 `Adapter/GRH.lean` 与 `Adapter/SmallEvenInputBinaryGoldbach.lean` 逐项核查

**`Adapter/GRH.lean`（72 行）**

- `plattGRH_of_grh`（:33-40）：`intro q inst χ hPrimitive; have onLine := @_root_.LFunction_eq_zero_re_of_isPrimitive q inst χ hPrimitive`，然后对 `PlattGRH` 的两个分支（奇 q ≤ 3·10⁵、偶 q ≤ 4·10⁵）都用 `onLine ρ hPos hBelow hZero`。**L1 核对**：`PlattGRH`（`calr3/Challenge.lean:52-57`）要求 `χ.LFunction ρ = 0 → 0 < ρ.re → ρ.re < 1 → |ρ.im| ≤ 高度 → ρ.re = 1/2`，而 `LFunction_eq_zero_re_of_isPrimitive` 正是 `∀ s, 0 < s.re → s.re < 1 → LFunction χ s = 0 → s.re = 1/2`——**高度条件 `|ρ.im| ≤ …` 被丢弃是合法的**（结论不依赖高度）。✅
- `finiteRH_of_grh (A : ℝ)`（:43-55）：`RSBounds.Goals.FiniteRH A` = `∀ ρ, ζ ρ = 0 → 0 < ρ.re → ρ.re < 1 → … → ρ.re = 1/2`；用 `riemannZeta_eq_zero_re` 并显式排除平凡零点（`s = -2(n+1)` 时 `re = -2(n+1) ≤ 0` 与 `0 < re` 矛盾，`linarith`）与极点 `s = 1`（`norm_num at h1`）。✅
- `finiteRH_rs75 : FiniteRH 1894438.5122`（:57）——即 RSBounds 实际需要的高度。✅
- `ternary_goldbach_large_of_grh : TernaryGoldbachFrom (10^27)`（:59-60）与 `ternary_goldbach_of_grh (hBG : BinaryGoldbachInput) : Statement`（:62-63）。**注意**：`BinaryGoldbachInput`（4·10¹⁸ 以下二元哥德巴赫）是 Oliveira e Silva–Herzog–Pardi 的**外部计算**，文件头 docstring 明说"is a computation and is **not** supplied here; it stays an explicit argument"（:26-27）。✅ 诚实。
- 文件尾 5 条 `#print axioms`（:67-71）。
- **风险**：`Adapter` 把"无条件 GRH"当作既成事实使用。若 §1.10-R1 的争议成立，`ternary_goldbach_of_grh` / `ternary_goldbach_large_of_grh` 随之失效（但这两个结论本身是 Helfgott 定理的已知形式化，文献层面不受影响）。

**`Adapter/SmallEvenInputBinaryGoldbach.lean`（63 行）**

- `binaryGoldbachInput_of_k2SmallEven (hSmall : BuchstabSwitchingK2.External.SmallEvenPremise) (hEnd : IsSumOfTwoPrimes (4 * 10 ^ 18)) : BinaryGoldbachInput`（:42-49）：k2 用严格上界 `N < finiteCutoff`（`finiteCutoff := 4 * 10 ^ 18`），calr3 用 `n ≤ N`，端点 `n = 4·10¹⁸` 因此**单独作为假设 `hEnd`**；`Nat.Prime p` 与 `p.Prime` defeq。✅ 逻辑正确，但**引入了一个人工假设 `hEnd`**（同一次已发表计算覆盖"not larger than 4·10¹⁸"，docstring 已说明）。
- `binaryGoldbachInput_of_k2SmallEvenLe`（:53-57）：端点无关版本，直接 `fun n hEven h4 hle ↦ hSmall n hEven h4 hle`。
- docstring 顺带确认 k2 自己在内核里证了 `[4, 200)`（`CitedPremises.smallEven_below_200`，无 `native_decide`），其余归约到 `SmallEvenRangePremise 200 finiteCutoff`。
- **import 闭包实测**：`BuchstabSwitchingK2.External.FiniteVerification.SmallEven` 的本地闭包 = **2 个模块**（它自己 + `BuchstabSwitchingK2.Core.MultiplicativeOmega`），**不含 `BuchstabSwitchingK2.Main`** ⇒ 与 `AllEvenPrimePlusAlmostPrime` 的 `0 < m`/`1 < m` 语义**完全无关**（这是本次审计的关键否证：Adapter 不会被谓词改名/改强影响）。

### 1.8 `lean/Migrated/Visio-Vanitas/` 版本鉴定（合同问题的直接回答）

**方法**（`scripts/match_visio_snapshot.py`）：取 `ab4ce21b` 下 `lean/Migrated/Visio-Vanitas/buchstab-switching` 的全部 7,305 个 `(path, mode, blob-sha)`，与上游 80 个 commit 的根树逐条比对（blob sha 与路径无关，可跨仓比较）。

**结果**：

| 上游 commit | 相同 | 不同 | 缺失 | 多出 | 说明 |
|---|---:|---:|---:|---:|---|
| **`e30b263c8fad`** | **7,305** | **0** | **0** | **0** | **逐字节全等**（2026-11-29 "Show the Chinese README by default and retain the English overview"） |
| `70421863bca3` | 7,303 | 1 | 1 | 0 | 上一 commit |
| `bf1bf3fa`（**main**） | 7,206 | 90 | 9 | 9 | 与快照差 108 个文件 |

- `e30b263c` 是 **`origin/feat/k2-pure-grh-v436` 的尖端**，**不是 `main` 的祖先**（`git merge-base --is-ancestor e30b263c origin/main` → NO）；`main@bf1bf3fa` 与快照的差包括 PR #13 的 `k2/reproduction-reports/CarinaNebula18131-2026-11-30.md`、`k2/verification/v2/CHECKSUMS.{md5,sha256}`、删除 `k2/comparator_output.txt`，以及 **k3 的一批 `.lean` 修补**（`k3/BuchstabSwitching/Sieve/*`、`k3/BuchstabSwitching/External/*` 等）。
- **`k2/Challenge.lean:49`**（快照）= `∀ N : ℕ, 4 ≤ N → Even N → ∃ p m : ℕ, p.Prime ∧ 0 < m ∧ N = p + m ∧ Ω m ≤ 2` ⇒ **确认锁定在 `08193098` 之前的旧 `0 < m` 版本**（`08193098` 的 `Challenge.lean:51` 是 `1 < m`，并新增 `AllEvenPrimePlusAlmostPrimeWeak`）。
- `k2/BuchstabSwitchingK2/AllEvenOnePlusTwo.lean:22-36`（快照）：`chen_above_4e18_pure_grh` 与 `all_even_one_plus_two_pure_grh` 都还是 `0 < m`。

### 1.9 与仓库 `Challenge.lean` / 主站命题签名的对照

- **goldbach-proofs 主仓（`lean/Migrated` 之外）没有 `Challenge.lean`**（`git ls-tree -r HEAD | grep -i challenge` 在 `':!lean/Migrated'` 下为空）。权威命题在 `lean/Conjectures/**`（`Goldbach`、`Cuts`、`TwinPrimes`、`QuadraticPrimes`、`JoshiAbc`、`LogRank`、`NoThreeInLine`、`SquarePacking`、`HashCollisionLab`）。
- 主仓里**唯一**提到 `AllEvenPrimePlusAlmostPrime` / `BuchstabSwitchingK2` 的非 Migrated 文件是两份研究检查点文本 `research/checkpoint/2026-11-26-one-plus-four/lean-axioms{,-a5c1fa9}.txt`（1+4 相关的公理列表存档），**不构成命题签名**。
- 主仓对 `Migrated` 的引用只有 2 处、都是 CI 侧（`deploy/jenkins/prepare-site-revision.sh:15,38,41` 排除 `lean/Migrated` 出归档；`deploy/jenkins/proof_git.py:33` 放宽 fetch 超时）。⇒ **`lean/Migrated` 目前是纯归档快照，不参与权威判题**（与 PR 自述一致）。
- **主站已有一条独立的 GRH 接入线**：`lean/lakefile.toml` 有 `[[lean_lib]] name = "GRHCompact" roots = ["ResearchSupport.GRHSource"]`（`--tstack=400000`、`maxHeartbeats 4000000`），`lean/ResearchSupport/GRHSource/**`（**795 个 `.lean`**）+ `lean/ResearchSupport/GRH.lean`（`import ResearchSupport.GRHSource.Main`）+ `lean/CheckerSuite/GRHConsumer.lean`（把 5 条定理打包成一个合取）。`lean/vendor/grh-compact/` 只有 4 个文档文件（README/ATTRIBUTION/LICENSE/NOTICE），**无 Lean 源码**——README 指向 `lsernau/grh-lean@72fead10`。
- ⚠️ **两份 grh-compact 副本内容不同**：`lean/ResearchSupport/GRHSource/*`（795 文件，上游原样、`import ResearchSupport.GRHSource.*`、~100 列换行）与 `lean/Migrated/lsernau/grh-lean/grh-compact_show_term/GRHCompact/*`（794 文件，`import GRHCompact.*`、**重新换行 + 4.36.0 移植**，逐文件 difflib 统计共 9,144 行差异，只有 3 个文件 0 差异；`ResearchSupport.GRHSource/Main.lean` 是树内独有）。⇒ **迁移后的紧凑版与主站锁定包内的紧凑版不是同一份字节**，任何"主站已核验 GRHCompact"的说法都不能自动延伸到 `Migrated` 里的那份，反之亦然。
- PR 自述"生产 GRH 核验目前仍关闭"，与上述结构一致（`GRHCompact` 不在 `defaultTargets`，只有任务在 `imports` 里列 `ResearchSupport.GRH` 时才会被编）。

### 1.10 发现的问题 / 不一致 / 风险（编号，供 DEAD_ENDS 引用）

- **12A-E1｜`lean/Migrated` 的头号事实：一份声称无条件证明 GRH 的 803 模块工程，且它是 `Adapter` 的唯一数学前提。**
  - 来源：`lsernau/grh-lean`（GitHub 创建于 2026-11-25，**单 commit** `72fead102f`，1,209 stars / 145 forks / 7 open issues），README:5 "The proof is Levent Alpöge's, with Claude"，:6 "The Lean text and the documents in this project were written by Claude (AI)"，:10 "a shorter rewriting of Levent Alpöge's Lean proof (see https://alpo.ge/remark.pdf)"。
  - `remark.pdf`（245,114 B，实取）全文只有 1 页公告："I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis… Claude and I have also formalized the arguments without assumptions… The argument is incredibly long at the moment, and while its formalization is finished and it is routine to produce a huge, unreadable document containing sufficient detail…"，脚注指向 `alpo.ge/lean.tar.gz.part01…part14`。
  - **L1** ✅（5 条陈述只用 Mathlib 词汇）；**L2** 未复现（上游称 v4.35.0 + Mathlib `56a0058` 下 1–2 h@12 核 / 24 GB；`编译报告.md` 称迁到 4.36.0+`fc4f59e5` 后 803/803 exit 0）；**L3** 上游称 Comparator v4.35.0 通过，**迁移后未重跑**；**L4** 上游称 nanoda / con-leche / con-ron 接受 `leanexport` 导出，**迁移后未重跑**。
  - **公开争议（未解决）**：`lsernau/grh-lean#4`（open，6 条评论）指控制造中"重命名变量以隐藏循环论证（`h = h` / `MAINHEIGHT`）"；有评论称该问题在 1700 万行的原始版本里经 `leanprover-community/riemann-hypothesis#466` 修复；**没有任何内核级反例**（Lean 内核确实以 3 标准公理接受），也**没有任何同行评审**。另有第三方"逆向形式化"页面 `nasqret.github.io/riemann-rev`。
  - **对我方的含义**：(i) 不得把"GRH 已被形式化证明"当作事实引用；(ii) 若该 GRH 被接受，Visio k2 的 1+2（≥4·10¹⁸）即成为无条件（只差把 `LFunction_ne_zero_of_half_lt_re` 喂给 `chen_above_4e18_pure_grh`——**接线本身是平凡的，但不在本 PR 内**）；(iii) 我方 Track A 的"GRH 总闸门"应继续按"未评审"处理。
- **12A-E2｜`grh-compact_show_term` 在快照里不可构建且只完成 740/795**：无 `lakefile.toml` / `lean-toolchain` / `lake-manifest.json`；4 个报错模块 + 55 个下游未编；README 引用 `CheckerSuite.GRHConsumer`（在主仓 `lean/CheckerSuite`，不在快照内）。
- **12A-E3｜`Adapter` 无任何构建证据**：`RSBounds` 依赖路径指向 `calr3/ternary-goldbach/.lake/packages/RSBounds`（gitignored 构建目录，不在快照内）；PR 自述 Jenkins `Lean advisory` "按预期拒绝"。⇒ `Adapter` 的 7 条定理**从未被任何 CI 或第三方构建过**（静态读码无 `sorry`/公理）。
- **12A-E4｜`Adapter` 的 `binaryGoldbachInput_of_k2SmallEven` 引入人工假设 `hEnd`**（端点 `n = 4·10¹⁸`），需同一次已发表计算覆盖 `≤`；`…_Le` 变体是端点无关的正确形式。
- **12A-E5｜快照里有一份 300 MB 级、含 100 处 `sorry` 的死重量 vendored 树** `abc/.lean-packages`（4 个 abc 工程均不引用）。任何对 `lean/Migrated` 的粗扫审计必须先剔除它，否则结论全错。
- **12A-E6｜`grh_show_term` 根目录有一个 0 字节的垃圾文件** `${f%.lean}.launch.log`（shell 变量未展开的产物，已被提交进快照）。
- **12A-E7｜k2 的"公理清单条数"在四处文档里是四个不同数字**：`verification/v2/stats.json` 247、`AxiomsCheckK2.log` 265 条 `depends on axioms`、PR #17/#18 报 265、PR #21 报 250、子代理在源码里数到 268 条活跃 `#print axioms`。数值本身无害（唯一 `sorryAx` 是挑战占位），但说明"247/250/265/268"都不是可复现口径。
- **12A-E8｜`Visio-Vanitas` 快照比 `main` 落后 108 个文件**（含 k3 的 `.lean` 修补与 PR #13 的复现报告、`CHECKSUMS.*`），因为它取自 `feat/k2-pure-grh-v436` 而非 `main`。
- **12A-E9｜`编译报告.md` 的两处口径需要修正**：(a) "文本里 6 处 sorry"中的第 6 处在 docstring 里，代码级是 5 处；(b) "15 个 lean-toolchain / 13 个 manifest"是"含主仓顶层 1 个 / 不含 docbuild"的口径，Migrated 内实测 14 / 13（另有 9 个 vendored toolchain 与 9 个 vendored manifest）。

---

## 2. 核心目标 B：`Visio-Vanitas/buchstab-switching` 分支 `fix/k2-statement-m-gt-1`（`08193098`）

### 2.1 元数据与改动清单

- `081930985dfd818b403bc9fac36fa7ef3b7484d8`，2026-11-30T07:57:30Z，父提交 = `bf1bf3fa`（= `main`），**未合并**（分支只在 `origin/fix/k2-statement-m-gt-1` 上）。
- 19 个文件，**+193 / −83**（GitHub API：`k2/AxiomsCheckK2.lean` +13/−7、`AllEvenAssembly.lean` +3/−3、`AllEvenOnePlusTwo.lean` +1/−1、`External/ClassicalBridgeK2.lean` +2/−2、`External/TranscendentSmoothBridgeK2.lean` +3/−3、`FiniteSlabs/CoarseLinearBridge.lean` +19/−19、`FiniteSlabs/CoverBridge.lean` +13/−13、`FiniteSlabs/FiniteSlabTheorem.lean` +2/−2、`OrdAuditChunks/OrdinaryAllChunks.lean` +9/−3、`Main.lean` +11/−3、`PureGRHShowcaseK2.lean` +47/−9、`Sieve/RealToRatBridge.lean` +16/−0、`Sieve/WeightedSmoothedSwitching.lean` +20/−0、`TailPureGRH/EastTrackClosure.lean` +1/−1、`TailPureGRH/TailPureGRH.lean` +5/−3、`Challenge.lean` +14/−5、`README.md` +2/−2、`comparator/ChallengeK2Reduction.lean` +4/−1、`paper/k2/main.tex` +8/−6）。
- **无证书/数据文件改动**（commit message："No certificate changes"）。
- **CI**：`GET /commits/08193098/check-runs` → `total_count = 0`。commit message 自述 "**Full build in progress**; modified sieve modules, Main, Challenge and PureGRHShowcaseK2 build."
- 源码级复扫 `k2/`（08193098）：**5 处 `sorry`**（`Challenge.lean:67` + comparator 4 处），与改动前一致 ⇒ **未引入 `sorry`/`axiom`/`native_decide`**。

### 2.2 `1 < m` 是否真正闭合：四段逐一核验

主路径（`AllEvenOnePlusTwo.lean` → `AllEvenAssembly.lean`）：

```
all_even_one_plus_two_pure_grh / all_even_one_plus_two_of_switched   (AllEvenAssembly.lean:79)
 ├─ N < 4·10¹⁸   : hSmall (SmallEvenPremise)                 → 见证是素数 q
 └─ N ≥ 4·10¹⁸   : chen_above_4e18_of_switched                (AllEvenAssembly.lean:66)
      ├─ N ≤ 10²⁵⁰⁰⁰ : chen_4e18_to_1e25000_of_switched       (AllEvenAssembly.lean:50)
      │    ├─ N ≤ 10¹⁶⁰⁰ : finite_slab_4e18_to_1e1600_of_switched  (OrdinaryAllChunks.lean:596)  ← 细格
      │    └─ 否则        : coarse_1e1600_to_1e25000_pure_grh     (CoarseLinearBridge.lean:602)  ← 粗格
      └─ 否则        : chen_above_1e25000_pure_grh            (EastTrackClosure.lean:13)          ← 尾段
```

| 段 | `1 < m` 的闭合机制 | 是否新增假设 | 核验结论 |
|---|---|---|---|
| **小偶数** `[4, 4·10¹⁸)` | `AllEvenAssembly.lean:86-89`：`rcases hSmall … with ⟨p, q, hp, hq, hpq⟩; refine ⟨p, q, hp, hq.one_lt, hpq.symm, ?_⟩; rw [cardFactors_apply_prime hq]; decide` | 否 | ✅ 见证 q 是素数 ⇒ `1 < q` 且 `Ω q = 1 ≤ 2`。**语义上这是"1+1 在 4·10¹⁸ 以下成立"**，比旧版严格强 |
| **细格** `[4·10¹⁸, 10¹⁶⁰⁰]` | `OrdinaryAllChunks.lean:621-634`：`cell_chen_1p2_of_ordinary_and_switched` 给出 `hsemiprime : m.Prime ∨ ∃ q r, q.Prime ∧ r.Prime ∧ m = q * r`；新代码 `h1m` 分两支：`hmP.one_lt`，或 `rfl` 后由 `hq.two_le`、`hr.two_le` + `nlinarith` 得 `1 < q*r` | 否 | ✅ 旧代码此处是 `exact ⟨p, m, hp, by lia, hpm.symm, hOmega⟩`——`lia` 只用 `p + m = N`、`p < N` 推出 `0 < m`；**`m ≥ 2` 之前就已由半素数结构保证，只是没被写进陈述** |
| **粗格** `[10¹⁶⁰⁰, 10²⁵⁰⁰⁰]` | `CoarseLinearBridge.lean`：`linearGoodChenScore` 的滤集从 `p.Prime ∧ Ω (N−p) ≤ 2` 改为 `p.Prime ∧ 2 ≤ N − p ∧ Ω (N−p) ≤ 2`（:174, :180, :193, :200, :216, :223, :236, :241, :244）；`exists_chen_rep_of_linearGoodChenScore_pos` 用 `hp.2.2.1 : 2 ≤ N − p` 直接给 `1 < N − p` | 否 | ✅ **关键点**：`coarseLinearAnalyticPremise_of_grh` 里的上界链是 `证书净值 ≤ weightedChenCountStrict .linear N ≤ log N · ∑_{good} (1−p/N)`，而 **`weightedChenCountStrict` 的滤集本来就带 `2 ≤ N − p`**（:222 的 `hsub` 证明"严格集 ⊆ 新 good 集"，项非负）。所以 m=1 项（p=N−1）在旧版里是**白送进 RHS 的非负项**，删掉它只会让不等式**更难**成立，但证明链仍从 `hdiff_le` 出发，**不需要动任何证书数据** |
| **尾段** `[10²⁵⁰⁰⁰, ∞)` | `PureGRHShowcaseK2.lean:1835-1942`（`chen_above_sqfree_const_smooth_pure_grh`）：`m = 1 ⇒ p = N−1 ⇒ p/N = 1 − 1/N > 1 − δ`（由新侧条件 `hδX : 1 < δ * X_LS ≤ δ N`）⇒ `hLemmas.kernel.admissible.supp_hi : 1 − δ < u → Φ u = 0` ⇒ `smoothedPrimeWeight Φ N p = log p * Φ(p/N) = 0` ⇒ 由新引理 `exists_rat_weight_switchingWithS4_of_real_le_supp` 的支撑保持性 `w p = 0` ⇒ 与新引理 `exists_prime_add_omegaMult_le_two_of_weighted_switchingWithS4_pos_weight` 给出的 `0 < w p` 矛盾 | **仅新增数值侧条件** `hδX` | ✅ 这是**唯一需要新数学论证的一段**。所用 `supp_hi` 是既有结构字段（`TranscendentSmoothBridgeK2.lean:46`）且对 Bochner 核已证（`BochnerKernel.lean:580, 893-899`：`bochnerKernel_supp_hi : 49/50 ≤ u → bochnerKernel u = 0`）。两处调用点都已兑现 `hδX`（`TailPureGRH.lean:2812-2813` 用 `PureGRH.one_lt_fiftieth_mul_pow10 (k := 25000)`；`PureGRHShowcaseK2.lean:2003-2005` 用 `k := 356`） |

**支撑保持性的来源核验**：`exists_rat_weight_switchingWithS4_of_real_le_supp`（`RealToRatBridge.lean:411-423`，+16 行、0 删除）只是把既有的 `exists_nonneg_rat_weight_of_real_linear_le`（:29-39，**本来就返回 `∀ n, W n = 0 → w n = 0`**）包了一层；`exists_prime_add_omegaMult_le_two_of_weighted_switchingWithS4_pos_weight`（`WeightedSmoothedSwitching.lean:338-355`，+20 行、0 删除）用 `Finset.sum_nonpos` 从 `∑_{p ∈ goodReps2 N} w p > 0` 与 `w ≥ 0` 抽出 `0 < w p`。两条都是纯加权抽屉引理，无解析内容。

**侧条件 `hδX` 的性质**：`1 < δ * (r.X_LS : ℝ)` 是对射线证书的**数值**要求（δ = 1/50），由 `one_lt_fiftieth_mul_pow10 {k} (hk : 2 ≤ k) : 1 < (1/50) * 10^k` 兑现——**不是新的数学假设**，但它确实**改变了 `chen_above_sqfree_const_smooth_pure_grh` 的签名**（多一个参数）。全树只有 2 个调用点，均已更新（`grep` 确认）。

### 2.3 旧版 `0 < m` 是否曾被当作捷径？

**没有。** 三处旧代码分别用 `hq.pos`（小偶数）、`by lia`（细格）、`pos_and_omega_of_pinch`（尾段）给出 `0 < m`；这些都只用到"见证是正整数"这一显然事实，`m ≥ 2` 的信息在证明内部**已经以更强形式存在**（小偶数：q 是素数；细格：半素数结构；粗格：`weightedChenCountStrict` 已排除 `N−p = 1`；尾段：权重支撑在 `(1−δ,1]` 之外）。所以 `08193098` 是**把已证的更强结论写进陈述**，唯一的实质工作是尾段把"权重在 p=N−1 处为 0"这一步显式接上。commit message 与论文 §"Why 1 < m"（`paper/k2/main.tex:814`）的说法与此一致。

### 2.4 树内仍保留的 `0 < m`（25 处）与它们的位置

| 位置 | 性质 | 是否在主路径 |
|---|---|---|
| `Challenge.lean:57`、`Main.lean:33` | 新增的 `AllEvenPrimePlusAlmostPrimeWeak`（旧措辞的正式命名） | 定义 |
| `Main.lean:56`（`even_eq_prime_add_omegaMult_le_two`） | 前提参数化归约的中间结论 | 否（主路径走 `chen_above_4e18_pure_grh`） |
| `Main.lean`（`all_even_one_plus_two_of_premises`）、`External/ClassicalBridgeK2.lean:137`、`External/TranscendentSmoothBridgeK2.lean:166`、`comparator/ChallengeK2Reduction.lean:180`、`AxiomsCheckK2.lean:62,71` | **前提参数化归约**全部改判到 `…Weak`（理由：其抽象切换前提不排除 m=1） | 否 |
| `PureGRHShowcaseK2.lean:1368,1404,1417,1487,1497,1508,1553,1610,1626,1640,1651,1663,1678,1693,1708,1723,1739,1949,2017,2033` | 20 条**展示射线**（sharp 10^1668、const/varWeight/quad/parzen/polySpline/bochner 各核、sqfree varWeight/quad 等）仍是 `0 < m` | **否**——主路径只用 `chen_above_sqfree_const_smooth_pure_grh`（:1835，已升级） |
| `AxiomsCheckK2.lean:82…198`（8 处） | 用 `m.primeFactorsList.length ≤ 2` 的旧式重述 | 否（旁支检查） |

⇒ **升级是"主路径完整、旁支未动"**。任何引用 `chen_above_bochner_sqfree_varWeight_pure_grh`（N ≥ 10²⁸⁸）、`chen_above_1e1668_sharp_grh` 等展示定理的文档仍应读作 `0 < m`。

### 2.5 遗留分支 / PR 中 `AllEvenPrimePlusAlmostPrime` 的语义迁移影响

| 载体 | 谓词版本 | 影响 |
|---|---|---|
| `main@bf1bf3fa` | `0 < m`（`Challenge.lean:49`） | 与 `08193098` **不兼容**：同名谓词含义不同。合并 `08193098` 后，所有基于 main 的复现报告/PR 文本里"验证了 `AllEvenPrimePlusAlmostPrime 2`"的措辞指向的是**更弱**的旧命题 |
| `goldbach-proofs#6782`（`ab4ce21b`，`lean/Migrated`） | `0 < m`（= `e30b263c`） | **不受影响**：Migrated 里没有任何模块消费该谓词（`Adapter` 的 k2 import 闭包只有 2 个模块，§1.7）；但如果日后把 Migrated 升级到 `08193098`，`Challenge.lean` 的 `AllEvenPrimePlusAlmostPrime` 会**静默变强**（`Iff.rfl` 对齐检查仍过），需要同步更新任何引用旧含义的文本 |
| PR #17（Qmhou）/ #18（SomeoneKong）/ #21（LiChenguang6） | 全部基于 `ea6997f5`/`bf1bf3fa`，引用 `0 < m` | 报告内容**仍然正确**（它们验证的就是旧命题），但**不再是最新陈述**。PR #18（1+4）的 `AllEvenOnePlusFour.lean` 同样是 `0 < m`，而其 docstring 写 "m ≥ 2"——**与 k2 修复前完全相同的 docstring/陈述不一致**（其证明确实给出 `m ≥ 2`：`refine ⟨p, N − p, hp, by omega, …⟩`，只是没写进陈述） |
| `k4`（`lean/Migrated/.../k4`） | `0 < m`（`Challenge.lean:57`，docstring 明说 "m = 1 is allowed… η = 1 needs no exclusion"） | 对 K=4 而言 `m = 1` 仍是"白送"情形（N−1 为素数时），但 1+4 的陈述不因此变平凡 |
| `paper/k2/main.tex` | `08193098` 已改：摘要、Intro、Lean 签名列表、`Why 1 < m` 段 | **PR #20 会与之冲突地回退**：PR #20 基于 `main`，其新摘要（`main.tex:147`）与 `.zenodo.json` **删掉了 `m > 0` 子句**（"with p prime and Ω(m) ≤ 2"），比定理 1.1 与两个 Lean 谓词都弱 |

### 2.6 未验证项（必须如实记录）

- `08193098` **没有 CI、没有完成全量构建**（作者自述 "Full build in progress"）；本报告也未构建。因此"`1 < m` 主路径闭合"是**源码级 L1 结论**（逐行核对 + 调用点/字段/引理存在性检查），不是 L2。
- 建议的最小 L2 验证（若后续要引用）：只编 `BuchstabSwitchingK2.Sieve.RealToRatBridge`、`Sieve.WeightedSmoothedSwitching`、`PureGRHShowcaseK2`、`TailPureGRH.*`、`FiniteSlabs.*`、`Main`、`Challenge`、`AxiomsCheckK2`——即 commit message 所列"已能编"的模块集合；全量 `lake build` 的资源需求见 PR #21（21,731 jobs，峰值 PSS 59.1 GB，一次失控阶段到 777 GB）。

---

## 3. PR `#20` / `#21` 抽核与交叉记录

（详见 `work/subagent_reports/visio_pr20_pr21.md`，212 行；以下为要点与我方复核结论。）

### 3.1 PR #20（`paper/ourproof-reproduction` @ `a6438f1d` → `main`，open，clean，10 commits，23 文件，+1747/−10）

- **不触碰任何 `k2/` 文件**。新增 `peer-reproductions/our-proof-global-1plus2/`（README + 3 份 replay 日志 + `indep-verifier/`）、论文小节、README 祝贺、`.zenodo.json`。
- **`indep-verifier/` = 12 个文件 / ~1,250 行 Python**（`cover.py` 86、`explicit.py` 124、`harm.py` 124、`ival.py` 178、`mkprimes.py` 14、`ordinary.py` 85、`primes.py` 77、`rosser.py` 238、`runcover.py` 41、`switched.py` 208、`cover_189_4600.json` 910 格、README 59 行）。**缺失**：`README_indep.md`（`switched.py:3` 引用）、`data/oddprimes.npy`（`primes.py:23` 加载）、依赖版本固定、测试、CI、LICENSE。
- **它验证什么**：只验证 `net = budget − main − rem − endpoint > 0`（`cover.py:71`、`runcover.py:20`），覆盖 `189 ≤ log N ≤ 4600` 的 910 个格。**不读对方的任何文件**（`cover_189_4600.json` 是输出不是输入）；输入是硬编码常数（Grenié–Molteni `6.254/0.5375//800/L≥42.83` `ordinary.py:4-5,45,60`；Lee–Nosal `primes.py:6-7`；素数矩 `13/20,1/2,1/15,8e6` `primes.py:58-66`；自设零点计数常数 `G=8.516230895463899` `explicit.py:20-28`）+ 本地筛出的素数表。
- **实跑（子代理，独立 venv，numpy 2.4.6 / mpmath 1.4.1）**：`mkprimes.py` exit 0 / 3.6 s / 25,614,561 个素数 ≤ e²⁰；`cover.py 200 201` exit 0 / 19.8 s / `net = 0.009971959476024937`（记录值 `0.009971959476156212`，相对差 1.3e-11，**非逐位一致**）；`cover.py 310 315` exit 0 / 20.0 s / `0.232106 / 0.220131 / 0.002493 / 0.009482`（与论文表逐位四舍五入一致）。JSON 程序化核对：910 格、0 间隙 0 重叠、0 个 `error`、min 0.00997196 @[200,201]、max 0.05145291 @[4592,4600]、Σsecs 34,729 = 9.65 CPU-h，与 README 一致。
- **红队要点**（子代理编号）：① 有限窗口，`[43,189]`、`[42.83,43]`、`log N ≥ 4600` 均未独立复现；② "net>0 ⟹ 1+2"的归约**不在仓内**；③ 代码里**没有 `N` 参数**，`(d,N)=1` 写在 `ordinary.py:4` 却从未强制；④ 硬编码常数无仓内推导，README:19-20 声称的核对脚本不存在；⑤ 验证器在一条未证引理上**比手稿更激进**（G=8.52 vs 12；实测两种取值下证书都过，**不承重**）；⑥ 另有 Mellin 核界、`W_*` 截断、`rep` 因子 3.0、格内单调性等未证输入；⑦ 素数表无完整性校验；⑧ **实测出 `harm.py:41` 的 pad 不是界**——在 Windows（`np.longdouble` = float64）上 `(19.875, 20]` 的真值 `0.0062698009053077427` **低于**返回区间下端 `0.0062698009054663901`（3.53×pad），影响 ~1e-13 vs 余量 1e-2，但"rigorous-by-construction enclosure"的说法被夸大且平台相关；⑨ `runcover.py:20-25` 把所有异常吞成 `error` 记录且总以 exit 0 结束（无 tripwire）；⑩ 论文的 ↑/↓ "谁更紧"表随 θ 变化（我方 rem 在 θ=0.44 是 1.8e-5，远紧于对方的 0.000968）；⑪ 既有 `README.md:79` 声称对方"证明链条、外部引理和数值证书…结论为**正确**"，比 PR #20 自己的限制说明更强；⑫ `main.tex:305` 说 2,020 个区间、`main.tex:708` 说 2,019 个格；⑬ **合并会打破 `k2/verification/v2/CHECKSUMS.md5`**（`../paper/k2/main.pdf` md5 `356c5025…` → `9d65dfd9…`，而 PR #17/#18/#21 的复现报告第一步就是 `md5sum -c`）。
- **可复用**：`ival.py`（紧凑外舍入区间类，可作我方 `k2/scripts/sieve_core/interval.py` 的第二实现）、`mkprimes.py`（3 s 到 e²⁰ 的素数表）、`rosser.py`（离散代价 Rosser 递推 + Bonferroni 尾，是很好的 L3 comparator 模板）、"dyadic 格 + JSONL 每格记录"的驱动模式。**不可复用**：无 Lean 发射器、无精确有理路径、`net` 是浮点点值；`harm.py:40-42` 与 `rep`/majorant 常数不要抄。

### 3.2 PR #21（`LiChenguang6:docs/repro-LiChenguang6` @ `235878c1`，open，**`mergeable_state: dirty`**，+326，2 文件）

- 冲突原因明确：分支唯一提交的父提交是 `ea6997f5`（不是 `bf1bf3fa`），而 main 在此期间新增 `CarinaNebula18131-2026-11-30.md` 并改了 `k2/reproduction-reports/README.md`。
- 报告内容：构建 `ea6997f5cf977e0df64c56f74587603fff5afe68`（Rocky 8.10，EPYC 9654×2 **共享**机 1.5 TiB，v4.36.0，Mathlib `fc4f59e5`）；`md5sum -c` / `sha256sum -c` 7/7 OK；`lake build Challenge BuchstabSwitchingK2` **exit 0，21,731 jobs，6,754 oleans，5 h 18 m**（该 Lake 无 `-j`，用 275 个拓扑批次驱动；成功阶段峰值 PSS 59.1 GB，一次失控阶段 777 GB 被杀）；`AxiomsCheckK2` exit 0，500 行输出 → **250** 条 `#print axioms`（223 三公理、20 `[propext]`、3 `[propext, Quot.sound]`、3 无、**1 条 `sorryAx` = 挑战占位**）；`quick_verify` 4/4（6,959 个文件 0 禁用词）；`lake env leanchecker -v BuchstabSwitchingK2.AllEvenOnePlusTwo` **exit 0**（11 s）；树外自写 `IndependentAudit.lean` 环境扫描 `axiom_decls=12` 全是 Lean 核心。
- **未做**：§6 的 export + `leanchecker-paranoid` / `lean4lean` / `nanoda_bin` 四项全 `N/A`；`comparator/run_comparator.sh` 未跑；非专用机。
- 诚实之处：明确写出顶层全偶定理取**两个**前提（GRH + `SmallEvenPremise`），内核只证了 `N < 200`，`[200, 4·10¹⁸)` 是引用的已发表计算；并指出 `switched_all18_bound_of_tripleMass` 不用它的 `checkCellCert = true` 假设（有效性来自无条件 `decide +kernel` 分片定理，无可靠性缺口）。

### 3.3 交叉记录表（PR #20 vs #21，含我方复核）

| 事项 | PR #20 | PR #21 | 是否一致 |
|---|---|---|---|
| 所指 Lean commit | 论文 `\FinalCommit = c47c50856b`；PR head 基于 `main = bf1bf3fa` | 构建 `ea6997f5cf`；并验证 `c47c50856b..HEAD` 的 `.lean` 差异为 **0** | ✅ 一致（子代理独立验证 `c47c50856b`/`ea6997f5`/`bf1bf3fa` 三者 Lean 源码全同） |
| 1+2 陈述 | `main.tex:177,207,525` 引用 `0 < m`；`:186` 定理体 `m > 0` | 报告 l.209/259 引用 `0 < m` | ✅ 一致，但**两者都是旧谓词**（`08193098` 于 07:57:30Z 提交，晚于 PR #21 的 07:45:50Z） |
| **摘要 / Zenodo** | 新摘要 `main.tex:147` 与 `.zenodo.json` **删掉 `m > 0` 子句** | — | ❌ **PR #20 内部不一致**：摘要比定理 1.1 与两个 Lean 谓词都弱 |
| 公理清单条数 | 新摘要只说"仅 3 条标准公理"；旧摘要说 247 | 250 条输出 | ❌ 四个数字互不相同（247 / 250 / 265 / 源码 268） |
| 构建结果 | 无 `lake build` 声明（不触碰 k2） | exit 0 / 21,731 jobs / 5 h 18 m | 不可比；PR #17 独立报 exit 0 / 21,731 jobs / 2 h 35 m 35 s |
| 内核回放 | 无 | `leanchecker` exit 0 | — |
| `SmallEvenPremise` 范围 | 论文推论：4 ≤ N < 4·10¹⁸ | 报告：内核只证 N < 200，其余为外部引用 | ✅ 一致（#21 更明确） |
| `paper/k2/main.pdf` 校验和 | 重写 pdf，未更新 `CHECKSUMS.*` | 在 `ea6997f5` 上 `../paper/k2/main.pdf: OK` | ❌ **合并后必坏**（md5 `356c5025…` → `9d65dfd9…`） |
| PR #17 / #18 | — | — | #17（`76040dc8`，基于 `bf1bf3fa`，Ubuntu LXC，exit 0 / 21,731 jobs / 2 h 35 m，265 条公理，`leanchecker` exit 0，未跑 export 检查器）引用旧 `$m>0$`；#18（`b5e51a43`，+5,699，1+4）同样 `0 < m` 而 docstring 写 `m ≥ 2` |

**我方复核**：子代理关于"`ea6997f5` 与 `bf1bf3fa` 的 `.lean` 差异为 0"的说法，与我在 `w12a_visio` 上的 `git diff --name-only` 一致；`08193098` 是 `bf1bf3fa` 的直接后继（`git merge-base --is-ancestor bf1bf3fa 08193098` → YES）。PR #20 的 `indep-verifier` 与 PR #21 的复现**主题不同**（前者验证 Our-Proof 的浮点证书，后者构建 Visio 自己的 Lean 库），二者唯一的实质交集是"都引用旧 `0 < m`"与"都依赖 `paper/k2/main.pdf` 的校验和锁"。

---

## 4. goldbach-proofs 近期未审计 PR 核查（合同点名的 `#6798` 等）

（详见 `work/subagent_reports/gp_recent_prs.md`，673 行；21 个 PR 全部 open、base `main`；**子代理未构建任何东西**，所有"UNCONDITIONAL"均为静态扫描结论。）

**全局扫描**：21 个 PR 新增的**全部** Lean 文件中，`sorry` / `admit` / `axiom` / `native_decide` / `opaque` / `implemented_by` / `unsafe` / `sorryAx` / `debug.skipKernelTC` / `maxHeartbeats 0` **均为 0**；**没有任何一个 PR 依赖 `FrontierNoSiegelZero`**（对有仓内 import 的 #6677 / #6647 做了传递闭包核验）。

**Tier 1（逐行读完）**

| PR | 内容 | 结论 | 迁移判定 |
|---|---|---|---|
| **#6798** `gunohaozheum` `56b51b569`，2 文件（`research/reference-proofs/EndpointParameterMonotonicity.lean` +225，README +70），仅 `import Mathlib` | `tau a ε := (a−1)/a − ε`：`tau_strictAnti_eps`、`tau_mem_endpoint_interval_iff`（`(2/9,1/2)` 的精确逆像）、`base_bounds`、`panDing_tau_order`、`EndpointLogRatioMonotonicity`、`EndpointErrorFactorStrictMono` | **UNCONDITIONAL**；README 自己声明"does not prove the Pan–Ding semiprime counting theorem, the endpoint sieve estimate, or any new Goldbach implication"（所指任务 `L-goldbach-panding-endpoint-bound` 仍 open） | **NO**——全部是 1–3 行 `linarith`/`nlinarith` 的参数代数（不空真，但显然真） |
| **#6784** 同作者 `fe1769daf`，`lean/Conjectures/Goldbach/EndpointParameterBounds.lean` +79 | 同一 τ、同一假设 `ε < (a−1)/(3a)`，只保留可打包的 `2/9 < τ < 1/2 ∧ 0 < log((1−τ)/τ)` | UNCONDITIONAL | **NO**——与 #6798 重复（同日同作者同内容，一个在 `research/` 一个在 `lean/`） |
| **#6768** `DDDFXYqiming` `2264795e6`，`MainTermMonotone.lean` +108 | `log log x − c/log x` 在 `c ≥ 0` 下不减、常数转移、`Nat.ceil` 桥 | UNCONDITIONAL（无导数：`Real.log_le_log` + `div_le_div_of_nonneg_left`） | **NO/MAYBE**——6 行可自推 |
| **#6766** `DDDFXYqiming` `ab0c2db64`，`PowerFrequencyCoefficient.lean` +311 | `∫₀¹ G(t)^p e(−Kt) = gpow p K`（`G(t)=Σ w_j e(2^j t)`）+ Linnik 二项核 `((G−1/5)/(4/5))^m`；`integral_ee` 用 FTC 老实证明（无 `native_decide`） | UNCONDITIONAL（子代理逐条追了重写链与 `p−m+(m−r)=p−r` 步） | **MAYBE**——`integral_ee` / `integral_expSum` / `intervalIntegral_re` 三条通用正交性引理可借（先查 Mathlib 是否已有等价物）；`GG`/`binKernel` 是十二次幂 Linnik 分解专用 |

**Tier 2 要点**（迁移价值排序）：`#6678` `PrimeHarmonicAsymptotic`（+918，**MIGRATE**：`e^{-18}(log y)^{-2.2} ≤ ∏_{5≤p≤y}(1−2/p) ≤ (log y)^{-1.7}` + `|Σ_{p≤y}1/p − log log y| ≤ 0.1 log log y`，Mathlib-only，由 PNT-θ 经 Abel 求和）> `#6695` `GsfLogPowerLower`（+2,877，**MAYBE→MIGRATE 矩层**：维数 2 筛权 `∏_{p|k}2/(p−2)` 的 `Gsf z ≥ c(log z)^{2−η}`，关键观察是 `gval/Π` 恰是参数 `2/p` 的 Bernoulli 乘积 ⇒ 精确一二阶矩 + Chebyshev 尾；常数极小且只有 `2−η`，不越奇偶墙；吞并 #6681）> `#6766` > `#6677`（只取 `triangle_eq_psi_sum` 恒等式；`CenteredTriangleRhBound` / `RhPsi1Explicit` 是 `N^{3/2}log²N` / `x^{3/2}/20` 的经典 RH 屏障，**死路**）> `#6706`（Büthe 首格 ψ 证书，921 模块 / +694k 行，只 `Mathlib`/`Std` import，`decide +kernel`，**技术来源**而非可导入引理）> `#6626`（`row_gives_window` 模式 + 7.6 GB 外部 BV 窗口表，未验证数据）。

**死路 / 红旗**：`#6698` 与 `#6683` 是 `p + 2^a + 2^b`（Romanoff 型）而非 `p + q`，其解析前提就是问题本身；`#6647` 的"唯一剩余输入"（deep minor-arc floor）在 GRH 下与次弧下界**等价**（记账而非进展）；`#6655` 是 log-rank 问题；`#6511/#6512/#6513/#6515/#6516` 是 7–16 行的微引理（与注册任务逐字一致）；**`#6795` 红旗**——三处文档声称"三条命题均已有完整的 Lean 4 证明"，`gaps.json` 指向 `lean/Conjectures/Goldbach/FiniteRough{229To1303,58To316,FourFourteen}.lean`，但这三个文件在 PR head 与 `origin/main` **都不存在**。

---

## 5. 对我方主目标 / 次目标的结论与行动建议

1. **`#6782` 对我方主目标（1+1）的直接价值 = 0，间接价值 = 1 条"总闸门"情报**。`lean/Migrated` 里没有 1+1、没有例外集幂节省、没有新筛法下界；它的全部"新"内容是那份**未评审的 GRH 形式化**（12A-E1）。我方应：(a) 继续把 Dirichlet GRH 记为"未评审外部声明"，**不得**因为它进了 goldbach-proofs 就升级为事实；(b) 若要跟踪，最小动作是复现 `grh_show_term` 的 L2（需 ≥24 GB / 1–2 h@12 核）与 L3（Comparator，README 称需 64 GB / 数小时），并优先核对 `lsernau/grh-lean#4` 指控的循环链是否存在于 `New/Reduction/MainInequality.lean` → `OneSidedBound.lean` 主不等式路径上（这是**唯一**能把 1+2 变成无条件的外部杠杆）。
2. **`08193098` 是可信的陈述强化，但尚未 L2**：主路径 `1 < m` 逐段闭合、无新数学假设、无新 `sorry`/公理；缺的是一次完整构建与 `AxiomsCheckK2` / `leanchecker` 复跑。若我方要引用 Visio 的 1+2，**必须引用 `08193098`（`1 < m`）而不是 `main` 或 `#6782` 快照（`0 < m`）**，并注意 `fix/k2-statement-m-gt-1` 尚未合并、k4/k3 与 20 条展示射线仍是旧谓词。
3. **PR #20 的 `indep-verifier` 不能作为"独立验证了 1+2"的证据**：它验证的是有限窗口上的一个浮点不等式，归约不在仓内，6 类解析输入未证，且有 1 处可实测的区间界失效。它**唯一值得吸收的是工程件**（`ival.py` 作为第二区间实现、`mkprimes.py` 的 3 s 素数表、`rosser.py` 的离散 Rosser 递推模板、JSONL 每格记录格式）。
4. **PR #21 是当前对 Visio k2 最强的第三方证据**（构建 exit 0 + `leanchecker` exit 0 + 250 条公理清单 + 环境扫描），建议把它与 PR #17 一起作为"k2@`ea6997f5` 已 L2/L4'（单内核回放）"的引用来源；`08193098` 合并后需要**重新**做一次（因为谓词变了）。
5. **可迁移的无条件引理（goldbach-proofs 侧）**：优先吸收 `#6678` 的 Mertens 型乘积窗口与素数调和和渐近（我方若已有等价引理则跳过），其次是 `#6695` 的"筛权一/二阶矩 + Chebyshev 尾"模板（可推广到任意乘性筛权的 fundamental-lemma 强度下界，属于次目标"新工具"）；`#6766` 的三条正交性引理在开始任何圆法形式化前先查 Mathlib。`#6798`/`#6784`/`#6768`/`#6511–#6516` 不迁移。
6. **两条值得登记的新死路 / 红旗**：12A-E1（未评审 GRH + 公开争议）与 #6795（文档声称存在但仓内不存在的证明文件）。

---

## 6. 附录：复现方法

```bash
# 1) 只读克隆（不触碰受保护本地仓）
git clone --filter=blob:none --no-checkout -c core.longpaths=true \
  https://github.com/CGandGameEngineLearner/goldbach-proofs.git C:/temp/w12a_gp
cd C:/temp/w12a_gp && printf '/lean/Migrated/\n' > .git/info/sparse-checkout \
  && git config core.sparseCheckout true && git read-tree -mu HEAD   # HEAD = ab4ce21b
# 注意：Git Bash 会把 sparse-checkout 的 "/lean/Migrated/" 改写成 "C:/Program Files/Git/lean/Migrated/"，
# 必须直接写 .git/info/sparse-checkout 或用 MSYS_NO_PATHCONV=1。

git clone --filter=blob:none --no-checkout -c core.longpaths=true \
  https://github.com/Visio-Vanitas/buchstab-switching.git C:/temp/w12a_visio
cd C:/temp/w12a_visio && git checkout -q origin/fix/k2-statement-m-gt-1   # 08193098

# 2) 禁用构造全树扫描（7 min 21 s；剥离注释/字符串；vendored 单列）
python -I scripts/scan_migrated.py /c/temp/w12a_gp/lean/Migrated scripts/scan_migrated.json
python -I scripts/scan_hits.py     /c/temp/w12a_gp/lean/Migrated > scripts/src_hits.tsv

# 3) Migrated Visio 快照的上游 commit 鉴定（7,305 条 (path,mode,blob) × 80 commits）
python -I scripts/match_visio_snapshot.py /c/temp/w12a_gp /c/temp/w12a_visio

# 4) import 闭包
python -I scripts/import_closure.py /c/temp/w12a_gp/lean/Migrated/Visio-Vanitas/buchstab-switching/k2 \
  BuchstabSwitchingK2.External.FiniteVerification.SmallEven
python -I scripts/import_closure.py /c/temp/w12a_gp/lean/Migrated/lsernau/grh-lean/grh_show_term/src Main

# 5) Alpöge 公告 PDF 取文
curl -sS -L -m 60 -A "hajimi-research-bot" -o net/remark.pdf https://alpo.ge/remark.pdf
python -I scripts/pdf_text.py net/remark.pdf 4000
```

**完工清理**：`C:\temp\w12a_gp`、`C:\temp\w12a_visio`、`C:\temp\w12a_gp2`、`C:\temp\w12a_visio2`、`C:\temp\w12a_venv`、`C:\temp\w12a_out` 均为临时克隆/临时 venv，按合同在交卷后清理。
