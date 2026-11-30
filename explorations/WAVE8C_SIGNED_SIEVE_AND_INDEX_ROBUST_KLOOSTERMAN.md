# Wave 8C：双槽带符号标记除数筛实验台 × 指标鲁棒 Kloosterman 预算与 B13 硬核突围

> **作业**：`job_bef27ec9_att_1`（`job_m78_wave8c_index_robust_kloosterman_and_signed_sieve_tool`，MiniMax-M78 max）· 2026-11-30
> **新工具 1**：`research_hub/tools/signed_divisor_sieve_lab.py`（纯标准库，1,180 行，`--selftest` 13/13）
> **新工具 2（扩展）**：`research_hub/tools/kloosterman_fraction_budget.py`（+5 条"虚拟界"、B13 账本与全相图扫描；`--selftest` 21/21）
> **配套脚本 / 输出**：`explorations/scripts/wave8c_kloosterman_b13.py` → `experiments/wave8c_kloosterman_b13.out`、`.svg`、`_scan.json`；
> `experiments/wave8c_signed_sieve_lab.out`、`.json`、`.svg`；Lean 证书 `experiments/wave8c_signed_sieve_cert.lean`（内核 exit 0）与
> `_negative.lean`（被内核以 `is false` 拒绝）
> **死路追加**：`research_hub/explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §21

---

## 0. TL;DR

<!-- TLDR_START -->
1. **先验检索闸门（动手前）**：arXiv API 9 组查询 + MathOverflow + Tao 博客。结论：①"带符号除数筛"（signed divisor sieve）**全网无同名先例**
   （`all:"signed divisor"` / `all:"signed divisor sums"` 均 0 条），最接近的是 Tao 2014-07-09《The parity problem obstruction for the binary
   Goldbach problem with bounded error》（Liouville 权版奇偶障碍）、Mangerel 2024（Shusterman 的 Liouville 符号模式版 Goldbach，GRH 下）、
   Walker 2021（Selberg 筛权相关 + Bettin–Chandee）、Xiao–Li 2026（Selberg 筛权 + Kloosterman 符号变化）；②Goldbach 例外集 2026 新纪录：
   **Pintz–Althöfer arXiv:2610.15559（条件于"全体 Dirichlet L 函数有共同固定零点自由半平面 Re s > θ₀ < 1"）给出 `E(X) ≪ X^{7/12+ε}`**，
   **Li–Liu arXiv:2610.26756（quasi-RH，Θ < 11/12）给出 `E_±(N) ≪ N^{1/2}(log N)^{100}`**——即"均方/例外集"通道**确实**能到 `X^{1/2}`，
   但都要零点输入；无条件纪录仍是 Zhao `X^{7/10}`（arXiv:2511.05631）；③`all:"Kloosterman" AND all:"Goldbach"`、
   `all:"Kloosterman" AND all:"shifted average"`、`all:"exceptional set" AND all:"Kloosterman"` 均 **0 条**——"对 Goldbach 移位 n 平均"在文献中不存在。
2. **工具 1 发明并交付：双槽带符号标记除数筛实验台**。对象：标记 `λ_d (d ≤ R)` → 单槽权 `w(m) = Σ_{d|m} λ_d` → 双槽权
   `W(n) = Σ_{m<n} w(m)w(n−m)`。**第一性原理推导出精确拟多项式分解** `W(n) = n·A(n) − E(n)`，其中
   `A(n) = Σ_{(d,e)|n} λ_dλ_e/[d,e]`（符号版奇异级数）、`E(n) = Σ_{(d,e)|n} λ_dλ_e·ρ_{d,e}(n)/[d,e]`（`ρ` 是两个同余条件的格点余项，
   只依赖 `n mod [d,e]`，取值在 `(−l, l]`）。`A`、`E` 都以 `lcm(1..R)` 为周期；引擎用整数缩放 `L = lcm(1..R)` 做**精确**计算
   （`L·W = n·Aint − Eint`），自检 13/13（含与暴力卷积逐点比对、周期性与 M1′ 重建）。
3. **奇偶价格（Ω=2 带）**：切换筛预算需要 `σ₂ ≤ σ₂* = 0.0246`（Wave 3 修正模型 0.0165）。实测标记在平衡带 `p,q ∈ [√R, R]` 上的价格：
   GPY-1（`λ_d = μ(d)⌊S log(R/d)⌋`）`0.495 → 0.668`（R = 8 → 64，带符号值 `0.417 → 0.641`）、GPY-2 `0.765 → 0.906`、
   纯 Möbius 标记 `1.000`（**带符号 −1**）、Liouville 标记 `1.000`（带符号 −1）、无符号孪生 `abs1` `1.61 → 1.37`。
   **没有任何标记把 Ω=2 价格压到 1 以下**：距 `σ₂*` 差 **27×–81×**。`parity_auditor.py` 实跑：价格 0.668 时余额
   `−0.1495 < 0`（NO-GO）；把纯 Möbius 标记的**负**价格 `−1` 喂进只跟踪 Ω ≤ 2 的截断 FSS 模型会得到 `+0.2380`（FEASIBLE）——
   **这是一个陷阱**：同一标记给 Ω=3 的价格是 `−2`，(3,3) 对以 `+4` 进入（[1c] 实测），负的 Ω=2 价格不可用。
4. **L²/L∞ 分岔（核心定量结论）**。带符号标记的双槽余项 `E` 在均方上**低于非相干对角模型**：`ρ₂ = mean E² / 对角模型`，
   GPY-1 `0.040–0.087`、GPY-2 `0.023–0.062`、Möbius `0.25–0.45`、Liouville `0.18–0.40`，而无符号孪生 `abs1` 为 `17 → 305`、`abs2` `6.5 → 90`
   （符号带来的绝对 L² 增益 `ρ₂^{abs}/ρ₂^{gpy1} = 432 → 3,509`）。但**相对余项** `rms E / mean A` 在 R = 64 时两者已相等
   （GPY-1 `7.15` vs abs1 `7.14`）——**符号买的是"主项大小正确"（`A ≈ S²`，无符号孪生 `A ≈ S²(log R)⁴/4`）与 `ρ₂ < 1`，不是相对 L² 指数**。
   `L∞/L²` 比 `1.2–3.9` 随 R 增长。Chebyshev 型 L² 界 `Σ E²/(nA)²` 给出带符号权的"例外集" `≲ ρ₂R²/(A²X) = X^{2θ−1}`（R = X^θ），
   在 θ = 1/2 处**恰好越过 `X^{1/2}` 筛阶**——但它认证的是**权** `W(n) > 0`，不是素数：
   GPY-1 的双槽主项里素数–素数对只占 `12.9%`（R = 16，实测 [1c]），单槽素数份额 `22%–45%`（≈ 1.3θ²，[1b]）。
5. **M1′ 奇偶对抗序列移植进双槽实验台**。把标记在 `n` 的 Goldbach 素数 `p ∈ (D, R]` 上翻号（`λ*_p = −λ_p`）：
   `|λ*| = |λ|`、`Σλ_d²` **精确不变**；单槽 ℓ² 能量比 `1.020 / 1.053 / 1.126`（R = 32/32/64）；Wave 4A 不变量
   `R_GRH 0.162 → 0.446`、`R_I 0.034 → 0.157`（同量级）；但双槽权逐点过冲：GPY-1 `max (W*−W)/W = 2.355`（R = 32）与 `1.042`（R = 64），
   Möbius 标记 `160 / 982`。**均方侧被 Goldbach 密度 `~1/log n` 压低**：逐点/L² 比 `4.82`（n ~ 1.2×10⁴）→ `5.62`（n ~ 4.9×10⁴），
   与 `log n` 预测 `5.54` 吻合。**结论：L² + Type-I/II + GRH 级不变量决定不了逐点值；M1′ 在均方里近乎隐形、在逐点上致命。**
6. **第五套 Lean `decide` 证书原型（仅原型）**：`wave8c_signed_sieve_cert.lean`（零 Mathlib / 零 sorry / 零 native_decide，标记 `λ_d = μ(d)`、R = 8、
   `n ≤ 48`）含 4 条定理：T1 精确分解 `L·W(n) = n·Aint(n) − Eint(n)`（∀ 1 ≤ n ≤ 48）；T2 `∃ n, W(n) < 0`（W(22) = −1）；
   T3 奇偶价格 `w 10 = −1, w 22 = 0, w 11 = 1`；T4 M1′ 过冲 `W(22) = −1 → W*(22) = 19`。**Lean 4.36.0 内核 exit 0（12.7 s）**；
   负向测试"带符号双槽权逐点非负"被内核以 `is false` 拒绝（exit 1）。Python 侧独立自检 OK。
7. **工具 2 / B13 硬核：两条路线全部阴性，0 格**。把 2026 Kloosterman 分数界的"指标饱和 `|ϑ|A ≍ MN`"当作靶心，定量检验：
   **(A) 对 Goldbach 移位 n 平均**（大谱，**对绝对值系数严格成立**）：频率 `ξ = k·ḡ/h` 分母 ≤ H，最小间距 ≥ H⁻²，
   `Σ_{n∈[X,2X]}|S(n)|² ≪ (X + H²)Σ|c|²` ⟹ `t = max(1/2, μ)`；交叉块 `κ₀` 处块指数恰为 `μ + 1/2`（μ ≤ 1/2 时**恰好 1**）。
   4,151 远区格 / 3,066 硬核格：**开 0 格**（最好硬核指数 1.0000，中位 1.0384，最差 1.0781）；L² 目标（块 < 1/2）**0 格**。
   且对角项 `n = n′` 贡献 `X·Σ|c|²`：**对 n 平均永远赢不过单点 ℓ² 界**；要再省必须在非对角项里用 `μ(b), Λ(q)` 的符号，
   那就是指标变成 `(n−n′)k` 的**同一个**双线性 Kloosterman 分数问题。
   **(B) Type-I² 大谱解耦模数**：即便假设最强的"模数大谱" `Σ_{h≤H}|Σ_{m≤M} c_m e(a m̄/h)|² ≪ (H+M)H^εΣ|c_m|²`（文献中不存在），
   交叉块仍是 `n^{1/2 + (μ + max(λ,μ))/2} > n`：**0 格**。**(C) q-剥离**（`h = bq`，`q ≤ n^{1/16}`，对 q 取 Cauchy–Schwarz）：
   代价 `n^{1/16}` 且指标/长度比在 `κ₀` 变成 `n^{1/16} > 1`：**0 格**。**(E) 模 h 完备化 + Weil**：要求 `h ≤ G^{1/2}`（`μ < λ/2`），
   硬核内 `μ − 1/16 ≥ 0.4336 > 0.3327 ≥ λ/2`，**全域出界**。结构原因：CRT 相位 `e(a·ḡ_b·B̄_q/b)` 通过 `B̄_q = b^{-1} mod q`
   把 q 带进 `s_0(q) = (q·q̄_b − 1)/b`，**剥离后的 q-和本身是模 b、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和——指标原样保留**。
8. **例外集指数：无条件零改善**。若 B13 块界为 `n^{b(κ)}`，则 `#{n ≤ X : |S_κ(n)| > n} ≤ X^{2b−1}`。硬核内 `2b−1` 区间：
   A `[1.0000, 1.1562]`、B/C `[1.0001, 1.2376]`（均劣于平凡 1）；Titchmarsh 猜想 `[0.5030, 0.9089]`；**即便 DFI 猜想也只有 `[0.5333, 0.6654]`**——
   L²-B13 单独**也**打不破圆法 `X^{1/2}` 屏障。
