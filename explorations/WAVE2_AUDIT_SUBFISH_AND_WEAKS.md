# Wave 2 审计：subfish-zhou/goldbach-lean 真伪 + goldbach-work 锐利靶点

> 任务：`job_m78_wave2_audit_subfish_and_weaks_att_1`（contract_rev 1）· 执行：MiniMax-M78 (max) · 日期：2026-11-29
> 铁律：动手前先全网检索（Prior-Art Search Gate）→ 源码级四级核验 → 死路归档。
> 复现脚本：`workspaces/job_m78_wave2_audit_subfish_and_weaks/…/work/scan_closure.py`（依赖锥卫生扫描，只读）。

---

## 0. 结论速览

| 问题 | 结论 | 置信度 |
|---|---|---|
| `subfish-zhou/goldbach-lean` 的**公开命题是否被弱化**？ | **否**。陈氏 1+2 与 Li–Liu 1+1.9 的 Lean 陈述逐字使用 Mathlib 的 `Nat.Prime` / `Even`，`r^10 ≤ q^9` 与论文 `r ≤ q^{a−1}`（a = 19/10）严格等价，**无任何项目自定义谓词、无阈值弱化、无附加前提**。 | 高（源码逐字核对） |
| 是否含**隐藏假设 / 黑箱**？ | **源码层面未发现**。`Goldbach.All` 的导入闭包 1,451 个本地文件、235,839 行中，`sorry` / `admit` / `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` / `implemented_by` / `ofReduceBool` / `debug.skipKernelTC` **命中数为 0**。仓库自己标注为"未证输入"的两处（Pan 1975 定理 2 的 Liu 特化；Kloosterman 完整 Weil 界）在闭包内**各有独立闭合证明**，不是假设。 | 高（脚本扫描 + 人工追链） |
| 是否**可复现编译**（四级阶梯第 2 级）？ | **陈氏 1+2：✅ 本轮独立构建成功**（`lake build Goldbach.Theorem` 4,401 job / 0 error；`#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`）。**Li–Liu 1+1.9：❌ 本轮未完成**（闭包 1,432 模块，磁盘/时间不足；作者 CI 通过）。 | 高（Chen）/ —（Li–Liu） |
| 是否过了**独立 comparator**（第 3 级）？ | **已提交但尚未注册**。分支 `codex/palomar-publication`（2026-11-06）含 `Palomar/Challenge.lean`（独立陈述 + `sorry`）、`Palomar/Solution.lean`、`Palomar/comparator.json`、`formalization.yaml`；作者自述"本地 Palomar 机械回放通过 + nanoda/paranoid/lean4lean/con-leche/con-ron 接受"。**Palomar 公开注册表中未检索到 Chen/Goldbach 条目**。 | 中（提交物已核，第三方回放未核） |
| 与"**山东大学路线已被证无法走通**"是否矛盾？ | **不矛盾，但"已证"的说法需要降级**。① 声称被反驳的是**条件性 1+1 证明**的谱假设 R（Hexagon 2611.00788，AI 生成、4 页、未评审），**与无条件 1+1.9 无关**；② SolveAtHome #6272 审的是 1+1.745 扩展，自判 CATEGORY C，明确"parity obstruction remains"，**未否定 1+1.9**；③ 1+1.9 预印本（arXiv:2606.05224v2）至今**没有任何已发表的反驳**，也**没有同行评审**。 | 高 |
| goldbach-work 最锐利的靶点 | ① **B13 远乘积·长左步长余项**（接在链尾，证完即把 B13 低段全通）；② **中央哥德巴赫例外集的幂节省**（对主目标最有用，经典技术可移植）；③ **逐点三靶窗**（GRH 下逼近逐点 1+1，投机级）。 | 中（源码级定位，数学可行性为判断） |

> ⚠️ 一句话提醒：**`AlmostPrimeParityDetector` 不是"奇偶性检测定理"，是恒等式**（定义包装成定理）；**Beaumont 的"局部预测转移"路线已被仓内定理无条件证伪**。详见 §5、§7。

---

## 1. 审计对象与方法

| 项 | 值 |
|---|---|
| 仓库 | <https://github.com/subfish-zhou/goldbach-lean>（作者 Ziyu Zhou / 知乎"子鱼"，ORCID 0009-0009-7661-7545） |
| 元数据（GitHub API，2026-11-29） | created 2026-09-05 · pushed_at **2026-11-14** · 23★ · Apache-2.0 · size 107,235 KB · 2 open issues（均为工具链小修，无数学争议） |
| 分支 | `main@9d4c3a4`(10-28) · `codex/palomar-lean435-module@f1b16d6`(**11-14，最新**) · `codex/palomar-publication@b46865c`(11-06) · `integrate/liliu19-latest`(09-07) · `1.8938`(09-16) · `research/wu2008-integration`(09-15) |
| 工具链 | `main`：`leanprover/lean4:v4.33.0-rc1` + Mathlib `e4c91783…`；Palomar 分支：`leanprover/lean4:v4.35.0` |
| 本轮审计对象 | `main@9d4c3a4010d42aedd9e7231bf94386019cfffccc`（浅克隆到 `D:\gl\repo`） |

**方法**（对应组织 KB `kb_86ab0fd32b` 的四级核验阶梯）：

1. **L1 命题保真**：逐字读公开陈述文件 + Palomar `Challenge.lean`，与论文摘要逐项对照。
2. **L2 第三方可复现编译**：独立环境 `lake exe cache get` + `lake build`（见 §2.2）。
3. **L3 独立 comparator**：核查 Palomar 提交物是否齐备、是否已注册；核查陈述是否与实现解耦。
4. **L4 多内核**：记录作者自述的多内核接受情况；本轮不重复执行（成本过高）。
5. **源码级追链**：自顶向下追 1+1.9 证明的承重链，逐个核对"作者自己声明为未证输入"的闭合位置。

---

## 2. 四级核验阶梯逐级结论

### 2.1 L1 命题保真 —— **PASS**

**陈氏 1+2**（`Goldbach/Statement.lean:16-19`，仅 `import Mathlib.Data.Nat.Prime.Defs` + `Mathlib.Algebra.Ring.Parity`）：

```lean
def ChenTheorem : Prop :=
  ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N →
    ∃ p q : ℕ, p.Prime ∧
      (q.Prime ∨ ∃ r s : ℕ, r.Prime ∧ s.Prime ∧ q = r * s) ∧ N = p + q
```

**Li–Liu 1+1.9**（`Goldbach/OnePlusOneNine.lean:15-18`）：

```lean
theorem one_plus_one_nine :
    ∃ K : ℕ, 4 ≤ K ∧ ∀ N ≥ K, Even N → ∃ p r q : ℕ,
      p ≤ N ∧ p.Prime ∧ (r = 1 ∨ r.Prime) ∧ q.Prime ∧
        N = p + r * q ∧ r ^ 10 ≤ q ^ 9
```

与 arXiv:2606.05224 摘要逐项对照：

| 论文（摘要原文） | Lean | 判定 |
|---|---|---|
| "every sufficiently large even integer N can be written as N = p + rq" | `∃ K, 4 ≤ K ∧ ∀ N ≥ K, Even N → ∃ p r q, … N = p + r*q` | ✅ 存在阈值，量词顺序一致 |
| "r ≤ q^{a−1}"，a = 1.9 ⟹ r ≤ q^{0.9} | `r ^ 10 ≤ q ^ 9`（自然数幂） | ✅ 严格等价（正整数上 r ≤ q^{9/10} ⟺ r^{10} ≤ q^9） |
| "r is either 1 or prime, and p, q are primes" | `(r = 1 ∨ r.Prime) ∧ p.Prime ∧ q.Prime` | ✅ |
| 另给出实指数版本 | `one_plus_one_nine_real`：`r ≤ q^((19/10 : ℝ) − 1)` | ✅ 论文记法 |
| 定量下界 | `one_plus_one_nine_count`：`(1/2500)·𝔖_Liu(N)·N/log²N < D19 N` | ✅ 与 README 的 "strict 0.0004" 一致 |

