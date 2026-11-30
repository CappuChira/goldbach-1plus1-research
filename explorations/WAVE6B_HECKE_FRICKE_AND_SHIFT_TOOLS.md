# Wave 6B：短 Hecke 矩 + Fricke 对合迁移试验（B13 硬核 / Ramanujan 下 1+a 极限）× ChenCoprimeShiftProducts 解构

> **Attempt**：`job_m78_wave6b_fricke_hecke_and_shift_tools_att_1`（claudecode / MiniMax-M78 max）· **contract_rev** 1 · 2026-11-30
> **配套**：`WAVE5A_ZENODO_AUDIT_AND_T2_TOOLS.md`（武器来源：Zenodo 24653682 的定理 1.1/1.2 与结构上确界）·
> `WAVE3_B13_AND_CENTRAL_ES.md`（B13 远乘积硬核）· `TRACK_A_PARITY_BARRIER.md`（`a* = 1.742262` 预算模型）·
> `DEAD_ENDS_AND_EXPLORATIONS.md` §15（本轮新增死路与边界）·
> 脚本 `scripts/wave6b_{b13_hecke_fricke,ramanujan_phase}.py`（纯标准库，精确有理数 / 50 位定向舍入十进制）·
> 预览 `out/previews/wave6b_phase_diagram.svg`
> **证据强度分级**：🟢 同行评审/可复算 · 🟡 预印本/可复算 · 🟠 AI 生成或自出版、未评审 · ⚫ 本轮原型可复算
> **只读红线**：全程未修改任何受保护本地仓库（`goldbach-work` 只做了 `git log`/`git show` 只读查询；492cd47 的文件经 GitHub raw 下载到本 Attempt 的 `work/net/` 后分析）。

---

## 0. TL;DR（十行）

1. **迁移试验 A（B13 硬核）——负面，但障碍被精确定位**。短 Hecke 矩 + Fricke 对合**不能**改善 B13 远乘积硬核的双线性 Kloosterman 指数，也**不开新可行域**。障碍是**结构性的**，不是指数差：
   (i) 短 Hecke 矩只用在 Zhu–Chan 的**中图（medium chart）**，其必要条件 `q<n`、`n+q<1`、`2n+s+2r<1` 在 B13 硬核的**全部 12 种（Type-I 变量 × 模数分组）指派下均不可实现**（99 330 个 `(λ,μ,t)` 格 × 12 指派精确扫描，最大松弛 **−0.001254**）；
   (ii) 最接近的一格（`U = r`，`Q₁,Q₂,Q₃ = b,q,1`）给出**解析近阈值**：需要右步长的小素因子指数 `t > 81/1280 = 0.06328125`，而仓内右步长 `h = b·q` 的素因子上限是 `q ≤ n^{1/16} = 80/1280` —— **恰好差 `1/1280`**；
   (iii) 矩估计需要大**平方能级** `z ≫ √|a₀|`，而 B13 的模数 `h = b·q` **平方自由**：`z ∈ {1, q, q², b, b², h, h²}` 中，矩优于点界的能级（`z = b, b², h`）恰好是 Kloosterman 模数只剩 `c = q ≤ n^{1/16}`（或 1）、谱块**劣于平凡界**的能级；谱块非平凡的能级（`z = 1, q, q²`）上矩又**劣于点界**（`n^{9/128}`、`n^{0.055}`、`n^{0.039}` 的损失）。
2. **行级账本（λ=0.6, μ=0.5）**：平凡 `n^{1.100}`，仓内 Weil 行界 `n^{1.0157}`，KMS 2017 `n^{1.0734}`（相对平凡 `n^{−0.027}`），Blomer–Pascadi 2026 `n^{1.0844}`（`n^{−0.016}`），**矩@能级 1 = KMS × n^{9/128} = `n^{1.1438}`（相对平凡 `n^{+0.044}`，比 KMS 更差）**，猜想 BKS `n^{0.300}` ✓。硬核仍是条件缺口。
3. **正向副产品**：(a) B13 硬核里"左步长 `g` 相对模数 `h` 完备"这一事实，把余项化为 **Kloosterman 分数**（`Σ_{g≤G₀} w_g e(kn·ḡ/h)`，`G₀ < h`）——这正是 2026 年 Kloosterman 分数文献群（arXiv:2601.00292 / 2604.25177 / 2608.27732 / **Pascadi 2611.34917**）的对象，**不需要平方能级**，是下一轮的首选线索；(b) S2 边界 `2λ+3μ < 1361/512` 的精确推导。
4. **迁移试验 B（Ramanujan/GRH 下 1+a 极限）——精确相图**。把 Kim–Sarnak 参数 `θ` 从 `7/64` 连续扫到 0：`h₁ = θ`、`h₂ = θ + 1/4`，中图模数上确界 **`T_*(θ) = 5/8 − θ/6`**（精确有理 LP 逐点验证 + 对偶证书 `(reg2) + 2·(diagonal)`），价格地板 `4/T_* = 96/(15 − 4θ)`：`6.592275 → 6.4`。
5. **最小可达 `a(θ)`（`d = d_m` 认证值）**：结构地板 `a = 1.727381`（θ=7/64，复现论文）→ **`1.720458`**（θ=0）；若物理树价格按比例随地板下降，`1.733074 → 1.726268`。**Ramanujan–Petersson 只买下 `Δa ≈ 0.0069`，连 1.72 都到不了**。
6. **d 的包络**（论文消融表）：普通一项一标记的 Hecke 改进总共值 `Δd ≤ 0.0482`；θ→0 时该项的上限公式只在 `h > 0.2335` 上升（至多 0.055），故 `d(0) ∈ [2.0984, 2.1466]`，`a(0) ∈ [1.7150, 1.7205]`。即便把全部 Hecke 增益给 d，**仍停在 1.715**。
7. **1.6 / 1.5 需要什么**：`a = 1.6` 需价格 `k = 4.1078`（`T_eff = 0.9738`）或 `d = 3.2693`；`a = 1.5` 需 `k = 3.0273`（`T_eff = 1.3213 > 1`，**任何分布水平都不可能**）或 `d = 4.4361`。`a → 1` 需要 `k → 0`：价格 `k·log(1/b)` 的发散原样成立。
8. **GRH 在该架构中不进任何指数**：Zhu–Chan 的"零点"输入只有 Siegel–Walfisz（依赖表逐条核对），GRH 只让阈值**有效**并改进对数级误差；第一素数 cutoff 上确界 `L = 1/4` 的阻碍**已经丢弃 Hecke 损失**（`h₁ = 0`），对 θ 免疫（价格 `Δ = 8.951821883791…` 认证复算）。
9. **ChenCoprimeShiftProducts（492cd47，37 621 行）解构**：主定理是 **Grimmelt–Teräväinen（arXiv:2508.16400，🟢）定理 1.1 的形式化**（`n ≡ 4 mod 6` 的偶数几乎都是两个"陈素数"之和，例外集 `≤ C X^{1−δ}`），外加仓库自加的 `(p+2, q+2) = 1` 条件——该条件**扩大**例外集，故是推论而非加强。
10. **关键风险**：该文件的谱零点输入经 `paper_real_zero_gap` 归约到仓内 `Conjectures.Goldbach.FrontierNoSiegelZero`——**一个"无 Siegel 零点"的有效零点自由区**（`∃ c > 0, ∀ χ²=1, L(β,χ) ≠ 0 for β > 1 − c/log(q+2)`），由仓内 8 963 行模块声称证明（改编自 OpenAI `openai/math` 与 `jmreilly1113/siegel-zeros-audit`）。这是**数学上未解决的著名开放问题**；GT 原文无条件（§8.2 另行处理例外零点），本形式化**只覆盖 §8.1 的"无例外零点"情形**。因此该定理**实质条件于一个未审计的非凡断言**。幂节省 `δ = 7/(32000·k⁸)`，`k ≥ 201`（实为数千），`δ ≲ 10^{−23}`——"名义上的幂节省"。

