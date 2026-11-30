# ⭐ P0 专题：GRH 前提的现状与接驳方案

> 建立时间：2026-11-29 · 建立者：job_hub_collect_index_att_1
> **本文件是全库最高优先级的可执行项。**
> 原始件：`sources/lsernau_grh_compact_*`、`sources/gh_repo_meta_lsernau_grh_lean.txt`、
> `sources/lsernau_commit_72fead1.json`

---

## 0. 一句话结论

> **本项目三条战线共用的总闸门前提 `DirichletLNonvanishingRightOfHalf`，
> 现在已经有一个 Lean 机器证明，仓库正是本项目已经在引用的那一个，
> 而且命题名一字不差。**

`buchstab-switching` 的 k3 主条件定理 `all_even_one_plus_three_of_classical` 假设：

```lean
-- k3/BuchstabSwitching/External/CharacterSums/DirichletGRH.lean
DirichletLNonvanishingRightOfHalf
```

而 `lsernau/grh-lean` @ **`72fead102f663d5c7a407964a13dc0cf9d977207`**
的 `grh-compact/src/Statements.lean` **原文定义**（本次抓取，逐字）：

```lean
import Mathlib

def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2

def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

**k3 README 的原文引用**：
> Assuming `DirichletLNonvanishingRightOfHalf` (generalized half-plane non-vanishing for Dirichlet
> L-functions, matching `https://github.com/lsernau/grh-lean` at commit
> `72fead102f663d5c7a407964a13dc0cf9d977207`, `grh-compact/src/Statements.lean`)

**本次核验：commit `72fead1` 存在**，日期 **2026-11-25T20:38:07Z**，提交信息 **"Lean proof of GRH"**。

---

## 1. `lsernau/grh-lean` 仓库档案

| 项 | 值 |
|---|---|
| 全名 | `lsernau/grh-lean` |
| 描述 | *A short Lean 4 proof of the Generalized Riemann Hypothesis* |
| **引用 commit** | **`72fead102f663d5c7a407964a13dc0cf9d977207`**（2026-11-25T20:38:07Z，"Lean proof of GRH"） |
| 创建 | 2026-11-25T20:42:55Z |
| 推送 | 2026-11-25T20:45:04Z（**单次提交**） |
| 更新 | 2026-11-29T11:27:22Z |
| 星 / fork / issue | **1,169 / 137 / 5** |
| 许可 | **Apache-2.0**（"Copyright 2026 Anthropic, PBC"） |
| 语言 / 体积 | Lean / 11,782 KB |
| 默认分支 | `main` |
| 维护状态 | **"Research artifact. Not maintained and not accepting contributions."** |

### README 原文（逐字）

> # GRH for Dirichlet L-functions, in Lean 4
>
> Research artifact. Not maintained and not accepting contributions.
>
> A Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann Hypothesis for Dirichlet
> L-functions, built on Mathlib and using only the axioms `propext`, `Classical.choice` and `Quot.sound`.
>
> The proof is based on Levent Alpöge's, with Claude (https://alpo.ge/remark.pdf). This repository is a
> shorter version, produced in collaboration with my colleagues at Anthropic, and Claude.
>
> ## Two editions
> - `grh/`: readable edition, about 300,000 lines. Start at `grh/GUIDE.md`.
> - `grh-compact/`: the same five theorems, about 76,000 lines.
>
> ## Build
> Needs **Lean v4.35.0** and **Mathlib at commit `56a00585`**. …
> A build takes one to two hours on 12 cores with 24 GB of memory (about 85 minutes more if the Mathlib
> cache is missing).
>
> ## Status
> **The proof has passed machine checks only, listed in each folder's README.
> No mathematician has read it through, and no paper comes with it.**

---

## 2. 核验状态（**逐条区分**）

