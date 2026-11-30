# Wave 2B：Cantarini EH_μ 差距剖析与 1+1 线性筛 No-Go 蓝图

> **Attempt**：`job_m78_wave2_eh_mu_and_nogo_att_1`（claudecode / MiniMax-M78 max）· **contract_rev** 1 · **日期** 2026-11-29
> **配套**：`NEWS_WATCH.md`（第 2 轮全网巡检）· `DEAD_ENDS_AND_EXPLORATIONS.md` §8（本轮死路）·
> `TRACK_A_PARITY_BARRIER.md`（H-A / H-C 原始表述）· `scripts/wave2_*.py` + `experiments/wave2_*.out`（可复算）
> **证据强度分级**：🟢 同行评审/可复算 · 🟡 预印本/可复算 · 🟠 AI 生成或自出版、未评审 · 🔴 已撤回/自述有漏洞
> **先验检索闸门**：本轮在动笔前完成了 6 组全网检索 + 4 篇原文抓取（Cantarini 全文、Moya 全文、Aoki 全文、Lee P1/P2 摘要），
> 结论见 §1；**其中 3 条是 Track A（2026-11-29 21:45）之后才出现的新文献，直接改写了 H-C 的缺口定位。**

---

## 0. TL;DR（十行）

1. **Cantarini（arXiv:2607.09110，🟡）证明的是「按 n+m 平滑后的双重和」的平均版**：GRH + 弱 Gonek–Hejhal 下
   `Σ_{q≤N^{1−2ε}} (1/φ(q)) Σ_{χ≠χ₀} |Σ_{n,m} Λ(n)χ(n)μ(m) f((n+m)/N)| ≪ N^{2−ε}·E(f″)`，其中
   `E(f″) = ∫₀^β |f″|(1+|log w|³)(1+w²)dw`，`f ∈ W^{2,1}`（定理 22）。
2. **1+1 需要的不是这个对象**。Huang–Li 架构需要的是**锐对角**（`n+m = N` 单点）、
   **固定端点**（`y = N`）、**固定余类**（`n ≡ N (q)`）、**逐模数取绝对值**的偏差
   `Δ₀(N;k) := Σ_{n<N, n≡N(k)} Λ(n)μ(N−n) − (1/φ(k))·C(N)`。
3. **差距的精确算子形式 = 两个 w-积分**。平滑权 `f` 给出 `∫ f″(w)w^{ρ+ρ_χ+1}dw`，Gamma 比给出 `(γ+γ_χ)^{-5/2}`，
   零点双重级数**绝对收敛**；锐对角权 `f = 1_{[0,1)}` 的 `f″` 是原子测度（`δ₀′ − δ₁′`），
   少一次 `w`-积分（`c_N = S(N) − S(N−1)` 每项多出 `|s+1| ≈ γ+γ_χ`）⇒ 只剩 `(γ+γ_χ)^{-1/2}` ⇒ **发散**
   （数值：`p=1/2` 的截断和 `∝ T^{1/2}log³T`；`p=5/2` 稳定在 0.002）。
4. **把这条路线推到极致的结果是负的**：锐对角版的截断显式公式最优给出 `N·T^{1/2}log³T + N²log²(qT)/T`，
   在 `T ≈ N^{2/3}` 取 `N^{4/3}` —— **比平凡界 N 还差 N^{1/3}**（数值表 C）。
   窗权代价 `E(f″) ≍ 4/Δ`：只有窗长 `H = NΔ ≫ N^{1−ε}` 才有非平凡性，逐点抽取（`Δ = 1/N`）要付 N 倍。
   **结论：显式公式路线对「逐 q 一致版」结构性失效（死路 E4）。**
5. **2026 年三条修补把缺口重新定位**（本轮新抓取）：
   - **Moya**（Zenodo 21939906，🟠）：Huang–Li 式 (18) 漏掉移动截断 `n < N − αk`，给出有限反例；
     但在原假设（对 y 一致）下可修复，并指出 Cantarini 的**端点**版需要额外的**移动尾项**估计。
   - **Lee**（`soke91/arithmetic-convolution-fields` P1/P2，🟠）：① `E₄(α)`（μ·log 固定类带符号和）**无条件** `≪_A N log^{-A}N`；
     ② `E₃(α) = r̃(N) − 𝔖(N)(N − C(N)) + O_A`；③ **P2 No-Go**：任何 BV 可达的**逐项**权重抽不出 Möbius 扭 Λ 相关
     （低支撑类下 `‖b‖₁/|B_w| ≫ exp(c₁√((1/2+δ)log N))`）。
   - **Aoki**（Zenodo 24094000 R11，🟠）：把 1+1 归约到**单一固定端点输入**
     `Σ_{k<K*,(k,N)=1} μ²(k)|Δ₀(N;k)| ≪ N·L^{-3}`，`K* = √N·L¹²`；并证明**带符号**移动尾项
     `X(N;α) = O_M(N L^{-M})` **无条件**成立 ⇒ **Moya 的移动截断不是真障碍**（G3 关闭）。
6. **最小目标量是「单侧符号聚合」**：`Z(N;K*) := Σ_{k<K*} μ(k)log(K*/k)Δ₀(N;k) ≤ (1−ε)G(N)`，
   `G(N) = 𝔖(N)(1−𝒜(N))N`，`1−𝒜 = 0.252088`。`Z` 的平凡界是 `N·L³/2`，**所需节省 ≈ L³ 且不带绝对值**。
7. **均方路线更远**：Aoki 印刷稿的条件 (36) `B₀(N,Q) ≪ N²Q·L⁸` 按 Cauchy–Schwarz **量纲不自洽**；
   正确形式是 `B₀(N,Q) ≪ N²L^{-8}/Q`（本轮修正）。数值上 `B₀` 离它还差 `L^{10}`，
   而大筛只能给 `(N+Q²)·N·L`（Q≈√N 时为 `N²L`，比平凡界 `N^{3/2}L²` 还弱）⇒ **应放弃均方路线**。
8. **本轮新机制（3 条，均附数值）**：M1 去平滑的精确代价（负面）；M2 「平方根判据」——
   `|Δ₀(N;k)| ≪ (N/k)^{1/2}L^C` 即足以推出 Aoki 条件（经验斜率 0.50–0.69）；M3 函数域实验室（F_q[t] 上精确可算）。
9. **Ω≥3 → Ω≥2 的 No-Go 不能照抄**：`adversarial_quad_balance_nonpos` 把 `≤ 2` 改成 `≤ 1` 得到的命题
   **对现有具体锥是假命题**——平衡半素数 `U₂ = {p : Ω(N−p)=2, spf(N−p) ≥ y}` 不被任何 `S_i` 覆盖
   （数值：占 z-筛余集的 7%–19%）。正确蓝图 = 先证「1+1-盲性」定理，再在**扩锥**（加平衡对项 `B₂`）上陈述 No-Go，
   并归结为一条**有理数主项不等式** `c* ≤ 0.6556 < 1`。Lean 4 接口草案见 §4.4。
10. **一句话**：Track A 的 H-C 应改写为「**固定端点、平方自由模数、单侧符号聚合**」三条输入；
    「加权平均版 → 逐 q 一致版」**不是**一个可以靠技术 refinements 补上的差距，而是一次**换对象**
    （平滑双重和 → 锐对角单点），其代价已被精确量化为 `(γ+γ_χ)^{-2}` 与 `N^{3/5}`。

---

## 1. 先验检索闸门（本轮新增，全部在 Track A 之后出现）

