# Wave 7B：LinnikSixUnconditional (K=6) 四级审计 × goldbach-frontier 29/225 数学骨架逆向还原

> 作业：`job_m78_wave7b_linnik6_and_frontier_29_225_dissect_att_1`（contract_rev = 1）· 执行者：MiniMax-M78 max · 2026-11-30
> 配套脚本（纯标准库）：`research_hub/explorations/scripts/wave7b_{k6_finite_cert,k6_budget,oai_provenance,closure_scan}.py`
> 原始输出：`research_hub/experiments/wave7b/`（`k6_finite_cert.out`、`k6_budget.out`、`oai_provenance*.out`、`gp47a698f_linnik6_closure.json`、`frontier_notes/`）
> 预览：`out/previews/wave7b_scorecard.png`
> 死路登记：`DEAD_ENDS_AND_EXPLORATIONS.md` §18（7B-E1 … 7B-N4）；巡检汇总：`NEWS_WATCH.md` 末尾「Wave 7B」节
> 审计对象（**全程只读**）：`CGandGameEngineLearner/goldbach-proofs@47a698f0be`（独立临时目录 shallow clone，未触碰 `D:/hajimi/goldbach-work`）与 Wave 6C 留存的 `goldbach-frontier@5d25f215` 克隆。

---

## 0. 一页结论

| 目标 | 本轮结论 | 层级 |
|---|---|---|
| ① `goldbach-proofs@47a698f`（07:17 合入）`Conjectures.Goldbach.LinnikSixUnconditional`：声称无条件 Linnik–Goldbach K=6 | **L1 通过**（命题 = Li–Liu arXiv:2610.15784 定理 1.1 的定性结论「每个充分大偶数 = p+q+六个正 2 幂」，无范围限制、无偷换；是论文「In particular」加权计数结论的严格弱化推论）· **L2 通过**（本机 Lean 4.36.0 + 同一 Mathlib pin：**完整 16 模块闭包 232,073 行构建成功，18,281 jobs / 0 error / 0 sorry / 44 分 37 秒**；`#print axioms Conjectures.Goldbach.LinnikSixUnconditional = [propext, Classical.choice, Quot.sound]`，cut、计数定理、预算引理、`trustedPSD235`、对偶测试界同样仅标准三公理）· **L3 通过（源码级 + 数值级）**（闭包 **0 禁用构造**、外部依赖只有 Mathlib、**无 `FrontierNoSiegelZero`、无未审计 GRH 公理**；`openai/math` 改编段 **2,703 行代码 100% 能在上游逐行找到**；有限证书层 **7 项独立重算全过**；收尾预算精确有理复核通过，余量 6.7×10⁻⁵）· **L4 未执行** | 🟢 **内核已接受**；剩余风险只在「数学内容是否被弱化」（§2.8 R2） |
| ② `goldbach-frontier@5d25f215` 的 29/225 与 K=4 数学骨架 | **29/225 = `|E(X)| ≪_θ X^θ`（θ > 29/225 ≈ 0.1289）确认**；骨架 = **带标记除数的有符号双槽筛权 + 有限证书（指数向量单纯形上的「逐点 ≤ 0 / 均值 > 0」）+ 大谱上的 Type-I² 幂节省**，GRH 只在最底层提供 `Re ρ = 1/2` 与 `|L'/L| ≪ log`。**突破 X^{1/2} 的杠杆是算术的（筛权符号），不是解析的**（解析侧只需要「存在某个 δ>0」）。**红队**：29/225 是**写死的输入**（`theta := 29/225`、`exponent := 29/225`），Lean 抬升只对 `t ∈ (1/8, 1/7)` 有效（**排除** level-3 谱指数 0.12366）；「有限 LP 证书」在 Lean 里只是**单个见证的原值核验**，无对偶、无最优性；29/225 链依赖 **481 个不在仓内**的 `release-lib` 模块（显式公式骨架整段在未抓取代码里）；level-3 指数在 Lean 中**完全不存在** | 🟠 结构清晰、可复述；数学有效性仍未验证 |
| 可吸收技巧 | ① 「逐点 ≤ 0 + 均值 > 0 ⟹ 无大子集」模板（7B-N1）；② 筛权 → 指数向量单纯形上的有限表（7B-N2）；③ 反射 Cauchy–Schwarz 的精确有理记账（7B-N3）；④ 有限证书的「原值核验 + 区间算术包络 + 体积相等 ⟹ 覆盖」（7B-N4） | — |

**一句话**：K=6 是本库迄今审计到的**质量最高的 Linnik–Goldbach 形式化**——外壳零禁用构造、闭包不含任何 Siegel/GRH 假设、有限证书被我方独立重算逐项复现、改编自 `openai/math` 的 2,703 行与上游逐行一致、平台 Lean verdict 为 ACCEPTED，且 **232,073 行闭包已在本机内核完整构建通过（18,281 jobs / 0 error / 0 sorry / 44 分 37 秒 / 仅标准三公理）**；但它**不是论文的逐字形式化**（用了比论文更一般的带共轭项符号多项式），剩余风险只在「数学内容是否被弱化」与 L4。frontier 的 29/225 则第一次被我方**从源码逆向成可读数学**，结论是「杠杆在筛权符号、指数由有限证书买单」，但其关键解析输入（`typeI2Grid`）与 481 个未抓取模块仍是黑盒。

---

## 1. 审计方法与红线

* `goldbach-proofs@47a698f` 用 `git init` + `git fetch --depth 1 <full-sha>`（短 SHA 不能直接 fetch）+ `git -c core.autocrlf=false -c core.longpaths=true checkout -f FETCH_HEAD` 拉到**本作业独立工作区** `work/clones/gp47a698f/`；**未**对 `D:/hajimi/goldbach-work` 做任何写操作（含 fetch）。
* 论文原文：`arXiv:2610.15784v1` HTML（`cache_temp/paper/ll_v1.html` → `ll_v1.txt`，82 KB 纯文本），仅作对照。
* 上游改编源：`openai/math@3344da59` 的 `lean/OAI/NumberTheory/EgyptianFractions/*.lean`（29 个文件，逐个 `raw.githubusercontent` 抓取到 `cache_temp/upstream_oai/files/`）。
* 独立构建：把 `lean/` 拷到短路径 `C:/temp/w7b_lean/lean`，`.lake/packages`（7.1 GB，Mathlib `fc4f59e577fe` 与本仓 pin **完全一致**）从受保护仓**只读拷贝**（未写入、未 `lake update`），`LEAN_NUM_THREADS=4`。
* frontier 侧：只读 Wave 6C 的克隆；结构测绘由一个独立子代理完成，**其关键引用（命题、指数写死位置、证书 `range`、GRH 消费点、`release-lib` 缺失、level-3 无 Lean）已由本轮逐条复核**（见 §3 标注）。

---

## 2. 仓库 ①：`goldbach-proofs@47a698f` — `LinnikSixUnconditional` (K=6)

### 2.1 捕获信息

