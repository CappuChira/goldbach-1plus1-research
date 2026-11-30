# Wave 4C：subfish 1+1.9 独立编译复核 + goldbach-proofs / Visio v3 最新代码解构与总索引刷新

> 执行者：claudecode / MiniMax-M78 (max) · `job_m78_wave4c_intel_and_subfish_1p19_att_1` · contract_rev = 1
> 开工时间：2026-11-30 02:20（北京时间）· 模式：SHARED_PROJECT
> 交付物：本文件 + `INDEX.md`（修订）+ `NEWS_WATCH.md`（追加一节）
> 只读红线：全程**未修改** `D:/hajimi/buchstab-switching`、`goldbach-work`、`our-proof-work`；
> 所有解构均在 `workspaces/…/work/intel/` 下的**独立浅克隆**中进行。

---

## 0. 执行摘要

| # | 工作面 | 结论 | 证据等级 |
|---|---|---|---|
| 1 | **subfish 1+1.9 独立构建**（Wave 2A 悬案） | ⚠️ **未完成**：缓存就绪 + 前 **177/1,432 模块（12.4%）零错误**；实测 9 模块/分钟，剩余 ≈ 2.3 h；瓶颈 = 提交量天花板（4×~5 GB，页面文件 26.94 GB）；**已清理 `C:/temp/gl19`** | ⚫ 本地内核（部分） |
| 2 | **goldbach-proofs@276a9e6 解构** | 两个新工具模块 + 一套"工具模块化"技能；均为**接口层/字典层**进展，非数学进展 | 🟠 源码只读审计 |
| 3 | **Visio v3 (`00452dc`) 解构** | 无条件部分（Fejér-3 圆盘、二进制桥梁、4-adic 望远镜、小范围闭包）**可被我方直接吸收**；解析核心仍是三条 `Prop` 前提 | 🟠 源码只读审计 + ⚫ 本轮独立复算 |
| 4 | **K=12 的交叉形式化** | goldbach-proofs 的 `LinnikTwelve*` 链已把同一 K=12 结论在平台内核下证出（条件：GRH + `E(4e18)=0`），但**自述上游就是 Visio 的 `1+1/`**，**不构成独立验证** | 🟠 |
| 5 | **本轮独立复算** | Fejér-3 SOS 恒等式（c 的多项式恒等式，**精确成立**）+ 二进制桥梁算术（2 万个随机偶数 + 边界值，**全部通过**） | ⚫ 本地复算 |
| 6 | **总索引刷新** | `INDEX.md` §1.4 / §1.5 / §2.1 / §3.2 / §7 / §8 + `NEWS_WATCH.md` 追加「Wave 4C」一节；`L-goldbach-beaumont-central-local-prediction` 改判"已证伪" | — |

---

## 1. subfish-zhou/goldbach-lean：`Goldbach.OnePlusOneNine` 独立构建（L2）

### 1.1 环境与命令（完全可复现）

```sh
# 短路径 + depth=1 预置依赖（C:/temp/gl19，规避 D 盘空间不足与超长路径）
git -c core.longpaths=true clone --depth 1 https://github.com/subfish-zhou/goldbach-lean.git C:/temp/gl19/repo
#   → HEAD = 9d4c3a4010d42aedd9e7231bf94386019cfffccc（main，与 Wave 2A 记录一致）
# 依赖：对 lake-manifest.json 的 10 个包逐个 git init + git fetch --depth 1 <rev>（共 ~40 s）
LEAN_NUM_THREADS=4
lake exe cache get            # 8,679 个缓存文件，退出码 0
lake -K jobs=4 build Goldbach.OnePlusOneNine
lake env lean Goldbach/OnePlusOneNineChecks.lean
```

环境：Windows 11 · Lean `v4.33.0-rc1` · Mathlib `e4c91783…` · 15.3 GB RAM · 32 逻辑核（限制 4 进程 × 4 线程）。

<!-- BUILD_RESULT_START -->
**⚠️ Li–Liu 1+1.9 链：本轮独立构建未完成（时间/内存达限，主动止损）—— 但瓶颈已被精确量化。**

| 步骤 | 结果 |
|---|---|
| `lake exe cache get` | ✅ **成功**（8,679 个缓存文件，**3 min 09 s**，退出码 0；`CACHE_GET_EXIT=0 02:25:42`） |
| `lake -K jobs=4 build Goldbach.OnePlusOneNine` | ⏹ **运行 20 min 25 s 后主动停止**（02:25:42 → 02:46:07）；lake 作业计数推进到 **`[4054/4128]`**（分母随依赖发现持续增长），**0 error / 0 warning** |
| 已落盘本地模块 | **177 个 `.olean`** = `MathlibNt` 131 / `AnalyticNumberTheory` 32 / `PrimeNumberTheoremAnd` 14 / `Goldbach` **0**；即 **1,432 模块闭包的 12.4%** |
| 最后完成的模块 | `MathlibNt.SieveTheory.Selberg.Liu.LiuSelbergRemainder`（此前已过最重的 `MathlibNt.SieveTheory.LiLiuGoldbach*`、`Distribution.LiuPan.*`、`AnalyticNumberTheory.Mertens.*` 簇） |
| `Goldbach/OnePlusOneNineChecks.lean` + `#print axioms` | ❌ **未到达**（`Goldbach` 目录 0 个 `.olean`） |
| 清理 | ✅ `C:/temp/gl19` 已删除（65 s，7.24 GB）；C 盘可用 **20.9 GB → 41.82 GB**；空目录 `C:\temp` 因受保护路径策略保留 |