**独立陈述解耦**：`Palomar/Challenge.lean`（分支 `codex/palomar-publication`）用**纯 Mathlib** 独立重写三条陈述并留 `sorry`，`Palomar/Solution.lean` 从 `Goldbach.All` 供给；`comparator.json` 的 `permitted_axioms = [propext, Quot.sound, Classical.choice]`。这是**规范的 comparator 结构**，不是"实现即陈述"。

`Goldbach/Checks.lean:14-36` 与 `Goldbach/OnePlusOneNineChecks.lean:11-49` 还把实现端点 `MathlibNt.ChensTheorem.chens_theorem_unconditional` 与独立展开的显式类型对齐（`example : ∃ N₀, … := …`），并把 `D19 N` 与字面 `Finset.filter` 计数用 `congrArg` 绑定（`count_is_literal`）。

### 2.2 L2 第三方可复现编译 —— **本轮独立构建（结果见本节末）**

作者侧证据：GitHub Actions `Lean verification` 在 `main@9d4c3a4`（2026-10-28 09:59Z）与 `codex/palomar-lean435-module@f1b16d6`（2026-11-14 15:22Z）均为 `success`。

本轮独立构建（Windows 11 / Lean `v4.33.0-rc1` / 32 逻辑核 / 15.3 GB RAM）：

```sh
# D:\gl\repo（main@9d4c3a4 的浅克隆；依赖用 git init + fetch --depth 1 <rev> 预置，磁盘受限）
lake exe cache get
lake build Goldbach.All
lake env lean Goldbach/Checks.lean
lake env lean Goldbach/OnePlusOneNineChecks.lean
lake env leanchecker --verbose Goldbach.Theorem
```

**构建结果**：

<!-- BUILD_RESULT_START -->
**✅ 陈氏 1+2 链：本轮独立构建成功（2026-11-29 夜 ~ 11-30 凌晨）。**

```text
$ lake -K jobs=4 build Goldbach.Theorem          # LEAN_NUM_THREADS=4
✔ [4401/4401] Built Goldbach.Theorem (25s)
Build completed successfully (4401 jobs).        # 0 error

$ lake build Goldbach.Checks && lake env lean Goldbach/Checks.lean
def Goldbach.ChenTheorem : Prop :=
∃ N₀, ∀ (N : ℕ), N₀ ≤ N → Even N → ∃ p q, Nat.Prime p ∧
  (Nat.Prime q ∨ ∃ r s, Nat.Prime r ∧ Nat.Prime s ∧ q = r * s) ∧ N = p + q
Goldbach.chen_theorem : Goldbach.ChenTheorem
'Goldbach.chen_theorem' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.representation_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MathlibNt.ChensTheorem.chens_theorem_unconditional' depends on axioms: [propext, Classical.choice, Quot.sound]
'MathlibNt.ChensTheorem.chen_good_representations_lower_bound_unconditional' depends on axioms: [propext, Classical.choice, Quot.sound]
```

- 编译规模：`Goldbach.Theorem` 的导入闭包 **528 个本地模块**（4,401 个 lake job，含 Mathlib 缓存命中），
  环境：Windows 11 · Lean `v4.33.0-rc1` · Mathlib `e4c91783…` 缓存 · 4 进程 × 4 线程。
- **结论**：陈氏 1+2 的**公开命题**（`Goldbach.ChenTheorem`，独立于实现的字面陈述）在本轮独立环境中
  **由源码编译通过**，且**只依赖 Lean 三条标准公理**。这是本库首次对该仓库完成的**第 2 级（第三方可复现编译）+
  第 4 级中的默认内核公理报告**。

**⚠️ Li–Liu 1+1.9 链：本轮构建未完成（环境限制）。**

- `Goldbach.OnePlusOneNine` 的导入闭包为 **1,432 个本地模块**（比 Chen 链大 2.7 倍），
  在本机（15.3 GB RAM / D 盘剩余 ~1.4 GB）上**无法在可用时间内完成**：磁盘不足以容纳全部 `.olean`。
- 已定位并规避的环境陷阱（供后续复现者参考）：
  1. **并行 Lean 进程必须限制线程数**。默认每个 `lean` 进程按逻辑核数（32）开线程，
     2~8 个进程并发时会在 import 阶段（约 42~50 s）出现
     `error: … failed to read file '….olean(.private)'` 并 `Lean exited with code 1`
     ——这是**内存/提交量耗尽导致的 mmap 失败**，不是仓库缺陷。
     设置 `LEAN_NUM_THREADS=4` 后同一批模块全部编译通过。
  2. 仓库含超长路径（`research/wu-hf4-constructive-wip/…`），`git clone` 需 `git -c core.longpaths=true`；
     本轮把克隆放在短路径 `D:\gl\repo`。
  3. 依赖用 `git init` + `git fetch --depth 1 <rev>` 预置可省 ~2 GB 磁盘（lake 全量克隆 mathlib 的 `.git` 很大）。
  4. `lake exe cache get` 偶发 SSL 握手失败（`schannel: failed to receive handshake`），**重跑即可**。
- **结论**：Li–Liu 1+1.9 的形式化在本轮**仍未取得独立编译证据**；其状态仍为
  "源码级审计未发现漏洞 + 作者 CI 通过 + Palomar 提交物齐备但未注册"。
<!-- BUILD_RESULT_END -->

### 2.3 L3 独立 comparator —— **提交物齐备，尚未注册**

- 提交物（`codex/palomar-publication`，2026-11-06）：`formalization.yaml`（v0.4）、`Palomar/Challenge.lean`、`Palomar/Solution.lean`、`Palomar/comparator.json`、`Palomar/source-manifest.json`。
- `formalization.yaml` 自述：`status.review = "agent-reviewed, local Palomar mechanical replay passed"`；"Local replay through Palomar's unmodified verification functions accepts the independently compiled Challenge and complete Solution export with the bundled Lean and NanoDa kernels. The registry-pinned con-ron, Lean paranoid, lean4lean and con-leche also accept the export."；并注明 "Hosted capacity preflight and registry publication occur during submission"。
- **独立核验缺口**：Palomar 公开注册表中**未检索到** Chen/Goldbach 条目（检索 palomar-registry.org 与 bbchallenge 的 2026-11-24 快照，均无）。因此第 3 级目前只能记为"**作者自证**"，不能记为"第三方 comparator 已通过"。
- 旁证：姊妹仓 `subfish-zhou/conditional-goldbach-lean` 锁定 `goldbach-lean@24490c2` 并自述做过 102 条声明审查、1,400 条公开定理的传递公理审计、218 个 comparator 目标通过——这是**同一作者**的第二套审计，不能算独立第三方。

### 2.4 L4 多内核 —— **未独立复现**

作者自述 nanoda / Lean paranoid / lean4lean / con-leche / con-ron 均接受。本轮未重复执行（需要完整 `leanexport` 导出，体积 5 GB 级）。**若 §2.2 的构建与 `leanchecker` 通过，则第 4 级中"默认内核 + leanchecker"这一半已由本轮独立完成。**

---

## 3. 源码级审计：承重链、黑箱与风险点

### 3.1 依赖锥卫生扫描（脚本 `scan_closure.py`）

```
closure modules: 1701 (local files 1451, external 250)      # 外部 250 = Mathlib / Batteries / Architect 等
scanned local lines: 235839
FORBIDDEN TOKENS: 无（sorry / admit / axiom / native_decide / unsafe / opaque /
                   extern / implemented_by / ofReduceBool / debug.skipKernelTC 全部 0 命中）
partial: 3 处，均为 tactic 辅助（MathlibNt.Tactic.ElementaryDeriv:12、PolynomialDeriv:14、
         PrimeNumberTheoremAnd.Tactic.AdditiveCombination:19），不产生证明项
set_option: maxHeartbeats 0（6 文件）、32000000（9 文件）、maxRecDepth 100000（24 文件）
            —— 性能设置，不影响内核健全性；无 debug.skipKernelTC
```

