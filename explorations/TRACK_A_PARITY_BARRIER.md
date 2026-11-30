# Track A · 奇偶性障碍与 1+1 突破路径探索

> **Attempt**：`job_m78_track_a_parity_att_1`（MiniMax-M78 max） · **contract_rev** 3 · **日期** 2026-11-29
> **主目标**：最终攻克 1+1（哥德巴赫猜想） · **次目标**：发明新的数学工具
> **铁律**：任何方向深入推导前先做全网先验检索（Prior-Art Search Gate）——本文件每条路径都附检索记录。
> **配套文件**：`DEAD_ENDS_AND_EXPLORATIONS.md`（死路档案，含山东大学路线）· `scripts/`（4 个可复跑数值脚本）

---

## 0. 摘要（TL;DR）

1. **Visio-Vanitas 的 1+2 形式化证明已被拆解到"预算"级别**。其渐近尾段（East Track，`N ≥ 10^25000`）的认证不等式是陈氏切换平衡

   $$A_N(z)-\tfrac12 U_N(z,y)-\tfrac12 B_N(z,y)-S_{\mathrm{sq}}(N,z,y)>0,\qquad z=\lceil N^{1/11}\rceil,\ y=\lceil N^{1/3}\rceil,\ D_A=\frac{\sqrt N}{10^5(\log N)^2},$$

   认证余量为 `0.1900 − 0.1844 = 0.0057·N·V(z)`。**本 Attempt 独立复算了这条预算链**（脚本 ①），与论文标称值完全一致。

2. **从 1+2 到 1+1 的精确卡点已被定位为四个互相等价的表述**（§3）：
   - **(A) 组合权重鸿沟**：把 `½` 提到 `1` 是 1+1 的必要条件，而主项预算给出的**临界系数** `c* = main(A)/main(U) ≈ 0.619`（论文预算）/`0.656`（全参数最优，恰好落在论文选的 `α = 1/11`）。`½ < c* < 1`：差 0.62–0.66。
   - **(B) 筛法下界极限**：`s_A = log D_A / log z`；1+1 需要 `z ≈ N^{1/2}` ⇒ `s_A → 1`，而线性筛下界 `f(s) = 0 (s ≤ 2)`；**即使 Elliott–Halberstam（θ=1）也只给 `s = 2` ⇒ `f(2) = 0`**。
   - **(C) 平衡半素数开关不存在**：`B₂ = Σ_{y≤p₁≤p₂} 1_{N−p₁p₂ 素数}` 就是原问题本身；其解析形式是平衡型 Type-II 和 `Σ_{m,n~N^{1/2}} α_m β_n Λ(N−mn)`。**GRH 只覆盖 `μ < 1/3`，Bombieri–Vinogradov 只覆盖 `μ > 1/2`，平衡带 `μ ∈ [1/3, 1/2]` 无任何已知工具**（脚本 ④：平衡点误差 `N^{5/4}` vs 主项 `N`）。
   - **(D) 奇偶性破缺的唯一落点**：脚本 ① 证明——**若**上界筛能突破线性筛（`F ≡ 1`），则 `c*_perfU` 最大 `1.187 > 1`，即 1+1 在该架构内**只差"对切换序列 A_q 的奇偶性破缺上界"这一条输入**。这与 Huang–Li（arXiv:2005.03811）的 `EH(θ) + EH_μ(θ′), θ+θ′ > 1 ⟹ 1+1`、Ford–Maynard（arXiv:2407.14368）的 Type-I/II 定量奇偶性障碍**完全同构**。

3. **提出 4 条经先验检索过滤的启发式攻关假设**（§4），每条都推导到当前边界或撞墙处，并附数值自检：
   - **H-A**（新工具/负面结果）：把仓库已形式化的 `Barriers.adversarial_*_balance_nonpos`（Ω ≥ 3 障碍）升级为 **Ω ≥ 2 的 1+1 No-Go 定理**，并用脚本 ① 的预算扫描给出可形式化的数值证书。
   - **H-B**（渐进式突破）：在 k2 架构内做 **(1+a) 程序**（`N = p + rq, r ≤ q^{a−1}`），给出可认证阈值；脚本 ② 独立复算了 SolveAtHome #6272 的全部公开算术（`a* = 1.742262`、`ε* = 9.0074×10⁻⁴`），并证明 **固定预算下 `a → 1` 代价发散**（`t₃(τ) ~ −2/(1−τ)`）。
   - **H-C**（条件性路线）：**Huang–Li Möbius 路线**——GRH 给出 `θ = 1/2` 的显式版，缺口精确地等于 **`EH_μ(θ′ > 1/2)`**（Möbius 扭 Elliott–Halberstam）；先验检索确认 `Σ Λ(n)μ(N−n)` 在 GRH 下只有 `O(N)` 无节省（Murty–Vatwani 2017 把它列为奇偶性障碍的核心未解量）；Cantarini（arXiv:2607.09110）给出 **GRH + 弱 Gonek–Hejhal ⟹ 加权平均版 EH_μ**。
   - **H-D**（谱/零点路线）：**GRH + Montgomery 配对相关**；脚本 ③ 验证零点字典系数 `|B(ρ,ρ)| = √(π/γ)`（Stirling 预言，4 位吻合）、`1/(ρρ′)` 权使矩阵 Hilbert–Schmidt（`λ_max → 1.89×10⁻³`）、无权矩阵迹类失败（`λ_max ~ √K`）；并数值检查 Hexagon 2611.00788 的"相邻 Buchstab 密度差"机制——**非零但指数衰减**（`u=5` 处仅 `3.8×10⁻⁶`），这是该反驳最脆弱的一环。

4. **山东大学（李嘉旻–刘建亚）路线**已按用户确认与网上反驳归档为 **DEAD END**，详见 `DEAD_ENDS_AND_EXPLORATIONS.md` §1（含证据强度分级与反向证据）。

---

## 1. 先验检索闸门记录（Prior-Art Search Gate）

> 检索时间：2026-11-29。工具：WebSearch / WebFetch / curl。**每条拟探索路径先检索、再推导**。