| 项 | 值 |
|---|---|
| commit | `47a698f0beefca6c1e6679635313f3ffb78a4e01`（2026-11-29T23:17:06Z = 本地 11-30 07:17） |
| commit 内容 | **只新增 1 个文件、9 行**：`lean/Conjectures/Goldbach/LinnikSixUnconditional.lean` |
| 提交信息 | `Verify L-goldbach-linnik-six-unconditional … Task desk run: 1795992984199577 · Contributor: @hansontang` |
| 平台 CI | check-run **「Goldbach CI / formal Lean verdict」= success**（`Lean verdict for L-goldbach-linnik-six-unconditional: ACCEPTED. Task desk run 1795992984199577.`） |
| 底层 cut | `Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34`（**32,256 行**，commit `751cb05d90`，verdict ACCEPTED，desk run 1795987159062973） |
| 工具链 | `lean/lean-toolchain` = `leanprover/lean4:v4.36.0`；Mathlib pin `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`（= 本机 `goldbach-work` 的 pin） |
| 研究台登记 | `research/problems/goldbach/routes/minor-truncation/tasks/L-goldbach-linnik-six-unconditional.json`：`role: target`、`challenge_only: true`、`source: arxiv.org/html/2610.15784v1#S1`；`research/gaps.json:20852` 同 |

**9 行包装的全部内容**（`LinnikSixUnconditional.lean:1-9`）：

```lean
import Mathlib
import Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34
theorem Conjectures.Goldbach.LinnikSixUnconditional :
    (∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N → ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧
      ∃ a : Fin 6 → ℕ, N = p + q + ∑ i : Fin 6, 2 ^ (a i + 1)) := by
  obtain ⟨N₀, hN₀⟩ := Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34
  refine ⟨N₀, fun N hN hEven => ?_⟩
  obtain ⟨p, q, a, hp, hq, hEq⟩ := hN₀ N hN hEven
  exact ⟨p, q, hp, hq, a, hEq⟩
```

即：**K=6 的全部数学内容在 `Task20c84ec9385d1d3d93b0cb34`（32,256 行）及其 15 个依赖里**，包装文件只做存在性到「六个正 2 幂」的转写。

### 2.2 L1：陈述保真 —— 通过（且是论文结论的严格弱化）

**Lean 侧**（`Task20c84…lean:32236-32256` + 包装）：`∃ N₀, ∀ N ≥ N₀, Even N → ∃ p q, Prime p ∧ Prime q ∧ ∃ a : Fin 6 → ℕ, N = p + q + Σ_{i<6} 2^(a i + 1)`。指数 `a i + 1 ≥ 1`，故六个幂都 **≥ 2**（不允许 `2^0 = 1`）。

**论文侧**（arXiv:2610.15784v1，Li Huixi & Liu Zhixin，2026-10-11 提交；标题 *6 powers of 2 in the Linnik–Goldbach problem*）：

* 摘要：「We prove that **6 powers of 2 suffice unconditionally** and that 5 suffice under the GRH」。
* 定理 1.1：「Every sufficiently large even integer is the sum of two primes and **at most 6** powers of 2. In particular, … every even `N ≥ N₀` satisfies `r''₆(N) ≥ (1/1000)·N·L⁶`」，其中 `L = ⌊log₂N − √log₂N⌋`，`r''₆` 计数 `N = p₁+p₂+2^{ν₁}+⋯+2^{ν₆}`，`N₁ = N^{1−κ} < p₁,p₂ ≤ N`，`1 ≤ ν_i ≤ L`，权 `(log p₁)(log p₂)`。

**对照结论**：

1. Lean 命题 = 论文「In particular」计数结论（`r''₆(N) > 0`，恰好六个 `ν_i ≥ 1` 的幂）的直接推论，去掉了 `N₁ < p ≤ N`、`ν_i ≤ L`、加权与「at most 6」的上界形式 ⟹ **无偷换、方向正确、严格弱化**。
2. 「at most 6」与「exactly 6 positive powers」在 `Σ2^{ν_i} < 12` 时**不等价**（无法把 `2` 拆成两个正幂），但论文的计数形式本身就给出恰好六项，故 Lean 的「恰好六项」形式**不弱于**论文标题句。✅
3. Lean 内部的计数形式（`sixPowerCount`，`:32217`）：`∃ c>0, ∃ T, ∀ N ≥ T, Even N → c·N/(log N)² ≤ #{ (p,a) : p ≤ N, a : Fin 6 → [0,N], Prime p ∧ Prime (N − (p + Σ 2^{a_i+1})) }`——**无序、无权、指数无上界**（`N` 而非 `L`），比论文的 `r''₆` 弱（论文 `L⁶ ≍ (log N)⁶`，Lean 只留 `N/log²N`）。计数桥 `card_lower_of_weighted_subsum`（`:13729-13760`）用 `logWeight ≤ (log N)²` 把加权下界换成基数下界，逻辑正确。
4. 「无假设」的含义：**命题本身零假设**（无 `GRH`、无「无 Siegel 零点」），这一点在闭包层面得到确认（§2.4）。

### 2.3 L3：导入闭包与禁用构造（源码级）

`work/scripts/wave7b_closure_scan.py`（去注释/去字符串后匹配 `sorry|admit|axiom|native_decide|unsafe|opaque|extern|implemented_by|ofReduceBool|skipKernelTC|partial|sorryAx|trustCompiler|csimp`）：

| 项 | 值 |
|---|---|
| 根模块 | `Conjectures.Goldbach.LinnikSixUnconditional` |
| 闭包 | **16 个模块 / 232,073 行（去注释后）** |
| 禁用构造 | **0**（12 类全部 0 命中；`axiom` 声明 0、`sorry` 0、`native_decide` 0） |
| 外部依赖 | **只有 Mathlib**（198 个 Mathlib 模块；无 Batteries/第三方/自研 GRH 库） |
| 缺失 import | 仅 Mathlib（未解析即外部） |

闭包 16 模块与角色（行数为去注释后）：

| 行数 | 模块 | 角色（本轮读到的内容） |
|---:|---|---|
| 50,188 | `Goldbach.BinaryShiftThirteen` | **大弧**：素数指数和的主弧逼近 `azE`（`:13954`）：`‖S(n,a/q+β) − (μ(q)/φ(q))·K₁(n,β)‖ ≤ log q + φ(q)·e·(1+2πn|β|)`，其中 `e` 是「素数在算术级数中的 Chebyshev 误差」；并提供 `Binary13.Products.dO / Goldbach.eW.jO`（即 C₀ 与 Romanov 级数 R₀） |
| 45,328 | `Goldbach.RoughFifthMass` | **粗糙质量**：`#{p ∈ (N/3,2N/3) : N−p 的最小素因子⁵ > N} ≫ N/(log N)²`（固定筛下界） |
| 45,244 | `Goldbach.DyadicCellShortPrimeFloor` | **短区间素数下界**：`n = 2^k, H = n^{3/4}`，`Σ_{t<H} Λ(x+t) ≥ H/2`（`x ∈ [n/3,2n/3]`），来自零点密度/零点自由区 |
| 32,220 | `Cuts.Task20c84ec9385d1d3d93b0cb34` | **主任务**：反射 Cauchy–Schwarz + 有限 Gram/LP 证书 + 计数桥 |
| 22,734 | `Cuts.Task683c4164bdae18eeca65d66e` | **次弧带状 L² 界**：大值集上 `∫ 1_{|S|²∈[x₁₄/2,4x₁₄]} ≤ N/(1.6×10⁶(1+log N)²)`（`PacketLongPrimeMixedClosure.eventual_mixed_skirt_band`） |
| 10,731 | `Goldbach.EstermannAlmostAllPolylog` | **Estermann 定理**：哥德巴赫例外集 `≤ X(log X)^{−A}`（∀A）且密度 → 0 |
| 10,004 | `Goldbach.B13BilateralVaughanReduction` | **归约引理（iff）**：深弧 `Jdeep` 小 ⟺ 双边 Vaughan 残差小 |
| 6,487 | `Goldbach.DeepThreeQuartersExceptionalZeroCriterion` | **深弧 3/4 判据**：`deep_canonical_three_quarters`（`‖S + R‖ ≤ n^{3/4+η}`，无条件）+ `deep_iff_exceptional_cancellation`（`S ≤ n^{3/4+η} ⟺ R ≤ n^{3/4+η}`，`:6507`） |
| 4,098 | `Goldbach.SharpSingularSeriesRatios` | **带扭奇异级数的精确比值 + 例外零点地板**（见 §2.4） |
| 3,421 | `Goldbach.UnconditionalMinorFiveSixths` | **Vinogradov–Vaughan 次弧界** `S(α) ≪ n^{5/6+ε}`（改编自 `openai/math`） |
| 766 | `Goldbach.BinaryShiftOrderTail` | Mertens/素数倒数和尾项工具 |
| 267 | `Cuts.Taskbeec5f5a5c694c24f6b05670` | **一阶矩**：Li–Liu §2 (8)–(13) 的无条件一阶矩输入（用 Mathlib PNT） |
| 255 | `Cuts.Taskc47543a5f4a9f338db5e8f4e` | 二进余弦和的四分之一尾界 `∫ 1_{N/2 < Σcos(2π2^{ν+1}t)} ≤ 2(21/25)^N`（原证明署名 `Li2O0577`） |
| 216 | `Goldbach.PacketMangoldtUniformSpectralError` | `‖S_Λ − S_{high}‖ ≤ 4√n log n`（`k³ > n` 的高素数幂剥离） |
| 208 | `Goldbach.ContinuousParseval` | 连续 Parseval 恒等式 |
| 10 | `Goldbach.LinnikSixUnconditional` | 包装 |