**速率与外推**：3 分钟窗口实测 **9 模块/分钟**（27 个）；剩余约 1,255 个模块 ⟹ **≈ 2.3 小时**
（预计 05:05 完成），超出本轮单槽位的可控时间，且见下列外部性。

**精确瓶颈（本轮把 Wave 2A 的"磁盘不足"细化为三条）**：

1. **提交量（commit charge）天花板**：4 个 `lean` 进程各占 **4.2–5.2 GB 私有提交**（工作集 1.7–2.2 GB），
   系统总虚拟内存 47.4 GB、**剩余仅 3.1 GB**；`C:\pagefile.sys` 已被撑到 **26.94 GB**（峰值使用 15.73 GB）。
   在此前提下 **`jobs` 不能超过 4** —— Wave 2A 记录的 `failed to read file '.olean'`（mmap 失败）正是这一症状。
2. **磁盘连带损耗**：C 盘可用 43.4 GB → **20.9 GB**，其中 `.lake` 仅 **7.24 GB**，
   其余主要是**页面文件膨胀**。**多作业并行时页面文件必须计入磁盘预算**（这条对后续所有构建都成立）。
3. **外部性**：提交量耗尽是**全机共享**的；继续占用会危及其他并行作业的 Lean 进程，
   因此选择**主动止损**而非硬撑到失败。

**结论与建议**：
- 1+1.9 链的**独立编译证据仍未取得**；但本轮已交付**可复现的完整命令序列**
  （`workspaces/…/work/build_1p19.ps1`）与**精确的进度/瓶颈记录**（`work/build_1p19.clean.log`，1,361 行）。
- 建议在 **≥ 32 GB RAM（或 64 GB 页面文件）且独占**的构建机上执行同一序列；
  本机若必须完成，可先 `lake build MathlibNt.SieveTheory…` 分段落盘再整体构建，但**总时长不变**（≈ 2.3 h）。
- 本轮已验证的**正面事实**：`main@9d4c3a4` + 锁定依赖在 Lean `v4.33.0-rc1` / Mathlib `e4c91783` 下
  **前 177 个模块零错误、零警告**（含 1+1.9 链最重的筛法与 PNT+ 模块），说明仓库与工具链配置本身无问题。
<!-- BUILD_RESULT_END -->

### 1.2 环境陷阱与经验（供后续复现者）

1. **`LEAN_NUM_THREADS=4` 是必须的**（Wave 2A 铁律，本轮沿用）：否则 import 阶段会因内存/提交量耗尽出现
   `failed to read file '.olean'` 的 mmap 失败。
2. **磁盘的真实瓶颈不是 `.lake` 而是页面文件**：本轮 `.lake` 峰值仅约 6.6 GB，
   但 `C:\pagefile.sys` 在并行 Lean 压力下涨到 **26.94 GB**（峰值使用 15.73 GB），
   C 盘可用空间从 43.4 GB 一度降到 21 GB。**多作业并行时必须把页面文件纳入磁盘预算**。
3. `lake exe cache get` 在本轮一次成功（8,679 文件，**3 min 09 s**）；SSL 偶发失败时重跑即可。
4. `D:\gl`（Wave 2A 的构建目录）已被清空，本轮**从零重建**（克隆 14 s + 依赖 40 s + 缓存 6 min）。

---

## 2. `CGandGameEngineLearner/goldbach-proofs` main@`276a9e6` 源码级解构（只读）

### 2.1 提交内容清单

`276a9e66bdd53471525ffa973a2d18a4271215f0` · lifesize1 · 2026-11-29 23:18:01 +08:00
"Add goldbach-lean-tools skill and two more importable tool modules"（5 文件，+621/−6）：

| 文件 | 行数 | 性质 |
|---|---|---|
| `lean/Conjectures/Goldbach/RepresentationWeightBridge.lean` | 160 | **纯 Mathlib** 工具模块（社区依赖 0） |
| `lean/Conjectures/Goldbach/WeightArcSplit.lean` | 127 | 工具模块（社区依赖 1：`CircleCoefficient`） |
| `.agents/skills/goldbach-lean-tools/SKILL.md` | 106 | **可复用的"工具模块化"工作流技能** |
| `.agents/skills/goldbach-lean-tools/scripts/verify_tool.py` | 188 | 四步本地核验脚本（守卫 → build → 公理 → import 冒烟） |
| `research/notes/goldbach-import-tools-2026-11-29.md` | +46/−6 | 六个工具模块的双语说明 |

> 📌 **本库立场（不变）**：这些模块**不减弱任何开放命题**。它们把已核验结论**参数化 / 字典化**，
> 使后续证明可以少走弯路；`FullGoldbachFromMinor_aux.eventual_form` 的有限前提 `∀ B, …`
> 在逻辑上等价于结论的有限部分（作者自己写明）。**接口进展 ≠ 数学进展。**

### 2.2 `RepresentationWeightBridge`（纯 Mathlib，表示数 ↔ 对数权卷积的字典）

**主定理**（`Conjectures.Goldbach.RepresentationWeightBridge`，`∀ n ≥ 6` 偶数）：
记 `w k = log k`（素数）/ `0`（否则），`conv u v n = ∑_{k≤n} u k · v (n−k)`，
`reps n = {p ≤ n : p, n−p 均为素数}`（**有序**对），则

1. `(log 3)² · #(reps n) ≤ conv w w n`；
2. `conv w w n ≤ (log n)² · #(reps n)`；
3. `0 < conv w w n ↔ 0 < #(reps n)`。

**证明结构（逐引理）**：

