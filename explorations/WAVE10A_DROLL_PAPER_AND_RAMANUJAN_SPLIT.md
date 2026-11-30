# Wave 10A：Droll `Zenodo 24664004`（29/225 与 `eq:pkb`）LaTeX 全文解剖 × `goldbach-frontier@c4d6a49c12` × `goldbach-proofs@d560cb8`（`ChenSparseCubicTargets` / Ramanujan 对角分裂 / `QuarticSquareSlice`）深审

> 作业 `job_76cd8868_att_1`（MiniMax-M78 max）· 2026-11-30 12:20–13:20 CST
> 契约 `research_hub/contracts/wave10a.md`（rev 2）· 死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §24 · 巡检记录 `NEWS_WATCH.md`（12:20 一小查）
> **全程只读**：三大受保护仓 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work` **一字节未动**（未 `fetch`、未 `checkout`、未 `reset`）。审计用临时克隆 `C:/temp/w10a_gf`（`2batsloverandomartifactromps-dotcom/goldbach-frontier`，HEAD `c4d6a49c12`）与 `C:/temp/w10a_gp`（`CGandGameEngineLearner/goldbach-proofs`，HEAD `f1712a8`），均 `-c core.longpaths=true -c core.autocrlf=false --depth 50`，结单后清理。
> **本轮未跑任何 `lean` 命令**（无 L2 构建），故 goldbach-proofs 侧结论为 **L1（命题保真）+ L3（源码闭包/禁用构造/公理入口）**；frontier 侧除源码阅读外，**独立重跑了 level-3 纯标准库验证器**（`check_admissions.py` 2.28 s、`check_comparison.py` 48.8 s、`recompute_nets.py` 两轨合计 1,914.6 s，**全部 exit 0**）。

---

## 0. TL;DR（十六条）

1. **`29/225` 的数学骨架已完整还原**：例外集 `A ⊆ E_dyad(X)` 的**大谱**（`|Â(α)| ≥ ηm`）必须携带 `≫ X` 的「中心化素数指数和」`F_R = (Λ − g_R)·1_{[1,2X]}`（`R = ⌊X^{1/3}⌋`）的 `L²` 质量（论文 §3，`MAIN:206-216`）；**加权 Schur 行**（把 `|Â|^{2k}` 插入 Fejér–Schur 检验）把每行化成差 `t − t' = jn' ∈ A − A`，给出 `1/3`（§4）与**遗传性能量不等式**（§5）；**标记除数双筛 + 有限线性规划证书**（§6–§8，`compact225` 整数见证）把两光滑侧列的 `Type I₂` 估计闭合到 `29/225`。
2. **加性能量下界不是「直接界 `#A`」，而是界「有效规模」`M_k(A) = (#A)^{2k}/E_k(A)`**：论文 §5 用 `∫|Â|^{2k} = E_k(A)` 把大谱测度从 `m` 换成 `M_k`，排除 `M_k(A) ≥ x^a` 的能量靶；**在 `k = 1`（`E₁(A) = #A`）读出 `#A ≤ X^{29/225+ε}`**（`MAIN:1062`、`MAIN:199`、`STATEMENTS.md:28`）。因此定理 1.2 的 `k = 1` 特例**就是**主定理，`k ≥ 2` 才是真正的「遗传性」强化。
3. **`83/641` 是终端推论而非输入**：它来自更早的「仅 Type I 双表」`DoubleSieve4`（`COMP:124`、`MAIN:2110`），常数 `c₀ = c₄/64 = 1/768000`（`c₄ = 1/12000`，`COMP:3276-3284`）；**它不是 29/225 的引理**。并且阈值 `n/(768000 log²n)` 在 `n < 2.92×10⁸` 时 `< 1`，此时该集合退化为「真正的例外集」——**在全部已验证区间（`n < 4×10¹⁸`）内恒空**，故该定理**没有任何有限数值足迹**，不可数值检验（10A-E7）。
4. **`eq:pkb ⇒ 19/150` 的机制单一而清晰**：`eq:pkb`（`MAIN:150-160`，Pascadi Forum Math. Pi 14 (2026) Cor. 5.5 的调制一致化形式）**只做一件事**——把两光滑侧的短素数截断从 `Y ≤ x^{1/8+a/4−σ}` 抬到 `x^{1/4−σ}`（`MAIN:226`、`COMP:3599`）。Lean 侧假设即 `Goldbach.DS7.PublishedKloostermanBoundWith (1/2)`（Selberg 指数 1/2），状态 **level 2**；`STATEMENTS.md:844` 自认「expected to follow from the published corollary」，即与已发表推论的逐项比对是**纸面论证 + τ 一致性的草图**（`README.md:31`）。
5. **level-3 的 `0.128418` / `0.12366` 缺口已被精确定位**：证书只证明「**若**每个活跃列都满足 LM-3 / FM-1 / KW-1 / KW-1c 四族**线性指数不等式**之一，则指数为 `t`」。`check_admissions.py` 做的就是这件事——在裁剪盒 `∏[lo_r,hi_r] ∩ {Σz_r ≤ cap}` 上**精确顶点枚举**验证线性型有正余量（我方独立重跑 2.28 s 通过：谱轨 511 个因子键 = 504 LM-3 + 5 FM-1 + 2 KW-1，最小余量 `1/100000`；Dirichlet 轨 44 个 = 12 KW-1 + 32 KW-1c，最小余量 `61993/161500000`）。**缺的是「每族不等式对实际展开项成立」的解析证明与「cap 裁剪 / 8 次列」的前缀传递**——`MAIN:2235`「The analytic column estimates and transfers for cap clipping and degree 8 remain to be supplied here」、`COMP:3662`「announced, not proved in this paper… not formalized in Lean」。**四族线性型在验证器里是硬编码的**（`THETA = F(7,32)` 写死在 `check_admissions.py:19`），仓库内**没有任何文件推导它们**。
6. **仓库文档自相矛盾（我方一手确认）**：`certificates/README.md:3` 称 level 3 是「**proved on paper** with an independently verified exact rational certificate; Lean kernel replay not yet run」，而 `README.md:32` 说解析部分「is in working notes that are **not part of this release**… There is no Lean formalization」，companion `COMP:3662` 说「is **not in this paper**」。三处对「纸面证明是否存在」的说法不一致。**引用规则：level 3 只能写成「公告 + 有限有理证书」，不得写成定理。**
7. **`Type I₂` 是 29/225 的关键增量**：定理 8.5 `thm:typeI2-shell`（`MAIN:1939`）对盒 `K₀⁻¹X ≤ Y₀D₁D₂ ≤ K₀X`、`Y₀ ≤ x^{1/8+a/4−σ}`、谱 `S' = S_η(A) ∩ {B ≥ x^{ρ₀}}` 给 `∫_{S'}|T|² ≪ x^{1−δ_A}`；它提供两光滑侧盒的「稀薄性」（`MAIN:2003`）与 `(D_k)` 的 `E(α)` 块（`MAIN:2100`）。`typeI2Grid` / `NetBounds` 都是 **Lean 对象**（`DoubleSieve5Defs.lean:234`、`DoubleSieve6FiniteNet.lean:46`），`recompute_nets.py` 是 level-3 侧的 Python 复刻——这正是 Wave 8B 审计的 level-1 `typeI2Grid` 四块分解在 level-3 的对应物，但 **level-3 无任何 Lean**。level-1 的有限证书则**确实在内核内兑现**：`compact225_certificate`（`DoubleSieve6Data225Certificate.lean:133`）的各次数分量由 `decide` + `norm_num` 证明（`k = 2..7`），`compact225_cutoff` 用 `norm_num` 验证 `exponent = 29/225`。**另：`c4d6a49c12` 相对 Wave 6C/8B 审计的 `5d25f215`，`lean/`、`certificates/`、`scripts/`、`papers/` 四目录 diff 行数均为 0**——本轮 frontier 侧增量只有两篇论文解剖与 `HUMAN-CONTRIBUTIONS.md`。
8. **整条 29/225 链的唯一非经典前提是 Alpöge 的 Dirichlet GRH 形式化证明**：论文把 GRH 当定理用（`MAIN:75-76`），Lean 内部以 `(H : DirichletLZerosOnLine)` 出现并由 `LFunction_eq_zero_re` 兑现（`MAIN:2179`、`STATEMENTS.md:42-53`）；GRH 有四个入口（`MAIN:1477-1483`）。vendored 紧凑版 `grh-compact` 的 `Statements.lean` / `Main.lean` **与上游 `72fead10` 逐字节相同**，backport 只改证明体与一个标识符改名（`PATCHES.md`）。**但上游 GRH 证明本身至今无人类数论学家评审、无书面证明**（Wave 7A/8A 已定级）。
9. **K=4 论文（`Zenodo 24658988`）与例外集论文完全独立**：`Goldbach.Linnik4` 闭包 241 模块，全文 0 命中 `DoubleSieve/DS6/DS7/Pascadi/Lichtman`；不是经典主/劣弧拆分，而是按 `(u(α),v(α))` 落在认证多胞形内外分区；主项由 Ramanujan 模型 `g_{R₁}`（`R₁=⌊X^{1/3}⌋`）、`g_{R₂}`（`R₂=⌊X^{4999/10000}⌋`）**算术地**得到；「奇偶分裂」是**指数 `ν` 的奇偶**（`tex:375-380`），不是 2-adic 塔。定理 1.1 对 `ν_i` **无上界约束**，定量定理 1.2 限制 `ν ≤ ℓ(N) = ⌊log₂(N/(16 log²N))⌋`。外部输入只有 GRH、Davenport 零点计数、Heath-Brown 4 阶恒等式、`PrimeNumberTheoremAnd`——**不需要任何超越平方根的分布水平定理**。
10. **K ≤ 3 的墙（来自 frontier 自己的 351 条死路台账）**：`F-K3-008`「K=2 时圆均值迫使 `C < 1.55806`，低于筛法奇偶极限 2；K=1 时同时稀释 `Λ**` 杀死全部 `N − 2^ν` 对」；`F-K3-002`「K=3 四阶矩路线需要配对常数 `< 1.1959`，而该筛模型的奇偶极限是 2」。与我方 Track A 的 `c* ≈ 0.656 < 1` / 奇偶墙**独立吻合**（交叉验证）。
11. **`ChenSparseCubicTargets`（`5c1fd22`）形式上无假设，实质条件于 `FrontierNoSiegelZero`**：主定理是稀疏三次值域 `{6n³+4 : n ∈ [X,2X]}` 上的例外集幂节省（`ch p` = 陈素数，`∃δ ∈ (0,1), C > 0, T, #{n ∈ [X,2X] : 6n³+4 不是两陈素数之和} ≤ C·X^{1−δ}`，实际 `δ = κ/3 ≤ 1/12`）；闭包 **11 模块 / 177,837 行、0 禁用构造（代码与注释均为 0）、0 `#print axioms`、`GRH` 14 次全是 `section` 标识符**；但依赖追链经 **12 跳、2 个文件**到达 `Taskbce67d4a088a33fc40a0cd0d.lean:17873` 的真实消费 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（sha256 `bdc406db…` = Wave 7A/8A/9A 的同一份）。与 `ChenSquareTargets` 的真实差异：闭包 = 平方闭包**减去** 4 个平方专用 Cut（196 行）+ 1,180 行**模块内** Fourier/Hua 机械（三次 Hua 八次矩从零证出、二阶差分纤维界 `rep = 3hk(2x+h+k)`、仿射传递、Hölder 探测、62 窗口分解），**完全绕开** `large_quadratic_convolutions` / `chen_convolution_zero` / `indices_of_blocks`。**稀疏性承重且不可迁移**（`choose_window` 需要 `t³ ≍ X³`；指数 `1−κ/3` 是 `N ≍ X³` 的产物；结论只界参数个数）。
12. **`goldbach-proofs@d560cb8` 的三个「工具」全部是无条件纯工具，但都不是新数学**：`RamanujanSumBounds`（`‖c_q(k)‖ ≤ (q,k)`，标准教科书界，`RamanujanSumBounds.lean:286`）、`HarmonicBounds`（41 条引理）、`ResidueDiagonalSplit`（`pairSum = diagSum + offDiagSum` 纯记账）。闭包扫描 0 禁用构造 / 0 `GRH` / 0 `FrontierNoSiegelZero`。**但 commit message 有两处事实错误**（我方一手核对）：「sharp `harm n ≤ log n + 5/6`」不成立——模块自己在 `:311-312` 写明锐界是 `3/2 − log 2 ≈ 0.80685`（`n=2` 取等），且 `81/100`（`:327`）比 `5/6` 更紧；「`harm n ≤ log n + 1/2` 为假」**只存在于 docstring 散文**（`:35-37`，无引理、无反例），其数学内容本身正确（`H_n − ln n ↓ γ ≈ 0.5772 > 1/2`）。另：`cR` 用 `Icc 0 q` 而非 `range`，故 **`cR 1 k = 2`**（非标准约定，模块 `:25-27` 已自述）。
13. **迁移到 `signed_divisor_sieve_lab.py` / `hlc_z_conjugacy_lab.py` 的结论：0 处能改变预算符号**（详见 §4.2）：两个实验台的算术因子都是 **gcd 指示函数**而非 `cR`；唯一可落点是 `hlc_z_conjugacy_lab.py:1894-1897` 的 Kloosterman 分数 `n`-变量，但该实验台**故意停在不完整盒 `M = √q`**，而 `:1890-1893` 的完整 `‖S_c(1,1)‖` 已被 Weil 界覆盖；`HarmonicBounds` 的 `sum_mul_inv_le_harm` 要求权在 `[0,1]`，而实验台 `TN` 的 `μ/φ` 带符号。
14. **Wave 9A 遗留 P0/P1 三模块都不能开格**（§4.3）：`QuarticSquareSlice` 主定理 `≤ C·M^ε·‖A‖³` 的 `M^ε` 是**除数损失**，仓内 `challenge_only`、**主定理零应用**、全文不含 `n`；`B13BilateralVaughanReduction` 主定理只是一个 **`↔`**（`:9998`），全文 **0 次 `Kloosterman`**，截断停在 `⌊n^{1/3}⌋`（**不动分母**），其 `openai/math GeometricCharacterBound` 归属是**二手**（经 #2468）且上游实为**埃及分数**模块（`Problem337`）；`Taskec8ca…` 是已证定理（节省 `n^{1/72}`，闭包 7 模块 / 43,809 行 0 禁用 / 0 `GRH` / 0 `NSZ`），确为 `B22ExtendedExteriorReduction` 的唯一承重依赖。`kloosterman_fraction_budget.py`（`--selftest` 21/21）硬核仍 **3,066 格、已证方案 0 格**；工具常数里根本没有 `1/3`、`5/12`、`2/3`。
15. **对 1+1 / 新工具的独立启发（§5）**：真正**独立于 Alpöge GRH** 且可立即落地的只有**方法论**——「把多阶段筛的指数记账写成**指数格上的线性规划**，对偶证书用精确有理数 + 内核 `decide` 验证，每个格子按**命名解析方法族**（线性不等式）准入」。这正是 frontier 从 `0.1283` → `29/225` → `0.12366` 的实际工作方式，也是我方 `parity_auditor.py` / FSS 的自然升级方向（建议新工具 `sieve_exponent_lp.py`，§5.3）。**架构层面**的启发（大谱 + 上界筛 majorant + 主项下界 ⇒ 奇偶墙被结构性绕开）**依赖 GRH**，只改变我方「GRH 条件下例外集纪录」的对标线（从 `1/2` 改为 `29/225`），不给无条件 1+1 任何推进。
16. **12:20 四链接巡检**：`goldbach-proofs` 新增 `5c1fd22`（12:14:23 CST，`ChenSparseCubicTargets`）与 `d560cb8`（12:15:57 CST，Ramanujan/调和/对角分裂三工具）；`Visio` 仍 `bf1bf3f`（11:17:03 CST）、`Our-Proof` 仍 `d5de7d82`（11-28）、`our-proof.com` 页面**仅 Cloudflare 质询 nonce 不同**（75,641 字节逐行 diff 仅 1 行）。**12:20 之后又有 4 个 Cut 提交**（`b0a78ac`/`79a45b4` 12:26:38、`bc3d8a9` 12:28:06、`f1712a8` 12:31:52），全是显式 Chebyshev `ψ` 界（`|ψ(x) − x| ≤ 0.94√x` 于 `[10⁶,10¹⁰]` / `[10⁹,10¹⁰]`）与 SWAR 位掩码梳工具，闭包 0 禁用构造 / 0 `GRH` / 0 `NSZ`。