### 2.4 关键风险点核查：GRH / Siegel / openai-math

**(a) GRH**：闭包内 `GRH` 只出现 **4 次**，全部在 `DeepThreeQuartersExceptionalZeroCriterion.lean`（`:791` `abbrev GRH := ∀ q χ s, 0 < Re s → Re s < 1 → L(χ,s) = 0 → Re s = 1/2`；`:809` `regularizedL_zero_line … (hGRH : GRH)`；`:841` `uniform_dirichlet_zero_slice (hGRH : GRH)`；`:858` 内部调用）。**这两条 GRH-条件定理在闭包内没有任何其它模块引用**（`SharpSingularSeriesRatios`、`BinaryShiftThirteen`、`Task683c`、`Task20c84` 均 0 命中），且 GRH 在 Lean 里是**假设**而非公理 ⟹ **K=6 的最终定理不依赖 GRH**（结构性确认，非概率性）。

**(b) Siegel 零点**：`FrontierNoSiegelZero`（Wave 7A 审计的 8,963 行模块）**不在闭包内**；闭包内无任何 `Siegel` 标识符。例外零点的处理走的是**经典「例外零点反而帮忙」路线**，且被显式形式化在 `SharpSingularSeriesRatios.lean:4181-4228`：对每个本原二次特征 `χ mod r`（`r ∤ 30`），
`2‖S(χ,1,m)‖ + ‖S(χ,χ,m)‖ ≤ (3/5)‖O(m)‖`，且对 `1−1/128 ≤ Re z ≤ 1` 有**地板** `(29/80)‖O m‖·m − ‖err‖ ≤ Re(F(χ,z,m)+err)`（`F` 含 Γ-比与 `m^{z+w−1}`，即例外零点 `z` 的贡献项）以及**例外计数界** `#{m ≤ N 偶 : Re(F+err) < m/4} ≤ N/(r/(r,6))`。这正是 Pintz 式「例外零点 ⇒ 奇异级数项变大」的写法；其余常数 `√5/3`（最优常数）、`3‖S(χ,ψ)‖ ≤ ‖O‖`（逆对）、`(p−2)‖S(χ,1)‖ = ‖O‖`（素数级极值）也都在同一命题里。

**(c) `openai/math` 改编**（`UnconditionalMinorFiveSixths.lean`，3,421 行）：模块头自述改编自 `openai/math@3344da59991ed94f9ba711217b29c1d760badfa6` 的 `lean/OAI/NumberTheory/EgyptianFractions`（Problem 337 = Erdős–Straus 的解析机器）。逐段比对（`wave7b_oai_provenance.py`）：

| 项 | 值 |
|---|---|
| `-- Upstream module` 段数 | **29** |
| 逐行完全一致的段 | **10**（`VaughanDyadic`、`VaughanEstimate`、`RationalPhaseHyperbola`、`VaughanOptimized`、`VaughanTypeINormalized` 等） |
| 代码行（去文档串/注释/import 后） | 上游 3,592 行 → 本仓 **2,703 行** |
| **本仓中在上游找不到逐字对应的代码行** | **0 / 2,703（0.00%）** |
| 差异性质 | 纯**声明级子集选择**（上游 1,462 行未搬运）+ 少量文档串措辞与标识符改名（例：`prefix` → `initial sum`） |

即：改编是**忠实的声明选择**，没有夹带公理、没有改写定理陈述。关键定理 `vonMangoldt_sum_bound`（`‖Σ_{k≤N} Λ(k)e(θk)‖ ≤ 200·H⁴·approximationEnvelope(N,q)`，`|θ − a/q| ≤ 1/q²`、`q ≤ N`、`2 ≤ N^{2/5}`）**逐字一致**；本仓新增的只有 `frontierSourceFiveSixths`（把 `Λ` 换成素数权并用 `Q(n)=n^{1/3}`、`H(n)=256·Q·(log₂(n+2))²` 的主弧补集给出 `n^{5/6+ε}`）与 `mangoldt_pointwise_bridge`（`ψ−θ ≤ 2√n log n`）。这与 Wave 6B/7A 关注的 `openai/math` **Siegel 零点**部分是**不同的上游子树**（`OAI/NumberTheory/EgyptianFractions` vs `FrontierNoSiegelZero` 所用的 Landau–Siegel 手稿），本模块不涉及零点。

**(d) 注释里提到的 `GrhGoldbachExceptionDensity`**：`Task20c84` 头注释写「The rational Fourier sum lemmas come from GrhGoldbachExceptionDensity」。该模块（6,569 行，只 `import Mathlib`，`GRH` 仅作 7 处假设）**不在闭包内**——被搬进 `Task20c84` 的只是它的**初等 Ramanujan 和恒等式**（`complete_rational_sum`、`squarefree_ramanujan_sum`、`coprime_ramanujan_eq_moebius`，`:20-200`），不含任何 GRH 依赖。

### 2.5 有限证书层：独立重算（C1–C7 全过）

主任务的「有限部分」是一个**有限 Gram + ℓ¹ 约束的对偶测试**。本轮**不读 Lean 证明体**，直接从数学定义重算（`wave7b_k6_finite_cert.py`，纯标准库，双精度复数；Lean 定义行号见脚本头）：

* `periodAverage(q,a) = (1/ord_q(2))·Σ_{k<ord} e(a·2^{k+1}/q)`（`:12278/:12294`），`oddOrbitLimit` 即 `z_q(a)`；
* `modulusBinaryGram q = Σ_{(a,q)=1} |z_q(a)|²/φ(q)²`（= 论文 `A₁₁(q)`），`modulusCubicGram q = Σ |cubic z_q(a)|²/φ(q)²`（`:22783/:22786`）；
* `cubic z = 1.5621z³ − 0.3878z² − 0.1355z − 0.0388·z̄`（`:14408`），`residual z = ‖cubic z‖² − (47/200)‖z‖²`；
* `dualModuli = {3,5,7,15,31}`，`dualIndex (q,a) = (3255/q)·a ∈ ZMod 3255`（`3255 = 3·5·7·31`，`ord_{3255}(2) = 60`），`dualCoefficient k = (c_{3255}(k)/φ(3255))·cubic(Z_{3255}(k))`（支撑集 50 个点 + 原点）；
* `testSignalEnergy A s = (Σ_r testSignal A s r)²` 的**平方和**形式 `(Σ_r (Re(spec A r + spec A (s−r)))²)/(2M)`（`:21236/:27860`）。