| 引理 | 内容 | 技巧 |
|---|---|---|
| `conv_eq_sum_reps` | `conv w w n = ∑_{p ∈ reps n} w p · w (n−p)` | `Finset.sum_filter` + 对非素数项 `w = 0` 的 `by_cases` 消去 |
| `reps_mem_bounds` | 偶数 `n ≥ 6` 的每个素数对分量 `≥ 3` | **偶素数只能是 2**（`hq.even_iff.mp`）+ `n−2` 仍为偶 ⟹ 矛盾（纯 `omega`） |
| `log_three_sq_mul_card_le` | 下界 | `Finset.sum_const` + `nsmul_eq_mul` 把常数写成求和后逐项比较 |
| `conv_le_log_sq_mul_card` | 上界 | `Real.log_le_log` 单调 + `nlinarith`（`0 ≤ log n`、`0 ≤ log p`） |
| `card_pos_iff` | 正性等价 | 两条夹逼 + `by_contra` |

**可吸收点**：
- 这是**"计数语言 ↔ 圆法加权语言"的零成本字典**。我方 Track A / Wave 3 的很多结论是"表示数下界"，
  而圆法侧要的是"对数权卷积下界"；此前需要手工换算，现在只需 `import` 一行。
- 第 3 条（正性等价）尤其有用：**有限核验既可以用 `#reps` 做，也可以用 `conv w w` 做**，两者互相翻译。
- ⚠️ 注意上界是 `(log n)²`，**不是** `(log n)²` 量级的最优常数；且 `#reps` 是**有序**对
  （`p` 与 `n−p` 各计一次），换算到无序表示数时要除以 2（`n = 2p` 的自对偶情形除外）。

### 2.3 `WeightArcSplit`（任意权的主/次弧分解与逐点等价）

**主定理**（`Conjectures.Goldbach.WeightArcSplit`，对**任意** `u : ℕ → ℝ` 与 `e : ℝ`）：
沿用冻结的圆法记号 `E(x)=e(x)`、`S n u t = ∑_{k≤n} u k · E(k t)`、`Q n = (Nat.log 2 (n+2))²`、
`arcs n = {t : ∃ q ≤ Q n, (a,q)=1, |t − a/q| ≤ Q n/(q n)}`、
`fU n u t = (S n u t)² · E(−n t)`、`majorU`/`minorU` 为 `arcs n` 与其补上的区间积分，则

1. `majorU n u + minorU n u = (conv u u n : ℂ)`（复数等式）；
2. `(majorU n u).re + (minorU n u).re = conv u u n`；
3. `−(e·n) ≤ (minorU n u).re ↔ (majorU n u).re ≤ conv u u n + e·n`（**逐点等价**）。

**证明结构**：

| 引理 | 内容 | 技巧 |
|---|---|---|
| `measurable_arcs` | 主弧集合可测 | `Set.ofPred_exists` → 两次 `MeasurableSet.iUnion` → `measurableSet_le` + `fun_prop`；对不满足 `1≤q≤R ∧ a≤q ∧ (a,q)=1` 的层用 `MeasurableSet.empty` 消去 |
| `continuous_fU` | 被积函数连续 | `fun_prop`（展开 `fU S E` 后） |
| `indicator_integral_split` | 示性函数积分可加 | `intervalIntegral.integral_of_le` + `integral_indicator` ×2 + `integral_add_compl` |
| `coefficient` | `∫₀¹ fU = conv u u n` | 直接调用已核验的 `CircleCoefficient`（`set_option maxHeartbeats 800000 in`） |
| `per_n` | 第 3 条等价 | 纯 `linarith`（由第 2 条移项） |

**可吸收点（⭐ 本轮最有价值的一条）**：
- 已核验的 `MinorSavingIffMajorUpper` **只对素数对数权 `w` 成立**；本模块把它推广到**任意权**。
- 于是"**截断权 / von Mangoldt 权 / 自定义筛权**"的带符号次弧下界可以**直接改写成主弧上界**。
  结合 `MinorBilinearSupport`（任意截断 `K` 的低低/低高项显式上界）与
  `HighWeightMajorUpperToGoldbach`（276a9e6 之后新增），得到一条**可计算的逐点判据**：
  > 主弧下界 `c·n` + 截断权主弧上界 + 显式预算 ⟹ 该 `n` 是两素数之和。
- 这正是我方 Track A **卡点 C（Type-II × Type-II 高高项）**的最新可计算表述；
  取 `K = ⌊n^{1/3}⌋` 时低段预算为 `3 n^{2/3} log² n`（Wave 2B 已记入），
  取 `K = 1` 时为 `≈ 2√n log²n`。

### 2.4 `goldbach-lean-tools` 技能（**方法论资产，建议直接移植**）

`SKILL.md` 把"从已核验引理派生可导入工具模块"的全流程固化下来，要点：

1. **选题**：只从已核验结论出发，把只对某个具体参数成立的引理**推广成带参数定理**，
   可复用定义/引理放在公开的 `_aux` 命名空间（这才是别人真正会 `import` 的东西）。
2. **静态守卫红线**（代码与注释都算）：禁用 `"`、`«»`、`x%y`（改 `Nat.mod`）、
   `native_decide`/`bv_decide`、非 `@[simp]` 属性、`axiom`/`sorry`/`admit`/`opaque`/`partial`/`unsafe`、
   `notation`/`macro`/`syntax`/`elab`/`attribute`、以 `#` 开头的命令、独立的
   `Lean`/`IO`/`Meta`/`System`/`FS`/`Process`/`Lake`/`Elab`/`EIO` 词；
   `set_option` 只允许 `maxRecDepth|maxHeartbeats|synthInstance.maxSize|synthInstance.maxHeartbeats N in`；
   文件 ≤ 2 MiB；社区依赖闭包（直接+间接）≤ 16。
