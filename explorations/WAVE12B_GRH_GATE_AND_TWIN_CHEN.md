# Wave 12B — `goldbach-proofs#6836`/`#6841`（GRH 判题门控）& `ChenPairAdmissibleShifts` / Cut `Taska94d…` & Visio `Our Proof` 第 2–3 节 Lean 重建 / `feat/twin-chen`

- 审计日期：2026-11-30（Wave 12B，`job_f02c3771_att_1`）
- 审计方式：**只读**。临时克隆 `C:\temp\w12b_gp`（`--filter=blob:none --no-checkout`，稀疏检出"除 `lean/Migrated` 外全部"，另按需检出 `lean/Migrated/lsernau/grh-lean/grh_show_term/src`）、`C:\temp\w12b_visio`（检出 `origin/main` = `fd72934e`；`feat/twin-chen` 用 `git show`/`git grep` 读，另开过 `C:\temp\w12b_twin` worktree，已由子代理删除）。**未触碰** `D:\hajimi\buchstab-switching`、`goldbach-work*`、`our-proof-work`；`D:\hajimi\research_hub\repos\The-global-1-plus-2-Goldbach-conjecture`（Our-Proof 原仓，`d5de7d8`）仅读取。
- 脚本（可复跑）：`work/scripts/{closure_scan.py,closure_dep_trace.py,scan_grh_src.py}`（前两个沿用 Wave 7B/10A 版本）；产物 `work/scripts/{w12b_chenpair.json,w12b_cut_a94d.json,scan_grh_src.json}`；Lean 探针 `work/lean_replay_probe/`；子代理报告 `work/subagent_reports/visio_twin_chen.md`（780 行）。
- **本轮未对任何大工程做 Lean 构建**（L2 一律标"未复现"）。唯一的 Lean 编译是 30 行的 `work/lean_replay_probe/Probe.lean`（Lean 4.36.0，无 Mathlib），用来**实测** `CheckLemma` 在"GRH 模块不是工程模块"时的内核回放行为（§1.5）。
- 时间基准：GitHub API 时间均为 UTC；北京时间 = UTC+8。

---

## 0. 结论摘要（TL;DR）

1. **`#6836`（已合并，`da00c4e5`）接通的既不是 `Adapter/GRH.lean`，也不是 compact 版或 `riemann-hypothesis`，而是 `lean/Migrated/lsernau/grh-lean/grh_show_term/src` 的 `Lib.*` / `New.*` / `Main` / `Statements` 四个入口**（`lean/lakefile.toml:38-42`（注释 :34-36） 新增 `[[lean_lib]] name = "GRH"`，`srcDir = "Migrated/lsernau/grh-lean/grh_show_term/src"`）。`Main.lean` 的五条结论（`riemannHypothesis`、`riemannZeta_eq_zero_re`、`LFunction_ne_zero_of_half_lt_re`、`LFunction_eq_zero_re`、`LFunction_eq_zero_re_of_isPrimitive`）成为任何判题证明**无需任务登记**即可 `import` 的"基础模块"。
2. **但合并后的真实信任边界并没有被放宽**——门控有三道，`#6836` 只开了第一道：
   - ① GitHub 侧 guard（`outside-guard.mjs`）放行 `import Main/Statements/Lib.*/New.*`，且**不占 16 个社区模块名额**；
   - ② 生产开关 `GOLDBACH_GRH_ENABLED=1` 仍默认关闭（仓内无任何地方设置该变量；线上 `join-zh.txt:50` 仍写"生产 Jenkins 暂停 GRH 核验"）；
   - ③ **核验器 `CheckLemma` 的 `projectRoots` 在 `da00c4e5` 上仍是 `[ResearchSupport, Conjectures, CheckerSuite]`**（`lean/CheckLemma.lean:54`），GRH 模块属"非工程模块"→ 其常量既不进 `consts` 也不进内核环境 `kenv`。**我用 Lean 4.36.0 最小复现实测：任何真正使用 GRH 常量的证明会在 `libEnv.replay consts` 处抛 `(kernel) unknown constant '…'`，即 `REJECTED (kernel)`**；只有"import 了但没用"的空导入能过。
   ⇒ **`#6836` 之后的状态是"半开门"：guard 放行、生产开关关闭、核验器拒绝**。`#6841`（开放，`+5/−2`，只改 `CheckLemma.lean` 的 `projectRoots`）才是把 GRH 常量真正送进内核的那一步。
3. **`#6841` 的理由陈述与代码不符**（重要纠错）：它说"不加入的话，验证器会把 GRH 的 olean 当作锁定的第三方库直接信任：不会重新送进内核、遍历公理也覆盖不到（`sorryAx` 不会被发现）"。实测与读码都表明**不存在这种"静默信任"路径**：`verifyLoaded` 的 `checked` 只查 `kenv`（= Mathlib + Defs 内核环境 + 重放后的工程常量），非工程模块的常量在 `kenv` 里根本不存在，`walk` 会记为 `missing` 或在 `replay` 阶段直接触发内核 `unknown constant`。**未加 `#6841` 时是"拒绝"，不是"信任"**。`#6841` 的真实作用是让 GRH 依赖型证明**变得可被接受**（并顺带纳入公理遍历）。
4. **合并 `#6836` 使 `main` 的 catalogue 发布流水线失败**：`da00c4e5` 的 check-runs 为 `site release: success`、`no-legacy-namespace: success`、**`Goldbach CI / catalogue release: FAILURE`（Jenkins `goldbach-isolated-catalogue #857`）**；前一个提交 `d46b3760` 两者皆 success。根因（结构上可定位，未见 Jenkins 日志）：`deploy/jenkins/run-catalogue-revision.sh:36-41` 把归档的 `lakefile.toml` 过滤掉 `GRHCompact`/`Conjectures` 后与**受信基线** `/opt/goldbach-ci/lean-replay/lean/lakefile.toml` 逐项比较，而 `#6836` 新增的 `GRH` 库不在过滤名单里 → 基线未更新前必然不等；`run-grh-revision.sh:23` 对 `lakefile.toml` 做整文件 `cmp`，同理。PR 自述"上线还需要新的 Jenkins 受信基线"——**但合并发生在基线更新之前**。
5. **`AGENTS.md` 与 `join-zh.txt` 口径冲突**：`#6836` 把 `AGENTS.md` 改成"生产已开放 GRH 模块"，而同仓 `deploy/join-zh.txt:50`（线上同文）仍写"生产 Jenkins 暂停 GRH 核验"。
6. **`ChenPairAdmissibleShifts`（`7c8c923a`，5,846 行，`@xilin3`）L1 通过、L3 干净，但承重消费 `FrontierNoSiegelZero`**：主定理逐字等于 `research/gaps.json` 的冻结陈述（仅差外层括号）；闭包 11 模块 / 181,889 行，0 `sorry`/0 `axiom`/0 `native_decide`；**主定理 → `FrontierNoSiegelZero` 存在 14 步依赖链**（`main_shift_bound → slice_bound_shift → block_saving_shift → physical_block_shift → Taskbce6.physical_windows → prime_window → logprime_rows → small_conductor_prime_intervals → primitive_interval_family → nonprincipal_window_zeros → low_conductor_zero_mass → nonprincipal_log_region → FNSZ`，消费点 `Taskbce67d4a088a33fc40a0cd0d.lean:17873`）。即它继承了 Wave 8A/9A 的结论：**条件于未评审的"无 Siegel 零点"断言**。
7. **Cut `Taska94d632967570e9e5d4aeac8`（`f2fde0ca`，9,941 行，`@qeeweew`）是干净的自包含显式计算**：陈述 `∀ x ∈ [10⁸, 10¹⁰], |ψ(x) − x| ≤ 0.94·√x ∧ 0 ≤ x`；只 import 20 个 Mathlib 模块，闭包 = 自身，0 禁用构造；647 处 `by decide`（内核判定，无 `native_decide`）、475 处 `omega`。它是 `L-goldbach-mertens-tail-js32`（PR #5780）的第 2 个子命题（`program=foundation`, `track=explicit-sieve-analytic-inputs`, `depth=3`）。对我方 1+1 无直接价值；作为显式 Mertens 尾链的砖块，可与我方 Mertens 系列 cut 对照。
8. **Visio `main@fd72934e`（PR #20 合并）新增的 `83a689c5` 只记录了"GRH 条件版"的 Lean 重建**：Our-Proof `d5de7d8` 的 `lake build ChenSections`（375 模块，约 27 分钟，4 核 / 15 GB，Lean 4.35.0 + Mathlib `56a0058`）通过；`#print axioms` 对 `section_two_under_grh` / `section_three_under_grh` 仅三条标准公理；`AuditCore` 输出 "The core proofs use the explicit GRH input."。**无条件版 `ChenSections.CheckedUpstream`（经 `grh-lean@72fead1`）未复现**（2 小时上限内编到约 729/1601 个 GRH 模块），因此 `Audit.lean`（2,064 条定理全量审计）与 `leanchecker` 都没跑。**Visio 仓内只有 4 个日志/摘要文件 + 2,631 行部分构建日志，没有任何 Lean 源码**——可复现性完全依赖对方仓。
9. **`feat/twin-chen@446f6ce7` 是"移植 + 条件归约"，不是新数学**：主定理 `twin_chen_explicit_of_premise` / `twin_chen_infinite_of_premise` 给出"**无穷多素数 p 使 Ω(p+2) ≤ 2**"（Chen 素数），前提是 `DirichletLNonvanishingRightOfHalf` **加一条未被证明的新前提 `TwinRayEnclosurePremise X₀ c`**（`X₀`、`c` 是自由参数，顶层定理**没有任何数值门槛**）；17 个文件 0 禁用构造；**孪生定理不是从 k2 定理推出的**（balance 是不同对象）；无 CI、无 PR、无构建证据、无公理清单。奇偶墙：**同型受阻**（`N−p` → `p+2` 只是平移，`Ω(p+2)=q₁q₂` 仍被算作"好"）。
10. **分支在审计期间两次前进**：`7d21b145`（09:29Z，加 `k2/scripts/twin/certify_twin_grh.py` + 858 行 JSON 证书，README 自述 "ASSUMED, not derived for twins: rem_b = 9/500 … no twin Lean proof exists yet"）与 `41e9cda`（09:35Z，把 Our-Proof `section-2-3-lean` 整树拷入 `twin-ourproof/`（436 文件 / 67,526 行）并新增 `TwinSections/`（18 文件 ≈ 106 KB），给出 **GRH 下 `log x ≥ 4600` 的孪生 Chen 定理**：`0.0059·𝔖(2)·x/log²x < #{p ≤ x : p 素, p+2 平方自由, Ω(p+2) ≤ 2}`）。`41e9cda` 同样**无任何构建证据**。