---

## 1. 先验检索闸门（本轮）

| # | 检索 | 结论 | 对本轮的影响 |
|---|---|---|---|
| S1 | arXiv `au:Pascadi`（全 14 篇） | **2611.34917**（2026-11-25，Kloosterman fractions 双线性/三线性型，`N^{1/12}A^{1/3}` 节省，例外谱用**能级平均**大筛）、2607.24311（Blomer–Pascadi，`c^{−1/32}`）、2511.08445（非交换放大）、2508.14888（GL_n 大筛）、2404.04239v3（短 Hecke 矩的文献源） | 2611.34917 + 2601.00292 / 2604.25177 / 2608.27732 构成 **Kloosterman 分数文献群**，直接对应 B13 硬核的"完备左步长余项"（§2.6） |
| S2 | arXiv `"Fricke involution" AND Kloosterman` | **0 命中** | Fricke 搬运在双线性 Kloosterman 语境**无独立文献先例**；它只在 Zhu–Chan 的"移动留数"框架内被使用（与 Wave 5A 一致） |
| S3 | arXiv `"bilinear Kloosterman"` / `"modular hyperbola"` | 2608.01203（有限域小盒）、1905.00291（Shkredov，sum–product）、2506.04087（Chan，模双曲线近点）、1103.2879（Shparlinski 综述） | 与 Wave 3 结论一致：硬核区无现成升级 |
| S4 | arXiv `"Hecke moment" AND Goldbach`、`"Kim–Sarnak" AND Goldbach` | **均 0 命中** | 短 Hecke 矩 → 1+a 的迁移**无先验**（本轮是首例尝试）；也意味着其负面结论不会被已有文献推翻 |
| S5 | arXiv `"Ramanujan conjecture" AND Goldbach` | 仅 2411.06978（GL_m 特殊序列相消，与 1+a 无关） | Ramanujan 猜想对 1+a 指数的影响**文献空白**；本轮 §3 给出首个精确相图 |
| S6 | arXiv `abs:"Chen primes"` | **2508.16400v2**（Grimmelt–Teräväinen，2025-08-22）：`n ≡ 4 mod 6` 几乎都是两个陈素数之和，例外集幂节省；另 2405.19063（Weighted sieves with switching）、1601.02873、1206.2471、0812.4479 | 492cd47 的数学内容**已被同行评审预印本覆盖**（§4） |
| S7 | GitHub API `commits/492cd47` | 单一文件 `lean/Conjectures/Goldbach/ChenCoprimeShiftProducts.lean`，+37 621 行，父提交 `0406e212`，作者 @mistydew，CI "Goldbach CI"，任务 `L-goldbach-chen-coprime-shift-products`（desk run 1795984708985525） | 只读解构对象确定；任务陈述见 §4.5 |

**排雷结论**：(i) 试验 A 的"武器"在文献中确实只以"能级 ≥ 平方模数"的形式存在，B13 的平方自由模数决定了不可迁移；(ii) 试验 B 的相图无先验结果可对照，结论由论文自身不等式精确推出；(iii) 492cd47 不是新数学，是 GT 定理的形式化，且带一个未审计的"无 Siegel 零点"依赖。

---

## 2. 迁移试验 A：短 Hecke 矩 + Fricke 对合 → B13 远乘积硬核

### 2.1 硬核的精确重述（⚫ 本轮重新推导）

Wave 3 的远区余项（`farCount`，`B13InnerLowFarShortLeftSaving.lean:14873`）在 `g·h > 2n^{1+3/8192}` 时 `lcm(g,h) > n`，故 `C(n,g,h) ∈ {0,1}`，原子为

```
atom(g,h) = 1_{r ≤ n/g} − n/(g h'),      r = z·(g')^{-1} mod h',   z = n/d,  g' = g/d,  h' = h/d,  d = gcd(g,h) | n
```

即**模双曲线在双曲区域内的带权点计数**。硬核 = 指示核 + 双参数尺度引理（S2）覆盖不到的子域。S2 的行级账本（`scripts/wave3_b13_far_region.py` 的 `row_exponents`，`ρ = λ+μ−x`）：

```
diag = λ + μ − x/2 + 17/8192,      off = x/2 + (λ+μ)/2 + 3μ/4 + 35/8192
```

两式相等 ⟺ `x = λ/2 − μ/4 − 9/4096`（在本区恒落在允许的 `x ∈ [16/256−1/4096, 63/256−1/4096]` 内），代入得最优指数 `3λ/4 + 9μ/8 + 26/8192`，故

> **S2 可行域（精确）**：`2λ + 3μ < 1361/512 = 2.658203125`；**硬核**：`2λ + 3μ ≥ 1361/512`，`λ ∈ (27/64, 511/768]`，`μ ∈ (127/256, 37/64]`，`λ+μ > 1+3/8192`，并排除 `keepLow` 带 `μ ∈ (515/1024, 535/1024]`（`λ ≤ 21/32` 时）。