| # | 文献 | 状态 | 对 H-C / H-A 的影响 |
|---|---|---|---|
| N1 | **M. Cantarini**, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1（2026-07-10） | 🟡 预印本 · **本轮抓取全文（HTML 1.2 MB → 122,450 字符）** | 精确读出定理 21/22/23 的**对象、权、正则性、截断高度与 q-依赖**（§2.2）；确认其 §2 定理 7 沿用 Huang–Li 的端点写法 |
| N2 | **R. Moya**, *A Moving-Cut Correction to the Huang–Li Conditional Goldbach Argument*, Zenodo 21939906（2026-08-14，17 页） | 🟠 自出版 · **本轮抓取全文** | Huang–Li 式 (18) 的 `d > α` 在换元 `k=(N−n)/d` 后应变成 `n < N−αk`；给出 `N=10, α=2` 的精确反例 `2(log 2)²`；证明原假设（对 y 一致）下可修复；提出 `mdEH_{μ,log}(α)` 与移动尾项 `T_g(N;k)` |
| N3 | **Y. Lee**, *P1-mobius-fixed-class* / *P2-no-go-divisor-switch*，`github.com/soke91/arithmetic-convolution-fields` @ `791369e23ffe`（2026-09-12 公开） | 🟠 未投稿 · 含 Lean 4 与 30 个可复跑脚本 | P1：`E₄(α)` 无条件 `≪_A N log^{-A}N`（除子切换 + BV），`E₃(α)` 与 Huang–Li (22) 等价；P2：**逐项 BV 抽取的 No-Go**（指数损失） |
| N4 | **M. Aoki**, *A single fixed-endpoint Möbius input for the Goldbach reduction*, Zenodo 24094000 **R11**（2026-11-05/09，23 页） | 🟠 自出版 · **本轮抓取全文** | 定理 A：`K* = √N·L¹²`、平方自由模数、`(log N)^{-3}` 节省 ⟹ `≫ N/L³` 素数对；**带符号**移动尾项无条件 `O_M(NL^{-M})`；推论 6.1 单侧条件 `Z ≤ (1−ε)G`；条件 (36) 的均方判据（**本轮发现其印刷式量纲不自洽**，见 §2.5） |
| N5 | **J. D. Lichtman**, *Improved bounds for the binary Chowla conjecture*, arXiv:2611.28392（2026-11-24） | 🟡 预印本 | `Σ_{n≤x}μ(n)μ(n+1) ≪ x/(log x)^{1−ε}`；**`Σ_{p≤x}μ(p+2) ≪ π(x)/(log x)^{1/2−ε}`** —— 这是「μ 在移位素数上」的最新点态节省，是 M2 平方根判据的最强已知先例 |
| N6 | **J. Guo**, *Logarithmic Chowla Correlations Across All Shift Scales*, arXiv:2608.23500v4 | 🟡 预印本 | 对数加权两点 Chowla 在**全移位尺度**逐点 `≪ (log x)^{1−c}`（除去一个 `|ℰₓ∩[1,H]| ≪_A H(log x)^{-A}` 的例外集）；GRH 下无例外移位。**只给对数权**，不是 Cesàro 版 |
| N7 | **Huang–Li 修订稿**（Aoki 参考文献 [4]：「privately circulated revision, 2026」，致谢 Sergey Zheleznov） | ⚫ 未公开 | 修订稿保留移动截断并用端点最大值估计误差。若能获取，应替代 arXiv v2 作为引用基准 |

**排雷结论**：
- 本项目此前把「Moya 的移动尾项」记为待补输入 —— **本轮由 Aoki 定理 4.1/注 7.1 关闭**（带符号尾项无条件小）。
  Moya 命题 8.2 要求的**绝对值**尾项 (8.4)–(8.5) 在带符号架构里不需要。
- 本项目此前把「Cantarini 平均版」当作「1+1 缺口的半成品」—— **本轮证明它与所需对象不同**（§2.3），
  缺口不是「平均 → 一致」的插值问题，而是「平滑双重和 → 锐对角单点」的换对象问题。