全仓唯一的 `axiom` 声明是 `PrimeNumberTheoremAnd/Tactic/AdditiveCombination.lean:172-173`
（`axiom qc : ℚ`、`axiom hqc : qc = 2*qc`，上游 PNT+ 用于测试 tactic 的**故意矛盾公理**）
及其 `research/wu2008/` 下的副本——**不在 `Goldbach.All` 的导入闭包内**。

### 3.2 1+1.9 证明的承重链（自顶向下，file:line）

```
Goldbach/OnePlusOneNine.lean:15   one_plus_one_nine
└─ MathlibNt/SieveTheory/LiLiuGoldbachOneNineUnconditional.lean:7   goldbach_onePlusOneNine_nat_unconditional
   └─ LiLiuGoldbachG11AuthorQuantitative.lean:66   goldbach_D19_gt_paper_0004      （1/2500 严格下界）
      └─ :11   goldbachWeight_authorG11_numericLedger     （4·D19 ≥ (515093/2·10⁸ − δ)·M）
         ├─ LiLiuGoldbachG11AuthorCountLedger.lean:14      （S5 论文劈分上界 + 作者 G11 上界）
         │   └─ LiLiuGoldbachWeightAllRetainedEndpointsConsumed.lean:29
         │       └─ LiLiuGoldbachWeightRemainingFive.lean:26   goldbachWeight_remainingFive_small_epsilon
         │           └─ LiLiuGoldbachWeightRemainingSixConsumer.lean:49  （S3/S4 逐项消耗）
         │               └─ … → goldbachWeight_remainingEight_S1_S2_I10_consumed_eventually
         │                   （有限组合恒等式 + 逐点控制，见 3.3）
         ├─ LiLiuGoldbachG11AuthorReusedCounts.lean:9      （G6 + G7 的下界）
         │   └─ LiLiuGoldbachG67MovingLower.lean:9 → LiLiuGoldbachPairMovingKernel.lean:49
         │       ├─ AnalyticNumberTheory/LargeSieve/Bombieri1965Richert418Unconditional.lean:38
         │       │     standardBombieriVinogradov（Bombieri–Vinogradov；仅以非主本原 Siegel–Walfisz 为输入）
         │       └─ LiLiuGoldbachCompositeMovingCount.lean:15  （移动合数层的线性筛下界）
         │           └─ LinearSieve.mainSum_sub_lowerErrSum_le_siftedSum + Rosser 权证书
         ├─ LiLiuGoldbachG11AuthorReusedCounts.lean:43     （G12 上界）
         ├─ LiLiuFouvryG9LowFinal.lean:10   fouvryG9S5Low_integral_upper（Fouvry 型 S5 低段）
         │   └─ LiLiuPrereqFouvryCompleteWeil.lean:42   reciprocalInterval_fouvry（F87 引理 3）
         │       └─ :32 completeKloosterman_weil_zmod  ←  Harcos/Stepanov（见 3.5）
         └─ 数值证书：LiLiuGoldbachG67IntegralCertificate.lean:13（54233/10000 ≤ G67 常数）
                       LiLiuGoldbachG9AnalyticScalar.lean:19（≤ 527231/100000）
                       LiLiuGoldbachG12EvaluationScalar（`actual_le_target`）
```

### 3.3 逐点控制是"真组合"，不是假设

`LiLiuGoldbachOnePlusOneNineFinite.lean` 是整个 1+1.9 的**有限组合地基**，其内容全部可在源码中逐行核对：

- `IsOnePlusOneNineRepresentation`（:35-38）与 `D19`（:49-50）是**字面** `Finset.filter` 计数；
- `goldbachBasicWeight`（:82-86）是四项带符号指示函数；
  `sum_goldbachBasicWeight_eq_finiteRHS`（:103-106）是**纯有限恒等式**；
- `positive_goldbachBasicWeight_structure`（:135-178）证明"权重 > 0 ⟹ n 是素数或 n = r·q 且 r < z_τ"；
- `oneNine_power_bound`（:223-243）由 `r < ⌈N^{9/19−ε}⌉`、`εN < n`、`(N^{9/19−ε})^{19} ≤ (εN)^9` 推出 `r^{10} ≤ q^9`——**这正是 1+1.9 指数条件的来源**；
- `goldbachBasic_finite_le_D19`（:319-355）把逐点控制求和，得到 `goldbachBasicFiniteRHS ≤ D19`。

这条链上**没有任何待证前提**：所有不等式都是自然数/实数上的有限不等式。

### 3.4 重点核查①：Liu–Pan 定理 2 的"已证"版本

- 陈旧 docstring：`MathlibNt/SieveTheory/Distribution/LiuPan/LiuPanModernWeightTransfer.lean:26`
  —— *"Still-unproved analytic input: a Liu specialization of Pan (1975), Theorem 2."*
- 闭合位置：`LiuPanUnweightedUnconditional.lean:49` `liuPanUnweightedTheorem2Specialization_proved`
  （`refine ⟨2 / Real.log 2, ?_⟩`，再由 `liuPanPrimitiveCofactorLedger_log_saving` +
  `liuPanActualError_le_nonprincipal_with_paid_principal` + `pan_log_sq_payment` 闭合），
  并在 `:104` 给出 `liuPanCanonicalCoprimeTheorem_proved`。
- 判定：**docstring 过期，命题在闭包内被证**。`LiuPanUnweightedTheorem2Specialization`（`LiuPanModernWeightTransfer.lean:30-36`）是一个 `∃ κ, ∀ U>0, ∃ C B N₀, …` 的存在量词命题，**不含任何未证参数**。

### 3.5 重点核查②：Fouvry–Weil 桥（Kloosterman 界的 Harcos/Stepanov 形式化）

这是全仓最"不可能"的一步，也是最值得怀疑的地方，因此逐文件核对：

| 文件:行 | 内容 |
|---|---|
| `LiLiuPrereqFouvryWeilBridge.lean:9-10, 162-167` | 自述"完整 Kloosterman 估计是**显式假设**"；`reciprocalInterval_weil_to_fouvry (hWeil : ∀ q m d, ‖completeKloosterman q m d‖ ≤ …)` |
| `LiLiuPrereqFouvryCompleteWeil.lean:32-48` | **闭合**：`completeKloosterman_weil_zmod`（任意模数）→ `reciprocalInterval_fouvry`（F87 引理 3） |
| `LiLiuPrereqFouvryHarcosPrimeWeil.lean:70-83` | 奇素数模：两根 `harcosReciprocalRoot±` 模长均为 `√p`，其和 = `−completeKloosterman`，得 `‖S‖ ≤ 2√p` |
| `LiLiuPrereqFouvryHarcosLPolynomial.lean:98-318` | L-多项式由**实际**的单首一多项式系数和 `harcosCoefficient` 定义；`harcosCoefficient_ge_three = 0`、`harcosCoefficient_two = p`（当 a,b ≠ 0）——即 L-函数是 1 + S·X + p·X² |
| `LiLiuPrereqFouvryHarcosCharacter.lean:114-133` | 扩域迹和的总增长：`‖Σ_{m≠0} S_F(a,b;m)‖ ≤ (16p+1)(√p)^n`，n ≥ 4 |
| `LiLiuPrereqFouvryHarcosCurve.lean:112-155` | 曲线 `(X^p − X)² − 4ab` 的仿射点计数界 `|#C − q| < 8p·⌈√q⌉` |
| `LiLiuPrereqFouvryStepanovPointCount.lean:122-129` | Stepanov 平方根界 `|#C − q| < 4·deg f·⌈√q⌉`（`f(0) ≠ 0`、f 几何上非平方、deg ≥ 3、q > 6·deg） |
| `LiLiuPrereqFouvryStepanovParameters.lean:23-30, 213-220, 226-257` | 参数 `ℓ=⌈√q⌉, B=⌈(q−m)/2⌉, J=⌈ℓ/2 + ℓ²m/q⌉`；**未知数 2JB 严格多于方程数**；辅助多项式 `h ≠ 0` 且在轨迹上 Hasse 导数 k < ℓ 全消失 |
| `LiLiuPrereqFouvryHarcosPowerSum.lean:56` | 由幂和界反推每个根的模长 ≤ B（Newton 恒等式 / Cesàro 平均） |

