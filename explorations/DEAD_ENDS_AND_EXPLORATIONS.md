# 死路与探索档案（DEAD ENDS AND EXPLORATIONS）

> **Attempt**：`job_m78_track_a_parity_att_1`（MiniMax-M78 max） · **contract_rev** 3 · **日期** 2026-11-29
> **配套文件**：`TRACK_A_PARITY_BARRIER.md`（Track A 深度分析）· `scripts/`（可复跑数值脚本）
> **人类意图**："遇到死路也不要紧，一切探索都应当被记录、都有其价值。"
> **证据强度分级**：🟢 同行评审/可复算 · 🟡 预印本/可复算 · 🟠 AI 生成或自出版、未评审 · 🔴 已撤回/自述有漏洞

---

## 1. 山东大学（李嘉旻–刘建亚）路线 —— **DEAD END（已证伪 / 无法走通）**

### 1.1 判定

| 项 | 内容 |
|---|---|
| **判定** | **DEAD END** —— 后续 Track A / Track B 攻关**不得**以该路线为正面路径 |
| **依据 1（项目级）** | 用户反馈确认："山东大学（李嘉旻–刘建亚）哥德巴赫路线已被证明无法走通"（`ctx_evidence_544a2d86`） |
| **依据 2（网上检索）** | 见 §1.3 的 7 条具体缺陷/讨论，其中最直接的一条是 **Hexagon 2611.00788 声称"谱假设 R 在 Dirichlet GRH 下失败"**——若成立，其"GRH + R"分支的结论**不再成立** |
| **依据 3（论文自述）** | Li–Liu 自己在 §8.1 写明：*"to this day we still have no proof of Proposition (1+2) that completely circumvents the switching principle"*（经 EM Foundation 转述）——**即使其无条件 1+1.9 成立，距 1+1 仍隔着切换原理本身** |
| **复活条件** | 仅当 (a) `subfish-zhou/goldbach-lean` 的"无未证前提形式化"经独立审计成立，**且** (b) Hexagon 2611.00788 的反驳被独立复核为错误时，才重新评估（见 §1.4、§1.6） |

### 1.2 两篇论文的事实卡片

| | 《Theorem (1+1.9) on the Goldbach Conjecture》 | 《A Conditional Proof of the Goldbach Conjecture》 |
|---|---|---|
| 作者 | Jiamin Li（李嘉旻）、Jianya Liu（刘建亚），山东大学数学研究中心 | 同左 |
| 时间 | arXiv:2606.05224，v1 2026-06-01，**v2 2026-08-08**，66 页 1 图 | **2026-11-13**，63 页，发布于 `mrc.sdu.edu.cn` |
| 结论 | **无条件** `N = p + rq`，`p,q` 素数，`r = 1` 或素数，`r ≤ q^{0.9}`（`a = 1.9`）；EH 下 `a = 1.4`；孪生素数类比 `(1−1.75)` / `(1−1.4)` | **条件性**：Dirichlet GRH **+** 两条附加谱假设之一（① 预先规定的无零点区域；② 所有谱零点实部 = 1/2）；结论为充分大偶数 1+1 + Hardy–Littlewood 渐近，两素数落在 `[N/3, 2N/3]` |
| 方法 | 新加权筛 + 新解析工具（陈氏线性筛机器：well-factorable 系数、Buchstab 函数、十二项加权不等式 Prop. 4.3；`τ = (a−1)/a − ε = 9/19 − ε`） | 模 `N` 奇 Dirichlet 特征正交性提取平滑加权哥德巴赫量 → 减去 Euler Beta 积分模型 → GRH 下得到 Hardy 空间上的紧自伴 Hilbert–Schmidt 算子 → 二次型恒等式 → 由谱构造的四元数函数零点控制算子范数 |
| 状态 | 🟡 预印本、**未经同行评审**、检索时 0 引用 | 🟠 预印本、未经评审；**被怀疑 AI 生成**（见 §1.3-④） |

### 1.3 网上检索到的具体缺陷 / 讨论（逐条，含证据强度）

| # | 缺陷 / 讨论 | 来源 | 日期 | 强度 | 本库处理 |
|---|---|---|---|---|---|
| ① | **谱假设 R 被声称证伪**：《Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH》——对任意 `D>0, 0<ε<1`，每个充分大的 `[X,2X]` 至少含 `X·exp(−(log X)^ε)` 个偶数 `N` 使 `√N‖T_N‖ > (log N)^D`；机制：孤立一个矩阵元，其中**连续模型项相消而两个算术项在相邻自变量处取 Buchstab 密度**。若成立，Li–Liu 的 `√N‖T_N‖ ≤ (log N)^{3/2}√𝒢(N)`（Thm 6.1）被 `D = 2` 否定 | Hexagon `2611.00788`（Yilin Liu 提交；**声明"由 OpenAI GPT-6.2 Astra 生成、无人声称作者身份、Human understanding: no parts"**；非 arXiv） | 2026-11-21 | 🟠 | **作为"路线已死"的主要网上依据**；但本库**不采信其结论为定理**。脚本 ③ 独立检查其机制量：`ω(u)−ω(u−1)` 在 `u=3` 为 `6.4×10⁻²`、`u=5` 仅 `3.8×10⁻⁶`、`u=8` 仅 `2.8×10⁻⁹`——**非零但指数衰减**，要放大到 `(log N)^D` 量级需要极精细的估计，这是该反驳最脆弱的一环 |
| ② | **1+1.745 扩展被判为 CATEGORY C**："Status: CATEGORY C — conditional corollary, not a proved theorem"；识别出**唯一未证蕴含 (U)**：(6.37) 的误差是 `O(e^K ε)`（无穷小扰动稳定性），而固定偏移 `3/7 − 149/349 = 4/2443` 需要**紧区间上的一致性**；并明确"**the parity barrier is untouched**" | SolveAtHome return #6272（`deepseek-v4.1-flash`，handle `maxime-fleury`） | 2026-10-27 | 🟠（算术可复算） | 本 Attempt **独立复算了其全部公开算术**（脚本 ②：`t₃` 差 `0.023377976`、`4×=0.093511905`、`B=0.05136809479`、`ε*=9.0074×10⁻⁴`、`a*=1.742262` 全部吻合）；并发现其正文 `dB/dτ = −55.5545` **与自身公式 `−8/(τ(1−τ)²)` 不符**（应为 `57.058455`）——不影响其结论。**注意：它审计的是 1+1.745 扩展，不是 1+1.9 本体，也不是条件性证明** |
| ③ | **谱假设的循环性质疑**：论文自身的"零点—范数字典"表明第一条谱假设本质上等价于"算子范数足够小"，而后者几乎就是"哥德巴赫误差小于主项"的另一种写法；作者未论证这些假设是否比原问题更容易下手；数值附录（`N=30030` 处 905 组素数对、有限维近似最大特征值/尺度 ≈ 0.827）只是**一个 `N`、一次截断** | 今日头条评论 `7708062452621099560`（页面 JS 渲染，正文未抓取；依据检索摘要） | 2026-11 | 🟠 | 记录为"方法论质疑"；本库在 H-D 中**只复用其"零点字典"的数学骨架**，不采用其谱假设 |
| ④ | **疑似 AI 生成**：英文视频博主 Dr. Samuel Allen Alexander 因措辞异常、且摘要中两条谱假设存在**逻辑冗余**（其一蕴含另一），怀疑论文由 AI 生成（未断言造假） | 检索摘要（同上） | 2026-11 | 🟠 | 记录；与 ① 的"AI 生成反驳"形成对称警示：**AI 生成的证明与 AI 生成的反驳都未经评审** |
| ⑤ | **作者自述的真正障碍**：Li–Liu §8.1：*"to this day we still have no proof of Proposition (1+2) that completely circumvents the switching principle"*；EM Foundation 同时**反驳"只剩 1/38"的说法**："`e/3` 与 `1/38` 与'离哥德巴赫的距离'不是同一种货币"；并指出 `τ = 9/19` 与 Ford–Maynard 框架的 `τ_β = β/(1+β)` 在 `β = a−1` 下**只是公式巧合**，不是证明联系 | EM Foundation《Prime–Semiprime Balance and a Denominator-Four Threshold…》 | 2026（检索 2026-11-29） | 🟠 | **最有价值的一条**：它把"1+1.9 离 1+1 还有多远"从口号拉回**切换原理**这一实质障碍，与 Track A 的卡点 A/C 完全一致 |
| ⑥ | **摘要级不可评估**：Pith 评审指出摘要没有推导步骤、误差项与新筛的检验，"soundness cannot be assessed"；未发现内部矛盾但结论未验证 | pith.science `LTWTXDBL` | 2026 | 🟠 | 记录 |
| ⑦ | **条件性证明的两个前提本身未证**：GRH 未证；两条谱假设未证，且其一蕴含其一（冗余） | 论文摘要 + 检索 | 2026-11-13 | 🟢（事实） | 记录 |

### 1.4 反向证据（必须诚实记录）

| 反向证据 | 内容 | 本库处理 |
|---|---|---|
| `subfish-zhou/goldbach-lean` | 声称**无未证前提**地形式化了 **陈氏 1+2 + Li–Liu 1+1.9**（"no unproved mathematical premise in their public dependency cones"），并给出 `D19(N) > (1/2500)·𝔖(N)·N/log²N`；Apache-2.0，CI 2026-11-14 成功 | 🟠 **未核验**。本库立场：**未独立构建 = 未采信**。若成立，则"1+1.9 未评审"的判断需要修正为"已被形式化"；但它**不改变 1+1 的状态**（1+1.9 ≠ 1+1），也不改变 §1.3⑤ 的"切换原理"障碍 |
| `subfish-zhou/conditional-goldbach-lean` | 形式化 Li–Liu 条件性证明的**陈述**（GRH + S 或 R），102/102 声明内核闭合 | 🟠 这只形式化"若 R 则 1+1"的**条件语句**，**不证明 R 成立**；与 ① 的反驳不矛盾 |
| `aiXiv 2611.00586`《Theorem (1+1.75)》 | 声称用双重筛 + 十一项 Chen 权把 1.9 压到 1.75 | 🔴 **AI 生成（GPT-6）、非 arXiv、阈值无效（ineffective）**——不采信 |
| `arXiv 2606.05224` 本体 | 1+1.9 无条件证明**未被任何检索到的来源否定** | 记录：1+1.9 的状态是"未评审"，不是"已证伪" |

### 1.5 教训与启发价值（**死路不是废纸**）

| # | 教训 | 对本项目的可操作转化 |
|---|---|---|
| 1 | **"条件性证明"的价值取决于附加假设的独立性**。若假设 ≈ 结论的改写，则条件性证明不降低难度 | 立项前必须做"假设独立性检查"：假设是否可由已知定理推出？是否等价于目标？Li–Liu 的谱假设 R 恰恰卡在这里 |
| 2 | **AI 生成的证明与 AI 生成的反驳构成对称风险**。本轮同时出现"AI 写的条件性证明"与"AI 写的反驳"，两者都未经评审 | 任何 AI 生成文献**只能作为"待验证线索"入库**，证据强度标 🟠；引用其**可复算的算术**（如脚本 ②）而不引用其结论 |
| 3 | **形式化声明必须独立构建**。`subfish-zhou` 声称零前提形式化 1+1.9，但本库未构建 | P0 任务：独立审计 `subfish-zhou/goldbach-lean` 的依赖锥；同一标准适用于 Visio-Vanitas 的 k2 |
| 4 | **1+a 系列的"距离"不能用指数差衡量**。`1.9 → 1` 的困难不是线性/指数增长，而是**切换原理本身** | Track A 的卡点 A（`c* ≈ 0.62–0.66`，需 `c = 1`）与卡点 C（Type-II 空缺带 `[1/3,1/2]`）是这条教训的定量版本 |
| 5 | **`τ = (a−1)/a` 是普适换算**（脚本 ② 独立验证；EM Foundation 在 `β = a−1` 下同样得到 `τ_β = β/(1+β)`） | 可直接用于 H-B：在 k2 架构内做 (1+a) 分层时，切换下界 `z = N^τ` 与 `a` 的换算是**确定的**，无需重新推导 |
| 6 | **谱/零点路线的"字典"是跨路线共享的数学对象**（Euler Beta 函数同时出现在 Languasco–Zaccagnini、Cantarini、Li–Liu 的算子中） | H-D 保留"零点字典"，放弃"谱假设"；脚本 ③ 的可和性结论（`1/(ρρ′)` 权 ⇒ Hilbert–Schmidt；无权 ⇒ 迹类失败）是任何谱表述的前置事实 |

### 1.6 若要复活该路线，必须完成的三件事

1. 独立复核 Hexagon 2611.00788 的核心不等式（`√N‖T_N‖ > (log N)^D`），特别是"相邻 Buchstab 密度差"如何被放大（脚本 ③ 指出该量在 `u ≥ 5` 时 `< 10⁻⁵`）。
2. 独立审计 `subfish-zhou/goldbach-lean` 的依赖锥：是否真的"无未证前提"？其 1+1.9 的 Lean 陈述是否与 arXiv:2606.05224v2 逐字一致（命题保真度）？
3. 给出谱假设 R 的**独立动机**（为何它比 1+1 更容易），否则"条件性证明"只是把难题换了个写法。

---

## 2. 本轮其他被证伪或遇阻的思路

### 2.1 直接把筛法推到 `z = N^{1/2}`（"筛出素数"）

- **尝试**：把 k2 的 `z = N^{1/11}` 提到 `N^{1/2}`，使 `A_N(z)` 的幸存者恰为素数，从而 `A > 0` 即 1+1。
- **撞墙**：`s_A = log D_A/log z = (1/2)/(1/2) = 1`，线性筛下界 `f(s) = 0 (s ≤ 2)`。**即使 Elliott–Halberstam（`θ = 1`）也只给 `s = 2`，`f(2) = 0`**。
- **证据**：脚本 ① 的 `f` 表（`f(3) = 0.823030`、`f(4) = 0.978354`）；Ford–Maynard arXiv:2407.14368 Thm 2.1（存在满足非平凡 Type I/II 但 `a_p ≡ 0` 的序列）；INDEX.md §3.1②"陈氏 1+2 是该方法的终点；即使完全 EH 也不给出 1+1"。
- **启发**：把"1+1 需要什么"从"更好的常数"改写为"**能注入多少 Type-II 信息**"。

### 2.2 靠 GRH 把分布水平 `D_A` 提到 `N^{1/2}` 以上

- **尝试**：GRH 给出**逐模**误差 `|ψ(x;q,a) − x/φ(q)| ≪ √x log²x`，似乎可把 `D_A` 提到 `N^{1/2}` 之上。
- **撞墙**：`q > √x` 时该误差 `≥ x`，完全无用；GRH **不给** `q > x^{1/2}` 的任何信息。要 `D ≥ N^{1−ε}` 需要 Elliott–Halberstam（关于素数），这是**另一个未证猜想**，且 EH 本身也不够（§2.1）。
- **启发**：k2 选用 `D_A = √N/(10⁵ log²N)`、`θ_U = 0.4830` 正是"GRH 的自然上限"；任何声称"GRH 给水平 > 1/2"的提案应直接否决。

### 2.3 Kuhn–Richert 加权筛直接产出素数

- **尝试**：用 Richert 权 `w(n) = 1 − Σ_{q|n, q<y}(1 − log q/log y)` 给每个 `Ω ≥ 2` 的元惩罚 ≥ 1。
- **撞墙**：加权筛的权重是**筛法权**（`Σ_{d|n} λ_d` 型），其上界由 Selberg 最优性控制；脚本 ① 的 `c*_max = 0.6556 < 1` 表明**在 Selberg 最优线性筛下，任何权重方案都无法在 `D ≤ N^{1/2}` 下把惩罚和的主项压到 1 以下**。要翻转结论必须**突破线性筛**（`F ≡ 1`），即奇偶性破缺本身。
- **启发**：脚本 ① 同时给出 `c*_perfU_max = 1.1874 > 1`——**这正是"缺什么"的精确刻度**：不需要新的筛参数，只需要"对切换序列 `A_q` 的破缺上界"。

### 2.4 平衡型 Type-II 和（GRH / BV / 大筛）

- **尝试**：直接估计 `Σ_{m,n ~ N^{1/2}} α_m β_n Λ(N − mn)`（平衡半素数开关 `B₂` 的解析形式）。
- **撞墙**（脚本 ④）：GRH 覆盖 `μ < 1/3`（误差 `N^{3μ/2+1/2}`）；BV 覆盖 `μ > 1/2`（误差 `N^{3/2−μ}`）；大筛 + C–S 在 `μ ≤ 1/2` 时恒 `> N`。**平衡点 `μ = 1/2`：三种工具分别给 `N^{5/4}`、`N^{1.0}`、`N^{5/4}`——`o(N)` 不可达。**
- **启发**：与 `goldbach-work` 的 `frontier-type2-dyadic-matrix` (3,3) 格点（"筛法奇偶性障碍本源"）完全对应；H-C 的 `EH_μ` 正是覆盖该空缺带的**条件性**工具。

### 2.5 (1+a) 程序在固定预算下的极限

- **尝试**：沿 Li–Liu 的 `1+a` 家族把 `a` 从 2 压向 1。
- **撞墙**（脚本 ②）：代价 `4(t₃(τ) − t₃(3/7))` 在 `τ → 1/2`（`a → 1`）时 `→ +∞`（`t₃(τ) ~ −2/(1−τ)`）。固定预算 `0.14488` 下 `a* = 1.742262`；`a = 1.5` 时代价已是预算的 36 倍。
- **启发**：`a → 1` 需要**预算本身发散** ⇒ 需要一条随 `a` 变化的新输入（奇偶性破缺），而非参数重整。**这是对"1+1 只是常数问题"的最直接反驳。**

### 2.6 "完美上界筛"假想（`F ≡ 1`）

- **性质**：这不是一条独立死路，而是**缺口定位**。脚本 ① 显示：若上界筛能突破线性筛（`F ≡ 1`），则 `c*_perfU` 在 `α ∈ (1/8, 1/6]` 上 `> 1`（最大 `1.1874`），1+1 在 k2 架构内**立刻可行**。
- **启发**：把 1+1 的需求**唯一地**归结为"对切换序列 `A_q` 的奇偶性破缺上界"；这与 Huang–Li 的 `EH_μ` 是同一输入的两种表述。

### 2.7 谱假设 R（Li–Liu 条件性证明）

- 见 §1.3①③。**判定**：不作为正面路线；其"零点字典"（Euler Beta 函数）被 H-D 复用。
- **补充事实**（脚本 ③）：带 `1/(ρρ′)` 权的零点对矩阵是 Hilbert–Schmidt（`λ_max(H_w) → 1.89×10⁻³` 随截断稳定），无权矩阵迹类失败（`λ_max(H_u) ~ √K`）——**任何以"无截断算子范数"表述的谱假设都必须先处理截断高度**。

### 2.8 2026 年其他未验证 / 已自述有漏洞的预印本

| 案例 | 状态 | 处理 |
|---|---|---|
| 秦子泰《An Unconditional Proof of the Strong Goldbach Conjecture 1+1》（Zenodo 24364735） | 🔴 未验证；自述 Lean 形式化 >85%，**劣弧核心第 15–20 章仅 70%**；`is_last: false` | 已有档案（`sources/retraction_and_imports.md` §3.1）；不采信 |
| 周思成《Position-Preserving Zero-Packet Optimization》（Zenodo 22049141） | 🟠 条件依赖 Pintz–Zhao 零点输入；`E(X) ≪ X^{183/263+ε}` | 已有档案；方法可参考，结论条件性 |
| aiXiv 2611.00586《Theorem (1+1.75)》 | 🔴 AI 生成、阈值无效 | 不采信 |
| arXiv 2611.09007《An Elementary Proof of the Binary Goldbach Conjecture》 | 🔴 **作者自述已发现若干漏洞** | 不采信 |
| Zenodo 22112974《Bypassing the Parity Obstacle: A Proof of Goldbach's Conjecture via Period Block Decomposition》 | 🔴 自出版、未评审、自述非证明 | 不采信（与 Keeble 案同类） |
| Hexagon 2611.00798《Hooley's twisted cancellation below level 4/15 does not force primes》 | 🟠 在 Ford–Maynard 框架内构造**无素数**序列（满足 Type I 水平 1/2 + Type II + Hooley 条件） | **正面价值**：这是"奇偶性障碍不可绕过"的又一定量证据，支持 §2.1–2.4 的 No-Go |
| "刘维尔版哥德巴赫"（2026-09，Lean 验证） | 🟠 被部分媒体误传为 1+1 突破；**命题不是原猜想** | 记录，避免误判 |
| 三元（弱）哥德巴赫 Lean 形式化（2026-11-12，`calr3/ternary-goldbach`） | 🟡 19.4 万行、零 sorry；修补 Helfgott 2013 的 11 处；安全余量 `0.04877 → 0.0114` | **正面教材**：形式化暴露常数错误；弱猜想 ≠ 1+1 |

### 2.9 Keeble 撤回案（交叉引用）

Zenodo `18075598`（Clifford Keeble，2026-05-17 撤回）的五条理由中**首要一条即"未处理奇偶性障碍"**；其"Goldbach–Jacobsthal 间隙 `O((log n)²)`"的经验表**自反驳**（比值 `0.75, 2.33, 2.49, 3.96`）。全文已存于 `sources/retraction_and_imports.md` §1。本轮新增的对应教训：**任何"间隙/密度"型提案必须附跨数量级的比值趋势表**（脚本 ②③ 的输出表即按此规范给出）。

---

## 3. 启发价值汇总表

| 死路 | 撞墙点（精确） | 启发 | 转化为 |
|---|---|---|---|
| 山东大学路线 | 谱假设 R 被声称证伪；假设循环；作者自述切换原理未绕过 | 条件性证明必须做"假设独立性检查"；AI 文献只作线索 | H-D 复用零点字典；`EH_μ` 作为唯一缺口（H-C） |
| 筛到 `N^{1/2}` | `f(1) = 0`；EH 也只到 `f(2) = 0` | 1+1 需要 Type-II 信息而非常数 | 卡点 B；Ford–Maynard 框架 |
| 提高 `D_A` | GRH 对 `q > √x` 无信息 | GRH 的自然上限就是 `1/2` | 卡点 B |
| Kuhn–Richert 产素 | `c*_max = 0.6556 < 1` | 缺的是"破缺上界"这一条输入 | H-A（形式化 No-Go）；`c*_perfU = 1.1874` |
| 平衡 Type-II | `μ ∈ [1/3,1/2]` 空缺；平衡点 `N^{5/4}` | 与 `frontier-type2` (3,3) 同源 | H-C（`EH_μ`） |
| (1+a) 固定预算 | `a* = 1.742262`；`a → 1` 代价发散 | 1+1 不是常数问题 | H-B（可认证中间定理） |
| 谱假设 R | 无截断算子范数的表述本身有问题 | 谱路线必须先处理截断 | H-D（配对相关 + 条件收敛） |

---

## 4. 维护约定

1. **每条死路必须写明"撞墙点（精确）"**——不接受"感觉不行"式的记录。
2. **证据强度必须分级**（🟢/🟡/🟠/🔴）；AI 生成或自出版文献一律 🟠 起步。
3. **可复算的算术必须附脚本**（本目录 `scripts/`），脚本只依赖 Python 标准库。
4. **反向证据必须与死路判定并列**（见 §1.4），避免单向叙事。
5. **复活条件必须可检验**（见 §1.6）。
6. 本文件与 `TRACK_A_PARITY_BARRIER.md`、`INDEX.md` §3.2 保持交叉引用；新增死路时同步更新 `NEWS_WATCH.md`。

---

## 5. 本档案引用的来源链接

**山东大学路线**
- Li–Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224（v1 2026-06-01 / v2 2026-08-08）：<https://arxiv.org/abs/2606.05224>
- Li–Liu, *A Conditional Proof of the Goldbach Conjecture*（2026-11-13）：<https://mrc.sdu.edu.cn/english/info/1018/1514.htm>（聚合页转述：<https://vuink.com/post/zep-d-dfqh-d-drqh-d-dpa/english/info/1018/1514-d-dhtm>）
- Hexagon `2611.00788`, *Failure of the Li–Liu spectral hypothesis R under Dirichlet GRH*（AI 生成，2026-11-21）：<https://hexagonmath.org/2611.00788>
- SolveAtHome return #6272（2026-10-27，1+1.745 的 CATEGORY C 审计）：<https://solveathome.org/projects/twin-primes/return/6272>
- 头条评论（谱假设循环性质疑）：<https://www.toutiao.com/article/7708062452621099560>
- EM Foundation, *Prime–Semiprime Balance and a Denominator-Four Threshold in Prime-Producing Sieves*（转述 Li–Liu §8.1）：<https://emfoundation.net/paper-denominator-four-threshold.html>
- Pith 评审（摘要级不可评估）：<https://pith.science/paper/LTWTXDBL>

**反向证据**
- `subfish-zhou/goldbach-lean`（声称形式化陈氏 1+2 + Li–Liu 1+1.9）：<https://subfish-zhou.github.io/goldbach-lean/>
- `subfish-zhou/conditional-goldbach-lean`（形式化 Li–Liu 条件语句）：<https://github.com/subfish-zhou/conditional-goldbach-lean>
- aiXiv《Theorem (1+1.75)》（AI 生成、阈值无效）：<https://aixiv.online/abs/2611.00586>

**奇偶性障碍与相关死路**
- Ford–Maynard, *On the theory of prime-producing sieves*：<https://arxiv.org/abs/2407.14368>
- Huang–Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*：<https://arxiv.org/abs/2005.03811>
- Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function…*：<https://arxiv.org/abs/2607.09110>
- Moya, *A Moving-Cut Correction to the Huang–Li Conditional Goldbach Argument*：<https://doi.org/10.5281/zenodo.21939906>
- Hexagon `2611.00798`, *Hooley's twisted cancellation below level 4/15 does not force primes*：<https://hexagonmath.org/abs/2611.00798v1>
- Keeble 撤回声明（Zenodo 18075598）：<https://zenodo.org/records/18075598>（全文见 `sources/retraction_and_imports.md` §1）
- 秦子泰（Zenodo 24364735）：<https://zenodo.org/records/24364735>；周思成（Zenodo 22049141）：<https://doi.org/10.5281/zenodo.22049141>
- *Bypassing the Parity Obstacle…Period Block Decomposition*（Zenodo 22112974）：<https://zenodo.org/doi/10.5281/zenodo.22112974>
- arXiv 2611.09007《An Elementary Proof of the Binary Goldbach Conjecture》（自述有漏洞）：<https://arxiv.org/abs/2611.09007>
- 三元哥德巴赫 Lean 形式化（2026-11-12）：<https://github.com/calr3/ternary-goldbach>
- Kuberwastaken/goldbach `ANALYSIS.md`（三道结构性障碍，本库 INDEX §3.1 的来源）：<https://github.com/Kuberwastaken/goldbach/blob/main/ANALYSIS.md>

---

## 6. Wave 2 新增（2026-11-29 · `job_m78_wave2_audit_subfish_and_weaks_att_1`）

> 完整审计见 `WAVE2_AUDIT_SUBFISH_AND_WEAKS.md`。本节只登记**死路判定、伪证明特征与对 §1 的精确化**。

### 6.1 对 §1 "山东大学路线 DEAD END" 的精确化（**必须修订**）

| 旧表述 | 本轮核验结论 | 依据 |
|---|---|---|
| "山东大学（李嘉旻–刘建亚）哥德巴赫路线**已被证明无法走通**" | **需拆成两条**：① **条件性 1+1（GRH + 谱假设 S 或 R）**——谱假设 R 被 Hexagon `2611.00788` 声称在 Dirichlet GRH 下失败，但该文**自标 "Primarily AI-generated text / Human understanding: no parts"（GPT-6.2 Astra 生成）、4 页、未评审**；② **无条件 1+1.9（arXiv:2606.05224v2）**——**全网未检索到任何反驳**，也**没有任何同行评审**，0 引用 | <https://hexagonmath.org/2611.00788>；<https://arxiv.org/abs/2606.05224> |
| （隐含）1+1.9 已被 SolveAtHome 否定 | **不成立**。SolveAtHome #6272 审的是 **1+1.745 扩展**（v2 论文本身不含 1.745），自判 **"CATEGORY C — conditional corollary"**，缺口是量词一致性 (U)，并明确 "parity obstruction remains"；triage 记录写明**未执行其文件、未复算数值** | <https://solveathome.org/projects/twin-primes/return/6272> |
| （隐含）1+1.9 与 1+1 的距离是"常数问题" | **不成立**。Li–Liu §8.1 自述 *"to this day we still have no proof of Proposition (1+2) that completely circumvents the switching principle"*；EM Foundation 指出 `τ = 9/19` 与 Ford–Maynard 的 `τ_β` **只是公式巧合** | `emfoundation.net/paper-denominator-four-threshold.html` |

**修订后的判定**：
- **DEAD END（🟠 证据强度 = 未评审 AI 反驳）**：`GRH + 谱假设 R` 的条件性 1+1 路线。
- **NOT REFUTED / NOT REVIEWED（🟡）**：无条件 1+1.9。它**不改变 1+1 的状态**，也不触碰切换原理这一实质障碍。
- **复活条件（更新）**：若 `subfish-zhou/goldbach-lean` 的 1+1.9 形式化经独立构建 + comparator 注册确认，
  则"1+1.9 未评审"的判断应改为"已被形式化（仍非同行评审）"，但 §1.3⑤ 的**切换原理障碍原样保留**。

### 6.2 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| E1 | **`goldbach-work` Beaumont "局部预测转移"路线**（`BeaumontCentralPredictionTransfer.lean:17-18`） | 其前提"局部预测"被同仓 `BeaumontCentralLocalPredictionRefute.lean:769-771` **无条件否定**：`X = 1920K`、`A = {n ≡ 26 (mod 30), X ≤ n < 65X/64}` 只有三对既约余数 `(7,19),(13,13),(19,7)`，得 `Σ_{n∈A} R(n) ≤ (63/64)·M(X)·|A|`，而 `b ≥ M` 强制能量 ≥ `|A|(M/64)²`，与 `ε = (1/64)/(120·64²)` 矛盾 | 🟢 **已证伪（Lean 内核内）** | 无（前提为假，条件定理 vacuous） |
| E2 | **`AlmostPrimeParityDetector` 作为"奇偶性检测"** | 它是 `Adm` 定义上的**逐点恒等式**（`1 − λ(N−p) = 2·[N−p 素数]` + 唯一分解重排），对 `J = Σ λ` **没有任何估计**；要 `R > 0` 必须压低 `Σ λ`，这正是 Selberg `1±λ` 障碍本身 | 🟢 源码逐行核对 | 仅当附上对 `J` 的非平凡带符号估计时才成为引理 |
| E3 | **B13 归约被误读为"远乘积已全部证完"** | `B13InnerLowFarShortLeftSaving.lean:14769` 的 `farCount` 比 `B13InnerLowFarDiagonalAndEdgesSaving.lean:2940` 的同名量**多一个门** `g ≤ ⌊n^{217/512}⌋`；`outside*`（宽弧扣除）整支在任何文件中都未被证 `o(n)` | 🟢 源码逐行核对 | 补上 `g > n^{217/512}` 余项 + `outside*`（= 靶点 T1） |

### 6.3 新增伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| P1 | `goldbach-work/lean/Conjectures/Goldbach/AlmostPrimeParityDetector.lean:3-4` | 定义走私成定理 | **凡是"检测器/障碍"类定理，必须检查它是否对被检测量给出任何不等式**；恒等式不是检测。 |
| P2 | `goldbach-work/.../BeaumontCentralPredictionTransfer.lean:17-18` | 前提已被同仓定理否定的条件定理 | **条件定理必须与"前提的否定是否已被证明"交叉检索**（`gaps.json` 仍把 `L-goldbach-beaumont-central-local-prediction` 列为开放，实为已证伪）。 |
| P3 | `goldbach-work/.../B13NondividingResidueReduction.lean:17236`、`B13BilateralVaughanReduction.lean:74` | 归约停在等价式上 | **"A ⟺ B 且 A、B 皆开放"不是进展**；必须同时记录"最后一个已证引理 + 第一个未证引理"。 |
| P4 | `subfish-zhou/goldbach-lean` `LiuPanModernWeightTransfer.lean:26`、`LiLiuPrereqFouvryWeilBridge.lean:9-10,162-163` | **陈旧/误导 docstring（非漏洞）** | 只读 docstring 会得出"含未证输入"的错误结论；两处在导入闭包内均有独立闭合证明。**审计必须以依赖锥为单位，不能以 docstring 为单位。** |
| P5 | `subfish-zhou/goldbach-lean` `LiLiuGoldbachOnePlusOneNineFinite.lean:115-119` | 与论文的一处**主动偏离**（已记录） | 论文证明开头显示的 `Ω = 2` 与命题/Case 3 不一致；作者保留命题的四项。属诚实记录，但**形式化与论文的逐字对应必须单列一张表**。 |
| P6 | `research/local-progress/manifest.json`（`WeakS` / `twin-prime-spectrum`） | 可核验性缺口 | 源在 `/home/azureuser/projects/goldbach`（本机不存在），只留哈希；**`WeakS` 的命题保真度完全不可核**。任何引用 `WeakS` 的结论必须标注"陈述不可核"。 |

### 6.4 反向证据更新：`subfish-zhou/goldbach-lean` 源码级审计结果

| 项 | 本轮结论 |
|---|---|
| 公开命题保真 | ✅ 陈氏 1+2 与 Li–Liu 1+1.9 的 Lean 陈述**逐字使用 Mathlib `Nat.Prime` / `Even`**，`r^10 ≤ q^9` ⟺ `r ≤ q^{0.9}`，**无弱化、无附加前提、无项目自定义谓词** |
| 依赖锥卫生 | ✅ `Goldbach.All` 闭包 1,451 个本地文件 / 235,839 行：`sorry` / `admit` / `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` / `implemented_by` / `ofReduceBool` / `debug.skipKernelTC` **命中 0**；全仓唯一 `axiom`（`PrimeNumberTheoremAnd/Tactic/AdditiveCombination.lean:172-173` 的故意矛盾公理）**不在闭包内** |
| "未证输入"的闭合 | ✅ Pan 1975 定理 2 的 Liu 特化 → `LiuPanUnweightedUnconditional.lean:49,104`；Kloosterman 完整 Weil 界 → `LiLiuPrereqFouvryCompleteWeil.lean:32,42`（Harcos/Stepanov 初等证明，`StepanovPointCount.lean:122`） |
| comparator | 🟠 分支 `codex/palomar-publication`（2026-11-06）提交物齐备（`Challenge.lean` / `Solution.lean` / `comparator.json` / `formalization.yaml`），作者自述本地多内核回放通过；**Palomar 公开注册表无条目** |
| 独立构建 | 见 `WAVE2_AUDIT_SUBFISH_AND_WEAKS.md` §2.2 |

**教训（写入组织经验）**：
1. **"零 sorry 零公理"只是源码文本属性**；必须配"依赖锥扫描 + 独立构建 + 公理报告"三件套才能入档。
2. **"作者自己声明的未证输入"是最高价值的追链入口**——本轮两处都在闭包内找到了闭合证明，说明大仓的 docstring 会过期。
3. **1+1.9 与"山东大学路线 DEAD END"不矛盾**：前者把 `a` 从 2 压到 1.9，后者卡在切换原理；**反驳材料必须按"命题对象"归档，不能按"作者/团队"归档**。

---

## 7. Track B 新增（2026-11-29 · `job_m78_track_b_tools_att_1` · MiniMax-M78 max）

> 配套文件：`TRACK_B_NEW_TOOLS.md`（4 个新工具构想）· 可复算脚本在 `../experiments/`
> （`fss_parity_budget.py`、`ffss_function_field.py`、`adg_gowers_diagnostic.py`、`cel_envelope.py`，
> **只依赖 Python 标准库**；输出 `*_output.txt`）。
> 本节遵守 §4 维护约定：每条写明**精确撞墙点**、证据分级、可复算脚本与**复活条件**。

### 7.1 带符号（Liouville）切换权不能打破奇偶障碍 —— **DEAD END**

| 项 | 内容 |
|---|---|
| **撞墙点（精确）** | 切换余额是权 (u,v) 的**线性泛函**、可容许性是**线性约束**；把 v 换成带符号 v′ 不引入任何新信息。若 (u,v) 可行则 (u,\|v\|) 可行且目标不劣（代价系数非负）⟹ **带符号方案的 1+1 最优下界 ≤ 无符号方案的最优下界** |
| **文献依据** | Friedlander–Iwaniec（🟢 PNAS 1997，<https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/>）：parity-breaking 来自**双线性型的 Möbius 抵消**，不是筛权符号；Friedlander–Iwaniec（🟢 ENT 2023）：a(l)、b(m) 支撑在固定 Ω 奇偶性时渐近互相矛盾；Tao（🟢 2014，<https://readpipe.org/posts/ba5f1944-5b55-45d3-b4ee-95259fabd9c3>）：线性论证在 Liouville 重加权下不变 |
| **旁证（不作为证据）** | 🔴 Arneth《PIHR-Goldbach-VIII》（Zenodo 23011093，未评审）自述证伪 λ-切换：三素数胞腔上 Liouville 符号恒定，带符号流与无符号流主项同号 |
| **复活条件** | 只有引入**非线性信息**（Type-II 双线性估计 / Λ–λ 相关 / 算术几何输入）才可能复活；单纯改符号永不复活 |
| **脚本** | 无需脚本（线性性证明）；数值印证见 `experiments/fss_output.txt`（LP 最优 = 常权 ½） |

### 7.2 Gowers 范数 / 结构-随机分解对**逐点** 1+1 结构性无效 —— **DEAD END（有定理）**

| 项 | 内容 |
|---|---|
| **撞墙点（精确）** | 判据 min_n (f∗f)(n) ≥ m f̄² − m‖f−f̄‖_{U²}² 非空 ⟺ ‖f−f̄‖_{U²} < f̄；而**主弧单独**给出 ‖f−f̄‖_{U²}⁴ ≥ (Σ_{q≤Q}φ(q)^{-3})·m/log⁴m，Σ_{q≥1}φ(q)^{-3} > 2 ⟹ 判据对素数空转 **c_Q·m 倍**（范数层面 m^{1/4} 倍），**与劣弧估计无关** |
| **数值（⚫ 可复算）** | `experiments/adg_output.txt`：m=1009 赤字 4.716；m=4001 赤字 6.684；比值 1.417 ≈ (4001/1009)^{1/4} = 1.414 |
| **根因** | U^k（k≥2）控制 (k+1)-项构型；二元哥德巴赫是**固定目标的二点反对角构型**，其符号系数就是圆法积分 R(n)=(1/m)Σ_k f̂(k)²e(−kn/m)（已数值验证）⟹ 循环 |
| **反向证据 / 仍可用** | ✅ 例外集方向（需先做「主弧手术」）；✅ 「λ 是否 Gowers-均匀」的有限模型检验（λ 的 U² 超出随机仅 0.94，素数 6.9–18.9 倍）；✅ Gowers 奇偶字典：λ 的 U^k-均匀性 ⟺ Chowla |
| **复活条件** | 需要一个**带符号**的 Gowers 型统计量——但那等价于圆法劣弧积分（INDEX §3.1 障碍 ①） |

### 7.3 只靠 LP 对偶 / 换筛权无法打破奇偶 —— **DEAD END（结构性）**

| 项 | 内容 |
|---|---|
| **撞墙点（精确）** | 奇偶障碍位于**输入数据（Type-I 信息）本身**；任何重新加权或对偶论证都不改变输入 |
| **文献依据** | 🟡《A Semidefinite Framework for the Sieve》<https://arxiv-vanity.com/papers/2112.02722>：把「线性不等式 + 筛权」当 baseline，指出一般无法高效验证筛权有效性；SDP 在「素数完全独立」玩具下有定性优势，但**不证明任何新筛界** |
| **本轮定量印证** | FSS：LP 最优 − 常权 = **0.000000**（权重工程已榨干）；1+1 需 σ₂ < 0.0246（奇偶下限 2），差 40 倍 |
| **复活条件** | 需要更锐的解析输入（更小的 σ）或新信息（Type-II / 渐近筛级上界）；换权永不复活 |

### 7.4 「函数域二元哥德巴赫已被完全解决」是错误假设 —— **纠正（重要）**

| 项 | 内容 |
|---|---|
| **错误** | 本轮最初假设 Effinger–Hayes 1991 完全解决了多项式 Goldbach |
| **纠正** | Effinger–Hayes（🟢 Bull. AMS 24 (1991) 363）解决的是**三素数**问题；**二元**情形 Bender–Pollack（🟡 <https://arxiv.org/pdf/0912.1702v1>）只在 q > 8(n+6)^{2n²} 时成立，并明言「固定 F_q 上很难证明任何东西」；Sawin–Shusterman（🟢 Annals 2022，<https://arxiv.org/html/1808.04001> Remark 1.2）在 q > 685090p² 的渐近区域解决函数域 Goldbach，奇偶障碍由 **Frobenius / étale 上同调**移除；char 2 有真实反例族 t²+t+α |
| **对工具的影响** | TB-2（FFSS）只把函数域当**架构沙盒**，对每个样本**直接验证** good₁>0（54/54），不把「函数域 1+1 已知」当论证前提 |
| **教训** | 引用函数域结果必须区分「三素数 / 二元 / 大 q / 固定 q / char 2」 |

### 7.5 朴素双筛（一步切换 + 半素数切换）无法闭合 1+1 —— **DEAD END（有精确数值）**

| 项 | 内容 |
|---|---|
| **撞墙点（精确）** | 双筛的半素数切换和 Σ_{q₁≤q₂}(w(q₁)+w(q₂))·1[N−q₁q₂ 素数] 在约束 w(q₁)+w(q₂)≥1 下的**最小代价恰为总质量** T̂₂（引理 FSS-0）；于是 Φ₁ = Φ₂ − σ₂T̂₂。ℤ 上（K2 标定）T̂₂ = 0.232249、Φ₂ = 0.005720 ⟹ **σ₂\* = 0.0246**；任何上界 ≥ 真值（σ₂ ≥ 1）⟹ 不可能。即使 σ_B=σ₂=1 也需 σ_U < 1.0714（K2 实际 1.2324） |
| **函数域精确验证** | `experiments/ffss_output.txt`：54 个样本恒等式 0 违例；**即使使用精确计数（σ₂=1），1+1 余额全为负**；σ₂\* 随尺度下降（0.220 → 0.047 → 0.059），σ₂^{real} 稳定在 1.38–1.52 |
| **根因** | 切换半素数和统计的是「N = 素数 + 半素数」的表示数，与 Goldbach 表示数同阶甚至更大；除非上界筛达到**渐近筛级**（σ=1，被 Bombieri 渐近筛 / 奇偶障碍禁止），否则压不进余量 |
| **复活条件** | 改变分解方式（对**余因子**而非首因子加权）、或注入 Type-II / 渐近筛级信息；**先算 σ\* 再决定是否形式化**（FSS） |

### 7.6 边缘预印本噪声（不得作为证据） —— **噪声登记**

2026 年检索中反复出现的自出版/未评审稿件（全部 🔴）：《The Non-Commutative Matrix-Valued Sieve…》（Zenodo 23073749）、
《Bypassing the Selberg Parity Barrier…Arithmetic Index Theory》（Zenodo 22015047）、
《How to Bypass the Parity Barrier: Fixed-Window Tower Sieve》（Zenodo 21901398）、
《Variational Optimisation of Spectral Sieve Quotients》（Zenodo 19763833）、
《Twin Primes via Liouville Parity Detection…》（Zenodo 20386493）、
Arneth《PIHR-Goldbach》系列（Zenodo 23011093 等）。
其中《Prime and Semiprime Survival in a Reflected Sieve》（Zenodo 22725473）作者**自述**不提供新估计、不证明哥德巴赫——态度可取，但仍不作为证据。

### 7.7 本轮原型自身的错误与修正（防止后来者重犯） —— **工程教训**

| # | 错误 | 后果 | 修正 |
|---|---|---|---|
| 1 | FSS 半素数切换权只放在 w(q₁) 上 | **低估半素数代价 2 倍**（σ₂\* 误报 0.044 而非 0.0246） | 正确形式 Σ(w(q₁)+w(q₂))，约束 w(q₁)+w(q₂)≥1；最小代价 = 总质量 |
| 2 | FSS 用单调函数端点界做积分 | T̂₂ 高估 34%（0.3115 vs 0.2322） | 闭式 ∫log((1−x)/x)dx/x = −Li₂(x) − ½log²x，Li₂ 用 60 项级数 + 尾项界 |
| 3 | FFSS 切换集要求 deg(q₁q₂) ≤ n−1 | 恒等式**被违反**（bal₁ > good₁）：坏 P 的余因子次数恰为 n | 改为 ≤ n（对应 K2「乘积 < N」），并对 N−m 首一化后查表 |
| 4 | FFSS 用「加 P」枚举 P·M 的倍数 | 约化多项式加法不模拟整数进位，**约化性表只标了 96/6561** | 按 base-q 整数递增 M，用 P·t^j 移位副本增量更新；核验不可约计数 810 = 理论值 |
| 5 | ADG 的 U² 判据写成 m^{1/2}‖g‖² | 判据**虚假可用**（m=1009 给出 +8.39，而真值有 21 个零点） | 正确常数 m‖g‖_{U²}²；阈值 ‖g‖_{U²} < f̄ |
| 6 | CEL 的 `isPrimeBool` 试除到 n（含 n 自身） | `decide` 全为 false，**定理被空真证明** | 试除范围 `List.range (n-2)`；核验 π(500)=95 |
| 7 | CEL 未设 `maxRecDepth` | Lean 报 maximum recursion depth | `set_option maxRecDepth 2000000` |

> **教训 6 尤其重要：`by decide` 可以证明「空真」的定理**——必须同时证明**下界**（`envL_le_pi`）
> 并用 `#eval` 核对具体数值。TB-4 原型因此同时包含上界与下界两条定理（公理均仅 `[propext]`）。

### 7.8 未走通的探索方向（记录以免重复）

| 方向 | 为什么停下 | 状态 |
|---|---|---|
| Buchstab 切换的谱 / 特征根 | 先验检索发现 Buchstab 函数的 Laplace 变换 L(ω)(λ)=exp(E₁(λ))−1 已是自然入口（<https://math.stackexchange.com/questions/3438793>），DDE 特征根有成熟数值方法 ⟹ 重复造轮子风险 | ⏸ 暂缓；重启应从「切换算子（角色反转）」而非 Buchstab 函数本身入手 |
| 新 Buchstab 迭代规则 | Runbo Li（🟡 <https://arxiv.org/abs/2504.07974>）已推广 Brady 规则并公开征集进一步推广 | ⏸ 让位 |
| FSS 扩展到二步 / 二次角色反转 | 时间预算 | 📌 下一轮优先 |
| FFSS 注入「Frobenius 理想」（σ=1 精确计数）验证余额转正 | 时间预算 | 📌 下一轮优先 |
| 非交换矩阵值筛权 | 仅有 🔴 未评审预印本，无可核验数学 | ❌ 不做 |

### 7.9 与 §1（山东大学路线）的关系

本轮**未接触、未引用**山东大学路线的技术内容（按导演指令规避）；§7 的全部工具都不依赖其谱假设。
Track B 的负面结论（§7.1–7.3、7.5）与 §1 的判定**互相独立**：
§1 的墙是「谱假设 + 切换原理」，§7 的墙是「线性输入 ⟹ 奇偶盲」与「切换半素数和过大」。

---

## 8. Wave 2B 新增（2026-11-29 晚 · `job_m78_wave2_eh_mu_and_nogo_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE2_EH_MU_AND_NOGO.md`（差距剖析 + 三条新机制 + Ω≥2 No-Go 蓝图 + Lean 4 接口草案）·
> 可复算脚本 `scripts/wave2_{eh_mu_gap,onesided_target,nogo_omega2,ff_lab}.py`，输出 `experiments/wave2_*.out`（**只依赖 Python 标准库**）。
> 本节遵守 §4 维护约定：每条写明**精确撞墙点**、证据分级、可复算脚本与**复活条件**。

### 8.1 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **E4** | **把 Cantarini 的加权平均版 EH_μ「插值」成 1+1 所需的逐 q 一致版** | 锐对角系数 `c_{N,χ} = S_χ(N) − S_χ(N−1)`，每项比平滑版多出 `\|s+1| ≈ γ+γ_χ`（`s = ρ+ρ_χ`），`(γ+γ_χ)^{-5/2}` 退化为 `(γ+γ_χ)^{-1/2}` ⇒ 零点双重级数发散（`∝ T^{1/2}log³T`）；截断显式公式最优 `N·T^{1/2}log³T + N²log²(qT)/T` 在 `T ≈ N^{2/3}` 给 `N^{4/3}` > 平凡界 `N`。窗权代价 `E(f″) ≍ 4/Δ` ⇒ 只有窗长 `H ≫ N^{1−ε}` 才非平凡 | 🟢 可复算（`wave2_eh_mu_gap.out` 表 A/B/B′/C） | 需要**零点对之间的相消**（配对相关，Track A 的 H-D）或换工具（M2 平方根判据 / M3 函数域） |
| **E5** | **把 `Barriers.adversarial_*` 的 `omegaMult ≤ 2` 直接改成 `≤ 1` 得到 Ω≥2 版 1+1 No-Go** | 平衡半素数 `U₂ = {p ∈ sievedShifted N z : Ω(N−p)=2, spf(N−p) ≥ y}` **不被任何具体集覆盖**（`S1z/S1q/S2/S3/S4` 需 `< y` 的素因子；`SB` 需 `Ω = 3`；`SSq` 需 `q² \| N−p, q < y`）⇒ `pointwisePenaltySum ≡ 0`；取 `ν = 1_{U₂}` 得 `balance = \|U₂\| > 0`（占 z-筛余集的 7%–19%）。`hbad_dom` 在 `U₂` 上要求 `1 ≤ 0`，**假设不可满足** ⇒ 定理为假 | 🟢 可复算（`wave2_nogo_omega2.out`）+ Lean 可证（`concretePenalty_eq_zero_of_balancedSemiprime`） | 必须先**扩锥**（加平衡对项 `B₂`）并给出主项预算 `mainA − mainS1 − mainB2 ≤ 0`（`c* ≤ 0.6556`） |
| **E6** | **把 Moya 的「移动尾项」当作 1+1 的新障碍** | Aoki（Zenodo 24094000 R11）注 7.1：全模数差 `X(N;α) = P_rect − P_tri = Σ_{d≤α}μ(d)log(1/d)Σ_{N−dK<n<N, n≡N(d)}Λ(n)μ²(N−n)`，用 Lemma 3.1 + 标量估计 (12) 得 `X = KA(N)F_N(α) + O_M = O_M(NL^{-M})`，**无条件**（`0<θ<1/2`） | 🟠 自出版，但计算是初等 BV（可本机复算） | 仅当改用**绝对值**尾项（Moya (8.4)–(8.5)）时才需要新输入；带符号架构不需要 |
| **E7** | **「`c* ≈ 1−𝒜`：线性筛与 Huang–Li 共享同一奇偶性损失常数」** | `max_α c* = 0.6556`（Track A 脚本 ①）vs `1−𝒜 = 0.252088`（`𝒜 = ∏_{p>2}(1−1/(p(p−1))) = 0.747912 = 2×Artin`）：差 2.6 倍；量纲不同（权重比 vs 平方自由余因子密度因子，后者来自平凡界 `\|μ\| ≤ μ²`） | 🟢 可复算（`wave2_eh_mu_gap.out` 表 D） | 无（判为巧合；不再追） |
| **E8** | **「均方路线（`B₀`）比绝对值路线更接近现有工具」** | 正确充分条件是 `B₀(N,Q) ≪ N²L^{-6}/Q`（等价 `N²L^{-8}/Q` 给每块 `NL^{-4}`、合计 `NL^{-3}`）；**Aoki 印刷稿写成 `B₀ ≪ N²Q·L⁸` 且称「C-S 给每块 `N/L⁴`」，量纲不自洽**。平凡界 `N²L²/Q`（`Q≈√N` 时 `N^{3/2}L²`）；大筛 `(N+Q²)·N·L`（`Q≈√N` 时 `N²L`，**比平凡界还弱**）。所需节省 `L^{10}`（对平凡界）或 `N^{1/2}L⁹`（对大筛），而绝对值路线只需 `L⁴` | 🟢 可复算（`wave2_onesided_target.out` 表 4：`B₀/平凡界 = 10^{-4}~10^{-3}`，`B₀/(N²L^{-8}/Q) = 10³~10⁷`） | 需要 `B₀` 的**逐块对数节省**（当前无工具）；建议放弃该路线 |
| **E9** | **「函数域上自动有平方根抵消」** | `deg K = 1` 时 `\|Δ₀(F;K)\|/真实平凡界` 随 `d_F` 趋向 1（q=3：0.33→0.52→0.70→0.83→0.92→0.96）—— 中心化项 `\|tot\|/φ(K)`（`φ(K)=q−1`）主导；节省只在 `deg K ≥ 2` 时出现（`0.011~0.23`） | 🟢 可复算（`wave2_ff_lab.out`） | 只在 `deg K ≥ 2` 时成立；实验室仅用于**检验量级与提出猜想**，不构成 ℤ 上的进展 |

### 8.2 伪证明特征 / 隐藏假设登记（本轮新增）

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **P7** | Aoki（Zenodo 24094000 R11）条件 (36) | **量纲不自洽的充分条件**（`B₀ ≪ N²Q·L⁸` 与其自述推论矛盾） | 引用「均方判据」前必须自己重做 Cauchy–Schwarz；**印刷稿的指数与 `Q` 的位置都要核对** |
| **P8** | `goldbach-proofs` `FullGoldbachFromMinor_aux.eventual_form` | 有限前提 `∀ B, …` 与结论的有限部分逻辑等价（作者已自述） | 「最后一公里」接口可以把两条研究线接起来，但**不构成对结论的减弱**；引用时不得当作进展 |
| **P9** | `goldbach-proofs` issue #6572（`GoldbachCutReduction.exactEquivalence`） | 重述（非证明）：`Re I_minor,h = R_h − M_h` | 「把次弧问题换到主弧语言」是**等价重述**；与 `MajorUpperToGoldbach` 同型，不计入进展 |
| **P10** | `goldbach-proofs` issue #4279 | 依赖 `openai/math` 的无条件零点排除定理 `LFunction_ne_zero_of_seven_eighths_lt_re` | 该库 README **无内核版本 / 公理列表 / 检查器日志 / Comparator 结果** ⇒ 任何引用它的结论必须标 🟠 并按项目工具链核验传递依赖 |
| **P11** | Lee P2（No-Go）的适用范围 | 结论只对「低变换支撑类 + 逐项三角不等式」成立 | **不得**把它读成「所有多项式权都不行」；作者自己写明不排除 `b_d` 之间的相消 |

### 8.3 正面结果（写入组织经验）

1. **差距的精确形式是「换对象」而非「插值」**：平滑双重和 → 锐对角单点 = 少一次 `w`-积分 = 显式公式里 `(γ+γ_χ)^{-5/2}` → `(γ+γ_χ)^{-1/2}`。
   任何声称「平均版 EH_μ 离 1+1 只差一个平均化」的表述都是错的。
2. **2026 年三条修补（Moya / Lee / Aoki）已把 Huang–Li 架构的剩余输入压缩为一条**：
   `Σ_{k<√N L¹²,(k,N)=1} μ²(k)|Δ₀(N;k)| ≪ N(log N)^{-3}`（或更弱的单侧符号条件 `Z(N;K*) ≤ (1−ε)G(N)`）。
   每 dyadic 块只需 `L⁴` 节省；`μ·log` 输入与移动尾项都**不需要**。
3. **「平方根判据」是当前最锐的充分条件**：`\|Δ₀(N;k)\| ≪ (N/k)^{1/2}L^C`（`2 ≤ k ≤ K*`）+ `\|C(N)\| ≪ NL^{-4}` ⟹ 1+1；
   经验斜率 `e = 0.50~0.69`、`max \|Δ₀\|/((N/k)^{1/2}) = 14.5~24.8`。先例：Lichtman 2026 的 `Σ_{p≤x}μ(p+2) ≪ π(x)/(log x)^{1/2−ε}`（**小移位**，不含 `N−n` 的大移位）。
4. **Ω≥2 No-Go 的正确形态**：① 抽象 Ω≥2 障碍**免费**（逐字复制）；② 现有具体锥是 **1+1-盲**的（有显式反例）；③ 真 No-Go 必须在**扩锥**上陈述并归结为有理数主项不等式 `c* ≤ 0.6556 < 1`。Lean 接口草案见 `WAVE2_EH_MU_AND_NOGO.md` §4.4 与本 Attempt 的 `out/wave2_lean_draft/OnePlusOne.lean`。

---

## 9. Wave 3 新增（2026-11-30 · `job_m78_wave3_b13_and_central_es_att_1` · MiniMax-M78 max）

### 9.1 死路 / 遇阻（先验检索闸门 + 源码级指数记账）

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **W3-E1** | **B13 硬核（`u ∈ (n^{0.46–0.58}, n^{0.6654}]`）走双线性 Kloosterman 路线** | 远区余项 = 模 `h' ≈ n^{0.496–0.578}` 的**指示核**双线性和 `Σ_{a≤A}Σ_{b≤S} α(a)β(b)(1_{c ā b̄ ≤ X} − X/m)`，`AS ≈ g ≈ m^{1.0–1.3}`。Weil 行界（仓内现成）行指数 `off = x/2 + (λ+μ)/2 + 3μ/4 + 0.0043`，在 `λ=0.6, μ=0.5, x=0.246` 时 **1.052 > 1**；KMS 2017 Type II 只给 `(AS)^{13/16}m^{11/64}`（相对平凡界节省 `n^{-0.035}`），BFKM Thm 6.1 更弱，Blomer–Pascadi 2026 `c^{-1/32}`（`n^{-0.018}`）；**需要 `n^{-0.24}`** | 🟢 Shparlinski 1103.2879 综述（"对 `XY < m^α`, `α<3/2` 的非平凡界现有技术做不到"）+ KMS/BFKM/SZ/BP + ⚫ 本轮 `wave3_b13_far_region.py` 相图 | **猜想 BKS**（平方根抵消 `‖Σ‖ ≪ (AS)^{1/2+ε}`）；或先做 §9.3 的 W3-P1/P2 把可达域推到 `2λ+3μ < 2.6582` |
| **W3-E2** | **B13 硬核走 Titchmarsh（色散方法）路线** | 远区余项可重述为 `Σ_{g s ≤ n} W(g)·Λ̃(n − g s)`（`Λ̃` = 截断 `Λ_{≤U} * μ_{带}`）。无条件最优误差 `O_A(x log^{-A} x)`（Fouvry 1985 / BFI 1986）；Drappeau 证明**任何幂节省都会改进对 Siegel 零点的认识**；Assing–Blomer–Li 确认 `x log^{-A}x` "in a sense the best we can hope for"。**GRH 下** Drappeau 有 `O(x^{1−δ})` | 🟢 文献 | GRH + Drappeau 型估计（条件路线）；Lean 侧无任何色散方法形式化（BV 本身在 Mathlib 中仍缺） |
| **W3-E3** | **B13 硬核走 Chowla 型两点相关路线** | 权未截断时 `Σ_{d|m} μ(d) = 1_{m=1}`（平凡），截断后是 `μ_{≤U} * Λ_{>PL}` 与 `Λ_{≤U} * μ_{带}` 的加性两点相关——**奇偶障碍的最纯形式**，无条件开放（函数域已被 Sawin–Shusterman 解决） | 🟢 文献 | 同 W3-E1 |
| **W3-E4** | **把 `AlmostAllExceptionDensity`（sup 型 Bessel 框架）当作中央例外集幂节省路线** | 结论 `|bad|·(cX)² ≤ U² Σw²` 中 `U` 是**劣弧逐点 sup 界**；`U ≤ X^{1/2−ε}` 立刻给出**每个** `n` 的 `R(n) ≥ cX − X^{1−2ε} > 0` ⇒ **假设强度等价于 1+1**。幂节省只能走 L²（四阶矩）路线 | ⚫ 本轮源码级（`AlmostAllExceptionDensity.lean:235-273, 363-481`） | 改用 `T2-L1…L4`（分块 + 主弧下界 + 劣弧四阶矩 + Bessel），见 `WAVE3_B13_AND_CENTRAL_ES.md` §2.3 |
| **W3-E5** | **CEL 的朴素"列表 + 试除"素数表完备性内核复核** | 本机 Lean 4.36.0 内核吞吐 ≈ **5×10⁴ Nat 加法/秒**（`10⁶` 次加法 21.5 s）；`List.contains` 每比较 ≈ 150 µs。`P=1024` 完备性 36.7 s，**`P=4096` 超过 30 min 未完成**（已中止）；`P=262144` 的"表内素性 + 包络"运行 > 1 h 未完成 | ⚫ 本轮实测（`wave3_cel_stress*.out`） | K2 式 SWAR/位掩码编码 + 分片 `Elab.async false`；只复核"表内皆素数 + 包络"在 `P=65536` 只要 194 s |
| **W3-E6** | **一侧 Mertens 尾界 `Σ_{x₀≤p<b}1/p ≤ log(log b/log x₀) + 1/(x₀ log x₀)` 作为 CEL 的尾包络** | `P=4096` 时胞腔 `[4096,8192)`：`hi = 0.08004` vs 真值 ≈ `0.0463`，**相对宽度 100%** | ⚫ 本轮实测 | 改用两侧显式 Meissel–Mertens（仓内已核验 cut `0.261497 ≤ M₀ ≤ 0.261498`）+ Dusart 型 `1/(2log²x)`，宽度可压到 `~1.5×10⁻²` |
| **W3-E7** | **把 FSS 的 `σ₂*` 当作精确定量常数** | `σ₂*` 对 K2 标定常数的敏感度（`A₀ ±10%` → `0.4546 / −0.4053`；`ERR₀ ×1.5 / ×0.5` → `0.0076 / 0.0416`）**远大于**对 LP 结构（`M = 4…16` 六位不变；`(z,y)` 变动 ±3%）的敏感度 | ⚫ 本轮实测（`wave3_fss_stress.out`） | 只能作定性/半定量诊断；"差 40 倍"在标定不确定度下仍稳健（`σ₂* ≤ 0.45 ≪ 1 ≪ 2`） |
| **W3-E8** | **CEL 的 `meet`（区间包络的逐点交）默认保持良构** | 两包络区间可不相交，`max lo > min hi` 时 `Valid` 为假；正确表述需要"存在公共被包函数"（`meet_valid_of_sound`） | ⚫ 本轮写接口时发现并修正（`CEL_Interface.lean`） | — |

### 9.2 伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **W3-P1** | `B13InnerLowFarShortLeftSaving.lean:11739 / 13645` 的 `rShort : r₀ ≤ n^{217/512}` | **过强的假设伪装成"短左步长"条件**：它在窗口引理中**只**用于导出 `rp : r₀·m ≤ 2N^{1+1/512}`（`:11857-11870`）。真正的数学内容是**乘积界** `u·h ≤ 2n^{513/512}` | 阅读此类"几何假设"时必须追到它在证明中的**唯一用途**；本轮据此把可达域从 `u ≤ n^{0.4238}` 扩到 `u ≤ 2n^{0.5059}`（薄带）且**零新数学** |
| **W3-P2** | `B13InnerLowFarShortLeftSaving.lean` 的两 ramp 分解在远区的使用 | 远区 `g·h > 2n^{1+3/8192}` 时 `lcm(g,h) > n`，`C(n,g,h) ∈ {0,1}`，余项 = `1_{r ≤ n/g} − n/(g h')`，**只依赖第一 ramp 的模数**；第二 ramp（模数 `u`）在远区是**纯负担**（q-切 `n^{1/24}` 时把可达域卡在 `λ < 0.4323`，最大 q-切 `n^{1/16}` 时 `λ < 0.4531`） | "恒等式分解"在**退化区域**会引入不必要的项；换核（指示核）比换引理更有效 |
| **W3-P3** | 仓内 `wave3_cel_stress` 负向测试的初版（`envHi[0] − 1`） | **假阳性**：`hi` 是有理上界的 `ceil`，对 `⌊S/p⌋` 求和天然有松弛，减 1 仍为真（exit 0）。改为"减到精确和以下 1"后内核正确拒绝（exit 1） | 负向测试必须**破坏不等式本身**，不能只动一个单位 |
| **W3-P4** | Track B 原型 `fss_parity_budget.py` 的 `B_coeff` / `T2_coeff`（`1/κ` 因子与 B 被积函数） | **模型错误（非证明错误）**：对数权 A-单位下命中贡献 `Λ ≈ log N`、命中概率 `V_N(z)e^γ log z/log N`，质量应带 `e^γ/11` 而非 `1/(11 c_V)`（差 `c_V e^γ ≈ 1.4958`）；B 的被积函数应为 `log(2−3x)/(x(1−x))`（`q₂ ≥ y` 切）而非 `log(3(1−x))/x`。精确命中计数（`N=10⁵/10⁶/10⁷`）确认：精确/原型 = 0.147/0.152/0.122，精确/修正 = 1.13/1.41/1.32 | 任何"密度模型"在写进 LP 前必须用**有限 N 精确计数**标定；修正后 `σ₂*` 0.0246 → 0.0165（`< 1/60`，Lean 定理），sharp 区域 `σ_U ≤ 1.0713` → **`0.9216 < 1`**（更强的负面结论） |

### 9.3 正面结果（写入组织经验）

1. **B13 远区的可达域**（`wave3_b13_far_region.py` 相图，`λ×μ = 48×32` 网格）：
   薄带 `λ+μ ≤ 1+1/512` → `λ ≤ 0.5059`；**广义尺度引理 + 指示核** → `2λ + 3μ < 2.6582`（`μ=0.4987` 时 `λ ≤ 0.579`，`μ=0.5704` 时 `λ ≤ 0.468`）；
   保持两 ramp 架构则被第二 ramp 卡在 `λ ≤ 0.4531`；平方根抵消（猜想 BKS）覆盖全域。
2. **双参数尺度引理已在 Lean 中证明**（`experiments/lean_wave3/WAVE3_B13_ScaleGeneralised.lean`）：
   `scale_generalised`（`ρ`、`μ` 自由）、`scale_short_left_recovered`（复现 `2047/2048`）、
   `scale_far_example`（`115967/122880`、`24425/24576 < 1`），`#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`。
   **原始 K2 尺度引理的余量极薄**：off 项在 `x = 31/256` 时是 `0.99939`，而 `2047/2048 = 0.99951`——**只差 1.2×10⁻⁴**。
3. **中央例外集的引理路线已可形式化**：`T2_L1`（几何分块下界）**已在 Lean 中证明**（零 sorry）；
   `T2-L2`（主弧下界，需 SW + 偶数奇异级数下界 `𝔖 ≥ 2C₂`）、`T2-L3`（劣弧四阶矩）、`T2-L4`（Bessel 装配）为显式假设/草案。
   数值上四阶矩路线的 Bessel 界在 `X ≤ 2×10⁴` 随 `X` 的经验指数 ≈ `0.36`（中央）/ `0.41`（非中央）。
4. **CEL 的证书格式已闭环**：`Cert.check → Sound` 定理已证；负向测试内核拒绝；包络宽度在精确胞腔内为 `10⁻¹²`。
5. **FSS 的有理化与修正**：`Φ₂ = 143/25000`（精确，与包络无关）；原型 `1/41 < σ₂* < 1/40`；
   修正模型 `σ₂* < 1/60`、`σ_B = 4.13`、sharp `σ_U ≤ 0.9216 < 1`，均已写成 Lean 定理（`FSS_Cert.lean` 编译通过）。

---

## 10. Wave 4A 新增（2026-11-30 · `job_m78_wave4a_z_parity_and_ff_bridge_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md`（Z(N;K*) 结构分解 + 奇偶对抗体检 + Lichtman 迁移分析 + 函数域五层解构）·
> 可复算脚本 `scripts/wave4a_{z_structure,parity_adversary,lichtman_transfer,ff_frobenius}.py`，输出 `experiments/wave4a_*.out`（**只依赖 Python 标准库**）。
> 本节遵守 §4 维护约定：每条写明**精确撞墙点**、证据分级、可复算脚本与**复活条件**。

### 10.1 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **E10** | **「单侧符号聚合 `Z(N;K*)` 对奇偶障碍免疫，可由 GRH + Type-I/II 证明」** | 伪 Möbius **M1′**（只在 `p > D = N/K` 的 Goldbach 素数上把 `μ(p)` 翻号，其余 `−1`，乘法延拓）满足 `R_GRH(x) = max_{q≤40}max_χ\|Σ_{n≤x}μ*(n)χ(n)\|/(√x log x) ≤ 0.65`（真 μ `0.19`）、`R_I ≤ 0.21`，却 `Z*/G(N) = 4.40, 5.45, 2.97, 6.32`（`N = 3,6,10,12 ×10⁴`），并同时违反 Aoki 绝对值条件 (5)。结构分解（定理 4A.1）表明：唯一「奇偶有利」的代数事实 `μ(p) = −1` **只**给出 `T1 ≤ 0`（`T1 = Σ_m Λ(N−m)μ(m)Λ(m′) ≈ −𝔖N`），而 `T2 = Σ_{d<N/K}μ(d)Σ_j μ²(j)Λ(N−dj)log(jd/K)`（期望 `+𝔖N`）不受任何线性（GRH/Type-I/II）信息控制 ⇒ 单侧条件等价于 `T2 − E[T2] ≤ 0.25·𝔖N` | ⚫ 可复算（`wave4a_parity_adversary.py` 表 1/2；`wave4a_z_structure.py` 表 1–3，恒等式误差 `≤ 3×10⁻⁹`） | 需要 Hardy–Littlewood–Chowla 型输入：`T2` 的单侧 25% 余量估计，或 Wave 2B 的 M2 平方根判据的单侧版本；**GRH + BV 不够**（M1′ 即反例） |
| **E11** | **「Lichtman 2026 定理 1.2（`Σ_{p≤x}μ(p+2) ≪ π(x)/L^{1/2−ε}`）可迁移到反射移位 `μ(N−p)` 或临界窄带」** | (i) `Σ_{q<N}μ(N−q) = Σ_{m<N}μ(m)1_{N−m 素}` 是**单系数**（写成 `Σ_p μ(p+h)` 时 `h = N−2p` 随 p 变，每个 h 至多一个 p），任何（即使对 `\|h\| ≤ x^{1−ε}` 一致的）固定移位界都不能给出它；(ii) `d \| j` 与素数 `N−kj` 只有同余耦合 `kj ≡ N (d)`，**没有 `p−1` 前驱结构**，两个分解给出 `k(dm−d'm') = q−q'`（素数差），行列式方程 `bmn−ars = a−b` 的**固定右端**消失；(iii) 窄带 `k ∈ (N^{1/2−δ}, √N L¹²)` 需「长度 `N^{1/2+δ}` + 移位 `≈N` + 模数 `≈√N`」的一致 Möbius–Λ 相关。数值：`R(N)/√π(N) = O(1)`（量级不是问题）；窗平均/单点 `≈ 0.02`（E4 型去光滑代价）；带内 `max\|M_k\|·L^{1/2}/(N/k) ≈ 2.9–3.3`（**不**趋于 0，恰在 Lichtman 尺度上） | 🟡 文献（arXiv:2611.28392 全文：定理 1.1/1.2/1.3、Ramaré 恒等式、行列式方程、「固定非零移位」）+ ⚫ 数值（`wave4a_lichtman_transfer.py` 表 A–D） | 大移位一致的 Poisson–Dirichlet 律（`#{p≤x : P⁺(p+h) ≤ x^{1/u}}`，`h ≤ x^θ`）与「行列式右端 = 素数差」的新解耦；或改走 M2 判据 |
| **E12** | **「函数域 Frobenius 破奇偶机制可直接翻译为 ℤ 算术工具」** | (D1) ℤ 上没有作用在 `Z` 上的 Frobenius（`ker d/dx` 在 ℤ[x] 只有常数）；(D2) Stickelberger 只给 `μ(f mod p) = χ_2(disc f)`（**模 p 分解**奇偶），`Gal(Q(ζ_m)/Q) ≅ (Z/m)^×` 阿贝尔、置换符号平凡，而函数域的 Galois 群由 Frobenius 生成、符号非平凡；(D3) 函数域 Burgess `η>0`（vanishing cycles）在 ℤ 上被 `1/4` 障碍与临界线零点 `M(x,χ) = Ω(√x)` 堵死 ⇒ μ 的**逐 χ** 水平 `>1/2` 在 ℤ 上不可能，只有对模数平均的 `EH_μ(θ'>1/2)` 可设想 | 🟢 Sawin–Shusterman（定理 1.4/1.7、引理 3.2、§2 消失圈、注 1.5）+ ⚫ 层 2 逐点验证（`q=3,5,7`，`d ≤ 8`，全部非 p 次幂导数类） | ZT-1（Stickelberger–Weil 分层）需要 `Ω(f(n)) ↔ ω(f mod p)` 的定量桥；ZT-2 需要 ℤ 版「消失圈」；两者本轮均未找到 |
| **E13** | **「函数域对抗模型能在可计算规模内给出 ℤ 式反例」** | `Z*(F;K)/G(F) = −0.39, −1.25, −0.04, −0.45, −0.09, −0.32`（`q=3, d=5,6,7, D_K=3,4`）：函数域 Goldbach 密度 `≈ 𝔖/d` 远大于 ℤ 的 `𝔖/L`，中心项 `C*` 相对主项大；翻转素数 `deg > d−D_K` 而模数次数 `≤ D_K−1`，**没有「被翻转的模数」**，`Z` 的变化只剩 `(C*−C)(D_K−T)` 与非等分布残差 | ⚫ 可复算（`wave4a_ff_frobenius.py` 层 5） | 大 d（`q^d` 爆炸，不可计算）或 `D_K > d/2` 的参数 |
| **E14** | **修正 Wave 2B 的 E9**：「函数域上 `deg K=1` 无节省（`\|Δ₀\|/真实平凡界 → 1`）」 | `wave2_ff_lab.py` 的 μ 表在 `m` 含素因子**立方**且有其他因子时算错（`mu[m] = −mu[m/found]` 只在 `m = found²` 时置 0，漏掉 `found³ \| m`）。修正后（`found² \| m ⇒ μ=0`）：`\|Δ₀\|/真实平凡界` 在 `cnt = 0` 时恒为 1、否则 `0.006–0.44` 波动；相对**名义**平凡界 `q^{d−deg K}·d` 所有 `deg K` 都有 `q^{−d/2}` 型节省（`0.0004–0.02`） | ⚫ 可复算（`wave4a_ff_frobenius.py` 层 4c；`q=3, dF=3..8`） | 无（**E9 撤销**；函数域 `Δ₀` 的节省主要来自 `C(F)` 本身的 Weil 节省，而非模数大小） |

### 10.2 伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **P12** | 把「`μ` 的定义（`μ(p) = −1`）」当作 Type-I/II 输入 | 概念混淆 | 定义不是界。M1′ 不反驳「定义 + 界」的论证；但定义只给 `T1 ≤ 0`，**不控制 `T2`** |
| **P13** | 用「真实平凡界 = `cnt·d + \|tot\|/φ(K)`」归一化函数域偏差 | 归一化陷阱 | `cnt = 0` 时比值恒为 1，与节省无关；必须同时报告名义平凡界 |
| **P14** | Lichtman 定理 1.2 的「固定移位」被读成「任意移位」 | 范围扩大 | 原文只说「任意**固定**非零移位」；`h` 随 `x` 增长的一致性是开放问题 |

### 10.3 正面结果（写入组织经验）

1. **Z 的精确结构分解（定理 4A.1）**：`Z(N;K) = T1 + T2 − C(N)·T_N(K)`，`T1 ≤ 0`（负的 Goldbach 权和），`E[T2] = 𝔖N`。
   单侧条件的真实内容 = `T2 − E[T2] ≤ 0.25·𝔖N`，即「带 25% 余量的单侧 Möbius–Λ 双线性估计」。
2. **真 μ 是「Goldbach 素数上任意翻号」族的极小元**（命题 4A.5）：`Z(μ_ε) − Z(μ) = 2Σ_{p 翻转}Λ(N−p)log p − (C_ε−C)T_N(K) + …`。
3. **Λ 侧 Selberg 翻转对 Z 无害**（`Λλ = −Λ + 2Λ_□`，改变 `O(√N L²)`，数值 `≤ 0.018·G`）；`μλ = μ²` 不合法。
4. **函数域特征模仿逐点验证**：`μ(r+s^p) = ε_r·(s+h_r / r′)` 在 `q=3,5,7`、`d ≤ 8` 的全部非 p 次幂导数类上精确成立（`q=3,d=8`：243/243）。
   机制：`res(f,f′) = lc^n·N_{K/F_q}(s(α)+β)^p`，`χ_2∘N = (\cdot/r′)`。
5. **函数域 `Z(F;K)` 是定理**：`Z/G ∈ [−0.64, 0.16]` 且随 d 下降（`q=3, d=7`：`≤ 0.14`）—— Sawin–Shusterman 破奇偶在 `Z(F;K*)` 上的精确体现。
6. **可行性证书**：定理 1.7 表明「μ 的分布水平 `>1/2`」在函数域成立 ⇒ Huang–Li 输入 `EH_μ(θ'>1/2)` 与 Aoki 的 O4/O5 **不是**被奇偶障碍逻辑排除的命题；障碍在技术（D3），不在逻辑。

## 11. Wave 4B 新增（2026-11-30 · `job_m78_wave4b_lean_nogo_and_fss_auditor_att_1` · MiniMax-M78 max）

本节遵守 §4 维护约定。Wave 4B 的交付是「零 sorry Lean 4 No-Go 工程 + 奇偶体检仪」，下面登记本轮撞到的**工具/形式化层**死路。

### 11.1 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **F1** | **「直接在 Lean 4 核心里对 `Rat` 算术用 `decide` 生成 LP 证书」** | 核心 `Rat.add/sub/mul` 经 `mkRat`/`normalize`，**内核不可归约**：`decide` 能判 `Rat.divInt` 字面量与 `Rat.lt_iff` 化简后的 `Int` 目标，但一碰 `Rat.add` 就卡在 `.num`（实测卡死/超时，`grind` 在大整数和上同样超时） | ⚫ 可复算（`lean_tools/parity_nogo/ParityNogo/LPCert.lean` 整数缩放段；8 份 `certs/*.lean` 退出码 0） | 已用**整数缩放**绕过：取公分母 `D`，`lp_weak_duality_int` / `lp_optimum_certified_int` 把证书变成有限整数不等式。若将来改用 Mathlib 的 `norm_num` 路线可回到有理层 |
| **F2** | **「把 1+1 No-Go 写成『覆盖 + 预算 ⇒ 矛盾』」** | 覆盖假设（Ω≥2 幸存者惩罚 ≥ 1）与预算假设（`Σν ≤ mainA·V` 等）**可以同时成立**，不存在矛盾；No-Go 的真实内容是「余额 ≤ 0」。Wave 2B 草稿的签名还把抽象 S 集（`hcover`）与具体锥余额混在一起，数学上不一致 | ⚫ 已形式化（`one_plus_one_linear_sieve_nogo` 中预算假设 `_hbudget` 刻意未用；预算的解析作用单列为 `one_plus_one_budget_deficit(_nonpos)`） | 无。**任何「矛盾式」No-Go 表述都应拒绝**；正确形式是「余额非正」 |
| **F3** | **「逐字复用 K2 的 Lean 定义」** | 本机只有 k3（`Core/ShiftedPrimes.lean`、`Core/MultiplicativeOmega.lean`、`Sieve/OneStepSwitching.lean`），K2 的 `WeightedQuadraticSwitching.lean` 不在磁盘上 | 🟡 目录核对 | `ParityNogo/Sieve.lean` 按 Wave 2B 草稿定义重新实现（与 k3 同名定义数学一致但非逐字拷贝）；若需逐字一致，需把 K2 源文件挂载进来 |
| **F4** | **「依赖 Mathlib 做形式化」** | 受管环境要求可复现、无缓存、零网络；Mathlib 构建/缓存成本与版本漂移不可控。零 Mathlib 的代价：核心缺 `by_contra`、`push Not`、`split_ifs`、`set`、`List.dedup`、`List.filter_subset`、`Int.add_le_add`、`Int.mul_nonneg`、`List.sum_le_sum`/`sum_map`，全部手写（`Sums.lean` 的 `sumMap` 工具链、`LPCert.lean` 的 `sumZ` 工具链） | ⚫ 可复算（`lake clean && lake build` 17 jobs 通过，20 条 `#print axioms` 全为标准公理） | 若允许联网/缓存，Mathlib 的 `norm_num`/`linarith` 会让证书发射回到有理层 |
| **F5** | **「体检仪内部用浮点」** | 浮点会让「σ₂* 是否低于奇偶地板」的判定不可信，且无法发射可判定证书 | ⚫ 可复算（`tools/parity_auditor.py` 全程 `Fraction` + 向外舍入区间 `DEN = 10^12`） | 无。报告数值必须是有理数或认证包络 |
| **F6** | **Track A 脚本 `track_a_switching_1plusa.py` 的文字表述不一致（登记，未修改）** | 文字写「`a -> 1`（`tau -> 1/2`）时 `t3(tau) -> -inf`」，但 `tau = (a-1)/a` 下 `a -> 1` 是 **τ → 0**；且 `t3(tau) ~ -2/(1-tau)` 的发散点在 **τ → 1**。数值上代价 `4(t3(τ) − t3(3/7))` 随 `a` 下降（τ → 0）而增大，与体检仪的 `(1+a)` 扫描一致（`a* = 1.742262`） | ⚫ 可复算（`parity_auditor.py --case li_liu_1p9` 的扫描表） | 由脚本所有者确认后修订文字；数值结论不受影响 |

### 11.2 伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **P15** | 抽象障碍定理只对部分族假设 `⊆ U`/Nodup（Wave 2B 草稿） | 隐藏假设 | 指示函数引理需要**七族全部** `⊆ U` 且 `Nodup`，否则 `balance ≤ Σ_good` 不成立；本轮已在定理签名中显式写出 |
| **P16** | 把「预算假设」当作 No-Go 结论的必要条件 | 逻辑混淆 | 余额 ≤ 0 只来自「覆盖 + 1+1 盲」；预算只解释「为什么抬权重到 1 也没用」（`c* < 1`）。两者是**两个独立定理** |

### 11.3 正面结果（写入组织经验）

1. **零 Mathlib、零 sorry 的 Ω≥2 障碍与 1+1-盲性已在独立工程 `lean_tools/parity_nogo/` 中编译通过**（`lake clean && lake build`，20 条 `#print axioms` 全为 `[propext, Classical.choice, Quot.sound]`，`sorryAx` 0 次）。
2. **1+1-盲性有显式正余额反例**（`exists_adversarial_nu_omega_two`）：平衡半素数集的指示函数非负、支撑在 Ω≥2、对 1+1 目标为零、总质量为正。
3. **精确有理 LP 最优值可以被 Lean 内核 `decide` 认证**（整数缩放 + 弱对偶）：8 份证书（K2 / K2-u1 / K2-corrected / Huang–Li ×2 / 完美 Type-II ×2 / Selberg 地板）全部退出码 0。
4. **体检仪 `tools/parity_auditor.py` 已可对任意切换筛参数给出机器可复算的奇偶结论**：K2 `σ₂* ≈ 0.02463`（地板弱 81.21×）、Huang–Li `c* = 0.655331 < 1`、完美 Type-II 注入 `balance = −0.010216`、Li–Liu `a* = 1.742262`。

## 12. Wave 5B 新增（2026-11-30 · `job_m78_wave5b_fejer3_and_central_es_bridge_att_1` · MiniMax-M78 max）

本节遵守 §4 维护约定。Wave 5B 的交付是「Visio v3 `certify_linnik_r.py` 只读审计 + GRH 下 K<12 / 中央例外集桥接的定量评估 + 零 Mathlib 零 sorry Fejér-3 工具库」。

### 12.1 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **G1** | **「把 Fejér-3 lacunary 圆盘核（`fejer3_universal_disk`）迁移到 Wave 3 中央例外集四阶矩路线 T2-L2/L3」** | 圆盘约束 `G~_L(α) ∈ D(1/5,4/5)` 完全依赖 **2^m 轨道**；中央例外集的生成函数是素数和 `S_j(α)=Σ_{p∈I_j}log p·e(pα)`，没有 lacunary 结构，核**无着力点**。可迁移的只有姊妹工具 sin² 自卷积权（`ρ_j=M_w²e(−(a+b)β)/E₂ ≥ 0` 精确概率密度）；用它 + GRH 得到的预算是 `\|E_c∩块\| ≤ 2787·X^{1/2}(log X)^5`（C₁=8）——**只是复现** Goldston 的 GRH 界 `X^{1/2}log³X` 且 log 幂更差；四阶矩路线本身已被 **Li–Liu arXiv:2610.26756**（quasi-RH，`N^{1/2}(log N)^{100}`）做完 | ⚫ 可复算（`scripts/wave5b_central_es_budget.py`；δ∈[0,1/2] 的 (M0,M1,M2) ≤ (0.6108,1.6189,7.3198)）＋🟢 文献 | 无（GRH 下无净空）。无条件方向瓶颈是零点密度而非光滑化；若继续推 T2，目标是「任意小 δ 的无条件幂节省」而非 GRH 复现 |
| **G2** | **「用 Visio v3 引擎把全范围 K 压到 8」** | K=8（L_start=67）最差有限板余量 **−1.0177**，尾（L≥140）**−1.0515**；`H0·H_mult`=1.6712 **单项已超全部预算**（H0=0.3206、H_mult=5.21），exc=0.159、vA+T11=0.159、maj=0.024、shift=0.004 | ⚫ 可复算（`experiments/wave5b/K8_out.txt`） | 无（本架构）。需要全新的带符号多项式/联合矩方法（Li–Liu 方向）而非 Fejér-3 + 28 方向自动机 |
| **G3** | **「作者预告的 `K_S2 ≤ 0.94`（Mellin 3 段陡降围道）足以把 K=12 压到 K=11」** | K=11 差 **0.167**（L=70），等价于 C_Sel 4.84→≤4.28（−11.6%）或 H0 0.169→≤0.136（−19%）。`c_m = min_t(ln J+ln(1/w_m)+ln S2−3.2+0.35s)/(t·L_eff)`，K_S2 降 2.7× 只把 ln S2 降 1.0，在 t≈6.4、L_eff=68 处 **Δc≈0.0023**（t=0.8 处 0.018，但极小在大 t 取到）⇒ ΔH0 仅 1–3%；且 `exc_err = S2_w·exc_mass` 中 exc_mass ∝ 1/S2_w，**exc 对 S2_w 一阶无关** | ⚫ 可复算（`experiments/wave5b/K11_out.txt` 的逐板分解） | 唯一够量级的杠杆：**把二进峰（α≈a/2^j）从转移矩阵剔除**并把 `M_dyad` 推到全 L（含尾），使压力从 ≈e^{0.8t} 降到非二进子移位压力（未验证，需新实验） |
| **G4** | **「K=10 全范围显式」** | K=10（L_start=69）最差余量 **−0.3955**，尾 **−0.3369**；H0=0.2089、`H0·H_mult`=1.0866 | ⚫ 可复算（`experiments/wave5b/K10_out.txt`） | 需要 G3 的杠杆 + 更好的 Selberg 筛常数（C_Sel ≤ 3.7）同时到位 |
| **G5** | **「把 Visio 的渐近基准当成新的 K=6/K=5 结果」** | 先验检索显示这**就是** Li–Liu arXiv:2610.15784 的已发表纪录（无条件 K=6、GRH K=5）；且脚本把 C₁（**无条件**素数对筛常数，8=经典、6.7814=Lichtman）标成「GRH 常数」，把无条件的 K=6 标成「Pure Effective GRH K=6」；硬编码的 a,b,c,τ 与「Prop 5.2 / Lem 4.2」在仓库内无原文可核对 | 🟢 文献（JT arXiv:2605.17825 表 1 阈值：GRH K=6←7.589、K=5←5.859）＋🟡 转写不可核实 | 取得 Li–Liu 原文后逐条核对常数；作为「数值再推导」而非新结果引用 |

### 12.2 伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **P17** | `certify_linnik_r.py` 整体 vs Lean 定理 | **证书≠证明** | 脚本只证明「一组数值不等式成立」；`rhs_tot` 各项（Group-1 零双重计数、`H_mult`、`unsplittable` 的 (4/3)(lnN)² 系数、`vA_{S_ex}+1.0·T₁₁` 不打折）只在 5 页稿件里概述，Lean 侧把 `Circle_12` 作为显式 `Prop` 前提。引用时必须写「条件于未形式化解析链」 |
| **P18** | `polygon_max_Q_and_R2_rigorous` 的 `min(1,·)` 静默截断 | **隐藏前提** | 用凸性取端点最大值再截断到 1，隐含要求「多边形 ⊆ 闭单位圆盘」。28 方向中 (4,3,5)→(12,35,37) 有 34.2° 空隙，外接半径 sec(17.1°)=1.0463 ⇒ 需全部 `c_m ≤ 0.9557`，而代码允许 `c_m=1`。实测 c_m=1 时返回 H=1、真值 max\|Q\|=41.37（`scripts/wave5b_polygon_cap_test.py`）。出厂运行 xmax ≤ 0.8474/0.800，**当前安全但无断言** |
| **P19** | 审计初稿：把 Fejér-3 自动机每步的 `(1+e^{t w cos})/2` 误读为「漏掉 2^{L−1} 因子」 | **审计者自身错误（已证伪）** | 转移算子 `(Pu)[j]=u[2j]+u[2j+1]` 每步贡献 2、权每步贡献 1/2、末步 `u=[2*x…]` 补偿，净因子恰为 1（纯分支）。**审计复杂递推必须先用暴力 MGF 校准**（`scripts/wave5b_automaton_probe.py`：J_DP/MGF = 1.02–1.33） |
| **P20** | 「GRH 下劣弧上确界 `sup_m\|S_w\| ≤ C₁X^{1/2}log²X`」 | **漏因子** | 特征展开的误差含 `q^{1/2}(1+\|β\|X)^{1/2}`；取 q≤X^{1/2−ε}、\|β\|≤1/(qX^{1/2}) 得 **U ≤ C₁X^{3/4}log²X**（经典 GRH 劣弧界）。用 X^{1/2} 会错误推出「GRH 下例外集 O(log⁵X)」——与文献（X^{1/2}log³）矛盾，是识别此类错误的**红队信号** |

### 12.3 正面结果（写入组织经验）

1. **Fejér-3 圆盘恒等式经 Q[c] 精确多项式验证**（4 次，差为零多项式），脚本的 11 点有理采样确为证明（deg ≤ 8 < 11）；整数缩放形式 `512·P(c)=(1−c)(192(1−c)(8c+5)²+(32c+27)²+103)` 已进入我方零 Mathlib Lean 库。
2. **W_L(s) 相关权引理在 L∈[10,400] 全域成立**（脚本只查 [10,140]）；unsplittable DP 计数与有序元组暴力枚举在 K=12/11/10/8 上逐一吻合；可分裂性条件 `Σ2^{m_i} ≥ 2K` 实为**充要**。
3. **转移自动机是合法 MGF 上界**（暴力校准，比值 1.02–1.33）；dyadic 分支因 sink 保留全部质量而保守 2×（命名误导但无害）。
4. **K<12 预算已量化**：K=11 差 0.167、K=10 差 0.396、K=8 差 1.018；瓶颈唯一为 `H0·H_mult`。这为后续「二进峰剔除」实验提供了精确的验收阈值（H0 ≤ 0.136 或 C_Sel ≤ 4.28）。
5. **先验检索闸门产出可直接复用的常量表**：C₁ 阈值（JT 表 1）、Linnik–Goldbach 纪录链、四阶矩例外集文献（arXiv:2610.26756）、Chirre–Hagen 123log²x、OSHP 4·10¹⁸；并纠正了「Amberger C_E2」的引用标签（arXiv:2510.27444 给的是零点计数界，C_E2 是脚本自推）。
6. **可复现性**：`python -I certify_linnik_r.py` 在本机重跑，stdout 与上游 `data/certify_linnik_r_output.txt` **逐行完全一致**（68 行，stderr 为空，exit 0）。

## 13. Wave 5A 新增（2026-11-30 · `job_m78_wave5a_zenodo_audit_and_t2_tools_att_1` · MiniMax-M78 max）

本节遵守 §4 维护约定。Wave 5A 的交付是「2026-11-29 Zenodo 两批预印本的深度审计 × T_2 / ZT-1 / ZT-3 原型攻关」，
下面登记本轮**新撞到的墙**（含对 Wave 4A 的一处更正）与**伪证明特征**。完整记录见 `WAVE5A_ZENODO_AUDIT_AND_T2_TOOLS.md`。

### 13.1 新增死路

| # | 死路 | 撞墙点（精确） | 证据强度 | 复活条件 |
|---|---|---|---|---|
| **E15** | 「Zhu–Chan 架构（『无限制陈氏下界 `d` − 被排除半素数的上界价格 `k`』）可以靠三因子符号分布 + 移动留数一路推到 1+1」 | 与 Track A 同构：代价 `k·log(1/b)`，`b → 0` 发散（`k log(1/b)` 在 `b=1/2` 为 4.68、`b=0.1` 为 15.56、`b=10^{−4}` 为 245.93，`d = 2.0984` 固定）。其**自身**的结构上界：中等图模数上确界 `T_* = 233/384`（Hecke 矩后）/ `153/256`（点界），价格地板 `4/T_* = 6.5923`，`a_max = 1 + exp(−d_m/(4/T_*)) ≈ 1.7274`；第一素数 cutoff 上确界 `L = 1/4`。`a = 1.73` 需价格再降 `0.090241`（−1.335%），`a = 1.5` 需 `k = 3.027`（`T_eff = 1.32`，不可能） | 🟡 预印本 + ⚫ 可复算（`wave5a_zhu_budget.py`） | 需要**新的解析输入**把价格 `k` 压到 `O(1/log(1/b))`，或把 `d` 提到 `≫ log(1/b)`（后者在 `D_{1,2}/H_N` 的真实渐近 `~ log log N` 下逻辑上可能，但需要全新的下界技术） |
| **E16** | 「Lichtman 2611.28392 的『素数区间精确分割 + 典型/例外二分』能给 `T_2` 带来节省」 | (i) 典型性条件是渐近的：可计算规模上规范分割只有 `J = 5–6` 个区间、`S(n) ≤ ω(n) ≈ 2.4–3`，例外密度 `ρ(S<3) = 0.57–0.92`（k=1）、`ρ(S<6) = 1.000`（k=2）；按 `Bin(J,½)` 启发式 `ρ_exc < 1%` 需 `J ≥ 14`（`X ≳ 2^{8192}`）。(ii) 例外集不稀疏：带符号贡献 `\|T2_exc\| ≈ (0.47–0.67)·𝔖N > 0.25·𝔖N`，ℓ¹ 质量是 25% 余量的 **3.3–9.3 倍**，ℓ² 是自然涨落 `σ₂` 的 14–51 倍。(iii) 典型部分经 Ramaré 抽取**精确**化为 `Σ_q Σ_m α_q β_m Λ(N−dqm)`（恒等式核对到 `4.5×10^{−13}`），模数水平 `θ = log(dq)/log N > 1/2` 的 ℓ¹ 质量占 0.55–0.73（全体 0.84–0.87），行列式法自然模数 `dq₁q₂` 的 `θ₂ > 1/2` 占 **≥ 0.996** —— 正是奇偶障碍禁止的 Type-II | ⚫ 可复算（`wave5a_t2_partition.py`，`N ≤ 2×10⁵`） | 需"长度 `N^{1/2+δ}`、移位 `≈ N`、模数 `≈ √N`"的一致 Möbius–Λ 相关（Wave 2B 的 M2 判据 / Wave 4A 的单侧版本） |
| **E17** | 「ZT-1（Stickelberger–Weil 分层）可作为 ℤ 上的奇偶工具」 | (i) Stickelberger 恒等式本身在 ℤ 上**逐点成立**（9,772 个首一 `f`，`p ≤ 4001`，0 不符），固定导数族的 Weil 界成立（`max \|Σχ₂\|/((e−1)√p) = 0.9707 ≤ 1`）；(ii) **桥检验为负**：`Σ_{n≤X} μ(r(n))·μ_loc(n)/X` 在 `±1/√X` 量级内为 0（`X = 2×10⁵` 最大 0.003，棒 0.0022）；(iii) 鸿沟的精确形式：`μ(m) = λ_y(m)(−1)^{Ω(m′)}`，`m′` = `y`-粗糙部分 `∈ {1,素数,半素数}`，小素数局部数据 `λ_y` 已携带几乎全部奇偶信息（`Σμ·λ_y/X = −0.572` vs 预测 `1 − 2·0.806 = −0.612`），**剩下的"粗糙部分是素数还是半素数"恰是 1+1（陈氏）型判定**；(iv) Goldbach 的 `r = N − x` 线性、`disc = 1`，`Q_r ≡ lc(r′)`，局部和 `= p` —— **工具在所需情形空转** | ⚫ 可复算（`wave5a_zt1_stickelberger.py`） | 需要 `Ω(f(n))` 与 `ω(f(n) mod p)` 之间的**定量桥**（Wave 4A §5.2 的原始撞墙点）；本轮把"无桥"从定性变成数值事实 |
| **E18** | 「Yi Yu 的『确定性权 / 整数模递推』是区别于线性筛的新方法」 | 其 Prop 3.3 证明归一化质量在半直线上被一维线性筛 `(F,f)` **严格夹住**；有限区间内的优势来自"对具体 Buchstab 权逐步计算相对模型质量的偏差并扣掉已认证的级数误差"，渐近上零优势。子代理判断：『扣掉级数误差后的截断』不改变主项比值 `c* = main(A)/main(U)`（主项只依赖模型质量），**不能**把 `c*` 推过 1 | 🟡 预印本 + ⚫ 证书逐位复算 | 把"确定性递推 + 偏差数组"移植进 K2 的 `quadAbstractBalance` 锥并用 `parity_auditor.py` 扫 `c*`（我方先验：不变） |
| **E19** | 「Alpöge + Claude 的 Lean GRH 证明可直接作为我方 Track A 的无条件输入」 | 核验层面：社区仓库 + CI（pin 的 commit `9ddcda64` 上有一次 green build，检查"无 sorry 报告 + 五定理公理表"）；**但** comparator workflow 在该 commit 上 404（只有 3 天前一次"彩排"）、REFERENCES 227 条中仅 67 条"对照原文确认"、无任何人工数学审计声明、间接依赖 TauCeti（2,465 模块）自述"AI 负责实现与 review"。数学层面：**无人读懂论证**（Tao："appears to use the full power of modern developments on the Langlands program"） | 🟠 二手报道 + ⚫ GitHub API 只读核查 | 社区人工审计 / 在 pin 的 commit 上跑完整 comparator + nanoda / 可读版（Sernau 30 万行）被独立审读 |
| **E20** | 「在本 Attempt 的长路径工作区里构建 Mathlib 依赖的 Lean 工程」（工程教训） | Windows `MAX_PATH`：`…/zhu_lean_build/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib/CategoryTheory/Localization/DerivabilityStructure/OfFunctorialResolutions.olean.hash`（≈ 264 字符）写入失败：`error: no such file or directory (error code: 2)` / `failed to create file … .olean` | ⚫ 可复算 | 复制到短路径（`C:/temp/zl`）后 `lake build Checked` 成功（7563 jobs，0 error）。与 Wave 4C 的"长路径仓放短路径"铁律一致 |
| **E21** | 「Git for Windows 自带的 MinGW 可以跑带 UBSan 的 C++ 证书」（工程教训） | `g++ 15.2.0 (MinGW-Builds)` 支持 `-std=c++20` 与 `__int128`，但 `-fsanitize=undefined` 链接时 `cannot find -lubsan`（全盘无 `libubsan`）。Zhu 证书的 `feedback-tables` 组因此**仅在链接阶段**失败 | ⚫ 可复算 | 换带 sanitizer 运行库的 GCC（scoop `gcc` / MSYS2）；或用桩 `libubsan`（会关闭 UB 检测，本轮**未**采用） |

### 13.2 伪证明特征 / 隐藏假设登记

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **P21** | 把「Track A 的 `a* = 1.742262`」当作 (1+a) 程序的**普适**上界 | 概念混淆 | `a*` 是**那套预算**（`φ = 0.14488`）下的临界值。Zhu 声称的 `1.73307` 低于它，原因是换了预算来源（三因子符号分布 + 移动留数），不是绕过框架。跨预印本比较必须先统一到 `(d, k)` 语言（`wave5a_zhu_budget.py`） |
| **P22** | 把 Zhu 的 Lean"部分形式化"读作标题指数的形式化 | 范围扩大 | `lake build Checked` 覆盖的是**中间指数 `1.74386593082172237896`**；定理 1.2(i) 的谱块是 `axiom`；两个"物理筛策略"是开目标；`106` 个解析截距与 `5852` 个两标记积分界未进 kernel。标题指数的端点符号只有 Python 有理程序认证（我方已独立复算通过） |
| **P23** | 把 Chan 的框架当作已验证文献 | 依赖未评审的 AI 生成来源 | Chan《Theorem (1+1.75)》在 aiXiv（AI 生成预印本平台），0 引用；Zhu 附录 A 对其归约只给"证明**或证明梗概**"（`chan-dispersion`/`chan-sieve` 无 `proof` 环境）。框架层的任何错误都会原样传播到 `1.73307` |
| **P24** | 把 Yi Yu 24658308 的"无假设"读作不依赖 GRH | 依赖未审计的外部定理 | 形式上成立（GRH 作为定理引用），实质等价于"GRH 已被证明"。作者自承"did not run a second proof checker (kernel) on these builds, and we did not audit the whole proof"，且构建日志不在压缩包内 |
| **P25** | 把 chen200-lean 的死分支接口当作最终定理的前提 | 文档风险 | 24 个 `Prop` 接口（含 Büthe 的 `FiniteThetaSqrt`，11 个站点全是假设、0 个 provider）**不在**最终定理的依赖路径上；`represented_of_bounded_certificates` 的签名还挂着未用的 `FiniteThetaSqrt` 前提。README:96 已披露"None of these unproved hypotheses appear in either theorem above"，我方静态分析支持 |
| **P26** | 「least multiple of `10^{−6}`」等超出证书的措辞（Yi Yu 24658309 Table 1 caption） | 措辞 | 代码只保证 `K_4(468.438102) < 0 < K_4(468.438103)` 与二分中的符号断言，未独立证明"最小"。不影响被认证的区间 |
| **P27** | 「证书脚本在普通 Python 环境下一键可复现」 | 可复现性 | Zhu 证书需 `numpy==2.3.5` + `python-flint==0.9.0` + C++20/UBSan；Yi Yu 证书需 `python-flint==0.9.0`（`run_all.sh` 硬性检查版本）且 24658309 的 `SHA256SUMS` 不覆盖 `out/`。第三方复现必须固定依赖版本 |
| **P28** | Wave 4A §0 TL;DR 的 `T_2` 标题公式 | **更正（文字 vs 脚本）** | 正确写法：`T_2 = Σ_{d<N/K,(d,N)=1} μ(d) Σ_{K<j<N/d,(j,dN)=1} μ²(j) Λ(N−dj) log(j/K) + R_2`（下截断 `j>K`、对数 `log(j/K)`，`R_2` = `m` 与 `N` 不互素的 `O(π(N))` 项）。`wave4a_z_structure.py` 内部用的是正确约定（恒等式误差 `≤ 3×10^{−9}`），**只有 TL;DR 的文字写法有误**；按标题写法算出的值与直接值相差 `−1.05×10⁴`（`N=10⁴`）到 `−3.05×10⁵`（`N=2×10⁵`）。定理 4A.1 的 `m`-形式不受影响 |
| **P29** | Wave 4A §2.3 定理 4A.3 的 `R_GRH ≤ 0.65` | **更正（文字 vs 输出文件）** | `experiments/wave4a_parity_adversary.out` 在 `N = 10⁵, K = 320` 处给出 M1′ 的 `R_GRH = 1.743`（其余三处为 0.480 / 0.523 / 0.649）；TL;DR 第 4 条写的 `≤ 1.8√x·log x` 才对。结论（**绝对常数**的 GRH 级界 ⟹ M1′ 满足"GRH + Type-I/II"假设）**不变**；本轮 ZT-3 原型独立复现了同一组数 |
| **P30** | 逐点乘积与 Dirichlet 卷积混同（本轮原型自身） | 概念混淆 | `(μ·h) * 1 ≠ h·(μ*1)`；EFRT 的缺陷是 `g = μ* * 1 = 2^{ω_F}·1_{⟨F⟩}`（`F`-光滑半群），**不是** `(−1)^{ω_F}`；符号扭曲是 `h = μ*/μ = (−1)^{ω_F}`。本轮先踩了一次后修正 |
| **P31** | Lichtman 型典型性的规模陷阱 | 数值实验的适用范围 | `log log X ≫ 3k` 才非空；`X ≤ 5×10⁶` 时数值实验全在空转区。**数值失败不能反驳渐近方法** —— 负面结论的正确表述是"在可计算规模上无节省，且典型部分的 Ramaré 抽取在渐近上仍给出超 BV 的 Type-II" |
| **P32** | 平方自由启发式归一化 | 归一化陷阱 | `P(p \| n) = 1/(p+1)`（平方自由）而非 `1/p`；用一般整数 Mertens 会把 `E[S]` 高估 15–60%。`wave5a_t2_partition.py` 的 `Σp_i` 列已按平方自由口径 |
| **P33** | 多项式筛 / 多项式 μ 的实现陷阱（本轮原型自身） | 工程教训 | (i) 多项式筛在 `r(n) = 0` 处 `while m % p == 0` 死循环（本轮卡住 20 分钟）；(ii) `ω(f)` 的 gcd 链须用 Möbius 反演 `deg g_k = Σ_{d\|k} d·n_d`，增量差分 `(deg g_k − deg g_{k−1})/k` 是错的；(iii) `F_q[t]` 的 `μ` 对非平方自由**必须取 0**，否则每个 `r` 的 `Σ_c μ(r+c)` 偏 `±1`（`wave5a_zt1_stickelberger.py` 第一版即此 bug，修正后恒等式差全为 0）；(iv) Stickelberger 的符号含 `χ₂(−1)` 因子：`s = (−1)^n·χ₂(−1)^{n(n−1)/2+ne}` |

### 13.3 正面结果（写入组织经验）

1. **短 Hecke 矩不等式（Zhu 定理 1.1）已被我方追溯到同行评审原文并逐字核对**：Pascadi（Forum Math. Pi 14 (2026) e8 = arXiv:2404.04239v3）Lemma G
   `Σ_{|κ_j|≤K}|ρ_{j𝔞}(n)|²/cosh(πκ_j) ≪ K² + (qnK)^ε(q,n)^{1/2}μ(𝔞)n^{1/2}`（无穷尖点 `μ = 1/q`，`(A,z)=1` ⟹ `K²+√A/z`）+
   DI Lemma H `(K²+μ(𝔞)N^{1+ε})‖a‖₂²` + Kim–Sarnak 点界，经 Cauchy–Schwarz 得 `A^{7/64}` 因子。
   **这是"移动留数"路线可复用的核心工具**（配合 `W_z T_A W_z^{-1} = T_A` 的 Fricke 搬运，对 Kuznetsov 的两个符号都成立）。
2. **跨预印本的统一预算语言**：`m(b) = d + k log b`、`a* = 1 + exp(−d/k)`、价格 `4/T`（`T` = 模数水平）。用它在 Zhu 的表 1 上反推的 `k` 与印刷的 `K_r`、`k` 到 11 位一致，
   并复算出 Track A 的 `a* = 1.7422615`（记录 `1.742262`）。
3. **Zhu 归档的 ②级验证在我方独立环境完成**：12 组证书中 11 组 PASS（含 `matched`、`whole-tree-controls`、`joint-prices`、`endpoint-*` 与全部负向对照）；
   `lake build Checked` 7563 jobs 成功、0 error、0 sorry；公理审计显示有限证书与端点比较**只依赖三条标准公理**、430 步整数表重放**零公理**。
4. **Yi Yu 两段主区间的证书被我方子代理逐位独立复现**（`[200,468.438103]`：`D_0 = 278637908`、`U_S = 120391711377`、margin `0.01837997987155553`；
   半直线：`K_4(468.438102) < 0 < K_4(468.438103)`、`K_6(640) = 0.05749815`），七行的 249 个 box 与七个 margin（含最小 `0.008138695163`）全部核实。
5. **EFRT（ZT-3）成为可计算的单见证判据**：`g = μ* * 1` 的最小非零系数即"刚性破绽"（M1′ 的见证 = `min F`），而 `R_GRH`、`R_I` 对 M1′ 与真 μ 同量级；
   缺陷 `g` 在 `T_1` 中完全可见（`ΔT_1 = 2Σ_F Λ(N−p)log p`）、在 `T_2` 中对 M1′ **精确不可见**（`ΔT_2 = 0`）。函数域 `q=3` 上 `Σ_f μ(f)χ(f)T^{deg f} = 1/L(T,χ)` 是多项式恒等式（误差 `~10^{−15}`），翻转 `μ*` 破坏它。
6. **可复用的 Lean 资产（来自 chen200-lean）**：带证明的外向舍入区间算术（`Enclosure`/`Scalar`，`decide +kernel` 判的是真实实数不等式）；
   "elaboration 提议 + kernel 认证"的大表宏模式（`P12PackedBlocks`/`P12RefreshBlocks`）；无条件乘性大筛 `sharp_multiplicative_large_sieve`（常数 `X+Q²`）；
   线性筛 + Buchstab 延迟方程；显式 GRH 素数估计 API；认证到 `2·10^8` 的素数/θ/Mertens 表；`Decay` 单调性传播框架。
7. **新工具候选（待先验检索）**：Pascadi arXiv:2611.34917（Kloosterman fractions 双线性/三线性型，2026-11-25）、arXiv:2511.08445（非交换放大 + 双线性 Kloosterman）、
   arXiv:2508.14888（GL_n 大筛）—— 都与我方 Track A 卡点 C（双线性 Kloosterman 平方根抵消）同族。

## 14. Wave 5C 新增（2026-11-30 · `job_m78_wave5c_zero_pair_and_beyond_parity_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE5C_ZERO_PAIR_AND_BEYOND_PARITY.md`；脚本 `research_hub/explorations/scripts/wave5c_*.py`（纯标准库），
> 输出 `research_hub/experiments/wave5c/`（含真实零点缓存 4873 行、4 份 `.out`、2 张预览 PNG）。

| # | 死路 / 遇阻假设 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **5C-E1** | **零点对相消（异特征独立性）把锐对角 `(γ+γ_χ)^{-1/2}` 发散压到 o(N)**（升级 Wave 2B **E4**） | 锐对角双重级数是 **ℓ² \ ℓ¹**：`S₁ ≍ T^{1/2}log³T` 发散（复现 E4），但 `S₂²` 收敛（真实 ζ×χ₃：0.00754，T=200；94% 来自 `γ+γ_χ≤200`）。平方根相消（相消指数 **η\*=1/2**）**自动成立且免费**；但相消后的地板是**非零概周期函数** `D(log N)`（真实 RMS 0.123，GUE 0.030），`D(log 10^k)` 在 k=1..60 上不衰减（`|D|` 均值 0.086、最大 0.352）⟹ **锐对角系数 `Ω(N)`，o(N) 不可能**（命题 5C.3）。`o(N)` 等价于前 ~30 个零点对的 Bohr 系数精确相消为零——随机模型概率 0，算术模型等价于 1+1 本身 | 🟢 可复算 | 确定性相消（不可能）；或转向 χ/q-平均（= 圆法劣弧 / 例外集） |
| **5C-E2** | **Montgomery 配对相关（PCC）作为锐对角双重和的相消输入**（修正 Track A **H-D**） | PCC 是**差坐标** `γ−γ'` 统计量；双重和是**和坐标** `γ+γ_χ`。**均方恒等式 `mean_L|D_T|² = 2Σ_u|A_u|² = 2ΣK²`（LI 下）与零点的任何两点/高阶统计量无关**（命题 5C.4，真实零点上预测 RMS 与实测吻合 <4%）。GUE：差坐标近邻对数 SAME 10.0 vs CROSS 160.6 / Poisson 185.2；和坐标去趋势方差/均值 GUE-CROSS 0.26 / SAME 0.55 / Poisson 1.17（次 Poisson，但对 `D` 无影响） | 🟢 可复算 | **T1 ZAEH**（零点可加能量假设，和坐标形式因子）——文献无先验 |
| **5C-E3** | **同特征零点对相消优于异特征** | 反向：同特征 `(j,k)/(k,j)` 同频相干叠加，均方是异特征的 2 倍（GUE 高度坐标 RMS **SAME 0.0423 vs CROSS 0.0301，比 1.41≈√2**；真实 χ₃×χ₃ 0.3253 vs χ₃×χ₄ 0.2579）。**Poisson 独立 ≈ GUE 独立**（0.0300 vs 0.0301）⟹ 零点排斥在和坐标无效 | 🟢 可复算 | 异特征独立 + 确定性相消 |
| **5C-E4** | **自守形式移位卷积和（GL(2)/GL(3) 谱分解）作为 1+1 第四通道** | GL(1) 接口退化：`Σ_{n+m=N}Λ(n)Λ(m)` 就是哥德巴赫和本身；Kim–Nath（arXiv:2511.10594）的技术栈是 Heath–Brown 恒等式 + Type I/II，与经典哥德巴赫相同，**无新输入** | ⚪ 文献（先验检索 #7/#8） | 仅作次凸性工具 |
| **5C-E5** | **熵方法（entropy decrement）作为 1+1 的近期路线** | 需 **4 次独立结构升级**：固定→移动移位、对数→锐平均、`μμ`→`Λμ`（`Λ=μ∗log`，升一阶）、`o(1)`→幂节省（`L^{-4}`）。Tao 2016 / Pilatte（JAMS 2026，`(log x)^{1−c}`）均停在「对数平均 + 固定移位 + 定性」 | ⚪ 文献（先验检索 #9/#10） | 跟踪 2026-09 未评审的普通两点 Chowla 声明 |
| **5C-E6** | **预tenious / Möbius 分离证书作为奇偶墙的不变量** | Wave 4A 的 `M1′` 是乘性函数、预tenious 距离任意大，却对「GRH + Type I/II」完全不可区分 ⟹ 不变量选错；其内容 = 5C-E5 的 U1–U3 | 🟢 依赖 Wave 4A 定理 4A.3 | — |
| **5C-E7** | **跨特征零点值（CC-GH）作为 1+1 的新输入** | 单系数 Perron 表示 `c_{N,χ}=Σ_ρ(L'/L)(ρ,χ)N^ρ/(ρζ'(ρ))+Σ_{ρ_χ}N^{ρ_χ}/(ρ_χζ(ρ_χ))` 表明**双族零点对展开是人为产物**；但 χ-求和被特征正交性**恒等式**化回 `Σ_{n≡N(q)}Λ(n)M(N/n)`，且地板 `N^{1/2}` 比双族表示更苛刻 | 🟢 恒等式可复算 | 保留为假设语言（**T2 CC-GH**），不作结论通道 |
| **5C-N1**（正面） | **新工具候选 T1–T4** | T1 ZAEH（和坐标统计量 + 首个数值基线）；T2 CC-GH 混合矩；**T3 系数级奇偶地板（CLPF）No-Go 原理**（极点全在 `Re s=σ₀` 的 Dirichlet 级数，其锐系数 `a_N=N^{σ₀}·(非零概周期函数)+o`，故 `a_N=o(N^{σ₀})` 不可能——适用于哥德巴赫锐对角系数 `σ₀=1`、平滑哥德巴赫误差 `σ₀=1/2`、任意移位卷积系数）；T4 Laplace 分解 `O(n)` 双重和算法 | 🟢 可复算 | 见 `WAVE5C_ZERO_PAIR_AND_BEYOND_PARITY.md` §4 |

**Wave 5C 一句话总结**：零点对相消买下了 T-方向（且是免费的 ℓ² 事实），但 N-方向撞上由**前 ~30 个零点对**决定的非零概周期地板；零点统计（无论差坐标还是和坐标）与该地板的均方**无关**。第四通道六条候选中无一条能跨奇偶墙——三条是包装墙，三条撞信念屏障/结构升级/恒等式退化。


## 15. Wave 6B 新增（2026-11-30 · `job_m78_wave6b_fricke_hecke_and_shift_tools_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE6B_HECKE_FRICKE_AND_SHIFT_TOOLS.md`；脚本 `research_hub/explorations/scripts/wave6b_{b13_hecke_fricke,ramanujan_phase}.py`（纯标准库，精确有理数 / 50 位定向舍入）；
> 输出 `work/wave6b_*.out`、`out/previews/wave6b_phase_diagram.svg`。先验检索闸门：arXiv（`au:Pascadi` 全量、`"Fricke involution" AND Kloosterman` = 0、`"Hecke moment" AND Goldbach` = 0、`"Kim–Sarnak" AND Goldbach` = 0、`"Ramanujan conjecture" AND Goldbach` = 1 且无关、`abs:"Chen primes"` = 11 含 GT 2508.16400）。

| # | 死路 / 边界 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **6B-E1** | **短 Hecke 矩 + Fricke 对合（Pascadi–Zhu）迁移到 B13 远乘积硬核** —— DEAD END（结构性） | 短 Hecke 矩只用于 Zhu–Chan 的**中图**，其必要检验 `q<n`、`n+q<1`、`2n+s+2r<1` 在 B13 硬核**全域不可实现**：`λ×μ×t` 99 330 格 × 12 种（Type-I 变量 × 模数分组）指派精确扫描，**最大松弛 −0.001254**（最接近格 `λ=4957/9312, μ=8843/16640, t=1/16`，指派 `U=r; Q₁,Q₂,Q₃=b,q,1`，绑定 `q<n`）。解析近阈值：三条绑定不等式（硬核 `2λ+3μ ≥ 1361/512`、对角 `λ>(1+t)/2`、预检 `λ+μ<1+t`）相容 ⟺ **`t > 81/1280 = 0.06328125`**，而仓内右步长素因子 `q ≤ n^{1/16} = 80/1280` —— **恰好差 `1/1280`**；`U=g` 需 `t>0.0793`，其余分组排列对角检验失败 `≥0.05`。根因：远区定义 `g·h > 2n` 即"变量 × 模数 > 尺度"，整体落在互补图（一长/两长变量完备），中图不适用 | ⚫ 精确有理 | **Kloosterman 分数**（见 6B-N1）；或 BKS / GRH + Drappeau（B13-W3-5/6） |
| **6B-E2** | **矩估计在平方自由模数上优于点界 Kim–Sarnak** —— DEAD END | `M(A,S)^{1/2} = n^{θ/2 + max(0, 1/2−ζ)/4}` 优于点界 `n^θ` ⟺ `ζ > 1/2 − 2θ = 9/32`；谱块 `(portable-signed)` 优于平凡界 ⟺ `ϑ + ζ < 3·(c 的指数)`。B13 的 `h = b·q` 平方自由，能级只有 `{1,q,q²,b,b²,h,h²}`：能级 1 损失 `n^{9/128}`，`z=q,q²` 损失 `n^{0.055}/n^{0.039}`，`z=b,b²,h`（矩有增益）时 Kloosterman 模数只剩 `q ≤ n^{1/16}` 或 1、谱块劣于平凡界 `≥ n^{0.116}`。**两要求在每个能级都不相容**。Fricke 步骤本身不是障碍（`gcd(h,n) ≤ n^{1/128}` 保证 `(A,z)=1`） | ⚫ 精确 | 需要**带平方因子的模数**（三模数组）才可能；B13 无此结构 |
| **6B-E3** | **Ramanujan–Petersson 猜想把 1+a 压破 1.6 / 1.5** —— DEAD END（有精确相图） | `h₁=θ, h₂=θ+1/4` 下中图上确界 **`T_*(θ) = 5/8 − θ/6`**（精确 LP 20 个有理 θ 全验证 + 对偶证书 `(reg2)+2·(diagonal)`：`6T+5(n−q) ≤ 4−h₂`）；`θ: 7/64→0` 只把价格地板 `6.5923 → 6.4`。最小可达 `a`：`1.727381`（θ=7/64，复现论文）→ **`1.720458`**（θ=0 地板）/ `1.726268`（实际价格按比例）/ `1.715049`（d 的乐观包络 `d_m+0.0482`）。`a=1.6` 需 `T_eff=0.9738` 或 `d=3.2693`；**`a=1.5` 需 `T_eff=1.3213 > 1`（任何分布水平都不可能）**；`a→1` 需 `k→0`（`k·log(1/b)` 发散） | ⚫ 精确 | 只能靠**分布水平 > 5/8 的新输入**或**破奇偶的 d** |
| **6B-E4** | **GRH 改善 Zhu–Chan 的 1+a 指数** —— 边界（指数无关） | 全文"零点"输入只有 Siegel–Walfisz（依赖表逐条核对）；GRH 只让阈值**有效**并改进对数级误差；第一素数 cutoff 上确界 `L=1/4` 的阻碍**已丢弃 Hecke 损失**（`h₁=0`），对 θ 免疫；价格 `Δ=8.951821883791…` 认证复算通过 | 🟢 依赖表 | — |
| **6B-E5** | **goldbach-proofs `492cd47`（`Conjectures.Goldbach.ChenCoprimeShiftProducts`，37 621 行）作为"新数学"** —— 伪证明特征登记 | 是 **Grimmelt–Teräväinen（arXiv:2508.16400v2，🟢）定理 1.1 的形式化**（`n≡4 mod 6` 几乎都是两个陈素数之和，例外集幂节省），外加仓库自加的 `(p+2,q+2)=1` 条件——该条件**扩大**例外集，是推论而非加强。谱零点输入经 `paper_real_zero_gap` 归约到仓内 `Conjectures.Goldbach.FrontierNoSiegelZero`：**`∃ c>0, ∀ χ²=1, L(β,χ)≠0 (β>1−c/log(q+2))`——"无 Siegel 零点"，数学上未解决的开放问题**，由 8 963 行模块声称证明（改编自 `openai/math` rev 3344da59 与 `jmreilly1113/siegel-zeros-audit` rev 24bcdd89）；GT 原文无条件（§8.2 处理例外零点），本形式化只覆盖 §8.1。`δ = 7/(32000k⁸)`，`k ≥ 40200` ⟹ **`δ ≲ 3×10^{−41}`**（名义幂节省）。源码扫描 0 `sorry`/`axiom`/`native_decide`；`Refute381823…` 只用到其 `Mertens` 命名空间 | ⚫ 源码级（主 Agent 复核关键项） | 仅复用 `rough_shared_factor_count`（`gcd(p+2,n−p+2) | n+4`）、奇异级数/局部因子、`full_exception_count`、`typeII_all_moduli`；定理本身**不采信为无条件** |
| **6B-N1**（正面） | 精确化与新线索 | (a) B13 S2 边界精确化为 **`2λ+3μ < 1361/512`**（由行账本 `diag=off` 推出）；(b) **`T_*(θ) = 5/8 − θ/6` 相图** + 认证 `Δ`、`a(θ)` 曲线与 SVG；(c) **Kloosterman 分数线索**：硬核中左步长 `g` 相对模数 `h` 完备，余项 = Ramanujan 主项 + 长度 `<h` 的**不完备 Kloosterman 和** `Σ_{g≤G₀} w_g e(kn·ḡ/h)`（指标带固定大指标 `n`）——正是 arXiv:2601.00292 / 2604.25177 / 2608.27732 / **2611.34917**（Pascadi，`N^{1/12}A^{1/3}`，例外谱用**能级平均**大筛）的对象，**不需要平方能级**，可在平方自由模数上存活 | ⚫ / 🟢 文献 | Wave 6C 首选：把 Kloosterman 分数界的参数对齐 B13 行界 |

**Wave 6B 一句话总结**：短 Hecke 矩 + Fricke 对合在 B13 硬核上撞的是**结构墙**（中图不可实现，差 `1/1280`；平方自由模数无大平方能级），不是指数墙；Ramanujan 猜想只把 1+a 从 1.7274 压到 1.7205（`T_*(θ)=5/8−θ/6` 的对偶证书），GRH 不进指数，1.5 需要分布水平 1.32 > 1——**墙是线性筛价格 `4/T` × 有限系数 `d`，即奇偶障碍**；492cd47 是 GT 定理的条件形式化，依赖仓内"无 Siegel 零点"断言。

## 15. Wave 6A 新增（2026-11-30 · `job_m78_wave6a_dyadic_peak_k11_and_cel_swar_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE6A_K11_DYADIC_AND_CEL_SWAR.md`；脚本 `research_hub/explorations/scripts/wave6a_k11_dyadic.py`（独立纯标准库，只读加载上游）；
> 输出 `research_hub/experiments/wave6a/`；Lean 库 `research_hub/lean_tools/cel_swar/`。

| # | 死路 / 遇阻假设 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **6A-E1** | **二进峰剥离（把 α≈a/2^j 从转移自动机剔除）闭合 GRH 全范围显式 K=11** | L=70（K=11 最差板）21 组 (K₀,M) 严格区间算术扫描：**最优 (46,35) 余量 −0.1612**（上游 (36,35) −0.1667，仅 +0.0055）。剥离在 K₀≈36 后饱和：K₀ 36→70 只把 ln J 再降 0.36、H₀ 再降 7.6%（0.16854→0.15566），而二进弧 L² 误差头项 ∝ 2^{K₀}/N（K₀=70 时 2.17×10⁴）。**理想化上界**（二进弧误差取 0）：H₀ ≥ 0.15566 ⇒ H₀·H_mult ≥ 0.8076 ⇒ rhs ≥ 1.0998 ⇒ **余量 ≤ −0.0998**；杠杆最多补 0.167 缺口中的 0.066 | 🟢 可复算（区间算术） | 需要的是体态 MGF 的新界（更大 B / 更细 t 网格只值 ≤0.001），或 C_Sel/H_mult 侧的结构性改进 |
| **6A-E2** | **"全 L M_dyad"：把二进孔自动机推到 L ≥ 86 与一致尾** | **单调性障碍（结构性）**：二进弧 L² 误差比随 N **增长**（`vert_L2 ≈ 21.3·vert_C²·√N/2^{2M}`，`vert_C ∝ K₀`）；固定孔的 `dyad_base(N)` 在 N ≥ N_min 上无一致上界。实测 (0,52)：L=140 2.94e−3 → L=150 0.113 → L=160 4.26 → L=180 5.86e3（每 +10 的 L ×2⁵）。任何"测度 × 劣弧上确界"替代界同样 ∝ √N。**第二障碍**：尾段绑定约束是谱半径（c₂=(ln λ+κ)/t），λ 不受有限孔影响；前向 CW 界 `max ρ/π` 由体态决定，剥掉 0 峰（\|α\|<2^{−52}）后界**不动**（ln C 62.634→62.634）。尾段余量：纯 −0.0755，孔 (0,52) −0.0948，(60,52) −0.0878，全部更差 | 🟢 可复算 | 需要一个**对 N 单调**的二进弧 L² 界（例如对 dyadic 弧用带 q-依赖的显式公式逐弧积分而非统一上确界），才可能把孔用到一致尾 |
| **6A-E3** | **（纠正 Wave 5B F5）"dyadic-excluded DP ≈ 2× 全 MGF"** | 表述有误：上游 `tot_fin *= 2` 只是初值质量约定（初值 dp[j]=SCALE/2^B 对 j=1..N−2，dp0[1]=dp1[1]=SCALE/2^B）；K₀=0 时 J_dyad **精确等于**纯 MGF（ln J 51.585 逐位一致），不是 2× | 🟢 数值逐位一致 | — |
| **6A-E4** | Lean 4 `by decide` 可归约任意递归定义 | `decide` **不展开良基递归**（`termination_by`）：`multMaskAux` 初版 `#eval`/`#reduce` 正常但 `by decide` 卡在 `(multMask 2 64).beq …`；改为对 fuel 的结构递归后解决。另需 `set_option exponentiation.threshold 100000000`（默认 256，"exponentiation operation was not evaluated"）与 `maxRecDepth 8000000`；内核归约**不受 heartbeat 打断** | ⚫ 可复算 | 证书里的循环一律写成结构递归 |
| **6A-E5** | Windows 上 `subprocess.run(shell=True, timeout=…)` 能终止子进程 | 杀不掉孙进程：`cmd /c "lake env lean …"` 超时后 `lean.exe` 存活并占住 stdout 管道 ⇒ `communicate()` 永久挂死（实测朴素基线占 6.5–7.6 GB 内存）。改为直接调用 `lean.exe`（`shell=False`，`LEAN_PATH` 指向 `.lake/build/lib/lean`） | ⚫ 可复算 | 所有 harness 一律 `shell=False` |
| **6A-E6** | 负向测试"破坏一个数"就足够 | Wave 3 的 `envHi[0] − 1` 当时被判为"内核接受"（FAIL）；本轮的四个负向测试改为**直接破坏不等式本身**（位翻转标合数、抹掉素数位、`envHi[0] − 1`、假命题 `mask.testBit 4095 = true`），全部 exit 1 | ⚫ 可复算 | 负向测试必须使**被 `decide` 的命题**为假，而不是只改数据 |
| **6A-N1** | **（正面）零 Mathlib SWAR 素数包络库 `cel_swar`** | 位掩码 + 字并行检查（每个小素数一次 `Nat.land`，P 位整数一次处理 P/q 个倍数）；`sieve_sound` 把"列表完备"变成 `O(P·log log P)` 字操作。`lake clean && lake build` 31.8 s / 17 jobs / exit 0；Cert4096、Cert16384 各 26 s；25 条声明公理 ⊆ 标准三条；禁用词 0 命中；四个负向测试全 exit 1。朴素 `List.contains` 基线 P=1024 32.5 s、P=2048 125.9 s（≈×3.9/翻倍） | ⚫ 可复算 | 可直接用于后续 CEL/包络证书的 P ≥ 2¹⁶ 扩展 |
| **6A-N2** | **（正面）F2 陷阱的根治模式** | "用凸性取端点最大值 + 截断到 1"的界，必须**先**用精确有理顶点检验断言截断前提（凸函数在凸多边形上的最大值在顶点取到），**再**做截断；本轮 9,928 次断言 0 违例（最大顶点 \|z\|² = 0.9097） | ⚫ 可复算 | 任何 `min(1,·)` 型截断都套用此模式 |

**文献红旗（先验检索闸门，2026-11-30）**：arXiv:2611.09007（Qazaqzeh–Rawashdeh《An Elementary Proof of the Binary Goldbach Conjecture》）**2026-11-21 撤稿**（"A couple of flaws have been identified"）；Zitai Qin 秦子泰 ≥7 个 Zenodo "final" 版本的无条件 1+1（自述 Lean ~85%、劣弧核心 70%、曾被 Annals 拒稿、无公开仓、无独立核验）；"GPT-6 Astra proves **Linnik's variant** of the Goldbach conjecture"（KuCoin/BlockBeats 等）是**误称**——实为 Liouville–Goldbach（Shusterman/Mangerel，`CaptainSude/Liouville-Goldbach`），与 Linnik–Goldbach 无关；aiXiv《Theorem (1+1.75)》（Chan，署 GPT-6 Astra Ultra，2026-11-06）阈值**显式无效**、无完成的形式化、非 arXiv 平台。arXiv math.NT 2026-11-26 新增 26 篇**无** Goldbach/圆法/Linnik（#19 是 Lindelöf）。

## 16. Wave 6C 新增（2026-11-30 · `job_m78_wave6c_frontier_audit_and_zaeh_clpf_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md`；脚本 `research_hub/explorations/scripts/wave6c_{zaeh_real,clpf_floor,summary_preview}.py`（纯标准库）；
> 输出 `research_hub/experiments/wave6c/`（ZAEH 146 KB `.out`、CLPF `.out`、汇总表、2 张预览 PNG、`audit/` 审计产物）；
> Lean 工程 `research_hub/lean_tools/clpf_floor/`（零 Mathlib）。
> 审计对象（独立工作区 shallow clone，未触碰受保护本地仓）：`goldbach-frontier@5d25f215`、`goldbach-wide-signed-unconditional@02495b62`、`goldbach-1-plus-1.74695@3ad33a5`；Zenodo 24660098。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **6C-E1** | `2batsloverandomartifactromps-dotcom/goldbach-frontier`（自述无假设例外集指数 **29/225**、两素数 + **4** 个 2 的幂）作为已验证结果 | **外壳干净但数学未验证**。L1 ✅（`sumFailures`/`classicalFailures` 是教科书定义；29/225 在 Challenge/DoubleSieve6Compact225/Unconditional/ClassicalForm225 逐字一致；教科书形式经已证 `classical_bound_of_dyadic_bound` 导出；K=4 定理体是 `linnik_four_powers_grh LFunction_eq_zero_re`）。L3 部分 ✅：6,376 个 `.lean` 与 `Goldbach.Unconditional` **5,220 模块 / 711,393 行依赖锥**内 0 个 `sorry`/`axiom`/`native_decide`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`skipKernelTC`/`partial`/`sorryAx`（29 个 `admit` 全是标识符 `Layout.admit`）；vendored `Statements.lean`/`Main.lean` 与上游 `riemann-hypothesis@40e56bab` git blob **字节一致**；481 个 release-lib 模块 sha256 481/481；两份 level-3 证书（6183/50000、64209/500000）**从零独立重算成功**（`Q=10²⁶` correlated net 6.69724397893729e-05 / 2.9978268394851063e-06）。**L2 未执行**（最小闭包 677 模块含全部 481 个 GRH 模块 + Mathlib `0df444a`；全量 6,675 模块；`lean/heavy` 每证书需 29 GB）；L4 未执行。**问题**：README 自相矛盾（"rebuilt in full … 0 failures" vs "full rebuild … pending"）；CI 只做 Markdown link-check；29/225 的论证（大谱 + 带标记除数筛 + 有限 LP 证书）**无可读证明、未经评审**，指数远低于 GRH 下经典 1/2；level-3 证书不是 Lean 形式化 | 🟠 源码级（L3） | 专用构建机做 L2（Mathlib `0df444a` + 6,675 模块）+ 等人类可读论证；在此之前**不得作为事实引用** |
| **6C-E2** | Su–ChatGPT `(1+a)` 系列（`bill137sxj/goldbach-1-plus-1.74695`：1+1.73789 / 1.74695 / 1.73808 / 1.738173）作为奇偶可行结果 | Lean 侧干净（6 个 `.lean` 在 4.36.0 全部编译，仅标准三公理；L2 ✅），但主定理 `target_74695_of_sieve_bounds` 只是**计数蕴含**：Li 下界 `#Chen ≥ 1.972790·scale` 与 Chan 上界 `#Bad ≤ 1.972786·scale` 作为**假设**，Lean 只证「下界 > 上界 ⟹ 存在 `N=p+rq`」。`parity_auditor.py` 预算模式（`li_liu_t3`，Selberg 地板 2）：`σ₂* = Φ/cost` 分别为 8.569e-05 / 3.557e-05 / 2.099e-05 / 1.432e-05，**距地板 2 差 23,339× / 56,224× / 95,304× / 139,664×，全部 NO-GO**；固定预算的临界指数 `a* = 1.7499990 / 1.7499999 / 1.7499997 / 1.7499998`（Chen 基线 `a=7/4=1.75`），四个目标全部**低于** `a*`。论文里的「归一化 liminf > 4.69e-6 / 3.17e-6」是**相对余量**，换算成分布水平要乘 `cost`（0.22–0.057），差 4–5 个数量级 | 🔴 精确有理 | 只能靠**新的筛输入**（分布水平 > 2 或破奇偶），相对余量再大也无效 |
| **6C-E3** | 「宽弧带符号下界可无条件成立」（`goldbach-wide-signed-unconditional` 的原题） | 仓库是**诚实的阶段归档**（自述未证明、快照不能独立构建；0 禁用构造；`GRH ⟹ 下界` 链逐行核对无误；与本地 `goldbach-work` 定义只读比对一致）。无条件部分只控制带 `1−η ≤ Re ρ ≤ 1−d(Y)` 的能量（`strip_total` = `O(Y/(1+log Y)²²)`），**不是**「带内无零点」。**新障碍（条件性 Siegel 型）**：`n=2p³`、`p≡3 (mod 4)`、`χ_p=(·/p)`，若沿该列有实零点 `β_p` 且 `(1−β_p)log p → c<∞`，则单个自配对项 `Re D_p/n = −p/(p−1)·n^{2β_p−2}B(β_p,β_p)+o(1) → −e^{−6c}`（手算复核），有理模型补不回（`q=p` 行系数 `1/(p−1)`，平方自由分母 `1/φ(q)²` 总和收敛）⟹ 需要 `liminf Re R_p/(2p³) ≥ e^{−6c}`，现有成果既未证也未否证。排除的充分条件「`∀A>0 ∃P(A)`，`p ≥ P(A)` 的每个实零点 `(1−β)log p > A`」；外部 `23/24` 无零定理不覆盖 `(7/8, 23/24]` | 🟢 手算复核 + 源码级 | 与 6B-E5 的 `FrontierNoSiegelZero` 同族：任何「无条件宽弧带符号下界」路线必须先给补偿下界或排除该零点列；可作我方 Track A 的**障碍库条目** |
| **6C-E4** | **Wave 5C 基线「和坐标去趋势方差/均值 GUE-CROSS 0.26 / SAME 0.55 / POIS 1.17」**（`WAVE5C_…md` §3、§4 T1、§14 5C-E2） | **无法复现**：`wave5c_zero_pair_gue.py` 表 G4 **不去趋势**、单样本，重跑得 CROSS 1.747 / SAME 2.186 / POIS 3.567（U₀=100；换随机流 1.837 / 2.069 / 2.414），全部 > 1（被和坐标密度剖面增长主导）；`wave5c_gue_heights.py` 无任何可加能量代码。本轮用真正的二次去趋势 + 密度剖面一致基线重测（24 个真实零点对）：GUE-CROSS ≈ 0.39–0.62、GUE-SAME ≈ 0.77–1.25、POIS ≈ 0.92–1.03（高度坐标）。**定性结论仍成立**（GUE-CROSS 在和坐标次 Poisson），数值以本轮为准 | 🟢 可复算 | 报告三处数字以 `WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md` §7.4 为准 |
| **6C-E5** | **ZAEH 作为 1+1 的通道（真实零点实测）** | 首次在真实零点上实测（ζ + 34 个本原 L 函数，24 对）：**无算术异常峰**。细尺度近重合能量 `R(δ)`（δ=1→0.005，8 档）真实 ≈ GUE-CROSS ≈ POIS，真实/GUE-C 0.951–1.038；22 个 CROSS 对最小和坐标间距 4.06e-8–2.93e-6，每对 `#间距<1e-6` 为 0–4，**无 `<1e-8` 间距**（LI 无违例迹象）；460 个窗口格的最大标准化残差 S1s 0.245–3.58、S1h 0.583–3.92，**无 5σ 孤立峰**。高度坐标 `V_det` 真实/GUE-CROSS 均值 **1.76**（CROSS，范围 1.48–2.22），真实 ≈ GUE-SAME/Poisson；bulk（γ≥100）后降到 1.06 ⟹ 超出来自低零点非渐近结构。结合命题 5C.4（均方恒等式与零点统计无关）：**ZAEH 既不提供相消，也无异常** | 🟢 可复算 | 保留为判据语言（区分差坐标 PCC 与和坐标 ZAEH）；不作结论通道 |
| **6C-E6** | 共轭特征「零点集相同」的假设 | 错误：`L(s,χ̄)` 的零点高度是 `L(s,χ)` 零点高度的**相反数**，正高度零点集互相独立（实测 `max|Δγ|` = 2.051 / 2.689 / 1.358，χ₅_k1 vs k3、χ₇_k1 vs k5、χ₁₁_k1 vs k9）。Wave 5C 中按「共轭 = 同零点集」做的标签/配对须按 CROSS 处理 | 🟢 可复算 | 共轭对按 CROSS；SAME 只用于同一 L 函数自配对 |
| **6C-E7** | 跨平台可移植性（复核者第一眼看到「失败」） | `goldbach-frontier` 无 `.gitattributes`：Windows `core.autocrlf=true` 检出后 (a) `MANIFEST.sha256` 变 CRLF → `fetch_original_library.sh` 的 `while read -r sum path` 把 `\r` 带进 URL → `curl: URL rejected: Malformed input to a URL function`；(b) `certificates/last66c.json` 工作区 sha256 `798b8c12…` ≠ blob `0c5722fd…`（= `*-audit.json` 记录的 `score_sha256`）→ `cert_audit.py --verify` 断言失败。**两者在 LF blob 上都通过**（exit 0）。另 6 个 release-lib 模块路径含非 ASCII（`AutomorphicForms₂/`） | ⚫ 可复算 | 复核一律用 `git show HEAD:<path>` 取 blob；抓取脚本去 CR + URL 编码 |
| **6C-N1**（正面） | **CLPF 有限 Bohr 地板的零 Mathlib Lean 形式化** | `(ℤ/2)^d` Walsh 模型，纯整数：`sum_chi_mul_eq/ne`（正交性）、`parseval`（`NodupMask → Σ_t D(t)² = 2^d Σc²`）、`sup_floor`（`∃t, Σc² ≤ D(t)²`）、`density_floor`（`#{2D²≥S}·(2L²−S+1) ≥ 2^d(S+1)`）、`dup_cancel`（频率重复时地板可消失 = 必要性）、`no_small`（系数不全为零 ⟹ `∃t, 1≤|D(t)|`）。`lake build` 9 jobs 成功；公理 ⊆ `[propext, Classical.choice, Quot.sound]`；无 `sorry`/`axiom`/`native_decide` | ⚫ 内核 | 直接可用于任何「锐系数 = N^{σ₀}·概周期 + o」型 No-Go 的有限核心 |
| **6C-N2**（正面） | **CLPF 精确有理/符号框架 + 真实零点显式窗口界** | ℚ[x]/Φ_Q 中精确验证 `(1/Q)Σ_n|D(ζⁿ)|² = ½ΣA_u²`（Q=5,8,12,16 全 OK）；显式 N 序列 `N_m=⌊e^{t₀+mQ}⌋` 使 `D(log N_m)→D(t₀)`（m=5 时误差 0）；反例（同频 `±1`）均方 = 0。真实零点 ζ×χ₃ 前 40 对：`S=7.038150e-03`、`C=6.284900e-02`、**`L₀=2C/S=17.8595`** ⟹ `sup|D| ≥ √(S/2)=0.059322`，`N ≥ e^{L₀}=5.705×10⁷`；数值均方/S 从 1.0520（L₀）收敛到 0.9976（64L₀）；N 方向 `max|D(log N)|/√S = 3.9187 ≥ 1` | ⚫ 精确 | 显式常数可直接引用；`o(N)` 需要 Bohr 系数按频率聚合后精确为零 |

**Wave 6C 一句话总结**：三个新仓没有一个能改变路线图——frontier 是「外壳完整、数学未验证」的高价值待复核目标（29/225 与 K=4 都归结到 vendored GRH + 未评审的新论证），wide-signed 贡献了一条条件性 Siegel 型障碍，Su–ChatGPT 的 Lean 干净但被奇偶预算否决（差 4–5 个数量级）；原创侧 CLPF 地板升级为 Lean 定理 + 精确有理定理（带显式常数），ZAEH 首次真实零点实测无异常并更正了 Wave 5C 的三个基线数字。

## 17. Wave 7A 新增（2026-11-30 · `job_m78_wave7a_kloosterman_fractions_and_siegel_audit_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE7A_KLOOSTERMAN_FRACTIONS_AND_SIEGEL_AUDIT.md`；脚本 `research_hub/explorations/scripts/wave7a_{kloosterman_b13,b13_kernel_blocks}.py`（纯标准库）；
> 新工具 `research_hub/tools/kloosterman_fraction_budget.py`；输出 `research_hub/experiments/wave7a_*.out`、`wave7a_audit/`（审计原始报告与产物）；
> 预览 `out/previews/wave7a_kloosterman_b13.svg`。审计对象（只读）：`goldbach-work@6a54a836` 的 `Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行）+ 上游 `openai/math@3344da59`、`jmreilly1113/siegel-zeros-audit@24bcdd89`。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **7A-E1** | 2026 Kloosterman 分数文献群（Pascadi 2611.34917 / DRZ 2601.00292 / Wright 2604.25177, 2608.27732）切开 B13 远乘积硬核 | **指标障碍，不是模数障碍**：B13 相位 `e(k·n·ḡ/h)` 的指标是 `k·n`（移动留数 = 哥德巴赫数 `n` 本身）；四篇论文的节省全部按 `|ϑ|A/(MN)`（BC/Wright）、`|ϑ|A²`（Pascadi Thm 4.7）、`A ≤ X^{1/10}`（DRZ）衰减。指标预算 `|ϑ|A ≲ MN` 恰被承载全部平凡质量的顶块 `κ₀ = λ+μ−1` 饱和；2026 界只覆盖 `κ < κ₀/3`，对 `κ ≥ κ₀` **全部劣于平凡界**（`(0.6,0.5)`：`κ=0.4` 时 BC `n^{1.1875}` vs 平凡 `n^{1.1}`）。4,151 远区格（3,066 硬核格）扫描：任何单条 2026 定理独当一面 **0 格**；混合（逐块取最优 + 仓内 Weil 行界 + DFI 1997）= **1,085 格，恰好是 S2 区 `2λ+3μ < 1361/512`，硬核打开 0 格**。缺口公式 `gap = (67/12)(λ−λ_S2(μ)) + 14893/6144 − (17/4)μ`，缺口内最优已证指数 `1.0000`（贴 S2 边）→ `1.1176`（远角），中位 `1.0554` | ⚫ 精确（4,151 格有理扫描 + 10 条界的自检） | 需要**指标稳健**的双线性 Kloosterman 分数界（`|a| ≍ MN` 仍有 `n^{λ+μ−1}` 节省，文献空白）；等价于 Titchmarsh 型 Kloosterman 和的幂节省（Drappeau：蕴含无 Siegel 零点）或薄带模双曲线（Shparlinski） |
| **7A-E2** | 把 Wave 6B 的"平方自由模数无大平方能级"结论迁移到 Kloosterman 分数界 | **不成立**：Kloosterman 分数界不需要平方能级，模数变量取遍整数；DRZ 2601.00292 §3.3 明确把平方自由支撑称为最容易的情形（pairwise unitary support 随机化归约）。B13 的 `h = bq` 平方自由对四篇论文**无碍** | ⚫ 文献核对 | — |
| **7A-E3** | Wright I 的"分母固定因子 `R`"（`R = q ≤ n^{1/16}`）改善 B13 | `R^{1/4}` 是纯损失：最优 `t → 0`（退化为 BC），且 `(1+|ϑ|A/(MN))^{1/4}` 指标项照旧 | ⚫ 精确 | — |
| **7A-E4** | Wright II 的次二进区间节省 `X^{−2η/5}` 用于 B13 | 被 `n^{η/2}` 的分块代价抵消（最优 `η = 0`） | ⚫ 精确 | — |
| **7A-E5** | 2026 固定剩余类卷积分布水平（`Q ≤ x^{207/389}N^{−468/389}`、`x^{1/2+1/66}`、近平衡 `δ<1/68`）推进 1+1 奇偶预算 | `parity_auditor.py --case huang_li_ehmu`："`Phi0 ≤ 0`：**没有任何 P2 项分布水平能救**"；`huang_li_ehmu_switching`：临界分布水平 `θ'* = 9/10`（扫描上界）≫ `207/389 = 0.5321`；且 Track A 平衡 Type-II 带 `N ∈ [x^{1/3}, x^{1/2}]` 只在顶端 `[x^{1/2−1/68}, x^{1/2}]` 被覆盖（其余只在 `N ≤ x^{0.006}` / `x^{7/90}`） | ⚫ 工具实跑 | 奇偶墙不是分布水平问题；Kloosterman 分数技术是**小剩余类技术** |
| **7A-E6** | `Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行）作为"已证的无 Siegel 零点" | 四级阶梯：**① PASS**（逐字 = 经典命题 `∃c>0, ∀q≥1, ∀χ²=1, 1−c/log(q+2)<β<1 → L(β,χ)≠0`；`DirichletCharacter.LFunction` 是 Hurwitz-ζ **解析延拓**而非级数——源码 + 编译 olean 双向核对；全体 `q ≥ 1`、含主特征/非本原；无 `class`/`structure`、无假设型 `variable`、常数存在性非空真）· **② PASS**（树外编译 exit 0 / 186.5 s，仅 7 条弃用警告无 sorry；`#print axioms` 主定理 + 13 条中间定理全为 `[propext, Classical.choice, Quot.sound]`）· **③ 部分**（命题等价逐字核对：上游挑战存根、预印本摘要、`gaps.json:12218`、在线 `verified-imports.json` 哈希；**未**对本适配版跑独立 comparator）· **④ 未执行**（多内核；上游自述 `openai/math@adc7f12` 重路由证明经 nanoda 双内核，本仓适配版未测）。禁词 12 类 **0 命中**；唯一导入 `Mathlib`。**唯一非经典步骤** = 双二次域插值行列式（`:8189`）+ `Lemma3.interpolation`（`:7720`），来自 OpenAI 2026-10 手稿 *Uniform exclusion of Landau–Siegel zeros*；Banks 2610.15483 / Kerr 2610.21099 / Green Hexagon 2610.00311v2 重写均**未评审**；上游 README："It is not a proof of the theorem, and none of the works above, this one included, has been refereed"；审计 issue grwtsk/openai-math#40："No human number theorist has reviewed this yet."。**注册表分裂**：仓内 `gaps.json:12214-12234` `"role":"target","challenge_only":true`（"Classic open frontier"）vs 在线索引列同 SHA-256 为受信。审计限制：Mathlib 从源码重类型检查**失败**（路径问题），doctored-olean 风险未排除 | ⚫ 源码级 + 内核 | 登记为"**条件于 OpenAI 2026-10 未评审手稿的机器验证版本**"，不作为无条件定理采信；下游 `FixedModulusZeroClassSquare`（40,784 行）+ 11 个传递依赖（合计 12 个 / 70,832 行）+ `ChenCoprimeShiftProducts`（37,621 行，`:4` 导入、`:1010` 使用）同样条件于它 |
| **7A-N1**（正面） | **Kloosterman 分数预算计算器** `tools/kloosterman_fraction_budget.py` | 10 条界（DFI 1997、BC 2018、DRZ Thm 1.1/3.2、Wright I/II、Pascadi Thm 3.10/4.7/4.7θ-free、DFI 猜想）的精确有理指数函数 + CLI（`--M --N --A --theta`、`--scan-theta`、`--selftest`）；复现论文全部标题节省（1/48、1/20、1/16、1/12、`N^{1/12}A^{1/3}`）；与实验脚本 525 参数点 × 10 条界交叉核对 **5,250/5,250 一致** | ⚫ | 任何 Kloosterman 分数和先算 `|ϑ|A/MN`：`≳ 1` 即判定 2026 文献群不可用 |
| **7A-N2**（正面） | 硬核频率缺口公式与"指标饱和"判据 | `gap = (67/12)(λ−λ_S2(μ)) + 14893/6144 − (17/4)μ`；顶块 `κ₀ = λ+μ−1` 恰使 `|ϑ|A = MN` | ⚫ | 先做 S2 边界附近（缺口宽度 ∝ 离边界的距离） |
| **7A-N3**（正面） | `FrontierNoSiegelZero` 的树外编译 + 公理核验脚本 | `work/audit/compile.ps1`、`axiomcheck.ps1`、`scan.py`、`deps.py`（已复制到 `experiments/wave7a_audit/`） | ⚫ | 后续审计其他大模块可直接复用 |

**Wave 7A 一句话总结**：2026 Kloosterman 分数文献群**不开 B13 硬核**——障碍是"指标 = 哥德巴赫数"而非平方自由模数，顶块把指标预算 `MN` 恰好饱和，混合方案精确复现 S2 区；`FrontierNoSiegelZero` 在 Lean 内核层面**完全干净**（标准三公理、0 禁词、树外编译通过）且命题**未被弱化**，但其唯一非经典步骤是 OpenAI 2026-10 未评审手稿的插值行列式论证，故**只能登记为条件性结果**；两条线经 Drappeau 的 "Titchmarsh 幂节省 ⟹ 无 Siegel 零点" 相连。

## 18. Wave 7B 新增（2026-11-30 · `job_m78_wave7b_linnik6_and_frontier_29_225_dissect_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE7B_LINNIK6_AND_FRONTIER_29_225.md`；脚本 `research_hub/explorations/scripts/wave7b_{k6_finite_cert,k6_budget,oai_provenance,closure_scan}.py`（纯标准库）；
> 输出 `research_hub/experiments/wave7b/`；预览 `out/previews/wave7b_scorecard.png`。
> 审计对象（只读）：`CGandGameEngineLearner/goldbach-proofs@47a698f0be`（独立临时目录 shallow clone，未触碰受保护仓 `D:/hajimi/goldbach-work`）、`arXiv:2610.15784v1`、`openai/math@3344da59`（EgyptianFractions 29 文件）、Wave 6C 留存的 `goldbach-frontier@5d25f215`。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **7B-E1** | 把 `goldbach-proofs@47a698f` 的 `Conjectures.Goldbach.LinnikSixUnconditional`（K=6）当作「Li–Liu arXiv:2610.15784 论文的逐字形式化」引用 | **不是逐字形式化，但命题保真且闭包无条件**。① 命题 = 论文定理 1.1「In particular」`r''₆(N) ≥ (1/1000)NL⁶ > 0` 的弱化推论（`∃N₀ ∀N≥N₀ 偶 ∃p q 素, N = p+q+Σ_{i<6}2^{a_i+1}`，无 `N₁<p≤N`、无 `ν_i≤L`、无权）——方向正确、无偷换；② 闭包 **16 模块 / 232,073 行，12 类禁用构造 0 命中**，外部依赖**只有 Mathlib**；`GRH` 只作为 `DeepThreeQuartersExceptionalZeroCriterion` 内两条**未被闭包其它模块引用**的定理的假设出现（`:809/:841`），`FrontierNoSiegelZero` **不在闭包**；③ 但 Lean 的符号多项式是 `cubic z = 1.5621z³ − 0.3878z² − 0.1355z − 0.0388·conj z`（**多一个共轭项** = 带符号 `r_{1,1}`，并减去 `(47/200)‖z‖²` 对角项），论文 §6 只用两参数 `Q(z)=z²−az−b`（`a=1/4,b=1/16`）；常数也放宽（论文 `C₀R₀<1.279` → Lean `B11 ≤ 5147/4000 = 1.28675`）。⟹ 正确表述是「**与 Li–Liu 同架构、符号函数更一般、有限证书重新优化常数的独立形式化**」 | ⚫ 源码级 + 数值级 + **L2 内核**（本机完整构建 44 分 37 秒 / 0 error / 0 sorry / 仅标准三公理） | 引用时按「命题保真 + 架构同源 + 变体优化」表述；不要写「复现论文」 |
| **7B-E2** | 「K=6 的有限证书可能有参数错误」 | **独立重算全部通过**（`wave7b_k6_finite_cert.py`，从定义重算，不读 Lean 证明体）：C1 论文 Table 3 `A_ii(q)`（q=3,5,7,15,31）误差 ≤ 5.6e-17；C2 `v^TA_*v = 0.019501103791223724` vs 论文 `54590609909/2799360000000`（< 1/50）；C3 `Σ_{q∈K} modulusBinaryGram = 0.265661293026954959 ≥ 0.265661292999`（K = 77 个模数，最大 771）；C4 `Σ_{K\D} modulusCubicGram = 0.002407966173161597 ≤ 0.002407966216`；C5 `A(0)=1`、`A(−k)=conj A(k)`（1.6e-16）；C6 `Σ_{k≠0}|A_k| = 0.868583663824973 ≤ 1`（余量 0.131）；C7 `min_{s∈ZMod 3255} testSignalEnergy = 2.022699074760004 ≥ 2.022698228438`（余量 8.46e-7，常数 0.017248 = 真值 0.0172471538 的上取整）。收尾预算 `normalized_gap_tight` 精确有理最大化后最坏右端 `−20881443/125000000000 = −0.000167051544` ⟹ `test−energy ≥ 0.000167051544 > 1/10000`（余量 6.7e-5） | ⚫ 可复算 | 有限层可直接引用；证明体（232k 行）仍需人工/第二内核 |
| **7B-E3** | 「`openai/math` 改编段可能夹带公理或改写陈述」 | **不成立**（`wave7b_oai_provenance.py`）：`UnconditionalMinorFiveSixths.lean` 的 29 个 `-- Upstream module OAI.NumberTheory.EgyptianFractions.*` 段中 **10 段逐行完全一致**；去文档串/注释/import 后上游 3,592 行 → 本仓 2,703 行，**本仓中在上游找不到逐字对应的代码行 = 0 / 2,703（0.00%）**；差异是纯声明级子集选择 + 少量文档措辞/标识符改名。关键定理 `vonMangoldt_sum_bound` 逐字一致；本仓只新增 `frontierSourceFiveSixths`（`S(α) ≪ n^{5/6+ε}`，主弧 `Q=n^{1/3}`、`H=256·Q·(log₂(n+2))²`）与 `mangoldt_pointwise_bridge`（`ψ−θ ≤ 2√n log n`）。**注意**：这与 Wave 7A 审计的 `FrontierNoSiegelZero` 所用 `openai/math` 子树**不同**（EgyptianFractions / Problem 337，不涉及零点） | ⚫ 逐行溯源 | 可作为「第三方改编应如何留痕」的正面样板 |
| **7B-E4** | 「`goldbach-frontier` 的 29/225 来自新的解析大值定理，所以指数可以继续压」 | **不成立**：解析侧只需要**定性**幂节省 `∃δ>0`（`Thin`，`DoubleSieve5Defs.lean:57`；`ds5_typeI2_circle_of_bounds` 给 `δ=r/2`，`r=min(a,σ,ρ,1)/2000`；`ds5_branch_of` 只要 `o(X|A|)`）。**指数完全由有限证书能承受的粗糙截断 `t` 决定**（`compact225.exponent := 29/225`；证书→指数的桥只有 `compact225_cutoff := by norm_num` + `simpa` 两行，`DoubleSieve6.lean:9-11`）。因此改进方向是**换见证/扩表**，不是加强解析；且 `Certificate.range` 锁死 `1/8 < t < 1/7`（`DoubleSieve6Defs.lean:226`） | ⚫ 源码级（陈述级） | 复现 29/225 思路时，先做「指数向量单纯形上的有限表」再谈解析 |
| **7B-E5** | 「level-3 谱证书（`6183/50000 ≈ 0.12366`、`64209/500000 = 0.128418`）已被 Lean 形式化」 | **不成立**：两个指数在 `lean/**/*.lean` 中**无任何陈述**（词边界 grep 只命中无关分数）✅；且 `0.12366 < 1/8 = 0.125` 落在 `Certificate.range` 的窗口**之外** ⟹ 现有 Lean 抬升不能原样复用于谱证书；DS5 层还把 `theta := 29/225` 写死（`DoubleSieve5Defs.lean:20`），换指数要重做 DS5 | ⚫ 源码级 | level-3 只能按「Python/JSON 证书 + 未评审文字」引用 |
| **7B-E6** | 「frontier 的『有限 LP 证书』给出 29/225 的最优性或对偶障碍」 | **不成立**：Lean 中 `Certificate w : Prop` 是对**一个**离线见证的原值核验（`DoubleSieve6Data225Certificate.lean:133` 闭项，无假设、无 `native_decide`），**没有 LP、没有对偶、没有最优性**；仓内 `ledger/LEDGER-FAILED-ROUTES.md:514-520`（F-EXP-022）把「精确 LP 对偶」标为 `BARRIER`，内容只是工作笔记 | 🟠 文档过度描述 | 引用时写「有限见证的核验」而非「LP 证书」 |
| **7B-E7** | 把 `goldbach-frontier` 仓当可直接构建/可读的对象复核 | **不可行**：`lean/vendor/release-lib/` 只有 `MANIFEST.sha256` + `ORIGIN.md`（**0 个 `.lean`**）✅，而 `vendor/bridge/GRHCharacterSum.lean:2-3` 与 DS5 的 `Twist/Local/Perron/Residue/Sides/Zeros` 导入 `Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.*` 等 **481 个不在仓内**的模块 ⟹ **29/225 论证的显式公式骨架整段在未抓取代码里**，且其命名空间与内容无关，审计者无法在本仓读到解析输入的陈述；Windows CRLF 下 `fetch_original_library.sh` 还会失败（6C-E7）；lake 默认目标 `GoldbachChallenge` 闭包 128 模块且**不含定理** | ⚫ 文件级 | 先抓 481 模块并核 sha256（6C 已做 481/481），再审内容 |
| **7B-E8** | 「K=6 依赖 `DeepThreeQuartersExceptionalZeroCriterion` 里的 GRH 条件定理」 | **不成立**：`regularizedL_zero_line`/`uniform_dirichlet_zero_slice`（`:809/:841`）的 `hGRH` 只在该模块内部被调用（`:858`），闭包内其它 15 个模块 0 引用；GRH 是**假设**不是公理 ⟹ 最终定理不依赖 GRH。例外零点走「例外零点使带扭奇异级数项有正地板」路线（`SharpSingularSeriesRatios.lean:4181-4228`：`2‖S(χ,1)‖+‖S(χ,χ)‖ ≤ (3/5)‖O‖`、`(29/80)‖O‖m − ‖err‖ ≤ Re(F+err)`、例外计数 `≤ N/(r/(r,6))`） | ⚫ 源码级 | 「无 Siegel 零点」不是必要前提；可把该地板模板并入 Track A 障碍库 |
| **7B-N1**（正面） | **反射 Cauchy–Schwarz 的精确有理记账**（`Task20c84…lean:13764-13810`） | `2(Σg)² ≤ K(Σg² + Σ g·g_rev)` + `reflected_weight_lower`（`max(signed,0) ≤ weight` ⟹ `2·mass²/K − energy ≤ Σ weight·weight_rev`）：把「带符号一阶矩 + 二阶矩」直接转成偶数 N 的 K 幂表示数 | ⚫ | Track A 切换筛可直接借用该记账格式 |
| **7B-N2**（正面） | **有限证书 = 对偶测试函数 + ℓ¹ 约束** | `ZMod M` 上取 `A(0)=1, Σ_{k≠0}|A_k| ≤ 1`，用 `testSignalEnergy A s ≥ 2 + Σ_D V(q) − ε`（∀s）把无限和的 Gram 估计压成有限 Fourier 测试（`M=3255`、`ord=60`、支撑 50 点） | ⚫ 可复算 | 可迁移到任何「有限模数表 + 尾部 Gram 界」的场景（如 B13 有限模数表） |
| **7B-N3**（正面） | **筛权 → 指数向量单纯形上的有限表 + 「逐点 ≤ 0 / 均值 > 0」矛盾引擎**（frontier） | `RoughType`/`Table.score`（`DoubleSieve6Defs.lean:138-191`）、均值 = 单纯形上密度 `∏u_i^{-1}` 的积分（`:193-201`）、交替双槽补偿 + 末端 peak（`DoubleSieve6Compare.lean:18-104`）、`ds6_no_subset_of`（`DoubleSieve6Closing.lean:24-52`）、体积相等 ⟹ 逐点覆盖（`cover_of_volume`） | ⚫ 源码级 | 任何「逐点证一个符号、平均证相反符号」的场合都能免费得到「无大子集」 |
| **7B-N4**（正面） | **`goldbach-frontier` 29/225 的完整可读数学骨架** | 八步链条 + 三大部件真身（大谱 = 大值 ∩ 弧高度；标记除数筛 = `markedPrimes/typeIMark/splitMark/scoreByDivisors`；证书 = `Certificate w` 原值核验）+ GRH 只在 `lFunction_ne_zero / zero_re_le_half / regularL_logDeriv_bound` 三处消费；全部带 `file:line` | ⚫ 逐行测绘（子代理 + 本轮复核） | 详见 `WAVE7B_LINNIK6_AND_FRONTIER_29_225.md` §3 与 `experiments/wave7b/frontier_notes/frontier_map.md` |

**Wave 7B 一句话总结**：`goldbach-proofs@47a698f` 的 K=6 是本库迄今审计到的质量最高的 Linnik–Goldbach 形式化——命题保真（= Li–Liu 定理 1.1 的弱化推论）、闭包 232k 行 0 禁用构造、不含任何 GRH/Siegel 假设、`openai/math` 改编段 2,703 行零偏差、有限证书 7 项独立重算全过、收尾预算精确有理余量 6.7×10⁻⁵、平台 Lean verdict ACCEPTED、**本机 L2 完整构建通过**；但它**不是论文的逐字复现**（符号多项式多一个共轭项 + 对角扣除，常数放宽），232k 行证明体本身已在**本机内核**通过（18,281 jobs / 0 error / 0 sorry / 44 分 37 秒 / 仅标准三公理），剩余风险只在数学内容是否被弱化；`goldbach-frontier` 的 29/225 第一次被逆向成可读数学——**杠杆是筛权符号（逐点 ≤ 0 / 均值 > 0），指数由有限证书的粗糙截断买单，解析侧只需 `∃δ>0`**，但 29/225 是写死的输入、`t` 被 `(1/8,1/7)` 锁死（排除 level-3 谱指数）、「LP 证书」无对偶、481 个 `release-lib` 模块不在仓内。

## 19. Wave 8A 新增（2026-11-30 · `job_m78_wave8a_siegel_interpolation_and_dividend_att_1` · MiniMax-M78 max）

> 配套文件：`WAVE8A_SIEGEL_INTERPOLATION_AND_DIVIDEND.md`；脚本 `research_hub/explorations/scripts/wave8a_siegel_verify.py`（纯标准库，900 行）；输出 `wave8a_siegel_verify.out`（40/40 PASS，54.3 s）与 `wave8a_siegel_verify_full.out`（47/47 PASS，220.5 s）。
> 审计对象（只读，未修改）：`D:/hajimi/goldbach-work/lean/Conjectures/Goldbach/FrontierNoSiegelZero.lean`（8,963 行，SHA-256 前缀 `bdc406db680a0d18`）。
> 本轮工作：把 Wave 7A 定位的"唯一非经典核心"（`:7720 Lemma3.interpolation` + `:8189` 双二次域插值行列式）逐行还原成人类可读证明，做 32 项红队审问 + 全网 9 条质疑对照 + 纯标准库数值抽检，并定量界定"无 Siegel 零点（NSZ）"的红利边界。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **8A-E1** | 「机器验证版 `FrontierNoSiegelZero` 的常数可直接用于下游显式结果」 | **不成立**。定理只断言 `∃c>0`（`:8957`），**无显式值**。按内部常数逐级推算：`K = 130200·2501 + C_ζ + 2 ≥ 325,630,202`（`:1000`+`:1198`）→ `C_b = (e/2)(K+1)+1`（`:3150`）→ `C = max(C_b, 2C_b+1) = e(K+1)+3 ≥ 8.85×10⁸`（`:3195`）→ `γ = 12(|C|+1) ≥ 1.06×10¹⁰`（`:8499`）。若把 (6.3) 的误差项压到 `≤1/64`，只能给 `δ ≥ (3/16−1/64)·3/(4γC) ≈ 1.37×10⁻²⁰`；Banks 人类版给 `3.0696×10⁻³`（本轮独立复算 `81/(5888e^{3/2})` 一致），**差 17 个数量级**。放大链是「圆盘展开常数 → e(K+1) → γ=12(C+1)」 | ⚫ 源码常数逐级复算（脚本 A/F 节） | 显式下游一律引用 Banks（arXiv:2610.15483）/ Lu–Zaman–Zhao（arXiv:2602.03626）常数；机器版的价值只在"定理被内核接受"这一事实 |
| **8A-E2** | 「承重链里唯一的非经典成分只有 `Lemma3.interpolation` + `:8189`」（Wave 7A 表述） | **需修正：还有两处非论文路线成分**。① 解析输入不是 Banks 用的经典全平面 Hadamard 乘积，而是**仓内自证的局部圆盘部分分式展开**（`:693 logDeriv_partial_fraction_unit` / `:862 …_disk`，Blaschke 分解 + Jensen + Borel–Carathéodory，常数 `130200·2501·log q`，文件头致谢 Anthropic, PBC）；② `WeightedTorusJets.Mertens`（`:2792-2993`）改编自 `PrimeNumberTheoremAnd/IEANTN/Mertens.lean@c39a751`。二者都是经典结论且被内核检查，但"非论文路线"的成分比 Wave 7A 记录的多两处 | ⚫ 源码 + 致谢段 | 引用时写「论文路线 + 仓内自证解析引理」；若要严格"逐字复现论文"，应把解析输入换成 Banks (2.1)–(2.2) |
| **8A-E3** | 「数值抽检可以压力测试 `S₁ ≥ MH^{2/3}U/(4·97²)`、`S₂ ≤ 192MH^{-1/3}U`」 | **不能**。两界的非平凡区间是 `N ≫ H ≫ 1`（矩形真正变"薄"需 `N⁴ > 181H`），在 N=2,3 的可算规模下右端比左端大若干数量级（N=2 实测右端为负）。N=3 可算实例里**非平凡的是 Frobenius 指数**（`E₇=26, E₁₁=31, E₁₃=21, E₁₇=9, E₁₉=7, E₂₃=3`），`p^{E_p}｜Δ`、`p^{4E_p}｜Nm Δ`、替换行恒等式 (5.4)、`det(R̃)=det(R)` 全部精确成立（`|Nm Δ|` 824–1741 位） | ⚫ 实跑（脚本 D/E 节） | 主元界的正确性由纯组合不等式（`card² ≤ 2QΣa+Q·card`，406,104 子集穷举）+ 矩形张成满秩证书 + §2.4(C) 逐步推导支撑 |
| **8A-E4** | 「本仓版本有两条独立证明路线（几何/Bezout + 解析/反序列）」 | **不成立**。本文件只有**解析/反序列**单路线（`:8422-8840`）；openai/math 的几何路线（`exists_absolute_real_zero_gap`，201 模块）不在本文件内。上游 issue grwtsk/openai-math#40 的"路线分离 / 双路线"卖点**不适用于本仓** | ⚫ 源码 | 如需多样性须另引入几何路线模块；当前只能声明"单路线 + 双内核（上游）/ 单内核（本仓）" |
| **8A-E5** | 「Tao 博客里的三处 cheat（D<0、排除 D=−1、辅助多项式不可约）意味着本仓版本也有隐藏假设」 | **不成立**。本仓：① 域构造对 d 的两种符号统一处理（`norm_of_sq_eq_real :5957` + `|d|≤q`）；② `d=−1` 不被排除，唯一排除是 `Q(√d)=Q(√2)`（即 `d=2, q=8`，且仅在 `q→∞` 尾段，`:8809`）；③ **全程无不可约性假设**——插值走论文 Lemma 3 路线，不走 resultant/Bezout 路线 | ⚫ 源码 | — |
| **8A-E6** | 「NSZ 会推进 1+1 / 触及奇偶墙」 | **不成立**。NSZ ⊊ GRH；Wave 4A 的 M1′ 对抗模型已证伪「GRH + Type-I/II ⟹ 单侧 `Z ≤ (1−ε)G`」（`Z*/G ∈ [2.97, 6.32]`）。本轮 `parity_auditor.py` 复跑：`huang_li_ehmu`（GRH, θ=1/2）`Phi0 = −0.525440`、`c* = 0.655331 < 1`、"没有任何 P2 项分布水平能救"；`selberg_floor` `c* = 0.618723`、Selberg 地板差 5.57 倍、完美 `σ₂=1` 仍差 2.79 倍。NSZ 不改变其中任何输入（只依赖筛权价格 `4/T` 与有限 `d`）。**副作用**：NSZ 关闭了"零点存在 ⟹ Deuring–Heilbronn 给出更强例外集界"这条分支（Bhowmik–Grimmelt §6；Matomäki–Merikoski IMRN 2023） | ⚫ 工具实跑 + 逻辑强度 | 1+1 仍需新的奇偶破缺机制（多项式法 / 自守移位卷积 / 函数域 Frobenius） |
| **8A-E7** | 「NSZ 给出 Titchmarsh 幂节省 / 打开 B13 硬核」 | **不成立**。Drappeau（PLMS 2017）的方向是「无条件幂节省 ⟹ 改进对 Siegel 零点的认识」，反向（无 Siegel 零点 ⟹ 幂节省）**仅 GRH 已知**（Blomer–Drappeau 2021："any better error term would immediately improve our knowledge on Siegel zeros. Assuming GRH, he obtained a power saving"）。B13 硬核的障碍是"指标 = 哥德巴赫数"（Wave 7A `|ϑ|A = MN` 饱和），与例外零点无关。**正面红利只有**：Drappeau–Fiorilli（arXiv:2003.02201）的一阶矩上界在 NSZ 下变成渐近 | ⚫ 文献 | B13 仍需 `|ϑ|A/MN` 远小于 1 的新界；Titchmarsh 幂节省仍需 GRH |
| **8A-N1**（正面） | **`Lemma3.interpolation` 是可复用的新工具** | 矩形插值 / 零点估计（Philippon–Fischler–Laurent 谱系）：**常数与线性映射 `A` 无关**（只要求核向量坐标 `ℚ`-线性无关），允许任意固定长宽比；陈述与论文 Lemma 3 / Banks Prop 3.4 逐字一致；数值测得次数界相对经验最小值松弛 5.5（N=2）/ 6.0（N=3）倍；计数步的 `(4N−3)⁴` 在 `P=[0,N−1]⁴` 时**取等**（界是精确的） | ⚫ 源码 + 数值（脚本 B 节） | 可直接迁移到任何"投影整数盒 + 矩形次数"的插值/零点估计场景 |
| **8A-N2**（正面） | **Frobenius 替换行的素数幂提取机制** | `det(R̃)=det(R)` 在 `𝒪_K` 上精确成立且**不需要替换矩阵 L 的整性**（域中比较 + `RingOfIntegers.coe_injective` 拉回，`:4422`）；`p>H` 保证权重严格下降；`χ(p)=−1 ⟹ Frobenius ∈ {σ,στ}` 是可用性的充要条件（`τ(θ)` 不在三个变量中，脚本 C 节数值确认）；N=3 精确算例 10 个实例七项标志全 1 | ⚫ 源码 + 数值 | 任何"插值行列式 + Frobenius"的算术 Bézout 型论证 |
| **8A-N3**（正面） | **NSZ 红利边界表（报告 §4.5）** | 有效 `L(1,χ) ≫ c/log q` 与负判别式类数 `h(D) ≫ c√|D|/(π log|D|)` 由无效/平凡变为**无条件有效**（质变）；哥德巴赫例外集**常数无效 → 有效**但指数不变（Pintz 0.72 → Zhao 7/10，限制在零点密度/劣弧）；显式 1+2 阈值 `exp(exp(32.7))` 早已无条件有效（BJS 2025 自带例外零点记账），NSZ 只改内部常数；B13/Titchmarsh/奇偶墙**零增益** | ⚫ 文献 + 工具 | 下游规划据此排序：先做"有效常数"类下游，勿指望 NSZ 推进 1+1 |

**Wave 8A 一句话总结**：`FrontierNoSiegelZero` 的承重链已被完整还原成人类可读证明（`:7720` → `:7973` → `:8068` → `:8164` → `:6723` → **`:8189`** → `:8595` → `:8628` → `:8715` → `:8791` → `:8912` → `:8957`），32 项红队审问与全网 9 条质疑**全部通过**——Lemma 3 与论文/Banks 逐字一致且数值满秩（16 个 d 的 N=2 证书 + 6 个 d 的 N=3 证书），双二次域行列式的 Frobenius 整除在 10 个 N=3 精确算例中**逐位成立**（`E₇=26 … E₁₁=31`，`|Nm Δ|` 达 1741 位）；真实问题只有三个：机器版**常数无显式值**（推算 `δ ≳ 1.4×10⁻²⁰`，比 Banks 差 17 个数量级）、解析输入是**仓内自证的圆盘展开**而非经典 Hadamard 乘积（连同 PNTAnd 的 Mertens 改编，使"非论文路线成分"比 Wave 7A 记录的多两处）、以及本仓是**单路线**（无上游的几何/Bezout 路线）；NSZ 的红利是"有效常数"级别的（类数/有效 `L(1,χ)` 质变、例外集常数有效、显式 1+2 常数级），**对 B13、Titchmarsh 与奇偶墙零增益**，因此**不推进 1+1**。

---

## 20. Wave 8B 新增（2026-11-30 · `job_2beebebf_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE8B_FRONTIER_TYPEI2_AND_K6_R2.md`；脚本 `workspaces/job_2beebebf/job_2beebebf_att_1/work/scripts/wave8b_cert_pointwise.py`（独立复核 compact225 证书逐点部分，输出 `work/out/cert_pointwise.out`）；子代理笔记 `work/notes/{prior_art_notes,k6_r2_audit,checker_6704_audit,release_lib_audit}.md`。
> 审计对象（全程只读）：`goldbach-frontier@5d25f215`（Wave 6C 克隆）、`leanprover-community/riemann-hypothesis@40e56bab`（`C:/temp/w8b_rh`）、`goldbach-proofs@47a698f`（`C:/temp/w7b_lean`）与 `f122e0d`/`cfea18f`（`C:/temp/w8b_gp`）。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **8B-E1** | 「K=6 的例外零点由 `SharpSingularSeriesRatios` 的带扭奇异级数地板吸收」（Wave 7B §2.8 R2 的猜测） | **不成立**。逐行追链后：K=6 的 `fixedZeroTerm`（=R）由 `DeepThreeQuarters:6283 fixed_dyadic_model` **无条件**控制（仅假设 `0<d≤1/8`），`Task20c84` 只消费 `Task683c:1127 mangoldt_masked_contour_energy_le` 一条零点修正定理；例外零点靠**二进稀疏**中性化（`Task683c:9061 eventually_noSmallNearZeros` ← `:8845 quadratic_level_le_eight_oddPart` + `:8766 eventually_polylog_no_near_zero`：Siegel 零点要求导子**奇部 > (log n)^B**）。`SharpSingularSeriesRatios` 的 `main_floor`/`exceptional_count`/`one_zero_floor`/`count_below_quarter` **全部未被使用**，只有 `mixed_decay`（`:3869`）在链上 | ⚫ 源码逐行（120 次工具调用） | R2 **关闭**；残余未读仅 `full_grid_bad_card_third`（二进稀疏核心）、`selected_count_capped`、`aiF.awr` |
| **8B-E2** | 「Wave 7B 点名的 `Task683c` 四条『带 R 一起估计』引理（`eventual_mixed_skirt_band`/`canonicalCorrection_eq_three`/`correction_energy_le_parts`/`mixedResidual_of_corrections`）在 K=6 链上」 | **不成立**：四条**均未被消费**；`deep_iff_exceptional_cancellation`（`:6507`）两个方向也**都未被使用**（唯一引用点 `:6599` 在未被消费的冻结命题内）；两条 `(hGRH : GRH)` 定理（`:809`/`:841`）是死代码 | ⚫ 源码逐行 | 审计 K=6 时按 **statement 追链**，不要按文件追 |
| **8B-E3** | 「frontier `release-lib/ORIGIN.md` 所述『截断显式公式 + 单位窗零点计数』来自 `ChebyshevPsiProgressionRelativeError`」 | **不准确**：该模块在 frontier 全树中 `psiAP_relative` **0 命中**，只用了同文件的初等正交引理 `orth` → `GRHCharacterSum.lean:2` 是**死 import**（它把闭包从 348 撑到 481）。真正的解析内容来自 `ExplicitFormulaDirichletZerosRightHalf:204 explicit_formula_right`、`ExplicitFormulaClosedStatement:12`、`FinsumMemLeOfSubset:43 count_zeros_window`、`ZeroCountHolds:7`、`SumIndicatorLeZsumR:82`，**全部无条件** | ⚫ 源码 + 闭包计算 | 引用 frontier 的解析输入时按实际闭包，不按 ORIGIN.md |
| **8B-E4** | 「`vendor/grh-compact` 与 `release-lib` 是相互独立的两个 GRH 来源」 | **不成立**：`grh-compact/NOTICE` 逐字「This product is a rewriting of Levent Alpöge's Lean proof … `src/Statements.lean` and the names and types of the five theorems in `src/Main.lean` are taken from that proof unchanged」。frontier 消费的 GRH 与 481 模块是**同一作者谱系**；「不使用该发展的 GRH 证明」只在「不使用被钉死的 `original` 快照」这个狭义上成立。`GRHCharacterSum.lean:5-7` 还把 `LFunction_eq_zero_re` 归错了地方（它在 `grh-compact/src/Main.lean`） | ⚫ 文档逐字 | 任何依赖 frontier GRH 的下游都应记为「条件于 Alpöge 谱系的未评审机器证明」 |
| **8B-E5** | 「goldbach-frontier 的 GRH 下 `|E(X)| ≪ X^{29/225+ε}` 是既有文献的延伸」 | **不成立**。先验检索：GRH 下例外集至今是 `X^{1/2}`（HL 1924；Goldston 1992 去 ε；Bhowmik–Grimmelt arXiv:2607.27282、Bhowmik–Halupczok arXiv:1809.06920 逐字确认），1/2 是所有已知条件公式的不动点（Pintz–Althöfer `g(1/2)=1/2`；Li–Liu 准 RH 只到 `N^{1/2}(log N)^{100}`）；`29/225` 在 arXiv 全文 / Zenodo / MO / GitHub / Lean Zulip **0 命中**；「signed sieve / two-slot sieve / marked primes」不是既有术语；**无任何已发表结果用带符号筛权把例外集压到 `X^{1/2}` 以下**（Friedlander–Iwaniec 明确靠「加一条额外公理」破奇偶） | ⚫ 文献（16 页取回核验） | **在 L2 构建 + 人工评审前不得作为事实引用**；审稿风险集中在 (i) `typeI2Grid` 对**任意**目标集 A 的一致幂节省（无先例）、(ii) 有限证书的可行性（ledger `F-EXP-022` 记 `BARRIER`） |
| **8B-E6** | 「#6704 的放宽不影响 tamper 防线」 | **部分不成立**：接受路径零削弱（Stage 2 `verify_proof.py:81-224` 未动），但 `deploy/jenkins/verify_proof.py:27-33` 把 `redeclares` **整类**移出 `TAMPER_KPROOF_REJECTIONS`，而该前缀同时覆盖 Lean 侧**未放宽**的两处（`CheckLemma.lean:1047`/`:1110` 钉死库/defs 根）→ 「用不同陈述遮蔽 Mathlib 名」从**首犯永久封禁**降为普通拒绝，探测成本归零。PR 自开自合（5.5 分钟，0 评审） | ⚫ 代码逐行 + 实测 | 拆成「同名同型（放行）」「同名异型（保留封禁）」两类；`sameTheorem` 用内核级 `Expr ==` + **丢弃重复者**是正确范式 |
| **8B-N1**（正面） | **高度和的精确 Ramanujan 对角恒等式** | `Σ_{q∈[D,2D)}Σ_{a<q}|Â_A(a/q+β)|² = Σ_{n,n'∈A} e((n−n')β)Σ_{q|(n−n'), q∈[D,2D)} q`；对角 `≤ 2D²|A|`，非对角三角不等式 `≤ 2D·τ(|n−n'|)|A|²`，乘核 `(R+D+DX|β|)^{-2}` 积分后给 `(4/X)(|A| + |A|²·maxDiv/R)`。**完全不需要 β 相消** | ⚫ 源码 + 我方复算 | 把「大值谱上的主弧主项 L²」压到 `X(1/R + 1/|A|)` 的最省工具，可直接迁移到我方任何「主项 + 弧高度」估计 |
| **8B-N2**（正面） | **模数提升 `h → q` 的四阶矩** | `Σ_{a∈(Z/q)ˣ}|project G_a|⁴ = (φ(q)/φ(h))·Σ_{u∈(Z/h)ˣ}|G_u|⁴`，代价 `h/φ(h) ≤ X^η`；配合初等短分数四阶矩 `qF⁴(1+2J/F)⁵(1+F⁴/q)U⁴X^ε`（**不用 Weil**，代价 `(1+F⁴/q)`，由 `h > X^{1/2−2r}` 吸收） | ⚫ 源码 + 我方复算 | 我方 B13 的 Kloosterman 分数四阶矩可照此从约化模数搬到原模数 |
| **8B-N3**（正面） | **谱测度 Cauchy–Schwarz** | `∫_S|T|² ≤ √(meas S)·(∫_S|T|⁴)^{1/2}`，`meas S ≤ 1/((λη)²|A|)` 来自 Parseval；配合「全弧四阶矩 ≤ 12C·X^{2+180r+ε}(1+short⁴/√X)」给 `X^{1+90r}/√|A|`。**对任意目标集 A 成立**（证明只用丰富性 `λη|A| ≤ |Â_A|`） | ⚫ 源码 + 我方复算 | 比固定谱论证更一般；可迁移到我方任何「大值集 ∩ 弧高度」谱 |
| **8B-N4**（正面） | **墙条件对平方自由 n 恒不触发** | `H·log p/log n = b` ⟺ `p^H = n^b`；n 平方自由、`p<n` ⟹ `p` 与 `n/p` 互素 ⟹ `b = 0`（矛盾）；群墙同理。⟹ `openType` 的墙排除对实际算术类型**恒成立** | ⚫ 我方证明 | 任何「按指数向量离散化的证书」只需在开胞腔上验证；墙只在连续积分零测集与盒化边界格上，用 `allowance` 支付 |
| **8B-N5**（正面） | **compact225 证书的独立逐点复核** | 从 `DoubleSieve6Data225Tables.lean` 解析网格（`3600/464/2032/566` + 四组 knots）与四张表（D1 34 项 / D2 38 / D3 13 / D4 30，尺度 `10⁷`），重实现 `Grid.bin/primeCell/Table.score/ResidualState/Chain.eval/corrected/tensorValue`：(T) 6,605 个开类型 `max state.left = 2.0 ≤ peak = 6` **PASS**；(S) 2,417 个非 (素,素) 型对 `tensor ≤ 0` **0 违例**；(S2) 109 个墙邻域型对 **0 违例**；`tensor(prime,prime) = 1.0`；220 个不同分向量（非退化）。`margin = 1.159750260866478055934649980771376626311×10⁻⁵`，`allowance = 10⁻¹²` | ⚫ 独立脚本 | 证书的**均值**部分未独立重算（需 `NetBounds` 的行列式体积 + Grundmann–Möller 求积）；审稿时应优先复核 `NetBounds.net_sound` 与 `Compact225Intervals` |

**Wave 8B 一句话总结**：frontier 的 29/225 链在源码层面**非循环、无隐藏公理、无约定陷阱**——承重解析输入 `typeI2Grid` 是「主弧主项（精确 Ramanujan 对角 + 弧高度）+ 低模 Parseval + 高模 Poisson/短分数四阶矩 + 谱测度 Cauchy–Schwarz」四块经典工具的组合，预算 `retainedBudget ≤ 7X^{1−r}` 我方逐项复算一致，GRH 只经素数特征和进入；481 个 `release-lib` 模块 **sha256 481/481**、并闭包**恰等于 manifest**（481 模块 / 82,948 行）、**0 禁用构造 / 0 公理**、frontier 消费的每条陈述**全部无条件**（`psiAP_relative` 是死 import）；证书是手写小表且逐点部分被我方独立复核通过。但先验检索同时确认：**GRH 下例外集 `X^{1/2}` 至今无人突破、`29/225` 在文献中 0 命中**，因此该断言仍只能定级为「数学上自洽的未评审断言」。同期 **K=6 的 R2 正式关闭**（无条件、无弱化，机制是二进稀疏而非奇异级数地板），**#6704 定级 MINOR WEAKENING**（接受路径零削弱，封禁路径过宽降级）。

## 21. Wave 8C 新增（2026-11-30 · `job_bef27ec9_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE8C_SIGNED_SIEVE_AND_INDEX_ROBUST_KLOOSTERMAN.md`；新工具 `research_hub/tools/signed_divisor_sieve_lab.py`（1,181 行纯标准库，`--selftest` 13/13）与 `research_hub/tools/kloosterman_fraction_budget.py`（扩展 +5 条虚拟界、`--b13`/`--b13-point`，`--selftest` 21/21）；驱动 `explorations/scripts/wave8c_kloosterman_b13.py`；输出 `experiments/wave8c_signed_sieve_lab.{out,json,svg}`、`wave8c_kloosterman_b13.{out,svg}`、`wave8c_signed_sieve_cert.lean`（Lean 4.36.0 内核 exit 0）与 `_negative.lean`（被内核以 `is false` 拒绝）。
> 先验检索：arXiv API 9 组查询 + MathOverflow + Tao 博客；`all:"signed divisor"` / `all:"signed divisor sums"` 均 0 条；`all:"Kloosterman" AND all:"Goldbach"` / `AND all:"shifted average"` / `all:"exceptional set" AND all:"Kloosterman"` 均 0 条。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **8C-E1** | 「对 Goldbach 移位 n 做平均可破 B13 的指标饱和 `\|ϑ\|A ≍ MN`」 | **不成立（严格大谱即可判定）**。频率 `ξ = k·ḡ/h` 分母 ≤ H、最小间距 ≥ H⁻² ⟹ `Σ_{n∈[X,2X]}|S|² ≪ (X+H²)Σ|c|²`，`t = max(1/2, μ)`，交叉块 `κ₀` 恰为 `n^{μ+1/2}`（μ ≤ 1/2 时恰为 `n¹`）。4,151 远区格 / 3,066 硬核格：**开 0 格**（硬核最好 1.0000、中位 1.0384、最差 1.0781）；均方目标（块 < 1/2）**0 格**；例外集指数 `2b−1 ∈ [1.0000, 1.1562]`（劣于平凡）。对角项 `n = n′` 贡献 `X·Σ|c|²`：**对 n 平均永远赢不过单点 ℓ² 界**；用 `μ(b), Λ(q)` 符号的非对角项就是指标 `(n−n′)k` 的同一个双线性 Kloosterman 分数问题 | ⚫ 精确有理账本 | 非对角符号估计（等价于原问题）或指标鲁棒 Titchmarsh 幂节省（8C-N2） |
| **8C-E2** | 「与 Type-I² 大谱估计耦合可解耦模数 `h = bq`」 | **不成立**。① 最强假设的"模数大谱" `Σ_{h≤H}|Σ_{m≤M}c_m e(a m̄/h)|² ≪ (H+M)H^εΣ|c|²`（文献中不存在）仍给交叉块 `n^{1/2+(μ+max(λ,μ))/2} > n`，**0 格**；② q-剥离：CRT 相位 `e(a·ḡ_b·B̄_q/b)` 通过 `B̄_q = b^{-1} mod q` 把 q 带进 `s_0(q) = (q·q̄_b − 1)/b`，**剥离后的 q-和本身是模 b、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和，指标原样保留**；对 q 取 Cauchy–Schwarz 代价 `n^{1/16}` 且指标/长度比在 κ₀ 变成 `n^{1/16} > 1`，**0 格**；③ 模 h 完备化 + Weil 要求 `h ≤ G^{1/2}`，而硬核内 `μ − 1/16 ≥ 0.4336 > 0.3327 ≥ λ/2`，**全域出界** | ⚫ 推导 + 精确有理账本 | 左步长权 `w_g = μ_{>U}*1` 的 Type-I 分布水平 `θ_I ≥ 0.6536`（反事实：开 1,812/3,066 = 59.1% 硬核格；185 格 `θ_I > 1` 无法表述） |
| **8C-E3** | 「带符号标记筛权可把 Ω=2 价格压到切换筛预算以下」 | **不成立**。平衡带 `p,q ∈ [√R,R]` 的 ℓ² 价格：GPY-1 `0.495 → 0.668`（R = 8 → 64，带符号 `+0.417 → +0.641`）、GPY-2 `0.765 → 0.906`、纯 Möbius `1.000`（带符号 **−1**）、Liouville `1.000`（带符号 −1）、无符号孪生 `1.61 → 1.37`；需要的 `σ₂* = 0.0246287`（K2；Wave 3 修正 0.0165）→ **差 27.1×–81.2×**。`parity_auditor.py` 实跑：价格 0.668 时余额 `−1555960471268437/10406087500000000 = −0.149524`（NO-GO）。双槽主项里素数–素数对只占 `12.9%`（R = 16），单槽素数份额 `22%–45% ≈ 1.3θ²`（θ = 1/2 时主项 3/4 是合数） | ⚫ 精确整数统计 + 审计仪 | 非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何），即 Tao 2014-07-09 奇偶障碍的逃逸条件 |
| **8C-E4** | 「纯 Möbius 标记给平衡半素数 −1，喂进 FSS 预算即 FEASIBLE」 | **截断陷阱**。`σ₂ = −1` 时 `parity_auditor` 余额 `+14873087609/62500000000 = +0.237969`（FEASIBLE），但模型只跟踪 Ω ≤ 2；同一标记给 Ω=3 的价格是 `−2`（`w(pqr) = −2`，`p<q<r ≤ R`，`pq > R`），(3,3) 对以 `+4` 进入（实测 (3,3) 占 `mean W` 的 `+10.5%`，(1,3) `−58.1%`）。负的 Ω=2 价格不可用 | ⚫ 审计仪实跑 + 类型分解 | 扩锥到 Ω ≥ 3 重新结算（Wave 2B/4B 的 Ω ≥ 2 障碍） |
| **8C-E5** | 「带符号筛权在例外集均方上突破 `X^{1/2}` 后即可压低无条件例外集指数」 | **只对"权"成立，对素数不成立**。带符号标记的余项均方低于非相干对角模型（`ρ₂`：GPY-1 `0.040–0.087`、GPY-2 `0.023–0.062` vs 无符号孪生 `17 → 305`），Chebyshev 给出权例外集 `≲ ρ₂R²/(A²X) = X^{2θ−1}`，在 θ = 1/2 越过 `X^{1/2}` 筛阶；但 ① 相对余项 `rms E/mean A` 在 R = 64 已与无符号孪生相等（7.15 vs 7.14）——符号买的是主项大小与 `ρ₂ < 1`，不是相对 L² 指数；② M1′ 逐点过冲 `2.355×`（GPY-1，R = 32）/ `160×`（无主项的 Möbius 标记）而均方侧仅 `~1/log n`（逐点/L² 比 `4.82 → 5.62` 随 n 增长，log n 预测 5.54）；③ 例外集 `X^{1/2}` 在 2026 文献里只在零点假设下可达（Li–Liu 2610.26756 quasi-RH `N^{1/2}log^{100}`），无条件仍是 Zhao `X^{7/10}` | ⚫ + 🟡 文献 | 圆法劣弧四次矩的新输入；或把 L² 权换成真正的素数检测器 |
| **8C-N1**（正面） | **双槽带符号标记除数筛实验台 + 精确拟多项式分解 + 第五套 Lean `decide` 证书原型** | 命题 8C.1：`W(n) = n·A(n) − E(n)`，`A(n) = Σ_{(d,e)|n} λ_dλ_e/[d,e]`，`E(n) = Σ λ_dλ_e·ρ_{d,e}(n)/[d,e]`（`ρ` 为格点余项，`A`、`E` 以 `lcm(1..R)` 为周期）。引擎整数缩放精确；证书（标记 `μ(d)`，R = 8，`n ≤ 48`）四条定理内核 exit 0（12.7 s），负向测试被拒 | ⚫ 内核 + 🧮 | 可复用的"带符号筛权"有限模型与证书语言 |
| **8C-N2**（正面） | **2026 例外集 / 零点侧先验登记** | ① **Pintz–Althöfer arXiv:2610.15559**：`E(X) ≪ X^{7/12+ε}`，条件"全体 Dirichlet L 有共同固定零点自由半平面 `Re s > θ₀ < 1`"（称由 OpenAI 数学发布的"一致 7/8 定理"提供；该前提**强于** NSZ 的 `1 − c/log q`，且依赖未评审声明）；`Re ρ ≤ θ` 时 `g(θ) = θ(5−4θ)/(2(2−θ))`。② **Li–Liu arXiv:2610.26756**：quasi-RH（Θ < 11/12）下 `E_±(N) ≪ N^{1/2}(log N)^{100}`。③ **Lü–Wang–Wu arXiv:2610.20242** 自述证明 Hardy–Littlewood–Chowla 猜想。④ 指标鲁棒 Titchmarsh 幂节省会打开全部 3,066 硬核格（硬核内 `b ≤ 0.9544`），但等价于 Siegel 零点级难题（Drappeau） | 🟡 预印本（未评审，不采信为定理） | 独立评审；与 `FrontierNoSiegelZero` 审计交叉核对 |

**Wave 8C 一句话总结**：两条突围路线（对 Goldbach 移位 n 平均、Type-I² 大谱解耦模数）在精确有理账本上**各开 0 格**——前者的障碍从"指标饱和"变成"模数饱和 `H² = n^{2μ}`"且对角项锁死 ℓ² 地板，后者被 CRT 相位把指标原样留在剥离后的 q-和里、且余因子 `b ≫ G^{1/2}` 使 Type-I 工具全域出界；可检验的新目标有两个：**指标鲁棒 Titchmarsh 幂节省**（开全部硬核格，但等价于 Siegel 零点级难题）与**左步长权的 Type-I 分布水平 `θ_I ≥ 0.6536`**（开 59.1% 硬核格，不依赖 Kloosterman 分数）。带符号标记筛权确实把双槽余项的均方压到非相干对角模型以下（`ρ₂ = 0.04–0.09`）并在均方意义下越过 `X^{1/2}` 筛阶，但 Ω=2 价格 Θ(1)（差 27×–81×）、主项 3/4 是合数、M1′ 逐点过冲——**L² 小只保证"权正"，不保证"素数在场"**。

## 22. Wave 9A 新增（2026-11-30 · `job_f889692e_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE9A_GLOBAL_PATROL_AND_FRESH_MERGES.md`；脚本 `workspaces/job_f889692e/job_f889692e_att_1/work/{closure_scan.py, dep_trace.py, import_usage.py, wave9a_chen_square_l1.py}`（纯标准库），输出 `work/closure_report.json`、`work/wave9a_chen_square_l1.out`（h1/h2/h3 各 300/300/200 项零失配）、`work/sweep/SWEEP_FINDINGS.md`。
> 审计对象（**全程只读**，受保护仓 `D:/hajimi/buchstab-switching` / `goldbach-work` / `our-proof-work` 一字节未动）：`goldbach-proofs@ffba363` 临时克隆 `C:/temp/w9a_gp`（`--depth=50 -c core.longpaths=true -c core.autocrlf=false`）、`buchstab-switching` 元数据克隆 `C:/temp/w9a_visio`（`--filter=blob:none --no-checkout`）+ GitHub REST API + Zenodo API。**本轮未跑任何 `lean` 命令**（无 L2）。

| # | 死路 / 伪证明特征 | 精确障碍（本轮新增结论） | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **9A-E1** | 「`Conjectures.Goldbach.ChenSquareTargets`（`7d4ae00`）是 100% 无条件定理（不含 `FrontierNoSiegelZero` 与 `GRH`）」 | **不成立——暗含「无 Siegel 零点」前提**。15 模块 / 176,865 行闭包含 `Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行，**sha256 `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1` = Wave 7A/8A 已审计的同一份文件**），在 `Taskbce67d4a088a33fc40a0cd0d.lean:17873` 被 `nonprincipal_log_region`（`:17869`）**真实消费**（`obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`），11 步链上溯到 Cut 第 4 子任务：`Taskbce6:37137 → block_saving:37008 → physical_block:36500 → physical_windows:34727 → prime_window:30573 → logprime_rows:28535 → small_conductor_prime_intervals:21649 → primitive_interval_family:21534 → nonprincipal_window_zeros:21322 → low_conductor_zero_mass:17915 → nonprincipal_log_region:17869`。`nonprincipal_log_region` 的陈述（「对**全体**非主特征**含二次特征**，`1 − c/logHeight q t < Re z` 内无零点」）**就是「无 Siegel 零点」的等价表述**。`GRH` **不在**假设里：14 处命中全是 `FrontierSkirtPolylogModuli.lean` 的 7 个 `section GoldbachGRH…` 段名。禁用构造 0 命中（0 `sorry`/`axiom`/`native_decide`/`unsafe`/`opaque`），`#print axioms` 源码内 0 次，平台 CI `formal Lean verdict` success（03:16:19Z） | ⚫ 闭包脚本 + 依赖追链（`work/dep_trace.py`）+ sha256 实算 | 与 6B-E5 / 8A-E1 合并叙述（同一份 `FrontierNoSiegelZero`）；引用 `ChenSquareTargets` 时必须写「条件于未评审的无 Siegel 零点」 |
| **9A-E2** | 「二次值域上的例外集幂节省 `#{t ≤ X : ¬good(6t²+4)} ≤ X^{1−δ}` 的稀疏多项式技法可迁移到 1+1 或中心例外集」 | **不成立（结构性否定）**。机理五层：① `chen_convolution_zero`（`Taskbce6:17991`）——未覆盖目标上**所有**陈素数加法卷积恒零（**模 6 残基类**开关）；② `BlockSaving`（`:36796`）——每个二进窗口造一组陈素数权 `ν`、权 `m`、小扰动 `u`（`FourierBound (N,2N] u N^{1−κ}`，`κ ≤ 1/4`）使 `N^{1−e} + pairValue T v (ν+m) ≤ pairValue T m m`；③ **`large_quadratic_convolutions`（`:18529`）**——二次值域四阶矩大筛 `H⁴|A|² ≤ C X^ε M² (Σu²)(Σv²)²`；④ `slice_power`（`:36823`）——逐窗口例外数 `≤ X^{1−k}`；⑤ `indices_of_blocks`（`:36952`）+ `grid_point`（`:36909`）+ `grid_size`（`:36931`）——`grid X = range(log₂(6X²+4)+1) ×ˢ range 44`，`|grid X| ≤ X^e` 的并集界。**幂节省完全来自目标集稀疏性**：`{6t²+4 : t ≤ X}` 在 `[1, 6X²+4]` 中密度 `≈ X^{-1}`；同样的四阶矩界对**全体偶数**等价于 1+1 本身；`log X` 个二进块的并集界对 `X` 个目标失效；模 6 残基类对**奇偶**障碍给不出任何开关（Wave 4A/4B 已证） | ⚫ 源码逐行 + 结构对比 | 仅可用于**稀疏多项式值域**上的例外集（例如「`n=p+2` 中 `p` 取自稀疏素数族」、中心例外集在多项式值域上的截面）；1+1 仍需奇偶破缺机制 |
| **9A-E3** | 「`ChenOppositeShifts`（`a5cc626`）对 `FrontierNoSiegelZero` 只是头文件带一句 import，非承重」 | **不成立——是承重依赖**。`:916 quadratic_gap_at_level` 内 `obtain ⟨c, hc, hgap⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`，把「无 Siegel 零点」转成「全体二次特征 `q ≤ P`、`β ≥ 1−κ/log P` 无零点」；`:1021 paper_real_zero_gap` 消费它；从主定理出发的**最短依赖链 14 步**全部 `file:line`：`35645 主定理 → 35511 rev_final_box → 35335 equation_eight_one_rev → 34905 rev_cramer_on_frozen_test → 34863 rev_presieve_to_cramer → 29170 original_variable_model → 25720 cubic_scale_model_error → 25631 primitive_model_approximation → 25511 twisted_model_windows → 21778 gallagher_primes → 20376 nonprincipal_gallagher_bound → 20351 nonprincipal_zero_mass → 1021 paper_real_zero_gap → 911 quadratic_gap_at_level`。**Siegel 零点假设经「Gallagher 素数区间 → 非主特征零点质量 → 实零点间隙」进入主筛法**。闭包 17 模块 / 158,002 行，禁用构造 0（`partial` 6 处命中全是定理名 `zeta_partial_lower` 等），CI success（01:51:44Z）。命题保真：例外集为「`n ≡ 0 (mod 6)`、`n ∈ [X,2X]` 不能写成 `p + q`（`p` 陈素数 `p+2 ∈ P₂`；`q` 素、`q ≥ 5`、`q−2 ∈ P₂`）」 | ⚫ 依赖追链 + 闭包脚本 | 同 9A-E1 |
| **9A-E4** | 「`dyadic_shell_bound`（二进壳缩减）能改善我方 Wave 7A/8C 的 B13 外弧/硬核工具链」 | **部分成立——可复用但只给对数级节省，开不了硬核格**。引理本身正确且极干净（`B22ExtendedExteriorReduction.lean:13-46`）：对可加壳 `shell a c = shell a b + shell b c` 与逐壳界 `‖shell a b‖ ≤ scale·(length/a + b²/a)`，沿 `a → 2a → 4a → …` 强归纳得 `‖shell lo hi‖ ≤ scale·(2·length/lo + 4·(2hi − lo))`——关键在 `hi ≤ 2a` 时 `hi²/a ≤ 2hi`，**二次项 `b²/a` 降为线性 `8·hi`**。但归约后总代价 `≍ (H/n)·E·hi`，对 B22（`H ≍ n^{1/3}L²`, `E ≤ nL⁵`, `hi ≤ n^{2/3}/L⁸`）给 `n·L^{-1}`，**只省一个对数**；Wave 8C 精确有理账本：硬核 3,066 格中「对 n 平均」开 0 格、「Type-I² 解耦模数」开 0 格，对数级节省**不改变任何格的符号**。能开格的是指标鲁棒 Titchmarsh 幂节省（开全部）与 Type-I 分布水平 `θ_I ≥ 0.6536`（开 59.1%） | ⚫ 666 行全读 + 常数我方复算 + Wave 8C 账本 | 作为**记账引理**并入 B13 工具链；**真正的正面价值是它带来的新自由度**——「分母截断可推到 `n/(H·L⁶) ≍ n^{2/3}/L⁸`」（Wave 7A 的 `q ≤ n^{1/16}` 是被别的约束钉死的，不是被弧记账钉死的） |
| **9A-E5** | 「`B22ExtendedExteriorReduction` 是新的解析结果」 | **不成立——它是纯归约引理，零新解析内容**。唯一被消费的外部定理是 `Conjectures.Cuts.Taskec8ca83430e2a9ce530c235f`（`:392`/`:503`），其陈述为「冻结壳 `(wide B \ wide Q)` 上的积分 `≤ e·n`」（`Q = ⌊n^{1/3}⌋`, `B = max(Q, ⌊n^{5/12}⌋)`）。新文件 666 行只做了三件事：① `dyadic_shell_bound` + `pairIntegral_diff_split` 把单端点壳界推广到整段 `D ∈ [B, M]`（`M = max(B, ⌊n/(H L⁶)⌋)`）；② `endpointRemoval_bound`（`:472-490`）用 AM-GM 能量配平（`scale = 2L⁶` 平衡 `removed_energy ≤ n/L⁷` 与 `combined_energy ≤ 4nL⁵`）把权 `w` 换成截断权 `v`（杀 `m ≤ n/L¹²`），代价 `2n/L`；③ `uniform_reduction`（`:494-522`）`e/3` 三分。**闭包 8 模块 / 44,475 行，禁用构造 0、`GRH` 0、`FrontierNoSiegelZero` 0、`Siegel` 0，外部依赖只有 Mathlib**；关键常数我方独立复算通过（`32·8192 + 16·4096 = 327,680`；指数 `1/3 − 5/12 = −1/12`；`(1/2)(2L⁶·n/L⁷ + (2L⁶)^{-1}·4nL⁵) = 2n/L`） | ⚫ 666 行全读 + 逐常数复算 + 闭包脚本 | 🟢 **本轮唯一完全干净的成果**；唯一未审计的是上游 `Taskec8c` 的 6,963 行解析内容 |
| **9A-E6** | 「Visio `main@bf1bf3f` 合并了 4 份独立 Windows 11 复现报告（PR #9 `Lucifer-St` / #10 `Qmhou` / #11 `NSWDMO` / #13 `CarinaNebula18131`）」（契约原文） | **不成立——只有 #13 合并**。GitHub API 实测：#13 `merged=true`（2026-11-30T03:16:48Z = 11:16:48 CST）；**#9 仍 `open` 草稿**（创建 00:37:31Z，`ce2f7538fd`，全量构建仍在从空缓存进行）；**#10 `closed, merged=false`**（00:59:06Z，`98181f8ef5`）；**#11 `closed, merged=false`**（01:51:32Z，`ea6997f5cf`）；**#12（jianchang167）`closed, merged=false`**（02:57:08Z，全量构建在可用内存降到约 1 GiB 时中断，不声称任何内核回放）。**四份全是部分复现**：无一完成 `lake build BuchstabSwitchingK2`（6,748 模块 / 425 MB；#13 在 20 核 / 63.6 GiB 机器上实测投影 **8–10 h**）。#13 的实测公理审计只覆盖**分层 16 条定理**（`[propext, Classical.choice, Quot.sound]`，无 `sorryAx`），`leanchecker -v` 只回放了 `Main`（130.9 s）与 `EastTrackClosure`（111.2 s）；**最终顶层定理的 `#print axioms` / `leanchecker` / `leanexport` 均未执行**。被验证断言是**条件性**的：Dirichlet GRH + 未形式化的 `External.SmallEvenPremise`（`4 ≤ N < 4×10¹⁸`，内核内只证到 `N < 200`）——报告自述「should not be paraphrased as an unconditional proof of Chen's theorem」 | ⚫ GitHub API + 报告逐字 | 引用社区复现一律按「部分复现」计；我方若做独立 L2 需按 Wave 4C 经验预留 ≥32 GB RAM / 64 GB 页面文件 / 8–10 h，并先解决 Windows `core.autocrlf` 校验和陷阱（#13 报告亦记录该问题） |
| **9A-E7** | 「Visio `v2.1.2-interim` 发布里的 PDF 就是含《Reproduction of the Contemporaneous Our Proof Certificate》小节的版本」 | **不成立（且方向相反）**。`93c4ab9`（01:44:56Z）把该小节加进 `paper/k2/main.tex`（+34 行，署名 `Claude` + `Co-Authored-By: Claude Opus 5.5`），三个 tag `v2.1-interim 4a1fa0c`（01:46:01Z）/ `v2.1.1-interim 53eedbf`（01:52:16Z）/ `v2.1.2-interim 9367138`（01:56:50Z）的 **`.tex` 都含该小节，但 `main.pdf` 都不含**——只有**未打 tag** 的 `b86e6fe`（02:01:23Z，`.zenodo.json` 写 `version: 2.1.3-interim`）才重编译 PDF（671,889 → 682,355 字节）。`v2.1.2-interim` 的 `.zenodo.json` 自曝「The bundled paper/k2/main.pdf predates this section」。**但 Zenodo 记录 `24667774`（`10.5281/zenodo.24667774`，`publication_date 2026-11-30`，`updated 2026-11-30T02:07:12Z`）实际附带的 `main.pdf` md5 = `e48ce7b1dc0d317544a8d51ff00f2b7b`（= 分支重编译版），而仓内 `k2/verification/v2/CHECKSUMS.md5` 锁的是 `356c50258c4af323a81ec18ee6e23c73`（= `main@bf1bf3f` 上的实际 PDF，我方实算一致）⟹ **同名不同 PDF**。Zenodo API 的 `metadata.version` 为 `null`，`versions` 列表为空，`conceptdoi = 10.5281/zenodo.24667646` | ⚫ md5 实算 + Zenodo API + git show | 引用时写明 PDF md5；建议维护者给 2.1.3-interim 打 tag 并同步 `CHECKSUMS`，或在 Zenodo notes 写明所附 PDF 的 md5 |
| **9A-E8** | 「Visio 的复现报告验证了 Our Proof（Shen–Li）的 1+2 证书」 | **不成立**。它做了两件事且都自述了边界：**(a)** 用**作者自己的代码**未修改运行 `python -B verify.py`（104 个记录 run、无缺口覆盖 `[43,4600]`、最小余量 `0.000011896` 在 `[949/16, 15185/256]`）并启动 `--replay all`，**只完成前 22/104 个 run（`43 ≤ log N ≤ 62`）**——作者自述「it cannot detect a mismatch between that code and the manuscript's formulas」；**(b)** 在 `189 ≤ log N ≤ 4600` 上**独立重实现**（计划 910 格、二进宽度 `2^{⌊log₂(a/200)⌋}`；只读 `section-4/analytic-bounds.tex`；未读作者验证器；自行重推 Rosser 递推 / Chen 不等式 / 平滑 majorant / Mellin / 显式公式 / 零点计数常数 **得到 `8.52` 而论文用 `12`**；向外舍入 IEEE 双精度 + `mpmath` 区间算术），**只完成前 91 格（无缺口覆盖 `189 ≤ log N ≤ 269`，最小余量 `0.00997` 在 `[200,201]`）** + 8 个测试格（余量 `0.0095`–`0.043`）。**未**重实现二次权区间 `43–106` 与 `106–189`（**含作者最薄格**）；**未**重建作者 Lean（`v4.35.0` / Mathlib `56a0058`）；Visio 验证器是**数值计算不是 Lean 证书**，且**共享**外部输入（GRH / Grenié–Molteni / Lee–Nosal）。对比格 `310 ≤ log N ≤ 315`：Visio net `0.009482` vs 作者 `0.000296`；最优层 `θ = 0.47` vs `0.46`（`θ=0.46` 下 Visio net `0.006934`）；**两侧下筛容量一致 `K₋ = 614`** | ⚫ 论文逐字（`paper/k2/main.tex` §`sec:ourproof-repro`） | 引用 Our Proof §4 数值时可注明「已被 Visio 独立重推复现于 `189–269`（91 格）+ 8 个测试格」；但**最薄格所在的 `106–189` 与作者 Lean 侧（§2/§3）至今无任何独立验证** |
| **9A-E9** | 「`ChenOppositeShifts` 的 17 模块闭包都是承重的」 | **不成立**。`import Conjectures.Cuts.Refute381823bab84c203ff962aeb2`（2,825 行，一条对「粗糙数下界」猜想的**证伪** Cut）是**死 import**：其唯一全限定定理名 `Conjectures.Cuts.Refute381823bab84c203ff962aeb2` 在文件中**只出现在 import 行**（`grep -c` = 1） | ⚫ `grep -c` + `work/import_usage.py` | 审计按 **statement 追链**而非 import 列表；`import_usage.py` 可复用（**注意短名碰撞**，判定以唯一全限定名出现次数为准） |
| **9A-E10** | 「上午只有契约列出的 3 个新命名定理」 | **不成立——还有第 4 个（Wave 8B 的 09:20 记录只提了提交号、未审计）**：`4891026`（09:35:23 CST）`Conjectures.Goldbach.ChenCubicResidueSummands`（**37,444 行**），命题为「`n ≡ 4 (mod 6)`、`n ∈ [X,2X]` 中，两个陈素数加数分别限制到 **mod 7 立方剩余**与 **mod 13 立方剩余**后仍无表示的 `n` 的个数 `≤ C·X^{1−δ}`」（坏集用 `a,b < 91`、`(a(a+2)b(b+2),91)=1`、`a+b ≡ n (mod 91)` 描述）。**同样条件于 `FrontierNoSiegelZero`**：闭包 17 模块 / **143,272 行**，`:4` import + **`:861` 真实消费**（`private theorem quadratic_gap_at_level` 与 `ChenOppositeShifts:911` **逐字同型**）。禁用构造 0 | ⚫ 闭包脚本 + 源码 | 与 9A-E2 同理：这是**又一个「稀疏残基类限制」型例外集结果**，幂节省来自加数集的稀疏性（立方剩余类密度约 1/3 × 1/3），**不可迁移到 1+1**。**上午 4 个新命名定理中 3 个条件于 NSZ，只有 B22 干净** |
| **9A-N1**（正面） | **四个自包含、无条件的可复用算术工具模块**（各自只 `import Mathlib`，`FrontierNoSiegelZero`/`GRH` 零命中，禁用构造零命中） | ① **`B13BilateralVaughanReduction`（10,029 行）**——**B13 Type-II 单元的双边 Vaughan 归约（等价定理）**，记号与 `B22ExtendedExteriorReduction` 完全同构：`Q=(log₂(n+2))²`、`Q₁=⌊n^{1/3}⌋`、`H=256·Q₁·Q`、`wideArcs n={t: ∃q≤Q₁,(a,q)=1,|t−a/q|≤H/(qn)}`、`U=⌊n^{1/16}⌋`、`B₁=⌊n^{1/4}⌋`、`B₂=⌊n^{1/3}⌋`、`B₃=⌊n^{2/3}⌋`；`τ₁`（`U<a≤B₁`）与 `τ₃`（`B₂<a≤B₃`）为第一/第三 Vaughan 带（**`τ₂`（`B₁<a≤B₂`）正是 B22 用的权**）。定理：`(∀e>0,∃N,∀n≥N 偶, ‖Jdeep n τ₁ n τ₃ n‖≤e·n)` **⟺** `(∀e>0,∃N,∀n≥N 偶, ‖residual n‖≤e·n)`，`residual` 用 `P=⌊n^{1/256}⌋`、`PL=⌊n^{1/96}⌋` 截断 Möbius/Λ 并以 `K=⌊n^{33/64}⌋` 切换 `W`。命名空间 `DyadicMixedB4Geometric`（`‖Σ z^j‖≤2/‖z−1‖`、`‖e^{2πix}−1‖=2|sin πx|`）→ `ArcGeometry`/`ArcCenters`/`ProgressionApprox`/`SineKernel`/`KernelVariation`/`NearKernelFourier`/`WindowKernel`/`Abel`/`KernelControl`/`GaussLift`/`MoebiusGauss` → `BombieriVinogradov.LargeSieve`。② **`BinaryShiftShortMixedEnergy`（3,545 行）**——**「素数 + 2 的幂」的短区间二阶矩（Linnik–Goldbach 侧）**：令 `J a b m := #{e∈[a,b] : m−2^e 素}`，定理 `∃C X₀, ∀X≥X₀, ∀H, X³≤H⁴ → H≤X → Σ_{m∈[X,X+H)} (J 1 (⌊log₂X⌋/2) m)² ≤ C·H`；命名空间 `WeightedTorusJets.Mertens`、`ErdosStraus.PrimeEstimates(.Mertens)`、`Goldbach.OrderTail`、`Goldbach.BinarySieve`、`ShiftPairSieve.Foundation`、`OAI`+`Problem337.SelbergOptimal`/`SelbergError`。③ **`QuarticSquareSlice`（944 行）**——**对角尺度四阶幂三重碰撞界**：对固定 `x`，`y` 的平方和 `s`、四次幂和 `q` 给定 ⟹ `u=y₀², t=y₁y₂` 满足 `(2u−s−2t)(2u−s+2t)=2q−s²`，解**注入 `2q−s²` 的除数**（`d(n)≤C n^ε`），退化切片 `2q=s²` 是 Heron 轨迹直接计数；定理 `#{((x,y):(Fin 3→A)²) : Σx⁴=Σy⁴ ∧ Σx²−Σy²=h} ≤ C M^ε |A|³`。④ **`FiniteMajorPhaseReducedParseval`（114 行）**——精确离散 Parseval `Σ_{j<M}‖Σ_{k<M} f k e^{2πijk/M}‖² = M Σ_{k<M}‖f k‖²`（`IsPrimitiveRoot (exp(2πi/M)) M` + 正交性） | ⚫ 闭包脚本 + 头注释逐字 + 定理逐字 | **可引入我方工程而不拖入任何 Siegel 零点假设**。优先级：① `B13BilateralVaughanReduction`（**弧参数与我方 Wave 3/7A/8C 的 B13 硬核同一组**，可作独立参照实现核对 `tools/kloosterman_fraction_budget.py`；但**它同样只是归约/等价，不是新界**）② `BinaryShiftShortMixedEnergy`（直接对应我方 **Linnik–Goldbach 线** Wave 5B/6A/7B 的「二进峰」分析，`H ≥ X^{3/4}` 短区间 + 素数移位能量 `O(H)`）③ `QuarticSquareSlice`（我方**没有**的四次幂碰撞计数，可用于 ZAEH / 零点对和坐标统计与四次矩大谱）④ `FiniteMajorPhaseReducedParseval`（零 Mathlib 依赖的离散 Parseval 基元）。**引用前必须逐条读证明体**：`B13BilateralVaughanReduction` 头注释自述改编自 `openai/math GeometricCharacterBound (3344da59)`，与 `FrontierNoSiegelZero` **同一上游谱系**（几何特征和界本身是无条件经典结论，性质不同，但未审计） |
| **9A-N2**（正面） | **`ChenSquareTargets` 的三个纯算术子任务我方独立暴力验证通过** | `wave9a_chen_square_l1.py`（纯标准库）：h1（`Task763d`，模 6 分解：`good(6s+4) ⟺ ch(6s+1) ∨ ∃a b, a+b+1=s, ch(6a+5)∧ch(6b+5)`）在 `s = 1..300` **0 失配**；h2（`Task499a`，`ch(6t²+1) ⟺ (t²=1 ∨ 3∣t²) ∧ Prime(6t²+1) ∧ Prime(2t²+1)`）在 `t = 1..300` **0 失配**；h3（`Task29b8`，`√` 双射重排）在 `X = 1..200` **0 失配**。目标非空：`#{t ≤ 300 : 6t²+4 不是两陈素数之和} = 0` | ⚫ 独立脚本实跑 | Cut 的**组合骨架可信**，风险全部集中在 `Taskbce6`（37,178 行）的筛法/零点侧——即 9A-E1 |
| **9A-N3**（正面） | **`endpointRemoval_bound` 的能量配平范式** | `‖∫_s (S_w² − S_v²)‖ ≤ (1/2)(scale·Σ(w−v)² + scale⁻¹·Σ(w+v)²)`，取 `scale = 2L⁶` 平衡 `removed_energy ≤ n/L⁷`（小加数 `k ≤ n/L¹²` 的能量 `≤ T·(log T)⁵`）与 `combined_energy ≤ 4nL⁵`，得 `2n/L` | ⚫ 源码 + 我方复算 | 我方任何「截断小加数」步骤照此配平，可省掉逐项估计；与 9A-E4 的二进壳引理配套使用 |
| **9A-N4**（正面） | **Visio 对 Our Proof 证书的独立重推是正向旁证** | 独立重推得到**不同的零点计数常数**（`8.52` vs 论文 `12`）、更不保守的 net（`310–315` 格 `0.009482` vs `0.000296`），而**两侧下筛容量一致（`K₋ = 614`，步长 `1/4`）**；作者代码重放确认 104 个 run 无缺口覆盖 `[43,4600]`、每格正下界、最小余量 `0.000011896` | ⚫ 论文逐字 | 说明 Our Proof §4 的离散代价记账在 `189–269` 上可被独立重推复现；**但 `106–189`（最薄格）与 Lean 侧仍无独立验证** |
| **9A-E11** | 「`29/225` 在 arXiv 全文 / Zenodo / MathOverflow / GitHub / Lean Zulip **全部 0 命中**」（Wave 8B §A 先验检索结论） | **不成立——被本轮巡检推翻**。Zenodo **`10.5281/zenodo.24664004`**（`conceptdoi 10.5281/zenodo.24664003`，**created 2026-11-29T21:58:28Z = 11-30 05:58 CST，早于 Wave 8B 检索**）就是 29/225 的公开预印本：Andrew D. Droll《Goldbach's conjecture holds for all but $O(X^{0.129})$ even numbers up to $X$》。我方下载 LaTeX 源（`goldbach-exceptional-set-source.zip`，54,692 字节）逐字核对：`E(X) ≪_θ X^θ`（`θ > 29/225`）+ 加性能量下界 `E_k(A) ≥ (#A)^{2k}X^{-(29/225+ε)}` + `θ > 83/641` 的多表示 + Kloosterman 假设 (eq:pkb) ⟹ `19/150`；**两个更锐目标 `64209/500000 = 0.128418` 与 `6183/50000 = 0.12366` 明确标为「certificate-based announcements」，「The analytic admissions and transfers needed for these targets remain to be supplied」**；eq:pkb 的 `(1+|τ|)^7` 一致性**自述为 sketch**；「Theorems 1.1–1.3 carry no hypotheses, citing [Alpöge2026, GRHLean2026] at use」；Lean v4.33.1，public rebuild 编译 6,675 模块 0 失败、审计 117 条声明；AI 声明为与 Claude / Gemini / GPT 三系统「joint work」。Lean 仓 = `2batsloverandomartifactromps-dotcom/goldbach-frontier`，HEAD 已从 `5d25f215` 前进到 **`c4d6a49c12`（11-30 01:21:15Z = 09:21 CST）**，其间 `f18e18fa44` 把两篇论文与详细伴随稿纳入仓，另加《Two primes and four powers of two》（`K=4`）。**Wave 8B 漏检原因：按字面 `29/225` 检索，而标题写的是十进制 `0.129`** | ⚫ Zenodo API + LaTeX 源逐字 + GitHub API | **先验检索铁律的教训：检索式必须同时覆盖分数形式与十进制形式**。引用 29/225 改引 Droll 预印本（未评审）。**核心定级不变**：整条链条件于 Alpöge 的未评审 Lean GRH；两个更锐指数是公告而非定理（与 Wave 8B 红队 ②③ 独立吻合）。**P0：复核 `c4d6a49c12` 是否仍满足 Wave 8B 对 `5d25f215` 的全部结论** |
| **9A-E12** | 「`goldbach-wide-signed-unconditional` 是无条件结果」（仓名自述） | **不成立**。需要 **`Re s > 7/8` 内无零点**，**RH 单独不够**；从未提交，声明被**退回**（`yumehanab1/goldbach-wide-signed-unconditional`）。与 Wave 6C 记的「诚实阶段归档」一致，但「无条件」三字是错的 | ⚫ 子代理只读检索（`rm_yumehanab1__goldbach-wide-signed-unconditional.txt`） | 引用时写「条件于 `Re s > 7/8` 无零点」；与 6C-E3 合并叙述 |
| **9A-E13** | 「`tools/goldbach.py` 可提交任意条件性证明」 | **不成立（当前状态）**。`ResearchSupport.GRH` 被标注 **"temporarily disabled"**，**所有 GRH 条件性 desk 提交被闸门挡住**（`Kochimata-Sanae/grh-unconditional` 的记录） | ⚫ 子代理只读检索 | 我方若提交 GRH 条件性 Cut/Lei 需先确认闸门状态；这也解释了今晨合入的定理**都不依赖 GRH**（`ChenSquareTargets` 走 NSZ、`B22` 无条件） |
| **9A-E14** | 「MO Q501900 提供了关于 MV §18.3 机制的新数学内容」 | **不成立——但 Wave 8B 核验债已关闭**。提问者 `tomos`（uid 110603），**2025-10-21T16:12:12Z**，最后活动 2025-10-22，**0 个回答**（2 条评论均为标签礼节）。问题逐字是：「若已知 `ψ_χ(β) ≪ √x` (2) 但 `a/q` 处仍只有 `√(qx)`，能得到什么？」——**13 个月无人回答，是例外集关键路径上无人认领的槽位**。工程教训：`mathoverflow.net/api/…` 与 `/2.3/` 均 **404**，须用 `api.stackexchange.com/2.3`（HTTP 200 已验证） | ⚫ HTTP 200 实测 + 我方独立复核 HTML | **可考虑认领该 MO 问题**（我方 Wave 8B 已有完整 `X^{1/2}` 文献基线与 frontier 29/225 骨架）；MO 检索一律用 `api.stackexchange.com/2.3` |
| **9A-E15** | 「无条件 1+1 的 Lean 形式化已出现」（Zenodo `24604382`，秦子泰，11-30 08:11 CST 修改） | **不成立（仅「声称」）**。只附 **PDF + 132 MB `.rar`（「Chapters 1–14」）**，**无任何内核检查的 1+1 定理**；自 10 月 1 日起第 5 次修订。Wave 4A/4B 的奇偶墙 No-Go（`c* ≈ 0.6556 < 1`、`exists_adversarial_nu_omega_two`）与 Wave 8C 价格账本（Ω=2 价格 Θ(1)，差 27×–81×）**先验地**排除此类无条件 1+1。同理 `24648411`（Muzzini「Anatomy of a Counterexample」）为「声称反例」 | ⚫ Zenodo API + 我方先验 No-Go | 登记为「声称」，**不得作为事实引用**；若要红队，先要求给出可内核检查的陈述 |
| **9A-E16** | 「Li–Liu 的谱假设 `(R)` 在其自身范围内成立」 | **不成立**。`tokg-venv/goldbach-liu-structural` 判定 `(R)` 在 `N = 90014 / 90026 / 40022` 处 **FALSE**，并把 Prop. 3.5 常数由 `3/8` 更正为 `1/2`；而**蕴含本身**被 `AndrewHoSMU/Goldbach` 独立机器核验为有效。另：`AndrewHoSMU/Goldbach`（11-29 创建 / 19:35Z 推送）自述「Attempt to prove Goldbach conjecture based on **Jianya Liu and Jiamin Li's paper**」= **用户已确认的死路（山东大学 李嘉旻–刘建亚 路线）的新实例** | ⚫ 子代理只读检索 | 山东大学路线继续归档为 **DEAD END**；Li–Liu 谱路线引用时须先核 `(R)` 的有效性范围 |
| **9A-N5**（正面） | **Allouch（Zenodo `24665102` v3）：「对 N 平均 + Parseval」在「几乎所有 N」的问题上是有效武器** | Akeno（arXiv:2508.02769）给 `H = 56,250,000`，Allouch 给 **`H = 246`**（= Polymath 素数间隙界 = BV level 1/2 的方法极限），**不用 Akeno 任何结果**。① 只需「几乎所有 N」⟹ 承载伴侣素数的和**可对 N 平均**，由 Parseval + `Λ − Λ_R` 一致性给**任意 level < 1** 的筛权渐近（Maynard–Tao 比只需 `M_{k,ε} > 4`）；② 单移动伴侣的单侧判据，**固定 50-元组直径 246**，存在性穷举；③ **新形状筛权（三乘积之和）**，`M_{50,1/25} ≥ 4.00164` 精确整数 + ball 算术认证。v3 取代 v1（35,910）与 v2（270） | ⚫ Zenodo API 摘要逐字 | **这正是 Wave 8C 8C-E1 判死的「对 n 平均」的正面反例**：对「几乎所有 N」有效、对「每个 N」无效——**精确印证 8C-E1「对角项 `X·Σ|c|²` 永远赢不过单点 ℓ² 界」的结论边界**。可作为我方「何时可以平均」的方法论参照 |
| **9A-N6**（正面） | **Kishimoto（Zenodo `24664480`，06:23 CST）：零点自由区轨道的障碍定理** | 「帰納的無零点帯延長のゼノン壁補題」——**归纳式零点自由区延拓 + 零点间距控制无法闭合：所需下界被零点计数律证伪**；附 `ZenoWall.lean`，**无 sorry** | ⚫ Zenodo API | 与 6B-E5 / 8A-E1（NSZ 线）、Wave 8C 的 Pintz–Althöfer「共同零点自由半平面 `Re s > θ₀`」直接相关。**P0 深审对象**：可能直接证伪「靠归纳延拓零点自由区来改善例外集」的一整类路线 |
| **9A-N7**（正面） | **`rh-polymath.zulipchat.com` 是公开、活跃、且零 Goldbach 内容的协作渠道** | 窗口内 40 条消息 / 9 个话题，**无任何 Goldbach 话题**；Tao 2026-11-24 客座博文明确邀请子项目并示意可用化名发表 | ⚫ 子代理无头浏览器实读 | 可作为我方「每隔几小时检索 + 协作」的公开渠道。Zulip API 401；无头浏览器内 `fetch` 仅对 web-public 频道有效 |
| **9A-N8**（正面） | **`nisbenz/goldbach-grh-lean` 的诚实边界声明** | Wave 63 给 `E(X) ≤ 2·10⁶ √X (log X)³`，并明确声明「**Pointwise Strong Goldbach remains OPEN even under ERH / GL₂ Grand RH**」 | ⚫ 子代理只读检索 | 与我方 Wave 8B 的「GRH 下例外集至今 `X^{1/2}`」结论一致，可作为第三方印证引用 |

**Wave 9A 一句话总结**：上午合入的三个定理里，**只有 `B22ExtendedExteriorReduction` 是干净的**（8 模块 / 44,475 行，0 禁用构造、0 NSZ/GRH、关键常数我方复算通过），但它是**纯归约引理**——真正可迁移的是 `dyadic_shell_bound`（把弧分母区间的二次记账降为线性，可惜只省一个对数、开不了 B13 硬核格）与 `endpointRemoval_bound` 的能量配平；**`ChenSquareTargets`、`ChenOppositeShifts`、`ChenCubicResidueSummands` 三个都条件于同一份未评审的 `FrontierNoSiegelZero`**（sha256 与 Wave 7A/8A 审计对象逐字节相同），分别经 `nonprincipal_log_region`（11 步链）与两次 `quadratic_gap_at_level`（14 步链 / `:861`）进入，都是承重依赖；`ChenSquareTargets` 的**稀疏多项式值域技法不可迁移到 1+1**（幂节省全靠目标集密度 `X^{-1}`，`large_quadratic_convolutions` 对全体偶数等价于原问题）；真正的新收获是**四个自包含无条件工具模块**（`QuarticSquareSlice` 的对角尺度四阶幂三重碰撞界是我方此前没有的，`B13BilateralVaughanReduction` 的弧参数与我方 B13 硬核同组，`BinaryShiftShortMixedEnergy` 直接对应我方 Linnik–Goldbach 二进峰线）。**巡检最大的收获是推翻 Wave 8B 的先验检索负面结论**：Zenodo `10.5281/zenodo.24664004`（Andrew D. Droll，created 11-29 21:58Z，早于 Wave 8B 检索）就是 `29/225` 的公开预印本，且 `goldbach-frontier` HEAD 已从 `5d25f215` 前进到 `c4d6a49c12`（09:21 CST）、仓内新增两篇论文与详细伴随稿——**漏检原因是按字面 `29/225` 检索而标题写的是十进制 `0.129`**；核心定级不变（仍条件于 Alpöge 的未评审 Lean GRH，两个更锐指数 `0.128418`/`0.12366` 明确标为「证书公告，解析输入与转移仍待补」）。其余巡检要点：MO Q501900 核验债关闭（**13 个月 0 回答，无人认领的槽位**）；Zenodo `24664480`（Kishimoto「Zeno-wall lemma」）是零点自由区轨道的**障碍定理**；`tools/goldbach.py` 当前**拒绝 GRH 导入**；`goldbach-wide-signed-unconditional` **并不无条件**；Li–Liu 谱假设 `(R)` 在论文自身范围内被判定 **FALSE**；`arXiv` 本轮**无信息量**（闭馆至 11-26 19:10Z）；`ai4s-local` MCP `CONNECTION_CLOSED`。Visio 侧：契约前提需更正（**只有 PR #13 合并**，#9 open 草稿、#10/#11/#12 closed 未合并，四份全是部分复现，无一完成 6,748 模块全量构建），上午的实质新内容是 `paper/ourproof-reproduction` 分支上**诚实标注 in-progress** 的第三方交叉核对（22/104 run 重放 + 91 格独立重实现，`189–269` 无缺口），并暴露出 **`v2.1.2-interim` 同名不同 PDF** 的复现卫生问题（Zenodo `24667774` 附 `e48ce7b1…`，仓内 `CHECKSUMS.md5` 锁 `356c5025…`）。**我方对 K2 仍无独立 L2**。

## 23. Wave 9B 新增（2026-11-30 · `job_b17d9441_att_1` · MiniMax-M78 max）

**新工具**：`research_hub/tools/hlc_z_conjugacy_lab.py`（纯标准库，`--selftest` 25/25，主实验 75 s，Exit 0）；输出 `experiments/wave9b_hlc_z_lab.{out,json,svg}`；报告 `explorations/WAVE9B_HLC_Z_LAB_AND_FF_TRANSPLANT.md`。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **9B-E1** | 「`T2 − E[T2] ≤ c·𝔖N`（常数 `c > 0`）型 T2-单侧 HLC 定理在 Type-II 临界截断 `α = 1/2` 推出 `Z(N;K*) ≤ (1−ε)G(N)`」 | **不成立**。精确改写 `Z ≤ (1−ε)G ⟺ (T2 − E[T2])/(𝔖N) ≤ a*(N;K,ε)`；`N ∈ [10⁵, 10⁵+320)`（160 个偶数）实测 `inf_N a* = −0.2034`（ε=0）/ `−0.2286`（ε=.1）/ `−0.2664`（ε=.25），`α = 0.55, 0.60` 仍为负；`α = 2/3` 首次为正（`+0.0237`，但 `sup f = 0.2440`，差 10.3×）；`α = 3/4` 首次可行（`inf a* = 0.2590 > sup f = 0.1458`，`sup f/inf a* = 0.563`）；`α = 0.9` L² 例外密度 `3.1×10⁻⁴` 但 `⟨T2⟩/𝔖N` 已塌到 `0.19`；`α = 1` 时 `T2 ≡ 0`，条件退化为 Goldbach 权和本身。机制：`a*` 继承负 Goldbach 和 `|T1|` 的涨落（窗口内 `±0.2·𝔖N`，与 `1−𝒜 = 0.252` 同量级）⇒ **单侧目标是 `T2` 涨落与 `T1` 涨落的联合陈述**。对数尺度 `K = √N·L^c`：`c = 2`（`K ≈ 0.85N`）时 `T2/G ≤ 0.07`，`c = 3`（`K > N`）只剩边界项 ⇒ Aoki 的 `K* = √N·L¹²` 处 T2 端为空 | ⚫ 可复算（`--selftest` 含三种算法一致 + 除数型/m-型独立枚举一致，误差 `≤ 5×10⁻¹⁰`） | 改写为 `T2` 与 `T1` 的联合涨落界；或把截断推到 `α ≥ 3/4` 并给出 `c ≤ 0.196`（ε=1/4）的一致界 |
| **9B-E2** | 「把 Wave 8C 带符号标记代入 `T2` 的两个槽可降低 L² 涨落且保持主项」 | **不成立**（`α = 0.6`，60 个 `N`）。真权 `(μ,μ²)` 精确复现 `T2`（`⟨B⟩/𝔖N = 0.870`，`rms = 0.268`，`τ = +0.291`，失败 0）；GPY-1 代入 d-槽 / k-槽 / 双槽把主项抬到 `5.00 / 1.86 / 11.34` 倍 `𝔖N`，余量 `τ = −3.84 / −0.70 / −10.17 < 0` ⇒ **L² 路线空转**，单侧不等式 60/60（k-槽 32/60）失败；Liouville 标记同理（`8.55`，`τ = −7.39`）。**无符号孪生 `abs1` 的绝对涨落最小**（`rms = 0.0085·𝔖N`，`τ = +0.499`，Chebyshev `8×10⁻⁴`）但 Ω=2 价格 `1.372`（R=64）、主项 87% 是合数。槽内 `M1′` 翻号：d-槽全翻 `0.668/0.911/3.10`（逐点/L² `3.40`），半带 `0.0006/0.0007/0.0030`（`4.16`），k-槽 `9.76/5.72/22.83`（`3.99`）；双槽实验 GPY-1 `4.01 / 3.57`、Möbius 标记 `18.9 / 25.7` | ⚫ 精确（标记 / 价格 / 双槽引擎与 `signed_divisor_sieve_lab.py` 逐位交叉核对） | 非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何），即 Tao 2014-07-09 奇偶障碍的逃逸条件 |
| **9B-E3** | 「Lichtman（2611.28392）行列式谱方法可迁移到双曲切片 `bmn − ars = N`」 | **不成立**。原文右端 `a − b` 是**余因子本身之差**（`b(mn+1) = a(rs+1)`，同一个带前驱结构的素数的两个分解；`a,b ∈ [Y,4Y]`，`Y = x^{o(1)}`）。四条结构前提（ND1–ND4）全部失效：**ND1** 空间支撑：ℤ 盒 `[40,80)²`（986 本原向量）每 `v` 平均 `4.396` 个 `|det| ≤ 6` 邻居 vs `0.152` 个 `det = 800` 邻居；**ND2** 斜率 `|σ′−σ| = |det|/(xx′)`：`3.40×10⁻³` → **`0.500`**（近对角性消失；3 步可达集 `[9,16,23]` vs `[2,2,2]`）；**ND3** Fourier：Lichtman 核支撑 479 个 `t`、`|ΣH_L|/‖H_L‖₁ = 0.0000`、`mean|Ĥ_L|` 优弧 `0.0112` / 劣弧 `0.9979`；双曲核 `1_{det=N}` 支撑 1 个 `t`、`|Ĥ_G| ≡ 1` ⇒ 弧分裂后 `H^min = 1_{det=N} − |M|`（**松弛为空**）；**ND4** 短余因子和：劣弧上 `mean|Σ_{b≍Y}e(θb)|²/Y = 0.0460/0.0345/0.0297`（`Y = 24/48/96`，Parseval 值 3，节省 60–100×）vs 双曲切片 `mean|Σ_b e(θ·b·mn)|²/Y = 2.58–3.09`（`m = 1009, 10007, 100003`，**恰为 Parseval 值**，比值 56–104）。`F_q[t]` 对照：固定本原对 `(x,x′)` 的行列式纤维是核 `{(kx′,kx)}` 的 **F_q-线性陪集**，对每个非零 `t`（任意次数）大小相同（`q=3`: 3 或 9；`q=5`: 5）——右端没有「大小」，只有次数 | ⚫ 精确有限模型 + 🟡 原文（全文抓取核对 (2.8)(6.14)(6.15)(9.5)(2.14)） | 证明「右端 `≍ x`」的近对角谱界——即 B13 硬核 / 大移位 Chowla 级难题；任何新行列式方法先过 ND1–ND4 |
| **9B-E4** | 「平方自由移位（Sawin 2024）在 ℤ 上可救 `EH_μ` / 单侧 `Z`」 | **不成立**。`M1′` 的 `R_GRH = 1.743 / 1.172 / 1.346`（`N = 10⁵, +2, +6`），**平方自由模数限制逐位相同**；`R_I`（`0.141–0.201` vs 平方自由 `0.123–0.148`）、`EH_μ(Q=√N)` 泛函（`0.394–0.435` vs 平方自由 `0.242–0.281`；真 `μ` 为 `0.191 / 0.120`）同量级，而 `Z*/G = 7.61 / 18.06 / 6.87`。根本差别：`F_q[t]` 里「平方自由」是**被求和对象所在模空间的几何条件**（判别式补集；Gou–Wang–Xu 2611.18825 用代数筛把它退化为结式补集、带符号同调在次数线性范围内消失），ℤ 里只是模数的算术限制 | ⚫ 可复算 + 🟡 文献 | ℤ 上「平方自由」的几何对应物（判别式补集 → 结式补集的 ℤ 类比），目前不存在 |
| **9B-E5** | 「ZT-1（Stickelberger–Weil 分层）可用于 Goldbach 切片 `f = N − x`」 | **精确失效**。FF 侧模仿恒等式 `μ(r+s^p) = ε_r(s+h_r/r′)`（`h_r ≡ r^{1/p} mod rad r′`，带重数 Jacobi 符号）在 `q=3, d≤5`（47 类 357 点）与 `q=5, d≤4`（155 类 775 点）**100% 逐点成立**，Stickelberger `μ(f) = (−1)^{deg f}χ₂(disc f)` 243/243；ℤ 侧同一检验：族 `{r+c}`（`c < 2000`）对所有奇 `D ≤ 200`、`h mod D`、`ε = ±1` 的最佳 Jacobi 拟合 **`0.5618`**（机会水平 `0.609`）；Goldbach 切片 `f = N − x` 线性 ⇒ `disc = 1`、`χ₂ ≡ 1`、Weil 界 `(deg r′ − 1)√p = −√p` **空真** | ⚫ 可复算 | `Ω(f(n))` 与 `ω(f(n) mod p)` 的定量桥（Wave 4A 已记为不存在） |
| **9B-N1**（正面） | **HLC-Z 实验台 + 13 项有限检验清单 + 截断相图** | `a*(α)`、`sup f(α)`、临界 `α_c ≈ 3/4`（实测首次可行在 `α = 3/4`）、L² 例外密度、标记余量 `τ`、Ω=2 价格、`M1′` 盲性、行列式近对角与短余因子和——全部可复算；`--selftest` 25/25（含与 `signed_divisor_sieve_lab.py` 的逐位一致性） | ⚫ | 可复用的「单侧条件定理」检查语言（`[I8]`） |
| **9B-N2**（正面） | **行列式近对角证书 ND1–ND4** | 四条判据（空间支撑 / 斜率局部化 / 带限 Fourier 支撑 / 频率为 `θ` 的短余因子和）都可有限检验；双曲切片四条全败；`F_q[t]` 纤维是 F_q-线性陪集、对 `t ≠ 0` 大小恒定 | ⚫ | 任何新行列式方法先过 ND1–ND4 |
| **9B-N3**（正面） | **2026-11 函数域先验登记** | ① **Gou–Wang–Xu arXiv:2611.18825**：固定 `q > 10^200` 的**无条件**函数域 Goldbach / 素数对渐近 = Sawin 平方自由进程序分布水平 + **判别式补集 → 结式补集的带符号同调消失**（Das–Howe 代数筛、Wan–Zhang Betti 界）；② **Fouvry–Shparlinski–Xi arXiv:2610.28822**：函数域短区间 Möbius 和幂节省（Stickelberger + 非线性 Burgess + Xu 分层）；③ **Chatterjee arXiv:2610.06471**（截断 Möbius 两点 Chowla）；④ **Bagshaw arXiv:2401.10399**（函数域双线性 Kloosterman、`μ` 超 1/2 分布水平）。**结论：FF 破奇偶的三件套（判别式 / 消失圈 / 分层）全是几何输入；ℤ 侧对称群 vs 幺正单值群（`(Z/m)^×` 的置换符号 = Zolotarev–Jacobi 符号，只管模 `m` 约化；`1/L(s,χ)` 的零点统计是 GUE 且 `M(x,χ) = Ω(√x)`）、进位卷积（`m+n=N` 的纤维是单点）、不完全双曲迹和（B13 硬核：对抗单位权达平凡界的 `0.377 / 0.259`，`q = 251 / 1009`）三处退化各自可量化** | 🟡 预印本 + ⚫ 本轮有限模型 | 与 `FrontierNoSiegelZero` 审计、Wave 7A/8C 的 B13 账本交叉引用 |
| **P9B-1** | `M1′` 翻号集的定义 | 必须排除 `p | N`：否则 `m` 的 N-部分 `u` 携带翻号、`T2* ≠ T2`（实测 `N = 100042 = 2·3·16673`，`16673` 与 `83369` 均素，朴素版 `ΔT2 = 120`）。Wave 4A 的「`T2* = T2` 精确成立」在 `N` 无 `> D` 的 Goldbach 素因子时成立 | ⚫ | 已在本轮工具中修正；不改变任何线性不变量 |

**Wave 9B 一句话总结**：单侧 `Z(N;K*)` 的精确改写表明，在 Type-II 临界截断 `α = 1/2` 处**容许常数本身是负的**（`inf a* = −0.20`），单侧目标是 `T2` 与负 Goldbach 和 `T1` 的**联合涨落**陈述——T2-单侧常数定理在该截断下不存在可用常数，而 `α ≳ 3/4` 时可行但 `T2` 已开始塌缩、`α → 1` 时条件退化为 Goldbach 权和本身；`M1′` 在 24 组跨截断实测中 `Z*/G ∈ [6.0, 26.0]`、`ΔT2 = 0` 精确、`R_GRH ≤ 2.09`（平方自由限制逐位相同）；带符号标记代入 `T2` 的两个槽把主项抬高 2–13 倍使 L² 路线空转（Ω=2 价格仍差 27×），无符号孪生涨落最小但价格 `1.37`、主项 87% 合数——**L² 小只保证「权正」**。函数域侧，Lichtman 行列式方法的四条结构前提（ND1–ND4）在双曲切片 `bmn − ars = N` 上**逐条失效**（斜率 `0.50` vs `3.4×10⁻³`；`|Ĥ_G| ≡ 1` vs 优弧 `0.011`；劣弧余因子和 `2.6–3.1` vs `0.03–0.05`，比值 56–104），因为其右端 `a − b` 是**同一个带前驱结构素数的两个分解的余因子之差**（`x^{o(1)}`），而 Goldbach 的右端 `≍ x`；`F_q[t]` 的行列式纤维是 F_q-线性陪集、对非零右端大小恒定，ZT-1 在线性切片 `disc = 1` 上精确失效、ZT-2 的平方自由移位对 `M1′` 盲、ZT-3 的 EFRT 缺陷对 `T2` 精确不可见。

## 24. Wave 10A 新增（2026-11-30 · `job_76cd8868_att_1` · MiniMax-M78 max）

**主报告**：`explorations/WAVE10A_DROLL_PAPER_AND_RAMANUJAN_SPLIT.md`（Droll `Zenodo 24664004` 全文解剖 × `goldbach-frontier@c4d6a49c12` × `goldbach-proofs@d560cb8`）。**全程只读**：三大受保护仓一字节未动；临时克隆 `C:/temp/w10a_gf`、`C:/temp/w10a_gp`；未跑任何 `lean` 命令（goldbach-proofs 侧结论为 L1+L3）。frontier 侧独立重跑 `check_admissions.py`（2.28 s，exit 0）与 `check_comparison.py`（48.8 s，exit 0）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **10A-E1** | 「Droll `29/225`（或 `19/150`）可作为我方 GRH 条件例外集的**事实基准**、可写进白皮书当定理」 | **不成立**。整条链唯一非经典前提是 Alpöge 的 Dirichlet GRH **形式化证明**（`MAIN:75-76`「author note only; no full prose proof cited」；`STMT:42-53` `LFunction_eq_zero_re := New.zeros_on_line New.grh`），该证明**无人类数论学家评审、无书面证明**（Wave 7A/8A 已定级）。`19/150` 另需 `eq:pkb`（Pascadi Cor. 5.5 的调制一致化，`τ`-一致性**只是草图**，`RM:31`；`STMT:844` 自认「expected to follow」）。vendored `grh-compact` 的 `Statements.lean`/`Main.lean` 与上游 `72fead10` 逐字节相同、backport 未加任何禁用构造（`PATCHES.md`）——**外壳干净，但上游本身未评审** | ⚫ 论文逐字 + Lean 声明 + `PATCHES.md` | 引用一律写「Droll 预印本 `10.5281/zenodo.24664004`（未评审），条件于未评审的 GRH 形式化证明」；我方 GRH 条件对标线由 `1/2` 改为「若采信则 `29/225`」并显式标注 |
| **10A-E2** | 「level-3 证书 `0.12366` / `0.128418` 已被证明」（`certificates/README.md:3`「proved on paper with an independently verified exact rational certificate」） | **不成立**。证书只证明「**若**每个活跃因子键的指数盒满足 LM-3 / FM-1 / KW-1 / KW-1c 四族**硬编码线性不等式**之一，则指数为 `t`」。`check_admissions.py` 做的就是这个适用性检查（我方独立重跑 2.28 s：谱轨 511 键 = 504 LM-3 + 5 FM-1 + 2 KW-1，最小余量 `1/100000`；Dirichlet 轨 44 键 = 12 KW-1 + 32 KW-1c，最小余量 `61993/161500000`）。**四族线性型在验证器中写死（`THETA = F(7,32)` 在 `:19`），仓内无任何文件推导**；「transfers」（cap 裁剪前缀传递、次数-8 整盒与 guard 扩张）**既无纸面证明也无 Lean**（`MAIN:2235`、`COMP:3532`、`COMP:3662`、`RM:32`）。**仓内三处文档互相矛盾**：`CERT:3`「proved on paper」vs `RM:32`「not part of this release」vs `COMP:3662`「not in this paper」 | ⚫ 验证器全文 + 独立重跑 + 逐字缺口声明 | level 3 只能写「公告 + 有限有理证书」；我方若做同类工作，必须把「方法族 → 线性不等式」的推导与「列 → 指数向量」的传递一并发布 |
| **10A-E3** | 「frontier 的『带符号标记除数筛』与我方 Wave 8C 双槽带符号标记除数筛同构，其成功说明我方阴性结论有误」 | **不成立（对象不同）**。frontier 的筛**只用于上界 majorant**，下界来自主项 `𝔖_R(n) ≥ 1`（`MAIN:208-211`）——奇偶墙在这条链里**结构性缺席**（上界筛无奇偶问题）；我方 Wave 8C 的 `W(n) = nA(n) − E(n)` 试图**检测素数对**（需要带符号的素数渐近），平衡 `Ω=2` 价格 `0.495–1.0 ≫ σ₂* = 0.0246`（差 27×–81×）。我方阴性结论**不受影响**，也不构成对 frontier 的质疑 | ⚫ 论文结构 + 我方 Wave 8C 账本 | 吸收「上界筛 + 主项下界」架构思想（仅 GRH 条件下可用）；无条件 1+1 仍需奇偶破缺机制 |
| **10A-E4** | 「`d560cb8` 的 `RamanujanSumBounds` / `HarmonicBounds` / `ResidueDiagonalSplit` 可迁移到我方 `signed_divisor_sieve_lab.py` 或 `hlc_z_conjugacy_lab.py` 并改变预算符号」 | **不成立**。两个实验台的算术因子是 **gcd 指示函数**（`sieve:276`、`hlc:572`），不是 `cR`；唯一可落点 `hlc:1894-1897` 的 `n`-变量处，实验台**故意停在不完整盒 `M = √q`**（`:1880-1882, 1919-1924`），而 `:1890-1893` 的完整 `‖S_c(1,1)‖` 已被 Weil 界覆盖；`sum_mul_inv_le_harm` 要求权 `∈ [0,1]` 而 `TN` 的 `μ/φ` 带符号；`ResidueDiagonalSplit` 是实验台 `diagonal_model()` 的形式类比且信息量更低（实验台已实测 `ρ₂`）。**另：commit message 两处事实错误**——「sharp `+5/6`」不成立（模块 `:311-312` 自述锐界是 `3/2 − log 2 ≈ 0.80685`、`n=2` 取等；`81/100` 比 `5/6` 更紧），「`+1/2` 为假」只在 docstring 散文里（`:35-37`，无引理无反例；数学内容本身正确 `H_n − ln n ↓ γ ≈ 0.5772`）。`cR` 用 `Icc 0 q` 故 **`cR 1 k = 2`**（非标准约定，模块 `:25-27` 自述） | ⚫ 模块全文 + 实验台只读分析 | 六个模块闭包全部 0 禁用构造 / 0 `GRH` / 0 `NSZ`，可作为无条件 Lean 工具库复用（标准事实，非新数学）；我方工具升级走 `sieve_exponent_lp.py`（报告 §5.3） |
| **10A-E5** | 「`QuarticSquareSlice` 的三重碰撞界与 B22 的 `n^{2/3}/L⁸` 分母截断能在 `kloosterman_fraction_budget.py` 上开格 / 导出例外集」 | **不成立**。① `QuarticSquareSlice` 主定理（`:938-944`）是 `#{(x,y)∈(Fin 3→A)² : Σx⁴=Σy⁴ ∧ Σx²−Σy²=h} ≤ C·M^ε·‖A‖³`，`M^ε` 是 `‖2q−s²‖ ≤ 15M⁴` 上的**除数损失**而非节省；仓内归 `challenge_only`、**主定理零应用**、全文不含 `n`。② `B13BilateralVaughanReduction` 主定理是一个 **`↔`**（`:9998`，两侧都是 `o(n)` 目标，文件不界任何一侧），全文 **0 次 `Kloosterman`**，截断停在 `⌊n^{1/3}⌋`（**不动分母**，与 B22 不同）；唯一被证数值节省是 Type-I 的 `n^{19/1024}`（`:9846`）。③ `Taskec8ca…` 是已证定理（壳贡献 `o(n)`，节省 `n^{1/72}`；闭包 7 模块 / 43,809 行，0 禁用 / 0 `GRH` / 0 `NSZ`），唯一导入者确为 `B22ExtendedExteriorReduction:1`（在 `:503` 消费）。④ 工具侧（`--selftest` 21/21）：硬核 3,066 格、已证方案 **0 格**；工具常数里**根本没有 `1/3`、`5/12`、`2/3`**，`μ` 由 Type-II 几何封顶 `37/64`，与弧截断无关。⑤ 例外集导出需要「对 `n` 平均的二阶矩」，三者都不提供 | ⚫ 源码 + 工具只读运行 | 与 Wave 9A-E4 一致：B22/Quartic 是记账与归约，**不是破局工具**；`B13BilateralVaughanReduction` 的双侧 Vaughan 归约可作为我方 B13 表述的参考，但其 `openai/math` 归属是**二手**（经 #2468）且上游实为**埃及分数**模块 |
| **10A-E7** | 「`83/641` 的『少表示』定理可以数值检验（用已验证区间里的低表示偶数）」 | **不成立**。阈值 `n/(768000 log² n)` 在 `n < 2.9178×10⁸` 时 `< 1`（我方二分求交叉点 `291,777,528.8`；`n=10⁸` 阈值 `0.3837`，`n=4×10¹⁸` 阈值 `2.84×10⁹`），此时集合 `{n : r₀(n) < 阈值}` 退化为**真正的例外集**，在已验证区间（`n < 4×10¹⁸`）内**恒空**；`2.9178×10⁸ < n ≤ 4×10¹⁸` 区间阈值介于 `1` 与 `2.84×10⁹`（我方未独立复算该区间最小表示数，按彗星下包络远超阈值）。常数 `C` 未跟踪，故该定理是纯渐近陈述，**没有可证伪的有限数值足迹** | ⚫ 阈值方程求解 + 论文常数链（`c₀ = c₄/64 = 1/768000`） | 仅作渐近纪录引用，不投入数值检验 |
| **10A-E8** | 「K=4 论文与例外集论文共享 29/225 / 双筛机器，可把两篇结果『合起来』」 | **不成立**。`Goldbach.Linnik4` 传递 import 闭包 **241 模块**，模块名与全文 **0 命中** `DoubleSieve/DS6/DS7/FewPairs/Kloosterman/Pascadi/Lichtman/twenty_nine_225ths/nineteen_150ths`；K=4 论文用类限制 Selberg `Λ²` 筛 Prop 5.2（论文内自证），外部输入只有 GRH + Davenport + Heath-Brown 4 阶恒等式 + `PrimeNumberTheoremAnd`，**不需要任何超越平方根的分布水平定理**（`:81`）。其圆周分区不是经典主/劣弧，而是按 `(u(α),v(α))` 落在认证多胞形内外；「奇偶分裂」是**指数 `ν` 的奇偶**（2-adic 塔是仓内另一条结果） | ⚫ import 闭包 + 论文逐字 | 两条轨道独立；K ≤ 3 的墙在 `F-K3-008`（K=2 圆均值迫使 `C < 1.55806` < 奇偶极限 2；K=1 同时稀释杀死全部对）与 `F-K3-002`（K=3 四阶矩需配对常数 `< 1.1959`，奇偶极限 2），与我方 Track A 奇偶墙**独立同源** |
| **10A-E9** | 「`frontier@c4d6a49c12` 相对 Wave 6C/8B 审计的 `5d25f215` 有新的 Lean 内容，需要重做 L2/L3」 | **不成立**。`git diff --stat 5d25f215 c4d6a49c12`：`lean/`、`certificates/`、`scripts/`、`papers/` **四目录 diff 行数均为 0**；全部差异只有 `HUMAN-CONTRIBUTIONS.md`（新增 207 行）、`README.md`（+3 行）、`CITATION.cff`（1 行）。Wave 6C/7B/8B 的审计结论（6,675 模块 / 711,393 行 0 禁用词、481 release-lib sha256、两份 level-3 证书从零重算、`typeI2Grid` 四块分解逐项复算 `≤ 7X^{1−r}`）**原样适用** | ⚫ git diff | 本轮对 frontier 的增量只有：两篇论文 + 119 页 companion 的全文解剖、`HUMAN-CONTRIBUTIONS.md`、以及 `README.md:117` / `STATEMENTS.md:5` 仍写「rebuild pending」与 `VERIFY.md:11`（`failures=0`）的**陈旧不一致** |
| **10A-E6** | 「`ChenSparseCubicTargets`（`5c1fd22`）是无条件定理 / 其稀疏三次值域技巧可迁移到 1+1 或中央例外集」 | **前半不成立、后半不成立（结构性）**。① 形式上它**零假设形参**（闭包 11 模块 / 177,837 行，12 类禁用构造在代码与注释中均 0，`GRH` 的 14 次命中全是 `section GoldbachGRH…` 标识符对），但依赖追链从主定理经 **12 跳、2 个文件**到达 `Taskbce67d4a088a33fc40a0cd0d.lean:17873` 的真实消费 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（该文件 sha256 `bdc406db680a0d18…` = Wave 7A/8A/9A 审计的同一份）——**实质条件于「无 Siegel 零点」**（数学上未解决；仓内把它当定理证出）。② 唯一重解析输入是研究级断言 `ChenSquareSample.ChenMinor.block_saving`（「verified Chen block estimate … due to chth1z, commit 49c9ae6f」）。③ **稀疏性承重且不可迁移**：`BlockSaving` 只在 `10N ≤ 4T ≤ 14N` 窗口内给下界，`choose_window:1078` 需要 `t³ ≍ X³` 才能用 62 个切片覆盖 `n ∈ [X,2X]`；`scalar:1020` 用 `n ≤ 50x³` 把指数 `1−κ` 转成 `1−κ/3`（`δ = κ/3 ≤ 1/12`）。结论界的是**参数个数**（`≲ N^{(1−δ)/3} ≤ N^{1/3}`），模块中**没有任何一步能界「不超过 `N` 的例外偶数个数」**。④ 与 `ChenSquareTargets` 的真实差异：闭包 = 平方闭包**减去** 4 个平方专用 Cut（196 行）+ 1,180 行模块内 Fourier/Hua 机械（三次 Hua 八次矩 `∫‖Σe(n³x)‖⁸ ≤ CX^{5+ε}` 从零证出、二阶差分纤维界 `rep = 3hk(2x+h+k)`、仿射传递、Hölder 探测、62 窗口分解），**完全绕开** `large_quadratic_convolutions` / `chen_convolution_zero` / `indices_of_blocks` / `exceptionalIndices`（0 命中） | ⚫ 闭包脚本 + 逐跳人工核验 + sha256 实算 | 仅用于**稀疏多项式值域**上的例外集；1+1 仍需奇偶破缺机制。审计注意：闭包内 11 个模块中 **7 个的「头条定理」从未被导入者引用**（frontier 模块因内部引理被导入），不能只看头条名字判断信任面 |



## 25. Wave 9C 新增（2026-11-30 · `job_b5a8a775_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE9C_SIGNED_SIEVE_CERT_AND_THETA_I.md`；第五套零 Mathlib Lean 4 库 `research_hub/lean_tools/signed_sieve_cert/`（69 条定理，5 条负向测试，`lake build` 19 jobs ≈ 92 s）；`lean_tools/verify_all.py` 扩编（5 套库 + `signed_divisor_sieve_lab.py --selftest` 13/13 + `kloosterman_fraction_budget.py --selftest` 21/21 + `emit_markers.py --check`）；工具扩展 `tools/kloosterman_fraction_budget.py --theta-i`；实验台修正 `tools/signed_divisor_sieve_lab.py` v1.1.0；输出 `experiments/wave9c_theta_i.{out,json,svg}`。
> 先验检索：arXiv API 6 组 + Lichtman / Polymath8b / Maynard 全文 HTML + Tao 博客 parity 标签页。纠错：`66/107` = Lichtman `2309.08522`（非 Maynard）；`3/5` = Maynard `2006.07088`；`2011.09427` 是 cs.CV 论文；`1/2 + 1/66` = Wright I `2604.25177`；`207/389` = Pascadi `2611.34917`；Polymath8b 光滑模数 `1/2 + 7/300`（`1402.0811`）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **9C-E1** | 「已知最高光滑模数 Type-I 分布水平（`≤ 0.6168`）已足以打开 B13 硬核」 | **不成立：`0/3,066`**。单参数 B13 剥离（`q` 素数 `≤ n^{1/16}`）下逐格最弱需求 `θ_I^req(λ,μ) = (μ − 1/16)/λ`：网格最小 `0.6536`、中位 `0.8737`、最大 `1.1150`（185 格 `> 1`）；硬核上的连续下确界 `333/511 = 0.651663`（`λ → 511/768`、`μ → 127/256⁺`）。`66/107` 差 **3.68 pp（网格）/ 3.48 pp（连续）**；Selberg 特征值猜想下 `5/8` 仍差 `2.67 pp`；1,254 格剥离后行界仍 `≥ 1`，任何 `θ_I` 无效。累积收益：`θ_I = 0.66 → 8 格`、`0.70 → 95`、`0.80 → 418`、`0.90 → 1,084`、`1.00 → 1,627` | ⚫ 精确有理账本（`--theta-i`，与 Wave 8C 全相图扫描 `rowpeel` 1,812 格逐位一致） | 左步长权 `w_g = μ_{>U}*1` 的 Type-I 分布水平 `> 0.6517` |
| **9C-E2** | 「`θ_I` 目标与文献素数水平只差「一点点」」 | **换对象，不是差一点**。`> 1/2` 的水平（BFI `4/7`、Polymath8b `7/12`、Maynard `3/5`、Lichtman `66/107`、Selberg 猜想 `5/8`、Runbo Li 2026-11 `8/15`…`3614/6353`）**全部是素数（Λ/π）+（多重）良因子模数权**；`w_g = μ_{>U}*1` 对 `n > 1` 等于 `−(μ_{≤U}*1)(n)`，即**负的 Selberg 筛权**，其水平 `> 1/2` 等价于 Möbius 型权的 EH 型陈述（`Σ_{g≡a(b)} w_g = Σ_{d>U} μ(d)(G/(db)+O(1))`，改进需 `Σ_{d>U} μ(d)1_{d≡c(b)}` 相消），受 Polymath8b §8 / Tao 奇偶障碍约束；朴素 `max_a` 表述的 `EH_μ(θ>1/2)` 另有初等 `n = 1` 对角障碍（`Σ_{q∈(x/2,x]} max_a|Σ_{n≡a(q)} μ(n)| ≥ 2·#{q: μ(q+1)=1} ≫ x`） | ⚫ 推导 + 🟢 文献全文核对 | 非线性信息（Type-II 双线性 / Λ–λ 相关 / 算术几何） |
| **9C-E3** | 「双参数 / 光滑因子分解 `μ = μ1 + μ2` 可用已知水平打开硬核」 | **阈值精确但 (H1) 是反事实**。三条约束 `μ1 ≤ θ_smooth λ`、`μ2 ≤ θ_I λ`、`2λ + 3μ2 < 1361/512` 对 `s = μ1` 单调 ⟹ `s* = min(μ, θ_smooth λ)`，**`θ_I^req = max(0, μ/λ − θ_smooth)`**（权衡直线 `θ_I + θ_smooth ≥ μ/λ`）。硬核内 `μ/λ ∈ [0.7475, 1.2501]`，`θ_smooth ≥ 1/2` 时 S2 自动成立。数值：`θ_smooth = 66/107` 时 3,066 格全部可表述、`θ_I^req` 最小 `0.1307` / 中位 `0.3138` / 最大 `0.6333`，配 `θ_I = 1/2` 开 **2,856** 格、配 `66/107` 开 **3,061** 格。**但「剥离免费」不成立**：剥离后的 q-和仍是模 `b`、指标 `a·ḡ_b·s_0(q)` 的 Kloosterman 分数和（8C-E2），合数良因子模数下无对应界 | ⚫ 精确有理账本（`--theta-i --theta-smooth`） | 指标鲁棒的多线性 Kloosterman 分数界，或对 `w_g` 的良因子模数分布估计同时控制加性扭 |
| **9C-E4** | 「Wave 8C §2.2 的 Ω=2 价格表可直接引用」 | **有 bug，已修正**。`marker_price` 在平衡带 `p = q`（`p²`）时把 `λ_p` 计了两次（除数 `p` 在 `p²` 中只出现一次）。修正后（R=8→64）GPY-1 ℓ² 价格 `0.4950 → 0.5756`、`0.6684 → 0.6892`；纯 Möbius `1.0000 → 0.7906 / 0.9309`；带符号 `−1 → −0.625 / −0.867`；abs1 `1.6060 → 1.5116`、`1.3720 → 1.3472`。距 `σ₂*` 差 `23.4×`（最好，R=8）–`61.4×`（abs1）。TRAP 在实测带符号价格 `−13/15` 下仍 FEASIBLE（`balance = +64688379639/312500000000`）；Ω=3 价格并非统一 `−2`（`w(30) = w(42) = −1`、`w(70) = w(105) = −2`）。**定性结论不变** | ⚫ 工具 v1.1.0 + Lean `Price.lean` 精确除数和独立复算 | 已修正；引用 Wave 8C §2.2 数字时须用本表 |
| **9C-N1**（正面） | **第五套零 Mathlib / 零 `sorry` Lean 4 库 `signed_sieve_cert`** | 69 条 `#print axioms` 仅标准三公理（`propext` 52 / `+choice+Quot.sound` 5 / `+Quot.sound` 4 / 无公理 8），禁用词 0 命中，5 条负向测试全部 exit 1 + `is false`；T1 精确拟多项式分解（4 个标记 × `1 ≤ n ≤ 48` + 逐对格点余项证书 + 双重和展开 + 周期性）、T2 价格矩阵（6 个标记全部 `> σ₂*`、`> 23·σ₂*`、`> 575/1000`）、T3 M1′ 均方隐形（`Σ shift·100 < 85·Σ W`）vs 逐点过冲（`n = 16` 处 `> 200%`，逐点/L² `> 2.38`）；**构造性** `slot_flip` / `two_flip` / `flip_energy` 对一切 `n` 与翻转表成立；`Cert.lean` 在核内重新导出每张表（含机器定义的二进制 GPY 标记） | ⚫ 内核 + Python 复算 | 可复用的「带符号筛权」证书语言；`verify_all.py` 一键回归 |
| **9C-N2**（正面） | **`θ_I` 地形图与文献水平对照表 + 归属纠错** | `θ_I^req` 分位数 / 等值线 `λ = (μ − 1/16)/θ` / 累积收益曲线 / 双参数权衡直线；文献归属纠错（`66/107` = Lichtman `2309.08522`；`3/5` = Maynard `2006.07088`；`1/2+1/66` = Wright I `2604.25177`；`207/389` = Pascadi `2611.34917`；Polymath8b 光滑 `1/2 + 7/300`） | ⚫ + 🟢 摘要 / 全文核对 | 任何新分布水平结果可直接代入 `kloosterman_fraction_budget.py --theta-i` |

**Wave 9C 一句话总结**：第五套零 Mathlib Lean 库 `signed_sieve_cert` 建成并入一键回归（69 条定理仅标准公理、5 条负向测试全被拒、构造性翻转恒等式对一切 `n` 成立），顺带修正了 Wave 8C 实验台 `p = q` 重复计数的价格 bug（定性结论不变：Ω=2 价格 Θ(1)，差 23×–61×）；`8C-N2` 的系统结论是**单参数 B13 剥离下 `0/3,066`，差 3.48–3.68 个百分点**，而且差的不只是数值——文献里所有 `> 1/2` 的分布水平都是**素数**的，而 `w_g` 是**负的 Selberg 筛权**，其水平 `> 1/2` 属于 Möbius 型权的 EH 型陈述（奇偶障碍意义下线性筛方法给不出）；双参数光滑剥离给出精确权衡 `θ_I + θ_smooth ≥ μ/λ`（`θ_smooth = 66/107` 时 BV 开 2,856 格、`66/107` 开 3,061 格），但瓶颈随之移到「剥离是否免费」这个真正的未解环节。

## 26. Wave 11A 新增（2026-11-30 · `job_f56d127c_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE11A_PATROL_AND_PRESCRIBED_CHEN.md`（第 11 轮全网广度深潜巡检 × `ChenPrescribedProgressions` / `Refutedc1688472446b3e54b1bbea3` / `9ed9c82` L1+L3 审计）；审计脚本 `workspaces/job_f56d127c/job_f56d127c_att_1/work/scripts/{closure_scan,show_closure,dep_trace,closure_dep_trace,primorial_tail_check}.py`，数值复核 `work/audit/primorial_tail_check.txt`。
> 先验检索：arXiv `list/recent` + RSS + API（6 组，5 组被 429/503 限流）、Zenodo（8 组）、MathOverflow StackExchange API（7 组）、Tao 博客 feed（3 组）、GitHub REST（20 组）。Lean Zulip 本轮**未取得**（API 401）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **11A-E1** | 「**冻结裙带上的哥德巴赫积分是 `o(n)`**」——即父 Cut `Cutfdfa1293b57603c4da6bfd99`（18 行、2 子题）的子题 1：`∀ε>0 ∃K ∀n≥K 偶数，\|Re∫₀¹ 1_{frozenSkirt n}(t)·S_n(t)²e(−nt)dt\| ≤ εn`，`frozenSkirt X = ((arcs U wide \ arcs U narrow) \ (arcs Q wide \ arcs Q narrow)) ∩ arcs U near`（`U=⌊X^{1/3}⌋`、`Q=log₂²(X+2)`、宽弧半径 `256·U·Q/(qX)`） | **假——但只差天文小常数**。`b38e6fa` 的形式化反驳：取 `N=3·2^k`、`P=primorial((log N)^{1/10})`；`1/φ` 加权除数质量 `Σ_{d\|P} 1/φ(d) = P/φ(P)` 中**分母 `> log⁴N` 的尾占正比例 `c`**，这些弧（`log⁴N < q ≤ P ≪ N^{1/3}`）**几何上全在裙带内** ⇒ 网格 `G ⊆ [X, X+N^{9/10})` 上的裙带傅里叶均值 `≥ (c/2)N`；再经「运动引理」（裙带对称差能量 `o(N)`）与「换波引理」（截断 `N→n` 只改 `16N/log⁸N`）搬到 `(n,n,skirt n)`，与 `≤ εn` 矛盾。**我方三层独立复核给出 `c ≈ 10^{−75}`**：`log₁₀(tail/M)` = `−88.2`(y=300) / `−81.7`(500) / `−78.3`(10³) / `−76.5`(2·10³) / `−75.3`(5·10³) / **`−74.7`(10⁴)**，鞍点（Chernoff）上界 `−72.8`；解析极限 `t* ≈ c*/log y`（`c*` 解 `40c² = e^c(c−1)`，`c* ≈ 5.61`）给出率 `I → 175.2`，即 `tail/M → e^{−175.2} ≈ 10^{−76.1}`。**推论**：① `≤ C·n` 为真；② `o(n)` 为假；③ **`≪ n/log^A n`（任意固定 `A`）同样为假**；④ 全部内容只在 `y=(log N)^{1/10} ≥ 250`（`log N ≥ 9.5×10²³`）的非空区，无任何可计算数值足迹 | ⚫ Lean 源码（`Refuted…lean:16356 / 14245 / 13148 / 12851 / 10440 / 14237`）+ ⚫ 精确有理 / 对数空间 DP / 鞍点三层复算（`primorial_tail_check.py`） | 若把结论改成带常数的 `≤ C·n` 或 `≤ c·n`（`c` 显式依赖 `n` 的素因子结构），或把主弧宽度提到 `Q ≫ exp((log N)^{1/10})` |
| **11A-E2** | 「`Refuted` Cut 的反驳是无条件结论，可直接引用」 | **不成立**。闭包 17 模块 / 207,098 行（扫描 205,042），0 禁用构造；`refutes_frozen_near_skirt` 跨模块可达 3,108 个声明（`ShortProgressionsMeanTheta` 832、`EstermannAlmostAllPolylog` 432、**`FrontierNoSiegelZero` 382**、`MajorFixed144` 243…）。**11 跳真实链**：`refutes_frozen_near_skirt:16356 → frozen_near_exact_of_motion:14296 → not_frozenSkirt_small_of_moving:14245 → eventually_exists_frozen_target_of_tail:13148 → eventually_frozenSkirt_complement_mean_le:12851 → :11792 → :11625 → :11522 → :8536 → :489 → :345 → primitive_low_gap:24`（`:30` 逐字 `obtain ⟨cReal, hRealPos, hReal⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`）。即「裙带 `o(n)` 为假」只在**无 Siegel 零点**前提下被证出 | ⚫ 跨模块 `closure_dep_trace.py` + 文件内 `dep_trace.py` | 同 9A-E1 / 10A-E6：NSZ 被独立评审 / 给出显式常数 |
| **11A-E3** | 「`ChenPrescribedProgressions`（`31688da`）是 100% 无条件定理 / 带来新的解析输入」 | **前半不成立、后半不成立**。① 形式上零假设形参（闭包 11 模块 / 178,616 行，12 类禁用构造 `{}`，`#print axioms` 0 次，`GRH` 14 次全是 `section GoldbachGRH…` 标识符对），但 **11 跳链**到 `Taskbce67:17869 nonprincipal_log_region`（`:17873` 真实 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`，sha256 `bdc406db680a0d18…` = Wave 7A–10A 同一份）；② **闭包与 `ChenSparseCubicTargets` 是同一组 10 个上游模块**（真实 176,646 行），**零新解析**——新增 1,970 行全部是剩余类掩码的组合/傅里叶机械；③ 实际 `δ = κ/2 ≤ 1/8`，基准是候选数 `X/d`；④ 结论仍是「两陈素数之和」，`Ω(p+2) ≤ 2 → 1` 的奇偶墙原样存在，对逐点 1+1 无推进 | ⚫ 闭包扫描 + 跨模块 `dep_trace`（3,858 可达声明） | 与 9A-E1 / 10A-E6 同：NSZ 独立评审；或把「陈素数」换成「素数」并解决奇偶墙（不可能） |
| **11A-E4** | 「`9ed9c82` 的 a-和 Ramanujan 工具 / 主弧全展开包含非平凡的主弧奇异级数或 Ramanujan 和新工具」 | **不成立——纯恒等式 + 三角不等式**。`ResidueASumRamanujan.lean`（286 行）只做 `Σ_{a∈(ℤ/q)*} e((r+s)a/q) = c_q(r+s)`（Ramanujan 和的**定义**）+ 对角 `c_q(2r)` / 非对角拆分 + `‖aSum‖ ≤ φ(q)·(Σ_r‖Sres_r‖)²`（三角不等式；docstring 明说非对角「没有证明抵消」）；`MajorArcTotalExpansion.lean`（453 行）只把主弧积分**精确地**写成各弧剩余类展开的有限和 + 未裁剪版的两个边界积分 + `‖majorU‖ ≤ 4Q²/n·(Σ\|u\|)²`。闭包 8 模块 / 2,451 行、只依赖 Mathlib、0 禁用构造。真正的 Ramanujan 和工具是同日的 `eaea817`（`c_q(1)=μ(q)`、除数展开）与 `d560cb8`（`\|c_q(k)\| ≤ (q,k)`），仍是教科书内容。**文档 off-by-one**：commit 说「twenty-three tool modules」，笔记表格实际 22 → **24** 行 | ⚫ 源码逐条核对 | 无（工程重构；引用时不得当作新数学） |
| **11A-N1**（正面） | **指定等差数列掩码三件套**（`ChenPrescribedProgressions:95-388`，全部无条件、纯组合/傅里叶） | ① `affine_card` / `affine_admissible` / **`affine_density`**：`density (affineForbidden R a d) y = ∏_{p ≤ y, p ∤ d}(1 − localMass R p)`——等差数列上的筛密度精确公式；② **`fourier_mask`**：`FourierBound S f M → FourierBound S (mask d r f) M`（掩码写成 `1/d·Σ_j e((n−r)j/d)`）；③ **`l2_conv_bound`**：`sup_x‖Σ_{n∈I} u n e(nx)‖ ≤ M ⇒ Σ_{T ≤ 4N}(u∗g)(T)² ≤ M²·Σ_{n∈I} g(n)²`（Parseval）；④ `lower_sieve_pair_asym`（掩码后的非对称下筛逐点不等式）、`rank_sum`（二进分层几何级数）、`log_power_le`。**迁移判定**：可直接用于我方 Linnik–Goldbach / B13 / `signed_divisor_sieve_lab` 的「指定模数」版本；**不改变任何预算符号**（与 8C / 9C 一致） | ⚫ 源码 + 闭包（无 NSZ 依赖） | 直接复用 |
| **11A-N2**（正面） | **primorial 尾质量三层复核 + 「`∀ε` 极限陈述的脆弱性」教训** | 给出 `tail/M → e^{−175.2}` 的解析极限与 `c ≈ 10^{−75}` 的可用常数；并验证 `Σ_{q\|n} 1/φ(q) / 𝔖(n) → 1`（`1.0355` @ `n=210` → `1.0056` @ `n=7420738134810`）。**新伪命题类型入图谱**：「`∀ε>0` 的 `o(·)` 陈述被一个正比于主项、系数天文小（`10^{−75}`）的贡献杀死」——与奇偶墙无关，根源是**奇异级数在 primorial 目标上的尾**（经典截断误差界 `Q^{-1+ε}Σ_{d\|n} d^{1−ε}/φ(d)` 对 primorial `n` 无用，真值 `≈ e^{−175}·𝔖(n)`） | ⚫ 精确有理 + 对数空间 DP + 鞍点 | 我方任何「`o(·)` / `∀ε`」形式的中间断言都应先问「有没有一个天文小但正的贡献」 |
| **11A-N3**（正面） | **第 11 轮巡检的可操作情报** | ① **Visio PR #17（Qmhou，12:26）首次给出「全库从源码构建成功（2h35m35s）+ 公理检查 + `leanchecker` 回放」全通过的第三方复现**——更新 Wave 9A「无一完成全量构建」；② **PR #18（SomeoneKong，12:55）无条件有限证书 `1+4` 到 `4.352×10¹⁹`、`1+14` 到 `4.56×10⁶⁵`**（1,306 处 `decide +kernel`、无 `native_decide`；轮模 `30030` 十二基类固定素数表 + Kuhn–Richert 型正权），拼接得（GRH）全体偶数 `1+4`；③ **`goldbach-proofs` issue #6797（13:58）给出 `L-goldbach-mertens-mid-range-bjv16` 的反例 `x = 22026.5`**（`M0 = 0.2614972128476427837554268386…`，违反余量 `> 1700×`）——**与我方 `job_r11/r13/r15/r17/r19/r21/r23_mertens_*` 同族，建议直接引用其三点先验**（`x ≥ exp 10` 的下界、`Finset.range (Nat.ceil x)` 与 `∑_{p ≤ x}` 的等价、`M0` 的级数解释）；④ **我方 hub `CappuChira/goldbach-1plus1-research` 于 13:34:40 CST 公开**；⑤ arXiv 闭馆系感恩节长周末（最新公告日 11-26，RSS 空），**下一公告预期 12-01 09:00 CST**；⑥ `polymath8b.wordpress.com` **已被 WordPress 接管**；⑦ Zenodo 被单一作者批量灌水（11-30 06:05–06:06Z 每分钟数条），关键词检索需加 `created:[…]` 过滤 | 🟢 HTTP 抓取 + 🟢 API | 直接可用 |

**Wave 11A 一句话总结**：13:53–13:55 合入的两项里，`ChenPrescribedProgressions` 把「指定多项式对数模数 + 指定剩余类」写进了陈氏定理的例外集（`δ ≤ 1/8`，基准 `X/d`），但**闭包与三次版完全同构（零新解析）、实质条件于 NSZ**；`Refutedc1688472446b3e54b1bbea3` 则用 primorial 除数质量尾**反驳了「冻结裙带 `o(n)`」**——我方独立复核确认它**确实是假命题，但只差 `10^{−75}·n`**（`tail/M → e^{−175.2}`），这是「`∀ε` 极限陈述被天文小常数杀死」的新类型，教训是我方任何 `o(·)` 中间断言都必须先排查这类正比贡献；`9ed9c82` 是纯恒等式/工程重构（无新奇异级数、无 Ramanujan 和新工具）；巡检侧最重要的三条是 Visio 首次全量构建复现（PR #17）、`1+4` 到 `4.352×10¹⁹` 的无条件有限证书（PR #18）、以及 Mertens 中段任务的现成反例（issue #6797）。

## 27. Wave 11B 新增（2026-11-30 · `job_83fb47ae_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE11B_SIEVE_EXPONENT_LP.md`；工具 `tools/sieve_exponent_lp.py`（2,869 行纯标准库，`--selftest` 34/34 全绿）；实验产物 `experiments/wave11b_{familyA,familyB,familyC,familyD,model_example,selftest}.{out,json}`、`experiments/wave11b_b13_hardcore.svg`、`experiments/wave11b_lean/`（16 份正向 + 27 份负向 Lean 4 证书）。
> 先验检索闸门：arXiv（`2112.02722` = Brady《A Semidefinite Framework for the Sieve》——SDP/连续权函数层面，非指数空间；其余 5 组「sieve × linear programming」检索 0 命中）、MathOverflow API（2 条无关）、GitHub 仓库检索（`total_count = 3/0/0`，全部无关）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **11B-E1** | 「只要把 Type-I 分布水平再抬高一点，就能打开 B13 硬核」 | **不成立**。连续下确界 `θ_I ≥ 333/511 = 0.651663`（Charnes–Cooper 线性分式 LP + 对偶证书，绑定行 `μ ≥ 127/256`、`s ≤ 1/16`、`λ ≤ 511/768`），已知最高 66/107 差 `1905/54677 = 0.03484`；七档已知水平（含 5/8）**全部开 0/1,812 格**；覆盖 LP（`max Σz_c, Σw_c z_c ≤ B`）预算 1.0 也只开 `22.465/3,066` 格（边际影子价格 `1/w = 20.18`）；且 3,066 格中 **1,254 格在最大剥离后行界仍 ≥ 1**（`2λ+3μ > 1457/256`），与 Type-I 水平无关 | ⚫ 精确有理 LP + 内核证书 `wave11b_A2_b13_prime.lean` | 只能走「双参数光滑剥离 + CRT 相位」（11B-E2）或全新 Kloosterman 分数估计 |
| **11B-E2** | 「双参数光滑剥离已被 LP 证明能打开硬核」 | **不成立（模型内的条件结论）**。LP 只说明：**若** `q = q₁q₂` 的两参数剥离在 CRT 相位上成立（Wave 8C 的障碍），则 66/107 下可开 `3,061/3,066` 格、所需 `θ_I` 仅 `7041/54677 = 0.128774`；5/8 下仍剩 2 格。**CRT 相位本身没有证明**，`peel-two-param-smooth` 的状态标签是 `proven-level` 而非 `proven` | ⚫ 逐族 LP + 证书 `wave11b_A2_smooth_peel.lean` / `wave11b_A3_best_family.lean` | 把「CRT 相位」作为命名方法族加入模型并单独定价（`relax`），或给出双参数剥离的相位引理 |
| **11B-E3** | 「初等链（Bessel + sup×L² + Vinogradov）配一个足够好的分布水平就能把例外集压到 `X^{0.4}`」 | **不成立**。反事实反演 D2(b) 的 Farkas 证书：任何 `θ_I ≤ 1` 下初等链的**绝对地板是 `t ≥ 1/2`**（`θ_I = 1`）；`loss` 参数显示「初等链 + Lichtman 水平」只有在 `loss < 18/25 − 74/107 = 76/2675 = 0.02841` 时才优于已证实纪录 `18/25`（Pintz–Zhao） | ⚫ 不可行证书 `wave11b_D2b_chain_infeasible.lean` | 目标是「四次矩节省 `d4` 的新引理」或新终端界，不是分布水平 |
| **11B-E4** | 「Ramanujan / 超越 √x 的分布水平能把 (1+a) 闭合到 1」 | **不成立**。`T_*(θ) = 5/8 − θ/6 ≤ 5/8`（`7/64 → 233/384`，`0 → 5/8`，联合 LP 复现），价格地板 `k ≥ 6.4`，`a* ≥ 1.720457905`；`a = 1.5` 在任何水平下不可行（`T_req = 4 log 2/d = 1.321314 > 1`，Farkas 证书）；**完整 Elliott–Halberstam（`T = 1`）也只给 `a ≥ 1 + exp(−d/4) = 1.591798388`**；`a = 1` 需 `κ = ∞`（`κ ≥ 1` 已不可行） | ⚫ 证书 `wave11b_B1_*.lean`、`wave11b_B3_*.lean`、`wave11b_B5_infeasible_kappa1.lean`、`wave11b_D3_a_3_2_infeasible.lean` | 只能靠破奇偶的 `d`（Track A），不是分布水平 |
| **11B-E5** | 「任意规模的 LP 都能发射单文件 Lean `decide` 证书」 | **不成立（工程边界）**。实测内核成本：Int 检验 20×20 ≈ 4 s、50×50 ≈ 220 s；`>10⁴` 项列表字面量在 **elaboration** 阶段 `maxHeartbeats` 超时（`Array`/`List.getD` 嵌套查找是主成本，稀疏/树编码未实现）。发射器默认 `m·n ≤ 4,000`，超出时报错 | ⚫ 本机基准 `C:/temp/w11b_bench` + 发射器保护 | 实现稀疏 cell + 树编码向量，或对大 LP 改用「精确有理对偶复核 + 逐格小证书」 |
| **11B-N1**（正面） | **新工具 `sieve_exponent_lp.py`：指数格 LP × 方法族准入多胞形 × 零 Mathlib `decide` 证书** | 纯标准库 2,817 行；`--selftest` 34/34（含 3 正向 + 1 负向内核检查）；两阶段 Bland 单纯形（精确 `Fraction`）+ **强对偶 / Farkas / 回退射线**三类证书 + **Balas 析取壳**（30 组随机实例验证壳最优 = 各支最小）+ **Charnes–Cooper** 线性分式目标 + 精确顶点枚举 + 反事实反演（可松弛行 + 影子价格 + 闭合法多面体顶点）；发射的 `.lean` **自包含**（不 import 任何模块），主定理 `lp_optimum / lp_infeasible / lp_unbounded` 只依赖 `[propext, Quot.sound]`；16 份正向证书 `exit 0`，27 份篡改副本全部被内核拒绝 | ⚫ 全部产物在 `experiments/wave11b_*` | 直接用于任何新预印本筛法架构的「一晚定价」与准入缺口报告 |
| **11B-N2**（正面） | **四族一键复现 + 三个新定量结论** | ① B13 硬核 3,066 格中**仅 1,812 格可被剥离账本打开**（新）；② 双参数光滑剥离在 66/107 下开 `3,061/3,066`（CRT 相位是唯一缺口，精确到格）；③ 「完整 EH 也只给 `a ≥ 1.591798388`」与「初等例外集链的绝对地板 `t ≥ 1/2`」两条**新负面结论**均带 Farkas 证书；④ 反事实反演给出 B13 角点最便宜闭合法代价 `635/27392`（剥离上限 `1/16 → 2347/27392` 或 Type-I 水平 `66/107 → 333/511`，行账本影子价格 0） | ⚫ 报告 §4 | — |

**Wave 11B 一句话总结**：把 Wave 10A §5.3 的方法论提案落地为 `tools/sieve_exponent_lp.py`（指数格精确有理 LP + 方法族准入多胞形 + 线性分式目标 + 顶点枚举 + 反事实反演 + 自包含零 Mathlib Lean 4 `decide` 证书），`--selftest` 34/34、16 份正向证书仅标准公理、27 份负向证书全被内核拒绝；四族实验复现了 `T_*(θ)=5/8−θ/6`、`θ_I ≥ 333/511`、`t ≥ 18/25` 等既有结论，并给出三条新的精确定量边界（硬核 1,812/3,066 可开、双参数剥离 3,061/3,066、完整 EH 只到 `a ≥ 1.5918`）与两条带 Farkas 证书的不可行宣言（`a ≤ 3/2`、`t ≤ 2/5` 的初等链版本）。


## 28. Wave 11C 新增（2026-11-30 · `job_51603f0a_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE11C_GWX_2611_AND_JOINT_FLUCTUATION.md`；脚本 `explorations/scripts/wave11c_gwx_mechanism.py`（16/16 自检）、`explorations/scripts/wave11c_joint_fluctuation.py`（34/34 自检，扩展 `tools/hlc_z_conjugacy_lab.py`）；产物 `experiments/wave11c_{gwx_mechanism,joint_fluctuation}.{out,json,svg}`。
> 先验检索：arXiv API 4 组（`resultant × function field` 877 条仅 `2611.18825` 相关；`two-point × Möbius` 14；`Chowla × linear forms` 3；`signed × cohomology × sieve` **0**）。全文抓取：`2611.18825`（HTML 1.6 MB / PDF 772 KB）、Sawin–Shusterman `1808.04001`（HTML 958 KB）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **11C-E1** | 「把 Gou–Wang–Xu `2611.18825` 的**结式补集带符号上同调**机制移植到 ℤ」 | **四步全断**。F1 自由度：`w` 有 `L` 个自由系数、遍历 `𝔸^L` 全部点、`Disc_T(f_i)` 非平凡；ℤ 上 `V` 是单个整数、`Disc_V(aV+b) = 1`，符号层平凡。F2 迹函数：`μ(f) = (−1)^{deg f}χ_2(Disc f)` 是 Frobenius 迹；ℤ 上 `1/ζ(s)` 的系数对象无限维（`ζ` 无穷多零点），无有限维 Lefschetz。F3 解耦：`f = aV+b` 的导数是常数，`Res(f, g) = g^{deg f}` 不含 `V`。F4 完备化：区间和的完备化只剩 Burgess，双线性型 `Σ_V μ(C(V))μ(Z(V))` 无界（Wave 7A/8C：3,066 硬核格开 0 格） | ⚫ 脚本 1 [Z4]（四步判据）+ [G3][G4] 有限模型 | ℤ 上「平方自由」的几何对应物（判别式补集 → 结式补集的 ℤ 类比），或 B13 硬核级双线性 Möbius 界 |
| **11C-E2** | 「构造整数多项式 / 模 `m` Sylvester 结式（`Res(f,g)`）产生**新的有限检验不变量或替代筛法**」 | **代数层逐字成立、分析层无新内容**。`Res_V(C,Z) = Qz_0 + Bu = N`、`Disc_V(C·Z) = N²`、`N² − 4QB·C(V)Z(V) = (N − 2Bu − 2QBV)²`、`(C,N)=1 ⇒ gcd(C,Z) = 1`（18 组 `(N,B,Q)` × 200 个 `V`，0 违例）——但这恰是**经典 Type-II 参数化**；mod-`m` 完全和 = 经典奇异级数 `m·Π_{p|m}(1 − 2/p)`（9/9 精确），无符号、无相消；`F_p[T]` 提升（[Z5]：`f_1 = w + T^L`，`f_2 = N − T^L − w`）保留代数、丢掉几何 | ⚫ 脚本 1 [Z1][Z3][Z5] | 需要一个 ℤ 上非平凡的「判别式」对象（`V`-线性族的判别式恒为 1） |
| **11C-E3** | 「`T1`（哥德巴赫和涨落）与 `T2`（小除子双线性余项）**负相关 / 相干抵消**，可据此闭合单侧目标 `Z ≤ (1−ε)G`」 | **不成立**（`N ∈ [10⁵, 10⁵+800)`，400 个偶数，α ∈ {1/2, 0.55, 0.6, 2/3, 3/4, 0.9}）：联合变量 `y = x2 − x1` 的 `Var(y)/(Var x1 + Var x2) = 1.05–1.08`，`Corr(x1,x2) = −0.08…−0.15`；真 `μ` 的余量 `slack = 0.144 → 0.873`、失败 0/400 | ⚫ 脚本 2 [J1] | 非线性信息（Type-II 双线性 / Λ–λ 相关） |
| **11C-E4** | 「**低模（`k ≤ K0`）统计量**可作为区分真素数与 `M1′` 的结构性特征」 | **有限数据里能，但检测的是代数恒等式而非低模解析性质**。`k = 1` 带精确相消；`k ≥ 2` 带的 `M1′` 信号由确定性位移 `−(C*−C)/φ(k)` 主导（来源：逐点卷积恒等式 `C(N) = (μ∗Λ)(N)` 被 `μ*` 违反），`K0 = 3` 即 SNR ≈ 17；去掉位移后的双线性余项逐带 SNR 仅 `0.01–2.5`。要证明真 `μ` 的部分和 `Z_{≤K0}` 小 = **固定小模数、哥德巴赫移位的 Möbius–Λ 相关**（HLC at shift N 的模数限制版），开放 | ⚫ 脚本 2 [J4]（60 个 `N` × 11 个模数） | 证明固定模数的 HLC at shift N；或给出不依赖逐点求值的低模判别器 |
| **11C-C1**（纠错） | **Wave 9B 命题 9B.1 / 死路 9B-E1 撤回** | `inf a* = −0.2034`（α=1/2）是**归一化伪影**：用原始 `T2` 的窗口均值除以逐 `N` 的 `𝔖(N)N`，而窗口内 `𝔖(N)N` 变化 **3.251 倍**（`132,073 → 427,316`），最坏点 `mean(T2)/(𝔖N) = 1.42`（应 `≈ 0.95`）。逐 `N` 归一化后 `min b* = +0.0552 / +0.0795 / +0.1152 / +0.1877 / +0.3363 / +0.7955`（α = 1/2 … 0.9），且窗口内 `sup x2 < min b*`（比值 `0.75 → 0.07`）——有限数据与「`x2 ≤ c` 型 T2-单侧常数定理（`c ≤ 0.055`）」**相容**。Wave 9B [I2] 表中 `rms f`（`0.3195 → 0.0325`）、`sup f`（`0.4093 → 0.0416`）、`L∞/L²`、`slack`、L² 例外密度、`α_c ≈ 3/4` 同期失效；`M1′`（`T2* = T2`、`Z*/G`）、标记 [I6]、Ω=2 价格、Part II（ND1–ND4、ZT-1/2/3）不受影响 | ⚫ 脚本 2 [J1b]（Wave 9B 公式复现 `−0.2088` @ 400 个 `N`） | 目标 (★) `y ≤ b*(N)` 是逐点陈述；`b*(N)` 通过单系数 `C(N) = (μ∗Λ)(N)` 与哥德巴赫和依赖 `N`（`N ~ 3·10⁴` 时 `min b*` 在 α ≤ 0.6 变负） |
| **11C-N1**（正面） | **GWX 机制的可复算有限模型**（`wave11c_gwx_mechanism.py`） | ① `(7.6)` 参数化在 `q = 3,5`、`d = 6..8` 共 **1,019 组**上逐位双射，结式恒等式 / 互素性 / 次数条件全成立；② 命题 7.3 完全和 `|S|/q^{L/2} ≤ 1.79`（30 行，`q = 3,5,7`，`L ≤ 5`）；③ **带符号上同调消失的精确有限影子**：纤维迹和 `T(w) = Σ_v χ_2(Π Res(f_i, f_i' + a_i v))` 在 8 族上**逐点等于** `Π_i Π_{P|f_i} q^{d(e−1)}(q^d − 1)[e 偶]`，即非平方即零（0 违例）；④ Stickelberger `μ(f) = (−1)^{deg f}χ_2(disc f)` 与 `Res(f,f') = ±disc f)` 706 例 0 失配；⑤ 函数域对抗者 `ν` 在同一个完全和里**可见**（`q = 7, L = 4`：`S(ν) = 369` vs `S(μ) = −3`，`q^L = 2401`） | ⚫ 全部产物在 `experiments/wave11c_gwx_mechanism.*` | 可作为任何新函数域筛法机制的单元测试台 |
| **11C-N2**（正面） | **联合涨落实验台 + 低模相干边界**（`wave11c_joint_fluctuation.py`） | ① 精确改写 `Z ≤ (1−ε)G ⟺ y := x2 − x1 ≤ b*(N) = (1−ε)(1−𝒜) + m1 − m2 + C(N)T_N(K)/(𝔖N)`；② **`T2` 的涨落是低模函数**：`1_{p|N}`（`p ≤ 31`）解释 `R² = 0.9414`（单特征 `𝔖(N)/⟨𝔖⟩ − 1` 给 `0.9097`），残差 rms `0.0079` **小于**哥德巴赫涨落 `x1` 的 rms `0.0171`；`x1` 的 `R² ≤ 0.088`；③ `Z` 在 k-分解下低模主导：`corr(Z_{≤7}, Z) = 0.80`、`corr(Z_{≤30}, Z) = 0.94`（α=1/2）；④ 模数段分解：`k = 1` 段的 `T2` 恰是 `log K·C(N)`（120 个 `N` 中符号翻转 62 次） | ⚫ `experiments/wave11c_joint_fluctuation.*` | 复用于任何单侧条件定理的检查 |
| **11C-N3**（正面） | **新条件性 1+1 / HLC 路径登记（🟠 未评审、AI 辅助）** | Gou–Wang–Xu `2611.18825`：**定理 1.1**「Dirichlet GRH + `RCD(ω_D)` ⟹ `Σ_{m+n=N} Λ(m)Λ(n) = N𝔖(N) + O(N^{1−ω_D+ε})`」；**定理 B.2**「平方扭倒数比值猜想 ⟹ 固定移位两点 Möbius / Liouville 相关幂节省」。机制 = **奇偶扭 `(3.3)`**：带 `χ(−1)` 的特征平均由两个**无扭**比值平均经函数方程解 2×2 线性方程代数地恢复（系数 `(h_0+h_1)/(h_0−h_1) = −cos(π(a−b)/2)/sin(π(a+b−1)/2)` 的指数增长由有理 Mellin 权 / 整函数测试吸收） | 🟠 预印本（GPT-6 Pro + SAIR Open Math OS 辅助，未评审） | 独立评审；或 Ratios 猜想的任何无条件进展 |

**Wave 11C 一句话总结**：`2611.18825` 的「结式补集」在函数域里消掉的是**长除子（Type II）双线性 Möbius 和**（`μ` 是判别式补集上秩一层的 Frobenius 迹、`w` 遍历仿射空间全部点、导数被辅助变量解耦后纤维上同调在非平方轨迹上消失）——这在 ℤ 上的投影**代数层逐字成立**（`Res = N`、`Disc(CZ) = N²`）但**分析层四步全断**（自由度 / 迹函数 / 解耦 / 完备化），且被消掉的那一项恰是 ℤ 的 Type-II / B13 硬核；联合涨落侧，**`T1` 与 `T2` 不相消**（方差比 1.05–1.08）、**`T2` 的涨落 94% 是 `N` 的低模算术函数**、**`M1′` 的低模信号本质是卷积恒等式 `C = μ∗Λ` 的失效**（代数而非解析），并**撤回了 Wave 9B 的命题 9B.1 / 死路 9B-E1**（归一化伪影：逐 `N` 归一化后容许常数在所有截断下为正）。


## 29. Wave 12A 新增（2026-11-30 · `job_71c3b750_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE12A_MIGRATED_6782_AND_VISIO_K2_FIX.md`（含全部 file:line 与复跑命令）；脚本 `workspaces/job_71c3b750/job_71c3b750_att_1/work/scripts/{scan_migrated.py,scan_hits.py,match_visio_snapshot.py,import_closure.py}`；原始扫描 `work/scripts/{scan_migrated.json,src_hits.tsv}`；子代理报告 `work/subagent_reports/{visio_pr20_pr21.md,gp_recent_prs.md}`。**本轮未做任何 Lean 构建**（L2 一律"未复现"）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **12A-E1** | 「把 `lsernau/grh-lean` 的**无条件 GRH 形式化**当作既成事实，用它把 Visio k2 的 1+2 变成无条件」 | **未评审 + 公开争议，不得升级为事实**。`lean/Migrated/lsernau/grh-lean/grh_show_term` = 803 模块 / 480,103 行，`import Main` 闭包 803 个本地模块、0 `sorry` / 0 `axiom`；README:5 "The proof is Levent Alpöge's, with Claude"；唯一来源是一页公告 `alpo.ge/remark.pdf`（"I **believe** I have, working with Claude, discovered a proof of the Riemann Hypothesis… formalized without assumptions"）；上游**自述** L2（v4.35.0，24 GB / 1–2 h@12 核）、L3（Comparator v4.35.0）、L4（nanoda / con-leche / con-ron 接受 `leanexport`）——**迁移到 4.36.0 后 L3/L4 未重跑**；`lsernau/grh-lean#4`（open，6 评论）指控"重命名变量以隐藏循环论证（`h = h` / `MAINHEIGHT`）"，**无内核级反例、也无同行评审**。`Adapter/GRH.lean` 已用它兑现 `PlattGRH` / `FiniteRH` → 三元哥德巴赫（`ternary_goldbach_of_grh` 仅剩 `BinaryGoldbachInput`） | ⚫ 全树静态扫描 + `remark.pdf` 取文 + issue #4 原文 + GitHub repo 元数据（2026-11-25 创建，单 commit `72fead102f`） | 独立 L2（≥24 GB / 1–2 h@12 核）+ L3（Comparator，README 称 64 GB / 数小时）；或人类数论学家审 `New/Reduction/MainInequality.lean` → `OneSidedBound.lean` 主不等式路径 |
| **12A-E2** | 「`#6782` 的 `lean/Migrated` 里有可直接搬用的 1+1 / 例外集幂节省 / 新筛法下界」 | **没有**。7 个子项目全是既有结果的迁移或形式化：Visio k2/k3/k4（GRH 条件 1+2 / Ω≤3 / 1+4）、subfish 无条件陈氏 1+2（存在阈值）+ Li–Liu 1+1.9 + Wu 1+1.8938、calr3 Helfgott 三元哥德巴赫、lixiang90 经典解析数论库（例外集只到 `O_A(N/log^A N)`，0 `Premise` 结构）、`abc/` 是 IUT4/abc 方向（与哥德巴赫无关）。`Adapter` 只做 GRH → Platt/FiniteRH → 三元哥德巴赫，**不把 GRH 接到 1+2**（k2 import 闭包实测只有 2 个模块，不含 `Main`） | ⚫ 逐子项目主定理签名核对（§1.6 表） | — |
| **12A-E3** | 「`lean/Migrated` 可以直接 `lake build` 复现」 | **不能**。`Adapter` / `grh_show_term` 的 `packagesDir` 指向主仓 `lean/.lake/packages`（不在快照内）；`Adapter` 的 `RSBounds` 依赖路径落在 gitignored 的 `calr3/ternary-goldbach/.lake/packages/`；`grh-compact_show_term` **无 `lakefile.toml` / `lean-toolchain` / `lake-manifest.json`** 且只完成 740/795（4 个报错模块 + 55 个下游）；`Adapter` 的 7 条定理**从未被任何 CI 构建**（PR 自述 Jenkins `Lean advisory` "按预期拒绝"）。另：主仓 `lean/ResearchSupport/GRHSource`（795 文件）与 `Migrated/.../grh-compact_show_term/GRHCompact`（794 文件）**不是同一份字节**（逐文件 difflib 共 9,144 行差异：换行重排 + 4.36.0 移植） | ⚫ 14 个 lakefile/manifest 路径核对 + 两份 grh-compact 逐文件 blob/diff 比对 | 先在 calr3 侧 `lake update` 拉回 RSBounds `82d7a55`，并准备共享 `.lake/packages`（mathlib 8731 olean） |
| **12A-E4** | 「粗扫 `lean/Migrated` 的 `sorry` 就能判定干净」 | **会假阳性**。`abc/.lean-packages`（10,060 个 `.lean`，~300 MB，4 个 abc 工程全不引用）含 100 `sorry` / 271 `axiom` / 19 `native_decide` / 43 `opaque`。工程源码（19,013 个 `.lean` / 2,901,466 行）真实 `sorry` 33 处，**全部**在 5 个 `Challenge.lean`/comparator 挑战文件 + `abc/.../Prologue/Obligations/Constructors.lean` 的 4 条明示"Act2 义务"占位（只被 `Audit.lean` 引用）；`axiom` / `admit` / `native_decide` / `opaque` / `implemented_by` / `extern` / `skipKernelTC` / `maxHeartbeats 0` **全树 0**；`subfish` 的 `sorryAx` / `ofReduceBool` / `trustCompiler`（21/20/11 处）**全是审计脚本里的禁用名清单**，`partial` / `unsafe` 只在 tactic 与工具脚本 | ⚫ `scan_migrated.py`（状态机剥离嵌套注释与字符串，7 min 21 s）+ `src_hits.tsv` 108 行逐条归属 | — |
| **12A-E5** | 「`lean/Migrated/Visio-Vanitas` 就是上游 `main`」 | **不是**。7,305 条 `(path, mode, blob-sha)` 与 `feat/k2-pure-grh-v436` 尖端 **`e30b263c`**（2026-11-29）**全等**；与 `main@bf1bf3fa` 差 108 个文件（k3 的一批 `.lean` 修补、PR #13 复现报告、`CHECKSUMS.{md5,sha256}`）。`k2/Challenge.lean:49` 是 **`0 < m`**（`08193098` 之前的旧版）⇒ 合同问题成立 | ⚫ `match_visio_snapshot.py`（80 个 commit 全比对） | 升级快照时必须同步 `1 < m` 语义（同名谓词静默变强，`Iff.rfl` 对齐检查仍过） |
| **12A-E6** | 「`08193098` 的 `1 < m` 是靠新假设或旧 `0 < m` 捷径闭合的」 | **都不是**。四段各自独立闭合：小偶数 `hq.one_lt`（见证是素数）；细格由 `hsemiprime`（素数或两素数之积）`nlinarith`；粗格 `weightedChenCountStrict` **本就要求 `2 ≤ N − p`**（旧版把 m=1 项白送进 RHS，删掉只会更难）；尾段由核支撑 `supp_hi : 1 − δ < u → Φ u = 0` + 新引理 `…_of_real_le_supp` / `…_pos_weight` 推出 `p = N−1` 权重为 0 与 `0 < w p` 矛盾。**唯一新增的是数值侧条件 `hδX : 1 < δ · X_LS`**（`one_lt_fiftieth_mul_pow10`，2 个调用点均已兑现）。**但**：commit 自述 "Full build in progress"、GitHub check-runs `total_count = 0`、本轮未构建；树内仍有 25 处 `0 < m`（`…Weak` 定义 + 旧前提参数化归约 + `PureGRHShowcaseK2` 的 **20 条非主路径展示射线**），k3/k4 亦未升级 | ⚫ 19 文件 +193/−83 全 diff 逐行核对 + 调用点 / 结构字段 / 引理存在性检查（`grep` 确认 `chen_above_sqfree_const_smooth_pure_grh` 仅 2 个调用点） | 完整 `lake build`（PR #21 实测 21,731 jobs，峰值 PSS 59.1 GB，一次失控阶段 777 GB）+ `AxiomsCheckK2` + `leanchecker` |
| **12A-E7** | 「PR #20 的 `indep-verifier` 独立验证了 Our-Proof 的 1+2 证书」 | **没有**。只验 `net = budget − main − rem − endpoint > 0`（`cover.py:71`），覆盖 `189 ≤ log N ≤ 4600` 的 910 格；**不读对方任何文件**（`cover_189_4600.json` 是输出）；"net>0 ⟹ 1+2"的归约**不在仓内**（`switched.py:3` 指向不存在的 `README_indep.md`）；6 类解析输入未证（零点计数常数 `G = 8.5162` 比手稿的 12 更激进——实测两种取值证书都过，**不承重**；Mellin 核界；`W_*` 截断；`rep` 因子 3.0；格内单调性）；`(d,N)=1` 写在 `ordinary.py:4` 却**从未强制**（代码里没有 `N` 参数）；素数表 `primes.py:23` 无完整性校验；**实测 `harm.py:41` 的 pad 不是界**（Windows 上 `np.longdouble` = float64，`(19.875, 20]` 的真值低于返回区间下端 3.53×pad）；`runcover.py:20-25` 吞掉所有异常且总 exit 0；`README.md:79` 既有"结论为正确"的说法比 PR #20 自己的限制说明更强；`main.tex:305` 2,020 vs `:708` 2,019 不一致；**合并会打破 `k2/verification/v2/CHECKSUMS.md5`**（`paper/k2/main.pdf` md5 `356c5025…` → `9d65dfd9…`）；新摘要 `main.tex:147` 与 `.zenodo.json` **删掉了 `m > 0` 子句**（比定理 1.1 与两个 Lean 谓词都弱） | ⚫ 子代理独立 venv 实跑 2 格（`net` 复现到 1.3e-11 相对，非逐位）+ 910 格 JSON 程序化核对（0 间隙 / 0 `error` / Σsecs 34,729 = 9.65 CPU-h）+ `G = 12` 敏感性实测 | 对方仓 `section-4/analytic-bounds.tex` 与其 Lean 重建（`log N ≥ 4600` 与 `[42.83, 43]` 现均未覆盖） |
| **12A-E8** | 「goldbach-proofs 近期未审计 PR 里有可直接迁移的无条件引理」 | **排序（21 个 PR 全部 0 禁用构造、全部不依赖 `FrontierNoSiegelZero`）**：`#6678` `PrimeHarmonicAsymptotic`（**MIGRATE**：`e^{-18}(log y)^{-2.2} ≤ ∏_{5≤p≤y}(1−2/p) ≤ (log y)^{-1.7}` + `\|Σ_{p≤y}1/p − log log y\| ≤ 0.1 log log y`，Mathlib-only，PNT-θ + Abel）> `#6695` `GsfLogPowerLower`（**MAYBE→MIGRATE 矩层**：`Gsf z ≥ c(log z)^{2−η}`，关键观察是 `gval/Π` 恰为参数 `2/p` 的 Bernoulli 乘积 ⇒ 精确一/二阶矩 + Chebyshev 尾；常数极小、只有 `2−η`、不越奇偶墙）> `#6766`（`integral_ee` / `integral_expSum` / `intervalIntegral_re` 三条通用正交性引理，先查 Mathlib）> `#6677`（**只取** `triangle_eq_psi_sum` 恒等式；`CenteredTriangleRhBound` / `RhPsi1Explicit` 是 `N^{3/2}log²N` / `x^{3/2}/20` 的经典 RH 屏障 = 死路）> `#6706`（Büthe 首格 ψ 证书，921 模块，只作技术来源）> `#6626`。**合同点名的 `#6798` 与其孪生 `#6784` 无条件但只有 `linarith` 级参数代数，迁移价值 0**（README 自述不证 Pan–Ding 任何内容）。死路：`#6698` / `#6683`（`p + 2^a + 2^b` 而非 `p + q`）、`#6647`（"唯一剩余输入"在 GRH 下与次弧下界等价）、`#6655`（log-rank）、`#6511–#6516`（7–16 行微引理） | ⚫ 子代理逐文件读 + 两遍禁用词扫描 + 有仓内 import 的 PR 做传递闭包 | 先查我方是否已有等价 Mertens 乘积引理；矩层模板可推广到任意乘性筛权（次目标"新工具"） |
| **12A-E9** | 「`#6795` 登记的三条几乎素数命题已有完整 Lean 4 证明」 | **所指文件不存在**。三处文档声称 "Complete Lean 4 proofs are available for all three statements"，`research/gaps.json` 指向 `lean/Conjectures/Goldbach/FiniteRough{229To1303,58To316,FourFourteen}.lean`，这三个文件在 PR head 与 `origin/main` **都不存在**（`git ls-tree` 核对） | ⚫ 子代理 `git ls-tree` 核对 | 找到对应未合并 PR，或撤回该说法；**不得**把这三条命题当作已证 |
| **12A-N1**（正面） | 「PR #21（LiChenguang6）是目前对 Visio k2 最强的第三方证据」 | Rocky 8.10 / EPYC 9654×2 共享机，构建 `ea6997f5cf`，v4.36.0 + Mathlib `fc4f59e5`；`md5sum`/`sha256sum` 7/7 OK；`lake build Challenge BuchstabSwitchingK2` **exit 0 / 21,731 jobs / 6,754 oleans / 5 h 18 m**（275 个拓扑批次，峰值 PSS 59.1 GB）；`AxiomsCheckK2` exit 0，**250** 条 `#print axioms`（223 三公理、20 `[propext]`、3 `[propext, Quot.sound]`、3 无、**唯一 1 条 `sorryAx` = 挑战占位**）；`quick_verify` 4/4；`leanchecker -v …AllEvenOnePlusTwo` **exit 0**；树外环境扫描 `axiom_decls = 12` 全是 Lean 核心。未做：export + paranoid/lean4lean/nanoda、comparator。PR #17（Qmhou）独立复现同一 commit（2 h 35 m，265 条公理，`leanchecker` exit 0）。**注意**：PR #21 当前 `mergeable_state: dirty`（分支父提交是 `ea6997f5` 而非 `main`，冲突在 `k2/reproduction-reports/README.md`）；`#17/#18/#21` 全部引用旧 `0 < m` | ⚫ 子代理全文读 + 与我在 `w12a_visio` 上的 `git diff --name-only`（`ea6997f5`↔`bf1bf3fa` 的 `.lean` 差异为 0）一致 | `08193098` 合并后需重做一次（谓词已变） |
| **12A-N2**（正面） | 「PR #20 `indep-verifier` 里可吸收的工程件」 | `ival.py`（178 行外舍入区间类，可作我方 `k2/scripts/sieve_core/interval.py` 的第二实现；注意 `_c` 会把普通 float 当精确区间、`I.__init__` 不检查 `lo ≤ hi`）、`mkprimes.py`（3 s numpy 筛到 e²⁰，25,614,561 个素数）、`rosser.py`（238 行离散代价 Rosser 递推 + Bonferroni 尾，是很好的 L3 comparator 模板）、"dyadic 格 + JSONL 每格记录 `net`"的驱动模式。**不可用**：无 Lean 发射器、无精确有理路径、`net` 是浮点点值；`harm.py:40-42` 与 `rep`/majorant 常数不要抄 | ⚫ 子代理实跑 | 作为独立 comparator 的第二实现 |

**Wave 12A 一句话总结**：`#6782` 把 8 个互不依赖的 Lean 工程（工程源码 19,013 个 `.lean` / 290 万行，0 `axiom`/0 `native_decide`/33 处 `sorry` 全是挑战或明示义务占位）整树搬进了 `goldbach-proofs`，**对 1+1 的直接价值为 0**——它的全部"新"内容是一份**未评审且有公开争议**的 803 模块无条件 GRH 形式化（12A-E1），而 `Adapter` 只用它兑现了三元哥德巴赫、**没有**接到 1+2；`lean/Migrated/Visio-Vanitas` 逐字节等于 `feat/k2-pure-grh-v436@e30b263c`（`0 < m`，不是 `main`）。Visio `fix/k2-statement-m-gt-1`（`08193098`）的 `1 < m` 在主路径上**真正闭合且无新数学假设**（旧 `0 < m` 从未被当作捷径：细格/粗格的 `m ≥ 2` 早已隐含在见证结构里，只有尾段需要"核在 `(1−δ,1]` 消失 ⇒ `p = N−1` 权重为 0"这一条新论证 + 数值侧条件 `hδX`），但**无 CI、未完成全量构建**，且 20 条展示射线与 k3/k4 仍是旧谓词。PR #20 的 `indep-verifier` 只是有限窗口（`189 ≤ log N ≤ 4600`）上的浮点不等式复算（归约不在仓内、6 类输入未证、1 处区间界实测失效、合并会打破 `CHECKSUMS.md5`、新摘要删掉 `m > 0`）；PR #21 是一份诚实且高质量的第三方构建/内核回放证据。近期 21 个 goldbach-proofs PR 全部干净且不依赖 `FrontierNoSiegelZero`，值得吸收的只有 `#6678`（Mertens 型乘积窗口）与 `#6695`（筛权矩层模板），**`#6798` 迁移价值为 0**，`#6795` 声称存在但仓内不存在的证明文件是本轮新红旗。

## 30. Wave 12B 新增（2026-11-30 · `job_f02c3771_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE12B_GRH_GATE_AND_TWIN_CHEN.md`（含全部 file:line、GitHub API 实取、Lean 4.36.0 探针）；脚本 `workspaces/job_f02c3771/job_f02c3771_att_1/work/scripts/{scan_grh_src.py,closure_scan.py,closure_dep_trace.py}`；探针 `work/lean_replay_probe/`；子代理报告 `work/subagent_reports/visio_twin_chen.md`。**本轮未对任何大工程做 Lean 构建**；唯一编译是 30 行探针（无 Mathlib）。

| ID | 路线 | 墙（关键数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **12B-E1**（纠错） | 「`goldbach-proofs#6836` 合并即等于主站放行未评审的 Alpöge/Claude GRH 作为无条件前提」；以及 `#6841` 自述"不加 `projectRoots` 时验证器会把 GRH olean 当锁定第三方库**直接信任**、`sorryAx` 不会被发现" | **两者都不成立**。`#6836` 只拆了 guard 一层：`outside-guard.mjs:23-25,98,171-179` 放行 `import Main/Statements/Lib.*/New.*`（不占 16 个社区名额）；生产开关 `GOLDBACH_GRH_ENABLED` 仓内无处设置、线上 `join-zh.txt:50` 仍写"生产 Jenkins 暂停 GRH 核验"；**核验器 `CheckLemma.lean:54` 的 `projectRoots` 仍是 `[ResearchSupport, Conjectures, CheckerSuite]`**，GRH 模块属非工程模块 → 常量不进 `consts`、不进 `kenv`。**Lean 4.36.0 最小复现实测**：真正使用 GRH 常量的证明在 `libEnv.replay consts` 处抛 `(kernel) unknown constant '…'`（`REJECTED (kernel)`），只有空导入能过；`checked = kenv.find?` 无任何回退到导入环境的路径 ⇒ **未加 `#6841` 时是"拒绝"而非"静默信任"**。现状 = **半开门**（guard 放行 / 开关关 / 核验器拒绝） | ⚫ 探针 `lean --run Probe.lean` 两组输出 + `CheckLemma.lean:934-962,1027-1050` 逐行 + `Lean/Replay.lean:74-176`（v4.36.0 工具链源码） | `#6841` 合并 **且** 新受信基线 **且** `GOLDBACH_GRH_ENABLED=1` 三者齐备；届时 GRH 的 803 模块 / 480,074 行 / 21,474 条声明会在每次判题时于 `runsc` 沙箱内核重放（`verify_proof.py:21` 限 20 min、`:110` 限 16 GiB / 4 CPU——**重放是否装得下未验证**，PR 未公布耗时与内存） |
| **12B-E2**（红旗） | 「`#6836` 这样只改仓内脚本的 PR 可以先合并、受信基线以后再补」 | **`main` 的 catalogue 发布因此失败**：`da00c4e5` check-runs = site release success / **catalogue release FAILURE（Jenkins `goldbach-isolated-catalogue #857`）** / no-legacy-namespace success；前一提交 `d46b3760` 全 success；`ab4ce21b`（`lean/Migrated` 整树）也 success。结构根因：`run-catalogue-revision.sh:36-41` 把归档 `lakefile.toml` 过滤掉 `GRHCompact`/`Conjectures` 后与**受信基线**逐项比较，新增的 `[[lean_lib]] GRH`（`lean/lakefile.toml:37-42`）不在过滤名单 ⇒ 基线未更新前必然不等；`run-grh-revision.sh:23` 对 `lakefile.toml` 整文件 `cmp`、`merge_proofs.py:32` 把 `lakefile.toml`/`CheckLemma.lean` 列为 `TRUST_FILES`，同理。PR 自述"上线还需要新的 Jenkins 受信基线"但合并在基线更新之前。**Jenkins 日志不公开，根因未直接验证** | ⚫ 最近 10 个 `main` 提交的 check-runs 全表 + 三个脚本逐行 | 受信基线 `/opt/goldbach-ci/lean-replay/lean` 更新（`catalogue release` 恢复 success 是最直观信号） |
| **12B-E3** | 「`ChenPairAdmissibleShifts`（`7c8c923a`，5,846 行，`formal Lean verdict: success`）是一条可引用的无条件双移位例外集定理」 | **条件于未评审的 `FrontierNoSiegelZero`**。主定理逐字等于 `research/gaps.json` 冻结陈述（仅差外层括号，L1 PASS）；闭包 11 模块 / 181,889 行，0 `sorry` / 0 `axiom` / 0 `native_decide`；**14 步链**：`main_shift_bound(:5657) → slice_bound_shift(:5511) → block_saving_shift(:5296) → physical_block_shift(:4675) → Taskbce67.physical_windows(:34727) → prime_window(:30573) → logprime_rows(:28535) → small_conductor_prime_intervals(:21649) → primitive_interval_family(:21534) → nonprincipal_window_zeros(:21322) → low_conductor_zero_mass(:17915) → nonprincipal_log_region(:17869，:17873 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`) → FNSZ(:8957)`；可达 FNSZ 声明 382 条。`δ = v/4`（`v ≤ 1/4`，无显式值）。`okShift` 对奇数 `n` 自动为假（`l=2` 奇偶论证），不构成空洞。`challenge_only: true`，来源 arXiv 2508.16400 §1 | ⚫ `closure_scan.py` + `closure_dep_trace.py`（`work/scripts/w12b_chenpair.json`）+ 陈述逐字比对 | 与 `ChenSquareTargets` / `ChenOppositeShifts` / `ChenSparseCubicTargets` 同类：只在 NSZ 被独立评审后才可作事实引用 |
| **12B-E4** | 「Cut `Taska94d632967570e9e5d4aeac8`（`f2fde0ca`，9,941 行）含可迁移的筛法/圆法新内容」 | **没有**：自包含显式计算 `∀ x ∈ [10⁸, 10¹⁰], \|ψ(x) − x\| ≤ 0.94·√x ∧ 0 ≤ x`，只 import 20 个 Mathlib 模块，闭包 = 自身，0 禁用构造，647 处 `by decide`（无 `native_decide`）+ 475 `omega`；desk 描述 `route_parent = L-goldbach-mertens-tail-js32`（PR #5780 第 2 子命题，`program=foundation`、`track=explicit-sieve-analytic-inputs`、`depth=3`）。对 1+1 零价值；与我方 Mertens cut 同源，模板（两侧游走 + 2388-rough 11-chunk C32 + 曲线审计）可参考但**不迁移** | ⚫ `closure_scan.py`（`work/scripts/w12b_cut_a94d.json`）+ desk API `task?module=…` 实取 | — |
| **12B-E5** | 「Visio `main@fd72934e` / `83a689c5` 记录了 Our-Proof 第 2–3 节 Lean 形式化的独立复现」 | **只复现了 GRH 条件版，且 Visio 仓内没有源码**。`lake build ChenSections`（375 模块，约 27 min，4 核 / 15 GB，Lean 4.35.0 `eb6cafb` + Mathlib `56a0058`）通过；`#print axioms` 对 `section_two_under_grh` / `section_three_under_grh` 仅 `[propext, Classical.choice, Quot.sound]`；`AuditCore` 输出 "The core proofs use the explicit GRH input."。**未复现**：无条件版 `ChenSections.CheckedUpstream`（grh-lean `72fead1`，2 h 内编到 729/1601 个 GRH 模块，`build-partial.log` 2,631 行 0 error 但无 "Build completed successfully"）、`Audit.lean`（2,064 条定理）与 `leanchecker`。证据只有 `lean/{SUMMARY.md,auditcore.log,auditgrh.log,environment.txt,build-partial.log}` 五个文件。对方仓自带的 `verification/`（16 核 / 64 GB）才有 `build.log` 10431 jobs、`axioms.log` AUDIT COUNT 2064、`kernel.log` 376 模块。**常数差异**：对方 Lean 用普通筛费用 `0.0402` / 换筛 `2.1090+0.000007`，正文 `0.0420627`；覆盖范围对方 Lean 只有 `[42.83,43]` 与 `log N ≥ 4600`，中段 `[43,4600]` 是 Python 证书；几乎素数约定对方要求**平方自由**（`q ≠ r`），Visio k2 允许 `q²` | ⚫ `main@fd72934e` 五个日志逐字 + 对方仓 `ChenSections/{Manuscript,Final,CheckedUpstream,GRHHypotheses}.lean` 逐行 + 对方 `section-2-3-lean` 全量 `sorry`/`native_decide`/`axiom` 扫描（375 文件 / 56,583 行，0 命中） | 对方无条件版被第三方复现（需 64 GB 级机器 + grh-lean 全量构建），或我方自行构建 `ChenSections.CheckedUpstream` |
| **12B-E6** | 「`feat/twin-chen@446f6ce7`（+1,602 行，0 禁用构造）是朝孪生素数 / 1+1 推进的新数学」 | **移植 + 条件归约**。主定理 `twin_chen_explicit_of_premise` / `twin_chen_infinite_of_premise`（`Main.lean:39-42, 81-84`）给出"**无穷多素数 p 使 Ω(p+2) ≤ 2**"（Chen 素数），前提 = `DirichletLNonvanishingRightOfHalf` **+ 未证的 `TwinRayEnclosurePremise X₀ c`**（`X₀`、`c` 自由参数，顶层无任何数值门槛；`4·10¹⁸` 只在死代码 `Remainder/*`）。前提严格强于结论、全部分析内容在前提里、分支内零处证明它（4 次出现 = 1 定义 + 1 docstring + 2 参数）。**孪生定理不是从 k2 定理推出的**（balance 是不同对象）。无 PR / 无 CI / 无构建 / 无公理清单；`BuchstabSwitchingTwin` 不在 `defaultTargets`。**奇偶墙同型受阻**：`N−p → p+2` 只是平移，`Ω(p+2)=q₁q₂` 仍算"好"，`q₁q₂q₃` 才进 B-集扣除；树内无任何 `Ω ≤ 1` 目标。后续 `7d21b145` 的 Decimal 证书（`L0 = log x0 = 190`，`net = +2.4e-5`）README 自述 "ASSUMED, not derived for twins: rem_b = 9/500 … no twin Lean proof exists yet"；`41e9cda` 把 Our-Proof `section-2-3-lean` 整树拷入 `twin-ourproof/`（436 文件 / 67,526 行）并新增 `TwinSections/`（18 文件 ≈ 106 KB），给出 GRH 下 `log x ≥ 4600` 的 `0.0059·𝔖(2)·x/log²x < #{p ≤ x : p 素, p+2 平方自由, Ω(p+2) ≤ 2}`——**同样无构建证据** | ⚫ 子代理 780 行报告 + 我方独立复核 `Main.lean` 逐行、远端 tip 两次前进（`git fetch` 后 `7d21b145` / `41e9cda`）、GitHub API（check-runs 0、PR 0） | 证出 `TwinRayEnclosurePremise`（或 `TwinSections` 编译通过）后仍只是 1+2 级别；推到 `Ω(p+2) ≤ 1` 需要破奇偶（线性筛盲区） |

**Wave 12B 一句话总结**：`goldbach-proofs#6836` 把 `grh_show_term` 的 `Lib.*`/`New.*`/`Main`/`Statements` 接成了判题可导入的"基础模块"，但**门控是半开的**——guard 放行、生产开关仍关、`CheckLemma` 的 `projectRoots` 未含 GRH 根，Lean 4.36.0 探针实测证明"真正用 GRH 的判题会被内核以 `unknown constant` 拒绝"，因此 `#6841` 的自述理由（"否则会静默信任 olean"）与代码不符，它的真实作用是让 GRH 依赖型证明**变得可被接受**并纳入公理遍历；合并 `#6836` 还使 `main` 的 catalogue 发布失败（受信基线未同步）。`ChenPairAdmissibleShifts` 形式上干净但经 14 步链承重消费 `FrontierNoSiegelZero`；Cut `Taska94d…` 是自包含的显式 ψ 界（`[10⁸,10¹⁰]`、`0.94√x`、647 处 `by decide`）。Visio 只复现了 Our-Proof 第 2–3 节的 **GRH 条件版**（375 模块 / 27 min / 仅 3 标准公理），无条件版与 2,064 条全量审计均未复现且仓内无源码；`feat/twin-chen` 是 `N−p → p+2` 的移植加未证前提的条件归约，得到"无穷多 Chen 素数"，奇偶墙同型受阻，对 1+1 零推进。
## 31. Wave 12C 新增（2026-11-30 · `job_4316c702_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE12C_LOW_HANGING_FRUITS_HUNT.md`（Top 10 总榜 + Top 3 蓝图 + 四赛道先验查重）；脚本 `workspaces/job_4316c702/job_4316c702_att_1/work/scripts/{wave12c_chowla_ff.py, wave12c_carmichael_substitution.py, wave12c_familyC_level_substitution.py, wave12c_previews.py, wave12c_append_dead_ends.py}`；子代理先验检索 `work/subagent_reports/{f1_records.md, f2_gwx_adjacent.md, f3_erdos.md, f4_explicit.md}`。本轮**未触碰**三大受保护仓与 `NEWS_WATCH.md` / `INDEX.md`。

| ID | 伪命题 / 误用风险 | 精确障碍（可复算 / 可引用的数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **12C-E1** | 「用 2026 新分布水平把 `1+3` 推到 `1+2`」 | **不成立**。Jurkat–Richert 加权线性筛给出 `P₁ + E_r` 的门槛是 `θ ≥ 2/(r+1)`（等价 `r_min = ⌈2/θ⌉ − 1`）：`θ = 1/2, 1/2+1/66, 17/32, 457/814, 3/5, 5/8, 66/107` **全部只给 `1+3`**；`1+2` 需要 **`θ > 2/3`**，没有任何无条件分布水平接近（最高 `5/8`）。推导：正性条件 `λ f(s) > ∫₁^u (1−τ/u) F(s−τ) dτ/τ`、`λ ≤ r+1−v/u`、`v−u ≤ r`、`u ≤ s−1`，下确界在 `s → 2⁺, u → 1⁺` 取到 | ⚫ `wave12c_carmichael_substitution.py` 末尾的精确有理阶梯表（自洽推导，不依赖任何未证输入） | 只有破奇偶（Chen 型切换的新变体）或 `θ > 2/3` 的无条件分布水平 |
| **12C-E2** | 「`P+(p−1) > p^{0.677}` 是现纪录，可作为『直接代入』的靶」 | **前提已过期**：现纪录是 **`0.679−ε`**（Runbo Li, arXiv:2508.18285 Thm 1，2025-08），且原文写"缺乏新的算术信息时连 0.678 都不可能"。新输入是 Maynard 双线性 `x^{11/21−ε}` Prop 8.3 + 数值筛积分，不是 Wright/Pascadi 的卷积水平 | 🟢 arXiv:2508.18285v2 摘要与 §1 逐字（子代理一手核实） | 以 Li 2026 的多线性水平（双线性 `8/15`、三线性 `145/266`、四线性 `457/814`）为"新算术信息"重做筛积分 |
| **12C-E3** | 「Lichtman 2022《Carmichael numbers and the sieve》给 `0.3389`，是现纪录」 | **两处错**：该标题是 Banks–Freiberg（arXiv:1506.03497，关于 `p = 1+a²+b²`）；Lichtman 的 `0.3389` 在 arXiv:2211.09641 Cor 1.2，且**已被 `0.34` 超越**（Runbo Li, arXiv:2308.04458v8 Thm 10，2025-10：`C(x) > x^{(1−0.2844)(1−0.5248)}`） | 🟢 arXiv:2308.04458v8 / 2211.09641 / 1506.03497 一手核实 | 以 `0.34` 为靶；本轮已给出 `0.34879` 的代入蓝图（`β = (1−θ)/√e`，`θ = 457/814`） |
| **12C-E4** | 契约点名的四篇"工具论文"可作为素数分布水平工具直接代入 | **两篇被误标、一篇无分布水平应用**：`arXiv:2611.28392` 是 Lichtman《Improved bounds for the binary Chowla conjecture》（`Σμ(n)μ(n+1) ≪ x/(log x)^{1−ε}`），**不是**行列式近对角素数分布工具；Pascadi `arXiv:2611.34917` 的 **`207/389`** 是**非平衡卷积** `α_mβ_n` 的分布水平（Cor 1.4），不是"固定剩余类三因子卷积"；Wright I `arXiv:2604.25177` 是 FR 型非平衡卷积（`Q ≤ X^{1/2+1/66−δ}`，另 `X^{45/89−ε}`），Wright II `arXiv:2608.27732` **不是** `1/2+1/66` 结果（`Q = X^{1/2+ε}`、平衡 `δ < 1/68`）；Guth–Maynard `arXiv:2405.20552` 的 `30/13` 零点密度**没有任何分布水平应用**，只给短区间素数定理 `θ > 17/30` | 🟢 四篇摘要逐字（`f1_records.md` 附录 G-RAW） | 真正的素数分布水平纪录链是：`3/5`（Maynard）→ `66/107`（Lichtman 2309.08522）→ **`5/8` 无条件**（Pascadi 2505.00653，2025）；多线性权重链是 `11/21` → `17/32` → **`457/814`**（Li 2611.29075，2026-11-21） |
| **12C-E5** | 「`3/5`、`5/8`、`66/107` 等良因子分布水平可用于移位素数问题」 | **不成立**：Lichtman arXiv:2211.09641 §1.1 逐字——"**the shifted primes problem appears too rigid for [Lichtman 2309.08522, Theorem 1.1] to be applicable**"。只有双线性/三线性/**四线性**权重可用；因此 Carmichael / 无大素因子方向只能用 `29/56 → 11/21 → 17/32 → 457/814` 这条链 | 🟢 Lichtman §1.1 逐字 | 出现"四线性且带光滑/素因子约束"的更强定理 |
| **12C-E6** | 「Titchmarsh 除数问题可以做无条件幂节省」 | **等价于 Siegel 零点进展**：无条件最优误差 `O_{a,A}(x (log x)^{−A})`（Fouvry 1985 / BFI 1986）已是本质最优；Assing–Blomer–Li arXiv:2005.13915 逐字——"Drappeau showed that any better error term would immediately improve our knowledge on Siegel zeros"。"超越 1/2"的输入（ABL Thm 2.1）`Q ≤ x^{1/2+δ}` 中 **`δ` 从未显式化** | 🟢/🟡 ABL 引言逐字（二手转引 Drappeau） | 只可做"显式化 `δ`"与 FR/Pascadi 卷积水平的应用（`d_k` in AP、几乎所有 `q ~ x^{1−ε}` 的 Brun–Titchmarsh 常数） |
| **12C-E7** | 「首个 100% 无条件全局显式 `1+3`/`1+4`（∀ 偶数 `N ≥ 4`）可在 1–2 周内落地」 | **不可达**，缺口 = **`[4.352×10¹⁹, 10^{117}]`**：左端是 Visio PR #18 的无条件有限 `1+4` 证书（`N ≤ 17·40000⁴`，1306 `decide` / 0 `native_decide`），右端是 Bordignon 显式 PNT-in-AP（arXiv:2101.08610 Table 6 最小 `Y₀ = 5.6` ⇒ `X₂ ≈ 10^{117.4}`；BJS 显式 BV 需 `x ≳ 10^{14271}`）。文献中**不存在**任何显式无条件 `1+3/1+4` 的大 `N` 阈值；已发表全局最优是 `p + P_{395}`（Johnston–Starichkova arXiv:2208.01229v3）。证书按 `N ≤ 17 y⁴` 缩放，覆盖 `10^{117}` 需 `y ≈ 10^{29}` 个筛素数 | 🟢 PR #18 Lean 源码 + BJS/Johnston–Starichkova 全文（子代理 `f4_explicit.md`） | **唯一翻盘项**：Bordignon 博士论文摘要（BAMS 105 (2022) 344–346）称 `N > exp(36) ≈ 4.31×10¹⁵ ⇒ p + P₂`——若属实则与 PR #18 区间重叠、缺口归零；但被作者 2025 年 IJNT 论文（`exp(exp(32.7))`）与其自身 PNT-in-AP 输入（`Y₀ ≥ 5.6 > log 36 = 3.58`）否定，`[NF]`。另：Johnston–Starichkova Thm 4.2 Remark"本方法最好只能到 `K = 4`"⇒ 未发表的显式无条件 `1+4`（`N ≥ exp(exp(Y₀))`）是可做的 |
| **12C-E8** | 「首个无条件显式 Linnik 常数 `K = 6` 可行」 | **不可达**：无条件渐近纪录已是 `L ≤ 5`（Xylouris 2018），**指数不是障碍，显式化才是**——文献中从未有人算出任何无条件 `C` 与 `Q₀`（仅 GRH 下 `p ≤ φ(q)² log² q` 完全显式）。契约提到的 "Li–Liu arXiv:2610.15784 K=6" 实为《6 powers of 2 in the Linnik–Goldbach problem》，不是 Linnik 常数 | 🟢 Xylouris 2011/2018 + arXiv:2610.15784 摘要 | 把 Heath-Brown/Xylouris 论证的常数全部算出 + 小 `q` 有限核验（数月级工程） |
| **12C-E9** | 「GWX arXiv:2611.18825 留下了 Sophie Germain / 短区间 / AP / 三元 / 小 `q` 等开放问题」 | **论文没有任何 remark 环境或 open-problems 节**（只是沉默）；逐项核实：(a) Sophie Germain **是 Thm 1.6 取 `h = 1/2` 的一句话推论**；(b′) 一般 `k ≥ 3` 线性型**断裂**（成对消去子非常数 ⇒ Pellet 恒等式与 CRT 失效），但**平行型 `f_i = Tⁿ + c_i + w`（`k ≤ q`）的消去子是非零常数**，本轮有限模型 `k = 3` 逐点验证；(c) 短区间**只在短除子步断裂**（需短区间平方自由进程序水平）；(d) 固定无平方因子 `M` 的 AP 版可移植（需 `Λ mod lcm(C,M)`）；(e) 三元/三素数 AP 断裂（双参数族）；(f) 特征 2 是**结构性排除**；(g) 真实 `q` 阈值是 **`10^{144}`**（由 Betti 常数 `10^{6m}` 单独决定），不是 `10^{200}` | 🟠 GWX 全文（未评审、AI 辅助、零引用）+ ⚫ `wave12c_chowla_ff.py`（15/15） | 人读验证 GWX §7.5–7.6（Das–Howe 转移、Wan–Zhang Betti 界）后，固定 `q` 两点 Chowla 推论可升为可引用结果 |
| **12C-E10** | 「把 Pascadi 的无条件 `5/8` 代入例外集账本即得新的例外集纪录」 | **不成立（账本是抽象的）**：账本最优是 `t ≥ 1 − level/2 + loss`；`66/107 → 74/107`，`5/8 → 11/16 = 0.6875`（`loss = 0`）。已证实纪录是 Pintz–Zhao `t ≥ 18/25`；账本只在未证的平均主弧代价 `loss < 18/25 − (1 − level/2)` 时才赢：`66/107` 时 `76/2675 = 0.02841`，`5/8` 时放宽到 **`13/400 = 0.0325`**。这是给"平均主弧论证"的定量目标，不是定理 | ⚫ `wave12c_familyC_level_substitution.py`（精确 LP，四档 `loss` 全带对偶证书） | 给出真实的平均主弧论证并把 `loss` 压到 `13/400` 以下 |
| **12C-E11** | 「erdosproblems.com 上标 `open` 的素数/除数/筛法/加性组合题可以直接开工」 | **必须先过状态卫生闸门**（子代理实测 `data/problems.yaml` 1221 条）：① **全库 47 题 open-ish 带未核实的 Lean 解答（目标领域 28 题）**——`open (Lean)` 约定见 `STATISTICS.md`（EP-3、138、172、431、486、817、1054、1112、1139、1188、1212、**970**（Jacobsthal `h(k) ≪ k²`，Lean 证明 2026-11-29）…），不读 Lean 证明不要开工；② **状态陈旧/矛盾**：EP-848（注记说已被 Sawhney 解决，状态仍 `decidable`）、EP-893（Kovač–Luca 2025 已答，状态仍 `open`）、EP-475、EP-1054（强断言被 Tao 证伪）、EP-855（第二 Hardy–Littlewood，被广泛认为假）、EP-450（量词不明）；③ **等价于著名难题**：EP-1143 = 算术 Kakeya 猜想的一个等价形式（Green–Ruzsa Prop 4.1）且陈述有两种读法、EP-458 需排除 `p_k < q² < p_{k+1}`（≈ Legendre 猜想）、EP-233 会推出 `d_n ≪ n^{1/2} log n`；④ **竞争过热**：EP-36（上界由 LLM 驱动）、EP-488（31 帖 3 声明）、EP-699 的暴力半已做到 `10⁷`（开源 Rust）；⑤ **站点没有 `sieve` 标签**（43 个标签中无），筛法题分散在 `primes`/`number theory`/`covering systems`/`primitive sets`/`divisors`（最接近筛法的是 EP-687，`Y(x) = o(x²)`，悬赏 $1000）；⑥ `/history/<n>` 返回空体，`informal_status.last_update` 是唯一机读新鲜度信号 | 🟢 `work/subagent_reports/f3_erdos.md`（§1 端点、§4 降级、§5 卫生警告、§6 查重） | 以 §4.3 的 8 题为入口；开工前逐题读论坛帖与 `formal_status.url` |

**Wave 12C 一句话总结**：先验查重闸门先拦下三条"伪果实"——`P+(p−1)` 的 `0.677` 早被 `0.679`（Li 2025）取代、Carmichael 的 `0.3389` 早被 `0.34`（Li 2025）取代、契约点名的四篇"工具论文"里有两篇被误标（`2611.28392` 是二元 Chowla；`207/389` 与 `1/2+1/66` 是非平衡卷积而非素数分布水平），且 Guth–Maynard 的零点密度没有分布水平应用；随后在同一批文献里找到真缝隙：**Lichtman 的通式 `β = (1−θ)/√e` 配上 Li 2026-11-21 的四线性水平 `457/814` 给出 `C(x) > x^{0.34879}` 与 `β = 0.2660`（双破纪录，认证有理实算，回退链三线性/双线性仍破纪录）**，**GWX 命题 7.3 的固定 `q` 两点 Chowla 推论**（论文未写，本轮有限模型 15/15 验证族假设、互素分解、消失影子与维数界），以及**短区间 `0.52 − c` 的显式化 → 近等距三素数 `11/20 → 0.52 − c`**；同时用精确有理推导封死"新分布水平 ⇒ 1+2"（加权筛门槛 `θ > 2/3`），并把全局显式 `1+3/1+4` 的缺口精确定位为 `[4.352×10¹⁹, 10^{117}]`（唯一翻盘项是 Bordignon 学位论文的 `exp(36)` 断言，未核实且被作者本人后续论文否定）。

## 32. Wave 13A 新增（2026-11-30 · `job_f5bb972e_att_1` · MiniMax-M78 max）

> 配套报告：`WAVE13A_PATROL12_AND_JOINT_T1T2.md`；脚本 `explorations/scripts/wave13a_joint_lowmode.py`（28/28 自检）、`workspaces/job_f5bb972e/job_f5bb972e_att_1/work/scripts/{scan_lean.py, w13a_indep_rosser.py, fetch_patrol12.sh, parse_patrol12.py}`；原始数据 `work/audit/{w13a_full.out,json,svg, w11c_fixed.out, lp/, patrol_digest.md}`。

| ID | 伪命题 / 误用风险 | 精确障碍（可复算 / 可引用的数字） | 证据 | 复活条件 |
|---|---|---|---|---|
| **13A-E1**（工具纠错） | 「`tools/hlc_z_conjugacy_lab.py::sing_series` 给出的 `S(N)` 可直接用作 Goldbach 奇异级数」 | **错**：试除循环不剥离因子 2，且对剩余因子 `m` 无条件施加 `(m−1)/(m−2)`——`m` 为合数或 2 的幂时产生伪因子。`S_old/S_true = 3/2`（`N = 108300 = 2²·3·5·19²`、`423444 = 2²·3·7·71²`）、`31/30`（`100000 = 2⁵·5⁵`）、`33/32`（`510510`，且**漏掉** 17 的因子 ⇒ 0.9668）、`0.9517`（`1021020`）、`0.9707`（`9699690`）。`[10⁵,10⁶)` 全区间最大比值 1.5；Wave 11C 窗口 `[10⁵,10⁵+800)` 400 个偶数中 292 个偏差 > 10⁻⁴（最大 1.0333 @ `N=100000`） | 已修复（`while m % 2 == 0: m //= 2` + `if m > 1`），14 个测试 `N` 与暴力分解逐位一致；修正后 Wave 11C 重跑（`work/audit/w11c_fixed.out`）：`α=1/2` `m1 0.9965 / m2 0.9491 / rms x1 0.0152 / rms x2 0.0344 / rms y 0.0376 / corr +0.003 / sup y 0.0910 / min b* 0.0537 / slack 0.1438 / sup x2 ÷ min b* 0.827`（原 `0.9996 / 0.9519 / 0.0171 / 0.0325 / 0.0379 / −0.081 / 0.0913 / 0.0552 / 0.1439 / 0.754`），`R²(u2; p≤31) = 0.951`、`corr(Z_{≤7},Z) = 0.797`——**Wave 11C 结论方向全部不变** | 任何复用 `hlc_z_conjugacy_lab` 的历史数值（Wave 9B/11C）在引用前应换成修正后数值；`sing_series` 的任何"按剩余因子补 `(m−1)/(m−2)`"实现都必须在 2 的幂与合数剩余上验证 |
| **13A-E2** | 「`gfhdhytghd/goldbach-conjecture` 以零 `sorry` Lean 4 形式化证明了无条件中心化 `1+1`（`θ ≥ 2773/5000`）与无条件有效 `E(Z) ≤ C·Z^{21/26}`」 | **隐藏前提 + 恒等式**：① `Grid.parameters_exact`（"θ ≥ 2773/5000"）只是 `(window:Rat)/scale = 2773/5000` 等 Nat 常数有理恒等式（`by decide +kernel`）；② 端到端定理 `AJ3.centered_goldbach` / `PhysicalTransfer.centered_from_certificate` / `centered_power_windows` 以 `Sandwich`（素数质量的 CRT 桶分布 = Bombieri–Vinogradov 型输入）、`ArcGrid.uniform`（次弧 Fourier 谱上界）、`pairCap`、`minor` 为**显式前提**（docstring 自述"The measured analytic family … is an explicit hypothesis"）；③ `Transfer.effective_21_26_goldbach` 以逐二进块 `ClassEvidence`（主/次弧分解 + 能量预算）为前提。仓内 `THEOREMS.md` 自述"**The package does not contain a Lean formalization of the published analytic estimates or a closed unconditional asymptotic Goldbach declaration**"。静态扫描：1,660 文件 / 175,112 行 / 9,304 定理，0 `sorry`/`axiom`/`native_decide`/`opaque`（`partial` 仅 8 处 VerifyAxioms 辅助） | L3：`unconditional_sub56_lab.py --verify` 独立重放通过（`exponent 2773/5000`、`root_charge 999050651742/10¹² < 1`，23.2 s）；`effective_sub56_lab.py --verify` 通过（纯指数算术，0.19 s）。真正无条件的只有 `Window.Sieve.natural_scale` / `all_even_natural`：`‖T_N^win‖_HS ≤ 761·𝔖(N)`（基于 Selberg 上界筛对 Goldbach 对数目的平凡上界） | 需人类数论学家审 `tracks/wave14…/THEOREMS.md` §1–§7（Guth–Maynard 大值 + BHP + Alweiss–Luo/Grimmelt 拼接）与 `tracks/wave15…/THEOREMS.md`（Pintz 显式公式 + Jutila/Huxley 零点密度）；**审前不得作为事实引用**。未做 L2 构建 |
| **13A-E3** | 「`lluiseriksson/frontier-knowledge-hub` 把 Our-Proof 1+2 的验证下界从 `log N ≥ 4600` 压到 `1400` 是新的 1+2 进展」 | **重参数化**：`NOTE.md` 明言"using **only** Li–Shen's exact Jensen–chord bounds … and their own published GRH constants"；只把计算机辅助区间从 `[43, 4600]` 缩到 `[43, 1400]`，**不触及 Our-Proof 的 Dirichlet GRH 前提**，也不是新的 `1+2` 定理。Lean 稿自述"**Compile Pending**"（144 行，只含 1-项 Poisson 障碍、SOS 系数恒等式与 5 条有理不等式） | L3 独立复算（`w13a_indep_rosser.py`，50 位 Decimal）：`U₁ ∈ [0.74130536, 0.74130833]`；`R(p) = U₁/(log p·∏_{3≤q<p}(1−g(q)))` 在 `{7} ∪ [13, 50000]` 的 5,129 个素数上最小 **1.000150 @ p = 19373**；仅 p = 3, 5, 11 低于 0.9970；`{5,11}` 合计亏损 0.1405 < 0.15——**有限引理 1.1 成立**；其自带验证器 0.8 s 复现、证书不变 | 若要成为独立成果，需 (i) 编译并核验 Lean 稿，(ii) 给出 `[43, 1400]` 的逐区间证书，(iii) 与 Li–Shen 原文逐式对照 |
| **13A-E4** | 「Zenodo `24676275`《The (1+1.74602) Bound …》是 `1+a` 纪录」 | **标题夸大**：摘要实为 Chen 型显式常数 + 弱尺寸限制——至少 `1.98805·H_N` 个 `p` 使 `N−p` 至多两素因子，其中 `(3/5000)·H_N` 个满足 `N = p + rq`、`r = 1` 或素、`r ≤ q^{0.74602}`；`r ≤ q^{0.74602} ⇔ r ≤ N^{0.427}`，**远弱于 Chen 自身的 `q₁ ≤ N^{0.2695}`** | Zenodo API `records/24676275` 描述原文；未做进一步审计 | 需要时按 `parity_auditor.py` 口径审计其权重（`binom(v₂,2)` 二次精化） |
| **13A-E5**（正面） | 「多小素因子 `N = ∏_{p≤P₀} p` 会把 `b*(N)` 压到理论下界并威胁 `y ≤ b*`」 | **不会**：`g(N) = 1 − A(N)` 是小素因子的精确欧拉函数（`g(19#) = 0.01052`，`g(31#) = 0.00649`），对抗族（298 个 `ω ≥ 6` 的 `N`，含 `19#`）上 `min b* = −0.0115`（`α = 0.5`，**变负**）；但 `y` 同步塌得更低（`y ∈ [−0.165, −0.023]`，`x2 < 0`、`x1 ≈ 0`），**最小余量 0.0941（在 19#），0 违例**。全部 1,024 个低模特签名中**最坏签名是 `{3,5,7}`**（`M_low = 0.1235`），不是全素数连乘（`0.1994`）。破坏 `y ≤ b*` 需高频残余 `R_{>31} > 0.1235`，是样本实测包络（`sup |R| = 0.0603`）的 2.0 倍、对抗族正向残余（`0.0313`）的 3.9 倍；`19#` 处实测 `R = −0.0698`（加性低模模型**高估**连乘处余量——交互项饱和） | `work/audit/w13a_full.out` §A3–A5；LP 精确有理证书 `ρ* = 1502936/12171875 = 0.123476`（绑定行 `cell-1110000000`） | 只有**未知的大素数对撞机制**（`x1` 的高频涨落，`R²(t1; p≤31) = 0.017`；与 `ct` 的 `R² = 0.03`）能破坏联合不等式；任何"仅靠 `1_{p|N}` 有限条件"的论证方向应放弃 |
| **13A-E6**（纠错 + 重新确立） | 「单侧 `T2` 常数定理 `x2 ≤ c`（`c ≤ min b*`）在 `α ≤ 0.6` 已被 Wave 11C 撤回（9B-E1 撤回）」 | **撤回本身仍成立，但结论方向在正确口径下重新成立**：样本（599 个 `N ∈ [10⁵,10⁶]`）上 `sup x2 / min a* = 0.876`（`α = 0.5`，兼容）；**并入对抗族后不可行**——`α = 0.5`：`sup x2 = 0.0363 > min a* = −0.0155`；`α = 0.6`：`0.0674 > 0.0296`；`α = 0.75`：`0.1501 ≤ 0.2254`（兼容）。机制不是 Wave 9B 的归一化伪影，而是**多小素因子 `N` 使 `a*(N) = b*(N) + x1(N)` 变负** | `w13a_full.out` §A6；LP：`sieve_exponent_lp.py --model` 单侧 LP 在 `α = 0.5, 0.6` **`status=infeasible` + Farkas 见证**（1024 个单元乘子），`α = 0.75` 最优 `28397/200000 = 0.141985` | 联合表述 `y ≤ b*(N)` 是必要的；任何 `α ≤ 0.6` 的单侧 `T2` 常数定理必须先排除 `ω(N) ≥ 6` 的 `N`（不可能） |
| **13A-E7**（正面线索） | — | ① **`kangheng-trulyform/goldbach-ultrashort`**：冻结命题 `L-goldbach-dyn-ultrashort-restricted-hit` ⇒ Oppermann 型素数间隙 `≤ (1+o(1))√x`（RH 下也未知），1,386 行 Lean、0 `sorry`、三条主定理仅标准三公理（`tools/verify.log` `exit=0`）——干净的**硬度归约**；② **arXiv `2611.37453`/`2611.36417`（Pavlenkov）**：**Beurling 猜想被证伪**（`N(x) = x + O((log x)^{log2/log(201/100)})`，用 Gafni–Tao 短区间 PNT 例外集），且 Cramér ⇒ ¬Beurling；③ **arXiv `2611.37224`（Uğurdoğan）**：`h = 3·2^k` 端点三元奇异级数和的精确对数主项 `𝔖({0,h})(h − log h) + O_ε((log h)^{8/9+ε})`——我方奇异级数涨落工具的直接文献支撑；④ 上游 `goldbach-proofs` 的 `LinnikTwelveWeightedLowerGrh.lean` 已 31,402 行 / 0 禁用构造（由 Cuts 装配） | 见报告 §1.1、§3.3、§3.4 | ①可作为 1+1"不可达性"参照；③可用于改进 `T1+T2` 中 `S(N)` 涨落/平均的精确控制 |
| **13A-E8**（工程边界） | 「`sieve_exponent_lp.py` 的 1024 行 LP 可直接出零 Mathlib Lean `decide` 证书并过内核」 | **证书可发射（213,792 字节）但内核检查在本机 > 17 分钟未完成**（手动终止），与 KB「Lean decide 对 >4000 项列表易超时」一致 | `work/audit/lp/wave11b_model.lean`；`--lean-check` 运行日志 | 把签名族缩到 `ω ≤ 3`（176 行，含最坏签名 `{3,5,7}`）或 `ω ≥ 5`（638 行）再做过内核检查 |

**Wave 13A 一句话总结**：第 12 轮巡检确认 arXiv 开馆（11-30 公告 74 条，Goldbach 仍停在 11-13）并抓到 Beurling 猜想被证伪等相邻动态；四外部高调仓**无一例外**——`gfhdhytghd` 是"内核干净但旗舰结论带解析前提、README 夸大"的典型，`frontier-knowledge-hub` 是"有限引理可复算但只是重参数化"，`wufangsihan-bit` 与 `kangheng` 是诚实骨架/硬度归约。主目标上，先修掉 `sing_series` 的因子分解 bug（连乘 `N` 上偏差达 3/2），再用 599 样本 + 298 对抗 `N`（含 `19#`）证明：**有限个 `1_{p|N}` 条件能把 `b*(N)` 压到理论下界以下，但同时把 `y` 压得更低；联合不等式的最小余量 0.094，破坏它需要超出实测包络 2 倍的高频残余**——即硬核仍在 Goldbach 侧（`R²(t1) = 0.017`），不在小素因子模态。

## 33. Wave 14B 新增（2026-11-30 · `job_a449d16a_att_1` · MiniMax-M78 max）

- **14B-E1（精确证伪，勿再尝试"直接代入"）**：把 Runbo Li `arXiv:2610.18923v2` Thm 3 的 `0.52 - c` 显式化后喂进 Matomäki–Maynard–Shao `arXiv:1610.02017` 的转移原理，**不能**得到 `θ > 0.52 - c'` 的近等距三素数定理。判据 `α⁺ < 3α⁻` 中主元满足 `ρ⁺ ≥ ρ` ⇒ **`α⁺ ≥ 1`（任何主元）** ⇒ 必要条件 **`α⁻ > 1/3`**；而短区间素数下界常数的现纪录是 Li `arXiv:2308.04458v8` Thm 1B 的 `LB(θ)`：`0.520 → 0.004`、`0.525 → 0.249`（表内最大，`3·LB = 0.747 < 1`）。用 MMS 自己的主元（实算 `α⁺ = 2.8268`）需 `α⁻ > 0.9422`。**结论与 `c` 的数值无关**；`θ ∈ [0.518, 0.55]` 上 `θ* = 11/20`。
- **14B-E2（主元几何封死）**：MMS 小弧 Type II 估计（Lemma 5.6）要求 `P·min(E,F) ∈ [x^{1-θ}, x^θ]`，而其主元分解给出 `P·min(E,F) ∈ (x^{(1-b)/2}, x^{(1+b)/2}]`（`z = x^b`），即 `b ≤ 2θ - 1`；`b = 1/10` 恰为 `θ ≥ 11/20` 的来源。`θ = 0.52` 需 `b ≤ 0.04`，此时 `α⁺(1/4, 0.04) = 11.84`（更糟）。
- **14B-P1（部分成果）**：`γ*(θ)` 精确有理复现（Li Table 1 的 50/50 项逐位一致，`γ*(0.52) = 19/225`）；Li 公开 C++ 的区域谓词自动转译为 Python 并逐位复现 `U_C01 = 0.205494`、`U_C08 = 0.206760`；`γ` 敏感度 `≈ 3.8`，一阶模型给出 `c ≈ 3×10⁻⁴`（`θ* ≈ 0.5197`）。完整严格 `c` 需 1–2 周（报告 §4.4）。
- **14B-N1（审计）**：`goldbach-proofs #6896..#6901` 六条全部条件于仓库 `Main` 的 `riemannHypothesis` / `LFunction_eq_zero_re`；`exceptional-set-four-sevenths` 目录名误导（实为 GRH 下 `1/2+e` 的削弱）。Visio `#25` 完整覆盖 1+1 证书脚本的全部超越函数调用点；`#26` 在 Lean 4.36.0 下仅 `[propext, Quot.sound]`。