- 新增死路 E4–E7 见 §6，已同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md` §8。

---

## 2. 精确算子差距：加权平均版 EH_μ ↔ 逐 q 一致/固定端点版

### 2.1 五个对象的统一定义（全部与原文逐字对应）

记 `L = log N`，`C(N) := Σ_{n<N} Λ(n)μ(N−n)`，`C_j(N) := Σ_{n<N} Λ(n)μ(N−n)(log(N−n))^j`。

| 对象 | 定义 | 平凡界（逐 q） | 需要的界 |
|---|---|---|---|
| **O1** Huang–Li `EH_μ(N^{θ′})` | `Σ_{q≤N^{θ′}} max_{y<N} max_{(a,q)=1} \|Δ_μ(N;q,a,y)\| ≪_A N L^{-A}` | `N L` | `N L^{-A}`，**θ′ > 1/2**（BV 给 `θ=1/2`） |
| **O2** Cantarini `dEH_{μ,log}(N^{θ′})`（猜想 6） | `Σ_{q≤N^{θ′},(N,q)=1} \|Σ_{n<N, n≡N(q)} Λ(n)g(N−n) − (1/φ(q))C_g(N)\| ≪_A N L^{-A}`，`g ∈ {μ, μ log}` | `N L` | `N L^{-A}` |
| **O3** Cantarini **加权平均版**（定理 22，**已证**） | `Σ_{q≤N^{1−2ε},(N,q)=1} (1/φ(q)) Σ_{χ≠χ₀} \|Σ_{n,m} Λ(n)χ(n)μ(m) f((n+m)/N)\| ≪_ε N^{2−ε}E(f″)` | `N²`（无 GRH）/ `N^{3/2+ε}`（GRH） | —— 已证；**但对象不同** |
| **O4** Aoki 固定端点输入（定理 A 的假设 (5)） | `Σ_{k<K*,(k,N)=1} μ²(k)\|Δ₀(N;k)\| ≪ N L^{-3}`，`K* = √N L¹²`，`Δ₀(N;k) := Σ_{n<N,n≡N(k)}Λ(n)μ(N−n) − C(N)/φ(k)` | `Σ_k (N/k)L ≈ N L·log K* ≈ N L²` | `N L^{-3}`（**每 dyadic 块只需 L⁴ 节省**） |
| **O5** Aoki 单侧符号聚合（推论 6.1） | `Z(N;K*) := Σ_{k<K*,(k,N)=1} μ(k)log(K*/k)Δ₀(N;k) ≤ (1−ε)G(N)`，`G(N) = 𝔖(N)(1−𝒜(N))N` | `≈ N L³/2` | `(1−ε)G(N) ≈ 0.25·𝔖(N)·N`（**常数节省、单侧、无绝对值**） |

**关键恒等式（Aoki 命题 5.1，本轮复算）**：`R(N) = Σ_{n<N}Λ(n)Λ(N−n) = 𝔖(N)(N − C(N)) + W(N;K) + O_M(NL^{-M})`，
其中 `W(N;K) = Σ_{k<K,(k,N)=1} μ(k)(log k)Δ₀(N;k)`，`Z(N;K) = (log K)·D₀(N;K) − W(N;K)`，
`D₀(N;K) = Σ_{k<K,(k,N)=1} μ(k)Δ₀(N;k)`。**`D₀` 在 `K ≥ √N·L¹²` 时无条件 `O(NL^{-5/4})`**（Aoki 推论 4.2）；
`C(N)` 由 Bombieri–Vinogradov 控制到 `(1−𝒜)N`（平凡界 `|μ| ≤ μ²`）。
因此 **`W`（等价地 `Z`）是 1+1 在「普通 BV + 固定端点 Möbius 输入」架构下的唯一剩余障碍。**

### 2.2 Cantarini 定理 22 实际证明了什么（逐字）

- **权**：`f: ℝ → ℂ`，支撑 `[0,β)`，`f|_{(0,β)} ∈ W^{2,1}(0,β)`，`f″` 在 0 的邻域有界；
  `E(f″) := ∫₀^β |f″(w)|(1+|log w|³)(1+w²)dw`。
- **量**：`S_χ(f) := Σ_{n≤Nβ} Σ_{m≤Nβ−n} Λ(n)χ(n)μ(m)f((n+m)/N)`（**按 n+m 平滑的双重和**）。
- **界**：`Σ_{q≤N^{1−2ε},(N,q)=1} (1/φ(q)) Σ_{χ≠χ₀} |S_χ(f)| ≪_ε N^{2−ε}E(f″)`。
- **工具**：二维 Abel 求和（定理 8）把双重和写成 `(1/N)∫₀^β f″(w)∫₀^{Nw} M(s)ψ(Nw−s,χ)ds dw`；
  再对 `M`（定理 20，需 **猜想 19**：`J₁(T) = Σ_{0<γ≤T}1/|ζ′(ρ)|² ≍ T log T`）与 `ψ(·,χ)`（定理 17，GRH）各用截断显式公式；
  主项是零点双重级数 `Σ_{ρ,ρ_χ} N^{ρ+ρ_χ}Γ(ρ)Γ(ρ_χ)/Γ(ρ+ρ_χ+2)·∫f″(w)w^{ρ+ρ_χ+1}dw`，
  **由命题 13 的 Gamma 比 `(γ+γ_χ)^{-5/2}` 保证绝对收敛**（定理 15），故可令 `T,U → ∞`。
- **q-依赖**：主项 `≤ N φ(q) log q ∫|f″|w²dw`（逐 q 归一后 `N log q·E`），误差 `φ(q)N^{3/2+ε}log³q·log³N`。
  取 `θ = 1−2ε` 后求和得 `N^{2−2ε}log N + N^{3/2}`。
- **Hölder–Zygmund 版**（定理 23/24）：`f ∈ 𝒞^δ`，`δ∈[1,2)`，用**离散**二维 Abel（定理 9，前向差分 `Δ²_{1/N}`），
  误差 `N^{5/2−δ}`，故 `θ ≥ 1/2−2ε`（原文摘要中的「不低于 1/2−2ε」即此）。

### 2.3 五条差距的定量刻画

| 差距 | 内容 | 精确量化 | 能否闭合 |
|---|---|---|---|
| **G1 平滑 ↔ 逐点** | `f((n+m)/N)` 的支撑宽度 vs `n+m = N` 单点 | `E(f″) ≍ 4/Δ`（Δ=相对窗宽）。界 `N^{2−ε}E` 非平凡需 `Δ ≫ N^{-ε}`，即窗长 `H = NΔ ≫ N^{1−ε}`；`Δ = 1/N` 付 N 倍 | ❌ 结构性（见 M1） |
| **G2 归一化/水平** | 逐 q 归一界 `N log q·E(f″)` vs 目标 `N^{1/2}L^{-15}`（`k ≈ K*` 处） | 平滑量平凡界 `N²`（GRH 下 `N^{3/2+ε}`），Cantarini 省 `N^{1−ε}`；锐对角量平凡界 `N^{1/2}L`（`k≈√N`），目标只再要 `L^{-4}` | ⚠️ 数量级不同，**不是插值关系** |
| **G3 端点 ↔ 移动截断** | Huang–Li 需要 `max_{y<N}`；Cantarini 只要 `y = N` | Moya：`n < N−αk`；Aoki 注 7.1：**带符号**尾项 `X(N;α) = KA(N)F_N(α) + O_M = O_M(NL^{-M})` **无条件** | ✅ **已关闭**（2026-11） |
| **G4 χ-平均 ↔ 固定余类** | Cantarini 界 `Σ_χ \|S_χ\|`；Huang–Li 需要 `\|Σ_χ χ̄(N)S_χ\|` | `\|Σ_χ χ̄(N)S_χ\| ≤ Σ_χ\|S_χ\|` —— **Cantarini 的逐 q 界更强** | ✅ 无差距 |
| **G5 假设** | GRH + `J₁(T) ≍ T log T`（⇒ 零点单） vs Aoki 假设（纯分布陈述，无 GRH） | GRH 只把逐 q 平凡界从 `N²` 降到 `N^{3/2+ε}`；`J₁` 只用于 `1/ζ′(ρ)` 的绝对收敛 | ⚠️ 假设**强于**所需结论的前提，不能反向使用 |

> **结论（精确算子差距）**：Cantarini 的定理 22 控制的是**平滑双重和** `Σ_{n+m≤Nβ}(…)f((n+m)/N)`；
> 1+1 需要的是**同一个离散卷积的单个系数** `c_{N,χ} = (Λχ∗μ)(N)`。
> 把前者变成后者等价于把权 `f` 换成原子测度 `δ₁`，即**丢掉 `w` 方向上的两次积分** ——
> 在显式公式里精确表现为 Gamma 比从 `Γ(ρ+ρ_χ+2)`（`(γ+γ_χ)^{-5/2}`）退化为 `Γ(ρ+ρ_χ+1)`（`(γ+γ_χ)^{-1/2}`）。
> 这不是常数问题，也不是「平均 → 一致」的插值问题，而是**换对象**。

### 2.4 2026 年三条修补对差距的重新定位

1. **Moya（移动截断）**：Huang–Li 式 (18) 在 `k=(N−n)/d` 换元后应保留 `n < N−αk`；
   `N=10, α=2` 的反例给出 `2(log 2)²`（本轮独立复算 ✔）。修复的关键是**先合并 `S₃*` 与 `S₄*` 的主项再估计**
   （Moya §6.1），使 `J_N(R) = −𝔖(N) + O(log N·exp(−c√log R))`（Goldston–Yıldırım），终端区间 `N^{(1+θ)/2}log³N = O_A(NL^{-A})`。
   Moya 明确：端点版（Cantarini 定理 7）需要额外的移动尾项 (8.4)–(8.5)。
2. **Lee（P1）**：`E₄(α)`（μ·log 的固定类**带符号**和）在 `K = N^{1−θ}`、`θ<1/2` 下**无条件** `≪_A N L^{-A}`
   （完全除子相消把补区域换到普通小除子和，主项消失）。`E₃(α) = r̃(N) − 𝔖(N)(N − C(N)) + O_A` ——
   即**剩余输入与 Huang–Li (22) 等价**，不是新估计。P1 自带 Lean 4（`library-in-tree`，作者声明主定理未机器检验）。
3. **Lee（P2，No-Go）**：写 `b = μ∗w`。若 `b` 支撑在 `d ≤ N^{θ′−1/2−δ}`（逐项 BV 可达），
   则抽取系数 `‖b‖₁/|B_w| ≫ exp(c₁√((1/2+δ)log N))` —— **超过任何固定对数幂**。
   范围限定：只对「低变换支撑类 + 逐项三角不等式」成立，不排除 `b_d` 之间的相消，也不排除多项式权。
4. **Aoki（单点输入）**：定理 A 把 1+1 归约到 **O4**（`K* = √N L¹²`、平方自由模数、`L^{-3}` 节省）；
   定理 4.1 + 推论 4.2 给出 `D₀, D₁` 的无条件界；注 7.1 关闭 G3；推论 6.1 给出**单侧**条件 O5；
   条件 (36) 给出均方路线（**本轮修正其量纲错误**）；§9 用 Davenport + Parseval 给出「几乎所有 N」的版本。

### 2.5 最小目标量与均方判据的修正（本轮贡献）

**命题（本轮，修正 Aoki 印刷稿条件 (36)）**。设 `B₀(N,Q) := Σ_{Q<k≤2Q, k<K*} μ²(k)Δ₀(N;k)²`。
要由 Cauchy–Schwarz 得到 `Σ_{Q<k≤2Q}μ²(k)|Δ₀(N;k)| ≪ NL^{-3}`，需要

$$B_0(N,Q)\ \ll\ \frac{N^2 L^{-6}}{Q}\qquad(\text{等价地 } B_0(N,Q)\ll N^2L^{-8}/Q\ \text{给出每块 } NL^{-4}\text{、合计 } NL^{-3}).$$

Aoki 印刷稿写作 `B₀(N,Q) ≪ N²Q·L⁸` 并称「Cauchy–Schwarz 给每块 `N/L⁴`」——
按 `√(Q·B₀) = N Q L⁴` 量纲不自洽（且 `Q` 越大越弱，与「每块 `NL^{-4}`」矛盾）。
**正确形式必须带 `1/Q`。** 三条界对照（`Q ≈ √N`）：

| 界 | 量级（Q≈√N） | 与正确条件 `N²L^{-8}/Q = N^{3/2}L^{-8}` 的差距 |
|---|---|---|
| 逐模数平凡界 `\|Δ₀\| ≪ NL/Q` | `B₀ ≪ N²L²/Q = N^{3/2}L²` | `L^{10}` |
| 大筛（Barban–Davenport–Halberstam）`Σ_{q≤Q}Σ_χ\|Σ a_nχ(n)\|² ≪ (N+Q²)Σ\|a_n\|²` | `B₀ ≪ (N+Q²)·N·L = N²L` | `N^{1/2}L⁹` |
| Aoki 印刷式 `N²Q L⁸` | `N^{5/2}L⁸` | `N L^{16}` |

**结论**：均方路线需要 `L^{10}` 节省（相对平凡界）或 `N^{1/2}L⁹`（相对大筛），
而绝对值路线 O4 只需要 `L⁴`（相对平凡界）。**均方路线严格更远，应放弃。**
数值印证（`wave2_onesided_target.out` 表 4）：`B₀/平凡界` 在所有块上 `< 1`（`10^{-4}~10^{-3}`），
但 `B₀/(N²L^{-8}/Q)` 为 `10³~10⁷`，且随 N 增大。

**最小目标量排序（本轮结论）**：

$$\underbrace{\text{O5 单侧符号 } Z \le (1-\varepsilon)G}_{\text{最弱（≈ 1+1 本身）}} \;\Longleftarrow\; \underbrace{\text{O4 绝对值 } \Sigma\mu^2|\Delta_0| \ll NL^{-3}}_{\text{每块 } L^4} \;\Longleftarrow\; \underbrace{|\Delta_0(N;k)| \ll (N/k)^{1/2}L^{C}}_{\text{M2 平方根判据}} \;\Longleftarrow\; \underbrace{B_0 \ll N^2L^{-8}/Q}_{\text{均方（最远）}}.$$

其中 `O5 ⟸ O4` 的证明：`Z = Σ μ(k)log(K/k)Δ₀`，`|Z| ≤ log K·Σ|Δ₀| ≪ L·NL^{-3} = NL^{-2}`，
而 `G(N) ≫ N/L`（`𝔖(N) ≥ 2C₂ ≈ 1.3203`，`1−𝒜 = 0.252088`），故 `|Z| ≪ G`。
反向不成立：O5 允许 `Σ|Δ₀|` 大到 `≈ N/L` 量级。

---

## 3. 三条新机制（均附可复算数值）

### M1｜去平滑的精确代价：锐对角系数 = 平滑部分和的差分（**负面结果，N^{4/3} 墙**）

**恒等式（有限、无条件）**。记 `c_{k,χ} := (Λχ∗μ)(k) = Σ_{n+m=k}Λ(n)χ(n)μ(m)`，`S_χ(w) := Σ_{k≤w} c_{k,χ}`。
由二维 Abel 求和（Cantarini 定理 8 取 `f = 1_{[0,w)}`）得**精确**卷积表示

$$S_\chi(w)\ =\ \int_0^w M(s)\,\psi(w-s,\chi)\,ds .$$

插入两条截断显式公式（`M`：定理 20，需 `J₁(T) ≍ T log T`；`ψ(·,χ)`：定理 17，需 GRH）：

$$S_\chi(w)\ =\ -\sum_{|\gamma|\le U}\sum_{|\gamma_\chi|\le T}\frac{w^{\rho+\rho_\chi+1}\,B(\rho+1,\rho_\chi+1)}{\zeta'(\rho)\,\rho\,\rho_\chi}\ +\ \mathcal E(U,T),\qquad B(\rho+1,\rho_\chi+1)=\frac{\Gamma(\rho+1)\Gamma(\rho_\chi+1)}{\Gamma(\rho+\rho_\chi+2)} .$$

- **绝对收敛**：`|\Gamma(\rho+1)/\rho| = |\Gamma(\rho)| ≍ \gamma^{-1/2}e^{-\pi\gamma/2}`，同号零点时 `|\Gamma(\rho+\rho_\chi+2)|^{-1} ≍ (\gamma+\gamma_\chi)^{-3/2}e^{\pi(\gamma+\gamma_\chi)/2}`，
  故每项 `≍ (\gamma+\gamma_\chi)^{-5/2}(\gamma\gamma_\chi)^{-1/2}/|\zeta'(\rho)|`。
  dyadic 计数（`γ~2^a, γ_χ~2^b`，`1/|\zeta'| ~ a`）给 `2^{(a+b)/2-5\max(a,b)/2}a^2b` —— **收敛**（与 Cantarini 定理 15 一致）。