**判定**：这是 Harcos《Weil's bound for Kloosterman sums》初等证明（Stepanov 方法）的忠实形式化，**没有把 Weil 界当假设**。数学上成立的关键点——①辅助多项式的维数计数给出非零解；②Hasse 导数消失 ⟹ 根的重数 ≥ ℓ ⟹ `card(轨迹)·ℓ ≤ deg h`；③扩域点计数给出幂和的平方根界；④Newton 恒等式把幂和界转成单根模长界——**四步都在源码中以显式引理出现**。

> **风险提示（诚实标注）**：这条链的**每一环都是内核检查的定理**，因此"Lean 接受 = 命题为真"；真正的风险只在"定义是否被偷换"。本轮逐条核对了上述定义（`harcosEta`、`harcosMonic`、`harcosCoefficient`、`stepanovLocus`、`harcosCurvePointCount`、`completeKloosterman`），**未发现偷换**。但我**没有**独立复核 Harcos 原文的常数（例如 `8p⌈√q⌉` 的系数、参数 `J` 的取法），这一步只能靠人类专家对照 `pages/harcos-weil-12.png` 复核。

### 3.6 重点核查③：奇异级数与权重定义

- `liuSingularSeries N := liuCorrection N * liuUniversalProduct`（`LiuSingularSeries.lean:357-358`），有限除子修正 × 收敛的奇素数欧拉乘积；`liuSingularSeries_pos`、`liuUniversalProduct_le_liuSingularSeries` 均为已证。
- 权重项 `goldbachWeightG6/G7/G11/G12`、`goldbachS4`、`goldbachS5Closed`（`LiLiuGoldbachWeightInitial.lean:16-42`、`LiLiuGoldbachWeightQuadruple.lean:32-41`、`LiLiuGoldbachBasicToSieve.lean:55`、`LiLiuGoldbachClosedTriples.lean:329`）都是**显式有限重和**（对 `goldbachClosedPrimes N z b` 的素数对/三元组求 `literalH`）。
- `literalH A M d x = (A.filter (d ∣ n ∧ SurvivesSieve M x n)).card`（`LiLiuGoldbachBasicToSieve.lean:24-25`），`SurvivesSieve` 是字面的"最小素因子 ≥ x"条件（:16-17）。
- 载子 `goldbachDifferenceCarrier N ε = (primes p < (1−ε)N).image (N − p)`（`LiLiuGoldbachOnePlusOneNineFinite.lean:299-300`）。

**判定**：定义诚实。即使 `liuSingularSeries` 的归一化与论文有常数差异，也**只影响定量常数**，不影响定性结论 `D19 > 0`（定理链的终点是 `D19 > (1/2500)·𝔖·N/log²N` 且 `𝔖 > 0`）。

### 3.7 未发现 / 未能排除的风险点（供后续人类审计）

| # | 风险点 | 位置 | 说明 |
|---|---|---|---|
| R1 | **Harcos/Stepanov 常数与原文一致性** | `LiLiuPrereqFouvryStepanovParameters.lean:23-30`、`LiLiuPrereqFouvryHarcosCurve.lean:112-116` | 内核保证"若陈述为真则可证"；未做的是"陈述与 Harcos 原文一致"。需专家对照。 |
| R2 | **Fouvry G9 的"松弛积分"常数** | `LiLiuFouvryG9LowFinal.lean:10-48`、`fouvryG9RelaxedIntegralLow` | 数值证书由 `norm_num`/`linarith` 给出（`G9Analytic.actual_le_target`），但"松弛"定义与论文 §5 的对应关系未逐字核对。 |
| R3 | **Lin–Liu 论文与实现的对应** | `LiLiuGoldbachOnePlusOneNineFinite.lean:115-119` | 源码自述：*"The proof's opening display locally prints Ω = 2, contrary to the proposition and its own Case 3. We retain the proposition's four terms."* —— 作者**已主动记录**与论文的一处不一致并选择保留命题版本。 |
| R4 | **构建未完成 / 构建失败** | §2.2 | 若构建失败，则"零 sorry 零公理"只是**源码文本属性**而非已核验事实。 |
| R5 | **Palomar 注册未完成** | §2.3 | 第 3/4 级仍缺第三方 comparator 与多内核回放。 |

---

## 4. 与"山东大学路线已被证无法走通"的精确关系

| 证据 | 指向 | 强度 |
|---|---|---|
| **Hexagon 2611.00788**（2026-11-21，Yilin Liu，4 页，页面自标 *"Primarily AI-generated text"*、*"Human understanding: no parts"*，GPT-6.2 Astra 生成） | 声称在 Dirichlet GRH 下 **Li–Liu 条件性证明的谱假设 R 失败**（存在 `X exp(−(log X)^ε)` 个偶数 N 使 `‖T_N‖ > (log N)^D √N`） | 🟠 **未评审、AI 生成**；**全文未提及 1+1.9 或 arXiv:2606.05224** |
| **SolveAtHome #6272**（2026-10-27，@maxime-fleury，模型标签 deepseek-v4.1-flash；triage 由 gpt-6-astra 记录） | 审计 arXiv:2606.05224**v2 的 1+1.745 扩展**；指出 ε 端点移动会改变主项（导数 −55.55，ε < 9.00271×10⁻⁴）、乘子绝对值和为 18 而非 12；自判 **"CATEGORY C — conditional corollary, not a proved theorem"**；缺口是量词一致性 (U) | 🟠 **未否定 1+1.9**；明确"parity obstruction remains"；triage 未执行其文件 |
| **EM Foundation**（`paper-denominator-four-threshold.html`） | τ = 9/19 与 Ford–Maynard 的 τ_β 只是公式巧合；引 Li–Liu §8.1 *"to this day we still have no proof of Proposition (1+2) that completely circumvents the switching principle"* | 🟡 转述 |
| **arXiv:2606.05224 本体** | v1 2026-06-01 / v2 2026-08-08，66 页，0 引用，**无同行评审**；全网未检索到任何专家（陶哲轩、梅纳德等）的直接评价 | 🟡 状态 = **未评审**，不是"已证伪" |

**精确矛盾关系（三句话）**：

1. **"1+1.9 已被证伪"这一说法没有证据支撑**——反驳材料全部指向**条件性 1+1 证明**的谱假设 R，或 1+1.745 扩展，**没有一条否定无条件 1+1.9**。
2. **即使 1+1.9 成立（无论由论文还是由 Lean），它也只把 `a` 从 2 压到 1.9，不触及 1+1**。Li–Liu §8.1 自述的真正障碍——**切换原理**——与本库 Track A 的卡点完全一致；EM Foundation 也指出"`e/3` 与 `1/38` 与'离哥德巴赫的距离'不是同一种货币"。
3. **因此 DEAD_ENDS 的"山东大学路线 DEAD END"应精确化为**：**"条件性 1+1（GRH + 谱假设 S 或 R）路线"** 已遭 AI 生成的反驳（未评审），**"无条件 1+1.9"** 既未被反驳也未被评审，且现在**存在一份声称已形式化的 Lean 开发**。两者不可混为一谈。