| # | 检索方向 | 关键查询 | 命中结论（用于排雷/定位） | 对本 Attempt 的影响 |
|---|---|---|---|---|
| 1 | 山东大学路线是否已被证伪 | `山东大学 刘建亚 李嘉旻 哥德巴赫猜想 证明 错误`、`Li Jiamin Liu Jianya Goldbach proof error arXiv`、`"Failure of the Li–Liu spectral hypothesis" Dirichlet GRH` | arXiv:2606.05224（1+1.9，无条件，v2 2026-08-08，66 页，0 引用）；《A Conditional Proof of the Goldbach Conjecture》（2026-11-13，GRH + 谱假设 S 或 R）；**Hexagon 2611.00788**（2026-11-21，AI 生成）声称 R 在 Dirichlet GRH 下失败；**SolveAtHome #6272**（2026-10-27）把 1+1.745 扩展判为 CATEGORY C；头条评论指谱假设可能循环 | 归档为 DEAD END（§1 死路档案）；**其"条件性证明"的数学骨架被复用为 H-D 的先验** |
| 2 | 奇偶性障碍的精确定量 | `Ford Maynard arXiv 2407.14368 parity problem sieve Type I Type II` | Ford–Maynard《On the theory of prime-producing sieves》：一次性消耗全部 Type I/II 信息的非迭代筛；**Thm 2.1 给出满足非平凡 Type I/II 但 `a_p = 0` 的序列**；Thm 2.2 给出 `γ+ν > 1` 的充要判据 | 把"1+1 需要什么"精确表述为**能注入多少 Type-II 信息**（§3.3、§4 H-C） |
| 3 | 最干净的条件性 1+1 路线 | `does Elliott-Halberstam conjecture imply Goldbach parity problem asymptotic sieve` | **Huang–Li（arXiv:2005.03811）**：`EH(θ) + EH_μ(θ′)`，`θ+θ′ > 1 ⟹ 充分大偶数 1+1`；BV 给 `θ<1/2`，故只需 `EH_μ(θ′>1/2)`；Pan（1982）分解中 `R₃` 是硬项；**Murty–Vatwani（JNT 2017）**对孪生素数同理 | H-C 的直接依据；`EH_μ` 是唯一缺口 |
| 4 | Möbius 扭一侧的最新进展 | `Cantarini arXiv 2607.09110 Lichtman Möbius twisted Elliott-Halberstam 2026` | **Cantarini（arXiv:2607.09110，2026-07-10）**：GRH + 弱 Gonek–Hejhal ⟹ Sobolev 权下 `0<θ<1` 全范围 / Hölder–Zygmund 权下 `θ ≥ 1/2 − 2ε` 的对角 Möbius 扭 EH 平均；Moya（Zenodo 21939906，2026-08-14）指出 Huang–Li 大除数重排中的"移动截断"缺失并修补 | H-C 的"半成品"输入：平均版已有条件结果，**逐 q 的一致版仍缺** |
| 5 | `Σ Λ(n)μ(n+h)` 是否有非平凡界 | `sum Lambda(n) mu(n+h) Titchmarsh divisor problem Möbius disjointness` | **无任何非平凡界**；Murty–Vatwani 把孪生素数渐近**等价**于该和；Titchmarsh 除数问题的 `τ` 版本有渐近（Titchmarsh/Linnik/BFI/Fouvry），`μ` 版本没有 | H-C 的墙：GRH 下只有 `O(N)`（脚本 ③ 的可和性分析支持这一判断） |
| 6 | 渐近筛的精确条件 | `Bombieri Friedlander Iwaniec asymptotic sieve level of distribution D^{1/2} bilinear` | BFI 渐近筛需要**分布水平 `D` + 双线性（Type-II）估计**，结论只在 `z ≤ D^{1/2}` 有效 | 1+1 需要 `z = N^{1/2}` ⇒ `D ≥ N`：**筛法路线在 GRH/BV 下到顶**（§3.2） |
| 7 | 零点—哥德巴赫字典 | `Languasco explicit formula Goldbach zeros double sum Euler beta function` | Languasco–Zaccagnini（Proc. AMS 2012）、Cantarini（arXiv:1711.08610、1801.08475）：`B_z(a,b)` **不完全 Beta 函数** + 零点对双重和；Cantarini 明言"双重级数的绝对收敛性不明显，是未来课题" | H-D 的数学骨架；脚本 ③ 数值确认系数衰减与可和性 |
| 8 | 配对相关能否给出 1+1 | `Goldbach conjecture pair correlation of zeros Montgomery conditional proof` | **《A pair correlation hypothesis and the exceptional set in Goldbach's problem》（Mathematika 43 (1996) 349–361）**：Montgomery 猜想只给出**例外集**界；无"配对相关 ⟹ 1+1"的已知结果 | H-D 定位为"例外集 → 全称"的新一步，**不是已知定理的推论** |
| 9 | 函数域类比 | `Bary-Soroker Goldbach function fields GRH sum of two irreducible` | **Bender（arXiv:0809.4381）**：大 `q` 下 `F_q[t]` 元素可表为两个不可约多项式之和；Bary-Soroker 的 GRH 条件不可约值结果 | 类比支持"水平 1（EH）+ 双线性"是自然充分条件，与 Huang–Li 一致 |
| 10 | 显式陈氏阈值（避免重造轮子） | 论文引言 + `explicit Chen theorem Yamada Bordignon Johnston Starichkova` | 无条件显式阈值：Yamada 2015 `exp(exp(36))` → **Bordignon–Johnston–Starichkova 2025 `exp(exp(32.7))`**；**Johnston–Starichkova 2022**：GRH 下全偶数 `N = p + P₃₁`；Oliveira e Silva–Herzog–Pardi 2014 验算到 `4×10¹⁸` | 确认 Visio-Vanitas 的贡献定位（**GRH 下把 `P₃₁` 压到 `P₂` 并覆盖全偶数**），也确认 `SmallEvenPremise` 是标准做法 |
| 11 | Visio-Vanitas 是否有公开评审 | `Visio-Vanitas buchstab-switching Lean 4 Chen theorem 1+2 formalization review` | **无任何公开评审/复现报告/Issue 讨论**；同期独立工作：Our-Proof（`The-global-1-plus-2-Goldbach-conjecture`）、**`subfish-zhou/goldbach-lean`（声称无条件形式化陈氏 1+2 + Li–Liu 1+1.9 + Wu 1+1.8938）** | 本库**不采信任何未独立构建的"已形式化"声明**；§2.6 给出第三方审计清单 |
| 12 | 2026-11 最新动态 | `哥德巴赫猜想 2026年11月 最新进展 1+1 证明 争议` | 强猜想**仍未被无条件证明**；2026-11-12 三元（弱）哥德巴赫被 Claude 形式化（19.4 万行，零 sorry，修补 Helfgott 11 处）；2026-09 "刘维尔版哥德巴赫"被误传为 1+1 突破；arXiv 2611.09007 自述有漏洞 | 避免误判"已被攻克"；Track A 仍以 1+1 为开放目标 |
| 13 | **已有最优界**（用于对照，避免重造轮子） | 汇总自各来源 | 分布水平：Bombieri–Vinogradov `θ<1/2`（无条件）；**Polymath8b `θ = 1/2 + 7/300`**（well-factorable 权，Zhang/Maynard/Tao）；BFI `4/7`；EH（猜想，`θ=1`）；**Friedlander–Granville：EH 在端点 `θ=1` 处已知失败**（对一般序列）。显式陈氏：`exp(exp(36))`（Yamada 2015）→ `exp(exp(32.7))`（BJS 2025）；GRH 全偶数 `p+P₃₁`（Johnston–Starichkova 2022）→ **`p+P₂`（Visio-Vanitas 2026-11）**；数值验证 `4×10¹⁸`（Oliveira e Silva–Herzog–Pardi 2014）。例外集：GRH 下 `E(X) ≪ X^{1/2+ε}`（仓库 `1+1/` 给出显式 `3√X log³X`） | 任何新提案必须先对照这张表；**"水平 > 1/2"是当前唯一被严格推进过的方向（Polymath8b），但 `s = 2θ ≈ 1.047 < 2`，对 1+1 无用** |

---

## 2. Visio-Vanitas 1+2 形式化证明结构拆解

### 2.1 仓库状态与两个指定提交

| 项 | 值 |
|---|---|
| 远端 | `https://github.com/Visio-Vanitas/buchstab-switching`（本地 `D:/hajimi/buchstab-switching`） |
| `origin/feat/k2-pure-grh-v436` | `e30b263`（"Show the Chinese README by default…"）——**k2 v2 发布线** |
| `origin/main` | `74ba3d5`（"Update README.md"）——在其上叠加中文优先 README + 论文 PDF + `paper/*.py` 复现脚本 |
| 证明锁定提交 | `c47c50856b`（"Formalize the all-even 1+2 theorem under Dirichlet GRH and the finite Goldbach verification"） |
| 两分支关系 | `v436` 与 `main` 的共同祖先 `ddeaeef`；`main` 相对 `v436` 多 6 个提交（`c47c508`/`81bcb66`/`c7782ac`/`e20fa75`/`74ba3d5` + `9fdb2b2` 合并）；差异集中在 README、`paper/`、`k3/scripts`、`k4` 工具链，**k2 证明本体一致** |
| 规模 | `k2/`：`6,960` 个 `.lean`、`599,884` 行、`6,953` 个 `.olean`；入口传递依赖 `6,755` 个模块 |

### 2.2 顶层定理与前提（`k2/Challenge.lean` + `AllEvenOnePlusTwo.lean`）

```lean
-- Challenge.lean（仅依赖 Mathlib；四个 GRH 谓词逐字取自 lsernau/grh-lean @ 72fead1）
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

def AllEvenPrimePlusAlmostPrime (K : ℕ) : Prop :=
  ∀ N : ℕ, 4 ≤ N → Even N → ∃ p m : ℕ, p.Prime ∧ 0 < m ∧ N = p + m ∧ Ω m ≤ K

theorem chen_above_4e18_pure_grh            -- N ≥ 4·10^18，仅 GRH
theorem all_even_one_plus_two_pure_grh      -- N ≥ 4，GRH + External.SmallEvenPremise
```