3. **快速开发循环**：`import Mathlib` 每次 `lake env lean` ≈ 200 s ⟹
   **先在 `lean/scratch/` 用定向 `import Mathlib.<模块>` 写草稿（≈10 s/轮）**，定稿后再写正式模块。
4. **四步本地核验**（`verify_tool.py`）：守卫 + 闭包 → `lake build` → `#print axioms`（只允许三条标准公理）
   → 可选 import 冒烟。脚本还处理了沙箱里 `GIT_CONFIG_*` 注入损坏与无法捕获子进程输出的情形。
5. **Mathlib API 陷阱清单**（本项目实测，对我方同样适用）：
   - `intervalIntegral.norm_integral_le_of_norm_le_const` 必须写成 `refine (… ?_).trans_eq ?_`，
     写成 `have h := … ?_` 会卡在 `IsLocallyFiniteMeasure` 实例上；
   - `Continuous.intervalIntegrable` 需要显式 `(μ := volume)`；
   - 当前名称是 `Set.indicator_of_notMem`（不是 `indicator_of_not_mem`）；`Real.log_nonneg : 1 ≤ x → 0 ≤ log x`（不是 iff）；
   - 积分 Hölder `integral_mul_norm_le_Lp_mul_Lq` 要显式 `(p := 2) (q := 2)` 且指数写 `(2 : ℝ)`，
     否则 `isDefEq` 超时；`^ (2 : ℝ)` 与 `^ 2` 之间用 `Real.rpow_two` 转换；
   - `simp only [pow_two]` 会把定义里的 `(Nat.log 2 (n+2))^2` 一并展开，破坏与已核验命题的匹配。
6. **安全发布**：不碰用户工作树——用 `git worktree add --detach <临时目录> origin/main`，
   只把新增文件复制进去提交；**不要把长命令接到 `Select-Object -First N` 之类的截断管道上**
   （管道提前结束会杀掉 git，留下锁死的 worktree）。

> ✅ **我方行动项**：把 2–5 条并入我方 Lean 工作规范（`research_hub/scripts/README.md` 与
> 后续 CEL/Track A 模块的写作模板）；本库已有 `CEL_Demo.lean` 等零 Mathlib 证书，可按同一守卫自检。

### 2.5 `276a9e6` 之后的工具模块（截至 main@`20c66ae`，共 16 个）

| 提交 | 时间 (+08:00) | 新增模块 |
|---|---|---|
| `500123a` | 11-29 23:43 | `ConvolutionBasics`（卷积对称性 / Cauchy–Schwarz / 支撑截断）、`HighWeightMajorUpperToGoldbach`（主弧下界 + 截断权主弧上界 + 预算 ⟹ 单点素数对） |
| `794261a` | 11-30 00:04 | `MajorBilinearSupport`（**主弧侧**双线性型：弧长界、ℓ¹ 上界、截断权的主弧转移） |
| `cd175d0` | 11-30 00:25 | `HighWeightMajorUpperFromFull`、`ConvolutionAlgebra`、`PhasePeriodicity`、`PrimeWeightBasics` |
| `dbf7945` | 11-30 01:15 | `MajorArcResidueSplit`（指数和按模 `q` 的剩余类拆分）、`LogPowerLittleO`（`n^a (log n)^m = o(n)`，`a<1`）、`BudgetLittleO`（**`K+1 ≤ n^{1/3}` 时截断预算是 `o(n)`**，把逐点判据变成 eventual 结论） |

> 🎯 **趋势判读**：该仓库正在把圆法主线**逐层"工具化"**——次弧（`MinorBilinearSupport`）、
> 主弧（`MajorBilinearSupport` / `MajorArcResidueSplit`）、权（`WeightArcSplit` / `PrimeWeightBasics`）、
> 卷积代数（`ConvolutionBasics` / `ConvolutionAlgebra`）、渐近（`LogPowerLittleO` / `BudgetLittleO`）。
> **这是一套"可组合的圆法工具箱"**，与我方 Track A 的 `frontier-type2-dyadic-matrix` 高度互补：
> 我方提供**奇偶预算 / 切换序列**侧的框架，对方提供**主次弧估计**侧的模块化引理。
> ⚠️ 但**全部 16 个模块自述"尚未进入线上受信模块索引"**（`verified-imports.json`），线上 `import` 仍需平台登记。

### 2.6 与我方路线相关的其他新事实

- `L-goldbach-linnik-twelve-*` **七题链**已在 main 上全部验证（见 §3.6）。
- `L-goldbach-beaumont-central-local-prediction` **在 main@`20c66ae` 的 `research/gaps.json` 中仍列为开放**，
  而同仓 `BeaumontCentralLocalPredictionRefute` 已无条件证伪（Wave 2A 已发现）。
  **本轮已按契约把本库状态改判为"已证伪"**（见 §4）。

---

## 3. `Visio-Vanitas/buchstab-switching` `feat/one-plus-one-v436@00452dc`（v3）源码级解构（只读）

### 3.1 提交结构与信任边界

`00452dcaecaf65745301ae0013a5e173d2c97699` · Visio Vanitas · 2026-11-29 05:12:57 +08:00
"feat(1+1): v3 all-range 1A (C=3), 1B (C1=2, 21/20, 1 for X>=4.05), and elementary Linnik-Goldbach K=12"

