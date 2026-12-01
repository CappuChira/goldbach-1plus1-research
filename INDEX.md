# 哥德巴赫 1+1 攻关资料库 · 分类索引中心

> **主目标**：最终攻克 1+1（二元/强哥德巴赫猜想）
> **次目标**：发明新的数学工具
> 建立时间：2026-11-29 · 建立者：`job_hub_collect_index_att_1`（claudecode / MiniMax-M78 max）
> 模式：SHARED_PROJECT · 根目录 `D:/hajimi/research_hub/`

---

## 0. 如何使用本索引

| 文件 | 内容 | 更新方式 |
|---|---|---|
| **`INDEX.md`**（本文件） | 总分类索引：双维度（主目标 / 次目标）+ 负面结果 + 资产清单 | 人工维护，每轮巡检后修订 |
| ⭐ **`WHITEPAPER_1PLUS1_AND_TOOLS_V1.md`** | **面向人类数学家的总白皮书 v1.0**（Wave 7C）：1+1 障碍全景与精确量化刻度 / 死路与伪证明图谱（含复活条件）/ 原创工具清单 / 下一步 3–5 条前沿突破口 | Wave 7C 定稿（2026-11-30），后续按轮次升版 |
| `NEWS_WATCH.md` | 网络巡检记录，**追加式**，不覆盖历史 | 每隔数小时追加 `## 第 N 轮巡检` |
| `REPO_SYNC.md` | 三个仓库的同步状态、红线自检、可回滚命令 | 每次 `git fetch`/`pull` 后重写 |
| `sources/our_proof_snapshot.md` | Our-Proof / Global 1+2 资料快照 | 站点或仓库变更时重抓 |
| `sources/*` | 原始抓取件（HTML / API JSON / 只读导出的分支文档） | 只增不改 |
| `assets/open_gaps_index.md` | **164 条开放缺口全表**（含 Lean 命题） | 由 `unproved_gaps.json` 自动生成 |
| `assets/lemma_status_index.md` | **535 条已发布引理状态全表** | 由 `status_snapshot.json` 自动生成 |
| `repos/The-global-1-plus-2-Goldbach-conjecture/` | 新克隆的论文 + 证书 + Lean 工程 | `git pull` |
| `logs/repo_sync_2026-11-29.txt` | 同步原始日志 | 只增不改 |

**证据等级标记**（全库统一）：

| 标记 | 含义 | 可否作为结论引用 |
|---|---|---|
| 🟢 **已发表/已核验** | 同行评审期刊，或经多内核 Lean 核验且有独立复核 | ✅ 可 |
| 🟡 **预印本** | arXiv / Zenodo 预印本，未经同行评审 | ⚠️ 需注明 |
| 🟠 **项目自述** | 仓库 README / 分支文档 / 作者声明，无第三方验证 | ⚠️ 必须注明"自述，未验证" |
| 🔴 **未验证 / 已撤回** | 自出版平台上的"证明"，或已撤回 | ❌ **不得作为证据** |
| ⚫ **本地已证** | 本地仓库中已过 Lean 内核的定理 | ✅ 可（附 `#print axioms`） |

---

## 1. 主目标维度：最终攻克 1+1

### 1.1 终点的精确定义（**所有路线共用的唯一目标**）

> 对每个偶数 $n\ge 4$，证明存在素数 $p,q$ 使 $p+q=n$。

取素数权 $w(p)=\log p$，非素数处 $w=0$，定义
$$R(n)=\sum_{p=0}^{n} w(p)\,w(n-p).$$
每项非负，每个真正的素数对贡献严格正值，故目标**精确等价于 $R(n)>0$**。

**这个等价形式是本项目的核心组织工具**——三条战线都把自己的中间结果表述为"$R(n)$ 的某个下界"。

对应的 Lean 终点缺口（`role=endpoint`，全库唯一）：

```lean
-- L-goldbach-binary-pointwise-positivity
∀ n : ℕ, 4 ≤ n → Even n → let w : ℕ → ℝ := fun k => if Nat.Prime k then Real.log (k : ℝ) else 0;
  0 < Finset.sum (Finset.range (n + 1)) (fun p => w p * w (n - p))
```

来源：`https://arxiv.org/abs/2607.27282v2`（Grimmelt–Bhowmik）。
**其余 163 条开放缺口全部是通向它的引理。**

三条已合并的接口引理（`goldbach-work/lean/Conjectures/Goldbach/`）：
- `PrimeWeightExtraction.lean` —— 正卷积 ⟹ 素数对
- `LogCorrelationIff.lean` —— 反方向
- `CircleCoefficient.lean` —— 把卷积写成指数和平方的第 $n$ 个系数
  （**平方展开选中 $k+j=n$，而绝对值平方选中 $k-j=n$** —— 这个区别是圆法路线的关键）

### 1.2 三条战线（**项目地图**）

三条独立战线共用同一个外部支点与同一个数值基座：

```
                    ┌──────────────────────────────────────┐
                    │  共同前提：Dirichlet GRH             │
                    │  lsernau/grh-lean @ 72fead1         │
                    │  (= leanprover-community/           │
                    │   riemann-hypothesis @ dc76b278)    │
                    └──────────────┬───────────────────────┘
                                   │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
   ┌────▼─────┐              ┌─────▼──────┐             ┌─────▼──────┐
   │ 战线 A   │              │ 战线 B     │             │ 战线 C     │
   │ Our Proof│              │ goldbach-  │             │ buchstab-  │
   │ (X-Region│              │ proofs     │             │ switching  │
   │)         │              │ 研究台     │             │            │
   └────┬─────┘              └─────┬──────┘             └─────┬──────┘
        │                          │                          │
   显式证书 +              Agent 舰队众包              Buchstab–Richert
   全范围 1+2/1+3          领引理 + Lean 核验          加权筛转换
   （GRH 条件）            535 命题 / 164 待证         k3 全范围 1+3
                                                      + 1+1/ 专项分支
        └──────────────────────────┼──────────────────────────┘
                                   │
                    ┌──────────────▼───────────────────────┐
                    │  共同数值基座：二元哥德巴赫验算       │
                    │  N ≤ 4×10¹⁸（Oliveira e Silva–      │
                    │  Herzog–Pardi 2014）                │
                    └──────────────────────────────────────┘
```