| # | 检查 | 结果 |
|---|---|---|
| C1 | 论文 Table 3 的 `A₁₁,A₂₂,A₃₃(q)`（q=3,5,7,15,31） | **PASS**，最大误差 5.6×10⁻¹⁷（`1/8,1/32,1/128` 等逐个吻合） |
| C2 | 论文 `v^T A_* v = 54590609909/2799360000000`（`v=(−1/16,−1/4,1)`） | **PASS**，我方 0.019501103791223724 vs 论文 0.019501103791223707（`< 1/50` ✅） |
| C3 | `Σ_{q∈K} modulusBinaryGram q ≥ 265661292999/10¹²`（K = `certificateModuli`，从 Lean 源解析出 **77 个不同模数**，最大 771） | **PASS**：0.265661293026954959 ≥ 0.265661292999（余量 +2.8×10⁻¹¹ = 十进制截断差） |
| C4 | `Σ_{q∈K\D} modulusCubicGram q ≤ 2407966216/10¹²` | **PASS**：0.002407966173161597 ≤ 0.002407966216（余量 +4.3×10⁻¹¹） |
| C5 | `A(0)=1`、`A(−k)=conj A(k)` | **PASS**（`max|Δ| = 1.6×10⁻¹⁶`） |
| C6 | `Σ_{k≠0} |A k| ≤ 1`（`dualCoefficient_l1_bound`） | **PASS**：0.868583663824973（余量 **+0.131**） |
| C7 | `∀ s ∈ ZMod 3255: 2 + Σ_{q∈D} modulusCubicGram q − 17248/10⁶ ≤ testSignalEnergy A s` | **PASS**：`min_s = 2.022699074760004`（s=1912）≥ 目标 2.022698228438（余量 **+8.46×10⁻⁷**；常数 0.017248 正是真值 0.0172471538 的上取整） |

另：行公式交叉核对 `|A(dualIndex(q,a))| = |cubic z_q(a)|/φ(q)` 误差 1.1×10⁻¹⁶。**结论：有限证书层（77 个模数的 Gram 和 + ZMod 3255 上的对偶测试）是我方独立重算可复现的精确结果，不是「参数错误」。**

### 2.6 收尾数值预算：精确有理复核

Lean 的收尾引理 `normalized_gap_tight`（`Task20c84…lean:29845-29862`）：

```
hB11 : B11 ≤ 5147/4000 ;  hMajor : 1431/10000 ≤ majorDiag ;  hFull : fullDiag ≤ 17331/50000 ;  hError : error ≤ 1/20000
hBound : energy − test ≤ −2 − 265661292999/1e12 + 2407966216/1e12 + 17248/1e6
         + ((1355/1e4)² + (388/1e4)² − 47/200)·majorDiag + (47/200)·fullDiag
         + (1 + (47/200)(1001/250 − 1))·B11 + error
⊢ 1/10000 ≤ test − energy
```

我方在可行盒上**最大化右端**（精确有理）：系数 `c_major = −21513431/10⁸ < 0`（取下界）、`c_full = 47/200`、`c_B11 = 85297/50000`，

> 最坏右端 = **`−20881443/125000000000 = −0.000167051544`**，故 `test − energy ≥ 0.000167051544 > 1/10000` ✅（**精确余量 6.705×10⁻⁵**）。

代入 §2.5 独立重算的真值（去掉十进制截断）后右端为 −0.000167051614793（多出 7.1×10⁻¹¹ 余量）。

**与论文对照**（`wave7b_k6_budget.py` (C) 段）：论文 (58)/(62) 用 `a=1/4, b=1/16, v^TAv < 13/500, H < 2/15, C₀R₀ < 1.279, C₁ = 6.7814, log2 < 0.694`：

* `LHS = 0.46019978 < (1−a−b)² = 121/256 = 0.47265625` ✅；
* `4·121/256 − 2·(121/256 + 15/32) = 1/128`（与论文一致），`> 1/1000` ✅。

**重要差异（我方发现）**：Lean 的符号多项式**不是**论文的 `F(z) = z³ − az² − bz`。Lean 用
`cubic z = 1.5621z³ − 0.3878z² − 0.1355z − 0.0388·conj z`（归一化后 `z³ − 0.2483z² − 0.08675z − 0.02484·z̄`），
即**多了一个共轭项**（对应带符号计数 `r_{1,1}(n) = Σ_{n = p − 2^μ} log p`）并额外减去 `(47/200)|z|²` 的对角项；论文 §6 只用 `a=1/4, b=1/16` 的两参数族 `Q(z) = z² − az − b`。所以：

* Lean 形式化的是论文**方法框架的更一般变体**（三参数 + 共轭项 + 对角扣除），有限证书在这更大的族上优化；
* 常数也略有放宽：论文 `C₀R₀ < 1.279`，Lean 用 `B11 ≤ 5147/4000 = 1.28675`（更弱、更易证）。
* 这**不构成保真问题**（Lean 命题仍是论文结论的弱化推论），但意味着「Lean 复现了 Li–Liu 论文」的说法**不准确**：应表述为「Lean 给出了一个与 Li–Liu 同架构、但符号函数更一般、并用有限证书重新优化常数的独立证明」。

### 2.7 L2：第三方构建（本机）

* 项目骨架在 `lean/`（根目录**没有** lakefile/lean-toolchain——本仓不是独立 Lean 工程，必须进 `lean/` 构建）。
* **叶子模块（本机 Lean 4.36.0 + 同 pin Mathlib）**：`lake build` 成功（18,251–18,257 jobs，含 Mathlib 缓存复用）：

| 模块 | 行数 | 构建 | `#print axioms` |
|---|---:|---|---|
| `Cuts.Taskbeec5f5a5c694c24f6b05670` | 267 | ✅ 62 s | `[propext, Classical.choice, Quot.sound]` |
| `Cuts.Taskc47543a5f4a9f338db5e8f4e` | 216 | ✅ | 同上 |
| `Goldbach.ContinuousParseval` | 163 | ✅ | 同上 |
| `Goldbach.PacketMangoldtUniformSpectralError` | 208 | ✅ | 同上 |
| `Goldbach.UnconditionalMinorFiveSixths` | 3,421 | ✅ 37 s | 同上 |

* **完整闭包**（`lake build Conjectures.Goldbach.LinnikSixUnconditional`，16 模块 / 232,073 行）：**见 §2.7.1**。

#### 2.7.1 完整闭包构建结果 —— **通过（L2 ✅）**

`cd C:/temp/w7b_lean/lean && LEAN_NUM_THREADS=4 lake build Conjectures.Goldbach.LinnikSixUnconditional`
（工程骨架 = 本仓 `lean/` 原样拷贝；`.lake/packages` 7.1 GB 从受保护仓**只读拷贝**，Mathlib `fc4f59e577fe` 与本仓 pin 一致）