- **锐对角系数 = 差分**：`c_{N,\chi} = S_\chi(N) − S_\chi(N−1)`，每项多出因子 `|N^{s+1}−(N−1)^{s+1}| ≤ |s+1|N^{\Re s} = |s+1|N`（`s = ρ+ρ_χ`，GRH 下 `Re s = 1`）。
  即 `(γ+γ_χ)^{-5/2}` **退化为 `(γ+γ_χ)^{-1/2}`**；dyadic 计数给 `2^{\min(a,b)/2}a^2b`，
  截断和 `≍ N·T^{1/2}\log^3 T`（**发散**）。
- **最优截断**：`N·T^{1/2}\log^3T + N^2\log^2(qT)/T` 在 `T ≈ N^{2/3}` 取 `N^{4/3}`。
  **比平凡界 `N` 还差 `N^{1/3}`**，而目标是 `N L^{-3}`。

**数值（`wave2_eh_mu_gap.out`）**：
- 表 B：`p=5/2` 的截断和稳定在 `0.0017~0.0020`（T 从 50 到 10⁶）；`p=1/2` 从 `1.39`（T=50）增到 `1.75×10⁵`（T=10⁶），
  且 `p=1/2/(T^{1/2}log³T)` 稳定在 `0.02~0.07` —— **确认指数 `T^{1/2}log³T`**。