（Wave 3 报告的 `2.6582` 即 `1361/512` 的小数近似；本轮把常数精确化，后续所有阈值都以它为准。）

### 2.2 把 B13 放进 Zhu–Chan 模板

Zhu–Chan 定理 1.2(ii)（`portable-bilinear`）处理的是

```
Σ_{q₁,q₂,q₃} γ₁γ₂γ₃ Σ_{u~U, v~V} α_u β_v ( 1_{uv ≡ a₀ mod d} − 1_{(uv,d)=1}/φ(d) ),   d = q₁q₂q₃,  x = UV,  |a₀| ≍ x
```

在 `U = x^n`、`(Q₁,Q₂,Q₃) = (x^q, x^s, x^r)`、`T = q+s+r`、`α = 1+κ ≥ log_x|a₀|` 下的**充要检验**（`eq. (hecke-tests)` + `eq. (portable-pretests)`，σ→0）：

```
n < 1/2,  q < n,  T < 7/10,  n + q < 1,  2n + T < 17/10,  n + 5q/2 + 3(s+r) < 1021/512,
2n + s + 2r < 1,   h₁ + n + q + 5s + 2r < 2,   h₂ + n + q + 4s + 2r < 2          (h₁ = 7/64, h₂ = 23/64)
```

B13 的远区余项 `Σ_g w_g Σ_h λ_h·atom` 逐项对应：`(u, v) = (r, g)` 或 `(g, r)`（`g·r ≡ n mod h`，**移动留数 `a₀ = n` 本身**，这是模板里最有利的形态），模数 `d = h = b·q`，两个分组（`b = n^{μ−t}`、`q = n^t`，`t ≤ 1/16`），第三组为 1。`α`（Type-I 序列）取 `1_{[1,n/G]}` 或 `w_g`（`μ*Λ` 型，Siegel–Walfisz 成立）；`β` 的界 `|β_v| ≤ τ(v)^{B₀}` 对 `w_g` 成立。

**关键结构差异**：模板要求 `U·Q₁ < x`（`n + q < 1`）与 `Q₁ < U`（`q < n`），即"**变量 × 模数 < 尺度**"。B13 远区的定义恰恰是 `g·h > 2n`——**变量 × 模数 > 尺度**。硬核因此整体落在 Zhu–Chan 的**互补图**（Chan's App. D–E 的"一长/两长变量完备"），而短 Hecke 矩**只用于中图**。

### 2.3 中图可实现性的精确判定（⚫）

`scripts/wave6b_b13_hecke_fricke.py` 的 `[2]` 段对 `λ×μ = 96×64` 格、`t = (1/16)·k/32`（k = 0..32）共 **99 330** 个硬核格 × **12** 种指派（`U = g` 或 `r`）×（`b, q, 1` 的 6 种排列）逐一精确检验：

| 量 | 结果 |
|---|---|
| 全域最大松弛 | **−0.001254**（不可实现） |
| 最接近格 | `λ = 4957/9312 = 0.53232`，`μ = 8843/16640 = 0.53143`，`t = 1/16` |
| 最接近指派 | `U = r`；`Q₁,Q₂,Q₃ = b, q, 1` |
| 绑定不等式 | `q < n`（即 `λ + μ < 1 + t`） |

**解析近阈值**（`U = r`，`Q₁ = b`，`Q₂ = q`，`Q₃ = 1`）：三条绑定不等式为

```
硬核   2λ + 3μ ≥ 1361/512
对角   2(1−λ) + t < 1          ⟺  λ > (1+t)/2
预检   μ − t < 1 − λ            ⟺  λ + μ < 1 + t
```

相容 ⟺ `337/512 − 2t < μ < (1+t)/2` ⟺ **`t > 81/1280 = 0.06328125`**。仓内右步长 `longLow`（`:14848`）的素因子满足 `q ≤ min(U, n/b)`、`U = n^{1/16}`，即 `t ≤ 1/16 = 80/1280`：**恰好差 `1/1280 = 0.00078125`**。

其余指派：`U = g` 时三条绑定检验给出 `μ > (1.6582+t)/3` 与 `μ < (1+t)/2`，需 `t > 0.0793`；`(b,q,1)` 的其他排列全部因对角检验失败 `≥ 0.05`（例如 `Q₂ = b` 需 `λ > (1+μ−t)/2 ≥ 0.717 > 511/768`）。

把上限从 `n^{1/16}` 抬到 `n^{81/1280+ε}` 也只暴露一条 `λ`-宽 **0.00125** 的薄带（`μ ∈ (0.5296, 0.5321)`），**不构成可行域**。结论：**短 Hecke 矩在 B13 硬核上不可用，且这是结构性的**。

### 2.4 能级问题：平方自由模数没有大平方能级（⚫）

短 Hecke 矩（定理 1.1）在 `z ≍ S²`、`P ≪ S` 下化为 `PK²·M(A,S)`，`M(A,S) = A^θ(1 + √A/z)^{1/2}`；在**范数**中它是 `M^{1/2} = n^{θ/2 + max(0, 1/2−ζ)/4}`（`z = n^ζ`，`A = |a₀| = n`），对比点界 Kim–Sarnak 的 `n^θ`。矩优于点界 ⟺ `ζ > 1/2 − 2θ = 9/32`。而谱块 `(portable-signed)` 的第一项带 `(Z + T₀)(P + Z + T₀)`，当变量填满 Kloosterman 模数（`P ~ Y ~ c`）时，谱块优于平凡界 ⟺ `ϑ + ζ < 3·(c 的指数)`。

B13 的模数 `h = b·q` 平方自由（`μ(b)` 权），可用能级只有 `{1, q, q², b, b², h, h²}`：

| 能级 `z`（Kloosterman 模数 `c`） | `ζ`（λ=0.6, μ=0.5, t=1/16） | `c` 指数 | `M^{1/2}` | 对点界 | 谱块 < 平凡界 |
|---|---:|---:|---:|---|---|
| 1（直接 Kuznetsov，`c = h`） | 0 | 0.5000 | 0.17969 | 损失 `n^{9/128}` | 是 |
| `z = q`（`c = b`） | 0.0625 | 0.4375 | 0.16406 | 损失 `n^{0.055}` | 是 |
| `z = q²`（对 q 色散，`c = b`） | 0.1250 | 0.4375 | 0.14844 | 损失 `n^{0.039}` | 是 |
| `z = b`（`c = q`） | 0.4375 | 0.0625 | 0.07031 | **增益** | **否**（`n^{+0.234}`） |
| `z = b²`（对 b 色散，`c = q`） | 0.8750 | 0.0625 | 0.05469 | **增益** | **否** |
| `z = h`（`c = 1`） | 0.5000 | 0 | 0.05469 | **增益** | **否**（无模数和） |
| `z = h²`（`c = 1`） | 1.0000 | 0 | 0.05469 | **增益** | **否** |

