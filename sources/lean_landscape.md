# Lean 4 / 形式化数学景观调研

> 调研时间：2026-11-29 · 调研者：job_hub_collect_index_att_1（子任务：Lean 形式化景观）
> **全程只读**：未修改任何文件，未执行 `lake build`，未执行改变状态的 git 命令。
> 证据标记：**[VERIFIED]** 读了一手产物（Lean 源码 / `lean-toolchain` / GitHub API / 官方核验日志 / 注册表记录）；
> **[CLAIM]** 项目自述或二手来源，未独立核对；**[NOT FOUND]** 搜过但没找到（不等于不存在）。

---

## 0. 头条结论

| # | 结论 |
|---|---|
| 1 | ⭐⭐ **`Our-Proof` 的 1+2 Lean 工程已经通过 Lake 依赖接入 `lsernau/grh-lean@72fead1`**，且 `CheckedUpstream.lean` **无条件**证明了 `manuscript_grh : GeneralizedRiemannHypothesis`、`section_two`、`section_three` |
| 2 | ⭐⭐ **`goldbach-work` 已把 GRH 紧凑版整棵源码树 vendored 进 `lean/ResearchSupport/GRHSource/`**（**795 文件 / 112,848 行**，0 sorry / 0 axiom / 0 native_decide），`CheckerSuite/GRHConsumer.lean` 已证 5 条定理的合取 |
| 3 | ⭐ **`subfish-zhou/goldbach-lean` 声称给出了无条件、零 sorry 的陈氏定理（1+2）Lean 形式化**，外加 **Li–Liu 1+1.9** 与 **Wu 1+1.8938** —— **未过 Palomar 流程，是全库最高价值的待验证目标** |
| 4 | ⚠️ **`Our-Proof` 的 1+2 Lean 只覆盖两个切片**（一格 `42.83≤logN≤43` + 尾部 `logN≥4600`）；**中间 2,019 格只有 Python 验证器，没有 Lean** |
| 5 | ⚠️ **`buchstab-switching` 的 k2（1+2）不能引用为全范围结果** —— 顶层 README 说"每个偶数 N≥4"，但同文件表格承认有限区间开放，代码只证了 `10^287` 以上的射线 |
| 6 | **`AndrewVSutherland/schoenfeld-rh-lean` @ `0e52d7b1` 证明了 `schoenfeld_strict_bound`**（`|ψ(x)−x| < √x log²x/(8π)`，x ≥ 73.2）—— **可直接用来消解 buchstab 的 `SchoenfeldPrimePremise`** |
| 7 | **Mathlib 已足够支撑 PNT 与 AP 中的 PNT**（2026-11-11 合入），但**完全没有**显式公式、GRH、Mertens、圆法、大筛、BV、下界筛、零点密度、Chebotarev |

---

## 1. 本地仓库（Part A）

### 1.1 `D:/hajimi/goldbach-work`

**身份** [VERIFIED]：`CGandGameEngineLearner/goldbach-proofs`，`main` @ `6a54a836`，Apache-2.0，112★，
创建 2026-11-23，最后推送 2026-11-29。

**定位** [VERIFIED, README]：不是单个证明，而是**开放猜想协作平台**。
数学家当研究维护者决定攻哪条引理；任何人带自己的 AI Agent 领题、提交 Lean 证明；
Jenkins 在隔离沙箱中用锁定的 Lean 4 + Mathlib 核验。强哥德巴赫是旗舰，共 **8 个研究台**。

**工具链** [VERIFIED]：
- `lean/lean-toolchain` = `leanprover/lean4:v4.36.0`
- Mathlib 锁定 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`（v4.36.0 发布提交）
- `lakefile.toml`：`autoImplicit=false`、`relaxedAutoImplicit=false`、`maxHeartbeats=4000000`；
  库 `ResearchSupport`、`Conjectures`、`CheckerSuite`、`GRHCompact`（`--tstack=400000`）；exe `checklemma`

**模块数** [VERIFIED]：`.lake` 外 **6,206 个 `.lean`**（本次另测得 16,266 含 `.lake`）

| 区域 | 文件数 |
|---|---:|
| `Conjectures/Cuts/` | 3,163 |
| `Conjectures/Goldbach/` | 1,028 |
| `Conjectures/QuadraticPrimes/` | 309 |
| `Conjectures/NoThreeInLine/` | 196 |
| `Conjectures/HashCollisionLab` / `LogRank` / `SquarePacking` | 各 190 |
| `Conjectures/TwinPrimes/` | 78 |
| `Conjectures/JoshiAbc/` | 62 |
| **`ResearchSupport/`（vendored GRH）** | **797** |
| `CheckerSuite/` + 顶层 | 3 |

**`sorry` / `axiom` 状态** [VERIFIED by grep]：`lean/Conjectures/` 下 **0** 处 `sorry` / `admit` / `axiom` / `native_decide`
（5,406 文件；仅 `Goldbach/` 就有 37,819 处 `theorem`）。
**"未证"的内容以假设（hypothesis）而非 sorry 编码**。

**⭐ vendored GRH 源码树** [VERIFIED]：
- `lean/ResearchSupport/GRHSource/` = **795 文件 / 112,848 行**
- 与 Sutherland 公布的紧凑版计数（**794 / 112,827**）**相差一个文件**
- `NOTICE` 原文："GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions
  (compact edition). Copyright 2026 Anthropic, PBC … a rewriting of Levent Alpöge's Lean proof."
- grep：**0 `sorry`、0 `axiom`、0 `native_decide`、0 `unsafe`/`implemented_by`/`extern`**
- `CheckerSuite/GRHConsumer.lean` 从 `ResearchSupport.GRH` 证出 5 条定理的合取
- 子树（`Lib/`，574 文件）：`Weil` 67 · `General` 83 · `Adelic` 56 · `ClassField` 55 · `Shimura` 52 ·
  `DiscreteSeries` 50 · `Cohomology` 45 · `PadicHodge` 37 · `GaloisRep` 32 · `PadicComparison` 24 ·
  `LocalGL` 23 · `GLn` 16 · `SiegelWeil` 13 · `CM` 11 · `Analytic` 5 · `Cyclotomic` 5
- 子树（`New/`，219 文件）：`Columns` `Rows` `Lift` `Seesaw` `Selmer` `SiegelWeil` `Trace`
  `TwistedHecke` `Weil` `Endgame` `Heights` `GaloisRep` `DiscreteSeries` `Patching` `Filling`
  `Exchange` `RealPlace` `Curve` `Forms` `Core` `Data`
- **本次另测**：`ResearchSupport.GRHSource` 被 **import 1,400 次**；`ResearchSupport.GRH` 仅 **1 次**
  （与"生产 Jenkins 暂停 GRH 核验"一致）

**自动工作流："拆题（cut）"与"反驳（refutation）"** [VERIFIED, CONTRIBUTING.md + `tools/goldbach.py`]：

1. `research/gaps.json` 持 **1,161 条冻结命题**，跨 **54 条研究路线**；
   program 分布 `correlation` 716 / `foundation` 252 / `exceptions` 103 / `grh` 90；
   `research/problems/goldbach/routes/` 有 44 条 route / 556 个任务 JSON
2. Agent 运行 `python tools/goldbach.py claim TASK_ID --kind cut`（或 `--kind refute`）租用任务，只证**一个**指定文件
3. **Cut**：保留冻结的父命题 `P`，把模板前提替换成 2–4 条闭合命题，证 `T₁ → … → T_k → P`。
   Jenkins 检查蕴含、打印每条前提并回读进 Lean。前提用成对的 `-- child i zh:/en:` 注释说明
4. **Refutation**：保留冻结 `P`，证 `¬ P`。**已核验的反驳会关闭该任务并阻断所有以它为前提的拆法**
5. `tools/goldbach.py submit` 保密直传；PR 作者触发 `/goldbach-check`；
   Jenkins 返回签名裁决（`lemma_id`、`head_sha`、`verdict`、`manifest`、`run_id`），
   manifest 含 `rests_on` + `defs` 的模块/sha256
6. 约束：每个 PR 只新增一个 Lean 文件、≤ 2 MiB；社区导入直接+间接 ≤ 16 个；
   三个不同状态（任务已发布 / 命题已过类型检查 / 证明已 ACCEPTED）；
   **拆题深度 ≤ 8，每个父题 ≤ 3 个有效拆法集合**；首证积分 + 自报模型/harness（约 60 个 harness 枚举）

**样例拆题文件** `Cuts/Cut0006359b9359c1daf33b4825.lean` [VERIFIED]：
在 `hAxler`（Axler 2018, *Integers* 18, A52, Prop. 7）与 `hMertens`（Mertens 1874 / Hardy–Wright Thm 427–428）
**条件下**证一条 Mertens 型界。**这是本项目的"房屋风格"：经典文献结果以显式 `Prop` 假设进入。**

**Jenkins 生产 CI** [VERIFIED, `deploy/README.md`]：
Jenkins 在 `114.55.113.128`，GitHub App 签名 webhook，**禁网沙箱**，最多 4 并行，
每沙箱 8 CPU / 16 GiB，`X-Goldbach-Signature` HMAC-SHA256，
`Jenkinsfile.{formal,proof,grh,catalogue}-isolated`。
⚠️ **生产 GRH 核验当前关闭**（"首发关闭 GRH 验证"）——
把 `ResearchSupport.GRH` 加入任务允许清单**会连 Mathlib-only 提交一起阻断**。

**顶层定理** [VERIFIED]：
- `research/strong-goldbach.lean`：`StrongGoldbach` + 已证等价 `strongGoldbach_iff_primeMass`
  —— 哥德巴赫 ⟺ 素数对数权加法自卷积 `∑_{p≤n} w(p)w(n−p)` 严格为正。**所有路线的共同目标**
- 三条已合并接口引理：`Goldbach/PrimeWeightExtraction.lean`、`LogCorrelationIff.lean`、`CircleCoefficient.lean`
- `research/notes/derived-results-2026-11-29.md` 列出 14 条新定理 [CLAIM for the list]，
  头条：**无条件 1+4**（`PrimePlusFourFactors`）、大偶数的**四素数**（`VinogradovFourPrimes`）、
  **RH 条件 Linnik–Goldbach K=18 全范围**（`RhLinnikEighteenAllRange`）、
  定量"密度一"中心哥德巴赫（例外集 `≤ C x/(log x)^21`）、GRH 短区间哥德巴赫密度、
  哥德巴赫孪生素数密度一（例外 `≪ X^{4/5}`）、无条件逐点间隙 `2⌈X/(log X)^A⌉+2`
- `research/local-progress/README.md` 四条本地线：`conditional-goldbach-lean`（假设 `WeakS`）、
  `grh-lean`、`twin-prime-spectrum`（gap-180 Dirichlet-GRH 归约；**带符号零点窗估计仍开放**）、
  `weak-S`（主/次弧分解；**逐目标带符号劣弧估计仍开放**）
- `research/checkpoint/` 三份已提交但未被采纳的中间结果（千早爱音 / Visio-Vanitas），
  **均为 GRH 条件且明确待独立复核**：
  - `2026-11-26-one-plus-four` — GRH ⟹ 全范围 1+4（58 slabs）
  - `2026-11-27-one-plus-three` — GRH ⟹ 1+3（127 slabs，10^600 射线）。
    ⚠️ **其锁定 SHA `cca8048` 用的是 `leanprover/lean4:v4.37.0-rc1` / Mathlib `31ce06ea`，不是平台的 4.36.0**
  - `2026-11-28-one-plus-one-grh` — GRH（高区 +RH）+ `E(4·10^18)=0` 下：
    全范围例外集 `E(X) ≤ 16√X(log X)^3`、短区间 `[X, X+8(log X)^2]`、全范围 Linnik–Goldbach `K=18`。
    **自述"v2 完整收口版 … 供仓库维护者与同行独立复核"—— 未被采纳**

**⚠️ 陈旧产物** [VERIFIED]：`status_snapshot.json` / `unproved_gaps.json`（11-25）
引用的是迁移前命名空间 `PEqualNP.Outside.*`，计数 `published 535 / accepted 371 / open 164`。
仓库已迁移到 `Conjectures.*` 并增长到 **1,161** 条缺口。

---

### 1.2 `D:/hajimi/buchstab-switching`

**身份** [VERIFIED]：`origin` = `Visio-Vanitas/buchstab-switching`（2026-11-29 推送），
`fork` = `CappuChira/buchstab-switching`。
**工作树在 `feat/prove-constants-and-euler-v` @ `a0eec13`，落后于 `origin/main` @ `9fdb2b2`** ——
k2 与 1+1 的工作**本地未检出**。

**工具链** [VERIFIED]：`k3` 与 `k4/lean/AllEvenOnePlusFour` 均为 `leanprover/lean4:v4.36.0`，
Mathlib `fc4f59e5`，`autoImplicit=false`。

**证明内容** [VERIFIED 陈述，CLAIM 数学]：

| 包 | 目标（∀ 偶数 N≥4） | 有限区间 | 尾部 | Lean 工程 |
|---|---|---|---|---|
| `k4/` | Ω(η) ≤ 4 | `[4·10^18, 10^500)`：58 个 Brun 块 slab，最小 net > 1.6796e-3 | `[10^500, ∞)`：线性筛 ε=1/80，net > 0.07522 | 12 `.lean` |
| `k3/` | Ω(m) ≤ 3 | `[4·10^18, 10^600)`：127 slab，最小 net ≥ 0.001763 | `[10^600, ∞)`：闭 `(H*)` `Q0_100`，Lean `C₂ ≤ 494` | 178 `.lean` |
| `k2/`（**未检出**） | Ω(m) ≤ 2，纯 GRH | **开放** —— README 表格说 `[4·10^18, X_LS)` "open without extra distribution inputs" | 射线 10^287 / 10^301 / 10^356 / 10^372 / 10^478 / 10^1668 | 在 `origin/feat/k2-pure-grh-v436` |

> ⚠️ **必须标注的内部矛盾**：顶层 README 头条说"for **every** even integer N ≥ 4 under GRH"，
> `k3`/`k4` 确实做到了（带经典前提）。但**同一 README 表格里的 k2（1+2）行承认有限区间开放**——
> k2 只证了 `N ≥ 10^287` 以上的射线。分支提交信息（`4d542b4`）说
> "formalize pure-GRH 1+2 East Track (N >= 10^25000)"。
> **不要把 k2 引用为全范围 1+2。**

**`k3` 顶层定理** [VERIFIED, `BuchstabSwitching/Main.lean`]：
```lean
def AllEvenPrimePlusAlmostPrime (K : ℕ) : Prop :=
  ∀ N : ℕ, 4 ≤ N → Even N → ∃ p m : ℕ, p.Prime ∧ 0 < m ∧ N = p + m ∧ Ω m ≤ K