---

## 1. 目标 A.1 — `goldbach-proofs#6836`（已合并）与 `#6841`（开放）

### 1.1 元数据（GitHub API 实取）

| 项 | `#6836` | `#6841` |
|---|---|---|
| 标题 | Open the judged proof gate to the completed GRH module | Send the GRH modules through the kernel again |
| 状态 | **closed / merged**，`merged_at = 2026-11-30T09:06:57Z`（17:06:57 北京时间） | **open**，`mergeable_state: clean`，创建 `09:09:12Z` |
| 作者 / 分支 | `CGandGameEngineLearner`（lifesize），`open-grh-module` → `main` | `CGandGameEngineLearner`（lifesize1），`grh-kernel-replay` → `main` |
| head / merge commit | `e4b92dfa` / **`da00c4e59eadd024cde432dade169c6cebc454d9`** | `2b30f41f6907b9dd339842c5708e373a19359110`（base = `da00c4e5`） |
| 规模 | 1 commit，**+79 / −14，7 文件** | 1 commit，**+5 / −2，1 文件**（`lean/CheckLemma.lean`） |
| check-runs | `site release: success`；**`catalogue release: FAILURE`**；`no-legacy-namespace: success` | 仅 `no-legacy-namespace: success`（无 Jenkins 判题） |
| 评论 / review | 0 / 0 | 0 / 0 |

`#6836` 的 7 个文件（`git show da00c4e5 --stat`）：

| 文件 | ± | 作用 |
|---|---:|---|
| `lean/lakefile.toml` | +10 | 新增 `[[lean_lib]] name = "GRH"`（:37-42）：`srcDir = "Migrated/lsernau/grh-lean/grh_show_term/src"`、`globs = ["Lib.+", "New.+"]`、`roots = ["Main", "Statements"]`、`moreLeanArgs = ["--tstack=400000"]` |
| `.github/scripts/outside-guard.mjs` | +18/−5 | **导入允许列表**：新增 `GRH_SRC`（:23）、`GRH_MODULE_RE`（:24）、把 `Lib.*`/`New.*`/`Main`/`Statements` 并入 `MODULE_RE`（:25）、`PROJECT_RE`（:171）、`BASE_ROOT_RE`（:172）；`checkImports`（:98）放行 GRH 模块；新增 `sourcePath(baseDir, m)`（:177-179）把 GRH 模块解析到 `lean/Migrated/...`；`closure` 的 `read`（:279）改用 `sourcePath` |
| `.github/scripts/outside-guard.test.mjs` | +24 | 3 条新测试（GRH 模块可导入 / compact 与 `Challenge`/裸根被拒 / `sourcePath` 与 closure 归类）。**仓内没有任何 workflow 运行这些测试**（`grep node --test` 0 命中） |
| `deploy/jenkins/verdict_manifest.py` | +15/−1 | `MODULE` 正则（:7-10）与新 `GRH_MODULE`（:15）；新增 `trusted_source(project, module)`（:22-25），manifest 读取受信模块源码时 GRH 模块走 `Migrated/...` |
| `deploy/jenkins/verify_proof.py` | +3/−3 | 两处 `read_source`（:194-195、:513-514）改用 `trusted_source` |
| `deploy/jenkins/prepare_proof.py` | +8/−4 | `check_grh_imports`（:26-35）：开关开→直接 return；关→拒绝 `ResearchSupport.GRH*` **或** `GRH_MODULE.fullmatch`；报错文案由 "temporarily unavailable" 改为 "unavailable" |
| `AGENTS.md` | +1/−1 | "生产暂时关闭 GRH 核验" → "生产已开放 GRH 模块（`grh_show_term`）：证明文件可直接 `import Main`（五个主结论）以及 `Statements`、`Lib.*`、`New.*`，无需任务登记；`grh-compact_show_term` 和 `Challenge` 不可导入" |

### 1.2 精确回答"接通了哪个 GRH 模块"

- **是** `#6782` 迁入的 `lean/Migrated/lsernau/grh-lean/grh_show_term/src`（完整版，803 个 `.lean` / 480,074 行 / 30.6 MB），入口 `Main`（`import New.Main`）与 `Statements`（`import Mathlib`）。
- **不是** `lean/Migrated/Adapter/GRH.lean`（`PlattGRH` / `FiniteRH` / 三元哥德巴赫适配层未被 `lakefile.toml` 引用，`#6836` 的 diff 里没有 `Adapter`）。
- **不是** compact 版：`grh-compact_show_term` / 主仓 `ResearchSupport.GRHSource`（795 文件）既不在 `GRH` 库的 `srcDir` 下，也被 `GRH_MODULE_RE` 显式排除（`GRHCompact`、`GRHCompact.New.Main` 被测试断言拒绝）。旧路径 `ResearchSupport.GRH` 仍保留原机制（gap 显式列出 `ResearchSupport.GRH` 时才可 import `ResearchSupport.GRHSource.*`，`outside-guard.mjs:98`）。
- **不是** `riemann-hypothesis` 仓的 481 模块 vendored 子集。
- `Challenge.lean`（5 处 `sorry` 的挑战文件）位于 `grh_show_term/` 根、在 `src/` 之外，**不是** `GRH` 库的模块，且 `GRH_MODULE_RE.test('Challenge') === false`。

`Main.lean` 逐字（`git show HEAD:lean/Migrated/lsernau/grh-lean/grh_show_term/src/Main.lean`）：

```lean
-- The proof is Levent Alpöge's, with Claude.
import New.Main
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
```

`Statements.lean`（17 行，只 `import Mathlib`）定义 `RiemannZetaZerosOnLine`、`DirichletLNonvanishingRightOfHalf`、`DirichletLZerosOnLine`、`PrimitiveDirichletLZerosOnLine` 四个 `Prop`。**L1 判定**：五条结论中 `riemannHypothesis` 直接用 Mathlib 的 `RiemannHypothesis`，其余四条是这四个 Mathlib 词汇谓词——**不是**空洞改写。**陈述环境**（`CheckLemma` 的 `stmtEnv` = `Mathlib` + `ResearchSupport.Defs`）**不能**引用 `Statements` 的定义，所以冻结命题必须用 Mathlib 词汇写出（`#6841` 自述也确认这一点）；`RiemannHypothesis`（Mathlib 形式）可直接用。

**构建选项一致性**：上游 `grh_show_term/lakefile.toml` 的 `[leanOptions]`（`autoImplicit=false`、`relaxedAutoImplicit=false`、`maxSynthPendingDepth=3`、`pp.unicode.fun=true`、`maxHeartbeats=4000000`）与主仓 `lean/lakefile.toml` 的 `[lean_lib.leanOptions]` **逐项相同**，Mathlib 同为 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，工具链同为 `v4.36.0`，`--tstack=400000` 一致。⇒ 迁入主包后编译语义不变。

