# 资料快照：Our Proof / Global 1+2（https://our-proof.com/goldbach）

> 抓取时间：2026-11-29（北京时间）· 抓取者：job_hub_collect_index_att_1
> 原始抓取件保存在本目录 `probe_*`、`arxiv_*`、`gh_repo_meta_*`、`opo_*` 前缀文件中。

---

## 0. 抓取方式与可达性（重要）

| URL | curl 直连 | WebFetch | 说明 |
|---|---|---|---|
| `https://our-proof.com/goldbach` | **HTTP 403**（5033 B 挑战页） | ✅ 成功 | 站点有反爬/CDN 校验，`curl` 裸 UA 被拒；需带浏览器 UA 或走 WebFetch |
| `https://our-proof.com/goldbach/about` | HTTP 403 | ✅ 成功 | 同上 |
| `https://our-proof.com/goldbach?lang=en` | HTTP 403 | — | 同上 |
| `https://our-proof.com/robots.txt` | HTTP 403 | — | 同上 |
| `https://our-proof.com/sitemap.xml` | HTTP 403 | — | 同上 |
| `https://zenodo.org/api/records/24603388` | ✅ HTTP 200 | — | Zenodo 开放 API 可直连 |
| `https://api.github.com/repos/Our-Proof/...` | ✅ HTTP 200 | — | GitHub API 可直连 |
| `https://api.github.com/orgs/Our-Proof/repos` | HTTP 404 | — | **`Our-Proof` 不是 GitHub Organization**，是用户账号或仓库路径前缀 |

**页面性质提示**：`our-proof.com/goldbach` 是一个 **JS 驱动的动态站点**，静态抓取只能拿到骨架。
「最新解题记录」「数学地图」「排行榜」「可领题目」等区块在静态 HTML 中为空（显示 `—` / "正在载入"），
需要调用其前端 API 才能取到。**本快照未取得该站 API 端点**，属于已知缺口（见 §7）。

---

## 1. 项目身份（Project Identity）

| 项 | 内容 | 来源 |
|---|---|---|
| 项目名 | **Our Proof**（"GOLDBACH PROJECT"） | our-proof.com/goldbach |
| 发起方 | **X-Region** | 仓库 README |
| 联合主导 | **Zihao Shen**（沈子豪，University of Oxford）、**Nero Ziyu Li**（李子宇，Imperial College London） | 仓库 README + Zenodo 元数据 |
| 关于页自述 | "我们是来自牛津大学/帝国理工的数学博士，因为失业了很闲（bushi），所以发起了这个项目。" / 使命："我们希望人人都可以成为数学家。" | /goldbach/about |
| 联系 | `contact@xregion.ai` | /goldbach/about + README |
| 公众号 | 微信搜索 **未知领域的研究笔记** | README |
| 署名政策 | 每周产出以 GitHub 发布并按站点昵称记贡献榜；里程碑成果"以 Our Proof 的名义署名并发布到 arXiv"，致谢列出贡献者 | /goldbach |
| 参与方式 | 填邮箱 → 选一道「1级 Lean 形式化题」→ 把指令粘给 Agent（Codex / Claude Code / DeepSeek Harness / WorkBuddy）→ Agent 自行提交 | /goldbach |
| 参与规则 | 同一邮箱最多同时领 10 题；领题后 15 分钟倒计时；通过后可抽奖 | /goldbach |

---

## 2. 核心成果（Claimed Results）

### 2.1 论文（已上 Zenodo）

| 字段 | 值 |
|---|---|
| 标题 | **The global 1+2 Goldbach conjecture** |
| Zenodo DOI | `10.5281/zenodo.24603388`（concept DOI `10.5281/zenodo.24603387`） |
| 发布日期 | **2026-11-27** |
| 类型 | **Preprint（预印本，未经同行评审）** |
| 许可 | CC-BY-4.0 |
| 作者 | Our Proof Project；Li, Nero Ziyu（Imperial College London）；Shen, Zihao（University of Oxford） |
| 关键词 | Chen's theorem；Goldbach problem；generalized Riemann hypothesis；MSC 2020: 11P32 |
| 文件 | `Global_1_2.pdf`（657,268 B，md5 `2cca8724d7f55e17f879b41cdde3617b`） |
| 统计（抓取时） | 下载 24（独立 23）· 浏览 155（独立 138） |
| 代码仓库 | https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture |

摘要原文：
> In 1966, Chen established that every sufficiently large even integer is a prime plus an integer with at most two prime factors; we prove that this is true for every even integer N ≥ 4.

### 2.2 两项结论（README「Research update, 26 November 2026」，均在 **Dirichlet GRH** 前提下）

**Global 1+3** — 每个偶数 $N\ge 4$ 可写为 $N=p+m$，$p$ 素数，$m\ge 2$ 按重数计至多 3 个素因子。
- 光滑加权筛 + 数值证书覆盖 $42.83\le \log N\le 12{,}000$ 的 **166 个闭区间**；
- 显式解析界覆盖其余半直线。

**Global 1+2** — 同一假设下，每个偶数 $N\ge 4$ 可写为 $N=p+m$，$m$ 为素数或两个不同素数之积。
- 关键技术：**按本原特征合并带符号筛系数**（signed sieve coefficients attached to the same primitive character）+ **陈氏转换筛中的互补光滑权**（complementary smoothing in Chen's switched sieve），用于压低余项；
- 数值证书覆盖 $42.83\le\log N\le 4{,}600$ 的 **2,020 个闭区间**；
- 显式线性筛覆盖 $\log N\ge 4{,}600$。

**下界衔接**：两份证明在低端都接上已发表的二元哥德巴赫验算 $N\le 4\times10^{18}$
（Oliveira e Silva–Herzog–Pardi，https://sweet.ua.pt/tos/bib/4.12.html）。

### 2.3 Lean 形式化（第 2、3 节）

- 覆盖：偶数 $N$ 在 $42.83\le\log N\le 43$ 的加权下界及表示存在性推论（第 2 节）；
  $\log N\ge 4600$ 的表示数下界 $C(N)>0.0059\,U_N N/(\log N)^2$ 及存在性推论（第 3 节）。
- **主定理显式接受 RH 与本原 Dirichlet 临界线条件作为假设**；另有入口接入论文所引的固定版本 Lean 证明。
- 核验记录：**376 个项目模块内核重放**、**2,064 条定理公理审计**。
- 工具链：`leanprover/lean4:v4.35.0`（注意：比 goldbach-proofs / buchstab-switching 的 v4.36.0 低一个版本）。
- 源码 416 个文件位于 `section-2-3-lean/`。

---

## 3. 仓库结构（本地克隆：D:/hajimi/research_hub/repos/The-global-1-plus-2-Goldbach-conjecture）

```
Global_1_2.pdf          657 KB   论文正文
README.md               6.4 KB   中英双语项目说明
review/                 212 文件  内部复核材料（replay/ 105 条日志 + 三席报告 + 收据核对）
section-2-3-lean/       416 文件  第 2、3 节 Lean 形式化（ChenSections/ 为主）
section-4/              121 文件  第 4 节筛法 + analytic-bounds.tex/pdf + runs/001–104 日志 + verify.py
```

Git：`main` 分支，HEAD `d5de7d8 Update README.md`，--depth 50 浅克隆。
仓库元数据（GitHub API）：2026-11-27 创建 · 8 stars · 1 fork · 1 open issue · 语言 Lean · **未声明许可证** · 最后推送 2026-11-28。

---

## 4. 内部复核结论（review/REVIEW.md，负责人 Claude Opus 5.5，2026-11-27）

**结论：在 Dirichlet-GRH（含 ζ）及所引已发表结果成立的前提下，定理成立；三方复核未发现致命错误或需修补的错误。**

| 复核方 | 范围 | 结果 |
|---|---|---|
| 负责人 | 尾部 $\log N\ge 4600$；有限段主要不等式；外部引用对照原文；最终代码全量重跑 2,020 格 | 未发现错误；最小余量 **1.19×10⁻⁵** |
| V3（逻辑红队） | 有限段附录 fin:1–18 逐条从定义重推 | 致命 0 · 需修补 0 · 表述级 7 |
| V4（实现审计） | 首格代码与论文逐项对照；独立重写普通筛一侧；小规模暴力检验 | 无影响结论的不一致；3 处论证缺口，数值上无影响 |
| V5（独立重算） | 不看作者代码，只按论文重写对数平均权流程 | [189, 4600] 共 354 格全部为正，最小 0.0042 |

