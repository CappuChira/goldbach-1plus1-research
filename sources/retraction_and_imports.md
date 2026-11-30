# 补充资料：撤回声明全文 + 受信模块索引统计

> 抓取时间：2026-11-29 · 抓取者：job_hub_collect_index_att_1
> 原始件：`sources/zenodo_18075598_api.txt`、`sources/goldbach_tech_verified_imports.txt`

---

## 1. ⭐ 撤回声明全文（本库最有价值的负面教材）

| 项 | 值 |
|---|---|
| 记录 | https://zenodo.org/records/18075598 |
| DOI | `10.5281/zenodo.20259171`（version 2.1，parent recid `18075598`） |
| 标题 | **Goldbach's Conjecture: Placeholder, Proof Retracted** |
| 作者 | Clifford Keeble |
| 日期 | **2026-05-17**（原 v1.0 上传于 2025-12） |
| 许可 | CC-BY-4.0 · Preprint · open |
| 统计 | 下载 47（独立 45）· 浏览 390（独立 389） |
| 文件 | `paper_009_goldbach_conjecture_placeholder_v2_1.pdf`（57,741 B） |

### 声明原文（未经改写）

> This paper, originally uploaded December 2025, claimed a structural proof of Goldbach's conjecture via a
> "Goldbach-Jacobsthal bound" asserting that gaps between consecutive Goldbach sieve survivors in [3, n/2]
> are O((log n)²). On review in May 2026, the proof claim is retracted on five grounds:

**(a) 奇偶性障碍未被处理。**
> the parity barrier — Selberg's obstruction to sieve methods — was not engaged at any point in v1.0,
> despite being the precise obstruction the field has known since the 1950s and the reason no Goldbach
> proof by pure sieve methods exists despite seventy years of effort by Iwaniec, Friedlander, Maynard,
> Tao and others;

**(b) 核心"定理"只是平均计数论证，不是逐点下界。**
> the central Goldbach-Jacobsthal "theorem" of v1.0 Section 3.2 is asserted via an average-count argument
> with O(p_k) error terms, not proven as a pointwise lower bound — **the error term is precisely where the
> parity obstruction reappears**;

**(c) 论文自己的经验表自反驳了主结论。**
> v1.0's own Section 3.4 empirical table self-refutes the headline claim — the ratio max_gap/(log n)² reads
> **0.75, 2.33, 2.49, 3.96** across four decades of n, with decade-on-decade ratios of **3.1×, 1.07×, 1.59×**
> (uneven but with no return to bounded behaviour), falsifying bounded O((log n)²);

**(d) 结构阈值 N₀ 未定义。**
> the structural threshold N₀ in v1.0 Section 4.4 is undefined — the bridge to Oliveira e Silva's 4×10¹⁸
> computational verification requires N₀ to be effectively bounded and explicitly below that figure,
> but N₀ is not computed in v1.0;

**(e) 广义方法蕴含未被处理（最有杀伤力的一条）。**
> the generalised-method implication is not engaged — v1.0 invokes the same machinery for Goldbach,
> Twin Primes, and Cramér without addressing the consequence that, **if such machinery worked, it would
> dissolve the parity barrier (a headline result more significant than any of the three)**.

### 作者对"还剩下什么"的判定

> **What survives is nothing original.**
> - 哥德巴赫筛定义（每个素数两个类）是标准的；
> - 筛的存活结构与孪生素数常数 C₂ 的联系是筛法中的 folklore
>   （应通过归一化 Hardy–Littlewood 奇异级数正确陈述，而非 v1.0 松散的 ∏(q−2)/q 简写）；
> - 经验哥德巴赫对计数正确但平平无奇；
> - 4×10¹⁸ 计算验证仍立于已发表记录（Oliveira e Silva, Herzog, Pardi 2014）。
>
> v1.0 的 Section 3.4 表**被保留在此作为主结论的反证记录**。
> 本 v2.1 是一个诚实标记撤回的占位符；保留该位置是为了 2I Universe Programme 未来若产出
> **明确处理奇偶性障碍**的结构性哥德巴赫论证时使用，但**本占位符不承诺它会被填上**。

### 🎯 对本项目的五条可操作教训

| # | 教训 | 对应到本项目 |
|---|---|---|
| 1 | **任何筛法提案必须先正面处理奇偶性障碍**，否则不必提交 | `goldbach-work` 的 `frontier-type2-*` 与 LD-8001..8003 是正面尝试；θ-反射赛道需补上这一环 |
| 2 | **平均计数论证 ≠ 逐点下界**；误差项正是奇偶性障碍重现之处 | 与 ROADMAP"中心表示质量正密度"完全同理——它允许剩余偶数全落在例外集 |
| 3 | **经验表可能自反驳**：比值随 n 单调上升即证伪 O((log n)²) | 本项目任何"数值看起来成立"的证书都应附**跨数量级的比值趋势表** |
| 4 | **阈值 N₀ 必须显式计算并低于 4×10¹⁸**，否则与已发表验证接不上 | 与 buchstab k3 的 `SmallEvenPremise`（4 ≤ N < 4×10¹⁸）做法一致——**这是正确的样板** |
| 5 | **"同一套机器若成立则奇偶性障碍被消解"是必答的蕴含** | 任何新工具若声称同时解决 Goldbach + 孪生素数 + Cramér，必须先解释为何不违背奇偶性障碍 |