9. **正面副产品（可检验的新目标）**：①**指标鲁棒的 Titchmarsh 型幂节省（D）会打开全部 3,066 格**（交叉块 `n^{λ+μ/2}`，硬核内最大 0.9544 < 1），
   这与 Wave 7A §2.7 完全一致，并再次确认 Drappeau 链（"无条件幂节省 ⟹ 改进对 Siegel 零点"）；②**反事实 Type-I 分布水平**：
   若左步长权 `w_g = μ_{>U}*1`（`U = n^{1/16}`）的 Type-I 分布水平从 1/2 提到 **`θ_I ≥ 0.6536`**，则行界在剥离 `q` 后
   （`2λ + 3μ < 1361/512 + 3/16 = 2.8457`）打开 **1,812 / 3,066 = 59.1%** 的硬核格（185 格因 `θ_I > 1` 连表述都不成立）——
   这是一个**不依赖 Kloosterman 分数**的具体目标；③工具 1 的精确拟多项式引擎 + Lean `decide` 证书把"带符号筛权"从概念变成可核验对象。
<!-- TLDR_END -->

---

## 1. 先验检索闸门（本轮，动手前完成）

| # | 检索（arXiv API / 网页） | 结论 | 对本轮的影响 |
|---|---|---|---|
| S1 | `all:"signed divisor"`、`all:"signed divisor sums"` | **0 条 / 0 条** | "带符号除数筛"无同名先例；工具 1 是新对象而非重复造轮子 |
| S2 | `all:"divisor sums" AND all:"signed"`（3 条） | Xiao–Li 2609.24248/2609.24255（Selberg 筛权 + Kloosterman 符号变化，平方自由模数 ≤ 4 素因子）、Merca 2610.05020（分拆）、Chattopadhyaya | "signed" 在筛权文献里指 Kloosterman 和的符号变化，与本轮"带符号标记"不同物 |
| S3 | `all:"Goldbach" AND all:"signed"`（5 条） | **Tian 2611.29521**（随机乘法函数四符号模式，`O(N^{1/2+ε})` 几乎必然）、**Tian–Chen 2611.10499**（酉 Möbius `g = (−1)^{ω}` 的 Goldbach 型问题：每个符号模式 `≥ N/(128 log³N)` 次）、Mangerel 2412.17199（Shusterman 问题，GRH）、Krishnamoorthy 2608.13266、Bradley 0707.4486 | 符号版"Goldbach 型"问题的已知最优是**计数型**（符号模式出现次数），不是筛权；本轮的双槽权是新变体 |
| S4 | `all:"Goldbach" AND all:"exceptional set"`（16 条） | **Pintz–Althöfer 2610.15559**（2026-10-11）：`E(X) ≪ X^{7/12+ε}`，条件"全体 Dirichlet L 有共同固定零点自由半平面 `Re s > θ₀ < 1`"（称由 OpenAI 数学发布的"一致 7/8 定理"提供）；`Re ρ ≤ θ` 时 `g(θ) = θ(5−4θ)/(2(2−θ))`。**Li–Liu 2610.26756**：quasi-RH（Θ < 11/12）下 `E_±(N) ≪ N^{1/2}(log N)^{100}`（劣弧四次矩）。**Zhao 2511.05631**：`X^{7/10}`（无条件纪录）。Bhowmik–Grimmelt 2607.27282（综述 + 显式主弧）、Perelli–Pintz 2610.29470（平方数中 `X^{19/24}`）、Althöfer–Chen–Perelli 2611.09386 | **"例外集均方能到 `X^{1/2}`"有文献支撑，但全部要零点输入**；`7/12` 的前提（固定半平面）比 NSZ（`1 − c/log q`）更强，且依赖未评审的 OpenAI 声明 → 记为 🟡，写入死路档案的"观察项" |
| S5 | `all:"parity problem" AND all:"sieve"`（8 条） | **Lü–Wang–Wu 2610.20242**（2026-10-14，自述**证明** Hardy–Littlewood–Chowla 猜想 `Σ_{p≤x} μ(p+2) = o(π(x))`，并给出 `μ(p+2) = ±1` 各占 1/2 密度）、Polymath 1407.4897、Friedlander–Iwaniec math/9811186、Helfgott math/0305435 | 若成立，直接触及白皮书 §4.2 的"单侧 Möbius–Λ 相关"瓶颈；**未经评审，本轮不采信**，仅登记为高价值待核验项 |
| S6 | `all:"signed" AND all:"Selberg sieve"`（5 条）、`all:"sieve weights" AND all:"correlation"`（2 条） | Xiao–Li 2609.24248（`Y^{1/5} ≤ R ≤ Y^{1/3}` 的移位除数和渐近，误差 `O(Y/log²Y)`，用固定零点自由半平面）、**Walker 2101.04418**（Selberg 筛权相关 + Bettin–Chandee 三线性 Kloosterman 分数） | 筛权的**移位相关**正是本轮双槽余项的对象；Walker 的输入是 BC 型界 → 同样受指标限制 |
| S7 | `all:"Kloosterman fractions"`（21 条） | 2026 四篇（Pascadi 2611.34917、DRZ 2601.00292、Wright 2604.25177/2608.27732）+ BC 1502.00769 + Shparlinski 1504.03192 + Irving 1301.6372（**素数模数上的 Kloosterman 和平均界**）等 | 与 Wave 7A 一致；**无任何"大指标"或"对移位平均"的结果** |
| S8 | `all:"Kloosterman" AND all:"Goldbach"`、`all:"Kloosterman" AND all:"shifted average"`、`all:"exceptional set" AND all:"Kloosterman"` | **0 / 0 / 0** | 路线 A 在文献中不存在；本轮是其首次定量评估 |
| S9 | `all:"Kloosterman sums" AND all:"large sieve" AND all:"bilinear"`（4 条） | **Blomer–Pascadi 2607.24311**（二次特征 → 全模数双线性，`c^{-1/32}`）、**Pascadi 2511.08445**（非阿贝尔放大，模数 `c`、长度 `√c`，除近素数外全部非平凡）、Blomer–Buttcane 1512.01152、Young 1505.02150 | "模数大谱/放大"方向的最新结果仍以**长度 ≍ √模数**为临界区；B13 的模数 `h ≪ G`（长度 ≫ 模数）不在其强区，且指标 `kn ≍ gh` 仍不受控 → 路线 B 的假设界在文献中不存在 |
| S10 | MathOverflow `signed selberg sieve parity goldbach` | 0 结果 | — |
| S11 | Tao 博客检索 `parity problem sieve` | 《Open question: The parity problem in sieve theory》(2007-06-05)、**《The parity problem obstruction for the binary Goldbach problem with bounded error》(2014-07-09)**、《A general parity problem obstruction》(2014-11-21)、《Notes on the Bombieri asymptotic sieve》(2016-07-17)、Polymath8b | 2014-07-09 帖是本轮"逐点 vs 有界误差"分岔的先验基准：**线性筛论证若能证有界误差 Goldbach，就能证 Liouville 加权版（假）**；本轮 M1′ 是其"带符号标记"版本 |

