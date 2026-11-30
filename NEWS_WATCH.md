# NEWS_WATCH · 网络巡检记录

> 初始化：2026-11-29（北京时间）· 执行者：job_hub_collect_index_att_1（claudecode / MiniMax-M78 max）
> 巡检节奏约定：**每隔数小时复跑一次**；每次追加一节 `## 第 N 轮巡检 · <日期时间>`，不覆盖历史。
> 记录原则：**区分「已发表 / 预印本 / 自述未验证」**；凡标 `[未验证]` 者一律不得当作事实引用。

---

## 第 1 轮巡检 · 2026-11-29

### 巡检范围

| 主题 | 检索方式 | 命中 |
|---|---|---|
| 二元哥德巴赫 1+1 总体状态 | WebSearch ×2 | 强猜想**仍未证明**；无同行评审证明 |
| 例外集合 / 显式主弧 | WebSearch + arXiv abs 页 | 2 篇 2026 新预印本 |
| 2026 年 11 月哥德巴赫新闻 | WebSearch | 3 条重大事件 |
| 三元哥德巴赫 Lean 形式化 | WebSearch | 1 条（已核实仓库） |
| RH / GRH 形式化 | WebSearch | 1 条重大事件（对本项目影响最大） |
| 奇偶性障碍 / 方法论不可能性 | WebFetch | 1 份系统性分析 |

---

## 🔴 头号发现：RH / GRH 的 Lean 形式化（2026-11-20 ~ 11-26）

**这条对本项目影响最大，因为三条本地战线（Our-Proof、goldbach-proofs、buchstab-switching）全部以 Dirichlet GRH 为前提。**

> ⭐⭐ **本轮补抓确认了最关键的一环**：`buchstab-switching` k3 引用的
> `lsernau/grh-lean` @ **`72fead102f663d5c7a407964a13dc0cf9d977207`**
> **就是 Sernau 的缩短版**（提交日期 2026-11-25T20:38:07Z，信息 "Lean proof of GRH"），
> 且其 `grh-compact/src/Statements.lean` **逐字定义了 `DirichletLNonvanishingRightOfHalf`**
> —— 与 k3 的前提名一字不差。
> **完整分析、三套接驳方案与工具链错配见 `sources/grh_bridge.md`。**

| 项 | 内容 |
|---|---|
| 宣称者 | **Levent Alpöge**（Anthropic；哈佛本科、普林斯顿博士，导师 Manjul Bhargava） |
| 日期 | **2026-11-20** 于个人站点（alpo.ge）发布 |
| 宣称内容 | 与 Claude 合作找到**黎曼猜想（RH）及其推广广义黎曼猜想（GRH）的证明**；称假以时日可证 ERH |
| 公开材料 | **无人类可读论文**——4 页说明 + **约 1,700 万行 Lean 代码**（14 个压缩包 `lean.tar.gz.part01–14`） |
| 规模 | 175,187 个文件/模块 |
| 开发周期 | 2026-10-06 → 2026-11-16（约 41 天）；时间线最后一项仅三个字母 "GRH" |
| 25 万页说法 | Alpöge 于 **11-23 改口称"那是个玩笑"**（原称 Claude 生成 >25 万页自然语言证明草稿） |
| **核验状态** | 见下 |

### 核验状态（**目前最强的形式化核验之一，但仍非学界公认**）

- **2026-11-21 13:55 UTC**：**Lean FRO 与 Mathlib Initiative 联合声明**——
  "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"，称有 "full confidence"。
- **Andrew Sutherland（MIT）** 维护核验页：全部 175,187 个模块在 Lean/Mathlib **v4.33.1** 上零错误编译；
  仅用三条标准公理（`propext`、`Quot.sound`、`Classical.choice`）；Mathlib 文件与官方缓存逐字节一致；
  第二次沙箱构建复现导出证明（61,570,595,788 字节，哈希相同）。Sutherland 称"有猫腻的概率约为零"。
- **独立内核**：**nanoda**（Rust）、**lean4lean**、**con-leche**、**con-ron** 与 Lean 官方内核均接受。
- **命题保真度**：用 `comparator` 与 `con-leche --compare` 对照 Mathlib-only 挑战文件，
  确认形式化命题就是 **Mathlib 自己的 `RiemannHypothesis` 定义**（这一步回应了 Buzzard 的核心质疑）。
- Sutherland 另将其与 **Robin 判别法、Lagarias 判别法**的独立形式化（不含 ζ 函数的除数和不等式）组合，同样过内核。
- 清华大学博士后**张凯羿**用 128 核服务器独立完成 Lean 核验，约 **8 小时 22 分**。
- **2026-11-25**：Anthropic 研究员 **Luke Sernau** 发布**大幅缩短版**——30 万行（可读）/ 7.6 万行（紧凑），
  Apache 许可，**11-26 通过多内核沙箱 Comparator 检查**。

### 范围限制与反对意见

- ⚠️ **"GRH" 仅指 Dirichlet L-函数**；**Dedekind ζ、Hecke L-函数、自守 L-函数均未核验**。ERH 未证。
- **Terence Tao**：在近期三项 AI 深度参与的数学结果中排为"最不可消化"——"一份巨大的、仅有 Lean 的证明"；
  初判似乎动用了**朗兰兹纲领与算术几何**。
- **Kevin Buzzard**：编译通过不等于形式化命题就是猜想本身（该质疑已由 comparator 比对回应，但需持续关注）。
- **James Maynard**：约 98% 置信正确。**丘成桐**："伟大的贡献……数学进入了一个新的纪元。"
  **Alex Kontorovich** 信心增强。
- **邓煜**（2026 菲尔兹奖）：可读版本出现前不评论；"至少拿出 500 页版本前看都不看"。
- **Andrew Granville**：公开材料"残缺混乱"，并质疑发布时点（Anthropic 11-19 纳斯达克上市）。
  Alpöge 承认"时间点糟糕透顶"，但称公布时机是个人决定。
- **克雷数学研究所**仍将 RH 列为 Active；其规则要求同行评审期刊发表 + 约 2 年验证期。
  个人网站声明与代码压缩包**不符合提交资格**。
- **同日另一份纯人工 GRH 证明**：斯坦福博士后 **Alessandro Masullo**《The Music of the Primes》900+ 页，
  由 Ravi Vakil（AMS 主席）紧急公布，Brian Conrad 已审阅数月，**明确声明未使用 AI**。

### 对本项目的直接含义（**待下一轮核实**）

1. 本地三个仓库都以 `DirichletLNonvanishingRightOfHalf`（`lsernau/grh-lean` @ `72fead1`）为前提。
   若 Dirichlet GRH 获确认，Our-Proof 的 Global 1+2 / 1+3 与 buchstab-switching 的 k3 全范围 1+3
   **在数学上即成为无条件结果**——但前提是形式化接口能对上。
2. our-proof.com 里程碑表把"RH 与 GRH"记为 **35% 权重、"已形式化验证"**，指向 `math.mit.edu/~drew/grh/`。
   需核实该链接指向的是 Sutherland 的核验页还是旧的 PrimeNumberTheoremAnd 项目。
3. **关键工程问题**：Sernau 的缩短版（Apache 许可，7.6 万–30 万行）是比 Alpöge 1,700 万行
   更现实的依赖目标。**建议优先级 P0**：评估能否把 Sernau 版接入 `External/CharacterSums/DirichletGRH.lean`
   以替换 `lsernau/grh-lean` 前提。
4. **注意**：`lsernau/grh-lean` 正是 Luke Sernau 本人的仓库——本地引用的 commit `72fead1`
   与 11-25 的缩短版是同一作者的前后两版工作。

---

## 🔴 发现 1b：OpenAI「准黎曼猜想」—— 2026 年文献中最大的活体风险

**本轮文献调研（85 条，逐条核验 arXiv 元数据）新发现的重大条目。**

| 项 | 内容 |
|---|---|
| 名称 | **The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) > 7/8** |
| 出处 | OpenAI `openai/math` 批量发布的 **family 003** |
| 日期 | 2026-09-30 定稿，**2026-10-06 发布** |
| 规模 | **199 页**人类证明 + **约 48.6 万行** Lean 形式化 |
| 结论 | **不是 RH** —— 是 Dirichlet/Hecke L-函数的**一致零点自由半平面 $\operatorname{Re}s>7/8$**（远超 Vinogradov–Korobov） |
| Lean 陈述 | 经**两个内核独立复核** |
| **人类证明** | 🔴 **`[未验证]`** —— **未经独立验证** |
| 第三方审计 | `tomoto0/quasi-rh-audit-public` 结论：**"major revision / not independently verified"** |

### 社区反应（**记录分歧**）

- **Kontorovich**："instant Fields Medal"；
- **Radziwiłł**："horribly written… immediate rejection"，但同时说他现在**能勾勒出证明**；
- **Sarnak**：拒绝称之为定理；
- **Calegari**："something was clearly missed"。

### ⚠️ 为什么这是本项目必须知道的事

**它是两篇 2026 年哥德巴赫头条论文的承重输入**：

| 论文 | 头条结论 | 依赖 |
|---|---|---|
| **Pintz–Althöfer** arXiv:2610.15559 | $E(X)\ll_\varepsilon X^{7/12+\varepsilon}$ | 需"所有 Dirichlet L-函数有固定零点自由半平面 $\operatorname{Re}s>\theta_0$" |
| **Li Huixi–Liu Zhixin** arXiv:2610.26756 | $E_\pm(N)\ll_\Theta N^{1/2}(\log N)^{100}$ | 准 RH，$\Theta<11/12$ |

> 🚫 **本库约定：不把 7/12 当作已证的例外集指数。**
> 当前最好的**无条件、有效**指数仍是 **Pintz 2018 的 0.72**（arXiv:1804.09084）；
> 其上叠加 **Zhao** 未评审的 7/10 宣称（arXiv:2511.05631）。

> 🎯 **与头号发现的关键区别**：
> **Alpöge / Sernau 的 RH+GRH 形式化**有 Lean FRO + Mathlib Initiative 联合背书、
> Sutherland 与 Rubinstein 的第三方独立构建、4 个独立内核、paranoid comparator 命题保真度核对，
> 且**形式化的是 Mathlib 自己的 `RiemannHypothesis` 定义**。
> **OpenAI 准 RH** 是**更弱的结论**（零点自由半平面，不是 RH），但**人类证明部分未验证**。
> **两者不可混为一谈。**

---

## 🔴 发现 1c：2026 年唯一显眼的 arXiv 1+1 宣称 —— 两周内被作者撤回