**规模与干净度**（`work/scripts/scan_grh_src.py`，剥离嵌套注释/行注释/字符串后）：803 文件 / 480,074 行；`theorem` 1,538、`lemma` 16,624、`def` 3,312；`sorry` / `admit` / `axiom` 声明 / `native_decide` / `opaque` / `unsafe` / `partial` / `extern` / `implemented_by` / `skipKernelTC` / `ofReduceBool` / `trustCompiler` / `sorryAx` / `maxHeartbeats 0` **全部 0**。`import Main` 的本地闭包 = **全部 803 个模块**（`Statements` 单独闭包 = 1）。最大源文件 97,565 B（`New/OneLift/FalseLifts/BottomOfTower.lean`），**无一超过 guard 的 2 MiB 上限**（`read(m)` 不会因此返回 null）。

### 1.3 判题门控全链路（谁在什么时候拒绝什么）

```
PR（恰好新增 1 个 lean/Conjectures/<C>/<M>.lean，≤2 MiB）
 └─ outside-guard.mjs pr            : 路径/模式/大小/树一致性
 └─ outside-guard.mjs gap-of-file   : 任务存在、file/module 一致、statement 非空
 └─ outside-guard.mjs imports       : import 只能是 Mathlib.* / gap 列出 / 【新】GRH 模块
 └─ prepare_proof.check_grh_imports(build-imports.json)   ← 开关 ②：GOLDBACH_GRH_ENABLED != "1" 则拒绝
 └─ outside-guard.mjs closure       : 走 import 闭包；GRH 模块算 base（不占 16 个 outside 名额），源码在 lean/Migrated/…
 └─ prepare_proof.check_grh_imports(base-imports.txt)    ← 同上，覆盖传递依赖
 └─ verify_proof.check_cache        : 受信基线必须已有 base-imports 每个模块的 .olean（import Main ⇒ 803 个）
 └─ 沙箱内编译提交文件（30 min / 16 GiB / 4 CPU），基线 olean 只读挂载
 └─ checklemma <module> statement.txt check   ← 开关 ③：内核重放 + 公理遍历 + 陈述核对（20 min / 16 GiB）
```

关键代码事实：

- `CheckLemma.lean:54`（`da00c4e5`）：`def projectRoots : List Name := [`ResearchSupport, `Conjectures, `CheckerSuite]`；`isProject m = projectRoots.contains m.getRoot`。
- `CheckLemma.lean:1027-1048`（`run`）：`full ← importModules #[{module := mod}] (trustLevel := 0)`；对每个 `isProject m && !stmtModules.contains m` 的模块把**全部常量**收进 `consts`；非工程模块的常量**不收**。
- `CheckLemma.lean:934-937`：`kenv ← libEnv.replay consts`，`libEnv = (Mathlib + ResearchSupport.Defs).toKernelEnv`。`Lean.Replay.replay` 只把 `newConstants` 里的声明送内核，`replayConstant` 对不在 `remaining` 里的依赖**不做事**（假定已在 env 中），依赖缺失时内核报 `unknown constant`。
- `CheckLemma.lean:938-946`：`checked n = kenv.find? n`（外加 unsafe/partial 过滤）——**没有任何回退到 `full`（导入环境）的路径**。
- `CheckLemma.lean:954-962`：`walk checked mod` 的 `missing` 非空 → `REJECTED (kernel): … rests on constants the kernel never accepted`；`sorryAx` → `REJECTED (sorry)`；白名单外公理 → `REJECTED (axiom)`。

### 1.4 信任边界判定

| 状态 | guard | 生产开关 | 核验器 | 净效果 |
|---|---|---|---|---|
| `#6836` 之前 | 拒绝 `import Main` 等 | 关 | 拒绝 | GRH 完全不可用 |
| **`da00c4e5`（现状）** | **放行** | 关（线上文案仍"暂停"） | **拒绝**（`unknown constant`） | **半开门**：无 GRH 依赖的"空导入"可过；真正用 GRH 的证明被内核拒绝 |
| `da00c4e5` + 开关 `=1` | 放行 | 开 | **仍拒绝** | 同上（开关只影响 prepare 阶段） |
| `#6841` 合并后 + 开关 `=1` | 放行 | 开 | **接受**，且 GRH 的 803 模块全部重放内核、公理遍历覆盖 | 信任基 = Mathlib + Defs + 社区证明 + **Alpöge/Claude 的 GRH 证明**（全部沙箱内核重放，仅 3 标准公理） |

**结论**：
1. `#6836` **本身没有**把未评审的 GRH 变成无条件前提——它只拆掉了 guard 这一层；生产开关仍关，且核验器在 `#6841` 之前会拒绝任何真实依赖。**"放行未评审 GRH 作为无条件前提"这件事要到 `#6841` 合并 + `GOLDBACH_GRH_ENABLED=1` + 新受信基线三者齐备才真正发生。**
2. `#6841` 之后，从**形式化**角度看是强的：GRH 的 803 个模块、21,474 条声明会在每次判题时于 `runsc` 沙箱里被内核重新检查，`sorryAx`/额外公理不可能漏网（PR 自述端到端测试 ACCEPTED、manifest 完整，但**未公布重放耗时与内存**）。剩余风险是**数学层面**的：这条 480k 行的 GRH 证明源自 Alpöge + Claude，**无人类数论专家评审**，且有公开争议（`lsernau/grh-lean#4` 指控"重命名变量隐藏循环论证"）。因为陈述就是 Mathlib 的 `RiemannHypothesis`，内核通过意味着"形式证明存在"，而不是"数学界已接受"。
3. 与我方 Wave 6C / 8B / 9A / 12A 口径**一致且无需升级**：`12A-E1` 的判定（"不得把 GRH 已被形式化证明当作事实引用"）继续有效；本轮新增的精确化是"**goldbach-proofs 主站上也还没到那一步**——门控是半开的，核验器仍在拒绝"。若 `#6841` 合并且生产开启，则主站判题将开始承载"条件于未评审 GRH"的定理（最直接的候选是把 Visio k2 的 `DirichletLNonvanishingRightOfHalf` 前提用 `Main` 兑现），届时任何引用主站"已判决"结论的下游必须区分"内核已验"与"数学未评审"。

### 1.5 Lean 4.36.0 最小复现（实测）

`work/lean_replay_probe/`（无 Mathlib，4 个文件）：`Base.lean`（陈述库）、`Ext.lean`（`theorem ext : 1 = 1 := rfl`，扮演 GRH 模块）、`B.lean`（`import Ext` + `theorem b : 1 = 1 := ext`，扮演判题证明）、`Probe.lean`（逐行照搬 `CheckLemma` 的 `run`/`verifyLoaded` 逻辑：收集工程模块常量 → `libEnv.replay` → `checked = kenv.find?` → 依赖遍历）。

```
== run 1 (roots=[B]; Ext 非工程模块 = 合并后 #6836 的状态)
collected project constants: [b]
REPLAY THREW (CheckLemma 会打印 REJECTED (kernel)): while replaying declaration 'b':
(kernel) unknown constant 'ext'
== run 2 (roots=[B,Ext] = #6841 的状态)
collected project constants: [ext, b]
replay OK; kenv has Ext.ext = true; walked 12 constants; missing = []
```

⇒ **未加 `#6841` 时，使用 GRH 常量的证明被内核拒绝（不是被静默信任）**；`#6841` 的自述理由（"否则会把 olean 当锁定第三方库直接信任、`sorryAx` 不会被发现"）**与代码不符**——这是一个需要登记的纠错点（12B-E1）。`#6841` 的实际收益是"让 GRH 依赖型证明可被接受 + 纳入公理遍历"。

### 1.6 `#6841` 的可行性风险（未验证）

- `verify_proof.py:21` `KERNEL_VERIFY_SECONDS = 20 * 60`，沙箱 `--memory 16g --memory-swap 16g --cpus 4`（:110）。`#6841` 之后 `import Main` 的每次判题都要在内核里重放 **803 个模块 / 480,074 行 / 21,474 条声明**（外加全部辅助定义），并且 `check_cache` 要求受信基线预置 803 个 `.olean`。
- 参照量级：上游 README 称 `grh_show_term` **编译**需 v4.35.0 / 24 GB / 1–2 h@12 核；Our-Proof 的 `grh-build.log` 显示 `Main` 构建为 9,849 jobs。内核重放通常比 elaboration 快，但 16 GiB 上限是否足够、20 分钟是否够，**本轮无法验证**（本机 15 GB RAM，未构建）。PR 自述"记录内核重放耗时与内存"但未给出数字。
- 另一个未验证风险：`CheckLemma.lean:1045-1047` 的 `redeclares` 检查——若 GRH 某模块声明了 Mathlib/Defs 已有同名常量且不是"同陈述定理"，则**所有** import 该模块的判题都会被拒。PR 自述其 `import Main` 端到端测试 ACCEPTED，暗示 `Main` 闭包内无致命冲突；我未独立复核（需要 Mathlib `fc4f59e5` 环境）。
- 附带风险：`GRH` 库的 `srcDir` 在 `lean/Migrated` 下，而 `deploy/jenkins/prepare-site-revision.sh:38-41` **把 `lean/Migrated` 整目录从归档中剔除**（"No site, catalogue or website check reads the Migrated snapshot"）。归档缺 `Migrated` 时 `lakefile.toml` 仍声明该库——归档侧只被 `tomllib` 读，不触发 Lake；但任何对归档做 `lake` 配置/构建的路径都会遇到缺失 `srcDir`。