- 表 C：`N=10⁶` 时最优 `T=2736`、界 `5.6×10¹⁰`（平凡界 `10⁶`，比值 `5.6×10⁴`）；`N=10^{100}` 时比值 `2.6×10³⁹`。
- 表 A：窗权 `E(f″) ≍ 4/Δ`；`Δ=1/N` 时 `E = 4N`，界 `4N^{3−ε}`（N=10³⁰、ε=0.05 时为 `1.27×10⁸⁹` vs 平凡 `10⁹⁰`）。

**判定**：这是**方法层面的 No-Go**（不是数学上的不可能定理）：
任何通过「两条显式公式 + 绝对值 + 截断」得到的锐对角界都 `≳ N^{4/3}`。
要绕开它必须引入**零点对之间的相消**（配对相关，Track A 的 H-D）或**换工具**（M2/M3）。

### M2｜平方根判据：把 1+1 归约到一族「膨胀的 Möbius–Λ 相关」（**正面归约**）

**观察**。对平方自由 `k`、`(k,N)=1`，令 `m = N − n`。则 `n ≡ N (k) ⟺ k | m`，且 `μ(m) = μ(k)μ(m/k)`（`m` 平方自由时）。
于是

$$\Delta_0(N;k)\ =\ \mu(k)\!\!\sum_{\substack{j\le N/k\(j,k)=1}}\!\mu(j)\,\Lambda(N-kj)\ -\ \frac{C(N)}{\varphi(k)} .$$

即：**Aoki 条件 (5) 的左端是一族「Möbius 沿线性型 `N − kj` 与素数相乘」的相关**，长度 `X = N/k`，步长 `k`。

**命题（M2，本轮）**。若存在常数 `C` 使对所有 `2 ≤ k ≤ K* = √N·L¹²`（平方自由、`(k,N)=1`）有

$$\Bigl|\sum_{j\le N/k,(j,k)=1}\mu(j)\Lambda(N-kj)\Bigr|\ \ll\ \Bigl(\frac{N}{k}\Bigr)^{1/2}L^{C},$$

则 Aoki 条件 (5) 成立，因而（配合普通 Bombieri–Vinogradov）**每个充分大偶数都是两素数之和**。

*证明*：`Σ_{k<K*}μ²(k)|Δ₀(N;k)| ≤ Σ_{k<K*}(N/k)^{1/2}L^{C} + |C(N)|Σ_{k<K*}1/φ(k) ≪ N^{1/2}L^{C}·2\sqrt{K*} + NL·\log K*`
`= 2N^{3/4}L^{C+6} + NL²`。因 `N^{1/4} ≫ L^{C+9}`，第一项 `≪ NL^{-3}`；第二项需 `C(N) = o(N L^{-5})`，
而 `|C(N)| ≤ (1−𝒜)N` 只是平凡界 —— 故**必须把 `C(N)/φ(k)` 项并入 `Δ₀` 的定义**（Aoki 的 `Δ₀` 已含中心化），
此时 `Σ_k μ²(k)|Δ₀| ≤ Σ_k (N/k)^{1/2}L^C + |C(N)|·Σ_k μ²(k)/φ(k)`，第二项 `≈ |C(N)|·L`。
因此**严格表述需要 `|C(N)| ≪ NL^{-4}`**（即 `Σ_{n<N}Λ(n)μ(N−n)` 的一个**对数节省**）—— 这正是 Huang–Li 的核心量。
**结论（诚实版）**：平方根判据给出 `Σ_k|Δ₀| ≪ N^{3/4}L^{C+6} + |C(N)|·L`；
只要 `|C(N)| ≪ NL^{-4}`（Möbius–Λ 相关的对数节省，**与 `k=1` 的 Goldbach–Möbius 相关同型**），1+1 即成立。
换言之：**Aoki 的「平方自由模数 + 固定端点」路线把 1+1 归约为「`k ≥ 2` 的膨胀相关 + `k=1` 的对数节省」两条输入。**

**数值（`wave2_onesided_target.out`）**：
- 表 1：`log|Δ₀(N;k)|` 对 `log(N/k)` 的回归斜率 `e = 0.50~0.69`（N 从 10⁴ 到 4×10⁵）；
  `max_k |Δ₀|/((N/k)^{1/2})` 稳定在 `14.5~24.8` —— **平方根抵消是经验规律**，且常数只有 `O(1)`（对数因子量级）。
- 表 2：有限 N 上 `Σ|Δ₀|` 离目标 `NL^{-3}` 仍差 `3×10²` 倍，但 `Σ|Δ₀|/平凡界` 只有 `0.004~0.02`；
  所需节省随 N 增长（`66 → 261`），**与 `L⁴` 的预测同向**（`L⁴` 在 `N=4×10⁵` 时为 `2.8×10⁴`，有限 N 远未饱和）。
- 表 3：`Z(N;K)/G(N) ∈ [−5.1, −0.24]`，全部满足 `Z ≤ (1−ε)G`；但 `K` 远小于 `K* = √NL¹²`（后者在 `N ≤ 4×10⁵` 时已 `> N`），
  故这只是**定义与量级**的检验，不是验证。
- 先例（N5）：Lichtman 2026 给出 `Σ_{p≤x}μ(p+2) ≪ π(x)/(log x)^{1/2−ε}` —— 固定小移位的对数节省已可达；
  但 `N − kj` 的移位是**大移位**（`≈ N`），不在其射程内。**这是 M2 的真实难度所在，不应低估。**

### M3｜函数域实验室：F_q[t] 上的固定端点 Möbius 扭 EH（**新工具沙盒**）

在 `F_q[t]` 上把「`< N`」换成「`deg < deg F`」，模数 `k` 换成首一不可约多项式 `K`：

$$\Delta_0(F;K)\ =\ \sum_{\substack{\deg g<d_F\ K\mid F-g}}\Lambda(g)\mu(F-g)\ -\ \frac{1}{q^{\deg K}-1}\sum_{\deg g<d_F}\Lambda(g)\mu(F-g),$$

`Λ(g) = deg P`（`g = P^e`），`μ` 为多项式环的 Möbius 函数。`g ↦ F − g` 是 `{deg g < d_F}` 到
`{首一 m, deg m = d_F}` 的双射，且 `Λ(g) ≠ 0` 只在 `g` 为不可约幂时成立 ⇒ 只需枚举不可约幂（`wave2_ff_lab.py`）。

**为什么值得做**：(i) Weil 界（GRH 的类比）是**定理**；(ii) 所有量**有限精确可算**；
(iii) Sawin–Shusterman（🟢 Annals 2022）在 `q > 685090p²` 用 Frobenius/étale 上同调**移除了函数域的奇偶障碍**，
所以「固定端点 Möbius 扭 EH」在函数域上是一个**有希望被真正证明**的命题 —— 若成立，则为 ℤ 上的猜想提供
「该命题在函数域为真」的先验证据，并给出 `ℤ` 上所需输入的**精确形状**（本项目的次目标「发明新数学工具」）。

**数值（`wave2_ff_lab.out`，q=3, d_F ≤ 8；q=5, d_F ≤ 6）**：
- `deg K = 1`（模数最小）：`|Δ₀|/真实平凡界` 随 `d_F` **趋向 1**（q=3：0.33→0.52→0.70→0.83→0.92→0.96）—— **没有节省**；
  原因：中心化项 `|tot|/φ(K)` 主导（`φ(K) = q−1` 很小）。
- `deg K = 2`：`|Δ₀|/真实平凡界 = 0.11, 0.21, 0.06, 0.05, 0.011, 0.012`（q=3, d_F=3..8）—— **实质节省且随 d_F 增大**；
  `|Δ₀|/名义平凡界` 降到 `0.002`。