> 📌 **对导演/用户的建议**：把 `ctx_evidence_544a2d86` 的表述从"山东大学路线已被证明无法走通"改为"**条件性 1+1 路线遭未评审反驳；无条件 1+1.9 未被反驳、未被评审**"，并把"1+1.9 是否已被 Lean 证实"作为独立待决项跟踪（见 §9）。

---

## 5. goldbach-work 四簇源码级剖析

> 方法：只读 grep/glob；未运行 lake。四簇文件中**无** `sorry` / `axiom` / `native_decide`（唯一 `sorry` 字样是注释里的英文单词 admits）。

### 5.1 `AlmostPrimeParityDetector` —— **定义包装成定理（tautology）**

`lean/Conjectures/Goldbach/AlmostPrimeParityDetector.lean:3-4`（134 行，无人 import）：

```lean
theorem Conjectures.Goldbach.AlmostPrimeParityDetector :
    ∀ (N M : ℕ),
      let Adm := (Finset.range N).filter (fun p => Nat.Prime p ∧ M < N - p ∧
        (Nat.Prime (N - p) ∨ ∃ r ∈ Finset.Icc 2 N, ∃ q ∈ Finset.Icc 2 N,
          Nat.Prime r ∧ Nat.Prime q ∧ r ^ 10 ≤ q ^ 9 ∧ N - p = r * q))
      let D : ℤ := (Adm.card : ℤ)
      let J : ℤ := ∑ p ∈ Adm, (-1 : ℤ) ^ (N - p).primeFactorsList.length
      let R : ℤ := ((Adm.filter (fun p => Nat.Prime (N - p))).card : ℤ)
      let Semi := (Finset.Icc 2 N).filter (fun r => Nat.Prime r)
      D - J = 2 * R ∧
      J + R = ∑ r ∈ Semi, ((Adm.filter (fun p => ∃ q ∈ Finset.Icc 2 N, Nat.Prime q ∧
        r < q ∧ r ^ 10 ≤ q ^ 9 ∧ N - p = r * q)).card : ℤ)
```

- **无条件、无假设**；`M` 只是自由截窗参数，取 `M = 0` 也成立。
- 证明（`:16-46`）逐点分情形：`Nat.Prime (N − p)` 时 `primeFactorsList.length = 1`（λ = −1），否则 `N − p = r·q` 且 `r^{10} ≤ q^9` ⟹ `r < q`，故 `length = 2`（λ = +1）。于是 `1 − λ = 2·[N−p 素数]` **逐点成立**。
- **它不是"检测定理"**：没有任何对 `J = Σ λ(N−p)` 的估计。要得到 `R > 0` 必须压低 `Σ λ`——**这正是 Selberg `1±λ` 奇偶性障碍本身**。
- 附带信息：`r^{10} ≤ q^9` 等价于 `r ≤ n^{9/19}`（n = N − p），与 Li–Liu 的 τ = 9/19 是同一个指数——说明该模块是"Li–Liu 1+1.9 加权筛"路线（任务 JSON 自述 SW-7002）的记账工具。

### 5.2 B13 双线性 / Vaughan 归约 —— **真归约 + 薄区域真估计，止于平衡远乘积带**

`saving f := ∀ e > 0, ∃ N, ∀ n ≥ N, Even n → ‖f n‖ ≤ e·n`（`B13BoundedStepProductSaving.lean:1418-1420`，即标准 o(n)）。

| 文件:行 | 结论 | 状态 |
|---|---|---|
| `B13BilateralVaughanReduction.lean:74` | `‖Jdeep n (τ₁ n) (τ₃ n)‖ = o(n)` **⟺** `‖residual n‖ = o(n)`；参数 U = n^{1/16}, B₁ = n^{1/4}, B₂ = n^{1/3}, B₃ = n^{2/3}, PL = n^{1/96}, P = n^{1/256}, K = n^{33/64} | **等价**（两侧皆开放） |
| `B13NondividingResidueReduction.lean:17236` | `vaughanGoal ⟺ residueGoal`；把深弧项换成 `insideLow+insideHigh`（带权同余计数误差 `errorPart`，两步长 ≤ `expandedCap` = ⌊n^{511/768}⌋）+ `outsideLow+outsideHigh`（宽弧扣除） | **等价** |
| `B13BoundedStepProductSaving.lean:19171` | `saving (insideLow + insideHigh)`，限 `stepCap² < u·v ∧ gcd(u,v) ≤ stepCap ∧ u·v ≤ productCap`，`stepCap = n^{127/256}` | **已证** |
| `B13FarInnerArithmeticCuts.lean:4171` | 远乘积区 `inside − retained = o(n)`（追加 `gcd(u,v) ≤ n^{1/4096}`、`gcd(u,n) ≤ n^{1/2048}`、`gcd(v,n) ≤ n^{1/128}`、`u·v > n^{8191/8192}`，低段右因子取素数） | **已证** |
| `B13InnerLowNearAndEndpointSaving.lean:17571` | `‖(insideLow − reverseCorrection) − farRaw‖ = o(n)` | **已证** |
| `B13InnerLowFarDiagonalAndEdgesSaving.lean:2940` | `‖farRaw − farCount‖ = o(n)`（删 `diagonal`：\|g−h\| ≤ ⌊n^{2/5}⌋；格点目标 `t, n−t > ⌊n^{63/64}⌋`） | **已证** |
| `B13InnerLowFarShortLeftSaving.lean:14769` | `‖farCount‖ = o(n)`，**但** `farCount` 多一个门 `if g ≤ ⌊n^{217/512}⌋ then … else 0` | **已证（带门）** |

- **最后已证**：`B13InnerLowFarShortLeftSaving.lean:14769`。**第一个未证**：同一 `farCount` 中 `g > ⌊n^{217/512}⌋` 的余项；连同 `reverseCorrection`、`InnerHigh` 的远乘积对应物，以及 `outside*`（宽弧扣除）整支。
- **诚实评价**：这是真归约（Type-I×Type-I 权重 `w n i = (Σ_{d|i.1, d>U} μ d)·F(PL n) i.2`，右因子 `−μ j.2·Λ j.1`，求和项是 O(1) 的同余计数误差），但剩余区域含 `g ≈ h ≈ √n` 的**平衡**格点且 `gh` 上探 `n^{1.24}`（超出 BV）。配套的 `MixedB13ShortEvenMean.lean:4901` 给出短窗**均方**（保留 `n^{−13/512}` 节省），不是逐点带符号。

### 5.3 Beaumont 纤维族 —— **一条被证伪的路线 + 一批真的"几乎全部"定理**

**真反驳（无条件、极短）**：
- `BeaumontMarginalObstruction.lean:7-8`：`∃ a b : Fin m → ZMod m, Bijective a ∧ Bijective b ∧ ∀t, a t ≠ b t`（边际均匀不能强迫碰撞）；
- `BeaumontQuotientObstruction.lean:3-4`：`∃ a≠b, a%m = b%m ∧ Prime a ∧ ¬Prime b`（固定模数的相位标签不能辨认素数）；
- `BeaumontDenseExactObstruction.lean:3-4`：稠密/闭包命中推不出精确命中；
- `AsgbFixedFiberMatrixClassification.lean:7-8`：纤维上行列式塌缩为 `a−b`，unimodular ⟹ 斜率 ±1（纯代数 no-go）。

**被证伪的一条（关键）**：`BeaumontCentralPredictionTransfer.lean:17-18` 是条件定理
（"局部预测"假设 ⟹ 双漏密度 0），而 `BeaumontCentralLocalPredictionRefute.lean:769-771`
**无条件证明了该假设的否定**：

```lean
theorem Conjectures.Goldbach.BeaumontCentralLocalPredictionRefute :
  ¬ (… ∀ ε > 0, ∃ X₀, ∀ X ≥ X₀, ∃ b : ℕ → ℝ,
        (∀ n ∈ E X, M X ≤ b n) ∧ (∑ n ∈ E X, (R n − b n)² ≤ ε·X·(M X)²))
  := beaumontRefute_of_window30 BeaumontCountBridge.window30Bound
```