### 1.7 仓库状态：合并 `#6836` 后 `main` 的 CI 是坏的

| commit | 时间 (UTC) | check-runs |
|---|---|---|
| `da00c4e5`（#6836） | 09:06:56 | site release **success** / **catalogue release FAILURE**（`goldbach-isolated-catalogue #857`）/ no-legacy-namespace success |
| `f2fde0ca`（Cut） | 09:06:25 | formal Lean verdict success / no-legacy-namespace success |
| `d46b3760`（#6837） | 09:00:59 | site release **success** / catalogue release **success** / no-legacy-namespace success |
| `ab4ce21b`（#6782，`lean/Migrated`） | 07:36:23 | catalogue release **success** / site release success |

- `da00c4e5` 是最近 10 个 `main` 提交里**唯一**带失败检查的提交，且它是唯一改动 `lean/lakefile.toml` 的提交。
- 结构性根因（与全部观察一致；Jenkins 日志不公开，**未直接验证**）：`run-catalogue-revision.sh:36-41` 的 `catalogue_config()` 只过滤 `GRHCompact`/`Conjectures`，新增的 `GRH` 库不在名单里，于是"归档的 lakefile"≠"受信基线的 lakefile"→ `SystemExit`。`run-grh-revision.sh:23` 对 `lakefile.toml` 做整文件 `cmp`，`merge_proofs.py:32` 把 `lakefile.toml`/`CheckLemma.lean` 列为 `TRUST_FILES`，同理依赖基线同步。
- 也就是说：`#6836` 把"需要新受信基线才能工作"的状态带进了 `main`，而基线更新"不在本 PR 内"。**在基线更新前，`main` 的 catalogue 发布处于失败态**（站点发布仍成功）。

### 1.8 文档/配置不一致

- `AGENTS.md`（`#6836` 改）："生产已开放 GRH 模块（`grh_show_term`）……无需任务登记"。
- `deploy/join-zh.txt:50`（未改；线上 `https://www.goldbach.tech/join-zh.txt` 同文）："生产 Jenkins 暂停 GRH 核验。请使用 Mathlib 和已验证社区模块及题目允许的其他导入。"
- 线上首页 `https://www.goldbach.tech/` 的 GRH 区块仍写旧机制："任务允许导入 ResearchSupport.GRH 时，可以提交使用这五条定理的 Lean 证明。"
- `verified-imports.json`（线上实取，723,367 B，**6,228** 个模块）**不含**任何 `Lib.*`/`New.*`/`Main`/`Statements`（`allow_verified_imports` 只认 `PROOF_MODULE` = `Conjectures.X.Y`，符合预期）。

---

## 2. 目标 A.2 — `Conjectures.Goldbach.ChenPairAdmissibleShifts`（`7c8c923a`）与 Cut `Taska94d632967570e9e5d4aeac8`（`f2fde0ca`）

### 2.1 `ChenPairAdmissibleShifts`

**元数据**：commit `7c8c923af0e35777873fa89522756c23686e74d3`（2026-11-30 16:22:51 +0800，author `xilin3`，"Verify L-goldbach-chen-pair-admissible-shifts"，Task desk run `1796026375162743`）；单文件 **5,846 行**；check-runs：`formal Lean verdict: success`、`no-legacy-namespace: success`。

**任务登记**（`research/gaps.json`）：`id = L-goldbach-chen-pair-admissible-shifts`，`challenge_only: true`，`imports: []`，`track = progressions`，`program = correlation`，`source = https://arxiv.org/html/2508.16400v1#S1`。

**主定理逐字**（`ChenPairAdmissibleShifts.lean:5831-5838`）：

```lean
theorem Conjectures.Goldbach.ChenPairAdmissibleShifts :
  (let ok := fun (n : ℕ) (h k : ℤ) => ∀ l : ℕ, Nat.Prime l → ∃ a : ℤ, ¬ (l : ℤ) ∣ a*(a+h)*((n : ℤ)-a)*((n : ℤ)-a+k);
   let good := fun (n : ℕ) (h k : ℤ) => ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p+q=n ∧ 1 < (p : ℤ)+h ∧ 1 < (q : ℤ)+k ∧
     ((p : ℤ)+h).toNat.primeFactorsList.length ≤ 2 ∧ ((q : ℤ)+k).toNat.primeFactorsList.length ≤ 2;
   ∀ H : ℕ, ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∃ X₀ : ℕ, ∀ X : ℕ, X₀ ≤ X → ∀ h k : ℤ, h ≠ 0 → k ≠ 0 → Even h → Even k →
     (h.natAbs : ℝ) ≤ (Real.log (X : ℝ))^H → (k.natAbs : ℝ) ≤ (Real.log (X : ℝ))^H →
     let bad := fun n : ℕ => Even n ∧ ok n h k ∧ ¬good n h k;
     ((@Finset.filter ℕ bad (Classical.decPred bad) (Finset.Icc 4 X)).card : ℝ) ≤ (X : ℝ)^(1-δ))
```

**L1 判定：PASS**。程序化比对（去空白）显示定理陈述与 `gaps.json` 的 `statement` **逐字相同**，仅差定理体外层的一对括号；`let ok`/`let good` 与内部 `okShift`（:175）/`goodShift`（:5488）定义逐字相同（`good` 里 `p+q=n` 对应 `p + q = T`）。

**数学内容**：对任意对数幂界的两个非零偶移位 `h, k`，在所有"局部可容许"（四个线性型 `a, a+h, n−a, n−a+k` 对每个素模都有允许剩余类）的偶数 `n ≤ X` 中，**不能**写成 `n = p + q`（`p, q` 素数）且 `p+h`、`q+k` 都是 `Ω ≤ 2` 的正整数的例外集 ≤ `X^{1−δ}`。取 `h = k = 2` 即"几乎所有偶数 `n` 可写成 `p + q`，且 `p+2`、`q+2` 都是至多两个素因子"（arXiv 2508.16400 定理 1.1 的双移位推广）。

**非空洞性检查**：
- `ok` 是实质条件但很弱（`l ≥ 5` 时四个剩余类必可避开；`l = 2` 在 `n, h, k` 皆偶时取 `a` 奇即可；`l = 3` 只排除少数组合，如 `h ≡ 1, n ≡ 0, k ≡ 2 (mod 3)`）。
- `good` 要求 `1 < p+h`、`1 < q+k`（保证 `.toNat` 有意义）且 `primeFactorsList.length ≤ 2`（带重数）。
- 内部 `main_shift_bound`（:5657）的滤集**不含 `Even n`**，但 `okShift` 对奇数 `n` 自动为假（`l = 2`：`a` 与 `a+h` 同奇偶、`n−a` 与 `n−a+k` 同奇偶，奇 `n` 时两对奇偶相反 ⇒ 乘积必偶），故不构成放宽或空洞。
- `δ` 无显式值：`slice_bound_shift`（:5510）给 `0 < v ≤ 1/4`，`main_shift_bound` 取 `δ = v/4`（⇒ `δ ≤ 1/16`）。**例外集指数不可显式**。

**L3 闭包**（`closure_scan.py`）：**11 个模块 / 181,889 行**，0 禁用构造命中（`sorry`/`admit`/`axiom`/`native_decide`/`opaque`/`unsafe`/`extern`/`implemented_by`/`skipKernelTC`/`sorryAx`/`trustCompiler` 全 0）；外部 import 185 个 Mathlib 模块。

```
ChenPairAdmissibleShifts (5,845 行)
 └─ Conjectures.Cuts.Taskbce67d4a088a33fc40a0cd0d (36,914)  ← 唯一项目依赖
     ├─ Conjectures.Goldbach.FrontierNoSiegelZero (8,916)   ★
     ├─ Conjectures.Goldbach.FrontierSkirtPolylogModuli (49,489)
     ├─ Conjectures.Cuts.Taske724d7d203de1af512de02c5 (18,449) → Conjectures.Goldbach.RoughFifthMass (45,328)
     ├─ Conjectures.Goldbach.B13BilateralVaughanReduction (10,004)
     ├─ Conjectures.Goldbach.UnconditionalMinorFiveSixths (3,421)
     ├─ Conjectures.Goldbach.FareyInitialSieveLower (2,743)
     └─ Conjectures.Cuts.Task15427979739773da697a0459 (107) / Task7f8e9af21a4b2d0d31b4f289 (673)
```

