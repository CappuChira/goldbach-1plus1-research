# Wave 7A：2026 Kloosterman 分数攻关 B13 平方自由模数硬核 × `FrontierNoSiegelZero` 8,963 行四级源码审计

> **Attempt**：`job_m78_wave7a_kloosterman_fractions_and_siegel_audit_att_1`（claudecode / MiniMax-M78 max）· **contract_rev** 1 · 2026-11-30
> **配套**：`WAVE6B_HECKE_FRICKE_AND_SHIFT_TOOLS.md`（§2.6 的 Kloosterman 分数线索、§4 的 `FrontierNoSiegelZero` 预警）·
> `WAVE3_B13_AND_CENTRAL_ES.md`（B13 远乘积硬核）· `TRACK_A_PARITY_BARRIER.md`（奇偶预算）·
> `DEAD_ENDS_AND_EXPLORATIONS.md` §17（本轮新增死路与边界）
> **脚本**：`explorations/scripts/wave7a_kloosterman_b13.py`（纯标准库，精确有理数）·
> **新工具**：`tools/kloosterman_fraction_budget.py`（Kloosterman 分数预算计算器）·
> **输出**：`experiments/wave7a_kloosterman_b13.out`、`experiments/wave7a_kloosterman_budget_selftest.out`·
> **预览**：`out/previews/wave7a_kloosterman_b13.svg`
> **证据强度分级**：🟢 同行评审/可复算 · 🟡 预印本/可复算 · 🟠 AI 生成或自出版、未评审 · ⚫ 本轮原型可复算
> **只读红线**：全程未修改任何受保护本地仓库（`D:/hajimi/goldbach-work*` 只做读取与 `git log`/`git show` 只读查询）。

---

## 0. TL;DR

<!-- TLDR_START -->
1. **实验 A 结论（负面，但障碍被精确到"指标"二字）**：2026 Kloosterman 分数文献群（Pascadi 2611.34917、DRZ 2601.00292、Wright 2604.25177 / 2608.27732）**不能切开 B13 远乘积硬核，也不开任何新可行域**。障碍**不是** Wave 6B 遇到的"平方自由模数没有大平方能级"——Kloosterman 分数界**不需要平方能级**，模数 `h = bq` 平方自由对它完全无碍（DRZ 明确指出平方自由支撑是最容易的情形）——而是**指标（index）**：B13 的相位是 `e(k·n·ḡ/h)`，指标 `ϑ·a = k·n` 带**哥德巴赫数 `n` 本身**（"移动留数"），而四篇 2026 论文的节省全部按 `|ϑ|A/(MN)`（BC/Wright）或 `|ϑ|A²`（Pascadi Thm 4.7）或 `A ≤ X^{1/10}`（DRZ）衰减。
2. **精确账本（频率分块）**：指示核 `1_{r≤X} − X/h'` 的 Fourier 系数 `|c_k| ≤ min(X/h', 1/(2k))`，交叉频率 `κ₀ = λ+μ−1`（`k ~ h'g/n`）。频率块 `k ~ n^κ` 的平凡规模是 `n^{min(1+κ, λ+μ)}`；要使该块 `o(n)` 需节省 `n^{min(1+κ,λ+μ)−1}`。**指标预算恰好被承载全部平凡质量的顶块饱和**：`κ = κ₀` 时 `|ϑ|A = n^{1+κ₀} = MN`。
3. **2026 界只能覆盖 `κ < (λ+μ−1)/3`**：在 `(λ,μ) = (0.6, 0.5)` 上，Pascadi Thm 4.7 只在 `κ ≤ 0.0208`（48 格中的 3 格）给出 `o(n)`，BC/Wright 只到 `κ ≤ 0.0104`，DRZ 两条定理**全频段出界**（指标 `n^{1+κ} > X^{1/10}`）。对 `κ ≥ κ₀` 的高频块，**四篇 2026 论文全部劣于平凡界**（如 `κ = 0.4` 时 BC 给 `n^{1.1875}` 对平凡 `n^{1.1}`）。
4. **全相图扫描（4,151 个远区格，其中 3,066 个硬核格）**：任何单条 2026 定理"独当一面"可行格数 = **0**（BC/DRZ/Wright/Pascadi）；混合方案"逐块取最优 2026 界 + 仓内 Weil 行界"= **1,085/4,151 格，恰好是 S2 区 `2λ+3μ < 1361/512`，硬核格打开数 0**。加入 DFI 1997 大指标项后仍是 1,085 格（硬核 0）。
5. **频率缺口的精确公式**：硬核内每个格都留下一个"中频缺口"。仓内行界覆盖 `κ < κ₀ − (row−1)`，DFI 1997 的大指标项覆盖 `κ > κ₀ + 8(29λ/48 + 3μ/8 − 1/2)`，缺口宽度 `= (67/12)(λ − λ_S2(μ)) + 2.4240 − 4.25μ`（`λ_S2(μ) = (1361/512 − 3μ)/2`）。缺口内最优已证指数从 S2 边界旁的 `1.0000` 增到远角的 `1.1176`（中位 `1.0554`）。
6. **剩余障碍的三种等价形式**：(i) **指标稳健**的双线性 Kloosterman 分数界（`|指标| ≍ MN` 仍需节省 `n^{λ+μ−1}`）；(ii) **Titchmarsh 型**双线性 Kloosterman 和 `Σ_{h~H} Σ_j S(kn, j; h)`（固定大指标、模数变化）——Drappeau 证明其幂节省**蕴含"无 Siegel 零点"**，GRH 下才有幂节省；(iii) 薄带**模双曲线**带权计数（Shparlinski 综述：现有技术做不到）。**这与本轮实验 B 的审计对象 `FrontierNoSiegelZero` 是同一条链的两端**（见 §2.7）。
7. **可复用价值（正面）**：(a) 新工具 `tools/kloosterman_fraction_budget.py`——把 DFI/BC/DRZ/Wright×2/Pascadi×3/猜想 共 10 条界做成精确有理指数函数库 + CLI，525 参数点 × 10 条界与实验脚本交叉核对 **5,250/5,250 一致**；(b) 2026 文献把**固定剩余类**卷积的分布水平推到 `Q ≤ x^{207/389}N^{−468/389}`（Pascadi）、`x^{1/2+1/66}`（Wright I）、`δ < 1/68` 近平衡（Wright II），但 `parity_auditor.py --case huang_li_ehmu_switching` 给出的临界分布水平 `θ'* = 9/10`（扫描上界）远高于 `0.5321`，`--case huang_li_ehmu` 更直接给出"**任何** P2 项分布水平都救不了"——**奇偶墙不是分布水平问题**。
8. **实验 B 结论（`FrontierNoSiegelZero` 8,963 行四级审计）**：**① 命题保真 PASS · ② 第三方可复现编译 PASS · ③ 独立 comparator 部分 · ④ 多内核未执行**。主定理逐字就是经典"无 Landau–Siegel 零点"（`∃ c > 0, ∀ q ≥ 1, ∀ χ²=1, 1 − c/log(q+2) < β < 1 → L(β,χ) ≠ 0`，`LFunction` 是 Hurwitz-ζ 解析延拓，**不是**级数；全体 `q`、含主特征与非本原；无类型类守卫）；树外编译 **exit 0 / 186.5 s**，`#print axioms` 对主定理与 13 条关键中间定理**全部** `[propext, Classical.choice, Quot.sound]`；禁词（sorry/axiom/opaque/unsafe/native_decide/…）**0 命中**；唯一导入 `Mathlib`。
9. **但数学内容未评审**：唯一非经典步骤是**双二次域插值行列式**论证（`:8189` + `Lemma3.interpolation` `:7720`），来自 OpenAI 2026-10 手稿 *Uniform exclusion of Landau–Siegel zeros*；Banks（arXiv:2610.15483）、Kerr（arXiv:2610.21099）、Green（Hexagon 2610.00311v2）的人类重写均**未评审**；上游 README："It is not a proof of the theorem… has been refereed"；审计 issue grwtsk/openai-math#40："No human number theorist has reviewed this yet."。**本仓立场：登记为"条件于 OpenAI 2026-10 未评审手稿的机器验证版本"，不作为无条件定理采信。**
10. **下游与注册表分裂**：直接依赖 1 个（`FixedModulusZeroClassSquare`，40,784 行，主定理 `:40691` 由 `FrontierNoSiegelZero` 在 `:40702` 推出），另有 11 个传递依赖，**合计 12 个 / 70,832 行**；外部 `ChenCoprimeShiftProducts`（37,621 行）`:4` 导入、`:1010` 使用（Wave 6B 预警核实）。仓内 `research/gaps.json:12214-12234` 自登记 `"role": "target", "challenge_only": true`（"Classic open frontier"），而在线 `verified-imports.json`（6,192 条）列**同一 SHA-256** 的模块为受信——**同一文件两种定性**。
11. **两条线的交点**：Drappeau 的 "Titchmarsh 幂节省 ⟹ 无 Siegel 零点" 把实验 A 的剩余障碍与实验 B 的审计对象连在一条链上；反向蕴含只在 GRH 下已知，所以即便 B 成立也**不**自动闭合 B13，但会移除"例外零点"这一隐藏前提，并消解 Wave 6C 的 6C-E3 条件性障碍。
<!-- TLDR_END -->