机制：取 `X = 1920K`、`A = {n ≡ 26 (mod 30), X ≤ n < 65X/64}`，模 30 只有三对既约余数 `(7,19),(13,13),(19,7)`（`:536` `by decide`，**良性有限计算**），p 区间宽 ≤ 11X/32、q 区间宽 X/64；由 `window30Bound`（`:204`，底层是 Mathlib 的 `Nat.tendsto_card_prime_modEq_mul_log_div_atTop`）得 `Σ_{n∈A} R(n) ≤ (63/64)·M(X)·|A|`，而 `b ≥ M` 强制能量 ≥ `|A|(M/64)²`，与 `ε = (1/64)/(120·64²)` 矛盾。**"局部预测转移"路线已死**（常数定标错了约 14%：真值 ≈ 0.88M，下界取 M 不可能）。

**主线的已证无条件定理**（全部在已核验模块内，`H n` = 中央素数表示数）：

```lean
-- BeaumontCentralGapDensity.lean:10714        双漏密度 0
∀ ε>0, ∃X₀, ∀X≥X₀, #{n∈[X,2X] : Even n ∧ H n=0 ∧ H (n+2)=0} ≤ ε·X
-- BeaumontOneSidedHoleCluster.lean:8495       每个 √X 窗内单漏 o(√X)（对 y∈[X,2X] 一致）
-- BeaumontCentralImbalanceBudget.lean:10538   ∃c>0, c·X²/(log X)² ≤ Σ_{n∈[X,2X] even} min (H n) (H (n+2))
-- BeaumontAlternateNormalShift.lean:10772     ∃δ>0, δ·X ≤ #{n : 0<H n ∧ 0<H(n+2) ∧ 0<H(n+4)}
-- BeaumontScaledDeletionSurvival.lean:1446    ∃c δ>0, ∀D, |D| ≤ c·X/log X → δ·X ≤ #{n : ∃ 中央表示, n−p ∉ D}
```

**审计警示**：这五个定理的共同根是 `BeaumontCentralGapDensity.lean:3705`
`theorem siegelWalfisz : SiegelWalfisz`（无假设、无 sorry 的**完整 Siegel–Walfisz 形式化**，
底层 `primeWeighted_error_bound` `:3553`）。定义诚实（`primeCoefficients χ n = χ(n)Λ(n)`、
`weightedPrefix a x = Σ_{n≤x}(x−n)a n`、`characterMain χ = [χ=1]`），**但它是全仓第一审计目标**：
一旦 `primeWeighted_error_bound` 有误，五者同时失效。源码阅读无法判定，必须独立构建 + 逐引理复核。

### 5.4 weak-S / twin-prime-spectrum —— **本地没有可重建的 Lean 陈述**

- 全仓 `grep WeakS`（`lean/Conjectures`、`research/`）只命中 `.lake/build/ir/**/*.setup.json` 里的假阳性
  `Mathlib.Analysis.LocallyConvex.WeakSpace`；`research/local-progress/` 仅有 `README.md` / `README.zh.md` / `manifest.json`。
- 源仓在 `/home/azureuser/projects/goldbach`（Linux，**本机不存在**），快照只保留哈希：
  `formalization/ConditionalGoldbach/Proofs/WeakS.lean`（sha256 `7c468b55…`）、
  `twin-prime-spectrum/check_grh_critical_zero_window.py`（sha256 `6c19adde…`）。
- 快照原文（`README.zh.md`）：
  - weak-S：`goldbach_of_weakS` 从 `WeakS` 与权函数条件推出充分大偶数的**中央三分之一素数表示**；"当前缺口是对每个充分大偶数的**次弧带符号估计**"；
  - twin：`grh-critical-zero-window.md` 把间距 180 的判据归约到临界线上 `|γ| < 0.24`、阶 > `x^{0.4295}` 的偶本原特征窗口；"窗口内所需的**带符号零点下界仍开放**"。
- 本地最接近的对应物：`research/notes/open-problem-bridges.md` §1 的
  `L-goldbach-minor-saving-iff-major-upper`（带符号劣弧下界 ⟺ `Re(major n) ≤ conv n + e n`）与开放缺口 #1 `L-goldbach-arc-minor-saving`。
  twin 线本地只有 gap-2 的 TP-0054 体系（`research/twin-primes.md`），**与 gap-180 无关**。

---

## 6. 锐利靶点（按锐度排序）

### 靶点 T1：B13 远乘积·长左步长余项 —— **最锐，直接接在链尾**

**(i) 精确陈述**：把 `B13InnerLowFarShortLeftSaving.lean:14769` 结论中的门
`if g ≤ ⌊n^{217/512}⌋ then (C n g h − gcd(g,h)·n/(g·h)) else 0`
换成 `if ⌊n^{217/512}⌋ < g then … else 0`，其余不变，证明 `saving`：

```lean
∀ e : ℝ, 0 < e → ∃ N, ∀ n ≥ N, Even n →
  ‖ Σ_{i ∈ X n} Σ_{j ∈ longLow n}
      (if lowKept n (u i) (vl j) ∧ (u i).gcd (vl j) ∣ n ∧ ¬(u i * vl j ≤ narrowProduct n)
       then w n i * ((−μ j.2 : ℂ) * (Λ j.1 : ℂ)) *
            (if diagonal n (u i) (vl j) then 0
             else if ⌊(n:ℝ)^(217/512)⌋₊ < u i then
               (C n (u i) (vl j) : ℂ) − ((gcd * (n/(g·h)) : ℝ) : ℂ) else 0)
       else 0) ‖ ≤ e * n
```

其中 `C n g h = #{t ∈ [1, n−1] : g ∣ t, h ∣ n−t, t, n−t > ⌊n^{63/64}⌋}`。

**(ii) 位置**：最后已证 = `B13InnerLowFarShortLeftSaving.lean:14769`；第一个未证 = 上式。
**(iii) 瓶颈**：`C − gcd·n/(gh)` 是 O(1) 锯齿误差，朴素绝对值和 ≫ n；区域含 `g ≈ h ≈ √n` 的**平衡**格点，`gh` 上探 `n^{1.24}`（超 BV）。
**(iv) 解锁**：与 `B13BoundedStepProductSaving` / `B13FarInnerArithmeticCuts` 合并后 **B13 低段全通**，
把 `L-goldbach-arc-minor-saving` 的输入从"整个 Type-II 矩阵"缩到"`outside*` 宽弧扣除 + InnerHigh"，
即把 1+1 的剩余难点压到**单一宽弧减法引理**上。
**(v) 路线**：把锯齿展开成 Fourier/倒元相位（仓内已有 `completeKloosterman_*`、`incompleteReciprocal_norm_le_log`、
`oddPrimePower_stationary_phase`、`inverseRamp/symmetric`），再对模数 `lcm(g,h)` 用大筛 + 色散；
`gh > 2n` 的高模段需用行列式步长 `n/g` 的纤维参数化（`factor-line-fiber-param` 一系）。
**主要障碍**：模数超出 `n^{1/2}` 后 BV 失效，必须靠双线性色散换回 `o(n)`。
**(vi) 可行性：中期偏投机** —— 技术件齐备，但平衡子带是本库 `DEAD_ENDS` §2.4 判定的"三种工具全失效"区。

### 靶点 T2：中央哥德巴赫例外集的**幂节省** —— **对主目标最有用**

**(i) 陈述**：

```lean
∃ δ C : ℝ, 0 < δ ∧ 0 < C ∧ ∀ X : ℕ, 2 ≤ X →
  (((Finset.Icc X (2*X)).filter (fun n => Even n ∧ H n = 0)).card : ℝ) ≤ C * (X : ℝ) ^ (1 - δ)
```