**关键事实**（已逐字核对源码）：
- `chen_above_4e18_pure_grh` 的**唯一**前提是 `External.DirichletLNonvanishingRightOfHalf`；`all_even_*` 另加 `External.SmallEvenPremise`（`4 ≤ N < 4×10¹⁸` 的经典二元验证，对应 Oliveira e Silva–Herzog–Pardi 2014）。`CitedPremises.smallEven_below_200` 在内核中直接证完 `[4, 200)`（`by decide`，零 `native_decide`）。
- 仓库同时给出 `CitedPremises` 层的三组等价（`upstreamGRH_iff_dirichletLZerosOnLine` 等），把"右半平面非消失"与"零点落在临界线"在内核中打通。
- 与 `lsernau/grh-lean` 的 GRH 陈述**逐字对齐**并由 `AxiomsCheckK2.lean` 以 `Iff.rfl` 核验五个谓词的定义同一性（247 组公理清单，仅 `[propext, Classical.choice, Quot.sound]`）。

### 2.3 四区间无缝拼接

| 区间 | `log N` | 方法 | 前提 |
|---|---|---|---|
| `[4, 4×10¹⁸)` | `< 42.83` | `External.SmallEvenPremise`（`[4,200)` 内核直证） | 经典有限验证 |
| `[4×10¹⁸, 10¹⁶⁰⁰]` | `[42.83, 3685]` | `FiniteSlabs/`：**1,885** 个精细单元（1,296 二次权 + 589 线性权）、18 个分块、**264** 个 rounded 证书分片、3,440 个素数网格 bin（9,950,345 个 ≤ 178,482,300 的奇素数由 16 个 SWAR 分片内核验证） | 仅纯 GRH |
| `[10¹⁶⁰⁰, 10²⁵⁰⁰⁰]` | `[3684, 57600]` | `CoarseLinearBridge`：**551** 个粗单元（242 个纯内核证书） | 仅纯 GRH |
| `[10²⁵⁰⁰⁰, ∞)` | `≥ 57564.6` | `TailPureGRH/EastTrackClosure`：Bochner–Weil/Cesàro 显式公式 + 两阶段双线性 BJS 筛 + 平滑 `B`-集色散 | 仅纯 GRH |

端点桥由精确二进 Taylor 界保证零缝隙：`e^{42.83} < 4×10¹⁸`、`e^{3684} < 10¹⁶⁰⁰ < e^{3685}`、`10²⁵⁰⁰⁰ < e^{57600}`。

### 2.4 East Track 的数学骨架（1+2 的"预算"全貌）

**(i) 陈氏切换平衡**（`WeightedSmoothedSwitching.lean`，定理 `exists_prime_add_omegaMult_le_two_of_weighted_switchingWithS4_pos`）：

$$A_N(z)-\tfrac12 U_N(z,y)-\tfrac12 B_N(z,y)-S_{\mathrm{sq}}(N,z,y)>0\ \Longrightarrow\ \exists\,p:\ \Omega(N-p)\le 2,$$

其中 `W(n) = smoothedPrimeWeight(Φ_Boch, N, n)` 是支撑在 `[N/50, 49N/50]` 的 Bochner 平滑权；`A_N(z)` 是被 `P_N(z) = {q < z 素数, q ∤ N}` 筛剩的平移素数；`U_N = Σ_{z≤q<y, q∤N} A_{N,q}(z)` 是**中素数上界和**；`B_N` 是**切换后的三重素数和**（`z ≤ p₁ < y ≤ p₂ ≤ p₃`）；`S_sq ≤ (47/10)·N log N/(z−1)`。

> **组合学（1+2 的 ½ 权重从何而来）**：若所有幸存元都满足 `Ω ≥ 3`，则每个都有中素因子 `p₁ ∈ [z, y)`（因 `p₁³ ≤ N`）。记"≥2 个中素因子"的元集合为 `M₂`、"恰 1 个中素因子"的为 `M₁`，则 `U ≥ 2|M₂| + |M₁|`，而 `B` 覆盖 `M₁`，于是 `½U + ½B ≥ |M₂| + |M₁| = A`，与 `A − ½U − ½B > 0` 矛盾。**`Ω = 2` 的元（半素数）只被惩罚 ½（若 `p₁ < y`）或 0（若 `p₁ ≥ y`）——这正是 1+1 缺的那一半。**

**(ii) 两阶段双线性 BJS 线性筛**（`TailPureGRH.lean` 2,864 LOC + `BonferroniPreSievedRI.lean` 2,221 LOC）：把 `P_N(z)` 在 `z₀ = 10²⁸` 处切开。
- Stage 1（`[3, 10²⁸)`）：Bonferroni 预筛 `(q₁,p_*,m) = (11,1009,3)` + BJS 线性筛 `ε₁ = 1/75`、`s₀ = 13`（`D₀ = 10³⁶⁴`）；`e²h_bjs(13) ≤ 3.9×10⁻⁶` 把 `C₁(1/75) ≤ 14,100` 压到 `7.4×10⁻⁴`；`err_{1,L}, err_{1,U} ≤ 0.00172`。
- Stage 2（`[10²⁸, z)`）：`ε₂ = 71/10⁸`、`C₁,C₂ ≤ 3,680`；`D_{L2} = D_A/10³⁸⁸`、`D_U = D_A/10³⁸⁵`；`err_{2,L} ≤ 0.00027`、`err_{2,U} ≤ 0.00262`。
- 合成：`err_L ≤ 0.00376`、`err_U ≤ 0.00640`（`twoStage_calibrated_totient_bounds`）。
- 论文明确指出**单阶段 BJS 的"常数地板"**：`ε₁C₁(ε₁)e²h_bjs(s_q)` 在 `s_q → 1.64`（`q` 接近 `y`）时过大——两阶段就是为绕过它。

**(iii) 128 面板主项下界**（`BuchstabQuadrature1p2.lean`）：`[1/11, 1/3]` 的 3 层 128 面板有理分割，`θ_U = 0.4830`、`β = 0.090910`；`panelMainSumQ ≤ 0.8006`、`panelLogSumQ ≤ 0.6500`、`panelFSumQ ≤ 101.30`；`f(s_A) ≥ 0.9986 (s_A ≥ 5.30)`：

$$\mathrm{Main}\bigl(A-\tfrac12U\bigr)\ \ge\ (0.9986-0.8006-0.00376-0.65\times0.00640-10^{-7})\,N V(z)\ \ge\ 0.1900\,N V(z).$$

**(iv) `B`-集 Selberg `Λ²` + 半素数双线性色散**（`SmoothedBSetDispersion.lean` 12,421 LOC）：`ξ = ⌊N^{0.248}⌋`（`D_B = ξ² ≤ N^{0.496}`）、`R₀ = ⌊N^{0.004}⌋`；64×32 内核求积给出 `Σ_{bTriples} W ≤ 0.5595 N`；`C_J ≤ 10¹⁴`；`V(y)J(y,ξ) ≥ 0.4141`；`V(z)/V(y) ≥ 3.665`：

$$\tfrac12 B_{\mathrm{ub}}\ \le\ \tfrac12\Bigl(\frac{0.5595}{3.665\times0.4141}+0.0001\Bigr)N V(z)\approx 0.18438\,N V(z).$$

**(v) 一行闭合**（`EastTrackClosure.lean`，21 LOC）：`0.1900 − 0.185 = 0.005 N V(z)`，未舍入前 `0.00570208`；Bochner 显式公式 + 平方可除余项 `≤ 0.025 N/log N`，净余量 `0.01 N/log N`（`10000/1000000`）。

### 2.5 West Track（有限区间，2,436 个内核单元）

- 精细段 `[42.83, 3685]`：1,814 个单元在 `[42.83, 922]`（1,296 二次权 + 518 线性权），71 个线性单元在 `[922, 3685]`；`CoverBridge.lean` 粘合 18 个分块。
- 三处"解析严格性修复"值得注意（它们是**形式化才会暴露**的问题）：① 停止树精确最坏权 `max|w_T(n)| = 1014`（1,556 棵树，611 节点 DAG）；② 折叠头删除单调性 `(p−2)^{1−σ}(2−3/p)^σ ≥ 1 > (p−2)/(p−1)`；③ **GRH Poisson 零点密度的原始常数在 `α ≥ 27/20` 时为负**（`−0.2817`、`−1.2065`），必须**钳位** `clampedGAlpha(α) = max(0, …)`——最薄单元 `[59.3125, 59.31640625]` 的余量因此从 `1.19×10⁻⁵` 降到 `1.06×10⁻⁵`。
- 3,440 个素数网格 bin 的三区认证：Zone 1（`u ≤ 19`，SWAR 位掩码，9,950,345 个奇素数）、Zone 2（`u ∈ [19,118)`，原生纯 GRH Schoenfeld 界 `|ψ(x)−x| ≤ (199/5000)√x log²x`）、Zone 3（`u ≥ 110/118`，尖锐 Cesàro 显式公式 + 双次分部积分"离散 Wronskian"望远镜消去边界项）。