| | **战线 A · Our Proof** | **战线 B · goldbach-proofs 研究台** | **战线 C · buchstab-switching** |
|---|---|---|---|
| 主导 | Zihao Shen（Oxford）、Nero Ziyu Li（Imperial），X-Region | @lifesize，知乎科学联合推动 | Visio-Vanitas（本地 fork：CappuChira） |
| 站点 | our-proof.com/goldbach | goldbach.tech · movan.tech | — |
| 仓库 | `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | `CGandGameEngineLearner/goldbach-proofs` | `Visio-Vanitas/buchstab-switching` |
| 本地路径 | `research_hub/repos/The-global-1-plus-2-Goldbach-conjecture` | `D:/hajimi/goldbach-work`（+ `-2..-5`） | `D:/hajimi/buchstab-switching` |
| 方法 | 显式解析界 + 数值证书（2,020 格）+ 线性筛尾部 | 冻结命题 → Agent 领题 → Lean 内核核验 | 一步 Buchstab–Richert 加权筛切换 + 零浮点区间证书 |
| 最强结果 | 🟡 **Global 1+2 / 1+3（GRH）**，全范围 $N\ge4$ | ⚫ 371 条引理已过内核 | ⚫ **全范围 1+3（GRH + 4 前提）**；🟠 `1+1/` 分支 |
| 工具链 | Lean v4.35.0 | Lean v4.36.0 + Mathlib `fc4f59e5` | Lean v4.36.0 + Mathlib `fc4f59e5` |
| 规模 | 749 文件 | **16,266 个 `.lean`** | k3/k4 + `1+1/` |
| 状态 | 预印本 2026-11-27；三方内部复核通过 | 535 命题 · 371 通过 · **164 待证** · 57 贡献者 | k3 已合入 on-dev；`1+1/` **未合入 main** |

### 1.3 可执行工作面：开放缺口

> ⭐ **当前版本见 `assets/open_gaps_current.md`（146 条）**，取代基于 2026-11-25 快照的
> `assets/open_gaps_index.md`（164 条，保留作历史对照）。
> 判定方法：命题的 `module` 出现在 `goldbach.tech/verified-imports.json`（5,564 个已核验模块）中即视为已证。
> **交叉验证通过**：`verified-imports.json` 中 `Conjectures.Goldbach.*` 恰为 **1,015** 个，
> 与本表 PROVED 数**完全吻合**。

**总览（2026-11-29）**

| 项 | 值 |
|---|---|
| 已发布命题总数 | **1,161** |
| 已证（module 已核验） | **1,015**（87.4%） |
| **开放（待证）** | **146** |
| track 总数 | **54**（`assets/tracks_index.md`） |

**开放缺口分布**

| 维度 | 分布 |
|---|---|
| `program` | `correlation` 89 · `exceptions` 42 · `foundation` 8 · `grh` 7 |
| `role` | **`target` 108** · `lemma` 32 · `conditional` 4 · **`endpoint` 1** |
| `track`（top） | `exceptions` 45 · `minor-truncation` 22 · `farey-inverse-sieve` 9 · `representations` 9 · `frontier-type2-dyadic-matrix` 6 · `modulus-certificates` 5 · `exceptional-set-four-sevenths` 4 · `explicit-sieve-analytic-inputs` 4 · `wide-arc-signed-remainder` 4 |

**⚠️ 与旧快照的结构性变化（2026-11-25 → 2026-11-29，4 天）**

| | 旧快照 `unproved_gaps.json` | 当前 `gaps.json` |
|---|---|---|
| 开放数 | 164 | **146** |
| `program` | `correlation` = 164（**100%**） | 4 个 program |
| track 数 | **2** | **28** 条有开放缺口（全集 **54**） |
| `role` | lemma 155 · target 4 · conditional 3 · endpoint 1 | **target 108** · lemma 32 · conditional 4 · endpoint 1 |

> 🎯 **难度层级上移**：旧快照里开放缺口几乎全是 `lemma`（155/164），当前 **108/146 是 `target`（开放目标/子猜想）**。
> 即：过去 4 天**大量引理已被攻克**，剩下的是真正的开放猜想；同时战线从 2 条 track 拓宽到 54 条。

**旧快照（164 条，2026-11-25）的结构特征**（历史对照）：

| 维度 | 分布 | 解读 |
|---|---|---|
| `program` | `correlation` = 164（100%） | 当时**只有一条 program** |
| `track` | `theta-reflection` 82 · `odd-character-interference` 78 · 杂项 4 | 两条并行赛道 |
| `parallel` | `True` = 164 | 全部可并行认领 |
| `assigned` | `False` 158 · `True` 6 | 98% 空闲 |
| `source` | ROADMAP.md 160 · arXiv:2607.27282(v2) 3 · goldbach.tech 1 | 路线源头是本地 ROADMAP |

**两条赛道的数学内容**（摘自 `goldbach-work/research/ROADMAP.md`）：

**① Theta 反射（82 条）** — 令真实素数权在区间外为零，区间内取反射 $k\mapsto N-k$。
先证能量差恒等式、傅里叶相位公式、支撑截断公式。
**下一关**：显式构造两组 theta 测试数据，对应同一素数权的正、负反射组合，核对局部因子、测度与共同正归一化。
⚠️ **仅有某个提升非零，无法推出两个指定范数之差为正。**
上游入口：Rallis 内积相关（`riemann-hypothesis` @ `dc76b278`，`BigThetaNormEqRallisInnerProduct.lean`）。

**② 奇特征交叉项（78 条）** — 对每个偶模数 $N$ 用中心对称光滑权与除以 $N$ 的 Mangoldt 卷积。
固定奇特征的原始诱导特征，截取导子 $d^4>N^3$、高度 $|\gamma|\le\log(2N)$，按索引删去对角。
每项保留频差乘 $\log N$ 的相位，及 $W(\gamma_j)$ 与 $W(\gamma_l)$ 的共轭乘积。
**研究瓶颈**：按给定权函数推导 $K\varphi(N)$，在所有充分大偶数上一致证明截断交叉项 $\le K\varphi(N)-2\kappa$（$\kappa>0$ 固定），
并独立控制截断误差与素数幂污染。

**③ 优先里程碑：中心表示质量的正密度**（不依赖 GRH）
对 $x\le n\le 2x$ 的偶数，$C(n)$ 只累计 $n/3\le p\le 2n/3$ 的真素数对数权。
一维素数质量平方 ⟹ $\sum C(n)\ge cx^2$；上界筛 ⟹ $C(n)\le KnS(n)$，$\sum S(n)^2\le K'x$ ⟹ $\sum C(n)^2\le K''x^3$；
二阶矩法汇合 ⟹ **至少 $bx$ 个偶数满足 $C(n)\ge ax$**。
⚠️ **这允许剩余偶数全部落在例外集，不能替代逐个偶数的证明。**

**④ 不依赖 GRH 的算术里程碑**（奇特征路线）
把每个奇特征的 $\log(N/d_\chi)$ 按 $N$ 的素因子与缺失导子层展开；
商模 $N/p^j>2$ 时用提升双射计算该层奇特征数，商模为 1 或 2 时该层为空；
交换两个有限和得一般偶模数的**平均导子修正**。该量决定零点截断舍弃了多少低导子特征。

**⑤ 固定目标的奇偶性（CW-8009）** — 对比 $97+103$ 与 $67+133$：二者在中央窗内**逐项模 30 同余**，
但乘积的 Liouville 符号分别是 $+1$ 和 $-1$。
🎯 **这是本项目自带的一个绝佳"奇偶性障碍"微观标本**，值得作为新工具的试验台。

**⑥ Liouville 膨胀（LD-8001..8003）** — $C(n)=n^{-1}\sum_{1\le t<n}\lambda(t)\lambda(n-t)$。
LD-8003 用 Bessel 给出 $\sum_{p\mid n,\ p\text{ prime}}|C(n/p)-C(n)|^2/(p-1)\le (n-1)/n-C(n)^2$。
若 $n$ 含许多小奇素因子，就能选出仍为偶数且相关值接近的 $n/p$。
**仍需**：一般偶数相关值的方向 + 转回真素数对的估计。

### 1.4 已达成的中间里程碑（**按结论强度排序**）

| 强度 | 结论 | 前提 | 证据 | 位置 |
|---|---|---|---|---|
| 1 | **三元哥德巴赫（弱猜想）** | 无（已发表） | 🟢 Helfgott 2013；2026-11 已 Lean 形式化 | arXiv:1501.05438v2 |
| 2 | **二元 1+1 验算至 4×10¹⁸** | 无 | 🟢 Oliveira e Silva–Herzog–Pardi 2014 | sweet.ua.pt/tos/bib/4.12.html |
| 3 | **陈氏 1+2（充分大偶数）** | 无 | 🟢 Chen 1966/73 | doi:10.1017/S0004972721001301 |
| 4 | **1+1.9（充分大偶数）** | 无 | 🟡 arXiv:2606.05224（未评审）；⚠️ **Wave 4C 独立构建未完成**（前 177/1,432 模块零错误，瓶颈 = 提交量天花板，详见 `explorations/WAVE4C_INTEL_AND_1P19_AUDIT.md` §1） | Li–Liu 2026-06 |
| 5 | **全范围 1+3，$N\ge4$** | Dirichlet GRH + 4 经典前提 | ⚫ Lean 内核（k3） | `buchstab-switching` |
| 5' | **全范围 1+3，$N\ge4$** | Dirichlet GRH | 🟡 Zenodo 24603388（内部三方复核） | `Our-Proof` |
| 6 | **全范围 1+2，$N\ge4$**（**Theorem 4.2**：$N=p+q$ 或 $N=p+qr$，$q<r$ 互异） | Dirichlet GRH（**但 Lean 第 2、3 节已无条件**） | 🟡 Zenodo 24603388（内部三方复核通过）；⚫ **Lean 已接入 `lsernau/grh-lean@72fead1` 并证出 `manuscript_grh` / `section_two` / `section_three`** | `Our-Proof` |
| 6' | **全范围 $p+P_{18}$ / GRH 下 $p+P_9$** | 无条件 / GRH | 🔴 Hexagon:2611.00415v1（Aquila，2026，**未评审**） | ⚠️ **同赛道竞争者** |
| 6'' | **GRH 下陈氏阈值 $\exp\exp 13.375$**（原 $\exp\exp 14$） | GRH | 🟢 **Palomar 已注册 `PALOMAR-2026-10-28-000016 v2`，`trust.level: high`**（`sthubbar/goldbach-lean` `entries/bordignonstarichkova2024grh`）；预印本 hexagon:2610.00560 | Our-Proof 引用为 [11] |
| **7** | ⭐ **陈氏 1+2（无条件、零 sorry）Lean 形式化** + **Li–Liu 1+1.9** + **Wu 1+1.8938** | 无条件 | 🟠 **`subfish-zhou/goldbach-lean` 声称**（107 MB，201,756 有效行，CI 2026-11-14 成功）；⚠️ **未过 Palomar 流程**；**Chen 链已由 Wave 2A 独立构建通过**（4,401 job / 0 error / 三条标准公理）；**1+1.9 链 Wave 4C 构建未完成**（12.4%，0 error） | **全库最高价值的待验证目标** |
| 7 | **例外集 $E(X)\le 3\sqrt{X}(\log X)^3$，$\forall X\ge4$** | Dirichlet GRH + $E(4\cdot10^{18})=0$ | 🟠 **分支自述，未验证**；解析前提 `FouradicLaplaceCirclePremise` | `buchstab-switching` `1+1/` |
| 8 | **短区间 $[X,X+(\log X)^2]\ni p_1+p_2$，$\forall X\ge4.05$** | RH + $E(4\cdot10^{18})=0$ | 🟠 **分支自述，未验证**；解析前提 `FejerShortIntervalPositivityPremise` | 同上 |
| 9 | **Linnik–Goldbach $K=12$** | Dirichlet GRH + $E(4\cdot10^{18})=0$ | 🟠 Visio `1+1/`（解析前提为 `Prop`）；✅ **goldbach-proofs 第二次形式化已过平台核验**（`Conjectures.Goldbach.LinnikTwelve*` 7 模块**全部在 `verified-imports.json`**），但 `gaps.json` 自述**上游就是 Visio 的 `1+1/`** ⟹ **非独立验证**；数值证书 `certify_linnik_r.py` 未审计 | 同上 + `goldbach-proofs` |
| 10 | **1+1 本身** | — | ❌ **仍未证明**（DeepMind `formal-conjectures` 仍标 `research open`；`elliot_halberstam` 与 `twin_primes` 同为 `research open`） | — |

> ⭐ **2026-11-29 的关键结构性变化**：GRH 现在**对本库所用的那个精确命题**
> （`DirichletLNonvanishingRightOfHalf`）已被机器闭合，且**三条战线都已具备接入条件**：
> - `Our-Proof` 的 1+2 Lean **已经**通过 Lake 依赖接入 `lsernau/grh-lean@72fead1`，
>   `CheckedUpstream.lean` **无条件**证出 `manuscript_grh` / `section_two` / `section_three`；
> - `goldbach-work` **已经**把 GRH 紧凑版整棵源码树 vendored 进 `lean/ResearchSupport/GRHSource/`
>   （**795 文件 / 112,848 行**，0 sorry / 0 axiom / 0 native_decide），`CheckerSuite/GRHConsumer.lean` 已证 5 条合取；
> - `buchstab-switching` 引用的正是同一 commit，命题名一字不差。
>
> ⚠️ **但 1+1 本身毫发无损** —— 三道结构性障碍（奇偶性、密度转换、逐点带符号劣弧余量）不受 GRH 影响。
>
> ✅ **（Wave 2A 修订，Wave 4C 复核）`buchstab-switching` 的 k2（1+2）现已是全范围结果**：
> 纯 Dirichlet GRH 下 **N ≥ 4×10¹⁸ 全覆盖**（`chen_above_4e18_pure_grh`）+ **唯一外部前提
> `External.SmallEvenPremise`**（`4 ≤ N < 4×10¹⁸` 的经典验证，其中 `[4,200)` 已内核直证），
> 见 `main@c47c508` 与 `NEWS_WATCH.md`「追加巡检 · Wave 2」§C。
> **旧结论"k2 不能引用为全范围结果"（`sources/lean_landscape.md` §1.2）已过时。**
> k3（1+3）/ k4（1+4）仍保留 3 条经典解析前提。

**代际压缩是当前最值得注意的趋势**：`buchstab-switching` `1+1/` 分支在 3 天内把
例外集常数从 `12731`（v1）→ `16`（v2）→ **`3`**（v3）压了 **4,244 倍**；
短区间常数 `6281` → `8` → **`2`**（3,140 倍，且比 Chirre–Hagen 2026 的 `123` 紧 61.5 倍）；
Linnik $K$ 从 `22` → `18` → **`12`**。同类压缩也出现在 Our-Proof 的 1+3→1+2 与 goldbach-work 的 Mertens 链上。

> ⚠️ **但第 7–9 行必须谨慎对待**：验证日志 `VERIFICATION_a477ae93.md` 验证的是 **v2（K=18, commit a477ae93）**，
> 分支 HEAD 已是 **v3（K=12, commit 00452dc）**，**v3 尚无独立验证日志**；且验证者是分支作者的协作方。
> 详见 `REPO_SYNC.md` §3。
>
> ✅ **Wave 4C 补充（2026-11-30）**：
> ① v3 的**无条件部分**已由本库**独立复算**——Fejér-3 圆盘 SOS 恒等式（c 的多项式恒等式，9 个系数全 0）
>    与二进制桥梁算术（2 万随机偶数 + 边界值）**全部通过**；
> ② K=12 结论在 goldbach-proofs 上有**第二次形式化并已过平台核验**（7 个 `LinnikTwelve*` 模块均在
>    `verified-imports.json`），但**自述上游即 Visio `1+1/`**，**不构成独立验证**；
> ③ **唯一未形式化的环节是数值证书 `certify_linnik_r.py`（3,495 行）** —— 下一轮 P0 核验目标。
> 详见 `explorations/WAVE4C_INTEL_AND_1P19_AUDIT.md` §3。

### 1.5 关键前提与依赖（**任何新工作都要先确认**）

| 前提 | 形式 | 状态 | 影响面 |
|---|---|---|---|
| **Dirichlet GRH** | `DirichletLNonvanishingRightOfHalf` | 🟢 **机器已证**（`lsernau/grh-lean` @ `72fead1`，2026-11-25）；🟠 **人类未通读** | **三条战线全部** |
| **二元验算至 4×10¹⁸** | `EmpiricalGoldbachBase` / `BinaryGoldbachInput` | 🟢 已发表（OHP 2014） | 三条战线全部（数值基座） |
| **Platt GRH 数值验证** | `PlattGRH` | 🟢 已发表 | 三元哥德巴赫形式化 |
| **4 条经典前提**（buchstab k3 / k4） | `SmallEvenPremise`、`JSLemma51Premise`、`SchoenfeldPrimePremise`、`MertensPrimeSumPremise` | ⚫ 其中 Robin、BuchstabSeries、CertifiedConstants、EulerProductV 已证 | 战线 C |
| ⭐ **k2（1+2）外部前提**（Wave 2A 修订） | **仅 `External.SmallEvenPremise`**（`4 ≤ N < 4×10¹⁸` 经典验证；`[4,200)` 已内核直证）；GRH 侧为 `External.DirichletLNonvanishingRightOfHalf` | 🟢 已发表（OHP 2014） | **Track A 外部依赖清单已按此修订**（原 `SchoenfeldPrimePremise`/`MertensPrimeSumPremise`/AP-PNT 不再是 k2 的前提） |
| ⭐ **Visio `1+1/` v3 三条解析前提**（Wave 4C 新增） | `FouradicLaplaceCirclePremise`（GRH）、`FejerShortIntervalPositivityPremise`（RH）、`LinnikCircleAboveBridgePremise`（GRH） | 🟠 **数值证书 + 外部 `Prop`，零 `axiom`；v3 无独立验证日志** | 战线 A（1+1 例外集 / 短区间 / Linnik K=12） |
| **外部文献常数** | GM / LN / BJS / BS / JS | 🟢 **全部已发表**（本轮已确认真实作者与期刊） | 战线 A |
| **OpenAI 准黎曼猜想** | 一致零点自由半平面 $\operatorname{Re}s>7/8$ | 🔴 **`[未验证]`** —— 199 页人类证明未经独立验证，第三方审计结论 "major revision" | **Pintz–Althöfer 7/12 与 Li–Liu 的承重输入** |

#### ⭐⭐ P0 专题：GRH 前提已有机器证明（**全库最高优先级可执行项**）

**详见 `sources/grh_bridge.md`。** 核心事实：

> `buchstab-switching` k3 的主条件定理假设 `DirichletLNonvanishingRightOfHalf`；
> 而 `lsernau/grh-lean` @ **`72fead102f663d5c7a407964a13dc0cf9d977207`** 的
> `grh-compact/src/Statements.lean` **原文定义了同名命题**（本次已逐字抓取核验）。
> 该 commit 日期 **2026-11-25T20:38:07Z**，提交信息 **"Lean proof of GRH"**，
> 仓库 **1,169★ / 137 fork / Apache-2.0**。

**核验层次**（逐条区分）：

| 层次 | 状态 |
|---|---|
| Lean 内核 + 4 个独立内核（nanoda / con-leche / con-ron / lean4lean） | ✅ 通过 |
| 命题保真度（`lake comparator --paranoid`、`con-leche --compare`） | ✅ 通过 |
| 第三方独立构建（**Sutherland** MIT + **Rubinstein** Waterloo；内核重放 803/794 模块） | ✅ 通过 |
| **人类通读 / 同行评审** | ❌ **README 原文**："No mathematician has read it through, and no paper comes with it." |
| 范围 | ⚠️ **仅 Dirichlet L-函数**；Dedekind ζ / Hecke / 自守 L-函数未核验；ERH 未证 |

**三份成果不要混淆**：

| | 成果 | 仓库 | 规模 | 工具链 | 谁在用 |
|---|---|---|---|---|---|
| A | Alpöge 原始版 | `leanprover-community/riemann-hypothesis` @ `dc76b278` | ~1,700 万行 / 175,187 模块 | Lean/Mathlib **4.33.1** | **goldbach-work** |
| B | **Sernau 缩短版** | **`lsernau/grh-lean` @ `72fead1`** | 7.6 万（紧凑）/ 30 万行（可读） | **Lean v4.35.0** + Mathlib `56a00585` | ⭐ **buchstab-switching k3** |
| C | OpenAI 准 RH（**不是 RH**） | `openai/math` family 003 | 199 页 + 48.6 万行 Lean | — | 无人；**7/12 的承重输入** |

**⚠️ 接驳的实际障碍是工具链错配**：

| 项目 | Lean | Mathlib |
|---|---|---|
| `buchstab-switching/k3`、`goldbach-work/lean` | **v4.36.0** | `fc4f59e5` |
| `Our-Proof/section-2-3-lean` | **v4.35.0** ✅ | 未记录 |
| `lsernau/grh-lean`（B） | **v4.35.0** | `56a00585` |

且 `goldbach-work/AGENTS.md` 明确 **"不要运行 `lake update`"**、Jenkins 锁定 4.36.0 + `fc4f59e5`，
**生产 Jenkins 暂停 GRH 核验** ⟹ 对 goldbach-work 而言即使接驳成功**线上也不会验收**。

**三个接驳方案**（详见 `sources/grh_bridge.md` §5）：
- **方案 1（推荐 · 零风险）**：只升级 `External/CharacterSums/DirichletGRH.lean` 的**来源说明**，
  注明"该前提在 `lsernau/grh-lean` @ `72fead1` 中已被机器证明"；不改任何构建。
- **方案 2（中等风险）**：独立 checkout B，跨版本对齐后在**独立目录**把
  `ClassicalBasicLemmas` 的 GRH 字段用 B 的定理实例替换 ⟹ k3 的全范围 1+3
  从"GRH + 4 前提"变为"**仅 4 条经典前提**"。必须遵守 `ROBIN_FORMALIZATION_LESSONS.md`
  （`weakLeanArgs=["-j1"]`、禁止并行 `lake build`、`core.autocrlf=false`）。
- **方案 3（高风险 · 属导演决策）**：把 B 移植进 goldbach-work 并恢复生产 GRH 核验。

**额外交叉复用**：`ROBIN_FORMALIZATION_LESSONS.md` 把 `MertensPrimeSumPremise` 列为下一阶段目标；
而 `stage_approved/job_r3..r23_mertens_*` 是 goldbach-work 的 **12 轮 Mertens 拆题链**，
已把显式上界推进到 $\sum_{p\le x}\frac1p\le\log\log x+\gamma+\frac{6836\times10^{-9}}{\log x}$（$x>10^{19}$）。
**两条战线在攻同一条经典引理** ⟹ 移植可把 k3 的条件性从"GRH + 4 前提"降到"GRH + 3 前提"。

#### ⭐ 本轮新发现的三条现成消解路径（**全部来自外部已核验仓库**）

| k3 的前提 | 可用的现成证明 | 来源 |
|---|---|---|
| `SchoenfeldPrimePremise` | **`schoenfeld_strict_bound`**：$\lvert\psi(x)-x\rvert<\frac{\sqrt x\log^2x}{8\pi}$，$x\ge 73.2$ | `AndrewVSutherland/schoenfeld-rh-lean` @ `0e52d7b1` |
| `MertensPrimeSumPremise` | **Mertens I/II/III + Meissel–Mertens 常数**（2,458 行，零 sorry） | PNT+ `PrimeNumberTheoremAnd/IEANTN/Mertens.lean` |
| `JSLemma51Premise`（部分） | AP 中的 PNT：已合入 Mathlib（2026-11-11，PR #43238） | Mathlib `LSeries/WeakPNT.lean` |

> 若三条都接上，`buchstab-switching` k3 的全范围 1+3 将只剩 **`SmallEvenPremise`（4×10¹⁸ 计算验证）**
> 一条外部前提 —— 而那条是刻意保留的（OHP 2014，已发表）。

#### ⚠️ 三条战线各自的"GRH 已接入"状态（**不要混淆**）

| 战线 | GRH 接入状态 |
|---|---|
| `Our-Proof` 1+2 | ✅ **已接入**（Lake 依赖 `lsernau/grh-lean@72fead1` subDir `grh`），`CheckedUpstream.lean` 无条件证出 `manuscript_grh` |
| `Our-Proof` 1+3（兄弟仓库） | ❌ **未接入** —— `PrimitiveDirichletGRH` 与 7 条 GM 文献输入仍是假设 |
| `goldbach-work` | ⚠️ **源码已 vendored**（`ResearchSupport/GRHSource` 795 文件）且 `GRHConsumer` 已证合取，但**生产 Jenkins 关闭 GRH 核验**，`ResearchSupport.GRH` 全仓只被 import **1 次**（而 `GRHSource` 被 import **1,400 次**） |
| `buchstab-switching` k3 | ⚠️ **未接入** —— 仍是显式假设字段（但引用的是同一 commit、同一命题名） |

> 🎯 **对 goldbach-work 的关键洞察**：阻塞点是**允许清单/构建列表的相互作用，不是证明本身**。
> ROADMAP 记载："实测给旧题加入 `ResearchSupport.GRH` 会连同 Mathlib-only 提交一起阻断"——
> 这是**工程配置问题**，不是数学问题。

### 1.6 Wave 5–7A 核心发现速览（**详见白皮书 `WHITEPAPER_1PLUS1_AND_TOOLS_V1.md`**）

| Wave | 正面突破 | 负面定论 / 量化墙 | 报告 |
|---|---|---|---|
| **5A** | Zhu Zenodo 24653682（1+1.73307）审计：关键输入可追溯到 Pascadi *Forum Math. Pi* 14 (2026) e8；12 组证书 11 PASS；Lean `Checked` 7,563 jobs 通过（**仅中间指数**）；Yi Yu 三连发复现（249 盒最小余量 0.008139）；T_2 恒等式；ZT-1/ZT-3 原型 | E15 价格 `k log(1/b)` 发散，`a ≳ 1.7274` 锁定；E16 Lichtman 分割给不出 T_2 节省（例外 ℓ¹ 超余量 3.3–9.3 倍）；E17 ZT-1 桥相关 ≈ 0；E18 Yi Yu 非新方法；E19 Lean GRH 未过 comparator | `WAVE5A_ZENODO_AUDIT_AND_T2_TOOLS.md` |
| **5B** | `certify_linnik_r.py` 13 项独立核查全过 + 68 行 stdout 逐行一致；K=12/11/10/8 精确预算（+0.0255 / −0.1667 / −0.3955 / −1.0177）；**第二套零 Mathlib 库 `fejer3_bridge`** | G1 Fejér-3 核不迁移到中央例外集；G2 K=8 死；G3 `K_S2 ≤ 0.94` 不够；F2 静默 `min(1,·)` 截断陷阱（需 `c_m ≤ 0.9557`） | `WAVE5B_FEJER3_LINNIK_AND_CENTRAL_BRIDGE.md` |
| **5C** | 修正 E4：锐对角双重级数是 `ℓ² \ ℓ¹`，`η* = 1/2` 免费；**命题 5C.3 CLPF 原理**（非零概周期地板）；命题 5C.4 PCC 是错误输入；自研 ζ + 34 个 L 函数零点引擎 | 5C-E1 锐系数 `Ω(N)`；5C-E2–E7 六个"第四通道"全部排雷（自守移位卷积、熵方法、pretentious、CC-GH 等） | `WAVE5C_ZERO_PAIR_AND_BEYOND_PARITY.md` |
| **6A** | K=11 全范围基线（28 板 + 尾）；F2 陷阱用 9,928 条精确有理顶点断言根治；**第三套零 Mathlib 库 `cel_swar`**（SWAR 位掩码完备性证书，>32× 加速） | 6A-E1 二进峰剥离最优 −0.1612（仅 +0.0055），理想化仍 ≤ −0.0998；6A-E2 "全 L `M_dyad`" 结构性封死 | `WAVE6A_K11_DYADIC_AND_CEL_SWAR.md` |
| **6B** | S2 边界精确化 `2λ+3μ < 1361/512`；**`T_*(θ) = 5/8 − θ/6` 精确相图**（价格地板 `96/(15−4θ)`，Ramanujan 只买 `Δa ≈ 0.0069`）；硬核真实对象 = Kloosterman 分数和 | 6B-E1 短 Hecke 矩 + Fricke 差 `1/1280`（99,330 格最大松弛 −0.001254）；6B-E2 能级不相容；6B-E5 `ChenCoprimeShiftProducts` 依赖 `FrontierNoSiegelZero` | `WAVE6B_HECKE_FRICKE_AND_SHIFT_TOOLS.md` |
| **6C** | `goldbach-frontier` 四级审计（5,220 模块 / 711,393 行 0 禁用词 + 两份 level-3 证书独立重算）；**第四套零 Mathlib 库 `clpf_floor`**；CLPF 真实零点实例 `sup\|D\| ≥ 0.059322`（`N ≥ 5.705e7`）；ZAEH 首次真实零点实测 | 6C-E1 frontier **外壳干净、数学未验证**；6C-E2 Su–ChatGPT 四目标全部 NO-GO（差 23,339×–139,664×）；6C-E4 Wave 5C 基线数字不可复现；6C-E6 共轭特征零点集不同 | `WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md` |
| **7A** | **`tools/kloosterman_fraction_budget.py`**（10 条界，`--selftest` 10/10）；`FrontierNoSiegelZero` 树外编译 186.5 s 通过、公理仅标准三条 | 7A-E1 2026 Kloosterman 文献群打不开 B13 硬核（障碍是**指标** `k·n`；4,151 格 0 格可行，混合 1,085 格 = S2 区）；7A-E5 `Phi0 ≤ 0`：分布水平救不了；7A-E6 `FrontierNoSiegelZero` 条件于 OpenAI 2026-10 未评审手稿 | `WAVE7A_KLOOSTERMAN_FRACTIONS_AND_SIEGEL_AUDIT.md` |

---

## 2. 次目标维度：发明新的数学工具

### 2.1 数学工具库（**已在本项目中被使用/形式化**）

| 工具 | 用途 | 形式化位置 | 状态 |
|---|---|---|---|
| **一步 Buchstab–Richert 加权筛切换** | 陈氏转换筛的核心；`switchingBalance_le_card_good` | `BuchstabSwitching/Sieve/OneStepSwitching.lean` | ⚫ 已证 |
| **Bonferroni 混合恒等式** | `Q₁×P₂` 混合 | `Sieve/BonferroniHybrid.lean` | ⚫ 已证 |
| **Selberg Λ² 二次上界筛** | 渐近射线的上界 | `Sieve/SelbergLambdaSq.lean`、`SelbergDiagonalization/` | ⚫ 已证 |
| **Buchstab 函数与级数** | 线性筛的 $(H^*)$ 条件 | `Sieve/BuchstabFunctions/`、`External/BuchstabSeries/` | ⚫ 已证（无条件） |
| **显式 BJS 线性筛** | 尾部 $\log N\ge 4600$ | `Sieve/LinearSieveBJS/`（`CertifiedC2.lean`，$C_2\le 494$） | ⚫ 已证 |
| **Rosser–Iwaniec 组合** | 筛权递推 | `Sieve/RosserIwaniecComb/` | ⚫ 已证 |
| **Brun 块下筛** | 有限区间下界 | `Sieve/BrunBlockSieve/` | ⚫ 已证 |
| **二元 Dyadic 反射架构** | 用 $m\cdot 2^e/2^{8192}$ 有偏二进制 + 深度 6 线段树（2,960 个 <27,000 的奇素数）做 `by decide` | `Regime2SlabBridge/SlabCertInst*`（41 模块，各 ≤750 行） | ⚫ 已证（127/127 slabs） |
| **Weil–Cosine 零点和大上界** | 消去 BMOR 低高度损失；$\widehat W_V(r)=\frac{8\pi^2V\cos^2(rV/2)}{(\pi^2-(rV)^2)^2}\ge0$ | `1+1/` 设计规范 §1.3 | 🟠 分支自述 |
| **联合符号包络 $h_T(U)$** | 不拆分 $\sup_U$ 于两个符号；严格单调性结构引理 | 同上 | 🟠 分支自述 |
| **Fejér-3 普适圆盘恒等式** | $\|F_3(\theta)-1/5\|^2\le(4/5)^2$，零 $O(1/L)$ 边界损失，一行三角 SOS | `OnePlusOne/Linnik/Reduction.lean` | ⚫ **Wave 4C 独立复算：c 的多项式恒等式精确成立**（9 个系数全 0） |
| ⭐ **构造性二进制 Goldbach 桥梁** `binary_goldbach_bridge_of_K` | 把"≤ B 的有限核验"放大成全范围 Linnik–Goldbach：`N ∈ [2K+4, (2^{K+1}−2)·2⁶¹+4·10¹⁸]` 恰有 `K` 项正幂 2 表示（`toPow2List` + `padPow2ToLen`） | `OnePlusOne/Linnik/Reduction.lean:216-282` | ⚫ **Wave 4C 独立复算：2 万随机偶数 + 边界值全通过**；🟠 上游为分支自述 |
| ⭐ **加权正性 ⟹ 存在性** `exists_goldbach_of_weighted_pos` | 任意非负权在 `[⌈X⌉, ⌊X+H⌋]` 上的 Goldbach 加权和 `> 0` ⟹ 区间内有 Goldbach 偶数 | `OnePlusOne/ShortInterval/FejerReduction.lean:174` | 🟠 分支自述（无条件部分，可第三方重放） |
| ⭐ **计数 ↔ 对数权卷积字典** `RepresentationWeightBridge` | `(log 3)²·#reps(n) ≤ conv w w n ≤ (log n)²·#reps(n)`，`0 < conv ↔ 0 < #reps`（**零社区依赖**） | goldbach-proofs `lean/Conjectures/Goldbach/` @ `276a9e6` | 🟠 源码审计通过；**尚未进入 `verified-imports.json`** |
| ⭐ **任意权主/次弧分解** `WeightArcSplit` | `major+minor = conv`（复数与实部）、`−e·n ≤ Re minor ↔ Re major ≤ conv + e·n`（把 `MinorSavingIffMajorUpper` 从素数权推广到**任意权**） | 同上 @ `276a9e6` | 🟠 源码审计通过（依赖 1 个已核验模块 `CircleCoefficient`） |
| **圆法工具箱（对方 16 模块）** | 次弧 `MinorBilinearSupport`、主弧 `MajorBilinearSupport`/`MajorArcResidueSplit`、卷积代数 `ConvolutionBasics`/`ConvolutionAlgebra`、渐近 `LogPowerLittleO`/`BudgetLittleO`、接口 `MinorMarginToGoldbach`/`HighWeightMajorUpperToGoldbach`/`FullGoldbachFromMinor` | goldbach-proofs main@`20c66ae` | 🟠 **接口层进展，不减弱任何开放命题**；我方 Track A 卡点 C 的可计算表述 |
| **精确 Schoenfeld Parseval 减法** | $\sum_{q\le Q_0}\mu^2(q)/\varphi(q)\ge\log(Q_0+1)>q_0\log Z$（一行无条件恒等式） | `1+1/` 设计规范 §1.4 | 🟠 分支自述 |
| **互补光滑权** | 陈氏转换筛中压低余项 | Our-Proof Global 1+2 | 🟡 预印本 |
| **按本原特征合并带符号筛系数** | 同上 | Our-Proof Global 1+2 | 🟡 预印本 |
| **原特征计数 $\varphi^*(u)=\prod(p-2)$** | 首格决定性步骤，把上界项 0.844→0.804 | Our-Proof fin:18 引理 (30) | 🟡 预印本（V3 已重推） |
| **有限特征 Fourier 变换 / 原始特征归约 / 截断显式公式** | 从 Levent 工程借用的三种方法 | `riemann-hypothesis` @ `dc76b278` | 🟢 上游已证 |
| **Liouville 膨胀 + Bessel 界** | 奇偶性障碍的绕行尝试 | `goldbach-work` LD-8001..8003 | 待证 |
| **Rallis 内积 / Theta 提升** | Theta 反射赛道 | `riemann-hypothesis` `BigThetaNormEqRallisInnerProduct.lean` | 🟢 上游已证 |