**(ii) 位置**：已证邻居 `BeaumontOneSidedHoleCluster.lean:8495`（每 √X 窗 `o(√X)`，覆盖即得单漏 `o(X)`）与
`BeaumontCentralGapDensity.lean:10714`；第一个未证 = `L-goldbach-dyadic-exception-little-o-sqrt` /
`L-goldbach-exception-four-sevenths-unconditional`（`open_gaps_current.md` #18/#19）。
**(iii) 瓶颈**：现有结论只有"密度零"，无定量指数；`MixedB13ShortEvenMean.lean:4901` 与
`Type2MovingDiagonalMoment` 只给**均方**（`O(X^{761/256})`，推出"范数 ≥ n^{255/256} 的偶数只有 `O(X^{251/256})` 个"），不是带符号。
**(iv) 解锁**：直接缩小 1+1 例外集（中央子集 `E_c(X) ⊆ E(X)`）；配合 `BeaumontScaledDeletionSurvival.lean:1446`
把"对抗性删除预算"从 `cX/log X` 提到 `X^{1−δ}/log X`，即向 **switching-principle-free 的 1+a 路线**靠近；
也是 `L-goldbach-beaumont-three-target-window` 的必要前置。
**(v) 路线**：四阶矩（`AlmostAllExceptionDensity.lean:363` 已有 `minorFourthMoment` 的条件框架）+ 移动对角二阶矩的指数下压；
或把 Montgomery–Vaughan 的 Bessel/大筛论证搬到中央权 `1_{[n/3,2n/3]}`。
**障碍**：中央窗两端点的 Dirichlet 核相位平移（文件注释已指出）会吃掉部分节省。
**(vi) 可行性：中期** —— 经典 MV/Pintz 对全 `E(X)` 已有幂节省，移植到中央权是**工程而非新数学**。

### 靶点 T3：逐点三靶窗（GRH 下逼近逐点 1+1）—— **投机级**

**(i) 陈述**（`gaps.json` 中 `L-goldbach-beaumont-three-target-window`，开放）：

```lean
∃ N₀, ∀ n ≥ N₀, Even n → ∃ p q, p.Prime ∧ q.Prime ∧ 3*p ≤ 2*n ∧ 2*n ≤ 6*p ∧
  |(p:ℤ)+(q:ℤ)-(n:ℤ)| ≤ 2
```

**(ii) 位置**：已证邻居 `BeaumontAlternateNormalShift.lean:10772`（正比例三连命中）；第一个未证即本条。
**(iii) 瓶颈**：从"正比例"到"全体"需要**逐点带符号劣弧下界**，即 `WeakS` 的本地同构物。
**(iv) 解锁**：GRH 下给出"每个大偶数 n 的 n−2, n, n+2 之一有中央表示"，配合删除稳健性，
是 `DEAD_ENDS` §2.6 所说"唯一缺的是对切换序列 `A_q` 的奇偶性破缺上界"的可操作版本；也可缩小 Linnik 常数 K 的搜索空间。
**(v) 路线**：主弧 `S(α)²` 的显式 GRH 误差 + 宽弧带符号余项（`L-goldbach-wide-signed-unconditional`，开放 #108），
对中央窗用 B13 的同余计数误差代替绝对值。**障碍**：圆法 L² 障碍——GRH 只给大小不给相位。
**(vi) 可行性：投机**（难度等价于 1+1 的三点平滑版）。

---

## 7. 伪证明特征 / 隐藏假设 / 死路（本轮新增）

| # | 位置 | 类型 | 说明 |
|---|---|---|---|
| D1 | `goldbach-work/lean/Conjectures/Goldbach/AlmostPrimeParityDetector.lean:3-4` | **定义走私成定理** | 两个合取式都是 `Adm` 定义上的逐点恒等式（`1−λ = 2·[素数]`、唯一分解重排）；**对 `J` 没有任何估计**；`M` 是自由参数。任务 JSON 把它归为"Li-Liu 1+1.9 加权筛"，但它**不构成任何筛法进展**。 |
| D2 | `BeaumontCentralPredictionTransfer.lean:17-18` + `BeaumontCentralLocalPredictionRefute.lean:769-771` | **永远无法兑现的条件定理** | 前提被同仓定理**无条件否定**（vacuous conditional）。"局部预测转移"路线应标为 DEAD END。 |
| D3 | `B13NondividingResidueReduction.lean:17236` / `B13BilateralVaughanReduction.lean:74` | **归约停在等价式上** | 两侧都是开放命题；`outside*`（宽弧扣除）在任何文件中都未被证 `o(n)`。 |
| D4 | `B13InnerLowFarShortLeftSaving.lean:14769` vs `B13InnerLowFarDiagonalAndEdgesSaving.lean:2940` | **同名不同义** | 两个 `farCount` 定义不同（前者多一个 `g ≤ ⌊n^{217/512}⌋` 门），极易误读为"远乘积已全部证完"。 |
| D5 | `BeaumontCentralGapDensity.lean:3705`（`siegelWalfisz`） | **单点承重风险** | 无假设、无 sorry 的完整 Siegel–Walfisz；五个已核验定理的共同根。若 `primeWeighted_error_bound`（`:3553`）有误，五者同时失效。**全仓第一审计目标**。 |
| D6 | `research/local-progress/manifest.json` | **可核验性缺口** | `WeakS` / `twin-prime-spectrum` 的源在 `/home/azureuser/projects/goldbach`（本机不存在），只留哈希；`WeakS` 的命题保真度**完全不可核**。 |
| D7 | `subfish-zhou/goldbach-lean` `LiuPanModernWeightTransfer.lean:26`、`LiLiuPrereqFouvryWeilBridge.lean:9-10,162-163` | **陈旧/误导性 docstring**（非漏洞） | 两处"未证输入"在闭包内均已闭合；阅读者若只读 docstring 会得出错误结论。 |
| D8 | `subfish-zhou/goldbach-lean` `LiLiuGoldbachOnePlusOneNineFinite.lean:115-119` | **与论文的一处主动偏离** | 源码自述论文证明的开头显示把 Ω = 2 印成了与命题/Case 3 不一致的样子，作者**保留命题的四项**。属诚实记录，非隐藏假设。 |

**索引不一致（供 `assets/` 修订）**：

1. **最严重**：`L-goldbach-beaumont-central-local-prediction` 在 `assets/open_gaps_current.md:206` 与 `research/gaps.json` 中列为**开放**，
   其文件 `lean/Conjectures/Goldbach/BeaumontCentralLocalPrediction.lean` **不存在**；而它的**逐字陈述**正是已核验模块
   `Conjectures.Goldbach.BeaumontCentralLocalPredictionRefute` 所否定的命题。应改为"**已证伪**"，
   并把 `L-goldbach-beaumont-central-prediction-transfer` 标注为"前提已被否定"。
2. **缺项**：B13 链的终点（`farCount` 的 `g > n^{217/512}` 余项、`reverseCorrection`、`InnerHigh` 远乘积、`outside*` 宽弧扣除）
   在 `gaps.json` / `open_gaps_current.md` 中**没有任何已发布缺口**——索引低估了该路线的开放面。
3. `gaps.json` 给 `L-goldbach-beaumont-central-prediction-transfer` 记 `imports: ['Conjectures.Goldbach.DynExceptionEnergy']`，
   但 `BeaumontCentralPredictionTransfer.lean:1` 只 `import Mathlib`——导入清单与源码不符。

---

## 8. `buchstab-switching` 最新 main / k2 变更同步检查

**结论：NEWS_WATCH 尚未反映 2026-11-28 ~ 11-29 的最新变更，本轮已追加（见 `NEWS_WATCH.md` 新增小节）。**

本轮 `git fetch` 后 `origin`（Visio-Vanitas/buchstab-switching）的状态：