| 层次 | 状态 | 证据 |
|---|---|---|
| **Lean 内核** | ✅ 通过 | 全部模块编译零错误；`scripts/PrintAxioms.lean` 显示只用 `propext`、`Classical.choice`、`Quot.sound` |
| **独立内核** | ✅ 通过 | `nanoda`、`con-leche`、`con-ron`、`lean4lean` 与 Lean 官方内核均接受 |
| **命题保真度** | ✅ 通过 | `lake comparator --paranoid`（"Your solution is okay!"）；`con-leche --compare` 对照 Mathlib-only 挑战文件，确认形式化命题就是 Mathlib 自己的定义 |
| **第三方独立构建** | ✅ 通过 | **Andrew Sutherland（MIT）** 与 **Michael Rubinstein（Waterloo）** 各自独立确认两个版本：完整编译、内核重放全部模块（可读版 **803** / 紧凑版 **794**）、公理审计、paranoid comparator、独立检查器。Sutherland 的核验过程本身也用了 Claude Code |
| **人类通读** | ❌ **未做** | README 原文："No mathematician has read it through, and no paper comes with it." |
| **同行评审** | ❌ **未做** | 无论文；克雷研究所仍列 RH 为 Active |
| **范围** | ⚠️ **仅 Dirichlet L-函数** | Dedekind ζ、Hecke L-函数、自守 L-函数**未核验**；ERH 未证 |

> ⚠️ **判定**：🟢 **机器核验层面已是本项目可用的最强前提**；🟠 **人类数学层面尚未被接受**。
> 本库建议：**在工程上按"可用"推进接驳，在表述上按"条件性"陈述**——
> 即写成"假设 `lsernau/grh-lean` @ `72fead1` 的机器证明成立"，而不是"无条件"。

---

## 3. 三份 GRH / 零点自由半平面 成果的区分（**不要混淆**）

| # | 成果 | 仓库 / 出处 | 结论 | 规模 | 工具链 | 核验 | 本项目谁在用 |
|---|---|---|---|---|---|---|---|
| **A** | **Alpöge 原始版** | `leanprover-community/riemann-hypothesis` @ `dc76b278` | RH + Dirichlet GRH | **~1,700 万行 / 175,187 模块** | Lean/Mathlib **4.33.1** | Lean FRO + Mathlib Initiative 联合背书（2026-11-21）；Sutherland 核验页；4 个独立内核 | **goldbach-work**（ROADMAP 引用） |
| **B** | **Sernau 缩短版** | `lsernau/grh-lean` @ `72fead1` | 同样 5 条定理 | **76,000 行（紧凑）/ 300,000 行（可读）** | Lean **v4.35.0** + Mathlib `56a00585` | Sutherland + Rubinstein 独立确认；paranoid comparator；4 个独立内核 | ⭐ **buchstab-switching k3**（逐字引用同一 commit 与文件名） |
| **C** | **OpenAI 准黎曼猜想** | `openai/math` family 003（2026-09-30 定稿，10-06 发布） | **不是 RH** —— Dirichlet/Hecke L-函数的**一致零点自由半平面 $\operatorname{Re}s>7/8$** | 199 页 + ~48.6 万行 Lean | — | 🔴 **`[未验证]`** —— Lean 陈述经两个内核复核，但 **199 页人类证明未经独立验证**；第三方审计（`tomoto0/quasi-rh-audit-public`）结论 "major revision / not independently verified" | 无人直接用；**但它是 Pintz–Althöfer 7/12 与 Li–Liu $N^{1/2}(\log N)^{100}$ 的承重输入** |

### 关于 C 的社区反应（**记录分歧**）

- Kontorovich："instant Fields Medal"；
- Radziwiłł："horribly written… immediate rejection"，但同时说他现在能勾勒出证明；
- Sarnak：拒绝称之为定理；
- Calegari："something was clearly missed"。

> 🎯 **C 是 2026 年文献中最大的活体风险**：若 C 不成立，
> `arXiv:2610.15559`（Pintz–Althöfer 例外集指数 7/12）与 `arXiv:2610.26756`（Li–Liu）
> 的头条结论**同时失效**。**本库不把 7/12 当作已证的例外集指数。**
> 当前最好的**无条件**指数仍是 **Pintz 2018 的 0.72**（arXiv:1804.09084）。

