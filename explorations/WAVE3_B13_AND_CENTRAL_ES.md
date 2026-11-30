# Wave 3：B13 长左步长余项 / 中央例外集幂节省 —— 源码级拆解、引理路线与新工具跨范围压力测试

> 作业：`job_m78_wave3_b13_and_central_es_att_1`（claudecode / **MiniMax-M78 (max)**）· 2026-11-30
> 契约：`contract_rev=1` · 产物：`research_hub/explorations/WAVE3_B13_AND_CENTRAL_ES.md`
> 铁律遵守：两个方向动笔前均先做全网先验检索（§1.1 / §2.1，检索时间 2026-11-29/30）；
> 死路与负面结论追加至 `DEAD_ENDS_AND_EXPLORATIONS.md`（§5）。
> 配套可复现资产（全部本轮新写、纯标准库 / 纯 Lean 内核）：
> `research_hub/experiments/wave3_b13_far_region.py`、`wave3_central_es.py`、`wave3_cel_stress.py`、
> `wave3_fss_stress.py`、`wave3_fss_lean_emit.py`，输出 `wave3_*.out`，
> Lean 产物 `research_hub/experiments/lean_wave3/`（4 个文件，其中 3 个**已实际编译通过**）。

---

## 0. 结论速览（TL;DR）

| # | 结论 | 等级 |
|---|---|---|
| **A** | **B13 远乘积余项不是"一个引理的缺口"，而是三段不同性质的工作量**：(i) 薄带 `u·h ≤ 2n^{513/512}`（把已证引理的假设 `u ≤ n^{217/512}` 换成乘积界即可，**纯工程**，覆盖到 `u ≤ 2n^{0.5059}`）；(ii) 远乘积主体（需要把尺度引理**双参数化**——本轮**已在 Lean 中证明** `Wave3.B13.scale_generalised`，零 `sorry`，仅 `[propext, Classical.choice, Quot.sound]`——并把远区余项写成**单 ramp 指示核**形式，从而**消掉第二 ramp**，覆盖 `2λ+3μ < 2.6582` 的整个子域）；(iii) 硬核 `u ∈ (n^{0.46–0.58}, n^{0.6654}]`（`λ = log u/log n`），**现有技术不可达**。 | ⚫ 本轮源码级 + Lean 证明 + 数值 |
| **B** | 硬核的精确归约：远区余项在 `g·h > 2n^{1+3/8192}` 下 `C(n,g,h) ∈ {0,1}`，即 `1_{r ≤ n/u} − n/(u h')`，是**模双曲线在双曲区域内的带权点计数**；要闭合它需要**双线性 Kloosterman/指示核和的平方根抵消**（`‖Σ‖ ≪ (AS)^{1/2+ε}`）。文献最优（KMS 2017 Type II / BFKM / Shparlinski–Zhang / Blomer–Pascadi 2026）在该范围只给 `n^{-0.035}` 级别节省，**需要 `n^{-0.24}`**。等价重述（Titchmarsh 型和 / Chowla 型两点相关）**无条件同样开放**（Titchmarsh 幂节省误差与 Siegel 零点挂钩，Drappeau；GRH 下 Drappeau 有幂节省）。 | 🟢 文献 + ⚫ 本轮推导 |
| **C** | **中央例外集幂节省**的最优已知界（先验检索）：无条件 `E(X) ≪ X^{0.72}`（Pintz 2018，δ=0.28）、`E(X) = O(X^{7/10})`（Zhao 2025/26，**隐常数无效**）；GRH `X^{1/2}log³X`（Goldston）；**中央权 `1_{[n/3,2n/3]}` 版本未检索到任何已有幂节省结果**。本轮给出可形式化的四步引理设计（`T2-L1` **已在 Lean 中证明**，`T2-L2/L3` 为显式假设，`T2-L4` 为 Bessel 装配），并指出仓内 `AlmostAllExceptionDensity` 的 sup 型框架**假设强度等价于 1+1 本身**，不能作为幂节省路线。 | 🟢 文献 + ⚫ 本轮 |
| **D** | **CEL 跨范围压力测试**（本机实测）：Lean 4.36.0 内核吞吐 ≈ **5×10⁴ 次 Nat 加法/秒**；朴素列表编码下"素数表**完备性**内核复核"在 `P=1024` 需 36.7 s、`P=4096` **超过 30 min 未完成（已中止）**；只复核"表内皆素数 + 包络不等式"则 `P=65536`（6 542 个素数）194 s 可过。**结论：K2 式 SWAR/位掩码编码是必须的**；负向测试（把上界减 1）内核**正确拒绝**（exit 1）。 | ⚫ 本轮实测 |
| **E** | **FSS 跨尺度压力测试**：`σ₂*` 在 `M=4…16` 与 `(z,y)` 变动下稳定在 **0.024629**；K2 标定下 `Φ₂` 是**精确有理数 `143/25000`**，`1/41 < σ₂* < 1/40` 已写成 Lean 定理（`FSS_Cert.lean` 编译通过）；标定 ±10% 使 `σ₂*` 在 `−0.41…0.45` 间摆动（**模型不确定性远大于 LP 结构差异**）。**更重要的是：有限 N 精确计数暴露了 Track B 原型的一个模型错误**——B/半素数质量漏了因子 `c_V·e^γ ≈ 1.4958`（命中项在对数权 A-单位下贡献 `Λ ≈ log N`，命中概率是 `V_N(z)·e^γ·log z/log N`），B 的被积函数也应是 `log(2−3x)/(x(1−x))` 而非 `log(3(1−x))/x`。修正后（精确命中数/模型 = 1.13 / 1.41 / 1.32，原型为 0.147 / 0.152 / 0.122）：`σ₂* = 0.016465 < 1/60`、`σ_B = 4.13`、**sharp 区域 `σ_U ≤ 0.9216 < 1`**——即"即便 B 侧与半素数侧都取到完美上界，U 侧也必须低于平凡下界 1"，结论比原型更负。 | ⚫ 本轮（Lean 定理已核） |
| **F** | 工具评估：**CEL 值得演化为通用库**（接口草案 `CEL_Interface.lean` 已编译通过，函数式 API + 列表证书 + `check → Sound` 定理，零 Mathlib）；**FSS 值得作为"奇偶预算"诊断器保留**（但其结论对标定常数敏感，只能作定性/半定量工具）；FFSS/ADG 维持 Track B 结论（沙盒/负面判据），不值得继续投入形式化。 | ⚫ 本轮 |

---

## 1. 靶点 T1：B13 远乘积·长左步长余项

### 1.1 先验检索闸门记录（2026-11-29/30）