**重点追链：承重消费 `FrontierNoSiegelZero`**（`closure_dep_trace.py`，根 = 主定理）：

```
PROBE Conjectures.Goldbach.FrontierNoSiegelZero : REACHABLE, chain length 14
  5831  ChenPairAdmissibleShifts.ChenPairAdmissibleShifts
  5657  ChenPairAdmissibleShifts.main_shift_bound
  5511  ChenPairAdmissibleShifts.slice_bound_shift
  5296  ChenPairAdmissibleShifts.block_saving_shift
  4675  ChenPairAdmissibleShifts.physical_block_shift
 34727  Taskbce67….physical_windows
 30573  Taskbce67….prime_window
 28535  Taskbce67….logprime_rows
 21649  Taskbce67….small_conductor_prime_intervals
 21534  Taskbce67….primitive_interval_family
 21322  Taskbce67….nonprincipal_window_zeros
 17915  Taskbce67….low_conductor_zero_mass
 17869  Taskbce67….nonprincipal_log_region      ← `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（:17873）
  8957  FrontierNoSiegelZero.Conjectures.Goldbach.FrontierNoSiegelZero
```

从主定理可达的声明数：`Taskbce67…` 1,255、`RoughFifthMass` 1,503、`FrontierNoSiegelZero` **382**、`Taske724…` 108、`B13BilateralVaughanReduction` 66、`FareyInitialSieveLower` 77、`UnconditionalMinorFiveSixths` 111、`FrontierSkirtPolylogModuli` 22、`ChenPairAdmissibleShifts` 自身 209。

⇒ **结论**：`ChenPairAdmissibleShifts` 在形式上是 0 `sorry`/0 公理的机器验证定理，但**数学上条件于 `FrontierNoSiegelZero`**（Wave 8A/9A 已定级："条件于未评审手稿的机器验证版本"）。**不消费 GRH**（闭包内无 `GRH`/`Riemann` 模块；`GRH` 两个字样只出现在 `suspect_modules` 的关键词匹配里，来自 Mathlib 的 `LSeries`/`RiemannZeta` 模块名）。

**可复用性**：对 1+1 **无直接价值**（例外集而非全称陈述，且条件于 NSZ）。可复用的只有"双移位"外壳：`shiftNat`/`shiftClass` 的移位算术（纯 `omega`/`ring`）、`okShift`/`goodShift` 的局部可容许谓词与 `pairValue` 双线性权（:5495 的 `pairValue_zero_of_not_good`）。这些是筛法记账层，不触及奇偶墙；**不迁移**（我方已有更强的 FSS/符号筛实验台）。

### 2.2 Cut `Taska94d632967570e9e5d4aeac8`

**元数据**：`f2fde0ca298aaeef471af5fa7eac0b23fe556a25`（17:06:25 +0800，author `qeeweew`，"Verify L-goldbach-cut-a94d632967570e9e5d4aeac8"，desk run `1796027080156115`）；单文件 **9,941 行**；`formal Lean verdict: success`。

**Desk 任务描述**（`https://www.movan.tech/goldbach/api/desk/task?module=Conjectures.Cuts.Taska94d632967570e9e5d4aeac8`）：`kind = prove`；`gap.id = L-goldbach-cut-a94d632967570e9e5d4aeac8`；`program = foundation`；`track = explicit-sieve-analytic-inputs`；**`route_parent = L-goldbach-mertens-tail-js32`**；`cut_origin = {run 1795915913377418, pr 5780, head b435fd31…, position 2}`；`depth = 3`；`plain_statement`："Same upper bound, plus the redundant condition 0 ≤ x1."

**主定理逐字**（:9924-9925，与 desk `statement` 一致）：

```lean
theorem Conjectures.Cuts.Taska94d632967570e9e5d4aeac8 :
    ∀ (x1 : ℝ), (10 : ℝ) ^ (8 : ℕ) ≤ x1 → x1 ≤ (10 : ℝ) ^ (10 : ℕ) →
      |Chebyshev.psi x1 - x1| ≤ 0.94 * √x1 ∧ (0 : ℝ) ≤ x1
```

**L3**：`closure_scan` 闭包 = **仅自身**（9,919 行），外部 import 20 个 Mathlib 模块（`Mathlib.NumberTheory.Chebyshev` 等），**0 禁用构造**。证明风格（计数）：`by decide` **647**、`omega` 475、`ring` 116、`linarith` 103、`norm_num` 45、`native_decide` **0**、`sorry` **0**。文件头自述："two-sided walk on [10^8, 10^10] with 2388-rough 11-chunk C32 sieving, exact two-sided power milestones, 64-bit minimax curve records, and single-pass sub-tree curve auditing"，改编自 `Task8e2288900462483d83978c86`、`Task9d6da43c0f7be862d412495e`、`Task7297637066adea8289a754b2`，并移植 `Garald1/RSBounds@82d7a55`、`calr3/ternary-goldbach@192ca573`、`gersh/attested-compute@02846206`。

**判定**：干净的"attested compute"型显式 Chebyshev 界（有限区间 `[10⁸, 10¹⁰]`，常数 0.94），**无条件、无外部项目依赖、无证书文件**（证书以 `decide` 可判定的表内嵌在源码里）。对 1+1 无直接价值；对我方 Mertens/显式链路线是同源砖块（我方 `job_r13/r15/r17/r19/r21/r23` 系列 Mertens cut 可对照其"两侧游走 + 曲线审计"模板），**不迁移**（规模 1 万行、专用）。

---

## 3. 目标 B.1 — Visio `main@fd72934e`（PR #20）与 `83a689c5`「Our Proof 第 2–3 节 Lean 重建」

### 3.1 元数据

- PR `#20` "Our Proof 同行复现：论文复现小节定稿（数值部分）与祝贺"：**已合并** `2026-11-30T09:19:13Z`，merge commit **`fd72934eb8f22325e94febabcad540c9d6d66974`**；11 commits，+4,422/−10，28 文件；head `83a689c55c90f99d424c68e08cddaac0a5919044`（"paper(k2), docs: record the Lean rebuild of Our Proof Sections 2-3 (GRH-conditional version)"，2026-11-30 09:05:44Z，Co-Authored-By: Claude Opus 5.5）。
- `83a689c5` 的 8 个文件：`paper/k2/main.pdf`（重编译）、`paper/k2/main.tex`（+11/−7）、`peer-reproductions/our-proof-global-1plus2/README.md`（+8/−2）、`lean/SUMMARY.md`（+19）、`lean/auditcore.log`（+5）、`lean/auditgrh.log`（+6）、`lean/environment.txt`（+9）、`lean/build-partial.log`（+2,631）。
- **仓内没有任何新的 `.lean` 源文件**（`git ls-tree -r origin/main | grep -i chen` 只命中 `k2/BuchstabSwitchingTwin/Core/ChenPinch.lean`——那是 `feat/twin-chen` 的，不在 `main`）。

### 3.2 复现报告逐项核验（我方对 `main@fd72934e` 的日志做静态核对）