---

## 1. 证据基线与一手复核（provenance）

### 1.1 Zenodo 记录（curl 直取 API，WebFetch 全域被拦）

| 项 | `10.5281/zenodo.24664004`（29/225 论文） | `10.5281/zenodo.24658988`（K=4 论文） | `10.5281/zenodo.24657046` → **重定向至 `24664170`** |
|---|---|---|---|
| 标题 | Goldbach's conjecture holds for all but O(X^0.129) even numbers up to X | Every sufficiently large even integer is a sum of two primes and four powers of two | goldbach-frontier: Lean 4 proofs of bounds for the exceptional set… |
| 作者 | Droll, Andrew D（ORCID `0009-0009-0881-3640`） | 同左 | — |
| 许可 / 日期 | CC-BY-4.0；created `2026-11-29T21:58:28Z`，updated `22:14:56Z` | CC-BY-4.0；created `2026-11-29T18:06:02Z`，updated `22:00:22Z` | v0.2.0 zip 29,380,219 字节；created `2026-11-29T22:01:15Z` |
| 关联 | `isDescribedBy` 24657046；`references` 24658988 | `isSupplementedBy` 24657046 | — |
| 文件 md5 | 主 PDF `d5e5b193aba112cf693993ee0746faaf`；companion PDF `0830727469798e3424ea51956bf0ba09` | PDF `d2afee56fbe138e485779af79e71ab93` | — |

**我方实算 repo 内三份 PDF 的 MD5，与 Zenodo 存档逐位一致**（`d5e5b193…`、`08307274…`、`d2afee56…`）——与 Wave 9A-E6 记录的 Visio「同名不同 PDF」问题**相反**，Droll 仓的发布一致性良好。

### 1.2 frontier 树状态

- HEAD `c4d6a49c122f7540282d9234887f505c7c3e7476`（2026-11-29 20:21:15 −0500）「Add a record of what the human author contributed」——本轮唯一新增文件是 `HUMAN-CONTRIBUTIONS.md`（49,884 字节）：79 条人类贡献逐条追溯（31 direct / 25 indirect / 20 导向死路 / 2 无可追溯效果 / 1 不明），自述「He wrote no Lean code and did not invent the double-sieve majorants, the two-smooth-side `Type I₂` estimate, or the four-powers parity split」。
- **关键增量判定（本轮一手 `git diff --stat 5d25f215 c4d6a49c12`）**：`lean/`、`certificates/`、`scripts/`、`papers/` **四个目录逐字节无差异（diff 行数 0）**；全部差异只有 `HUMAN-CONTRIBUTIONS.md`（新增 207 行）、`README.md`（+3 行：指向新文件的两处 + Repository Layout 一行）、`CITATION.cff`（1 行）。**因此 Wave 6C（6,675 模块 / 711,393 行 0 禁用词 + 481 release-lib sha256 + 两份 level-3 证书从零重算）、Wave 7B、Wave 8B（`typeI2Grid` 四块分解逐项复算 `≤ 7X^{1−r}`）的全部审计结论原样适用于 `c4d6a49c12`**；本轮对 frontier 的增量只有两件事：① 两篇论文 + 119 页 companion 的全文解剖（§2、§3）；② `HUMAN-CONTRIBUTIONS.md` 这份「人类贡献台账」。`papers/` 早在 `2fc7b98` / `f20c38d`（`5d25f215` 之前）就已入库。

### 1.3 命题保真抽查（一手）

| Lean 声明 | 位置 | 结论 |
|---|---|---|
| `sumFailures X` | `STATEMENTS.md:84-85`（`Defs.lean`） | `(Icc X (2*X)).filter (Even n ∧ ¬ ∃ p q, p.Prime ∧ q.Prime ∧ p+q=n)`——**教科书例外集，无退化** |
| `classicalFailures X` | `STATEMENTS.md:66-67`（`ClassicalForm.lean`） | `(Icc 4 X).filter (…同…)`——教科书形式 |
| `goldbach_unconditional_twenty_nine_225ths` | `Unconditional/DoubleSieve.lean:159-162` | `∀ θ > 29/225, ∃ C > 0, ∀ X ≥ 3, (sumFailures X).card ≤ C·X^θ`，**零假设形参**，由 `Goldbach.goldbach_exceptional_double_sieve6 LFunction_eq_zero_re` 给出 |
| `goldbach_unconditional_classical_twenty_nine_225ths` | `DoubleSieve.lean:153-156` | 同上，`classicalFailures`，`X ≥ 1` |
| `energy k A` | `STATEMENTS.md:109-111`（`EnergyKDefs.lean`） | `#{((a₁..a_k),(b₁..b_k)) ∈ A^k×A^k : Σa = Σb}`，**无 `1/k!`** |
| `dual_family_exceptional_unconditional` | `Unconditional/Companions.lean:104-106` | **注意**：README 表中该行未标注 GRH，但 Lean 证明取 `LFunction_eq_zero_re` 为参数——**该 polylog 界是 GRH 条件的**；只有等价性 `goldbach_unconditional_iff_neg_one_mem_or_double`（`:89-92`）是「no GRH used」 |

### 1.4 level-3 验证器独立重跑（本机，`python -I`，纯标准库）

| 脚本 | 结果 | 关键数字 |
|---|---|---|
| `scripts/level3/check_admissions.py` | **exit 0，2.28 s**，「ALL ADMISSIONS INDEPENDENTLY VERIFIED.」 | 谱轨 `last66c`：511 因子键（LM-3 504 / FM-1 5 / KW-1 2），最小余量 `1/100000`（`CL.2.3.18`），顶点 vs 贪心交换互检 1,533 次；Dirichlet 轨 `d128418win`：44 因子键（KW-1 12 / KW-1c 32），最小余量 `61993/161500000`（`CK.0.2.10`），互检 132 次 |
| `scripts/level3/check_comparison.py` | **exit 0，48.8 s**，「COMPARISON AND EXCHANGE CHECKS ALL PASSED.」 | Dirichlet 轨逐点非素对检验 316,156 次通过；终端双积分**精确有理相等**（`terminal_double_integral_exact_match: true`） |
| `scripts/level3/recompute_nets.py` | **两条轨全部完成，exit 0**，「FULL END-TO-END INDEPENDENT RECOMPUTATION OF BOTH CERTIFICATES SUCCEEDED.」：① Dirichlet 轨 `d128418win` 917.76 s——独立 `Q = 10²⁶` 相关下网 **`2.9978268394851063e-06`**（> `2/10⁶` ✓）、外向下网 `2.6841875135416564e-06`；逐次数腔室 21 / 286 / 1,467 / 4,778 / 12,595 / 9,382（k=2..7），单纯形累计 **1,735,672**（= 存档值）。② 谱轨 `last66c` 996.8 s——相关下网 **`6.69724397893729e-05`**（> `66/10⁶` ✓）、外向下网 `6.59006309508628e-05`；逐次数腔室 38 / 839 / 5,903 / 15,315 / 15,718 / 7,491 / **3**（k=2..8，**k=8 恰为 3 腔室 / 15 单纯形**，与 companion `COMP:3662` 所述一致），单纯形累计 **2,030,921**（= 存档值）。两值与 `certificates/README.md:19-23` 的存档独立值逐位一致 | 断言：谱轨相关下网 `> 66/10⁶`、Dirichlet 轨 `> 2/10⁶` |

---

## 2. 第一部分：`Zenodo 24664004` 论文全文解剖

引用约定：`MAIN` = `papers/goldbach-exceptional-set.tex`（167,732 字节），`COMP` = `papers/goldbach-exceptional-set-detailed-proofs.tex`（566,249 字节，119 页），`RM` = `README.md`，`STMT` = `STATEMENTS.md`，`CERT` = `certificates/README.md`，`ADM` = `scripts/level3/check_admissions.py`，`NET` = `scripts/level3/recompute_nets.py`。完整逐条记录见 `work/agent1_paper_anatomy.md`（1,091 行）。

### 2.1 定理清单（MAIN 正文）

| 编号 | 位置 | 内容 | 指数 | 状态（论文自述） |
|---|---|---|---|---|
| Thm 1.1 `thm:main` | `MAIN:82-96` | `E(X) ≤ C X^θ`（`X ≥ 1`）与 `E_dyad(X) ≤ C X^θ`（`X ≥ 3`），`∀θ > 29/225` | 29/225 ≈ 0.128889 | 无假设（GRH 作定理） |
| Thm 1.2 `thm:energy` | `MAIN:103-118` | `E_k(A) ≥ (#A)^{2k} X^{-(29/225+ε)}`，`∀k ≥ 1, ε > 0, X ≥ X₀(k,ε), A ⊆ E_dyad(X)`；且 `E_k(A) ≤ κ(#A)^k ⇒ (#A)^k ≤ κ X^{29/225+ε}` | 同上 | 同上 |
| Thm 1.3 `thm:few-pairs` | `MAIN:125-131` | `#{n ∈ [X,2X] 偶 : r₀(n) < n/(768000 log²n)} ≤ C X^θ`，`∀θ > 83/641` | 83/641 ≈ 0.129485 | 同上 |
| Thm 1.4 `thm:kloosterman` | `MAIN:163-176` | 假设 `eq:pkb` 下 `E(X), E_dyad(X) ≤ C X^θ`，`∀θ > 19/150` | 19/150 ≈ 0.126667 | **单假设**（level 2） |
| Thm 4.4 | `MAIN:1001` | 幂节省渐近 `‖R(n) − n·𝔖_{⌊X^{1/3}⌋}(n)‖ ≤ X^{1−δ}`，例外 `X^{1/3+ε}` | 1/3 | 无假设 |
| Prop 7.6 / Thm 7.7 | `MAIN:1682` / `1718` | 单因子构造的中间里程碑 | 0.2173 / 0.1841084 → 23/160 | 无假设 |
| Thm 8.7 `thm:dyadic-225` | `MAIN:2007` | 主二进定理（`E_dyad(X)`） | 29/225 | 无假设 |
| Thm 9.2 / 9.3 | `MAIN:2090` / `2102` | 能量定理与小能量推论的组装 | 29/225 | 无假设 |
| Remark 1.5 / 12.1 | `MAIN:178-191` / `2310-2317` | `0.128418`（64209/500000）与 `0.12366`（6183/50000）**公告** | — | **level 3：公告 + 有限有理证书** |

`2/15`、`11/84`、`17/131` 三个中间指数**不在 MAIN 中出现**（只在 `RM:41`、`COMP` 与 Lean 里）；`0.1283` 这个「天花板」数字**在两篇论文中都不存在**，只出现在 `HUMAN-CONTRIBUTIONS.md:51,119,185`。

### 2.2 加性能量下界如何与 29/225 对接（契约 §1.1 核心）

**定义**（`MAIN:98-101`）：`E_k(A) = #{(a₁..a_k, b₁..b_k) ∈ A^k × A^k : Σa_i = Σb_i}`，有序、无 `1/k!`；`E₁(A) = #A`；`κ = k!` 恰对应 `B_k` 集。

**「遗传性」的准确含义**：`E_k(B) ≤ E_k(A)` 对 `B ⊆ A`（`MAIN:1066`），加上「被保护的缺口在每个下四分位上**逐点**成立，与目标集大小无关」（`MAIN:2100`）。

**链**（`MAIN:1062-1160`，`COMP:1408-1584`）：