---

## 2. 受信模块索引（`goldbach.tech/verified-imports.json`）

抓取：HTTP 200，644,659 B。结构为 `模块名 → 64 位十六进制（SHA-256）` 的扁平字典。

### 总量

> **5,564 个已核验模块**（2026-11-29 抓取时）

⚠️ **与 `status_snapshot.json` 的差异**：本地快照（2026-11-25）显示 `accepted = 371`。
两者口径不同：快照的 `accepted` 是**研究台题目层面的验收数**，
而 `verified-imports.json` 是**可被其他证明 `import` 的社区模块数**（含全部 `Conjectures.Cuts.*` 拆题产物）。
`goldbach-work` 在此期间快进了 1836 个提交，所以快照已明显过时——**下轮需重新导出**。

### 按猜想/顶层目录分布

| 前缀 | 模块数 | 说明 |
|---|---:|---|
| `Conjectures.Cuts` | **3,334** | 拆题产物（`Cut<24hex>` / `Task<24hex>`），占 59.9% |
| `Conjectures.Goldbach` | **1,015** | ⭐ 哥德巴赫主线 |
| `Conjectures.QuadraticPrimes` | 309 | 二次素数 |
| `Conjectures.NoThreeInLine` | 196 | 三点不共线 |
| `Conjectures.HashCollisionLab` | 190 | 哈希碰撞 |
| `Conjectures.LogRank` | 190 | 对数秩 |
| `Conjectures.SquarePacking` | 190 | 方形装填 |
| `Conjectures.TwinPrimes` | 78 | 孪生素数 |
| `Conjectures.JoshiAbc` | 62 | Joshi abc |

**哥德巴赫主线 1,015 个已核验模块** —— 这是"可复用引理库"的实际规模，远超本地快照的 371。

### `Conjectures.Goldbach.*` 模块命名揭示的技术簇（节选）

| 簇 | 代表模块 | 对应方法 |
|---|---|---|
| **主弧 / 弧预算** | `ArcBudgetTransfer`、`ArcCoefficientSum`、`ArcCutoffScale`、`ArcDisjoint`、`ArcDisjointExplicitCutoff`、`ArcMajorFloor`、`ArcMeasurable` | 圆法主弧 |
| **Abel 分部求和** | `AbelEndpoints`、`AbelThetaToPiLi`、`AbelTotalVariation` | θ→π 转换 |
| **例外集** | `AlmostAllExceptionDensity`、`BinaryShiftExceptionUnion` | 例外集密度 |
| **奇偶性检测** | `AlmostPrimeParityDetector` | ⭐ **正面处理奇偶性的模块** |
| **大筛** | `AnalyticLargeSieve` | 解析大筛 |
| **反尖峰权** | `AntispikeOptimalWeight`、`AntispikeSharedCoefficientError` | 反尖峰最优化 |
| **算术级数** | `ApNonunitPower`、`ApNonunitPrime`、`ApPartition`、`ApPowerBoxEnvelope`、`ApPowerBoxScale`、`ApRationalPhase`、`ApRefinement`、`ApUnitsError` | AP 素数分布 |
| **B13 双线性** | `B13BilateralVaughanReduction`、`B13BoundedStepProductSaving`、`B13FarInnerArithmeticCuts`、`B13InnerLowFarDiagonalAndEdgesSaving`、`B13InnerLowFarShortLeftSaving`、`B13InnerLowNearAndEndpointSaving`、`B13NondividingResidueReduction` | **Vaughan 归约 / Type-II 双线性** |
| **Beaumont 纤维** | `BeaumontAlternateNormalShift`、`BeaumontCentralGapDensity`、`BeaumontCentralImbalanceBudget`、`BeaumontCentralLocalPredictionRefute`、`BeaumontCentralPredictionTransfer`、`BeaumontCycleFiber`、`BeaumontDenseExactObstruction`、`BeaumontDenseOpenHit`、`BeaumontMarginalObstruction`、`BeaumontNearHitWindow`、`BeaumontOneSidedHoleCluster`、`BeaumontPerturbedClockGap`、`BeaumontPrimitiveCycle`、`BeaumontQuotientObstruction`、`BeaumontResonanceWindow`、`BeaumontScaledDeletionSurvival` | 纤维/循环结构（16 个模块的完整族） |
| **二元移位** | `BinaryShiftFourierFourth`、`BinaryShiftLargeSpectrum`、`BinaryShiftMissedCenter`、`BinaryShiftOrderTail`、`BinaryShiftShortMixedEnergy`、`BinaryShiftSieveCost`、`BinaryShiftThirteen` | 短偶移窗的四次矩 / 大谱 |
| **体（bulk）** | `BulkBinaryPartition`、`BulkBinaryRecombine`、`BulkClippedDefectCap`、`BulkCountEquivalence`、`BulkDensityOne` | 体分解 |
| **ASGB 固定纤维矩阵** | `AsgbFixedFiberMatrixClassification` | 矩阵分类 |