- 改动全部是**新增**（`--name-status` 无任何非 `A` 状态；`paper/` 目录在该分支顶端不存在——
  浅克隆无法追溯其删除发生于哪个提交，故 INDEX 中"被删除的 `paper/` 5 个文件"一项**本轮无法结案**）。
- 顶层定理全部在 `OnePlusOne/Main.lean`，**三条解析前提**集中在 `OnePlusOne/External/Premises.lean`：

| 前提（`Prop` 结构字段，**零 `axiom`**） | 内容 | 条件 |
|---|---|---|
| `EmpiricalGoldbachBase` | `4 ≤ N ≤ 4·10¹⁸` 的偶数都是两素数之和 | OHP 2014（已发表） |
| `FouradicLaplaceCirclePremise` | `E(Y) − E(Y/4) ≤ 1.45·√Y·(log Y)³`（`Y ≥ 4e18`） | **GRH** |
| `FejerShortIntervalPositivityPremise` | 存在非负权 `W` 使 `[X, X+(log X)²]` 上的 Goldbach 加权和 `> 0`（`X ≥ 4e18`） | **RH** |
| `LinnikCircleAboveBridgePremise` | `N > (2¹³−2)·2⁶¹ + 4e18` 的偶数有**恰好 12 项**的正幂 2 表示 | **GRH** |

- **信任边界判定**：
  - `1+1/VERIFICATION_a477ae93.md` 是**第三方**（@Timtim00214，2026-11-28 23:39）写的独立验证日志，
    但它验证的是 **v2（K=18，commit `a477ae93`）**；**v3（`00452dc`）没有独立验证日志**，
    commit message 中的 "lake build 7412 jobs / comparator 22 targets" 是**作者自述**。
  - `comparator/` 目录（`leanchecker-paranoid` + `nanoda_bin` + 默认内核 + `sorryAx` 自挑战）**只覆盖无条件部分**
    （`ChallengeOnePlusOneReduction.lean` 183 行），即 §3.2 的那些引理；解析前提不在比较器射程内。
  - **结论**：v3 的无条件部分可信度较高（可被第三方重放），**三条解析前提仍是"数值证书 + 外部 Prop"**，
    本库立场不变：**未独立构建 = 未采信**。

### 3.2 无条件部分（Lean 已证，**可被我方直接吸收的四个部件**）

#### (a) Fejér-3 普适圆盘恒等式 `fejer3_universal_disk`（`Linnik/Reduction.lean:333-371`）

对**每个** `θ ∈ ℝ`，令 `F₃(θ) = (e(θ)+e(2θ)+e(4θ))/3`、`c = cos(2πθ)`：

```
(4/5)² − |F₃(θ) − 1/5|² = (2/45)(1−c)·[ 24(1−c)(c+5/8)² + 2(c+27/32)² + 103/512 ]  ≥ 0
```

- 证明：把 `cos 2t`、`sin 2t`、`cos 4t`、`sin 4t` 全部用倍角公式化为 `c` 与 `s` 的多项式，
  用 `s² = 1 − c²` 消去 `s`，**`ring` 闭合**；非负性由 `positivity`（`c ≤ 1`）。
- **零 `O(1/L)` 边界误差**：这是它相对于普通 Fejér 核的关键优势——`F₃` 的值域**严格落在**
  圆盘 `D_{1/5} = {|z − 1/5| ≤ 4/5} ⊂ {|z| ≤ 1}` 内，于是凸性给出
  `|(G̃_L(α) − 1/5)/(4/5)| ≤ 1`（`G̃_L` 为 `F₃(2^m α)` 的加权平均）。
- 由此得到 v3 的**带符号多项式权**：
  `P(z) = z^{12−d}·((z − 1/5)/(4/5))^d`（`d ∈ {7,8,9,10}` 逐块优化），`P(1) = 1`，
  在 `D_{1/5}` 上 `sup |Q| = M_unit = 1`（`Q = P/z²`）。
- ✅ **本轮独立复算**（`work/check_v3_absorb.py`，纯 `fractions`，`-I` 运行）：
  把恒等式两边都化为 `c` 的多项式后**系数逐一为零**（9 个系数全为 0），恒等式**精确成立**；
  数值网格上 `max |F₃(θ) − 1/5| = 0.800000000000`（在 `θ = 0` 取等）。

#### (b) 构造性二进制 Goldbach 桥梁 `binary_goldbach_bridge_of_K`（`Linnik/Reduction.lean:216-282`）

**定理**：对任意 `1 ≤ K ≤ 61`，在 `EmpiricalGoldbachBase` 下，每个偶数
`N ∈ [2K+4, (2^{K+1}−2)·2⁶¹ + 4·10¹⁸]` 都有**恰好 `K` 项**的正幂 2 表示（`N = p₁+p₂+∑_{i=1}^K 2^{k_i}`，`k_i ≥ 1`）。

**构造**：
1. `toPow2List b M`：把 `M < 2^b` 展开成 `[0, b)` 内的二进制指数表（`length ≤ b`，`∑2^k = M`）；
   精细引理 `toPow2List_length_le_pred`：`M ≤ 2^b − 2` 时 `length ≤ b−1`（**去掉全 1 的情形**）；