（`μ = 37/64` 时 `b = n^{33/64}`，`z = b` 已 `> √n`，`M^{1/2} = n^{7/128}`；但 `c = q ≤ n^{1/16}` 依旧。）

**两个要求在 B13 能提供的每个能级上都不相容**。Fricke 对合本身**不是**障碍：`W_z T_A W_z^{-1} = T_A` 需要 `(A, z) = 1`，而仓内门 `gcd(h,n) ≤ n^{1/128}` 保证 `z | h` 与 `A = n`（除去 `ν | n^∞` 的小公因子，论文的包求和处理）互素。障碍是**模数没有大平方因子**。

### 2.5 行级指数账本对比（⚫）

约定与 Wave 3 相同：全局指数 = 单个 `h` 的行界 × `h`-和（`|λ_h| ≲ log`），需 `< 1`。

| 工具 | 全局指数（λ=0.6, μ=0.5, x=0.1728） | 相对平凡 | 硬核可行 |
|---|---:|---:|---|
| 平凡（`|atom| ≤ 1`） | 1.10000 | — | 否 |
| 仓内 Weil 行界（S2 账本） | 1.01567 | `n^{−0.084}` | 否 |
| KMS 2017 Type II（点界 Hecke） | 1.07344 | `n^{−0.027}` | 否 |
| Blomer–Pascadi 2026（平凡 × `c^{−1/32}`） | 1.08438 | `n^{−0.016}` | 否 |
| **短 Hecke 矩 @ 能级 1**（= KMS × `n^{9/128}`） | **1.14375** | **`n^{+0.044}`** | 否 |
| 猜想 BKS（平方根抵消） | 0.30000 | `n^{−0.800}` | **是** |

（`λ=0.55, μ=0.55` 与 `λ=0.5, μ=37/64` 同样：矩@1 分别为 1.16172 / 1.15405，均劣于 KMS 的 1.09141 / 1.08374。Wave 3 以其自身的行归一化报出 KMS `n^{−0.035}`、Blomer–Pascadi `n^{−0.018}`，量级与本表一致。）

**结论**：短 Hecke 矩 + Fricke 对合**不改善**双线性 Kloosterman 指数；在 B13 能提供的能级上它**比点界 Kim–Sarnak 更差**。硬核维持为条件缺口（猜想 BKS；或 GRH + Drappeau 型 Titchmarsh 幂节省，Wave 3 的 B13-W3-6）。

### 2.6 正向副产品：完备左步长 = Kloosterman 分数（下一轮线索）

在硬核主体（`λ > μ`，即 `G ≥ H`）中，左步长 `g` 相对模数 `h` **完备**：

```
Σ_{g ≤ G} w_g e(a·ḡ/h) = (G/h)·c_h(a)·ŵ(0)  +  Σ_{g ≤ G mod h} w_g e(a·ḡ/h)      (a = k·n)
```

第一项是 Ramanujan 和（给出密度主项），第二项是长度 `< h` 的**不完备 Kloosterman 和（Kloosterman 分数）**，其指标 `a = kn` 带固定的大指标 `n`（`k` 是指示核的 Fourier 频率，`|c_k| ≤ min(X/h, 1/(2|k|))`）。2026 年的 Kloosterman 分数文献群——**arXiv:2601.00292**（双线性型与应用）、**2604.25177**（三线性 I：部分固定模数与非平衡卷积）、**2608.27732**（三线性 II：次二元区间）、**2611.34917**（Pascadi：双线性/三线性，平凡界上节省 `N^{1/12}A^{1/3}`，例外谱用**能级平均**大筛）——正是为这种对象设计的，且**不需要平方能级**，因此能在平方自由模数上存活。把它们的参数与 B13 行界对齐是下一轮（Wave 6C）的首选任务；本轮不做无根据的指数外推。

---

## 3. 迁移试验 B：Ramanujan–Petersson / GRH 下的 1+a 极限相图

### 3.1 模型与精确上确界 `T_*(θ)`（⚫ 精确有理 LP）

Zhu–Chan 的"移动留数"代价由两个 Hecke 指数控制：`h₁ = θ`（Kim–Sarnak 点界 `|λ_f(A)| ≤ τ(A)A^θ`）与 `h₂ = θ + 1/4`（`M(A,S) = A^θ(1+√A/S²)^{1/2} ≤ A^θ + A^{θ+1/4}/S`）。把论文的中图检验（`eq. (hecke-tests)`，`|a₀| ≍ X`，`α = 1`）与预检（`eq. (portable-pretests)`）写成 `x = (n,q,s,r) ≥ 0` 的有理线性不等式（9 条 + 非负），对 `T = q+s+r` 求上确界：

- **对偶证书**：`(reg2) + 2·(diagonal)` 给出 `5n + q + 6s + 6r ≤ 4 − h₂`，即 `6T + 5(n−q) ≤ 4 − h₂`，故 **`T ≤ (4 − h₂)/6 = 5/8 − θ/6`**；
- **原始构造**：论文 `Prop. medium-ceiling` 的构造逐字推广（`s_* = 2T_* − 1`，`C = T_* − s_* = 1 − T_*`；`e = 0` 时对角与 reg2 取等；Weil 检验 `1/10 + 3T_* < 1021/512` 在 `θ = 0` 仍严格：`1.975 < 1.99414`；"一长/两长"替代图代价 `40ζ + 3T/2 < 1` 在 `θ = 0` 为 `0.9375 < 1`）。

`scripts/wave6b_ramanujan_phase.py` 的 `[1]` 段用精确有理顶点枚举在 20 个有理 `θ` 上验证：`T_*(θ) = 5/8 − θ/6` **全部吻合**（`θ = 7/64 → 233/384`，`θ = 0 → 5/8`）。`θ = 0` 时对角与两条正则检验**同时取等**（上确界不取到）。

