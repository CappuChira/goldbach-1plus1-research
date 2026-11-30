# Wave 8B：goldbach-frontier 29/225 承重输入 `typeI2Grid` 与双槽有符号标记除数筛深审 × 关闭 K=6 R2 × #6704 检查器核查

> 作业 `job_2beebebf_att_1`（Wave 8B，contract_rev = 1）· 执行者：MiniMax-M78 max · 2026-11-30 09:20–11:00 CST
> 审计对象（**全程只读**）：
> ① `2batsloverandomartifactromps-dotcom/goldbach-frontier@5d25f215`（Wave 6C 留存克隆，`workspaces/job_m78_wave6c_…/work/audit_clones/goldbach-frontier`）；
> ② `leanprover-community/riemann-hypothesis@40e56bab`（481 个 `release-lib` 模块的上游镜像，克隆到 `C:/temp/w8b_rh`）；
> ③ `CGandGameEngineLearner/goldbach-proofs@47a698f`（Wave 7B 只读拷贝 `C:/temp/w7b_lean/lean`）与最新 `f122e0d`/`cfea18f`（克隆到 `C:/temp/w8b_gp`）。
> 子代理原始笔记：`workspaces/job_2beebebf/job_2beebebf_att_1/work/notes/{prior_art_notes,k6_r2_audit,checker_6704_audit,release_lib_audit}.md`
> 预览：`out/previews/wave8b_scorecard.png` · 死路登记：`DEAD_ENDS_AND_EXPLORATIONS.md` §19 · 巡检：`NEWS_WATCH.md` 末尾「Wave 8B」节
> **未修改** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。

---

## 0. 一页结论