---

## 4. 本地三条战线的工具链错配（**接驳的实际障碍**）

| 项目 | Lean | Mathlib | 与 B（Sernau 缩短版）的差距 |
|---|---|---|---|
| `buchstab-switching/k3` | **v4.36.0** | `fc4f59e5` | ⚠️ **v4.36.0 vs v4.35.0**；Mathlib `fc4f59e5` vs `56a00585` |
| `goldbach-work/lean` | **v4.36.0** | `fc4f59e5` | ⚠️ 同上 |
| `The-global-1-plus-2/section-2-3-lean` | **v4.35.0** | 未记录 | ✅ **Lean 版本匹配**（Mathlib 需核对） |
| `lsernau/grh-lean`（B） | **v4.35.0** | `56a00585` | — |

**关键观察**：**Our-Proof 的 Lean 形式化已经用 v4.35.0**，
而 buchstab-switching 与 goldbach-work 用 v4.36.0。
这意味着：
- **接驳 B 到 buchstab/goldbach 需要跨一个大版本 + 换 Mathlib commit** —— 而 `goldbach-work/AGENTS.md` 明确
  **"不要运行 `lake update` 以免改变依赖版本"**，且 Jenkins 权威核验锁定 **Lean 4.36.0 + Mathlib `fc4f59e5`**。
- **对 goldbach-work 而言**，生产 Jenkins **暂停 GRH 核验**（`sources/movan_join_zh.txt`），
  所以即使接驳成功，**线上也不会验收**。
- **对 buchstab-switching 而言**，这是纯本地工程，可以自由升级工具链——**但会作废现有全部 `.olean` 缓存**，
  且 `ROBIN_FORMALIZATION_LESSONS.md` 记录了 16 GB 内存下 `lake build` 的内存爆炸教训。

---

## 5. 可执行的接驳方案（**按风险从低到高**）

### 方案 1（推荐 · 零风险）：**只读引用 + 前提转述**

不升级任何工具链。在 k3 的 `External/CharacterSums/DirichletGRH.lean` 中，
把 `DirichletLNonvanishingRightOfHalf` 的**来源说明**从"匹配 `lsernau/grh-lean` @ `72fead1`"
升级为"**该命题在 `lsernau/grh-lean` @ `72fead1` 的 `grh-compact/` 中已被机器证明**"，
并在 `AxiomsAudit.lean` / `AxiomsCheckK3.lean` 的注释中记录核验状态。

- ✅ 不破坏任何现有构建；不触发缓存失效；
- ✅ 表述诚实（仍是条件性定理，但前提从"文献断言"变为"机器证明"）；
- ⚠️ 不改变定理的**形式**条件性。

### 方案 2（中等风险）：**独立 checkout B，跨版本对齐后在本地合成**

```bash
git clone https://github.com/lsernau/grh-lean.git grh-lean      # 单 commit，11.8 MB
cd grh-lean/grh-compact && lake exe cache get && lake build      # 1–2 h / 12 核 / 24 GB
lake env lean scripts/PrintAxioms.lean
```

然后在**独立目录**中把 k3 的 `ClassicalBasicLemmas` 中 `DirichletLNonvanishingRightOfHalf` 字段
用 B 的定理实例替换，验证 `all_even_one_plus_three_of_classical` 能否**无条件**通过。

- ⚠️ 需要在 v4.35.0 下重建 k3（**或**把 B 移植到 v4.36.0 + `fc4f59e5`）；
- ⚠️ **必须遵守 `ROBIN_FORMALIZATION_LESSONS.md`**：
  `weakLeanArgs = ["-j1"]` 控内存、禁止并行 `lake build`、`core.autocrlf=false`、
  生成 `.lean` 数据表时 `newline="\n"`；