| `θ` | `T_*(θ)` | 价格地板 `4/T_*` | Weil 余量（构造点 `n=q=1/5`） |
|---:|---:|---:|---:|
| 7/64（Kim–Sarnak） | 233/384 = 0.606771 | 6.592275 | 0.0738 |
| 7/128 | 473/768 = 0.615885 | 6.494715 | 0.0465 |
| 7/256 | 953/1536 = 0.620443 | 6.447009 | 0.0325 |
| 0（Ramanujan–Petersson） | **5/8 = 0.625** | **6.4** | 0.0191 |

**Ramanujan 只把中图模数上确界从 0.6068 抬到 0.625（+3.0%），价格地板从 6.5923 降到 6.4（−2.9%）。**

### 3.2 最小可达 `a(θ)`（`d = d_m` 认证值，`m(b) = d + k log b`，`a* = 1 + exp(−d/k)`）

`d_m = 2.09835705480041…`（`eq. (matched-d)` 的精确有理数），`k_fin = 6.75781447950083`。脚本用 50 位定向舍入十进制给出认证区间；三种价格模型：

| `θ` | `T_*` | `k` 地板 | **a（地板）** | a（价格按比例缩放） | a（超额保持绝对值） |
|---:|---:|---:|---:|---:|---:|
| 7/64 | 0.606771 | 6.592275 | **1.727380565** | 1.733074287 | 1.733074287 |
| 7/128 | 0.615885 | 6.494715 | 1.723910960 | 1.729662980 | 1.729747575 |
| 7/256 | 0.620443 | 6.447009 | 1.722182369 | 1.727963284 | 1.728090798 |
| 0 | 0.625000 | 6.400000 | **1.720457905** | 1.726267547 | 1.726438389 |

- 地板模型在 `θ = 7/64` 复现论文自己的 `1.727381`；缩放模型复现标题指数 `1.73307428661835795213`。
- **消除全部异常谱损失后，1+a 停在 `1.7205`（地板）/ `1.7263`（实际价格）——不是 1.6，更不是 1.5。**

### 3.3 要到 1.6 / 1.5 / 1.1 需要什么（⚫）

| 目标 `a` | 需要价格 `k = d/log(1/b)` | 需要 `T_eff = 4/k` | 相对地板 6.4 | 在 `T_*(0)=5/8` 下需要的 `d` |
|---:|---:|---:|---:|---:|
| 1.73 | 6.667574 | 0.599918 | +0.267574 | 2.014149 |
| 1.72 | 6.387614 | 0.626212 | −0.012386 | 2.102426 |
| 1.70 | 5.883108 | 0.679913 | −0.516892 | 2.282720 |
| **1.60** | 4.107776 | **0.973763** | −2.292224 | **3.269284** |
| **1.50** | 3.027289 | **1.321314** | −3.372711 | **4.436142** |
| 1.10 | 0.911305 | 4.389310 | −5.488695 | 14.736545 |
| 1.01 | 0.455652 | 8.778621 | −5.944348 | 29.473089 |

（`a = 1.73` 的 `k = 6.667574` 与论文 §framework-limits 的 `0.09024087673` 一致：这是对论文的独立复算。）

- **`a = 1.5` 需要分布水平 `T = 1.32 > 1`：在任何分布水平（含完整 Elliott–Halberstam、GRH）下都不可能。**
- `a = 1.6` 需要 `T = 0.974`，即**几乎完整的 Elliott–Halberstam**；或在 Ramanujan 天花板下 `d = 3.2693`（比认证值多 56%）。
- `a → 1`：`k·log(1/b)` 发散（`b=0.5` 时 `6.4·log 2 = 4.436`，`b = 0.1` 时 `14.74`），固定价格下**余量恒为负**。

### 3.4 第一素数 cutoff `L = 1/4` 对 θ 免疫（⚫）

`Prop. first-ceiling` 的上界论证只用到 `q<n`、`2n+s+2r<1`、`n+q+5s+2r<2`——**已经丢弃 Hecke 损失**（`h₁ = 0`），所以 `L = 1/4` 对每个 `θ ≥ 0` 成立。价格 `Δ = 16{−½log²(1−u) + log u·log(1−u) + Li₂(u)}`，`u = 1 − (19/96)/(1/4) = 5/24`：认证区间 `8.951821883781004 < Δ < 8.951821883798626`（论文印刷 `8.951821883791215991824519…520`）。

### 3.5 相图

`(θ, T) → a = 1 + exp(−d_m·T/4)`（`k = 4/T`）。可行带 `T ≤ T_*(θ)`：

```
theta \ T  0.500 0.550 0.600 0.650 0.700 0.750 0.800 0.850 0.900 0.950 1.000
  0.10938  1.769 1.759 1.749 1.740 1.730     #     #     #     #     #     #     #  ...
  0.05469  1.769 1.759 1.749 1.740 1.730     #     #     #     #     #     #     #  ...
  0.00000  1.769 1.759 1.749 1.740 1.730 1.720     #     #     #     #     #     #  ...
iso-a:  a=1.75: T=0.5484   a=1.73: T=0.5999   a=1.72: T=0.6262   a=1.7: T=0.6799   a=1.6: T=0.9738   a=1.5: T=1.3213
```

整条可行带都在 `a ≥ 1.7205` 之上；`1.6` 与 `1.5` 的等值线（`T = 0.974`、`1.322`）落在 `θ = 0` 天花板之外（`1.5` 甚至在 `T = 1` 之外）。SVG 版：`out/previews/wave6b_phase_diagram.svg`（纯标准库生成）。

### 3.6 `d` 会不会也随 θ 改善？（消融表包络，启发式）

论文消融表：`no-ordinary`（去掉"普通一项一标记的 Hecke 改进"）把 `a` 从 `1.73577970734211833971` 退到 `1.74104779`，即该项值 `Δd = K_r·log(0.74104779/0.73577970734) ≤ 0.048234`（`d(joint) = 2.074368777` vs `d(no-ordinary) = 2.026135080`）。θ→0 时该项的上限公式（`eq. (hecke-ordinary-cap)`）

```
λ(KS) = min{0.595, (1+l)/2, 1 − 7/128 − 3h/2, 1 − 23/128 − h, (32 − 17h)/39} − 1e-4
λ(0)  = min{0.595, (1+l)/2, 1 − 3h/2, 7/8 − h} − 1e-4          (25/128 ≤ l < h ≤ 0.279)
```

只在 `h > 0.2335` 上升（至多 0.055）。因此 θ→0 的 `d` 增益被 KS 增益本身控制：

| 假设 | `a(θ=0, 价格 6.4)` |
|---|---:|
| `d = d_m`（无增益） | 1.720458 |
| `d = d_m + 0.0483`（全部 KS 增益，乐观上包络） | **1.715049** |