### 2.1b ⭐ 本项目自建的零 Mathlib Lean 4 工具库（Wave 4B–7C 总装）

> 总目录 `lean_tools/`；统一说明 `lean_tools/README.md`；一键回归 `python -I lean_tools/verify_all.py`；
> 白皮书 §3.1 有完整的主定理清单与负向测试说明。**四套库全部：零 Mathlib、零 `sorry`、零自定义 `axiom`、
> 零 `native_decide`、仅标准三公理 `[propext, Classical.choice, Quot.sound]`**。

| 库 | Wave | 形式化内容 | `#print axioms` | jobs | 负向测试 | 证据 |
|---|---|---|---:|---:|---:|---|
| **`lean_tools/parity_nogo/`** | 4B | 1+1-盲性（具体锥在平衡半素数上逐点惩罚为 0）、Ω ≥ 2 抽象障碍、扩锥 No-Go、有理预算 `c* = 6556/10000 < 1`、精确有理 LP 弱对偶与整数缩放最优性证书；`certs/` 8 份由 `parity_auditor.py` 发射的 LP 证书 | 20 | 17 | 3 | ⚫ 本地内核 |
| **`lean_tools/fejer3_bridge/`** | 5B | Fejér-3 普适圆盘 SOS 证书（`512·P(c) = (1−c)[192(1−c)(8c+5)²+(32c+27)²+103]`，`\|F₃−1/5\|² ≤ 16/25`，自写 `Poly`/`Expr` 反射层）+ 二进制桥梁放大器（`M·2⁶¹` = 恰 `K` 个指数 ≥ 61 的 2 的幂之和，`K ≤ M` 必要）与全范围 Goldbach 桥梁 | 10 | 11 | 4 | ⚫ 本地内核 |
| **`lean_tools/cel_swar/`** | 6A | **位掩码（SWAR）素数证书**：P 位 `Nat` 掩码 + 字并行 `Nat.land/lor`，`checkAll` 一次 OR-fold 完成**完备性**，`sieve_sound` 证 `∀ n < P, mask.testBit n ↔ PrimeN n`；CEL 包络格 | 25 | 17 | 4 | ⚫ 本地内核 |
| **`lean_tools/clpf_floor/`** | 6C | **CLPF 系数级奇偶地板**的有限 Walsh 模型：正交性、有限 Parseval、地板 `sup\|D\| ≥ ‖c‖₂`、正密度地板、`dup_cancel`（频率重复时地板消失）、`no_small` | 7 | 9 | 3 | ⚫ 本地内核 |