2. `padPow2ToLen m ks`：反复做 `2^k = 2^{k−1} + 2^{k−1}` 把列表**加长 `m` 项**且保持和不变、指数 `≥ 1`；
3. 取 `P = 2⁶¹ ≤ 4·10¹⁸ − 4`，`M = ⌈(N − 4·10¹⁸)/2⁶¹⌉`，则 `1 ≤ M ≤ 2^{K+1} − 2`，
   余数 `N − M·2⁶¹ ∈ [4, 4·10¹⁸]` 为偶 ⟹ 由 `EmpiricalGoldbachBase` 得 `p₁ + p₂`；
   把 `M` 的二进制指数整体 `+61`（`sum_map_pow2_shift`），再 `padPow2ToLen` 补到恰好 `K` 项。
4. `K = 12` 特化：`N_br(12) = (2¹³−2)·2⁶¹ + 4·10¹⁸ = 18,888,854,245,460,153,466,880 ≈ 1.888885×10²²`。

- ✅ **本轮独立复算**：2 万个随机偶数 `N ∈ (4e18+24, N_br(12)]` + 边界值（28, 30, 4e18+24, 4e18+26,
  4e18+2·2⁶¹, N_br−2, N_br）——**全部**满足：`len(ks) = 12`、`min k ≥ 1`、`∑2^k = M·2⁶¹`、
  余数偶且落在 `[4, 4·10¹⁸]`。
- **可吸收点**：这是一个**纯初等的"有限验证 → 全范围"放大器**：
  > 任何形如"所有 `N ≤ B` 的偶数都是两素数之和"的有限验证（**任意 `B ≥ 2⁶¹+4`**），
  > 都能立刻推出 `K = ⌈log₂((N−B)/2⁶¹)⌉` 级别的 Linnik–Goldbach 结论。
  我方可把它作为**新工具候选**（次目标）：它把"有限核验"与"渐近估计"之间的**交接常数**显式化，
  并给出 `N_br(K)` 的精确公式；`BudgetLittleO` 式的 `o(n)` 论证可与之组合。

#### (c) 4-adic 望远镜闭包（`Exceptional/DyadicClosure.lean`）

- `exceptional_all_range_of_fouradic`：`E(Y) − E(Y/4) ≤ C₄·√Y (log Y)³`（`Y ≥ 4e18`）
  ⟹ `ExceptionalSetProp (2·C₄) 3`（精确乘子 `∑_{k≥0} 2^{−k} = 2`，优于二进制的 `2+√2`）；
- `theorem_1A_of_fouradic`：取 `C₄ = 145/100 = 1.45` ⟹ `E(X) ≤ 3√X (log X)³`（`fouradic_multiplier_le_3`）；
- `fouradic_of_parseval_bounds`：把壳层界归约为 Parseval 型不等式
  `γ₀²Y²·(E(Y)−E(Y/4)) ≤ I_tot(Y) ≤ C₄·γ₀²Y^{5/2}(log Y)³`（**接口层**，解析核心仍是前提）。

#### (d) 短区间小范围闭包（`ShortInterval/FejerReduction.lean`）

- `three_halves_lt_log_six`：`e³ < 2.7182818286³ < 36` ⟹ `log 6 > 3/2` ⟹ `(log X)² > 9/4 > 2`（`X ≥ 6`）；
- `small_range_rat_past_six`：`6 < 4 + (21/20)(log 4)²`；`small_range_sharp_past_six`：`6 < 81/20 + (log(81/20))²`；
- `exists_goldbach_of_weighted_pos`：**任意非负权**的正加权和 ⟹ 区间内存在 Goldbach 偶数；
- `short_interval_all_range` / `_rat` / `_sharp`：把 `C₁ = 1`（`X ≥ 4e18`）的大范围前提与上述小范围闭包拼接，
  得到 `C₁ = 2` / `21/20`（`∀ X ≥ 4`）与 `C₁ = 1`（`∀ X ≥ 4.05`）。
- **可吸收点**：`exists_goldbach_of_weighted_pos` 是"**加权正性 ⟹ 存在性**"的通用接口，
  与 goldbach-proofs 的 `LogCorrelationIff` 同型；我方可用它把任何"带符号加权下界"结论
  直接转成存在性陈述，而不必重复做整数区间边界（`Nat.ceil`/`Nat.floor`）的繁琐论证。

### 3.3 解析核心的四个可借鉴技巧（**前提之内，作者自述 + 数值证书**）

| 技巧 | 内容 | 我方可借鉴之处 |
|---|---|---|
| **Weil–Cosine 零和上界** | `W_V(u) = (1−|u|/V)cos(πu/V) + sin(π|u|/V)/π`（`V=4.5`），`Ŵ_V(r) = 8π²V cos²(rV/2)/(π²−(rV)²)² ≥ 0`，`σ_V² = π²/V²`；`Ŵ_V` 在 `[0, 3π/V]` **严格递减**（`g'(x)<0` 的两段积分/显式论证），**消除区间依赖损失** | 我方做显式零点上界时同样可用"非负 Fourier 变换 + 单调性"替代 BMOR 低高度损失 |
| **联合符号包络 `h_T(U)`** | `h_T(U) = (1+U²)^{−1/4}√(2/cosh πT)·cosh(T arctan U)`；**不拆开两个符号分别取 sup**；结构引理：`g_exact(T;U_hi)` 对 `T` 严格递减；`f_T(U)=2T tanh(T arctan U) − U` 严格凹 ⟹ `T ≤ 1/√2` 时最大值在 `U=0`，否则在唯一正根 `U*(T) ∈ (0,2T)` | 任何"Gamma 因子 × 零点余项"的显式上界都可用这一**二变量包络**压常数 |
| **u→0 精确包络** | `q ≤ u_min·Q_D` 时 `q` 在 `qT ≤ πZ/Q_D < √Z` 中**恒等消去**，把 BMOR/Amberger 主斜率从 `1/π` 降到 `0.5/π`，同时覆盖非主特征与 `χ₀`（ζ） | 与我方 `L-goldbach-finite-major-phase-bmor-three-ranges` 的"小模数 ψ 界常数核对"直接相关 |
| **一行 Parseval 减法** | `∑_{q≤Q₀} μ²(q)/φ(q) = ∑_{q≤Q₀} μ²(q)/q ∏_{p|q}(1+1/p+…) ≥ ∑_{n≤Q₀} 1/n ≥ log(Q₀+1) > q₀ log Z`（**无条件**）⟹ `∫_𝔐|M|² ≥ ½(1−(π²c₂)^{−1})q₀Z log Z` | ⭐ **无条件恒等式**，我方可直接用于任何显式主弧 `L²` 下界（Wave 3 的 B13 / 中央例外集幂节省） |