（**启发式包络，非定理**：假设 `d` 的全部 θ 依赖都集中在普通一项一标记项上。）

### 3.7 GRH 的角色：指数无关（🟢 依赖表逐条核对）

Zhu–Chan 的"零点"输入只有 **Siegel–Walfisz**（`dependencies.tex` 与正文：素数与分组序列的 SW 条件；`Siegel--Walfisz makes the resulting eventual thresholds ineffective`）。全文无 GRH、无零点密度、无零点自由区输入。因此在该架构中 **GRH 只让阈值有效并改进对数级误差，不改变任何指数**：中图上确界、价格地板、`L = 1/4`、`a(θ)` 全部不变。

### 3.8 结论：为何仍无法到 1+1

1. **墙不是异常谱**。`θ: 7/64 → 0` 只买 `Δa ≈ 0.0069`；`T_*` 的上确界由**对角检验与两条正则检验的线性组合**决定（对偶证书），与例外谱无关——`T_* ≤ 5/8` 是"三模数组分布"的结构上界。
2. **墙是线性筛价格 `k = 4/T` 与有限系数 `d` 的乘积**。`a = 1 + exp(−d/k)`；`k ≥ 6.4`、`d ≤ ~2.1` 给出 `a ≥ 1.72`。要到 1+1 需要 `k → 0`（分布水平 → ∞），即 `k·log(1/b)` 的发散——这正是 Track A 的结论（`a* = 1.742262`，固定预算下 `a → 1` 代价发散）在 Zhu–Chan 参数下的重述。
3. **1.5 是绝对墙**（需 `T > 1`），**1.6 需要近乎完整的 EH**（`T = 0.974`）——两者都远超任何"谱输入"能给的量级。
4. 与 Track A 预算模型的对照（`parity_auditor.py --case li_liu_1p9`）：`a* = 1.742262` 是 `φ = 0.14488` 预算下的临界值；Zhu–Chan 换了预算来源（三因子符号分布 + 移动留数），但**没有换代价泛函**——`m(b) = d + k log b` 的发散结构原样保留。

---

## 4. 只读解构：goldbach-proofs `492cd47`（`Conjectures.Goldbach.ChenCoprimeShiftProducts`）

> 来源：GitHub API `commits/492cd471141c44e895cda56b2ba45c88febf563e`（2026-11-29T20:57:47Z，作者 @mistydew，CI "Goldbach CI"，
> 父提交 `0406e212`，任务 `L-goldbach-chen-coprime-shift-products`，desk run 1795984708985525）。
> 唯一文件 `lean/Conjectures/Goldbach/ChenCoprimeShiftProducts.lean`，**+37 621 行 / 2.1 MB**。
> 本地 `D:/hajimi/goldbach-work` 尚未快进到该提交（`git show 492cd47` → unknown revision），故文件经 `raw.githubusercontent.com` 下载到
> `work/net/` 后分析；**全程未对受保护仓库做任何写操作**。解构由一个子代理做源码级追踪（106 次工具调用），**关键结论由主 Agent 逐条复核**（下标 ⚫）。

### 4.1 精确陈述（文件 `:37617-37621`，逐字）

```lean
theorem Conjectures.Goldbach.ChenCoprimeShiftProducts : (by
  classical
  exact let ch := fun p : ℕ => Nat.Prime p ∧ (p+2).primeFactorsList.length≤2; ∃ δ C : ℝ, 0<δ ∧ δ<1 ∧ 0<C ∧ ∃ T : ℕ, ∀ X : ℕ, T≤X → (((Finset.Icc X (2*X)).filter (fun n : ℕ => Nat.mod n 6=4 ∧ ¬ (∃ p q : ℕ, ch p ∧ ch q ∧ p+q=n ∧ (p+2).Coprime (q+2)))).card:ℝ)≤C*(X:ℝ)^(1-δ))
```

**白话**：存在 `δ ∈ (0,1)`、`C > 0`、`T`，使对所有 `X ≥ T`，区间 `[X, 2X]` 中满足下述条件的 `n` 至多 `C·X^{1−δ}` 个：`n ≡ 4 (mod 6)`，且**不存在**素数 `p, q` 使 `p + q = n`、`p+2` 与 `q+2` 各至多两个素因子（计重数；即 **Chen 素数**），并且 `(p+2, q+2) = 1`。

- **这是例外集定理**（"几乎所有"），不是"所有充分大 `n`"的定理。
- `n ≡ 4 (mod 6)` 是**本质限制**：`n ≡ 2 (mod 6)` 时 `p ≡ q ≡ 1 (mod 3)`，故 `3 | p+2` 且 `3 | q+2`，`(p+2, q+2) ≥ 3`，互素移位表示**不可能存在**。
- "互素移位乘积"条件的含义：公共因子必整除 `(p+2) + (q+2) = n + 4`（文件首个引理 `rough_shared_factor_count`，`:17`）。
- **与 Grimmelt–Teräväinen 的关系**：GT（arXiv:2508.16400v2，2025-08-22，🟢）证明"`n ≡ 4 (mod 6)` 几乎都是两个 Chen 素数之和，例外集幂节省"。本定理**额外要求** `(p+2, q+2) = 1`，该条件**扩大**例外集（GT 的例外集 ⊂ 本定理的例外集），故本定理是 GT 定理 1.1 的**推论**，不是加强。⚫（逻辑：若无任何表示，则更无互素移位表示。）

### 4.2 证明架构（子代理追踪 + ⚫ 抽查）

```
ChenCoprimeShiftProducts
  ← chen_exception_of_weighted_estimate (:265)
  ← chen_exception_transfer (:126) ← coprime_pair_of_dyadic_count (:94) ← coprime_pair_of_count (:76)
  ← rough_shared_factor_count (:17)                      [初等：gcd(p+2, n−p+2) | n+4；n+4 < R^{k+1} 时至多 k 个 ≥R 的素因子]
  ← dyadic_of_boxes (:420) ← final_weak_box_estimate (:37552)
        ← equation_eight_one (:37384)   [= GT (8.1)：对任意冻结对检验 h，例外集 ≤ 8N^{1−7a⁴/32000}]
        ← model_lower_on_box (:37531)   [Cramér 模型下界]
```