1. **矩 Parseval**：`∫_𝕋 |Â(α)|^{2k} dα = E_k(A)`（`MAIN:1068-1071`）。
2. **有效规模**：`M_k(A) := m^{2k}/E_k(A) ∈ [1, m^k]`（`MAIN:1062-1065`）——「Weighting by the `2k`-th moment `|Â|^{2k}` replaces `m = #A ≥ 1` by the effective size」。
3. **矩谱测度与偏移界**：`|S_η(A)| ≤ (η^{2k}M_k)^{-1}`，偏移矩 `≤ 2Q₁²E_k + 2Q₁m^{2k}D_k`（`D_k = max_{u ≤ kX} τ(u)`），`∫_{S'}(X/B)² ≪ η^{−2k}L²D_kX(1/B_min + 1/M_k)`（`MAIN:1074-1085`）。
4. **k-重 Schur 不等式**：`W_{A,k,M,N}(α) = Σ_{n,n'∈J_N}Σ_j w_{2M}(j)ρ_{A,k}(jn')e(jnα)`，`∫_E|T₀|² ≤ 4‖a‖₂²‖b‖_∞²/(ηm)^{2k}·sup_E W`（`MAIN:1086-1090`）。
5. **三元组与近周期**：`#T_{A,k}(N) ≤ D_τ m^{2k}`，`1 ≤ |h_τ| ≤ kX/N`；在 `N ≤ ¼v₀M_k(A)` 下存在步长 `d = |h_τ| ∈ [1, kX/N]` 保留 `v₀/(2D_τ)` 份额（`MAIN:1091-1094`）——这一支给出 `1/3` 遗传能量（`COMP:1485` Thm 5.3）。
6. **Prop 5.1(1)**（有效规模分支界，`MAIN:1098-1150`）：关键抵消是 `∫_{U∖G_T}|T_ξ|² ≤ 4MX^{4ε}/(ηm)^{2k}·v₀Nm^{2k} ≤ 8L^{2kB_η}X^{1+4ε−λ}`——**`m^{2k}` 恒等抵消**（`MAIN:1138-1143`），与 `N > X^r/2` 矛盾。
7. **Prop 5.1(2)**（五段四分位→二进传递，`MAIN:1155-1158`）：`(#A)^{2k} ≤ 5^{2k}(#B_*)^{2k} ≤ 5^{2k}2^aX^aE_k(A)`，取 `X₀` 使 `5^{2k}2^a ≤ X₀^{β−a}`。
8. **29/225 专属解析输入**：Prop 8.3 证书 `b_cert > 1/87000`（`MAIN:1877-1892`）；七分支被保护缺口 `Σα_ι(W_ι*V'_ι)(n) ≤ 0` 且 `Σα_ι(W_ι*f_ι)(n) ≤ −b_*X/8`（`MAIN:2032-2036`）；Prop 8.4 素盒整因子（(WF1)–(WF4)，`δ₀=1/200`、`κ₀=1/8`，`MAIN:1906-1935`）；Prop 8.6(2) 公共记录准入 + `(D_k)`（`MAIN:1995-1999`）；**Thm 8.5 `thm:typeI2-shell`**（`MAIN:1939-1972`）。
9. **Thm 9.2** 组装（`MAIN:2090-2100`，`COMP:3218-3233`）：结论是「每个非空 `B ⊆ T_qtr(Z)`（`Z ≥ X₁`）满足 `(#B)^{2k} < Z^a E_k(B)`」。
10. **读出**：`k = 1` 时 `E₁(A) = #A`，得 `#A ≤ X^{29/225+ε}`（`STMT:28` 原文亦如此说明）。

**我方判读**：论文的机制是「**界有效规模 `M_k`，再在 `k = 1` 读出 `#A`**」的反证式，而不是对 `#A` 的直接估计。因此「加性能量下界给出 29/225」这句话只在 `k = 1` / 小能量意义下准确。对我方的直接价值见 §5.2（遗传性打包技巧）。

**平凡界对照（我方补充计算）**：`A ⊆ [X,2X]` 时 `k`-重和的取值范围 `⊆ [kX, 2kX]`，鸽巢给 `E_k(A) ≥ |A|^{2k}/(kX)`。故论文的 `|A|^{2k}X^{-(29/225+ε)}` 比平凡界**强 `X^{196/225}` 倍**。取 `k = 2`：若 `A` 含 Sidon 子集 `S`（`E₂(S) = |S|²`），则 `|S|² ≥ |S|⁴X^{-θ}`，即 **`|S| ≤ X^{θ/2} = X^{29/450} ≈ X^{0.0644}`**——「例外集不含大 Sidon 子集」是该定理的一个具体结构推论（**但例外集在已验证区间为空，故无任何数值检验途径**）。

### 2.3 双槽有符号标记除数筛（权重逐字）

- **标记粗糙权**（Def 6.1，`MAIN:1201`）：
  `W(n) = 1_{J_X}(n)·Φ_Z(n)·Σ_{d|n} c(d,n)`，`Z = ⌈x^t⌉`，`J_X = (⌊β₀x⌋, ⌊γ₀x⌋]`，系数满足 (M1) `c(d,n)=0` 除非 `Φ_Z(d)=1, d ≤ x^h, Ω(d) ≤ k₀`；(M2) `Σ_{d|n}|c(d,n)| ≤ X^{o(1)}`；(M3) 商集分划为 `B ≤ X^{o(1)}` 个区间使 `u ↦ c(d,ku)` 为常数。**系数取两号**（证书里例如 `F.1 = −40000000`）。
- **带符号 Möbius 前缀权**（Lemma 6.2，`MAIN:1227-1229`）：
  `U_{Z,D₀}(w) = Σ_{e|w, e∈S_{<Z}, e<D₀} μ(e)`，`V_{Z,D₀}(w) = Σ_{s|w, s∈S_{<Z}, μ(s)≠0, s≥D₀, s/P⁻(s)<D₀} μ(s)Φ_{P⁻(s)}(w/s)`，恒等式 `Φ_Z = U + V`（`MAIN:1233`），证明是最小素因子配对 `μ(qe) = −μ(e)`（`MAIN:1266`）。
- **两因子形式**（Cor 6.3，`MAIN:1270-1276`）：`Φ_Z(u)Φ_Z(v) = U(u)U(v) + V(u)Φ_Z(v) + U(u)V(v)`——**非对称**（先展 `u`，只对 `U(u)` 展 `v`），理由是「对称展开会把两个停止和相乘」。
- **29/225 实际用的锐表权**（`MAIN:1985`）：`W^♯_{D,I'}(u) = ℓ·1_{I'}(u)·1_{u>1}·μ²(u)·Φ_Z(u)·D(x(u))`；整槽侧梯形权 `w_σ = max(0, min(1, (u−l_σ)/Δ, (u_σ−u)/Δ))`，`Δ = X/1000`（`MAIN:1745`）。
- **两槽**：`L = (X/4, X/2)`、`R = (X/2, X)`（`MAIN:1744`），`slot(j) = L`（j 奇）/ `R`（j 偶）（`MAIN:1769-1773`）；「交替分解槽与整槽，使两个标记因子共用同一次比较」是双筛的核心（`MAIN:223-226`）。
- **83/641 侧的权**（`COMP:3262-3270`）：`W^-(u) = 1_{u∈I}ℓΦ_{Z₄}(u)Σ_{d|u}c^-_u(d)`，表 `τ^∓` 存 55,196 个系数（界 `5Q₄`，`Q₄ = 10⁸`），网格 `(H, L₀, U_I) = (641, 83, 362)`——**`83/641` 这个分数就是这张表的网格参数**。

### 2.4 `83/641`（`goldbach_unconditional_few_pairs_eighty_three_641sts`）

- 精确陈述：`∀θ > 83/641, ∃C > 0, ∀X ≥ 3: #{n ∈ [X,2X] 偶 : r₀(n) < n/(768000 log² n)} ≤ C X^θ`；`r₀(n)` 为有序素数对计数（`MAIN:122`）。
- 常数来源：`c₀ = c₄/64 = 1/768000`，`c₄ = 1/12000`（`COMP:3276-3284`）。
- **它是终端推论**（`MAIN:2110`），来自更早的「仅 Type I 双表」`DoubleSieve4`（`COMP:124`），**不是 29/225 的引理**；Lean 侧 `DoubleSieve.lean:141-147` 由 `Goldbach.goldbach_few_pairs_eighty_three_641sts LFunction_eq_zero_re` 给出。
- **我方新增观察（10A-E7）**：阈值 `n/(768000 log² n)` 在 `n < 2.9178×10⁸` 时 `< 1`（我方二分求解 `n = 768000·(ln n)²`，交叉点 `291,777,528.8`；`n = 10⁸` 时阈值 `0.3837`，`n = 2.92×10⁸` 时 `1.0007`，`n = 4×10¹⁸` 时 `2.84×10⁹`）。在 `n < 2.9178×10⁸` 区间，集合 `{n : r₀(n) < 阈值}` 退化为 `{n : r₀(n) = 0}` = **真正的例外集**，在已验证区间（`n < 4×10¹⁸`）内**恒空**。`2.9178×10⁸ < n ≤ 4×10¹⁸` 区间内阈值介于 `1` 与 `2.84×10⁹` 之间，我方**未独立复算**该区间偶数的最小素数对表示数（按 Goldbach 彗星下包络估计远超阈值）。无论哪种情形，`83/641` 都是**纯渐近陈述**（常数 `C` 未跟踪），没有可证伪的有限数值足迹，不能作为数值检验对象。

### 2.5 `eq:pkb ⇒ 19/150`

- **`eq:pkb` 逐字**（`MAIN:150-160`）：对任意支集 `⊆ [1/2, 5/2]` 的 `ω ∈ C^∞`、任意 `ε > 0`，存在 `K` 使
  `|Σ_{⌊J⌋<j≤⌊2J⌋} γ_j Σ_{1≤h≤⌈5H/2⌉, (h,R)=1} ω(h/H) e(τh/H) S(m, s·j·R̄; h)| ≤ K(1+|τ|)⁷(RmJC)^ε (1+T)^{1/2} · C²A/(C+√M) · √(1+M/C²+√d/R) · √(1+M/C²+J/R)`，
  其中 `C = H√R`、`g = gcd(R,m)`、`d = gm`、`M = mJ`、`T = C/(√max(m, R²/g)·√max(J,R))`、`A = (Σ|γ_j|²)^{1/2}`。
- **用途单一**：它是「两光滑侧盒输入」，把短素数截断从 `x^{1/8+a/4−σ}`（level 1）抬到 `x^{1/4−σ}`（`MAIN:226`、`COMP:3599`）。
- **Lean 侧假设**：`Goldbach.DS7.PublishedKloostermanBoundWith (1/2)`（`STMT:815-832`），即「Pascadi Cor. 5.5 形式、Selberg 指数 1/2、对调制参数一致」。**状态 level 2**；`RM:31` 与 `MAIN:200` 自述：结构因子已与已发表证明比对，但**对 `τ` 的一致性只是一个未完整写出的草图**；`STMT:844` 进一步自认「is expected to follow from the published corollary」。
- **我方判读**：`19/150` 的可信度 = （Pascadi Cor. 5.5 的真实性）×（`τ`-一致性草图是否成立）。后者**未经评审**，且与 Wave 6B 我方对 Kim–Sarnak 迁移 B13 的 `1/1280` 壁垒属同一类「谱界到一致化」缺口。**不得作为事实引用。**

### 2.6 `Type I₂`（`thm:typeI2-shell`，`MAIN:1939-1972`）

- 盒 `T(α)` 在 `(n, v, w)` 上，`K₀⁻¹X ≤ Y₀D₁D₂ ≤ K₀X`，**`Y₀ ≤ x^{1/8+a/4−σ}`**，谱 `S' = S_η(A) ∩ {B(α) ≥ x^{ρ₀}}`，`0 < ρ₀ < min(a/2, 1/30)`，结论 `∫_{S'}|T|² ≪ x^{1−δ_A}`。
- 它提供两光滑侧盒的稀薄性（`MAIN:2003`）与 `(D_k)` 的 `E(α)` 块（`MAIN:2100`），**是 29/225 相对 `0.1283` 天花板的唯一增量**（`HUMAN-CONTRIBUTIONS.md:51`：Turán–Erdős 配对的 Gemini 4 Neon 团队引入）。
- Lean 对应物：`DoubleSieve5Defs.lean:222` `typeI2Circle`、`:234` `typeI2Grid`（循环格传递，`:456` `gridTransfer`）、`DoubleSieve6AnalyticEnergyGrid.lean:95-102` `energy_typeI2_grid`（以 `m^{2k}/E_k` 为有效目标规模）、`DoubleSieve7Grid.lean:114` `ds7_typeI2_grid`。**`typeI2Grid` 与 `NetBounds` 都是 Lean 对象**（`NetBounds` 是 `DoubleSieve6FiniteNet.lean:46` 的区间算术结构：左右区间 + `mean_lower ≤ tensorMean`），`recompute_nets.py` 是其在 level-3 的 Python 复刻。
- **level-1 有限证书的内核兑现链（我方一手核对）**：`Goldbach.Unconditional.DoubleSieve.lean:162` → `Goldbach.goldbach_exceptional_double_sieve6`（`DoubleSieve6Compact225.lean:10-13`）→ `goldbach_exceptional_double_sieve6_29_225 (hcert : DS6.Compact225Certificate) (H : DirichletLZerosOnLine)`（`DoubleSieve6.lean:19-22`，其中 `Compact225Certificate := Certificate Finite.compact225`，`DoubleSieve6Certificate.lean:8`）→ `DS6.Finite.compact225_certificate`（`DoubleSieve6Data225Certificate.lean:133-134`）← `compact225_certificate_of_checks`，其分量 `priceDk` / `peakDk`（`k = 2..7`，`:18-104`）由 **`decide` + `norm_num [compact225]`** 在内核内完成，`compact225_cutoff`（`DoubleSieve6.lean:9-11`）用 `norm_num` 验证 `exponent = 29/225`。**这与 level-3 的「无任何 Lean」形成鲜明对照**（§2.8）。