> 🎯 **索引用法**：这是次目标"发明新工具"的**现成零件库**。任何新提案都应先在此搜索是否已有可复用的
> 已核验模块（社区模块直接+间接依赖合计最多 16 个）。
> 建议下轮生成本地 `assets/verified_modules_index.md`（按簇分组 + 模块名 + SHA-256）。

---

## 3. 其他两条 Zenodo 记录的元数据（均标 `[未验证]`）

### 3.1 秦子泰《An Unconditional Proof of the Strong Goldbach Conjecture 1+1》

| 项 | 值 |
|---|---|
| 记录 | https://zenodo.org/records/24364735 · DOI `10.5281/zenodo.24364735` |
| 日期 | 2026-11-19 · Preprint · CC-BY-4.0 |
| 作者 | 秦, 子泰（ORCID `0009-0004-5467-0074`） |
| 版本 | index 3，**`is_last: false`**（parent recid `23086460`）—— 说明还有更新版本 |
| 统计 | 下载 94（独立 86）· 浏览 246（独立 225） |
| 文件 | `Academic Declaration.pdf`（505,513 B）· `An Unconditional Proof...pdf`（1,275,624 B） |

自述（原文节选）：
> Important news: This paper is being formalized in Lean, with overall progress exceeding 85%. The full
> formalization of the circle method, higher-order PNT, singular series, Laplace–Mellin transform and other
> components has been completed. Lean formalization for Chapters 1–14 of the manuscript is 95% finished,
> while the core minor-arc content of the subsequent Chapters 15–20 stands at 70%. … The lack of
> foundational analytic number theory theorems in the Lean mathlib has delayed the original schedule.

**判定**：🔴 **`[未验证]`**。Zenodo 是自出版平台；无同行评审；无独立验证报告；
核心劣弧内容（最关键的部分）自述仅 70%；`is_last: false` 意味着版本仍在变动。
**唯一可提取的价值**：其"Lean mathlib 缺少解析数论基础定理"的自述，
与本库 §5 的 Mathlib 缺口分析可相互印证。

### 3.2 周思成《Position-Preserving Zero-Packet Optimization for the Binary Goldbach Exceptional Set》

| 项 | 值 |
|---|---|
| 记录 | DOI `10.5281/zenodo.22049141` · 2026-08-21 · Preprint · CC-BY-4.0 |
| 作者 | Zhou, Sicheng（MIT） |
| 版本 | index 0，**`is_last: false`**（parent `22049140`） |
| 统计 | 下载 41（独立 39）· 浏览 155（独立 151） |
| 文件 | `Goldbach_EXCEPTIONAL_SET.pdf`（131,262 B） |

摘要要点（原文）：
> Building on the **Pintz–Zhao zero-packet method**, we introduce a position-preserving refinement in which
> fixed-class density bounds and unrestricted union bounds are imposed simultaneously on the same zero
> measures. The resulting feasible region retains cross-class concentration information lost under separate
> cap-and-mass projections. We prove an exact projection theorem, derive union cuts, and formulate an
> interval-safe finite relaxation admitting exact rational certification. At A = 263/80, the resulting packet
> inequalities hold uniformly, with the narrowest fixed non-Siegel branch bounded by 0.9995. Under the
> zero-location and weighted-density inputs of the Pintz–Zhao framework, this yields
> **E(X) ≪_ε X^(183/263+ε)**. The finite optimization is certified by exact rational inequalities.

**判定**：🟠 **方法上值得关注**（"同时施加固定类密度界与无约束并集界"以保留跨类集中信息，
是一个具体的技术创新；且**有限优化用精确有理不等式证书**——与本项目的零浮点证书路线同源），
但**结论条件性依赖 Pintz–Zhao 的零点位置与加权密度输入**，且未经评审。

> 🎯 **对次目标的意义**：`183/263 ≈ 0.6958`。对比 `buchstab-switching` `1+1/` 声称的
> $E(X)\le 3\sqrt{X}(\log X)^3$（即 $\ll X^{1/2}$，但**带显式常数与全范围**，且只在 GRH 下），
> 两者**不是同一类结果**：前者是**无条件指数界但依赖零点输入**，后者是**GRH 下的显式全范围界**。
> **本库不把两者直接比较**——口径不同，比较会误导。