解析核心（按依赖）：`chen_main_pointwise`（`:34910`，Jurkat–Richert 小筛子 + 3/5 切换扣除）、`whole_main_fourier`（`:36838`，劣弧 `‖f̂(mainDefect)‖ ≤ N^{1−a⁴/6400}`）、`main_comparison`（`:37081`）、`mixed_pair_comparison`（`:36433`）、`typeII_all_moduli`（`:2847`，全模数大筛）、`endpoint_correlations`（`:1808`，局部因子 / 奇异级数）、`signed_model_budget`（`:37344`，纯代数）。

**结构判定**（子代理，标识符 BFS）：1 613 个声明中 **1 566 个传递可达**；`dyadicEstimate`（`:414`）是**目标**而非假设；`minorantChain`、`regionEstimates`、`sieveApproximation`、`SieveChannel`、`characterRegion`、`noRealZeroAt`、`chen_of_section_eight_models`（`:635–1163`、`:2377–2520`）为**死代码**（`characterRegion .ordinary := True` 即其中一例）；两个真实假设 `empiricalLimit`（`:19756`）与 `class GoldbachMajorCutoff`（`:10328`）分别在 `:20782` 与 `:22108` 被实例化消解。源码扫描：`sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`implemented_by`/`extern`/`ofReduceBool` **均为 0**（⚫ 主 Agent 复核）。

### 4.3 关键风险：依赖仓内"无 Siegel 零点"定理（⚫ 主 Agent 复核）

- `:1005-1011` `quadratic_gap_at_level` 的第一步是 `obtain ⟨c, hc, hgap⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`；
- `:1122` `paper_real_zero_gap` 把它与无条件 Landau–Page 型界 `nonquadratic_pole_bound`（`:1083`）合成，被 `:22433` `nonprincipal_zero_mass` 与 `:2509` 使用（`:2504` 的 `noRealZeroAt P κ → sieveApproximation …` 即其落点）。
- 仓内模块 `lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`（8 963 行，⚫ 已下载核对）声明并证明

```lean
theorem Conjectures.Goldbach.FrontierNoSiegelZero :
    ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ), χ ^ 2 = 1 →
      1 - c / Real.log ((q : ℝ) + 2) < β → β < 1 → DirichletCharacter.LFunction χ (β : ℂ) ≠ 0