### 2.7 GRH 依赖图

- 论文把 Alpöge 的 Dirichlet GRH **当定理用**（`MAIN:75-76`：「author note only; no full prose proof cited」），Lean 内部以 `(H : DirichletLZerosOnLine)` 出现（`MAIN:2179`），由 `LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh` 兑现（`STMT:42-53`）。
- **四个入口**（`MAIN:1477-1483`）：(WF2) 清低 Farey 弧（上弧 Type I 界是初等的）；(WF4) 一致地界窄进程序列窗；粗糙和的区间素数计数；余因子素特征和。
- **经典意义下无条件**（证明中无 GRH 引用）：Lemma 2.1–2.3、3.3、4.1、4.2、6.2–6.4、8.1、9.1、Prop 7.1(1)（上弧）、Prop 8.3（`compact225` 证书：`MAIN:1894`）。仓内另有四条「no GRH used」结果：单位群等价、稀释障碍两条、2-adic 奇偶塔（`RM:63,65,66`、`STMT:851`）。
- **vendored GRH 的完整性**（我方核对 `lean/vendor/grh-compact/PATCHES.md`）：上游 `lsernau/grh-lean@72fead10`，backport 到 Lean v4.33.1 + Mathlib `0df444a`；**`src/Statements.lean` 与 `src/Main.lean` 与上游逐字节相同**；58 个改动文件中 57 个是上游模块（证明体/tactic/显式环参数）+ 1 个新增兼容模块 `Compat433.lean`；唯一标识符改名 `nabla → borelNabla`（与 `PrimeNumberTheoremAnd.Wiener` 共存）；**未新增任何 `sorry`/`axiom`/`native_decide`/`unsafe`/`opaque`**。
- **风险结论**：整条 29/225 链 = （Alpöge GRH 形式化证明正确）× （`goldbach_exceptional_double_sieve6` 的 6,675 模块 Lean 证明保真）。前者**至今无人类数论学家评审、无书面证明**（Wave 7A/8A 已定级为「条件于未评审手稿的机器验证版本」）。

### 2.8 level-3 的「analytic admissions and transfers」究竟卡在哪（契约 §1.2 核心）

**六处逐字缺口声明**：

| 位置 | 原文 |
|---|---|
| `MAIN:180`（Remark 1.5） | "The analytic admissions and transfers needed for these targets remain to be supplied, as discussed in Section 12" |
| `MAIN:2235`（§11.5 What is not formalized） | "The certificates for Remark 12.1 are checked by the public rational scripts. **The analytic column estimates and transfers for cap clipping and degree 8 remain to be supplied here.**" |
| `MAIN:2312`（Remark 12.1） | "Two sharper exponents are announced from exact rational certificates… **The column admissions and analytic transfers remain open here.**" |
| `COMP:3662`（最明确） | "Two sharper exponents are *announced*, not proved in this paper… whereas the analytic part of those arguments—the circle-method power-saving proofs for the adjoined factored columns, the cap-clipped prefix transfers, and (on the spectral track, which includes 3 base chambers and 15 simplices in degree k = 8) the degree-8 whole-box and guard extensions—**is not in this paper and is not formalized in Lean**" |
| `COMP:3532` | "neither a Lean replay of their rational certificates … nor proofs (on paper here or in Lean) of their factored-column circle-method admissions (`KW-1`, `KW-1c`, `LM-3`, `FM-1`), cap-clipped prefix transfers, and degree-8 whole-box and guard extensions have been formalized." |
| `RM:32`（level 3 定义） | "The analytic part, which says which estimate is admitted for each class of terms and derives the exponent from the certificate, is in working notes that are not part of this release and has not been refereed to the standard of the level-1 results. **There is no Lean formalization.**" |

**我方一手确认的机制（读 `check_admissions.py` 全文 + 独立重跑）**：

1. 证书的逻辑形式是「**若**每个活跃因子键的指数盒满足 LM-3 / FM-1 / KW-1 / KW-1c 四族线性不等式之一，**则**终端相关下网为正、指数为 `t`」。
2. `check_admissions.py` 做的**全部**事情：对每个因子键构造裁剪盒 `P = ∏_r[lo_r,hi_r] ∩ {Σz_r ≤ cap}`，精确枚举顶点（`:22-53`），对四族**硬编码**线性型取最大值（`check_lm3 :74-99`、`check_fm1 :102-137`、`check_kw :140-195`），断言最小余量 `> 0`（`:314` `"ADMISSION FAILURE on {k}"`），并与存档审计逐项比对（`:323-326`）。
   - LM-3（`THETA = F(7,32)` 写死在 `:19`）：`2u+v<1`、`2u+5v<2−(1−t)θ`、`(2+2θ)u+(5−2θ)v<2`、`4u+5v<3`；
   - FM-1：`v ≤ u`、`2x−v<1+t`、`3x−v<2`、`24x+12v<15+t`、`22x+13v<14+2t`；
   - KW-1 / KW-1c：`η < 1/14`、`s₁ > 6η−t`、`s₂ > 6η−t`、`s₁ > 4η`（及单素变体）。
3. `recompute_nets.py` 另有**自己的**准入表（`NET:286-360`，整数缩放形式，如 `NET:302-305`：`2u+v<H`、`32(2u+5v)+7(H−L)<64H`、`78u+146v<64H`、`4u+5v<3H`）——**裁剪量与准入表是纠缠的**：「体积计算」本身由同一批被假设的不等式驱动。
4. **所以「admissions」= 被假设的、具名的解析不等式族；「check」= 这些不等式在指数参数盒上可满足（正余量）的有限有理验证；「transfers」= 把实际展开的每一列变成可套用某族不等式的指数向量形式的前缀/裁剪/次数-8 传递引理。** 前者在验证器里是硬编码常数，仓库内无任何文件推导；后者完全未发布。

**与我方 Wave 8B 审计的对应关系**：

| 我方 Wave 8B（frontier `5d25f215` level-1） | 本轮 level-3（`c4d6a49c12`） |
|---|---|
| `typeI2Grid` 四块分解（主项 Ramanujan 对角恒等式 / lower Farey Parseval / top Poisson + 初等四阶矩 + 模提升 + 谱测度 CS / 大侧 majorant）**逐项复算 `≤ 7X^{1−r}`**，全部在 Lean 内 | 同一架构推广到 6–7 阶段 + cap 裁剪 + 次数 8；**无 Lean**；只有 Python 精确有理重算（**我方两条轨全部从零重算通过**：Dirichlet 轨 917.76 s、相关下网 `2.9978e-06 > 2/10⁶`；谱轨 996.8 s、相关下网 `6.6972e-05 > 66/10⁶`；腔室/单纯形计数 45,307 / 2,030,921 与 28,529 / 1,735,672 与存档逐位一致） |
| `NetBounds` 体积在 Lean 内（`DoubleSieve6FiniteNet.lean`） | `recompute_nets.py` 用 `Q_REF = 10²⁶` 重算单纯形质量包络（Grundmann–Möller 立方求积 + Taylor 余项），断言相关下网 `> 66/10⁶` / `> 2/10⁶` |
| 唯一 GRH 入口 `ds5_prime_residual_twists` | 谱轨另需 `2θ_spec = 7/32` 的调制一致化 Pascadi 界 + Lichtman Prop 5.2 的改编 + 一致 Hecke 矩（`MAIN:2315`）；Dirichlet 轨需复合模 Weil 界（Pascadi Lemma 3.7） |

**结论**：`0.128418` / `0.12366` **不是定理**。它们是「若四族解析不等式对相应列成立，则指数为 `t`」的**条件性**公告，且条件侧（列准入 + 裁剪/次数-8 传递）**既无纸面证明也无 Lean**。仓库三处文档对「纸面证明是否存在」说法互相矛盾（`CERT:3` vs `RM:32` vs `COMP:3662`）。

---

## 3. 第二部分：《Two primes and four powers of two》（`Zenodo 24658988`，K=4）

完整记录见 `work/agent2_k4_paper.md`（489 行）。

### 3.1 主定理逐字

> There exists `N₀ ∈ ℕ` such that for every even `N ∈ ℕ` with `N ≥ N₀`, there exist prime numbers `p, q ∈ ℕ` and natural numbers `ν₁, ν₂, ν₃, ν₄ ≥ 1` satisfying `p + q + 2^{ν₁} + 2^{ν₂} + 2^{ν₃} + 2^{ν₄} = N`.（`tex:71-77`）

- 重复、`p = q`、`p = 2` 均允许（`:91`）；**定理 1.1 对 `ν_i` 无上界**；定量定理 1.2（`:122-128`）限制 `ν ∈ {1..ℓ(N)}`，`ℓ(N) = ⌊log₂(N/(16 log²N))⌋₊`（`:96,103`），定理 1.1 「by inclusion」（`:110,130`）。
- 论文**不使用** level 1/2/3 词汇（NOT FOUND），只说「The entire argument is formalized in Lean 4」（`:44`）；仓内 `RM:48` 标为 level (1)。常数 `5/1000`、`A = 389/2500`、`B = 5703/40000` 在论文与 Lean 间逐项一致。

### 3.2 方法骨架

- **不是**经典主/劣弧拆分（NOT FOUND：「minor arc」「circle dissection」）。圆周按 `(u(α), v(α)) ∈ ℂ²` 是否落在认证多胞形 `region₂(facets, 1+10⁻⁴)` 分成 `Ω` 与 `bad₂`（`:889`）；`Q = ⌊X^{1/2}⌋` 的 Farey 弧（`:483-489`）**只**用于外部-`L²` 机器（Lemma 4.5–4.7、Prop 4.8），从不用来取主项。
- 主项由 Ramanujan 模型 `g_{R₁}`（`R₁ = ⌊X^{1/3}⌋`，`:482,487`）与 `g_{R₂}`（`R₂ = ⌊X^{4999/10000}⌋`，`:612`）**算术地**得到（`:887`），不走主弧积分。
- 「奇偶分裂」= **指数 `ν` 的奇偶**（`:375-380, 83, 761`）；「2-adic」「tower」「valuation」在论文中 NOT FOUND（仓内 `RM:66` 的 2-adic 奇偶塔是**另一条**结果）。
- 额外平均：尺度 `Nℓ⁴`（`:98`）、带符号 15 单项式设计并减去 2/3 次模式（`:774-781, 794`）、以及 `d | 2^{ν₁} − 2^{ν₂}` 迫使 `ord_d(2) | ν₁ − ν₂` 从而封顶可容许对（`:761`）。
- **三大配料（我方一手读 `:81-86`）**：① **带符号奇偶设计 + 转移算子多胞形**——按 `N mod 3` 取 `W_κ = 1 ± 1/5` 加权 `Λ mod 3`，把 `Σ_{ν≤ℓ} e(2^ν α)/ℓ = u(α) + v(α)` 按 `ν` 的奇偶分裂，得四项幂计数与被减去的 2/3 次模式计数的带符号组合 `T_W(N)`，其模型主项 `≍ Nℓ⁴`；在紧多胞形 `R' ⊂ ℂ²` 上 `|ψ_D(u,v)| ≤ (1−10⁻⁵)(A(|u|²+|v|²) + 2B·Re(u\bar v))`，`A = 389/2500`、`B = 5703/40000`，并用**交替倍增转移算子的 Collatz–Wielandt 不等式**把 `meas_𝕋{(u,v) ∉ R} ≤ X^{−67/200+ε}`（注意 `67/200` 这个指数）。② **`R'` 外的幂节省 `L²` 质量**——循环窗 Fejér majorant（`m = ⌊log₂(Z³)⌋` 个指数）+ Heath-Brown 4 阶恒等式 + Fejér 加权 Schur 检验 + 步进数列方差，因 `a = 67/200 > 1/3` 而省一个 `X` 的幂。③ **mod-3 权与类限制 Selberg `Λ²` 筛**——同奇偶位移 `2^{ν₁} − 2^{ν₂}`（`3 | c`，阶质量 `σ − σ_odd`）与混奇偶位移（`3 ∤ c`，`σ_odd ≥ 27/50`，权 `24/25`）分离；在模型截断 `X^{4999/10000}` 处类限制 Selberg `Λ²` 筛给出 `T_W(N)` 的下界，系数在每个 `N mod 3` 类都 `> 1/100`（尺度 `Nℓ⁴`），于是 `T_W(N) ≤ (36/25)·R₄(N)`，去素数幂后 **`r₄(N) ≥ (5/1000)·N·ℓ⁴`**。

### 3.3 外部输入

| 输入 | 位置 | 状态 |
|---|---|---|
| Dirichlet GRH 作为 Lean 定理（经 Prop 3.2(i)-(iii)、Prop 3.3） | `:79` | 「without an accompanying full prose proof」 |
| Davenport 零点计数 + 截断显式公式 | `:142`，Lemma 3.1 `:144-156` | 经典 |
| Heath-Brown 1982 四阶恒等式 | `:548` | 经典 |
| `PrimeNumberTheoremAnd` | `:987` | 形式化库 |
| **不需要**超越平方根的分布水平定理 | `:81`「it requires no beyond-square-root level-of-distribution theorem」 | `STMT:496`「No external prime-pair sieve hypothesis is assumed.」 |

历史注记：早期 K=4 陈述曾假设 `JTPairBound`（Johnston–Trudgian Prop. 2），后被移除（`lean/Goldbach/Linnik4.lean:12-14`、`Linnik4Defs.lean:448`）。

### 3.4 K ≤ 3 的墙（来自 frontier 台账）

| 台账条目 | 内容 |
|---|---|
| `F-K3-008`（`LEDGER:1640-1645`） | 「For K=2, the circle mean forces `C < 1.55806`, below sieve parity 2. For K=1 the simultaneous dilution `Λ**` kills all `N − 2^ν` pairs」 |
| `F-K3-002`（`LEDGER:1600-1605`） | K=3 四阶矩路线「requires a pair constant below 1.1959 … The parity limit of this sieve model is 2」，但「Ordinary K=3 is not parity-blocked at every pair price」 |
| `F-K3-036`（`LEDGER:1836-1841`） | 「X4 subsequently certified K=4 at `C = 4` … A further K=3 step must price its own region, odd/even exponents and prime powers」 |