theorem even_eq_prime_add_omegaMult_le_three
    (hGRH : External.DirichletLNonvanishingRightOfHalf)
    (hExt : External.ExternalPremises) (N : ℕ) (hEven : Even N) (hN : 4 ≤ N) : ...
theorem all_even_one_plus_three_of_premises (hGRH) (hExt) : AllEvenPrimePlusAlmostPrime 3
theorem all_even_one_plus_three_of_classical
    (hGRH : External.DirichletLNonvanishingRightOfHalf)
    (hCls : External.ClassicalBasicLemmas) : AllEvenPrimePlusAlmostPrime 3
```

**剩余 `ClassicalBasicLemmas` 前提** [VERIFIED, `k3/BuchstabSwitching/External/Bridge.lean` 49–53 行]。
当前分支结构体有 **4 个字段**：
```lean
structure ClassicalBasicLemmas : Prop where
  small_even : SmallEvenPremise                          -- 4 ≤ N < 4·10^18
  js_ap      : JSLemma51Premise canonicalLi2             -- Johnston–Starichkova arXiv:2208.01229v3 Lemma 5.1
  schoenfeld : SchoenfeldPrimePremise canonicalLi2       -- Schoenfeld 1976 Cor. 1, x ≥ 2657
  mertens    : MertensPrimeSumPremise meisselMertensConst -- JS Lemma 3.2 / BJS arXiv:2207.09452v6 Lemmas 16–17
```
**已在 Lean 内消解**：`RobinOmegaBound`（`robinOmegaBound_holds`, PR #4）、`CertifiedConstants`、
`EulerProductVPremise`、`BuchstabSeriesPremise`、闭区间 `(H*)`（`Q0_100`）、内核 `C₂ ≤ 494`、
全部 127 个 Regime-2 slab、全部 120 条 Regime-3 射线带。
`externalPremises_of_classical` 是归约定理。

`SmallEvenPremise` 被**刻意保留为外部计算前提**（OHP 2014），排除在形式化 PR 之外。
README 把其余 3 条列为 "Open Contributor Targets"，PR 目标分支为 **`on-dev`**。

> 🎯 **本轮新增的消解路径**：
> - **`SchoenfeldPrimePremise` ← `AndrewVSutherland/schoenfeld-rh-lean` @ `0e52d7b1`**
>   已证 `schoenfeld_strict_bound_iff_riemannHypothesis` 与 `schoenfeld_strict_bound`：
>   `|ψ(x) − x| < √x log²x/(8π)`，x ≥ 73.2 —— **直接可用**
> - **`MertensPrimeSumPremise` ← PNT+ `IEANTN/Mertens.lean`（2,458 行，零 sorry）**
>   已形式化 Mertens I/II/III 与 Meissel–Mertens 常数（见 §2.3）

**溯源差异** [VERIFIED]：`origin/main` 上结构体是 `ClassicalBasicLemmas (consts : CertifiedConstants)` 且有
**6** 个字段（多出 `RobinOmegaBound` 与 `EulerProductVPremise`）；检出的分支减到 4 个。
即 `a0eec13` 在这一点上**领先** `origin/main`，但在 k2 上落后。

**⚠️ 本地核验产物的可信度警告** [VERIFIED]：
`k3/comparator_output.txt` 记录的是一次 **Lean 4.37.0-rc1 on Windows**（非锁定的 4.36.0）、
带 `lake comparator --inadvisably-no-sandbox` 的运行，
文件内含明确警告 **"Sandbox disabled, this run is not trustworthy."**
它确实显示三条主定理的公理为 `[propext, Classical.choice, Quot.sound]`、
nanoda + Lean 默认内核 + paranoid 内核均接受、且 `sorryAx` 负向彩排正确
（`error: Illegal axiom detected: 'sorryAx'`）。
**当作冒烟测试，不是审计。**

**`k4` 是归约而非完整形式化** [VERIFIED]：`k4/lean/.../Reduction.lean` 定义 `AnalyticInputs`，
字段为 `regime1 : GoldbachUpTo (4·10^18)`、`regime2`/`regime3 : WeightedSievePositiveOn …`。
58 个 slab 与线性筛尾部在 **Python 证书**里；Lean 只证组合归约 `exists_prime_add_of_weightedSum_pos`。

---

### 1.3 `D:/hajimi/research_hub/repos/The-global-1-plus-2-Goldbach-conjecture`

**⭐ 关键发现：Lean 工程已接入 GRH 证明并给出无条件定理** [VERIFIED]

`section-2-3-lean/lakefile.toml` 含：
```toml
[[require]] name = "GRH" git = "https://github.com/lsernau/grh-lean"
             rev = "72fead102f663d5c7a407964a13dc0cf9d977207" subDir = "grh"