```

  证明归结到 `OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof`；文件头注明"改编自 OpenAI `openai/math`（rev 3344da59…）与 `jmreilly1113/siegel-zeros-audit`（rev 24bcdd89…）"。该文件无 `sorry`/`axiom`。
- **数学含义**：这是**二次 Dirichlet 特征在 `1` 附近的一致（有效）零点自由区**，即**"不存在 Siegel 零点"**——一个**著名的未解决开放问题**。GT 原文是无条件的（在 §8.2 另行处理例外零点），而本形式化**只覆盖 §8.1 的"无例外零点"情形**（子代理全文件检索未发现例外零点分支）。
- **判定**：该"定理"在 kernel 层通过，但**实质条件于一个未审计的非凡断言**（四级阶梯：①命题保真 ✅（对 GT + 互素移位推论）· ②第三方可复现 ❌（本轮未构建 37 621 行 + 14 万行依赖）· ③独立 comparator ❌ · ④多内核 ❌）。**不采信为无条件定理**；登记为"条件于 FrontierNoSiegelZero 的 GT 形式化"。

### 4.4 量化与隐藏强度（⚫）

- `equation_eight_one`（`:37384`）给出例外集 `≤ 8N^{1−7a⁴/32000}`，`a = 1/k²`、`ε = 2^{−k}`、`a ≤ 1/40200`；`choose_sieve_parameters`（`:37242`）的见证取 `k ≥ 40200`（`:37257` 的 `eventually_ge_atTop 40200`）。故 **`δ = 7/(32000·k⁸) ≲ 3×10^{−41}`**——形式上是幂节省，数值上在任何可计算尺度**完全空转**。
- `∃ δ C T`：`T` 来自 `Filter.eventually`，**无效阈值**；结论纯渐近。
- 结论**不空**：例如 `10 = 3 + 7`，`(5, 9) = 1`；证明实际给出 `(2X)^{1/11}`-粗糙移位（比陈述更强）。
- 其余导入：13 个直接 + 3 个传递导入（约 14 万行）经子代理扫描均无 `sorry`/`axiom`；实际被用到的有 `PowerCount`、`FareyInitialSieveLower`、`FrontierNoSiegelZero`（1 010 处）、`MultiplicativeLargeSieve`、`UnconditionalMinorFiveSixths`、`GmDirichletZeroCount`、`B13BilateralVaughanReduction`、`BinaryShiftShortMixedEnergy` 等。`Conjectures.Cuts.Refute381823bab84c203ff962aeb2` **只用到其 `Mertens` 命名空间**（`:2216` `Mertens.E₃.bound''`、`:24240` `Mertens.E₁p.bounded` 等 ⚫），**不是**在引用其反驳结论。

### 4.5 任务陈述（GitHub issue #4753，只读检索）

> "The remaining hypothesis asks for a quantitative lower bound on the number of rough shifted Chen representations outside a power-saving exceptional set. This uses the rough support explicitly present in Grimmelt and Teräväinen, equation (3.6) and section 8 … **Formalization of their analytic input remains open.**"

（讨论 #4734 提供了 `shifted_coprime_loss_bound`，并称解析步骤"仍待形式化"。）

### 4.6 数学价值与可复用性评估

| 组件 | 评价 |
|---|---|
| `rough_shared_factor_count`（`:17`–`:75`） | **可复用**：`gcd(p+2, n−p+2) | n+4` 的"公共因子必整除目标和"原理 + 粗糙素因子计数，约 120 行初等证明；任何"带移位的互素/局部障碍"问题都用得上 |
| 奇异级数与局部因子（`fourResidues`/`fourProduct`/`singularConstant`/`endpoint_correlations`，`:1167–1830`） | **可复用**：`m ≡ 4 (mod 6)` 的四剩余类局部密度与 Cramér 模型归一化，是"陈素数模型"的现成 Lean 资产 |
| `full_exception_count`（`:9697`） | **可复用**：Fourier 范数界 ⇒ 例外集计数的通用引理 |
| `typeII_all_moduli`（`:2847`） | **可复用**：全模数乘性大筛 |
| `chen_main_pointwise` + `MathlibNt.SieveTheory.*` | **可复用**：Jurkat–Richert 小筛子 + 3/5 切换 |
| 约 9 000 行 `GoldbachPrincipalPintz` | **死重**：只服务主特征情形 |
| 对 1+1 的价值 | **低**：这是 1+2 味（两个陈素数）的例外集结果；GT 自述"除孪生素数或二元哥德巴赫有实质进展外已最优"——即**不触及奇偶墙**，也不是 1+1 的中间站 |
| 风险 | 依赖 `FrontierNoSiegelZero`（未审计的开放问题断言）；`δ ≲ 10^{−41}`；无第三方构建 |

**一句话**：492cd47 是**GT 定理 1.1 的（部分）形式化 + 一个使结论变弱的互素移位推论**，其 kernel 通过性不改变"条件于仓内无 Siegel 零点断言"的事实；对 1+1 的直接价值接近零，可复用价值集中在初等引理与奇异级数计算。

---

## 5. 本轮新增死路与边界（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §15）

| # | 死路 / 边界 | 精确障碍 | 等级 | 替代方向 |
|---|---|---|---|---|
| **6B-E1** | 短 Hecke 矩 + Fricke 对合迁移到 B13 远乘积硬核 | 中图检验在硬核**全域不可实现**（99 330 格 × 12 指派，最大松弛 −0.001254）；近阈值 `t > 81/1280` vs 仓内 `q ≤ n^{1/16} = 80/1280`，**差 1/1280**；远区定义 `g·h > 2n` 本身就在"变量 × 模数 > 尺度"的互补图 | ⚫ 精确 | Kloosterman 分数（§2.6）；或 BKS / GRH + Drappeau |
| **6B-E2** | 矩估计在平方自由模数上优于点界 | 矩优于点界需 `ζ > 9/32`，谱块优于平凡界需 `ϑ + ζ < 3c`；B13 的 `h = bq` 只能给 `{1,q,q²,b,b²,h,h²}`，两要求**每个能级都不相容**（能级 1 损失 `n^{9/128}`；`z = b, b²` 时 Kloosterman 模数只剩 `q ≤ n^{1/16}`） | ⚫ 精确 | 需要**带平方因子的模数**（Zhu–Chan 的三模数组）才可能 |
| **6B-E3** | Ramanujan–Petersson 猜想把 1+a 压破 1.6/1.5 | `T_*(θ) = 5/8 − θ/6`（对偶证书 `(reg2)+2(diag)`），`θ: 7/64 → 0` 只把价格地板 `6.5923 → 6.4`；`a(0) = 1.7205`（地板）/ `1.7263`（实际价格）/ `1.7150`（乐观 d 包络）；`1.6` 需 `T = 0.974`，`1.5` 需 `T = 1.321 > 1`（不可能） | ⚫ 精确 | 只能靠**新的分布输入**（> 5/8）或**破奇偶的 d** |
| **6B-E4** | GRH 改善 Zhu–Chan 的 1+a 指数 | 全文零点输入只有 Siegel–Walfisz；GRH 只让阈值有效 + 改进对数误差；`L = 1/4` 的阻碍已丢弃 Hecke 损失 | 🟢 依赖表 | — |
| **6B-E5** | `Conjectures.Goldbach.ChenCoprimeShiftProducts`（492cd47）作为"新数学" | 是 GT（arXiv:2508.16400）定理 1.1 的形式化 + 使结论**变弱**的互素移位推论；条件于仓内 `FrontierNoSiegelZero`（**"无 Siegel 零点"，开放问题**，8 963 行，改编自 `openai/math`）；`δ ≲ 3×10^{−41}` | ⚫ 源码级 | 仅复用初等引理与奇异级数；定理本身不采信为无条件 |
| **6B-N1**（正面） | `T_*(θ) = 5/8 − θ/6` 的精确相图与对偶证书；`Δ` 认证复算；B13 硬核 S2 边界精确化 `1361/512`；Kloosterman 分数线索 | — | ⚫ | 见 §2.6 / §3 |

---

## 6. 复现

```bash
cd D:/hajimi/research_hub/explorations/scripts
python -I wave6b_b13_hecke_fricke.py      # 试验 A：S2 边界、中图可实现性扫描、能级表、行级账本
python -I wave6b_ramanujan_phase.py --svg <out>/wave6b_phase_diagram.svg   # 试验 B：T_*(θ) LP、a(θ)、需求表、相图
```

本轮输出：`work/wave6b_b13_hecke_fricke.out`、`work/wave6b_ramanujan_phase.out`、`out/previews/wave6b_phase_diagram.svg`；
解构材料：`work/net/`（492cd47 的 JSON、37 621 行 Lean 文件、`FrontierNoSiegelZero.lean`）、`work/lean_decon/`（子代理的解析产物）。
两个脚本均为纯标准库（`fractions` / `decimal` / `itertools` / `math`），并复用 Wave 4B 的 `tools/parity_auditor.py` 认证包络。

---

## 7. 参考文献

1. A. Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n²+1*, Forum Math. Pi 14 (2026) e8 = arXiv:2404.04239v3（Lemma G / H；短 Hecke 矩的文献源）。
2. W. Zhu, *Theorem (1+1.73307428661835795213)*, Zenodo 24653682（2026-11-29）——定理 1.1（短 Hecke 矩）、1.2（移动留数）、Prop. medium-ceiling / first-ceiling；本轮所有不等式取自其 TeX 源。
3. S. Chan, *Theorem (1+1.75) on the Goldbach Conjecture*, aiXiv:2611.000001（🟠 框架层）。
4. E. Kowalski, P. Michel, W. Sawin, *Bilinear forms with Kloosterman sums and applications*, Annals 186 (2017) = arXiv:1511.01636。
5. V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311（2026）。
6. A. Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917（2026-11-25）；同族：arXiv:2601.00292、2604.25177、2608.27732。
7. I. E. Shparlinski, *Modular Hyperbolas*, Japanese J. Math. 7 (2012) = arXiv:1103.2879。
8. L. Grimmelt, J. Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2。
9. H. Kim, P. Sarnak, *Refined estimates towards the Ramanujan and Selberg conjectures*, JAMS 16 (2003)（App. 2：`|λ_f(A)| ≤ τ(A)A^{7/64}`）。
10. J. Li, J. Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2（(1+a) 表述与筛引理）。
11. 仓内：`goldbach-work/lean/Conjectures/Goldbach/B13InnerLowFarShortLeftSaving.lean`（`:14848` 右步长、`:14873` 远区、`:11550` 尺度引理）；
    `CGandGameEngineLearner/goldbach-proofs@492cd47`（`ChenCoprimeShiftProducts.lean`）与 `FrontierNoSiegelZero.lean`。