**与我方的交叉验证**：这些「配对常数 < 阈值 vs 奇偶极限 2」的表述与我方 Track A 的临界系数 `c* ≈ 0.656 < 1`、Wave 4B `parity_auditor` 的 Selberg 地板是同一堵墙的两种记账法——**两套独立工作给出同一定性结论**，这是一条有价值的相互印证（但也意味着 K=3/K=2 的推进需要真正的奇偶破缺机制）。

### 3.5 与例外集论文的关系

**完全独立**。我方对 `Goldbach.Linnik4` 的传递 import 闭包为 241 模块，模块名与全文 0 命中 `DoubleSieve`/`DS6`/`DS7`/`FewPairs`/`Kloosterman`/`Pascadi`/`Lichtman`/`twenty_nine_225ths`/`nineteen_150ths`；论文只用类限制 Selberg `Λ²` 筛 Prop 5.2（`:658-665`，由 Lemma 5.1 + Prop 3.2(ii) 在论文内证明）。`29/225` 与「double sieve」在 K=4 论文中 NOT FOUND。

### 3.6 K=4 侧的文档缺口

- 加权对应物 `linnik_four_powers_weighted_unconditional`（`Unconditional/Companions.lean:375-381`、`VERIFY.md:30`、论文 `:130,915`）**在 `STATEMENTS.md` 无条目**（grep 只命中 485/488/493/867），`RM:48` 也只列普通形式。
- `STMT:5` 与 `RM:117` 仍写重建「pending」，而 `VERIFY.md:11` 记录 `failures=0 blocked=0 total=6675`；论文 `:901` 自述四幂次 replay「stopped at 45 minutes」（`VERIFY.md:30`，峰值 12 GiB）。

---

## 4. 第三部分：`goldbach-proofs` 新合入审计

### 4.1 `ChenSparseCubicTargets`（`5c1fd22`，12:14:23 CST）——Wave 9A 方法复现

完整记录见 `work/agent3_sparse_cubic.md`（工具：`closure_scan.py` / `dep_trace.py` / `import_usage.py` 的副本 + 两个去 import 行假阳性的改编版）。

**主定理（`ChenSparseCubicTargets.lean:1177-1179`，我方一手读取）**：

```lean
theorem Conjectures.Goldbach.ChenSparseCubicTargets : (by
  classical
  exact let ch := fun p : ℕ => Nat.Prime p ∧ (p+2).primeFactorsList.length ≤ 2;
    ∃ δ C : ℝ, 0<δ ∧ δ<1 ∧ 0<C ∧ ∃ T : ℕ, ∀ X : ℕ, T≤X →
      (((Finset.Icc X (2*X)).filter (fun n : ℕ => 1≤n ∧
        ¬ (∃ p q : ℕ, ch p ∧ ch q ∧ p+q = 6*n^3+4))).card : ℝ) ≤ C*(X:ℝ)^(1-δ))
  := CubicChen.cubic_from_hua (CubicHuaTransfer.affine_subset_hua CubicHuaFourier.eighth_plain)
```

- **数学目标**：稀疏三次值域 `{6n³+4 : n ∈ [X,2X]}` 上的**例外集幂节省**——`ch p` 即「`p` 素数且 `p+2` 至多两个素因子」（陈素数）；存在 `δ ∈ (0,1)`、`C > 0`、`T`，使 `X ≥ T` 时不是两陈素数之和的 `n` 的个数 `≤ C·X^{1−δ}`。**陈述零假设形参**。
- **实际指数**：`slices_from_hua`（`:1155-1157`）取 `δ := κ/3`，`κ ≤ 1/4` 来自 `block_budget`/`BlockSaving`，故 **`δ ≤ 1/12`**，常数 `C = max (3200·C_Hua, 1)`。以目标量级 `N ≈ 6X³` 计，例外集 `≲ N^{(1−δ)/3} ≤ N^{1/3}`。

**传递闭包（`closure_scan.py` 原样输出）**：**11 模块 / 177,837 行**（扫描口径；真实 177,826），0 缺失；**12 类禁用构造在代码与注释/字符串中均为 `{}`**；`#print axioms` **0 次**；`GRH` 14 次**全部是 `section GoldbachGRH…` / `end` 标识符对**（`FrontierSkirtPolylogModuli`，7 对 × 2）；`FrontierNoSiegelZero` 3 次（`Taskbce67…` 2 次 + 其自身 1 次）。

| 模块 | 行数（真实） | 角色 |
|---|---:|---|
| `Goldbach.ChenSparseCubicTargets` | 1,180 | 目标（89 个顶层声明） |
| `Cuts.Taskbce67d4a088a33fc40a0cd0d` | 37,178 | **陈块估计** `ChenSquareSample.ChenMinor.block_saving`（「due to chth1z, commit 49c9ae6f」）+ `prime_sum_energy` / `pairValue` / `lower_sieve_pair` |
| `Goldbach.FrontierSkirtPolylogModuli` | 49,520 | 内部引理 `Vx.V59` / `Vx.V1o`（经 `principal_window_zeros` 可达） |
| `Goldbach.RoughFifthMass` | 45,427 | `A2Upper` 链 + `Mertens` 命名空间 |
| `Cuts.Taske724d7d203de1af512de02c5` | 18,453 | `A2Upper.upper_general` |
| `Goldbach.B13BilateralVaughanReduction` | 10,029 | `BombieriVinogradov.LargeSieve.sum_units_eq_sum_residues`（`Taskbce67:30633`） |
| `Goldbach.FrontierNoSiegelZero` | 8,963 | **NSZ** |
| `Goldbach.UnconditionalMinorFiveSixths` | 3,517 | `OAI.Problem337.RealPhase.phase` |
| `Goldbach.FareyInitialSieveLower` | 2,780 | `FareyBrun.rank` |
| `Cuts.Task7f8e9af21a4b2d0d31b4f289` | 673 | `Taskf7c18a375028fb1ff2783f5b`（次数 ≥ 2 多项式的**对能量界**，纯组合） |
| `Cuts.Task15427979739773da697a0459` | 106 | `r` 次矩正交恒等式（纯 Fourier） |

**是否暗含 `FrontierNoSiegelZero`：是，且承重。**

- 文件 `FrontierNoSiegelZero.lean`，429,900 字节，**sha256 `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1`**（我方实算，与 Wave 7A/8A/9A 审计的**同一份文件**）。
- 唯一 import 路径：`Taskbce67d4a088a33fc40a0cd0d.lean:8`（目标文件本身不 import 它）。
- 唯一真实消费点：`Taskbce67…:17873`，在 `theorem nonprincipal_log_region`（`:17869`）内——我方一手核对逐字为 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`。
- **12 跳依赖链（2 个文件，每一跳都经人工确认为真实 `obtain`）**：
  `ChenSparseCubicTargets:1177` → `cubic_from_hua:1168` → `slices_from_hua:1155` → `actual_blocks:1153`（= `ChenSquareSample.ChenMinor.block_saving`）⇒ `Taskbce67:37008 block_saving` → `physical_block:36500` → `physical_windows:34727` → `prime_window:30573` → `logprime_rows:28535` → `small_conductor_prime_intervals:21649` → `primitive_interval_family:21534` → `nonprincipal_window_zeros:21322` → `low_conductor_zero_mass:17915` → `nonprincipal_log_region:17869` → **`:17873` 消费**。
- `dep_trace` 的保守性说明：它只为名字长度 ≥ 6 的声明建节点，而该仓大量使用混淆短名（`V1mo`、`V127`、`V1qg`），因此可达性结果**只会漏路径、不会造路径**；上述路径是人工核验的真实路径。
- 该声明本身（`FrontierNoSiegelZero.lean:8957-8963`）**无假设**，由 `no_siegel_zero_of_primitive_gap` + `OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof` 给出，文件头署名「Joseph M. Reilly … jmreilly1113/siegel-zeros-audit」。即仓内是**把它当定理证出来**，而不是当假设。

**与 `ChenSquareTargets` 的差异**：

| | `ChenSquareTargets`（Wave 9A 已审） | `ChenSparseCubicTargets`（本轮） |
|---|---|---|
| 值域 | `{6t²+4 : t ∈ [1,X]}` | `{6n³+4 : n ∈ [X,2X]}`（二进块） |
| 常数 | 无（`≤ X^{1−δ}`） | 显式 `C = max(3200·C_Hua, 1)` |
| 指数 | `∃δ ∈ (0,1)` 未指定 | `δ = κ/3 ≤ 1/12` |
| 闭包 | 15 模块 / 176,880 行 | **11 模块 / 177,837 行**（= 平方闭包 **减去** 4 个小模块 `Cut7efff…`/`Task763de…`/`Task499aa…`/`Task29b8b…` 共 196 行） |
| 新工具 | — | **三次 Hua 八次矩**（`eighth_plain:512`，`∫₀¹‖Σe(n³x)‖⁸ ≤ C·X^{5+ε}`，模块内从零证出）、**二阶差分纤维界**（`rep(x,h,k) = 3hk(2x+h+k)`，`fiber_count:138`，`uniform_fibers:179`）、仿射传递（`collision_injection:558`、`affine_subset_hua:589`）、Hölder 探测（`(8/7,8)` 与 `(7/3,7/4)`）、**62 窗口尺度分解**（`choose_window:1078`、`parent_of_slices:1110`） |
| 绕开的平方专用机器 | — | `large_quadratic_convolutions` / `chen_convolution_zero` / `indices_of_blocks` / `exceptionalIndices` **全部 0 命中**；`ModEq` 只用 1 次（`:998`，为满足 `BlockSaving` 的 `Nat.mod T 6 = 4`） |

**稀疏性是否承重（不可迁移到全体偶数）**：**是，且是结构性的**。① `BlockSaving` 只在 `10N ≤ 4T ≤ 14N` 的**窗口**内给配对下界，`choose_window` 需要 `t³ ≍ X³`——**三次增长正是使有界个（`j ∈ [3,64]`，62 个切片）窗口覆盖 `n ∈ [X,2X]` 的原因**；对一般偶数目标集不存在有界窗口覆盖（每个 `T ∈ [N,2N]` 都要自己的切片）。② `scalar:1020` 用 `n ≤ 50x³` 把 `1−κ` 转成 `1−κ/3`——**指数 `1−κ/3` 是 `N ≍ X³` 的直接产物**。③ 结论界的是**参数** `n` 的个数，**模块中没有任何一步能界「不超过 `N` 的例外偶数个数」**，把索引集 `Icc X (2X)` 换成全体 `n ≤ N` 则证明处处失效。

**死 import / 死声明**（`import_usage_full.py`，排除 import 行）：目标文件的 3 条 import **全部有真实使用**（`Taskbce67` 的 1,638 个声明中真正跨模块使用的只有 5 个：`BlockSaving`、`block_saving`、`prime_sum_energy`、`pairValue`、`lower_sieve_pair`；其余 17 个命中是与目标自身声明的短名碰撞）；但**闭包内 11 个模块中有 7 个的「头条定理」从未被其导入者引用**（`Task7f8e9…`、`Taskbce67…`、`FareyInitialSieveLower`、`UnconditionalMinorFiveSixths`、`B13BilateralVaughanReduction`、`FrontierSkirtPolylogModuli`、`Taske724…`/`RoughFifthMass`）——**这些「frontier 模块」是因其内部引理被导入，而非因其结论**。审计时不能只看头条名字判断信任面。

**判定**：形式上是**无假设的 Lean 定理**（闭包 0 禁用构造、0 `GRH` 假设），但**实质上条件于 `FrontierNoSiegelZero`**（12 跳链、真实 `obtain`）；唯一重解析输入是研究级断言 `ChenSquareSample.ChenMinor.block_saving`（「the verified Chen block estimate … due to chth1z」）。证据等级 **L1 + L3**（未做 L2 构建；闭包内 `#print axioms` 为 0，仓内亦无公理审计可交叉核对；平台 CI 的 `formal Lean verdict` 不等于我方独立构建）。残余风险：三次 Hua 输入依赖 `Taskf7c18a375028fb1ff2783f5b`（对**所有** `natDegree ≥ 2` 多项式的对能量界，此处取 `P = X³`），该陈述对次数 ≥ 2 是标准的，但我方未审计其证明。

### 4.2 `d560cb8` / `b763866` / `eaea817`：Ramanujan 和界、调和界与对角分裂工具

完整记录见 `work/agent4_ramanujan_tools.md`。

**文件清单**（`C:/temp/w10a_gp/lean/Conjectures/Goldbach/`）：

| 模块 | 行数 | 提交 | 闭包 | 禁用构造 / `GRH` / `FrontierNoSiegelZero` |
|---|---:|---|---|---|
| `RamanujanSumBasics.lean` | 507 | `eaea817`（11:05） | ∅（仅 Mathlib） | 0 / 0 / 0 |
| `MajorArcLocalModel.lean` | 631 | `eaea817` | `{WeightArcSplit, CircleCoefficient}` | 0 / 0 / 0 |
| `MajorArcResidueModel.lean` | 285 | `b763866`（11:28） | 4 模块 | 0 / 0 / 0 |
| `RamanujanSumBounds.lean` | 342 | `d560cb8`（12:15） | `{RamanujanSumBasics}` | 0 / 0 / 0 |
| `HarmonicBounds.lean` | 596 | `d560cb8` | ∅（仅 Mathlib） | 0 / 0 / 0 |
| `ResidueDiagonalSplit.lean` | 282 | `d560cb8` | `{MajorArcResidueSplit}` | 0 / 0 / 0 |

仓内自带的守卫正则（`tools/goldbach.py:410-421`）对 9 个文件给出 0 违规；`research/notes/goldbach-import-tools-2026-11-29.md:325-327` 自述这些模块**尚未进入 `verified-imports.json`**，且**仓内没有任何文件 import 它们**。未跑 `lake build` / `#print axioms`，故「仅标准三公理」的说法**未验证**。