### 2.6 可信性声明与**第三方审计清单**（本 Attempt 未构建，仅静态审阅）

仓库声明：零 `sorry`（除 `Challenge.lean` 的签名占位）、零自定义 `axiom`、零 `native_decide`、零第三方 Lean 依赖；`AxiomsCheckK2.lean` PASS（247 组）；`quick_verify.py` 4/4；`leanchecker -v` PASS（5.55s）；`leanexport` 151,053 条定理记录（5.67 GB）。

**独立审计应优先检查的 6 项**（按风险排序）：
1. `External.SmallEvenPremise` 是**显式外部前提**（`[200, 4×10¹⁸)` 未在 Lean 内证明）——"全偶数"结论依赖它；`[4,200)` 已在内核。
2. "零外部文献前提"是否覆盖 `SmoothExplicitFormulaLiteraturePremise`：k2 README 列出 `bochnerKernel`/`polySplineKernel` 两条**无文献前提**的射线（`10²⁸⁷`–`10⁶⁰⁸`），但 `Parzen` 保守射线仍用"标准引用的显式公式前提"；需确认 `chen_above_4e18` 的依赖锥里**没有** `SmoothExplicitFormulaLiteraturePremise`。
3. 有限段证书的"外向舍入"是否真的保守（`SciHi` 10 位归一化、`SCALE = 10¹⁰`、rounded 分片的 `groupSharpFromProfRounded`）。
4. `clampedGAlpha` 钳位后的全部单元余量是否仍为正（最薄 `1.06×10⁻⁵`）。
5. 两阶段筛的模数上限 `D_A`/`D_U` 与平方自由性保持（`twoStage_calibrated_totient_bounds`）。
6. 依赖锥的**公理审计**是否包含全部 264 个 rounded 分片（v1 曾把它们留作显式前提）。

> 本库立场（沿用 `INDEX.md` §3.3）：**未独立构建 = 未核验**。`subfish-zhou/goldbach-lean` 的"无条件形式化陈氏 1+2 + Li–Liu 1+1.9"声明同样未核验，二者与 Visio-Vanitas 互为独立对照，最有价值的下一步是**至少独立 `lake build` 其中一个**（见 §7）。

---

## 3. 从 1+2 到 1+1 的精确卡点

### 3.1 卡点 A：组合权重 `½ → 1`（**最直接的卡点**）

1+1 要求每个 `Ω(N−p) ≥ 2` 的幸存元被惩罚 **≥ 1**，而陈氏组合学只保证 `Ω ≥ 3` 的元被惩罚 ≥ 1。于是权重必须从 `½` 提到 `1`，预算变为

$$\mathrm{Main}(A-U)\ \ge\ (0.9986-2\times0.8006-0.00376-0.65\times0.00640-10^{-7})\,N V(z)\ =\ -0.6105\,N V(z)\ <0 .$$

**临界系数**（脚本 ①）：

$$c^*=\frac{\mathrm{main}(A)}{\mathrm{main}(U)}=\frac{0.9986-0.00376-0.00416-10^{-7}}{2\times0.8006}=\mathbf{0.618711}.$$

全参数扫描（`α = log z/log N`，`D = N^{1/2}`）：

| `α` | `s_A` | `main(A)=f(s_A)` | `main(U)` | `c*` | `c*_perfU`（假想 `F≡1`） |
|---:|---:|---:|---:|---:|---:|
| 1/24 | 12.00 | 1.000000 | 2.080599 | 0.4806 | 0.4809 |
| 1/16 | 8.00 | 1.000000 | 1.709811 | 0.5849 | 0.5974 |
| **1/11** | **5.50** | **0.999556** | **1.524744** | **0.6556** | 0.7693 |
| 1/10 | 5.00 | 0.998242 | 1.523876 | 0.6551 | 0.8291 |
| 1/9 | 4.50 | 0.993630 | 1.548191 | 0.6418 | 0.9044 |
| 1/8 | 4.00 | 0.978354 | 1.595627 | 0.6131 | 0.9975 |
| 1/7 | 3.50 | 0.932560 | 1.638015 | 0.5693 | 1.1006 |
| 1/6 | 3.00 | 0.823030 | 1.646060 | 0.5000 | 1.1874 |

- **`max_α c* = 0.6556`，恰好在论文选的 `α = 1/11`**——即 k2 的参数选择已是该架构的近最优点（模型 `main(U) = 1.5247` vs 论文认证 `1.6012`，差 `−4.8%`，来自 BJS 误差包络）。
- **`c*` 的上界有初等解释**：即使上界筛完美（`F ≡ 1`），`main(U)/main(A) = log(y/z) = log(1/(3α))`，故 `c*_ideal = 1/log(1/(3α))`；`c*_ideal ≥ 1` 要求 `α ≥ 1/(3e) = 0.1226`，但此时 `s_A = 1/(2α) ≤ 4.08`、`f(s_A) < 1`，且 `U` 的高端 `s_q = (1/2−1/3)/α → 1`、`F(s_q) → 2e^γ ≈ 3.56`——**上界筛的奇偶性膨胀**把 `c*` 压回 `< 1`。
- **结论（No-Go）**：在"线性筛主项 + 分布水平 `D ≤ N^{1/2}`"的筛法锥内，**任何参数选择都无法把权重提到 1**。`½` 不是技术细节，而是奇偶性障碍在该架构中的精确落点。

### 3.2 卡点 B：筛法下界 `s_A > 2` 与 `θ = 1/2`

- 下界筛 `f(s) > 0 ⟺ s > 2`；`f(3) = 0.823030`、`f(4) = 0.978354`、`f(5.3) = 0.999222`（脚本 ①，与论文 `f(s_A) ≥ 0.9986 @ s_A ≥ 5.30` 一致）。
- 1+1 需要把 `z` 提到 `N^{1/2}`（幸存者即素数），此时 `s_A = log D_A/log z → 1`，`f = 0`。
- **即使 Elliott–Halberstam（`θ = 1`）也只给 `s = 2`，`f(2) = 0`**。这是"EH 不蕴含哥德巴赫"的标准表述；Huang–Li 证明必须**额外**加 `EH_μ`（`θ + θ′ > 1`）。
- BFI 渐近筛同样要求 `z ≤ D^{1/2}` ⇒ 1+1 需要 `D ≥ N`。
- 因此**任何"更好的筛法常数"路线在 GRH/BV/EH 下都到顶**（与 Ford–Maynard 的结论一致：最优界跳跃式不连续、构造性反例证明不可改进）。

### 3.3 卡点 C：平衡半素数开关 `B₂` 不存在 = Type-II 空缺带

要在 k2 架构内做 1+1，必须新增一项

$$B_2=\sum_{y\le p_1\le p_2,\ p_1p_2\le N} W(N-p_1p_2)\,\mathbf 1_{N-p_1p_2\ \text{素数}}$$

并把 `U` 的权重提到 1。`B₂` 的**主项**在 `A`-单位下是 `O(1/log N)`（可忽略），但**没有筛法上界能证明它小**：其解析形式是平衡型 Type-II 和。脚本 ④ 的指数账：

| 工具 | 误差指数 `e`（`误差 ~ N^e`，需 `e<1`） | 覆盖 |
|---|---|---|
| GRH 逐模绝对值 | `3μ/2 + 1/2` | `μ < 1/3` |
| Bombieri–Vinogradov 平均 | `3/2 − μ` | `μ > 1/2` |
| 大筛 + Cauchy–Schwarz | `μ/2 + max(2μ,1)/2 + 1/2` | 无（`μ ≤ 1/2` 时恒 `> 1`） |