**Wave 7C 总装结果（2026-11-30，`verify_all.py`，LEAN_NUM_THREADS=4）**：**26/26 检查全绿**
（4 工程 × 禁用词扫描 0 命中 / `lake clean && lake build` 退出码 0 / 公理审计 0 非标准 / 负向测试 14/14 被内核拒绝；
8 份 LP 证书内核复核；审计仪 9 算例自检、8 份重发射证书与仓库内证书**逐字节一致**；基线无漂移）。
**`cel_swar` 压测 P = 65536**：完整证书（含完备性内核复核）**99.2 s 通过**，峰值工作集 28.5 MB，
`primes_exact` 仅三条标准公理；同尺度负向测试 10.9 s 被拒绝。扩展曲线 7.4 / 15.4 / 23.5 / 48.6 / 99.2 s
（P = 2¹²…2¹⁶），拟合 `~ P^0.915`，扣固定开销后 `checks` 净耗时近似线性（`≈ 0.8 ms × P`）；
外推 P = 2²⁰ ≈ 26 min、2²⁴ ≈ 7 h。朴素 `List.contains` 基线在 P = 4096 上 900 s 未完（RSS 7 GB）。

| 配套工具 | 位置 | 状态 |
|---|---|---|
| **`tools/parity_auditor.py`** 通用预印本奇偶体检仪（FSS + CEL，1,280 行纯标准库，9 内置算例，精确有理 LP + 对偶证书 + Lean `decide` 证书发射） | `research_hub/tools/` | ⚫ 8 份证书内核通过；与 `parity_nogo/certs/` 逐字节一致 |
| **`tools/kloosterman_fraction_budget.py`** Kloosterman 分数预算计算器（10 条界的精确有理指数函数，`--selftest` 10/10） | 同上 | ⚫ |
| **`lean_tools/stress_cel_swar.py`** 压测与扩展曲线 | `lean_tools/` | ⚫ 记录在 `cel_swar/Stress/` |
| **ZAEH / CLPF 判据语言**（和坐标零点统计量；系数级奇偶地板） | `explorations/scripts/wave5c_*.py`、`wave6c_*.py` | 🧮 真实零点实测 + ⚫ Lean 有限模型 |

### 2.2 工程方法论工具（**本项目独创、可复用**）

| 工具 | 做法 | 出处 |
|---|---|---|
| **零浮点证书** | 全程 `decimal.Decimal`（prec=40/90）+ `FloatOperation` trap + 有向 `ROUND_CEILING/ROUND_FLOOR` + 精确 `Fraction`/缩放 `int`。AST 级扫描禁止 `float`/`import math` | `ROBIN_FORMALIZATION_LESSONS.md`、`k3/scripts/quick_verify.py` |
| **弱参数 `weakLeanArgs = ["-j1"]`** | **不改变 Lake trace hash** 的运行期参数；把单 `lean.exe` 从 **20.1 GB 降到 <900 MB**，零缓存失效 | `ROBIN_FORMALIZATION_LESSONS.md` §二.1 |
| **零尾项单向截断法** | 把不等式代数变形成**只需单侧界**，每项全非负 ⟹ `sum_le_hasSum` 取部分和即严格界，**零余项证明**。1,547 个素数纯内核 `by decide` <30 秒 | 同上 §三.2 |
| **多内核 comparator** | `leanchecker-paranoid` + `nanoda_bin` + `leanchecker` + 默认内核，并**自挑战 `sorryAx` 确认被拒** | `k3/comparator/run_comparator.sh`、`1+1/comparator/` |
| **外部前提显式化为 `Prop` 字段** | 不用 `axiom`；`ClassicalBasicLemmas` 结构体 + `externalPremises_of_classical` 归约；同步修改 `comparator/ChallengeK3Reduction.lean` 否则签名不一致 | `ROBIN_FORMALIZATION_LESSONS.md` §四.1 |
| **无锁并行形式化** | 主线程先 `lake build` 共享基础文件落 `.olean`，子智能体只用 `lake env lean <file>` 只读检查；参数化切断兄弟依赖 | 同上 §二.2 |
| **主项差值保留** | 分段估计时保留 $(m-y)$ 而非放缩成 $m$，整理成 $u=y/m$ 的凸组合；否则在 $m\approx10^4$ 处白丢 16% 主项 | 同上 §三.3 |
| **小特例全局包络** | 用 $\log(u/e)\le u/e-1$ 一行证 $\frac{u}{\log u}\ge e$，瞬间消灭所有小 $N$ 与 $\omega(N)\le3$ | 同上 §三.4 |
| **KProof 高优通道** | 本地锁定版 Lean 4.36.0 + Mathlib 缓存 ⟹ `submit` 自动导出内核证书，13 槽高优、百毫秒级锁定 `kernel_verified_at` | `sources/movan_join_zh.txt` |
| **静态守卫** | `import` 顶格；禁双引号/`«»`/紧贴字母数字的 `%`/`sorry`/`admit`/`axiom`/`opaque`/`unsafe`/`native_decide`/`macro`/`notation`/`attribute` 等（含注释） | 同上 |
| **Mertens 拆题链（R3–R23）** | 左端点上取整桥 + 无导数证明配方 + `.olean` 保留加速下一轮；12 轮把显式 Mertens 上界推进到 $\sum_{p\le x}\frac1p\le\log\log x+\gamma+\frac{6836\times10^{-9}}{\log x}$（$x>10^{19}$） | `D:/hajimi/stage_approved/job_r*_mertens_*` |

### 2.3 候选新工具方向（**次目标的攻关清单**）