**关键陈述**：

- `cR q k = Σ_{a ∈ Icc 0 q, (a,q)=1} E(ak/q)`（`RamanujanSumBasics.lean:37-39`）。**用 `Icc` 而非 `range`，故 `cR 1 k = 2`**（`:174` `cR_one_eq_two`，非标准约定；模块 `:25-27` 自述，所有与 `φ`/`μ` 比较的陈述都带 `q ≠ 1` 或 `2 ≤ q`）。
- `RamanujanSumBounds`：`cR` 的 gcd-除子展开（`:50`）、**`‖cR q k‖ ≤ gcd q k`（`:286`）**、`q/gcd(q,k)` 非平方自由时消失（`:107`）、`gcd = 1 → cR q k = μ q`（`:134`）、乘法性（`:142`）、素数幂显式值（`:201`）、`≤ q`（`:318`）。方法注记（`:27-31`）：除子和上的三角不等式只给 `σ(gcd)`，**要 `gcd` 界必须用乘法性**。
- `HarmonicBounds`（41 条引理）：`log n ≤ harm n`（`:297`）、`harm n ≤ log n + 1`（`:304`）、**`harm n ≤ log n + 3/2 − log 2`（`:313`，`n = 2` 取等，锐）**、`≤ log n + 5/6`（`:321`）、`≤ log n + 81/100`（`:328`）、`harm2 n ≤ 2 − 1/n`（`:349`）、伸缩恒等式（`:378`）、二进和（`:409,424`）。
- `ResidueDiagonalSplit`：`pairSum = diagSum + offDiagSum`（`:63`，**无假设**）、范数界（`:76,87,99,116,138`）、`diagSum` 主项（`:167`）、`pairSum = S²·E(−nβ)`（`:211`）。

**我方一手核对的两处 commit message 事实错误**：

1. commit message 称「the sharp `harm n ≤ log n + 5/6`」——**错**。模块 `:311-312` 自己写明锐界是 `3/2 − log 2 ≈ 0.806853`（`n = 2` 取等），且 `81/100 = 0.81 < 5/6 = 0.8333` 是**更紧**的推论。`5/6` 既不锐也不是模块内最紧。
2. 「`harm n ≤ log n + 1/2` is false」**只存在于 docstring 散文**（`:35-37`），无引理、无反例；其数学内容本身正确（`H_n − ln n ↓ γ ≈ 0.57721 > 1/2`），但仓库未形式化。

**数学价值判定（我方）**：`‖c_q(k)‖ ≤ (q,k)` 是**标准教科书界**（在 `q = p^n, k = p^{n−1}` 处取等），不是新数学；模块的真正内容是「三角不等式只给 `σ(gcd)`、必须用乘法性」这一方法注记与一批可复用的形式化事实。对角分裂是**记账恒等式 + 三角不等式**——docstring `:32-34` 自述「every bound here is the trivial one. Nothing in this module shows that the off-diagonal part is small」，commit message 亦自述「isolates the off-diagonal pairs but proves no cancellation」。两条**形式化的负面/纠错结果**倒是有价值：`cR 1 k = 2`（非标准约定）；以及「未裁剪有理邻域的积分和 = 主弧积分」这条**朴素等式不成立**——`sum_unclipped_eq`（`MajorArcLocalModel.lean:447-453`，我方一手核对）给出正确形式：必须**补上两段溢出单位区间的积分**（`∫_{-Q/n}^{0}` 与 `∫_{1}^{1+Q/n}`）。

**迁移判定（对我方两个 Python 实验台，均为只读分析，未改动）**：

| 目标 | 结论 | 依据 |
|---|---|---|
| `signed_divisor_sieve_lab.py` | **无落点** | 该实验台的算术因子是 **gcd 指示函数**（`:276`），不是 `cR`；无任何加性特征二槽和 |
| `hlc_z_conjugacy_lab.py`（`cR` 界） | **唯一可落点但不适用** | `norm_cR_le_gcd` 可补全 `:1894-1897` 的 Kloosterman 分数 `n`-变量，但该实验台**故意停在不完整盒 `M = √q`**（`:1880-1882, 1919-1924`）；而 `:1890-1893` 的完整 `‖S_c(1,1)‖` 是真 Kloosterman 和，已被 Weil 界覆盖 |
| `HarmonicBounds` | **无落点** | 两个实验台都不含调和和；`sum_mul_inv_le_harm` 要求权在 `[0,1]`，而 `TN`（`:289-309`）的 `μ/φ` 带符号 |
| `ResidueDiagonalSplit` | **信息量更低** | 它是实验台 `diagonal_model()`（`sieve:288-296`、`hlc:584-591`）的形式类比，但实验台**已经实测**非对角比 `ρ₂`（`:568`、`:1116`），信息更多 |
| `MajorArc*` | **无落点** | 两个实验台都不含弧与积分 |

**结论**：三工具都是**无条件、可复用、但标准**的纯工具；**没有任何一条能改变我方任何预算的符号**（10A-E4）。

**工程经验（可吸收）**：`SKILL.md:51-52`「共享 `lean/.lake` 下并行多 agent 时的瞬时 missing-olean 错误——重跑一次即可」；`:53-54`「`rw`/`simp` 无法把以 `/` 陈述的引理匹配到 `Nat.div` 目标」。`research/notes/goldbach-import-tools-2026-11-29.md` 列出全部 22 个工具模块（`eaea817` 18 → `b763866` 19 → `d560cb8` 22）。



### 4.3 Wave 9A 遗留 P0/P1 工具模块深审：`B13BilateralVaughanReduction` / `QuarticSquareSlice` / `Taskec8ca83430e2a9ce530c235f`

完整记录见 `work/agent5_b13_quartic.md`。**总判定：三者都不能在 `kloosterman_fraction_budget.py` 上打开任何此前关闭的区间；硬核仍是 3,066 格、已证方案下仍是 0/3,066。**

#### (a) `B13BilateralVaughanReduction`（10,029 行，481 个声明）

- **改编链（我方一手核对 docstring `:5-11`）**：「Part of the circle-method framework is adapted from goldbach-proofs **#2489**（xuanyou-li，`653f53ba`）and **#2468**（`3d9be84b`）. The latter draws on openai/math GeometricCharacterBound（`3344da59`）. Some arithmetic and character estimates draw on kimihiro64/bombieri-vinogradov（`7a174830`）」。即**它对 `openai/math` 是二手的**（经 #2468）。
- **`GeometricCharacterBound` 的真实内容**：本文件 `:24-32` 的 `norm_geometric_sum_le_two_div`（`‖Σ_{j<N} z^j‖ ≤ 2/‖z−1‖`）**逐字**等于上游模块，仓内 `BulkDensityOne.lean:6916` 等 12+ 处标注「Upstream module `OAI.NumberTheory.EgyptianFractions.GeometricCharacterBound`」，`namespace Problem337`——**是一个埃及分数模块**。该归属只覆盖本文件约 `:21-540`；Vaughan 恒等式（`:8182`）、`BombieriVinogradov.LargeSieve`（`:2129-2837`）、Gauss/Ramanujan 命名空间与整个双侧归约**都不是它**。仓内 `.agents/`、`research/notes/`、`docs/` 对 `openai/math`/`3344da59` **0 命中**；`git log --follow` 只有一次提交 `fb22508`「Task desk run」。
- **它到底买了什么：一个 `↔`，不是界**。主定理 `Conjectures.Goldbach.B13BilateralVaughanReduction`（`:9998-10029`，我方一手读取）陈述
  `(∀e>0, ∃N, ∀n≥N 偶, ‖Jdeep n (τ₁ n) (τ₃ n)‖ ≤ e·n) ↔ (∀e>0, ∃N, ∀n≥N 偶, ‖residual n‖ ≤ e·n)`——
  **两侧都是 `o(n)` 目标，文件本身不对任何一侧给界**。双侧性是真的（`bilateralVaughanPair` `:9725`：左带 `(n^{1/16}, n^{1/4}]`、右带 `(n^{1/3}, n^{2/3}]`，Vaughan 截断 `n^{1/96}`（左）/ `n^{1/256}`（右），分裂点 `n^{33/64}`）。
- **唯一被证的数值节省**：`:9846` `1281·n^{31/32}·T⁸·L⁵ ≤ e·n`，其中 `n^{31/32}·X¹³ = n·n^{−19/1024}`——即 **Type-I 节省 `n^{19/1024}`**（已证）。特征和机械全部花在**被丢弃的 Type-I 项**上。
- **`grep -c Kloosterman` = 0**（我方一手核对）：它是**原始劣弧积分**，不是 B13 硬核对象（Kloosterman 分数和）。
- **截断不动**：两侧截断都停在 `⌊n^{1/3}⌋`（`:5542`、`:7326`、`:9998`）——**与 B22 不同，它不移动分母**。

#### (b) `QuarticSquareSlice`（944 行）

- **主定理（`:938-944`，我方一手读取）**：
  `∀ε>0, ∃C>0, ∀M≥2, ∀A ⊆ [1,M], ∀h:ℤ, #{(x,y) ∈ (Fin 3→A)² : Σx⁴ = Σy⁴ ∧ Σx² − Σy² = h} ≤ C·M^ε·‖A‖³`，`C = 8C₀·15^{ε/4} + 9`。
- **三重碰撞机制**：恒等式 `d₁·d₂ = 2q − s²`（`:137-141`）把碰撞注入 `divisors(2q − s²)`，得 `≤ 4d` / `≤ 2d`（`:242`、`:334`）；退化切片 = Heron 轨迹，总计 `≤ 3|A|²`、每平方和 `≤ 3|A|`（`:428`、`:545`）。
- **`M^ε` 是除数损失不是节省**：来自 `|2q − s²| ≤ 15M⁴`（`:781`）上的除数界。下游**只用了 `divisor_bound`**，**主定理在仓内零应用**；仓内把它归为 `challenge_only`，来源 `arXiv:2611.09386v1`。
- **对新工具的意义：无**。`kloosterman_fraction_budget.py` 的 15 条界签名都是 `(v,a,m,n)`（对应 `e(ϑ·a·m^{-1}/n)`），**没有碰撞计数的位置**；切片恒等式是 ℤ 上的加法恒等式，无模数、无特征。

#### (c) `Taskec8ca83430e2a9ce530c235f`（6,963 行）

- **它是被证定理，不是 `iff`**（`:6960`）：壳 `q ∈ (⌊n^{1/3}⌋, max(⌊n^{1/3}⌋, ⌊n^{5/12}⌋)]` 对 B22 积分贡献 `o(n)`；节省 `n^{1/72}`（`rootScale = n^{1/72}` `:6030`、`solved_local : PowerBudget` `:6947`、`desk_budget_small` `:6478` 用 `71/72 < 1`）。
- **闭包 7 模块 / 43,809 非 Mathlib 行，6 个依赖全部 `import Mathlib` only；0 `sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`debug.skipKernelTC`；`GRH` 0、`FrontierNoSiegelZero` 0；闭包内无 `Cuts.*`**。两处需澄清的「admit/Siegel」字样：`UnconditionalMinorFiveSixths` 的 "admit" 是 docstring 动词（`:1417`）；`UnconditionalShort:3730 siegelWalfisz : SiegelWalfisz` 是**被证**的而非假设。
- **唯一导入者**：`B22ExtendedExteriorReduction.lean:1`（该文件**只有**这一条 import），在 `:503` 被消费——**「B22 唯一承重依赖」属实**。B22 导出的范围 `D ≤ max(⌊n^{5/12}⌋, ⌊n/(H·L⁶)⌋) ≈ n^{2/3}/(256L⁸)`（`:110`、`:642`）。

#### (d) 对 `kloosterman_fraction_budget.py` 的定量结论（只读运行）

- `--selftest` **21/21**（exit 0）；`--b13`：远区 4,151 格，**硬核 3,066 格**；`row` / `row+2026` / `hybrid` 最优指数恰为 **1.0000** → **0 格**；`A`/`B`/`C`/`E` 各 0；`D` 与 `conj` 3,066（猜想）；`rowpeel` 1,812 格 `<1`、**0 格 `<1/2`**。
- **B22 的分母范围无法改变任何符号**：该工具的全部常数是 `THETA_KS, LAM_LO/HI, MU_LO/HI, PROD_LO, S2_BOUND, T_QCAP, KEEP_LOW, LAM_KEEP`——**代码里根本没有 `1/3`、`5/12`、`2/3`**；`μ` 是右步长 `h`（Wave 7A `:54`），由 Type-II 几何封顶在 `37/64`，**与弧截断无关**。`dyadic_shell_bound` 只省一个对数（Wave 9A-E4 结论再次确认）。
- **两者都不能导出例外集**：`smallEven`（`Type2MovingDiagonalMoment:1108`）对 `n` 逐点；`QuarticSquareSlice` 干脆不含 `n`。例外集指数需要**对 `n` 平均的二阶矩**，三者都不提供。

**结论（10A-E5）**：`QuarticSquareSlice` 的三重碰撞界与 B22 的 `n^{2/3}/L⁸` 分母截断**都不构成新自由度**；前者是 `challenge_only` 的除数损失型界，后者是 Wave 9A 已判定的纯归约引理。`B13BilateralVaughanReduction` 提供的是**双侧 Vaughan 归约的 `↔` 形式化**（Type-I 节省 `n^{19/1024}` 已证），但截断停在 `n^{1/3}`、全文 0 次 `Kloosterman`，与 B13 硬核（Kloosterman 分数和）不是同一对象。

---

## 5. 评价：这套思想对我方「1+1 例外集」与「自研新筛法工具」是否有独立于 Alpöge GRH 的新启发

### 5.1 架构层面：奇偶墙为何在这套架构里「不出现」——以及为什么它仍然依赖 GRH

frontier 的论证结构是：

```
例外 n ∈ A  ⇒  (f_R * f_R)(n) ≤ −X/2          （主项 𝔖_R(n) ≥ 1 给出的下界，符号确定）
            ⇒  ∫_𝕋 |F_R|²|Â| ≥ Xm/2            （对 A 求和 + Fourier 反演）
            ⇒  大谱 S_η(A) 携带 ≫ X 的中心化素数 L² 质量
            ⇒  「标记双筛 majorant + Type I₂」给该质量一个上界   ← 这里只需要上界
            ⇒  |A| 不能太大