**平衡点 `μ = 1/2`：GRH 给 `N^{5/4}`、BV 给 `N^{1.0}`（恰好等于主项）、大筛给 `N^{5/4}`——`o(N)` 不可达。**
这与 `goldbach-work` 的 `frontier-type2-dyadic-matrix` (3,3) 格点自述"筛法奇偶性障碍本源"、Ford–Maynard 的 `γ + ν > 1` 判据、以及 INDEX.md §3.1 的三道障碍**是同一件事**。

### 3.4 卡点 D：奇偶性障碍的精确形式（先验文献已定量）

| 表述 | 出处 | 内容 |
|---|---|---|
| Selberg 奇偶性 | Selberg 1949 | `1 ± λ(n)` 有相同的 Type-I 整除信息，素数含量截然不同 |
| 渐近筛的极限 | Bombieri；BFI 1989 | 分布水平 1 下 `Λ_k` 加权对象在 `k ≥ 2` 有渐近；`k = 1` 只能夹在 `0` 与期望值的 2 倍之间 |
| 定量版 | **Ford–Maynard, arXiv:2407.14368** | 非迭代筛一次性消耗全部 Type I/II 信息；**Thm 2.1**：存在满足非平凡 Type I/II 但 `a_p ≡ 0` 的序列；最优界跳跃式不连续 |
| 最干净条件路线 | **Huang–Li, arXiv:2005.03811** | `EH(θ) + EH_μ(θ′)`，`θ + θ′ > 1 ⟹ 1+1`（充分大）；BV 给 `θ<1/2` ⇒ 只需 `EH_μ(θ′>1/2)`；硬项是 Pan 分解的 `R₃` |
| Möbius 扭一侧 | **Cantarini, arXiv:2607.09110** | GRH + 弱 Gonek–Hejhal ⟹ Sobolev 权全范围 / Hölder–Zygmund 权 `θ ≥ 1/2−2ε` 的**对角** Möbius 扭 EH 平均 |
| 孪生素数类比 | Murty–Vatwani, JNT 2017 | `Σ Λ(n)Λ(n+h) ∼ (𝔖(h)+o(1))(x − Σ Λ(n)μ(n+h))`——`Λ·μ` 移位相关是奇偶性障碍的核心未解量 |
| 圆法侧 | INDEX.md §3.1① | `∫_m|S|² ≈ N^{1+ε}` 高于主项；带符号积分就是 `Σ Λ(n)Λ(N−n)` 本身（循环） |

### 3.5 仓库自身的 `Barriers` 模块与"Ω ≥ 2"升级提案

k2 已在 `RealToRatBridge.lean` 中**内核证明**了三条"对偶不可区分"障碍：

```lean
theorem adversarial_richert_balance_nonpos        -- 非切换 Richert 锥
theorem adversarial_switchingWithS4_balance_nonpos -- 切换 + S₄ 锥
theorem adversarial_quad_balance_nonpos            -- 全二次/三次切换锥
-- 公共前提：ν ≥ 0 且 ν 在 goodRepresentations2 N = {p : Ω(N−p) ≤ 2} 上为 0  ⟹  balance ≤ 0
```

这是"**筛法锥不能自我认证**"的形式化版本（与 Selberg 奇偶性障碍同向）。**但它的"好集"是 `Ω ≤ 2`**——即它证明的是"1+2 的筛法锥不能被只支撑在 `Ω ≥ 3` 上的权重愚弄"。**1+1 需要的是把 `goodRepresentations2` 换成 `goodRepresentations1`（`Ω ≤ 1`）后的对应命题**：若能证明"任何满足 `hbad_dom`（每个 `Ω ≥ 2` 的元被惩罚 ≥ 1）的非负权重锥都给出 `balance ≤ 0`"，就得到一个**机器检验的 1+1 筛法 No-Go**。见 §4 H-A。

### 3.6 仓库 `1+1/` 分支自身的结果与它们的天花板

`origin/feat/one-plus-one-v436` 的 `1+1/` 包（v3，**未合入 main**）给出的是**绕开 1+1 的替代目标**，各有一堵明确的天花板：

| 定理 | 结论 | 前提 | 天花板 |
|---|---|---|---|
| 1A | `E(X) ≤ 3√X (log X)³`（`∀X ≥ 4`） | GRH + `EmpiricalGoldbachBase` + `FouradicLaplaceCirclePremise` | 例外集仍可非空；`√X` 界离 `E ≡ 0` 差 `X^{1/2}` |
| 1B | `[X, X+2(log X)²] ∋ p₁+p₂`；有理版 `21/20`；`X ≥ 4.05` 时 `1·(log X)²` | RH + `EmpiricalGoldbachBase` + `FejerShortIntervalPositivityPremise` | **方法地板 `C(log X)²`（`C ≥ 1`，理论端点 `2/(log 4)² = 1.04068`）**——区间长度永远到不了 1 |
| 3 | Linnik–Goldbach `K = 12`（`N ≥ 28`）；全偶数 `0 ≤ s ≤ 12` | GRH + `LinnikCircleAboveBridgePremise` | `K = 12`（渐近 GRH 基准 `K = 6`）离 `K = 0` 差 12 个 2 的幂 |

> 注意 `1+1/` 的三个解析前提（`FouradicLaplaceCirclePremise`、`FejerShortIntervalPositivityPremise`、`LinnikCircleAboveBridgePremise`）是**显式 `Prop` 字段**，与 k2 的"零外部前提"不同级；且 `REPO_SYNC.md` 记录其验证日志停留在 v2（K=18）、验证者非完全独立。

### 3.7 卡点总表

| 卡点 | 精确形式 | 已有最优 | 缺口 | 覆盖它的先验文献 |
|---|---|---|---|---|
| A 权重 | `c* = 0.619–0.656`，需 `c = 1` | `c = ½`（陈氏组合学） | `0.62–0.66` | 本 Attempt 脚本 ① |
| B 筛法极限 | `s_A = 1/(2α) > 2`；`f(2) = 0` | `D = N^{1/2}`（GRH/BV）；EH 给 `s = 2` | 需要 `D > N`（不可能） | Selberg；BFI；Ford–Maynard |
| C Type-II | `Σ_{m,n~N^{1/2}} α_mβ_nΛ(N−mn)` 的 `o(N)` 误差 | GRH `μ<1/3`；BV `μ>1/2` | **`μ ∈ [1/3,1/2]` 空缺带** | Huang–Li；Ford–Maynard；`frontier-type2` |
| D 奇偶性 | 需要"对切换序列 `A_q` 的破缺上界"或 `EH_μ(θ′>1/2)` | `EH_μ` 平均版（Cantarini，GRH+Gonek–Hejhal） | 逐 `q` 一致版 / 谱零点假设 | Huang–Li；Cantarini；Murty–Vatwani |

---

## 4. 启发式突破假设（≥3 条，均经先验检索过滤）

### H-A｜把 `Barriers` 升级为 **Ω ≥ 2 的 1+1 筛法 No-Go 定理**（新工具 / 负面结果）

- **先验检索**：Selberg 奇偶性（1949）；Bombieri/BFI 渐近筛；Ford–Maynard（arXiv:2407.14368）定量版；仓库自身 `Barriers.adversarial_*`。**未检索到**"筛法锥 1+1 No-Go 的 Lean 形式化"。
- **精确陈述**：设 `𝓦` 为 k2 `quadAbstractBalance` 的非负权重锥（`w1z, w1q, w2, w3, w4, wB, wSq ≥ 0`，`S₂,S₄ ⊆ sievedShifted`）。若权重满足"每个 `Ω(N−p) ≥ 2` 的元被 `pointwisePenaltySum` 惩罚 ≥ 1"，则对任意支撑在 `goodRepresentations1 N = {p : N−p 素数}` 之外的 `ν ≥ 0`，`balance ≤ 0`。
- **推导到边界**：证明路线与现有三条 `adversarial_*` 完全平行——把 `richertWeightedBalance1p2_le_sum_good` / `weightedSwitchingBalance1p2WithS4_le_sum_good` 的**逐点不等式**中的 `Ω ≤ 2` 换成 `Ω ≤ 1`，关键在于 `Ω = 2` 的元（半素数 `p₁p₂`）必须被某个 `Sᵢ` 覆盖且权重和 ≥ 1：
  - `p₁ ∈ [z, y)`：由 `S1z/S1q` 覆盖 → 需要 `w1 = 1`（不再是 ½）；
  - `p₁ ≥ y`：**没有 `Sᵢ` 覆盖**（`S2` 的定义域是 `stripOrderedPairs`，需要扩展到 `p₁ ≥ y` 的"平衡对"）→ 必须新增 `S₂'`（平衡对）项；
  - 平方因子例外由 `SSq` 覆盖。
  因此 No-Go 的**核心引理**是：`main(A) − main(S1 权重 1) − main(S₂′ 权重 1) ≤ 0`——这正是脚本 ① 的 `c* < 1`（数值证书）。