另：**Amberger (2026, arXiv:2510.27444v5 Cor 2)** `|N_ζ(T) − (T/2π)log(T/2πe)| ≤ 0.097 log T + 4.807`（`T ≥ 1`）
把 Bochner `L²` 推导中的常数从 `21` 降到 `10`，`C_{E2}` 从 `28.0916` 降到 `19.8664/19.8665`。
⚠️ 该文**未在本库登记**，下一轮应先验检索并核对其证明（Prior-Art Search Gate）。

### 3.4 短区间 1B 的证明骨架（RH 条件）

1. **He Li 的一行下界**：若 `(X, (1+δ)X]` 内无 `p₁+p₂`，则对每个 `z ∈ (0, X/2)`，
   `Δθ(z)·Δθ(X−z) = 0`；取 `a = Δθ(X−z)/(δ(X−z))`、`b = Δθ(z)/(δz)`，则 `ab = 0` ⟹
   `(a−1)²+(b−1)² = (a+b−2)² + 2(a+b) − 2 ≥ 2(a+b) − 2`；
2. **闭式 `m_W` 下界（零求积）**：`W_V'' ≥ −π²/V²`、`W_V(0)=1`、`W_V'(0)=0` ⟹ Taylor
   `W_V(u) ≥ 1 − (π²/2V²)u²` ⟹ `m_W(3√L) ≥ 1 − 2e^{−3√L} − 2.120182/L`；
3. **Weil 显式公式 + Schur 解耦 + Barner–Weil**：`‖A‖²_ω ≤ ∑_γ |c(γ)|² R(γ)`，
   主比值 `1 + (−4 log L − 2(log π − i₁) + O((log L)²/L))/L`（**严格递减增益 `−4 log L/L`**）；
   对偶 Weil 的 `Γ` 项因 `F_n(0) = 0` 被压到 `≈ 10⁻¹⁶`；
4. **一次性单调性**：`L·(RHS − LHS)` 的每个正项对 `X ≥ 4e18` 严格递减且 `−4 log L → −∞`
   ⟹ `L·(RHS−LHS) ≤ −11.45 < 0`（所需 `C₁ ≤ 0.7188 < 1`）**一致成立**。
- **可吸收点**：第 2 步的"**二阶导下界 ⟹ 闭式积分下界**"是一个零求积的通杀技巧；
  第 4 步的"**乘以 `L` 后逐项单调**"是显式常数收尾的标准套路（与我方 Mertens 链的"导数自由左端点桥"同族）。

### 3.5 ⭐ K=12 的交叉形式化：goldbach-proofs 的 `LinnikTwelve*` 链（**非独立**）

goldbach-proofs main 上已有**七题链**并全部验证合入：

| 模块 | 规模 | 内容 |
|---|---|---|
| `LinnikTwelveAllEvenGrh` | 3.1 KB | **主结论**：GRH + `E(4e18)=0` ⟹ `∀ N ≥ 28` 偶数，`∃ p q, ∃ a : Fin 12 → ℕ, N = p+q+∑_{i<12} 2^{a i + 1}` |
| `LinnikTwelveHighRangeGrh` | 2.7 KB | 高区（`N > N_br(12)`）GRH 版本 |
| `LinnikTwelveAllRangeReduction` / `HighRangeReduction` | 1.4 / 3.2 KB | 组合引理 |
| `LinnikTwelveBinaryBridge` | 9.1 KB | 二进制桥梁（对应 §3.2(b)） |
| `LinnikTwelveUnsplitUpper` | 19 KB | 不可拆分元组上界 `U`（初等） |
| `LinnikTwelveWeightedLowerGrh` | **2.08 MB** | **解析核心**：GRH 下存在 `7 ≤ d ≤ 10` 使 `U < W`（依赖 11 个 `Conjectures.Cuts.*` 模块） |

- 其依赖的两个 Cut 任务 `Task24f96fe2b619ebde398d2004`（`L ≤ 139`，79 KB）与
  `Task10b86040b7f5796cc8c8e536`（`L ≥ 140` 尾部，1.70 MB）**都是已验证的完整定理**
  （`linnik_tail_U8_lt_Wth8`），条件只有 GRH。
- **但 `research/gaps.json` 明确写道**："上游 Lean 归约与零浮点证书见 **Visio-Vanitas/buchstab-switching 的 `1+1/` 目录**"。
  即：这是**同一上游的第二次形式化**（同一 Fejér-3 多项式 `P(z)=z^{12−d}((z−1/5)/(4/5))^d`、
  同一 `c = 101/800`、同一 `L ∈ [71,139]`/`L ≥ 140` 切分），**不是独立第三方验证**。