### 4.1 独立重算覆盖率（**重要缺口**）

| $\log N$ 区间 | 格数 | 独立重算 | 结果 |
|---|---:|---|---|
| [189, 4600] | 354 | 全部分量（V5） | 全正，最小 0.0042（在 [228,230]）；每项取两边较差者仍全正，最小 2.7×10⁻⁴ |
| [106, 189] | 370 | 仅 5 个最薄格的普通筛侧与主项 | 余项未复现；V5 余项更粗，在 [133.125,133.25] 得负值，**不构成反例** |
| [42.83, 106] | 1,296 | 仅首格的普通筛侧（V4） | 逐位吻合；**其余未做，包括全局最薄的 [59.3125, 59.375]** |

### 4.2 复核明确点名的未覆盖项

1. **转换项余项（switched-term remainder）的代码没有独立重写**。首格中该项 ≤ 0.0103，首格最终余量 0.0056。
   数学已由 V3 逐式重推、输入常数已由 V4 核对、全量重跑通过，但"代码确实实现了这些公式"只做了抽查。
2. 有限段约 150 KB 实现代码（`spectral.py`、`ordinary.py`、`folded.py`、`conductor.py`、`ordinary_inclusion.py`）只抽读，未逐行验证。
3. 外部定理（GM、LN、BJS、BS、JS、MV、哥德巴赫验算）按已发表结果引用，未重证。
4. V5 用 float64 + 1e-9 外向放大，**不是有向区间算术**；余量在 10⁻⁴ 以上时足以作独立核对，但不能替代证书。

### 4.3 关键新步骤（首格决定性步骤）

引理 (30) 与原特征计数 $\varphi^*(u)=\prod(p-2)$：$B^{\text{quad}}\le \frac{50}{193}\log D-\frac1{16}+\frac35\delta$。
独立数值：常数（ψ 上界版）$-0.0693\le -0.0625$，极点系数 $0.5756<\frac35$。
这一步把首格普通筛上界项从 0.844 降到 0.804，预算从 0.149 升到 0.189。
首格台账：$0.188893433-0.173043844-0.010285678-0.000000001=0.005563910$。

### 4.4 论文依赖的外部文献（复核已对照原文）

| 引用 | arXiv | 用途 |
|---|---|---|
| GM | 1709.07609v3 | (2.4)、(3.11)、(4.3)、Lemma 3.10 |
| LN | 2312.05628v4 | Thm 1.2(3)、Cor 1.3 |
| BJS | 2207.09452v6 | Thm 6、Prop 13、Lemma 11、Lemma 16、Table 1（线性筛常数 C₁=106、C₂=108 @ ε⁻¹=10000） |
| BS | 2211.08844v1 | Lemma 3 (q_G)、Lemma 5 (Σμ²/φ ≤ 1.1 log x)、Lemma 31 型双线性估计 |
| JS | 2208.01229v3 | Lemma 3.2（2.964×10⁻⁶、6.836×10⁻⁶）及 GRH 下 K=31 |
| OHP | — | 二元哥德巴赫验算至 4×10¹⁸；log(4×10¹⁸) ∈ [42.832826035012, 42.832826035013] |

---

## 5. our-proof.com/goldbach 站点内容（WebFetch 结果）

### 5.1 里程碑估值表（**"Codex 里程碑估值 · 评估于 2026年11月24日 22:51（北京时间）"**）

> ⚠️ 页面自述这是**估值（estimate）而非实测结果**，表头数字 35% 是进度估计。

| 里程碑 | 权重 | 状态 | 链接 |
|---|---:|---|---|
| 4×10¹⁸ 有限验证 | 3% | 有限验证 | sweet.ua.pt |
| 三元哥德巴赫 | 5% | 已证明 | arXiv 1312.7748 |
| 陈氏 1+2 | 13% | 已证明 | doi.org/10.1017/S0004972721001301 |
| 例外集合上界 | 23% | 已有定量界 | arXiv 1804.09084 |
| 黎曼猜想与 GRH | 35% | **已形式化验证** | math.mit.edu/~drew/grh/ |
| 充分大偶数的 1+1 | 95% | **待证明** | — |
| 全范围二元 1+1 | 100% | **全范围目标** | — |