- **数值自检**（脚本 ①）：`max_α c* = 0.6556 < 1`；`c*_perfU_max = 1.1874 > 1` 说明 No-Go **不是平凡的**——它恰好卡在"上界筛的奇偶性膨胀"上。
- **证伪判据**：若有人给出 `F(s)` 在 `s ∈ (1,3]` 上小于 `2e^γ/s` 的** sieve 上界**（即突破线性筛的最优性），No-Go 失效——但那等价于解决奇偶性障碍。
- **价值**：(i) 把"1+1 不可由该筛法锥获得"变成**机器可检验的定理**（次目标"新工具"）；(ii) 为 Track B 的 `frontier-type2` 提供形式化的"反面边界"；(iii) 可作为 k2 仓库的 PR（`Barriers` 模块的自然延伸）。
- **下一步（可执行）**：在 `RealToRatBridge.lean` 旁新建 `Barriers/OnePlusOne.lean`，先把 `goodRepresentations1` 与"平衡对" `S₂'` 定义好，用 `ℚ` 精确有理数重放脚本 ① 的 `c*` 证书（`c* ≤ 0.66`），再证逐点不等式。

### H-B｜k2 架构内的 **(1+a) 程序**与 `a → 1` 的发散（渐进式突破）

- **先验检索**：Li–Liu arXiv:2606.05224（无条件 1+1.9，v2 2026-08-08）；SolveAtHome #6272（1+1.745，CATEGORY C）；aiXiv 2611.00586（1+1.75，**AI 生成、阈值无效**）；EM Foundation 对 `τ = 9/19` 的分析。**排雷结论**：1+1.9 未经评审；1+1.75 无效阈值；**不要把它们的结论当作已知定理引用**。
- **精确陈述**：把 k2 的平衡不等式按因子大小分层，得到 `N = p + rq`，`r = 1` 或素数，`r ≤ q^{a−1}`；`a = 2` 为陈氏，`a = 1` 为 1+1。切换下界 `z = N^τ` 与 `a` 的换算：**`τ = (a−1)/a`**（`u + v = 1, u = (a−1)v`）。
- **推导到边界**（脚本 ②，独立复算 SolveAtHome 公开算术，全部吻合）：
  - `t₃(τ) = 4 − 2log(τ/(1−τ)) − 2/(1−τ)`；`t₃(3/7) = 1.075364145`、`t₃(149/349) = 1.098742121`；
  - `4(t₃(τ₀)−t₃(3/7)) = 0.093511905`；`B(τ₀) = 0.14488 − 0.093511905 = 0.05136809479 > 0`；
  - `ε` 窗口：`B(τ₀−ε) = 0` 于 `ε* = 9.0074×10⁻⁴`（#6272 标称 `9.00271×10⁻⁴`）；
  - `a* = 1.742262`（#6272 标称一致）；`dB/dτ = 8/(τ(1−τ)²) = 57.058455`（**发现 #6272 正文写的 `−55.5545` 与其自身公式不符，应为 `57.0585`；不影响其结论**）。
  - **`a → 1` 的发散**：`τ → 1/2` 时 `t₃(τ) ~ −2/(1−τ) → −∞`，代价 `4(t₃(τ) − t₃(3/7)) → +∞`：任何**固定预算**的切换程序都有硬上界 `a* ≈ 1.7423`，`a = 1` 需要预算本身发散 ⇒ 需要**随 `a` 变化的新输入**（= 奇偶性破缺），而非参数重整。
- **数值自检**：脚本 ② 输出表显示 `a = 1.5` 时代价已达 `5.24`（预算 `0.14488` 的 36 倍），`a = 1.01` 时 `40.5`。
- **证伪判据**：若在 k2 的**显式 GRH 预算**下能把 `a*` 压到 `< 1.9`（即严格优于 Li–Liu 的无条件声明），则该路线的"预算账"可独立成立；但 `a → 1` 的发散是**解析的**，不会被常数改进绕过。
- **价值**：给出一族**可形式化的、比 1+2 更强的中间定理**（`1+a`, `a < 2`），且其极限墙是 Track A 最清晰的"奇偶性诊断"。
- **下一步**：在 k2 的 `FiniteSlabs` 架构里把 `y = N^{1/3}` 换成 `y = N^{1/2}`、`z` 提高到 `N^{τ}`，重跑 128 面板求积，看 `τ` 的可认证下界。

### H-C｜**Huang–Li Möbius 路线**：GRH 给 `θ = 1/2`，缺口精确等于 `EH_μ(θ′ > 1/2)`

- **先验检索**：Huang–Li（arXiv:2005.03811）；Murty–Vatwani（JNT 2017）；Cantarini（arXiv:2607.09110）；Moya（Zenodo 21939906）；Ford–Maynard。**排雷结论**：`Σ Λ(n)μ(n+h)` **无任何非平凡界**（这是文献共识，不是本 Attempt 的悲观假设）。
- **精确陈述**：对固定偶数 `N`，
  $$\mathrm{EH}_\mu(\theta'):\quad \sum_{q\le N^{\theta'}}\Bigl|\sum_{\substack{n\le N\\ n\equiv N\ (q)}}\Lambda(n)\mu(N-n)\Bigr|\ll N^{1-\varepsilon}.$$
  Huang–Li：`EH(θ) + EH_μ(θ′)`，`θ+θ′ > 1 ⟹ 1+1`（充分大偶数）。GRH 给出 `θ = 1/2` 的**显式**版本（k2 已形式化：`|ψ(x;q,a) − x/φ(q)| ≤ c√x log²x`，`q ≤ √x`），故**唯一缺口是 `EH_μ(θ′ > 1/2)`**。
- **推导到撞墙处**：把 `Λ(N−m)` 用显式公式展开并与 `μ(m)` 的 Dirichlet 级数 `1/ζ(s)` 交换：
  $$\sum_{m\equiv 0 (q)}\mu(m)\Lambda(N-m)\ \approx\ -\sum_{|\gamma|\le T}\frac{1}{\rho}\sum_{m\equiv 0(q)}\mu(m)\bigl[(N-m)^\rho-(N-m-1)^\rho\bigr].$$
  Möbius 侧的 Mellin 变换给出 `B(s, ρ+1) = Γ(s)Γ(ρ+1)/Γ(s+ρ+1)`（**Euler Beta 函数**，与 Li–Liu 的"beta 模型"同源）。在 GRH 下把围道移到 `Re s = 1/2+ε`：`|1/ζ(1/2+it)| ≪ t^ε`，而 `|B(1/2+it, 1+iγ)| ≈ √(2πγ/|t+γ|)·e^{−π(|t|+|γ|−|t+γ|)/2}`——**同号时 `O(1)`、异号时指数小**，故每个零点贡献 `≲ N·|γ|^{-1/2}`，`Σ_{γ≤T}` 给出 `≲ N·T^{1/2}log T`；取 `T ~ N`（尖锐截断所需）得 `N^{3/2}`，比平凡界 `N` 还差；取光滑权后仍需**零点分布信息**才能得到 `o(N)`。
  **结论：GRH 单独只能给 `O(N)`，无节省**——与 Murty–Vatwani 把该和列为奇偶性核心未解量一致。