**排雷结论**：(i) 工具 1 的对象在文献中无同名物，但"带符号权 + 逐点奇偶障碍"的思想先验是 Tao 2014 / M1′（Wave 4A），本轮的新增是**双槽精确拟多项式分解 + L²/L∞ 定量分岔 + Lean 证书**；
(ii) 例外集 `X^{1/2}` 在 2026 文献里只在零点假设下可达（Li–Liu），无条件仍是 `7/10`——所以"带符号筛权突破 `X^{1/2}`"若要无条件成立，必须绕开圆法四次矩，这是本轮要量化的；
(iii) Kloosterman 侧无"移位平均 / 大指标"先例，两条路线都是首次评估。

---

## 2. 工具 1：`signed_divisor_sieve_lab.py` —— 双槽带符号标记除数筛实验台

### 2.1 对象与第一性原理推导（⚫ 精确）

标记 `λ_d`（`d ≤ R`，整数）⟹ 单槽权 `w(m) = Σ_{d|m, d≤R} λ_d` ⟹ 双槽权 `W(n) = Σ_{1≤m<n} w(m)w(n−m)`。展开：

```
W(n) = Σ_{d,e ≤ R} λ_d λ_e · C_{d,e}(n),   C_{d,e}(n) = #{1 ≤ m < n : d | m, e | n − m}.
```