| # | 方向 | 动机 | 现有基础 | 风险 |
|---|---|---|---|---|
| **T1** | **Hardy 空间紧自伴算子谱范数法** | 刘–李 2026-11-13 的全新路线，**与筛法/圆法均不重叠**；把"估计误差"转为"识别误差的代数结构" | 🟡 未评审；`goldbach-work` 有 `origin/codex/li-liu-s` 分支 | 谱假设本身未证；可能有 AI 参与的措辞问题 |
| **T2** | **移位素数的 Type-II / 双线性估计** ⭐ | **Ford–Maynard 证明这是绕不过的必要条件**；奇偶性障碍分析指明的唯一缺失输入：$\sum_{m\sim M,k\sim K}\alpha_m\beta_k\Lambda(N-mk)$ | `goldbach-work` `frontier-type2-dyadic-matrix`（(3,3) 格点 = 障碍本源）、`vaughan-bilinear`、FW-8001..8008 | 极难；Tao 2014 指出线性论证在 Liouville 重加权下不变 |
| **T2b** | **Huang–Li 路线：EH + Möbius 扭 EH** ⭐ | **已知最干净的 1+1 条件性路线**（分布水平之和 > 1 ⟹ 1+1） | 🟢 arXiv:2005.03811；Möbius 扭侧正在被 **Cantarini**（2607.09110）与 **Lichtman**（2611.28392）推进 | EH 与 Möbius 扭 EH 均未证 |
| **T3** | **后 $L^2$ 的相位信息** | 圆法 $L^2$ 障碍：GRH 只给大小，不给符号与相位 | `1+1/` 的 Weil–Cosine + 联合符号包络 $h_T(U)$ 是**朝这个方向的现成构造**；**Maynard–Pandey–Radziwiłł** 的 $N^{19/24}$ 指数和（2608.14777）是现成劣弧输入 | 带符号积分本身即素数对相关（循环） |
| **T4** | **函数域机制迁移到 $\mathbb{Z}$** | Sawin–Shusterman（Annals 2022）等函数域结果 | 未启动 | 迁移桥梁未知 |
| **T5** | **Siegel 零点策略** | Grimmelt–Bhowmik：稀疏版 HL 猜想 ⟹ 例外零点不存在；**Matomäki–Merikoski**：单个偶数处的弱渐近哥德巴赫 ⟹ 无 Siegel 零点 | 🟡 arXiv:2607.27282v2；`goldbach-work` `frontier-no-siegel-zero` 已 ACCEPTED | 依赖未证猜想 |
| **T6** | **Liouville 膨胀 + Bessel 界** | 用 $\lambda$ 的相关绕开素数权的奇偶性 | LD-8001..8003；**Friedlander–Iwaniec 渐近筛**（Annals 1998）是注入 Type II 的范本 | "转回真素数对"的估计仍缺 |
| **T7** | **有限特征 Fourier 变换 + 截断显式公式的哥德巴赫化** | 把 Levent 工程的成熟模块接到二元卷积 | 🟢 上游 `dc76b278` 已证；ROADMAP 已列出 4 个可并行轨道 | 需要"两边函数、参数范围、常数间的数学桥梁" |
| **T8** | **命题保真度自动核对工具** | 《科学》2026-10 报道 AI 形式化曾**弱化原始英文命题**；Lean 只验证代码指向的目标 | 本地已有 comparator，但**只核对内核接受性，不核对自然语言⟺形式命题**；`lsernau/grh-lean` 用 `con-leche --compare` 对照 Mathlib-only 挑战文件是**正确样板** | 需新建；这是**所有 AI 形式化的系统性风险** |
| **T9** | **正密度 + 例外集 + 逐点 的三层收敛** | 正密度结果允许剩余偶数全落在例外集；三者需要统一的逐点论证 | `1+1/` 例外集 C=3 + 短区间 + Linnik 桥 | 三层之间的定量衔接未建立 |
| **T10** | **新的 Buchstab 迭代规则** ⭐ | Runbo Li（arXiv:2504.07974）给出筛函数 $S(\mathcal{A},z)$ 的新迭代规则，证明用 $1-\frac23n+\frac13\binom n2=(1-\frac n2)(1-\frac n3)$；另给 $\kappa>1$ 的更锐 $F_\kappa,f_\kappa$ | 🟡 预印本；与 `buchstab-switching` 的核心机制**直接对口** | 未评审；需形式化 |
| **T11** | **$\omega(u)$ 的无 DDE 显式界** ⭐ | Weingartner（arXiv:2607.21883）给出不数值求解 DDE 的显式上下界 | 🟡 预印本；`buchstab-switching` 的 `BuchstabFunctions/` 与 `External/BuchstabSeries/` 是直接落点 | 未评审 |
| **T12** | **分布水平升级到 5/8** | **Pascadi**（2505.00653）无条件 5/8 − o(1)；**Lichtman**（2309.08522）66/107；**Yang**（2608.13299）5/8 良可分解卷积型 BV | 🟡 均为预印本；`goldbach-work` 的 `frontier-bv-three-fifths-level` 是对应 track | 未评审；常数传递链长 |

---

## 3. 负面结果维度：已知死路与障碍（**"一切探索都应当被记录"**）

### 3.1 三道结构性障碍（**新提案应先过这三道筛**）

来源：`https://github.com/Kuberwastaken/goldbach/blob/main/ANALYSIS.md`（自述 2026-07，后记 2026-07-23；
综合 6 份档案与 104 篇论文；**个人分析，非同行评审**，但与主流专家观点一致）。
⚠️ 该文执行摘要说"两道"，§3 实际给出**三道**——引用时以 §3 为准。

> ⭐ **2026 年的关键更新：奇偶性障碍现在被精确定量了。**
> **Ford–Maynard（arXiv:2407.14368，107 页）** 构造了一个**一次性消耗全部 Type I + Type II 信息**的非迭代筛，
> **精确确定**哪些 Type I/II 范围能迫使 $\sum_p a_p$ 有渐近，证明**相当宽的 Type II 范围总是必要的**，
> 且最优界**跳跃式不连续**、构造性反例证明不可改进。
>
> 🎯 **推论**：任何 1+1 计划都应被表述为 **"我们能注入多少 Type II（双线性）信息"**，
> 而不是"更好的筛法常数"。这把 `goldbach-work` 的 `frontier-type2-dyadic-matrix`
> （(3,3) 格点自述为"筛法奇偶性障碍本源"）定位为**唯一正面硬碰的方向**。
>
> **已知最干净的 1+1 条件性路线**（本轮文献调研确认）：
> **Huang–Li（arXiv:2005.03811）—— EH + Möbius 扭 EH（两者分布水平之和 > 1）
> ⟹ 充分大偶数的二元哥德巴赫**。
> Cantarini（arXiv:2607.09110）与 Lichtman（arXiv:2611.28392）正在推 Möbius 扭那一侧。

**① 圆法 $L^2$ 障碍**
- Parseval 把总 $L^2$ 质量固定在约 $N\log N$，大部分在劣弧上。
- 三元有**三个变量**，可用 Hölder 多出一个上确界因子；二元**缺这个因子**，而期望主项只有约 $N$。
- **即使假设劣弧上逐点平方根抵消**，$\int_{\mathfrak m}|S|^2$ 仍约 $N^{1+\varepsilon}$，**仍高于主项**。
- GRH 只给**大小**，不给特定频率上的**符号与相位**。
- 设想出路是带符号积分 $\int_{\mathfrak m}S(\alpha)^2e(-N\alpha)\,d\alpha$ 中的抵消，
  但该积分**本质上就是 $\sum\Lambda(n)\Lambda(N-n)$ 本身** ⟹ **循环论证**。
- **结论：仅用大小的圆法论证在原理上不可能**（不是哥德巴赫本身不可证）。

**② 筛法奇偶性障碍**
- Selberg 的 $1\pm\lambda(n)$ 有**相同的 Type-I 整除信息**，素数含量却截然不同。
- Bombieri 渐近筛：分布水平 1 下，$\Lambda_k$ 加权对象在 $k\ge2$ 有渐近；**$k=1$ 只能夹在 0 与期望值 2 倍之间**。
- **陈氏 1+2 是该方法的终点**；**即使完全 Elliott–Halberstam 也不给出 1+1**。
- GEH 下 Polymath8b 只得到"孪生素数或哥德巴赫数"的**析取**。
- **Tao 2014**：关于 $n$ 的求和**线性**的论证在 Liouville 重加权下不变，
  因而**无法证明二元哥德巴赫，即便误差有界**。
- **缺失输入**：$\sum_{m\sim M,k\sim K}\alpha_m\beta_k\Lambda(N-mk)$ 的双线性 / Type-II 估计。

**③ 密度 / 转换障碍**
- Alsetri–Shao 2024：相对密度 $1-\varepsilon$ 的素数子集，其和集仍可漏掉正比例的偶数。
- ⟹ **密度、遍历、转换（transference）假设与哥德巴赫型失败相容**，不能证明全称命题。

> ⚠️ **重要限定**：这些"不可能性"针对**特定方法类**，**不是**"哥德巴赫不可证"。
> 本项目人类意图明确要求"遇到死路也不要紧，一切探索都应当被记录"——
> 因此本节是**必读的前置筛**，而不是停止工作的理由。

### 3.1b ⭐ 开放目标 × 障碍 对照表（**立项前必查**）

**全表见 `assets/barrier_crossref.md`**。按障碍汇总 146 条开放缺口：

| 障碍 | 开放缺口数 | 占比 |
|---|---:|---:|
| ① 圆法 L² 障碍 | ~38 | ~26% |
| ② 筛法奇偶性障碍 | ~28 | ~19% |
| ③ 密度 / 转换障碍 | 9 | 6% |
| ①/③ 交叉（例外集类） | 49 | ~34% |
| — 不直接对应（工程性 / 绕开 1+1 的替代目标） | ~22 | ~15% |

**最值得投入的"正面硬碰奇偶性障碍"track**（②类，合计 28 条）：

| track | 开放数 | 说明 |
|---|---:|---|
| `frontier-type2-dyadic-matrix` | 6 | ⭐ **Type-II 矩阵格点**；(3,3) 格点被自述为"**筛法奇偶性障碍本源**" |
| `farey-inverse-sieve` | 9 | Farey 逆元筛：保持目标分母线与逆元标签 |
| `vaughan-bilinear` | 3 | **Vaughan 双线性归约** —— 缺失输入的候选实现 |
| `explicit-sieve-analytic-inputs` | 4 | 显式筛的解析输入 |
| `rough-fifth-parity` | 2 | 粗数第五因子奇偶性 |
| `odd-character-interference` | 2 | 导子/高度截断后的一致单侧余量 |
| `theta-reflection` / `dyadic-reflection` | 各 1 | 需同一归一化下的算术匹配与严格谱隙 |

**`L-goldbach-frontier-type2-b3-b3-parity`** 的自述：
> Type-II 矩阵核心格点 (3,3)（**筛法奇偶性障碍本源**）：双因子均处于中心带 $(n^{1/3}, n^{2/3}]$ 时，
> 深次弧积分实部 …

🎯 **这是全库最直接对应"奇偶性障碍"的一条开放目标**——若要正面攻克 1+1，这是最明确的入手点。

**绕开 1+1 的替代目标**（结论强度较低但可达）：
`linnik-all-range` 3 · `modulus-certificates` 5 · `finite-rfc-third` 2 · `rh-euler-loss` 2 ·
`rh-grh-windows` 2 · `series` 2 · `progressions` 3。

### 3.2 已撤回 / 已反驳的案例（**负面教材**）

| 案例 | 状态 | 价值 |
|---|---|---|
| Zenodo `18075598`（DOI `10.5281/zenodo.20259171`，Clifford Keeble）《Goldbach's Conjecture: Placeholder, Proof Retracted》 | **2026-05-17 已撤回**（原 v1.0 上传于 2025-12），五点理由，**首要一条即"未处理奇偶性障碍"** | 🔴 **本库最有价值的负面教材** —— **全文已抓取**，见 `sources/retraction_and_imports.md` §1 |
| Zenodo `24364735`（秦子泰）《An Unconditional Proof of the Strong Goldbach Conjecture 1+1》 | 🔴 `[未验证]` 2026-11-19；自述 Lean 形式化 >85%（第 1–14 章 95%，**劣弧核心第 15–20 章仅 70%**）；`is_last: false` 版本仍在变 | 唯一价值：其"Lean mathlib 缺少解析数论基础定理"的自述可与本库 Mathlib 缺口分析印证 |
| Zenodo `22049141`（周思成，MIT）《Position-Preserving Zero-Packet Optimization》 | 🟠 2026-08-21；$E(X)\ll_\varepsilon X^{183/263+\varepsilon}$，**条件依赖 Pintz–Zhao 零点输入**；有限优化用**精确有理不等式证书** | **"同时施加固定类密度界与无约束并集界以保留跨类集中信息"** 是具体技术创新；与本项目零浮点证书路线同源 |
| `goldbach-work` `L-goldbach-deep-fourth-moment-conjecture` | **原正向题退出派发**；`MR-8001` 为其逐字否定；#2496 与 #2508 两份独立反驳 | ⚫ 本地已反驳，保留证据 |
| 2026-07 假 Collatz "反证" | 利用 **Lean 内核 bug** 且通过**旧版 nanoda** | ⚠️ **"为什么需要多个独立内核"的直接理由** |
| OpenAI Navier–Stokes Lean 证明 | 《科学》2026-10：AI 生成的 Lean 代码**弱化了原始英文命题** | ⚠️ **命题保真度**是独立于内核的失效模式 |
| `L-goldbach-cert-106` | REJECTED（run 45547026563），同题另有 ACCEPTED（45546534830） | 同一命题可被拒绝也可被接受——**首证积分只记一次** |
| ⭐ **`L-goldbach-beaumont-central-local-prediction`**（Wave 4C 改判） | **已证伪**：同仓 `Conjectures.Goldbach.BeaumontCentralLocalPredictionRefute` 已**无条件**证伪（Wave 2A 发现，Wave 4C 在 main@`20c66ae` 复核）；**上游 `research/gaps.json` 仍把它列为开放**（数据未更新，`assets/open_gaps_current.md:206` 同步过时） | **条件定理必须与"前提的否定是否已被证明"交叉检索**；本库状态以"已证伪"为准 |

### 3.3 本项目已知的未覆盖 / 薄弱点