---

## 1. 先验检索闸门（本轮）

| # | 检索 | 结论 | 对本轮的影响 |
|---|---|---|---|
| S1 | arXiv `abs/2611.34917`（HTML 全文 1.92 MB） | **Pascadi, Sums of Kloosterman fractions and applications**（2026-11-25，v1）：Thm 1.1 双线性 `N^{11/12}`（`|a| ≪ N^{4/3}`）、Thm 1.2 三线性 `N^{11/12}A^{1/6}`（`A ≪ N^{1/14}`）、Thm 3.10（纯 Weil，一般 `M,N,A,ϑ`）、**Thm 4.7（谱，一般 `M ≥ N`，含 `ϑ`）**、Cor 4.8/4.9/4.10、Thm 4.1（例外谱**能级平均**大筛，`X₂ = L⁶`）、Cor 2.6（不完备 Kloosterman 界） | 唯一一条**带乘子 `ϑ` 且一般长度**的精确界（Thm 4.7）→ B13 账本的主工具 |
| S2 | arXiv `abs/2601.00292`（v3，HTML 2.17 MB） | **Dong–Robles–Zeindler**：Thm 1.1 `X^{15/16+ε}A^{3/8}`（`1/2 ≤ A ≤ X^{1/10}`，`ϑ = 1`）、Cor 1.1、Thm 3.1/3.2/3.3（自由放大长度 `L`，条件 (3.9)：`M ≥ N ≥ 2`、`L ≥ 2log(2M)`、`1/2 ≤ A < min(N,L)²`、`M ≥ 2²⁶L⁴`）；应用：扭 ζ 二阶矩 `θ < 14/27`、行列式方程、`|a|⁶Q²⁷N³⁵ ≤ x^{14−ε}` | 指标上限 `A ≤ X^{1/10}` 使 B13 的 `A = n^{1+κ}` **全域出界**；平方自由支撑被明确称为"最简单情形"（pairwise unitary support 归约） |
| S3 | arXiv `abs/2604.25177`（v2）+ `abs/2608.27732`（v1） | **Wright I/II**：Thm 2.1（I）**分母带固定因子 `R`** 的三线性界 `(AMN)^{1/2}R^{1/4}(1+|ϑ|A/(MN))^{1/4}(…)`（`M ≪ N²`）；Thm 2.1（II）**次二进区间**界（`X^{−2η/5}` 节省）。应用：FR 非平衡卷积 `Q ≤ x^{1/2+1/66−δ}`、`N ≤ Q^{−33/28}x^{17/28}`；近平衡 `δ < 1/68` | `R^{1/4}` 对 B13 的 `R = q` 是纯损失（最优 `t → 0` 退化为 BC）；Wright II 的 `η` 节省被 `n^{η/2}` 的分块代价抵消 |
| S4 | arXiv API `all:"Kloosterman fraction(s)"`（按日期降序 21 条） | 2026 四篇 + BC 2015（Adv. Math. 328）+ Shparlinski 2015（`1504.03192`）+ FR 2018 + 若干应用；**无任何"大指标 Kloosterman 分数"论文** | 大指标区间是文献空白（与 §2.7 的障碍 (i) 一致） |
| S5 | Shparlinski, *Bounds of trilinear sums with Kloosterman fractions*, Arch. Math. 117 (2021) 261–266（DOI 10.1007/s00013-021-01623-y） | 仅取得摘要："在某些参数范围改进 Bettin–Chandee"；**全文不可获取，本轮不引用其具体界**（BC 型 `(1+|ϑ|A/(MN))^{1/2}` 结构意味着指标障碍原样保留——此为推断，非核验） | 记为未核验 |
| S6 | `tools/parity_auditor.py --case huang_li_ehmu` / `huang_li_ehmu_switching` | 前者："`Phi0 ≤ 0`：**没有任何 P2 项分布水平能救**"；后者：临界分布水平 `θ'* = 9/10`（扫描区间上端，即 `θ'* ≥ 0.9`），`c* = 0.655331 < 1` | 定量确认 2026 的 `θ' = 0.5321` 不足以触及奇偶墙（§2.8） |
| S7 | 仓内只读：`goldbach-work/lean/Conjectures/Goldbach/B13InnerLowFarShortLeftSaving.lean`（14,867 行） | 远区 `farCount`（`:14873`）、门 `lowKept`/`keepLow`/`squareFree`（`:14860`）、`C(n,g,h)`（`:14871`）与 Wave 3/6B 的转述一致；`:8084` 前缀平均引理 + `:9071` Weil 行界 + `norm_gated_weil_inverse_sq_le`（大筛 + Weil，**只通过 `gcd(m, c)` 看见指标**） | 确认"仓内行界对指标盲、谱 Kloosterman 分数界对指标敏感"的结构对偶（§2.4） |

**排雷结论**：(i) 2026 文献群的"新"在**小指标**区间的谱方法（1/48 → 1/20 → 1/16 → 1/12），不在指标范围；(ii) B13 的相位指标是哥德巴赫数本身，四篇论文的指标条件全部指向"小指标"；(iii) 因此本轮是**精确的负面判定**而非"指数差一点"。

---

## 2. 实验 A：2026 Kloosterman 分数 vs B13 平方自由模数硬核

### 2.1 硬核对象的精确重述与 Kloosterman 分数字典（⚫ 本轮重新推导）

沿用 Wave 3 §1.2 / Wave 6B §2.1 的几何：`λ = log g/log n ∈ (27/64, 511/768]`（左步长）、`μ = log h/log n ∈ (127/256, 37/64]`（右步长）、`g·h > 2n^{1+3/8192}`、`h = b·q` 平方自由（`q ≤ n^{1/16}` 素数）、`gcd(h,n) ≤ n^{1/128}`、`gcd(g,n) ≤ n^{1/2048}`、`gcd(g,h) | n`、`gcd(g,h) ≤ n^{1/4096}`。远区 `lcm(g,h) = gh/d > n`，故 `C(n,g,h) ∈ {0,1}`，原子为

```
atom(g,h) = 1_{r ≤ X} − X/h',   r = z·(g')^{-1} mod h',  z = n/d,  X = n/g,  d = gcd(g,h),  g' = g/d,  h' = h/d.
```

在 `ℤ/h'ℤ` 上展开指示核：

```
1_{r ≤ X} − X/h' = Σ_{k ≠ 0} c_k e(k r / h'),   c_k = (1/h') Σ_{r ≤ X} e(−k r / h'),   |c_k| ≤ min(X/h', 1/(2‖k‖)),
```

于是**余项就是 Kloosterman 分数**（`[0]` 段数值复核：`h' = 4096, X = 37` 与 `h' = 8192, X = 53` 上界零违例、`|c_k| = |c_{h'−k}|` 到 `1e−15`）：

| Kloosterman 分数 | B13 |
|---|---|
| 分子变量 `m`（长度 `M`） | 左步长 `g'`（`M = n^λ`） |
| 分母/模数变量 `n`（长度 `N`） | 右步长 `h'`（`N = n^μ`，**平方自由**） |
| **指标** `ϑ·a` | **`k·z = k·n/d`**：乘子 `ϑ = n`，指标变量 `a = k`，`A = n^κ` |
| 权 `α_m` | `w_g`（Type-I×I：`μ_{>U}*1` 乘 `FPrime(PL, ·)`，`|w_g| ≤ 1`） |
| 权 `β_n` | `λ_h = −μ(b)Λ(q)`（`|λ_h| ≲ log`） |
| 权 `ν_a` | `c_k`（指示核 Fourier 系数） |

**平方自由模数不是障碍**（正面结论）：四篇论文的模数变量 `n ~ N` 取遍所有整数，DRZ 明确把"平方自由支撑"作为最容易的情形（BC/DFI 先证平方自由再 Cauchy–Schwarz 推广；DRZ 用 pairwise unitary support 随机化归约）。Wave 6B 的"无大平方能级"障碍只针对**短 Hecke 矩**，对 Kloosterman 分数界不存在。