设 `l = [d,e]`、`g = (d,e)`、`d' = d/g`、`e' = e/g`。`C_{d,e}(n) = 0`（`g ∤ n`）；否则解为 `m ≡ m_0 (l)`，
`m_0 = d·u_0 mod l`，`u_0 = (n/g mod e')·(d')^{-1} mod e'`，于是

```
C_{d,e}(n) = (n − ρ_{d,e}(n mod l)) / l,   ρ = s (m_0 = 0, s ≥ 1 或 s ≤ m_0)，ρ = s − l (s > m_0)，ρ = l (m_0 = s = 0)，
```

（`ρ ∈ (−l, l]`，`ρ ≡ n (mod l)`；`m = 0` 被排除这一条正是 `m_0 = s = 0` 的例外）。因此

> **命题 8C.1（精确拟多项式分解）** 对任意有限支撑标记 `λ` 与任意 `n ≥ 1`：
> `W(n) = n·A(n) − E(n)`，`A(n) = Σ_{(d,e): g|n} λ_dλ_e/l`，`E(n) = Σ_{(d,e): g|n} λ_dλ_e·ρ_{d,e}(n)/l`；
> `A`、`E` 均以 `lcm(1..R)` 为周期，且 `|E(n)| ≤ Σ|λ_dλ_e| = ‖λ‖₁²`。

引擎用整数缩放 `L = lcm(1..R)`：`L·W(n) = n·Aint(n) − Eint(n)`，全部为整数；`Aint/Eint` 由"每个 `(d,e)` 对一个长度 `l` 的周期模式"
按窗口拼接（`map(add, …)`）得到，复杂度 `O(#pairs × 窗口长度)`。**自检 13/13**：Liouville = `(−1)^Ω`、Möbius 反演、
`ρ` 表与暴力计数（`R = 4, 6`）、恒等式（3 个标记 × `R = 5, 8`，`n ≤ 160`）、周期性（`R = 6`）、M1′ 重建、`W(22) < 0 < W*(22)`、价格 sanity。

标记族：`mobius`（`μ(d)`）、`gpy1`/`gpy2`（`μ(d)·⌊S log(R/d)⌋^k`，`S = 2^{10}`）、`abs1`/`abs2`（无符号孪生）、`liouville`（`Σ_{r²|d} μ(d/r²)`）。

### 2.2 奇偶价格：没有任何标记把 Ω=2 价格压到 1 以下（⚫ + 审计仪实跑）

| 标记 | R=8 | R=16 | R=32 | R=64 | 带符号均值（R=64） |
|---|---:|---:|---:|---:|---:|
| gpy1 平衡带 ℓ² 价格 | 0.4950 | 0.5762 | 0.6154 | **0.6684** | +0.6411 |
| gpy2 | 0.7646 | 0.8621 | 0.8614 | 0.9057 | +0.9020 |
| mobius | 1.0000 | 1.0000 | 1.0000 | 1.0000 | **−1.0000** |
| liouville | 1.0000 | 1.0000 | 1.0000 | 1.0000 | **−1.0000** |
| abs1（无符号孪生） | 1.6060 | 1.4786 | 1.4512 | 1.3720 | +1.3589 |
| 非平衡带 `p ≤ R < q`：mobius / liouville | 0 | 0 | 0 | 0 | 0（**Ω=2 被精确消去**） |

- 需要的预算：`σ₂* = 357500000/14515587609 = 0.0246287`（K2；Wave 3 修正模型 0.0165）。最好的标记价格 0.668 → **差 27.1×**；
  Selberg 地板 2 → 81.2×。
- **纯 Möbius / Liouville 标记把非平衡半素数精确置 0，却给平衡半素数 `−1`、给 Ω=3 的 `−2`**：负价格不是免费的。
- `parity_auditor.py --case visio_vanitas_k2` 实跑（工具内钩子）：`σ₂ = 0.668`（`227819/340884`）时余额
  `−1555960471268437/10406087500000000 = −0.149524` → **NO-GO**；`σ₂ = 1`（完美 Type-II）余额 `−0.226529` → NO-GO；
  **陷阱**：`σ₂ = −1` 余额 `+0.237969` → "FEASIBLE"，这是只跟踪 Ω ≤ 2 的截断模型的假象（见 [1c]）。

### 2.3 双槽类型分解：主项的 87% 是合数（⚫）

`[1c]`（R = 16，283 个偶数 `n ∈ [8192, 16384]`，`W(n)` 按 `(Ω(m), Ω(n−m))` 分解，占 `mean W` 的百分比）：