| 项 | 结果 |
|---|---|
| 退出码 | **0**，`Build completed successfully (18281 jobs)` |
| 墙钟 | 2026-11-30 **07:47:28 → 08:32:05（44 分 37 秒）**；峰值常驻内存约 4.2 GB（单 `lean` 进程） |
| error / sorry | **0 / 0** |
| warning | 2,180 条，**全部是 linter/弃用提示**（`<;>` 可换 `;` 241+241、`ite_eq_left/right` 406、unused simp arg 115、never executed tactic 98 …），无任何 `sorry`/`axiom`/`unsafe` 提示 |
| 逐模块耗时 | `DyadicCellShortPrimeFloor` 264 s · `DeepThreeQuartersExceptionalZeroCriterion` 120 s · `EstermannAlmostAllPolylog` 413 s · `B13BilateralVaughanReduction` 413 s · `RoughFifthMass` 414 s · `SharpSingularSeriesRatios` 59 s · `BinaryShiftThirteen` 555 s · `Task683c4164bdae18eeca65d66e` 389 s · **`Task20c84ec9385d1d3d93b0cb34` 1,257 s**（3,848 处 `decide +kernel`）· `LinnikSixUnconditional` 47 s |
| 产物 | `Conjectures/Goldbach` 12 个 `.olean` + `Conjectures/Cuts` 4 个 `.olean`（闭包 16 模块全部落地） |

**`#print axioms`（我方机器、我方工具链）**：

```
'Conjectures.Goldbach.LinnikSixUnconditional'          depends on axioms: [propext, Classical.choice, Quot.sound]
'Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34'         depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachLiLiuFourier.six_power_count_of_tight_budgets' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachLiLiuMixedBudget.normalized_gap_tight'         depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachLiLiuTriplePSD.trustedPSD235'                  depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachLiLiuDiscreteTest.dualCoefficient_testEnergy_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

⟹ **L2 通过**：K=6 的 232,073 行闭包在本机从源码构建成功、内核接受、**仅标准三公理**。这把 Wave 6C 留下的「未构建」缺口在 `goldbach-proofs` 这一侧**关闭**了（frontier 侧仍未构建）。

**仍然成立的边界**：L2 只证明「Lean 接受了这个证明」，不证明「这个证明的数学内容正确」——`decide +kernel` 的有限证书、`norm_num`/`linarith` 的每一步、以及 232k 行中是否存在**被弱化的中间陈述**（§2.8 R2）仍需人工/第二内核复核。

### 2.8 风险清单（按严重度）

| # | 风险 | 状态 |
|---|---|---|
| R1 | **证明体本身**：232k 行；重负载集中在 `Task20c84`（32,256 行内含 **3,848 处 `decide +kernel`**、23 处 `maxHeartbeats 0`、159 处 `maxRecDepth`），其余大模块只有 `maxRecDepth`（`BinaryShiftThirteen` 980 处、`DyadicCellShortPrimeFloor` 907 处）。`trustedPSD235` 是一棵约 6 万结点的 `joinBoxes` 树（`:11395`）。本轮只做了源码级 + 数值级核验 | ✅ **L2 已通过**（本机 44 分 37 秒构建成功 + 仅标准三公理）；剩余是数学内容复核（§2.8 R2）与 L4 |
| R2 | **次弧深弧的例外零点处理**：`deep_iff_exceptional_cancellation` 是 iff——「裸素数和的 3/4 界」等价于「零点修正项 R 小」，而 `deep_canonical_three_quarters` 给出的是**无条件**的 `‖S + R‖ ≤ n^{3/4+η}`（R 是零点修正，按构造抵消可能存在的例外零点项）。下游 `Task683c` 确实**带着 R 一起估计**：`mangoldtDiscrepancy = S_Λ − fullPole + correctionAtNumerator`（`:1087`）、`prefixErrorAtResidue = Σ primeError + canonicalCorrection`（`:548`）、`canonicalCorrection_eq_three`（`:15565`，按 `near/far/high` 高度分片）、`correction_energy_le_parts`（`:15586`，masked energy ≤ 3×三分片）、`mixedResidual_of_corrections`（`:15827`）；零点侧用 `near_line_residues`/`high_edge_residues`（判据模块 `:6147/:6219`，基于 `unconditional_right_slice_count` 的局部零点计数，**无 GRH**）。因此 R 的归宿应是「大弧侧经带扭奇异级数地板吸收」（§2.4b）而非假设 R 小——但这条链需要逐行读 `Task683c`（22.7k 行）才能确认，本轮**未完成** | 🟠 结构性无假设，但数学论证需人工复核（最高优先） |
| R3 | **名称 `trustedPSD235`**：名字里的 "trusted" 只是命名；它是一条 `theorem … := certifyRoot p0 (by decide +kernel)`（`:11395`），**不是**公理（闭包 0 axiom）。但它是「4 维盒上的 PSD 断言」，其 `BoxClaim` 的语义（`Stationary`/`parityPoints`/`BoxGoal`）本轮未展开 | 🟡 命名误导，实质是内核判定 |
| R4 | **`Task683c` 的最终定理形状**：其陈述是一个带 `let` 的存在性界（`eventual_mixed_skirt_band`），证明体只有 3 行 `obtain … refine … exact hN …`——即**把全部内容推给同文件的 `PacketLongPrimeMixedClosure`**。同文件另有 `Conjectures.Cuts.Task9d7ebeec1c1fcebc900d68f7`（一个**不同**的冻结命题）。多份「Cut」共用一个 22.7k 行文件，审计时须按各自 statement 追 | 🟡 结构复杂但可追 |
| R5 | **`RhLinnikEighteenAllRange` / `LinnikTwelve*` 等同族模块**不在闭包内（K=12 链与 K=6 链独立） | ⚪ |
| R6 | 平台 verdict 的**信任链**：check-run 由 `authoritative.yml` 在锁定环境跑 `checklemma`；我方未复跑该 checker | 🟡 |

### 2.9 可吸收技巧（对 Track A / 工具箱）

1. **反射 Cauchy–Schwarz 的精确有理记账**（`Task20c84…lean:13764-13810`）：`2(Σg)² ≤ K(Σg² + Σ g·g_rev)`，配合 `reflected_weight_lower`（`max(signed,0) ≤ weight` ⟹ `2·mass²/K − energy ≤ Σ weight·weight_rev`）——把「带符号函数的一阶矩 + 二阶矩」直接转成「偶数 N 的六幂表示数」。**这是把 1+1 换成 1+K 的标准杠杆，我方 Track A 的切换筛可直接借用该记账格式**。
2. **有限证书 = 「对偶测试函数 + ℓ¹ 约束」**：在 `ZMod M` 上取 `A(0)=1, Σ_{k≠0}|A_k| ≤ 1`，用 `testSignalEnergy A s ≥ 2 + Σ_D V(q) − ε`（∀s）把无限和的 Gram 估计压成有限 Fourier 测试。**可迁移到任何「有限个模数 + 尾部 Gram 界」的场景**（例如我方 B13 的有限模数表）。
3. **「带扭奇异级数 + 例外零点地板」的形式化模板**（`SharpSingularSeriesRatios`）：把「无 Siegel 零点」替换为「例外零点使 `F(χ,z,m)` 有正地板 + 例外计数界」，是绕开 Siegel 障碍的**可复用范式**（与 6C-E3 / 7A-E6 的障碍库互补）。
4. **改编上游的纪律**：`openai/math` 段用 `-- Upstream module …` 标注 + `namespace OAI.Problem337.*` 保留，**2,703 行零偏差**——这是本库见过的最干净的第三方改编（对比 Wave 7A 的 `FrontierNoSiegelZero` 适配）。

---

## 3. 仓库 ②：`goldbach-frontier@5d25f215` — 29/225 数学骨架逆向还原

> 结构测绘由独立子代理完成（`work/frontier_notes/frontier_map.md`，7,342 词，逐条 `file:line`）；本轮**逐条复核**了下列标注 ✅ 的引用。行号均相对该仓 `lean/`。

### 3.1 精确陈述（✅ 复核）

```lean
-- lean/Goldbach/Unconditional/DoubleSieve.lean:153-156
theorem goldbach_unconditional_classical_twenty_nine_225ths :
    ∀ θ : ℝ, (29 / 225 : ℝ) < θ →
      ∃ C : ℝ, 0 < C ∧ ∀ X : ℕ, 1 ≤ X → ((classicalFailures X).card : ℝ) ≤ C * (X : ℝ) ^ θ :=
  Goldbach.goldbach_exceptional_classical_29_225 LFunction_eq_zero_re