### 2.2 2026 文献群的精确界与条件（逐条摘录，⚫ 指数函数化）

记 `t = log_x(界 / ‖α‖‖β‖‖ν‖)`，`(v, a, m, n_) = (log|ϑ|, log A, log M, log N)`。

| 界 | 精确形式 | 指标条件 |
|---|---|---|
| **DFI 1997 Thm 2**（单指标） | `(a + MN)^{3/8}(M+N)^{11/48}` | 无显式条件；`a ≫ MN` 时 `a^{3/8}(M+N)^{11/48}`，平衡情形非平凡至 `a ≪ X^{37/18}` |
| **BC 2018 Thm 1** | `(1 + |ϑ|A/(MN))^{1/2}·((AMN)^{7/20}(M+N)^{1/4} + (AMN)^{3/8}(A(M+N))^{1/8})` | 指标项 `|ϑ|A/MN` |
| **DRZ 2026 Thm 1.1** | `X^{15/16+ε}A^{3/8}`，`X = max(M,N)` | `ϑ = 1`，`1/2 ≤ A ≤ X^{1/10}` |
| **DRZ 2026 Thm 3.2**（自由 `L`） | `|B|² ≪ ‖·‖²(log L)²(M²/L + A^{1/2}MN/L + ALN^{7/4} + AL²N^{3/2} + AL^{25/16}M^{7/64}N^{3/2})` | (3.9)：`M ≥ N ≥ 2`、`L ≥ 2log(2M)`、`1/2 ≤ A < min(N,L)²`、`M ≥ 2²⁶L⁴` |
| **Wright I 2026 Thm 2.1**（分母 `nR`） | `(AMN)^{1/2}R^{1/4}(1 + |ϑ|A/(MN))^{1/4}·(N^{−1/8} + R^{1/8}N^{1/8}M^{−1/4} + M^{1/10}R^{−3/20}A^{−1/20}N^{−3/20} + N^{3/20}A^{−3/20}M^{−1/5} + N^{3/8}M^{−1/2})` | `M ≪ N²`，`R ≪ M^{O(1)}`；`R = 1` 即 BC (7.2) |
| **Wright II 2026 Thm 2.1**（次二进） | `(1 + |ϑ|A/(NM))^{1/2}·(A^{1/2}(M^{1/2}N^{3/8} + M^{3/8}N^{1/2}) + A^{7/20}(M^{3/5}N^{7/20} + M^{7/20}N^{3/5})X^{−2η/5})` | 集合为区间或同余类，`|M| ≪ MX^{−η}`、`|N| ≪ NX^{−η}` |
| **Pascadi 2026 Thm 3.10**（纯 Weil） | `√(MNA)·(|ϑ|A/(MN) + (M+N)^{3/5}(N+A²)^{3/5}/(M^{2/5}N^{9/10}A^{3/5}) + N^{3/8}/(M^{1/2}A^{1/4}) + N^{3/4}/M)^{1/2}` | 指标项 `|ϑ|A/(MN)` |
| **Pascadi 2026 Thm 4.7**（谱） | `|S|² ≪ ‖·‖²(|ϑ|A² + Σ_{(K,b)}(K + (KM^{2b})^{1/(b+1)} + (K(M³A²)^b)^{1/(2b+1)} + (K³(M²N²A)^b)^{1/(2b+3)}))`，四对 `(K,b)` = `(AN^{3/2},2)`、`(|ϑ|^{1/8}A^{9/8}M^{3/8}N^{9/8},1)`、`(AM^{3θ}N^{3/2−2θ},2−7θ)`、`(|ϑ|^{1/8}A^{9/8}M^{3/8+3θ}N^{9/8−2θ},1−7θ)`，`θ = 7/64` | `M ≥ N`（否则交换）；指标项 `|ϑ|A²`；变体 (4.12) 去 `θ` |
| **Pascadi Cor 4.9 / 4.8** | 双线性 `N^{1+o(1)}(N^{−1/12} + |ϑ|^{1/32}N^{−1/8} + |ϑ|^{1/2}/N)`；`A ≪ N^{1/14}` 且 `|ϑ|A^{11/3} ≪ N^{4/3}` 时括号 `≪ N^{−1/12}A^{−1/3}` | `|ϑ| ≪ N^{4/3}` 给满额 `N^{1/12}`；`|ϑ| → N² = MN` 时节省归零 |
| **猜想 DFI** [DFI97b, (2.20)] | `(M+N)^{1/2+o(1)}|a|^{o(1)}` | 指标无关 |

**自检（`[1]` 段，全部通过）**：平衡 `M = N = X`、单指标 `a = 1`：DFI `X^{1/48}`、BC `X^{1/20}`、DRZ `X^{1/16}`、Pascadi Weil `X^{1/20}`、Pascadi 谱 `X^{1/12}`（含 `θ`-free 变体）**逐位吻合**；`A = N^{1/40}` 与 `A = N^{1/14}` 上 Thm 4.7 精确复现 Thm 1.2 的 `N^{1/12}A^{1/3}`（偏差 `+0.000000`）；DRZ Thm 3.2 的自由 `L` 最优值与 Thm 1.1 的 `15/16 + 3A/8` 一致；Cor 4.9 的指标衰减（`|ϑ| = N^{4/3}, N^{3/2}, N^{1.99}, N²` → 节省 `1/12, 0.078125, 0.005, 0`）与陈述一致。与工具库交叉核对 5,250 项全部一致。

### 2.3 指示核的频率分块账本（⚫）

`‖ν‖` 在块 `k ~ n^κ` 上的指数是 `min(κ/2 + 1 − λ − μ, −κ/2)`（`|c_k| ≤ min(n^{1−λ−μ}, n^{−κ})`），于是

```
平凡块规模  = ‖α‖‖β‖‖ν‖·√(MNA) = n^{(λ+μ)/2 + min(κ/2+1−λ−μ, −κ/2) + (λ+μ+κ)/2} = n^{min(1+κ, λ+μ)},
所需节省    = n^{min(1+κ, λ+μ) − 1}.
```

| 频率区 | `κ` | `‖ν‖` | 平凡块规模 | 所需节省 | 指标/长度比 `|ϑ|A/(MN)` |
|---|---|---|---|---|---|
| 低频 | `κ < κ₀ := λ+μ−1` | `n^{κ/2+1−λ−μ}` | `n^{1+κ}` | `n^{κ}` | `n^{κ−κ₀} < 1` |
| 交叉 | `κ = κ₀`（`k ~ h'g/n`） | `n^{−κ₀/2}` | `n^{λ+μ}` | `n^{κ₀}` | **`1`（指标 = MN）** |
| 高频 | `κ > κ₀` | `n^{−κ/2}` | `n^{λ+μ}`（与 `κ` 无关） | `n^{κ₀}` | `n^{κ−κ₀} > 1`（**指标超出 MN**） |

关键观察：**承载全部平凡质量的顶块（`κ = κ₀`）恰好把指标预算 `|ϑ|A ≲ MN` 饱和**。这不是巧合：`κ₀ = λ+μ−1` 正是 `k·n ≍ g·h` 的频率，即"指标 ≍ 长度乘积"的那一条线；`c_k` 的 `1/k` 尾巴把质量摊在 `log` 个高频块上，每块平凡规模都是 `n^{λ+μ}`。

### 2.4 指标预算：为什么谱方法在这里失效（⚫ 精确）

- **BC / Wright I / Wright II**：指标以 `(1 + |ϑ|A/(MN))^{1/2}`（或 `^{1/4}`）进入，`κ > κ₀` 时是纯损失；`κ = κ₀` 时中性；`κ < κ₀` 时节省至多 `(κ₀ − κ)/2`。
- **Pascadi Thm 4.7**：`|ϑ|A²` 项要求 `|ϑ|A ≲ MN` 才可能有任何节省；`κ = κ₀` 时 `|ϑ|A² = MNA` 恰好打平（`[3]` 段 `(0.6,0.5)`：`κ = 0.1` 时 Thm 4.7 给 `n^{1.1000}` = 平凡）。`κ < κ₀` 时最大节省是 `(κ₀ − κ)/2`，故可达范围 `κ < κ₀/3`。
- **DRZ**：指标 `A = n^{1+κ}` 对 `A ≤ X^{1/10} = n^{max(λ,μ)/10}` **全域出界**（`1 + κ ≥ 1 > 0.0665`）；`[3]`/`[4]` 段全部显示 `none`。
- **Pascadi Thm 3.10（Weil）**：同样受 `|ϑ|A/(MN)` 项限制，但它在 `κ < κ₀/3` 内与 Thm 4.7 同量级（`[3]` 段 `(0.6,0.5)`：`κ = 0.025` 时 Thm 4.7 给 `0.9977`、Weil 给 `1.0025`）。
- **DFI 1997** 是唯一形状不同的界：`(a + MN)^{3/8}(M+N)^{11/48}`。其相对 `ℓ²` 平凡界的节省是 `13λ/48 + μ/2 − 3/8 + κ/8`——**随 `κ` 增长**，因此覆盖**高频端**（`(0.55,0.55)`：`κ ≥ 0.4083`；`(0.5,0.578)`：`κ ≥ 0.2292`；`(0.6,0.5)`：`κ ≥ 0.5` 即只在模数顶）。这是"大指标"区间唯一能用的项，但它在 `κ = κ₀` 处节省为 `13λ/48 + μ/2 − 3/8 + κ₀/8`，远小于所需 `κ₀`。