| 报告说法 | 证据文件 | 我方核对 |
|---|---|---|
| 对方仓 `Our-Proof/The-global-1-plus-2-Goldbach-conjecture @ d5de7d8`，目录 `section-2-3-lean` | `lean/SUMMARY.md`、`environment.txt` | ✅ 与我方本地镜像 `research_hub/repos/The-global-1-plus-2-Goldbach-conjecture`（HEAD `d5de7d8279fa…`）一致 |
| Lean 4.35.0 (`eb6cafb7`)、Mathlib `56a0058…`、grh-lean `72fead102f…` | `environment.txt` | ✅ 与对方仓 `lean-toolchain` / `lakefile.toml` / `lake-manifest.json` 一致 |
| `lake build ChenSections` 全部通过（375 模块，约 27 分钟，4 核 / 15 GB） | `SUMMARY.md`；`build-partial.log` | ⚠️ **部分可核**：`build-partial.log` 中 `Built ChenSections` **恰 375 行**，末条 `✔ [9702/9729] Built ChenSections (6.9s)`（:1955）；**0 个 `error`**、1,081 `✔` / 220 `⚠` / 695 条 warning（全是 "imports … designed for use with the module system"）。但该日志是**无条件版尝试**的日志（同时含 245 个 `New.*` + 484 个 `Lib.*` = **729** 个 GRH 模块，与 SUMMARY "编到约 730 个" 吻合），**没有 "Build completed successfully" 行**（被 2 小时上限终止）。条件版构建本身只有 SUMMARY 的文字陈述 |
| `#print axioms`：`section_two_under_grh` / `section_three_under_grh` 仅 `[propext, Classical.choice, Quot.sound]` | `lean/auditgrh.log`（2 行） | ✅ 日志逐字一致；无 `sorryAx`、无 `Lean.ofReduceBool` |
| `AuditCore`："The core proofs use the explicit GRH input." | `lean/auditcore.log` | ✅ 与对方仓 `AuditCore.lean` 逻辑一致（`run_cmd` 检查环境里**不存在** `riemannHypothesis` 与 `LFunction_eq_zero_re_of_isPrimitive`，否则 `throwError`） |
| 源码 grep 无 `sorry`/`native_decide` | `SUMMARY.md` | ✅ 我方独立复核：`section-2-3-lean` 全部 `.lean`（`ChenSections/` 375 文件 / 56,583 行 + 顶层 3 个）中 `sorry` 0、`native_decide` 0、`axiom` 0、`admit` 0（唯一 "admit" 是 docstring 里的 "admits"）、`opaque` 0、`unsafe` 0、`implemented_by` 0、`extern` 0；`partial` 的 7 处全在注释里（"partial summation"） |
| 未复现：`ChenSections.CheckedUpstream`（经 grh-lean），`Audit.lean`（2,064 条）与 `leanchecker` 未运行 | `SUMMARY.md`、`main.tex` | ✅ 诚实；`build-partial.log` 佐证（729/1601） |
| 依赖脚本的 codeload tar 被代理拦截，改用 git 按同一固定提交拉取 | `SUMMARY.md`、`environment.txt` | ✅ 记录了 `zeta 4704234 / PNT 16a8986 / LeanArchitect 9f3bb53 / zeta-23 cec57f9 / chen_theorem 11dcca8`（后者 sha256 校验） |

### 3.3 与 Our-Proof 原仓的源码对比（我方实读 `section-2-3-lean`）

**两条被重建的命题**（`ChenSections/Manuscript.lean`）：

```lean
def countedPrimes (N : ℕ) : Finset ℕ :=
  (Finset.range N).filter fun p => p.Prime ∧ 2 ≤ N - p ∧ Squarefree (N - p) ∧ (N - p).primeFactorsList.length ≤ 2

def LowerProposition : Prop :=            -- 第 2 节 prop:first-paper
  ∀ N : ℕ, Even N → 42.83 ≤ Real.log N → Real.log N ≤ 43 →
    0.008 * ((N : ℝ) / 6) * lowerProduct N < lowerWeight N

def UpperProposition : Prop :=            -- 第 3 节 prop:tail
  ∀ N : ℕ, Even N → 4600 ≤ Real.log N →
    0.0059 * singularSeries N * N / (Real.log N)^2 < (countedPrimes N).card

def HasRepresentation (N : ℕ) : Prop :=
  ∃ p m : ℕ, N = p + m ∧ p.Prime ∧ (m.Prime ∨ ∃ q r : ℕ, q.Prime ∧ r.Prime ∧ q ≠ r ∧ m = q * r)
```

`ChenSections/Final.lean`：

```lean
theorem section_two_under_grh (grh : GeneralizedRiemannHypothesis) : Manuscript.LowerProposition
theorem section_three_under_grh (grh : GeneralizedRiemannHypothesis) : Manuscript.UpperProposition
theorem lower_range_representation (grh) (N) (he : Even N) (hlo : 42.83 ≤ log N) (hhi : log N ≤ 43) : HasRepresentation N
theorem upper_range_representation (grh) (N) (he : Even N) (hlo : 4600 ≤ log N) : HasRepresentation N
```

`ChenSections/CheckedUpstream.lean`（无条件版）：`theorem manuscript_grh : GeneralizedRiemannHypothesis where riemann := riemannHypothesis; primitive_zero_on_line := LFunction_eq_zero_re_of_isPrimitive`（`import Main`，即 grh-lean），再给出无参数的 `section_two` / `section_three`。

**GRH 形式**：`ChenSections/GRHHypotheses.lean` 定义 `class GeneralizedRiemannHypothesis : Prop` = Mathlib `RiemannHypothesis` + 本原 Dirichlet 特征在临界带内零点 `Re = 1/2`（`χ.IsPrimitive`）。与 Visio k2 的 `DirichletLNonvanishingRightOfHalf`（半平面 `re s > 1/2` 非零形式）**不是同一表述**。

**与 Visio 自身 k2 的覆盖/松紧差异**：

| 维度 | Our-Proof `section-2-3-lean` | Visio k2（`BuchstabSwitchingK2`） |
|---|---|---|
| Lean 覆盖范围 | 仅 `[42.83, 43]`（1 个小区间）与 `log N ≥ 4600` | **`[4·10¹⁸, ∞)` 全程 Lean**（2,436 个内核验证有限格 + 纯 GRH 渐近尾段） |
| 中段 `[43, 4600]` | Python 有向舍入验证器，2,019 个闭区间（104 个 run），最小 margin 0.000011896 | 自家证书（`paper/k2`）+ Visio 的独立重实现 910 格（`189 ≤ log N ≤ 4600`），最小 net 0.00997 |
| 几乎素数约定 | `N − p` **平方自由**且 `Ω ≤ 2`（即素数或两个**不同**素数之积） | `Ω(N − p) ≤ 2`（带重数，允许 `q²`） |
| `m` 的下界 | `countedPrimes` 过滤 `2 ≤ N − p`（`m = 1` 被排除） | `main`/`#6782` 快照是 `0 < m`；`08193098` 已升级为 `1 < m` |
| 结论常数 | 第 2 节 `0.008·(N/6)·V_N`；第 3 节 `0.0059·𝔖(N)·N/log²N`；README 自述 Lean 用普通筛费用 `0.0402`、换筛费用 `2.1090+0.000007`（正文 `0.0420627` 更紧） | 证书净值 `net = budget − main − rem − endpoint > 0`（论文表：θ=0.47 时我方 0.009482 vs 对方 0.000296；θ=0.46 我方 0.006934） |
| 依赖 | Mathlib + 5 个外部依赖（`chen_theorem`、`zeta`、`PrimeNumberTheoremAnd`、`LeanArchitect`、`zeta-23`）+ 可选 grh-lean | **零第三方 Lean 仓依赖**（仅 `leanprover/lean4:v4.36.0` + Mathlib `fc4f59e5`） |

对方仓自带的验证物（`section-2-3-lean/verification/`，16 核 / 64 GB）：`build.log` "Build completed successfully (10431 jobs)"（含 `ChenSections.CheckedUpstream`）、`grh-build.log` "Build completed successfully (9849 jobs)"（`Main`）、`axioms.log` **AUDIT COUNT 2064**（逐条 `[propext, Classical.choice, Quot.sound]`）、`kernel.log`（376 个模块 `replaying …`）、`explicit-grh.log`、`source-check.log`（390 行 SHA256 OK）。**Visio 只复现了其中"条件版构建 + 两条定理的公理清单 + AuditCore"这一小部分。**

### 3.4 判定

- **已完成**：Our-Proof 第 2–3 节的 **GRH 条件版** Lean 形式化（`ChenSections`，375 模块）在独立环境（Lean 4.35.0 + Mathlib `56a0058`，4 核 / 15 GB）下可构建，两条主定理仅依赖三条标准公理，且 `AuditCore` 证明核心证明**没有**加载上游 RH/Dirichlet 临界线证明。这是对"条件版"的一次可信第三方复现。
- **未完成 / 留口**：① 无条件版（`CheckedUpstream`，把 Alpöge GRH 喂进去）**未复现**——因此对方"无条件 1+2"的头条结论**仍未被第三方复现**；② `Audit.lean`（2,064 条定理全量公理审计）与 `leanchecker` 未运行；③ 中段 `[43, 4600]` 仍只有 Python 证书；④ Visio 仓内**不含源码**，复现依赖对方仓 `d5de7d8` + 5 个外部依赖的固定提交（codeload 被拦截时改用 git）。
- **条件留口**（`GRHHypotheses`）：`GeneralizedRiemannHypothesis` 只对**本原**特征断言临界带零点；非本原特征需经 `L(s,χ) = L(s,χ*)·(因子)` 归约（对方仓 `DirichletZeros.lean` 等处理），我方未逐步核对。
- 对我方口径的影响：Wave 12A 的结论（PR #20 的 `indep-verifier` 不能作为"独立验证了 1+2"的证据）**不变**；本轮新增的是"Lean 侧只到 GRH 条件版"，且**条件版复现的常数与对方正文常数不同**（Lean 用 `0.0402`/`2.1090`，正文 `0.0420627`）——即对方手稿与 Lean 文本之间存在已自述的松紧差。