| # | 检索方向 | 命中 | 对本轮的影响 |
|---|---|---|---|
| S1 | 模双曲线矩形点计数 | Shparlinski《Modular Hyperbolas》[arXiv:1103.2879](https://arxiv.org/abs/1103.2879)（🟢 Japanese J. Math. 7 (2012)）：**定理 13 / 式 (10)**：矩形内点数 `= φ(m)/m²·XY + O(m^{1/2+o(1)})`；综述明言"对 `XY < m^α`（固定 `α<3/2`）给出非平凡界**现有技术做不到**"。仓内源码注释引用的正是这一条。 | 证实仓内 `innerLowFarAtom` 的"锯齿 + Weil"路线是该问题的标准强界；也证实**硬核区无现成升级** |
| S2 | 双线性 Kloosterman 和 | Kowalski–Michel–Sawin（🟢 Annals 186 (2017)，[arXiv:1511.01636](https://arxiv.org/abs/1511.01636)）Type II：`Σ ≪ p^ε‖α‖₂‖β‖₂(MN)^{1/2}(M^{-1/2}+(MN)^{-3/16}p^{11/64})`（`M ≤ N p^{1/4}`）；Type I；BFKM Prop. 3.1（`k=2` 稍强）；Shparlinski [arXiv:1608.06160](https://arxiv.org/abs/1608.06160) 引 BFKM Thm 6.1：`(‖A‖₁‖A‖₂)^{1/2}M^{1/12}N^{7/12}p^{3/4+o(1)}`（`MN ≤ p^{3/2}`, `M ≤ N²`）；Shparlinski–Zhang [arXiv:1601.05123](https://arxiv.org/abs/1601.05123)（🟢 Acta Arith. 176）`S_q(1_I) ≪ (MN+q)q^{o(1)}`；Blomer–Pascadi [arXiv:2607.24311](https://arxiv.org/abs/2607.24311)（🟡 2026，任意模数，临界范围 `c^{-1/32}`） | **定量确认硬核不可达**：见 §1.5 的指数表 |
| S3 | Möbius × Kloosterman | Liu–Shparlinski–Zhang [arXiv:1612.05905](https://arxiv.org/abs/1612.05905)（素数幂模、素数参数）；Macourt–Shparlinski [arXiv:1903.10070](https://arxiv.org/abs/1903.10070)（有限域） | 第二 ramp 的"短变量是素数 q"结构**没有**可用的 Möbius/Kloosterman 抵消定理 |
| S4 | Titchmarsh 除数问题 | Fouvry 1985（🟢 J. reine angew. 357）+ BFI 1986（🟢 Acta Math. 156）：**无条件误差 `O_A(x(log x)^{-A})`**；Drappeau（🟢 [arXiv:1504.05549](https://arxiv.org/abs/1504.05549)）：**任何更好的误差都会立刻改进对 Siegel 零点的认识**；**GRH 下**才有幂节省 `O(x^{1-δ})`；Assing–Blomer–Li（🟢 Adv. Math. 393 (2021)，[arXiv:2005.13915](https://arxiv.org/abs/2005.13915)）确认 `x(log x)^{-A}` "in a sense the best we can hope for" | 远区余项的"除数型"重述（§1.6）**无条件无幂节省**；GRH 下是可能的条件路线 |
| S5 | Lean 形式化现状 | 未检索到 Titchmarsh 问题 / 色散方法的任何 Lean 形式化；BV 在 Mathlib 中仍缺（PrimeGapsLib 把 BV 作为**假设**；OpenAI `math` 仓库 2026-10 声称已证 BV——本库立场：**未独立构建 = 未采信**） | 任何"色散方法"路线都是**多年期工程**，不能作为 Wave 3 的可交付 |

### 1.2 区域几何（全部取自 `goldbach-work/lean/Conjectures/Goldbach/B13InnerLowFarShortLeftSaving.lean`）

记 `λ = log g / log n`（左步长指数）、`μ = log h / log n`（右步长指数）、`x = log d₀ / log n`（左因子 `i.1` 的指数）。

| 对象 | 源码 | 取值 |
|---|---|---|
| 左项 `X n` | `:14803` | `i = (i.1, i.2)`，`i.1 ∈ (U, B₁] = (n^{1/16}, n^{1/4}]`，`i.2 ∈ [1,n]`，`g = i.1·i.2 ∈ (n^{3/10}, n]` |
| 左权 `w n i` | `:14806` | `(Σ_{d | i.1, d>U} μ(d)) · FPrime(PL, i.2)`，`PL = n^{1/96}`；`FPrime(P,m) = Σ_{p | m, p>P, m/p>P} μ(m/p)·Λ(p)` |
| 右项 `longLow n` | `:14848` | `j = (q, b)`，`b ∈ (U, min(n,K)]`，`K = n^{33/64}`，`q ≤ min(U, n/b)` 素数、`q ∤ n`，`h = b·q > stepCap = U·n^{111/256} = n^{127/256}`；权 `−μ(b)·Λ(q)` |
| 门 `lowKept` | `:14860` | `g ≤ n^{511/768}`，`g > n^{27/64}`，`originalInside`（`stepCap² < gh`、`gcd(g,h) ≤ n^{1/4096}`、`gh > 2n^{4097/4096}`、`gh > n^{8191/8192}`、`gcd(h,n) ≤ n^{1/128}`、`gcd(g,n) ≤ n^{1/2048}`），`keepLow`（排除 `h ∈ (n^{515/1024}, n^{535/1024}]` 等），`squareFree` |
| 远区 `farCount` | `:14873` | `lowKept ∧ gcd(g,h) | n ∧ ¬(g·h ≤ narrowProduct = 2n^{1+3/8192})` → `C(n,g,h) − gcd(g,h)·n/(g·h)`，并带 `diagonal` 门与**已证门 `g ≤ ⌊n^{217/512}⌋`** |
| `C(n,g,h)` | `:14871` | `#{t ∈ [1,n−1] : g | t, h | n−t, t, n−t > n^{63/64}}` |

**未证靶点** = 把 `farCount` 的门换成 `⌊n^{217/512}⌋ < g`。等价地，在
`g ∈ (n^{217/512}, n^{511/768}]`、`h ∈ (n^{127/256}, n^{37/64}] \ (n^{515/1024}, n^{535/1024}]`（`g ≤ n^{21/32}` 时）、`g·h > 2n^{1+3/8192}` 上证明 `saving`。
即 **`λ ∈ (0.42383, 0.66536]`、`μ ∈ (0.49609, 0.578125]`、`λ + μ > 1.000366`**。

### 1.3 已证链尾的证明骨架（file:line）

```
farCount  --(inner_low_far_short_left_count_eq_bulk_and_edge :14652)-->  BulkRaw + edge
          --(inner_low_far_short_left_bulk_saving :14740, short_left_far_not_diagonal :14719)-->  Bulk
          --(inner_low_far_short_left_count_saving :14603, short_left_far_bad_discrepancy_eq :14409)
              = broad(¬weilNearLeftKept)  +  bad-count + bad-volume
broad     --(short_left_far_ramps_eq_discrepancy :14019)
              = ramp₁ + ramp₂ + boundary
ramp₁     --(short_left_far_first_eq_window_sum :13570 → short_left_inverse_ramp_saving :11992
              → norm_short_left_inverse_ramp_row_le :11941
              → norm_inner_low_short_left_inverse_ramp_window_le :11739
              → norm_gated_short_left_inverse_ramp_le :11636
              → weil_short_left_inverse_ramp_scales :11550)
ramp₂     --(short_left_far_second_ramp_saving :14002 → norm_short_left_far_reverse_weil_window_le :13645
              → weil_reverse_near_scales :12759)
boundary  --(short_left_far_boundary_saving :14309)   绝对值，n^{1/4096−27/64} 因子
bad       --(short_left_far_bad_count_saving :14125, short_left_far_bad_volume_saving :14220)
```

核心恒等式（本轮数值复核通过，§1.7）：`full_progression_pair_count_eq_centered_ramps`（`:12493`）+
`symmetric_count_main_eq_unreduced`（`:12466`）+ `symmetric_low_residue_decomposes`（`:12433`）给出

```
#{t ∈ [1,n−1] : g | t, h | n−t}
      = ramp_{h'}(z·g⁻¹ − 1) + ramp_g(z·h'⁻¹ − 1) + d·( n/(g h) − 1/(2g) − 1/(2h) )
```
（`d = gcd(g,h)`、`g' = g/d`、`h' = h/d`、`z = n/d`、`ramp_m(r) = (m−1)/(2m) − (r mod m)/m`）。
因此 `atom = ramp₁ + ramp₂ − boundary`，其中 `ramp₁` 的模数是右步长 `h'`，`ramp₂` 的模数是左步长 `g'`。

Weil 行界（`norm_gated_inverse_ramp_le_weil_row :9071`）：对 `I ⊆ [1,A]`（与模数互素）、`J ⊆ (0,S]`（`S ≤ m`）、`|α| ≤ T`、`|β| ≤ TL`，

```
‖ Σ_{a∈I} Σ_{b∈J, lo(a)<b≤hi(a)} α(a)β(b)·ramp_m(c·a⁻¹b⁻¹ − 1) ‖
      ≤ 3·T⁴L³·( S·√A + A·√S·(m·gcd(m,c))^{1/4} ) .
```

尺度引理 `weil_short_left_inverse_ramp_scales`（`:11550`）在 **`S·M·D² ≤ 2N^{1+1/512−x}`、`M ≤ N^{37/64}`、`A ≤ N^{x+17/4096}`、`G ≤ N^{1/2048}`、`x ∈ [31/512, 31/256]`** 下给出
`M·D·(S√A + A√S(MG)^{1/4}) ≤ 4N^{2047/2048}`。窗口引理把 `M·D` 认作右步长 `h`，于是**行界天然带 `1/h`**，全 `h` 求和只付 `T⁹L⁵·log n`。

> **关键观察（本轮最重要的源码级发现）**：窗口引理里 `rShort : r₀ ≤ n^{217/512}` **只在一处被使用**——
> `:11857-11870` 的 `rp : r₀·m ≤ 2N^{1+1/512}`（`217/512 + 37/64 = 513/512`）。
> 也就是说，已证引理真正需要的不是"左步长短"，而是**乘积界 `u·h ≤ 2n^{513/512}`**。

### 1.4 指数记账与相图

把 `S ≈ u/(d₀·gcd)`（左余因子长度）、`A ≈ d₀`、`M ≈ h`、`G ≤ n^{1/2048}` 代入。记 `ρ = log_N(S·M·D²)`：
`ρ = 1 + 1/512 − x`（薄带，K2 假设）或 `ρ = λ + μ − x`（远区真实值）。

```
diag = ρ + x/2 + 17/8192                    （S·√A 项）
off  = x + 17/4096 + ρ/2 + 3μ/4 + 1/8192    （A·√S·(MG)^{1/4} 项）
行界 = n^{max(diag,off)} / h ，  全局 = n^{max(diag,off)}·T⁹L⁵·log n
```

| 场景 | 条件 | 可行（指数 < 1）区域 | 覆盖的 `λ` 上限 |
|---|---|---|---|
| **S0 已证** | `λ ≤ 217/512` 且 `λ+μ ≤ 1+1/512` | 远区只剩 `μ > 0.5766` 的一条窄带（`λ ∈ (0.4222, 0.4238]`） | 0.4238 |
| **S1 薄带**（把 `rShort` 换成乘积界） | `λ+μ ≤ 1 + 1/512` | 46/48 格可行，最优指数 0.9417 | **0.5059**（`μ = 127/256`） |
| **S2 广义尺度引理 + 指示核**（消掉第二 ramp） | `λ − x ≤ μ`，`diag,off < 1` | `2λ + 3μ < 2.6582`（4 762/49 344 格） | `μ=0.4987`: **0.579**；`μ=0.5704`: 0.468 |
| **S2c 第二 ramp**（模数 `u`，q-切 `n^{1/16}`） | `s = 37/64 − 1/16` | `λ < 1 − s − 1/32` | **0.4531** |
| **S2b 第二 ramp**（q-切 `n^{1/24}`，仓内现值） | `s = 37/64 − 1/24` | `λ < 0.4323` | 0.4323 |
| **S4 两 ramp 同时**（保持仓内两 ramp 架构） | S2 ∧ S2c | 715/49 344 格 | 0.452 |
| **S3 平方根抵消**（猜想 BKS） | — | 全域 | 0.6654（全部） |

（数值由 `wave3_b13_far_region.py` 的 `[C]` 段在 `λ×μ = 48×32` 网格、`x ∈ {k/256 − 1/4096 : k=16..63}` 上逐格计算；ASCII 热图见 `wave3_b13_far_region.out`。）

**两条可立即执行的结论**

1. **薄带（S1）是纯工程**：把 `norm_inner_low_short_left_inverse_ramp_window_le`（`:11739`）与
   `norm_short_left_far_reverse_weil_window_le`（`:13645`）的假设 `rShort` 换成 `r₀·m ≤ 2n^{1+1/512}`，
   并让 `shortLeftFarRightUpper` 依赖 `u`（`hi(u) = min(n^{37/64}, 2n^{513/512}/u)`）。覆盖 `u ≤ 2n^{0.5059}`。
2. **远区主体（S2）需要两件事**：
   - **双参数尺度引理**——本轮**已在 Lean 中证明**（`lean_wave3/WAVE3_B13_ScaleGeneralised.lean`，
     `scale_generalised`：把 `ρ`、`μ` 换成自由参数；`scale_short_left_recovered` 复现原 `2047/2048` 结论；
     `scale_far_example` + `scale_far_example_exponents` 给出相图算例 `115967/122880`、`24425/24576 < 1`；
     `#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`，`lean` 退出码 0）；
   - **指示核**：远区 `g·h > 2n^{1+3/8192}` 时 `lcm(g,h) = gh/d > n`，故 `C(n,g,h) ∈ {0,1}`，且
     `atom = 1_{r ≤ n/g} − n/(g h')`（`r = z·g'^{-1} mod h'`，`n/g < h'/2`）。
     这**只用到第一 ramp 的模数 `h'`**，第二 ramp 整个消失。指示核的 Fourier 系数
     `c_k = (1/m)Σ_{r ≤ X} e_m(−kr)` 满足 `|c_k| ≤ min(X/m, 1/(2|k|))`，与 ramp 核同型，
     因此 `norm_gated_inverse_ramp_le_of_prefix_bounds`（`:8084`）的"前缀界"假设可逐字复用。

**硬核**：指示核 + 广义尺度引理覆盖 `2λ + 3μ < 2.6582` 之外的区域，即
`λ > (2.6582 − 3μ)/2`（`μ=0.5 → λ > 0.579`；`μ=0.55 → λ > 0.504`；`μ=0.578 → λ > 0.462`）且 `λ ≤ 0.6654`。
这是远区中**按对数尺度计的大部分**（`(n^{0.6654} − n^{0.579})/n^{0.6654} → 1`），不能当作"尾部"忽略。

### 1.5 硬核为什么不可达（定量）

硬核区每个 `(g,h)` 对的余项是 `1_{r ≤ n/g} − n/(g h')`，即**模 `h'` 的双曲线上、落在 `[1, n/g]×[1,1]` 的点数的带权中心化**。
需要的界（`T²L²` 省略）：

```
‖ Σ_{a ≤ A} Σ_{b ≤ S} α(a)β(b)·(1_{c ā b̄ mod m ≤ X} − X/m) ‖  ≪  (A·S)^{1/2+ε}
```
其中 `m = h' ≈ n^{0.496–0.578}`、`A ≈ d₀ ≤ n^{1/4}`、`S ≈ g/d₀`（可达 `n^{0.6}`），即 `A·S ≈ g ≈ m^{1.0–1.3}`。

| 工具 | 给出 | 相对平凡界的节省（本区） | 需要 |
|---|---|---|---|
| Weil 行界（仓内现成） | `S√A + A√S·(mG)^{1/4}` | 行指数 `off = x/2 + (λ+μ)/2 + 3μ/4 + 0.0043`，`λ=0.6, μ=0.5, x=0.246` 时 **1.052 > 1** | `< 1` |
| KMS 2017 Type II | `A^{1/2}S + (AS)^{13/16}m^{11/64}` | `13λ/16 + 11μ/64 = 0.5406+0.0898 = 0.630`（行）；乘 `1/h` 归一后仍 `> 1`（`m·(AS)^{13/16}m^{11/64}`） | 需 `n^{-0.24}`，实际 `n^{-0.035}` |
| BFKM Thm 6.1（Shparlinski 引） | `(‖A‖₁‖A‖₂)^{1/2}M^{1/12}N^{7/12}p^{3/4}` | 更弱 | — |
| Blomer–Pascadi 2026 | 平凡界 × `c^{-1/32}`（`N ≈ √c`） | `n^{-0.018}` | — |
| Shparlinski 定理 13（无权点计数） | `φ(m)/m²·XY + O(m^{1/2+o(1)})` | 误差 `m^{1/2}` **小于**主项（本区 `X = n/g ≥ m^{1/2}`），但**无带权版本** | 带权版 |
| **猜想 BKS**（平方根抵消） | `(AS)^{1/2+ε}` | 行指数 `λ/2 ≤ 0.333` ✓ | **开放** |

> 结论与 Shparlinski 综述的判断一致（"对 `XY < m^α`（`α<3/2`）的非平凡界现有技术做不到"），
> 也与 Wave 2 审计"平衡子带是三种工具全失效区"的判定一致——但本轮把"失效"精确到了**指数差 0.24** 与**具体定理编号**。

### 1.6 两种等价重述（均无现成无条件幂节省）

把 `1_{∃t}` 对 `h` 求和（`t = g·s`，`g·s ≡ n (mod h)`，`g·s ≤ n`）：

```
farCount = Σ_{g} w_g Σ_{s ≤ n/g} [ Σ_{h | (n − g s), h = q·b ∈ 带} −μ(b)log q ]  −  密度项
        = Σ_{g s ≤ n} W(g)·Λ̃(n − g s)  −  密度项
```

* **Titchmarsh 型**：`Λ̃` 是截断的 `Λ_{≤U} * μ_{带}`。无条件最优误差 `O(x(log x)^{-A})`（Fouvry 1985 / BFI 1986），
  且 Drappeau 证明**任何幂节省都会改进 Siegel 零点**；**GRH 下** Drappeau 有 `O(x^{1-δ})`。
* **Chowla 型**：`W(g)` 是 `μ_{≤U} * Λ_{>PL}` 型截断权，`Λ̃` 是 `Λ * μ` 型截断权，两点加性相关
  `Σ W(g)Λ̃(n − g s)` 在 `μ`-权未截断时退化为 `Σ_{p ≤ n} 1_{n−p=1}`（平凡），截断后是**奇偶障碍的最纯形式**。
* 密度项 `n·(Σ_g w_g gcd/g)·(Σ_h λ_h/h)` 可用 `Σ μ(b)/b ≪ e^{−c√log}`、`Σ μ(d)/d`（PNT 级）压到 `o(n)`——
  这与仓内 `short_left_far_bad_volume_saving`（`:14220`）用绝对值 + `n^{-1/2048}` 的做法相比是**更强**的输入。

### 1.7 数值验证（`wave3_b13_far_region.py`）

* **[A] 恒等式复核**：4 000 组随机 `(n,u,h)`（`gcd | n`），CRT 直接计数 vs 仓内 ramp 公式 **0 处不一致**；
  未截边 atom ∈ (−1, 1]，`max|atom − 1/2| = 1.4488`（均值 1/2，与"锯齿 + 主项"分解一致）。
* **[B] 远区玩具和**（真实 Type-I×I / Type-II 权，`gcd | n`，`U` 取 `max(5, n^{1/16})` 以避免小 `n` 退化）：

| `n` | 配对数 | `|S|` | `Σ|项|` | `|S|/n` | 抵消比 |
|---|---|---|---|---|---|
| 10⁴ | 178 | 3.876 | 169.7 | 3.9×10⁻⁴ | 43.8 |
| 10⁵ | 13 830 | 144.6 | 16 908 | 1.45×10⁻³ | 116.9 |
| 10⁶ | 490 055 | 812.3 | 651 821 | 8.1×10⁻⁴ | **802.5** |

  抵消比随 `n` 增长（43.8 → 116.9 → 802.5），与"平方根级抵消"一致，但这是有限尺度证据，**不是证明**。

### 1.8 T1 引理路线图（可提交/可形式化）

| 编号 | 引理 | 类型 | 状态 |
|---|---|---|---|
| **B13-W3-1** | 薄带版 `short_left_inverse_ramp_saving`：把 `rShort` 换成 `r₀·m ≤ 2n^{1+1/512}`，`hi` 依赖 `u` | 纯工程（改假设 + 重排 `shortLeftFarRightUpper`） | 设计完成，未写 Lean |
| **B13-W3-2** | 双参数尺度引理 `scale_generalised` | 纯实数指数记账 | ✅ **已证**（Lean，`lean_wave3/WAVE3_B13_ScaleGeneralised.lean`） |
| **B13-W3-3** | 指示核 `centeredIntervalIndicator m X r = 1_{r mod m ∈ [1,X]} − X/m` 的前缀界引理 | Fourier 系数估计（同 ramp 核） | 设计完成，未写 Lean |
| **B13-W3-4** | 远区装配：`farCount = Σ w·λ·(1_{r ≤ n/g} − n/(g h')) + 密度项`，密度项用 PNT 级 `Σμ(b)/b` | 组合 + 已知 PNT 输入 | 设计完成 |
| **B13-W3-5** | 硬核 = 猜想 BKS（双线性指示核和平方根抵消）的直接推论 | **开放猜想** | 建议作为"条件性缺口"登记 |
| **B13-W3-6**（备选） | GRH + Drappeau 型 Titchmarsh 幂节省 ⟹ 远区 `o(n)` | 条件性 | 仅作条件路线记录 |

---

## 2. 靶点 T2：中央哥德巴赫例外集的幂节省

### 2.1 先验检索闸门记录

| 结果 | 界 | 状态 |
|---|---|---|
| van der Corput / Čudakov / Estermann 1937–38 | `E(X) ≪_A X(log X)^{-A}` | 🟢 |
| Montgomery–Vaughan 1975 | `E(X) ≪ X^{1−δ}`（δ 有效但未显式） | 🟢 |
| Chen–Pan / Chen / Chen–Liu 1980s | δ = 0.01 → 0.05 | 🟢 |
| Li 1999/2000 | δ = 0.079 → 0.086 | 🟢 |
| Lu 2010 | `X^{0.879}`（δ = 0.121） | 🟢 |
| **Pintz 2018** [arXiv:1804.09084](https://arxiv.org/abs/1804.09084) | **`E(X) < X^{0.72}`（δ = 0.28）**，用显式主弧公式保留近 1 零点 | 🟡 预印本（被 Bhowmik–Grimmelt 综述与多篇 2022–2026 论文当作"当前最优显式 δ"引用） |
| **Zhao** [arXiv:2511.05631](https://arxiv.org/abs/2511.05631)（AMSS，2025-11，v2 2026） | **`E(X) = O(X^{7/10})`，隐常数无效**；同法给 `P(q) = O(q⁵)` | 🟡 预印本 |
| 自出版/未评审后续 | `23/33+ε`（goldbach-nine.vercel.app）、`183/263+ε`（Zenodo 22049141，Sicheng Zhou） | 🔴 **不采信**（自出版/未评审） |
| Bhowmik–Grimmelt 综述 [arXiv:2607.27282](https://arxiv.org/abs/2607.27282)（Analysis Mathematica 2026） | 综述 + 全显式主弧公式；`Re ρ ≤ Θ < 3/4` 时 `E ≪ X^{2Θ−1/2+ε}` | 🟢/🟡 |
| Hardy–Littlewood / Goldston 1992（GRH） | `X^{1/2+ε}` / `X^{1/2}log³X` | 🟢 |
| Pintz–Althöfer [arXiv:2610.15559](https://arxiv.org/abs/2610.15559)（2026-10） | 共同零自由半平面下 `X^{7/12+ε}`；`H_θ` 下 `X^{g(θ)+ε}`，`g(θ)=θ(5−4θ)/(2(2−θ))` | 🟡，且**依赖"OpenAI mathematics release 的 7/8 定理"这一未核验输入** |
| Li–Liu [arXiv:2610.26756](https://arxiv.org/abs/2610.26756)（2026-10） | 准 RH（`Θ<11/12`）下 `E_±(N) ≪ N^{1/2}(log N)^{100}` | 🟡 |
| Grimmelt 2022 | 短区间 `H ≥ X^{7/12+ε}`：除 `O(H log^{-A}X)` 外皆 Goldbach 数 | 🟢 |
| **中央权 `1_{[n/3,2n/3]}` 版本的幂节省** | **未检索到任何结果**（"almost equal summands" 文献只覆盖 Waring–Goldbach 或条件性短区间） | — |

### 2.2 源码级现状

* `H n`（`BeaumontCentralGapDensity.lean:10714`）`= #{p ≤ n : p, n−p 素数, n ≤ 3p ≤ 2n}`，即 `p, n−p ∈ [n/3, 2n/3]`。
  本轮数值复核恒等式 `H = R − 2·#{p < n/3}`（`p = n/2` 两侧各计一次，**无需对角修正**）：`X=4000` 全对。
* 已证邻居：`BeaumontCentralGapDensity`（双漏密度 0）、`BeaumontOneSidedHoleCluster`（每 `√X` 窗单漏 `o(√X)`）、
  `BeaumontAlternateNormalShift`、`BeaumontScaledDeletionSurvival`——**全部只有"密度零"，没有定量指数**。
* **`AlmostAllExceptionDensity.lean`（481 行，无 sorry）不能用作幂节省路线**（本轮审计结论）：
  其结论是 `|bad|·(cX)² ≤ U²·Σ w²`，其中 `U` 是**劣弧逐点 sup 界**。若 `U ≤ X^{1/2−ε}`，
  则对**每个** `n` 有 `R(n) ≥ cX − X^{1−2ε} > 0`——即**假设强度等价于 1+1 本身**。
  幂节省只能走 **L²（四阶矩）路线**（Montgomery–Vaughan）。

### 2.3 引理设计（`lean_wave3/WAVE3_T2_LemmaDraft.lean`）

| 编号 | 内容 | 状态 |
|---|---|---|
| **T2-L1** | 几何分块：取 `r ≥ 2`，块 `[X r^j, X r^{j+1})`，`I_j = [⌈X r^{j+1}/3⌉, ⌊2X r^j/3⌋]`。对块内任意 `n`，`#{p, n−p 素数 : p ∈ I_j} ≤ H n` | ✅ **已证**（Lean，零 sorry） |
| **T2-L2**（假设 `MajorLower`） | 块生成函数 `S_j(t) = Σ_{p ∈ I_j} log p·e(pt)` 的主弧部分 `≥ c·X`（`c = 𝔖_min·(1−1/r)/3` 量级）；输入：Siegel–Walfisz + 偶数奇异级数下界 `𝔖(n) ≥ 2C₂ > 0`（无条件） | 假设（需 SW；仓内 `siegelWalfisz` 是全仓第一审计风险） |
| **T2-L3**（假设 `MinorFourth`） | 劣弧四阶矩 `∫_m |S_j|⁴ ≤ U² Σ w_j²`（Bessel + Parseval，`AlmostAllExceptionDensity` 的私有引理对权 `w` 是泛型的） | 假设 |
| **T2-L4** | 装配：`#{n ∈ 块 : H n = 0} ≤ U² Σ w_j²/(cX)²`（把 `AlmostAllExceptionDensity` 逐字重放，权换成 `blockWeight`） | 陈述草案（`sorry`） |
| **T2-target** | `∃ δ C > 0, ∀ X ≥ 2, #{n ∈ [X,2X] 偶 : H n = 0} ≤ C X^{1−δ}` | 陈述草案（`sorry`） |

**为什么这条路是"工程而非新数学"**：块内 `S_j` 的权是 `1_{I_j}`（固定比例区间），MV/Pintz 的
`∫_m |S|⁴` 估计对任意光滑/分段常数权成立；中央权只是把 `[1, 2X]` 换成 `I_j`。
**真正的难点**是 T2-L2 中 Siegel 零点对主弧下界的影响（Pintz 的"广义例外零点 → 显式次主项"）。
**先做哪个**：先证 `δ` 为任意小的版本（只需 `∫_m |S_j|⁴ ≪ X^{3−2δ}`，即 MV 的零点密度输入），
不要一开始追求 0.28/0.30。

### 2.4 数值验证（`wave3_central_es.py`）

* **[A]** `X=4000, K=8`：恒等式 `H = R − 2#{p<n/3}` **0 错**；分块下界 `#{p,q ∈ I_j : p+q=n} ≤ H(n)` **0 违例**（6 块）。
* **[B]** `E_c = E = 0`（`X ≤ 2·10⁴`），`min H` 随 `X` 增长（14 → 24 → 46 → 80）；
  中央主弧余量 `max|minor_c|/major_c = 0.482 → 0.412`（随 `X` 下降），`min H/major_c ≈ 0.52–0.59`。
* **[C] 四阶矩路线**（理想化主弧 `𝔖(n)·|I_j ∩ (n−I_j)|`）：

| `X` | 实际零点数 | `Σ|minor|²` | `min major` | **Bessel 界** | `max|minor|/major` |
|---|---|---|---|---|---|
| 4 000 | 0 | 2.549×10⁸ | 1 104.3 | **209.0** | 0.538 |
| 10 000 | 0 | 2.000×10⁹ | 2 754.7 | **263.5** | 0.512 |
| 20 000 | 0 | 1.131×10¹⁰ | 5 511.5 | **372.4** | 0.472 |
| （对照）非中央 4 000 / 10 000 / 20 000 | 0 | 1.573×10⁹ / 1.461×10¹⁰ / 8.523×10¹⁰ | — | 56.2 / 83.7 / 122.1 | — |

  Bessel 界随 `X` 的经验指数 `log(372.4/209.0)/log 5 ≈ 0.36`（中央）、`log(122.1/56.2)/log 5 ≈ 0.41`（非中央）——
  数值上四阶矩路线给出的界远小于任何 `X^{1−δ}`，**与"幂节省可期"一致**（有限尺度证据，不是证明）。

---

## 3. Track B 新工具的跨范围压力测试与 Lean 4 接口草案

### 3.1 CEL（可认证倒数素数包络格）

**设计**（`wave3_cel_stress.py`）：对 `P = 2¹⁰ … 2¹⁸` 的阶梯，
(i) 用精确 `Fraction` 构造 `Σ_{p ∈ cell} 1/p` 的包络（`p ≤ P` 精确，`p > P` 用一侧 Mertens 尾界
`Σ_{x₀ ≤ p < b} 1/p ≤ log(log b/log x₀) + 1/(x₀ log x₀)`）；
(ii) 发射 **Lean 4 内核证书**（零 Mathlib、零 `native_decide`、零浮点）：表内素性（试除到 `√P`）、
严格递增、（`P ≤ 1024`）完备性、逐胞腔 `⌊10⁶/p⌋` 求和的上下包络、格闭包（join/meet）；
(iii) 实际调用 `lean` 计时；(iv) 负向测试。

**实测结果**（本机，Lean 4.36.0）：

| `P` | 胞腔 | `#primes` | 文件 | `lean` 用时 | 退出码 | 公理 |
|---|---|---|---|---|---|---|
| 1 024（**含完备性** `∀ n ≤ P, n ∈ primes ↔ prime n`） | 8 | 172 | 2.7 KB | **36.7 s** | 0 | `[propext]` |
| 4 096（含完备性） | 10 | 564 | 5.0 KB | **> 30 min，中止** | — | — |
| 4 096（仅表内素性 + 包络） | 10 | 564 | 5.0 KB | 8.1–11.2 s | 0 | `[propext]` |
| 16 384 | 12 | 1 900 | 13.6 KB | 31.4 s | 0 | `[propext]` |
| 65 536 | 14 | 6 542 | 45.5 KB | 194.4 s | 0 | `[propext]` |
| 262 144 | 19 | 23 000 | — | 运行 > 1 h 未完成（见正文结论 1） | — | — |
| 负向测试（`envHi[0] := 精确和 − 1`） | — | — | — | — | **1（内核正确拒绝）** | — |

* **内核吞吐基准**：`10⁶` 次 `Nat` 加法（`List.range` foldl 与结构递归两种写法）分别 21.5 s / 21.6 s
  ⇒ **≈ 5×10⁴ 次基本内核操作/秒**（本机）。`List.contains` 在内核中每比较约 150 µs。
* **结论 1**：朴素"列表 + 试除"编码下，**完备性复核的代价是超线性的**（`P=1024` 27 s → `P=4096` > 30 min），
  K2 的 SWAR/位掩码编码（9.95M 素数）**不是优化而是必需**。
* **结论 2**：包络本身几乎免费——**表内素性 + 逐胞腔不等式**在 `P=65536` 只要 194 s，且**负向测试通过**（不是"空真陷阱"）。
* **结论 3（数学）**：一侧 Mertens 尾界**太弱**：`P=4096` 时胞腔 `[4096,8192)` 的 `hi = 0.08004` 而真值 ≈ `0.0463`
  （相对宽度 100%）。建议改用**两侧**显式 Meissel–Mertens 界（仓内已有 `0.261497 ≤ M₀ ≤ 0.261498` 的已核验 cut
  `Conjectures.Cuts.Task85114118dc81d4060436fad7`）+ Dusart 型 `|Σ_{p≤x}1/p − log log x − M| ≤ 1/(2 log²x)`，
  可把该胞腔宽度压到 `~1.5×10⁻²`（提升约 5 倍），且仍是纯有理数。

**Lean 4 接口草案**（`lean_wave3/CEL_Interface.lean`，**已编译通过，退出码 0**）：
两层设计——函数式 `Env`（`Valid`/`Sound`/`join`/`meet`/`add`/`scale` + 全部保持性定理，**已证**）
与列表式 `Cert`（`check : Cert → Bool` + **已证** `Cert.sound_of_check : check c = true → c.Sound`），
外加一个 `decide` 通过的小实例。公理仅 `[propext]` / `[propext, Quot.sound]`。
**注意**：`meet` 的良构性需要"两包络有公共被包函数"（`meet_valid_of_sound`）——这是本轮在写接口时发现并修正的语义陷阱。

### 3.2 FSS（有限单纯形筛）

**跨尺度结果**（`wave3_fss_stress.py`，M ≤ 8 用精确有理数单纯形，M ≥ 10 用浮点 Bland 单纯形）：

| 变体 | `Φ₂`（LP 最优） | `σ₂* = Φ₂/T̂₂` |
|---|---|---|
| `M = 4, 6, 8, 10, 12, 16` | 0.005720（**LP 最优 = 常权 ½**，差 0.000000） | **0.024629**（六位不变） |
| `(z,y) = (1/10,1/3), (1/12,1/3), (1/11,0.30), (1/11,0.35), (1/9,0.30)` | 0.005720 | 0.024876 / 0.024530 / 0.024629 / 0.024629 / 0.025346 |
| 标定 `A₀ ±10%` | 0.105580 / −0.094140 | 0.454598 / −0.405340 |
| 标定 `ERR₀ ×1.5 / ×0.5` | 0.001770 / 0.009670 | 0.007621 / 0.041636 |

* **可行域**（`M=12`，`1+1` 余额 > 0 的最大 `σ_U`）：`(σ_B,σ₂) = (1,1) → 1.0713`；`(1,2) → 0.7138`；`(1.5,1) → 1.0232`；`(1.5,2) → 0.6657`。
* **精确有理化**（`wave3_fss_lean_emit.py` → `lean_wave3/FSS_Cert.lean`，**已编译通过，退出码 0**）：
  `Φ₂ = 143/25000`（**精确**，与包络无关）、`T̂₂ ∈ [0.232249402, 0.232249402]`、
  `1/41 < σ₂* < 1/40`（两条 `norm_num` 定理）、sharp 区域安全值 `σ_U ≤ 1.071326`；
  另证 **FSS-0**（半素数切换代价 = 总质量）的一般形式。
* **结论**：`σ₂*` 对**标定常数**的敏感度（±10% → 0.45/−0.41）远大于对 LP 结构（`M`、`(z,y)`）的敏感度（±3%）。
  因此 FSS 只能作为**定性/半定量**的奇偶预算诊断器；其"差 40 倍"的结论在标定不确定度下仍然稳健（`σ₂* ≤ 0.45 ≪ 1 ≪ 2`）。

#### 3.2.1 有限 N 精确计数发现的模型修正（`[6]` 段）

对 `N = 10⁵, 10⁶, 10⁷` 直接枚举半素数切换命中数
`P2(N) = #{(q₁,q₂) : z ≤ q₁ ≤ q₂, q₁q₂ < N, N − q₁q₂ 素数}`（`z = N^{1/11}`），并对 `N = 10⁶, 10⁷` 枚举三元组命中数
`B(N) = #{(q₁,q₂,q₃) : z ≤ q₁ < y, y ≤ q₂ ≤ q₃, q₁q₂q₃ < N, N − q₁q₂q₃ 素数}`（`y = N^{1/3}`）：

| `N` | 精确命中 | Track B 模型 | 精确/原型 | **修正模型** | 精确/修正 |
|---|---|---|---|---|---|
| 10⁵（P2） | 3 408 | 23 225 | 0.147 | 3 018 | **1.129** |
| 10⁶（P2） | 17 691 | 116 125 | 0.152 | 12 573 | **1.407** |
| 10⁷（P2） | 142 190 | 1 161 247 | 0.122 | 107 769 | **1.319** |
| 10⁶（B） | 1 812 | 62 473 | 0.029 | 93 446（未扣 `q₂ ≥ y` 减项）/ 3 000 量级（扣除后） | — |

**修正内容**（`wave3_fss_stress.py` 的 `part6`/`J_encl`，全部量仍是有理数包络）：

1. 原型的 `B̂_i = (1/κ)∫ log(3(1−x))dx/x`、`T̂₂ = (1/κ)∫ log((1−x)/x)dx/x` 用 `1/κ = 1/(11 c_V)`；
   在**对数权 A-单位**（A-项 `Σ_{p∈A} log p ≈ N V_N(z)`）下，命中贡献 `Λ(N − q₁q₂) ≈ L`，
   命中概率是 `V_N(z)·e^γ·(log z/L)`，故应换成 **`e^γ/11`**，即质量相差因子 `c_V·e^γ ∈ [1.4957959, 1.4958258]`。
2. B 的三元组计数：固定 `q₁` 后 `#{q₂ ≤ q₃, q₂,q₃ ≥ y, q₂q₃ < N/q₁}` 的主项是
   `(M₁/L₁)·log(2 − 3x)`（`x₀ = log y/log M₁ = 1/(3(1−x))`，`x₀/(1−x₀) = 1/(2−3x)`），
   故被积函数是 **`log(2−3x)/(x(1−x))`**（`J = ∫_{1/11}^{1/3} … = 0.5478`，原型用 `∫ log(3(1−x))dx/x = 1.1542`），
   且 `Σ_{q₂} π(q₂)` 减项在有限 N 不可忽略（`N=10⁶` 约占主项一半）。
3. 修正后的量（`M=8` 精确有理包络）：
   `T̂₂ ∈ [0.347398, 0.347405]`、`B̂ ∈ [0.088188, 0.089204]`；
   **`σ₂* = Φ₂/T̂₂ ≤ 0.016465 < 1/60`**（Lean 定理 `fss_sigma2_star_corrected_lt_one_sixtieth`）、
   `σ_B = 0.36876/B̂ = 4.13`、
   **sharp 区域 `σ_U ≤ (A₀−ε₀−B̂/2−T̂₂)/(ΣU/2) = 0.9216 < 1`**（Lean 定理 `fss_sharp_sigmaU_corrected_lt_one`）。
   即：**即便 B 侧与半素数侧都取到完美上界（σ=1），U 侧也必须低于平凡下界 1**——这是比原型更强的负面结论，
   且与 `σ_U` 的标定值 1.2324 相差 25%。

> 诚实声明：修正模型仍是一阶 PNT/Mertens 模型（`N=10⁶` 时精确/模型 ≈ 1.3–1.4，偏差来自有限 N 素数密度偏高与 `q₂ ≥ y` 减项），
> **不是证明**；但"原型漏掉 `c_V e^γ` 因子与 B 被积函数"这一点由三组精确计数独立确认。
> Track B 原型的**定性结论全部保持**（LP 最优 = 常权；1+1 需要不可能的 slack；Type-II 注入不足），
> 定量数字（40 倍 → 61 倍；`σ_U ≤ 1.0713` → `≤ 0.9216`）需按本节更新。

### 3.3 工具演化建议

| 工具 | 建议 | 理由 |
|---|---|---|
| **CEL** | **值得演化为通用 Lean 4 算术包络库** | 接口草案已过内核；证书格式 + 负向测试闭环；是 FSS/FFSS 结论进入 Lean 的唯一通道。优先事项：两侧 Mertens 尾界、SWAR 素数表复核、分片 `Elab.async false` |
| **FSS** | 保留为诊断器，**不**作为库 | 结论依赖 K2 标定常数；LP 本身可被 `norm_num` 有理化（已示范） |
| **FFSS** | 保留为"架构沙盒"脚本 | 函数域 1+1 是 ground truth，但切换架构在函数域同样失败（Track B 结论） |
| **ADG** | 归档为负面判据 | `U²` 判据对逐点 1+1 空转 `m^{1/4}`（Track B 已证 + 本轮未再复核） |

---

## 4. 与 Wave 2 / Track A / Track B 的衔接

* **T1 的进展直接改写 B13 链的"剩余面"**：Wave 2 审计说"止于平衡远乘积带"；本轮给出**可证明的子域**
  （薄带 → `u ≤ 2n^{0.5059}`；广义尺度 + 指示核 → `2λ+3μ < 2.6582`）与**不可达硬核的精确归约**（猜想 BKS）。
* **T2 的进展**：`AlmostAllExceptionDensity` 的 sup 框架被判定为"假设等价于 1+1"，
  幂节省必须走 L²；本轮已把"分块 + 主弧下界 + 四阶矩 + Bessel"拆成四个可独立形式化的引理，并证明了第一个。
* **对 Track A 的输入**：FSS 可行域表（§3.2）给出"需要把哪一段的 σ 压到多少"的定量目标；
  ADG/FFSS 维持负面结论。

---

## 5. 死路与负面结论（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md`）

1. **B13 硬核的双线性 Kloosterman 路线**：KMS/BFKM/Shparlinski–Zhang/Blomer–Pascadi 在 `AS ≍ m` 范围只给 `n^{-0.035}`，需要 `n^{-0.24}`。
2. **B13 硬核的 Titchmarsh 路线**：无条件只有 `x log^{-A} x`，且幂节省与 Siegel 零点挂钩（Drappeau）。
3. **B13 硬核的 Chowla 路线**：两点 `μ`-相关无条件开放。
4. **`AlmostAllExceptionDensity` 作为幂节省路线**：sup 界假设等价于 1+1。
5. **CEL 朴素列表编码的完备性复核**：`P=4096` 已不可行，必须 SWAR。
6. **一侧 Mertens 尾界**：相对宽度 100%，不可用于需要两侧包络的场合。
7. **FSS 标定敏感性**：`σ₂*` 对 `A₀/ε₀` 的敏感度（±10% → 0.45/−0.41）使其不能作为精确定量工具。
8. **CEL `meet` 的良构性陷阱**：区间包络的 meet 可能为空，必须以"有公共被包函数"为前提。
9. **Track B FSS 原型的模型错误（本轮发现并修正）**：B/半素数质量漏掉因子 `c_V·e^γ ≈ 1.4958`，B 的被积函数应为 `log(2−3x)/(x(1−x))`；由 `N = 10⁵/10⁶/10⁷` 的精确命中计数确认（精确/原型 = 0.147/0.152/0.122，精确/修正 = 1.13/1.41/1.32）。定性结论不变，定量数字须更新（`σ₂*` 0.0246 → 0.0165；sharp `σ_U` 1.0713 → 0.9216 < 1）。

---

## 6. 复现命令

```bash
cd D:/hajimi/research_hub/experiments
python -I wave3_b13_far_region.py            # T1：恒等式复核 + 远区玩具和 + 相图（约 10 s）
python -I wave3_central_es.py                # T2：恒等式 + 分块 + 四阶矩（约 15 s）
python -I wave3_cel_stress.py --P=1024,4096  # CEL：包络 + Lean 证书 + 计时 + 负向测试
python -I wave3_fss_stress.py                # FSS：跨尺度 LP + 可行域 + 有限 N 模型核对
python -I wave3_fss_lean_emit.py             # 发射 lean_wave3/FSS_Cert.lean

# Lean 产物（Mathlib 版本：goldbach-work/lean 的锁定依赖）
export LEAN_PATH="D:/hajimi/goldbach-work/lean/.lake/build/lib/lean;D:/hajimi/goldbach-work/lean/.lake/packages/mathlib/.lake/build/lib/lean;...（其余包见正文）"
lean lean_wave3/WAVE3_B13_ScaleGeneralised.lean   # 退出码 0，仅标准公理
lean lean_wave3/WAVE3_T2_LemmaDraft.lean          # 退出码 0；T2_L1 已证，余为 sorry 草案
lean lean_wave3/FSS_Cert.lean                     # 退出码 0
lean lean_wave3/CEL_Interface.lean                # 退出码 0（零 Mathlib）
```

## 7. 证据等级

| 结论 | 等级 |
|---|---|
| B13 区域几何 / 证明骨架 / `rShort` 的唯一用途 | ⚫ 本轮源码级（file:line） |
| `scale_generalised` 及其推论 | ⚫ **Lean 内核已核**（`[propext, Classical.choice, Quot.sound]`） |
| 相图与指数记账 | ⚫ 本轮精确计算（脚本可复现） |
| 硬核不可达 | 🟢 文献（Shparlinski 综述 / KMS / BFKM / Drappeau）+ ⚫ 本轮指数对比 |
| 中央例外集最优已知界 | 🟢/🟡 见 §2.1 表（Pintz 0.72、Zhao 0.70 为预印本） |
| `T2_L1` | ⚫ **Lean 内核已核** |
| CEL/FSS 压力测试数字 | ⚫ 本轮实测（机器相关：内核吞吐 ≈ 5×10⁴ ops/s） |
| 远区玩具和的抵消比 | ⚫ 有限尺度数值，**非证明** |