**结构对偶（值得记入工具箱）**：仓内 Weil 行界（`norm_gated_weil_inverse_sq_le` + 前缀平均引理 `:8084`）**对指标盲**——Weil 界只通过 `gcd(m, c)` 看见指标，而 B13 的门 `gcd(h,n) ≤ n^{1/128}` 正是为把 `gcd(m, c)` 压小而设；谱 Kloosterman 分数界则**对 `gcd` 盲、对指标的绝对大小敏感**。B13 恰好被设计在前者的强区、后者的弱区。

### 2.5 块级指数账本（`[3]` 段，三代表点；全部在硬核内）

`λ=0.6, μ=0.5`（`κ₀ = 0.1`，S2 行界 `1.01567`）：

| `κ` | 平凡 | 所需节省 | 行界(截断) | DFI 1997 | BC | Wright I | Wright II | Pascadi Weil | Pascadi 谱 | 猜想 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0000 | 1.0000 | 0.0000 | **0.9157** | 1.0000 | 0.9850 | 0.9850 | 0.9850 | 0.9850 | **0.9781** | 0.7500 |
| 0.0250 | 1.0250 | 0.0250 | **0.9407** | 1.0125 | 1.0063 | 1.0088 | 1.0063 | 1.0025 | **0.9977** | 0.7625 |
| 0.0500 | 1.0500 | 0.0500 | **0.9657** | 1.0250 | 1.0275 | 1.0325 | 1.0275 | 1.0250 | 1.0250 | 0.7750 |
| 0.1000 = `κ₀` | 1.1000 | 0.1000 | 1.0157 | **1.0500** | 1.0700 | 1.0800 | 1.0700 | 1.1000 | 1.1000 | 0.8000 |
| 0.1500 | 1.1000 | 0.1000 | 1.0157 | **1.0437** | 1.0875 | 1.0900 | 1.0875 | 1.1250 | 1.1250 | 0.7750 |
| 0.4000 | 1.1000 | 0.1000 | 1.0157 | **1.0125** | 1.1875 | 1.1400 | 1.1875 | 1.2500 | 1.2500 | 0.6500 |
| 0.5000 = `μ` | 1.1000 | 0.1000 | 1.0157 | **1.0000** | 1.2375 | 1.1600 | 1.2375 | 1.3000 | 1.3000 | 0.6000 |

（`λ=0.55, μ=0.55` 与 `λ=0.5, μ=37/64` 的表见 `.out`；规律相同：低频端**仓内行界最好**，中频端谁都不够，高频端只有 DFI 1997 逼近但仍 `≥ 1`。）

**可达频率范围（块界 `< 1`）**：`λ=0.6, μ=0.5`：BC/Wright `κ ≤ 0.0104`、Pascadi `κ ≤ 0.0208`、DFI `none`、DRZ `none`；`λ=0.55, μ=0.55`：Pascadi `κ ≤ 0.0229`、DFI `[0, 0.55]`（低频+高频两段）；`λ=0.5, μ=37/64`：Pascadi 谱 `κ ≤ 0.0241`、DFI `[0, 0.5781]`。**2026 界能覆盖的频率只占 `κ₀` 的前 1/5–1/3**。

### 2.6 全相图扫描与混合方案（`[4]` 段，96×64 格）

| 方案 | 远区可行格 | 硬核格打开 |
|---|---:|---:|
| 单条 2026 定理独当一面（BC / DRZ×2 / Wright×2 / Pascadi×3） | **0 / 4,151** | 0 |
| DFI 1997 单独 | 105 / 4,151（均在 S2 区内） | 0 |
| 猜想 DFI 单独 | 4,151 / 4,151 | 3,066（全部） |
| 混合：逐块取最优 2026 界 + 仓内 Weil 行界 | 1,085 / 4,151 | **0** |
| 混合：+ DFI 1997 | 1,085 / 4,151 | **0** |
| 混合：+ 猜想 | 4,151 / 4,151 | 3,066 |

1,085 格的边界与 S2 边界 `λ_S2(μ) = (1361/512 − 3μ)/2` 逐点吻合（`μ = 0.4974: 0.582 vs 0.583`；`μ = 0.5781: 0.460 vs 0.462`）。**结论：2026 Kloosterman 分数文献群没有为 B13 硬核开出任何新可行域；混合方案恰好复现 S2 区。**

**频率缺口（硬核内每个格都有）**：设 `δ = λ − λ_S2(μ) ≥ 0`，则 `row − 1 = 3δ/4`。行界覆盖 `κ < κ₀ − 3δ/4`，DFI 覆盖 `κ > κ₀ + 8(29λ/48 + 3μ/8 − 1/2)`，缺口宽度

```
gap = (67/12)·δ + 14893/6144 − (17/4)·μ          （由 λ_S2 代入化简；14893/6144 = 2.4237）
```

数值：`(0.6, 0.5)`：`δ = 0.0209`，缺口 `[0.0843, 0.5000]`（宽 `0.4157`）；`(0.55, 0.55)`：宽 `0.3428`；`(0.5, 37/64)`：宽 `0.1796`（`6.29·(row−1)`）。缺口内最优已证指数：最小 `1.0000`（紧贴 S2 边界的格 `λ = 0.5081, μ = 0.5474`，`δ = 0.0001`），中位 `1.0554`，最大 `1.1176`（`λ = 511/768, μ = 37/64`）。

### 2.7 剩余障碍的三种等价形式与 Drappeau 链接（⚫ + 🟢）

1. **指标稳健的双线性 Kloosterman 分数界**：需要 `Σ_{m~M} Σ_{n~N} α_m β_n e(a m̄/n)` 在 **`|a| ≍ MN`**（甚至 `≫ MN`）时仍有 `n^{λ+μ−1}` 级节省。文献（S4）无此类结果；DFI 1997 的 `a^{3/8}(M+N)^{11/48}` 是唯一在 `a ≫ MN` 仍非平凡的项，但其节省在 `κ = κ₀` 处为零。
2. **Titchmarsh 型双线性 Kloosterman 和**：对 `g` 完备后 `Σ_{h~H} (λ_h/h) Σ_j ŵ_h(j) S(kn, j; h)`——**第一自变量固定且大、模数变化**。这正是 Titchmarsh 除数问题的 Kloosterman 和结构：Fouvry 1985 / BFI 1986 无条件只有 `O(x log^{−A} x)`；**Drappeau 证明任何幂节省都会改进对 Siegel 零点的认识**，GRH 下才有 `O(x^{1−δ})`。
3. **薄带模双曲线带权计数**（Shparlinski 综述 arXiv:1103.2879：对 `XY < m^α`（`α < 3/2`）的非平凡界现有技术做不到）。

**与实验 B 的交叉**：第 2 条的"幂节省 ⟹ 无 Siegel 零点"（Drappeau）正是本轮审计对象 `Conjectures.Goldbach.FrontierNoSiegelZero` 所声称的命题的反向。**注意方向**：即便 `FrontierNoSiegelZero` 为真（一致零点自由区 `1 − c/log q`），也**不**自动给出 Titchmarsh 幂节省（已知蕴含只在 GRH 下成立）；但它会移除"任何 B13/Titchmarsh 幂节省都必须先跨过的那道墙"的一半。审计结论见 §3。

### 2.8 可复用价值评估（1+1 例外集 / 双线性工具）

**(a) 固定剩余类的卷积分布水平（正面，但与奇偶墙无关）**。四篇论文的应用全部是 `Σ_{q~Q} |Σ_{mn ≡ a (mod q)} α_m β_n − 主项| ≪ x log^{−A} x`，**剩余类 `a` 小**：