```

* `sumFailures X`（`Defs.lean:118`）= `Icc X (2X)` 中的偶数且非两素数和；`classicalFailures X`（`ClassicalForm.lean:10`）= `Icc 4 X` 同条件。**教科书定义，无隐藏限制** ✅。
* 依赖阶梯：`ClassicalForm225.lean:7-10` ← `classical_bound_of_dyadic_bound`（几何级数）← `DoubleSieve6Compact225.lean:10-13` ← `goldbach_exceptional_double_sieve6_29_225 DS6.Finite.compact225_certificate`。
* **29/225 确认是 `|E(X)| ≪ X^{29/225+ε}`**（不是 `X^{1−29/225}`）✅。
* level-1 阶梯 `2/15 → 11/84 → 17/131 → 83/641 → 29/225` 是同一条 DS1→DS6 链的被取代阶段（`DoubleSieve.lean:30,59,97,124,153`）。
* **level-2**（`19/150`，`Published/Spectral150.lean:20`）需要 `DS7.PublishedKloostermanBoundWith (1/2)`，与 DS6 链**不可达**（独立链）。
* **level-3**（`6183/50000 ≈ 0.12366`、`64209/500000 = 0.128418`）在 `lean/**/*.lean` 中**没有任何陈述**（词边界 grep 只命中无关分数）✅ ⟹ **level-3 无 Lean 证明**，只有 Python/JSON 证书与 README 文字。

### 3.2 八步逻辑骨架（✅ 复核关键三步）

1. `DoubleSieve6Compare.lean:79-84` `ds6_alternating_comparison`：**链式表**（`D1` 左槽、`D2` 右槽、`D3` 左、`D4` 右交替）的有符号张量值在**每个非 (素数,素数) 类型对**上 `≤ 0`（望远镜 `max 0 (·−D)` + 末端 `peak` 收费）✅。
2. `DoubleSieve6Compare.lean:114-119`（`ds6_certificate_comparison`）特化到 `Witness` ⟹ 每个失败 `n` 上 `Σ_i coef_i·corr_i(n) ≤ 0`。
3. `DoubleSieve6GapModel.lean:111-116` 花掉 `hc.margin.2`（`margin ≤ net`）⟹ `modelLowerBound`，`c = margin/8`。
4. `DoubleSieve6Compare.lean:180-189` ⟹ 整个例外四分区间上的**中心化缺口 `≤ −c·X`**。
5. `DoubleSieve6Compare.lean:226-247` `ds6_mixed_test`：`c·X·|A| ≤ Σ_i |coef_i|·Mixed_i(A)`。
6. `DoubleSieve5Closing.lean:20` `ds5_branch_of`：每个 `Mixed_i(A) = o(X|A|)` ✅（只用到 `Thin`、`Thin E`、`BoxDim`、`Modes`、`WholeOK`）。
7. `DoubleSieve6Closing.lean:24-52` `ds6_no_subset_of`：**不存在**大小 `⌈X^a⌉` 的目标集 ✅（`ε = c/(total+1)` 的严格不等式）。
8. `DoubleSieve6Closing.lean:56-78` + `DoubleSieveClosing.lean:190` `ds_cover_of`（四个四分区间）⟹ `|sumFailures| ≪ X^a`，`a ∈ (29/225, 1/6)`。

**证书 → 指数的桥只有两行**（✅）：`DoubleSieve6.lean:9-11`
`private theorem compact225_cutoff : (DS6.Finite.compact225.exponent : ℝ) = 29/225 := by norm_num`，
然后 `ds6_target_of_certificate ds5_typeI2_grid hcert H θ (by simpa only [compact225_cutoff] using hθ)`。**`DoubleSieve6Analytic*` 里不含 `29`/`225`** ⟹ 29/225 是**输入**（见证的 `exponent` 字段），不是解析输出。

### 3.3 三大部件的真实身份（✅ 复核）

| README 的说法 | 源码里的真身 | 位置 |
|---|---|---|
| 「大谱」 | `spectrum X A level R arc = {α ∈ [0,1) : level·η·|A| ≤ ‖Â_A(α)‖ ∧ R ≤ B X (arc α)}`——**目标集 Fourier 和的大值集 ∩ 弧高度条件** `B = q(1+X|β|)` | `DoubleSieve5Defs.lean:209` |
| 「带标记除数筛」 | `markedPrimes` / `typeIMark` / `splitMark` / `scoreByDivisors`：**标记素数** = `log p/log n < shortLimit ≤ 1/8 + t/4` 的素因子，每个标记素数生成有序的「余因子–余因子」列（`full`/`split`）；`scoreByDivisors` 被证明等于表分 `Table.score` | `DoubleSieve6PiecesColumns.lean:26-48,183-229` |
| 「有限 LP 证书」 | `Certificate w : Prop`（`range: 1/8 < t < 1/7`、网格合法性、表尺度、`terminal`、`margin ≤ net`）+ 闭项 `DoubleSieve6Data225Certificate.lean:133`（**无假设、无 `native_decide`**）。**Lean 里没有 LP、没有对偶、没有最优性**——是对一个离线选定见证的**原值核验** | `DoubleSieve6Defs.lean:225-235` |

`compact225 : Witness`（`DoubleSieve6Data225Tables.lean:136`）：`exponent := 29/225`，`leftGrid = rightGrid = compactGrid`，`tables = ⟨D1, [(D2,D3)], some D4⟩`。覆盖性由**体积相等**推出（`DoubleSieve6ChambersCover.lean:143` `cover_of_volume`），1,153 室 / 9,996 单形由整数 `volumeSumCheck` 核验。

### 3.4 GRH 进入点（✅ 复核）

* 假设就是真 GRH：`lean/vendor/grh-compact/src/Statements.lean:10-12`（全体模数、全体特征、开带），由 `Main.lean:10` `LFunction_eq_zero_re := New.zeros_on_line New.grh` 兑现。
* 消费点在**最底层**：`DoubleSieve5LFunctionAuxLocal.lean:13` `lFunction_ne_zero (H : DirichletLZerosOnLine)`（GRH + `Re s = 1` 无零点 ⟹ `Re s > 1/2` 无零点）、`:58` `zero_re_le_half`、`:65` `regularL_logDeriv_bound`（`1/2+δ ≤ σ ≤ 2` 上 `|L'/L| ≪ log(q(|t|+2))`）；再往上是 `DoubleSieve5PerronAuxBounds.lean:300`、`DoubleSieveDefs.lean:567`、`DoubleSieve6Mean.lean:180` `sharpScore_mean`（筛权均值的算术–连续转移）。
* 一句话：**GRH 只提供 `Re ρ = 1/2`（⟹ 围道离零点距离、`|u^ρ| = √u`）与 `|L'/L|` 的对数界**；`compact225_certificate`、`ds5_typeI2_grid`、`ds6_*` 的组合学部分**无假设**。