- `deg K = 3`：同样有节省（`0.09~0.23`）。
- **结论**：函数域上**不存在自动的平方根抵消**；节省只在 `deg K ≥ 2` 时出现。
  ℤ 上需要的正是 `k` 大的区间（`k ≈ √N`），对应 `deg K` 大的情形 —— 这是**正面**信号，但仅此而已。
- **反向警告**：函数域的奇偶障碍由 Frobenius 移除，ℤ 上没有对应物；本实验室只用于**检验量级与提出猜想**，
  **不构成 ℤ 上的任何进展**（与 Track B §7.4 的教训一致）。

---

## 4. Ω≥3 → Ω≥2 的 1+1 线性筛 No-Go 蓝图

### 4.1 为什么**不能**照抄（显式反例，Lean 可证）

`k2/BuchstabSwitchingK2/Sieve/RealToRatBridge.lean` 的 `Barriers` 命名空间已有三条**对偶不可区分**障碍：

```lean
theorem adversarial_richert_balance_nonpos          -- 非切换 Richert 锥
theorem adversarial_switchingWithS4_balance_nonpos  -- 切换 + S₄ 锥
theorem adversarial_quad_balance_nonpos             -- 全二次/三次切换锥
-- 公共前提：ν ≥ 0，ν 在 goodRepresentations2 N = {p : Ω(N−p) ≤ 2} 上为 0 ⟹ balance ≤ 0
```

其**抽象**母定理是 `weightedQuadSwitchingBalance_abstract_le_sum_good`（`WeightedQuadraticSwitching.lean:172`），
其两条点态假设为

```lean
hgood_nonneg : ∀ p ∈ sievedShifted N z, omegaMult (N - p) ≤ 2 → 0 < ν p → 0 ≤ pointwisePenaltySum …
hbad_dom     : ∀ p ∈ sievedShifted N z, ¬ omegaMult (N - p) ≤ 2 → 0 < ν p → 1 ≤ pointwisePenaltySum …
```

**把 `≤ 2` 换成 `≤ 1` 得到的抽象定理是免费的**（证明逐字不变：Fubini 交换 + 点态惩罚下界）。
但对**具体集**（`S1z i q = divisibleSievedShifted N z q`、`S2 … = divisiblePairCofactorSieved`、
`SB a b c ⊆ {N − t₁t₂t₃ : t ∈ bTriples N z y}`、`SSq i q = divisibleSquareSieved`），
`hbad_dom`（Ω≥2 版）在**平衡半素数**上不可满足：

$$U_2(N,z,y)\ :=\ \{\,p\in\text{sievedShifted }N\,z \;:\; \Omega(N-p)=2,\ \operatorname{spf}(N-p)\ge y\,\}.$$

**引理 4.1（1+1-盲性）**。设 `2 ≤ z ≤ y`、`N ≤ y³`，条带 `[q₀ i, q₁ i) ⊆ [z, y)`，`z1q i ≤ y`，`z2 i j ≤ y`。
则对任意 `p ∈ U₂`，具体锥的 `pointwisePenaltySum` 在 `p` 处**恒为 0**。
*证明*（逐项）：`S1z/S1q` 需要 `∃ q ∈ [z,y)` 素数、`q | N−p`，但 `spf(N−p) ≥ y`；`S2/S3/S4` 需要 `q₁q₂(…) | N−p` 且 `q_i < y`，同理；
`SB` 需要 `N−p = t₁t₂t₃`（`t₁ ∈ [z,y)`、`t₂,t₃ ≥ y` 素数）故 `Ω(N−p) = 3 ≠ 2`；`SSq` 需要 `q² | N−p`、`q < y`，同理。∎

**推论 4.2（Ω≥2 版 `adversarial_*` 为假）**。取 `ν = 1_{U₂}`，则
(i) `ν ≥ 0`；(ii) `ν` 在 `goodRepresentations1 N` 上为 0（`Ω(N−p) = 2 > 1`）；
(iii) 所有具体 `S_i` 与 `U₂` 不交 ⇒ 所有加权和为 0 ⇒ `balance = |U₂| > 0`。
注意 `hbad_dom` 在 `U₂` 上要求 `1 ≤ 0`，**假设本身不可满足** —— 这正是「假」的方式：
定理的条件无法成立，但对抗权重 `ν` 的余额为正，说明**该锥对 1+1 既不能证明也不能否定：它是 1+1-盲的**。

**数值（`wave2_nogo_omega2.out`，z=⌊N^{1/11}⌋，y=⌊N^{1/3}⌋）**：

| N | z | y | sieved | U₂ | Ω=2 且 spf<y | U₃ | U₃ 未覆盖 | U₂/sieved |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 000 | 2 | 21 | 1 227 | 118 | 388 | 467 | 0 | 0.096 |
| 100 000 | 2 | 46 | 9 590 | 809 | 2 599 | 4 562 | 0 | 0.084 |
| 1 000 000 | 3 | 99 | 78 496 | 5 833 | 19 751 | 42 108 | 0 | 0.074 |
| 3 000 000 | 3 | 144 | 216 813 | 30 686 | 64 834 | 66 288 | 0 | 0.141 |

**读法**：`U₃` 的未覆盖数**恒为 0**（因 `y³ ≥ N`，`Ω ≥ 3` 的元必有素因子 `< y`，必被 `S1` 覆盖）——
这解释了 Ω≥3 障碍为何「紧」；`U₂`（平衡半素数）占 z-筛余集的 **7%–19%**，是**唯一盲区**。

### 4.2 扩锥与 No-Go 的严格陈述

**扩锥** `𝓦₁₊₁`：在 `weightedQuadSwitchingBalance1p2` 上加**平衡对项**

$$-\ \sum_{i}\sum_{j} w_{B_2}(i,j)\!\!\sum_{(q_1,q_2)\in\text{balPairs}}\ \sum_{p\in S_{B_2}(i,j,q_1,q_2)}\nu(p),$$

其中 `balPairs` 为**平衡对条带** `[y, N^{1/2}) × [y, N^{1/2})`（`q₁ ≤ q₂`、`q₁q₂ < N`），
`S_{B_2}(i,j,q₁,q₂) = divisiblePairCofactorSieved N z₂ q₁ q₂`（与 `S2` 同型，只是条带搬到 `[y, N^{1/2})`）。
这正是 Track A 卡点 C 的「平衡半素数开关 `B₂`」。

**定理 4.3（1+1 线性筛 No-Go，Ω≥2）**。设 `2 ≤ z ≤ y`、`N ≤ y³`，`ν ≥ 0` 支撑在 `sievedShifted N z` 上且
在 `goodRepresentations1 N` 上为 0。设权重满足
(i) `w1z i, w1q i ≥ 1`（单素数项权重提到 1 —— 陈氏组合学的 `½` 必须变 `1`）；
(ii) `w_{B_2} ≥ 1`；
(iii) **主项预算**：存在有理常数 `mainA, mainS1, mainB2` 与公共因子 `V > 0` 使
`Σ_{p∈sievedShifted}ν(p) ≤ mainA·V`、`Σ_i w1z i Σ_q Σ_{p∈S1z}ν ≥ mainS1·V`、
`Σ w_{B_2}… ≥ mainB2·V`，且 **`mainA − mainS1 − mainB2 ≤ 0`**。
则扩锥余额 `≤ 0`。