| 结果 | 水平 `Q` | `N` 范围 |
|---|---|---|
| Wright I Cor 2.2(i) | `Q ≤ x^{1/2+1/66−δ}` | `N ≤ Q^{−33/28}x^{17/28−ε}`，即 `N ≤ x^{1/56 − (33/28)δ}`（`δ = 0.01` 时 `N ≤ x^{0.0061}`） |
| Wright I Cor 2.2(ii) | `Q ≤ x^{45/89−ε}`（`δ = 1/178`） | `N ≤ x^{7/90−ε}` |
| Wright II Thm 2.2 | `Q = x^{1/2+ε}` | `N = x^{1/2+δ}`，`0 < δ < 1/68` |
| DRZ Thm 1.4 | `Q ≤ x^{14/27}N^{−35/27}`（`a = 1`） | `δ_max = 1/54` |
| Pascadi Cor 1.4 | `Q ≤ x^{207/389}N^{−468/389}`，`|a| ≤ x^{175/389}` | `δ_max = 25/778 ≈ 0.0321`；`δ = 0.01` 时 `N ≤ x^{0.0184}` |

取 `α = μ`（1-有界 ✓）、`β = Λ`（Siegel–Walfisz ✓），这给出 **`μ*Λ` 卷积在固定剩余类下超越 1/2 的分布水平**，但只在 `N ≤ x^{0.006}`（`δ = 0.01`）、`N ≤ x^{7/90}`（`δ = 1/178`）或 `N ∈ x^{1/2 ± 1/68}` 三个薄区。**Track A 的平衡 Type-II 空缺带 `N ∈ [x^{1/3}, x^{1/2}]` 只在其顶端 `[x^{1/2−1/68}, x^{1/2}]` 被覆盖。**

**(b) 奇偶预算判定（`parity_auditor.py` 实跑）**：`--case huang_li_ehmu`（`EH(θ) + EH_μ(θ_p)`，GRH，`θ = 1/2`）输出 "`Phi0 ≤ 0`：**没有任何 P2 项分布水平能救**"；`--case huang_li_ehmu_switching` 的临界分布水平扫描 `θ'* = 9/10`（搜索区间上端）。2026 最优 `θ' = 207/389 = 0.5321` 距之甚远，且**奇偶墙不是分布水平问题**（Track A 的 `c* = 0.6556 < 1` 是上界筛的奇偶破缺）。

**(c) 对 B13 之外仓内工具的价值**：任何"指标 = 目标数 `n` 本身"的问题（Goldbach 的移动留数、`n ≡ a (mod q)` 中 `a = n`）都在 2026 界的能力之外；Kloosterman 分数技术是**小剩余类技术**。可复用的是**指数预算计算器**（下条）与"指标预算 = `MN`"这一判据：给定一个 Kloosterman 分数和，先算 `|ϑ|A/MN`，若 `≳ 1` 则直接判定"2026 文献群不可用"。

### 2.9 新工具：Kloosterman 分数预算计算器（⚫ 已交付）

`research_hub/tools/kloosterman_fraction_budget.py`（纯标准库，精确有理数）：

- 10 条界（DFI 1997、BC 2018、DRZ Thm 1.1 / Thm 3.2、Wright I / II、Pascadi Thm 3.10 / Thm 4.7 / Thm 4.7 θ-free、DFI 猜想）的指数函数 `t(v, a, m, n_)`，每条附**指标条件**；
- `--selftest`：与论文标题节省逐位比对（10/10 OK）；
- CLI：`--M --N --A --theta` 打印每条界的界指数与节省；`--scan-theta LO HI STEPS` 扫描指标；
- 与实验脚本在 525 个有理参数点 × 10 条界上交叉核对：**5,250/5,250 一致**。

自检输出样例（`M = N = X`，`a = 1`，`ϑ = 1`）：`DFI 1/48`、`BC 1/20`、`DRZ 1/16`、`Pascadi Weil 1/20`、`Pascadi 谱 1/12`。

### 2.10 有限尺度核对：频率块质量剖面（⚫ 数值证据，非证明）

`explorations/scripts/wave7a_b13_kernel_blocks.py`（`experiments/wave7a_b13_kernel_blocks.out`）在 `n = 10⁶` 与 `n = 10⁷` 上取 `λ = 0.6, μ = 0.5` 的远区对 `(g, h)`（`gcd(g,h) = gcd(gh,n) = 1`、`gh > 2n`、`X = ⌊n/g⌋ < h/2`），直接计算指示核的 Fourier 系数 `c_k(h)` 与相位 `e(kr/h)`，按约化频率 `1 ≤ k ≤ h/2` 的二进块汇总：

| 块 `K` | `n = 10⁶`：`|项|` 占比 | `n = 10⁷`：`|项|` 占比 | 指标 `k·n`（`n = 10⁷`） |
|---:|---:|---:|---:|
| 1 | 0.203 | 0.164 | `10⁷` |
| 2–4 | 0.211 | 0.194 | `2–4·10⁷` |
| 8–64 | 0.298 | 0.340 | `8·10⁷ – 6.4·10⁸` |
| 128–1024 | 0.288 | 0.302 | `1.3·10⁹ – 10¹⁰` |

- **每个二进块的 `ℓ¹` 质量大致相等**（`1/k` 衰减 × 每块 `K` 个频率 ≈ 常数），高频块（指标 `≫ GH = 5·10⁷`）与低频块承载相当的质量——**不能靠"只处理低频"绕过**。
- 带符号块和显示真实相消：块内 `|Σ| / Σ|·|` 约 `10⁻¹ – 10⁻²`，整体相消比 `33.3`（`n = 10⁶`）→ `59.8`（`n = 10⁷`），与"平方根级相消"一致，但这是**有限尺度证据**。
- **尺度警告**：`n = 10⁷` 时交叉频率 `K₀ = n^{λ+μ−1} ≈ 3`，渐近区（`K₀ → ∞`）远未到达；本核对只验证质量剖面与相消现象，不验证任何指数。

---

## 3. 实验 B：`Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行）四级源码审计

> 审计由一个子代理执行（104 次工具调用），**关键结论由主 Agent 逐项复核**（下标 ⚫）；原始报告与全部产物见
> `work/audit/FRONTIER_NOSIEGELZERO_AUDIT_RAW.md`（已复制到 `experiments/wave7a_audit/`）。
> **只读红线**：未对 `D:/hajimi/goldbach-work*` 做任何写操作；独立编译在短路径 `D:/w7a` 完成。

### 3.1 对象、指纹与环境（⚫ 主 Agent 复核）

| 项 | 值 |
|---|---|
| 文件 | `goldbach-work/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`，429,900 字节，**8,963 行** |
| SHA-256 | `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1`（⚫ `sha256sum` 复核） |
| 仓 HEAD | `6a54a836fc5fc1e1504fb6acc61fc926a0b52291` |
| 工具链 | `leanprover/lean4:v4.36.0`（commit `611c117b…`） |
| Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`（`lake-manifest.json` 锁定版本），**工作树干净**（⚫ `git status --porcelain` 为空） |
| 导入 | **仅 `import Mathlib`**（⚫ `:1`），项目模块闭包 = 本文件自身 |

### 3.2 ① 命题保真：**PASS**（⚫ 逐字复核）

主定理（`:8957-8958`，证明体 `:8959-8963`）：

```lean
theorem Conjectures.Goldbach.FrontierNoSiegelZero :
    ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ), χ ^ 2 = 1 →
      1 - c / Real.log ((q : ℝ) + 2) < β → β < 1 → DirichletCharacter.LFunction χ (β : ℂ) ≠ 0
```

| 核查点 | 结论 |
|---|---|
| `DirichletCharacter.LFunction` 是解析延拓还是级数？ | **解析延拓**。Mathlib `LSeries/DirichletContinuation.lean:52-60` 与 `LSeries/ZMod.lean:85-86`：`LFunction χ s := ZMod.LFunction χ s := N^(−s)·Σ_j Φ(j)·hurwitzZeta (toAddCircle j) s`（Hurwitz ζ 线性组合）；文档串明言 `LSeries χ s` "is defined to be `0` if `re s ≤ 1`"，而定理用的是 `LFunction`。⚫ 源码 + 编译后 olean `#print` 双向核对（`mlcheck_DCCheck.log` / `mathlibcheck.log`） |
| `χ ^ 2 = 1` 是否可满足 / 是否等价于实二次特征？ | 可满足（主特征对每个 `q` 都满足）；`private theorem real_of_square_one`（`:8852-8859`）由 `χ²=1` 推出 `(χ a).im = 0` |
| 量化范围 | **全部 `q ≥ 1`**（`[NeZero q]`），无"充分大"；主特征（`:8929-8934` `principal_window` + `riemannZeta_residue_one`）、非本原（`:8935-8953` `changeLevel_nonzero`）、本原三类都覆盖 |
| 是否被类型类/自定义谓词守卫？ | 否。全文件 `structure` 0、`class` 0（去注释/字符串后）；三条 `variable`（`:29`、`:2306`、`:4961`）都是数据/类型类变量；4 个 `scoped instance`（`:1905-1923`）是 Mathlib 事实 |
| 常数 | **存在性** `∃ c > 0`（`let c := min u (min 1 d * log 2)`，`:8918`），**无效数值**；非退化 |
| 与上游挑战命题比较 | **更强**（去掉 `3 ≤ q`、把"本原非主实特征"换成 `χ²=1`、用 `log(q+2)` 取代 `log q`）——见 §3.8 |