| 标记 | (1,1) | (1,2) | (2,2) | (1,3) | (2,3) | (3,3) | 其余 |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpy1 | **12.9%** | 32.2% | 19.7% | 11.6% | 14.5% | 2.8% | 6.3% |
| mobius | 93.6% | 114.9% | 31.9% | **−58.1%** | −36.5% | +10.5% | −56.3% |

`[1b]`（单槽均值按 Ω 类，`N = 32768`）：gpy1 的 `mean w = 1018 → 1024 = S·1`（`Σλ_d/d = 1`），
素数份额 `22.4% → 44.5%`（R = 8 → 64），对应双槽主项的素数–素数份额 `(素数份额)² = 0.050 → 0.198 ≈ 1.3θ²`。
**在 1+1 所需的筛阶 θ = 1/2 处，这个份额是 25%：即使 `W(n) > 0`，其中 3/4 的质量来自合数。**

### 2.4 L²/L∞ 分岔（⚫ 精确整数统计）

`ρ₂ = mean E² / (非相干对角模型)`，对角模型 `Σ_{d,e} (λ_dλ_e/l)²·mean ρ²` 是"各对互不相干"时的期望。

| 标记 | R=8 | R=16 | R=32 | R=64 | `L∞/L²`（R=64） | 相对余项 `rms E / mean A`（R=64） |
|---|---:|---:|---:|---:|---:|---:|
| gpy1 | 0.0396 | 0.0708 | 0.0859 | **0.0870** | 3.43 | 7.15 |
| gpy2 | 0.0227 | 0.0257 | 0.0476 | 0.0619 | 2.75 | 1.73 |
| mobius | 0.2470 | 0.2643 | 0.3495 | 0.4457 | 3.65 | 12,641（无主项） |
| liouville | 0.1769 | 0.2368 | 0.3976 | 0.3512 | 3.74 | 907 |
| abs1 | 17.11 | 49.06 | 127.87 | **305.28** | 2.61 | 7.14 |
| abs2 | 6.52 | 16.23 | 38.75 | 89.67 | 1.97 | 3.94 |

- **符号把 `ρ₂` 压到 1 以下**（交叉项系统性负相关），绝对 L² 增益 `ρ₂^{abs1}/ρ₂^{gpy1} = 432 → 3,509`；
- **但相对余项在 R = 64 已与无符号孪生相等**（7.15 vs 7.14）：符号不是相对 L² 指数的杠杆；
- `L∞/L²` 随 R 单调增长（1.2 → 3.9）：均方压低不改善逐点。

### 2.5 带符号权的"例外集"与 `X^{1/2}` 筛阶（⚫）

Chebyshev：`#{n ≤ X : W(n) ≤ 0} ≤ Σ E(n)²/(nA(n))² ≍ ρ₂·R²/(A²X) = X^{2θ−1}`（`R = X^θ`）。实测（`cheb` 列）：

| 标记 | X=4096, R=8 (θ=0.250) | X=16384, R=32 (θ=0.357) | X=32768, R=64 (θ=0.400) |
|---|---:|---:|---:|
| gpy1 | 1.05×10⁻⁴ | 6.40×10⁻⁴ | 9.96×10⁻⁴ |
| abs1 | 5.36×10⁻⁴ | 6.16×10⁻⁴ | 7.21×10⁻⁴ |
| mobius | 6.63×10⁻³ | 4.84 | 109 |

- gpy1/gpy2/abs 的实际 `exc = 0`（主项压过余项）；**möbius 标记 46%–69% 的 n 上 `W(n) ≤ 0`**（无主项，`A → 0`）。
- **读法**：均方通道在 `θ = 1/2`（1+1 需要的筛阶）给出 `X^{0}`——即"带符号权在均方意义下可以越过 `X^{1/2}` 筛阶"；
  但这只认证 `W(n) > 0`，而 `W` 的主项 3/4 是合数（§2.3），Ω=2 价格 Θ(1)（§2.2）。**L² 小 ≠ 1+1。**

### 2.6 M1′ 奇偶对抗序列（⚫ 实跑）

| 设置 | `mean(W*−W)/mean W` | `rms/mean W` | `max (W*−W)/W` | 逐点/L² | 单槽 ℓ² 能量比 | `R_GRH` | `R_I` |
|---|---:|---:|---:|---:|---:|---|---|
| gpy1, R=32, n∈[8192,16384], D=4 | 0.489 | 0.736 | **2.355** | 4.82 | 1.020 | 0.162→0.446 | 0.034→0.157 |
| gpy1, R=32, n∈[32768,65536], D=4 | 0.419 | 0.661 | 2.354 | **5.62** | 1.053 | 0.162→0.461 | 0.034→0.160 |
| gpy1, R=64, n∈[32768,65536], D=8 | 0.250 | 0.343 | 1.042 | 4.17 | 1.126 | 0.162→0.246 | 0.034→0.061 |
| mobius, R=32, n∈[8192,16384], D=4 | 4.150 | 8.721 | **160.0** | 38.6 | 0.994 | 0.162→0.446 | 0.034→0.157 |

- `|λ*| = |λ|`、`Σλ_d²` 精确不变；`|F_n|` 均值 1.66–2.59（候选素数 9 / 14 个）；
- 逐点/L² 比随 n 增长：`4.82 → 5.62`，`log n` 预测 `4.82 × log(4.9×10⁴)/log(1.2×10⁴) = 5.54` ✓；
- 解释：均方侧每个候选素数 `p` 被 `n − p` 为素数的密度 `~2𝔖(n)/log n` 压低；逐点侧是 `F_n` 上的完整求和。
  **M1′ 在均方里近乎隐形，在逐点上把 `W` 抬到 `2×`（gpy1）乃至 `160×`（无主项的 Möbius 标记）。**

### 2.7 第五套 Lean `decide` 证书原型（⚫ 内核通过）

`experiments/wave8c_signed_sieve_cert.lean`（零 Mathlib，`set_option maxRecDepth 400000`，标记 `λ_d = μ(d)`，R = 8，L = 840）：