- **数值自检**（脚本 ③）：`Σ_{前40} γ^{-1/2} = 5.03`（发散）、`Σ γ^{-3/2} = 0.105`（收敛）、`Σ γ^{-5/2} = 0.0034`（收敛）；`|B(ρ,ρ)| = √(π/γ)` 精确到 4 位。
- **可用的半成品**：Cantarini（arXiv:2607.09110）证明 **GRH + 弱 Gonek–Hejhal ⟹ 加权平均版 `EH_μ`**（Sobolev 权全范围 `0<θ<1`；Hölder–Zygmund 权 `θ ≥ 1/2−2ε`）。**尚缺**：逐 `q` 的一致版（非平均）——这正是 Huang–Li 需要的。
- **证伪判据**：若能证明 `Σ_{n≤N}Λ(n)μ(N−n) = o(N)`（哪怕只对**平均**的 `N`），则 Track A 的"C 卡点"被绕开一半；反之若有人证明该和在 GRH 下可 `≫ N^{1−δ}` 地大，则本路线关闭。
- **价值**：把 1+1 归约为**一个**明确的、已有部分进展的解析命题；且它与 k2 的显式 GRH 基础设施（`PureGRHSchoenfeld`、`PureGRHRvM`）直接兼容。
- **下一步**：(i) 复现 Cantarini 的"二维 Abel 求和 + Laplace 卷积"框架，检查其"弱 Gonek–Hejhal"是否可由 GRH + 大筛推出；(ii) 在 `goldbach-work` 的 `vaughan-bilinear` / `frontier-type2` 轨道上把 `EH_μ` 拆成可领的引理。

### H-D｜**零点—谱路线**：GRH + 配对相关，评估"条件收敛的零点对双重级数"

- **先验检索**：Languasco–Zaccagnini（Proc. AMS 2012）；Cantarini（arXiv:1711.08610、1801.08475）；《A pair correlation hypothesis and the exceptional set in Goldbach's problem》（Mathematika 1996，**只给例外集**）；Li–Liu 条件性证明（2026-11-13）；Hexagon 2611.00788（AI 生成反驳）。**排雷结论**：(i) "配对相关 ⟹ 1+1"**不是已知定理**；(ii) Li–Liu 的谱假设 R 已被（未评审的）Hexagon 文稿反驳，且其"谱假设 ≈ 范数界 ≈ 哥德巴赫误差 < 主项"有循环嫌疑 ⇒ **不作为正面路线，只作为"字典"使用**。
- **精确陈述**：在 GRH 下，平滑加权哥德巴赫计数误差可写成
  $$E(N)\ \approx\ N\sum_{\rho,\rho'}\frac{B(\rho,\rho')}{\rho\rho'}\,N^{i(\gamma+\gamma')}\ +\ (\text{平凡零点/拱点项}),$$
  其中 `B` 为 Euler Beta 函数（脚本 ③ 验证 `|B(ρ,ρ)| = √(π/γ)`）。
- **推导到边界**：
  - 带 `1/(ρρ′)` 权时双重级数**绝对收敛**（`Σ_{γ,γ′}(γ+γ′)^{-1/2}/(γγ′) < ∞`；脚本 ③：`Σγ^{-5/2}` 收敛、`λ_max(H_w) → 1.89×10⁻³` 随截断稳定）。此时 `E(N)/N` 是 `log N` 的**概周期函数**（Bohr），`E(N) = o(N)` 蕴含其所有系数为零——这给出"**绝对收敛 ⇒ 不可能**"的刚性结论，说明**真实的 `k = 0`（逐点）显式公式只能是条件收敛**（与 Cantarini 的警告一致）。
  - 因此 1+1 的谱路线等价于：**控制一个条件收敛的零点对双重级数**。GRH 只把零点放在临界线上，**不提供任何配对统计**；Montgomery 配对相关（`F(α) = 1 (|α|>1)`）正好提供所需的两点统计。
- **数值自检**（脚本 ③）：无权矩阵 `λ_max(H_u)` 随截断 `K` 增长（`0.69 → 1.72`，`K: 5 → 40`，近似 `√K`）⇒ **任何以"无截断算子范数"表述的谱假设都必须先处理截断高度**——这正是 Li–Liu 谱假设 R 与 Hexagon 反驳共同的技术焦点；Buchstab 相邻密度差 `ω(u)−ω(u−1)` 在 `u = 3` 为 `6.4×10⁻²`、`u = 5` 为 `3.8×10⁻⁶`、`u = 8` 为 `2.8×10⁻⁹`——**非零但指数衰减**，任何以此机制得到 `(log N)^D` 量级下界的论证都必须把极小量放大 `N^{o(1)}` 倍，这是 Hexagon 反驳最脆弱的一环。
- **证伪判据**：若 Montgomery 配对相关 + GRH 仍只能给例外集界（沿用 1996 年结果），则本路线需要**新的**"零点对双重级数"估计，而非现成配对相关。
- **价值**：为"1+1 需要什么"提供**第三种独立记账**（筛法主项 / 双线性误差 / 零点统计），三者互相印证。
- **下一步**：把 `E(N)/N` 的概周期展开写成可计算对象，用前 40 个零点 + Odlyzko 零点表做数值实验，检验"`k=0` 双重级数的截断行为"。

### 4.5 四条假设的对照

| 假设 | 类型 | 需要的"新输入" | 现有进展 | 撞墙点 | 数值脚本 |
|---|---|---|---|---|---|
| H-A | 负面定理（新工具） | 无（只需线性筛最优性） | 仓库已有 Ω≥3 版本 | 形式化工作量 | ① |
| H-B | 渐进中间定理 | 更大预算 / 新的切换层 | Li–Liu 1+1.9（未评审）、#6272 的 1.745 条件推论 | `a → 1` 代价发散 | ② |
| H-C | 条件性路线 | `EH_μ(θ′>1/2)` 逐 `q` 一致版 | Huang–Li 框架；Cantarini 平均版 | `Λ·μ` 相关 GRH 下无节省 | ③④ |
| H-D | 条件性路线 | 零点对双重级数的条件收敛控制 | LZ/Cantarini 显式公式；1996 例外集结果 | 配对相关只给例外集 | ③ |

---

## 5. 数值验证脚本与关键输出

脚本位于 `research_hub/explorations/scripts/`（纯标准库 Python 3，无第三方依赖；本 Attempt 在 `python 3.11.14`、无 numpy/mpmath 的环境下运行通过）。

| 脚本 | 作用 | 关键输出 |
|---|---|---|
| `track_a_sieve_budget.py` | 线性筛（F,f）耦合延迟方程求解 + k2 East Track 预算复算 + 全参数 `c*` 扫描 | `f(5.30)=0.999222`（论文 ≥0.9986）；`main(A−½U)=0.190080`、`½B_ub=0.184378`、余量 `0.005702`；`c*=0.618711`；`max_α c* = 0.6556 @ α=1/11`；`c*_perfU_max = 1.1874` |
| `track_a_switching_1plusa.py` | (1+a) 预算曲线；复算 SolveAtHome #6272 的公开算术 | `t₃` 差 `0.023377976`、`4×=0.093511905`、`B=0.05136809479`、`ε*=9.0074e-4`、`a*=1.742262`、`dB/dτ=57.058455`（#6272 的 `55.5545` 为笔误）；`a→1` 代价发散 |
| `track_a_beta_spectral.py` | Buchstab 密度差；零点字典系数；谱矩阵 | `|B(ρ,ρ)|=√(π/γ)`（4 位）；`Σγ^{-1/2}=5.03` 发散、`Σγ^{-5/2}=0.0034` 收敛；`λ_max(H_w)→1.89e-3`、`λ_max(H_u)~√K`；`ω(u)−ω(u−1)` 指数衰减 |
| `track_a_typeII_barrier.py` | 平衡型 Type-II 和的误差指数账 | GRH `μ<1/3`；BV `μ>1/2`；平衡点 `N^{5/4}` vs `N`；空缺带 `[1/3,1/2]` |

**脚本 ① 的自检亮点**：仓库 `BuchstabFunctions/DelayEquation.lean` 的 `buchstabPairAux` 给出的是**耦合**递推（`sF(s) = kF(k)+∫_k^s f(t−1)`、`sf(s) = kf(k)+∫_k^s F(t−1)`），与常见的"各自延迟"写法不同；按耦合递推求解后 `F,f → 1`、`f(5.30) = 0.9992` 与论文 `≥ 0.9986` 吻合，**证实本 Attempt 采用的递推与仓库一致**（若误用非耦合递推会得到 `F → 1.2486`、`f → 0.9675` 的错误极限）。

---