**判定**：命题没有被弱化，也不空真；它就是经典的"无 Landau–Siegel 零点"（一致零点自由区 `1 − c/log q`）——**一个著名未解决问题**。

### 3.3 ② 第三方可复现编译：**PASS**

- 树外编译（`D:/w7a`，`lean -o …olean …lean`，`LEAN_PATH` 指向仓内**已构建**的 Mathlib/包 olean + `D:/w7a`）：**退出码 0，186.5 s**，olean 33.5 MB；**仅 7 条弃用/未用 simp 警告，无 `declaration uses 'sorry'`**（`compile.log`，⚫ 复核）。
- `#print axioms`（`AxiomCheck.lean`，退出码 0，50.1 s）——主定理与 13 条关键中间定理**全部**：

```
'Conjectures.Goldbach.FrontierNoSiegelZero' depends on axioms: [propext, Classical.choice, Quot.sound]
'GoldbachResearch.PrimitiveSiegel.no_siegel_zero_of_primitive_gap' : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof'   : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.dirichlet_real_zero_bound'      : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_real_zero_uniform_master_bound' : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_character_global_greedy_determinant_master_bounds' : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.source_analytic_lemma' : [propext, Classical.choice, Quot.sound]
'OAI.SiegelZeros.WeightedTorusJets.exists_contrary_sequence' : [propext, Classical.choice, Quot.sound]
'Lemma3.interpolation' : [propext, Classical.choice, Quot.sound]
'Goldbach.Siegel.combined_logDeriv_upper' / 'dirichlet_disk_expansion' /
'GoldbachGrhLogDerivative.logDeriv_partial_fraction_disk' / 'GoldbachGrhGrowth.LFunction_eq_remainderMellin' /
'OAI…Mertens.prime_log_div_bounded_error' : [propext, Classical.choice, Quot.sound]
```

无 `sorryAx`、无 `Lean.ofReduceBool`、无 `Lean.trustCompiler`（⚫ 主 Agent 直接读取 `axioms.txt` 复核）。

### 3.4 黑箱扫描（④ 的记号层）：**0 命中**（⚫ 复核）

去注释与字符串后：`sorry` 0、`admit` 0、`axiom` 0、`opaque` 0、`unsafe` 0、`partial` 0、`native_decide` 0、`ofReduceBool` 0、`implemented_by` 0、`extern` 0、`debug.skipKernelTC` 0、`sorryAx` 0、`set_option` 0（`by_contra` 29 处，均合法）。声明统计：`theorem` 350、`lemma` 27、`def` 37、`abbrev` 3、`instance` 4、`structure` 0、`class` 0；公开 398 / 私有 19。

### 3.5 ③ 独立 comparator：**部分**（本轮未跑独立 comparator）

- 已做：与上游挑战命题、与 `openai/math` 预印本摘要、与仓内注册表 `research/gaps.json:12218` 的 `statement` 字段**逐字**比对（一致）；与在线受信模块索引 `goldbach.tech/verified-imports.json`（6,192 条）的哈希比对（⚫ 复核：该索引列出 `Conjectures.Goldbach.FrontierNoSiegelZero → bdc406db…`，与本地文件 SHA-256 **完全相同**）。
- 未做：对**本适配版**运行独立 comparator（nanoda / lean4lean / con-leche / con-ron）。上游 `siegel-zeros-audit` README 自述在 `openai/math@adc7f12` 的**重路由证明**上用官方 FRO comparator + nanoda 双内核通过——**不是**本仓的适配版（本仓把上游的 `logDeriv_upper_of_completedL_lower` 换成了本地 `Goldbach.Siegel.combined_logDeriv_upper`，`:1190` / `:3152`）。

### 3.6 ④ 多内核：**未执行**（本适配版）

### 3.7 证明骨架与唯一的非经典步骤

九级依赖链（详见原始报告 §2.4）：① `L(s,χ)` 的 Mellin 表示与增长界 → ② Landau / Borel–Carathéodory 圆盘部分分式（`dirichlet_disk_expansion` `:991`）→ ③ 素数偏差（`combined_logDeriv_upper` `:1190` + Euler 乘积 ⇒ `Σ_{p≤X, χ(p)=1} log p/p` 小）→ ④ Mertens（`prime_log_div_bounded_error` `:2982`）→ ⑤ 圆分 Frobenius / Gauss 和 / 基本判别式 → ⑥ **双二次域 + "jet" 行列式**（`source_character_global_greedy_determinant_master_bounds` `:8189`）→ ⑦ 插值（jmreilly1113 的 `Lemma3.interpolation` `:7720`）→ ⑧ 反证（`exists_contrary_sequence` `:3299`，取 `N = ⌈q^γ⌉` 使主不等式右端 `< 1`）→ ⑨ 本原 → 任意二次特征的转移（`no_siegel_zero_of_primitive_gap` `:8912`）。

①–⑤、⑧、⑨ 都是**经典无条件**解析数论（从 Mathlib 重新证明）；**唯一非经典步骤是 ⑥+⑦**：在 `B = ℚ(√d, √2)` 上构造按权排序的插值行列式 `Δ ≠ 0`，其 `p`-进赋值被 `χ(p) = −1` 的素数整除、Archimedean 处有上界，从而挤出 `1 ≤ 13/16 + (小量)` 的矛盾。这正是 OpenAI 2026-10 手稿 *Uniform exclusion of Landau–Siegel zeros* 的核心论证。

### 3.8 上游溯源（⚫ 关键项主 Agent 复核）