| 项 | 位置 | 说明 |
|---|---|---|
| 转换项余项代码未独立重写 | Our-Proof `review/REVIEW.md` §7 | 首格中 ≤0.0103，首格最终余量 0.0056；只做了抽查 |
| [42.83, 106] 二次权段 1,296 格未独立重算 | 同上 | **包含全局最薄的 [59.3125, 59.375]** |
| [106, 189] 余项未独立复现 | 同上 | V5 余项更粗，在 [133.125,133.25] 得负值，**不构成反例** |
| V5 用 float64 + 1e-9 外向放大 | 同上 | **不是有向区间算术**，不能替代证书 |
| ~150 KB 有限段实现只抽读 | 同上 | `spectral.py`、`ordinary.py`、`folded.py`、`conductor.py`、`ordinary_inclusion.py` |
| `1+1/` v3 无独立验证日志 | `REPO_SYNC.md` §3 | 验证日志停留在 v2 (K=18)；且验证者非完全独立 |
| `1+1/` 分支删除 `paper/Buchstab_Switching.tex` 等 5 文件 | 同上 | 合并前需确认是否有意 |
| 生产 Jenkins **暂停 GRH 核验** | `sources/movan_join_zh.txt` | 两条"裙边"证明等待 GRH 收件 |
| **新拆题已暂停** | 同上 | `claim --kind cut` 返回 `cuts_closed` |
| 逐点谱隙 / 远非对角项 / 逐偶数符号抵消 | ROADMAP | **三条战线的共同开放核心** |

---

## 4. 本地资产索引

### 4.1 `D:/hajimi/` 根目录

| 资产 | 大小 | 内容 | 索引位置 |
|---|---|---|---|
| `status_snapshot.json` | 4,327,157 B | goldbach-proofs 研究台快照：`gaps`(535) · `results`(12) · `desk` · `counts` | → `assets/lemma_status_index.md` |
| `unproved_gaps.json` | 195,268 B | **164 条开放缺口**（13 字段：id/assigned/program/track/role/parallel/imports/statement/zh/en/brief_zh/brief_en/source） | → `assets/open_gaps_index.md` |
| `ROBIN_FORMALIZATION_LESSONS.md` | 11,003 B | **形式化实战复盘**：门禁陷阱、内存爆炸、证明设计经验、收尾清单 | §2.2 全部条目 |
| `AGENTS.md` | 1,772 B | 受管生产工程协作铁律（单位/目录红线/GPU 排队/交卷闭环） | — |
| `stage_approved/` | 12 作业 | R3–R23 Mertens 拆题链的已批准产出 | §2.2「Mertens 拆题链」 |
| `workspaces/` | — | 各 Attempt 挂载工作区 | — |
| `director_desk/` | — | `links/`、`probe_tmp/` | — |
| `our-proof-work/` | — | 独立 Lean 工程（`OurProofWork.lean`） | — |
| `goldbach-work-2..5/` | — | goldbach-proofs 的 4 个并行隔离 checkout | — |

**`status_snapshot.json` 关键计数**（2026-11-25 15:33:53 快照）：

| 项 | 值 |
|---|---|
| published / accepted / open / attempts | **535 / 371 / 164 / 473** |
| verdict 分布 | ACCEPTED 368 · 无 164 · **REJECTED 3** |
| program 分布 | foundation 200 · **correlation 257** · grh 64 · exceptions 14 |
| desk.active / sessions | 7 / 906 |
| rankings.contributors / proofs | 57 / 373 |
| latest_accepted_at | 2026-11-25T04:41:25Z |
| 贡献榜 Top 3 | `muxkin` 40 · `26day` 27 · `houmy555809` 25 |

**在研分配（desk.assignments）**：
`arc-minor-saving`=working · `central-first-moment`=submitted · `rallis-gap-budget`=working ·
`reflect-badpair-diagonal`=working · `reflect-orthogonal`=working · `reflection-energy`=submitted

**⭐ 受信模块索引（`goldbach.tech/verified-imports.json`，2026-11-29 抓取，644,659 B）**

**5,564 个已核验模块**（`模块名 → SHA-256` 扁平字典）：

| 前缀 | 模块数 | 说明 |
|---|---:|---|
| `Conjectures.Cuts` | **3,334** | 拆题产物（`Cut<24hex>` / `Task<24hex>`），占 59.9% |
| `Conjectures.Goldbach` | **1,015** | ⭐ **哥德巴赫主线——可复用引理库的实际规模** |
| `Conjectures.QuadraticPrimes` | 309 | 二次素数 |
| `Conjectures.NoThreeInLine` | 196 | 三点不共线 |
| `Conjectures.HashCollisionLab` / `LogRank` / `SquarePacking` | 各 190 | 其他猜想 |
| `Conjectures.TwinPrimes` | 78 | 孪生素数 |
| `Conjectures.JoshiAbc` | 62 | Joshi abc |

> ⚠️ **口径差异**：本地快照（2026-11-25）的 `accepted = 371` 是**题目层面的验收数**；
> `verified-imports.json` 是**可被其他证明 `import` 的社区模块数**。两者不可直接比较。
> 且快照已过时（`goldbach-work` 期间快进了 1836 提交）——**下轮需重新导出**。

**`Conjectures.Goldbach.*` 的技术簇**（完整分组见 `sources/retraction_and_imports.md` §2）：
主弧/弧预算（7）· Abel 分部求和（3）· 例外集（2）· **奇偶性检测 `AlmostPrimeParityDetector`** ·
解析大筛 · 反尖峰权（2）· 算术级数（8）· **B13 双线性 / Vaughan 归约（7）** ·
**Beaumont 纤维族（16）** · 二元移位四次矩/大谱（7）· 体分解（5）· ASGB 固定纤维矩阵分类。

> 🎯 **次目标的现成零件库**：任何新提案应先在此搜索可复用的已核验模块
> （社区模块直接+间接依赖合计最多 16 个）。

### 4.2 `D:/hajimi/research_hub/`（本库）

```
INDEX.md                       本文件
WHITEPAPER_1PLUS1_AND_TOOLS_V1.md   ⭐ 面向人类数学家的总白皮书 v1.0（Wave 7C）
NEWS_WATCH.md                  网络巡检记录（追加式）
REPO_SYNC.md                   仓库同步状态 + 红线自检
lean_tools/                    ⭐ 四套零 Mathlib 原创 Lean 4 工具库 + README.md + verify_all.py + stress_cel_swar.py
tools/                         parity_auditor.py（奇偶体检仪）、kloosterman_fraction_budget.py
explorations/                  Track A/B + Wave 2–7A 共 15 份研究报告 + DEAD_ENDS_AND_EXPLORATIONS.md（死路档案）
repos/The-global-1-plus-2-Goldbach-conjecture/    新克隆（main @ d5de7d8）
sources/
  our_proof_snapshot.md        Our-Proof 资料快照（主快照，含 PDF 正文提取）
  grh_bridge.md                ⭐⭐ P0 专题：GRH 前提的机器证明与三套接驳方案
  lean_landscape.md            ⭐⭐ Lean 4 形式化景观（本地三仓库 + Mathlib 现状 + 35 个外部仓库 + AI 时间线）
  literature_survey.md         ⭐ 85 条文献调研（例外集/分布水平/奇偶性/陈氏/Buchstab/验算）
  retraction_and_imports.md    ⭐ 撤回声明全文 + 受信模块索引统计
  Global_1_2_extracted.txt     论文正文提取（28 页，75,284 字符）
  probe_https___our_proof_com_goldbach_raw.html   403 挑战页
  probe_https___zenodo_org_api_records_24603388.txt   Zenodo 元数据
  arxiv_2607.27282_abs         Grimmelt–Bhowmik 摘要页
  goldbach_tech_roadmap        goldbach.tech 站点文本
  movan_join_zh.txt            研究台加入说明（**含全部提交规则**）
  gh_repo_meta_*               三个仓库的 GitHub API 元数据
  buchstab_one_plus_one_k3_README.md   k3 README（只读导出）
  opo_1_1_*                    1+1/ 分支 5 份文档（只读导出）
assets/
  open_gaps_current.md         ⭐ 146 条开放缺口（**当前**，2026-11-29，自动生成）
  tracks_index.md              ⭐ 54 条研究路线 track（标题/描述/feeds，自动生成）
  barrier_crossref.md          ⭐ 开放目标 × 三道障碍 对照表（立项前必查，自动生成）
  open_gaps_index.md           164 条开放缺口（**历史快照** 2026-11-25，自动生成）
  lemma_status_index.md        535 条引理状态全表（历史快照 2026-11-25，自动生成）
  _open_gaps_fresh.json        146 条开放缺口的原始 JSON（供下游程序消费）
logs/
  repo_sync_2026-11-29.txt     同步原始日志
```

---

## 5. 外部资料索引

### 5.1 论文与预印本

> 📄 **完整文献调研（85 条，含状态标记与逐条意义）见 `sources/literature_survey.md`。**
> 本表只列与本项目直接相关的核心条目。

| 标记 | 文献 | 标识 | 与主目标的关系 |
|---|---|---|---|
| 🟢 | Helfgott《Major arcs for Goldbach's problem》 | arXiv:1501.05438v2 | 三元哥德巴赫；2026-11 已 Lean 形式化 |
| 🟢 | **Oliveira e Silva–Herzog–Pardi** | *Math. Comp.* 83 (2014)；doi:10.1090/S0025-5718-2013-02787-1 | ⭐ **4×10¹⁸ 验算——全项目数值基座**；经 Ramaré–Saouter 蕴含奇数哥德巴赫至 8.37×10²⁶ |
| 🟢 | Chen《On the representation of a large even integer…》 | *Sci. Sinica* 16 (1973)；doi:10.1017/S0004972721001301 | 陈氏 1+2；**引入转换原理与双重筛** |
| 🟢 | **Montgomery–Vaughan** | *Acta Arith.* 27 (1975)；doi:10.4064/aa-27-1-353-370 | **首个真正的幂节省** $E(X)\ll X^{1-\delta}$ |
| 🟢 | **Pintz 2018** | arXiv:1804.09084 | **$E(X)<X^{0.72}$ —— 最好的无条件有效指数** |
| 🟢 | **Huang–Li** | arXiv:2005.03811 | ⭐ **最干净的 1+1 条件性路线**：EH + Möbius 扭 EH（水平之和 >1） |
| 🟢 | **Ford–Maynard**《On the theory of prime producing sieves》 | arXiv:2407.14368 | ⭐ **奇偶性障碍的精确定量**；证明宽 Type II 范围总是必要 |
| 🟢 | **Guth–Maynard** | *Annals* 203 (2026) no.2；arXiv:2405.20552 | ⭐ **约 50 年来首次改进 Ingham/Huxley 零点密度**；所有现代工作都走这条 |
| 🟢 | **Friedlander–Iwaniec**《Exceptional zeros, sieve parity, Goldbach》 | *Essential Number Theory* 1 (2023) | ⭐ 把**例外零点 ↔ 奇偶性 ↔ 哥德巴赫**三者相连 |
| 🟢 | **Matomäki–Merikoski** | *IMRN* 2023；doi:10.1093/imrn/rnad069 | **单个偶数处的弱渐近哥德巴赫 ⟹ 无 Siegel 零点** |
| 🟢 | **Bordignon–Johnston–Starichkova**（= BJS） | arXiv:2207.09452v6；*IJNT* 21 (2025) | ⭐ **首个完整显式陈氏定理**：$N>\exp\exp32.7$；**Thm 5：全范围 $p+P_{e^{29.3}}$** |
| 🟢 | **Bordignon–Starichkova**（= BS） | arXiv:2211.08844v1；*Ramanujan J.* 64 (2024) | GRH 下 $N>\exp\exp14$ |
| 🟢 | **Johnston–Starichkova**（= JS） | arXiv:2208.01229v3；*Acta Math. Hungar.* 177 (2025) | 全范围 $p+P_{369}$；GRH 下 $p+P_{31}$ |
| 🟢 | **Wu Jie** | arXiv:0709.3764 | **$D_{1,2}(N)>0.899\,\Theta(N)$ —— 评审结果中的常数记录** |
| 🟢 | Chirre–Hagen | arXiv:2512.23534；*Res. Number Theory* 12 (2026) | RH 下 $(x,x+123\log^2x]$；`1+1/` 称压缩 61.5× |
| 🟢 | Friedlander–Iwaniec《Asymptotic sieve for primes》 | *Annals* 148 (1998) | 注入 Type II 战胜奇偶性的**范本** |
| 🟢 | **Buchstab** | *Mat. Sb.* 2(44) (1937) 1239–1246 | 恒等式与 $\omega(u)$ 的原始论文 |
| 🟢 | Friedlander–Iwaniec《Opera de Cribro》 | AMS Colloquium 57 (2010) | **现代筛法参考书**；Ch.11 Buchstab 迭代、Ch.16 渐近筛与奇偶性原理 |
| 🟡 | **Grimmelt–Bhowmik**（综述） | **arXiv:2607.27282v2**；*Analysis Mathematica* 待刊 | ⭐ **3 条本地缺口的 source**；完全显式主弧公式；稀疏 HL ⟹ 无例外零点 |
| 🟡 | **Pintz–Althöfer** | arXiv:2610.15559 | $E(X)\ll_\varepsilon X^{7/12+\varepsilon}$ —— ⚠️ **条件依赖未验证的 OpenAI 准 RH** |
| 🟡 | **Li Huixi–Liu Zhixin** | arXiv:2610.26756 | 准 RH 下 $E_\pm(N)\ll_\Theta N^{1/2}(\log N)^{100}$ |
| 🟡 | **Li–Liu《Theorem (1+1.9)》** | arXiv:2606.05224 | 无条件越过 1+2 边界；筛法下界常数 ≥0.8429。⚠️ **最值得专家核查的高价值预印本** |
| 🟡 | **Li–Liu《6 powers of 2 in the Linnik–Goldbach problem》** | arXiv:2610.15784 | ⭐ **直接对应 `1+1/` 分支的 Linnik K=12** |
| 🟡 | **Li–Liu《A Conditional Proof of the Goldbach Conjecture》** | mrc.sdu.edu.cn（**无 arXiv 号**） | ⭐ 谱算子路线；GRH + 谱假设 |
| 🟡 | **Maynard–Pandey–Radziwiłł** | arXiv:2608.14777 | $N^{19/24}$ 素数指数和（取代 Vinogradov 的 $N^{4/5}$） |
| 🟡 | **Lichtman**《Primes in APs to large moduli…》 | arXiv:2309.08522 | **分布水平 66/107** —— 首次在哥德巴赫中越过平方根障碍 |
| 🟡 | **Pascadi** | arXiv:2505.00653 | **无条件 5/8 − o(1)** —— 陈氏型常数的当前记录输入 |
| 🟡 | **Chen–Gupta–Li** | arXiv:2507.08296 | **带特征的 Guth–Maynard**（7/3 零点密度） |
| 🔴 | **Runbo Li**《On Chen's theorem…II》 | arXiv:2405.05727 | ❌ **错误文献（禁用，已确认存在错误/无效）**：曾宣称 $D_{1,2}\ge1.9728$；严禁引用或作基准（评审纪录仍为 Wu 2007 `0.899`） |
| 🟡 | **Runbo Li**《A note on variants of Buchstab's identity》 | arXiv:2504.07974 | ⭐ **新的 Buchstab 迭代规则**（组合二项式恒等式） |
| 🟡 | **Weingartner**《Explicit bounds for Buchstab's function》 | arXiv:2607.21883 | ⭐ **无 DDE 的 $\omega(u)$ 显式界** |
| 🟡 | **Runbo Li**《primes in short intervals…$x^{0.52}$》 | arXiv:2308.04458 | 24 年来首次改进 BHP 的 0.525 |
| 🟡 | **Lichtman**《Improved bounds for the binary Chowla》 | arXiv:2611.28392 | 直接攻击 Huang–Li 路线所需的 Möbius/Λ 相关 |
| 🟡 | **Cantarini** | arXiv:2607.09110 | Möbius 扭 EH —— Huang–Li 路线的缺失输入 |
| 🟡 | **Zhao Genheng** | arXiv:2511.05631 | 宣称 $E(X)=O(X^{7/10})$（无效），**未评审** |
| 🟡 | **Althöfer–Chen–Perelli–Pintz** | arXiv:2611.09386 | 多项式值上的哥德巴赫 |
| 🟡 | Perelli–Pintz | arXiv:2610.29470 | 平方集内例外数 $\ll X^{19/24+o(1)}$ |
| 🟡 | Amberger | arXiv:2510.27444v5 Cor 2 | $|N_\zeta(T)-\frac{T}{2\pi}\log\frac{T}{2\pi e}|\le0.097\log T+4.807$；`1+1/` 关键输入 |
| 🟠 | Zhou《Position-Preserving Zero-Packet Optimization》 | Zenodo 10.5281/zenodo.22049141 | $E(X)\ll_\varepsilon X^{183/263+\varepsilon}$（条件依赖 Pintz–Zhao） |
| 🔴 | **Qazaqzeh–Rawashdeh** | arXiv:2611.09007 | ⚠️ **2026 年唯一显眼的 arXiv 1+1 宣称，两周内被作者自行撤回** |
| 🔴 | **OpenAI 准黎曼猜想** | `openai/math` family 003 | **不是 RH** —— 一致零点自由半平面 $\operatorname{Re}s>7/8$；**199 页人类证明未验证**；**7/12 的承重输入** |
| 🟢 | Tao 2007/2014 parity posts | — | 奇偶性障碍的现代表述 |
| 🟢 | Alsetri–Shao 2024 | — | 密度转换障碍 |
| 🟢 | Sawin–Shusterman | Annals 2022 | 函数域机制（T4 方向） |