- ✅ 成功后 k3 的全范围 1+3 从"GRH + 4 前提"变为"**仅 4 条经典前提**"。

### 方案 3（高风险 · 不建议现在做）：**把 B 移植进 goldbach-work 并恢复生产 GRH 核验**

`goldbach-work` 的 ROADMAP 明确记录：
> 生产 Jenkins 暂时关闭 GRH 核验。现行 guard 会将允许清单的全部模块列入构建，
> 实测给旧题加入 `ResearchSupport.GRH` 会连同 Mathlib-only 提交一起阻断。
> 待生产恢复 GRH 核验后，将该模块加入两个原 ID 的允许清单并同步受信基线。

**这是导演/维护者的决策点，不是本 Attempt 的范围。** 需要：
更新 Jenkins 受信快照 → 确认实际版本与 Mathlib 提交 → 同步 `AGENTS.md` §线上权威判题。

---

## 6. 与本地 Mertens 拆题链的交叉复用（额外发现）

`ROBIN_FORMALIZATION_LESSONS.md` 把 **`MertensPrimeSumPremise`**（`External/MertensSums/`）
列为"下一阶段推荐无条件目标"，并给出配方：
把 $\sum_{p\le x}\frac1p$ 表达为 $\frac{\vartheta(x)}{x\log x}+\int_2^x\frac{\vartheta(t)(1+\log t)}{t^2(\log t)^2}\,dt$，
直接调用 Mathlib 的 `sum_mul_eq_sub_sub_integral_mul`。

而 `D:/hajimi/stage_approved/job_r3..r23_mertens_*` 是 **goldbach-work 上游的 Mertens 拆题链**，
12 轮下来已经把显式上界推进到：
$$\sum_{p\le x}\frac{1}{p}\le \log\log x+\gamma+\frac{6836\times10^{-9}}{\log x}\qquad(x>10^{19})$$
（R23 的 `r23_summary.json`；关键技巧：左端点上取整桥 + 无导数证明配方 + 保留 `.olean` 加速下一轮）

> 🎯 **两条战线在攻同一条经典引理**。建议：
> 把 goldbach-work 的 `Conjectures.Goldbach.*` 中已核验的 Mertens 相关模块
> （可在 `verified-imports.json` 中检索）移植到 buchstab-switching 的 `External/MertensSums/`，
> **可能直接消解 `ClassicalBasicLemmas` 的第 4 条前提**。
> 这样 k3 的条件性就从"GRH + 4 前提"降到"GRH + 3 前提"（再叠加方案 2 则降到 3 条）。

---

## 7. 本专题的待办

- [ ] **P0-a** 在**独立目录**克隆 `lsernau/grh-lean` @ `72fead1`，`lake exe cache get && lake build`，
      跑 `scripts/PrintAxioms.lean`（本机 16 GB 内存——按 `ROBIN_FORMALIZATION_LESSONS.md` 需先加 `weakLeanArgs = ["-j1"]`）
- [ ] **P0-b** 抓取 `grh-compact/README.md` 与 `grh/GUIDE.md`，确认 5 条定理的确切导出名
      （`Statements.lean` 只是 `def ... : Prop`，需找到 `Main.lean` 中的定理陈述）
- [ ] **P0-c** 抓取 Sutherland 的核验页 `math.mit.edu/~drew/grh/` 全文，核对 803/794 模块数与 paranoid comparator 记录
- [ ] **P0-d** 抓取 `alpo.ge/remark.pdf`（Alpöge 4 页说明）
- [ ] **P1** 评估把 B 移植到 Lean v4.36.0 + Mathlib `fc4f59e5` 的工作量（决定方案 2 是否可行）
- [ ] **P1** 检索 `verified-imports.json` 中的 Mertens 相关模块，评估移植到 `External/MertensSums/`
- [ ] **P2** 追踪 OpenAI 准黎曼猜想（C）的第三方审计进展——它是 7/12 与 Li–Liu 的承重输入