```

**关键结构事实**：筛法在这条链里**只用于上界**（majorant），而奇偶障碍（Selberg 奇偶现象）只在需要**下界或带符号的素数渐近**时出现；下界完全来自主项（`𝔖_R(n) ≥ 1`，`MAIN:208-211`）。因此**奇偶墙在这套架构里结构性缺席**——这是真实的、对我方有价值的架构洞见（我方 Wave 4A 定理 4A.3 / Wave 8C 的阴性结论针对的是「直接检测素数对」，与此**不是同一对象**）。

**但**：中心化模型 `f_R = (Λ − g_R)·1_{[1,2X]}` 的 `L²` 质量控制、`(WF2)/(WF4)` 的低弧清除与窄窗素数计数，都**必须用 GRH**（`MAIN:1477-1483`）。无条件地，我们连 `∫|F_R|²` 的可控性都没有（这正是 Wave 5C 命题 5C.3「CLPF 概周期地板」与 Wave 6C `clpf_floor` 刻画的对象）。**结论：架构启发有效，但无条件不可用；它只改变我方的对标线**——若采信 Alpöge GRH + 该 Lean 开发，则「GRH 条件下二元哥德巴赫例外集」的纪录从 `X^{1/2}`（Hardy–Littlewood 1924）变为 `X^{29/225}`；我方未来任何 GRH 条件性例外集声明都必须超过 `29/225` 而非 `1/2`。**我方不采信其为事实**（§2.7、§2.8）。

**奇偶墙在这套架构里并非消失，而是被「两光滑侧」绕开——且 frontier 自己给出了定量位置**：论文 §10「What limits the method」（`MAIN:2152-2154`）明确写：① **单侧 Type I** 族「working notes sketch a **parity obstruction at `a ≤ 33/250`** for the specified one-sided Type I score family. Its band enclosure is not verified here, and the continuum threshold remains open. Compare the **signed sieve minorant in Grimmelt–Teräväinen 2025**」（即我方 Wave 6B/6C 审计过的 `ChenCoprimeShiftProducts` 所形式化的同一篇）；② Type I 多重筛的形式界是 `83/641`，浮点带状 LP 给出交叉点 `≈ 0.1281` 与 `≈ 0.1268`，连续统值未定；③ **两光滑侧（`Type I₂`）**才是打破 `0.1283` 的那一步。**这与我方 Track A 的奇偶墙同源**（我方临界系数 `c* ≈ 0.656 < 1`、Wave 4B `parity_auditor` 的 Selberg 地板），并且给出了一个可与我方记账法对照的定量位置（`33/250 = 0.132`）。我方 Wave 8C 的阴性结论（双槽带符号标记除数筛）针对的正是「单侧 / 带符号」这一侧，因此**不被 frontier 的成功反驳**（10A-E3）。

### 5.2 可直接吸收的三个技术点（GRH 无关的「打包」技巧）

1. **遗传性打包**：把大谱测度里的 `m = #A` 换成**有效规模** `M_k(A) = (#A)^{2k}/E_k(A)`，则 Schur 行中的 `m^{2k}` **恒等抵消**（`MAIN:1138-1143`），于是「对整个例外集成立的界」自动升级为「对每个子集成立的界」。这是一个**纯打包技巧**，不含新解析内容，我方任何大谱 / 大筛型论证都可照搬（例如 `hlc_z_conjugacy_lab.py` 的窗口论证、Wave 3 的中央例外集 `L²` 四次矩路线）。
2. **有效规模读出**：规模界只在 `k = 1` 读出；`k ≥ 2` 给出**结构推论**（例如 §2.2 推出的「例外集不含大小 `X^{29/450}` 的 Sidon 子集」）。这类「从能量不等式生成结构推论」的做法可作为我方 Track B 的通用产物（虽然本例无任何数值检验途径）。
3. **Ramanujan 模型中心化**（`f_R = (Λ − g_R)·1_{[1,2X]}`，`R = ⌊X^{1/3}⌋`，`MAIN:207`）：**技巧本身是经典的**（Λ 的 Ramanujan 展开），把主项显式化、让 `∫|F_R|²` 变小；但**「`L²` 质量可控」这一步必须用 GRH**（Prop 2.4–2.6）。无条件地，我方 Wave 5C 命题 5C.3 / Wave 6C `clpf_floor` 已证明这类中心化余项有**非零概周期地板**，因此**不能**指望它无条件地小到可用——这一点 frontier 的论证并不反驳（它把 GRH 用在了同一处）。

### 5.3 真正可落地的新工具提案：`sieve_exponent_lp.py`（指数格线性规划 + 命名方法族准入 + 内核 `decide` 证书）

**观察**：frontier 从 `0.1283` 天花板 → `29/225`（level 1）→ `0.12366` / `0.128418`（level 3）的**实际工作方式**是把多阶段筛的指数记账写成**指数格上的线性规划**：每个腔室（指数盒 / 单纯形）按**命名解析方法族**（LM-3 / FM-1 / KW-1 / KW-1c，全部是指数向量的线性不等式）准入；终端净下界由精确有理求积包络 + 终端水平集电荷给出；整个有限部分是一个可从零重算的有理证书（`check_admissions.py` + `recompute_nets.py` 合计约 1,800 行纯标准库）。

**我方现状**：`parity_auditor.py`（Wave 4B，1,280 行：FSS 有理 Bland 单纯形 LP + CEL 整数缩放 Lean `decide` 证书发射器）、`kloosterman_fraction_budget.py`（Wave 7A/8C，26,195 行字节，10 条界精确有理指数，`--selftest` 21/21，3,066 格硬核账本）、`signed_divisor_sieve_lab.py`（Wave 8C，49,811 字节，`--selftest` 13/13）。三者都已是「精确有理预算」家族，但**没有**「方法族准入表 + 腔室体积 + 对偶不可行见证」这一层。

**提案（次目标「发明新数学工具」，独立于 GRH）**：`sieve_exponent_lp.py`

| 组件 | 做法（可直接照搬的现成模式） |
|---|---|
| 指数格 | knot 网格 + 盒/单纯形腔室（`recompute_nets.py` 的 `clipped_box_vertices`、腔室体积 `(1−kt)^{k−1}/(k!(k−1)!)`） |
| 方法族库 | 用户注册线性型族（Type I / Type II / Weil / dispersion），每族给一组线性不等式 + 适用标签（`check_admissions.py:74-195` 的四族是现成样板） |
| 准入检查 | 裁剪盒精确顶点枚举 + 贪心交换互检（约 200 行，2 秒级） |
| 体积/净 | Grundmann–Möller 立方求积 + Taylor 余项的精确有理包络；终端电荷 + halo（`recompute_nets.py`） |
| 证书输出 | 精确有理对偶证书 → 零 Mathlib Lean `decide` 证书（我方 CEL / cel_swar 配方） |

**立即用途**：(a) 给 `hlc_z_conjugacy_lab.py` / `signed_divisor_sieve_lab.py` 的候选架构做「一晚定价」而不是数周手调；(b) 把 Wave 8C 的 3,066 格硬核账本升级为「方法族准入表」形式，使「**需要哪一类新估计才能开格**」变成一个 **LP 不可行证书（对偶见证）**——这比当前的逐格符号表更强，也更接近 frontier 的实际工作流；(c) 对任何新预印本的筛法架构，可在一小时内产出「指数可行性 + 准入缺口」报告（配合 `parity_auditor.py` 的奇偶体检）。

### 5.4 明确不该做的事（负面清单）

1. **不把 `29/225` / `19/150` / `0.12366` / `0.128418` 当作事实引用**；引用时一律写「Droll 预印本 `10.5281/zenodo.24664004`（未评审），其 level-1 结果条件于 Alpöge 的 Dirichlet GRH 形式化证明（未评审、无书面证明）」。
2. **不把我方任何定理建立在 Alpöge GRH 上**，除非单独评审。
3. **不把 frontier 的「有符号筛」与我方 Wave 8C 的「双槽带符号标记除数筛」混为一谈**（前者是上界 majorant + 中心化 Ramanujan 模型，后者试图检测素数对；我方阴性结论不受其影响）。
4. **不用 `83/641` 做数值验证**（阈值在 `n < 2.92×10⁸` 时 `< 1`，集合退化为真例外集，在已验证区间恒空）。
5. **不采信 `HarmonicBounds` commit message 的「sharp 5/6」与「1/2 为假（已证）」**（§4.2）。

---

## 6. 本轮新增死路 / 障碍（同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md` §24）