### 3.5 关键问题：真在 GRH 下把 X^{1/2} 压到 X^{29/225} 吗？新杠杆是什么？

**是**（29/225 = 0.1289 < 1/2），而且**杠杆是算术的、不是解析的**：

* `Thin`（`DoubleSieve5Defs.lean:63`）只要求 `∃δ > 0`；`ds5_typeI2_circle_of_bounds` 给出 `δ = r/2`、`r = min(a,σ,ρ,1)/2000`；`ds5_branch_of` 只需要「任意幂节省」就得到 `Mixed = o(X|A|)`。**解析侧不提供任何数值指数**。
* **指数完全由有限证书能承受的粗糙截断 `t` 决定**：`Certificate.range` 要求 `1/8 < t < 1/7`，`Params`（`DoubleSieve5Defs.lean:28-36`）要求 `θ < a < 1/6`、`4r ≤ a − θ`、`r ≤ 1/60`，而 `a < 1/6` 是 `retainedSides_of_cutoff`（`DoubleSieve5TypeI2Shell.lean:137-201`）**从盒几何推出**的。
* 机制（`DoubleSieve6GapModel` + `DoubleSieve6Closing`）：把 Λ 权换成**有符号双槽筛权**，它在非 (素数,素数) 对上**逐点 ≤ 0**，但其类型均值（指数向量单纯形上、密度 `∏u_i^{-1}`）**> 0**。若存在 `X^a` 个失败点，则「逐点 ≤ 0」迫使中心化相关 `≤ −c·X`，对假设的目标集 `A` 求和得到 `c·X·|A|`，而大谱上的 Type-I² 界把同一和压到 `o(X|A|)`——矛盾。
* 用 Λ 权（等价于 `t → 0`、无标记除数补偿）正好退化为经典的 `X^{1/2}`；**标记除数列 + 交替双槽补偿买下了从 `t→0` 到 `t = 29/225` 的下降**。
* level-1 链**完全避开 Weil/Kloosterman**（`DoubleSieve5ShortMoment.lean:229` 的初等短分数四阶矩，模数可合、分母区间可含 1，损失 `(1+F⁴/q)`）✅（DS5/DS6 文件里 0 次 `Kloosterman`）。

### 3.6 红队（本轮复核后的定稿）

| # | 发现 | 等级 |
|---|---|---|
| F1 | **指数写死两次**：`DoubleSieve5Defs.lean:20` `def theta : ℝ := 29/225` 与 `DoubleSieve6Data225Tables.lean:136` `exponent := 29/225` ✅。DS6 层对 `w.exponent` 泛型，但 `ds5_*` 全部在 `theta` 上陈述 ⟹ 要形式化 level-3 记录必须**重做 DS5**，不是换个见证就行 | ✅ CONFIRMED |
| F2 | **Lean 抬升只对 `t ∈ (1/8, 1/7)` 有效** ✅（`Certificate.range`、`Pieces.choose_ramp_branches`、`sharpScore_classEstimate`、`sharpScore_mean`、`openType_degree` 均需 `1/8 < t`）。level-3 谱指数 `0.12366 < 1/8 = 0.125` **落在窗口外** ⟹ 现有 Lean 抬升不能原样复用于谱证书 | ✅ CONFIRMED（陈述级） |
| F3 | **481 个 `release-lib` 模块不在仓内** ✅（`lean/vendor/release-lib/` 只有 `MANIFEST.sha256` + `ORIGIN.md`，**0 个 `.lean`**）。`vendor/bridge/GRHCharacterSum.lean:2-3` 导入 `Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.{ChebyshevPsiProgressionRelativeError, ExplicitFormulaDirichletZerosRightHalf}` ✅，DS5 的 `Twist/Local/Perron/Residue/Sides/Zeros` 还导入 7 个同类模块 ⟹ **29/225 论证的显式公式骨架整段在未抓取代码里**，且命名空间（`AbelianVarietyTheory.Proofs`、`IwasawaDecomposition`）与内容无关，审计者无法在本仓读到这些解析输入的陈述。Wave 6C 已核 481 个模块 sha256 全对，但**未审计其内容** | ✅ CONFIRMED（文件级） |
| F4 | **「LP 证书」名不副实**：Lean 里只有原值核验；仓内 `ledger/LEDGER-FAILED-ROUTES.md:514-520`（F-EXP-022）把「精确 LP 对偶障碍」标为 `BARRIER`（"finite duals with no prime mass, semiprime excess ≈1.8–2.1, three-prime deficit ≈1.0–1.3"）——即项目自己认为 `a ≈ 0.10–0.126` 附近有对偶障碍，但**这只是工作笔记，不是 Lean 结论，也未评审** | 🟠 SUSPECTED（README 过度描述） |
| F5 | **承重解析输入是 `DS5Plan.typeI2Grid`**（`DoubleSieve5Defs.lean:234`）：对任意 masked-twist 族、任意 `A ⊆ [X,2X]`（`|A| ≥ X^a`）、任意盒（`b.short ≤ X^{1/8+a/4−σ}`），在大谱上 `gridMean(boxSum) ≤ C·X^{1−δ}`——即**三变量 Type-I² 双线性和在 Parseval 界 `X` 之下的一致幂节省**。树内已证（`DoubleSieve5TypeI2Grid.lean:277`，无假设）✅，但这正是审稿人必须逐行读的地方（`retainedBudget` 五项同时 `≤ X^{1−r}`，`x^{1+90r}/√|A|` 项最微妙） | 🟠 SUSPECTED（高优先） |
| F6 | `Certificate.prime` / `Certificate.peak` 是**死字段**（`hc.prime`/`hc.peak` 全仓 0 命中）；`DS5Plan.smoothTwist` / `lFunctionSubpower` 也是死接口（实际用的是签名更一般的 `ds5_smooth_twist` / `ds5_lfunction_subpower`） | ✅ CONFIRMED（接口噪音，非漏洞） |
| F7 | README 自相矛盾（`:15` "rebuilt in full" vs `:114` "pending"）✅；README:17 的「默认构建 6,675 模块」不是 lake 默认目标（`lakefile.toml:7` `defaultTargets = ["GoldbachChallenge"]`，闭包 128 模块且**无定理**） | ✅ CONFIRMED（Wave 6C 已记） |
| F8 | 证书在默认 Lean 限制下不可核验（`maxRecDepth 20000`、`maxHeartbeats 0`）；`VERIFY.md:25-30` 记录 29/225 证书的**新内核重放未在清理后的树上重跑**（只在开发树上跑过：3 h 16 m / 10 GiB） | ✅ CONFIRMED（无可靠性含义） |
| F9 | 「严格余量」文档 vs 非严格字段：`compactGrid` **恰好压在两条边界上**（`2032/3600 = (1+29/225)/2`，`566/3600 = 1/8 + (29/225)/4`）；未发现需要严格性的下游步骤 | ✅ 文档不一致 / 🟠 后果未证 |
| F10 | vendored GRH 证明本身（`New.grh` ← `OneSidedCriterion` ← `star_inequality`）的数学有效性**本轮未验证**；且 29/225 链与 GRH 证明**不独立**（同源于 `release-lib` 的显式公式库） | 🟠 结构性 |