- **判读**：K=12 结论现在有**两个 Lean 形式化**（Visio `1+1/`：解析部分为外部 `Prop`；
  goldbach-proofs：解析部分在平台内核下证出），可信度高于单侧自述，
  但**数值证书（`certify_linnik_r.py`，3,495 行）的正确性仍无独立审计**——
  它是整个 K=12 结论的**唯一未形式化环节**。**这正是我方下一轮的最高价值核验目标**。
- ✅ **本轮实测线上受信索引**（`https://www.goldbach.tech/verified-imports.json`，2026-11-30 02:43 抓取，
  共 **6,164** 个模块，其中 `Conjectures.Goldbach.*` **1,025** 个）：
  **7 个 `LinnikTwelve*` 模块全部已登记为受信可导入模块**（即 K=12 全偶数 GRH 结论已过平台核验）；
  而 §2.5 的 **16 个工具模块一个都未登记**（与作者自述一致）——它们目前只能通过仓库源码使用。

---

## 4. 本轮对 `INDEX.md` / `NEWS_WATCH.md` 的合流刷新（改动清单）

| 文件 | 改动 |
|---|---|
| `INDEX.md` §1.4 | 里程碑表第 4 行（1+1.9）补"本轮独立构建"结果；第 7 行（subfish）补 1+1.9 链状态；第 9 行（Linnik K=12）补"goldbach-proofs 第二次形式化（非独立）" |
| `INDEX.md` §1.5 | Track A 外部前提清单修订：`buchstab-switching` k2 现为 **N ≥ 4×10¹⁸ 全覆盖 + `External.SmallEvenPremise` 一条**；新增"Visio v3 三条解析前提"条目 |
| `INDEX.md` §2 | 新增"可吸收工具"小节：`RepresentationWeightBridge` / `WeightArcSplit` / `BudgetLittleO` / `MajorArcResidueSplit`（对方工具箱）、`fejer3_universal_disk` / `binary_goldbach_bridge_of_K` / `exists_goldbach_of_weighted_pos` / 一行 Parseval 减法（我方待吸收） |
| `INDEX.md` §3.2 | `L-goldbach-beaumont-central-local-prediction` **改判"已证伪"**（同仓 `BeaumontCentralLocalPredictionRefute` 无条件证伪；上游 `gaps.json` 仍列为开放 = 数据未更新） |
| `INDEX.md` §5 | （无需改动：Amberger arXiv:2510.27444v5 已在 §5.1 登记；本轮只在其上追加"待先验检索/核对"的待办） |
| `INDEX.md` §7 | 待办勾销/新增（见 §5） |
| `NEWS_WATCH.md` | **追加**「Wave 4C · 2026-11-30 02:20–03:xx」一节：4 链接巡检（goldbach-proofs +5 常规验证提交；其余 3 链接无变化）+ 本轮三项解构结论 |

---

## 5. 遗留问题与新增待办

**P0**
- [ ] **在专用构建机完成 subfish 1+1.9 独立编译**（`≥ 32 GB RAM` 或 `64 GB` 页面文件、独占、≈ 2.3 h）：
      命令序列见 `workspaces/…/work/build_1p19.ps1`，进度日志见 `work/build_1p19.clean.log`；
      完成后补 `lake env lean Goldbach/OnePlusOneNineChecks.lean` 与 `#print axioms`
- [ ] **独立审计 `1+1/scripts/certify_linnik_r.py`（3,495 行）**——K=12 的唯一未形式化环节；
      重点：69 个有限块 `L ∈ [71,139]` 的最坏余量 `0.0255`（L=71）与 `L ≥ 140` 的 Collatz–Wielandt 尾部
- [ ] 跟踪 goldbach-proofs 的 `LinnikTwelveWeightedLowerGrh`（2.08 MB）在**本库独立环境**的可编译性
      （平台工具链 4.36.0 + Mathlib `fc4f59e5`）
- [ ] 核实 `1+1/` **v3** 是否出现独立验证日志（目前只有 v2 的 `VERIFICATION_a477ae93.md`）

**P1**
- [ ] 先验检索并核对 **Amberger arXiv:2510.27444v5**（`C_{E2} ≤ 19.8665` 的来源）
- [ ] 把 `RepresentationWeightBridge` / `WeightArcSplit` / `exists_goldbach_of_weighted_pos`
      作为**零依赖 / 单依赖模块**移植进我方 Lean 工作区（Track A 卡点 C 的可计算表述）
- [ ] 把 `goldbach-lean-tools` 的**静态守卫红线 + Mathlib 陷阱清单**并入本库 Lean 规范
- [ ] 评估"二进制桥梁 + `BudgetLittleO`"能否把**我方已有的有限核验**放大成全范围 Linnik–Goldbach 型结论（新工具候选）

**P2**
- [ ] `paper/` 5 个文件的删除时点（需完整历史克隆，本轮浅克隆无法判定）
- [ ] 16 个工具模块进入 `verified-imports.json` 的时点跟踪

---

## 6. 说明与限制

- **ai4s-local MCP 本轮不可用**：会话启动时该服务器 `CONNECTION_CLOSED`（工具未挂载），
  因此本轮**未能**执行"只读检索高价值开放研究目标"。下一轮若恢复，可补做 `catalogue_stats` /
  `list_available_tasks` / `search_tasks` 的只读巡检（严禁领题或提交）。
- 本轮所有外部仓库均为**独立浅克隆**（`workspaces/…/work/intel/`），**未对受保护本地仓库执行任何写操作**。
- `C:/temp/gl19` 构建目录在交卷前已按契约**彻底删除**（见 §1）。