| 来源 | 结果 |
|---|---|
| `openai/math` | HEAD = `3344da59991ed94f9ba711217b29c1d760badfa6`（= 引用版本，⚫ `git rev-parse` 复核）。挑战命题 `lean/ComparatorChallenges/SiegelZeros.lean:8-15` 是 **`sorry` 存根**（⚫ 复核，文件内 2 处 `sorry`）：`∃ c > 0, ∀ q ≥ 3, ∀ χ 本原非主实, ∀ β ∈ (0,1), L(β,χ)=0 → c ≤ (1−β) log q`；已证孪生体在 `OAI/NumberTheory/SiegelZeros/Conclusions/Theorem.lean:11-19`。预印本 `preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/build/paper.tex:34-46`：标题 *Uniform exclusion of Landau–Siegel zeros*，摘要 "We prove the uniform exclusion of Landau–Siegel zeros. There is an absolute constant c>0 such that every real zero β∈(0,1) of every primitive nonprincipal real Dirichlet L-function of conductor q≥3 satisfies (1−β) log q ≥ c."（⚫ 复核） |
| `jmreilly1113/siegel-zeros-audit` | HEAD = `24bcdd89…`（= 引用版本）。**不含**"无 Siegel 零点"定理；只形式化论文的 Lemma 3（`lean-checks/Lemma3.lean:816-826`，与本仓 `:7719-7729` 逐字一致）。README（⚫ 复核）："**It is not a proof of the theorem, and none of the works above, this one included, has been refereed.**"；"**Conditional on the paper's proof**, (1 − β) log q > 4.467·10⁻³ with Lu–Zaman–Zhao, or > 3.399·10⁻³ with Platt only"；"These confirm the statements at those N only." |
| `IEANTN/Mertens.lean` | **404**（仓库不存在）；所引 SHA `c39a7511…` 实为 `AlexKontorovich/PrimeNumberTheoremAnd` 的提交（`PrimeNumberTheoremAnd/IEANTN/Mertens.lean`），该文件 12 类禁用记号 0 命中 |
| "Goldbach PRs 43 / 2486"（`f3613cf8…`） | **无法核验**（本地仓 `fatal: bad object`） |
| 适配差异 | 声明与证明项逐字照搬（子代理 diff 抽查多处）；**唯一实质本地改动**：`source_analytic_lemma` 的证明用本仓 `Goldbach.Siegel.combined_logDeriv_upper`（`:3152`）替换上游依赖被补丁的 `PrimeNumberTheoremAnd.SiegelZeros.HadamardSupport` 的 `logDeriv_upper_of_completedL_lower` |
| 独立人类重写（未评审） | Banks [arXiv:2610.15483](https://arxiv.org/abs/2610.15483)（2026-10-11，"On the OpenAI proof that Landau-Siegel zeros do not exist"，给出显式常数 `q₀ = 10¹⁰`、`δ₀ = 3.0×10⁻³`，⚫ 摘要复核）；Kerr [arXiv:2610.21099](https://arxiv.org/abs/2610.21099)（2026-10-15，"A simpler proof that there are no Landau–Siegel zeros"，⚫ 摘要复核）；Green（Hexagon 2610.00311v2）；Guo（arXiv:2610.30476，未核验） |
| 公开审计状态 | [grwtsk/openai-math#40](https://github.com/grwtsk/openai-math/issues/40)（"**[AUDIT.35] Independently audit the uniform Landau–Siegel real-zero gap**"，2026-10-09；⚫ WebFetch 复核）："Route independence, Comparator success, independent-kernel replay, and paper-statement equivalence **remain open**."；jmreilly1113："Nothing here establishes that the paper's analytic sections are correct as written."；"**No human number theorist has reviewed this yet.**" |
| 反例/反驳 | **未检索到任何已记录的反驳**；未找到 Lean Zulip 专帖 |

### 3.9 下游影响清单（⚫ 直接依赖已复核）

| 层级 | 模块 | 行数 | 依赖方式 |
|---|---|---:|---|
| 直接 | `Conjectures.Goldbach.FixedModulusZeroClassSquare` | 40,784 | `:9` `import`（⚫ ripgrep 全仓唯一命中）；`:40523` `fixedModulusClassBound_of_no_siegel (hNS : ∃ c, …)`；主定理 `:40691-40700`（`∃ θ ∈ [0,1), ∀ K, ∃ H T, ∃ q₀, ∀ q ≥ q₀, …` 固定模数例外零点的类质量平方 `≤ θ`）在 `:40702` 由 `Conjectures.Goldbach.FrontierNoSiegelZero` 推出 |
| 传递（另 11 个；连同直接依赖合计 12 个 / 70,832 行） | `BinaryShiftExceptionUnion` 21,647；`DigitalMirrorExceptions` 2,912；`Cuts.Taskc498ad5f91db46b6f87b2554` 2,493；`Cuts.Taskaeb44c032e36f43f6c81b588` 846；`Cuts.Task16efd0237886da3bd13ba9b9` 706；`Cuts.Task285759be9e2b5cf718930dc7` 382；`Cuts.Task6a36501918cc942706aaab91` 298；`GoldbachTuplesDensityOne` 291；`Cuts.Task36be5cd937a02576f000cc6b` 244；`Cuts.Task3c38d8424d0c1d1166c1e09d` 127；`GoldbachTwinsDensityOne` 102 | | |
| 外部（GitHub `492cd47`） | `Conjectures.Goldbach.ChenCoprimeShiftProducts` | 37,621 | `:4` `import`；`:1010` `obtain ⟨c, hc, hgap⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（`quadratic_gap_at_level`，`:1005-1027`）——Wave 6B §4.3 的风险点**核实无误** |

**注册表分裂（重要）**：仓内 `research/gaps.json:12214-12234` 把该模块登记为 `"role": "target"`、`"challenge_only": true`、plain_statement "**Classic open frontier (no Landau-Siegel zeros)**"（⚫ 复核）；而在线 `verified-imports.json` 把同一哈希的模块列为可导入/受信。**同一文件在仓内被当作"开放目标"，在在线索引里被当作"已验证模块"。**

### 3.10 四级定级（铁板钉钉版）

| 阶梯 | 结论 | 依据 |
|---|---|---|
| ① 命题保真 | **PASS** | 逐字陈述 = 经典"无 Siegel 零点"；`LFunction` 是解析延拓；全体 `q ≥ 1`、全体 `χ²=1`；无类型类守卫、无 `class`/`structure`、无常数空真 |
| ② 第三方可复现编译 | **PASS** | 树外编译退出码 0（186.5 s，无 sorry 警告）；`#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`（14 条定理） |
| ③ 独立 comparator | **部分** | 命题等价性逐字核对（上游挑战 + 预印本摘要 + gaps.json + 在线哈希）；**未**对本适配版跑独立 comparator |
| ④ 多内核 | **未执行** | 上游自述在 `openai/math@adc7f12` 重路由证明上 nanoda 双内核通过；本仓适配版未测 |
| 数学内容 | **未评审** | 唯一非经典步骤（双二次 jet 行列式 + Lemma 3 插值）来自 OpenAI 2026-10 手稿；Banks/Kerr/Green 的重写均未评审；审计 issue #40 明确"无人类数论专家审过" |

**本仓立场（与 Wave 5A/5B/6B 一致）**：Lean 内核**确实**接受了这个命题（这是本轮最硬的正面事实）；但"内核接受"只证明**从 `import Mathlib` 出发、该文件的每个引理都按其陈述成立**，并不证明其数学论证正确——因为整条链里唯一非经典的步骤是一个**未评审**的 2026-10 手稿的插值行列式论证。因此：`FrontierNoSiegelZero` **登记为"条件于 OpenAI 2026-10 未评审手稿的机器验证版本"**，不作为无条件定理采信；所有依赖它的下游（`FixedModulusZeroClassSquare` 及其 12 个传递依赖、`ChenCoprimeShiftProducts`）同样条件于该手稿。

**审计限制（如实记录）**：(1) 编译消费的是**预构建** Mathlib olean（Lean 不重新类型检查导入的证明）；尝试从原始源码重编 `DirichletContinuation.lean` / `Nonvanishing.lean` **失败**（`mlcheck_DirichletContinuation.log`、`mlcheck_Nonvanishing.log`：`object file … does not exist`——路径/根目录问题），因此"doctored olean"风险**未被排除**；已做的是 Mathlib 源码树干净（⚫ `git status`）且编译后定义与源码一致（`#print` 双向核对）。(2) "Goldbach PRs 43/2486" 的源版本无法核验。(3) 未构建 `ChenCoprimeShiftProducts`（37,621 行）。(4) 上游证明项逐字节一致性由子代理 diff 抽查，主 Agent 未逐条复核。

### 3.11 与实验 A 的交叉（本轮最重要的综合结论）

Wave 3 §1.6 已指出 B13 硬核等价于 **Titchmarsh 型**问题，而 Drappeau 证明其幂节省**蕴含"无 Siegel 零点"**。本轮实验 B 审计的正是仓内**声称已证"无 Siegel 零点"**的模块。两条线的交点：

- **方向性**：Drappeau 的蕴含是 "Titchmarsh 幂节省 ⟹ 无 Siegel 零点"；反向（无 Siegel 零点 ⟹ Titchmarsh 幂节省）只在 **GRH** 下已知（Drappeau）。因此即使 `FrontierNoSiegelZero` 的数学内容成立，也**不**自动闭合 B13 硬核；但它会移除"任何 B13/Titchmarsh 幂节省都必须先跨过的那道墙"的一半，并使"例外零点"不再是无条件路线的隐藏前提。
- **对仓内其他路线**：`FixedModulusZeroClassSquare` 的主定理（固定模数例外零点类质量平方 `< 1`）正是中弧/劣弧谱输入的"无 Siegel 带"版本；若该模块成立，Wave 6C 的 6C-E3（条件性 Siegel 型障碍）也随之消解。**因此本审计的定级直接影响三条路线的无条件性判定**。

---

## 4. 本轮新增死路与边界（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §17）

| # | 死路 / 边界 | 精确障碍 | 等级 | 替代方向 |
|---|---|---|---|---|
| **7A-E1** | 2026 Kloosterman 分数文献群切开 B13 远乘积硬核 | **指标障碍**：相位 `e(k·n·ḡ/h)` 的指标是 `k·n`（移动留数 = 哥德巴赫数）；四篇论文的节省按 `|ϑ|A/(MN)` / `|ϑ|A²` / `A ≤ X^{1/10}` 衰减。指标预算 `|ϑ|A ≲ MN` 恰被承载全部平凡质量的顶块 `κ₀ = λ+μ−1` 饱和；2026 界只覆盖 `κ < κ₀/3`，对 `κ ≥ κ₀` 全部劣于平凡界。4,151 格扫描：任何单条 2026 定理 0 格可行；混合（+ 仓内行界 + DFI 1997）恰好复现 S2 区 1,085 格，硬核 0 格 | ⚫ 精确 | 指标稳健的双线性 Kloosterman 分数界（`|a| ≍ MN` 仍有 `n^{λ+μ−1}` 节省）；等价于 Titchmarsh 型 Kloosterman 和幂节省（Drappeau：蕴含无 Siegel 零点）或薄带模双曲线 |
| **7A-E2** | "平方自由模数"是 Kloosterman 分数界的障碍（把 Wave 6B 的能级结论迁移过来） | **不是障碍**：四篇论文的模数变量取遍整数，DRZ 把平方自由支撑称为最容易的情形（pairwise unitary support 归约）。真正障碍是指标 | ⚫ 文献核对 | — |
| **7A-E3** | Wright I 的"分母固定因子 `R`"（取 `R = q ≤ n^{1/16}`）改善 B13 | `R^{1/4}` 是纯损失，最优 `t → 0` 退化为 BC；`(1 + |ϑ|A/(MN))^{1/4}` 指标项照旧 | ⚫ 精确 | — |
| **7A-E4** | Wright II 的次二进区间节省 `X^{−2η/5}` 用于 B13 | 被 `n^{η/2}` 的分块代价抵消（最优 `η = 0`） | ⚫ 精确 | — |
| **7A-E5** | 2026 分布水平（`Q ≤ x^{207/389}N^{−468/389}`、`x^{1/2+1/66}`、`δ < 1/68`）推进 1+1 奇偶预算 | `parity_auditor.py --case huang_li_ehmu`："没有任何 P2 项分布水平能救"；`huang_li_ehmu_switching`：`θ'* = 9/10`（扫描上界）≫ `0.5321`；Track A 平衡 Type-II 带 `[x^{1/3}, x^{1/2}]` 只在顶端 `[x^{1/2−1/68}, x^{1/2}]` 被覆盖 | ⚫ 工具实跑 | 奇偶墙不是分布水平问题 |
| **7A-E6** | `Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行）作为"已证的无 Siegel 零点" | ①–④ 阶梯：① **PASS**（逐字 = 经典命题，`LFunction` 为解析延拓，全体 `q ≥ 1`、全体 `χ²=1`，无守卫）② **PASS**（树外编译 exit 0 / 186.5 s，`#print axioms` 仅标准三公理）③ **部分**（命题等价逐字核对；未跑独立 comparator）④ **未执行**（多内核）。**唯一非经典步骤**（双二次 jet 行列式 `:8189` + `Lemma3.interpolation` `:7720`）来自 OpenAI 2026-10 手稿 *Uniform exclusion of Landau–Siegel zeros*，Banks/Kerr/Green 重写均**未评审**，审计 issue #40："No human number theorist has reviewed this yet."；上游 README："It is not a proof of the theorem… has been refereed"。仓内 `gaps.json` 自登记为 `"role": "target", "challenge_only": true`，而在线 `verified-imports.json` 列同哈希为受信模块（注册表分裂） | ⚫ 源码级 + 内核 | 登记为"条件于 OpenAI 2026-10 未评审手稿的机器验证版本"；12 个传递依赖（70,832 行）+ `ChenCoprimeShiftProducts`（37,621 行）同样条件于它 |
| **7A-N1**（正面） | Kloosterman 分数预算计算器 `tools/kloosterman_fraction_budget.py` | 10 条界的精确有理指数函数 + CLI + 自检；5,250 项交叉核对一致；复现全部论文标题节省 | ⚫ | 任何 Kloosterman 分数和先算 `|ϑ|A/MN` |
| **7A-N2**（正面） | 硬核频率缺口公式 | `gap = (67/12)(λ − λ_S2(μ)) + 14893/6144 − (17/4)μ`；缺口内最优已证指数 `1.0000`（贴边）→ `1.1176`（远角） | ⚫ | 缺口宽度 ∝ 离 S2 边界的距离；先做 S2 边界附近 |
| **7A-N3**（正面） | `FrontierNoSiegelZero` 的独立编译与公理核验 | 树外编译 + `#print axioms` 14 条定理全为 `[propext, Classical.choice, Quot.sound]`；禁词 0 命中；唯一导入 `Mathlib` | ⚫ 内核 | 可直接复用 `work/audit/compile.ps1`、`axiomcheck.ps1`、`scan.py` |

---

## 5. 复现

```bash
# 实验 A（纯标准库，精确有理数；约 3 分钟）
cd D:/hajimi/research_hub/explorations/scripts
python -I wave7a_kloosterman_b13.py --svg <out>/wave7a_kloosterman_b13.svg      # [0]-[7]
python -I wave7a_b13_kernel_blocks.py                                           # 有限尺度块质量剖面
cd D:/hajimi/research_hub/tools
python -I kloosterman_fraction_budget.py --selftest
python -I kloosterman_fraction_budget.py --M 0.6 --N 0.5 --A 0.1 --theta 1
python -I kloosterman_fraction_budget.py --M 1 --N 1 --A 0 --scan-theta 0 2 17
python -I ../tools/parity_auditor.py --case huang_li_ehmu_switching            # θ'* = 9/10

# 实验 B（树外编译；需仓内已构建的 Mathlib olean；约 4 分钟）
# 见 work/audit/compile.ps1 与 axiomcheck.ps1（LEAN_PATH 以 D:/w7a 开头）
```

本轮产物：`experiments/wave7a_kloosterman_b13.out`（218 行）、`experiments/wave7a_b13_kernel_blocks.out`、
`experiments/wave7a_kloosterman_budget_selftest.out`、`experiments/wave7a_audit/`（审计原始报告与产物）、
`out/previews/wave7a_kloosterman_b13.svg`；网络材料 `work/net/`（4 篇 arXiv HTML 全文 + 文本化）。
上游克隆（**未信任数据，只读分析**）在 `work/audit/upstream/`。

---

## 6. 参考文献

1. A. Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917v1（2026-11-25）——Thm 1.1/1.2/3.10/4.1/4.7，Cor 2.6/4.8/4.9/4.10/1.3/1.4/1.5。
2. A. Dong, N. Robles, D. Zeindler, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292v3（2026-01-01，v3 2026-11-20）——Thm 1.1/3.1/3.2/3.3，Cor 1.1，Thm 1.2–1.5。
3. T. Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2（2026-04-28，v2 2026-08-07）——Thm 2.1/2.3，Cor 2.2/2.4。
4. T. Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1（2026-08-27）——Thm 2.1/2.2。
5. S. Bettin, V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018) 1234–1262 = arXiv:1502.00769——Thm 1（BC 界）。
6. W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman sums*, Invent. Math. 128 (1997)——Thm 2（DFI 界）与猜想 (2.20)。
7. I. E. Shparlinski, *Bounds of trilinear sums with Kloosterman fractions*, Arch. Math. (Basel) 117 (2021) 261–266（仅摘要，未引用其界）。
8. I. E. Shparlinski, *Modular Hyperbolas*, Japanese J. Math. 7 (2012) = arXiv:1103.2879。
9. S. Drappeau, *Sommes friables d'exponentielles et applications*（Titchmarsh 幂节省 ⟺ Siegel 零点），arXiv:1504.05549；Fouvry 1985 / BFI 1986。
10. OpenAI `openai/math` rev `3344da59991ed94f9ba711217b29c1d760badfa6`：挑战存根 `lean/ComparatorChallenges/SiegelZeros.lean`；已证体 `lean/OAI/NumberTheory/SiegelZeros/Conclusions/Theorem.lean`；预印本 `preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/build/paper.tex`。
11. J. M. Reilly, `jmreilly1113/siegel-zeros-audit` rev `24bcdd89ad7bc09b228cf8437831520632686de9`：`lean-checks/Lemma3.lean`、`README.md`、`docs/packet-v3/lemma3-scope.md`。
12. W. D. Banks, *On the OpenAI proof that Landau-Siegel zeros do not exist*, arXiv:2610.15483；B. Kerr, *A simpler proof that there are no Landau–Siegel zeros*, arXiv:2610.21099；B. Green, Hexagon 2610.00311v2。
13. 审计讨论：<https://github.com/grwtsk/openai-math/issues/40>（[AUDIT.35]）。
14. 仓内：`goldbach-work/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`（`:8957` 主定理、`:8189` jet 行列式主界、`:7720` `Lemma3.interpolation`、`:1190` `combined_logDeriv_upper`）、`FixedModulusZeroClassSquare.lean`（`:9`、`:40523`、`:40691-40702`）、`research/gaps.json:12214-12234`；`CGandGameEngineLearner/goldbach-proofs@492cd47` 的 `ChenCoprimeShiftProducts.lean`（`:4`、`:1010`）。
15. 配套报告：`WAVE3_B13_AND_CENTRAL_ES.md`（§1.4–1.6）、`WAVE6B_HECKE_FRICKE_AND_SHIFT_TOOLS.md`（§2.6、§4.3）、`WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md`（6C-E3）、`TRACK_A_PARITY_BARRIER.md`。