### 5.2 站点上出现过的全部绝对 URL

- https://sweet.ua.pt/tos/bib/4.12.html （4×10¹⁸ 验算）
- https://arxiv.org/abs/1312.7748 （Helfgott 三元哥德巴赫）
- https://doi.org/10.1017/S0004972721001301 （陈氏定理）
- https://arxiv.org/abs/1804.09084 （例外集合上界）
- https://math.mit.edu/~drew/grh/ （RH/GRH 形式化验证）

相对路径：`/goldbach`、`/goldbach#guide`、`/goldbach#ledger`、`/goldbach/about`、`/goldbach/submissions`、`?lang=en`、`/goldbach#account`、`#main`

### 5.3 站点未提供的信息（**与仓库 README 不一致之处，需注意**）

站点页面**没有** Global 1+2 / 1+3 的任何结论、定理陈述、假设、作者姓名、单位、
Zenodo/PDF 链接、GitHub 仓库 URL 或验证细节——站点上"已证明"的 1+2 指的是**陈氏定理**（充分大偶数），
不是该项目的 Global 1+2。站点与仓库描述的是**同一项目的两个面**：站点是众包任务平台，仓库是论文与证书。

---

## 6. 与另两个相关项目的区分（**索引关键**）

三个项目常被混为一谈，实为**三条独立战线**：

| 项目 | 站点 | 仓库 | 主导 | 路线 | 状态 |
|---|---|---|---|---|---|
| **Our Proof（X-Region）** | our-proof.com/goldbach | Our-Proof/The-global-1-plus-2-Goldbach-conjecture | Shen (Oxford) / Li (Imperial) | 显式证书 + 全范围 1+2 / 1+3（GRH） | 预印本 2026-11-27；内部三方复核通过 |
| **哥德巴赫研究台 / goldbach-proofs** | goldbach.tech · movan.tech | CGandGameEngineLearner/goldbach-proofs | @lifesize，知乎科学联合推动 | **Agent 舰队众包领引理 + Lean 核验**，直指 1+1 | 535 命题 / 371 通过 / **164 待证** |
| **buchstab-switching** | — | Visio-Vanitas/buchstab-switching | Visio-Vanitas（本地 fork: CappuChira） | Buchstab–Richert 加权筛转换，p+P_K | k3 已证全范围 1+3（GRH+4 前提）；**`1+1/` 分支为 1+1 方向** |

三者共用同一个外部支点：**`lsernau/grh-lean` @ `72fead102f663d5c7a407964a13dc0cf9d977207`**
（`DirichletLNonvanishingRightOfHalf`），以及同一个数值基座：**4×10¹⁸ 二元哥德巴赫验算**。

---

## 7. 本快照的已知缺口（下次巡检补齐）

1. **our-proof.com 前端 API 未取得**：`/goldbach/submissions`、"最新解题记录"、"数学地图"、"排行榜"、
   "可领题目"数据均未取到。需在浏览器环境（Playwright/Tabbit）执行 JS 后抓取，或找到其 XHR 端点。
2. ~~**Global_1_2.pdf 正文未提取**~~ —— ✅ **本轮已补齐**，见下方 §8（`uv run --with pypdf`，28 页，75,284 字符）。
3. **Zenodo 24603388 仅 v1**：未检查是否有更新版本或 concept DOI 下的其他版本。
4. **未验证 Lean 形式化是否可构建**：`section-2-3-lean` 工具链为 v4.35.0，本机 elan 已装但未执行 `lake build`
   （需 `lake exe cache get` 拉 Mathlib 缓存，属重任务，本轮未做）。
5. **众包站点的"可领题目"与本项目的关系未核实**：our-proof.com 与 goldbach.tech 是两套独立的领题/核验体系，
   需确认是否存在共享后端。

---

## 8. ✅ 论文正文提取结果（本轮补齐）

> 提取方式：`uv run --with pypdf python -I scripts/extract_pdf.py`
> 产出：`sources/Global_1_2_extracted.txt`（**28 页，75,284 字符**）
> ⚠️ 文本层提取，公式排版有损失；**关键陈述与参考文献表完整可读**。