| 定理 | 内容 | 结果 |
|---|---|---|
| `two_slot_identity` | `L·W(k+1) = (k+1)·Aint(k+1) − Eint(k+1)`，∀ k < 48 | `by decide` ✓ |
| `signed_weight_negative` | `∃ n ≤ 48, W(n) < 0`（W(22) = −1） | ✓ |
| `parity_price` | `w 10 = −1`（平衡半素数 2·5）、`w 22 = 0`（非平衡 2·11）、`w 11 = 1`（素数） | ✓ |
| `m1prime_overshoot` | 翻号 `F = {3,5}`（n = 22 的 Goldbach 素数）：`W 22 = −1`、`WStar 22 = 19` | ✓ |

**Lean 4.36.0 内核 exit 0，12.7 s**；负向测试 `signed_weight_nonneg`（"带符号双槽权逐点非负"）被内核以
`Tactic decide proved that the proposition … is false` 拒绝（exit 1）。Python 侧独立自检（暴力卷积重算四条）OK。
踩坑记录：①`ρ` 表的 `m_0 = 0` 分支在 Lean/Python 两处都曾写错（`s − l` 误代 `s`），由"与暴力计数逐点比对"抓出；
②`n = 0` 不在恒等式定义域内（`W(0) = 0` 但 `Eint(0) ≠ 0`），定理改用 `k + 1`；③`decide` 需要 `maxRecDepth`。

### 2.8 工具 1 的结论：为何"均方能过 `X^{1/2}`"而"逐点 1+1 仍被奇偶墙挡住"

1. 带符号标记的**主项**是 Goldbach 主项（`Σλ_d/d = 1` ⟹ `A ≈ 1`，相对 `S²`），无符号孪生做不到（`A ≈ (log R)⁴/4`）；
2. 带符号标记的**余项均方**低于非相干对角模型（`ρ₂ < 1`），Chebyshev 给出 `X^{2θ−1}` 的"权例外集"，
   在 θ = 1/2 处越过 `X^{1/2}` 筛阶——**这是均方通道的真实优势**；
3. 但 ①主项的 3/4 是合数（§2.3）；②Ω=2 价格 Θ(1)，距 `σ₂*` 27×–81×（§2.2）；③M1′ 证明"均方 + Type-I/II + GRH 级不变量"
   决定不了逐点值（§2.6）。**三者合起来就是奇偶墙：均方小只保证"权正"，不保证"素数在场"。**

---

## 3. 工具 2：指标鲁棒 Kloosterman 预算与 B13 硬核（两条路线均阴性）

### 3.1 账本扩展（`kloosterman_fraction_budget.py`，+5 条虚拟界 + `--b13` / `--b13-point`）

设 B13 块 `S_κ(n) = Σ_{k~n^κ} c_k Σ_{g~n^λ} w_g Σ_{h~n^μ} λ_h e(n·k·ḡ/h)`；块指数 `b(κ) = (λ+μ)/2 + ‖ν‖指数 + t`，
`‖ν‖` 指数 `= min(κ/2 + 1 − λ − μ, −κ/2)`，交叉 `κ₀ = λ + μ − 1`（`k ~ h'g/n`，指标 `n·k = gh` 即 `|ϑ|A = MN`）。
逐点目标 `b < 1`；**均方目标 `b < 1/2`**（`Σ_{n≤X}|S_κ|² ≤ X^{1+2b}`）。

| 虚拟界 | 假设 | 指数 `t` | 交叉块 `b(κ₀)` |
|---|---|---|---|
| **A** 移位平均大谱 | **严格**（绝对值系数；gcd 条件按剩余类固定，代价 `n^{1/128+ε}`） | `max(1/2, μ)` | `μ + 1/2` |
| **B** 模数大谱 | 假设（文献无） | `(μ + max(λ,μ))/2` | `1/2 + (μ + max(λ,μ))/2` |
| **C** q-剥离（Cauchy–Schwarz over q） | 2026 界 + `n^{1/16}` | `1/16 + min₂₀₂₆(1, κ, λ, μ − 1/16)` | `> 1` |
| **D** Titchmarsh 型指标鲁棒 | 猜想 | `(κ+λ+μ)/2 − μ/2` | `λ + μ/2` |
| **E** 模 h 完备化 + Weil | 需 `μ < λ/2`（Type-I 分布水平） | `(λ+μ)/2 − 1/16` | 硬核内**全域出界** |

自检（`--selftest` 21/21，0 MISMATCH）：A 的交叉块恒等于 `μ + 1/2`、B 恒等于 `1/2 + (μ + max(λ,μ))/2`、D 恒等于 `λ + μ/2`、E 出界、C = `t_q + min₂₀₂₆(N′)`。

### 3.2 全相图扫描（96 × 64；κ 网格 **加入交叉点 κ₀**）

回归：远区 4,151 格、硬核 3,066 格、混合 `row+DFI+2026` 1,085 格 / 硬核 0 格、DFI 猜想 4,151 / 3,066——与 Wave 7A 逐位一致
（Wave 7A 的 κ 网格不含 κ₀，对 A 这类"帐篷形"界会漏峰；本轮修正后 A 的"点态"计数从 140 降为 0）。

| 方案 | 远区 `<1` | 远区 `<1/2` | 硬核 `<1` | 硬核 `<1/2` | 硬核最好 `b` | 中位 | 最差 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 平凡 ℓ² | 0 | 0 | 0 | 0 | 1.0406 | 1.1356 | 1.2435 |
| 仓内 Weil 行界 | 1,085 | 0 | 0 | 0 | 1.0000 | 1.0596 | 1.1526 |
| row + 2026 | 1,085 | 0 | 0 | 0 | 1.0000 | 1.0596 | 1.1526 |
| **row + DFI + 2026（基线）** | 1,085 | 0 | **0** | 0 | 1.0000 | 1.0559 | 1.1188 |
| **A 移位平均大谱（严格）** | 1,085 | 0 | **0** | 0 | 1.0000 | 1.0384 | 1.0781 |
| **B 模数大谱（假设）** | 1,085 | 0 | **0** | 0 | 1.0000 | 1.0559 | 1.1188 |
| **C q-剥离** | 1,085 | 0 | **0** | 0 | 1.0000 | 1.0559 | 1.1188 |
| **E 完备化 + Weil** | 0 | 0 | 0 | 0 | —（出界） | — | — |
| D Titchmarsh 猜想 | 4,151 | 0 | **3,066** | 0 | 0.7515 | 0.8631 | 0.9544 |
| + DFI 猜想 | 4,151 | 0 | 3,066 | 0 | 0.7666 | 0.7946 | 0.8327 |
| 反事实：行界 `μ → μ − 1/16` | 2,897 | 0 | **1,812** | 0 | 0.9297 | 0.9893 | 1.0823 |