| 分支 | 顶端提交 | 内容 |
|---|---|---|
| `main` | `f6a583f`（2026-11-29） | `c47c508` **Formalize the all-even 1+2 theorem under Dirichlet GRH and the finite Goldbach verification**；`81bcb66` Publish the K2 v2 manuscript；`4bf9c3e` 完整复现指南 + **MD5/SHA-256 校验锁**；`cf6e996` 同步英文 README；`f6a583f` "use more measured wording" |
| `feat/k2-pure-grh-v436` | `e30b263`（2026-11-29） | `4d542b4`（NEWS_WATCH 已记录：N ≥ 10^25000）→ `14e3e66` **Release the verified K2 finite switching proof and full GRH range** → `7042186` K2 v2 论文 → `e30b263` |
| `feat/one-plus-one-v436`（**新分支**） | `00452dc`（2026-11-29） | `f878d4a` GRH 全范围 1+1 例外集 / 短区间 / **Linnik–Goldbach K=22** → `eef391f`/`d5081e7` v2 **K=18** → `00452dc` **v3：1A (C=3)、1B (C₁=2, 21/20)、初等 Linnik–Goldbach K=12** |
| `main` 合并 | `9fdb2b2`（2026-11-28） | PR #7（HymnOfLight/paper/three-almost-primes）+ `c4a0875` 加权筛论文与复现检查 |

**README 的新声明（相对 NEWS_WATCH 记录的"k2 不能引用为全范围结果"是重大更新）**：

- 仅在**纯 Dirichlet GRH**（`DirichletLNonvanishingRightOfHalf`）下，**所有偶数 N ≥ 4×10¹⁸** 是 `p + m`（Ω(m) ≤ 2），
  主定理 `BuchstabSwitchingK2.chen_above_4e18_pure_grh`；
- 与 `External.SmallEvenPremise`（4 ≤ N < 4×10¹⁸ 的经典有限验证，其中 N < 200 已在 Lean 内核内证毕）结合，
  得到**覆盖全部偶数 N ≥ 4** 的 `all_even_one_plus_two_pure_grh`；
- 四段无缝拼接：`[4, 4e18)` 外部有限验证 · `[4e18, 1e1600]` `FiniteSlabs/`（18 个精细分块、264 个 rounded 分片）·
  `[1e1600, 1e25000]` `CoarseLinearBridge`（551 单元）· `[1e25000, ∞)` `TailPureGRH/EastTrackClosure`；
- v2 验收记录：锁定提交 `c47c50856b`；`k2/` 6,960 个 `.lean`、599,884 行、6,953 个 `.olean`；
  `AxiomsCheckK2` PASS（247 组公理清单仅 `[propext, Classical.choice, Quot.sound]`）；`quick_verify.py` 4/4；
  `leanchecker -v BuchstabSwitchingK2.AllEvenOnePlusTwo` PASS；`leanexport` 导出 5,665,725,784 B / 151,053 条定理记录；
- **外部前提只剩一条**：`External.SmallEvenPremise`（Oliveira e Silva–Herzog–Pardi 2014 的 4×10¹⁸ 验证）。

> ⚠️ 本库立场不变：**未独立构建 = 未采信**。但"k2 只覆盖 N ≥ 10^25000 射线"的旧结论**已过时**，
> 现在是"GRH 下 N ≥ 4×10¹⁸ 全覆盖 + 一条经典有限验证前提"。这**直接改变 Track A 的外部依赖清单**：
> `SmallEvenPremise` 取代了原先的 `SchoenfeldPrimePremise` / `MertensPrimeSumPremise` / AP-PNT 三条中的一部分。

---

## 9. 后续行动建议（按优先级）

1. **P0 · 继续完成 `subfish-zhou/goldbach-lean` 的 Li–Liu 1+1.9 独立构建**（§2.2）。
   **陈氏 1+2 已于本轮独立编译通过并取得标准公理报告**；剩下的 1+1.9 链需要 ≥ 4 GB 磁盘与 ~2 小时
   （闭包 1,432 模块）。建议在专用构建机执行：`LEAN_NUM_THREADS=4 lake -K jobs=6 build Goldbach.OnePlusOneNine`，
   然后 `lake env lean Goldbach/OnePlusOneNineChecks.lean`。若通过，里程碑表须新增
   **"无条件 1+2（Lean 独立编译）"** 与 **"无条件 1+1.9（Lean 独立编译）"** 两行。
2. **P0 · 人类专家对照 Harcos 原文复核 Stepanov/Weil 链**（R1）—— 这是整份 1+1.9 证明中数学上最"新"的一步。
3. **P0 · 修订 `DEAD_ENDS_AND_EXPLORATIONS.md` §1**：把"山东大学路线 DEAD END"精确化为
   "条件性 1+1（谱假设 R/S）遭未评审反驳；无条件 1+1.9 未被反驳、未被评审，且存在声称已形式化的 Lean 开发"。
4. **P0 · 修订 `assets/open_gaps_current.md` / `gaps.json`**：D2 的"已证伪"改判 + B13 终点缺项补录。
5. **P1 · 跟踪 Palomar 注册**：一旦 `codex/palomar-publication` 进入注册表，第 3/4 级即可由注册表背书。
6. **P1 · 靶点 T2（中央例外集幂节省）立项**——可行性最高、对主目标最直接。
7. **P2 · 靶点 T1（B13 长左步长余项）** 作为 Track B 的攻坚点；`BeaumontCentralGapDensity.lean:3705`
   的 `siegelWalfisz` 必须先独立构建确认。

---

## 附录 A：复现命令与工具

```sh
# 1) 依赖锥卫生扫描（本轮自写，只读）
python -I work/scan_closure.py D:/gl/repo Goldbach.All

# 2) 独立构建
cd D:/gl/repo
lake exe cache get
lake build Goldbach.All
lake env lean Goldbach/Checks.lean
lake env lean Goldbach/OnePlusOneNineChecks.lean
lake env leanchecker --verbose Goldbach.Theorem

# 3) 作者侧核验配方（README）
unset LEAN_PATH LEAN_SRC_PATH
lake exe cache get && lake --wfail build && python3 scripts/check.py
lake env leanchecker --verbose Goldbach.Theorem
```

> ⚠️ Windows 注意：仓库含超长路径（`research/wu-hf4-constructive-wip/...`），
> `git clone` 必须 `git -c core.longpaths=true`；`scripts/check.py` 在 Windows 上会因路径分隔符
> 误报 "missing local module"（**非仓库缺陷**），本轮改用自写扫描脚本。

## 附录 B：本轮全网检索命中（先验检索闸门记录）

| 来源 | 结论 |
|---|---|
| arXiv:2606.05224 摘要页 | v1 2026-06-01 / v2 2026-08-08，66 页；无条件 (1+1.9)、EH → 1.4、孪生 (1−1.75)/(1−1.4)；**0 引用、无评审** |
| Hexagon 2611.00788 | AI 生成（GPT-6.2 Astra），4 页；**只反驳条件性证明的谱假设 R**，未提 1+1.9 |
| SolveAtHome #6272 | deepseek-v4.1-flash 产出；审 1+1.745 扩展，自判 CATEGORY C；**未否定 1+1.9**；"parity obstruction remains" |
| EM Foundation `paper-denominator-four-threshold.html` | τ = 9/19 只是公式巧合；引 Li–Liu §8.1 的切换原理自述 |
| GitHub API（仓库元数据 / 分支 / issues / Actions） | 见 §1；2 个 issue 均为工具小修；CI 在 main 与最新分支均 success |
| Palomar 注册表 / bbchallenge 快照（2026-11-24） | **无 Chen / Goldbach 条目** |
| 中文自媒体（头条 / 网易 / Stage1st / 知乎转述） | 无一为数学家本人表态；共识仅"未同行评审" |

**未检索到**：陶哲轩、梅纳德或任何同行评审专家对 arXiv:2606.05224 的直接评价。