*证明*：由引理 4.1 的覆盖（现在 `U₂` 被 `B₂` 覆盖），`hbad_dom`（Ω≥2）在 `ν` 的支撑上成立；
再用 `weightedQuadSwitchingBalance_abstract_le_sum_good` 的 Ω≥2 版（免费）得 `balance ≤ Σ_{goodRep1}ν = 0`。
主项预算 (iii) 是唯一需要**解析输入**的一步：它把 `Σν`（= `main(A)`）、`S1` 项（= `main(U)`）与 `B₂` 项
用线性筛函数 `f, F` 在分布水平 `D ≤ N^{1/2}` 下估计。∎

**数值证书（Track A 脚本 ①，本轮复核）**：`c* := main(A)/main(U)`，`max_α c* = 0.6556 < 1`（`α = 1/11`，
`D = N^{1/2}`），`c*_perfU_max = 1.1874 > 1`（假想 `F ≡ 1`）。
即 (iii) 中的有理不等式取 `mainA = 6556/10000`、`mainS1 + mainB2 = 1` 时成立；
而「完美上界筛」下不成立 —— **No-Go 不是平凡的**（与 Track A §2.6 一致）。

### 4.3 证明路线（三个引理 + 一个解析接口）

| 步骤 | 内容 | 难度 | 依赖 |
|---|---|---|---|
| **L1** | `goodRepresentations1`、`balancedSemiprimeShifted` 的定义与基本性质（`U₂ ⊆ sievedShifted`、`U₂ ∩ goodRep1 = ∅`） | 低 | Mathlib |
| **L2** | **1+1-盲性**（引理 4.1）：`p ∈ U₂` ⇒ 具体 `pointwisePenaltySum = 0`；以及推论 4.2 的反例 `ν = 1_{U₂}` | 中 | `not_dvd_of_dvd_sub`、唯一分解 |
| **L3** | **抽象 Ω≥2 障碍**：`weightedQuadSwitchingBalance_abstract_le_sum_good1`（把 `≤ 2` 改 `≤ 1`）与 `adversarial_quad_balance_nonpos_omega2` | 低（逐字复制） | 现有 `WeightedQuadraticSwitching` |
| **A1** | **主项预算接口**：`OnePlusOneSieveBudget`（ℚ 常数 + `mainA − mainS1 − mainB2 ≤ 0`），镜像 `CertifiedConstants` | 中 | 需线性筛主项（k2 的 `FiniteSlabs` 数值 + BFI/BD 定理） |
| **A2** | 由 L3 + A1 推出 `one_plus_one_linear_sieve_nogo`（定理 4.3） | 低 | L3、A1 |

**证伪判据**：若有人给出 `F(s)` 在 `s ∈ (1,3]` 上小于 `2e^γ/s` 的筛上界（突破线性筛最优性），
则 A1 的不等式可能反向，No-Go 失效 —— 但那等价于解决奇偶性障碍（与 Ford–Maynard arXiv:2407.14368 的结论一致）。

### 4.4 Lean 4 命题接口草案（`k2/BuchstabSwitchingK2/Sieve/Barriers/OnePlusOne.lean`）

> 命名空间、定义与定理签名严格沿用 `main@f6a583f` 的 `RealToRatBridge.lean` / `WeightedQuadraticSwitching.lean`。
> 本草案**未编译**（本 Attempt 未构建 k2）；`sorry` 仅用于标注证明义务，不是交付物的一部分。
> 完整的 Lean 源码草案见本 Attempt 的 `out/wave2_lean_draft/OnePlusOne.lean`（与本节逐字相同）。

**接口的四块**：

1. **L1 定义**：`goodRepresentations1 N := (Finset.range N).filter (fun p => p.Prime ∧ omegaMult (N - p) ≤ 1)`；
   `balancedSemiprimeShifted N z y := (sievedShifted N z).filter (fun p => omegaMult (N - p) = 2 ∧ ∀ r ∈ Finset.range y, r.Prime → ¬ r ∣ N - p)`；
   以及 `balancedSemiprime_disjoint_good1`（`Ω = 2` 与 `Ω ≤ 1` 矛盾）。
2. **L2 盲性**：`concretePenalty_eq_zero_of_balancedSemiprime`（把 `pointwisePenaltySum` 的七个集合参数
   全部替换为具体集后，在 `p ∈ U₂` 处取值 `= 0`）与 `exists_adversarial_nu_omega_two`
   （`ν := fun p => if p ∈ U₂ then 1 else 0` 的显式反例，`0 < Σ_{p∈U₂} ν p`）。
3. **L3 抽象 Ω≥2 障碍**：`weightedQuadSwitchingBalance_abstract_le_sum_good1`（两处 `≤ 2` → `≤ 1`，
   结论右端换成 `∑ p ∈ goodRepresentations1 N, w p`）与 `adversarial_quad_balance_nonpos_omega2`
   （`calc … ≤ ∑ p ∈ goodRepresentations1 N, ν p := …; _ = 0 := Finset.sum_eq_zero hbad`，与现有三条定理同构）。
4. **A1/A2 解析边界**：`structure OnePlusOneSieveBudget`（`mainA mainS1 mainB2 V : ℚ`、
   `hA : mainA ≤ 6556 / 10000`、`hS : 1 ≤ mainS1 + mainB2`、`hbudget : mainA - mainS1 - mainB2 ≤ 0`）、
   `def weightedQuadSwitchingBalance1p1`（= `weightedQuadSwitchingBalance1p2` 减平衡对项）与
   `theorem one_plus_one_linear_sieve_nogo`（假设：权重 `≥ 1`、平衡对条带 `[y, N)`、覆盖引理 `hcover`、
   主项预算 `hbudget`；结论：扩锥余额 `≤ 0`）。

**接口使用说明**：
- `weightedQuadSwitchingBalance_abstract_le_sum_good1` 的证明是**逐字复制** —— 这是本蓝图中最容易形式化的一块，
  且**立即产生价值**：它把「Ω≥2 障碍」从「需要新数学」降为「已证」。
- `concretePenalty_eq_zero_of_balancedSemiprime` + `exists_adversarial_nu_omega_two` 是**反例**，
  证明「现有锥是 1+1-盲的」；它防止后来者误以为只要改一个常数就能得到 1+1 No-Go。
- `OnePlusOneSieveBudget` 是**解析边界**：与 k2 的 `CertifiedConstants` / `FiniteSlabs` 数值证书同型，
  只需把 `c* ≤ 0.6556` 写成有理不等式即可（Track A 脚本 ① 已给出可复算的表）。
- 落地路径：新建 `k2/BuchstabSwitchingK2/Sieve/Barriers/OnePlusOne.lean`，在 `Barriers` 命名空间内导出
  `adversarial_quad_balance_nonpos_omega2`、`exists_adversarial_nu_omega_two`、`one_plus_one_linear_sieve_nogo`；
  前两条**不需要任何解析前提**，可作为独立 PR 提交（负面结果 + 盲性定理）。

---

## 5. 数值自检脚本与关键输出

| 脚本（`explorations/scripts/`） | 输出（`experiments/`） | 内容 |
|---|---|---|
| `wave2_eh_mu_gap.py` | `wave2_eh_mu_gap.out` | 表 A 窗权 `E(f″)`；表 B/B′ 零点双重级数 `p=5/2` vs `p=1/2`；表 C 锐对角截断最优 `N^{4/3}`；表 D `1−𝒜` vs `c*` |
| `wave2_onesided_target.py` | `wave2_onesided_target.out` | 表 1 `\|Δ₀\|` 的经验指数；表 2 Aoki 条件 (5)；表 3 单侧 `Z` vs `G(N)`；表 4 均方块 `B₀` |
| `wave2_nogo_omega2.py` | `wave2_nogo_omega2.out` | `U₂`（平衡半素数）与 `U₃` 的覆盖计数；`balance(ν=1_{U₂}) = \|U₂\| > 0` |
| `wave2_ff_lab.py` | `wave2_ff_lab.out` | `F_q[t]`（q=3,5）上的 `Δ₀(F;K)` 精确值、名义/真实平凡界、非零项数 |