代表点 P1 `(λ, μ) = (0.6, 0.5)`（κ₀ = 0.1）：`b(κ₀)` 为 A `1.0000`、B `1.0500`、C `1.1362`、D `0.8500`、conj `0.8000`、行界 `1.0157`。

### 3.3 为什么两条路线都失败：指标是不变量（⚫ 推导）

**路线 A（对 n 平均）**。`Σ_{n∈[X,2X]}|S(n)|² = Σ_{ξ,ξ′} c_ξ c̄_{ξ′} T(ξ − ξ′)`，`T(η) = Σ_n e(nη) ≪ min(X, ‖η‖⁻¹)`。
频率 `ξ = k·ḡ/h` 的分母 ≤ H ⟹ 最小间距 ≥ H⁻² ⟹ 大谱常数 `X + H² = n + n^{2μ}`，`t = max(1/2, μ)`。
**对角项 `n = n′` 贡献 `X·Σ|c|²`——对 n 平均永远赢不过单点 ℓ² 界**；要再省必须在非对角项里用 `μ(b), Λ(q)` 的符号，
而那是指标换成 `(n − n′)k` 的**同一个**双线性 Kloosterman 分数问题（`|n − n′| ≍ n`，指标预算不变）。
硬核内 `H²/X = n^{2μ−1} ≥ n^{0}`：大谱常数被模数饱和，**均方界比逐点平凡界还差**（A 的 `2b−1 ≥ 1`）。

**路线 B/C（模数解耦）**。`h = bq`，`q ≤ U = n^{1/16}`；左步长权 `w_g = (μ_{>U}*1)(g)`，`g = d·m`，`d ∈ (U, n^{1/4}]`。
(i) q-部分可完备化（`G ≫ q`）且 BV 可达（`q ≤ n^{1/16} ≤ G^{1/2}`），但 CRT 相位 `e(a·ḡ_b·B̄_q/b)` 通过
`B̄_q = b^{-1} mod q` 把 q 带进 `s_0(q) = (q·q̄_b − 1)/b`（推导：`B̄_q = (1 + qj)/b`，`j ≡ −q̄_b (mod b)`，`qj = −1 − b·s_0`）——
**剥离后的 q-和本身是模 b、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和，指标原样保留**（`≥ n^{1+κ}`）；
(ii) 余因子 `b ~ n^{μ−1/16}` 在整个硬核超出 Type-I 范围：`μ − 1/16 ≥ 127/256 − 1/16 = 0.4336 > 0.3327 = (511/768)/2 ≥ λ/2`。
于是 mod b 完备化与 BV 都不可用；对 q 取 Cauchy–Schwarz 代价 `n^{1/16}` 且指标/长度比在 κ₀ 变成 `n^{1/16} > 1`。
**即便假设最强的模数大谱（B），交叉块仍是 `n^{1/2 + (μ + max(λ,μ))/2} > n`。**

### 3.4 例外集指数：无条件零改善（⚫）

`#{n ≤ X : |S_κ(n)| > n} ≤ X^{2b−1}`。硬核内 `2b − 1` 区间：A `[+1.0000, +1.1562]`、B/C `[+1.0001, +1.2376]`、
基线 `[+1.0001, +1.2376]`（全部劣于平凡 1）；D `[+0.5030, +0.9089]`；**DFI 猜想 `[+0.5333, +0.6654]`**。
**即使 DFI 猜想成立，L²-B13 单独也打不破圆法 `X^{1/2}` 屏障**——因为 B13 的块界 `b ≥ max(λ,μ)/2 + 1/2`，
`2b − 1 ≥ max(λ,μ) > 1/2`。例外集的 `X^{1/2}` 需要的是**圆法四次矩**（Li–Liu 2610.26756 的 quasi-RH 输入），不是 B13 的 L²。

### 3.5 正面副产品：两个可检验的新目标

1. **指标鲁棒的 Titchmarsh 型幂节省（D）打开全部 3,066 格**（硬核内 `b ≤ 0.9544`）。这与 Wave 7A §2.7 一致，
   并把 B13 硬核与 Drappeau 链（"无条件幂节省 ⟹ 改进对 Siegel 零点"）、Wave 7A/8A 的 `FrontierNoSiegelZero` 审计连在一条线上。
   注意方向：NSZ（`1 − c/log q`）**不**给出 Titchmarsh 幂节省（反向蕴含仅 GRH 已知，Wave 8A 死路 8A-E7）。
2. **反事实 Type-I 分布水平**：若 `w_g = μ_{>U}*1` 的 Type-I 分布水平由 1/2 提到 `θ_I ≥ 0.6536`，则行界在剥离 q 后
   （区域 `2λ + 3μ < 1361/512 + 3/16 = 2.845703`）打开 **1,812 / 3,066 = 59.1%** 硬核格；
   所需 `θ_I = (μ − 1/16)/λ` 的分布：最小 0.6536、中位 0.8737、最大 1.1150（185 格 `θ_I > 1`，即余因子 `b > G`，剥离无法表述）。
   **这是"Type-I² 大谱"真正该瞄准的量级，而且不是 Kloosterman 分数问题。**

---

## 4. 本轮新增死路与边界（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §21）