---

## 4. 目标 B.2 — `feat/twin-chen@446f6ce7`

> 详细版见 `work/subagent_reports/visio_twin_chen.md`（780 行，含逐条引理、逐条常数、移植相似度）；以下是我方复核后的要点。

### 4.1 元数据

- 分支 `origin/feat/twin-chen`，被审 commit **`446f6ce7a03abf4662d1cd70b5005933f3dafcc3`**（2026-11-30 09:09:10Z，author Claude，"twin: port Chen switching engine and remainder layer to p+2; conditional twin Chen theorem"）；父提交 `bf1bf3fa`（**旧 `main`**；`main` 现为 `fd72934e`，不是该分支的祖先）；17 文件 **+1,602**（16 个 `.lean` + `k2/lakefile.toml`）。
- **无 PR**（`pulls?head=Visio-Vanitas:feat/twin-chen` 为空）、**无 CI**（`check-runs total_count = 0`）、仓内无 `.github/`、分支与 `main` 的 `status` 为 pending/0。
- `k2/lakefile.toml` 只新增 `[[lean_lib]] name = "BuchstabSwitchingTwin"`；**不在 `defaultTargets`**，k2 barrel 也不 import 它 ⇒ 默认 `lake build` 不会编它。无 `#print axioms` 覆盖孪生模块。

### 4.2 主定理逐字（我方独立读取 `k2/BuchstabSwitchingTwin/Main.lean` 确认）

```lean
-- Main.lean:27-35
noncomputable def twinEnvelope (c : ℝ) (x : ℕ) : ℝ := c * (x : ℝ) / ((Nat.log 2 x : ℝ) + 1) ^ 2

def TwinRayEnclosurePremise (X₀ : ℕ) (c : ℝ) : Prop :=
  BuchstabSwitching.External.DirichletLNonvanishingRightOfHalf →
    ∀ x : ℕ, X₀ ≤ x → ∃ z y : ℕ, 2 ≤ z ∧ z ≤ y ∧ x + 2 ≤ y ^ 3 ∧
      twinEnvelope c x < ((switchingBalanceTwin x z y : ℚ) : ℝ)

-- Main.lean:39-42
theorem twin_chen_explicit_of_premise {X₀ : ℕ} {c : ℝ} (hc : 0 ≤ c)
    (hGRH : BuchstabSwitching.External.DirichletLNonvanishingRightOfHalf)
    (hPrem : TwinRayEnclosurePremise X₀ c) (x : ℕ) (hx : X₀ ≤ x) :
    ∃ p : ℕ, p.Prime ∧ ¬ p ∣ 2 ∧ ⌊twinEnvelope c x⌋₊ ≤ p ∧ p < x ∧ omegaMult (p + 2) ≤ 2

-- Main.lean:81-84
theorem twin_chen_infinite_of_premise {X₀ : ℕ} {c : ℝ} (hc : 0 < c)
    (hGRH : …DirichletLNonvanishingRightOfHalf) (hPrem : TwinRayEnclosurePremise X₀ c) :
    {p : ℕ | p.Prime ∧ HasAtMostTwoPrimeFactors (p + 2)}.Infinite
```

- **结论是"无穷多素数 p 使 Ω(p+2) ≤ 2"（Chen 素数 / 孪生版 1+2），不是孪生素数，也不是 `N = p + m`**。`HasAtMostTwoPrimeFactors n := n.Prime ∨ ∃ a b, a.Prime ∧ b.Prime ∧ n = a * b`（`LeanEval.lean:18-19`）。
- **前提两条**：`DirichletLNonvanishingRightOfHalf`（GRH）+ **新前提 `TwinRayEnclosurePremise X₀ c`**。`X₀`、`c` 是**自由参数**，顶层定理**没有任何数值门槛**（`4·10¹⁸` 只出现在不被主定理使用的 `Remainder/*` 死代码里）。
- **是否循环/空洞**：不字面循环（前提只谈筛 balance，不提 `goodTwin`/`omegaMult`），但**前提严格强于结论**——`switchingBalanceTwin_le_card_good`（已证）把 balance 正性转成好点计数；全部解析内容（`balance ≫ x/log²x`）都在前提里，而**分支内没有任何地方证明它**（`TwinRayEnclosurePremise` 全树 4 次出现 = 1 定义 + 1 docstring + 2 参数）。⇒ **纯条件归约**。
- **`0 < m` vs `1 < m`**：孪生陈述里没有 `m`；移位是 `p+2`，`goodTwin` 过滤 `¬ p ∣ 2` ⇒ `p ≥ 3`、`p+2 ≥ 5`（比 `1 < m` 强）。`LeanEval.lean:27` 的 `1 < n` 由 `omega` 在唯一调用点兑现。小瑕疵：无穷性陈述 `{p | p.Prime ∧ HasAtMostTwoPrimeFactors (p+2)}` 形式上容许 `p = 2`（`4 = 2·2`），不影响结论。

### 4.3 禁用构造

17 个文件剥离注释/字符串后：`sorry` / `admit` / `axiom` / `native_decide` / `opaque` / `implemented_by` / `extern` / `unsafe` / `partial` / `debug.skipKernelTC` / `maxHeartbeats 0` / `sorryAx` / `Lean.ofReduceBool` / `trustCompiler` = **0**（5 处原始命中全是 docstring 里的 "zero-`sorry`"、"external"、"admits"）。

### 4.4 移植 vs 新增

- 归一化逐行相似度（对 k2）：`Core/ChenPinch.lean` 82.0%、`Core/TriplesInjectivity.lean` 76.6%、`Sieve/Soundness.lean` 71.3%、`Sieve/Lemma21Hook.lean` 64.7%、`Sieve/Defs.lean` 62.5%。
- 真正新增的：`TriplesInjectivity` 只多了 `2 ≤ p₁p₂p₃`（8 行）；`Soundness` 多两条**新陈述**（`exists_good_ge_of_lt_card` 与定量 `n ≤ p`）；`LeanEval.lean`（100 行）与 `twinEnvelope_unbounded`（`Main.lean:52-77`，`(2k+1)²/4ᵏ → 0` 的真实证明）。`Remainder/*`（626 行）多由偶数层经 `π(x) − ω(x) ≤ π(x) − 1` 重推。
- **孪生定理不是从 k2 定理推出的**：两者的 balance 是不同对象（`switchingBalance1p2WithS4` vs `switchingBalanceTwinWithS4`；B-集 `{N − p₁p₂p₃}` vs `{p₁p₂p₃ − 2}`），无迁移。
- 死代码：`Remainder/*`、`Sieve/Lemma21Hook`、`Core/TriplesInjectivity` 在自身之外**零引用**；`Main.lean:3` 的 `import …Remainder` 未使用。

### 4.5 数值常数与证书

- `446f6ce7`：**无任何证书/数据文件**。
- 后续 `7d21b145`（09:29:12Z，+1,121）：`k2/scripts/twin/certify_twin_grh.py`（194 行，Decimal）+ `data/certified_twin_grh_frontier.json`（858 行）+ README。JSON 摘要：`C2 ∈ [0.660161530508, 0.660161860590]`、`singular_series_2C2 ∈ [1.320323061017, 1.320323721180]`；`parzen δ=1/25` 首格 `exp10 = 390, beta = 9/100, main_lb = 11.097755, err_ub = 11.097437, net_lo = 0.000318, pass`；`first_varweight` `exp10 = 320, net_lo = 0.007149, pass`，`n_sqfree_multisets_verified = 7863`；float-interval 线给 **`L0 = log x0 = 190`（x₀ ≈ 3.2·10⁸²）**，`L ∈ [190, 318.43]` 25 段 hybrid，最小 `net = +2.4e-5`。**README 自述**："ASSUMED, not derived for twins: rem_b = 9/500, the B-set dispersion remainder … **no twin Lean proof exists yet**"。这些数值**不接 Lean**（该 commit 的 Lean 侧只改 docstring）。

### 4.6 对 1+1 奇偶墙的启发边界

- 结构上是**同一台筛**：`N − p` → `p + 2` 只是平移；点态权、切换权 `(1/2)`、`y³` 约束、S₄ bonus 全部相同。`Ω(p+2) = q₁q₂` **被算作"好"**，`Ω = q₁q₂q₃` 才进 B-集扣除——这正是 Chen 切换。要推到 `Ω(p+2) ≤ 1`（孪生素数）必须排除 `q₁q₂`，而这恰是线性筛/Selberg 筛的奇偶盲区。
- 没有任何 `Ω ≤ 1` / "p+2 为素数" 的中间目标或引理；切换参数 `z, y`、`S₄` bonus 只改常数与余量符号，**不改奇偶结构**。
- 即使把 `TwinRayEnclosurePremise` 证出来，得到的也只是"无穷多 Chen 素数"——**1+2 级别**（且该结论在文献中通常被视为 Chen 1973 的已知孪生版；本轮未做先验检索核实出处），不是孪生素数猜想，更不是 1+1。