**关于 "Global 1+2" 的重要提示**：本轮文献调研**未找到任何标题为或确立 "Global 1+2" 定理的论文**。
最接近的已核验结果是 **BJS Thm 5**（每个偶数 $N\ge4$ 是 $p+P_{e^{29.3}}$）。
本地 `Our-Proof` 的 Zenodo 预印本确有其文（本次已抓取元数据与复核报告），
但**文献界尚无独立确认** —— 保持 🟡 预印本标记，不升级为 🟢。

### 5.2 仓库

| 仓库 | 说明 | 状态 |
|---|---|---|
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | Global 1+2 论文 + 证书 + Lean（**已接入 GRH 证明**） | 🟡 8★ · 无许可证 |
| `Our-Proof/1-plus-3-representations-of-even-integers` | Global 1+3（**未接入 GRH**，7 条 GM 文献输入为假设） | 🟡 139 文件 |
| `CGandGameEngineLearner/goldbach-proofs` | 哥德巴赫研究台（**已 vendored GRH 源码**） | ⚫ **112★ · 298 fork · 478 open issues** · Apache-2.0 |
| `Visio-Vanitas/buchstab-switching` | Buchstab–Richert 筛切换 | ⚫ 4★ · 3 fork · 无许可证 |
| ⭐ **`subfish-zhou/goldbach-lean`** | **声称无条件零 sorry 的陈氏 1+2 + Li–Liu 1+1.9 + Wu 1+1.8938** | 🟠 23★ · Apache-2.0 · **未过 Palomar** · **最高价值待验证目标** |
| ⭐ **`sthubbar/goldbach-lean`**（Steve Hubbard Lean Lab） | **41 个 comparator 核验条目**：Siegel–Walfisz、BV、Hardy–Littlewood 1923、Brun、Chebyshev、Rényi、显式公式、Linnik-under-GRH | 🟠 自述 "No human expert has reviewed the mathematics" |
| ⭐ **`AndrewVSutherland/schoenfeld-rh-lean`** @ `0e52d7b1` | `schoenfeld_strict_bound`（$\lvert\psi(x)-x\rvert<\frac{\sqrt x\log^2x}{8\pi}$） | 🟢 **可直接消解 k3 的 `SchoenfeldPrimePremise`** |
| ⭐ **`teorth/IEANTN`** | 显式解析数论断言依赖图（94 节点 / 204 结论）；**`Goldbach.v1` 节点 6 条断言全部 lean-comparator 核验**（维护者 Terence Tao）；**vendored 圆法 + 显式公式语料** | 🟢 34★ |
| ⭐ **`AlexKontorovich/PrimeNumberTheoremAnd`**（PNT+） | PNT / StrongPNT / **Mertens I·II·III 完整形式化** / Brun–Titchmarsh / Selberg 筛下界 | 🟢 357★ · Apache-2.0 |
| ⭐ **Palomar 注册表** palomar-registry.org | "Registry of Lean-verified mathematics"（comparator + nanoda + landrun） | 🟢 **解析数论最接近独立核验层的东西** |
| `calr3/ternary-goldbach` | 三元哥德巴赫 Lean 形式化 | 🟠 9★ · **Steve Hubbard 在 `2301f04` 的独立 Comparator 运行已接受两条主定理** |
| `addq0320-alt/goldbach-grh-lean4` | "Conditional proof of binary Goldbach via GRH and spectral operators"（**刘–李路线**） | 🔴 2026-11-22 推送，未验证 |
| `alpha-squared-labs/Lean-Goldbach` | "0.345 bound on the binary Goldbach exceptional set" | 🔴 2026-11-28 推送，2★，未验证 |
| `CaptainSude/Liouville-Goldbach` | 每个偶数 N>2 是 a+b 且 λ(a)=λ(b)=−1 | ⚠️ **不是哥德巴赫**（加数可合）—— **被中文媒体误报为"AI 证明了哥德巴赫"的源头** |
| `nisbenz/goldbach-grh-lean` | GRH 下弱哥德巴赫 + 例外集；**7–11 条显式公理** | 🔴 自述 "Pointwise Strong (Binary) Goldbach remains OPEN" |
| `XueRongHua123/goldbach-log-square-window-review` | 针对本库 log-square 窗口密度引理的工作论文 | 🔴 2026-11-29 推送，未验证 |
| ⭐ **`elliotglazer/ternary-goldbach`** | 建立在 Reams 之上 **+ Alpöge 的 RH/GRH 证明** | 🟠 **首例"用 GRH 证明消解下游 GRH 假设"**；Palomar 彩排未给最终裁决 |
| `gersh/ternary-goldbach-lean` | 另一份三元形式化（2026-08-29） | 🔴 **93 个具名外部 atom + 9 个 stub** |
| `leanprover-community/riemann-hypothesis` @ `dc76b278` | **上游 GRH 工程**（Alpöge 原始版，1,700 万行） | 🟢 Sutherland 审计（Lean/Mathlib 4.33.1）· 1,590★ |
| **`lsernau/grh-lean` @ `72fead1`** | **Sernau 缩短版**（7.6 万 / 30 万行） | 🟢 **1,169★ · 137 fork · Apache-2.0** |
| `kimihiro64/bombieri-vinogradov` | 声称**无条件 BV**（θ < 1/2） | 🟠 定理状态为 CLAIM |
| `amellendijk/lean-bombieri-vinogradov` | BV **进行中**（`axiom siegel_walfisz`、`axiom large_sieve`，含 sorry） | 🟠 未完成 |
| **`nil-commits/maynardlean4`** | **无条件 H = 246** | 🟢 `leanchecker --fresh` + nanoda（89,600 声明，0 错误） |
| `openai/PrimeGaps186` | `liminf(p_{n+1}−p_n) ≤ 186` | 🟠 条件于 3 条显式输入公理 · 171★ |
| `anthropics/formal-math` `zeta23/` | "ζ 零点超过三分之二单且在临界线上"（Alpöge–Furman） | 🟠 1,142★ · Palomar 模板 CI |
| `TauCetiProject/TauCeti` | 下游 Mathlib 的 AI 友好库 | ⚠️ **49,526 个 Lean 文件** · 345★ |
| `UyNewNas/analytic-number-theory-lean` | 可复用 ANT 基础（463 份审计报告） | 🟠 |
| `UyNewNas/chen-theorem-lean` | 陈氏条件链 | 🔴 **明确不是完成的证明** |
| `Kuberwastaken/goldbach` | 三道障碍分析 + 104 篇归档 | ⚠️ 个人分析 |

### 5.3 站点

| 站点 | 内容 | 抓取方式 |
|---|---|---|
| `our-proof.com/goldbach` · `/about` | 众包平台 + 里程碑估值表 | **curl 403**，需 WebFetch 或浏览器环境 |
| `goldbach.tech` · `movan.tech/goldbach` | 哥德巴赫研究台（实时数据） | ✅ curl 200 |
| `www.goldbach.tech/verified-imports.json` | **受信模块索引**（可导入的社区证明） | 未抓取 |
| `math.mit.edu/~drew/grh/` | Sutherland 的 GRH 独立审计页 | 未抓取（**P0**） |
| `alpo.ge/remark.pdf` | Alpöge 4 页说明 | 未抓取（**P0**） |
| `sweet.ua.pt/tos/bib/4.12.html` | 4×10¹⁸ 验算 | 未抓取 |
| **`Hexagon`（预印本平台）** | Our-Proof 论文的 [11][14] 引用；**Aquila 18/9 因子**与 **Hubbard $\exp\exp 13.375$** | 未抓取（**P1**）—— **需先核实该平台性质（是否同行评审）** |
| `tomoto0/quasi-rh-audit-public` | OpenAI 准 RH 的第三方审计 | 未抓取（**P0**） |

---

## 6. 引用与验收规范（**本库自约定**）

1. **任何结论必须带证据等级标记**（🟢/🟡/🟠/🔴/⚫）。
2. **🔴 不得作为证据引用**，只作为"死路/噪声记录"。
3. **🟠 必须写明"自述，未验证"**，并注明验证者与被验证的 commit 是否一致。
4. **跨仓库引用 Lean 定理**须附 `#print axioms` 输出或 comparator 记录。
5. **任何"已证明 1+1"的表述**在本库中一律视为错误，除非同时给出：
   同行评审发表记录 **或** 多内核 Lean 核验 + 独立第三方构建 + 命题保真度核对。
6. **提交证明时**（`goldbach-proofs`）必须申报真实模型与 Harness：
   MODEL_ID 不含代理/网关前缀、渠道后缀、工具名、推理强度；HARNESS 从固定枚举中选；不确定填 `unknown`。
7. **禁止事项**：伪造请求、上传含 `sorryAx` 的 KProof、绕过静态守卫、调包源码与 KProof 不一致
   ⟹ **一击永久封号**（绑定不可篡改的 GitHub 数字 UID）。

---

## 7. 维护约定与下轮待办