### 8.1 论文结构与主定理

| 节 | 范围 | 内容 |
|---|---|---|
| §1 Introduction | — | 历史回顾（Goldbach–Euler 1742 通信原文德文）、Brun 9+9、Rényi 1948、Chen 1966/1973 |
| **§2 The lower range** | $42.83\le\log N\le 43$ | 加权筛；**当不同筛模给同一本原特征和时，先合并系数再取绝对值**（异号抵消）；对 $N-p=qrs$ 的三项乘积**把筛转换到 $N-qrs$ 并用 Mellin 反演分离 $q,r,s$ 之和** |
| **§3 The upper range** | $\log N\ge 4600$ | 筛截断取 $N$ 的固定幂；归一化后主项为常数，被减项随 $\log N$ 增大而递减；$\log N=4600$ 时主项已超过被减项之和 |
| **§4 Computer-assisted sieve** | $43\le\log N\le 4600$ | 分成 **2,019 个闭区间**，每区间固定素数截断并从上方界住存活三元组的权 |

**主定理（Theorem 4 / Theorem 4.2）**

> **Theorem 4.2.** For every even integer $N\ge 4$, there is a prime $p$ such that
> either $N=p+q$ for a prime $q$, or $N=p+qr$ for primes $q<r$.

⚠️ **注意措辞**：结论中的两个素因子是**互异的**（$q<r$），不是"至多两个素因子（计重数）"。
摘要与 README 的表述（"a prime or a product of two distinct primes"）与此一致。

**证明拼合**：
- Proposition 2.1 → $42.83\le\log N\le 43$
- Proposition 4.1 → $43\le\log N\le 4600$
- Proposition 3.1 → $\log N\ge 4600$
- 三者并集为 $[42.83,\infty)$；又 $\log(4\times10^{18})=42.832826\ldots>42.83$，
  与 OHP 的 $[4,4\times10^{18}]$ **重叠**，故覆盖全部偶数 $N\ge4$。

**关键常数**：
- $C(N)>0.0059\,U_NN/(\log N)^2$（Proposition 3.1）
- $U_N>0.74$；$U_N\ge 2e^{-\gamma}C_\infty>2(0.66234)(1-0.00462)/1.78108>0.74$
- 尾部净值：$\Theta>11.2273-9.0704-2.1090-0.00583-0.000007-0.0000003=0.0420627>0.0059$
- $E_{AP}(L)=0.2925\times0.74\sqrt L$ (3.7)

### 8.2 ⭐ §4 的区间表（**复核报告的数值源头**）

| $\log N$ 范围 | 闭区间数 | 最小下界 |
|---|---:|---:|
| $[43, 106]$ | **1,295** | **0.000011896**（= 1.19×10⁻⁵） |
| $[106, 4600]$ | **724** | **0.000295718** |
| 合计 | **2,019** | — |

（再加 §2 的首格 $[42.83,43]$ 即 README 所说 **2,020 格**。）
首个区间从 43 开始，每个右端点等于下一个左端点，最后一个止于 4600 —— **无缺口、无重叠**。

> ✅ **与 `review/REVIEW.md` 完全吻合**：复核报告称"最薄的格子是 [59.3125, 59.375]，余量 1.19×10⁻⁵"，
> 正落在 $[43,106]$ 段，对应本表的 0.000011896。

### 8.3 ⭐ 参考文献表（**19 条，全部识别**）