**已检查且干净**：0 `sorry/axiom/native_decide/unsafe/opaque`；`analyticInputs` 非重言（`DoubleSieve6Analytic.lean:15-49` 从 `ds5_typeI2_grid` + `witness_stage2B` + `choose_ramp_branches` 推出，`c = margin/8 > 0` 来自 `hc.margin.1`）；`ds6_no_subset_of` 的 `ε = c/(total+1)` 是真严格不等式；筛权 `sharpScore` 非空（`log X · f(arithmeticType n)`，平方自由 `t`-粗糙 `n`）；`lean/heavy`（29 GB 模块）**不被 29/225 链依赖**。

### 3.7 可迁移的新数学思想（提炼）

1. **指数向量（「粗糙类型」）归约**：筛权只依赖 `n` 的素因子的相对对数大小向量 `u_i = log p_i / log n`（排序后），于是「优化筛权」从无穷维问题变成**有限表问题**（网格分母 3600，每格一个整数系数）。这是有限证书成为可能的前提。
2. **均值的显式单纯形积分**：`t`-粗糙整数上乘法筛权的均值 = 指数向量单纯形上密度 `∏u_i^{-1}` 的积分，且只出现次数 `≤ ⌈1/t⌉−1`（Dickman 密度的「指数向量图」形式，已连同算术–连续转移与误差项完全形式化）。
3. **交替双槽补偿 + 末端 peak 收费**：把一串表交替作用在两个卷积槽上，每次减法把残差换成 `max 0 (残差 − D)`（保持 `tensor ≤ left·right` 不变量），最后在某一槽付常数 `peak` 杀掉乘积 ⟹ 双线性型在非对角对上恒 `≤ 0`。这是「两侧线性筛交替」的一个干净、抽象、机器检验的版本。
4. **「均值正、逐点非正」作为矛盾引擎**（可复用模板）：任何能**逐点**证明一个符号、又能**平均**证明相反符号的场合，都能免费得到「无大子集」结论。
5. **用一次 `10⁻¹²` 配额支付离散化**：连续 `typeMean` 用 `J`-盒离散化代替，守卫 + 两次标签变更的总代价 `(2A+C)·boundaryMass ≤ allowance`，`J` 由此选定。
6. **结构化大谱 = 大值 ∩ 弧高度条件**，并把谱分解为「宽胞腔」+ 积分高度代价（`DoubleSieve5TypeI2ShellLarge.lean:37-100`）。
7. **初等短分数四阶矩**（合数模数、分母区间可含 1，界 `≪ qF⁴(1+2K/F)⁵(1+F⁴/q)U⁴X^ε`）：让 level-1 完全避开 Weil/Kloosterman。
8. **证书的连续部分用有理区间算术包络**（`Compact225Intervals` + `net_sound` + `massRow_sound`），包络可靠性本身在 Lean 内证明（精确行列式体积 + Grundmann–Möller 求积 + 显式尾界）。
9. **体积相等 ⟹ 逐点覆盖**（`cover_of_volume`）：有限个紧凸块 a.e. 不交、体积和等于总体积 ⟹ 并集**逐点**等于全集，把整数体积检查变成完整覆盖陈述。
10. **`retainedSides_of_cutoff`**： admissible 区域（`a < 1/6` 等）是盒几何的**推论**而非假设。

### 3.8 K=4（简述）

`Unconditional/Companions.lean:368-373` `linnik_four_powers_grh_unconditional`：`∃ N₀, ∀ N ≥ N₀, Even N → ∃ p q ν₁…ν₄, Prime p ∧ Prime q ∧ 1 ≤ ν_i ∧ p+q+2^{ν₁}+⋯+2^{ν₄} = N`，无假设，证明体 = `Goldbach.linnik_four_powers_grh LFunction_eq_zero_re`（GRH 作为定理代入，深度 3：`Linnik4Pairs.lean:81`；核心 `Linnik4Assembly.lean:141` `main_X`）。若成立则**低于所有已知值**（Li–Liu 无条件 6 / GRH 5；Johnston–Trudgian GRH 6）。另注意 README:82 的 `linnik_five_powers_unconditional` 实际是 Li–Liu 的 **GRH-5** 改名，未在 README 标注。

---

## 4. 本轮新增死路 / 伪证明特征（摘要，详见 `DEAD_ENDS_AND_EXPLORATIONS.md` §18）

* **7B-E1**：「`goldbach-proofs@47a698f` 的 K=6 = Li–Liu 论文的逐字形式化」——**不准确**（符号多项式更一般：多一个共轭项 + 对角扣除；常数放宽到 `C₀R₀ ≤ 1.28675`）。但**命题保真、闭包无条件**，风险不在陈述而在 232k 行证明体。
* **7B-E2**：「frontier 的 29/225 来自新的解析大值定理」——**不成立**：解析侧只需 `∃δ>0`，指数由有限证书的粗糙截断 `t` 决定；因此**换见证比换解析输入更关键**，且 `t` 被 `1/8 < t < 1/7` 的窗口锁死（level-3 谱指数 0.12366 落在窗外）。
* **7B-E3**：「frontier 的『有限 LP 证书』给出 29/225 的最优性/对偶」——**不成立**：Lean 中只有原值核验；对偶障碍只在未评审的 ledger 笔记里（状态 BARRIER）。
* **7B-E4**：把 `goldbach-frontier` 仓**直接**当可构建对象复核——不可行：481 个 `release-lib` 模块不在仓内（需 `fetch_original_library.sh`），Windows CRLF 下该脚本本身失败（6C-E7），且默认 lake 目标不含定理。
* **7B-N1…N4**：可吸收技巧（见 §2.9、§3.7）。

---

## 5. 复现脚本与产物

| 文件 | 内容 |
|---|---|
| `explorations/scripts/wave7b_closure_scan.py` | 多模式禁用构造扫描 + import 闭包（通用） |
| `explorations/scripts/wave7b_k6_finite_cert.py` | C1–C7：从定义重算 Gram 和 + ZMod 3255 对偶测试 |
| `explorations/scripts/wave7b_k6_budget.py` | 精确有理复核 `normalized_gap_tight` 与论文 (58)/(62) |
| `explorations/scripts/wave7b_oai_provenance.py` | `openai/math` 改编段逐行溯源（29 段） |
| `experiments/wave7b/k6_finite_cert.out`、`k6_budget.out`、`oai_provenance*.out`、`gp47a698f_linnik6_closure.json` | 原始输出 |
| `experiments/wave7b/frontier_notes/frontier_map.md` | frontier 29/225 逐行测绘（7,342 词） |

运行方式（示例）：`python -I wave7b_k6_finite_cert.py <Task20c84ec9385d1d3d93b0cb34.lean>`；`python -I wave7b_closure_scan.py <repo> <out.json> Conjectures.Goldbach.LinnikSixUnconditional`。

## 6. 未审计的缺口（明确声明）

1. `Task20c84`（32,256 行）与 `Task683c`（22,734 行）证明体的**逐行数学正确性**——只做了结构、依赖、有限数值层与公理足迹核验。
2. `DeepThreeQuartersExceptionalZeroCriterion` 的 `BoxClaim`/`Stationary`/`parityPoints` 语义与 `trustedPSD235` 的 6 万结点证书内容。
3. `goldbach-frontier` 的 `release-lib` 481 模块内容、`typeI2Grid` 的证明体、`DoubleSieve5TypeI2Shell{Height,Fourth,Charts,Dual,Refinement}`、`DoubleSieve5MeanAuxFibre`、`Unconditional/Canonical.lean`、`papers/*.tex`。
4. vendored GRH（两仓共用）本身的数学有效性。
5. L4（第二内核 / `lean4lean` / `nanoda`）对任何对象均未执行。