## 6. 自检清单（每条假设的隐含前提与证伪判据）

| # | 自检项 | 结论 |
|---|---|---|
| 1 | 脚本 ① 的 `c*` 是否依赖线性筛**最优性**（Selberg）？ | **是**。No-Go 的陈述必须写成"在 Selberg 最优线性筛下"，否则 `c*_perfU > 1` 表明"更好的上界筛"能翻转结论。这正是"奇偶性破缺"的定义。 |
| 2 | `c*` 的扫描是否覆盖了 k2 的真实参数（`θ_U = 0.4830 < 1/2`、`β = 0.0909`、两阶段 `z₀`）？ | 部分：扫描用 `D = N^{1/2}` 的**理想**水平；论文的 `θ_U = 0.4830` 使 `s_q` 更小、`F` 更大，故真实 `c*` **更小**——No-Go 方向一致。 |
| 3 | 1+1 是否真的需要权重 1？ | **是**（组合学）：`Ω = 2` 的元必须被惩罚 ≥ 1；`p₁ ≥ y` 的平衡半素数需要新增 `S₂′` 项（§3.5）。 |
| 4 | H-B 的 `τ = (a−1)/a` 换算是否正确？ | 已验证：`a = 1.745 ⇒ τ = 149/349` 精确成立（脚本 ②）。 |
| 5 | SolveAtHome #6272 的结论能否作为"1+1.9 被证伪"引用？ | **不能**。它审计的是 **1+1.745 扩展**（"CATEGORY C"），且明确"parity barrier untouched"；1+1.9 本体未被其否定。本文件只引用其**可复算的算术**。 |
| 6 | Hexagon 2611.00788 能否作为"谱假设 R 已被证伪"引用？ | **只能作为弱证据**：AI 生成（GPT-6.2 Astra）、"Human understanding: no parts"、未经评审、非 arXiv。脚本 ③ 显示其核心机制量（相邻 Buchstab 密度差）**指数衰减**，论证需要非平凡放大。 |
| 7 | `subfish-zhou/goldbach-lean` 的"无条件形式化 1+2 + 1+1.9"是否可信？ | **未核验**（本库不构建即不采信）。若成立，它与 Li–Liu 1+1.9 的"未评审"状态矛盾，需专门审计其依赖锥。 |
| 8 | Type-II 指数账是否遗漏了工具？ | 遗漏了**条件性**工具（GRH + 配对相关、GRH + Gonek–Hejhal、EH）。无条件/GRH-only 的三种工具已穷尽列举。 |
| 9 | 本 Attempt 是否独立构建了 k2？ | **否**。仅静态审阅源码与论文；`AxiomsCheckK2`/`leanchecker`/`quick_verify` 的 PASS 记录来自仓库自带日志。 |
| 10 | 结论是否与 INDEX.md §3.1 的三道障碍一致？ | 一致：卡点 B/C 对应"筛法奇偶性障碍"，卡点 C 的圆法侧对应"圆法 L² 障碍"；H-C 对应 Huang–Li（INDEX 已标注为最干净条件路线）。 |

---

## 7. 结论与下一步（可执行）

**结论**：Visio-Vanitas 的 1+2 形式化把"陈氏切换"推进到全偶数、纯 GRH、零外部前提，其工程与形式化价值极高；但它的**数学骨架在 1+1 处有四重精确卡点**（§3），且这四重卡点在现有文献中**都已被证明是不可由现有工具绕过的**（Selberg / BFI / Ford–Maynard / Huang–Li / 指数账）。**1+1 缺的不是常数，而是一条"奇偶性破缺输入"**——在筛法架构里它是对切换序列 `A_q` 的破缺上界，在解析框架里它是 `EH_μ(θ′>1/2)` 或零点对双重级数的条件收敛控制。

**下一步（按价值/可行性排序）**：

| 优先级 | 任务 | 产出 | 依赖 |
|---|---|---|---|
| **P0** | 独立 `lake build` k2（Level 2/3 复现）并核对 `AxiomsCheckK2` 的 247 组公理清单 | 第三方复现报告（可 PR 到 `k2/reproduction-reports/`） | Lean v4.36.0 + Mathlib `fc4f59e5`；约 6,755 模块 |
| **P0** | 独立审计 `subfish-zhou/goldbach-lean` 的依赖锥（"无未证前提"是否属实；1+1.9 的陈述是否与论文一致） | 判定 1+1.9 的形式化状态 | 107 MB 仓库 |
| **P1** | **H-A**：在 k2 中形式化 Ω ≥ 2 的 1+1 筛法 No-Go（`Barriers/OnePlusOne.lean`） | 新工具（机器检验的奇偶性边界）+ PR | 脚本 ① 的 `c*` 有理证书 |
| **P1** | **H-C**：把 `EH_μ(θ′>1/2)` 拆成 `goldbach-work` 可领引理（`vaughan-bilinear` / `frontier-type2` 轨道） | 若干可核验引理 | Huang–Li 框架；Cantarini 的 Abel–Laplace 技术 |
| **P2** | **H-B**：在 k2 的 `FiniteSlabs` 里做 `y = N^{1/2}` 的 (1+a) 分层，求可认证 `τ` 下界 | 比 1+2 更强的中间定理 | 128 面板求积重跑 |
| **P2** | **H-D**：用 Odlyzko 零点表做 `E(N)/N` 概周期展开的数值实验 | 零点字典的定量图景 | 零点表 |

---

## 8. 参考文献与链接

**Visio-Vanitas 1+2 形式化**
- 仓库：<https://github.com/Visio-Vanitas/buchstab-switching>（`origin/main` @ `74ba3d5`，`origin/feat/k2-pure-grh-v436` @ `e30b263`，证明锁定 `c47c50856b`）
- 论文：`paper/k2/main.pdf` / `main.tex`（仓库内）；k2 说明：`k2/README.md`；顶层定理：`k2/BuchstabSwitchingK2/AllEvenOnePlusTwo.lean`、`k2/Challenge.lean`；`1+1/` 分支：`origin/feat/one-plus-one-v436`
- GRH 前提来源：<https://github.com/lsernau/grh-lean> @ `72fead102f663d5c7a407964a13dc0cf9d977207`
- 同期独立工作：<https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture> · <https://our-proof.com/goldbach>
- 声称形式化陈氏 1+2 + Li–Liu 1+1.9：<https://subfish-zhou.github.io/goldbach-lean/>（未核验）

**奇偶性障碍与条件路线**
- Selberg 1949（奇偶性障碍）；Bombieri–Friedlander–Iwaniec 1989（渐近筛）
- Ford–Maynard, *On the theory of prime-producing sieves*, <https://arxiv.org/abs/2407.14368>
- Huang–Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, <https://arxiv.org/abs/2005.03811>
- Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function…*, <https://arxiv.org/abs/2607.09110>
- Murty–Vatwani, *Twin primes and the parity problem*, J. Number Theory 180 (2017)
- Moya, *A Moving-Cut Correction to the Huang–Li Conditional Goldbach Argument*, <https://doi.org/10.5281/zenodo.21939906>
- *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika 43 (1996) 349–361
- Languasco–Zaccagnini, *The number of Goldbach representations of an integer*, Proc. AMS 140 (2012) 795–804；Cantarini, <https://arxiv.org/abs/1711.08610>、<https://arxiv.org/abs/1801.08475>
- Bender, *Representing an element in F_q[t] as the sum of two irreducibles*, <https://arxiv.org/abs/0809.4381>
- 显式陈氏：Yamada 2015；Bordignon–Johnston–Starichkova 2025（`exp(exp(32.7))`）；Johnston–Starichkova 2022（GRH 下 `p + P₃₁`）；Oliveira e Silva–Herzog–Pardi 2014（`4×10¹⁸`）

**山东大学路线（详见死路档案）**
- Li–Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, <https://arxiv.org/abs/2606.05224>
- Li–Liu, *A Conditional Proof of the Goldbach Conjecture*（2026-11-13，<https://mrc.sdu.edu.cn/english/info/1018/1514.htm>）
- Hexagon 2611.00788, *Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH*（AI 生成）, <https://hexagonmath.org/2611.00788>
- SolveAtHome return #6272（2026-10-27）, <https://solveathome.org/projects/twin-primes/return/6272>