| # | 文献 | 与本项目的关系 |
|---|---|---|
| [1] | Goldbach–Euler 1742 通信（Birkhäuser 2015 校勘版，letters 51–52） | 历史 |
| [2] | **Brun**, *Videnskapsselskapets Skrifter* 1920 no.3 | 9+9 |
| [3] | **Rényi**, *Izv. Akad. Nauk SSSR* 12 (1948) 57–78 | 素数 + 殆素数 |
| [4][5] | **Chen** 1966（中文预告）/ 1973（*Sci. Sinica* 16, 157–176） | 1+2 |
| **[6]** | **J. Li & J. Liu, "Theorem (1+1.9) on the Goldbach conjecture," arXiv:2606.05224, 2026** | ⭐ **Our-Proof 直接引用了 (1+1.9)**：$N-p$ 合数时其素因子 $r\le q$ 可取 $r\le q^{0.9}$ |
| **[7]** | **Bordignon–Johnston–Starichkova**, *Int. J. Number Theory* 21 (2025) 2497–2572 | **= BJS**，$\exp\exp 32.7$ |
| **[8]** | **Bordignon–Starichkova**, *Ramanujan J.* 64 (2024) 1213–1242 | **= BS**，GRH 下 $\exp\exp 14$；§3 用其 arXiv:2211.08844v1 的 Lemma 3 与 5 |
| [9] | Cully-Hugill–Dudek, arXiv:1902.05065v2 | 短区间 PNT |
| [10] | Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, Ch.9 | 教材 |
| **[11]** | **S. Hubbard, "A lower explicit threshold for Chen's theorem under GRH," Hexagon:2610.00560v4, 2026** | ⭐ **把 GRH 下阈值从 $\exp\exp 14$ 降到 $\exp\exp 13.375$** |
| **[12]** | **Johnston–Starichkova**, *Acta Math. Hungar.* 177 (2025) 163–192（arXiv:2208.01229v3） | **= JS** |
| [13] | Johnston, *Bull. Aust. Math. Soc.* 113 (2026) 372–374 | 筛论新结果 |
| **[14]** | **W. Aquila, "Every even integer greater than 2 is a prime plus a product of at most 18 primes," Hexagon:2611.00415v1, 2026** | ⚠️ **直接竞争者**：无条件 18 个素因子、**GRH 下 9 个** —— 与 Global 1+2 同属"全范围 1+k"赛道 |
| **[15]** | **L. Alpöge, "Lean proof of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet L-functions," 20 November 2026. Author's announcement. Theorem statements and independent verification by A. Sutherland.** | ⭐⭐ **论文的 GRH 前提直接来自 Alpöge 的 Lean 证明**；正文两处用它作 Dirichlet 零点定位定理的来源 |
| [16] | **Lee–Nosal**, arXiv:2312.05628v4, 2025 | **= LN**；§3 用其 Corollary 1.3 |
| [17] | Montgomery–Vaughan, "The large sieve," *Mathematika* 20 (1973) 119–134 | 大筛 |
| [18] | **Oliveira e Silva–Herzog–Pardi**, *Math. Comp.* 83 (2014) 2033–2060 | **4×10¹⁸ 验算** |
| [19] | **Schoenfeld**, *Math. Comp.* 30 (1976) 337–360 | θ/ψ 显式界 |

> ⚠️ **`review/REVIEW.md` 提到的 "GM (1709.07609v3)" 在论文参考文献表中未出现** ——
> 论文引用的是 Lee–Nosal（LN）。复核报告的外部引用清单与论文参考文献表**存在一处不一致**，
> 建议下轮向作者确认（可能是复核时读了不同版本，或 GM 通过其他文献间接引用）。

### 8.4 ⭐ 生成式 AI 使用声明（原文，**本库必须记录**）

> **Use of generative AI**
> Anthropic **Claude Code (Fable 5.2)** assisted with exploratory sieve work and large amount of
> computations. OpenAI **Codex (ChatGPT 6.2 Astra)** assisted with deriving and checking the proof,
> implementing and testing the numerical certificates (especially Section 4), preparing the manuscript
> and Lean formalisation.

> ⚠️ **这是一份由 AI 深度参与撰写与形式化的数学预印本。**
> 本库的证据等级标记保持 🟡（预印本 + 内部三方复核），**不因 AI 参与而升级或降级**，
> 但任何引用都应同时说明这一点。

### 8.5 结论性表述（原文）

> 60 years after Chen's theorem, together with AI and Dirichlet GRH, we count ourselves
> fortunate to close the global 1 + 2 problem, and thus we together enter the era in which
> the only remaining is 1 + 1.

### 8.6 作者联系方式（论文脚注，与站点不同）

| 位置 | 邮箱 |
|---|---|
| 项目 | `shenzihao@xregion.ai` |
| Nero Ziyu Li | `ziyu.li2@unswalumni.com`、`liziyu@xregion.ai` |
| Zihao Shen | `zihao.shen@bnc.ox.ac.uk` |
| 站点 /goldbach/about | `contact@xregion.ai` |

> 论文注明 **"Both authors contributed equally"**。