| # | 伪命题 / 误用风险 | 精确障碍 | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **10A-E1** | 「`29/225`（或 `19/150`）可作为我方 GRH 条件例外集的事实基准 / 可写进我方白皮书当定理」 | **不成立**。整条链唯一非经典前提是 Alpöge 的 Dirichlet GRH **形式化证明**（`MAIN:75-76`「author note only; no full prose proof cited」；`STMT:42-53` `LFunction_eq_zero_re := New.zeros_on_line New.grh`），该证明至今**无人类数论学家评审、无书面证明**（Wave 7A/8A 定级）。`19/150` 另需 `eq:pkb`（Pascadi Cor. 5.5 的调制一致化，其 `τ`-一致性**只是草图**，`RM:31`） | ⚫ 论文逐字 + Lean 声明 | 引用一律写「Droll 预印本 `10.5281/zenodo.24664004`（未评审），条件于未评审的 GRH 形式化证明」；我方对标线改为「若采信则 `29/225`」并明确标注 |
| **10A-E2** | 「level-3 证书 `0.12366` / `0.128418` 已被证明（'proved on paper with an independently verified exact rational certificate'，`certificates/README.md:3`）」 | **不成立**。证书只证明「**若**每个活跃因子键的指数盒满足 LM-3 / FM-1 / KW-1 / KW-1c 四族**硬编码线性不等式**之一，则指数为 `t`」；`check_admissions.py` 做的就是这个适用性检查（我方独立重跑 2.28 s 通过：谱轨 511 键 / Dirichlet 轨 44 键）。**四族线性型在验证器中写死（`THETA = F(7,32)` 在 `:19`），仓内无任何文件推导**；「transfers」（cap 裁剪前缀传递、次数-8 整盒与 guard 扩张）**既无纸面证明也无 Lean**（`MAIN:2235`、`COMP:3532`、`COMP:3662`、`RM:32`）。仓内三处文档互相矛盾（`CERT:3` 「proved on paper」 vs `RM:32` 「not part of this release」 vs `COMP:3662` 「not in this paper」） | ⚫ 验证器全文 + 独立重跑 + 逐字缺口声明 | level 3 只能写「公告 + 有限有理证书」；我方若做同类工作，必须把「方法族 → 线性不等式」的推导与「列 → 指数向量」的传递一并发布 |
| **10A-E3** | 「frontier 的『带符号标记除数筛』与我方 Wave 8C 双槽带符号标记除数筛同构，其成功说明我方阴性结论有误」 | **不成立（对象不同）**。frontier 的筛**只用于上界 majorant**，下界来自主项 `𝔖_R(n) ≥ 1`（`MAIN:208-211`），奇偶墙在这条链里结构性缺席；我方 Wave 8C 的 `W(n) = nA(n) − E(n)` 试图**检测素数对**（需要带符号的素数渐近），平衡 `Ω=2` 价格 `0.495–1.0 ≫ σ₂* = 0.0246`。我方阴性结论**不受影响**，也不构成对 frontier 的质疑 | ⚫ 论文结构 + 我方 Wave 8C 账本 | 吸收其「上界筛 + 主项下界」架构思想（但仅在 GRH 条件下可用）；我方继续走奇偶破缺方向 |
| **10A-E4** | 「`d560cb8` 的 `RamanujanSumBounds` / `HarmonicBounds` / `ResidueDiagonalSplit` 可迁移到我方 `signed_divisor_sieve_lab.py` 或 `hlc_z_conjugacy_lab.py` 并改变预算符号」 | **不成立**。两个实验台的算术因子是 **gcd 指示函数**（`sieve:276`、`hlc:572`），不是 `cR`；唯一可落点 `hlc:1894-1897` 的 `n`-变量处，实验台**故意停在不完整盒 `M = √q`**（`:1880-1882, 1919-1924`），而 `:1890-1893` 的完整 `‖S_c(1,1)‖` 已被 Weil 界覆盖；`sum_mul_inv_le_harm` 要求权 `∈ [0,1]`，而 `TN` 的 `μ/φ` 带符号；`ResidueDiagonalSplit` 是实验台 `diagonal_model()` 的形式类比且信息量更低（实验台已实测 `ρ₂`）。另：**commit message 两处事实错误**——「sharp `+5/6`」不成立（锐界是 `3/2 − log 2 ≈ 0.80685`，`n=2` 取等；`81/100` 更紧），「`+1/2` 为假」只在 docstring 散文里（`:35-37`） | ⚫ 模块全文 + 实验台只读分析 | 作为无条件 Lean 工具库可复用（标准事实）；我方工具升级走 §5.3 的 `sieve_exponent_lp.py` |
| **10A-E5** | 「`QuarticSquareSlice` 的三重碰撞界与 B22 的 `n^{2/3}/L⁸` 分母截断能在 `kloosterman_fraction_budget.py` 上开格 / 导出例外集」 | **不成立**。`QuarticSquareSlice` 主定理（`:938-944`）是 `≤ C·M^ε·‖A‖³` 的**除数损失**型界（`M^ε` 来自 `‖2q−s²‖ ≤ 15M⁴` 的除数界），仓内归为 `challenge_only`、**主定理零应用**、全文不含 `n`；`B13BilateralVaughanReduction` 主定理是一个 **`↔`**（`:9998`），全文 **0 次 `Kloosterman`**，截断停在 `⌊n^{1/3}⌋`（**不动分母**）；`Taskec8ca…` 是已证定理（节省 `n^{1/72}`），唯一导入者确为 `B22ExtendedExteriorReduction`。工具侧（`--selftest` 21/21）：硬核 3,066 格、已证方案 **0 格**；工具常数里**根本没有 `1/3`、`5/12`、`2/3`**，`μ` 由 Type-II 几何封顶在 `37/64`，与弧截断无关 | ⚫ 源码 + 工具只读运行 | 与 Wave 9A-E4 一致：B22/Quartic 是记账与归约，**不是破局工具**；例外集导出需要「对 `n` 平均的二阶矩」，三者都不提供 |
| **10A-E6** | 「`ChenSparseCubicTargets`（`5c1fd22`）是无条件定理 / 其稀疏三次值域技巧可迁移到 1+1 或中央例外集」 | **前半不成立、后半不成立（结构性）**。① 形式上它确实**零假设形参**（闭包 11 模块 / 177,837 行，12 类禁用构造在代码与注释中均为 0，`GRH` 的 14 次命中全是 `section GoldbachGRH…` 标识符对），但依赖追链从主定理经 **12 跳、2 个文件**到达 `Taskbce67d4a088a33fc40a0cd0d.lean:17873` 的真实消费 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（该文件 sha256 `bdc406db…` = Wave 7A/8A/9A 审计的同一份）——**实质条件于「无 Siegel 零点」**（该陈述在数学上未解决）。② 唯一重解析输入是研究级断言 `ChenSquareSample.ChenMinor.block_saving`（「verified Chen block estimate … due to chth1z, commit 49c9ae6f」）。③ **稀疏性承重且不可迁移**：`BlockSaving` 只在 `10N ≤ 4T ≤ 14N` 窗口内给下界，`choose_window:1078` 需要 `t³ ≍ X³` 才能用 62 个切片覆盖 `n ∈ [X,2X]`；`scalar:1020` 用 `n ≤ 50x³` 把指数 `1−κ` 转成 `1−κ/3`（`δ = κ/3 ≤ 1/12`）。结论界的是**参数个数**（`≲ N^{(1−δ)/3} ≤ N^{1/3}`），**模块中没有任何一步能界「不超过 `N` 的例外偶数个数」**。④ 与 `ChenSquareTargets` 的真实差异：闭包 = 平方闭包**减去** 4 个平方专用 Cut（196 行）+ 1,180 行模块内 Fourier/Hua 机械（三次 Hua 八次矩 `∫‖Σe(n³x)‖⁸ ≤ CX^{5+ε}` 从零证出、二阶差分纤维界 `rep = 3hk(2x+h+k)`、仿射传递、Hölder 探测、62 窗口分解），**完全绕开** `large_quadratic_convolutions` / `chen_convolution_zero` / `indices_of_blocks` / `exceptionalIndices`（0 命中） | ⚫ 闭包脚本 + 逐跳人工核验 + sha256 实算 | 仅用于**稀疏多项式值域**上的例外集；1+1 仍需奇偶破缺机制。审计时注意：闭包内 11 个模块中 **7 个的「头条定理」从未被导入者引用**（frontier 模块是因内部引理被导入），不能只看头条名字判断信任面 |
| **10A-E7** | 「`83/641` 的『少表示』定理可以数值检验（用已验证区间里的低表示偶数）」 | **不成立**。阈值 `n/(768000 log² n)` 在 `n < 2.9178×10⁸` 时 `< 1`（我方二分求交叉点 `291,777,528.8`），此时集合 `{n : r₀(n) < 阈值}` 退化为**真正的例外集**，在已验证区间（`n < 4×10¹⁸`）内**恒空**；`2.9178×10⁸ < n ≤ 4×10¹⁸` 区间阈值介于 `1` 与 `2.84×10⁹`（我方未独立复算该区间最小表示数，按彗星下包络远超阈值）。常数 `C` 未跟踪，故该定理是纯渐近陈述，**没有可证伪的有限数值足迹** | ⚫ 阈值方程求解 + 论文常数链（`c₀ = c₄/64 = 1/768000`） | 仅作渐近纪录引用，不投入数值检验 |
| **10A-E8** | 「K=4 论文与例外集论文共享 29/225 / 双筛机器，可把两篇结果『合起来』」 | **不成立**。`Goldbach.Linnik4` 传递 import 闭包 **241 模块**，模块名与全文 **0 命中** `DoubleSieve/DS6/DS7/FewPairs/Kloosterman/Pascadi/Lichtman/twenty_nine_225ths/nineteen_150ths`；K=4 论文用类限制 Selberg `Λ²` 筛 Prop 5.2（在论文内自证），外部输入只有 GRH + Davenport + Heath-Brown 4 阶恒等式 + PNTAnd，**不需要任何超越平方根的分布水平定理** | ⚫ import 闭包 + 论文逐字 | 两条轨道独立；K=4 的墙在 `F-K3-008` / `F-K3-002`（配对常数 vs 奇偶极限 2），与我方 Track A 奇偶墙同源 |
| **10A-E9** | 「`frontier@c4d6a49c12` 相对 Wave 6C/8B 审计的 `5d25f215` 有新的 Lean 内容，需要重做 L2/L3」 | **不成立**。`git diff --stat 5d25f215 c4d6a49c12`：`lean/`、`certificates/`、`scripts/`、`papers/` **四个目录 diff 行数均为 0**；全部差异只有 `HUMAN-CONTRIBUTIONS.md`（新增）、`README.md`（+3 行）、`CITATION.cff`（1 行） | ⚫ git diff | Wave 6C/7B/8B 的审计结论（6,675 模块 0 禁用词、481 release-lib sha256、两份 level-3 证书从零重算、`typeI2Grid` 四块分解）**原样适用**；本轮增量只有两篇论文解剖 + 人类贡献台账 |



---

## 7. 12:20 CST 四链接巡检（同步写入 `NEWS_WATCH.md`）

| 链接 | 12:20 状态 | 证据 |
|---|---|---|
| `CGandGameEngineLearner/goldbach-proofs` | **有新增**：`5c1fd22`（12:14:23 CST，`Conjectures.Goldbach.ChenSparseCubicTargets`）+ `d560cb8`（12:15:57 CST，Ramanujan 和界 / 调和界 / 对角分裂工具）。**12:20 之后又有 4 个 Cut 提交**：`b0a78ac` 与 `79a45b4`（12:26:38）、`bc3d8a9`（12:28:06）、`f1712a8`（12:31:52） | GitHub API `commits?per_page=5`（HTTP 200） |
| `Visio-Vanitas/buchstab-switching` | **无变化**：HEAD 仍 `bf1bf3fa`（2026-11-30T03:17:03Z = 11:17:03 CST） | GitHub API |
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | **无变化**：HEAD 仍 `d5de7d82`（2026-11-28T18:20:59Z） | GitHub API |
| `our-proof.com/goldbach` | **无内容变化**：75,641 字节，与 Wave 9A 快照逐行 diff **仅 1 行**（Cloudflare 质询 nonce `__CF$cv$params` 的 `r`/`t`）；md5 由 `3d674245…` 变为 `1b17af8d…` 纯属该 nonce | curl + `difflib` |

**12:20 之后四个 Cut 的内容**（我方闭包扫描：全部 0 禁用构造 / 0 `GRH` / 0 `FrontierNoSiegelZero`）：

| 提交 | Cut | 行数 | 闭包 | 内容 |
|---|---|---:|---|---|
| `79a45b4` | `Taska93f61f6c3eb4d1d76468480` | 10 | 4 模块 / 15,466 行 | `Chebyshev.psi x − x ≤ 0.94·√x`，`10⁶ ≤ x ≤ 10¹⁰`（拼接两个更早 Cut） |
| `bc3d8a9` | `Task670f9d4e3ff2b80ff35d23ed` | 9,176 | 1 模块 / 9,177 行 | `‖ψ(x) − x‖ ≤ 0.94·√x`，`10⁹ ≤ x ≤ 10¹⁰`；两段式行走 + 2388-rough 11-chunk C32 筛 + SWAR 位掩码梳（`repK` / `testBit_repK` / `patK_testBit` / `combK_testBit`），改编自 `Garald1/RSBounds@82d7a55f`、`calr3/ternary-goldbach@192ca573`、`gersh/attested-compute@02846206` |
| `b0a78ac` | `Task6aedbdd980c1abb1b018a02e` | 1,071 | 2 模块 / 12,676 行 | `Fast1e8`：`small_power_120m`（`x ≤ 1.2×10⁸` 的素数幂对数加权和 `≤ 4873`） |
| `f1712a8` | `Task32ca123195175f4fbcbcb024` | 1,076 | 3 模块 / 15,459 行 | 同上（`Fast1e8` 中段证明，源自 `Taskcd71c51c…@743feee`） |

**判读**：这四个 Cut 属于「显式 `ψ` 界 + 位掩码加速」的工程线（与我方 `cel_swar` / `clpf_floor` 的零 Mathlib 工具同族），**与 1+1 / 例外集 / 奇偶墙无直接关系**；但 `Task670f9d4e…` 的 SWAR 梳工具（`repK`/`combK`）在结构上与我方 `cel_swar` 的位掩码完备性证书思路一致，可作为交叉参考。

**本轮 Wave 10A 的对外发现摘要**（供 NEWS_WATCH 归档）：① Droll 仓 `lean/`+`certificates/`+`scripts/`+`papers/` 自 Wave 6C 审计的 `5d25f215` 起**逐字节未变**（新增只有 `HUMAN-CONTRIBUTIONS.md`）；② 三份 PDF 的 MD5 与 Zenodo 存档**逐位一致**（对比 Visio 的同名不同 PDF）；③ `certificates/README.md:3`（"proved on paper"）与 `README.md:32` / companion `COMP:3662`（"not in this paper"）**自相矛盾**；④ level-3「admissions」= 硬编码线性不等式族的适用性检查（我方 2.28 s 独立重跑通过），「transfers」未发布；⑤ `HUMAN-CONTRIBUTIONS.md` 自述 `0.1283` 天花板与 `Type I₂` 的来历，而 **`0.1283` 在两篇论文中都不存在**；⑥ K=4 论文与例外集论文**完全独立**（241 模块闭包 0 命中），K ≤ 3 的墙与奇偶极限 2 同源；⑦ `d560cb8` commit message 的「sharp 5/6」与「1/2 为假（已证）」两处表述不实；⑧ `B13BilateralVaughanReduction` 的 `openai/math GeometricCharacterBound` 归属是**二手**（经 #2468）且上游实为**埃及分数**模块，主定理只是一个 `↔`；⑨ **`ChenSparseCubicTargets` 形式无假设、实质条件于 `FrontierNoSiegelZero`**（12 跳链、`Taskbce67…:17873` 真实消费；闭包 11 模块 / 177,837 行 0 禁用构造），其三次 Hua 八次矩 + 62 窗口分解的新工具**完全绕开**平方专用卷积机器，但稀疏性承重、不可迁移到全体偶数。

---

## 8. 证据文件清单

| 文件 | 内容 |
|---|---|
| `work/agent1_paper_anatomy.md`（1,091 行） | 29/225 论文 + 119 页 companion 的逐条解剖：定理清单、能量链、双筛权重逐字、`83/641`、`eq:pkb`、证书缺口逐字、`check_admissions.py` / `recompute_nets.py` / `typeI2Grid` / `NetBounds` 逐段、GRH 依赖表、跨文档一致性 |
| `work/agent2_k4_paper.md`（489 行） | K=4 论文逐条解剖：主定理逐字、方法骨架、外部输入、K ≤ 3 墙、Lean 保真、缺口 |
| `work/agent4_ramanujan_tools.md` | 六个新工具模块的声明清单、闭包无条件性、数学价值、迁移判定、`SKILL.md` 两条踩坑 |
| `work/agent5_b13_quartic.md` | `B13BilateralVaughanReduction` / `QuarticSquareSlice` / `Taskec8ca…` 深审 + `kloosterman_fraction_budget.py` 只读运行数字 |
| `work/agent3_sparse_cubic.md` | `ChenSparseCubicTargets` 闭包 + 依赖链审计（见 §4.1） |
| `work/news_patrol_w10a.md` + `work/news_patrol_w10a_addendum.md` | 本轮追加到 `NEWS_WATCH.md` 的原始载荷（12:20 一小查 + `ChenSparseCubicTargets` 补记） |
| `work/dead_ends_wave10a.md` | 本轮追加到 `DEAD_ENDS_AND_EXPLORATIONS.md` §24 的原始载荷（10A-E1..E9） |
| `work/make_previews.py` | PIL 预览渲染器（含 msyh 缺字替换表）→ `out/previews/preview_{1..4}_*.png` |
| `work/scratch/closure_scan.py` + `closure_report.json` | Wave 9A 闭包工具副本 + 四个新 Cut 的闭包报告 |
| `work/scratch/admissions_w10a.json` | 本轮 `check_admissions.py` 独立重跑输出 |
| `work/scratch/check_comparison_w10a.out` | 本轮 `check_comparison.py` 独立重跑输出（exit 0，48.8 s） |
| `work/scratch/recompute_nets_w10a.out` | 本轮 `recompute_nets.py` 重算日志（**两轨全部通过**：Dirichlet 917.76 s / 相关下网 `2.9978e-06`；谱轨 996.8 s / 相关下网 `6.6972e-05`；末行「FULL END-TO-END INDEPENDENT RECOMPUTATION OF BOTH CERTIFICATES SUCCEEDED.」） |
| `work/zenodo/zenodo_24664004.json`、`zenodo_24658988.json`、`zenodo_24657046.json` | Zenodo API 原始记录（含重定向后的 `24664170`） |
| `work/zenodo/patrol/commits_*.json`、`ourproof_goldbach.html` | 四链接巡检原始落盘（GitHub API JSON + our-proof.com 页面快照） |

---