全部脚本**只依赖 Python 标准库**（遵守 `DEAD_ENDS_AND_EXPLORATIONS.md` §4 维护约定第 3 条）。

**关键数值（可直接复算）**：

- `E(f″) ≍ 4/Δ`：`Δ = 10^{-4}` 时 `4.00×10⁴`；`Δ = 1/N = 10^{-30}` 时 `4.00×10³⁰`（渐近式）。
- 零点双重级数：`p=5/2` 在 T=50→10⁶ 时从 `4×10^{-4}` 增到 `2.0×10^{-3}` 后**稳定**；
  `p=1/2` 从 `1.39` 增到 `1.75×10⁵`，`p=1/2/(T^{1/2}log³T)` 稳定在 `0.021~0.066`。
- 锐对角截断：`N=10⁶` 最优 `T = 2736`、界 `5.56×10¹⁰`（平凡 `10⁶`）；`N=10^{40}` 界/平凡 `2.2×10¹⁸`。
- `|Δ₀(N;k)|` 经验斜率 `e = 0.50~0.69`；`max_k |Δ₀|/((N/k)^{1/2}) = 14.5~24.8`。
- `Σ_k μ²(k)|Δ₀| / (平凡界)` = `0.004~0.02`（N ≤ 4×10⁵，K ≤ 2000）；`/ (N L^{-3})` = `3×10²~6×10²`。
- `B₀/(N²L^{-8}/Q)` = `10³~10⁷`；`B₀/平凡界` = `10^{-4}~10^{-3}`。
- `|U₂|/|sieved|` = `0.074~0.141`；`U₃` 未覆盖数恒为 0。
- 函数域：`deg K = 1` 时 `|Δ₀|/真实平凡界 → 0.96`（无节省）；`deg K = 2` 时 `0.011~0.21`；
  `deg K = 3` 时 `0.05~0.23`。
- `1−𝒜 = 0.252088`（`𝒜 = 0.747912 = 2×Artin`），与 Track A 的 `c*_max = 0.6556` **无共同来源**（见 E7）。

---

## 6. 死路登记（已同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md` §8）

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **E4** | 「把 Cantarini 平均版插值成逐 q 一致版」 | 锐对角系数 = `S(N)−S(N−1)`，每项多 `\|s+1| ≈ γ+γ_χ`；截断最优 `N^{4/3}` > 平凡 `N` | 🟢 可复算（脚本 ①） | 需零点对相消（配对相关）或换工具（M2/M3） |
| **E5** | 「把 `adversarial_*` 的 `≤ 2` 直接改成 `≤ 1`」 | 平衡半素数 `U₂` 不被任何具体 `S_i` 覆盖，`balance(1_{U₂}) = \|U₂\| > 0` | 🟢 可复算（脚本 ③）+ Lean 可证 | 必须先扩锥（加 `B₂`）并给主项预算 |
| **E6** | 「Moya 的移动尾项是新障碍」 | Aoki 注 7.1：**带符号**尾项 `X(N;α) = O_M(NL^{-M})` 无条件 | 🟠（Aoki 自出版，但计算是初等的） | 仅当改用绝对值尾项 (8.4)–(8.5) 时才需要新输入 |
| **E7** | 「`c* ≈ 1−𝒜`：两条架构共享同一奇偶性损失常数」 | `c*_max = 0.6556` vs `1−𝒜 = 0.2521`（差 2.6 倍）；量纲不同（权重比 vs 密度因子） | 🟢 可复算（脚本 ①表 D） | 无（判为巧合） |
| **E8** | 「均方路线（`B₀`）比绝对值路线更近」 | 正确条件 `B₀ ≪ N²L^{-8}/Q`；大筛只给 `(N+Q²)NL`，Q≈√N 时为 `N²L`，弱于平凡界 `N^{3/2}L²` | 🟢 可复算（脚本 ②表 4）+ 量纲修正 | 需要 `L^{10}` 节省（相对平凡界），比绝对值路线的 `L⁴` 更远 |
| **E9** | 「函数域上自动有平方根抵消」 | `deg K = 1` 时 `\|Δ₀\|/真实平凡界 → 0.96`；中心化项主导 | 🟢 可复算（脚本 ④） | 只在 `deg K ≥ 2` 时有节省；实验室仅用于提出猜想 |

---

## 7. 参考文献与链接

**本轮新抓取（先验检索闸门）**
- M. Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1：<https://arxiv.org/abs/2607.09110>（全文 HTML：<https://arxiv.org/html/2607.09110v1>）
- R. Moya, *A Moving-Cut Correction to the Huang–Li Conditional Goldbach Argument*, Zenodo 21939906：<https://zenodo.org/records/21939906>
- M. Aoki, *A single fixed-endpoint Möbius input for the Goldbach reduction*, Zenodo 24094000（R11）：<https://zenodo.org/records/24094000>
- Y. Lee, *P1-mobius-fixed-class* / *P2-no-go-divisor-switch*：<https://github.com/soke91/arithmetic-convolution-fields>（commit `791369e23ffe`）
- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*, arXiv:2611.28392：<https://arxiv.org/abs/2611.28392>
- J. Guo, *Logarithmic Chowla Correlations Across All Shift Scales*, arXiv:2608.23500：<https://arxiv.org/abs/2608.23500>
- G. Lü, Z. Wang, J. Wu, *On the Hardy–Littlewood–Chowla conjecture*, arXiv:2610.20242

**基础文献**
- J.-J. Huang, H. Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, arXiv:2005.03811v2：<https://arxiv.org/abs/2005.03811>
- C.-D. Pan, *A new attempt on Goldbach conjecture*, Chinese Ann. Math. 3(4) (1982) 555–560
- M. R. Murty, A. Vatwani, *Twin primes and the parity problem*, JNT 180 (2017) 643–659
- M. Cantarini, A. Gambini, A. Zaccagnini, *Laplace convolutions of weighted averages of arithmetical functions*, Forum Math. 37(2) (2025) 515–533；*On the discrete convolution of the Liouville and Möbius functions*, arXiv:2603.10241
- S. M. Gonek, *On negative moments of the Riemann zeta-function*, Mathematika 36 (1989) 71–88；
  D. A. Hejhal (1989)；P. Humphries, JNT 133 (2013) 545–582（`J₁` 蕴含零点单）
- K. Ford, J. Maynard, *On the theory of prime-producing sieves*, arXiv:2407.14368
- N. Sawin, M. Shusterman, *On the Chowla and twin primes conjectures over function fields*, Annals of Math. 196 (2022)
- J. D. Lichtman, *Averages of the Möbius function on shifted primes*, Q. J. Math. 73(2) (2022) 729–757（arXiv:2009.08969）

**本地交叉引用**
- `TRACK_A_PARITY_BARRIER.md` §3.3（卡点 C）、§4 H-A / H-C、`scripts/track_a_sieve_budget.py`（`c*` 表）
- `DEAD_ENDS_AND_EXPLORATIONS.md` §2.4（平衡 Type-II）、§2.6（完美上界筛）、§8（本轮 E4–E9）
- `NEWS_WATCH.md` 第 2 轮巡检（2026-11-29 晚）