### 4.7 审计期间分支两次前进（合同 tip 之后）

| commit | 时间 (UTC) | 内容 |
|---|---|---|
| `7d21b145` | 09:29:12 | 见 §4.5：Decimal 证书器 + 858 行 JSON + README；Lean 侧仅 docstring |
| `41e9cda` | 09:35:06 | `twin-ourproof/`：把 Our-Proof `section-2-3-lean` **整树拷入**（436 文件 / 67,526 行，含 `ChenSections/`、`verification/`、`certificates/`、依赖脚本；README 声明"Reused with the consent of the Our-Proof authors"）+ 新库 `TwinSections/`（18 文件 ≈ 106 KB）。主结果（`TwinSections/Final.lean`）：`twin_section_three_under_grh (grh) : ∀ x, 4600 ≤ log x → 0.0059·𝔖(2)·x/log²x < (twinCounted x).card`，其中 `twinCounted x = {p ≤ ⌊x⌋ : p 素, 2 < p, p+2 平方自由, Ω(p+2) ≤ 2}`；推论 `twin_chen_exists_under_grh`（`x ≥ exp 4600` 时存在这样的 p）与 `chen_theorem_under_grh`（`{p | p.Prime ∧ HasAtMostTwoPrimeFactors (p+2)}.Infinite`）。做法："ChenSections/ is unchanged and is reused with the shift role N := 2 and the length role N := X"。**无构建证据**（无 CI、无日志、无公理清单） |

`41e9cda` 的意义：把"孪生 Chen"从"自由参数的条件归约"推进到"GRH 下 `log x ≥ 4600` 的具体阈值定理"，复用了对方已复现过的第 3 节上端筛。**仍未触及奇偶墙**（目标仍是 `Ω(p+2) ≤ 2`），且其正确性完全依赖 `TwinSections/UpperBranchComplete.lean` 等 18 个新文件能否编译——本轮未构建。

---

## 5. 对我方主目标 / 工具链的行动建议

1. **GRH 总闸门口径不变**：继续把 Dirichlet GRH 记为"未评审外部声明"。本轮新增可执行判据：引用主站"已判决"结论时，检查其 `rests_on` manifest 是否含 `Main`/`Statements`/`Lib.*`/`New.*`；在 `#6841` 合并且生产开启之前，主站**不可能**产出 GRH 依赖型的 ACCEPTED（核验器会拒绝），所以目前主站上任何 ACCEPTED 结论都**不**依赖 Alpöge GRH——这是一个可用来给下游结论定性的硬事实。
2. **跟踪三个触发点**：① `#6841` 合并；② Jenkins 受信基线更新（`catalogue release` 恢复 success 是最直观的信号）；③ `join-zh.txt` / 首页文案从"暂停 GRH 核验"改为新机制。三者齐备 = 主站开始承载"条件于未评审 GRH"的判题。
3. **`ChenPairAdmissibleShifts` 登记为"NSZ 条件"**：与 `ChenSquareTargets`/`ChenOppositeShifts`/`ChenCubicResidueSummands`/`ChenSparseCubicTargets` 同类（Wave 9A/10A 已登记），**不迁移**；其 14 步链可作为"例外集类定理也承重消费 NSZ"的又一实例。
4. **Cut `Taska94d…` 归档**：显式 ψ 界 `[10⁸, 10¹⁰]`、`0.94√x`、自包含 `decide` 证书；与我方 Mertens cut 同源，**不迁移**，可作为"两侧游走 + 曲线审计"模板的参考。
5. **Visio 侧**：若我方要引用"Visio 复现了 Our-Proof 的 Lean"，必须写明**只复现了 GRH 条件版**；`CheckedUpstream`（无条件）与 `Audit.lean`/`leanchecker` 均未复现。`feat/twin-chen` 目前**不可引用为定理**（无构建、无 CI、前提未证），但 `41e9cda` 值得在下一轮跟踪其是否编译通过。
6. **新增红旗 2 条**：12B-E1（`#6841` 理由与代码不符）、12B-E2（`#6836` 合并后 `main` 的 catalogue 发布失败，基线未同步）。

---

## 6. 未验证项（如实记录）

- 未构建 `grh_show_term` / `ChenSections` / `BuchstabSwitchingTwin` / `twin-ourproof`（本机 15 GB RAM；GRH 需 24 GB / 1–2 h@12 核）。
- `#6841` 之后"803 模块内核重放"的耗时/内存是否落在 20 min / 16 GiB 内——**未验证**（PR 未公布数字）。
- GRH 模块与 Mathlib/Defs 的 `redeclares` 冲突——**未验证**（PR 自述端到端 ACCEPTED）。
- `da00c4e5` catalogue 失败的 Jenkins 日志不公开；根因判断基于脚本结构 + 提交时间线，**未直接验证**。
- `GOLDBACH_GRH_ENABLED` 在生产 Jenkins 主机上的实际取值——仓内与线上文案均无法确定（`join-zh.txt` 说"暂停"，`AGENTS.md` 说"已开放"）。
- `ChenPairAdmissibleShifts` / Cut 的判题记录只核对了 GitHub check-run 结论（`formal Lean verdict: success`），未复跑判题。
- `Our-Proof` 第 2–3 节非本原特征的 GRH 归约、`TwinSections` 的正确性——只读源码，未逐步核对。

---

## 7. 复现方法

```bash
# 1) 只读克隆（不触碰受保护本地仓）
git clone --filter=blob:none --no-checkout -c core.longpaths=true \
  https://github.com/CGandGameEngineLearner/goldbach-proofs.git C:/temp/w12b_gp
cd C:/temp/w12b_gp && git config core.sparseCheckout true
printf '/*\n!/lean/Migrated/\n' > .git/info/sparse-checkout && git read-tree -mu HEAD   # HEAD = da00c4e5
printf '/*\n!/lean/Migrated/\n/lean/Migrated/lsernau/grh-lean/grh_show_term/src/\n' > .git/info/sparse-checkout && git read-tree -mu HEAD
git fetch -q origin pull/6841/head:pr6841

git clone --filter=blob:none --no-checkout -c core.longpaths=true \
  https://github.com/Visio-Vanitas/buchstab-switching.git C:/temp/w12b_visio
cd C:/temp/w12b_visio && git checkout -q origin/main        # fd72934e

# 2) 门控 diff 与 CI
git -C C:/temp/w12b_gp show da00c4e5 ; git -C C:/temp/w12b_gp show pr6841
curl -sS -A "hajimi-research-bot" https://api.github.com/repos/CGandGameEngineLearner/goldbach-proofs/commits/da00c4e5/check-runs

# 3) GRH 源树扫描 + 闭包
python -I scripts/scan_grh_src.py C:/temp/w12b_gp/lean/Migrated/lsernau/grh-lean/grh_show_term/src scripts/scan_grh_src.json

# 4) L1/L3：ChenPairAdmissibleShifts 与 Cut
python -I scripts/closure_scan.py C:/temp/w12b_gp scripts/w12b_chenpair.json Conjectures.Goldbach.ChenPairAdmissibleShifts
python -I scripts/closure_dep_trace.py C:/temp/w12b_gp scripts/w12b_chenpair.json \
  Conjectures.Goldbach.ChenPairAdmissibleShifts nonprincipal_log_region Conjectures.Goldbach.FrontierNoSiegelZero
python -I scripts/closure_scan.py C:/temp/w12b_gp scripts/w12b_cut_a94d.json Conjectures.Cuts.Taska94d632967570e9e5d4aeac8

# 5) CheckLemma 行为探针（Lean 4.36.0，无 Mathlib）
cd work/lean_replay_probe && export LEAN_PATH="$PWD"
lean -o Base.olean Base.lean && lean -o Ext.olean Ext.lean && lean -o B.olean B.lean
lean --run Probe.lean          # roots=[B]   → replay 抛 unknown constant（即 #6836 现状）
lean --run Probe.lean both     # roots=[B,Ext] → replay OK（即 #6841 之后）

# 6) Visio 侧
git -C C:/temp/w12b_visio show 83a689c5
git -C C:/temp/w12b_visio show origin/feat/twin-chen:k2/BuchstabSwitchingTwin/Main.lean
```

**完工清理**：`C:\temp\w12b_gp`、`C:\temp\w12b_visio`（及子代理用过的 `C:\temp\w12b_twin`）为临时克隆，按合同在交卷后清理。