| # | 目标 | 本轮结论 | 定级 |
|---|---|---|---|
| 1 | **先验检索闸门**（Type-I² 大谱界 / 带符号除数筛 / GRH 下例外集 / 29/225） | **GRH 下例外集至今仍是 `X^{1/2}`（HL 1924；Goldston 1992 去 ε）**，Bhowmik–Grimmelt 综述 arXiv:2607.27282 与 Bhowmik–Halupczok arXiv:1809.06920 均逐字确认；所有已知条件公式在 θ=1/2 处取到不动点（Pintz–Althöfer `g(1/2)=1/2`；Li–Liu 准 RH 只到 `N^{1/2}(log N)^{100}`）。**`29/225` 在同行评审文献、arXiv 全文、MathOverflow、GitHub、Lean Zulip 中 0 命中**（11 组查询）；「signed sieve / two-slot sieve / marked primes」不是既有术语；**无任何已发表结果用带符号筛权把例外集压到 `X^{1/2}` 以下** | 🔴 若 frontier 的 29/225 成立，则是**文献空白处的重大突破**；本轮结论仍为「未验证、不得作事实引用」 |
| 2 | **frontier `typeI2Grid` 逐层审计** | **结构真实、非循环、机制全部可复述为经典工具**：四块分解（主项 / 低模 `lower` / `discarded` / 高模 `top`）→ 预算 `retainedBudget ≤ 7X^{1−r}`（我方逐项复算一致）→ `δ = r/2`，`r = min(a,σ,ρ,1)/2000`。**主项**用精确 Ramanujan 对角恒等式 + 三角不等式（无 β 相消），**top** 用 Poisson 对偶 + 短分数四阶矩（模数 `h=q/gcd(q,V)` 提升到 `q`）+ 谱测度 Cauchy–Schwarz，**lower/discarded** 是 Farey 弧上的 Parseval（`#q ≤ X^{1/2−r}` × `√X`）。GRH 只经由 `ds5_prime_residual_twists`（素数特征和）与 L 函数界进入。**`gridMean` 归一化、level=1/2 转移、`srUpper` 弧高度、wide cell 覆盖** 逐条核过，无约定陷阱 | 🟠 数学骨架可信；**未做 L2 构建**（Wave 6C 遗留），仍有 ~700k 行未逐行读 |
| 3 | **双槽有符号标记除数筛**（`markedPrimes`/`typeIMark`/`splitMark`/`scoreByDivisors`） | 确认是**「除数和」表示的表分筛权**：`scoreByDivisors = (constant + Σ_{d|n} typeIMark + Σ_{p∈marked} #sides·full + ½Σ split)/scale`，与 `Table.score(arithmeticType n)` **逐字相等**（`score_composite_eq`/`score_arithmetic_eq`）。链式残差代数（`ResidualState.start/subtractRight/subtractLeft/corrected`）是**纯有限组合**，`ds6_alternating_comparison` 无任何解析内容。**新发现**：`openType` 的「墙」条件对平方自由 n **恒不触发**（`p^H = n^b` 在 n 平方自由且 p<n 时要求 b=0，矛盾），故证书只需在开胞腔上验证；`compact225` 证书是**手写小表**（D1..D4 各约 30 个整数项，`peak = 6`，`margin = 1.15975026×10⁻⁵`），类型测度下素数型质量 1 / 总质量 11.198（**素数只占 8.93%**） | 🟠 有限部分内核可判定；**证书的「存在性」本身等价于一个未评审的 LP 可行性问题**（项目自己的 ledger 记 `BARRIER`） |
| 4 | **481 个 `release-lib` 模块** | 见 §3（子代理独立审计：sha256 复核 + 闭包 + 禁用构造 + 关键定理陈述 + 溯源） | — |
| 5 | **关闭 Wave 7B 唯一剩余风险 R2（K=6）** | ✅ **YES — R2 关闭**。K=6 链**从不假设 R 小、从不假设无 Landau–Siegel 零点、从不使用 GRH**：`fixedZeroTerm`（=R）被显式携带并经 `fixed_dyadic_model`（`DeepThreeQuarters:6283`，仅假设 `0<d≤1/8`）无条件控制；例外零点由**二进稀疏机制**中性化（`eventually_noSmallNearZeros` ← `quadratic_level_le_eight_oddPart` + `eventually_polylog_no_near_zero`：Siegel 零点要求导子奇部 `>(log n)^B`），**不是** Wave 7B 猜测的「带扭奇异级数地板」（那条路只在未被消费的 `mixed_decay` 里出现）。`deep_iff_exceptional_cancellation` **两个方向都未被 K=6 使用**（只在未使用的冻结命题内 `:6599`）；`eventual_mixed_skirt_band`/`canonicalCorrection_eq_three`/`correction_energy_le_parts`/`mixedResidual_of_corrections` **均未被消费**（K=6 只用 `Task683c` 的引理级接口 `mangoldt_masked_contour_energy_le`，`Task683c:1127`，被 `Task20c84:16379` 消费）。残余未读：`full_grid_bad_card_third`（二进稀疏核心）、`selected_count_capped`（Ingham 密度）、`BinaryShiftThirteen:39029 aiF.awr` | 🟢 **K=6 在数学内容上无条件、无弱化**（L1+L2 已过，L3 源码级已过；仅剩 3 条证明体未读 + L4） |
| 6 | **#6704 检查器变更**（`f122e0d`） | **MINOR WEAKENING（有界）**：接受路径**零削弱**（Stage 2 `verify_proof.py:81-224` 未动，仍是唯一 `ACCEPTED` 生产者；陈述登记、内核重放、`sorryAx`/公理白名单、保留名、单文件与 import 规则全未变）。`sameTheorem` 用**内核级 `Expr` 相等**（`levelParams` 名表 + `type`；证明项 `value` 不比）判定「同名同型」，且 `continue` **跳过 `consts.insert`**（重复者被丢弃而非替换，可信副本永远胜出）。**削弱之处**：`deploy/jenkins/verify_proof.py:27-33` 把 `"REJECTED (redeclares):"` 整类从 `TAMPER_KPROOF_REJECTIONS` 移除，于是 `desk.py:2281-2289` 的**首犯永久封禁（UID+handle+租约吊销）降级为普通拒绝**——且该前缀**同时覆盖** Lean 侧未放宽的两处（`CheckLemma.lean:1047`/`:1110` 钉死库/defs 根），即「用不同陈述遮蔽 Mathlib 名」现在只会被拒、不会被封，探测成本归零。PR 自开自合（5.5 分钟，**0 评审**）。`cfea18f` 只加 `Taska6e50b49…lean`（9,211 行，仅 import Mathlib），**不依赖**该放宽 | 🟡 可用性修复 + 一处**过宽**的降级；建议把 `redeclares` 拆成「同名同型（放行）」与「同名异型（保留封禁）」两类 |
| 7 | **09:20 CST 四链接巡检（补录）** | Visio `buchstab-switching`：main `f6a583f → ea6997f`（4 条**纯 README** 提交，08:20–08:51 CST，无代码变更）+ **新分支 `paper/ourproof-reproduction@93c4ab9`**；`goldbach-proofs`：`f122e0d`(#6704, 08:54) → `cfea18f`(09:20) → 之后 4 条 Cut/Task 合入（至 09:43 `8a35a6e`）；Our-Proof `d5de7d8` **不变**；our-proof.com/goldbach 估值行仍为「2026-11-24 22:51 / 35%」（动态面板未渲染） | ⚪ 已补录 |

**一句话**：Wave 8B 把 frontier 的 29/225 从「骨架」推进到**「承重解析输入是一组可逐条复述的经典估计、有限证书是手写小表、整条链无循环、无隐藏公理」**的层级——但同时用先验检索确认了**它声称的结果在文献中不存在先例**（GRH 下 `X^{1/2}` 至今无人突破），因此**结论仍必须是「数学上自洽的未评审断言」而非「已验证定理」**；K=6 的 R2 则**正式关闭**（无条件、无弱化，仅剩 3 条证明体未读）。

---

## 1. 先验检索闸门（动手前完成）

> 原始笔记 `work/notes/prior_art_notes.md`（16 页取回、约 35 组查询）。以下每条均标注是否**取回页面核验**。

### 1.1 GRH 下哥德巴赫例外集的真实纪录

| 来源 | 核验 | 结论 |
|---|---|---|
| Bhowmik–Grimmelt 综述 [arXiv:2607.27282v2](https://arxiv.org/html/2607.27282v2) | ✅ 取回 | 「`|ℰ(X)| ≤ X^{1/2+ε}` … obtained … by Hardy and Littlewood」；「only in 1992 that Goldston could replace the ε above by a logarithm」 |
| Bhowmik–Halupczok [ar5iv:1809.06920](https://ar5iv.arxiv.org/html/1809.06920) | ✅ 取回 | `E(x) ≪ x^{1/2} log³x`「still under the assumption of GRH」 |
| Reece Stout 综述 Zenodo 24660098（Wave 6C 已录） | ✅ 之前取回 | Thm 7.1 同上；分类表「GRH 下 1/2 以下无先例」 |
| Pintz–Althöfer [arXiv:2610.15559](https://arxiv.org/abs/2610.15559) | ✅ 取回 | `g(θ)=θ(5−4θ)/(2(2−θ))`，**`g(1/2)=1/2`**：1/2 是所有已知条件公式的不动点 |
| Li–Liu [arXiv:2610.26756](https://arxiv.org/abs/2610.26756) | ✅ 取回 | 准 RH（Θ 到 11/12）下只到 `N^{1/2}(log N)^{100}`——**远弱于 GRH** |
| Huang–Li [arXiv:2005.03811](https://arxiv.org/abs/2005.03811) | ✅ 取回 | 证明**完整**哥德巴赫，但需 EH **加** Möbius 扭 EH（两层水平之和 >1）——说明 EH 本身也不够 |

**结论**：**没有任何已发表结果在 GRH 下把例外集压到 `X^{1/2}` 以下**。frontier 的 29/225 ≈ 0.1289 若成立，是**文献空白**。

### 1.2 Type-I² / 双线性大筛的幂节省

* Green–Sawhney [arXiv:2410.04189v3](https://arxiv.org/html/2410.04189v3) ✅：「Type I at level `X^{1/2}` with absolute values removed」，回报是**任意对数节省**，**不是幂节省**。
* Tao 2013-06-12 博客 ✅：「each use of Cauchy-Schwarz tends to halve any power savings」；完全和化「will cost a factor of `x^c`」。
* **未找到**任何「三变量双线性和在大值谱上相对 Parseval 界有一致幂节省 `X^{−δ}`」的已发表定理（最接近的是 Guth–Maynard 的 T³ 目标，仅摘要）。

### 1.3 带符号筛权 / 奇偶

* Wikipedia parity-problem 页 ✅：Selberg 1949 的 factor-2 障碍。
* Friedlander–Iwaniec [arXiv:math/9811186](https://arxiv.org/abs/math/9811186) ✅：破奇偶靠「**adding an additional axiom**」（即引入筛法之外的信息），**不是**靠带符号筛权。
* Grimmelt–Teräväinen [arXiv:2207.08805](https://arxiv.org/abs/2207.08805)（仅摘要）：§2.3 明确**回避** switching，原因是例外特征/Siegel 零点。

### 1.4 `29/225`

**11 组查询、arXiv 全文 / Zenodo / MathOverflow / MSE / GitHub 代码搜索 / Lean Zulip 全部 0 命中**。无 `goldbach-frontier` 同名公开仓被索引；无 Visio-Vanitas 的可检索先验。→ `29/225` 是**单一项目的内部产物**。

### 1.5 对本轮审计的含义

1. frontier 的**解析侧**（`typeI2Grid`）在**形式**上是经典工具的组合（见 §2），但「对**任意**目标集 A 的大值谱一致成立」这一**强度**没有文献先例 → 审稿风险集中在此。
2. frontier 的**算术侧**（带符号双槽筛权 + 有限证书）在文献中**无对应物**；它声称的效果（`X^{1/2} → X^{29/225}`）**恰好是奇偶障碍文献认为不可能由筛权单独完成的事** → 审稿风险集中在「证书的可行性与解析估计的真实性」。
3. 因此本轮的审计目标必须是**源码级判断链是否闭合**，而不是「与论文比对」。

---

## 2. goldbach-frontier@5d25f215：承重输入 `typeI2Grid` 逐层审计

### 2.1 精确陈述与消费链（本轮逐条复核）

**陈述**（`lean/Goldbach/DoubleSieve5Defs.lean:234-242`）：

```lean
def typeI2Grid : Prop :=
  DirichletLZerosOnLine → ∀ (a σ ρ K : ℝ) (family : ℕ → Set TwoSmoothBox),
    0 < a → 0 < σ → 0 < ρ → ρ < min (a / 2) (1 / 30) → 1 ≤ K →
    HasMaskedTwists family →
    ∃ δ C : ℝ, 0 < δ ∧ 0 < C ∧ sr2Eventually fun X =>
      ∀ (A : Finset ℕ) (b : TwoSmoothBox),
        A ⊆ Icc X (Y X) → x X ^ a ≤ m A →
        b ∈ family X → FixedBox X b K → b.short ≤ x X ^ (1 / 8 + a / 4 - σ) →
        gridMean (P X) (srUpper X A (x X ^ ρ)) (boxSum X b) ≤ C * x X ^ (1 - δ)
```

* `boxSum X b α = Σ_{n∈dyad(b.short)} Σ_{v∈dyad(b.left)} Σ_{w∈dyad(b.right)} [cuts] b.c n · smooth_left(v) · smooth_right(w) · e(nvwα)`（`:171-178`），`FixedBox X b K` 给出 `X/K ≤ short·left·right ≤ K·X`（`:180-185`）——即**乘积 ≈ X 的三变量（Type-I × Type-I）指数和**，总项数 ≈ X。
* `srUpper X A (X^ρ) = {k ∈ grid(P X) : srEta·|A| ≤ |Â_A(α_k)| ∧ X^ρ ≤ B_k X k}`（`SieveRangeDefs.lean:67-74`），`B_k = q(1+X|β|)` 为**弧高度**（`PowerSavingDefs.lean:138-139`）。
* **归一化**：`gridMean (P X) E Z = (Σ_{k∈E} |Z(k/P)|²)/P`——**分母是整个网格 `P X = 16X²+1`，不是 `|E|`**（`PowerSavingDefs.lean:105-107` 注释逐字写明）。因此 `gridMean` 与圆上的 `∫_S |Z|²` 同量纲（每格体积 1/P）。

**消费链**（DS6 侧，逐条跟到 `typeI2Grid`）：

```
ds6_target_of_certificate (DoubleSieve6Analytic.lean:52)
  └─ ds6_analyticInputs_of_grid (:15)   —— 取 hgrid : DS5Plan.typeI2Grid
       ├─ Pieces.choose_ramp_branches (DoubleSieve6Pieces.lean:36)
       │    └─ choose_sharp_admissible (:13)
       │         └─ choose_record (DoubleSieve6PiecesGrid.lean:31)   ← ★ typeI2Grid 在此消费
       │              ├─ HasMaskedTwists primeBoxes ← ds5_prime_residual_twists H (GRH)
       │              └─ GridSaving p ((a−t)/8) δ C   （p.height_eq : srBmin = X^{1/60}）
       │                   └─ frozenFourier_thin (DoubleSieve6PiecesFrozenFamily.lean:129)
       │                        └─ thin_of_box_sum (DoubleSieve6PiecesEstimates.lean:109)
       └─ witness_stage2B  —— 证书 → 物理比较 / 模型下界 / WholeOK
ds5_typeI2_grid (DoubleSieve5TypeI2Grid.lean:277) = ds5_grid_transfer ds5_typeI2_circle
  └─ ds5_typeI2_circle (ShellRetained.lean:187) = ds5_typeI2_circle_of_bounds ds5_large_side ds5_retained_shell
```

`choose_record` 的调用参数（`DoubleSieve6PiecesGrid.lean:39-40`）：`a`（目标指数）、`σ = (a−t)/8`、`ρ = 1/60`、`K = 64`、`family = primeBoxes`；其中 `primeBoxes X`（`:19-22`）= 系数 `b.c n = c·1_{d|n, n/d 素数, lo < n/d ≤ hi}`、`‖c‖ ≤ L X` 的盒族。**GRH 的唯一入口**是 `ds5_prime_residual_twists`（`DoubleSieve5PiecesResidual.lean:322`），它把 `HasMaskedTwists` 归约到 `ds_twisted_prefix_of H`（GRH 下的素数特征和 `Σ_{p∈(l,h]} χ(p)p^{it} ≪ √(h/d)·L²`）。

### 2.2 四块分解与预算（我方独立复算）

`ds5_tapered_retained`（`ShellRetained.lean:115-175`）把 `taperedBox` 在每个 wide 弧上拆成 **主项 + lower + discarded + top**（`tapered_box_on_chart`，`:13-57`；按 `q ≷ X^{1/2−r}` 二分：`taperedTopUnit` 仅在 `q > X^{1/2−r}` 时非零，`taperedLower/Discarded` 仅在 `q ≤ X^{1/2−r}` 时非零），然后 `∫_S|f|² ≤ 4Σ∫|块|²`。四块的界：

| 块 | 界（源码） | 机制 | 我方复核 |
|---|---|---|---|
| **主项** `taperedPrincipalMean` | `Cp·X^ε·(X(1/R + 1/|A|) + √X·b.short)`（`TaperedPrincipal`） | 主项 = `(1/φ(q))Σ_{a∈(Z/q)ˣ} boxSum(a/q+β)`；`sharp_principal_height`：`‖主项 − 中心化‖ ≤ C X^ε·X/chartHeight`；中心化总 L² ≤ `3C₂√X·short·X^ε` | ✅ 指数一致：`X/B` 的平方在弧上积分给 `X/q²`·(弧宽 `4/(q√X)`)·`q` → 见下 |
| **高度和**（主项的关键引理） | `Σ_i ∫_{U_i}(X/H_i)² ≤ 48·|srSides|/(λη)²·X·(maxDiv/R + 1/|A|)`（`ShellHeight.lean:117-125`） | **精确恒等式** `Σ_{q∈[D,2D)}Σ_{a<q}|Â_A(a/q+β)|² = Σ_{n,n'∈A} e((n−n')β)·Σ_{q∈[D,2D), q|(n−n')} q`（`sr_offset_l2_of`），对角 `≤ 2D²|A|`，非对角用三角不等式 `≤ 2D·τ(|n−n'|)|A|²`（**完全不用 β 相消**）；乘核 `(R+D+DX|β|)^{-2}` 后 `∫_{[-1,1]}` 给 `2/(DX(R+D))` | ✅ 我方逐项重算：`(4X²/t²)·|srSides|·(4/X)(|A| + |A|²maxDiv/R) = 48|srSides|/(λη)²·X·(1/|A| + maxDiv/R)`，与源码 `:239-243` 的 `field_simp; ring` 一致；`|srSides| ≤ 2L`、`η = L^{-5}`、`maxDiv ≤ X^{ε/2}` 吸收后 = `X^ε·X(1/R + 1/|A|)` |
| **lower / discarded** | `Cd·X^ε·X^{1−r}`（各一块，`TaperedDiscard:70`） | `q ≤ X^{1/2−r}` 的**全部** wide 弧上的投影二阶矩 `∫_β Σ_{a∈(Z/q)ˣ}|project|² ≤ C X^{ε/2}√X`（`projected_weighted_masks_le` + `boxSum_masked_ones`，`d=(1,1,1)`），再乘模数个数 `≤ Q = √X` 中 `≤ X^{1/2−r}` 的部分 | ✅ `X^{1/2−r}·√X = X^{1−r}`，与 `retainedBudget` 的 `X^{1−r}` 项对应 |
| **top** | `X^ε·X^{1+90r}/√|A|·(1 + b.short²/X^{1/4})`（`TaperedTop:75-88`） | Poisson 对偶（两光滑侧）→ 系数 `c_{n,j}`（`j = p₁p₂`，`\|j\| ≤ J = ⌈K·F·X^{25r}⌉`，`\|c_{n,j}\| ≤ 2τ(\|j\|)·max\|f\|`）→ **短分数四阶矩** `Σ_{v∈(Z/h)ˣ}|Σ_{n∈[F,8F]}Σ_{\|j\|≤J} c_{n,j}e(v j n^{-1}/h)|⁴ ≪ h F⁴(1+2J/F)⁵(1+F⁴/h)U⁴X^η`（`project_fraction_fourth`）→ 模数提升 `h → q`（因子 `φ(q)/φ(h)·h`，每剩余类被 `φ(q)/φ(h)` 个 `a` 命中）→ `Σ_a|project G_a|⁴ ≤ C₀ q X^{2+131r+14η}`（我方复算 `η + 4(1/2+r) + 125r + 2r + 12η = 2 + 131r + 14η`，`14η ≤ ε`）→ 全弧四阶矩 `Σ_q (4/(q√X))·q·X^{2+180r+ε} ≤ 12C X^{2+180r+ε}`（用 `q ≤ Q = √X`）→ **Cauchy–Schwarz**：`Σ_i∫_{U_i}|T|² ≤ √(Σ_i∫_{U_i}|T|⁴)·√(meas S) ≤ √(12C)·X^{1+90r+ε/2}(1+short²/X^{1/4})/√(λ²η²|A|)` | ✅ 与源码逐项一致；`spectrumMeasure`（`DoubleSieve5Defs.lean:458-461`）给 `meas S ≤ 1/((λη)²|A|)`，`√(12C)/(λη) ≤ X^{ε/2}` 由 `ps_log_budget_of` 吸收 |
| **大侧**（`max(left,right) > X^{(1−a)/2+r}`） | `C X^ε·(X^{1+a−2r}/|A| + X(1/R + 1/|A|))`（`ShellLarge:104`） | 逐点 `|boxSum| ≤ E·(X^{(1+a)/2−r} + X/B)`（`ShellLargePointwise:120`）：把 `k = n·v` 按二进块 `J_N D` 分组，每块 `Σ_{k∈[D,2D)} geomMajorant(Y/D, kα) ≤ C L (D + X/B)`（经典几何 majorant 块引理）+ `longMultiplier_large_cutoff`（`D > 4K·V` 的块恒为 0） | ✅ `V²/|A| = X^{1+a−2r}/|A| ≤ X^{1−2r}`；`largeSideBudget_le` 给出 `≤ 3X^{1−r}` |

**预算合并**（`retainedBudget`，`Shell.lean:26-29`）：

```
X^{1−10r} + X(X^{−ρ} + 1/|A|) + √X·b.short + X^{1−r} + X^{1+90r}/√|A|·(1 + b.short²/X^{1/4})  ≤  7·X^{1−r}
```

我方独立复算（`retainedBudget_le`，`Shell.lean:90-133`）：

* `√X·b.short ≤ X^{1/2 + 1/8 + a/4 − σ} ≤ X^{1−r}`（需 `a/4 − σ + 5/8 ≤ 1 − r`，由 `a < 1/6` 与 `σ ≥ 2000r` 得）；
* `X^{1+90r}/√|A| ≤ X^{1+90r−a/2} ≤ X^{1−r}`（需 `a ≥ 182r`，证书给 `a ≥ 2000r`）；
* `X^{1+90r}/√|A|·b.short²/X^{1/4} ≤ X^{1+90r−2σ} ≤ X^{1−r}`（需 `σ ≥ 91r`）。

**结论**：`typeI2Grid` 给出 `δ = r/2`，`r = min(a, σ, ρ, 1)/2000`（`ds5_typeI2_circle_of_bounds`，`Shell.lean:218,239`）——**解析侧只提供「存在某个 δ>0」，不提供任何数值指数**，与 Wave 7B 的结论一致（本轮在源码层面确认）。

### 2.3 三个关键机制的正确性核验（本轮新增）

1. **网格↔圆转移**（`ds5_grid_transfer`，`TypeI2Grid.lean:174-267`）：`S := spectrum X A (1/2) (X^{ρ/2}) (gridArc X)`，证明 `∀ k ∈ srUpper X A (X^ρ), cell X k ⊆ S`（用 `ahat_sub_le` 的 Lipschitz 界 + `4πX/P ≤ srEta/2`（`grid_size : X² ≤ P`）+ 弧高度 `X^{ρ/2} ≤ X^ρ − 1`），再由 `sample_square_le`（`:103-158`）把网格均值换成 `2∫_S + 2E²`（`E = M·X^{1/4}`，`boxSum_sub_le` 的 Lipschitz 界 `32πK U L²X²|α−β|`）。**归一化、level（1/2 vs srSpec 的 1）、弧高度（ρ/2 vs ρ）三处约定全部自洽**。
2. **Poisson 截断**（`dividedShort_truncation`，`ShellPoissonTruncation.lean:95-166`）：对偶矩形 `S = {|p₁| ≤ T h/A, |p₂| ≤ T h/B}`，`T = X^{12r}`；尾部 `≤ C·X^{−50}·Σ_n|b.c(d₀n)|`，其中 `C` 来自 `ft2_shell_truncation r hr Derv hDerv`——**导数阶数 N 是自由变量**，取 `N ≥ 50/r` 即得（导数界 `Derv_j X^{11rj}L²` 与频率衰减 `X^{−12rj}` 相抵后净 `X^{−rj}`）。常数随 `r` 爆炸但**固定**，合法。
3. **短分数四阶矩是初等的**（`shortFourthMoment`，`DoubleSieve5Defs.lean:257-264`）：`Σ_{v∈ZMod q}|shortFractionSum|⁴ ≤ C q F⁴(1+2K/F)⁵(1+F⁴/q)U⁴X^ε`。我方核对其量纲：对角项给 `q F⁴U⁴`，`(1+F⁴/q)` 是**放弃 Weil/Kloosterman 的代价**（`F⁴ > q` 时退化为 `F⁸`）；在 `top` 的应用里 `h > X^{1/2−2r}` 保证 `F⁴/h ≤ X^{2r}·short⁴/√X`（`ds5_top_fourth_smooth` 的 `hShort`）。→ **level-1 链确实完全避开 Weil 界**（与 Wave 7B 一致），但代价是 `X^{180r}` 的损失，由 `r ≤ a/2000` 吸收。

### 2.4 约定核查（防陷阱清单，全部通过）

| 项 | 源码 | 结论 |
|---|---|---|
| `P X = 16X²+1` | `PowerSavingDefs.lean:59` | 网格 `X²` 加密，足以对频率 `≤ 2X` 做**精确** Fourier 反演（`test_inversion`/`sr_mixed_inversion`） |
| `Q X = ⌊√X⌋` | `:63` | 标准 Farey 层级；wide 弧半宽 `δ_q = 2/(q√X)`（`DoubleSieve5Defs.lean:371`），`wideCentres` 每个 `(q,a)` 至多 3 个 shift（`sum_wideCentres_le` 中的 `Icc (-1:ℤ) 1`） |
| `gridMean` 分母 | `:105-107` | 恒为 `P`，与 `cell` 体积 `1/P` 匹配（`sample_square_le` 的 `hvol`） |
| `srEta = 1/L⁵` | `SieveRangeDefs.lean:33` | 谱阈值 `level·η·|A|`，`L⁵` 损失由 `ps_log_budget_of` 吸收 |
| `srUpper` vs `spectrum` | `SieveRangeDefs.lean:73` / `DoubleSieve5Defs.lean:209` | 前者用 `chosenArc`（`Arc (Q X)`，`|β| ≤ 1/((Q+1)q)`），后者用任意 `arc` 赋值；转移中 `gridArc_wide` 保证 `ArcWide` |
| 谱测度 | `DoubleSieve5Defs.lean:458-461` | `volume{α : λη|A| ≤ |Â_A(α)|} ≤ 1/((λη)²|A|)`（Parseval），**不含弧条件** |
| 目标集 | `DS6.Targets`（`DoubleSieve6Defs.lean:273`） | `A ⊆ dsTargetSet X ∧ |A| = ⌈X^a⌉`；`targets_grid_input` 给 `A ⊆ Icc X (Y X)`、`X^a ≤ |A|` |
| 证书 `range` | `DoubleSieve6Defs.lean:226` | `1/8 < exponent < 1/7`（29/225 = 0.12889 ✓） |
| 终局常数 | `ds6_target_of_certificate_of`（`Closing.lean:56-78`） | `a ∈ (exponent, 1/6)`，`ds5_cover_of` 把四分区间拼回 `Icc X (2X)`，小 X 由常数 `C` 吸收 |

### 2.5 双槽有符号标记除数筛（本轮逐行读）

**（a）除数和表示**（`DoubleSieve6PiecesColumns.lean`）：

* `markedPrimes g n = {p | n : p < X^{shortLimit}}`（`:37-38`，`below g g.shortLimit n p` 即 `H·log p/log n < shortLimit`）；
* `typeIMark g D n d = D.coeff(.typeI (markCells g n d) (aggregateCell g n d))`（若 `H·log d/log n < typeILimit`，否则 0，`:33-35`）——键为 **d 的素因子格点排序表** + **d 的相对大小聚合格**；
* `splitMark g D n p u v`（`:46-48`）：键为 `(p 的素数格, min(u,v) 的侧格, max(u,v) 的侧格)`，且对 `u,v` 对称（`splitMark_swap`）；
* `scoreByDivisors g D n = (D.coeff .constant + Σ_{1<d<n, d|n} typeIMark + Σ_{p∈marked} #orderedSides(n/p)·D.coeff(.full (cell p)) + ½Σ_{p∈marked}Σ_{u∈orderedSides(n/p)} splitMark)/D.scale`（`:183-188`）；
* **定理**：`D.score g (arithmeticType n) = scoreByDivisors g D n`（`score_composite_eq` `:190`、`score_arithmetic_eq` `:208`），**对平方自由 n 成立**（用 `labelProduct` 双射把「素因子子集」换成「除数」）。这是把「类型表分」变成「除数和」的关键——**只有这样，权重的指数和才能分解为 Type-I/Type-II 盒并交给 `typeI2Grid`**。

**（b）链式残差代数**（`DoubleSieve6Defs.lean:36-86`，`DoubleSieve6Compare.lean:14-112`）：

```
start:      terms = [⟨left, 1, D₁, 1_prime⟩],  left x = (D₁(x) − 1_{x=prime})⁺,  right = 1_prime
subtractRight D:  terms += ⟨right, −1, left, D⟩,  right ← (right − D)⁺
subtractLeft  D:  terms += ⟨left, −1, D, right⟩,  left  ← (left − D)⁺
corrected slot peak:  terms += ⟨slot, −peak, 1, right⟩ 或 ⟨slot, −peak, left, 1⟩
```

不变量 `tensorValue terms x y ≤ left x · right y`（对所有 off-prime 对）由 `residual_start/subtractRight/subtractLeft` 逐步保持（**纯代数，0 解析**）；`ds6_alternating_comparison` 用 `terminalBound`（`left x ≤ peak`）给出 `corrected tensor ≤ 0`。证书 `compact225`：`tables = ⟨D1, [(D2, D3)], some D4⟩`，`terminalSlot = .left`，`peak = 6`。

**（c）`compact225` 证书的真实内容**（`DoubleSieve6Data225Tables.lean:135-142`）：`exponent = 29/225`，左右网格同为 `compactGrid`，`peak = 6`，**`margin = 23195005217329561118692999615427532526220862146050379 / 2×10⁵⁷ = 1.159750260866478055934649980771376626311×10⁻⁵`**（我方精确计算）。四张表各约 30 个 `(Key, ℤ)` 项（如 `(.full 0, ⟨0, 37777778⟩)`、`(.typeI [0,0,1] (some 1), ⟨0, 6035714⟩)`，尺度 `10⁷`–`10⁸`）。**这是手写规模的小表，不是 LP 输出**；证书由 `compact225_certificate_of_checks`（`DoubleSieve6Data225.lean:111`）从 (i) 区间算术包络 `Compact225Intervals`（`NetBounds.net_sound` 证其可靠）与 (ii) `terminalBound` 的有限核验拼出。

**（d）类型测度与「均值 > 0」的真实含义**（`typeMean`，`DoubleSieve6Defs.lean:198-201`）：素数型质量 **1**，k 素因子复合型质量 `(2log((1−t)/t))^{k−1}/k!`。我方对 `t = 29/225` 精确计算：

| k（素因子数） | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 质量 | 1 | 1.9108 | 2.4342 | 2.3256 | 1.7775 | 1.1322 | 0.6181 |

总质量 **11.1984**，**素数型只占 8.93%**。`Witness.net = tensorMean(typeMean, typeMean, terms) − 10⁻¹²`，证书要求 `margin ≤ net`。即：**「均值 > 0」= 在 Dickman 型指数向量测度下，链式张量的期望减去边界容差后为正**；而逐点条件要求同一张量在**所有非 (素数,素数) 型对**上 `≤ 0`。两者相容的唯一途径是 (素数,素数) 项 `≈ 1`（`D₁(prime) = 1` 强制）压过其余 11.198²−1 ≈ 124 份质量上的负贡献——这正是**证书的全部数学内容**，也是 ledger `F-EXP-022` 记为 `BARRIER` 的那类「有限对偶」问题。

**（e）本轮新发现：`openType` 的墙条件对平方自由 n 恒不触发**。`openType`（`DoubleSieve6Defs.lean:144-150`）要求 `H·u_i ≠ b`（`b ∈ shortLimit :: primeKnots`）与 `H·Σ_{i∈s} u_i ≠ b`（`b ∈ groupKnots`）。对平方自由合数 n 与真子集 s：`H·log p_i/log n = b` ⟺ `p_i^H = n^b`；n 平方自由、`p_i < n` ⟹ `p_i` 与 `n/p_i` 互素 ⟹ `b = 0`（矛盾，`b ≥ 1`）。群墙同理（`Π_s p_i` 与 `Π_{s^c} p_i` 互素）。⟹ **证书的「开胞腔」条件对实际算术类型恒成立**，墙只出现在连续单纯形积分的零测集与「盒化」离散化的边界格上（后者由 `boundaryScore`/`boxedScore` + `allowance = 10⁻¹²` 支付）。这是一条**正面**发现：证书的有限验证没有被「墙」削弱。

### 2.6 红队（定稿）

| # | 发现 | 等级 |
|---|---|---|
| 8B-F1 | **`typeI2Grid` 的强度无文献先例**：对**任意** `A ⊆ [X,2X]`（`|A| ≥ X^a`）的大值谱一致成立。先验检索未找到任何同类定理；Green–Sawhney 的 Type-I 只给对数节省。这是**唯一**真正新的解析断言 | 🔴 高（数学风险集中点） |
| 8B-F2 | **证书等价于一个未评审的有限可行性问题**：`compact225` 的表是手写的；Lean 只做**原值核验**（区间算术 + 有限 terminal 检查），**无对偶、无最优性、无可行性理论**。项目自己的 ledger `F-EXP-022` 在 `a ≈ 0.10–0.126` 记 `BARRIER`（semiprime excess 1.8–2.1 / three-prime deficit 1.0–1.3），29/225 = 0.1289 恰在其上方 | 🟠 中 |
| 8B-F3 | **仍无 L2 构建**（Wave 6C 遗留）：最小闭包 677 模块 + Mathlib `0df444a`，`heavy` 证书 29 GB；证书在默认限制下不可核验（`maxRecDepth 20000`/`maxHeartbeats 0`）。本轮全部结论是**源码级** | 🟠 中 |
| 8B-F4 | **481 个 `release-lib` 模块的陈述不在仓内**（见 §3）：`typeI2Grid` 的证明体本身**不**依赖它们（`DoubleSieve5TypeI2*` 只 import 本仓模块 + `MajorArcGRHAux`），但 `HasMaskedTwists` 的**兑现**（`ds_twisted_prefix_of H`）与 `DoubleSieve5LFunction*` 走 `vendor/bridge` → `release-lib` | 🟠 中（见 §3 结论） |
| 8B-F5 | **vendored GRH 证明本身**（`grh-compact` 795 模块 ← `lsernau/grh-lean`）的数学有效性未审计；29/225 链与 GRH 证明同源于 `release-lib` 的显式公式库，**不独立** | 🟠 结构性 |
| 8B-F6 | 指数写死（`theta := 29/225`、`exponent := 29/225`）；`Certificate.range` 锁死 `1/8 < t < 1/7`，level-3 谱指数 0.12366 落在窗外；level-3 在 Lean 中无陈述（Wave 7B F1–F3，本轮复核仍成立） | ✅ 确认 |
| 8B-F7 | **`margin` 极小**（1.16×10⁻⁵）而 `allowance = 10⁻¹²`：净均值余量只有 5 个数量级，且 `boundaryPrice`/`halo` 等边界项随网格 `J` 变化——`witness_mesh_exists`（`GapModel.lean:48`）取 `J > K/allowance` 即 `J` 可达 `10¹²` 量级（**常数，不随 X**），故合法；但任何对边界质量估计的收紧都会直接吃掉 margin | 🟡 |
| 8B-F8 | 未读证明体（本轮只读陈述 + 关键引理）：`DoubleSieve5TypeI2Shell{Refinement,Fourth,Dual,PoissonLattice,PoissonScales,Masks,Mobius,Twists,Stratum,…}`（约 5k 行）、`DoubleSieve5ShortMoment`（四阶矩）、`DoubleSieve5LocalFourier*`（`localFourier`）、`DoubleSieve6PiecesAssembly/FrozenIdentity/Bare*/Weights/TypeI`（权重→盒的分解） | 🟠 |

**已检查且干净**：0 `sorry/axiom/native_decide/unsafe/opaque`（Wave 6C）；`ds6_no_subset_of` 的 `ε = c/(total+1)` 是真严格不等式；`Thin`/`Modes`/`BoxDim`/`Decomp` 的每个分量都有真实来源（`frozenFourier_thin` → `thin_of_box_sum` → `typeI2Grid`；`ordinary_typeI_thin` → 高度界；`freezing_error_thin` → 支撑集计数；`thin_of_squareful` → 平方自由删除）；`sharpScore_mean`（`DoubleSieve6Mean.lean:180`，GRH）与 `sharpScore_classEstimate`（`DoubleSieve6MeanClasses.lean:212`）是**经典筛均值/BV 型类估计**接口。

### 2.7 算术杠杆是否「数学严格非循环」——终审判断

**非循环**：证书只提供 (i) 表、(ii) 逐点符号的有限验证、(iii) 类型均值的区间包络；`typeI2Grid`/筛均值/类估计全部是**独立于证书**的解析断言，其证明体不含任何对 29/225 或证书的引用（`DoubleSieve5TypeI2*` 中不含 `29`/`225`，Wave 7B 已核）。GRH 只经 `ds5_prime_residual_twists`、`ds5_lfunction_*` 进入。**无隐藏公理**（依赖锥 0 禁用构造）；**无约定陷阱**（§2.4 逐条核过）。

**局限**：(1) 证书的**存在性**与 `typeI2Grid` 的**强度**是两个未评审的新断言，其中后者与「GRH 下 `X^{1/2}` 至今无人突破」的文献状态直接冲突；(2) 全链 ~711k 行未做独立构建与第二内核；(3) 481 模块与 vendored GRH 的内容此前从未被审计（本轮补上，见 §3）。

---

## 3. 481 个 `release-lib` 模块：真实依赖与来源（子代理独立审计）

> 原始笔记 `work/notes/release_lib_audit.md`（克隆 `leanprover-community/riemann-hypothesis@40e56bab` 到 `C:/temp/w8b_rh`，`core.longpaths=true`、`core.autocrlf=false`；未跑 `lake build`）。

### 3.1 硬数字

| 项 | 值 |
|---|---|
| 镜像 commit | `40e56bab026552e089d7afcfeff08d2defb9c005`，Jack McCarthy，2026-11-20 09:36:09 −0500，「Mirror the submission exactly as published」；正文：14 段 `alpo.ge/lean.tar.gz` 拼接、「No files changed」、tarball sha256 `9631b4f0…` |
| 树 | 只有 `lake-manifest.json` / `lakefile.toml` / `lean-toolchain` / `src/`；**无 LICENSE / README / NOTICE**（与 frontier `ORIGIN.md:14` 一致） |
| 工具链 / Mathlib | `lean4:v4.33.1` / `0df444a360eaa60ab8c11dca51a86af692955474` —— **与 frontier 完全一致** |
| **sha256 复核** | **481 / 481 匹配，0 不匹配，0 缺失**（LF blob；481 个文件均无 CRLF） |
| 镜像 `src/` 总量 | **175,187 个 `.lean`（17,374,215 行，1.03 GB）** → 481 只是 **0.274%** |
| frontier 的库 import | **恰好 9 条，全部 `Development.*`**（0 条直接 import `Formalism/Lemmata/ReciprocityTheory/…`；`Formalism.MainNotions` 是命名空间，经 9 条 import 传递到达） |
| **并闭包** | **481 模块 / 82,948 行 / 4.11 MB**，**与 manifest 集合完全相等**（双向差集为空）；外部 import 只有 `Mathlib`（257 处）；0 条无法解析 |
| **禁用构造** | 去注释/去字符串后 **0 命中**（13 类），**原始文本也 0 命中**；**0 条 `axiom` 声明**（`axiom` 一词在 481 模块中完全不存在）；另查 `exact?/apply?/macro/elab/@[implemented_by]/@[extern]` 均 0 |
| 全镜像普查 | 784,092 个 `theorem`；`axiom/sorry/sorryAx/admit/opaque/unsafe/native_decide` 全为 **0**；仅 2 个 `partial`（`Formalism/HermitianCurvature/…/CutCptCopy.lean:41`、`Formalism/LocalToGlobal/…/OwnStruct.lean:18`），**均不在闭包内** |

### 3.2 「不使用该发展的 GRH 证明」——结构性核验

闭包内 `DirichletLZerosOnLine` / `PrimitiveDirichletLZerosOnLine` / `RiemannHypothesis` / `rhOfAll` / `allChi` / `claimAll` / `MainTheoremsAll` / `Statements` / `Supplements` **全部 0 命中**；该库自己的 RH/GRH 证明在 `src/Main.lean` + `src/Supplements/Kernels/MainTheoremsAll.lean`（`fetch_original_library.sh` 根本不抓取）。**结论：对 vendored 子集成立。**

两点 frontier 文档未说清的限定：

1. **`vendor/grh-compact` 与该发展并非独立**：`grh-compact/NOTICE` 逐字写「This product is a rewriting of Levent Alpöge's Lean proof … `src/Statements.lean` and the names and types of the five theorems in `src/Main.lean` are taken from that proof unchanged」（Apache-2.0，Anthropic，上游 `lsernau/grh-lean@72fead10`）。因此 frontier 消费的 GRH 与 release-lib 是**同一作者谱系**；「不使用该发展的 GRH 证明」只在「不使用被钉死的 `original` 快照的证明」这个狭义上成立。
2. `GRHCharacterSum.lean:5-7` 的注释把 `LFunction_eq_zero_re` 归给 release-lib，**归错了**（它在 `grh-compact/src/Main.lean`；vendored 的 481 模块里没有这条定理）。

### 3.3 frontier 实际消费的陈述：全部无条件

| 模块:行 | 陈述 | 假设 | 无条件？ |
|---|---|---|---|
| `ExplicitFormulaDirichletZerosRightHalf.lean:204` `explicit_formula_right` | `‖Σ_{n≤u}Λ(n)χ(n) − [χ=1]u + Σ_{ρ∈zerosBox χ (1/2) T} ord χ ρ·u^ρ/ρ‖ ≤ C(u/T + √u q³)log(quT)²` | `2 ≤ T`、`T ≤ u` | ✅ **完全无条件**（右半临界带截断显式公式；`Re ≥ 1/2` 的限制由函数方程对称性合法化） |
| `FinsumMemLeOfSubset.lean:43` `count_zeros_window` | 单位窗零点计数 `Σ_{ρ: |Im ρ − t| ≤ 1} ord χ ρ ≤ C log(N(|t|+2))` | `χ.IsPrimitive` | ✅ 无条件 |
| `ExplicitFormulaClosedStatement.lean:12` `norm_psi0_add_zsum_le` | 闭式显式公式 | `χ.IsPrimitive`、`2 ≤ T`、`T ≤ u` | ✅ |
| `LogDerivLFunctionStrip.lean:73` / `ImportsMore.lean:90` | `‖L'/L‖` 带状界（χ 与 ζ） | `χ ≠ 1`、`−1 ≤ Re s ≤ 2`、`L ≠ 0` | ✅ |
| `ChebyshevPsiProgressionRelativeError.lean:294` `psiAP_relative` | `φ(M)ψ(M,b,u) − (u − θu^β/β)` 相对误差 | `ExcData c₁ M b θ β`（Page/Landau **例外零点分类**） | ✅ 相对 GRH 无条件；**但 frontier 根本不用它**（全树 grep `psiAP_relative` = 0 命中，只用同文件的初等正交引理 `orth`）→ `GRHCharacterSum.lean:2` 是**死 import**，它把闭包从 348 撑到 481 |
| `SumIndicatorLeZsumR.lean:82` `zsumR_recip_le` | `Σ_{ρ∈zerosIn χ 0 T} zmult/‖ρ‖ ≤ C log(qT)²` | spec-Prop `ZeroCount` | ✅ frontier 用无条件的 `zeroCount_holds`（`ZeroCountHolds.lean:7`）兑现 |

**结论**：frontier 消费的**每一条** release-lib 陈述都不带 GRH / 无 Siegel 零点 / 零点自由区 / 未证猜想假设；唯一的 spec-Prop 假设 `ZeroCount` 由闭包内的无条件定理兑现。**ORIGIN.md 宣传的「截断显式公式 + 单位窗零点计数」实际来自 `ExplicitFormulaDirichletZerosRightHalf` / `ExplicitFormulaClosedStatement` / `FinsumMemLeOfSubset` / `ZeroCountHolds` / `SumIndicatorLeZsumR`，而不是被点名的那两个模块中的第一个。**

### 3.4 溯源判定

**(ii) 未评审的公开发布**。`remark.pdf` 是 4 页第一人称短文（无标题/作者元数据，正文 0 命中 arXiv/journal/referee/peer；作者自述「presents a complete argument before having mastered a massive neighbourhood around its mathematics」「decided to only present Lean」）。镜像 commit 是上游分支 `original` 的顶端，**不是 `main` 的祖先**（`main` 领先 2,228 个 commit，Apache-2.0 带 LICENSE/NOTICE，且 **481 条路径在 `main` 上 0 条存在**）。**未复算 tarball sha256**（「未改动」是镜像的声明而非我方独立核验）；**未构建**（「无 sorry/axiom」是源码级结论）。

---

---

## 4. 关闭 Wave 7B 风险 R2：`LinnikSixUnconditional` (K=6) 的深弧零点修正项 `R`

> 原始笔记 `work/notes/k6_r2_audit.md`（子代理逐行追链，120 次工具调用）。审计对象 `C:/temp/w7b_lean/lean`（`goldbach-proofs@47a698f` 只读拷贝）。

### 4.1 终审结论：**YES —— R2 关闭**

**K=6 链从不假设 `R` 小、从不假设无 Landau–Siegel 零点、从不使用 GRH。** `R` 被显式携带并**无条件**控制；例外零点由**二进稀疏机制**中性化。

### 4.2 承重链（全部 `file:line`）

| 步 | 位置 | 内容 | 假设 |
|---|---|---|---|
| 1 | `DeepThreeQuarters:6264/6278` | `exceptionalZeros` = **全体 `Re > 1/2` 的零点**；`fixedZeroTerm` 就是「R」。**Siegel 零点按定义在 R 之内** | — |
| 2 | `DeepThreeQuarters:6283` `fixed_dyadic_model` | **显式公式减去 `fixedZeroTerm`**，误差 `X^{1/2+2d}(logBudget)²(…)`；由 `unconditional_zero_model`（`:4271`）、`near_line_residues`（`:6147`）、`high_edge_residues`（`:6219`）、`unconditional_right_slice_count`（`:3379`，Jensen）搭建 | **仅 `0 < d`、`d ≤ 1/8`** |
| 3 | `Task683c:1127` `mangoldt_masked_contour_energy_le` | **`Task20c84` 唯一消费的零点修正定理**（消费点 `Task20c84:16379`） | **仅 `0 < d`、`d ≤ 1/8`** |
| 4 | `Task683c:15532` `fixedZeroTerm_eq_three` → `Task20c84:16865` `retainedCorrection_eq_three` | 修正项按高度分片 near / far / high | — |
| 5 | `Task20c84:29006` `stable_actual_model_le` | 终局不等式：**近零部分留在模型里**，只在 `E = {residual > 0}` 上被隔离 | — |
| 6 | `Task20c84:18355` `retained_near_energy_eventually_le` ← `:18251` `copies_oddPart_eventually` ← `Task683c:9061` `eventually_noSmallNearZeros` ← `Task683c:8845` `quadratic_level_le_eight_oddPart` + `:8766` `eventually_polylog_no_near_zero` | **二进稀疏**：Siegel 零点要求导子**奇部 > (log n)^B**；辅以 `Task20c84:17801` `odd_part_grid_tail` 与 `Task683c:5030` `selected_count` | — |
| 7 | `Task20c84:26233` ← `:21852` `vaughan_minor_Ioc` ← `UnconditionalMinorFiveSixths:3327` | 劣弧侧纯 Vaughan 恒等式（无零点） | — |

### 4.3 负面发现（纠正 Wave 7B 的猜测）

* **`eventual_mixed_skirt_band`（`Task683c:22843`）、`canonicalCorrection_eq_three`、`correction_energy_le_parts`、`mixedResidual_of_corrections` 均未被 K=6 消费**——K=6 只用 `Task683c` 的**引理级**接口。Wave 7B §2.8 R2 里点名的那些「带 R 一起估计」的引理其实不在链上。
* **`deep_iff_exceptional_cancellation`（`:6507`）两个方向都未被 K=6 使用**：唯一引用点在 `:6599`，位于**未被消费的冻结命题**内部。
* Wave 7B 猜测的「例外零点由带扭奇异级数地板吸收」**不成立**：`SharpSingularSeriesRatios` 的 `main_floor`/`exceptional_count`/`one_zero_floor`/`count_below_quarter` 全部未被使用，只有 `mixed_decay`（`:3869`）在链上；真正的机制是**二进稀疏**（第 6 步）。
* 两条带 `(hGRH : GRH)` 的定理（`:809`、`:841`）是**死代码**。

### 4.4 残余未读（明确声明）

1. `full_grid_bad_card_third` —— **二进稀疏核心**，是「若失败则整条证明失败」的单点。
2. `selected_count_capped` —— Ingham 零点密度。
3. `BinaryShiftThirteen:39029` `aiF.awr`。
4. `six_power_count_of_tight_budgets` 的收尾预算算术。

**评级**：🟢 K=6 在数学内容上**无条件、无弱化**（L1 命题保真 ✅ / L2 本机内核通过 ✅ / L3 源码级追链 ✅ / L4 未执行）。

---

## 5. `goldbach-proofs` #6704 检查器变更（`f122e0d`）与同期 Cut（`cfea18f`）

> 原始笔记 `work/notes/checker_6704_audit.md`（600 行，含代码引用）。

| 项 | 值 |
|---|---|
| `f122e0d` | `f122e0da08907f6221ddbd2d69b71cc4be02e5ad`，muxkin，2026-11-30 08:54:24 +0800，父 `8616b19b`，PR #6704，3 文件（+29/−2）。**自开自合（5.5 分钟），0 评审 / 0 评论** |
| `cfea18f` | `cfea18ff9cb9cbdb46d23868fb2b5e2ec33c02be`，someone114514 / committer Goldbach CI，09:20:21 +0800，父 `f122e0d`，**只新增** `lean/Conjectures/Cuts/Taska6e50b492bf9a8829d1790f1.lean`（9,211 行，仅 import `Mathlib.*`） |
| `47a698f..cfea18f` | 9 个 commit，只有 `f122e0d` 动检查器，其余 8 个是任务落地 |

**变更内容**：`lean/CheckLemma.lean:1111-1113` 把 `if consts.contains c.name then reject` 改为 `if let some prev := consts[c.name]? then if sameTheorem c prev then continue`；`deploy/jenkins/verify_proof.py:27-33` 把 `"REJECTED (redeclares):"` 从 `TAMPER_KPROOF_REJECTIONS` 删除，于是 `formal_proof.py:125` 改走 `report_diagnostic` 而非 `report_moderation(kind="tamper")`（后者在 `desk.py:2281-2289` 是**首犯永久封禁：UID + handle + 租约吊销**）。提交本身仍是 `REJECTED`。

**「identical」如何判定**（`CheckLemma.lean:113-116`）：

```lean
def sameTheorem (c l : ConstantInfo) : Bool :=
  match c, l with
  | .thmInfo c, .thmInfo l => c.levelParams == l.levelParams && c.type == l.type
  | _, _ => false
```

两侧都必须是定理；universe 参数**名表**相等；类型按**内核级 `Expr` `==`** 比较（实测 Lean 4.36.0：绑定名/注解被忽略，常量名/universe 实例/de Bruijn 索引精确比较，即 α-等价，**严格强于内核 defeq**）。**证明项 `value` 不比较**。关键：`continue` **跳过 `consts.insert`**——重复者被**丢弃而非替换**，且依赖先于叶子处理（`:1089`）、依赖的 kproof 从可信基重建，**可信副本永远胜出**。

**判定：MINOR WEAKENING（有界）**

* **接受路径：零削弱**。Stage 2（`verify_proof.py:81-224`）未动，是唯一的 `ACCEPTED` 生产者；陈述登记、内核重放、`sorryAx`/公理白名单、保留名、单文件与 import 规则全未变。四类攻击（同名弱陈述遮蔽、import 重定义常量、夹带不健全声明、隐藏真实篡改）仍被挡住。
* **封禁路径：削弱**。`redeclares` 整类失去永久封禁——且**比修复所需更宽**：该前缀同时覆盖 Lean 侧未放宽的两处（`CheckLemma.lean:1047`、`:1110` 的钉死库/defs 根），因此「用不同陈述遮蔽 Mathlib 名」现在只会被拒、不会被封，**探测成本归零**。
* **建议**：把 `redeclares` 拆成「同名同型（放行，不封）」「同名异型（保留封禁）」两类。
* `cfea18f` 的 Cut 只 import `Mathlib`，**不依赖**该放宽。

---

## 6. 09:20 CST 四链接巡检（补录）

| 链接 | 09:20 CST 状态 | 与上次记录（05:20 / 06:00）对比 |
|---|---|---|
| `Visio-Vanitas/buchstab-switching` | main **`ea6997f`**（2026-11-30 00:51:02Z = 08:51 CST，「Update acknowledgment for independent research teams」）；此前 08:20–08:51 CST 另有 `ce2f753`「update readme」、`98181f8`「fix readme md grammar errors」、`2184d57`「Revise tribute to Our Proof team in README」——**4 条纯 README 提交，0 代码变更** | **有变动**：`f6a583f → ea6997f`（NEWS_WATCH 此前未记录 ea6997f）；**新分支 `paper/ourproof-reproduction@93c4ab9`**（此前 10 分支列表中没有）；`pushed_at` 持续更新 |
| `CGandGameEngineLearner/goldbach-proofs` | `f122e0d`（#6704，08:54）→ **`cfea18f`**（09:20:21） | 之后继续落地：`5ef229a`(09:26)、`f68d192`/`4891026`(09:35)、`6d8f898`(09:42)、**`8a35a6e`(09:43:40)** |
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | main `d5de7d8`（PR #1 head `4c5f136`） | **无新增变更** |
| `https://our-proof.com/goldbach` | 估值行仍为「Codex里程碑估值 · 评估于2026年11月24日 22:51（北京时间）」、进度 **35%**（3% / 5% / 13% / 23% / 35% / 95% / 100% 七级） | **无变化**；注意：本次抓取时任务面板/排行榜/成果列表全部停在「正在读取…」（动态内容未渲染），**无法核对题目列表** |

---

## 7. 本轮新增死路 / 伪证明特征 / 可吸收技巧

### 7.1 死路与纠错（详见 `DEAD_ENDS_AND_EXPLORATIONS.md` §20）

* **8B-E1**：「Wave 7B 猜测的『例外零点由带扭奇异级数地板吸收』」——**不成立**；K=6 靠**二进稀疏**（导子奇部 `> (log n)^B`）中性化例外零点，`SharpSingularSeriesRatios` 的地板族几乎全未使用。
* **8B-E2**：「Wave 7B 点名的 `Task683c` 四条『带 R 一起估计』引理在 K=6 链上」——**不成立**；K=6 只用 `mangoldt_masked_contour_energy_le`（`Task683c:1127`）。
* **8B-E3**：「frontier 的 `ORIGIN.md` 所述『截断显式公式 + 单位窗零点计数来自 `ChebyshevPsiProgressionRelativeError`』」——**不准确**：该模块在 frontier 中是**死 import**（只用初等 `orth`），真正的解析内容来自 `ExplicitFormulaDirichletZerosRightHalf` / `ExplicitFormulaClosedStatement` / `FinsumMemLeOfSubset` / `ZeroCountHolds` / `SumIndicatorLeZsumR`。
* **8B-E4**：「`vendor/grh-compact` 与 release-lib 相互独立」——**不成立**：前者自述是 Alpöge 证明的**改写**（`Statements.lean` 与 `Main.lean` 五条定理的名称/类型逐字取自原证明）。
* **8B-E5**：`29/225` 在全部公开文献中 **0 命中**，且 GRH 下例外集 `X^{1/2}` 至今无人突破 → frontier 的声称若成立即为文献空白处的突破；**在 L2 构建 + 人工评审前不得作为事实引用**。

### 7.2 可吸收技巧（对 Track A / 工具箱）

* **8B-N1**（正面）：**高度和的精确 Ramanujan 对角恒等式**——`Σ_{q∈[D,2D)}Σ_{a<q}|Â_A(a/q+β)|² = Σ_{n,n'∈A} e((n−n')β)Σ_{q|(n−n'), q∈[D,2D)} q`，对角 `≤ 2D²|A|`、非对角三角不等式 `≤ 2D·τ|A|²`，再乘核 `(R+D+DX|β|)^{-2}` 积分。**完全不需要 β 相消**，是把「大值谱上的主项 L²」压到 `X(1/R + 1/|A|)` 的最省工具，可直接迁移到我方任何「主弧主项 + 弧高度」估计。
* **8B-N2**（正面）：**模数提升 `h → q` 的四阶矩**——`Σ_{a∈(Z/q)ˣ}|project G_a|⁴ = (φ(q)/φ(h))·Σ_{u∈(Z/h)ˣ}|G_u|⁴`（每剩余类被 `φ(q)/φ(h)` 个 `a` 命中），把「短分数四阶矩」从约化模数搬到原模数，代价仅 `h/φ(h) ≤ X^η`。
* **8B-N3**（正面）：**谱测度 Cauchy–Schwarz**——`∫_S|T|² ≤ √(meas S)·(∫_S|T|⁴)^{1/2}`，其中 `meas S ≤ 1/((λη)²|A|)` 来自 Parseval；配合「全弧四阶矩」给出 `X^{1+90r}/√|A|`。这是「任意目标集 A」版本的大值集论证，**比我方 B13 的固定谱论证更一般**。
* **8B-N4**（正面）：**墙条件对平方自由 n 恒不触发**——`p^H = n^b`（n 平方自由、p < n）强制 `b = 0`；群墙同理。⟹ 任何「按指数向量离散化的证书」只需在开胞腔上验证，墙只出现在连续积分的零测集与盒化离散化的边界格上（用 `allowance` 支付）。
* **8B-N5**（工程）：**`sameTheorem` 用内核级 `Expr ==`（α-等价）+ 丢弃重复者**，是「跨模块同名定理」去重的正确实现范式；我方 KProof/检查器若做同类放宽应照此实现，并保留「同名异型」的封禁。

---

## 8. 未审计缺口（明确声明）

1. frontier **未做 L2 构建**（Wave 6C 遗留：最小闭包 677 模块 + Mathlib `0df444a`；`heavy` 证书 29 GB；证书需 `maxRecDepth 20000`/`maxHeartbeats 0`）。本轮全部 frontier 结论是**源码级**。
2. frontier 未逐行读：`DoubleSieve5TypeI2Shell{Refinement,Fourth,Dual,PoissonLattice,PoissonScales,Masks,Mobius,Twists,Stratum,Charts,Integrals,RetainedMoments,MixEnergy,Multiplier,…}`（约 5k 行）、`DoubleSieve5ShortMoment`（四阶矩）、`DoubleSieve5LocalFourier*`（`localFourier`）、`DoubleSieve6Pieces{Assembly,FrozenIdentity,Bare*,Weights,TypeI,Sums,Intervals}`（权重→盒的分解）、`DoubleSieve6Mean*`（`sharpScore_mean`/`classEstimate` 的证明体）。
3. **证书的均值（`margin ≤ net`）未被我方独立重算**：它需要 `NetBounds` 的精确行列式体积 + Grundmann–Möller 求积 + 显式尾界；本轮只独立复核了**逐点部分**（见 §9）。
4. `vendor/grh-compact`（795 模块）与 `lsernau/grh-lean` 的数学有效性仍未审计（Wave 7A 记的 `FrontierNoSiegelZero` 谱系）。
5. K=6 侧：`full_grid_bad_card_third`、`selected_count_capped`、`aiF.awr`、`six_power_count_of_tight_budgets` 收尾算术（§4.4）。
6. **L4（第二内核 / `lean4lean` / `nanoda`）对任何对象均未执行**。
7. release-lib：tarball sha256 未复算；未构建（源码级 0 禁用构造）。

---

## 9. 复现

| 文件 | 内容 |
|---|---|
| `workspaces/job_2beebebf/job_2beebebf_att_1/work/scripts/wave8b_cert_pointwise.py` | **独立复核 compact225 证书的逐点部分**（从 `DoubleSieve6Data225Tables.lean` 解析网格与四张表，重实现 `Grid.bin/primeCell/Table.score/ResidualState/Chain.eval/corrected/tensorValue`）：(T) 6,605 个开类型上 `max state.left = 2.0 ≤ peak = 6` **PASS**；(S) 2,417 个非 (素,素) 型对 `tensor ≤ 0` **0 违例 PASS**；(S2) 109 个墙邻域型对 **0 违例 PASS**；`tensor(prime,prime) = 1.0`；访问到 220 个不同 `(k, D1..D4)` 分向量（非退化）。原始输出 `work/out/cert_pointwise.out` |
| `work/notes/prior_art_notes.md` | 先验检索闸门（16 页取回、约 35 组查询，逐条标注是否取回核验） |
| `work/notes/release_lib_audit.md` | 481 模块审计（克隆核验、sha256 481/481、闭包 = manifest、0 禁用构造、关键陈述、溯源） |
| `work/notes/k6_r2_audit.md` | K=6 R2 追链（承重链 7 步 + 负面发现 + 残余缺口） |
| `work/notes/checker_6704_audit.md` | #6704 检查器审计（600 行，含 `sameTheorem` 代码与四类攻击场景） |
| `out/previews/wave8b_scorecard.png` | 记分卡预览 |

运行方式：`python -I wave8b_cert_pointwise.py <path>/DoubleSieve6Data225Tables.lean`。
临时克隆 `C:/temp/w8b_rh`（riemann-hypothesis 镜像）、`C:/temp/w8b_gp`（goldbach-proofs）由本作业创建，交付后清理。