### 维护约定

- `NEWS_WATCH.md` **只追加**，每轮巡检一节，保留历史。
- `INDEX.md` 在每轮巡检后修订 §1.4（里程碑表）、§5（文献）、§7（待办）。
- `assets/*.md` 由脚本从 JSON 重新生成（生成脚本见 `work_gen_index.py` / `work_scan*.py`，下轮迁入 `scripts/`）。
- 每次 `git fetch`/`pull` 后重写 `REPO_SYNC.md` 并做红线自检。
- **并行隔离**：每个助手用独立工作目录（`goldbach-work-2..5` 模式）。

### 下轮待办（**按优先级**）

**P0 —— 阻断性（Wave 7C 新增/更新）**

- [x] ~~四套零 Mathlib Lean 库总装验证~~ —— ✅ Wave 7C：`verify_all.py` **26/26 全绿**（见 §2.1b）
- [x] ~~`cel_swar` 压测至 P=65536 含完备性内核复核~~ —— ✅ Wave 7C：**99.2 s 通过**，峰值 28.5 MB，
      扩展曲线与公理足迹记录在 `lean_tools/cel_swar/Stress/`
- [x] ~~撰写总白皮书~~ —— ✅ Wave 7C：`WHITEPAPER_1PLUS1_AND_TOOLS_V1.md` v1.0
- [ ] **（Wave 7C 新增）指标稳健的 Kloosterman 分数界**：在 `|ϑ|A ≍ MN`（顶块 `κ₀ = λ+μ−1`）处给出
      `n^{λ+μ−1}` 量级节省——2026 文献群 4,151 个远区格 0 格可行；用
      `tools/kloosterman_fraction_budget.py` 做候选界的秒级账本（白皮书 §4.1）
- [ ] **（Wave 7C 新增）单侧符号聚合 `Z(N;K*)` 的 HLC 型输入**：`T₂ − E[T₂] ≤ 0.25·𝔖N`；
      `M1′` 反例已封死"GRH + Type-I/II"（白皮书 §4.2）
- [ ] **（Wave 7C 新增）函数域 → ℤ 的破奇偶机制解构 ZT-1/ZT-2/ZT-3**（白皮书 §4.3）
- [ ] **（Wave 7C 新增）把 `certify_linnik_r.py` 的 F2 陷阱修成 `assert max_R2 ≤ 1`**
      （静默 `min(1,·)` 截断；28 方向需 `c_m ≤ 0.9557`；出厂 K=12 运行触发 0 次）

**P0 —— 阻断性（此前各轮）**

- [ ] **执行 `sources/grh_bridge.md` 方案 1**（零风险）：把 `External/CharacterSums/DirichletGRH.lean` 的
      来源说明升级为"该前提在 `lsernau/grh-lean` @ `72fead1` 中已被机器证明"
- [ ] 独立 checkout `lsernau/grh-lean` @ `72fead1` 并 `lake exe cache get && lake build` +
      `scripts/PrintAxioms.lean`（**先加 `weakLeanArgs=["-j1"]`**，本机 16 GB 内存）
- [ ] 抓取 `grh-compact/README.md` 与 `grh/GUIDE.md`，确认 5 条定理的确切导出名
- [ ] 核实 `math.mit.edu/~drew/grh/` 当前指向；抓取 `alpo.ge/remark.pdf`
- [ ] 找到 **Li–Liu《A Conditional Proof of the Goldbach Conjecture》全文**；只读导出 `origin/codex/li-liu-s`
- [ ] 追踪 **OpenAI 准黎曼猜想**的第三方审计（`tomoto0/quasi-rh-audit-public`）——**7/12 的承重输入**
- [x] ~~核实 `1+1/` **v3（K=12, `00452dc`）** 是否有独立验证~~ —— ✅ Wave 4C：**v3 无独立验证日志**
      （`VERIFICATION_a477ae93.md` 停留在 v2）；`paper/` 5 文件的删除时点**浅克隆无法判定**（`00452dc` 相对父提交无删除）
- [ ] **（Wave 4C 新增）在专用构建机完成 subfish 1+1.9 独立编译**：`≥32 GB RAM` 或 `64 GB` 页面文件、独占、≈2.3 h；
      命令序列 `workspaces/…/work/build_1p19.ps1`，进度日志 `work/build_1p19.clean.log`
      （本机实测：4 作业 × ~5 GB 提交 + 26.94 GB 页面文件 = 天花板；9 模块/分钟）
- [ ] **（Wave 4C 新增）独立审计 `1+1/scripts/certify_linnik_r.py`（3,495 行）** —— K=12 的唯一未形式化环节
- [ ] **（Wave 4C 新增）修订 `assets/open_gaps_current.md:206`**：`L-goldbach-beaumont-central-local-prediction`
      改判"已证伪"（上游 `gaps.json` 仍列为开放；本库以同仓 `BeaumontCentralLocalPredictionRefute` 为准）

**P1 —— 高价值**

- [x] ~~抓取 Zenodo `18075598` 撤回声明全文~~ —— ✅ 已完成（`sources/retraction_and_imports.md` §1）
- [x] ~~抓取 `goldbach.tech/verified-imports.json`~~ —— ✅ 已完成（5,564 模块，同上 §2）
- [x] ~~提取 `Global_1_2.pdf` 正文~~ —— ✅ 已完成（`sources/our_proof_snapshot.md` §8）
- [x] ~~重新导出开放缺口~~ —— ✅ 已完成（146 条，`assets/open_gaps_current.md`）
- [ ] 用浏览器环境抓 our-proof.com 前端 API（解题记录 / 数学地图 / 排行榜 / 可领题目）
- [ ] 抓取 **Hexagon:2611.00415v1**（Aquila 18/9）与 **Hexagon:2610.00560v4**（Hubbard $\exp\exp 13.375$）；
      **核实 "Hexagon" 平台性质**
- [ ] 向 Our-Proof 作者确认：`review/REVIEW.md` 的 "GM (1709.07609v3)" 未出现在论文参考文献表中
- [ ] 抓取 arXiv:2610.15559（Pintz–Althöfer）、2610.29470（Perelli–Pintz）、2610.15784（Li–Liu Linnik 6 幂）全文
- [ ] 建立 **命题保真度核对**流程（T8）——本地 comparator 只核对内核接受性；
      样板是 `lsernau/grh-lean` 的 `con-leche --compare` 对照 Mathlib-only 挑战文件
- [ ] 检索 `verified-imports.json` 中的 Mertens 模块，评估移植到 `External/MertensSums/`

**P2 —— 常规**

- [ ] 巡检 arXiv math.NT recent，建立周度快照
- [ ] 核实 `gersh/ternary-goldbach-lean`（2026-08-29 声称完成）
- [ ] 抓取 `calr3/ternary-goldbach` 的 `HYPOTHESES.md`（11 处修正的完整清单）
- [ ] 复核 Our-Proof 的 `[42.83,106]` 二次权段与 `[106,189]` 余项（复核明确点名的缺口）
- [ ] 追踪 Zenodo `24364735` 的后续版本与秦子泰的 Lean 代码发布
- [ ] 给 `research_hub/scripts/` 加 README（11 个生成脚本）

---

## 8. 本轮工作摘要

> 本节现汇总**最新一轮（Wave 7C，2026-11-30 07:22–08:20）**；此前各轮摘要见
> `NEWS_WATCH.md` 与 `explorations/WAVE*.md`（Wave 5–7A 的核心发现见 §2.1b 与白皮书）。

| 验收项 | 结果 |
|---|---|
| 四套零 Mathlib Lean 库总装（`lean_tools/README.md` + `verify_all.py`） | ✅ **26/26 检查全绿**：扫描 0 命中；`lake clean && lake build` 4/4 退出码 0（17/11/17/9 jobs）；公理审计 62 条声明 0 非标准；**负向测试 14/14 被内核拒绝**（新增 10 条：parity_nogo 3、fejer3_bridge 4、clpf_floor 3）；8 份 LP 证书内核复核 |
| `parity_auditor.py` 自检 | ✅ 9 算例退出码 0、8 份精确 LP 证书重检；重发射证书与 `parity_nogo/certs/` **逐字节一致**；`--lean-check` 通过；基线（`verify_baseline.json`）无漂移 |
| `cel_swar` P = 65536 压测 | ✅ **含完备性内核复核 99.2 s 通过**（峰值工作集 28.5 MB、提交 17.3 MB）；`primes_exact` 仅三条标准公理；同尺度负向 10.9 s 被拒绝；扩展曲线 7.4/15.4/23.5/48.6/99.2 s（2¹²…2¹⁶），拟合 `~P^0.915`；修正了 `P−1` 篡改在 P=8192（8191 为素数）失效与负向探针命名空间两处问题 |
| 总白皮书 | ✅ `WHITEPAPER_1PLUS1_AND_TOOLS_V1.md` v1.0：障碍刻度（`c* = 0.6556`、`σ₂* = 0.0246`、`a* = 1.742262`、`T_*(θ) = 5/8−θ/6`、`Z*/G ∈ [2.97, 6.32]`、CLPF 地板 0.059322、K 预算 12/11/10、S2 边界 1361/512）、约 75 条死路 + 37 条伪证明特征 + 6 个外部项目的四级审计榜、原创工具清单、5 条前沿突破口 |
| 详细记录 | `lean_tools/README.md`、`lean_tools/verify_log.txt`、`lean_tools/cel_swar/Stress/stress_results.json` |

---

## 8a. 历史轮次工作摘要（Wave 4C）

| 验收项 | 结果 |
|---|---|
| subfish 1+1.9 独立构建（`C:/temp/gl19`，`LEAN_NUM_THREADS=4` + `-K jobs=4`，depth=1 依赖） | ⚠️ **未完成**：缓存 8,679 文件 ✅；构建 20 min 25 s → `[4054/4128]`，**177/1,432 模块（12.4%）、0 error / 0 warning**；`Goldbach.OnePlusOneNine` 未到达；瓶颈 = 提交量天花板（4×~5 GB，页面文件 26.94 GB）+ 9 模块/分钟（剩余 ≈2.3 h）；**已彻底清理 `C:/temp/gl19`**（C 盘 20.9 → 41.82 GB） |
| goldbach-proofs main@`276a9e6` 只读解构 | ✅ `RepresentationWeightBridge`（零依赖计数↔对数权字典）、`WeightArcSplit`（任意权主次弧分解 + 逐点等价）、`goldbach-lean-tools` 技能（守卫红线 + Mathlib 陷阱清单 + 四步核验脚本）；并追到 main@`20c66ae` 的 **16 个工具模块**（均**未**进入 `verified-imports.json`） |
| Visio v3 `00452dc` 只读解构 | ✅ 无条件四部件（Fejér-3 圆盘 / 二进制桥梁 / 4-adic 望远镜 / 短区间小范围闭包）+ 三条解析前提（`Prop`）+ 四个可借鉴解析技巧；**v3 无独立验证日志** |
| 本轮独立复算 | ✅ Fejér-3 SOS 恒等式（c 的多项式，9 系数全 0）+ 二进制桥梁算术（2 万随机 + 边界值） |
| K=12 交叉形式化核查 | ✅ goldbach-proofs `LinnikTwelve*` 7 模块**全部在 `verified-imports.json`**（6,164 模块，`Conjectures.Goldbach.*` 1,025），但**自述上游即 Visio `1+1/` ⟹ 非独立** |
| 4 链接巡检 | goldbach-proofs +5 常规验证提交（02:14–02:22）；buchstab-switching / Our-Proof / our-proof.com **无变化** |
| ai4s-local | ❌ MCP 连接失败（`CONNECTION_CLOSED`），本轮未能只读巡检 |
| 红线 | ✅ 未修改 `buchstab-switching` / `goldbach-work` / `our-proof-work`；未提交任何 git commit |
| 详细记录 | `explorations/WAVE4C_INTEL_AND_1P19_AUDIT.md` |

---

## 8b. 历史轮次工作摘要（Wave 1）

| 验收项 | 结果 |
|---|---|
| `repos/The-global-1-plus-2-Goldbach-conjecture` 成功拉取 | ✅ `main @ d5de7d8`，--depth 50 |
| 记录 `buchstab-switching` 最新状态且不破坏未提交工作 | ✅ 工作区 0 改动；只 `git fetch`；ahead/behind = 0/0；发现 `origin/feat/one-plus-one-v436` 并只读导出 |
| 记录 `goldbach-work` 最新状态且不破坏未提交工作 | ✅ 纯快进 `92372aa0 → 6a54a836`（1836 提交）；碰撞预检 0；回滚命令已记录 |
| `sources/our_proof_snapshot.md` 含 our-proof.com/goldbach 及相关抓取摘要 | ✅ 含 Zenodo / GitHub API / 内部复核 / 依赖文献 / 已知缺口 |
| `INDEX.md` 完成双维度分类索引并索引本地 JSON 资产 | ✅ 本文件 |
| `NEWS_WATCH.md` 初始化首轮网络巡检 | ✅ 7 组发现 + 下一轮待办 |
| 未提交任何 git commit / push | ✅ |
| 未执行重 GPU/CPU 任务 | ✅ |