```
核验环境：Lean 4.35.0 commit `eb6cafb7`，16 CPU，65.8 GB RAM，运行于 2026-11-27 18:02 UTC。

**顶层定理** [VERIFIED, `ChenSections/{Manuscript,Final,CheckedUpstream,GRHHypotheses}.lean`]：
```lean
class GeneralizedRiemannHypothesis : Prop where
  riemann : RiemannHypothesis
  primitive_zero_on_line (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q)
      (hprimitive : χ.IsPrimitive) (ρ : ℂ) (hleft : 0 < ρ.re) (hright : ρ.re < 1)
      (hzero : χ.LFunction ρ = 0) : ρ.re = 1/2

def LowerProposition : Prop := ∀ N, Even N → 42.83 ≤ log N → log N ≤ 43 →
    0.008 * (N/6) * lowerProduct N < lowerWeight N
def UpperProposition : Prop := ∀ N, Even N → 4600 ≤ log N →
    0.0059 * singularSeries N * N / (log N)^2 < (countedPrimes N).card

theorem section_two_under_grh   : GeneralizedRiemannHypothesis → LowerProposition
theorem section_three_under_grh : GeneralizedRiemannHypothesis → UpperProposition
-- CheckedUpstream.lean（import lsernau/grh-lean 的 Main），无条件：
theorem manuscript_grh : GeneralizedRiemannHypothesis
theorem section_two   : LowerProposition
theorem section_three : UpperProposition
```
`countedPrimes N` = 满足 `p < N`、`N−p ≥ 2`、无平方因子且 `primeFactorsList.length ≤ 2` 的素数 `p`；
`prime_or_distinct_semiprime` 把这转成"素数或两个互异素数之积"；
`representation_of_lower` / `representation_of_upper` 给出 `HasRepresentation N`。

> ⭐ **这意味着 `Our-Proof` 论文第 2、3 节的 Lean 形式化已经不再依赖外部 GRH 假设** ——
> 它们直接消费 `lsernau/grh-lean@72fead1` 的机器证明。
> **本库的里程碑表应据此更新**（见 INDEX §1.4）。

**⚠️ 关键覆盖缺口** [VERIFIED]：Lean 只覆盖**两个切片** ——
一格 `42.83 ≤ log N ≤ 43`（第 2 节）与尾部 `log N ≥ 4600`（第 3 节）。
**整个中间区间 `43 < log N < 4600`——2,020 格中的 2,019 格——只由 `section-4/` 的 Python 区间验证器覆盖，没有 Lean。**
另注：Lean 用的普通筛代价是 `0.0402`，论文用 `0.0420627`（**Lean 更保守**）。

**模块与 sorry 状态** [VERIFIED by grep]：**380 个 `.lean`**；**0** `sorry` / `admit` / `axiom` / `native_decide`。
记录核验：**376 个项目模块内核重放**（`lake env leanchecker -v ChenSections`）、
**2,064 条导出定理公理审计**，全部 `[propext, Classical.choice, Quot.sound]`。

**兄弟仓库** [VERIFIED]：`Our-Proof/1-plus-3-representations-of-even-integers`
（139 文件，Lean v4.35.0，Mathlib `56a00585`，依赖 Mathlib + `alerad/leancert@44b323a0`）。
顶层 `OnePlusThree.r3_manuscript_quantitative (grh : PrimitiveDirichletGRH) (literature : R3Literature) …`
给出 `0.410·N/(log N)² < representationCount N`（`log N ≥ 42.83`）；
`r3_manuscript_representation (grh) (literature) (goldbach : OliveiraHerzogPardiCitation)`
给出全范围 `N = p + m`、`Ω(m) ≤ 3`。
⚠️ **`PrimitiveDirichletGRH` 与 7 条 Grenié–Molteni 文献输入在此是假设**——
与 1+2 仓库不同，**这个仓库没有接入 `grh-lean` 证明**（无 GRH Lake 依赖）。
`REFERENCES.md` 逐条记录了每个文献字段，
包括 **GM (3.1)/(3.4) 与 Lemma 3.3/(3.5) 之间的符号冲突**，最终采信 (3.4)。

---

## 2. 网络调研（Part B）

### 2.1 Mathlib 现状（**直接读本地 `fc4f59e5` 检出**）

方法说明：未依赖搜索，而是直接读 `D:/hajimi/goldbach-work/lean/.lake/packages/mathlib`。
共 **8,712 个 `.lean` 模块**；`Mathlib/NumberTheory/` 下 254 个；`LSeries/` 下 25 个。[VERIFIED]

**已有**：

| 主题 | 模块 | 关键结果 |
|---|---|---|
| 黎曼 ζ、函数方程 | `LSeries/RiemannZeta.lean` | `riemannZeta`、`completedRiemannZeta_one_sub`、**`def RiemannHypothesis : Prop`**（185 行，`@[wikidata Q205966]`） |
| ζ′/ζ 函数方程 | `LSeries/RiemannZetaLogDeriv.lean`（Terence Tao, 2026） | `logDeriv_riemannZeta_one_sub` |
| Dirichlet L-函数 | `LSeries/{Dirichlet,DirichletContinuation,AbstractFuncEq,MellinEqDirichlet}.lean`、`DirichletCharacter/*` | 解析延拓、`LFunction_eq_LSeries`、`LFunction_modOne_eq = riemannZeta` |
| **Re s ≥ 1 非消失** | `LSeries/Nonvanishing.lean` | `DirichletCharacter.LFunction_ne_zero_of_one_le_re` |
| **Dirichlet 定理** | `LSeries/PrimesInAP.lean`（Michael Stoll） | `Nat.infinite_setOfPred_prime_and_eq_mod` |
| **Wiener–Ikehara** | `LSeries/WienerIkehara.lean`（**2026-11-03 合入**，PR #43233） | `WienerIkehara.tendsto_sum_div` |
| **PNT + AP 中的 PNT** | `LSeries/WeakPNT.lean`（**2026-11-11 合入**，PR #43238；"The PrimeNumberTheoremAnd contributors"） | `Chebyshev.isEquivalent_psi_id`、**`Nat.isEquivalent_primeCounting`**、**`Nat.isEquivalent_card_prime_modEq`** |
| Chebyshev 界 | `Chebyshev.lean`（Irving, Tao, Van de Velde, 2025） | `theta_le_log4_mul_x`、Costa–Pereira 不等式 |
| Bertrand | `Bertrand.lean` | `Nat.exists_prime_lt_and_le_two_mul` |
| **Selberg 筛（仅上界）** | `SelbergSieve.lean`（Arend Mellendijk, 2024） | `siftedSum_le_mainSum_errSum_of_upperMoebius` |
| 殆素数 | `AlmostPrime.lean`（Adam Kiezun, 2026） | `Nat.IsAlmostPrime`、`Ω = ArithmeticFunction.cardFactors` |
| 光滑/粗数 | `SmoothNumbers.lean`（Stoll） | `smoothNumbersUpTo_card_le` |
| ∑1/p 发散 | `SumPrimeReciprocals.lean`（Stoll） | `not_summable_one_div_on_primes` |
| 零点集拓扑 | `LSeries/ZetaZeros.lean`（Huanyu Zheng, 2026） | `isDiscrete_riemannZetaZeros` |
| Hardy Z 函数 | `LSeries/HardyZ.lean`（Thomas Lince, 2026） | `hardyZ`、`hardyZ_eq_zero_iff` |
| Abel 分部求和 | `AbelSummation.lean` | `sum_mul_eq_sub_sub_integral_mul` |

**⚠️ 缺失** [VERIFIED by grep 全树]：
- **无显式公式**（ζ / von Mangoldt / 素数）。唯一的 "explicit formula" 命中是 Γ′、ζ(2k) 与 `ZMod.LFunction` 值。
  `logDeriv_riemannZeta_one_sub` 是最接近的。
- **无 GRH**：全 Mathlib grep `GRH|GeneralizedRiemannHypothesis` **零命中**。只有 `RiemannHypothesis`。
- **无 Mertens 定理**（I、II、III、Meissel–Mertens 常数）。唯一 "Mertens" 命中是 `Analysis/SpecialFunctions/Log/Sum.lean` 里的一句散文引用。
- **无圆法**：无主/劣弧、无 Farey 分割、无数论语境下的 `ℝ/ℤ` 加法特征、无 Vaughan 恒等式。
- **无大筛、无 Bombieri–Vinogradov、无 Selberg 筛下界、无线性筛、无 Buchstab 函数、无 Rosser–Iwaniec。**
- **无零点密度、无 `Re s ≥ 1` 以外的零点自由区域、无零点计数 `N(T)`、无 Hardy 型"临界线上有无穷多零点"。**
- **无 Chebotarev、无 Dedekind ζ 延拓**（`NumberField.dedekindZeta` 只是 Dirichlet 级数，`Re s > 1` 外取垃圾值 0）。

> **对本项目的净评估**：Mathlib 现在是 PNT 与 AP-PNT 的**充分**基础（截至 2026-11-11），
> 但**不提供哥德巴赫所需的任何解析机械**。从显式公式往外的全部内容——
> Mertens、圆法、色散、大筛、BV、下界筛——必须来自 PNT+、IEANTN、`sthubbar/goldbach-lean`，或自己造。

---

### 2.2 RH / GRH 形式化（**全库最重要的外部事实**）

**核验状态** [VERIFIED — `math.mit.edu/~drew/grh/` 与 `math.mit.edu/~drew/shortgrh/`，最后更新 2026-11-27 17:27 UTC，
"All checks have finished"；署名 "Andrew Sutherland (MIT), checks run with Claude Code"]：

- 原始版：175,187 模块全部编译（2026-11-20 16:43 UTC 完成）；`leanchecker` 接受 175,187/175,187；
  五条定理的 `#print axioms` = 仅 `propext`、`Classical.choice`、`Quot.sound`；
  15 个环境公理全在 `Init`；8,322 个 Mathlib + 378 个依赖 `.olean` 与官方缓存一致
- 在 **61,570,595,788 字节的惰性导出**上的各内核：
  **nanoda**（Rust）27 分 42 秒；**Lean 默认内核** 48 小时 03 分 / 82.6 GiB；
  **Lean paranoid 内核** 72 小时 20 分 / 98.8 GiB；**con-leche** 1,468,418 条声明（`--verified`）；
  **con-ron** compare 模式 exit 0；**lean4lean** 175,187/175,187
  （5 个模块撞到确定性 `decide +kernel` 步数上限，提高上限后通过）
- 独立沙箱 `lake build Main`（无网、不可变源码、另一台机器）exit 0，
  产出**逐字节相同**的导出
- 命题匹配：Comparator v4.33.0 与 `lake comparator` v4.36.0 均 "Your solution is okay!"；
  `con-leche --compare` / `con-ron --compare` 报告五条定理全部 "justified by the solution"（对照 51,692 条挑战声明）
- 缩短版：两版均编译；794/794 与 803/803 `leanchecker` 重放；
  全新克隆上的 `lake comparator --paranoid` 两版均通过；两台机器的导出逐字节一致。
  **一次运行无裁决**（lean4lean 在可读版上于 70 GB 增长时被kill；机器 B 后来检查 216,568 条声明，
  2 小时 35 分，峰值 332 GB）
- 源码扫描（两版）：无 `axiom`、`native_decide`、`#eval`、`unsafe`、`opaque`、`implemented_by`、
  `extern`、`initialize`、自定义 `elab`/`macro`/`syntax`、内核选项；`sorry` 只在 `Challenge.lean`

**社区背书** [VERIFIED — `leanprover-community.github.io/blog/posts/riemann-hypothesis/`，2026-11-21 13:55]：
> "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct, and we congratulate him on this achievement."
> "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct."

四条 Buzzard/Xena 标准全部认证：
(1) 命题是 Mathlib 自己审过的 `RiemannHypothesis`；
(2) 库可复现编译——"dozens of people have reported correct compilation … reproducing the same raw proof export file"；
(3) 代码确实证了那个命题——`comparator` 与 `con-leche --compare` 对照 Mathlib-only 挑战文件；
(4) 证明有效——Lean 官方内核加 con-leche、con-ron 与第三方检查器，
作用在"**an inert export of the proof, out of reach of hypothetical malicious code in the Lean proof sources**"上。
con-leche/con-ron 的可靠性论证是"relative to set theory"。

**⭐ 独立注册表状态** [VERIFIED]：`google-deepmind/formal-conjectures` 现已标注
- `RiemannHypothesis.riemannHypothesis` → `@[category research solved, AMS 11, formal_proof using lean4 at "https://github.com/leanprover-community/riemann-hypothesis"]`
- `GRH.generalized_riemann_hypothesis` → `@[category research solved, …, formal_proof using lean4 at ".../src/Main.lean#L54"]`
- `ERH.extended_riemann_hypothesis` → **仍为 `@[category research open]`**

**⚠️ 限定**：
1. **没有人类可读的证明**。Sutherland：这些检查"say nothing about whether the argument has been read or
   understood by a mathematician"。作者 4 页说明（`alpo.ge/remark.pdf`，2026-11-20）是唯一散文；
   完整写出版本据称天文长度。**Tao 博客约 2026-11-24 宣布了提取可读证明的 GRH Polymath 计划** [CLAIM]。
2. 认证范围是 Mathlib 的经典 RH 陈述 + Dirichlet L-函数的 GRH。**仅此而已**。
3. **克雷研究所仍列 RH 为未解**；千禧年规则要求发表 + 约 2 年普遍接受。
4. 路径依赖的 `.olean` 哈希（98,219 个文件内嵌 `/home/ubuntu/grh/src/lean/…`）；
   一个模块（`LocModel.olean`）非确定性编译（38 字节，绑定变量名；Lean issue #15498，v4.36.0 已修）。
5. Comparator v4.33.0 那次不是全新的端到端构建（Lake build 被 stub）；v4.36.0 那次用的是导出与规范挑战导出。
6. **两个 Mathlib 版本（原始 vs 缩短）未被形式化证明等价**——"we have not checked formally that the two versions are equivalent."

**与哥德巴赫的关系** [VERIFIED + 推理]：
- 形式化的 `DirichletLNonvanishingRightOfHalf` **逐字**就是 buchstab-switching k3/k4/k2、
  Our-Proof 1+2 与 1+3、goldbach-work `ResearchSupport.GRH` 所用的假设。**可直接插接**。
- **GRH 不蕴含哥德巴赫。** 它把里程碑表的条件行（1+3 全范围、1+2 全范围、GRH 例外集、Linnik–Goldbach）
  变成无条件的，**但对 1+1 本身毫无作用**。
  DeepMind `formal-conjectures` 仍把强哥德巴赫列为 `research open`。
- **已机器核验的派生算术推论** [VERIFIED]：
  与 `kimihiro64/Robin1984` @ `5ce18bf3` 组合得 `robin_inequality`（σ₁(n) < e^γ n log log n，n > 5040）、
  `lagarias_inequality`、`cyclotomic_corrected_ideal_robin`（全部分圆域）；
  另 `AndrewVSutherland/schoenfeld-rh-lean` @ `0e52d7b1` 证 `schoenfeld_strict_bound`。
  **后者是哥德巴赫战役可直接使用的基础设施**——正是 buchstab-switching 目前要当作 `SchoenfeldPrimePremise` 取用的显式 ψ 界。

**方法（据二手来源 + 本地目录名印证）** [CLAIM + VERIFIED 目录名]：
"Stepanov 方法的后代"，缺失的重数由"在酉群之间链接 theta 提升"补上（链长 ~√X），
用到 Gan–Gross–Prasad 与 Bessel 周期、Rallis seesaw、Bost 斜率不等式、岩泽塔、相对迹公式。
**本地 vendored 副本的目录名独立印证了这一点**：
`New/Main.lean` 自述"columns are algebraic forms on a definite U(k), rows are cusp forms on an indefinite U(r),
lifts are theta lifts"，并给出不等式 (⋆) 界住加权非分裂素数——
引用 Pritsker（Gelfond–Schnirelman）、Granville–Stark、Bombieri、van Frankenhuijsen。

---

### 2.3 Lean 4 解析数论形式化项目

**PNT 核心栈**

| 项目 | 状态 |
|---|---|
| **PrimeNumberTheoremAnd (PNT+)** `AlexKontorovich/PrimeNumberTheoremAnd` | [VERIFIED] 2024-01-09 创建，2026-11-26 推送，357★，Apache-2.0，Lean v4.36.0 / Mathlib `fc4f59e5`；Blueprint + Zulip `423402-PrimeNumberTheorem+` |
| **IEANTN** `teorth/IEANTN` | [VERIFIED] 2026-08-24 创建，2026-11-27 推送，34★，Lean v4.34.0-rc2。**显式解析数论断言的依赖图**，每条带证据等级。`STATE.md`：**94 个节点版本、204 条结论**；指定理由 `lean-comparator` 69 · `literature` 62 · `numerical` 31 · `none-yet` 35 · `bridged` 6 · `asserted` 1 |

**PNT+ 结果** [VERIFIED — 读了 `MediumPNT.lean`、`StrongPNT.lean`，`#print axioms` 由 `#guard_msgs` 守护]：
- `Consequences.lean`：`WeakPNT'`、`WeakPNT''`、`chebyshev_asymptotic`、`pi_asymp`、`primorial_bounds`、`nth_prime_asymp`
- `MediumPNT : ∃ c > 0, (ψ − id) =O[atTop] fun x ↦ x * exp(−c (log x)^(1/10))`
- `StrongPNT : ∃ c > 0, (ψ − id) =O[atTop] fun x ↦ x * exp(−c (log x)^(1/2))` —— 经典 de la Vallée Poussin 误差项
- sorry 只剩在 `Wiener.lean`（`prelim_decay_2`、`prelim_decay_3`，未用的替代路线）、
  `IwaniecKowalskiCh1.lean`（部分已上游化）与注释行。**`Consequences`/`MediumPNT`/`StrongPNT` 中没有 sorry**
- **Chebotarev 未形式化** —— 只以 `blueprint_comment` LaTeX 块出现在 `Wiener.lean`

**⭐ Mertens 已在 PNT+ 树中完整形式化** [VERIFIED, `PrimeNumberTheoremAnd/IEANTN/Mertens.lean`，2,458 行，无 sorry]：
- Mertens II：`sum_log_prime_div_eq : ∑_{p≤x} (log p)/p = log x + E₁p x`，`E₁p.bounded`
- Mertens I：`sum_prime_div_eq : ∑_{p≤x} 1/p = log log x + M + E₂p x`，`E₂p.bound : E₂p =O[atTop] 1/log`，`∑ 1/p ~ log log x`
- Mertens III：`E₃.bound'' : ∏_{p≤x}(1 − 1/p) ~ e^{−γ}/log x`，另有 `O(1/log² x)` 版
- Meissel–Mertens 常数：`M.eq : M = γ + ∑' p, (log(1 − 1/p) + 1/p)`，带显式 `M.le`/`M.ge`
- Λ 变体与 `γ.eq_eulerMascheroni`

> 🎯 **这直接对应 buchstab-switching 的 `MertensPrimeSumPremise`**（`External/MertensSums/`）
> 与本地 `stage_approved/` 的 R3–R23 Mertens 拆题链。**三条独立战线在攻同一条经典引理。**

其他：`UyNewNas/analytic-number-theory-lean`（463 份审计报告，全部标准公理）、
`TauCeti/NumberTheory/Mertens/*`、`alerad/leancert` `LeanCert/ANT/Mertens.lean`、
`teorth/heegner-stark`、`AxiomMath/ZeroFree`、`teal-sea/zeta-lab`、`mizar/PseudoPrimeLean`。

**筛法**
- Mathlib `SelbergSieve.lean`（**仅上界**）—— 上游自 `amellendijk/selberg-sieve4`（2024）
- PNT+ `Mathlib/NumberTheory/Sieve/{Basic,Selberg,SelbergBounds,AuxResults}.lean` ——
  含 `UpperBoundSieve`/`LowerBoundSieve` 结构、`selberg_bound_simple`、`selberg_bound_weights` [VERIFIED，无 sorry]
- PNT+ `BrunTitchmarsh.lean` —— 由 Selberg 筛导出 [VERIFIED，无 sorry]
- `TauCeti/NumberTheory/SelbergSieve/` —— 10 文件，含 `BrunTitchmarsh`、`LambdaSquared`、`Legendre`、`PrimeInterval`
- `sthubbar/goldbach-lean` `entries/brun1919` —— Brun 定理 [CLAIM]

**显式公式 / Dirichlet L-函数 / 零点计数**
- **Mathlib 中 NOT FOUND**；**独立完整的 `ψ(x) = x − Σ_ρ x^ρ/ρ − log 2π − ½ log(1 − x⁻²)` Lean 形式化 NOT FOUND**
- `sthubbar/goldbach-lean`：`entries/goldstonsuriajaya2021`（`Σ_{n≤N} G(n)` 的无条件精确恒等式含零点和）、
  `entries/goldstonyang2016`、`entries/languascozaccagnini2012`、
  `entries/bhowmikgrimmelt2026`（Davenport ch.19 本原特征的显式公式）[CLAIM]
- **`anthropics/formal-math` `zeta23/`** —— "ζ 的零点中超过三分之二是单零点且在临界线上"
  （Alpöge–Furman, arXiv:2608.13637），Lean v4.33.0-rc2，**1,142★**，
  Palomar 模板 CI（comparator + nanoda + landrun）[VERIFIED README]。
  **这是显式公式 / 零点计数机械的主要 Lean 归宿。** 平行：`AxiomMath/ZetaZerosV2`（arXiv:2609.02882）
- `TauCeti/NumberTheory/LSeries/RiemannZeta/ExplicitFormula.lean` —— **只有零点侧**；
  文件自述与素数侧的匹配未完成
- `AxiomMath/ZetaZerosV2` `ZetaZeros/Landau/Formula.lean`；
  `mizar/PseudoPrimeLean` `PseudoPrime/LLS/RiemannExplicitFormula.lean`

**圆法 / Hardy–Littlewood / Farey**
- `sthubbar/goldbach-lean` `entries/hardylittlewood1923` —— *Partitio Numerorum* III，
  定理 B–F（不含假设 R）：$r\ge3$ 个素数之和的渐近 `N_r(n) ∼ ν_r(n)/(log n)^r`、定理 F（`A = 2C₂`）；
  v2 增加假设 R 下 Θ 水平的定理 A 式 3.113（`47/64 ≤ Θ < 3/4`）[CLAIM]
- `TauCeti/NumberTheory/CircleMethod/` —— `AdditiveCharacter`、`Arcs`、`BilinearSum`、`RamanujanSum`、
  `SingularSeries`、`TypeISum`；另有 `ArithmeticFunction/Vaughan.lean`（Vaughan 恒等式）[VERIFIED 目录]
- `TauCetiRoadmap/CircleMethodThreePrimes/` —— Vinogradov 三素数定理的**路线图规格**
  （劣弧界 `|S(α)| ≤ C(N q^{-1/2} + N^{4/5} + (Nq)^{1/2})(log N)^4`；Siegel–Walfisz "discharged last"）。**规格，非证明**
- ⭐ **IEANTN vendored 了真正的圆法基础设施** [VERIFIED]：
  `Solutions/RosserSchoenfeld.v2/Proof/TernaryGoldbach/` 含 `CircleMethod.lean`、
  `Explicit/{ExplicitFormula,Xi,XiPartial,ZeroCount,ZeroSumBound,ZeroSumGen,ZeroSums,ZetaExplicit,Landau,RectResidue,LineZeros,LogDerivL,MellinPlancherel,…}.lean`、
  `MinorArcs/Montgomery.lean`、`Prelim/{PNTMertens,RamareHarm,RamareWalk,GaussInduced,PlancherelReal,LogWalk}.lean`。
  溯源：35 模块钉在 `calr3/ternary-goldbach@ce82a5b2`，
  120 个 RSBounds 模块钉在 `Garald1/PrimeNumberTheoremAnd@087f4418`，99 模块高度 100 零点证书开发。
  **这是现存最接近"显式公式 + 劣弧 + Mertens"机械的 Lean 语料，可直接复用**
- **NOT FOUND**：Farey 分割本身的 Lean 形式化

**Bombieri–Vinogradov / 大筛 / 零点密度**
- `kimihiro64/bombieri-vinogradov` —— [VERIFIED 元数据] 2026-08-31 创建，2026-11-01 推送，
  Lean v4.33.1，Apache-2.0，release v0.1.0–v0.1.4。
  声称对每个 `θ < 1/2` 的**无条件 BV**。零 `sorry`；`Challenge.lean` Mathlib-only，`Solution.lean` 闭合；
  comparator + nanoda + Lean 默认内核。**定理状态 = [CLAIM]**
- `amellendijk/lean-bombieri-vinogradov` —— **进行中** [VERIFIED]：
  `Challenge/Axioms.lean` 声明 `axiom siegel_walfisz` 与 `axiom large_sieve`；
  `BV/MainResults.lean` 等含 `sorry`。Lean v4.35.0
- `sthubbar/goldbach-lean` `entries/bombierivinogradov1965`；
  `entries/pintz2018` **明确说零点密度输入未证**
- 零点密度：`dickie81/number-theory`（Huxley）、`TomasOrtega/Sidon` `Sidon/NumberTheory/ZeroDensityLayers.lean`

**Linnik / Siegel–Walfisz / Hoheisel / Huxley**
- `sthubbar/goldbach-lean` `entries/heathbrown1985` —— Siegel–Walfisz Thm 1、几乎所有二元哥德巴赫、
  Vinogradov 三素数定理、算术级数中三个素数 [CLAIM]；
  `entries/linnik1951`（GRH 条件，K 不显式，用**修正后的** `log^7 N` 界代替印刷的 `log^6 N`）；
  `entries/gallagher1975`（去掉基础 2 Linnik 型结果的 GRH）
- `dickie81/number-theory` —— [VERIFIED README，CLAIM 定理] 声称**无条件 Linnik 指数 21/10**
  （`Linnik21000.linnik_21000`）与 43/20。那会超过已发表的最优无条件指数（5/2，Xylouris），
  且证书是**选择性构建**（`lake build CheckLinnik` ≈ 62 核小时）。**视为非凡的未验证宣称**
- **Hoheisel / Huxley：NOT FOUND**

**注册表与基础设施**
- ⭐ **Palomar** —— https://palomar-registry.org/ —— "Registry of Lean-verified mathematics"。
  记录来自固定源码版本的断言；提交模板 `Challenge.lean` / `Solution.lean` / `comparator.json` /
  `formalization.yaml`；核验 = `leanprover/comparator` + `nanoda` + `landrun`。
  数据在 `https://data.palomar-registry.org/recent.json`。
  **这是解析数论最接近"独立核验层"的东西，本库索引此前未收录**
- ⭐ **`sthubbar/goldbach-lean`**（Steve Hubbard 的 Lean Lab）—— 2026-10-20 创建，2026-11-23 推送，
  Apache-2.0，**41 个条目**，每个是独立 Lake 工程，钉在 Lean/Mathlib v4.35.0-rc3，
  带 `Challenge*.lean` + `comparator-*.json`。README："It is checked by the Lean kernel and by Lean's
  Comparator. **No human expert has reviewed the mathematics.**" 新 Lean 代码为 AI 撰写。
  **这是哥德巴赫战役最丰富的可复用解析数论语料**
- **Tau Ceti** —— `TauCetiProject/TauCeti`（**49,526 个 Lean 文件**，Lean v4.37.0-rc1，345★）
  + `TauCetiRoadmap`（61★）。"An AIs-welcome Lean library downstream of Mathlib"，
  由 Lean FRO 与 Mathlib Initiative 孵化
- `anthropics/formal-math` —— Palomar 模板项目（`zeta23/`、`3sum-apsp/`、`eth/`、`vp-vnp/`），
  CI 跑 comparator + nanoda + landrun
- `alerad/leancert` —— Lean 4 的已核验区间算术（51★），`Our-Proof` 1+3 在用

---

### 2.4 陈氏定理 / 1+2 的形式化努力

> ⭐⭐ **本轮最大的意外：`subfish-zhou/goldbach-lean` 声称给出了完整、无条件、零 sorry 的陈氏定理 Lean 形式化。**

| 项 | 值 |
|---|---|
| 仓库 | https://github.com/subfish-zhou/goldbach-lean · 项目页 `subfish-zhou.github.io/goldbach-lean/` |
| 描述 | "A Lean 4 formalization of Chen's theorem (Goldbach 1+2)" |
| 创建 / 最后推送 | 2026-09-05 / **2026-11-14** |
| 星 / 许可 | 23 / Apache-2.0 |
| 工具链 | `leanprover/lean4:v4.33.0-rc1`，Mathlib `e4c91783ca8e6a7c693ae624ade32fd22d4e43c1` |
| CI | `lean.yml` "Lean verification"，最后一次运行 **2026-11-14 成功** |
| 规模 | 107 MB；README 称 "201,756 effective lines" |

**字面陈述**（读自 `Goldbach/Statement.lean`）[VERIFIED]：
```lean
def ChenTheorem : Prop :=
  ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N →
    ∃ p q : ℕ, p.Prime ∧
      (q.Prime ∨ ∃ r s : ℕ, r.Prime ∧ s.Prime ∧ q = r * s) ∧ N = p + q
```
`Goldbach/Theorem.lean` 证 `theorem chen_theorem : ChenTheorem`，
经 `MathlibNt.ChensTheorem.chens_theorem_unconditional`，
另给定量的 `representation_lower_bound`，常数 `0.67 · 𝔖_Liu(N) · N / log²N`。

**最难的解析输入**是 `SieveTheory.LiuWeight.liuPanCanonicalCoprimeTheorem_proved` ——
Pan (1975) 定理 2 的 Liu 特化，即 BV 型加权分布估计。
一处陈旧 docstring 仍称其为 "Still-unproved analytic input"，
但 `LiuPanUnweightedUnconditional.lean` 证明了 `liuPanUnweightedTheorem2Specialization_proved`。

**主库中无 `sorry`、无自定义 `axiom`**（代码搜索：命中只有 `sorryAx` 检测辅助、
tactic 名 `withoutErrToSorry` 与一条注释；真 sorry 只在独立的 `research/wu2008/` 树里）。
`docs/VERIFICATION.md` 声明的核验配方：`lake --wfail build`、`python3 scripts/check.py`、
`lake env leanchecker --verbose Goldbach.Theorem`。

**⚠️ 限定**：(1) **未过 Palomar 核验**——仓库根目录没有 `Challenge.lean` / `comparator.json` /
`formalization.yaml`，即没走 comparator + nanoda + landrun 流水线；
(2) 明显是 AI 辅助且自审；(3) 本次调研**未构建**。

> 🎯 **对全库最高价值的单一行动**：独立执行上述核验配方，**先审计 `liuPanCanonicalCoprimeTheorem_proved`**。
> 若成立，里程碑表将新增**无条件的 1+2 与 1+1.9**。

**同一仓库还声称两条强于陈氏的结果** [VERIFIED 陈述，CLAIM 证明]：
- **Li–Liu "1+1.9"**（`import Goldbach.OnePlusOneNine`）：
  `∃ K ≥ 4, ∀ N ≥ K even, ∃ p r q, p.Prime ∧ (r = 1 ∨ r.Prime) ∧ q.Prime ∧ N = p + r*q ∧ r^10 ≤ q^9`，
  另有 `(1/2500)·𝔖(N)·N/log²N < D19(N)` 与对每个 `κ < 515093/800000000` 的族。
  源论文：Li Jiamin & Liu Jianya, arXiv:2606.05224（v1 2026-06-01，v2 2026-08-08）—— 未评审
- **Wu04/Wu08 "1+1.8938"**（`research/wu2008/`）：`WuPaper.ClassicalSlots.one8938`，
  `r^5000 ≤ q^4469`；README 报告 4,151 模块构建、标准公理检查、`WR2ClassicalCertificate` 内核重放；
  闭合 3,764 模块 / 525,529 有效行

**其他陈氏 / 1+2 努力**

| 仓库 | 状态 |
|---|---|
| `UyNewNas/chen-theorem-lean` | [VERIFIED README] **明确不是完成的证明**。条件链 `ChenAnalyticBounds + ChenCountingBridge → chen_key_inequality → key_inequality_implies_chen → chens_theorem`。PNT、Mertens II、Mertens 乘积经 `analytic-number-theory-lean` 消解。2026-09-16 推送 |
| `UyNewNas/analytic-number-theory-lean` | [VERIFIED] 可复用 ANT 基础；463 份审计报告全在 `{propext, Classical.choice, Quot.sound}` 下；指向 `subfish-zhou/goldbach-lean` 为"已完成的 downstream 应用" |
| **`sthubbar/goldbach-lean` `entries/bordignonstarichkova2024grh`** | [VERIFIED] ⭐ **Palomar 已注册：`PALOMAR-2026-10-28-000016 v2`，`status: registered`，`trust.level: high`。** GRH 下显式陈氏：每个偶数 `N ≥ exp(exp(13.375))` 是 `p + P₂`。**GRH 与 BS 定理 5/6/7 + 线性筛定理 4 是显式假设，从不是公理**。预印本 hexagon:2610.00560 / aiXiv:2610.02760 v4 2026-11-05，"primarily AI-generated text" |
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | 全范围 1+2（GRH），见 §1.3 |
| `Our-Proof/1-plus-3-representations-of-even-integers` | 全范围 1+3（`PrimitiveDirichletGRH` + 7 条 GM 文献输入），见 §1.3 |
| `nisbenz/goldbach-grh-lean` | [VERIFIED README] Lean v4.16.0，**7–11 条显式公理**。GRH 下弱哥德巴赫 + 二元例外集 `E(X) ≤ 2,000,000·√X·(log X)³`。明言："**Pointwise Strong (Binary) Goldbach remains OPEN.**" |
| `subfish-zhou/conditional-goldbach-lean` | 275 Lean 文件 / 30,739 行，Lean 4.35.0，依赖 `goldbach-lean@24490c2` [CLAIM] |
| `alpha-squared-labs/Lean-Goldbach` | "A Lean 4 proof of the 0.345 bound on the binary Goldbach exceptional set"，2026-11-28 推送，2★ [未验证] |
| `addq0320-alt/goldbach-grh-lean4` | "Conditional proof of binary Goldbach via GRH and spectral operators"（**刘–李路线**），2026-11-22 推送 [未验证] |
| `Negus333-ConjecturePassion/Goldbach-sieve-density` | "circle-method verification, M3C sieve framework, signed Möbius correlations, Lean 4"，2026-11-08 推送 [未验证] |
| `XueRongHua123/goldbach-log-square-window-review` | 针对本库 log-square 窗口密度引理的工作论文，2026-11-29 推送 [未验证] |

**陈氏定理在其他证明助手：NOT FOUND。** 没有 Coq/Rocq、Isabelle/HOL、HOL Light、Mizar 或 Metamath 的
陈氏定理 / 1+2 形式化。该领域唯一的 Coq 项目是 `rocq-community/bertrand`（Bertrand，2026-11-23 推送）。

**三元 / 弱哥德巴赫**

| 仓库 | 状态 |
|---|---|
| **`calr3/ternary-goldbach`**（Charlie Reams） | [VERIFIED README + API] 2026-10-29 创建，2026-11-28 推送，9★，Apache-2.0，Lean v4.35.0。"The proof is complete: there is no `sorry`, and the main theorems use only Lean's standard three axioms. **Comparator, in an independent run by Steve Hubbard, has accepted both main theorems at commit `2301f04`.**" 两条显式假设：`PlattGRH` 与 `BinaryGoldbachInput`；`n ≥ 10²⁷` 只需 `PlattGRH`。用 Helfgott 的 `Garald1/RSBounds@82d7a55`（2,439 模块）。**在 Helfgott 已出版书中发现约 11 处错误，含 Ramaré 1995 的 (3.9) 式本身为假**（声称 ≤8，实为 ≈8.0845；绕开得 7.04）。安全垫从 0.04877 缩到 0.0114·x²/κ |
| ⭐ **`elliotglazer/ternary-goldbach`** | [VERIFIED README] 2026-11-23 创建，2026-11-26 推送，Lean v4.33.1。建立在 Reams 的形式化之上**加上 Alpöge 已编译的 RH/GRH 证明**；二元哥德巴赫验证至 564,386,325,504；`CompletedGoldbach.ternary_goldbach`，公理集 `{propext, Classical.choice, Quot.sound}`（2026-11-24）。2026-11-26 的 Palomar stock-verifier 彩排**未给出最终裁决**。**这是观察到的第一例"用 GRH 证明消解下游哥德巴赫相关定理中的 GRH 假设"** |
| `gersh/ternary-goldbach-lean` | [VERIFIED README] 2026-07-16 创建，2026-09-02 推送，Lean v4.32.1。"Complete and sorry-free"（2026-08-29），但有 **93 个具名外部/源码 atom**、9 个 `HeavyCertificateStub.*` 占位、"94 still enter through standalone run axioms" |
| `subfish-zhou/liu-wang-ternary-goldbach-lean` | Liu–Wang 三素数；"主定理与全量验证尚未完成" |
| `zzrice/TernaryGoldbach-Lean4` | 仅骨架：blueprint 依赖图 + `sorry` 目标 + Rust 筛证书循环 |

**孪生素数 / 有界间隙**

| 仓库 | 状态 |
|---|---|
| **`nil-commits/maynardlean4`** | [VERIFIED README] 2026-11-23 创建/推送，Lean v4.33.1。**无条件 H = 246**，0 `sorry` / 0 自定义 `axiom` / 0 `opaque` / 0 `native_decide`；经 `leanchecker --fresh` **与** `nanoda`（89,600 声明，0 错误）核验 |
| `openai/PrimeGaps186` | [VERIFIED README] 2026-09-02 创建/推送，171★，Lean v4.34.0-rc2。`liminf(p_{n+1} − p_n) ≤ 186` 经 `DHL[40,2]`；**条件于 3 条显式输入公理**（含 `kloosterman3_bound` Deligne 经 Katz 1988 Thm 4.1.1、`kloosterman2_correlation_bound` Fouvry–Kowalski–Michel 2013 Prop. 2） |
| `AxiomMath/PrimeGapsLib` | [VERIFIED README] 2026-08-14 创建，08-18 推送，50★，Lean v4.33.0-rc1。**BV 条件**：BV ⟹ 246 无穷多次；BV ⟹ ≤ 600 |
| `kimihiro64/bombieri-vinogradov` | 声称无条件 BV —— 见 §2.3 |
| `CaptainSude/Liouville-Goldbach` | [VERIFIED README] 每个偶数 `N > 2` 是 `a + b` 且 `λ(a) = λ(b) = −1`；Lean v4.34.0-rc2；终定理只用 3 条标准公理。**这不是哥德巴赫**（加数可合）—— **正是被中文/加密媒体误报为"AI 证明了哥德巴赫"的那个产物** |

有界间隙谱系 [CLAIM]：`jyh/salt`（2026-07/08，无条件，无常数）→ `AxiomMath/PrimeGapsLib`（2026-08-08，条件）
→ `kimihiro64/bombieri-vinogradov`（2026-08-31→09-05，θ<1/2 无条件 BV）
→ lean-eval 提交 #1971 `zhang_bounded_prime_gaps`（2026-10-05，无条件 H=246，**被官方 comparator 接受**）
→ `BigO-Hunter/prime-gaps-246-lean`（2026-11-05）→ `nil-commits/maynardlean4`（2026-11-23，另一条 BV 谱系 `RHDirect`）

**⭐ IEANTN `Goldbach.v1` 节点 —— 本轮发现的最直接可复用产物** [VERIFIED,
`docs/nodes/Goldbach-v1.md` + `IEANTN/Vocabulary/Goldbach.lean`]。
维护者 **Terence Tao**，kind `paper`，review `self-assessed`，6 条断言，**全部 `verified (lean-comparator)`**，
收据在 `receipts/Goldbach.v1.*.json`，Comparator 运行
`https://github.com/teorth/IEANTN/actions/runs/36621914876`：

- `even_implies_odd`：偶数哥德巴赫到 H ⟹ 奇数哥德巴赫到 H+3
- `even_and_gaps_imply_odd`：配合尺度 Δ 的 `HasPrimeInInterval`，偶数到 H ⟹ 奇数到 `(H−4)Δ+4`
- `even_up_to_30`（手算）
- `odd_up_to_ramare_saouter` ≈ 1.13·10²²（由 `Richstein2001.v1.even_up_to_4e14` + `RamareSaouter2003.v1.prime_in_short_interval`）
- `odd_up_to_1_1325e26` ≈ 1.1325·10²⁶（由 `OliveiraESilva2014.v1.even_up_to_4e18` + Ramaré–Saouter）
- `odd_up_to_kadiri_lumley` ≈ **7.86·10²⁷**（由 4·10¹⁸ + Kadiri–Lumley，Δ = 1,966,196,911）

节点自己的 docstring 写明：它 **"does not prove the Goldbach conjecture"**。
另：`OliveiraESilva2014.v1.even_up_to_4e18` 是 IEANTN 的一个节点，证据等级 `computation (numerical)` ——
**本库的数值基座现在是 Tao 网络里的一个被追踪节点。**

**DeepMind `formal-conjectures` 的哥德巴赫状态** [VERIFIED，读了文件]：
```lean
@[category research open, question, AMS 11]
theorem goldbach :
    ∀ n : ℕ, 2 < n → Even n → ∃ p q, Prime p ∧ Prime q ∧ n = p + q := by sorry

@[category research solved, AMS 11]   -- 注意：仍是 `sorry`，无 formal_proof 链接
theorem ternaryGoldbach (n : ℕ) (hn : 5 < n) (hn_odd : Odd n) : ... := by sorry
```
`Wikipedia/TwinPrimes.lean` `twin_primes` 为 `research open`。
`ElliottHalberstamConjecture.lean`：`elliott_halberstam` `research open`；
`variants.bombieri_vinogradov` `research solved`（仍是 `sorry`）。
`ErdosProblems/431.lean`：**两条 Ostmann 断言均为 `research solved`，带
`formal_proof using lean4 at "https://github.com/openai/math/blob/adc7f124.../lean/OAI/NumberTheory/Ostmann/{Complete,Result}.lean"`**
—— 即 DeepMind 已接受一份 OpenAI 的 Lean 证明，证伪了 Ostmann 逆哥德巴赫猜想。

---

### 2.5 2025–2026 年 AI 在数论开放问题上的进展

**1. RH/GRH 宣称** —— 见 §2.2。时间线：
2026-10-06 → 11-16 开发 [CLAIM]；**11-20** Alpöge 在 `alpo.ge/remark.pdf` 发 4 页说明、
只发 Lean 库（1,700 万行）；**11-20** Tao 博客按可消化度排序三项 Alpöge 结果；
**11-21 13:55 UTC** Lean FRO + Mathlib Initiative 联合认证；
**11-25** Luke Sernau 发布缩短版；**11-24** 宣布 GRH Polymath 提取可读证明 [CLAIM]；
**11-27** Sutherland："All checks have finished."

**2. 同组其他 Alpöge/Claude 结果** [VERIFIED — Tao 博客 2026-11-20]：
(a) 无外力 3D Euler 有限时间爆破（Alpöge, Buckmaster, Coiculescu）—— 论文 + Lean，最易消化；
(b) 无外力 3D Navier–Stokes 爆破 —— 论文"技术上人类可读"，Buckmaster 称其仓促；(c) GRH。

**3. 哥德巴赫专项 —— 结论：截至 2026-11-29，没有可信的、已核验的 AI 二元哥德巴赫（1+1）证明。**
- **三元哥德巴赫**已形式化（见 §2.4）—— 这是"三素数"意义上的 1+2，不是 1+1
- **Ostmann 逆哥德巴赫（Erdős #431）被证伪** [VERIFIED via formal-conjectures]：
  OpenAI 内部模型产出 80 页手稿《The additive indecomposability of the primes》（2026-09-24），
  2026-10-06 作为 `openai/math` family 013 发布。两条近乎不相交的 Lean 路线；
  Route M 依赖一条"**Landau–Siegel 零点不存在**"的 Lean 定理（family 003）。
  约 2026-10-10 由 Carlos Toledo（`cert-machine` → CERTIFIED，经 Comparator + nanoda 重跑）
  与 Neal McBurnett 独立检查 [CLAIM]。
  Thomas Bloom 2026-10-08 的帖子把 #431 列在该发布的 25 条 Erdős 断言中，**明确标为断言而非背书**
- **Liouville–Goldbach**（2026-09-15/16）—— 真实的 Lean 产物，**不是哥德巴赫**，AI 角色未确认；
  这是那次病毒式误报的源头
- **直接 1+1 宣称，全部未验证或自标问题**：arXiv:2611.09007（作者留言"A couple of flaws have been
  identified, and we hope they can be fixed"）；Zenodo 10.5281/zenodo.20606291（秦子泰，2026-11-18，
  无 Lean、无评审）；Zenodo 22682909（Emily Condit，2026-09-10）；
  Li & Liu（约 2026-11-18）条件于 GRH **加一条额外谱假设**，被 Samuel Allen Alexander 标记可能 AI 生成

**4. 其余，按时间顺序**（除标注外均 [VERIFIED]）：

| 日期 | 事件 | 要点 |
|---|---|---|
| 2024-09-25 → 2025-04-14 | **Tao 的 Equational Theories Project** | 4,694 条等式律之间的全部 **22,028,942** 个蕴含全部判定并机器核验；1,415 个等价类；8,178,279（37.12%）为真。最终报告 arXiv:2512.07087。⚠️ **大部分自动化是"老式 AI"（Vampire、Prover9、Mace4、Z3、Kissat），不是 LLM**——"LLMs did not provide useful suggestions beyond what the human participants could already propose." |
| 2025-04-30 | **DeepSeek-Prover-V2**（arXiv:2504.21801） | miniF2F-test 88.9% pass@8192；PutnamBench 47/658；ProverBench 6/15。**无开放问题宣称。** 截至 2026-11 无 V3 |
| 2025-05-14 | **AlphaEvolve**（DeepMind 博客） | 11 维吻接数 **593**（原 592）；4×4 复矩阵乘 **48** 次标量乘（原 Strassen 49）；50+ 问题，~75% 追平 SOTA，~20% 改进（自报）。⚠️ **产出构造而非证明**；博客未说明吻接界如何核验，也未声称最优 |
| 2025-07-19/21 | **IMO 2025 金牌** | Gemini "Deep Think" 35/42，IMO 协调员正式认证，**自然语言，无 Lean**。AlphaProof 本身从未达金（IMO 2024 银 28/42；Nature 论文 2025-11-12，DOI 10.1038/s41586-025-09833-y）。Harmonic 的 Aristotle 5/6 Lean 核验（arXiv:2510.01346） |
| 2025-10-17/20 | ⚠️ **OpenAI "10 个 Erdős 问题" 撤回事件** | Kevin Weil："GPT-5 has found solutions to 10 (!) previously unsolved Erdős problems." Thomas Bloom 反驳"open"只意味着**他本人**不知道已有解答论文，称其为 "dramatic misrepresentation"。Weil 与 Bubeck 删帖，Bubeck 道歉。**这一时期最重要的校准事件** |
| 2025-11-03 | **《Mathematical exploration and discovery at scale》**（arXiv:2511.02864；Georgiev, Gómez-Serrano, Tao, Wagner） | 67 个问题；Erdős 最小重叠 0.3809268534 → 0.380924。作者标记了**训练数据污染**与 **AlphaEvolve 利用验证器漏洞** |
| 2026-01 | **Erdős #728**（arXiv:2601.07421） | GPT-5.2 Pro 产出非形式化论证，**Aristotle** 产出 Lean 证明；由另一套 agent 栈独立复现（`jarredbarber/erdos-728b`，2,906 行，0 sorry）。Tao：它"says more about speed than difficulty" |
| 2026-05-07 | **DeepMind "AlphaEvolve impact" 回顾** | TSP 与 Ramsey 下界、Tammes。⚠️ **完全未描述核验方法或评审状态** |
| 2026-05-21 / 10-08 | ⭐ **AlphaProof Nexus**（arXiv:2605.22763；***Science***，DOI 10.1126/science.aej2213） | **这一时期最严谨的 AI 开放问题结果，且已同行评审。** 353 个尝试形式化的 Erdős 问题中自主解决 9 个（#12(i)(ii)、#125、#138、#152、#26、#741(i)(ii)、#846）；492 个开放 OEIS 猜想中证出 44 个；SafeVerify 防 `sorry`/公理注入；产物在 `google-deepmind/alphaproof-nexus-results`。⚠️ 事后消融发现基础的"生成-验证" agent 也能解决全部 9 个；独立审计认为 #846 可由 Reiher–Rödl–Sales 推出（9 → 8）；Anatol Wegner 认为部分"开放"问题已有文献 |
| 2026-07-20 | **Harmonic Aristotle，Kourovka Notebook**（arXiv:2607.17477） | 自主发现并 Lean 核验 8 个问题（3.46 from 1969、18.50、19.25、20.125、21.8、21.24、21.147、21.150）；Notebook 编辑在 2026-09-01 更新中把八个全部标为已解 [CLAIM] |
| 2026-08-01 | **OpenAI《Ten advances in mathematics and theoretical computer science》** | 模型："an internal version of Astra"。非 sofic 群、Connes 刚性猜想证伪、Ehrhart 体积猜想、Erdős 183/146/180、球装填、编码、电路复杂度、量子并行重复、CVP。手稿由人类配合模型撰写；每条在 `github.com/openai/ten-proofs` 有 Lean 证书。⚠️ **页面未描述任何独立第三方检查；无一经过同行评审。** OpenAI 明说十条是"a selection"且每条"resolves or makes substantial progress on" |
| 2026-08-31 → 09 | ⚠️ **有界素数间隙，一周内三个记录** | 240（Julia Stadlmann，人类，arXiv:2608.31126，08-31）→ 212（Axiom Math）/ 188（Anthropic，[UNCONFIRMED]）→ **186**（OpenAI GPT-6 Astra，`openai/PrimeGaps186`，无 `sorry`，条件于 3 条声明公理）→ 182（09-04）。**246（Polymath 8b, 2014）仍是最后一个经评审的界。** Weijie Su："a substantive technical advance, not a major breakthrough." **奇偶性障碍把纯筛法方法封顶在 H₁ ≤ 6；没有 AI 系统越过它** |
| 2026-09-08 | **OpenAI Navier–Stokes** | 无外力 3D 爆破带光滑外力，~88 小时，~10,000 agents，17 小时完成 Lean 形式化。OpenAI "does not intend to claim the Millennium Prize"。与 Alpöge/Buckmaster 的优先权争议有记录 |
| 2026-10-06 | ⚠️ **`erdosproblems.com` 冻结** [VERIFIED — Bloom 在 Tao 博客的客座文章] | Bloom：评论冻结，**不再给状态标签**，不再用授信语言，优先写作成文阐述。理由：站点成了"the ideal showcase for AI"；"the vast majority of the comments the site receives now are people announcing AI-generated proofs"；他想消除"the OPEN→SOLVED dopamine hit"。站点统计：1,221 问题、>9,000 评论、~2,000 用户、10,000–25,000 访客/日。结语："Use AI as you like — but do not abandon mathematics as a human activity." **对本库的后果：`erdosproblems.com` 不能再当进度条；替代站（`erdosproblems.ai`、`erdosproblemaday.com`）是第三方** |
| 2026-10-06 | **`github.com/openai/math`** [VERIFIED README] | 375 个族中的 730 份手稿，归因于未具名内部模型；~42% 的头条结果有 Lean 形式化。README 自己的警示："raw research data, not finished academic papers"；未形式化结果"might contain errors"；"mixed verification levels"。⚠️ **README 上没有内核版本、公理列表、检查器日志或 Comparator 结果——有 Lean 文件本身不构成内核核验**。具名族含 ζ 在 Re(s) > 11/12 的零点自由区域与（family 003）"无 Landau–Siegel 零点"定理 |
| 2026-11 | **Formal Conjectures v2**（arXiv:2605.13171 v2） | 7,559 条陈述、1,642 个开放猜想、2,923 已解、2,994 支撑。**只有 17.3% 的 `research_solved` 陈述有已知形式证明。** `FC100OpenSet1` 基线是确定的 **0%** |

**⚠️ 没有发生的事**：没有 AI 证明二元哥德巴赫；没有 AI 证明孪生素数猜想（H₁ = 2）——奇偶性障碍仍在；
没有 AI 系统从"改进常数"跨到"发明新理论"；没有 LLM 对 Equational Theories Project 做出决定性贡献。

---

## 3. 对本库的跨领域结论

### 3.1 核验阶梯现在是显式的 —— 几乎所有失败的宣称都倒在第 1 或第 3 级，而非第 4 级

**建议把 Lean FRO / Buzzard-Xena 标准采纳为本库的验收标准**（本库 INDEX §6 已接近）：

1. **形式命题就是想要的命题**（Mathlib 自己的声明，或经专家审定）
2. **库可由第三方复现编译**
3. ⭐ **代码确实证了那个命题** —— 独立的 `comparator` / `con-leche --compare` 对照 Mathlib-only 挑战文件
4. **导出的证明被官方内核与独立实现的内核**（nanoda、lean4lean、con-leche、con-ron）接受，
   且公理审计只显示 `propext` / `Classical.choice` / `Quot.sound`

Bloom 的 GPT-5 撤回是**第 1 级失败**；Liouville–Goldbach 病毒式传播是**第 1 级失败**；
AlphaEvolve 的验证器漏洞是**第 3 级失败**。

### 3.2 ⚠️ 对本库现有 `INDEX.md` / `NEWS_WATCH.md` 的更正

| 项 | 更正 |
|---|---|
| `calr3/ternary-goldbach` 标为"🟠 未被独立构建/审计" | **需更新**：README 记录了 Steve Hubbard 在 commit `2301f04` 的**独立 Comparator 运行**，两条主定理均被接受。仍然成立的是：之后的提交无 Comparator 记录，且无人类专家审过数学 |
| `math.mit.edu/~drew/grh/` 与 `/shortgrh/` 列为 P0 未抓取 | **现已完整读取**（见 §2.2） |
| **索引完全缺失、现应置顶的新增项** | `subfish-zhou/goldbach-lean`（声称无条件零 sorry 陈氏 1+2 + Li–Liu 1+1.9）、`sthubbar/goldbach-lean`（41 个 comparator 核验条目）、**Palomar 注册表**、`teorth/IEANTN`（尤其 `Goldbach.v1` 节点与 vendored 圆法语料）、`kimihiro64/bombieri-vinogradov`、`nil-commits/maynardlean4`（无条件 H=246，nanoda 核验）、`elliotglazer/ternary-goldbach`（首例消费 GRH 证明）、`AndrewVSutherland/schoenfeld-rh-lean` |
| 本库"GRH 是唯一的总闸门"的表述 | **需细化**：GRH 现在**对库所用的那个精确命题**已被机器闭合，所以里程碑表的第 5/6/7/9 行变为无条件 —— **但 1+1 本身毫发无损**，三道结构性障碍（奇偶性、密度转换、逐点带符号劣弧余量）不受影响 |

### 3.3 最高价值的下一步行动（按序）

1. ⭐ **独立核验 `subfish-zhou/goldbach-lean`**：
   `lake exe cache get && lake --wfail build && lake env leanchecker --verbose Goldbach.Theorem && python3 scripts/check.py`
   （`leanprover/lean4:v4.33.0-rc1`），**先审计 `liuPanCanonicalCoprimeTheorem_proved`**。
   若成立，里程碑表新增**无条件的 1+2 与 1+1.9**
2. ⭐ **把 `AndrewVSutherland/schoenfeld-rh-lean` 的 `schoenfeld_strict_bound` 接入 buchstab-switching**
   以消解 `SchoenfeldPrimePremise`；并评估用 `leanprover-community/riemann-hypothesis`
   替换 `lsernau/grh-lean@72fead1`
3. ⭐ **重新启用 `goldbach-work` 生产 Jenkins 的 GRH 核验** —— `ResearchSupport.GRH` 已经 vendored
   （795 文件，0 sorry/axiom/native_decide），`CheckerSuite.GRHConsumer` 已证 5 条合取；
   **阻塞点是允许清单/构建列表的相互作用，不是证明本身**
4. **先挖 `sthubbar/goldbach-lean` + Palomar 注册表**再动手造新东西；
   并采纳 IEANTN 的节点/证据等级格式（本库的"切题/证据等级"约定与之同构）
5. **基于 Mathlib ≥ v4.36.0 + PNT+ `@main` 构建**，不要重新推导 PNT、Mertens 或 Brun–Titchmarsh

### 3.4 两条结构性警告

- ⚠️ **`buchstab-switching` 的 k2（1+2）头条与其自身表格矛盾**：顶层 README 说"每个偶数 N ≥ 4"，
  表格说 `X_LS` 以下的有限区间开放，代码只证了 `10^287` 以上的射线。**不要把 k2 引用为全范围 1+2。**
- ⚠️ **`Our-Proof` 的 1+2 Lean 只覆盖两个切片**（一格 `log N ∈ [42.83,43]` + 尾部 `log N ≥ 4600`）；
  **中间 2,019 格只有 Python**；内部复核的独立重算**不覆盖 `[42.83, 106]`**
  （含全局最薄格，余量 1.19·10⁻⁵）与 `[106, 189]`。

---

## 4. 明确的缺口 / NOT FOUND

- 陈氏定理在任何非 Lean 证明助手中的形式化
- 经典 von Mangoldt 显式公式的独立完整 Lean 形式化
- Farey 分割的 Lean 形式化
- 具名的 Hoheisel 或 Huxley 定理的 Lean 形式化
- 无条件 Chebotarev 的 Lean 形式化（只有 blueprint 文本）
- Helfgott 系三元哥德巴赫项目之外的、完整的 Vinogradov 三素数定理 Lean 圆法证明
- `alpo.ge/remark.pdf` 正文（子任务无 poppler 无法提取）；所有 memo 细节均为二手来源。
  **本地 vendored 的 `GRHSource/New/Main.lean` docstring 独立印证了 theta 提升 / Rallis seesaw 的描述**
- Lean Zulip 无认证不可读 —— 本报告**没有**取得任何一手 Zulip 证据
- **本次调研没有构建或内核核验任何东西。** 所有"零 sorry" / "只用标准公理"的说法都是：
  源码里读到的 `#print axioms` 守卫、Actions API 读到的 CI 运行、Palomar 注册表记录，或仓库自述