| ID | 路线 | 墙（关键数字） | 复活条件 |
|---|---|---|---|
| **8C-E1** | 对 Goldbach 移位 n 平均（路线 A）破 B13 指标饱和 | 严格大谱给 `t = max(1/2, μ)`，交叉块 `n^{μ+1/2}`；3,066 硬核格开 **0** 格；对角项 = 单点 ℓ² 界；均方目标 `<1/2` 开 0 格；例外集指数 `2b−1 ≥ 1` | 非对角项里 `μ(b), Λ(q)` 符号的双线性 Kloosterman 分数估计（指标 `(n−n′)k`，与原问题等价） |
| **8C-E2** | Type-I² 大谱解耦模数（路线 B/C/E） | 最强假设的模数大谱仍给交叉块 `n^{1/2+(μ+max(λ,μ))/2}`；q-剥离的 CRT 相位把指标 `a·ḡ_b·s_0(q)` 原样留下且代价 `n^{1/16}`；`μ−1/16 ≥ 0.4336 > λ/2` 使完备化/BV 全域出界；0 格 | `w_g` 的 Type-I 分布水平 `θ_I ≥ 0.6536`（反事实：开 1,812 格，59.1%）或指标鲁棒 Titchmarsh 幂节省（开 3,066 格，但等价于 Siegel 零点级难题） |
| **8C-E3** | 带符号标记筛权在逐点 1+1 上破奇偶 | Ω=2 价格 Θ(1)（gpy1 0.50–0.67，gpy2 0.76–0.91，mobius/liouville 1.0 带负号）vs `σ₂* = 0.0246`（差 27×–81×）；主项 87% 是合数；M1′ 逐点过冲 2.4×（gpy1）/160×（mobius）而均方侧仅 `~1/log n` | 非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何），即 Tao 2014 奇偶障碍的逃逸条件 |
| **8C-E4** | 负 Ω=2 价格使 FSS 预算"可行" | 纯 Möbius 标记在平衡带价格 `−1`，喂进只跟踪 Ω ≤ 2 的截断模型得余额 `+0.2380`（FEASIBLE）；同一标记 Ω=3 价格 `−2`，(3,3) 对 `+4` | 扩锥到 Ω ≥ 3 并重新结算（Wave 2B/4B 的 Ω ≥ 2 障碍）——预期仍 NO-GO |
| **8C-E5** | L²-B13 单独压低无条件例外集指数 | 即便 DFI 猜想，`2b−1 ∈ [0.5333, 0.6654] > 1/2`；A/B/C 更差（≥ 1） | 圆法劣弧四次矩（Li–Liu 2610.26756 在 quasi-RH 下给 `N^{1/2}log^{100}`）或全新例外集输入 |
| **8C-N1**（正面） | 双槽带符号标记除数筛实验台 + 精确拟多项式分解 + Lean `decide` 证书 | 命题 8C.1；`ρ₂ < 1`（符号）vs `ρ₂ ≫ 1`（无符号）；证书内核 exit 0，负向测试被拒 | 可复用的"带符号筛权"有限模型与证书语言 |
| **8C-N2**（正面） | 2026 例外集新纪录的先验登记 | Pintz–Althöfer `X^{7/12+ε}`（条件于共同固定零点自由半平面 + OpenAI 未评审"一致 7/8 定理"）；Li–Liu quasi-RH `N^{1/2}log^{100}`；Lü–Wang–Wu 自述证明 HLC | 独立评审；与 `FrontierNoSiegelZero` 审计（NSZ ⊊ 固定半平面）交叉核对 |

---

## 5. 复现

```bash
# 工具 1（纯标准库；--selftest 13/13，约 0.2 s）
python -I research_hub/tools/signed_divisor_sieve_lab.py --selftest
python -I research_hub/tools/signed_divisor_sieve_lab.py --report \
    --json research_hub/experiments/wave8c_signed_sieve_lab.json \
    --svg  research_hub/experiments/wave8c_signed_sieve_lab.svg \
    --emit-lean research_hub/experiments/wave8c_signed_sieve_cert.lean --lean-check
#   完整报告约 2.5 分钟；--lean-check 调 Lean 4.36.0（正证书 exit 0，负向证书 exit 1）

# 工具 2（预算计算器扩展；--selftest 21/21）
python -I research_hub/tools/kloosterman_fraction_budget.py --selftest
python -I research_hub/tools/kloosterman_fraction_budget.py --b13-point 3/5 1/2
python -I research_hub/tools/kloosterman_fraction_budget.py --b13          # 全相图，约 6.5 分钟

# 驱动脚本（约 6.5 分钟；--cache 复用 experiments/wave8c_kloosterman_b13_scan.json）
python -I research_hub/explorations/scripts/wave8c_kloosterman_b13.py --svg research_hub/experiments/wave8c_kloosterman_b13.svg
```

## 6. 参考文献（本轮实际检索 / 引用）

- Tao, *The parity problem obstruction for the binary Goldbach problem with bounded error* (2014-07-09 博客)；*Open question: The parity problem in sieve theory* (2007-06-05)。
- J. Pintz, I. Althöfer, *The Goldbach exceptional set: an exponent 7/12 and conditional refinement*, arXiv:2610.15559（🟡）。
- H. Li, Z. Liu, *Fourth moments of prime exponential sums and exceptional sets for sums and differences of primes*, arXiv:2610.26756（🟡）。
- G. Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631（🟡）。
- G. Bhowmik, L. Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2（🟡）。
- G. Lü, Z. Wang, J. Wu, *On the Hardy–Littlewood–Chowla conjecture*, arXiv:2610.20242v2（🟡，自述证明）。
- M. Cantarini, A. Gambini, A. Zaccagnini, *On the discrete convolution of the Liouville and Möbius functions*, arXiv:2603.10241（🟡）。
- A. P. Mangerel, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv:2412.17199（🟡）。
- Tian Caolin, *A Goldbach-Type Problem for Random Multiplicative Functions*, arXiv:2611.29521；Tian–Chen, arXiv:2611.10499（🟡）。
- A. Walker, *Correlations of sieve weights and distributions of zeros*, arXiv:2101.04418（🟡）。
- Y. Xiao, H. Li, *Selberg sieve weights and sign changes of Kloosterman sums I/II*, arXiv:2609.24248 / 2609.24255（🟡）。
- A. Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917；*Non-abelian amplification…*, arXiv:2511.08445（🟡）。
- V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311（🟡）。
- Dong–Robles–Zeindler, arXiv:2601.00292v3；T. Wright, arXiv:2604.25177v2 / 2608.27732v1；S. Bettin, V. Chandee, arXiv:1502.00769（Wave 7A 已核）。
- S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions…*, arXiv:1504.05549（Wave 7A 已引）。