**Qazaqzeh–Rawashdeh, "An Elementary Proof of the Binary Goldbach Conjecture"**
arXiv:[2611.09007](https://arxiv.org/abs/2611.09007)（v1 2026-11-06，v2 2026-11-21）

- 宣称每个偶数 >4 是两个奇素数之和，依据是 $O(n/\ln^2n)$ 的有序哥德巴赫对界；
- **作者自行撤回**："A couple of flaws have been identified, and we hope they can be fixed in the near future."
- v2 无 PDF。

> 📌 **本库记录**：这是 2026 年 arXiv 上唯一显眼的 1+1 证明宣称，**已死**。
> 结合本轮统计，**2026 年所有 1+1 宣称（arXiv 与 Zenodo 合计 10 余条）无一成立**——
> 详见 `sources/literature_survey.md` §4。

---

## 🟠 发现 2：刘建亚–李嘉旻（山东大学）两篇预印本

### (a) 《Theorem (1+1.9) on the Goldbach Conjecture》— **无条件，2026-06**

| 项 | 内容 |
|---|---|
| arXiv | **2606.05224**（v1 2026-06；v2 2026-08-08） |
| 作者 | Jiamin Li（李嘉旻）、Jianya Liu（刘建亚），山东大学数学研究中心 |
| 宣称 | **无条件**结果，首次在定量意义上越过陈景润 1+2 的边界：把殆素数一侧允许的质因子数上限从 2 压到 **1.9** |
| 关键门槛 | 筛法下界常数须 ≥ **0.8429**（此前长期卡在 ~0.81）；靠新加权筛法 + **超过 1/2 级别的素数等分布引理** |
| 状态 | **预印本，未经同行评审**。1+1.9 距 1+1 仍有距离，指数越往下压难度指数级上升 |

### (b) 《A Conditional Proof of the Goldbach Conjecture》— **条件性，2026-11-13**

| 项 | 内容 |
|---|---|
| 来源 | **山东大学数学研究中心页面**（https://mrc.sdu.edu.cn/english/info/1018/1514.htm）；**未检索到 arXiv 编号** |
| 作者 | Jiamin Li、Jianya Liu（`lijiamin@mail.sdu.edu.cn`、`jyliu@sdu.edu.cn`） |
| 宣称 | "据我们所知，**首个对一切充分大偶数成立的二元哥德巴赫猜想条件性证明**" |
| 前提 | **Dirichlet GRH** + 两种附加**谱假设**之一（指定的零点自由区域，或更强的"所有谱零点实部为 1/2"） |
| 方法 | **完全脱离经典筛法与圆法**：用模 N 的奇 Dirichlet 特征的正交性提取光滑加权哥德巴赫相关；减去对角项与 Euler β-函数模型后，余项在 GRH 下定义 Hardy 空间上的**紧自伴 Hilbert–Schmidt 算子**；一个精确的二次型恒等式把计数误差与该算子联系，其范数由从谱构造的"对称四元数函数"的零点控制 |
| 结论强度 | 给出 Hardy–Littlewood 渐近的**数量级**，且两个素数都在 $N/3$ 与 $2N/3$ 之间 |
| 状态 | **未评审**。已有人（Samuel Allen Alexander）指出措辞异常、且两个谱条件中一个蕴含另一个，怀疑有 AI 参与 |
| 交叉印证 | Manifold Markets 存在"该条件性证明是否成立"的预测市场；`goldbach-proofs` 上游有分支 **`origin/codex/li-liu-s`**（疑为对应工作） |

> **本项目的意义**：这是**方法论层面的新路线**（谱算子范数），与本地三条战线（筛法 / 圆法显式证书 / Agent 众包）都不同。
> **建议**：下一轮找到全文并做一次技术评估；`goldbach-work` 的 `origin/codex/li-liu-s` 分支值得只读导出。

---

## 🟠 发现 3：三元哥德巴赫 Lean 4 形式化（2026-11-10 前后）

| 项 | 内容 |
|---|---|
| 仓库 | **https://github.com/calr3/ternary-goldbach**（分支 `cde-moebius`，Apache-2.0，2026-10-29 创建） |
| 形式化对象 | Harald Helfgott 2013 年三元（弱）哥德巴赫证明（arXiv:1501.05438v2） |
| 作者署名 | `formalization.yaml` 列出 **Charlie Reams** 与 **Harald Helfgott**（Helfgott 标注"参与"） |
| 规模 | 约 **19.4 万行**（Lean + 脚本 + 文档），**零 `sorry`**；主定理只用 Lean 三条标准公理 |
| 分工 | Reams 定顶层目标与拆任务；**Claude Code 写绝大部分 Lean 代码、脚本与文档** |
| 剩余外部假设 | 从 5 项降到 **2 项**：**PlattGRH**（Platt 的 GRH 数值验证）、**BinaryGoldbachInput**（偶数哥德巴赫验算至 4×10¹⁸）。$n\ge 10^{27}$ 只需 PlattGRH |
| Helfgott 参与 | 与 Claude 一起做了 **RSBounds** 形式化（2,429 模块），从中推出 Ramaré 的 Möbius 界 0.03/log x |
| ✅ **独立核验（更正本库先前记录）** | README 记录 **Steve Hubbard 在 commit `2301f04` 的独立 Comparator 运行已接受两条主定理**。仍然成立的是：之后的提交无 Comparator 记录，且无人类专家审过数学 |

### ⭐ 后续：首例"用 GRH 证明消解下游 GRH 假设"

**`elliotglazer/ternary-goldbach`**（2026-11-23 创建，11-26 推送，Lean v4.33.1）
建立在 Reams 的形式化之上**加上 Alpöge 已编译的 RH/GRH 证明**；
二元哥德巴赫验证至 564,386,325,504；
`CompletedGoldbach.ternary_goldbach` 公理集 `{propext, Classical.choice, Quot.sound}`（2026-11-24）。
⚠️ 2026-11-26 的 Palomar stock-verifier 彩排**未给出最终裁决**。

> 🎯 **这是本轮观察到的第一例"GRH 假设被 GRH 机器证明消解"的下游定理** ——
> 正是本库 `sources/grh_bridge.md` 方案 2 想做的事，已有先例可循。

### 在原证明中查出并修复的问题（11 处，README 列出）

| 位置 | 问题 | 处理 |
|---|---|---|
| 式 (6.77) | 关键常数写成 **0.5**，正确应为 **0.8102** | 连带修正后项目最终用 **0.8764** |
| 式 (5.32) | $v=2$ 时不成立：积分实为 **0.53344**，超书中上界 $0.37273\log 4\approx 0.5167$ | 修正 |
| 引用 Ramaré 1995 | 声称某乘积 ≤ 8，实际约 **8.0845**（**Ramaré 原式 (3.9) 本身有误**） | 换拆法绕开得 **7.04**（所需 < 7.284） |
| 定理 13.2.1 | 把两种尺度的主弧混在一起 | 整段重搭 |

**安全垫变化**：主弧"收入" 1.058259 → 1.049；劣弧"开销" 1.00948 → 1.0376；
安全垫从 $0.04877\,x^2/\kappa$ 缩到 $0.0114\,x^2/\kappa$（**缩水 75% 以上，但仍为正，定理成立**）。

### ⚠️ 关键限定

- 这是**已知定理的形式化**，**不是新结果**，更**不是 1+1 的进展**。
- Djalil Chafaï 的研究更新（11-14）明确指出：该项目**尚未被独立构建、审计或检查**；
  完整性与 AI 作者身份均为**项目自述**。
- 另有 `gersh/ternary-goldbach-lean` 声称 2026-08-29 已完成独立的三元哥德巴赫 Lean 形式化（未核实）。

> **对本项目的意义**：这是"长篇数值证明形式化"的**方法论样板**——尤其是
> **"外部假设显式化为 `Prop` 字段"** 的做法，与本地 `ClassicalBasicLemmas` / `External/Premises.lean` 完全同构。
> 另一个教训：**形式化的最大价值恰恰在于抓出人眼难以核对的常数错误**。

---

## 🟠 发现 3c：⚠️ "全范围 1+k" 赛道出现直接竞争者（**本轮从论文正文提取**）

本轮用 `uv run --with pypdf` 提取了 `Global_1_2.pdf` 正文（28 页），在其**参考文献表**中发现：

| 记录 | 作者 / 日期 | 结论 | 状态 |
|---|---|---|---|
| **Hexagon:2611.00415v1** | **W. Aquila**，2026 | 《Every even integer greater than 2 is a prime plus a product of at most **18** primes》—— 无条件 **18** 个素因子，**GRH 下 9 个** | 🔴 预印本，未评审；**"Hexagon" 是非 arXiv 的预印本平台** |
| **Hexagon:2610.00560v4** | **S. Hubbard**，2026 | 《A lower explicit threshold for Chen's theorem under GRH》—— 把 GRH 下阈值从 $\exp\exp 14$ 降到 **$\exp\exp 13.375$** | 🔴 预印本，未评审 |

> 🎯 **意义**：Our-Proof 的 Global 1+2（GRH）不是"全范围 1+k"赛道上唯一的成果 ——
> **Aquila 的 18/9 因子结果在同一赛道**（虽然弱得多）。
> **下一轮应抓取这两篇 Hexagon 预印本**并核对：
> (a) Hexagon 平台是什么（是否同行评审）；(b) 18/9 的严格陈述与假设范围；
> (c) Hubbard 的 13.375 是否已被 Our-Proof 采用（论文引用了 [11] 但主结果用的是 4600 的 $\log N$ 阈值，不是 $\exp\exp$）。

### 同时确认：Our-Proof 论文直接引用了 (1+1.9) 与 Alpöge 的 GRH 形式化

论文参考文献 **[6]** = Li–Liu, arXiv:2606.05224（Theorem (1+1.9)）——
正文用它说明"$N-p$ 合数时其素因子 $r\le q$ 可取 $r\le q^{0.9}$"。

论文参考文献 **[15]** = **L. Alpöge, "Lean proof of the Riemann hypothesis and of the generalized
Riemann hypothesis for Dirichlet L-functions," 20 November 2026. Author's announcement.
Theorem statements and independent verification by A. Sutherland.**
—— **论文的 GRH 前提直接来自 Alpöge 的 Lean 证明**，正文两处用它作 Dirichlet 零点定位定理的来源。

> ⭐ **这意味着 Our-Proof 的 Lean 形式化（工具链 v4.35.0）与 Sernau 缩短版
> （`lsernau/grh-lean`，同为 v4.35.0）工具链一致** —— 与 buchstab-switching / goldbach-work
> 的 v4.36.0 形成对比。接驳细节见 `sources/grh_bridge.md` §4。

### 生成式 AI 使用声明（论文原文）

> **Use of generative AI**
> Anthropic **Claude Code (Fable 5.2)** assisted with exploratory sieve work and large amount of
> computations. OpenAI **Codex (ChatGPT 6.2 Astra)** assisted with deriving and checking the proof,
> implementing and testing the numerical certificates (especially Section 4), preparing the manuscript
> and Lean formalisation.

> 📌 **本库记录**：这是一份由 AI 深度参与撰写与形式化的数学预印本。
> 证据等级保持 🟡（预印本 + 内部三方复核），**不因 AI 参与而升级或降级**，但引用时应同时说明。

---

## 🟠 发现 3b：4×10¹⁸ 验证前沿的三个越界努力（**含一个警示案例**）

同行评审前沿仍**精确**为 **$4\times10^{18}$**（Oliveira e Silva–Herzog–Pardi, *Math. Comp.* 83 (2014)；
约 770 单核 CPU-年；经 Ramaré–Saouter 蕴含奇数哥德巴赫至 **$8.37\times10^{26}$**）。

| 努力 | 宣称范围 | 状态 |
|---|---|---|
| **Gridbach**（gridbach.com，2025-04 浏览器/WASM 志愿网格） | $\approx 4.00051\times10^{18}$ | 🔴 未评审 |
| **"Goldbach-engine"**，Zenodo [10.5281/zenodo.23082138](https://doi.org/10.5281/zenodo.23082138)（2026-10，P. S. Antony Raj） | $[4\times10^{18},\,4.003\times10^{18})$ 全验证，合计 **$4.003\times10^{18}$**；每个数由 ≥2 个独立程序检查并附最小分拆见证、检查点、SHA-256 | 🔴 自出版未评审；**目前最可信的越界宣称** |
| **Hu Nanfang**，Zenodo [21890253](https://doi.org/10.5281/zenodo.21890253)（2026-08） | 4-GPU 推进 $[4\times10^{18},\,4.5\times10^{18})$；位图移位合取筛（不做素性测试），~$3\times10^{10}$ 整数/秒（约 96 核年等效）；存稿时完成 2.7% | 🔴 预计 **2027-02** |

### ⚠️ 警示案例：GPU 验证的撤回

**Llorente-Saguer**，arXiv:[2603.07850](https://arxiv.org/abs/2603.07850)（v1 2026-03，v2 2026-09）；
配套 "GoldbachGPU" arXiv:[2603.02621](https://arxiv.org/abs/2603.02621)

- v1 **宣称 $1.84\times10^{19}$**；
- **v2 在修正两处并发缺陷后撤回四 GPU 结果**，并明确**不再宣称新前沿**；
- 实际范围（~$10^{13}$）在既有记录之内。

> 🚫 **本库结论**：**$4\times10^{18}$ 与最小显式陈氏阈值 $\exp\exp 32.7$（约 $7\times10^{13}$ 位数字）
> 之间的鸿沟在计算上不可跨越。**
> **"有限验证 + 显式定理"的 1+1 路线在可预见的未来不可行** ——
> 这直接支持本项目"必须发明新数学工具"的次目标定位。

---

## 🟡 发现 4：例外集合方向的两篇 2026 新预印本

### (a) Grimmelt–Bhowmik《The exceptional set of the Goldbach problem》

| 项 | 内容 |
|---|---|
| arXiv | **2607.27282**（v1 2026-07-29；**v2 2026-08-13**） |
| 学科 | math.NT |
| 状态 | 已被 *Analysis Mathematica* 接收（"To appear"）；v2 仅为修正排印错误 |
| 性质 | **主体是综述**（Hardy–Littlewood 圆法 → Montgomery–Vaughan 1975 幂节省 → Pintz 2018 显式指数），面向未接触过这些技术的读者 |
| **新结果 1** | **主弧的完全显式公式**（保留 Dirichlet L-函数零点的贡献） |
| **新结果 2** | 在 **Hardy–Littlewood 猜想的稀疏版本**下，**例外零点（含 Siegel 零点）不存在** |
| 条件界 | 在 Dirichlet 零点实部 ≤ Θ < 3/4 的假设下 $|E(X)|\ll X^{2\Theta-1/2+\varepsilon}$ |
| **明确不证** | **不证明 $E(X)$ 为空**（即不证 1+1） |

> ⭐ **本地关联**：`unproved_gaps.json` 中 **3 条开放缺口**（`L-goldbach-prime-weight-extraction`、
> `L-goldbach-binary-pointwise-positivity`、另 1 条）的 `source` 字段**直接指向 `https://arxiv.org/abs/2607.27282v2`**。
> 即：**本地 164 条开放缺口中有 3 条的出处就是这篇论文**。已在 INDEX.md 中单列。

### (b) Pintz–Althöfer《The Goldbach exceptional set: an exponent 7/12 and conditional refinement》

| 项 | 内容 |
|---|---|
| arXiv | **2610.15559**（2026-10-11） |
| 作者 | János Pintz、Ingo Althöfer |
| 条件结论 | 结合 Pintz 的显式主弧公式与 Maynard–Pandey–Radziwiłł 指数和估计，
  在**所有 Dirichlet L-函数有公共零点自由半平面 $\operatorname{Re}s>\theta_0$** 的条件下得 $E(X)\ll_\varepsilon X^{7/12+\varepsilon}$ |
| 输入来源 | 归因于某 OpenAI 数学发布的"一致 7/8 定理" |
| 经典零点密度路线 | $E(X)\ll X^{g(\theta)+\varepsilon}$，$g(\theta)=\theta(5-4\theta)/(2(2-\theta))$，$1/2\le\theta\le 2/3$ |
| ⚠️ 状态 | **pith.science 的 AI 评审标记 "major revision"**；论文**声明使用了 ChatGPT 协助** |

### (c) 其他

- **Perelli–Pintz**《The exceptional set of Goldbach numbers within the set of squares》**arXiv:2610.29470**（2026-10）——
  同一套主弧机制用于倍平方数；pith 评审指出**定理 1 并非如陈述的那样无条件**。
- **Sicheng Zhou（MIT）**《Position-Preserving Zero-Packet Optimization for the Binary Goldbach Exceptional Set》
  Zenodo `10.5281/zenodo.22049141`（2026-08-21）——精化 Pintz–Zhao 零点包方法，
  声称在 Pintz–Zhao 零点位置/密度输入下 $E(X)\ll_\varepsilon X^{183/263+\varepsilon}$，附精确有理数证书。**未验证**。
- **Saouter 素性判别法 + 阶梯常数 + 25 级路径到 $10^{20}$ 以内的奇数哥德巴赫** arXiv:2611.00468 / 2611.00159（2026-11）——
  与本项目"显式证书"路线同源，**下轮细读**。

---

## 🟡 发现 5：奇偶性障碍的方法论综述（本地可直接引用）

**来源**：https://github.com/Kuberwastaken/goldbach/blob/main/ANALYSIS.md
（自述状态 **2026 年 7 月**，后记日期 **2026-07-23**；无署名，仅 GitHub handle。
自述综合 6 份研究档案与 104 篇论文归档。**属个人分析，非同行评审**，但论证与主流专家观点一致。）

### 论证的三道障碍（**注意：执行摘要说两道，§3 实际说三道**）

**① 圆法 $L^2$ 障碍**
- 设 $S(\alpha)=\sum_{n\le N}\Lambda(n)e(\alpha n)$，Parseval 把总 $L^2$ 质量固定在约 $N\log N$，大部分在劣弧上。
- 三元哥德巴赫有**三个变量**，可用 Hölder 多出一个上确界因子；二元**缺这个因子**，而期望主项只有约 $N$。
- **即使假设劣弧上逐点平方根抵消**，$\int_{\mathfrak m}|S|^2$ 仍约 $N^{1+\varepsilon}$，**仍高于主项**。
- GRH 只给**大小**信息，不给特定频率上的**符号与相位**。
- 设想中的出路是带符号积分 $\int_{\mathfrak m}S(\alpha)^2e(-N\alpha)\,d\alpha$ 中的抵消，
  但该积分**本质上就是素数对相关 $\sum\Lambda(n)\Lambda(N-n)$ 本身**——**循环论证**。
- 结论：**仅用大小的圆法论证在原理上不可能**（不是哥德巴赫本身不可证）。

**② 筛法奇偶性障碍**
- Selberg 的例子 $1\pm\lambda(n)$ 有**相同的 Type-I 整除信息**，但素数含量截然不同。
- Bombieri 渐近筛（经 Ford 2004 引用）：分布水平 1 下，$\Lambda_k$ 加权对象在 $k\ge 2$ 时有渐近；
  **$k=1$（素数计数）只能被夹在 0 与期望值 2 倍之间**，筛法无法确定它落在这个区间的哪里。
- 因此 **陈氏 1+2 是该方法的终点**；**即使完全 Elliott–Halberstam 也不给出 1+1**。
- GEH 下 Polymath8b 只得到"孪生素数或哥德巴赫数"的**析取**。
- **Tao 2014** 的加强版：关于 $n$ 的求和**线性**的论证在 Liouville 重加权下不变，
  因而**无法证明二元哥德巴赫，即便误差有界**。
- **缺失的输入**：对 $\sum_{m\sim M,\,k\sim K}\alpha_m\beta_k\Lambda(N-mk)$ 的**双线性 / Type-II 估计**。

**③ 密度 / 转换障碍（§3）**
- 引 Alsetri–Shao 2024：相对密度 $1-\varepsilon$ 的素数子集，其和集仍可漏掉正比例的偶数。
- 因此**密度、遍历或转换（transference）假设与哥德巴赫型失败相容**，不能证明全称命题。

### 该分析建议的可能出路

移位素数的 Type-II 估计 · 后 $L^2$ 的相位信息 · Siegel 零点策略 ·
新的逆加法结构 · 从函数域机制迁移到 $\mathbb{Z}$ · 某种未命名机制。

> **对本项目的意义**：这是**"死路记录"的现成框架**。本项目的人类意图明确要求
> **"遇到死路也不要紧，一切探索都应当被记录"**——建议在 INDEX.md 中把这三条障碍作为
> **"负面结果 / 已知不可能性"维度**单列，任何新提案都先对照这三道障碍做一次可行性筛。
> 注意该分析自己的免责声明：其"不可能性"针对**特定方法类**，不是"哥德巴赫不可证"。

---

## 🔵 发现 6：Zenodo 上的 1+1 "无条件证明"（**一律标为未验证**）

Zenodo 是**自出版平台，不是同行评审**。当前该平台上哥德巴赫相关的"证明"极多，且多数不成立。

| 记录 | 作者 / 日期 | 宣称 | 状态 |
|---|---|---|---|
| `zenodo.org/records/24364735` | Zitai Qin（秦子泰），2026-11-18/19 | 《An Unconditional Proof of the Strong Goldbach Conjecture (1+1)》——圆法 + von Mangoldt 权替换 + Laplace–Mellin 对偶 + Ramanujan–Mertens 抵消 + 二维振荡积分 | **`[未验证]`** 作者自称 Lean 形式化 >85% 完成（第 1–14 章 95%，第 15–20 章劣弧核心 70%），代码分阶段发布。**无独立验证报告** |
| `zenodo.org/records/18075598` | 2026-05 | 《Goldbach's Conjecture: Placeholder, Proof》 | **已撤回**——撤回说明列出五点理由，**首要一条即"未处理奇偶性障碍"** |
| `10.5281/zenodo.21731410` | — | 《A Proof of the Strong Goldbach Conjecture by Contradiction》 | `[未验证]` |
| `zenodo.org/records/20651244` / `21693740` | — | 《Structural Leverage Approach using Primorial Sieves》 | `[未验证]` |
| `zenodo.org/records/18715238` | — | 《Goldbach Conjecture Proof v3.5 (Density–0 Companion)》 | `[未验证]` |
| `10.5281/zenodo.19749058` | — | 《Proof via Symplectic Decomposition》 | `[未验证]` |
| `10.5281/zenodo.21781033` | — | 《Prime Spectral Hodge Module within H3QM》 | `[未验证]` |
| `10.5281/zenodo.20360087` | — | 《Proof via Wilson's Theorem and Density Positivity》 | `[未验证]` |
| `zenodo.org/records/20034544` | — | 《A Complete Proof of the Goldbach Conjecture》 | `[未验证]` |

> **处理约定**：本索引**不收录**上表任何一条作为证据。收录它们的唯一目的是
> **"死路/噪声记录"**。

### ✅ 补抓完成：撤回声明全文已取得（2026-11-29 本轮内）

**Zenodo `18075598` / DOI `10.5281/zenodo.20259171`**（Clifford Keeble，2026-05-17，v2.1）
**撤回五点理由全文已抓取**，见 **`sources/retraction_and_imports.md` §1**。要点：

- **(a)** 奇偶性障碍（Selberg 对筛法的阻碍）在 v1.0 中**自始至终未被处理**——而这正是
  Iwaniec、Friedlander、Maynard、Tao 等人七十年努力仍无纯筛法哥德巴赫证明的原因；
- **(b)** 核心"Goldbach–Jacobsthal 定理"是用**平均计数论证 + $O(p_k)$ 误差项**断言的，
  **不是逐点下界**——"误差项正是奇偶性障碍重现之处"；
- **(c)** 论文**自己的经验表自反驳**了主结论：$\max\text{gap}/(\log n)^2$ 在四个数量级上读数为
  **0.75、2.33、2.49、3.96**，逐数量级比值 **3.1×、1.07×、1.59×**，无回到有界行为的迹象；
- **(d)** 结构阈值 $N_0$ **未定义**——与 4×10¹⁸ 验算的桥要求 $N_0$ 有效有界且显式低于该值；
- **(e)** 广义方法蕴含未处理——v1.0 用同一套机器同时声称 Goldbach、孪生素数、Cramér，
  却未面对"**若这套机器成立，奇偶性障碍就被消解了**（那比三个猜想中的任何一个都更重要）"。

作者判定：**"What survives is nothing original."**（存活下来的没有原创内容。）
v1.0 的 §3.4 表被保留作为**主结论的反证记录**；v2.1 是诚实标记撤回的占位符，
并明确**不承诺**未来会填上。

> 🎯 **本库将其列为"必读负面教材"**，五条可操作教训已写入
> `sources/retraction_and_imports.md` §1 末表，其中两条直接对应本项目现状：
> **"平均计数 ≠ 逐点下界"**（与 ROADMAP 的"中心表示质量正密度"同理）与
> **"阈值必须显式计算并低于 4×10¹⁸"**（buchstab k3 的 `SmallEvenPremise` 是正确样板）。

### ✅ 补抓完成：两条 Zenodo 记录的完整元数据

- **`24364735`（秦子泰）**：2026-11-19，v3 且 **`is_last: false`**（版本仍在变），
  下载 94 / 浏览 246。自述 Lean 形式化 >85%，但**最关键的劣弧核心（第 15–20 章）仅 70%**。
  文件：`Academic Declaration.pdf`（505 KB）+ 主文（1.28 MB）。🔴 `[未验证]`。
- **`22049141`（周思成，MIT）**：2026-08-21，`is_last: false`，下载 41 / 浏览 155。
  方法创新：**"同时施加固定类密度界与无约束并集界以保留跨类集中信息"**，
  在 $A=263/80$ 处包不等式一致成立，最窄的固定非-Siegel 分支被界为 0.9995，
  有限优化用**精确有理不等式**证书。结论 $E(X)\ll_\varepsilon X^{183/263+\varepsilon}$ **条件依赖
  Pintz–Zhao 的零点位置与加权密度输入**。🟠 方法值得关注，结论未评审。

> ⚠️ **口径警告**：`183/263 ≈ 0.6958` 与 `buchstab-switching` `1+1/` 声称的
> $E(X)\le 3\sqrt X(\log X)^3$（$\ll X^{1/2}$，GRH 下、全范围、显式常数）**不是同一类结果**，
> 一个是无条件指数界但依赖零点输入，一个是 GRH 下的显式全范围界。**本库不直接比较二者。**

---

## 🟢 发现 7：其他相关动态（简记）

- **AI 辅助证明黎曼猜想的三位数学家回应**（丘成桐等）—— ncsti.gov.cn 2026-11-23 报道。
  丘成桐："这是一个伟大的贡献，也可以讲震动了全世界，表示数学进入了一个新的纪元。"
  同时强调"数学要往前迈进，还需要提出新的方案"。
- **25 位菲尔兹奖得主 2026 年 9 月联合声明**：数学解题并非研究的最终目标，
  而是实现概念性理解与洞察的工具。
- **Anthropic 2026-08**：Claude 把黎曼 ζ 函数**关键线上零点比例下界从 41.6% 提高到 67.2%**。
- **OpenAI 2026-10-06**：公布首批 **377 项数学结果**，几乎全部来自相对简单的提示词
  （与 Alpöge 数月反复探索的模式形成对比）。
- **《科学》杂志 2026-10 报道**：AI 生成的 Lean 代码曾在 OpenAI 高调的 Navier–Stokes 证明中
  **弱化原始英文命题的表述**——Lean 验证的仅是代码所指向的形式化目标，而非自然语言层面的数学问题。
  ⚠️ **这是本项目最需要警惕的失效模式**：本地所有仓库都依赖 `#print axioms` 与 comparator，
  但**命题保真度（statement fidelity）需要单独核对**。
- **2026-07 的假 Collatz "反证"** 利用了 Lean 内核 bug 且通过了旧版 nanoda——
  这是"为什么需要多个独立内核"的直接理由。本地 `run_comparator.sh` 同时用
  `leanchecker-paranoid` + `nanoda_bin` + 默认内核，**做法正确**。
- **our-proof.com 里程碑估值**（2026-11-24 22:51 北京时间）：整体 **35%**。
  详见 `sources/our_proof_snapshot.md` §5.1。

---

## 🔴 发现 8：⭐ 声称的"无条件零 sorry 陈氏定理"Lean 形式化（**最高价值待验证目标**）

**本轮 Lean 景观调研的最大意外。**

| 项 | 值 |
|---|---|
| 仓库 | **https://github.com/subfish-zhou/goldbach-lean** · 项目页 `subfish-zhou.github.io/goldbach-lean/` |
| 描述 | "A Lean 4 formalization of Chen's theorem (Goldbach 1+2)" |
| 创建 / 最后推送 | 2026-09-05 / **2026-11-14** |
| 星 / 许可 | 23 / Apache-2.0 |
| 工具链 | `leanprover/lean4:v4.33.0-rc1`，Mathlib `e4c91783…` |
| CI | `lean.yml` "Lean verification"，最后一次运行 **2026-11-14 成功** |
| 规模 | 107 MB；README 称 "201,756 effective lines" |

**字面陈述**（读自 `Goldbach/Statement.lean`）：
```lean
def ChenTheorem : Prop :=
  ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N →
    ∃ p q : ℕ, p.Prime ∧
      (q.Prime ∨ ∃ r s : ℕ, r.Prime ∧ s.Prime ∧ q = r * s) ∧ N = p + q
```
`Goldbach/Theorem.lean` 证 `theorem chen_theorem : ChenTheorem`，
经 `MathlibNt.ChensTheorem.chens_theorem_unconditional`，
另给定量的 `representation_lower_bound`，常数 `0.67 · 𝔖_Liu(N) · N / log²N`。

**最难的解析输入**：`SieveTheory.LiuWeight.liuPanCanonicalCoprimeTheorem_proved` ——
Pan (1975) 定理 2 的 Liu 特化（BV 型加权分布估计）。
一处**陈旧 docstring** 仍称其为 "Still-unproved analytic input"，
但 `LiuPanUnweightedUnconditional.lean` 证明了 `liuPanUnweightedTheorem2Specialization_proved`。

**主库无 `sorry`、无自定义 `axiom`**（命中只有 `sorryAx` 检测辅助、tactic 名 `withoutErrToSorry` 与一条注释；
真 sorry 只在独立的 `research/wu2008/` 树里）。
声明的核验配方（`docs/VERIFICATION.md`）：
`lake --wfail build`、`python3 scripts/check.py`、`lake env leanchecker --verbose Goldbach.Theorem`。

**⚠️ 限定**：
1. **未过 Palomar 核验** —— 仓库根目录没有 `Challenge.lean` / `comparator.json` / `formalization.yaml`，
   即**没走 comparator + nanoda + landrun 流水线**；
2. 明显是 AI 辅助且自审；
3. **本库未构建**。

**同一仓库还声称两条强于陈氏的结果**：
- **Li–Liu "1+1.9"**（`import Goldbach.OnePlusOneNine`）：
  `∃ K ≥ 4, ∀ N ≥ K even, ∃ p r q, p.Prime ∧ (r = 1 ∨ r.Prime) ∧ q.Prime ∧ N = p + r*q ∧ r^10 ≤ q^9`，
  另有 `(1/2500)·𝔖(N)·N/log²N < D19(N)` 与对每个 `κ < 515093/800000000` 的族。
  源论文 **arXiv:2606.05224**（未评审）
- **Wu04/Wu08 "1+1.8938"**（`research/wu2008/`）：`WuPaper.ClassicalSlots.one8938`，`r^5000 ≤ q^4469`；
  README 报告 4,151 模块构建、标准公理检查、`WR2ClassicalCertificate` 内核重放；
  闭合 3,764 模块 / 525,529 有效行

> 🎯 **对全库最高价值的单一行动**：独立执行上述核验配方，**先审计 `liuPanCanonicalCoprimeTheorem_proved`**。
> 若成立，里程碑表将新增**无条件的 1+2 与 1+1.9** —— 这会是本项目主目标方向上最大的实质进展。

### 相关的其他形式化状态（**纠正与补充**）

| 项 | 状态 |
|---|---|
| `sthubbar/goldbach-lean` `entries/bordignonstarichkova2024grh` | ✅ **Palomar 已注册 `PALOMAR-2026-10-28-000016 v2`，`trust.level: high`** —— GRH 下每个偶数 `N ≥ exp(exp(13.375))` 是 `p + P₂`；GRH 与 BS 定理 5/6/7 + 线性筛定理 4 是**显式假设，从不是公理** |
| **`teorth/IEANTN` `Goldbach.v1` 节点** | ✅ 维护者 **Terence Tao**，6 条断言**全部 `verified (lean-comparator)`**：偶数到 H ⟹ 奇数到 H+3；`odd_up_to_kadiri_lumley` ≈ **7.86·10²⁷**。节点自述 "does not prove the Goldbach conjecture" |
| `UyNewNas/chen-theorem-lean` | 🔴 **明确不是完成的证明**（条件链） |
| `nisbenz/goldbach-grh-lean` | 🔴 Lean v4.16.0 + **7–11 条显式公理**；自述 "Pointwise Strong (Binary) Goldbach remains OPEN" |
| `CaptainSude/Liouville-Goldbach` | ⚠️ **不是哥德巴赫**（加数可合）—— **被中文媒体误报为"AI 证明了哥德巴赫"的源头** |
| `addq0320-alt/goldbach-grh-lean4` | 🔴 "Conditional proof of binary Goldbach via GRH and spectral operators"（**刘–李路线**），2026-11-22 推送，未验证 |
| DeepMind `formal-conjectures` | `goldbach` 仍 **`research open`**；`twin_primes`、`elliott_halberstam` 同为 `research open`；**`RiemannHypothesis` 与 `GRH.generalized_riemann_hypothesis` 已标 `research solved` 并带 `formal_proof` 链接**；`ERH` 仍 `research open`；**`ErdosProblems/431`（Ostmann 逆哥德巴赫）已标 `research solved` 并接受 OpenAI 的 Lean 证明** |

### ⚠️ 两条结构性警告（本轮核实）

1. **`buchstab-switching` 的 k2（1+2）不能引用为全范围结果** ——
   顶层 README 说"每个偶数 N ≥ 4"，但**同一 README 的表格承认 `X_LS` 以下的有限区间开放**，
   代码只证了 `N ≥ 10^287` 以上的射线（分支提交信息 `4d542b4`："N >= 10^25000"）。
2. **`Our-Proof` 的 1+2 Lean 只覆盖两个切片** ——
   一格 `42.83 ≤ log N ≤ 43`（第 2 节）+ 尾部 `log N ≥ 4600`（第 3 节）；
   **中间 2,019 格（2,020 中的 2,019）只有 Python 验证器，没有 Lean**。
   另：Lean 用的普通筛代价 `0.0402` 比论文的 `0.0420627` **更保守**。

### ⚠️ `buchstab-switching` 本地核验产物的可信度

`k3/comparator_output.txt` 记录的是一次 **Lean 4.37.0-rc1 on Windows**（非锁定的 4.36.0）、
带 `lake comparator --inadvisably-no-sandbox` 的运行，文件内含明确警告
**"Sandbox disabled, this run is not trustworthy."**
它确实显示三条主定理公理为 `[propext, Classical.choice, Quot.sound]`、
nanoda + Lean 默认内核 + paranoid 内核均接受、`sorryAx` 负向彩排正确。
**当作冒烟测试，不是审计。**

---

## 🟢 发现 9：2025–2026 年 AI 在数论开放问题上的进展（时间线要点）

> 完整时间线见 `sources/lean_landscape.md` §2.5。

| 日期 | 事件 | 要点 |
|---|---|---|
| 2024-09 → 2025-04 | **Tao 的 Equational Theories Project** | 4,694 条等式律之间全部 **22,028,942** 个蕴含判定并机器核验。⚠️ **大部分自动化是"老式 AI"（Vampire、Prover9、Mace4、Z3、Kissat），不是 LLM** |
| 2025-10-17/20 | ⚠️ **OpenAI "10 个 Erdős 问题" 撤回事件** | Bloom 反驳"open"只意味着他本人不知道已有解答，称 "dramatic misrepresentation"；Weil 与 Bubeck 删帖道歉。**这一时期最重要的校准事件** |
| 2026-05-21 / 10-08 | ⭐ **AlphaProof Nexus**（***Science***，DOI 10.1126/science.aej2213） | **这一时期最严谨的 AI 开放问题结果，且已同行评审**：353 个 Erdős 问题中自主解决 9 个。⚠️ 事后消融发现基础"生成-验证" agent 也能解决全部 9 个 |
| 2026-08-31 → 09 | **有界素数间隙一周三记录** | 240（人类）→ 212/188 → **186**（OpenAI GPT-6 Astra）→ 182。**246（Polymath 8b, 2014）仍是最后一个经评审的界**。**奇偶性障碍把纯筛法封顶在 H₁ ≤ 6；没有 AI 系统越过它** |
| 2026-09-08 | **OpenAI Navier–Stokes** | ~88 小时、~10,000 agents、17 小时完成 Lean 形式化。OpenAI "does not intend to claim the Millennium Prize" |
| **2026-10-06** | ⚠️ **`erdosproblems.com` 冻结** | Bloom：评论冻结、**不再给状态标签**。理由："the vast majority of the comments the site receives now are people announcing AI-generated proofs"；想消除 "the OPEN→SOLVED dopamine hit"。结语："Use AI as you like — but do not abandon mathematics as a human activity." **对本库的后果：`erdosproblems.com` 不能再当进度条** |
| 2026-10-06 | **`github.com/openai/math`** | 375 族 / 730 份手稿；~42% 头条结果有 Lean 形式化。⚠️ **README 上没有内核版本、公理列表、检查器日志或 Comparator 结果——有 Lean 文件本身不构成内核核验** |
| 2026-11 | **Formal Conjectures v2** | 7,559 陈述、1,642 开放猜想。**只有 17.3% 的 `research_solved` 陈述有已知形式证明**；`FC100OpenSet1` 基线是确定的 **0%** |

> ⚠️ **没有发生的事**：没有 AI 证明二元哥德巴赫；没有 AI 证明孪生素数猜想（H₁=2）——
> **奇偶性障碍仍在**；没有 AI 系统从"改进常数"跨到"发明新理论"。

---

## 本轮结论

1. **强哥德巴赫 1+1 仍未证明。** 无任何同行评审证明；2026 年 arXiv 上唯一显眼的 1+1 宣称
   （arXiv:2611.09007）在两周内被作者撤回；Zenodo 上 10 余条"证明"无一成立。
2. **2026 年 11 月是异常密集的月份**：RH/GRH 形式化（11-20 / 11-25 缩短版）、刘–李条件性证明（11-13）、
   三元哥德巴赫形式化（~11-10）、Our-Proof Global 1+2 预印本（11-27）、
   OpenAI 准 RH（10-06）、Qazaqzeh–Rawashdeh 撤回（11-21）。
3. **对本项目影响最大的单一事件是 RH/GRH 的形式化**——它是三条本地战线的共同前提，
   且**本轮已确认 `buchstab-switching` 引用的 commit `72fead1` 就是 Sernau 缩短版，
   命题名 `DirichletLNonvanishingRightOfHalf` 一字不差**。见 `sources/grh_bridge.md`。
4. **方法论上出现了一条全新路线**（刘–李的 Hardy 空间紧自伴算子谱范数），
   与本地三条战线（显式筛法证书 / 圆法显式主弧 / Agent 众包 Lean 引理）**均不重叠**，值得单独立项评估。
5. **奇偶性障碍 + 圆法 $L^2$ 障碍 + 密度转换障碍** 构成本项目的"已知死路"基线。
   **Ford–Maynard（arXiv:2407.14368）已把奇偶性障碍精确定量**：
   任何 1+1 计划必须表述为"能注入多少 Type II 信息"，而非"更好的筛法常数"。
6. **已知最干净的 1+1 条件性路线是 Huang–Li（arXiv:2005.03811）**：
   EH + Möbius 扭 EH（分布水平之和 > 1）⟹ 充分大偶数的二元哥德巴赫。
7. **⚠️ 2026 年文献的最大活体风险是 OpenAI 准黎曼猜想**（199 页人类证明未验证）——
   它是 Pintz–Althöfer 7/12 与 Li–Liu $N^{1/2}(\log N)^{100}$ 的承重输入。
   **本库不把 7/12 当作已证**；最好的无条件有效指数仍是 Pintz 2018 的 0.72。
8. **"有限验证 + 显式定理"的路线已死**：$4\times10^{18}$ 与 $\exp\exp 32.7$ 之间计算上不可跨越
   （且已有 GPU 验证因并发缺陷撤回的先例）。**这直接支持"必须发明新数学工具"的次目标定位。**
9. **"Global 1+2" 在文献界尚无独立确认** —— 本地 Our-Proof 的 Zenodo 预印本确有其文，
   但最接近的已核验结果是 BJS Thm 5（$p+P_{e^{29.3}}$）。保持 🟡 预印本标记。
10. ⭐ **最高价值待验证目标：`subfish-zhou/goldbach-lean`** 声称给出**无条件、零 sorry 的陈氏 1+2**
    （外加 Li–Liu 1+1.9 与 Wu 1+1.8938），CI 2026-11-14 成功，但**未过 Palomar 流程**。
    若独立核验成立，里程碑表将新增**无条件的 1+2 与 1+1.9**。
11. ⭐ **三条战线都已具备接入 GRH 机器证明的条件**，但状态各不相同：
    `Our-Proof` 1+2 **已接入**；`goldbach-work` **已 vendored 源码但生产核验关闭**
    （阻塞点是允许清单配置，**不是证明**）；`buchstab-switching` **未接入**。
12. ⭐ **`buchstab-switching` k3 的另外三条前提都有现成已核验证明可用**：
    `SchoenfeldPrimePremise` ← `AndrewVSutherland/schoenfeld-rh-lean`；
    `MertensPrimeSumPremise` ← PNT+ `IEANTN/Mertens.lean`；
    AP-PNT ← Mathlib（2026-11-11 合入）。**接上后 k3 只剩 `SmallEvenPremise` 一条外部前提。**
13. ⚠️ **两条结构性警告**：`buchstab-switching` 的 k2 **不能引用为全范围 1+2**；
    `Our-Proof` 的 1+2 Lean **只覆盖 2 个切片，中间 2,019 格只有 Python**。
14. **核验阶梯现在显式了**（Lean FRO / Buzzard-Xena 四条标准）——
    几乎所有失败的宣称都倒在**第 1 级（命题保真）或第 3 级（代码是否真证了命题）**，而非第 4 级（内核）。

## 下一轮巡检待办

- [ ] **P0** ⭐⭐ **独立核验 `subfish-zhou/goldbach-lean`**：
      `lake exe cache get && lake --wfail build && lake env leanchecker --verbose Goldbach.Theorem && python3 scripts/check.py`
      （`leanprover/lean4:v4.33.0-rc1`），**先审计 `liuPanCanonicalCoprimeTheorem_proved`**。
      若成立 → 里程碑表新增**无条件 1+2 与 1+1.9**
- [ ] **P0** 抓取 Luke Sernau 缩短版 RH/GRH 形式化仓库，评估能否替换 `lsernau/grh-lean` @ `72fead1` 前提
      —— ✅ **元数据与 Statements.lean 已抓取确认**（见 `sources/grh_bridge.md`）；
      ✅ **`math.mit.edu/~drew/grh/` 与 `/shortgrh/` 已完整读取**（见 `sources/lean_landscape.md` §2.2）；
      ⬜ **剩余**：独立 checkout + `lake exe cache get && lake build` + `scripts/PrintAxioms.lean`；
      ⬜ 抓 `grh-compact/README.md` 与 `grh/GUIDE.md` 确认 5 条定理的导出名
- [ ] **P0** ⭐ **把 `AndrewVSutherland/schoenfeld-rh-lean` 的 `schoenfeld_strict_bound` 接入 buchstab-switching**
      以消解 `SchoenfeldPrimePremise`（`External/SchoenfeldRH/PrimeCountingRH.lean`）
- [ ] **P0** ⭐ **把 PNT+ `IEANTN/Mertens.lean` 的 Mertens I/II/III 移植到 `External/MertensSums/`**
      以消解 `MertensPrimeSumPremise`
- [ ] **P0** ⭐ **重新启用 `goldbach-work` 生产 Jenkins 的 GRH 核验** ——
      `ResearchSupport.GRH` 已 vendored（795 文件，0 sorry/axiom）且 `CheckerSuite.GRHConsumer` 已证合取；
      **阻塞点是允许清单/构建列表的相互作用，不是证明**（属导演/维护者决策）
- [ ] **P0** 抓取 `alpo.ge/remark.pdf`（Alpöge 4 页说明；本机无 poppler，需先解决 PDF 提取）
- [ ] **P0** 找到刘–李《A Conditional Proof of the Goldbach Conjecture》全文；只读导出 `origin/codex/li-liu-s`
- [ ] **P0** 追踪 **OpenAI 准黎曼猜想**的第三方审计进展（`tomoto0/quasi-rh-audit-public`）——
      它是 7/12 与 Li–Liu 的承重输入
- [ ] **P1** 对比 **Li–Liu arXiv:2610.15784**（Linnik 6 个 2 的幂）与 `1+1/` 分支的 K=12（假设与范围）
- [ ] **P1** 请专家核查 **Li–Liu (1+1.9)**（arXiv:2606.05224）—— 若成立将整体取代陈氏定理
- [ ] **P1** 采纳 **Lean FRO / Buzzard-Xena 四条核验标准**为本库验收标准（见 `sources/lean_landscape.md` §3.1）
- [ ] **P1** 挖掘 **`sthubbar/goldbach-lean`（41 条）+ Palomar 注册表 + IEANTN 节点**，
      再动手造新东西；并采纳 IEANTN 的节点/证据等级格式
- [x] ~~**P1** 抓取 Zenodo `18075598` 的撤回声明全文~~ —— ✅ **本轮已完成**，见 `sources/retraction_and_imports.md` §1
- [x] ~~**P1** 抓取 `goldbach.tech/verified-imports.json`~~ —— ✅ **本轮已完成**（5,564 模块），见同上 §2
- [ ] **P1** 用浏览器环境（Playwright/Tabbit）抓 our-proof.com 前端 API（解题记录 / 数学地图 / 排行榜）
- [ ] **P1** 抓取 arXiv:2610.15559（Pintz–Althöfer）与 2610.29470（Perelli–Pintz）全文
- [ ] **P1** **重新导出 `unproved_gaps.json` / `status_snapshot.json`**（本地快照 2026-11-25，已过时 4 天）
- [ ] **P1** 生成本地 `assets/verified_modules_index.md`（5,564 模块按簇分组 + SHA-256）
- [ ] **P2** 核实 `gersh/ternary-goldbach-lean`（2026-08-29 声称完成）
- [ ] **P2** 抓取 Alpöge 4 页说明 `remark.pdf` 与 Sutherland 核验页全文
- [ ] **P2** 抓取 `calr3/ternary-goldbach` 的 `HYPOTHESES.md`（11 处修正完整清单）
- [ ] **P2** 巡检 arXiv math.NT recent 列表，建立周度快照
- [x] ~~**P2** 安装 `pypdf`，提取 `Global_1_2.pdf` 正文~~ —— ✅ **本轮已完成**
      （`uv run --with pypdf`，28 页 75,284 字符；见 `sources/our_proof_snapshot.md` §8）
- [ ] **P1** 抓取 **Hexagon:2611.00415v1**（Aquila，18/9 因子）与 **Hexagon:2610.00560v4**（Hubbard，$\exp\exp 13.375$）；
      核实 "Hexagon" 平台性质（Our-Proof 论文的 [11][14]）
- [ ] **P1** 向 Our-Proof 作者确认：`review/REVIEW.md` 提到的 "GM (1709.07609v3)"
      未出现在论文参考文献表中（论文用的是 Lee–Nosal = LN）
- [ ] **P2** 追踪 Zenodo `24364735` 的后续版本（当前 `is_last: false`）与秦子泰的 Lean 代码发布

---

## 追加巡检 · 2026-11-29 晚（Wave 2 · `job_m78_wave2_audit_subfish_and_weaks_att_1`）

> 本节补录 **§发现 8（`subfish-zhou/goldbach-lean`）** 与 **`buchstab-switching` 2026-11-28~29 变更** 的增量。
> 完整审计见 `explorations/WAVE2_AUDIT_SUBFISH_AND_WEAKS.md`；死路与伪证明特征见 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §6。

### A. `subfish-zhou/goldbach-lean` —— 源码级四级核验的增量结论

| 级别 | 本轮新增事实 |
|---|---|
| 元数据 | created 2026-09-05 · **pushed_at 2026-11-14** · 23★ · 107,235 KB · **2 open issues（均为工具小修：Blueprint 行锚、发布文本扫描覆盖面；无数学争议）** |
| 分支 | `main@9d4c3a4`(**10-28**) · `codex/palomar-lean435-module@f1b16d6`(**11-14，最新**，Lean 4.35 移植) · `codex/palomar-publication@b46865c`(11-06) · `integrate/liliu19-latest`(09-07) · `1.8938`(09-16) |
| CI | `Lean verification` 在 `main@9d4c3a4`（10-28）与 `codex/palomar-lean435-module@f1b16d6`（11-14）均 **success** |
| L1 命题保真 | ✅ **通过**。`Goldbach/Statement.lean:16-19` 与 `Goldbach/OnePlusOneNine.lean:15-18` 逐字使用 Mathlib `Nat.Prime`/`Even`；`r^10 ≤ q^9` ⟺ 论文 `r ≤ q^{a−1}`（a = 19/10）。**无弱化、无附加前提、无自定义谓词** |
| 依赖锥卫生 | ✅ `Goldbach.All` 闭包 **1,451 本地文件 / 235,839 行**，`sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`debug.skipKernelTC` **命中 0**（脚本 `workspaces/…/work/scan_closure.py`）。全仓唯一 `axiom`（PNT+ tactic 的故意矛盾公理）不在闭包内 |
| 自述"未证输入" | ✅ **两处均已闭合**：Pan 1975 定理 2 的 Liu 特化 → `LiuPanUnweightedUnconditional.lean:49,104`；Kloosterman 完整 Weil 界 → `LiLiuPrereqFouvryCompleteWeil.lean:32,42`（Harcos/Stepanov 初等证明） |
| L3 comparator | 🟠 分支 `codex/palomar-publication` 含 `Palomar/Challenge.lean`（独立陈述 + `sorry`）、`Palomar/Solution.lean`、`Palomar/comparator.json`（`permitted_axioms = [propext, Quot.sound, Classical.choice]`）、`formalization.yaml`（作者 Ziyu Zhou，ORCID 0009-0009-7661-7545）。作者自述 "agent-reviewed, local Palomar mechanical replay passed"，并称 nanoda / paranoid / lean4lean / con-leche / con-ron 均接受；**Palomar 公开注册表仍无 Chen/Goldbach 条目**（"Hosted capacity preflight and registry publication occur during submission"） |

> 🎯 **对"发现 8"结论的修订**：原文"未过 Palomar 流程"仍成立，但应补一句"**已备齐 Palomar 提交物并自述本地多内核回放通过，只是尚未注册**"。
> 本库立场不变：**未独立构建 = 未采信**；本轮独立构建结果见 `WAVE2_AUDIT_SUBFISH_AND_WEAKS.md` §2.2。

### B. 山东大学路线的证据强度（**修正 §发现 2 的隐含判断**）

- **Hexagon `2611.00788`**（2026-11-21，Yilin Liu）：页面自标 **"Primarily AI-generated text" / "Human understanding: no parts"**（GPT-6.2 Astra），4 页，未评审；**只反驳条件性证明的谱假设 R，全文未提 1+1.9**。
- **SolveAtHome #6272**（2026-10-27，@maxime-fleury，模型标签 deepseek-v4.1-flash）：审的是 **1+1.745 扩展**（v2 论文本身不含 1.745），自判 **"CATEGORY C — conditional corollary, not a proved theorem"**，缺口是量词一致性 (U)；明确 "parity obstruction remains"；**triage 记录写明未执行其文件、未复算数值**。
- **arXiv:2606.05224v2**（v1 2026-06-01 / v2 2026-08-08，66 页，MSC 11P32/11N05/11N36）：**0 引用、无同行评审、全网未检索到任何专家直接评价**（陶哲轩、梅纳德均无）。
- **结论**：应把"山东大学路线已被证无法走通"精确化为"**条件性 1+1（谱假设 R/S）遭未评审 AI 反驳；无条件 1+1.9 未被反驳、未被评审**"。详见 `DEAD_ENDS_AND_EXPLORATIONS.md` §6.1。

### C. `buchstab-switching`（Visio-Vanitas）2026-11-28 ~ 11-29 变更 —— **旧记录已过时**

| 分支 | 顶端 | 关键提交 |
|---|---|---|
| `main` | `f6a583f`（11-29） | **`c47c508` Formalize the all-even 1+2 theorem under Dirichlet GRH and the finite Goldbach verification** · `81bcb66` K2 v2 论文 · `4bf9c3e` 完整复现指南 + **MD5/SHA-256 校验锁** · `cf6e996` 英文 README 同步 · `f6a583f` "use more measured wording" |
| `feat/k2-pure-grh-v436` | `e30b263`（11-29） | `4d542b4`（已记录：N ≥ 10^25000）→ **`14e3e66` Release the verified K2 finite switching proof and full GRH range** → `7042186` K2 v2 论文与复现链接 |
| `feat/one-plus-one-v436`（**新**） | `00452dc`（11-29） | `f878d4a` GRH 全范围 1+1 例外集 / 短区间 / **Linnik–Goldbach K=22** → `eef391f`/`d5081e7` v2 **K=18** → **`00452dc` v3：1A (C=3)、1B (C₁=2, 21/20)、初等 Linnik–Goldbach K=12** |
| `main` 合并 | `9fdb2b2`（11-28） | PR #7（HymnOfLight/paper/three-almost-primes）+ `c4a0875` 加权筛论文与复现检查 |

**README 的新声明（取代旧警告"k2 不能引用为全范围结果"）**：

- 仅在**纯 Dirichlet GRH**（`DirichletLNonvanishingRightOfHalf`，逐字取自 `lsernau/grh-lean@72fead1`）下，
  **所有偶数 N ≥ 4×10¹⁸** 是 `p + m`（Ω(m) ≤ 2），主定理 `BuchstabSwitchingK2.chen_above_4e18_pure_grh`；
- 与 `External.SmallEvenPremise`（4 ≤ N < 4×10¹⁸ 的经典有限验证，其中 **N < 200 已在 Lean 内核内证毕**）结合，
  得到**覆盖全部偶数 N ≥ 4** 的 `all_even_one_plus_two_pure_grh`；
- 四段无缝拼接：`[4, 4e18)` 外部有限验证 · `[4e18, 1e1600]` `FiniteSlabs/`（18 个精细分块、264 个 rounded 分片）·
  `[1e1600, 1e25000]` `CoarseLinearBridge`（551 单元）· `[1e25000, ∞)` `TailPureGRH/EastTrackClosure`；
- v2 验收记录（锁定提交 `c47c50856b`）：`k2/` **6,960 个 `.lean` / 599,884 行 / 6,953 个 `.olean`**；
  `AxiomsCheckK2` **PASS**（247 组公理清单仅 `[propext, Classical.choice, Quot.sound]`）；`quick_verify.py` **4/4**；
  `leanchecker -v BuchstabSwitchingK2.AllEvenOnePlusTwo` **PASS**；`leanexport` 导出 5,665,725,784 B / 151,053 条定理记录；
- **外部前提只剩 `External.SmallEvenPremise` 一条**。

> ⚠️ **本库立场**：仍为"未独立构建 = 未采信"。但旧结论"k2 只覆盖 N ≥ 10^25000 射线"**已过时**，
> 现在是"GRH 下 N ≥ 4×10¹⁸ 全覆盖 + 一条经典有限验证前提"。**Track A 的外部依赖清单需相应修订**。
> 另注：`k3/`（1+3）与 `k4/`（1+4）仍保留 3 条经典解析前提（`JSLemma51Premise`、`SchoenfeldPrimePremise`、
> `MertensPrimeSumPremise`）作为开放贡献目标；`k2/` 与 `k3/`/`k4/` 的工具链不同（4.36.0 vs 4.37.0-rc1）。

### D. 本轮新增待办

- [ ] **P0** 完成并回填 `subfish-zhou/goldbach-lean` 的独立构建 + 公理报告（`WAVE2_AUDIT_SUBFISH_AND_WEAKS.md` §2.2）
- [ ] **P0** 请人类专家对照 Harcos 原文复核 Stepanov/Weil 链（`LiLiuPrereqFouvryStepanovParameters.lean:23-30`）
- [ ] **P0** 修订 `assets/open_gaps_current.md` / `research/gaps.json`：
      `L-goldbach-beaumont-central-local-prediction` 改判"已证伪"；补录 B13 链终点缺口
- [ ] **P0** 修订 Track A 外部依赖清单（`buchstab-switching` k2 现为 N ≥ 4×10¹⁸ 全覆盖 + `SmallEvenPremise`）
- [ ] **P1** 跟踪 `codex/palomar-publication` 是否进入 Palomar 注册表
- [ ] **P1** 独立构建 `BeaumontCentralGapDensity.lean`（`siegelWalfisz`，五个已核验定理的共同根）
- [ ] **P2** 抓取 `feat/one-plus-one-v436` 的 v3 论文（1A C=3 / 1B C₁=2 / Linnik–Goldbach K=12）

---

## 第 2 轮巡检 · 2026-11-29 晚（Wave 2B · `job_m78_wave2_eh_mu_and_nogo_att_1`）

> 巡检窗口：2026-11-29 **13:50–14:40 UTC**（北京时间 21:50–22:40）· 执行者：claudecode / MiniMax-M78 max
> 方法：GitHub REST API（commits / branches / issues / pulls / trees）+ our-proof.com 前端 API（`/goldbach/api/pool/*`）
> + arXiv API（`export.arxiv.org/api/query`）+ arXiv 列表页（`/list/math.NT/recent|new`）+ WebSearch ×4。
> 完整分析见 `explorations/WAVE2_EH_MU_AND_NOGO.md`；本轮死路见 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §8。

### A. `Visio-Vanitas/buchstab-switching` —— **无新提交**（自 13:21:14Z 起静止）

| 项 | 本轮实测 |
|---|---|
| `main` | `f6a583f`（2026-11-29T13:21:12Z，"doc: use more measured wording"）—— **与 Wave 2A 记录一致，无新增** |
| 全部 10 个分支 | `claude/project-thread-mswplv` `5be2d02` · `feat/k2-pure-grh-v436` `e30b263` · `feat/k3-all-even-certificate` `ddeaeef` · `feat/one-plus-one-v436` `00452dc` · `fix/k3-audit-closure` `781f913` · `lean-v4.36.0-native` `12ec5b4` · `lean-v4.36.0` `4b30430` · `main` `f6a583f` · `on-dev` `c8d421e` · `refactor/k3-binary-reflection` `cca8048` —— **全部与 Wave 2A 相同** |
| 仓库元数据 | created 2026-11-25T17:50:07Z · pushed_at 2026-11-29T13:21:14Z · **4★** · **1 open issue** · default `main` |
| 唯一开放 issue | **#6**「关于消除 `MertensPrimeSumPremise` 的架构咨询」（2026-11-28 开，仍未回复）—— 与 `NEWS_WATCH` 待办 P0「把 PNT+ `IEANTN/Mertens.lean` 移植到 `External/MertensSums/`」直接相关 |
| PR #8 | 已合并（2026-11-28T15:49Z）：`docs(1+1): add independent Windows Lean 4 & zero-float verification log (a477ae93)` |
| 名下其他仓库 | `goldbach-proofs`（fork，pushed 11-28T14:01Z）· `lean-prune-tools`（11-25）· `riemann-hypothesis`（fork，11-25）· `ccide`（11-21）—— **无新仓库** |

### B. `CGandGameEngineLearner/goldbach-proofs` —— ⭐ **本轮唯一有实质更新的核心链接**（14:22–14:32Z，**派单之后**）

| 提交 | 时间 (UTC) | 内容 |
|---|---|---|
| `8a6d7bd` | 14:29:30 | **Add importable Goldbach tool modules with parametric minor-arc bounds**（6 文件，+822 行） |
| `186cef0`（PR #6580，已合并） | 14:32:10 | **Clarify Goldbach route inputs and finite coverage**（ROADMAP + gaps.json + route.json ×2 + task.json） |

**`8a6d7bd` 的四个新社区模块**（`lean/Conjectures/Goldbach/`，Lean v4.36.0 + Mathlib `fc4f59e5`，
`#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`；自述**尚未进入线上受信模块索引**）：

| 模块 | 主定理（据 `research/notes/goldbach-import-tools-2026-11-29.md`） |
|---|---|
| `MinorBilinearSupport` | **参数化截断 `K`** 的次弧双线性型：`‖I n (cut K)(cut K)‖ ≤ ((K+1)log n)²`、`‖I n (cut K)(rest K)‖ ≤ √((K+1)(log n)²)·√((n+1)(log n)²)`、双线性分解；`re_bilin_self_ge` 把带符号次弧下界化为「高高项 − 显式低段预算」 |
| `MinorMarginToGoldbach` | **单点证书**：主弧实部 `≥ c·n` + 高高项 `Re I n (rest K)(rest K)` 超过显式低段预算 ⟹ `n` 是两素数之和 |
| `MajorUpperToGoldbach` | 主弧上界 `Re major n ≤ conv w w n + e·n`（对每个 `e>0` 最终成立）⟹ 充分大偶数都是两素数之和 —— **主猜想（充分大范围）在主弧语言下恰好等价于主弧实部的上界** |
| `FullGoldbachFromMinor` | **最后一公里**：有限核验到 `B` + 主弧下界 + 带符号次弧下界 `−(c/2)n ≤ Re minor n` ⟹ **每个** `n ≥ 4` 的偶数都是两素数之和；`_aux.eventual_form` 把已核验的 `ArcMajorFloor` 与开放的 `ArcMinorSaving` 接到同一接口 |

> ⚠️ **本库立场**：这是**接口层**进展，不是数学进展。`eventual_form` 的有限前提 `∀ B, …` 在逻辑上等价于结论的有限部分
> （作者自己写明），因此其作用是把「有限核验」与「次弧估计」两条研究线接到同一个接口上。
> 另注：`MinorMarginToGoldbach` 的低段预算是 `(K+1)²log²n + 2√(K+1)√(n+1)log²n`，
> 取 `K = ⌊n^{1/3}⌋` 时为 `3n^{2/3}log²n`，取 `K = 1` 时为 `≈ 2√n log²n` —— **这正是 Track A 卡点 C 的「Type-II × Type-II 高高项」**，
> 与 `frontier-type2-dyadic-matrix` 同源。**本轮已把这条接口记入 Track A 的输入**。

**`186cef0`（PR #6580）的 ROADMAP 新增「接手研究路线 / Where to contribute」+ 有限覆盖记录**：

- 快照日期 **2026-11-29**，`C = 4×10¹⁸`；连续覆盖：`[4, C]`（已发表计算验证）· `[C+2, C+128]`（FR-8001）·
  `[C+130, C+32768]`（FR-9002）· `[C+262146, C+524288]`（F02，独立区块）。
  **按该表，连续覆盖到 `B = C+32768`，下一处缺口是 `C+32770`。**
  已核验的阈值桥 `L-goldbach-effective-arc-endpoint-bridge` 要求同一个 `B` 两侧分别有有限正性与逐偶数的主、次弧不等式；
  以当前 `B` 交接时，解析估计须从 `C+32770` 起覆盖所有偶数。
- `gaps.json` 的**依赖改动**：`exceptional-set-four-sevenths` 轨道的 `L-goldbach-exception-four-sevenths-counting-bridge`
  的 `depends_on` 从 `L-goldbach-arc-minor-saving` 改为 **`L-goldbach-exception-four-sevenths-negative-energy`**。
- 三条可接手工作：BMOR 小模数 `ψ` 界的常数核对（接 `L-goldbach-finite-major-phase-bmor-three-ranges`）·
  削减 B22 归约（`L-goldbach-type2-fixed-target-reciprocal-error`，误差 `O(n^{125/128})`）的余项 ·
  攻 `L-goldbach-arc-minor-saving` 的逐点估计。

**本轮新看到的 PR / issue**：

| # | 状态 | 内容 | 本库处理 |
|---|---|---|---|
| **#6573**（Visio-Vanitas） | open，13:59Z 开 | **迁移 GRH 完整源码到锁定工具链并恢复任务级导入兼容性**：按相对路径对齐 **794 个 compact 模块** + 第 795 个 `GRHSource/Main.lean`，恢复 `import ResearchSupport.GRH` / `ResearchSupport.GRHSource.*`（Lean 4.36.0 + Mathlib `fc4f59e5`）。核验进度：CLI 8 个授权/拒绝用例 + 73 个 JS 守卫测试通过；早期候选的官方隔离核验已编过 QuadField 与 CircleMean，但**容器以 2 退出，未取得 checklemma 判词**；修订版正在独立工作区按模块串行检查。相关历史 #2515 / #2523 / #2637，规则参考 #6142 | ⭐ **直接对应全局决策「重新启用 `goldbach-work` 生产 Jenkins 的 GRH 核验」**（原阻塞点是允许清单/构建列表的相互作用）。**未合并 = 未采信**；继续跟踪 |
| **#6572**（jianchang167） | open，13:55Z | `L-goldbach-cut-722ab0786297ac8fa4092766` 的 **Lean 检验的加权等价**：`Re I_minor,h(n) = R_h(n) − M_h(n)`（有序素数对、`p³>n`、`q³>n`），故冻结任务等价于「存在 `N` 使每个偶数 `n ≥ N` 满足 `R_h(n) ≥ M_h(n) − n/288`」。作者自述**是重述而非证明**，本地 `GoldbachCutReduction.exactEquivalence` 编译通过（公理仅三条），**未提交权威核验** | 🟠 重述。与 `MajorUpperToGoldbach` 同型（把次弧问题换到主弧语言），**不构成进展** |
| **#4279**（ws-cczj） | open，11-28 开，14:23Z 更新 | 提议为 `L-goldbach-frontier-skirt-medium-moduli` 引入 `openai/math` @ `3344da5` 的 `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`（**无条件** Dirichlet L 函数在 `Re > 7/8` 无零点），含主特征 `s=1` 去极点处理，推出 `13/14 ≤ Re s` 区域的非消失 | ⚠️ **依赖 `openai/math`**——按本库 §「2026 年文献活体风险」记录，该库 README **没有内核版本、公理列表、检查器日志或 Comparator 结果**，故该输入为 🟠；上游证明及其传递依赖需按项目工具链核验 |

仓库元数据：121★ · **349 open issues** · created 2026-11-23 · pushed_at 2026-11-29T14:32:10Z。
分支列表以 `automation/proof-imports-*` 为主（自动化导入分支）。

### C. `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— **无新提交**

- `main` 顶端 `d5de7d8`（2026-11-28T18:20:59Z，"Update README.md"）—— **与 Wave 1 记录一致**；
  pushed_at 2026-11-28T18:20:59Z · 8★ · 1 open PR（**#1**「Formalize the Section 4 sieve certificate and ordinary-score reductions in Lean」，11-29T07:42Z 开，08:00Z 更新）。
- 组织下第二个仓库 `Our-Proof/1-plus-3-representations-of-even-integers`（created 11-27T01:56Z，pushed 11-28T12:56Z）—— 无新提交。
- （`/orgs/Our-Proof/repos` 返回 404：该账号以**用户**而非组织形式存在，须用 `/users/Our-Proof/repos`。）

### D. `our-proof.com/goldbach` —— 里程碑估值**未变**，成果图谱无新增

| 项 | 本轮实测（前端 API `/goldbach/api/pool/*`） |
|---|---|
| 证明进度 | `percent = 35`（**未变**）· `scaleVersion = codex-binary-goldbach-20261124-v2` · `assessedAt = 2026-11-24T14:51:23Z` · `checkedAt = 2026-11-26T04:00:48Z` · `pendingVerified = 11` · `previousScalePercent = 54`（`scaleChanged = true`） |
| 成果图谱 | `result-graph?after=` 分页共 **775 个节点**（8 页），最早 2026-11-24T11:32Z，**最新 2026-11-29T04:46:12Z**（`Q-7599febae32a0464f9a1`「奇倍数二次筛权的采样上界」，作者 Junkai Wang）—— **北京时间 12:46 之后无新确认成果** |
| 弹幕/消息 | `messages` 共 19 条（最新「多来点题目啊 😭」）—— 无数学内容 |
| API 路径 | 全部在 `/goldbach/api/pool/` 下（`proof-progress`、`result-graph?after=`、`messages`、`history`（POST）、`project-updates`（POST）、`leaderboard`、`offers`、`identity`、`account`）；**直接访问 `/api/pool/*` 返回 404**（缺 `/goldbach` 前缀） |

### E. arXiv `math.NT` —— **无新的哥德巴赫相关提交**

- `/list/math.NT/recent` 最新一天为 **Thu, 26 Nov 2026**（31 条）；**27 日（周五）无新提交**（美国感恩节）。
  `/list/math.NT/new` 同为 26 Nov（47 条，含 15 条 cross-list / 替换）。
- `all:Goldbach` 检索（按提交日降序 60 条）：最新为 **2611.31811**（2026-11-24，证明相似度度量，无关）；
  其后 2611.29521（11-22）· 2611.18825（11-13）· 2611.14580/14579（11-10）· 2611.10499（11-07）· 2611.09386（11-06）——
  **均已在 Wave 1 的 `sources/literature_survey.md` 中登记，本轮无新增**。
- **本轮新登记的 math.NT 相关条目**（此前未入档）：

| arXiv | 日期 | 内容 | 与本项目的关系 |
|---|---|---|---|
| **2611.28392**（J. D. Lichtman） | 11-24 | `Σ_{n≤x}μ(n)μ(n+1) ≪_ε x/(log x)^{1−ε}`（改进 OpenAI 的 `x/(log x)^c`）；**`Σ_{p≤x}μ(p+2) ≪_ε π(x)/(log x)^{1/2−ε}`** | ⭐ **H-C 的最强已知先例**：「μ 在移位素数上」的点态对数节省已达 `(log x)^{1/2−ε}`；但 `N−n` 是**大移位**，不在其射程内 |
| **2611.29676**（X. Shao） | 11-24 | 对每个 `s ≥ 2` 构造稀疏集 `A ⊂ ℤ/Nℤ` 使 `‖ν_A−1‖_{U^s} = o(1)` 而 3AP 数 `o(\|A\|³/N)` —— 回答 Gowers–Green 计数形式的问题 | 与 Track B §7.2（Gowers 范数对逐点 1+1 结构性无效）相关：**Gowers 均匀 ≠ 计数伪随机**，进一步支持 §7.2 的判定 |
| **2611.34587**（J. Pintz） | 11-26 | Lindelöf 假设 ⟹ 一大类 Dirichlet 级数在 `Re > 3/4` 的密度假设（Halász–Turán 1969 的推广） | 与 H-D（零点密度路线）相关；本库不把 Lindelöf 当作已证 |
| **2611.29521**（Tian Caolin） | 11-22 | 随机乘性函数的四种符号模式计数；主项 `N/4`；偏差平方可和时误差 `O(N^{1/2+ε})` | 随机模型类比；**不构成 ℤ 上的进展**（与 Pylaiev 2611.14579 同类） |

### F. 补录（按验收标准要求）

1. **Visio-Vanitas 1+2 形式化发布**（已在「追加巡检 · Wave 2」§C 记录）：本轮复核 `main` 的 `c47c508`
   「Formalize the all-even 1+2 theorem under Dirichlet GRH and the finite Goldbach verification」与 README 声明一致；
   仓库 created 2026-11-25T17:50Z、4★、外部前提只剩 `External.SmallEvenPremise`（`k2/` 与 `k3/k4/` 工具链不同：4.36.0 vs 4.37.0-rc1）。
   **本库立场不变：未独立构建 = 未采信。** 新增事实：唯一开放 issue #6 是关于消除 `MertensPrimeSumPremise` 的架构咨询（与待办 P0 吻合）。
2. **山东大学路线 DEAD END**（`ctx_evidence_544a2d86`）：按 `DEAD_ENDS_AND_EXPLORATIONS.md` §6.1 的精确化登记 ——
   **① 条件性 1+1（GRH + 谱假设 R/S）= DEAD END（🟠，被自标 "Primarily AI-generated / Human understanding: no parts" 的 Hexagon `2611.00788` 声称反驳，未评审）**；
   **② 无条件 1+1.9（arXiv:2606.05224v2）= NOT REFUTED / NOT REVIEWED（🟡）**，0 引用、无同行评审、全网无专家直接评价。
   两者**都**不触碰切换原理这一实质障碍（Li–Liu §8.1 自述）。
   本轮新证据：arXiv `all:Goldbach` 检索中 2606.05224 仍为 v2（2026-08-08），**无 v3、无撤回、无评审**。

### G. 本轮新增待办

- [ ] **P0** 跟踪 **goldbach-proofs PR #6573**（GRH 全量源码迁移）是否取得 `checklemma` 判词并合并 —— 直接决定「GRH 总闸门」能否接驳
- [ ] **P0** 把 `MinorMarginToGoldbach` / `FullGoldbachFromMinor` 的接口纳入 Track A：
      `Re I_n(rest K, rest K) ≥ 显式低段预算` 是卡点 C 的最新可计算表述（取 `K = ⌊n^{1/3}⌋` 时预算 `3n^{2/3}log²n`）
- [ ] **P0** 获取 **Huang–Li 2026 修订稿**（Aoki 参考文献 [4]，「privately circulated」，致谢 Sergey Zheleznov）——
      它保留移动截断并用端点最大值估计误差，应替代 arXiv v2 作为引用基准
- [ ] **P1** 独立复核 **Aoki R11**（Zenodo 24094000）的定理 4.1（`D₀, D₁` 无条件）与注 7.1（带符号移动尾项）——
      两者都是初等 BV 计算，可在本机复算；若成立，**Moya 的移动尾项从「待补输入」降为「已关闭」**
- [ ] **P1** 独立复核 **Lee P1/P2**（`soke91/arithmetic-convolution-fields` @ `791369e23ffe`，含 30 个脚本与 Lean）：
      重点是 P2 的 No-Go 适用范围（低变换支撑类 + 逐项三角不等式）与 P1 的 `E₄` 无条件界
- [ ] **P1** 复算 **Lichtman 2611.28392** 的 `Σ_{p≤x}μ(p+2) ≪ π(x)/(log x)^{1/2−ε}`，并确认其方法能否处理「大移位」`N−n`
- [ ] **P1** 回应 buchstab-switching **issue #6**（`MertensPrimeSumPremise` 架构咨询）：给出 PNT+ `IEANTN/Mertens.lean` 移植方案
- [ ] **P2** 巡检 `our-proof.com` 的 `leaderboard` / `history`（需 POST + 邮箱）与 Math Map 的节点详情
- [ ] **P2** 抓取 arXiv **2608.23500**（Guo，v4）与 **2610.20242**（Lü–Wang–Wu）全文，评估对 H-C 的「对数节省」射程

---

## 定时一小查 · 2026-11-30 01:20（北京时间 · 仅 4 个重点链接）

- **Director 同步**：已静默同步 hajimi_d6d4bf；Wave 3 与 Wave 4A 双槽全速 RUNNING，Wave 4B / Wave 4C 在队列待命。
- **4 链接巡检结果（严格只读，未改动本地受保护仓库）**：
  1. CGandGameEngineLearner/goldbach-proofs：**有实质更新**（pushed_at=2026-11-29T17:16:45Z，北京时间 01:16:45）：
     - 1f608ea & 58bc84d（01:01:09 CST）：**全偶数与高段 GRH 下 Linnik–Goldbach =12$**（L-goldbach-linnik-twelve-all-even-grh / L-goldbach-linnik-twelve-high-range-grh）正式验证合入 main！
     - dbf7945（01:16:32 CST）：新增 3 个可导入通用工具模块：lean/Conjectures/Goldbach/BudgetLittleO.lean（+332）、LogPowerLittleO.lean（+160）、MajorArcResidueSplit.lean（+211），并更新 esearch/notes/goldbach-import-tools-2026-11-29.md（+50/-6）。
     - 141ea16（01:01:22 CST）：验证反驳 L-goldbach-cut-da1ea27733fd0dd59a569f7e（Refute93fac17b2ceb6644e8123826）；其余多条 Cut/Task 验证持续合入。
  2. Visio-Vanitas/buchstab-switching：pushed_at=2026-11-29T13:21:14Z，main@f6a583f，0 release —— **无新增变更**。
  3. Our-Proof/The-global-1-plus-2-Goldbach-conjecture：pushed_at=2026-11-28T18:20:59Z，main@d5de7d8 —— **无新增变更**。
  4. https://our-proof.com/goldbach：HTTP 200，里程碑估值仍为 2026-11-24 22:51 的 35% —— **无结构性实质变更**。

---

## 定时一大查 · 2026-11-30 02:00（北京时间 · 全网广度巡检与流水线督导）

- **Director 同步 (hajimi_d6d4bf)**：
  - Wave 3（job_m78_wave3_b13_and_central_es_att_1）已落盘 [WAVE3_B13_AND_CENTRAL_ES.md](explorations/WAVE3_B13_AND_CENTRAL_ES.md)（39.2 KB）、更新 DEAD_ENDS_AND_EXPLORATIONS.md §9（W3-E1~E8 / W3-P1~P4）并编译通过 3 个 Lean 文件（WAVE3_B13_ScaleGeneralised.lean、FSS_Cert.lean、CEL_Interface.lean），正在等待最后一项 wave3_fss_stress.out 收尾后交卷。
  - Wave 4A（job_m78_wave4a_z_parity_and_ff_bridge_att_1）已完成全部 4 组核心实验（wave4a_z_structure.out、wave4a_parity_adversary.out、wave4a_lichtman_transfer.out、wave4a_ff_frobenius.out），**已取得决定性负面实验结果**：对抗模型 M1'（仅在 D:\hajimi\research_hub\NEWS_WATCH.md > N/K$ 的 Goldbach 素数上翻号 $\mu(p)$）使 ^* \approx 2\mathfrak{S}(N)N \gg G(N)$（^*/G \approx 2.97\text{--}6.32$）而 {\mathrm{GRH}}$、$ 与真 $\mu$ 同量级、^*$ 精确不变，证明「Type-I/II + GRH 级特征和界」**无法推出** Aoki 单侧条件 (N;K^*) \le (1-\varepsilon)G(N)$，且 $\Lambda$ 侧 Selberg 翻转无害，精准锁定奇偶障碍位于 $\mu$ 侧大移位 Möbius–$\Lambda$ 相关！
  - Wave 4B 与 Wave 4C 排队待命，双槽持续满载。
- **全网广度巡检新发现（arXiv / Zenodo / GitHub / AI4S）**：
  - **Zenodo（2026-11-29 新上传，🟠 未评审，待体检）**：
    - Zenodo 24653682（Wenqi Zhu）：*Theorem (1+1.73307428661835795213) on the Goldbach Conjecture* —— 超越 SolveAtHome #6272（1+1.745）的新 1+a 声称，建议下一轮用 Wave 4B 的 parity_auditor.py 与四级核验阶梯体检。
    - Zenodo 24658313 / 24658309 / 24658308（Yi Yu）：三连发 *A Lean 4 proof of Chen's 1+2 theorem for log N ≥ 200*、*Chen's Goldbach 1+2 under GRH for log N ≥ 200 via a deterministic-weight inequality*、*Chen's theorem for every even N ≥ 4 via a deterministic recursion on integer moduli* —— 全新独立陈氏 1+2 确定性权/整数模递推与 Lean 4 路线，待核验其与 Visio-Vanitas K2 的异同。
    - Zenodo 24648411（2026-11-29）：*Anatomy of a Counterexample to Goldbach's Conjecture*（教学/初等分析）。
  - **arXiv math.NT**：感恩节窗口后暂无新增哥德巴赫/筛法/奇偶预印本。
  - **AI4S MCP（catalogue_stats 只读同步）**：总量仍为 6,822（goldbach 4,871，commit: 65ec334c）。
  - **CGandGameEngineLearner/goldbach-proofs**：持续合并常规 Cut 验证（pushed_at=17:57:57Z，main@16a24cd）；其余 3 核心链接无新变动。

---

## Wave 4C · 2026-11-30 02:20–03:00（北京时间 · `job_m78_wave4c_intel_and_subfish_1p19_att_1`）

> 执行者：claudecode / MiniMax-M78 max · 方法：**独立浅克隆只读解构**（`workspaces/…/work/intel/`）+
> 本地独立构建（`C:/temp/gl19`，已清理）+ 纯标准库复算（`python -I`）。
> 完整记录见 `explorations/WAVE4C_INTEL_AND_1P19_AUDIT.md`。
> **红线**：未修改 `D:/hajimi/buchstab-switching`、`goldbach-work`、`our-proof-work`；未提交任何 git commit。

### A. 4 链接巡检（02:20–02:45）

| 链接 | 本轮实测 | 变化 |
|---|---|---|
| CGandGameEngineLearner/goldbach-proofs | `main@20c66ae`（02:22:24 +08:00）；相对 02:00 大查的 `16a24cd` **+5 提交**（`198efa2` 02:14 · `72d8741` 02:16 · `4bda7eb` 02:18 · `741f582` 02:22 · `20c66ae` 02:22），**全部为常规 Cut/Task 验证与一道 square-packing 证明** | 常规 |
| Visio-Vanitas/buchstab-switching | 10 个分支 HEAD **与 Wave 2A/2B 记录完全一致**（`main f6a583f` · `feat/one-plus-one-v436 00452dc` · `feat/k2-pure-grh-v436 e30b263` · `feat/k3-all-even-certificate ddeaeef` · `fix/k3-audit-closure 781f913` · `on-dev c8d421e` · `refactor/k3-binary-reflection cca8048` · `lean-v4.36.0 4b30430` · `lean-v4.36.0-native 12ec5b4` · `claude/project-thread-mswplv 5be2d02`） | **无** |
| Our-Proof/The-global-1-plus-2-Goldbach-conjecture | `main d5de7d8`（PR #1 head `4c5f136`） | **无** |
| our-proof.com/goldbach | HTTP 200 | **无** |
| `goldbach.tech/verified-imports.json`（旁证） | **6,164 模块**，`Conjectures.Goldbach.*` **1,025** | ⭐ `LinnikTwelve*` 7 模块**已登记**；16 个工具模块**未登记** |

### B. ⭐ subfish 1+1.9 独立构建（Wave 2A 悬案）—— **未完成，瓶颈已精确量化**

- `main@9d4c3a4010d42aedd9e7231bf94386019cfffccc`（与 Wave 2A 记录一致）· Lean `v4.33.0-rc1` · Mathlib `e4c91783`
  · depth=1 预置 10 个依赖（40 s）· `LEAN_NUM_THREADS=4` + `lake -K jobs=4`。
- `lake exe cache get` ✅（8,679 文件，3 min 09 s，退出码 0）。
- `lake -K jobs=4 build Goldbach.OnePlusOneNine`：**运行 20 min 25 s 后主动止损**，
  作业计数到 **`[4054/4128]`**，**0 error / 0 warning**，已落盘 **177/1,432 模块（12.4%）**
  （`MathlibNt` 131 · `AnalyticNumberTheory` 32 · `PrimeNumberTheoremAnd` 14 · `Goldbach` **0**）。
  已通过最重的 `MathlibNt.SieveTheory.LiLiuGoldbach*`、`Distribution.LiuPan.*`、`AnalyticNumberTheory.Mertens.*` 簇。
- **瓶颈（本轮新结论）**：① 4 个 `lean` 进程各占 **4.2–5.2 GB 私有提交**，系统总虚拟内存 47.4 GB、剩余仅 **3.1 GB**，
  `C:\pagefile.sys` 被撑到 **26.94 GB** ⟹ **`jobs` 不能超过 4**（Wave 2A 的 mmap 失败即此症状）；
  ② C 盘可用 43.4 → 20.9 GB，其中 `.lake` 仅 **7.24 GB**，其余是页面文件膨胀
  ⟹ **多作业并行时页面文件必须计入磁盘预算**；③ 实测 **9 模块/分钟**，剩余 ≈ **2.3 小时**；
  ④ 提交量耗尽是**全机共享**的，继续占用会危及其他并行作业。
- **清理**：`C:/temp/gl19` 已删除（65 s），C 盘可用恢复 **41.82 GB**（空目录 `C:\temp` 因受保护路径策略保留）。
- **状态**：1+1.9 链的独立编译证据**仍未取得**；已交付可复现命令序列与日志
  （`workspaces/…/work/build_1p19.ps1`、`work/build_1p19.clean.log`）。
  **建议**：在 `≥32 GB RAM`（或 64 GB 页面文件）且独占的构建机上执行，≈2.3 h。

### C. goldbach-proofs main@`276a9e6` 解构（+ 追到 `20c66ae`）

- `276a9e6`（11-29 23:18，5 文件 +621/−6）= `RepresentationWeightBridge.lean`（160 行，**零社区依赖**）
  + `WeightArcSplit.lean`（127 行，依赖 `CircleCoefficient`）+ `goldbach-lean-tools` 技能（SKILL.md 106 行 + `verify_tool.py` 188 行）
  + `research/notes/goldbach-import-tools-2026-11-29.md` 更新。
- **判读**：**接口层/字典层进展，不减弱任何开放命题**。
  `RepresentationWeightBridge` 是"计数 ↔ 对数权卷积"的零成本字典（`(log 3)²·#reps ≤ conv w w ≤ (log n)²·#reps`，
  `0 < conv ↔ 0 < #reps`）；`WeightArcSplit` 把 `MinorSavingIffMajorUpper` 从素数权推广到**任意权**
  （`major+minor = conv`，`−e·n ≤ Re minor ↔ Re major ≤ conv + e·n`）。
- 之后 4 个提交把工具模块扩到 **16 个**（`ConvolutionBasics`/`HighWeightMajorUpperToGoldbach` @23:43 ·
  `MajorBilinearSupport` @00:04 · `HighWeightMajorUpperFromFull`/`ConvolutionAlgebra`/`PhasePeriodicity`/`PrimeWeightBasics` @00:25 ·
  `MajorArcResidueSplit`/`LogPowerLittleO`/`BudgetLittleO` @01:15）——
  对方正在把圆法主线**逐层工具化**（次弧 / 主弧 / 权 / 卷积代数 / 渐近），与我方 Track A 的奇偶预算框架互补。
- ⭐ **方法论资产**：`goldbach-lean-tools` 的**静态守卫红线**（禁 `"`、`«»`、`x%y`、`native_decide`、
  `axiom`/`sorry`/`opaque`/`partial`/`unsafe`、`#`-命令、独立 `Lean/IO/Meta/System/FS/Process/Lake/Elab/EIO` 词；
  `set_option` 仅限四类；≤2 MiB；社区依赖闭包 ≤16）、**快速开发循环**（`lean/scratch/` 定向 import ≈10 s/轮
  vs `import Mathlib` ≈200 s/轮）、**Mathlib API 陷阱清单**（`intervalIntegral.norm_integral_le_of_norm_le_const` 的
  `refine … trans_eq` 形式、`Continuous.intervalIntegrable (μ := volume)`、`Set.indicator_of_notMem`、
  `Real.log_nonneg : 1 ≤ x → 0 ≤ log x`、Hölder 显式 `(p:=2)(q:=2)`、`simp only [pow_two]` 破坏匹配）、
  **安全发布**（临时 worktree，不碰用户工作树）。**建议并入本库 Lean 规范。**

### D. Visio `1+1/` v3（`00452dc`）解构 + 本轮独立复算

- **无条件四部件**（可被我方直接吸收）：
  ① `fejer3_universal_disk`（Fejér-3 值域落在圆盘 `D_{1/5}` 内，**零 `O(1/L)` 边界损失**，
     支撑带符号多项式 `P(z)=z^{12−d}((z−1/5)/(4/5))^d`，`M_unit = 1`）；
  ② `binary_goldbach_bridge_of_K`（**有限验证 → 全范围 Linnik–Goldbach 放大器**，`N_br(K)=(2^{K+1}−2)·2⁶¹+4·10¹⁸`，
     `K=12` 时 `≈1.888885×10²²`）；
  ③ 4-adic 望远镜（乘子恰为 2，优于二进制的 `2+√2`）；④ `exists_goldbach_of_weighted_pos`（非负权正性 ⟹ 存在性）。
- ✅ **本轮独立复算**（`work/check_v3_absorb.py`，纯 `fractions`，`python -I`）：
  Fejér-3 SOS 恒等式化为 `c` 的多项式后 **9 个系数全为 0（精确成立）**；网格上 `max|F₃−1/5| = 0.800000000000`（`θ=0` 取等）；
  二进制桥梁 **2 万个随机偶数 + 8 个边界值**全部满足 `len(ks)=12`、`min k ≥ 1`、余数偶且落在 `[4, 4·10¹⁸]`。
- **信任边界**：三条解析前提（`FouradicLaplaceCirclePremise` / `FejerShortIntervalPositivityPremise` /
  `LinnikCircleAboveBridgePremise`）是**显式 `Prop`（零 `axiom`）**；`comparator/` 只覆盖无条件部分；
  **v3 无独立验证日志**（`VERIFICATION_a477ae93.md` 停留在 v2 K=18）。
- ⭐ **K=12 的交叉形式化（非独立）**：goldbach-proofs 的 `LinnikTwelve*` 七题链
  （`AllEvenGrh` / `HighRangeGrh` / `AllRangeReduction` / `HighRangeReduction` / `BinaryBridge` / `UnsplitUpper` /
  `WeightedLowerGrh` 2.08 MB）**已全部在 `verified-imports.json` 登记**，
  依赖的两个 Cut（`Task24f96fe2b619ebde398d2004` 79 KB、`Task10b86040b7f5796cc8c8e536` 1.70 MB）都是完整定理（条件仅 GRH）；
  **但 `gaps.json` 明写"上游 Lean 归约与零浮点证书见 Visio-Vanitas/buchstab-switching 的 `1+1/` 目录"**
  ⟹ **同一上游的第二次形式化，不构成独立验证**。**唯一未形式化环节 = `certify_linnik_r.py`（3,495 行）的数值证书。**
- 可借鉴的解析技巧：Weil–Cosine 零和上界（`Ŵ_V ≥ 0` 且在 `[0,3π/V]` 严格递减）、联合符号包络 `h_T(U)`（不拆 sup）、
  `u→0` 精确包络（BMOR 主斜率 `1/π → 0.5/π`）、**一行无条件 Parseval 减法**
  `∑_{q≤Q₀} μ²(q)/φ(q) ≥ ∑_{n≤Q₀} 1/n ≥ log(Q₀+1)`、Amberger `C_{E2} ≤ 19.8665`（arXiv:2510.27444v5，**本库尚未核对**）、
  短区间的"二阶导下界 ⟹ 闭式积分下界"与"乘以 `L` 后逐项单调"收尾法。

### E. 本轮状态修订（合流进 `INDEX.md`）

- `L-goldbach-beaumont-central-local-prediction` **改判"已证伪"**（同仓 `BeaumontCentralLocalPredictionRefute` 无条件证伪）；
  上游 `research/gaps.json`（main@`20c66ae`）**仍列为开放** = 数据未更新；`assets/open_gaps_current.md:206` 同步过时。
- Track A 外部依赖清单：`buchstab-switching` **k2 现为 N ≥ 4×10¹⁸ 全覆盖 + 唯一外部前提 `External.SmallEvenPremise`**；
  旧结论"k2 不能引用为全范围结果"已从 `INDEX.md` §1.4 移除并注明过时。
- `INDEX.md` §1.5 新增 Visio v3 三条解析前提；§2.1 新增 5 行"可吸收工具"；§3.2 新增 beaumont 证伪行。

### F. 本轮新增待办

- [ ] **P0** 在专用构建机完成 subfish 1+1.9 独立编译（`≥32 GB RAM`/64 GB 页面文件、独占、≈2.3 h）
- [ ] **P0** 独立审计 `1+1/scripts/certify_linnik_r.py`（3,495 行）—— K=12 的唯一未形式化环节
- [ ] **P0** 修订 `assets/open_gaps_current.md`（beaumont 改判已证伪）
- [ ] **P1** 移植 `RepresentationWeightBridge` / `WeightArcSplit` / `exists_goldbach_of_weighted_pos`（Track A 卡点 C 的可计算表述）
- [ ] **P1** 把 `goldbach-lean-tools` 的守卫红线 + Mathlib 陷阱清单并入本库 Lean 规范
- [ ] **P1** 先验检索并核对 **Amberger arXiv:2510.27444v5**（`C_{E2} ≤ 19.8665`）
- [ ] **P2** 评估"二进制桥梁 + `BudgetLittleO`"能否把我方已有有限核验放大成全范围 Linnik–Goldbach 型结论（新工具候选）
- [ ] **P2** 跟踪 16 个工具模块进入 `verified-imports.json` 的时点；`paper/` 5 文件删除时点（需完整历史克隆）

### G. 说明

- **ai4s-local MCP 本轮不可用**（会话启动时 `CONNECTION_CLOSED`，工具未挂载），因此本轮未执行只读巡检；下一轮恢复后补做。


---

## 定时一小查 · 2026-11-30 05:20（北京时间 · 仅 4 个重点链接）

- **Director 同步 (hajimi_d6d4bf)**：已验收并蒸馏 Wave 5A（KB kb_707f26bea5）；当前 Wave 5C 与 Wave 6A 双槽满载 RUNNING，Wave 6B 已入队列待命。
- **4 链接巡检结果（严格只读）**：
  1. CGandGameEngineLearner/goldbach-proofs：**有新顶层定理合入**（pushed_at=2026-11-29T20:57:50Z，北京时间 04:57:50）：
     - 492cd47（04:57:47 CST）：Verify L-goldbach-chen-coprime-shift-products (Conjectures.Goldbach.ChenCoprimeShiftProducts)（已排入 Wave 6B 只读解构）；
     - 同小时另合入 3 条常规 Cut 验证。
  2. Visio-Vanitas/buchstab-switching（main@f6a583f）、Our-Proof/The-global-1-plus-2-Goldbach-conjecture（main@d5de7d8）、https://our-proof.com/goldbach（2026-11-24 22:51 / 35%）均无新增变更。

---

## 定时一大查 · 2026-11-30 06:00（北京时间 · 全网广度巡检与 Wave 5C 验收）

- **Director 同步 (hajimi_d6d4bf)**：已验收并蒸馏 Wave 5C（KB kb_249d7ad685）；Wave 6A 与 Wave 6B 双槽满载 RUNNING，Wave 6C 已派发入队。
- **全网广度巡检新爆点（GitHub / Zenodo / AI4S）**：
  - **GitHub 新仓库（2026-11-29 晚 ~ 11-30 凌晨，🟠 未独立构建 = 未采信，已全部排入 Wave 6C 四级审计）**：
    - 2batsloverandomartifactromps-dotcom/goldbach-frontier（pushed 21:52:43Z）：自述无假设二元哥德巴赫例外集指数 29/225 + 两素数加四个 2 的幂（=4$）Lean 4 证明与精确证书 —— 高优核验目标。
    - yumehanab1/goldbach-wide-signed-unconditional（pushed 19:09:06Z）：L-goldbach-wide-signed-unconditional 的 Lean 4.36.0 归约与奇素数障碍分析。
    - ill137sxj/goldbach-1-plus-1.74695（pushed 20:02:20Z）：1+1.74695 Lean 4 形式化与笔记（Xingjian Su & ChatGPT，将用我方 parity_auditor.py 体检）。
    - 另见 oeas420/goldbach20-lean（20 状态哥德巴赫图灵机 Lean 4 证明）、UyNewNas/goldbach-formalization（非平衡陈氏草稿）、wufangsihan-bit/goldbach-lean-work。
  - **Zenodo 新增**：Zenodo 24660098（Reece Stout, 2026-11-29）：*Consequences of the Generalized Riemann Hypothesis for Dirichlet L-Functions: A Survey and Classification*。
  - **AI4S MCP（catalogue_stats 只读同步）**：6,822 条 / goldbach 4,871 条（commit: 65ec334c）。
  - **4 核心链接**：CGandGameEngineLearner/goldbach-proofs 仅常规 Cut（main@bf91ab6），其余 3 链接无新变动。

---

## Wave 6C 审计结果 · 2026-11-30 07:20（北京时间 · 06:00 巡检三仓的四级审计 + 原创工具深化）

> 执行者：`job_m78_wave6c_frontier_audit_and_zaeh_clpf_att_1`（MiniMax-M78 max）· 完整报告：`explorations/WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md` · 死路登记：`DEAD_ENDS_AND_EXPLORATIONS.md` §16

### A. 06:00 巡检三仓的四级审计（独立工作区 shallow clone，未触碰受保护本地仓）

| 仓（commit） | L1 陈述 | L2 构建 | L3 独立比对 | L4 | 结论 |
|---|---|---|---|---|---|
| `2batsloverandomartifactromps-dotcom/goldbach-frontier` @`5d25f215`（29/225、K=4） | ✅ 教科书定义逐字一致；K=4 定理体 = `linnik_four_powers_grh LFunction_eq_zero_re` | ⬜ 未执行（最小闭包 677 模块 + Mathlib `0df444a`；全量 6,675；`heavy` 需 29 GB/证书） | 🟡 5,220 模块 / 711,393 行依赖锥 **0 禁用构造**；vendored GRH 与上游 blob **字节一致**；481 模块 sha256 481/481；**两份 level-3 证书从零重算成功**（`Q=10²⁶` net 6.697e-05 / 2.998e-06） | ⬜ | 🟠 **外壳干净、数学未验证**：README 自相矛盾（"rebuilt in full" vs "pending"）、CI 只做 link-check、29/225 的新论证无可读证明且未经评审。**不得作为事实引用**；待专用构建机 L2 |
| `yumehanab1/goldbach-wide-signed-unconditional` @`02495b62` | ✅ 与本地 `goldbach-work` 定义只读比对一致 | ⬜ 快照不能独立构建（自述） | ✅ 0 禁用构造；`GRH ⟹ 下界` 链逐行核对 | ⬜ | 🟢 **诚实的阶段归档**（自述未证明）。贡献一条**条件性 Siegel 型障碍**（6C-E3）：`n=2p³`、`p≡3(4)`、实零点列 `(1−β_p)log p→c` ⟹ `Re D_p/n → −e^{−6c}`，补偿下界未证 |
| `bill137sxj/goldbach-1-plus-1.74695` @`3ad33a5`（Su & ChatGPT） | ✅ 主定理是**计数蕴含**（Li 下界 / Chan 上界为假设） | ✅ 6 个 `.lean` 在本机 Lean 4.36.0 全部编译，仅标准三公理 | 🔴 `parity_auditor.py`：**四个目标全部 NO-GO**（距 Selberg 地板 2 差 23,339× / 56,224× / 95,304× / 139,664×；固定预算临界指数 `a*≈1.749999`） | ⬜ | 🟢 Lean 干净 / 🔴 奇偶否决。「归一化 liminf > 4.69e-6」是相对余量，换算成分布水平差 4–5 个数量级 |

### B. Zenodo 24660098（Reece Stout，GRH 后果综述与分类）摘录

* GRH 形式化：约 **1700 万行** Lean 4；11-21 社区联合声明**只认证 RH**，Dirichlet 两条由 Sutherland 独立核验（175,187 模块编译、导出字节一致、公理审计、`leanchecker`/`nanoda`/`lean4lean`/`con-leche`）；默认/paranoid 内核与 `lake comparator` 端到端 11-22 仍未跑完；**无人类可读证明**。
* Thm 7.1 `E(x) ≪ x^{1/2}log³x`（HL 1924 / Goldston 1992）现为无条件；分类表第 28 行：最佳已评审无条件 `x^{0.879}`（Lu 2010），Pintz 预印本 `x^{0.72}`、Zhao 预印本 `x^{7/10}`（常数无效）。
* Thm 7.2 三元哥德巴赫（用 GRH）；Linnik：GRH 下每个 `L>2` 可取，最佳已评审无条件 `L ≤ 5.18`（Xylouris）。
* 对照：综述（11-22）称「GRH 下 1/2 以下无先例」；frontier README（11-29）称 Alpha Squared Labs 11-28 发布 `69/200` 的 Lean 证明并宣布纸面 `343/1000`。两条均未经评审。

### C. 原创工具深化

* **CLPF（系数级奇偶地板）→ 定理**：零 Mathlib Lean 4.36.0 工程 `lean_tools/clpf_floor`（`(ℤ/2)^d` Walsh 模型，6 条定理：`parseval`、`sup_floor`、`density_floor`、`dup_cancel`、`no_small`、正交性两条），`lake build` 9 jobs 成功，公理 ⊆ 标准三条；精确有理框架在 ℚ[x]/Φ_Q 中验证 `(1/Q)Σ|D(ζⁿ)|² = ½ΣA_u²`（Q=5,8,12,16 全 OK）+ 显式 N 序列；真实零点 ζ×χ₃ 前 40 对的**显式窗口界** `L₀ = 2C/S = 17.8595` ⟹ `sup|D| ≥ 0.059322`，`N ≥ 5.705×10⁷`。
* **ZAEH（零点可加能量）→ 首次真实零点实测**（ζ + 34 个本原 L 函数，24 对）：**无算术异常峰**。`R(δ)` 与 GUE-CROSS/Poisson 在 1–4% 内一致（δ=0.005 真实/GUE-C 0.951–0.984）；最小和坐标间距 4.06e-8–2.93e-6，无 `<1e-8`；无 5σ 孤立峰。高度坐标 `V_det` 真实/GUE-CROSS 均值 1.76（bulk 后 1.06）。
* **更正 Wave 5C**：报告中的「GUE-CROSS 0.26 / SAME 0.55 / POIS 1.17」**无法由其脚本复现**（表 G4 不去趋势，重跑全部 > 1）；本轮二次去趋势重测为 GUE-CROSS ≈ 0.39–0.62、GUE-SAME ≈ 0.77–1.25、POIS ≈ 0.92–1.03。定性结论（和坐标次 Poisson）仍成立。

### D. 本轮新增待办

- [ ] **P0** 专用构建机：`goldbach-frontier` L2（Mathlib `0df444a` + 6,675 模块；`heavy` 需 29 GB/证书）+ L4（`lean4lean`/`nanoda` 复核）
- [ ] **P1** 跟踪 `goldbach-frontier` 的 29/225 人类可读论证与 Alpha Squared Labs `69/200` / `343/1000` 的评审状态
- [ ] **P1** 把 6C-E3（条件性 Siegel 型障碍）并入 Track A 障碍库，与 6B-E5 `FrontierNoSiegelZero` 合并叙述
- [ ] **P2** ZAEH 扩展到 T ≤ 2000（更多零点）以确认 bulk 收敛；S3 相干能量与 CLPF 地板的联合拟合
- [ ] **P2** `DEAD_ENDS_AND_EXPLORATIONS.md` 带只读属性（本轮临时清除后追加并已恢复），后续追加需同样处理

## Wave 7B 审计结果 · 2026-11-30 08:05（北京时间 · 07:17 合入的 K=6 四级审计 + frontier 29/225 数学骨架逆向还原）

> 作业 `job_m78_wave7b_linnik6_and_frontier_29_225_dissect_att_1`（MiniMax-M78 max）· 配套 `WAVE7B_LINNIK6_AND_FRONTIER_29_225.md` · 死路 `DEAD_ENDS_AND_EXPLORATIONS.md` §18
> 全部只读：独立临时目录 shallow clone，未触碰受保护本地仓 `D:/hajimi/goldbach-work`。

### A. ⭐ `CGandGameEngineLearner/goldbach-proofs` @`47a698f0be`（2026-11-29T23:17:06Z = 本地 07:17）—— `Conjectures.Goldbach.LinnikSixUnconditional`

| 项 | 内容 |
|---|---|
| 提交 | 只新增 **9 行**包装 `lean/Conjectures/Goldbach/LinnikSixUnconditional.lean`；`Verify L-goldbach-linnik-six-unconditional · Task desk run 1795992984199577 · Contributor @hansontang` |
| 平台 CI | check-run **「Goldbach CI / formal Lean verdict」= success / ACCEPTED**（`runs/141533564889`）；底层 cut `Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34`（32,256 行，`751cb05d90`，ACCEPTED，desk run 1795987159062973） |
| 命题 | `∃ N₀, ∀ N ≥ N₀, Even N → ∃ p q, Prime p ∧ Prime q ∧ ∃ a : Fin 6 → ℕ, N = p + q + Σ_{i<6} 2^(a i + 1)`（六个**正** 2 幂，指数 ≥ 1） |
| 与论文关系 | **命题 = Li–Liu arXiv:2610.15784v1 定理 1.1「In particular `r''₆(N) ≥ (1/1000)NL⁶`」的弱化推论**（去掉 `N₁<p≤N`、`ν_i≤L`、加权）；论文摘要「6 powers of 2 suffice unconditionally, 5 under GRH」 |
| L1 | ✅ 通过（无偷换；「at most 6」vs「exactly 6 positive powers」在计数形式下不构成弱化） |
| L2 | ✅ **通过**：本机 Lean 4.36.0 + 同 pin Mathlib（`fc4f59e577fe`）**完整构建 16 模块闭包 232,073 行**——18,281 jobs / **0 error / 0 sorry** / 2,180 条纯 linter 警告 / **44 分 37 秒**（`Task20c84` 1,257 s）；`#print axioms Conjectures.Goldbach.LinnikSixUnconditional = [propext, Classical.choice, Quot.sound]`（cut、`six_power_count_of_tight_budgets`、`normalized_gap_tight`、`trustedPSD235`、`dualCoefficient_testEnergy_bound` 同样仅标准三公理） |
| L3 | ✅ 闭包 **16 模块 / 232,073 行，12 类禁用构造 0 命中**，外部依赖**只有 Mathlib**；`GRH` 仅作 `DeepThreeQuartersExceptionalZeroCriterion` 内两条**未被闭包引用**的定理的假设（`:809/:841/:858`）；`FrontierNoSiegelZero` **不在闭包**；有限证书 **C1–C7 独立重算全过**（含 `min_s testSignalEnergy = 2.022699074760 ≥ 2.022698228438`，余量 8.46e-7；`Σ|A_k| = 0.8686 ≤ 1`）；收尾预算精确有理余量 6.7e-5；`openai/math` 改编段 **2,703 行代码 100% 可在上游 `3344da59` 逐行找到**（29 段中 10 段逐行一致） |
| **关键差异** | **不是论文逐字复现**：Lean 的符号多项式 `1.5621z³ − 0.3878z² − 0.1355z − 0.0388·conj z` 比论文 `Q(z)=z²−az−b`（`a=1/4,b=1/16`）**多一个共轭项**并减去 `(47/200)‖z‖²`；常数放宽（论文 `C₀R₀<1.279` → Lean `≤ 5147/4000 = 1.28675`） |
| 例外零点 | 走「例外零点使带扭奇异级数项有正地板」：`SharpSingularSeriesRatios.lean:4181-4228`（`2‖S(χ,1)‖+‖S(χ,χ)‖ ≤ (3/5)‖O‖`、`(29/80)‖O‖m − ‖err‖ ≤ Re(F+err)`、例外计数 `≤ N/(r/(r,6))`） |
| 评级 | 🟢 **命题保真 + 闭包无条件 + 有限层可复算 + 本机 L2 内核通过**；剩余风险只在「232k 行中是否有被弱化的中间陈述」（报告 §2.8 R2）与 L4 → **可作为「高质量、已过内核、未过人工评审」的形式化引用，不得当作已评审定理** |

### B. `goldbach-frontier` @`5d25f215` —— 29/225 数学骨架（首次逆向成可读数学）

* **29/225 确认是 `|E(X)| ≪_θ X^θ`（θ > 29/225 ≈ 0.1289）**：`Unconditional/DoubleSieve.lean:153-156`（逐字复核）；`sumFailures`/`classicalFailures` 为教科书定义。
* **骨架（八步，全部 `file:line`）**：标记除数的有符号双槽筛权（`markedPrimes/typeIMark/splitMark/scoreByDivisors`，`DoubleSieve6PiecesColumns.lean:26-48,183-229`）→ 链式表在非 (素数,素数) 对上**逐点 ≤ 0**（`ds6_alternating_comparison`，`DoubleSieve6Compare.lean:79-84`）→ 证书给出**均值 > 0**（`margin ≤ net`）→ 中心化缺口 `≤ −c·X` → 假设存在 `X^a` 大小的失败集则迫使质量落到**大谱**（`spectrum = {大值} ∩ {弧高度}`，`DoubleSieve5Defs.lean:209`）→ `typeI2Grid` 的 Type-I² 幂节省把同一和压到 `o(X|A|)` → 矛盾（`ds6_no_subset_of`，`DoubleSieve6Closing.lean:24-52`）→ 四分区间覆盖 ⟹ `|sumFailures| ≪ X^a`，`a ∈ (29/225, 1/6)`。
* **关键结论**：**突破 X^{1/2} 的杠杆是算术的（筛权符号），不是解析的**——解析侧只需 `∃δ>0`（`Thin`），指数由有限证书能承受的粗糙截断 `t` 决定；证书→指数的桥只有 `compact225_cutoff := by norm_num` + `simpa` 两行。GRH 只在 `lFunction_ne_zero / zero_re_le_half / regularL_logDeriv_bound` 三处消费（提供 `Re ρ = 1/2` 与 `|L'/L| ≪ log`）。
* **红队（复核后）**：① 29/225 写死两次（`DoubleSieve5Defs.lean:20`、`DoubleSieve6Data225Tables.lean:136`）；② `Certificate.range` 锁死 `1/8 < t < 1/7`，**排除** level-3 谱指数 0.12366；③ level-3 两个指数在 Lean 中**无任何陈述**；④ 「有限 LP 证书」在 Lean 里只是**单个见证的原值核验**（无对偶/无最优性，ledger F-EXP-022 状态 BARRIER）；⑤ **481 个 `release-lib` 模块不在仓内**（`vendor/bridge/GRHCharacterSum.lean:2-3` 导入 `Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.*`），显式公式骨架整段在未抓取代码里；⑥ 承重解析输入 `typeI2Grid`（三变量 Type-I² 一致幂节省）是审稿人必须逐行读的地方；⑦ `Certificate.prime/peak` 与 `DS5Plan.smoothTwist/lFunctionSubpower` 是死接口。
* **K=4**：`Unconditional/Companions.lean:368-373` 无假设，证明体 = `linnik_four_powers_grh LFunction_eq_zero_re`（GRH 深度 3）；README:82 的 `linnik_five_powers_unconditional` 实为 Li–Liu 的 **GRH-5** 改名。

### C. 本轮新增待办

- [x] **P0** `goldbach-proofs@47a698f` 完整闭包 L2 **已在本机完成**（`C:/temp/w7b_lean`，Lean 4.36.0，`LEAN_NUM_THREADS=4`，44 分 37 秒，0 error / 0 sorry，仅标准三公理；日志 `experiments/wave7b/k6_full_build.log`）
- [ ] **P0** 人工/第二内核复核 `Task20c84ec9385d1d3d93b0cb34`（32,256 行）与 `Task683c4164bdae18eeca65d66e`（22,734 行），重点：深弧 `S+R` vs `S` 的用法（7B-R2）
- [ ] **P1** 抓取并审计 `goldbach-frontier` 的 481 个 `release-lib` 模块内容（6C 已核 sha256 481/481，未审内容）
- [ ] **P1** 跟踪 Li–Liu arXiv:2610.15784 的评审状态；跟踪 frontier 的 29/225 人类可读论证与 Alpha Squared Labs `69/200` / `343/1000` 的评审状态
- [ ] **P2** 把 7B-N1/N2/N3（反射 Cauchy–Schwarz 记账、ℓ¹ 对偶测试、指数向量筛权）并入 Track A / 工具箱

---

## 定时一小查 · 2026-11-30 09:20（北京时间 · 仅 4 个重点链接 · Wave 8B 补录）

> 执行者：`job_2beebebf_att_1`（MiniMax-M78 max）。核查方式：`git ls-remote` + GitHub API（提交元数据）+ 页面抓取；**未触碰** `D:/hajimi/buchstab-switching` 等受保护本地仓。

1. **`Visio-Vanitas/buchstab-switching` —— 有变动（纯文档）**
   - main `f6a583f` → **`ea6997f`**（2026-11-30T00:51:02Z = 08:51 CST，「Update acknowledgment for independent research teams」）；此前 08:20–08:51 CST 另有 `ce2f753`「update readme」、`98181f8`「fix readme md grammar errors」、`2184d57`「Revise tribute to Our Proof team in README」——**4 条纯 README 提交，0 代码变更**（NEWS_WATCH 此前未记录 ea6997f，本条为首次补录）。
   - **新分支 `paper/ourproof-reproduction@93c4ab9`**（此前记录的 10 分支列表中没有）；`pushed_at = 2026-11-30T01:45:16Z`。
   - 其余分支 HEAD 与 Wave 2A/2B 记录一致（`feat/one-plus-one-v436 00452dc` · `feat/k2-pure-grh-v436 e30b263` · `feat/k3-all-even-certificate ddeaeef` · `fix/k3-audit-closure 781f913` · `lean-v4.36.0 4b30430` · `lean-v4.36.0-native 12ec5b4` · `on-dev c8d421e` · `refactor/k3-binary-reflection cca8048` · `claude/project-thread-mswplv 5be2d02`）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有实质更新（检查器 + Cut）**
   - `f122e0d`（08:54:24 CST，PR **#6704** `fix(checker): allow identical cross-module theorems in KProof and demote redeclares from tamper ban`，muxkin，3 文件 +29/−2，**自开自合 5.5 分钟 / 0 评审**）→ **`cfea18f`**（09:20:21 CST，只新增 `lean/Conjectures/Cuts/Taska6e50b492bf9a8829d1790f1.lean`，9,211 行，仅 import Mathlib）。
   - 之后继续落地：`5ef229a`(09:26)、`f68d192`/`4891026`(09:35)、`6d8f898`(09:42)、`8a35a6e`(09:43:40)。
   - 安全性评估见下方 Wave 8B §C：**接受路径零削弱，封禁路径过宽降级**（MINOR WEAKENING）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`**：main `d5de7d8`（PR #1 head `4c5f136`）—— **无新增变更**。
4. **`https://our-proof.com/goldbach`**：估值行仍为「Codex里程碑估值 · 评估于2026年11月24日 22:51（北京时间）」，进度 **35%**（3% 有限验证 / 5% 三元 / 13% 陈氏 1+2 / 23% 例外集上界 / 35% RH+GRH / 95% 充分大 1+1 / 100% 全范围）—— **无变化**。⚠️ 本次抓取时任务面板、最近成果、Math Map、两个排行榜全部停在「正在读取…」（动态内容未渲染），**无法核对题目列表**；如需认领题目请改用 API 或重试。

---

## Wave 8B 审计结果 · 2026-11-30 10:05（北京时间 · frontier 29/225 承重输入深审 + 关闭 K=6 R2 + #6704 核查）

> 作业 `job_2beebebf_att_1`（MiniMax-M78 max）· 完整报告 `explorations/WAVE8B_FRONTIER_TYPEI2_AND_K6_R2.md` · 死路 `DEAD_ENDS_AND_EXPLORATIONS.md` §20
> 全程只读：frontier 用 Wave 6C 留存克隆；`riemann-hypothesis@40e56bab` 克隆到 `C:/temp/w8b_rh`；`goldbach-proofs` 最新克隆到 `C:/temp/w8b_gp`。

### A. 先验检索闸门（16 页取回核验、约 35 组查询）

* **GRH 下哥德巴赫例外集至今仍是 `X^{1/2}`**：Bhowmik–Grimmelt arXiv:2607.27282「`|ℰ(X)| ≤ X^{1/2+ε}` … Hardy and Littlewood」「only in 1992 that Goldston could replace the ε by a logarithm」；Bhowmik–Halupczok arXiv:1809.06920「`E(x) ≪ x^{1/2}log³x` still under GRH」。1/2 是所有已知条件公式的不动点（Pintz–Althöfer arXiv:2610.15559 `g(1/2)=1/2`；Li–Liu arXiv:2610.26756 准 RH 只到 `N^{1/2}(log N)^{100}`）。
* **`29/225` 在 arXiv 全文 / Zenodo / MathOverflow / GitHub / Lean Zulip 全部 0 命中**；「signed sieve / two-slot sieve / marked primes」不是既有术语；**无任何已发表结果用带符号筛权把例外集压到 `X^{1/2}` 以下**（Friedlander–Iwaniec arXiv:math/9811186 明确靠「加一条额外公理」破奇偶；Green–Sawhney arXiv:2410.04189 的 Type-I 只给对数节省）。
* 遗留核验债：mathoverflow.net 被 WebFetch 拦截，MO Q501900（Montgomery–Vaughan MNT I §18.3 的 GRH 机制）**未核验**。

### B. `goldbach-frontier@5d25f215` —— 承重输入 `typeI2Grid` 逐层审计

* **消费链**：`ds6_target_of_certificate` → `ds6_analyticInputs_of_grid` → `choose_ramp_branches` → `choose_sharp_admissible` → **`choose_record`（`DoubleSieve6PiecesGrid.lean:31`，typeI2Grid 唯一消费点，参数 `σ=(a−t)/8, ρ=1/60, K=64, family=primeBoxes`）** → `GridSaving` → `frozenFourier_thin` → `thin_of_box_sum`。GRH 唯一入口 = `ds5_prime_residual_twists`（`DoubleSieve5PiecesResidual.lean:322`，素数特征和）。
* **四块分解 + 我方预算复算**：主项（`X(1/R + 1/|A|) + √X·short`，机制是**精确 Ramanujan 对角恒等式 + 三角不等式**，不用 β 相消）、lower/discarded（`#q ≤ X^{1/2−r}` × `√X` = `X^{1−r}`，Farey 弧 Parseval）、top（Poisson 对偶 + 初等短分数四阶矩（不用 Weil，代价 `(1+F⁴/h)`）+ 模数提升 `h→q` + 谱测度 Cauchy–Schwarz → `X^{1+90r}/√|A|`）、大侧（几何 majorant 块引理）。合计 `retainedBudget ≤ 7X^{1−r}`，`δ = r/2`，`r = min(a,σ,ρ,1)/2000`。
* **约定核查全过**：`gridMean` 分母恒为 `P X = 16X²+1`（与 cell 体积 1/P 匹配）、level 1/2 转移、`srUpper` 弧高度、wide cell 覆盖、`Q = ⌊√X⌋`、`srEta = L⁻⁵`、终局 `a ∈ (t, 1/6)` + 四分区间覆盖。
* **双槽有符号标记除数筛**：`scoreByDivisors`（除数和）与 `Table.score(arithmeticType n)` 逐字相等（平方自由 n）；链式残差代数（start/subtractRight/subtractLeft/corrected）是**纯有限组合**；`compact225` 是**手写小表**（D1 34 / D2 38 / D3 13 / D4 30 项，尺度 10⁷，`peak = 6`，`margin = 1.15975026×10⁻⁵`，`allowance = 10⁻¹²`）；类型测度下素数型质量 1 / 总质量 11.198（**素数只占 8.93%**）。
* **我方新发现**：`openType` 的墙条件对平方自由 n **恒不触发**（`p^H = n^b` 强制 `b=0`）→ 证书只需在开胞腔上验证。
* **独立复核**（`wave8b_cert_pointwise.py`）：6,605 个开类型 `max state.left = 2.0 ≤ 6` **PASS**；2,417 + 109 个非 (素,素) 型对 `tensor ≤ 0` **0 违例**；`tensor(prime,prime) = 1.0`；220 个不同分向量。
* **定级**：🟠 **非循环、无隐藏公理、无约定陷阱**；但 `typeI2Grid` 对**任意**目标集 A 的一致幂节省**无文献先例**，证书等价于未评审的有限可行性问题（ledger `F-EXP-022` 记 `BARRIER`），且**仍未做 L2 构建** → **不得作为事实引用**。

### C. 481 个 `release-lib` 模块（`leanprover-community/riemann-hypothesis@40e56bab`）

* 镜像树只有 `lake-manifest.json` / `lakefile.toml` / `lean-toolchain` / `src/`（**无 LICENSE/README/NOTICE**）；工具链 `v4.33.1` + Mathlib `0df444a3…` 与 frontier 一致；镜像 `src/` 共 **175,187 个 `.lean`（17,374,215 行，1.03 GB）**，481 只是 **0.274%**。
* **sha256 481/481 匹配，0 不匹配，0 缺失**；frontier 只有 **9 条**库 import（全部 `Development.*`），**并闭包恰等于 manifest**（481 模块 / 82,948 行，外部只 import Mathlib）；**禁用构造 0 命中（去注释后与原始文本皆 0），0 条 `axiom`**（全镜像 784,092 个 theorem 中 `axiom/sorry/opaque/unsafe/native_decide` 全为 0，2 个 `partial` 均在闭包外）。
* **「不使用该发展的 GRH 证明」对 vendored 子集成立**（闭包内 `DirichletLZerosOnLine`/`RiemannHypothesis`/`Statements`/`Supplements` 全 0 命中）；但 `vendor/grh-compact` 自述是 **Alpöge 证明的改写**（同一谱系，不独立）；`GRHCharacterSum.lean:5-7` 把 `LFunction_eq_zero_re` 归错了地方。
* **frontier 消费的每条陈述全部无条件**（`explicit_formula_right`、`count_zeros_window`、`norm_psi0_add_zsum_le`、`logDeriv_LFunction_strip`…）；`psiAP_relative` 带 `ExcData`（Page/Landau 分类）但**根本未被使用**（死 import）。
* 溯源：**(ii) 未评审的公开发布**（`remark.pdf` 4 页第一人称短文；commit 是分支 `original` 顶端，非 `main` 祖先，`main` 上 481 条路径 0 条存在）。tarball sha256 未复算、未构建。

### D. K=6（`LinnikSixUnconditional`）风险 R2 —— ✅ **关闭**

* **YES**：K=6 链从不假设 R 小、从不假设无 Siegel 零点、从不使用 GRH。`fixedZeroTerm`（=R，`DeepThreeQuarters:6264/6278`）由 `fixed_dyadic_model`（`:6283`，仅假设 `0<d≤1/8`）无条件控制；`Task20c84` 只消费 `Task683c:1127 mangoldt_masked_contour_energy_le`；例外零点靠**二进稀疏**（`Task683c:9061 eventually_noSmallNearZeros`：导子奇部 `> (log n)^B`）中性化，**不是**带扭奇异级数地板。
* Wave 7B 点名的四条 `Task683c` 引理与 `deep_iff_exceptional_cancellation` **均不在链上**；两条 GRH 定理是死代码。
* 残余未读：`full_grid_bad_card_third`（二进稀疏核心）、`selected_count_capped`、`aiF.awr`、`six_power_count_of_tight_budgets` 收尾算术。

### E. #6704（`f122e0d`）—— **MINOR WEAKENING（有界）**

* `sameTheorem`（`CheckLemma.lean:113-116`）要求两侧都是定理、`levelParams` 名表相等、类型按**内核级 `Expr ==`**（α-等价，强于 defeq）；**证明项不比较**；`continue` **跳过 `consts.insert`**（重复者被丢弃，可信副本永远胜出）。
* **接受路径零削弱**（Stage 2 `verify_proof.py:81-224` 未动，仍是唯一 `ACCEPTED` 生产者）；**封禁路径削弱且过宽**——`redeclares` 整类从 `TAMPER_KPROOF_REJECTIONS` 移除，该前缀还覆盖 Lean 侧未放宽的 `CheckLemma.lean:1047`/`:1110`（钉死库/defs 根），「用不同陈述遮蔽 Mathlib 名」由**首犯永久封禁**降为普通拒绝。建议拆成「同名同型放行 / 同名异型保留封禁」。

### F. 本轮新增待办

- [ ] **P0** 专用构建机：`goldbach-frontier` L2（Mathlib `0df444a` + 最小闭包 677 模块；`heavy` 证书 29 GB）+ L4
- [ ] **P0** 复核 `NetBounds.net_sound` 与 `Compact225Intervals`（证书均值 `margin ≤ net` 的区间算术包络），本轮只独立复核了逐点部分
- [ ] **P1** 复核 `typeI2Grid` 的未读证明体（`Shell{Refinement,Fourth,Dual,Poisson*,Masks,Mobius,Twists,Stratum}` 约 5k 行、`DoubleSieve5ShortMoment`、`DoubleSieve5LocalFourier*`）
- [ ] **P1** K=6 侧读完 `full_grid_bad_card_third` / `selected_count_capped` / `aiF.awr`
- [ ] **P1** 审计 `vendor/grh-compact`（795 模块）与 `lsernau/grh-lean` 的数学有效性（Alpöge 谱系，Wave 7A `FrontierNoSiegelZero` 同源）
- [ ] **P2** 把 8B-N1/N2/N3（高度和 Ramanujan 对角、模数提升四阶矩、谱测度 Cauchy–Schwarz）并入 Track A / 工具箱
- [ ] **P2** 向 `goldbach-proofs` 维护者建议拆分 `redeclares` 封禁类（同型放行 / 异型保留）

---

## 定时一小查 · 2026-11-30 10:20（北京时间 · 仅 4 个重点链接 · Wave 9A 补录）

> 执行者：`job_f889692e_att_1`（MiniMax-M78 max）。核查方式：`git ls-remote` + GitHub API（提交元数据 / PR 状态）+ 页面抓取；**未触碰** `D:/hajimi/buchstab-switching` 等受保护本地仓（全部走 `C:/temp` 临时克隆）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（新分支已推进 + 3 个 interim 发布）**
   - `main` 仍为 `ea6997f`（08:51:02 CST），10:20 时尚未合并任何复现报告。
   - **新分支 `paper/ourproof-reproduction` 已从 `93c4ab9`（09:44:56 CST）推进到 `b86e6fe`（10:01:23 CST）**，其间落地 **3 个 Zenodo interim 版本标签**：`v2.1-interim` `4a1fa0c`（09:46:01）、`v2.1.1-interim` `53eedbf`（09:52:16）、`v2.1.2-interim` `9367138`（09:56:50）。
   - 实质内容：`93c4ab9` 在 `paper/k2/main.tex` 新增 §`sec:ourproof-repro`《**Reproduction of the Contemporaneous Our Proof Certificate (in progress)**》（+34 行，作者署名 `Claude` + `Co-Authored-By: Claude Opus 5.5`），并新增 `.zenodo.json`（71 行）与 `references.bib` 条目 `ShenLi2026Global12`；`0fa50e2`（09:56:24）重写摘要；`5b97393`（09:53:26）加通讯作者 ORCID；`b86e6fe`（10:01:23）**重编译 `main.pdf`（671,889 → 682,355 字节）** 并把 `.zenodo.json` 版本改为 `2.1.3-interim`（**该版本当时尚未打 tag**）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有实质更新（新命名定理）**
   - `8a35a6e`(09:43:40) → `919e45a`(09:46:31，`feat(desk): support auditable point_adjustments for false-positive credit compensation (#6718)`，平台侧积分补偿功能，非数学) → `f8a0664`(09:50:23，`Task76173d…`) → **`a5cc626`(09:51:37，`Verify L-goldbach-chen-opposite-shifts (Conjectures.Goldbach.ChenOppositeShifts)`，35,701 行，@crackbomb)**。
   - 10:20 时 HEAD = `a5cc626`。CI `formal Lean verdict` success（01:51:44Z）。
   - ⚠️ 审计结论见 Wave 9A 报告 §2.1：该定理**直接、承重地依赖 `Conjectures.Goldbach.FrontierNoSiegelZero`**（`:4` import + `:916` 消费，14 步依赖链）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`**：`main` 仍为 `d5de7d8`（`pushed_at 2026-11-28T18:20:59Z`），唯一分支 `main`，1 个 open issue —— **无新增变更**。
4. **`https://our-proof.com/goldbach`**：HTTP 200（75,641 字节）；估值行仍为「Codex里程碑估值 · 评估于2026年11月24日 22:51（北京时间）」，进度 **35%**（3% 有限验证 / 5% 三元 / 13% 陈氏 1+2 / 23% 例外集上界 / 35% RH+GRH / 95% 充分大 1+1 / 100% 全范围）—— **无变化**。页面文案新增「目前开放1级Lean形式化题」「通过后可在私有回执里免费抽奖一次，抽中233可领3.14元」「同一邮箱最多同时领取10道题」。⚠️ 任务面板 / 最近成果 / Math Map / 两个排行榜**仍全部停在「正在读取…」**（动态内容未渲染），无法核对题目列表。

---

## 定时一小查 · 2026-11-30 11:20（北京时间 · 仅 4 个重点链接 · Wave 9A）

> 执行者：`job_f889692e_att_1`（MiniMax-M78 max）。核查方式同上（`git ls-remote` / `git log` / `git show` 于临时克隆 + GitHub REST API + Zenodo API）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（main 前进 + 唯一一份复现报告合并）**
   - `main` `ea6997f` → **`bf1bf3f`**（11:17:03 CST）：`0007df8`（11:16:47，合并 **PR #13**）+ `bf1bf3f`（11:17:03，把 @CarinaNebula18131 写进 `k2/reproduction-reports/README.md` 的 ledger 表）。
   - **契约前提更正**：`main@bf1bf3f` **只合并了 PR #13**。GitHub API 实测——**PR #9（Lucifer-St）仍 `open` 草稿**（创建 00:37:31Z，`ce2f7538fd`）；**PR #10（Qmhou）`closed, merged=false`**（00:59:06Z，`98181f8ef5`）；**PR #11（NSWDMO）`closed, merged=false`**（01:51:32Z，`ea6997f5cf`）；**PR #12（jianchang167）`closed, merged=false`**（02:57:08Z，`ea6997f5cf`，全量构建在可用内存降到约 1 GiB 时中断）。**四份全是部分复现，无一完成 `lake build BuchstabSwitchingK2`（6,748 模块 / 425 MB；#13 在 20 核 / 63.6 GiB 上实测投影 8–10 h）**。
   - **PR #13 实测要点**：Windows 11 / i7-13650HX（20 线程）/ 63.6 GiB；校验锁 7/7；静态审计 6,961 个 `k2/` 文件（`Challenge.lean`/comparator 之外无真实 `sorry`/`admit`；0 自定义 `axiom`/`opaque`/`constant`/`unsafe`/`native_decide`/`@[extern]`/`skipKernelTC`/`#eval`；约 30k `decide+kernel` 证书）；`DirichletLNonvanishingRightOfHalf` 与 `lsernau/grh-lean@72fead10` 逐字相同；`quick_verify.py` 4/4；分层构建 `Challenge` 30 s ✅、`Main` ✅、`EastTrackClosure` ✅（8,453 jobs, exit 0）、`CoarseLinearBridge` 157/363、`SwF1RoundedAll` 117/785（0 编译错误）；16 条分层定理 `#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`、无 `sorryAx`；`leanchecker -v` `Main` 130.9 s ✅ / `EastTrackClosure` 111.2 s ✅。**未执行**：最终顶层定理的 `#print axioms` / `leanchecker` / `leanexport`。被验证断言是**条件性**的（Dirichlet GRH + 未形式化的 `External.SmallEvenPremise`，内核内只证到 `N < 200`）。AI 辅助披露：DeepSeek Harness 会话执行，人类成员审阅。
   - `paper/ourproof-reproduction` 仍为 `b86e6fe`（10:01:23 CST 之后无新提交）；`v2.1.3-interim` **仍未打 tag**。
   - **复现卫生发现**：Zenodo 记录 **`24667774`**（`10.5281/zenodo.24667774`，`publication_date 2026-11-30`，`updated 2026-11-30T02:07:12Z = 10:07 CST`，`conceptdoi 10.5281/zenodo.24667646`）附带的 `main.pdf` md5 = **`e48ce7b1dc0d317544a8d51ff00f2b7b`**（分支重编译版，含复现小节），而仓内 `k2/verification/v2/CHECKSUMS.md5` 锁的是 **`356c50258c4af323a81ec18ee6e23c73`**（= `main@bf1bf3f` 上的实际 PDF，我方实算一致）⟹ **同名 `v2.1.2-interim` 指向两个不同 PDF**。Zenodo API 的 `metadata.version` 为 `null`、`versions` 列表为空；同记录另带 `buchstab-switching-v2.1.2-interim.zip`（175,803,627 字节）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有实质更新（2 个新命名定理 + Linnik 有限段参考证明）**
   - `bb71bad`(10:51:00，PR **#6726** `Add a uniform B22 exterior reduction input`，仅 2 个 JSON、无 Lean 代码) → **`888b21b`(10:57:00，PR #6720，新增 `research/reference-proofs/linnik-69-slab/`：3,857 文件 / 179,416 行的 Linnik–Goldbach 有限段参考证明，条件于显式 Dirichlet GRH，`71 ≤ L ≤ 139`，入口 `GBLinnikLinnikComplete.exact_frozen`，自带 `lean-verification.txt` 公理审计 = 三条标准公理，参考 Visio `linnik_goldbach_all_range.tex` v3@`00452dc`)** → **`3c24112`(10:58:58，`Conjectures.Goldbach.B22ExtendedExteriorReduction`，666 行，@skayla2007)** → `49c9ae6`(11:07:21，`Taskbce67d…` 37,178 行) → **`7d4ae00`(11:16:14，`Conjectures.Goldbach.ChenSquareTargets`，17 行包装，@wessell0)** → `ffba363`(11:20:26，PR #6736，QQ 群二维码矢量化为 `deploy/` 站点改动，非数学)。
   - 三次 Verify 提交的 CI `formal Lean verdict` 均 success（`a5cc626` 01:51:44Z / `3c24112` 02:59:04Z / `7d4ae00` 03:16:19Z）。
   - ⚠️ 审计结论见 Wave 9A 报告 §2.2/§2.3：**`ChenSquareTargets` 暗含「无 Siegel 零点」前提（`Taskbce6:17873` 真实消费 `FrontierNoSiegelZero`，11 步链）**；**只有 `B22ExtendedExteriorReduction` 闭包无条件**（8 模块 / 44,475 行，0 禁用构造、0 NSZ/GRH，关键常数我方复算通过），但它是**纯归约引理**。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`**：`main` `d5de7d8`，`pushed_at 2026-11-28T18:20:59Z` —— **无新增变更**（连续两轮无变化）。
4. **`https://our-proof.com/goldbach`**：HTTP 200；**进度与估值行均无变化**（35%，评估于 2026-11-24 22:51）；动态面板仍停在「正在读取…」。

---

## 第 10 轮全网广度巡检（Wave 9A）· 2026-11-30 11:20（北京时间）

> 作业 `job_f889692e_att_1`（MiniMax-M78 max）· 完整报告 `explorations/WAVE9A_GLOBAL_PATROL_AND_FRESH_MERGES.md` · 死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §22
> 检索由只读子代理执行（`curl` + 纯标准库 HTML 解析；Zulip 段改用无头浏览器内 `fetch`），**833 行完整记录**（含每条查询的 HTTP 状态与原始落盘文件）见 `workspaces/job_f889692e/job_f889692e_att_1/work/sweep/SWEEP_FINDINGS.md`。子代理自述 `D:\hajimi\` 下未做任何修改（`git status` 与会话开始时逐字节一致），未克隆任何仓。

### A. ⭐⭐ 最重要：Wave 8B 的先验检索负面结论被推翻 —— `29/225` 已有公开预印本

Wave 8B（10:05 CST）记「`29/225` 在 arXiv 全文 / Zenodo / MathOverflow / GitHub / Lean Zulip **全部 0 命中**」。**该结论不成立。**

* **Zenodo `10.5281/zenodo.24664004`**（`conceptdoi 10.5281/zenodo.24664003`，**created 2026-11-29T21:58:28Z = 11-30 05:58 CST**，updated 22:14:56Z —— **早于 Wave 8B 的检索**）：**Andrew D. Droll《Goldbach's conjecture holds for all but $O(X^{0.129})$ even numbers up to $X$》**，日期 29 November 2026。我方**下载 LaTeX 源（`goldbach-exceptional-set-source.zip`，54,692 字节）逐字核对**：
  * `E(X) ≪_θ X^θ` **对每个 `θ > 29/225 = 0.12\overline{8}`**（Theorem 1.1，经典形式与二进形式各一条）；对固定 `k ≥ 1`、`ε > 0`，`[X,2X]` 中例外的**任意**子集 `A` 有加性能量下界 `E_k(A) ≥ (#A)^{2k} X^{-(29/225+ε)}`，且 `E_k(A) ≤ κ(#A)^k ⟹ (#A)^k ≤ κ X^{29/225+ε}`（Theorem 1.2）；`θ > 83/641` 时除 `O_θ(X^θ)` 个偶数外都有 `≥ n/(768000 log² n)` 个有序素数对（Theorem 1.3）；
  * **显式调制 Kloosterman 和假设 (eq:pkb) ⟹ 指数 `19/150`**（Theorem 1.4）；论文自述 eq:pkb 是 Pascadi Cor 5.5 在 level `R`、cusps `∞,1` 的形式，但**「The uniform `(1+|τ|)^7` comparison is a sketch」**；
  * **Remark「Announced rational certificate bounds」**：两个更锐目标**只是公告**——`θ > 64209/500000 = 0.128418`（6 阶证书 `d128418win.json`，2,143 表项 / 28,529 基胞腔 / 1,735,672 单形，复合模数 Weil 界 + Pascadi Lemma 3.7）与 `θ > 6183/50000 = 0.12366`（7 阶证书 `last66c.json`，11,643 表项 / 45,307 基胞腔 / 2,030,921 单形，Kim–Sarnak `2θ_spec = 7/32` + Pascadi Cor 5.5 + Lichtman Prop 5.2），并明确写 **「The analytic admissions and transfers needed for these targets remain to be supplied」**；
  * **「The formal deductions use Alpöge's theorem on Dirichlet L-function zeros and are verified in Lean 4」**；**「Theorems 1.1–1.3 carry no hypotheses, citing [Alpöge2026, GRHLean2026] at use」**；Lean **v4.33.1** + Mathlib + compact zero-line proof + PrimeNumberTheoremAnd；**「the public rebuild of 29 November 2026 compiled 6,675 default modules with zero failures or blocked modules and audited 117 declarations on `propext`, `Classical.choice`, `Quot.sound`」**（6,675 与 Wave 6C 记录一致）；
  * **AI 声明**：「joint work of Andrew D. Droll with three AI systems: Claude (Anthropic), Gemini (Google) and GPT (OpenAI)… Claude Fable 5.2 and Claude Opus 5.5; Gemini 4 Carbon and Gemini 4 Neon; and GPT-6.2 Sol and GPT-6.2 Astra」，并写明「A claim made by one system was relied on only after a system from another family had refereed it」；
  * **Lean 仓 = `2batsloverandomartifactromps-dotcom/goldbach-frontier`**（就是 Wave 6C/7B/8B 审计的 `goldbach-frontier`），另存档于 `10.5281/zenodo.24657046`。
* **Wave 8B 漏检的原因**：按字面 `29/225` 检索，而**标题里写的是十进制 `0.129`**。⇒ **先验检索铁律的教训：检索式必须同时覆盖分数形式与十进制形式。**
* **`goldbach-frontier` 已不是 `5d25f215`**：`5d25f215`(11-29 21:52:42Z) → **`f18e18fa44`**(22:01:06Z，**Version 0.2.0: the two papers and the detailed companion are included**) → **`c4d6a49c12`**(11-30 01:21:15Z = **09:21 CST**，`Add a record of what the human author contributed`)。仓描述：「Lean 4 proofs of bounds for the exceptional set in the binary Goldbach problem: exponent 29/225 with no hypotheses, **two primes and four powers of two**, exact certificates」。`f20c38d95d`(11-29 17:04:08Z) 加入论文 **《Two primes and four powers of two》**（`K=4`，正落在我方 Linnik–Goldbach 线）。Apache-2.0，stars 0。
* **核心定级不变**：整条链仍**条件于 Alpöge 的未评审 Lean GRH**（Wave 6C/7A/8B 已定级）；两个更锐指数是**证书公告**而非定理——与 Wave 8B 红队 ②③（「`Certificate.range` 锁死 `1/8 < t < 1/7` 排除 0.12366」「level-3 两个指数在 Lean 中无任何陈述」）**独立吻合**。

### B. arXiv `math.NT` —— 本轮无信息量（arXiv 侧闭馆）

* **窗口内新条目 0**。最高 ID `2611.36584`，最新提交 **2026-11-26T19:10:23Z**。四种方式交叉验证（`cat:math.NT` top-100、`/list/math.NT/{new,recent}`、`cs.LG`/`math.CO`/`math.PR` 的 `/new`、ID 二分），并确认**是 arXiv 侧而非网络问题**（arXiv 边缘返回 `Date: Mon, 30 Nov 2026 03:40:58 GMT`；MO 最新问题 00:47Z、Zenodo 03:37Z、GitHub 03:46Z、rh-polymath Zulip 02:30Z 均在线）——**感恩节 + 周末**。
* 12 组定向查询（`all:Goldbach` / `all:"exceptional set"` / `all:"sieve" AND all:"parity"` / `all:"zero-free region"` / `all:"Siegel zero"` / `all:"Kloosterman"` / `all:"Type II"` / `all:"Linnik"` / `all:"Chen prime"` / `all:"almost prime"` / `all:"Bombieri-Vinogradov"` / `all:"Elliott-Halberstam"`）**全部 0 条** pub/upd ≥ 2026-11-26。
* **⇒ 应在下一个公告边界后重跑。**
* **窗口外但我方已知清单遗漏**：**`arXiv:2606.05224` Li–Liu《Theorem (1+1.9)》**——1+a 基线，需与 Zhu 1.73307 / Wave 5A 的 1.74695 / `Nero-17` 的 1.737365562 做一次数值对账。

### C. MathOverflow —— **Wave 8B 遗留核验债 Q501900 结清**

* **MO Q501900** = 《What do know about the exceptional set in Goldbach under various hypothesis》（`nt.number-theory` + `analytic-number-theory`），提问者 **`tomos`**（uid 110603），**2025-10-21T16:12:12Z**，最后活动 2025-10-22T13:32:05Z，**0 个回答**（2 条评论均为标签礼节）。
* 内容逐字就是 Montgomery–Vaughan §18.3「conditional estimates」的问题：GRH 下例外集 `≲ √x` 来自 `ψ_χ(β) ≪ √x(1+√(βx))` (1)，期望是 `ψ_χ(β) ≪ √x` (2)；(1) 给 `a/q` 处素数指数和 `≪ √(qx)`；MV 说若能得 `≪ √x` 则例外集「essentially bounded」。**问：若已知 (2) 但 `a/q` 处仍只有 `√(qx)`，能得到什么？**
* **⇒ 13 个月无人回答，是例外集关键路径上无人认领的槽位**（我方 Wave 8B 已有完整 `X^{1/2}` 文献基线 + frontier 29/225 骨架）。
* **工程教训**：Wave 8B 记的「MO 被 WebFetch 拦截」有解——`mathoverflow.net/api/…` 与 `/2.3/` 均 **404**，须用 **`api.stackexchange.com/2.3`**（HTTP 200 已验证）。
* 窗口内新问题 **0**。

### D. Zenodo（窗口 = created/modified ≥ 2026-11-29T10:00Z）

| 记录 | 作者 / 时间 | 要点 | 关系 |
|---|---|---|---|
| **`24664004`** ★ | Droll / 11-29 21:58Z | 见 §A | **推翻 Wave 8B 先验负面结论** |
| **`24664480`** ★★ | Naoya Kishimoto / **11-30 06:23 CST** | 「帰納的無零点帯延長のゼノン壁補題」——**归纳式零点自由区延拓 + 零点间距控制无法闭合：所需下界被零点计数律证伪**；附 `ZenoWall.lean`，**无 sorry** | **我方零点自由区 / NSZ 轨道的障碍结果**（6B-E5 / 8A-E1 / Wave 8C 的 Pintz–Althöfer「共同零点自由半平面」）→ **P0 深审** |
| **`24659380`** ★★ | KenRui Lin / **v7.0.0**，11-29 18:15Z，concept `24630114` | 「On the Exceptional Set in the Binary Goldbach Problem **in Arithmetic Progressions of Arbitrary Modulus** under GRH, and Its Formalization in Lean 4」；**两天 6 个 release**；自称 `6/13` 与 `5/11` Möbius–Kloosterman 界、截断乘积 `46/41 → 9/8 (+1/328)`、`h_* = 39/880`、**875 条审计定理** | 与 Wave 8C 的 Kloosterman 分数 / 模数解耦同题。**两天 6 个 release 的速度本身是风险信号** → 按小时轮询 + L1 核验 |
| **`24665102`** ★ | Youssef Allouch / **v3**，11-30 00:35Z | Akeno（arXiv:2508.02769）给 `H = 56,250,000`，本文给 **`H = 246`**（= Polymath 素数间隙界 = BV level 1/2 的方法极限），**不用 Akeno 任何结果**。三个新成分：① 只需「几乎所有 N」⟹ 承载伴侣素数的和**可对 N 平均**，由 Parseval + `Λ − Λ_R` 一致性给**任意 level < 1** 的筛权渐近（Maynard–Tao 比只需 `M_{k,ε} > 4`）；② 单移动伴侣的单侧判据，**固定 50-元组直径 246**，存在性穷举；③ **新形状筛权（三乘积之和）**，`M_{50,1/25} ≥ 4.00164` 精确整数 + ball 算术认证。v3 取代 v1（35,910）与 v2（270） | **正面可吸收**：这是 Wave 8C 8C-E1 判死的「对 n 平均」的**正面反例**——对「几乎所有 N」有效、对「每个 N」无效，**精确印证 8C-E1「对角项 `X·Σ|c|²` 永远赢不过单点 ℓ² 界」的结论边界** |
| **`24664893`** ★ | de Melo / 11-29 23:02Z | 「Major-arc fourth moments for short-interval Goldbach: a Type I/II reduction」：把短区间 Goldbach 均方界中**迫使 GRH 的主弧四阶矩障碍**隔离出来；主弧误差 `E = T − M` 的无条件假设恢复 `G(X) ≪ X^{8/3+ε}`，对 `θ > 2/3` 窗口给一致 L² 控制；**GRH 蕴含该假设**；Vaughan 恒等式分解，Type-I 对 `q ≤ X^{1/3−η}` 可容许，余项化为显式 Type-II 双线性型；**该双线性界未证，GRH 未去除**。伴随 `10.5281/zenodo.24593786` | 与 Wave 5B/6A 的短区间 + 二进峰 + Wave 8B 的「主弧主项 + 弧高度」分解同构 |
| `24652278` | KenRui Lin / v5.0.0-route-k，11-29 13:01Z | 「Asymmetric Binary Goldbach with a Logarithmically Small Prime」 | 登记 |
| `24657317` | Michael Ross / 11-29 | 「A Pair-Credit Sieve Bound for Primes and Rough Semiprimes Between `P²` and `(P+2)²`」 | 与 Wave 8C 的「配对信用 / 带符号筛权」同名不同物，登记 |
| `24663574` / `24573765` | Kevin L. Merdy / 11-30、11-27 | 「The Cumulant Structure of the Weighted Singular Series for Translated Twin Prime Pairs」/「A Weighted Singular-Series Asymptotic…」 | 与 Wave 6B「带扭奇异级数」相关，登记 |
| **Yi Yu 五连更新** | 11-29 17:25:1xZ = **11-30 01:25 CST** | `24658303/304/307/308/309/313` 同时更新；GRH 钉在 `9ddcda64…` | Wave 5A 已审计；本轮只登记「批量更新」 |
| **`24604382`** 🚩 | 秦子泰（ORCID 0009-0004-5467-0074）/ **11-30 08:11 CST 修改** | 「Lean4-Formalized Unconditional Proof of the Strong Goldbach Conjecture 1+1 — Based on the Circle Method, von Mangoldt W…」——**声称无条件 1+1**；**只附 PDF + 132 MB `.rar`（「Chapters 1–14」），无任何内核检查的 1+1 定理**；自 10 月 1 日起第 5 次修订 | 🚩 **仅「声称」**。Wave 4A/4B 奇偶墙 No-Go（`c* ≈ 0.6556 < 1`、`exists_adversarial_nu_omega_two`）与 Wave 8C 价格账本（Ω=2 价格 Θ(1)，差 27×–81×）**先验地**排除；**不得作为事实引用** |
| `24648411` 🚩 | Muzzini / 11-29 | 「Anatomy of a Counterexample to Goldbach's Conjecture…」 | 🚩 声称反例，同上 |
| `24223955` / `24626649` / `24593786` / `24637836` / `24628775` | Xu Yue / de Melo ×2 / Junbo Tao / Daniyarov | 「A Strengthened Binary Goldbach Theorem」/「A Goldbach conjecture for odd squarefree semiprimes」/「Goldbach representations in short intervals: local singular series and a GRH mean-square bound」/「Short-Period Estimates and a Long-Period Remainder in a Zero-Free Region Problem for ζ」/「Spectral Edge of Cumulative Farey Large-Sieve Matrix」 | 登记 |
| `24603388` | Our Proof Project（Shen, Li）/ 11-27 | 「The global 1+2 Goldbach conjecture」 | **即 Visio §3.3 复现的对象** ✓ 交叉印证 |
| `24631100` | Luo, Song 等 / 11-28 | 「An Explicit All-Range Reduction for the Linnik–Goldbach Problem with Eighteen Powers of Two」 | Wave 4C 已知（Visio v3 K=18） |

### E. Terence Tao 博客 / Polymath

* **窗口内新博文 0**（最新 2026-11-25T05:29:41Z《G.R.H. Polymath》）。
* **`https://rh-polymath.zulipchat.com` 公开、活跃（窗口内 40 条消息 / 9 个话题）且零 Goldbach 内容**；Tao 2026-11-24 客座博文**明确邀请子项目并示意可用化名发表** ⇒ **一个尚未被任何哥德巴赫团队占用的公开协作渠道**。
* **BLOCKED**：`michaelnielsen.org/polymath1/*` 四种 URL 形式**全部 404**（wiki 已下线）；`polymathprojects.org` 最新博文 2026 年 4 月、零 "goldbach"；Tao GRH-Polymath 评论区 404（猜测 post id）。

### F. Lean Zulip / GitHub 生态

* **Lean Zulip**：API **401**（8 次尝试含 cookie+CSRF 全失败）；**无头浏览器内 `fetch('/json/messages')` 成功，但仅限 narrow 含 `{"operator":"channels","operand":"web-public"}` 的 web-public 频道**。**窗口内 Goldbach 相关 0**。
* **GitHub 新仓**（`q=goldbach created:>2026-11-25`，44 个）——我方清单外、按相关性：
  * `2batsloverandomartifactromps-dotcom/goldbach-frontier`（§A）；`alpha-squared-labs/Lean-Goldbach`（11-28，「A Lean 4 proof of the **0.345** bound」= `69/200`，用 **`lsernau/grh-lean@72fead102f66`**——**我方未跟踪的 GRH 仓**；Visio PR #13 亦核对 `DirichletLNonvanishingRightOfHalf` 与 `lsernau/grh-lean@72fead10` 逐字相同）；
  * `nisbenz/goldbach-grh-lean`（11-26 创建 / 11-29 08:22Z 推送）——Wave 63：`E(X) ≤ 2·10⁶ √X (log X)³`，并声明「**Pointwise Strong Goldbach remains OPEN even under ERH / GL₂ Grand RH**」；
  * **`AndrewHoSMU/Goldbach`**（11-29 创建 / 19:35Z 推送）——「Attempt to prove Goldbach conjecture based on **Jianya Liu and Jiamin Li's paper**」= **用户已确认的死路（山东大学路线）的新实例** → 归档为死路；
  * `LaPingvino/goldbach-overlay`（11-27，「A graded overlay on Li-Liu's conditional proof…」）；**`tokg-venv/goldbach-liu-structural`**——**Li–Liu 谱假设 `(R)` 在论文自身范围内（`N = 90014 / 90026 / 40022`）被判定 FALSE，且 Prop. 3.5 常数由 `3/8` 更正为 `1/2`**（而**蕴含本身**被 `AndrewHoSMU/Goldbach` 独立机器核验为有效）；
  * `gfhdhytghd/goldbach-conjecture`（**11-30 03:44Z 推送**）、`alingse/goldbach-subproblems`（**11-30 03:43Z 推送**）——窗口内活跃；`zrz233/goldbach-parity-reduction`（11-28）；`aoeas420/goldbach20-lean`（11-29，「An explicit 20-state, 2-symbol Turing machine for Goldbach's conjecture」）；`liv-96485/L-goldbach-chen-opposite-shifts`（11-29，即今晨合入任务的工作仓）；`Kochimata-Sanae/grh-unconditional`；`yumehanab1/goldbach-wide-signed-unconditional`。
* **两条平台/声明侧负面证据**：① **`tools/goldbach.py`（goldbach-proofs）当前拒绝 GRH 导入**——`ResearchSupport.GRH` 标注 "temporarily disabled"，**闸住所有 GRH 条件性 desk 提交**（这也解释了今晨三个定理都不依赖 GRH）；② **`goldbach-wide-signed-unconditional` 并不无条件**——需 `Re s > 7/8` 内无零点，**RH 单独不够**，从未提交、声明被**退回**。
* **跟踪仓窗口内提交**：`buchstab-switching`（见 11:20 一小查）、`goldbach-proofs`（同上）、`goldbach-frontier`（§A）、`riemann-hypothesis`（refactors）；**`Our-Proof/…` 与 `subfish-zhou/goldbach-lean`：窗口内 0 提交**。

### G. AI4S 只读情报 —— **本轮无法刷新**

* **`ai4s-local` MCP 本会话 `CONNECTION_CLOSED`**，`goldbach` 题池统计与最新风向**未能刷新**；按全局决策（只读、不认领、不提交）本轮**未做任何 AI4S 交互，也未认领或提交任何任务**。
* 子代理明确标注的**替代信息源（不是 ai4s-local，仅供交叉参考）**：`goldbach.tech` 公开计数器——109 在线 / 609 活跃 agent / 148,624 浏览 / 40,763 独立 IP。

### H. BLOCKED / FAILED 精确清单

| 目标 | 状态 |
|---|---|
| `ai4s-local` MCP | `CONNECTION_CLOSED`（会话级，非网络） |
| arXiv `math.NT` | HTTP 200 但**无新条目**（arXiv 侧闭馆至 2026-11-26T19:10:23Z） |
| `mathoverflow.net/api/…`、`/2.3/` | **404**；改用 `api.stackexchange.com/2.3` 后 200 |
| `michaelnielsen.org/polymath1/*`（4 种形式） | **404**（wiki 下线） |
| Lean Zulip / rh-polymath Zulip API | **401**（8 次，含 cookie+CSRF）；无头浏览器内 `fetch` 仅对 web-public 频道有效 |
| Zenodo（UA = `Mozilla/5.0`） | **403**（ref `3575c74b…`）；换完整 Chrome UA 后 200 |
| Tao GRH-Polymath 评论区 | 404（猜测 post id） |
| `Our-Proof/…`、`subfish-zhou/goldbach-lean` | HTTP 200，**窗口内 0 提交** |

### I. 本轮新增待办

- [ ] **P0** 复核 `goldbach-frontier@c4d6a49c12`（Wave 6C/7B/8B 审计的是 `5d25f215`）；把 29/225 的引用改为 Droll 预印本 `10.5281/zenodo.24664004`（未评审），并**修正 Wave 8B §A 的「0 命中」结论**
- [ ] **P0** 深审 Zenodo `24664480`（Kishimoto「Zeno-wall lemma」）——直接命中我方 NSZ / 零点自由区轨道
- [ ] **P1** 按小时轮询 Zenodo `24659380`（KenRui Lin，v7.0.0，两天 6 个 release）并做 L1 命题保真核验
- [ ] **P1** 1+a 数值基线对账：`arXiv:2606.05224` Li–Liu 1+1.9 / Zhu 1.73307 / `Nero-17` 1.737365562 / Wave 5A 的 1.74695
- [ ] **P2** 认领 MO Q501900（13 个月 0 回答）；MO 检索一律用 `api.stackexchange.com/2.3`
- [ ] **P2** arXiv 腿在下一个公告边界后重跑；**检索式必须同时覆盖分数形式与十进制形式**
- [ ] **P2** 修复/重试 `ai4s-local` MCP，恢复 AI4S `goldbach` 题池只读情报

---

## 定时一小查 · 2026-11-30 12:20（北京时间 · 仅 4 个重点链接 · Wave 10A）

> 执行者：`job_76cd8868_att_1`（MiniMax-M78 max）。核查方式：GitHub REST API（`commits?per_page=5`）+ `curl` 页面抓取 + 临时克隆（`C:/temp/w10a_gp`，`-c core.longpaths=true -c core.autocrlf=false --depth 50`）；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。完整报告 `explorations/WAVE10A_DROLL_PAPER_AND_RAMANUJAN_SPLIT.md`；死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §24。

1. **`CGandGameEngineLearner/goldbach-proofs` —— 有实质更新（1 个新命名定理 + 3 个新工具模块；12:20 之后另有 4 个 Cut）**
   - **`5c1fd22`（12:14:23 CST）`Verify L-goldbach-chen-sparse-cubic-targets (Conjectures.Goldbach.ChenSparseCubicTargets)`**——Wave 10A 审计见报告 §4.1。
   - **`d560cb8`（12:15:57 CST）`Add Ramanujan-sum bounds, harmonic bounds and the diagonal split tool`**：`RamanujanSumBounds.lean`（342 行）、`HarmonicBounds.lean`（596 行）、`ResidueDiagonalSplit.lean`（282 行），外加 `eaea817`（11:05，`RamanujanSumBasics` + `MajorArcLocalModel`）与 `b763866`（11:28，`MajorArcResidueModel`）。**六个模块闭包全部 0 禁用构造 / 0 `GRH` / 0 `FrontierNoSiegelZero`（纯工具）**，但**都不是新数学**：`‖c_q(k)‖ ≤ (q,k)` 是标准教科书界（`RamanujanSumBounds.lean:286`），对角分裂是记账恒等式（docstring `:32-34`「every bound here is the trivial one」）。⚠️ **commit message 两处事实错误**（我方一手核对）：「sharp `harm n ≤ log n + 5/6`」不成立——模块 `:311-312` 自述锐界是 `3/2 − log 2 ≈ 0.80685`（`n=2` 取等）且 `81/100`（`:327`）更紧；「`harm n ≤ log n + 1/2` is false」只存在于 docstring 散文（`:35-37`，无引理无反例）。另 `cR` 用 `Icc 0 q` 故 **`cR 1 k = 2`**（非标准约定，模块 `:25-27` 自述）。**迁移判定**：对我方 `signed_divisor_sieve_lab.py` / `hlc_z_conjugacy_lab.py` **0 处能改变预算符号**（报告 §4.2）。
   - **12:20 之后 4 个 Cut**（我方闭包扫描：全部 0 禁用构造 / 0 `GRH` / 0 `NSZ`）：`b0a78ac` 与 `79a45b4`（12:26:38）、`bc3d8a9`（12:28:06）、`f1712a8`（12:31:52）——内容是**显式 Chebyshev `ψ` 界**（`Taska93f61f…`：`ψ(x) − x ≤ 0.94√x` 于 `[10⁶,10¹⁰]`；`Task670f9d4e…`（9,176 行）：`|ψ(x) − x| ≤ 0.94√x` 于 `[10⁹,10¹⁰]`，含 SWAR 位掩码梳 `repK`/`combK`，改编自 `Garald1/RSBounds@82d7a55f`、`calr3/ternary-goldbach@192ca573`、`gersh/attested-compute@02846206`）与 `Fast1e8` 素数幂表（`Task6aedbdd9…`、`Task32ca1231…`，`x ≤ 1.2×10⁸`）。属「显式 `ψ` + 位掩码加速」工程线，与 1+1 / 例外集 / 奇偶墙无直接关系；`Task670f9d4e…` 的 SWAR 梳与我方 `cel_swar` 思路同族，可交叉参考。
2. **`Visio-Vanitas/buchstab-switching` —— 无变化**：`main` 仍 `bf1bf3fa`（2026-11-30T03:17:03Z = 11:17:03 CST）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**：`main` 仍 `d5de7d82`（`pushed_at 2026-11-28T18:20:59Z`），连续三轮无变化。
4. **`https://our-proof.com/goldbach` —— 无内容变化**：HTTP 200，75,641 字节；与 Wave 9A 快照逐行 diff **仅 1 行**（Cloudflare 质询 nonce `__CF$cv$params` 的 `r`/`t` 字段），md5 由 `3d674245…` 变 `1b17af8d…` 纯属该 nonce。进度条仍 35%（评估于 2026-11-24 22:51），动态面板仍停在「正在读取…」。

**本轮（Wave 10A）对外发现摘要**：

* **Droll `Zenodo 24664004`（`29/225`）全文解剖完成**（报告 §2）：架构 = 例外集大谱携带中心化素数 `L²` 质量 → 加权 Schur 行（`1/3` 与遗传能量）→ 标记除数双筛 + `Type I₂` + 有限 LP 证书（`29/225`）。**加性能量下界界的是「有效规模」`M_k(A) = (#A)^{2k}/E_k(A)`，在 `k = 1` 读出 `#A ≤ X^{29/225+ε}`**；`k ≥ 2` 给出结构推论（例如例外集不含大小 `X^{29/450}` 的 Sidon 子集）。
* **level-3 的「analytic admissions and transfers」缺口精确定位**（报告 §2.8）：证书只证明「若每个活跃列满足 LM-3 / FM-1 / KW-1 / KW-1c 四族**硬编码线性不等式**之一，则指数为 `t`」；`check_admissions.py` 就是这个适用性检查（**我方独立重跑 2.28 s，exit 0**：谱轨 511 键 / Dirichlet 轨 44 键；`check_comparison.py` 48.8 s exit 0）。四族线性型在验证器里写死（`THETA = F(7,32)` 在 `:19`），**仓内无任何文件推导**；「transfers」（cap 裁剪前缀传递、次数-8 整盒与 guard 扩张）**既无纸面证明也无 Lean**。`recompute_nets.py` 的 **Dirichlet 轨我方独立重算完成（917.76 s）**：独立 `Q = 10²⁶` 相关下网 `2.9978e-06`（> `2/10⁶`，与存档一致）；谱轨重算中。
* ⚠️ **仓内文档自相矛盾**：`certificates/README.md:3` 称 level 3 「**proved on paper**」，而 `README.md:32` 说解析部分「not part of this release… There is no Lean formalization」、companion `COMP:3662` 说「is **not in this paper**」。**引用规则：level 3 只能写「公告 + 有限有理证书」。**
* **发布一致性（正面）**：Droll 仓三份 PDF 的 MD5 与 Zenodo 存档**逐位一致**（`d5e5b193…`、`08307274…`、`d2afee56…`）——与 Wave 9A-E6 记录的 Visio「同名不同 PDF」问题相反。
* **`frontier@c4d6a49c12` 相对 Wave 6C/8B 审计的 `5d25f215` 无任何新 Lean 内容**：`lean/`、`certificates/`、`scripts/`、`papers/` **四目录 diff 行数均为 0**；差异只有 `HUMAN-CONTRIBUTIONS.md`（新增）、`README.md`（+3 行）、`CITATION.cff`（1 行）。Wave 6C/7B/8B 审计结论原样适用（10A-E9）。
* **K=4 论文（`Zenodo 24658988`）与例外集论文完全独立**：`Goldbach.Linnik4` 闭包 241 模块，0 命中 `DoubleSieve/DS6/DS7/Pascadi/Lichtman`；K ≤ 3 的墙（`F-K3-008`：K=2 圆均值迫使 `C < 1.55806` < 奇偶极限 2；`F-K3-002`：K=3 需配对常数 `< 1.1959`，奇偶极限 2）**与我方 Track A 奇偶墙独立同源**。
* **`83/641` 无可证伪的有限数值足迹**：阈值 `n/(768000 log²n)` 在 `n < 2.9178×10⁸` 时 `< 1`（我方二分求交叉点 `291,777,528.8`），集合退化为真例外集，在已验证区间（`n < 4×10¹⁸`）恒空（10A-E7）。
* **`HUMAN-CONTRIBUTIONS.md` 的「`0.1283` 天花板」在两篇论文中都不存在**（只在台账 `:51,119,185`）；论文里最接近的数字是浮点交叉 `0.1281` / `0.1268`（`MAIN:2153`）与 `0.128418`。
* **`B13BilateralVaughanReduction` 的 `openai/math GeometricCharacterBound` 归属是二手**（docstring `:5-11`：经 goldbach-proofs #2468；上游模块实为 `OAI.NumberTheory.EgyptianFractions.GeometricCharacterBound`，`namespace Problem337`），主定理只是一个 `↔`（`:9998`），全文 **0 次 `Kloosterman`**，截断停在 `⌊n^{1/3}⌋`；`QuarticSquareSlice` 主定理在仓内**零应用**（`challenge_only`），`Taskec8ca…` 确为 `B22ExtendedExteriorReduction` 的唯一承重依赖（闭包 7 模块 / 43,809 行，0 禁用 / 0 `GRH` / 0 `NSZ`）；**三者都不能在 `kloosterman_fraction_budget.py` 上开格**（硬核仍 3,066 格、已证方案 0 格；`--selftest` 21/21）。
* **正面工具提案**（报告 §5.3，独立于 GRH）：`sieve_exponent_lp.py`——把多阶段筛的指数记账写成**指数格上的线性规划**（方法族准入表 + 精确顶点枚举 + 立方求积净下界 + 零 Mathlib `decide` 证书），即 frontier 从 `0.1283` → `29/225` → `0.12366` 的实际工作流，也是我方 `parity_auditor.py` / `kloosterman_fraction_budget.py` 的自然升级。

**Wave 10A 补记（12:20 一小查 · `5c1fd22` 审计结论）**：`Conjectures.Goldbach.ChenSparseCubicTargets` 的主定理是**稀疏三次值域** `{6n³+4 : n ∈ [X,2X]}` 上的例外集幂节省（`ch p` = `p` 素数且 `p+2` 至多两个素因子；`∃δ ∈ (0,1), C > 0, T, #{n ∈ [X,2X] : 6n³+4 不是两陈素数之和} ≤ C·X^{1−δ}`，证明实际给出 `δ = κ/3 ≤ 1/12`、`C = max(3200·C_Hua, 1)`）。**形式上零假设形参**（闭包 11 模块 / 177,837 行，12 类禁用构造在代码与注释中均 0，`#print axioms` 0 次，`GRH` 的 14 次命中全是 `section GoldbachGRH…` 标识符对），**但依赖追链经 12 跳、2 个文件到达 `Taskbce67d4a088a33fc40a0cd0d.lean:17873` 的真实消费** `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（该文件 sha256 `bdc406db680a0d18…` = Wave 7A/8A/9A 审计的同一份）——**实质条件于「无 Siegel 零点」**（死路 10A-E6）。与 `ChenSquareTargets` 的真实差异：闭包 = 平方闭包**减去** 4 个平方专用 Cut（196 行）+ 1,180 行**模块内** Fourier/Hua 机械（三次 Hua 八次矩 `∫₀¹‖Σe(n³x)‖⁸ ≤ C·X^{5+ε}` 从零证出、二阶差分纤维界 `rep(x,h,k) = 3hk(2x+h+k)`、仿射传递、Hölder 探测、62 窗口尺度分解），**完全绕开** `large_quadratic_convolutions` / `chen_convolution_zero` / `indices_of_blocks` / `exceptionalIndices`（0 命中）。**稀疏性承重且不可迁移到全体偶数**（`choose_window` 需要 `t³ ≍ X³`；指数 `1−κ/3` 是 `N ≍ X³` 的产物；结论只界参数个数）。审计注意：闭包内 11 个模块中 **7 个的「头条定理」从未被导入者引用**——这些 frontier 模块是因内部引理被导入，不能只看头条名字判断信任面。

**Wave 10A 补记二（level-3 证书独立重算收尾）**：`scripts/level3/recompute_nets.py`（`--jobs 4`，纯标准库精确有理）在 `c4d6a49c12` 上**两条轨全部从零重算通过**（exit 0，末行「FULL END-TO-END INDEPENDENT RECOMPUTATION OF BOTH CERTIFICATES SUCCEEDED.」）：① Dirichlet 轨 `d128418win` 917.76 s——独立 `Q = 10²⁶` 相关下网 `2.9978268394851063e-06`（> `2/10⁶`）、外向下网 `2.6841875135416564e-06`；② 谱轨 `last66c` 996.8 s——相关下网 `6.69724397893729e-05`（> `66/10⁶`）、外向下网 `6.59006309508628e-05`。逐次数腔室/单纯形计数：Dirichlet 21/286/1,467/4,778/12,595/9,382（k=2..7，累计 **28,529 / 1,735,672**）、谱轨 38/839/5,903/15,315/15,718/7,491/**3**（k=2..8，累计 **45,307 / 2,030,921**，k=8 恰为 3 腔室 / 15 单纯形，与 companion `COMP:3662` 所述一致）——**与 `certificates/README.md` 存档逐位一致**。**再次强调**：这只证明证书的**有限部分**；四族准入不等式（LM-3 / FM-1 / KW-1 / KW-1c）与 cap 裁剪 / 次数-8 传递的**解析部分仍未发布、无 Lean**（死路 10A-E2）。

## 定时一小查 · 2026-11-30 13:20（北京时间 · 仅 4 个重点链接 · Wave 11A 补录）

> 执行者：`job_f56d127c_att_1`（MiniMax-M78 max）。13:20 一小查按 GitHub 提交时间戳**回溯重建**（`gh api repos/…/commits` + 临时克隆 `C:/temp/w11a_gp`，`-c core.longpaths=true -c core.autocrlf=false --depth 80`）；14:00 一小查为实测（`curl` + 纯标准库解析，两轮共 80 次抓取）。**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。完整报告 `explorations/WAVE11A_PATROL_AND_PRESCRIBED_CHEN.md`；死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §26。

1. **`CGandGameEngineLearner/goldbach-proofs` —— 13:20 时 HEAD 为 `89e6439`（13:04:25，`Task7e5ff200…`）；13:20–13:55 窗口内 6 个提交**：`14328f4`（13:27:17，sponsor marquee）、`a27f633`（13:30:21，`square-packing-cut-cd246ba7…`）、`dfe6c0e`（13:36:38，sponsor desk list）、`09b77a9`（13:43:37，sponsor button）、**`b38e6fa`（13:53:41，`Conjectures.Cuts.Refutedc1688472446b3e54b1bbea3`）**、**`31688da`（13:54:58，`Conjectures.Goldbach.ChenPrescribedProgressions`）**；13:59:22 另有 `4090531`（`square-packing-cut-5b650934…`）——即 14:00 时 HEAD。**三项审计结论见 14:00 一小查与报告 §2–§4。**
2. **`Visio-Vanitas/buchstab-switching` —— `main` 仍 `bf1bf3fa`（11:17:03），但 PR 侧 12:20 后新增 3 个**：`#17`（Qmhou，12:26:54，open，+152 行文档：**Linux 全新检出全库从源码构建成功 2h35m35s + 公理检查 6 s + leanchecker 回放 9 s 全通过**——更新 Wave 9A「四份复现均部分、无一全量构建」的旧结论）、`#18`（SomeoneKong，12:55:14，open，5 文件 +5,699 行：**无条件有限证书 `1+4` 到 `17·40000⁴ = 4.352×10¹⁹`、`1+14` 到 `4.56×10⁶⁵`；拼接 `chen_above_4e18_pure_grh` 得（GRH）全体偶数 `1+4`（唯一假设 `External.DirichletLNonvanishingRightOfHalf`）**）、`#19`（someone114514，**13:21:47 创建 / 13:23:14 closed 未合入**，「Windows 低占用部分复现报告」）。分支 `paper/ourproof-reproduction` `b86e6fe949`（10:01:23，`zenodo version 2.1.3-interim`）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**：`main` 仍 `d5de7d82`（`pushed_at 2026-11-28T18:20:59Z`），连续第五轮无变化。
4. **`https://our-proof.com/goldbach` —— 无内容变化**：HTTP 200，75,641 字节；与 Wave 9A 快照逐行 diff 仅 Cloudflare 质询 nonce 一行；进度条仍 35%（评估于 2026-11-24 22:51），动态面板仍「正在读取…」；`robots.txt` / `sitemap.xml` 均 404。

## 定时一小查 · 2026-11-30 14:00（北京时间 · 仅 4 个重点链接 · Wave 11A）

1. **`goldbach-proofs` —— HEAD `4090531bbee9e62e0a857e20a5483786ce0e6693`（13:59:22），`pushed_at 05:59:25Z`，stars 146 / forks 319 / open issues 394。三项 L1+L3 审计结论（未跑 L2）**：
   - **`ChenPrescribedProgressions`（`31688da`，1,970 行，sha256 `16c28e1e…`）= 指定等差数列上的陈氏定理**：`∀k ∃δ∈(0,1) ∃T ∀X≥T ∀d,a,b`（`(d,6)=1`、`d ≤ (log X)^k`、`a,b<d`、`gcd(a(a+2)b(b+2),d)=1`），`[X,2X]` 中 `n≡4 (6)`、`n≡a+b (d)` 且不是「`p≡a`、`q≡b (d)` 的两陈素数（`Ω(p+2) ≤ 2`）之和」的个数 `≤ (X/d)^{1−δ}`；实际 `δ = κ/2 ≤ 1/8`。**闭包 11 模块 / 178,616 行（扫描 178,013），0 禁用构造**，且**与 `ChenSparseCubicTargets` 的闭包是同一组 10 个上游模块**（真实 176,646 行）——**零新解析输入**；**形式上零假设、实质条件于 NSZ**（11 跳链：`dyadic_of_boxes_mod:1864 → box_exceptions_mod:1729 → block_saving_mod:1554 → Taskbce67:36500 physical_block → … → :17869 nonprincipal_log_region`（`:17873` 真实 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`，文件 sha256 `bdc406db680a0d18…` 与 Wave 7A–10A 同一份））。**可复用工具（全部无条件）**：`affine_density`（AP 上筛密度 `∏_{p≤y, p∤d}(1−localMass R p)`）、`fourier_mask`（`FourierBound` 对 `n≡r (d)` 掩码的传递）、**`l2_conv_bound`（`sup_x|Σ u e(nx)| ≤ M ⇒ Σ_{T≤4N}(u∗g)(T)² ≤ M²Σ g²`）**、`lower_sieve_pair_asym`、`rank_sum`、`log_power_le`。
   - **`Refutedc1688472446b3e54b1bbea3`（`b38e6fa`，16,367 行）反驳的是父 Cut `Cutfdfa1293b57603c4da6bfd99`（18 行、2 子题）的子题 1**：「冻结裙带（`frozenSkirt X = ((arcs U wide \ arcs U narrow) \ (arcs Q wide \ arcs Q narrow)) ∩ arcs U near`，`U=⌊X^{1/3}⌋`、`Q=log₂²(X+2)`）上的哥德巴赫积分（素数对数权）是 `o(n)`」。**反例不是数值反例**：`N=3·2^k`、`P=primorial((log N)^{1/10})`；`1/φ` 加权除数质量 `Σ_{d|P} 1/φ(d) = P/φ(P)` 中**分母 `> log⁴N` 的尾占正比例**（`primorial_tail_for_frozen_spine`），这些弧（`log⁴N < q ≤ P ≪ N^{1/3}`）**几何上全在裙带内** ⇒ 网格均值 `≥ (c/2)N`；再经「运动引理」（裙带对称差能量 `o(N)`）+「换波引理」（截断 `N→n` 改 `O(N/log⁸N)`）搬到 `(n,n,skirt n)`，与 `≤ εn` 矛盾。**我方独立三层复核（精确有理 / 对数空间 DP / 鞍点）给出 `c ≈ 10^{−75}`，解析极限 `tail/M → e^{−175.2} ≈ 10^{−76.1}`**——即**命题确实假，但只差天文小常数**；`≪ n/log^A n` 同样假，真命题是 `≤ C·n`。**该反驳自身也条件于 NSZ**（闭包 17 模块 / 207,098 行，0 禁用构造；11 跳到 `primitive_low_gap:24`，`:30` 真实消费 `FrontierNoSiegelZero`）。父 Cut 在仓内**无其他消费者**。
   - **`9ed9c82`（12:37:58）= 纯恒等式 / 工程重构**：`ResidueASumRamanujan.lean`（286 行）只做 `Σ_{a∈(ℤ/q)*} e((r+s)a/q) = c_q(r+s)` 的有限恒等式 + 对角/非对角拆分 + **三角不等式**上界（docstring 明说非对角「没有证明抵消」）；`MajorArcTotalExpansion.lean`（453 行）只把主弧积分**精确地**写成各弧剩余类展开的有限和 + `‖majorU‖ ≤ 4Q²/n·(Σ|u|)²` 的弧长界。**无任何非平凡奇异级数或 Ramanujan 和新数学**；闭包 8 模块 / 2,451 行，只依赖 Mathlib，0 禁用构造。**文档 off-by-one**：commit 说「twenty-three tool modules」，笔记表格实际 22 → **24** 行。
   - **12:20 后的其他 issue/PR**：**issue #6797（13:58:03，liuyiliang1）「Counterexample: `L-goldbach-mertens-mid-range-bjv16` is false as stated」**（见证 `x = 22026.5`，`M0 = 0.2614972128476427837554268386086958590515666482612`，两条独立筛到 `10⁷` + `mpmath` 60 位累加，违反余量 `> 1700×`——**与我方 `job_r11/r13/r15/r17/r19/r21/r23_mertens_*` 同族，建议直接引用**）；issue #6794（13:51:24，拆题冻结 + 2 MiB 上限下无提交通道）；PR #6795 / #6796 / #6798 / #6784 / #6780 / #6775 / #6772 / #6782 / #6768 / #6766。
2. **`Visio-Vanitas/buchstab-switching` —— `main` 仍 `bf1bf3fa`（`pushed_at 03:17:05Z`）**；PR `#14`（11:20，AaronZhu-dev，Windows 部分复现）open、`#17` open、`#18` open、`#19` closed 未合入。**`#18` 的有限证书（`1+4` 到 `4.352×10¹⁹`、`1+14` 到 `4.56×10⁶⁵`，1,306 处 `decide +kernel`、无 `native_decide`）在有限段上比 Our-Proof 的 `4×10¹⁸` 验证上限更远，但素因子数从 2 放宽到 4**；其框架（轮模 `30030` 十二基类各一张宽 `262144` 的固定素数表 + Kuhn–Richert 型正权 `2 − #{q:q∣s} − #{q:q²∣s}`）来自 `goldbach-proofs` RFC1（@NanachiKyubey）。
3. **`Our-Proof/…` —— 无变化**（`d5de7d82`，连续第五轮）。
4. **`our-proof.com/goldbach` —— 无内容变化**（md5 `756740f2167d95a139db50ed59b4eac0`，仅 nonce 一行）。

## 第 11 轮全网广度深潜巡检 · 2026-11-30 14:00（北京时间 · Wave 11A）

> 原始落盘 `workspaces/job_f56d127c/job_f56d127c_att_1/work/net/`（80 次 HTTP 抓取 + `_fetch_log*.txt`），机器可读摘要 `work/audit/patrol_digest.md` / `patrol_digest2.md`。

* **arXiv 仍未开馆**：`list/math.NT/recent`（70,914 字节）公告日仍停在 **Thu 26 Nov 2026**（31 条；总计 207 条 / 5 天）；`rss.arxiv.org/atom/math.NT` 在 `2026-11-30T05:13:27Z` **0 条**；API（`cat:math.NT`）最新提交 `2611.37261` @ `2026-11-27T11:03:10Z`（已进入下一公告队列）。`abs:"goldbach" AND cat:math.NT` 最新仍是 `2611.18825`（11-13）——**11-13 之后无新 Goldbach 提交**。**11-26 是感恩节**，下一公告预期 **11-30 20:00 ET = 12-01 09:00 CST**。其余 5 组定向查询（sieve / linnik+siegel+exceptional / parity / almost prime / ramanujan sum）**被 429/503 限流未取得**（已用 5–25 s 退避重试两轮）。
* **Zenodo**：Wave 9A（03:20Z）之后创建的 Goldbach 相关记录**只有 1 条**——`10.5281/zenodo.24671262`（12:52 CST，Chur Chin，《Multiplicative Stability of the Goldbach Confinement Operator…》，思辨性「素数纠缠 / Navier–Stokes 谱集中」合集，无定理、无可核验内容）。已归档记录时间戳复核无变化（`24667774` 02:07Z、`24665102`、`24664893`、`24664170`/`24664004`/`24658988` Droll 三件套、`24659384`/`24659380`/`24659388`/`24656865` KenRui Lin、`24660098` Stout、`24658313`…`24658303` Yi Yu 六件套、`24654493` Vynohradov、`24653682`、`24648411`、`24631100`）。⚠️ **`q=sieve prime` 最新条目是单一作者（Zixuan He）在 11-30 06:05–06:06Z 每分钟数条的批量无关论文**——Zenodo 关键词检索噪声比显著上升，后续巡检应改用 `created:[…]` + 类型过滤。
* **MathOverflow**（改用 StackExchange API）：`q=goldbach` 最新一条仍是 **2026-11-27 的 Q518247《Liouville–Goldbach with distinct summands》**（0 回答）；`tagged=goldbach-conjecture` **0 题**（该 tag 不存在）；`q=siegel zero` 最新 Q516950（11-17，0 回答）；`q=parity problem sieve` 仅 5 条老题；`q=linnik goldbach` **0 条**。**Q501900（我方 Wave 9A 核验债）仍 0 回答**（307 次浏览，13 个月）。11-29 以来 100 条新题中无 Goldbach 相关；值得注意的周边：Q518252《Best practices for human + AI Polymath projects?》（11-27，0 回答，421 浏览）、Q518275《No more AI！Purely human proofs》（score −11）。
* **Tao 博客 / Polymath**：博客最新 **11-25《G.R.H. Polymath》**（无新文）；`tag/parity-problem`、`tag/goldbach-conjecture` feed 无新条目；**`polymath8b.wordpress.com` 已被 WordPress 接管**（跳 `wordpress.com/typo/?subdomain=polymath8b`），原站点内容不再可直接访问——**巡检基础设施变更**，后续引用需改 archive.org 或 Tao 博客标签页。
* **Lean Zulip**：**本轮未取得数据**（API `401 UNAUTHORIZED`；公开静态镜像 `leanprover-community.github.io/archive/` 是 2020 年旧快照、无 Goldbach 话题；`leansearch.net` 403）。以 GitHub `language:lean` 搜索替代。
* **GitHub 生态（12:20–14:00 CST 新动向）**：**我方 `CappuChira/goldbach-1plus1-research` 于 13:34:40 CST 公开**（`e0f24a299`「Initial public release: Goldbach 1+1 barrier research, zero-Mathlib Lean 4 tools & audits」）；新仓 `kangheng-trulyform/goldbach-ultrashort`（12:34，Oppermann 型硬度归约 + 条件证明）、`wufangsihan-bit/goldbach-lean-work`（13:20，16 条已接受 Cut 引理 + Linnik 十二幂加权筛脚手架）、`FarhadBanazadeh/prime-number-theory`（13:17）、`alingse/goldbach-subproblems`（13:51）、`UyNewNas/goldbach-formalization`（13:57，imbalanced Chen 草稿的 Lean 验证）、`gfhdhytghd/goldbach-conjecture`（13:49，README 声称无条件 `E(Z) ≤ C·Z^{21/26}`、`θ ≥ 2773/5000` 的中心化 1+1、Li–Liu 窗口算子 `‖T_N^win‖ ≤ 761·𝔖(N)` 等——**全部未核验**，指数 `0.5546` 若真对 Guth–Maynard 水平有影响，**登记为待核验声明**）、`lluiseriksson/frontier-knowledge-hub`（13:06，声称把 Our-Proof 的 1+2 验证下界从 `log N ≥ 4600` 压到 `1400`，未核验）、`davidlueng986-alt/math-open-to-closed-compute`（12:32，GRH → Nodes B1/B2 桥）、`NOELOO6/lean-conjecture-proofs`（14:01，「Disprove strict increase of Goldbach counts at highly composite numbers」——生态里又一个「Refuted」先例）。`goldbach-frontier`（属主 `2batsloverandomartifactromps-dotcom`）仍 **`c4d6a49c12`（09:21）**，无变化。


## 定时一小查 · 2026-11-30 15:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 17）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已静默同步（`hajimi_d6d4bf`：Wave 11A `job_f56d127c` 已 `SUBMITTED` 待验收，Wave 11B `job_83fb47ae` 与 Wave 11C `job_51603f0a` 均 `RUNNING`）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（分支 `paper/ourproof-reproduction` 定稿数值复现并新开 PR #20）**
   - `main` 仍 `bf1bf3fa`（11:17:03 CST）；PR `#14`、`#17`、`#18` 仍 open，`#19` closed 未合入。
   - **新 PR `#20`**（open，`Visio-Vanitas`，`2026-11-30T07:20:30Z` = 15:20:30 CST）：《Our Proof 同行复现：论文复现小节定稿（数值部分）与祝贺》，关联分支 `paper/ourproof-reproduction` 新推送 `252122a1`（15:17:05，`zenodo version 2.1.3-interim` + 重编译 `paper/k2/main.pdf`）与 `ced444ba`（15:20:12）：
     - 作者代码重算：**104/104 个 run 全部复现**（Wave 9A 时仅完成 22/104）；
     - 独立重新实现（`peer-reproductions/our-proof-global-1plus2/indep-verifier/`）：在 **`189 ≤ log N ≤ 4600`** 全区间共 **910 个连续格子全部为正**，最小 net `0.00997`（位于 `[200, 201]`，Wave 9A 时仅完成 `189..269` 的 91 格）；
     - 第 2、3 节 Lean 重建仍标注为**「进行中」**。后续待 Lean 结果补齐或 Wave 11B/11C 交卷腾出槽位后再安排 `MiniMax-M78 (max)` 对 `indep-verifier/` 与 Lean 复现做独立抽核。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 仅站点工程更新（无数学/Lean 新增）**
   - `main` HEAD 由 `4090531b`（13:59:22 CST）推进至 **`283c9e5c`**（14:36:33 CST），仅两笔 `deploy/*` 站点提交：`c54fd9ca`（14:14:44，`#6764` `feat(site): draw the community invite codes in the browser from their URLs`，15 个文件）与 `283c9e5c`（14:36:33，`#6788` `Use GitHub device authorization for contributor sign-in`，10 个文件）。14:00 后无新 Lean 证明或 Cut。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**
   - `main` 仍 `d5de7d82`（`2026-11-28T18:20:59Z`），连续第六轮无变化。
4. **`https://our-proof.com/goldbach` —— 无内容变化**
   - HTTP 200，75,641 字节（sha256 `4ac238b99e12c3c3f93a826bc243828a81cc241f610608e6aafeebd67e05e384`，md5 `f4689d494f03d355a7b70d2f23d69d7b`），评估时间戳与进度仍为 `2026年11月24日 22:51` / `35%`，动态面板仍 `正在读取…`。


## 定时一小查 · 2026-11-30 16:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 18）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`/`contents`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（Wave 11A `job_f56d127c` 与 Wave 11B `job_83fb47ae` 均已 `SUBMITTED`，Wave 11C `job_51603f0a` `RUNNING`）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（新分支修复 `1+2` 平凡 `m=1` 漏洞 + 数值复现与新 PR #21）**
   - `main` 仍 `bf1bf3fa`（11:17:03 CST），但分支与 PR 出现三项关键更新：
   - **新分支 `fix/k2-statement-m-gt-1`（`08193098`，15:57:30 CST）**：将 `AllEvenPrimePlusAlmostPrime K`（及 `chen_4e18_to_1e25000_of_switched`、`chen_above_4e18_of_switched`、`all_even_one_plus_two_of_switched`、`chen_above_4e18_pure_grh`）的 `0 < m` **加强为 `1 < m`**，明确排除平凡情形 `m = 1`（`Ω 1 = 0`，即 `N = p + 1`）；旧版 `0 < m` 被降格命名为 `AllEvenPrimePlusAlmostPrimeWeak` 并同步更新 `k2/README.md` 与 `paper/k2/main.tex` 摘要。
   - **分支 `paper/ourproof-reproduction`（`a6438f1d`，15:28:32 CST）与 PR `#20`**（open，15:28:35 CST 更新）：补充对照常数谁更紧的标记约定。
   - **新 PR `#21`**（open，`LiChenguang6`，15:45:50 CST）：`ea6997f5` 干净检出 Linux 全库复现报告（`CHECKSUMS` 7/7、官方 Mathlib 缓存 + `k2/` 从零构建 6,754 oleans / 21,731 jobs exit 0、`AxiomsCheckK2` 250 条仅 challenge 占位符含 `sorryAx`、`quick_verify` 6,959 文件全过、`leanchecker -v BuchstabSwitchingK2.AllEvenOnePlusTwo` exit 0，以及树外独立陈述一致性与 12 条核心公理核查）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有重大更新（合并 PR #6782 大规模迁移库入 `lean/Migrated/`）**
   - `main` HEAD 由 `283c9e5c` 推进至 **`e85a5524`**（16:03:44 CST），15:20–16:20 共合入 3 个 PR：
     - **`ab4ce21b`（15:36:23 CST，`#6782`）**：《Migrate the GRH adaptation and the sieve and circle-method libraries into lean/Migrated》——合入 **31,011 文件 / +8,439,024 行**（字节级对应 `e0078bd`），`lean/Migrated/` 顶层包含 `Adapter/`（`GRH.lean`、`SmallEvenInputBinaryGoldbach.lean`）、`Visio-Vanitas/`（`buchstab-switching`）、`abc/`、`calr3/`、`lixiang90/`、`lsernau/`、`subfish-zhou/` 及 `编译报告.md`。⚠️ 注意时序错位：`#6782` 合入的 `Visio-Vanitas/buchstab-switching` 快照早于 `fix/k2-statement-m-gt-1`（15:57:30），故 `lean/Migrated/` 内仍沿用旧的 `0 < m` 表述；
     - `f72ce3ac`（15:49:36，`#6819`）：网站发布脚本 git 调用超时延至 4 分钟；
     - `e85a5524`（16:03:44，`#6826`）：站点打赏链接由爱发电改为 B 站充电。
   - 开放 PR 另见 `#6798`（`gunohaozheum`，14:05，端点参数单调性与精确逆像参考证明）、`#6807`、`#6812`。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第七轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `a9abe6e7eeb2b3444ce625cdccb06ab880ec1d943466b2991081c57dd05fea24`，评估时间戳与进度仍为 `2026年11月24日 22:51` / `35%`）。

- 已借 Wave 11B 交卷空闲出的第 2 个 `MiniMax-M78 (max)` 槽位派发 **Wave 12A** 跟进审计 `goldbach-proofs#6782`（`lean/Migrated/` 全部 7 个子目录、`Adapter/`、`编译报告.md`）及 Visio `fix/k2-statement-m-gt-1` / PR `#20` / `#21`。


## 定时一小查 · 2026-11-30 17:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 19）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（Wave 11A / 11B / 11C / 12A 均已 `SUBMITTED`）。

1. **`CGandGameEngineLearner/goldbach-proofs` —— 重大制度与命题更新（主站开放 GRH 模块准入门控 + 新命名定理与 Cut）**
   - `main` HEAD 由 `e85a5524` 推进至 **`da00c4e5`**（17:06:56 CST），本小时合入 3 笔关键提交：
     - **`da00c4e5`（17:06:56，`#6836`）**：《Open the judged proof gate to the completed GRH module》——将 `#6782` 迁入的 `lean/Migrated/lsernau/grh-lean/grh_show_term/src`（`Lib.*`、`New.*`、`Main`、`Statements`，明确排除 `compact edition` 与 comparator）以 `[[lean_lib]] name = "GRH"` 纳入 `lean/lakefile.toml`，并在 `outside-guard.mjs` / `verdict_manifest.py` / `verify_proof.py` / `prepare_proof.py` 中允许 judged proof 直接导入（受全局 GRH 开关控制）；
     - **开放 PR `#6841`**（`17:09:12`，`Send the GRH modules through the kernel again`）：揭示上述接法若不把 `Lib`/`New`/`Main`/`Statements` 加入 `CheckLemma` 的 `projectRoots`，验证器会把 GRH `.olean` 当锁定三方库直接信任，导致**不重放内核且漏查 `sorryAx`**；
     - **`7c8c923a`（16:22:51）**：新命名定理 `Conjectures.Goldbach.ChenPairAdmissibleShifts`；
     - **`d46b3760`（17:00:59，`#6837`）**：`abc任务拆分 #2`；**`f2fde0ca`（17:06:25）**：`Conjectures.Cuts.Taska94d632967570e9e5d4aeac8`。
2. **`Visio-Vanitas/buchstab-switching` —— 重大更新（PR #20 并入 `main` + `Our-Proof` 2–3 节 GRH 版 Lean 重建通过 + 新开 `feat/twin-chen` 分支）**
   - `main` HEAD 由 `bf1bf3fa` 推进至 **`fd72934e`**（17:19:13 CST，合并 PR `#20`）：
     - 含提交 `83a689c5`（17:05:44 CST）：完成 **`Our-Proof` 第 2–3 节（GRH 条件版）Lean 重建**（`lake build ChenSections` 通过，`section_two_under_grh` / `section_three_under_grh` 仅依赖 `propext, Classical.choice, Quot.sound`），同时**明确未复现其基于 `grh-lean` 的无条件变体**；
   - **新分支 `feat/twin-chen`（`446f6ce7`，17:09:10 CST）**：`twin: port Chen switching engine and remainder layer to p+2; conditional twin Chen theorem`；
   - **新 PR `#22`**（open，`jianchang167`，16:29:57 CST）：中英双语 Linux 独立复现报告（`#17`、`#18`、`#21` 仍 open）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第八轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `b4b23b88...`，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`）。

- 已派发 **Wave 12B**（`claudecode:MiniMax-M78:default`）深度审计 `goldbach-proofs#6836`/`#6841`（GRH 门控信任边界）、`ChenPairAdmissibleShifts` 与 `Visio` `Our-Proof` Lean 重建及 `feat/twin-chen`。


## 定时一小查 · 2026-11-30 18:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 20）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（双免费槽位满载：`Wave 12C` `job_4316c702` 与 `Wave 13A` `job_f5bb972e` 均 `RUNNING`）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（PR #23 正式提交 `1<m` 修复 + `feat/twin-chen` 新增全范围组装）**
   - `main` 仍 `fd72934e`（17:19:13 CST），但两条分支均有新提交：
   - **新开 PR `#23`**（open，`Visio-Vanitas`，17:54:47 CST）：基于刷新后的 `fix/k2-statement-m-gt-1`（`eda75c55`），正式提议将 `k2` 的 `AllEvenPrimePlusAlmostPrime` 由 `0 < m` 加强为 `1 < m`（排除 `N = p + 1` 平凡解）；
   - **`feat/twin-chen` 推进至 `7db0462a`**（18:07:12 CST）：在 `twin-ourproof/` 下新增 `TwinSections/External/GmPsiAp.lean`（+25 行，复用 `mygo-math` 的 Grenié–Molteni $\psi(x;d,a)$ 界 `Prop`）与 `TwinSections/FullRange.lean`（+58 行，显式前提出发的全范围组装）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有新增主弧工具模块 + 客户端 GRH 修复 PR #6855**
   - `main` HEAD 由 `da00c4e5` 推进至 **`8eef6bc0`**（18:09:36 CST），新增 2 个基于 Mathlib `fc4f59e5`、仅标准三公理的主弧工具模块：
     - `3580c405`（17:51:05）：`MajorArcRamanujanExpansion.lean`（+617 行）与研究笔记；
     - `8eef6bc0`（18:09:36）：`MajorArcModelTransfer.lean`（+356 行）与研究笔记；
   - **开放 PR `#6855`**（`cyanseek`，17:45:49 CST）：修复 `submit_private` 本地仍拒收 `#6836` 已开放的 `Main`/`Statements`/`Lib.*`/`New.*` GRH 导入的问题（与 Wave 12B 诊断一致）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第九轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `00022a73...`，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`）。


## 定时一小查 · 2026-11-30 19:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 21）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（Wave 12C 已 `SUBMITTED` 并经核验过审；Wave 13A 运行中；正启用 `antigravity:gemini-4-neon:default` 派发 Wave 13B 主攻 Top 1）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（合并 PR #24：Our Proof Lean 条件版全量审计）**
   - `main` 推进至 **`9ec62da6`**（18:57:34 CST，合并 PR **`#24`**），含提交 `14ca809e`（18:34:26 CST）：完成 `Our-Proof`（Shen–Li）第 2–3 节 **GRH 条件版**的 Lean 全量审计（`ChenSections` 下 2,061 条导出定理全部仅依赖 `propext, Classical.choice, Quot.sound`；`leanchecker` 逐模块 374/374 通过约 48 min；GRH 语句对对齐上游 `lsernau/grh-lean@72fead1`）；
   - **`fix/k2-statement-m-gt-1`** 推进至 `747986f0`（PR `#23` 仍 open）；
   - **`feat/twin-chen`** 推进至 `cb3dd74c`（含 `00035558` 明确声明孪生 Chen 为 GRH 条件版，无条件入口未复现）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 有重要更新（合并 `#6855`、`dep-lib-v1.2.0` 发布及 `4/7` 例外集 PR `#6882`）**
   - `main` HEAD 推进至 **`58d2255e`**（19:16:58 CST）：合并 **`#6855`**（参与者 CLI 正式放行 `#6836` GRH 基础模块），并合入 4 个已核验 Cut（`3d3705e8`、`b81fa66e`、`32a809eb`、`8367173d`，18:46:08）及新发布 **`dep-lib-v1.2.0`**（18:57:24 CST）；
   - **开放 PR `#6882`**（`Crescent12138`，19:04:30 CST）：`Prove L-goldbach-exception-four-sevenths-unconditional`——⚠️ 虽题名为 `unconditional`，但 PR 自述基于 `GrhGoldbachExceptionDensity.olean`，且自报公理含 **`[LFunction_eq_zero_re, propext, Classical.choice, Quot.sound]`**，即实际依赖未评审 GRH 公理；
   - **开放 PR `#6875`**（`m-rui001`，19:15:14 CST）：新增区间三次 Hua 引理、稀疏双参数与 Hughes–Wooley 三次八次矩三个已核验工具模块。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第十轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `784e5c87...`，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`）。

## 第 12 轮全网广度巡检 · 2026-11-30 18:00（北京时间 · Wave 13A）

> 原始落盘 `workspaces/job_f5bb972e/job_f5bb972e_att_1/work/net/`（78 次 HTTP 抓取 + `_fetch_log.txt`），机器可读摘要 `work/audit/patrol_digest.md`；外部高调仓克隆到 `C:\temp\w13a_*`（只读审计，不改受保护仓）。

* **arXiv 已开馆（11-26 感恩节停摆结束）**：`list/math.NT/recent` 公告日推进到 **Mon, 30 Nov 2026（74 条新条目，总计 247 条 / 5 天）**，`rss.arxiv.org/atom/math.NT` 111 条（11-30 07:54Z 更新）。API（`cat:math.NT`）最新提交 `2611.37951` @ `2026-11-27T18:59Z`（已全部进入 11-30 公告）。`abs:"goldbach" AND cat:math.NT` 最新仍是 **`2611.18825`（11-13）——11-13 之后仍无新 Goldbach 提交**；`sieve` 最新 `2611.36944`（11-27）、`linnik/siegel` 最新 `2610.31402v2`（10-26）、`kloosterman` 最新 `2611.37138`（11-27）、`carmichael` 最新 `2611.33446`（11-24）、`lcm/divisor` 最新 `2611.28981`（11-21）——**本轮 6 组定向检索全部 200 取得（无 429）**。11-30 公告里与本项目相邻的 5 条：**`2611.37453`《A Counterexample to Beurling's Conjecture》**（Pavlenkov：删去 2,3,5 并把一列素数换成其平方根，得 `N(x)=x+O((log x)^β)`，`β=log2/log(201/100)<1`，用 Gafni–Tao 短区间 PNT 例外集估计 ⇒ **Beurling 猜想为假**）、**`2611.36417`《Cramér's Conjecture and Beurling's Conjecture Are Incompatible》**（同作者：若素数间隙 `O(p_n^θ)`、`θ<1/2` 则 Beurling 猜想为假；反之 Beurling 成立 ⇒ `(p_{n+1}-p_n)/p_n^{1/2-ε}` 无界）、**`2611.37224`《Fixed-endpoint triple singular series along a dyadic family》**（Uğurdoğan：`h=3·2^k` 端点三元奇异级数和的对数主项 `𝔖({0,h})(h−log h)+O_ε((log h)^{8/9+ε})`——与我方 T1+T2 的奇异级数涨落分析直接相邻）、`2611.37138`（Wan：高阶 Kloosterman 和半单代数渐近，平方根误差）、`2611.35240`（素数间隙格梯形）。
* **Zenodo**（`created` ≥ `2026-11-30T05:00Z`）：Goldbach 相关新增 **13 条**，其中值得登记的：**`24676275`（16:25，Wang Jianzhao）《The (1+1.74602) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight》**——摘要实为「至少 `1.98805·H_N` 个素数 `p` 使 `N−p` 至多两个素因子；其中至少 `(3/5000)·H_N` 个满足 `N=p+rq`、`r=1` 或素数且 `r ≤ q^{0.74602}`」，即 **Chen 型显式常数 + 弱尺寸限制（`r ≤ q^{0.74602} ⇔ r ≤ N^{0.427}`，远弱于 Chen 自身的 `q₁ ≤ N^{0.2695}`）**，不是通常意义的 `1+a` 纪录，登记为"标题夸大、待核验"；`24679633`（17:56，Chur Chin《Multiplicative Stability of the Goldbach Confinement Operator》，即 Wave 11A 登记的 `24671262` 的新版本，仍属思辨）；**`24677873`（17:54，Maliki）《The parity barrier on the eight-level wheel…》**——用 Selberg 奇偶例子在 mod 30 轮上给出「波数据（wave data）无法区分 `1±λ` 权重」的数值确认（10⁷ 窗口、d ≤ 10⁴，RMS 0.99–1.03σ），是**独立的奇偶墙确认**；`24676993`/`24676952`/`24676904`（16:18–16:19，KenRui Lin 三连）、`24674735`（15:54，Muzzini）、`24678417`（17:08，Rathod）、`24667804`（10:06，Lluis Eriksson《Power-Law Pillai Sandwiches, Parity-Split Pólya–Vinogradov Envelopes…》）。⚠️ **Zixuan He 批量灌水仍在继续**（13:35–14:45 约 50 条无关论文），`q=prime` 检索 157 条中绝大多数为噪声——必须加 `created:[…]` + 类型过滤。
* **MathOverflow**（StackExchange API）：`q=goldbach` 最新仍是 **Q518247（11-27，0 回答，score −5）**；**Q501900 仍 0 回答**（307 浏览）；`q=sieve` 最新 Q518076（11-22）；`q=siegel zero` 最新 Q516950（11-17）；`q=linnik` 无新题。11-29 以来 100 条新题中无 Goldbach 相关（最接近的是 Q518319《Is ∫|ζ(1/2+it)|^{it}dt = o(1)?》，11-30 16:16）。
* **Tao 博客 / Polymath / Lean 生态**：博客最新仍是 **11-25《G.R.H. Polymath》**；`tag/parity-problem`、`tag/goldbach-conjecture` 无新条目；`polymath8b.wordpress.com` 仍被 WordPress 接管。**Lean Zulip 仍 401**（未取得）；GitHub `goldbach language:lean` 67 仓、`goldbach created:>2026-11-29` 6 仓。
* **外部激进声明四仓 L1/L3 审计（详见 `explorations/WAVE13A_PATROL12_AND_JOINT_T1T2.md`）**：
  - **`gfhdhytghd/goldbach-conjecture`**（18:00 前 20 次提交、76 个 Lean 包、1,660 文件 / 175,112 行 / 9,304 定理）：静态扫描 **0 `sorry` / 0 `axiom` / 0 `native_decide` / 0 `opaque`**（`partial` 仅 8 处 VerifyAxioms 辅助）。但**旗舰"无条件"结论在 Lean 里都是带解析前提的有限归约**：`AJ3.centered_goldbach` / `centered_power_windows` 以 `Sandwich`（素数质量的 CRT 桶分布 = Bombieri–Vinogradov 型输入）+ `ArcGrid.uniform`（次弧 Fourier 谱上界）+ `pairCap` 为前提；`effective_21_26_goldbach` 以逐二进块的 `ClassEvidence`（主/次弧分解与能量预算）为前提；`Grid.parameters_exact`（"θ ≥ 2773/5000"）只是 Nat 常数相除的有理恒等式。**L3 复算通过**：`tracks/wave14…/unconditional_sub56_lab.py --verify` 独立重放证书（指数 2773/5000、根电荷 `999050651742/10^12 < 1`，23.2 s），`tracks/wave15…/effective_sub56_lab.py --verify` 通过（纯指数算术，0.19 s）。仓内 `THEOREMS.md` 自述"**The package does not contain a Lean formalization of the published analytic estimates or a closed unconditional asymptotic Goldbach declaration**"——即 2773/5000 中心化 `1+1` 与有效 `E(Z) ≤ C·Z^{21/26}` 是**未评审的 AI 撰写解析证明**（Coordinator: Gemini 4 Carbon / gpt-6.2-astra），README 表格以"无条件推进结果"呈现属**隐藏前提式夸大**。`‖T_N^win‖ ≤ 761·𝔖(N)` 则是**真实无条件 Lean 定理**（`Window.Sieve.natural_scale` / `all_even_natural`，基于 Selberg 上界筛对 Goldbach 对数目的平凡上界）。
  - **`lluiseriksson/frontier-knowledge-hub`** Contribution #11（`log N ≥ 4600 → 1400`）：独立复算（自写 50 位 Decimal 脚本）确认其引理 1.1 的有限部分——`U₁/(log p·∏_{3≤q<p}(1−g(q)))` 在 `{7} ∪ [13, 50000]` 的 5,129 个素数上最小值 **1.000150（p = 19373）**、仅 p = 3,5,11 低于 0.9970、`{5,11}` 合计亏损 **0.1405 < 0.15**；其 `verify_global_chen_sharpenings.py` 0.8 s 复现（证书 SHA-256 不变）。但 Lean 稿自述"**Compile Pending**"，且 1400 的结论是 **Li–Shen 第 3 节链在同前提（Dirichlet GRH + 其引用素数计数界）下的重参数化**，只缩短计算机辅助区间 `[43, 4600] → [43, 1400]`，**不是新的 1+2 结果**。
  - **`wufangsihan-bit/goldbach-lean-work`**：16 条已接受 Cut 抽查 4/4 在上游 `goldbach-proofs` 存在（`Cut81d07671…` 确为 404，与 README 一致）；`dev/LinnikTwelveWeightedLowerDev.lean`（1,391 行）**HEAD 已无 `sorry`**（README 仍写"保留一个 sorry"，文档滞后），终点是条件归约 `LinnikTwelveWeightedLowerGrh_of_density`；README 自述"不能替代主弧计算本身"，属诚实骨架。上游 `lean/Conjectures/Goldbach/LinnikTwelveWeightedLowerGrh.lean` 已达 **31,402 行 / 2,083,161 字节、0 禁用构造**（由 Cuts.Task* 装配）。
  - **`kangheng-trulyform/goldbach-ultrashort`**：1,386 行 Lean、0 `sorry`/`axiom`，`tools/verify.log` 记录三条主定理 `exit=0` 且仅标准三公理。**正面线索**：冻结命题 `L-goldbach-dyn-ultrashort-restricted-hit` ⇒ Oppermann 型素数间隙 `≤ (1+o(1))√x`（RH 下也未知）——干净的**硬度归约**，可直接用作 1+1 方向的"不可达性"参照。
* **GitHub 生态（13:00–18:00 CST 新动向）**：新仓 `nondev10/goldbach-bot`（18:05，「verified to 10^11 + 直接测量圆法劣弧」）、`eollz/goldbach-task-3044`（16:41）、`woshishabi-dashabi/polynomial-eighth-moment-research`（16:43）、`tokg-venv/goldbach-liu-structural`（17:57，Li–Liu 残差算子结构结果）、`alingse/goldbach-subproblems`（18:02）、`UyNewNas/goldbach-formalization`（17:14）、`NOELOO6/lean-conjecture-proofs`（18:03）；`gfhdhytghd/goldbach-conjecture` 17:52 仍在推（Wave 21）；`goldbach-frontier` 仍 `c4d6a49c`（09:21）。

## 定时一小查 · 2026-11-30 18:00（北京时间 · 仅 4 个重点链接 · Wave 13A 快照）

> 核查方式：GitHub REST API（`commits?since=2026-11-30T09:20Z` / `branches` / `pulls?sort=updated`）+ 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。

1. **`CGandGameEngineLearner/goldbach-proofs` —— 17:20 之后 1 笔新合并 + 8 个新 PR**：`3580c405`（17:51:05，lifesize1，《Add the Ramanujan expansion of the major arcs》）。新开放 PR：**`#6859`**（18:02:03，近平方素数任务拆分 #4）、**`#6858`**（17:50:50，`[goldbach/explicit-sieve-analytic-inputs] Prove L-goldbach-cut-5970c127…`）、**`#6854`**（17:45:28，Three one-line theta task proofs）、**`#6855`**（17:45:49，《Fix local rejection of GRH imports accepted by the verifier》——直接回应 Wave 12B 的 `#6841` 信任边界问题）、**`#6857`**（17:49:13，psi interval difference bridge）、**`#6852`**（17:42:55，Mertens 中段上界反例与 Chebyshev ψ 下侧误差界）、**`#6850`**（17:37:31，von Mangoldt→ψ 桥）、**`#6853`**（17:43:08，孪生素数任务拆分 #4）；`#6718`（point_adjustments）18:04:59 合入。**`#6841` 仍 open 且 17:09 后无更新；`#6795`（RFC1 第四批有限范围：1+14 / 1+58 / 1+229）仍 open 且 13:54 后无更新**。
2. **`Visio-Vanitas/buchstab-switching` —— `feat/twin-chen` 继续推进 + 新 PR `#23`**：`main` 仍 `fd72934e`（17:19:13）。`feat/twin-chen` 由 `446f6ce7` 推进到 **`00035558`（17:51:28）**：`41e9cda4`（17:35，twin-ourproof：GRH 下孪生 Chen `log x ≥ 4600` 的 Lean 证明，改编自 Our-Proof 第 3 节）、`7d21b145`（17:29，GRH 射线证书）、`b40d3cb7`/`8834af51`（17:46–17:49，float-interval 射线证书与 `paper/twin` 草稿）、`00035558`（**"state results under GRH; unconditional entry point not reproduced"**）。**新 PR `#23`**（17:54:08，open）：`k2: strengthen the 1+2 statement to 1 < m`（`fix/k2-statement-m-gt-1@eda75c55`）。`#17`、`#18`、`#21`、`#22` 仍 open 且无更新。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，11-29 02:20:59，连续第九轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**：HTTP 200，71,071 字节（17:20 快照为 75,641 字节，差异仅来自内联脚本/样式）；剥离 script/style 后的文本与 Wave 11A 14:00 快照 **121 行逐行相同（0 diff）**，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`。

- 已借本轮完成 `T1+T2` 联合涨落低模（`p ≤ 31`）分解与对抗性多素因子边界实测（脚本 `explorations/scripts/wave13a_joint_lowmode.py`），并**修正 `tools/hlc_z_conjugacy_lab.py` 的 `sing_series` 因子分解 bug**（见 `DEAD_ENDS_AND_EXPLORATIONS.md` 新节）。


## 定时一小查 · 2026-11-30 20:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 22）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（Wave 13A `kb_fa0f650f53` 与 Wave 13B `kb_8bc88219df` 已验收蒸馏入库）。

1. **`Visio-Vanitas/buchstab-switching` —— 有实质更新（`1+1` 支线并入 PR #25 与 #26）**
   - `main` 仍 `9ec62da6`（18:57:34 CST），但 `feat/one-plus-one-v436` 推进至 `9142330d`，合并了两笔针对 `1+1` 的 PR：
     - **PR `#25`**（merged `19:47:32 CST`，分支 `fix/1p1-directed-transcendentals@ce5af0f3`，修 issue `#15`）：针对 Python `Decimal.ln/exp/sqrt` 无视上下文舍入而永远最近舍入的问题，引入 `_outward(op, a)` 为 `certify_exceptional_short.py` 与 `certify_linnik_r.py` 的超越函数调用提供真正定向外舍入；
     - **PR `#26`**（merged `19:50:01 CST`，分支 `feat/1p1-bridge-sharpness@4dd83e95`，修 issue `#16`）：新增 `1+1/OnePlusOne/Linnik/BridgeSharpness.lean`，在 Lean 4.36.0 下证明 `binary_goldbach_bridge_of_K` 的天花板 `linnikBridgeOf K` 对该方法严格不可再向下外推（包含 `K = 12` 与 `K = 18` 推论）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 工程调优合并 + 批量新 Cut PR**
   - `main` HEAD 由 `58d2255e` 推进至 **`a6d87975`**（19:54:11 CST）：合并 `#6892`（19:29:34，判题机最长编译时限放宽至 1 小时）与 `#6894`（19:54:11，GitHub 临时 diff 计数异常容错）；
   - `20:08` 集中新增 6 个开放 Cut PR（**`#6896`–`#6901`**，提交者 `SaladDay`），归属 `[goldbach/exceptional-set-four-sevenths]`（`#6897`/`#6898`/`#6901`）与 `[goldbach/explicit-sieve-analytic-inputs]`（`#6896`/`#6899`/`#6900`）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第十一轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `f8fc97f4...`，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`）。


## 定时一小查 · 2026-11-30 21:20（北京时间 · 仅 4 个重点链接 · cron task-40 iter 23）

> 核查方式：GitHub REST API（`commits`/`branches`/`releases`/`pulls`）+ `urllib` 页面抓取；**未触碰** `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work`。导演席位已同步（Wave 14A `job_90f4eaee` 已验收蒸馏 `kb_…`；Wave 14B `job_a449d16a` 仍在 `RUNNING`）。

1. **`Visio-Vanitas/buchstab-switching` —— 有重要 PR 更新（PR #27：无条件有限 `1+3` 至 `2.59×10^{19}` + 纯 GRH 全偶数 `1+3`）**
   - `main` 仍 `9ec62da6`（18:57:34 CST）；`feat/twin-chen` 微调至 `cf60f422`（README 数学排版修复）；
   - **新开 PR `#27`**（open，`SomeoneKong`，21:16:59 CST，继 `#18` `1+4` 之后推进至 `1+3`）：提供无条件有限证书覆盖 `4 ≤ N ≤ 25,910,617,308,802,087,430`（约 `2.59 × 10^{19}`，`m ≥ 2`、`Ω m ≤ 3`），并与仓库 `chen_above_4e18_pure_grh` 衔接给出**无需 `SmallEvenPremise` 的全偶数纯 GRH `1+3`**（`all_even_one_plus_three_pure_grh`）。
2. **`CGandGameEngineLearner/goldbach-proofs` —— 开放工具/引理 PR 新增（`main` 未变）**
   - `main` 仍 **`a6d87975`**（19:54:11 CST）；`#6900`、`#6901` 已关闭未合入；
   - 新增 3 个开放工具/定理 PR：**`#6924`**（`minjie703-lab`，21:18:27，`CenteredBVSubHalf`：中心化最坏剩余类 BV）、**`#6919`**（`Mtrya`，21:07:31，`ZeroReciprocalSum`：零点高度倒数和界）、**`#6916`**（`gkd2323c`，21:05:28，`one-sided correction at prime-number-theorem precision`）。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` —— 无变化**（`main@d5de7d82`，连续第十二轮无变化）。
4. **`https://our-proof.com/goldbach` —— 无内容变化**（HTTP 200，75,641 字节，sha256 `06977d45...`，评估时间与进度仍为 `2026年11月24日 22:51` / `35%`）。
