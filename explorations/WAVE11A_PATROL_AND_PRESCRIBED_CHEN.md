# Wave 11A：14:00 全网广度深潜巡检（第 11 轮）× `ChenPrescribedProgressions` / `Refutedc1688472446b3e54b1bbea3` / `9ed9c82` a-和 Ramanujan 工具 L1+L3 审计

> 作业 `job_f56d127c_att_1`（MiniMax-M78 max）· 2026-11-30 14:00–15:10 CST
> 契约 `research_hub/contracts/wave11a.md`（rev 2）· 死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §26 · 巡检记录 `NEWS_WATCH.md`
> **全程只读**：三大受保护仓 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work` **一字节未动**（未 `fetch`、未 `checkout`、未 `reset`）。审计用临时克隆 `C:/temp/w11a_gp`（`goldbach-proofs`，`--depth=80 -c core.longpaths=true -c core.autocrlf=false`，339 MB，结单后清理）。
> **本轮未跑任何 `lean` 命令**（无 L2 构建），全部结论是 **L1（命题保真）+ L3（源码闭包 / 禁用构造 / 依赖追链）** 级别；L2 一律标注「未做」。
> 巡检原始落盘：`workspaces/job_f56d127c/job_f56d127c_att_1/work/net/`（两轮共 80 个 HTTP 抓取，日志 `_fetch_log.txt` / `_fetch_log2.txt`）；机器可读摘要 `work/audit/patrol_digest.md`、`patrol_digest2.md`；审计 JSON `work/audit/closure_*.json`；数值复核 `work/audit/primorial_tail_check.txt`。

---

## 0. TL;DR（十二条）

1. **`ChenPrescribedProgressions`（`31688da`，13:54:58 CST）是一个真命题级别的成果，但和前两天的 `ChenSquareTargets` / `ChenSparseCubicTargets` 一样，形式上零假设、实质上条件于「无 Siegel 零点」**：命题是「**指定等差数列上的陈氏定理**」——对每个 `k`，存在 `δ ∈ (0,1)`，使对一切 `X ≥ T`、一切 `(d,6)=1`、`d ≤ (log X)^k`、一切 `a,b < d`（`a(a+2)b(b+2)` 与 `d` 互素），`[X,2X]` 中 `n ≡ 4 (6)`、`n ≡ a+b (d)` 且**不能**写成 `p + q`（`p ≡ a`、`q ≡ b (d)`，`p,q` 为陈素数）的 `n` 的个数 `≤ (X/d)^{1−δ}`。闭包 **11 模块 / 178,616 行**（扫描口径 178,013），**0 禁用构造**；`dep_trace` 给出 **11 跳真实链**到 `Taskbce67…:17873` 的 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（文件 sha256 `bdc406db680a0d18…`，与 Wave 7A/8A/9A/10A 审计的同一份）。实际指数 `δ = κ/2 ≤ 1/8`。
2. **该闭包与 `ChenSparseCubicTargets` 的闭包是同一组 10 个上游模块**（`Taskbce67`、`FrontierSkirtPolylogModuli`、`RoughFifthMass`、`Taske724…`、`B13BilateralVaughanReduction`、`FrontierNoSiegelZero`、`UnconditionalMinorFiveSixths`、`FareyInitialSieveLower`、`Task7f8e…`、`Task154279…`），只是把目标文件从 1,180 行的三次版换成 1,970 行的「指定数列」版——**没有任何新的解析输入**；新增内容全部是**剩余类掩码（residue-class masking）**的组合/傅里叶机械。
3. **可复用工具（全部无条件、纯组合/傅里叶）**：`affine_card` / `affine_admissible` / `affine_density`（等差数列上的筛密度 `∏_{p ≤ y, p∤d}(1 − localMass R p)`）、`fourier_mask`（`FourierBound` 对 `n ≡ r (d)` 掩码的传递）、`primeSum_mul_eq_conv` + `l2_conv_bound`（**由指数和逐点上界 `M` 得卷积平方和 `Σ_T (u∗g)(T)² ≤ M²·Σ g²`** 的 L² Parseval）、`lower_sieve_pair_asym`（掩码后的非对称下筛逐点不等式）、`log_power_le`（`(log N)^k ≤ c·N^e`）。**迁移判定**：可直接用于我方 Linnik–Goldbach / B13 线的「指定模数」版本，但不改变任何预算符号（与 8C/9C 结论一致）。
4. **`Refutedc1688472446b3e54b1bbea3`（`b38e6fa`，13:53:41 CST）反驳的是父 Cut `Cutfdfa1293b57603c4da6bfd99` 的第 1 个前提**：「冻结裙带（frozen near skirt）上的哥德巴赫积分实部 `≤ ε·n`（对每个 `ε > 0` 与充分大偶数 `n`）」。父 Cut 只有 18 行、2 个子题（子题 2 是 `|y| ≤ εn ⇒ −εn ≤ y` 的平凡推论），**子题 1 被反驳 ⇒ 父 Cut 结论（单侧下界 `−εn ≤ Re∫`）死亡**。该父 Cut 在仓内**没有任何其他 Lean 消费者**。
5. **反例成因不是数值反例，而是「primorial 除数质量尾」的两尺度矛盾**：取 `N = 3·2^k`、`P = ∏_{p ≤ (log N)^{1/10}} p`；`1/φ` 加权除数测度下 `Σ_{d | P} 1/φ(d) = P/φ(P)`，而**分母 `d | P` 超过 `log⁴N` 的那部分质量是正的**（`primorial_tail_for_frozen_spine`）；这些弧（`log⁴N < q ≤ P ≪ N^{1/3}`）**几何上全部落在冻结裙带里**，于是网格 `G ⊆ [X, X+N^{9/10})` 上的平均裙带傅里叶系数 `≥ (c/2)·N`；再经「运动引理」（`frozenSkirt X` 与 `frozenSkirt n` 的对称差能量 `o(N)`）与「换波引理」（截断 `N → n` 只改 `O(N/log⁸N)`）把 `(N, n, skirt X)` 搬到 `(n, n, skirt n)`，与「裙带 `≤ εn`」矛盾。
6. **我方独立数值复核（精确有理 + 对数空间 DP + 鞍点估计，`work/audit/primorial_tail_check.txt`）：这个常数 `c` 约为 `10^{−75}`，且随 `y = (log N)^{1/10} → ∞` 趋于一个正的极限（`log₁₀(tail/M)`: `y=10³` 时 `−78.3`、`y=10⁴` 时 `−74.7`，鞍点估计 `−72.8`；解析极限 `≈ e^{−175.2} ≈ 10^{−76.1}`）**。也就是说：**被反驳的命题确实是假的，但「假」的幅度只有 `10^{−75}·n`**——这是一个「`∀ε` 量词被一个天文小常数杀死」的典型案例，也是我方伪命题图谱的新类型。
7. **该反驳本身同样条件于 `FrontierNoSiegelZero`**：闭包 17 模块 / 207,098 行（扫描口径 205,042），0 禁用构造；`refutes_frozen_near_skirt` 可达 3,108 个声明，其中 `FrontierNoSiegelZero` 382 个、`ShortProgressionsMeanTheta` 832 个；in-file 追链 11 跳到 `primitive_low_gap:24`（`:30` 真实消费 `Conjectures.Goldbach.FrontierNoSiegelZero`）。所以「裙带 `o(n)` 为假」这个结论**只在「无 Siegel 零点」成立的前提下**被形式化。
8. **`9ed9c82`（12:37:58 CST）是纯粹的恒等式 / 工程重构，不含任何非平凡的主弧奇异级数或 Ramanujan 和新数学**：`ResidueASumRamanujan.lean`（286 行）只做 `Σ_{a ∈ (ℤ/q)*} e((r+s)a/q) = c_q(r+s)` 的**有限恒等式** + 对角/非对角拆分 + **三角不等式**上界（`‖aSum‖ ≤ φ(q)·(Σ_r‖Sres_r‖)²`），docstring 明说非对角项「没有证明抵消」；`MajorArcTotalExpansion.lean`（453 行）只把主弧积分**精确地**写成各弧剩余类展开的有限和（裁剪版恒等式 + 未裁剪版的两个边界积分 + 弧长 × ℓ¹ 质量的三角不等式界 `‖majorU‖ ≤ 4Q²/n·(Σ|u|)²`）。两模块闭包 8 模块 / 2,451 行，外部依赖只有 Mathlib，0 禁用构造。
9. **文档 off-by-one（我方一手核对）**：commit message 说「The research note lists all twenty-three tool modules」，但 `research/notes/goldbach-import-tools-2026-11-29.md` 的表格实际有 **24 行**（22 → 24），正文写「二十三个 / Twenty-three」。纯文档瑕疵，不影响数学。
10. **四链接（13:20 回溯 + 14:00 现状）**：① `goldbach-proofs` 13:20 时 HEAD 为 `89e6439`（13:04），14:00 时为 `4090531`（13:59:22，`square-packing-cut`，非本契约三项）；② `buchstab-switching` `main` 仍 `bf1bf3fa`（11:17），但 **PR 侧有实质更新**：`#17`（Qmhou，12:26，**Linux 全库从源码构建成功 2h35m35s + 公理检查 + leanchecker 回放通过**——推翻 Wave 9A「无一完成全量构建」的旧结论）、`#18`（SomeoneKong，12:55，**无条件有限证书 `1+4` 到 `4.352×10¹⁹`、`1+14` 到 `4.56×10⁶⁵` + 纯 GRH 全体偶数 `1+4`**）、`#19`（someone114514，13:21，closed 未合入）；③ `Our-Proof/…` 仍 `d5de7d82`（连续第五轮无变化）；④ `our-proof.com/goldbach` 内容无变化（75,641 字节，与 Wave 9A 快照逐行 diff 仅 Cloudflare nonce 一行；进度仍 35%，评估于 11-24 22:51）。
11. **第 11 轮全网巡检的关键外部事实**：arXiv **仍未开馆**（`list/math.NT/recent` 最新公告日仍是 **Thu 26 Nov**（31 条），RSS 在 `2026-11-30T05:13Z` 为空；API 最新 math.NT 提交 `2611.37261` @ `2026-11-27T11:03:10Z`——11-26 是感恩节，下一公告预期 11-30 20:00 ET）；Zenodo 自 Wave 9A 后**只有 1 条**新 Goldbach 记录（`24671262`，Chur Chin，12:52 CST，思辨性「素数纠缠」预印本，无可采信内容）；MO **无新 Goldbach 问题**（最新仍是 11-27 的 Q518247，0 回答；Q501900 仍 0 回答、307 次浏览）；Tao 博客无新文（最新 11-25《G.R.H. Polymath》）；Lean Zulip **本轮无法巡检**（API 401，静态镜像 `leanprover-community.github.io/archive` 是 2020 年旧快照且无 Goldbach 话题），以 GitHub `language:lean` 搜索替代。
12. **GitHub 生态 12:20–14:00 CST 的新动向**：**我方自己的 `CappuChira/goldbach-1plus1-research` 于 13:34:40 CST 公开**（`e0f24a299`「Initial public release」）；`goldbach-proofs` 新 issue **#6797（13:58）「Counterexample: `L-goldbach-mertens-mid-range-bjv16` is false as stated」**（反例 `x = 22026.5`，与我方 `job_r11/r13/r15/r17/r19/r21/r23_mertens_*` 系列同族任务，**建议后续 Mertens 线直接引用**）；新仓 `kangheng-trulyform/goldbach-ultrashort`（12:34）、`wufangsihan-bit/goldbach-lean-work`（13:20）、`alingse/goldbach-subproblems`（13:51）、`UyNewNas/goldbach-formalization`（13:57）、`gfhdhytghd/goldbach-conjecture`（13:49，声称无条件 `E(Z) ≤ C·Z^{21/26}` 等，**未核验**）；`goldbach-frontier` 仍 `c4d6a49c12`（09:21，无变化）。

---

## 1. 第 11 轮全网广度深潜巡检（2026-11-30 14:00 CST 窗口）

> 方法：`curl`（`-A` 桌面 UA、`-m 90`、逐条记 HTTP 状态）+ 纯标准库解析（`json` / `html.parser` / `re`）。两轮共 80 次抓取，失败项如实标注（arXiv API 429 限流、Zulip API 401、Zenodo `all_versions` 参数 400）。

### 1.1 四个重点监控链接

| 链接 | 13:20 CST 状态（回溯） | 14:00 CST 状态（实测） | 判定 |
|---|---|---|---|
| `CGandGameEngineLearner/goldbach-proofs` | HEAD `89e6439`（13:04:25，`Task7e5ff200…`）；13:20 后依次 `14328f4`(13:27)、`a27f633`(13:30)、`dfe6c0e`(13:36)、`09b77a9`(13:43)、**`b38e6fa`(13:53:41)**、**`31688da`(13:54:58)**、`4090531`(13:59:22) | HEAD `4090531bbee9e62e0a857e20a5483786ce0e6693`；`pushed_at 2026-11-30T05:59:25Z`；stars 146 / forks 319 / open issues 394 | **有实质更新**（本契约三项 + 1 个 square-packing Cut + 2 个 sponsor 前端 PR） |
| `Visio-Vanitas/buchstab-switching` | `main` `bf1bf3fa`（11:17:03）；PR `#19` 13:21:47 创建、13:23:14 closed（未合入） | `main` 仍 `bf1bf3fa`；`pushed_at 03:17:05Z`；**PR `#17`（12:26）open、`#18`（12:55）open、`#14`（11:20）open**；`paper/ourproof-reproduction` 分支 `b86e6fe949`（10:01:23，`zenodo version 2.1.3-interim`） | **PR 侧有实质更新**（见 §1.1.1） |
| `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` | `main` `d5de7d82`（`pushed_at 2026-11-28T18:20:59Z`） | 同左（`updated_at 05:07:54Z` 仅是 star/issue 元数据） | **无变化**（连续第五轮） |
| `https://our-proof.com/goldbach` | HTTP 200，75,641 字节 | HTTP 200，75,641 字节，md5 `756740f2167d95a139db50ed59b4eac0`；与 Wave 9A 快照 `3d674245…` 逐行 diff **仅 1 行**（`__CF$cv$params` 的 `r`/`t`）；进度条仍 35%（评估于 2026-11-24 22:51），动态面板仍「正在读取…」；`robots.txt` / `sitemap.xml` 均 404 | **无内容变化** |

#### 1.1.1 `buchstab-switching` PR 侧的三条新信息（Wave 10A 之后）

- **PR #17（Qmhou，12:26:54 CST，open，2 commits / +152 行，纯文档）**：在 Ubuntu 26.04 x86-64 全新检出上复现 `ea6997f5cf` 的 K2 标准流程——「两份完整性清单各 7/7 匹配，快速审计 4/4 通过；**全库从源码构建成功，耗时 2 小时 35 分 35 秒**；公理检查 6 秒，265 个声明中仅挑战规格占位声明列出 `sorryAx`，四个库顶层定理均只列三个标准公理；`leanchecker` 主模块回放通过（9 秒）」。**这更新了 Wave 9A 的结论**（当时四份复现报告全是部分复现、无一完成全量构建）——现在有一份「全库构建 + 公理 + 内核回放」全通过的第三方报告（仍待维护者合入）。
- **PR #18（SomeoneKong，12:55:14 CST，open，1 commit / 5 文件 / +5,699 行）**：`k2/BuchstabSwitchingK2/FiniteG4/FiniteRoughFourFourteen.lean`（5,392 行，**1,306 处 `decide +kernel`、无 `native_decide`**）给出**无条件有限证书**：每个偶数 `4 ≤ N ≤ 17·40000⁴ = 4.352×10¹⁹` 是 `p + m`（`Ω m ≤ 4`）；每个偶数 `4 ≤ N ≤ 17·40000¹⁴ ≈ 4.56×10⁶⁵` 是 `1 + 14`（同一个 `p`）。拼接本仓 `chen_above_4e18_pure_grh` 得 **（GRH）每个偶数 `N ≥ 4` 是 `p + m`、`Ω m ≤ 4`**（`all_even_one_plus_four_pure_grh`，唯一假设 `External.DirichletLNonvanishingRightOfHalf`，不再用 `External.SmallEvenPremise`）。方法：轮模 `30030` 的 12 个基类各一张宽 `262144` 的固定素数表，筛素数到 `y = 40000`，正权 `2 − #{q : q∣s} − #{q : q²∣s}`，同时用模 `q` 与模 `q²` 的最大同余类计数；有限证书**不枚举偶数**。归属：有限素数表框架来自 `goldbach-proofs` RFC1（@NanachiKyubey），改写的 6 个已验证模块逐条标注。**与我方关系**：这是「Our-Proof 全局 1+2」同赛道上的**弱化版全范围结果（1+4）**，其有限段（`4.352×10¹⁹`）比 Our-Proof 的 `4×10¹⁸` 验证上限**更远**，但素因子数从 2 放宽到 4；对 1+1 无直接推进。
- **PR #19（someone114514，13:21:47 CST，closed 未合入）**：「docs(k2): Windows 低占用部分复现报告」。

### 1.2 arXiv（`math.NT`）——**仍未开馆**

| 探针 | 结果 |
|---|---|
| `https://arxiv.org/list/math.NT/recent`（70,914 字节） | 公告日仅 **Fri 20 / Mon 23 / Tue 24 / Wed 25 / Thu 26 Nov 2026**；最新一天「Thu, 26 Nov 2026（showing 31 of 31 entries）」，总计 207 条 |
| `https://rss.arxiv.org/atom/math.NT`（503 字节） | `<updated>2026-11-30T05:13:27Z</updated>`，**0 个 entry** |
| `export.arxiv.org/api/query?cat:math.NT`（63,569 字节） | 最新提交 `2611.37261v1`《Non-archimedean uniformization of fake quadrics》@ `2026-11-27T11:03:10Z`（比 Wave 9A 记录的 `11-26T19:10:23Z` 前进约 16 小时，即「已进入下一公告队列但尚未公告」）；前 40 条中**与筛法/圆法相关的只有** `2611.37224`《Fixed-endpoint triple singular series along a dyadic family》 |
| `abs:"goldbach" AND cat:math.NT`（40,837 字节） | 最新仍是 `2611.18825`《Landau's problems through ratios of L-functions》@ `2026-11-13`；其次 `2611.14580v2`、`2611.14579`（Random Chowla and Goldbach）、`2611.10499`、`2611.09007v2`（声称初等证明 1+1）、`2610.26756`（四次矩与例外集）、`2610.15784`（Linnik–Goldbach 6 个 2 的幂）、`2606.05224v2`（Li–Liu `(1+1.9)`）——**11-13 之后无新 Goldbach 提交** |
| 其余 5 组定向查询（sieve / linnik+siegel+exceptional / parity / almost prime / ramanujan sum） | **429 限流或 503**（`Rate exceeded.`；已用 5–25 s 退避重试 2 轮，arXiv API 本窗口持续限流）——如实记为**未取得** |

**结论**：arXiv 侧的「闭馆」是**公告层面的**（11-26 感恩节 + 周末），API 队列里已有 11-27 的提交；下一公告预期 **11-30 20:00 ET = 12-01 09:00 CST**，下一个 4 小时巡检窗口（18:00 CST）应能验证。

### 1.3 Zenodo（11-29 / 11-30 新提交）

`q=goldbach AND created:[2026-11-28 TO 2026-12-01]`（50 条）按 `created` 排序后，**Wave 9A（11-30 03:20Z）之后创建的 Goldbach 相关记录只有 1 条**：

- **`10.5281/zenodo.24671262`**（`2026-11-30T04:52:16Z` = 12:52 CST，Chur Chin，cc-by-4.0，14.4 MB PDF）《Multiplicative Stability of the Goldbach Confinement Operator: Asymptotics, Normalization Dependence, and a Prime-Entanglement Perspective》——目录显示是「Goldbach 秩一算子 ↔ Navier–Stokes 谱集中」的思辨合集（§7「Speculative Outlook: Navier–Stokes Blow-up versus Riemann Discrete Repulsion」），**无定理陈述、无可核验内容**；归入噪声。

此前已归档、本轮复核时间戳的记录（无变化）：`24667774`（Luo Zhengwang，11-30 02:07Z，GRH 下 1+2 的 Lean 4 形式化）、`24665102`（Allouch，Akeno 常数 246）、`24664893` / `24626649`（de Melo）、`24664170` / `24664004` / `24658988`（Droll 三件套）、`24659384` / `24659380` / `24659388` / `24656865` / `24656856`（KenRui Lin）、`24660098`（Stout，GRH 后果综述：称 11-20 Alpöge 公布 RH 的 Lean 证明、11-21 Lean/Mathlib 社区认证）、`24658313` / `24658309` / `24658308` / `24658307` / `24658304` / `24658303`（Yi Yu 六件套，11-29 17:25Z）、`24654493`（Vynohradov，`log²x` 区间）、`24653682`（Zhu Wenqi，`1+1.73307…`）、`24648411`（Muzzini）、`24631100`（Luo Zhengwang，18 个 2 的幂）。

`q="siegel zero"`（20 条）与 `q=linnik`（67 条）无 11-29/11-30 新增的严肃结果；`q=sieve prime` 的最新条目是 Zixuan He 的批量无关论文（`24669514` 等，11-30 06:05–06:06Z 每分钟数条）——**Zenodo 正被单一作者高频灌水**，按关键词检索的噪声比显著上升，后续巡检应改为「`q=… AND created:[…]` + 类型过滤」。

### 1.4 MathOverflow

改用 StackExchange API（JSON，`filter=!nNPvSNdWme`）：

- `search/advanced?q=goldbach&sort=creation`：**最新一条是 2026-11-27 的 Q518247《Liouville–Goldbach with distinct summands: is this known?》**（score −5，**0 回答**，82 次浏览）；此前 Q517013（11-19，0 回答）、Q514279（08-14，1 回答）、Q513310（07-17）。
- `tagged=goldbach-conjecture`：**0 题**（该 tag 在 MO 上不存在；HTML 标签页同样显示「0 questions」——此前几轮用 HTML 抓取时应当注意这一点）。
- `q=siegel zero`：最新 Q516950（11-17，0 回答）、Q516517（10-28，Miller 素性检验，0 回答）、Q516452（10-27）；**无新 Siegel 零点讨论**。
- `q=parity problem sieve`：仅 5 条老题（Q275123、Q233240、Q151570《Generalizations of Chen's theorem》、Q151159、Q49751《Chen's Theorem with congruence conditions》）。
- `q=linnik goldbach`：**0 条**。
- **Q501900（我方 Wave 9A 登记的核验债）**：2025-10-21 提问，score 2，**0 回答**，307 次浏览——**13 个月仍无人回答**，状态不变。
- 11-29 以来 MO 全部新题（100 条）中与数论相关的只有 Q518315（多项式不可约）、Q518307（实可解数闭包）、Q518303（Collatz）、Q518285、Q518279、Q518275（「No more AI！Purely human proofs」，score −11）、Q518252《Best practices for human + AI Polymath projects?》（11-27，0 回答，421 次浏览）——**无 Goldbach 新题**。

### 1.5 Terence Tao 博客 / Polymath

- `terrytao.wordpress.com/feed/`：最新 **2026-11-25《G.R.H. Polymath》**（`/2026/11/24/g-r-h-polymath/`），其次 11-23《Finite-Time Singularity Formation for the Three-Dimensional Euler Equations》、11-20《Unforced Euler singularity, unforced Navier–Stokes singularity, and the Generalized Riemann Hypothesis》、11-13《Introducing MathHelm: A Place to discuss AI-generated papers》、11-11《Lean Grimoire》。**无 11-25 之后的新文**。
- `tag/parity-problem`、`tag/goldbach-conjecture` feed：无新条目（最新仍是 2024-08-19 / 2014-07-09）。
- `polymath8b.wordpress.com`：**已被 WordPress 接管**（跳转到 `wordpress.com/typo/?subdomain=polymath8b`），原 Polymath8b 站点内容不再可直接访问——**登记为巡检基础设施变更**（此前几轮若引用其页面需改用 archive.org 或 Tao 博客的 Polymath8b 标签页）。

### 1.6 Lean Zulip / GitHub 哥德巴赫生态

**Lean Zulip**：API 需登录（`{"result":"error","msg":"Not logged in: API authentication or user session required","code":"UNAUTHORIZED"}`）；公开静态镜像 `leanprover-community.github.io/archive/` 是 2020 年的旧快照（stream 列表停在 `Lean Together 2020`），**无 Goldbach 话题**；`leansearch.net/api/search` 403。**本轮 Zulip 段未取得数据（如实记录）**，以 GitHub `language:lean` 搜索替代。

**GitHub 搜索（`q=goldbach language:lean`，67 个仓，按 `updated` 排序）——12:20 之后的新条目**：

| 仓 | 创建 / 推送（CST） | 内容（仓自述） | 我方判定 |
|---|---|---|---|
| `CappuChira/goldbach-1plus1-research` | 13:34:40 / 13:34:49 | 「Goldbach 1+1 barrier analysis, 4 zero-Mathlib Lean 4 proof libraries (cel_swar, parity_nogo, fejer3_bridge, clpf_floor…)」 | **我方研究 hub 的公开发布**（`e0f24a299`「Initial public release」）——对外可见性里程碑 |
| `kangheng-trulyform/goldbach-ultrashort` | 12:34:55 / 12:35:02 | 「Ultrashort restricted Goldbach hit: Oppermann-type hardness reduction and conditional proofs in Lean 4」 | 新仓，未核验 |
| `wufangsihan-bit/goldbach-lean-work` | — / 13:20:23 | 「16 accepted cut lemmas + Lean scaffold for the Linnik twelve-power weighted l…」 | 与我方 Linnik 线同族，**值得后续跟踪** |
| `FarhadBanazadeh/prime-number-theory` | 13:17:40 / 13:17:42 | 「prime gaps, prime distribution, Goldbach's con…」 | 新仓，未核验 |
| `alingse/goldbach-subproblems` | — / 13:51:36 | 「Research notes and Lean proofs for two number-theoretic subproblems arising from the Goldbach project」 | 新仓，未核验 |
| `UyNewNas/goldbach-formalization` | — / 13:57:30 | 「Lean verification of the imbalanced Chen research draft; formalization in progress with explicit dependency ga…」 | 新仓，**与我方 Chen 线同题**（imbalanced Chen） |
| `gfhdhytghd/goldbach-conjecture` | — / 13:49:26 | README 声称（Wave 12–17）：无条件 `E(Z) ≤ C·Z^{21/26}`（`21/26 = 0.8077`）、`θ ≥ 2773/5000` 的中心化 1+1、Li–Liu 窗口算子 `‖T_N^win‖ ≤ 761·𝔖(N)` 无条件、`C_* = 2/(ln 2)²` 等 | **全部未核验**；指数 `0.8077` 远弱于已知 `29/225`，`2773/5000 = 0.5546` 若真则对「Guth–Maynard 水平」有影响——**登记为待核验声明**（优先级中） |
| `lluiseriksson/frontier-knowledge-hub` | — / 13:06:10 | 提交 `194d0a7d7`「Direct intake + Contribution #11: Global 1+2 Goldbach half-line compression (log N >= 4600 -> 1400), 71x densi…」 | 声称把 Our-Proof 的 1+2 验证下界从 `log N ≥ 4600` 压到 `1400`——**未核验**，与 `our-proof` 仓内 `3dc8e592d2`（189 ≤ log N ≤ 4600 的独立重算）同族 |
| `davidlueng986-alt/math-open-to-closed-compute` | — / 12:32:21 | 「GOLDBACH-BINARY Wave 10 (Track G4): formalize GRH -> Nodes B1 & B2 bridge, reduction to sole remaining Node B3」 | 未核验 |
| `NOELOO6/lean-conjecture-proofs` | — / 14:01:47 | `afbeaafd3`「Disprove strict increase of Goldbach counts at highly composite numbers」 | **一个被反驳的小命题**（与我方 §3 同类「Refuted」现象，生态里已有先例） |
| `GoldBathLive/GoldBathLive` | — / 13:00:15 | 「Use www.goldbach.tech consistently…」 | 生态工具仓 |

**`goldbach-proofs` 侧 12:20 之后的新 issue / PR（非本契约三项）**：

- **issue #6797（13:58:03 CST，liuyiliang1）「Counterexample: `L-goldbach-mertens-mid-range-bjv16` is false as stated」**：任务要求（逐字）：`M0 = γ + Σ'_p (log(1 − 1/p) + 1/p)`，`∀ x ≥ exp 10`，…（中段 Mertens 主项界）。作者用两条独立筛（numpy 布尔筛 + 纯 Python `bytearray` 筛）到 `10⁷`（`π(10⁷) = 664,579` 与已知值一致），`mpmath` 60 位精度累加 `Σ 1/p`（`math.fsum` 复核到 `5e-15`），得 `M0 = 0.2614972128476427837554268386086958590515666482612`（OEIS A077761），并用非整数见证 **`x = 22026.5`** 给出超限 `> 1700×`（允许余量 `2.964e-7`，单个漏素数 `1/22027 ≈ 4.5e-5` 仍远大于余量）。**这直接命中我方 `job_r11/r13/r15/r17/r19/r21/r23_mertens_*` 系列同族任务**——建议 Mertens 线把「`x` 的下界取 `exp 10`、`Finset.range (Nat.ceil x)` 与 `∑_{p ≤ x}` 的等价性、`M0` 的级数解释」三点作为先验登记。
- **issue #6794（13:51:24 CST，UsamiAsteria）**：`L-goldbach-cut-667935a6d7527be3ee921f31`（`L-goldbach-fixed-ap-bmor-psi` 前提 2/3，`11 ≤ q ≤ 30`，`n ≥ 8·10⁹`，误差 `n/(840 log n)`）在「拆题冻结 + 单文件 2 MiB 上限」下无合规提交通道；作者已本地完成 3 前提拆法（`checklemma reduce` **ACCEPTED**）与第 3 前提的完整单文件证明（1.64 MiB）。**反映平台当前的结构性瓶颈**（显式数值大题 > 2 MiB），与我方 Track B 的「证书分段」思路同源。
- PR #6795（13:54:54，SomeoneKong，RFC1 有限范围覆盖第四批：三条几乎素数命题）、PR #6796（13:57:12，UsamiAsteria，「allow reopening cuts for listed tasks while the global freeze stays on」）、PR #6798（13:59:38，gunohaozheum）、PR #6784 / #6780 / #6775 / #6772（gunohaozheum，API/文档）、PR #6782（NanachiKyubey，「Migrated 适配快照（GRH 完成，筛法/圆法工具库就绪）」）、PR #6768 / #6766（DDDFXYqiming，新工具模块）。

**`goldbach-frontier`**（实际属主 `2batsloverandomartifactromps-dotcom`）：HEAD 仍 **`c4d6a49c12`（09:21:15 CST）**，10 条提交与 Wave 10A 记录逐条一致，**无变化**。

---

## 2. `Conjectures.Goldbach.ChenPrescribedProgressions`（`31688da`，13:54:58 CST）

> 文件 `lean/Conjectures/Goldbach/ChenPrescribedProgressions.lean`，**1,970 行**，sha256 `16c28e1e6b22c0f20ef98477c13a7ed6e16aca9a5c05b09a95e30db6177f6d2d`；贡献者 @xilin3；`Task desk run: 1796017714877292`。import 只有两行：`import Mathlib`、`import Conjectures.Cuts.Taskbce67d4a088a33fc40a0cd0d`。

### 2.1 命题精确陈述（`:1960-1970`，我方逐字转写）

```lean
theorem Conjectures.Goldbach.ChenPrescribedProgressions :
  (let chen := fun p : ℕ => Nat.Prime p ∧ (p + 2).primeFactorsList.length ≤ 2
   ∀ k : ℕ, ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∃ T : ℕ, ∀ X : ℕ, T ≤ X →
     ∀ d a b : ℕ, 1 ≤ d → d.Coprime 6 → (d : ℝ) ≤ (Real.log (X : ℝ)) ^ k →
       a < d → b < d → Nat.Coprime (a * (a + 2) * b * (b + 2)) d →
       let bad := fun n : ℕ =>
         Nat.mod n 6 = 4 ∧ Nat.mod n d = Nat.mod (a + b) d ∧
         ¬∃ p q : ℕ, chen p ∧ chen q ∧ p + q = n ∧ Nat.mod p d = a ∧ Nat.mod q d = b
       (((Finset.Icc X (2 * X)).filter bad).card : ℝ) ≤ ((X : ℝ) / (d : ℝ)) ^ (1 - δ))
```

人读形式：

- **陈素数** `chen p`：`p` 素数且 `Ω(p+2) ≤ 2`（`primeFactorsList.length` 计重数；与上游 `ChenSquareSample.IsChen`（`Taskbce67:17978`）**定义相同**，主定理内联重写只是为了自包含）。
- **量词顺序**：`∀k ∃δ ∃T ∀X ≥ T ∀d,a,b`——`δ` 只依赖 `k`（**不依赖 `d`、`a`、`b`、`X`**），`T` 依赖 `k`（及 `δ`）。
- **模数**：`d ≥ 1`、`(d,6) = 1`、`d ≤ (log X)^k`（**多项式对数模数**，任意 `k`）；剩余类 `a, b < d` 满足 `gcd(a(a+2)b(b+2), d) = 1`（即 `a, a+2, b, b+2` 都不是 `d` 的素因子的倍数——这是「`p ≡ a`、`p+2` 与 `q ≡ b`、`q+2` 都不被 `d` 的素因子整除」的可容许性条件）。
- **结论**：`[X,2X]` 中满足 `n ≡ 4 (mod 6)`、`n ≡ a+b (mod d)` 且**不是**「`p ≡ a (d)`、`q ≡ b (d)` 的两陈素数之和」的 `n` 的个数 `≤ (X/d)^{1−δ}`。注意右侧的基准是 **`X/d`**（该剩余类里的候选个数），所以这是**相对于候选数的幂节省**；当 `d = 1` 时退化为 `#{n ∈ [X,2X] : n ≡ 4 (6) 不是两陈素数和} ≤ X^{1−δ}`（即 `ChenSquareTargets` 的结论）。

**与 `ChenSquareTargets` / `ChenSparseCubicTargets` 的关系**：三者共用同一台上游机器（`ChenSquareSample.ChenMinor.block_saving`），区别只在「目标集」——平方值域 `{6t²+4}`、稀疏三次值域 `{6n³+4}`、以及本轮的**全体 `n ≡ 4 (6)` 但带任意多项式对数模数的指定剩余类**。本轮是三者中**唯一把模数 `d` 放进结论**的版本，也是唯一对 1+1 的「模数方向」有直接方法论意义的版本（见 §2.6）。

### 2.2 证明结构与实际指数

| 层级 | 声明 | 位置 | 内容 |
|---|---|---|---|
| 主定理 | `Conjectures.Goldbach.ChenPrescribedProgressions` | `:1960` | `exact ChenPrescribedProgressions.dyadic_of_boxes_mod` |
| 二进覆盖 | `dyadic_of_boxes_mod (k)` | `:1864` | 取 `δ := κ / 2`（`:1875`），用 3 个盒子 `N₁=8u, N₂=11u, N₃=13u`（`u = X/20`）覆盖 `[X,2X]`，每盒 `≤ 4·d²·N^{1−3κ/2}`，合并得 `≤ 12·d²·X^{1−3κ/2}`，再用 `12·d³ ≤ X^κ`（`d ≤ (log X)^k` + `log_power_le`）换成 `(X/d)^{1−δ}` |
| 盒内例外集 | `box_exceptions_mod` | `:1729` | `∃κ, 0<κ ∧ κ ≤ 1/4 ∧ ∀ᶠN, ∀d ≤ N^{1/32}, …, #bad_T ≤ 4·d²·N^{1−3κ/2}`（`T` 跑遍 `range (4N+1)`，`10N ≤ 4T ≤ 14N`） |
| 块节省 | `block_saving_mod` | `:1554` | `∃κ ≤ 1/4`，给出掩码权 `ν,m,u,v`（`mask d a`、`mask d b`）的**配对下界** `N^{1−e}/d + pairValue T (mask d a v)(mask d b ν) + pairValue T (mask d b v)(mask d a m) ≤ pairValue T (mask d a m)(mask d b m)`，并要求 `FourierBound (Ioc N 2N) u (N^{1−κ})` |

**实际指数**：源码里 `κ` 来自上游 `medium_fourier`（`Taskbce67:34955`，`∃κ, 0<κ<1`），`block_saving_mod` 断言 `κ ≤ 1/4`，故 **`δ = κ/2 ≤ 1/8`**。常数 `4·d²`、`12` 显式。

### 2.3 传递闭包（`closure_scan.py` 原样输出）

- **11 模块 / 178,013 行（扫描口径）/ 178,616 行（真实 `wc -l`）**，0 缺失 import，外部依赖 185 个 Mathlib 模块。
- **12 类禁用构造（`sorry` / `admit` / `axiom` / `native_decide` / `unsafe` / `opaque` / `extern` / `implemented_by` / `ofReduceBool` / `skipKernelTC` / `partial` / `sorryAx` / `trustCompiler` / `csimp`）在代码与注释中均为 `{}`**；`#print axioms` 0 次；`axiom` 声明 0 次。
- 关键词：`GRH` 在 `FrontierSkirtPolylogModuli` 命中 14 次（**全是 `section GoldbachGRH…` 标识符对**，与 Wave 10A 记录一致），其余模块 0 次；`assumption` 3 次全是 tactic / 散文（「No cancellation hypothesis」）。

| 模块 | 行数（真实） | 角色 |
|---|---:|---|
| `Cuts.Taskbce67d4a088a33fc40a0cd0d` | 37,178 | 陈块估计 `block_saving` / `physical_block` / `medium_fourier` / `choose_rank` / `IsChen` / `pairValue` / `FourierBound` |
| `Goldbach.FrontierSkirtPolylogModuli` | 49,520 | `Vx.V59` / `Vx.V1o` 等内部引理 |
| `Goldbach.RoughFifthMass` | 45,427 | `A2Upper` 链 + Mertens |
| `Cuts.Taske724d7d203de1af512de02c5` | 18,453 | `A2Upper.upper_general` |
| `Goldbach.B13BilateralVaughanReduction` | 10,029 | `BombieriVinogradov.LargeSieve.sum_units_eq_sum_residues` |
| `Goldbach.FrontierNoSiegelZero` | 8,963 | **NSZ**（sha256 `bdc406db680a0d18c50c8f7ab5b9778c821acbc5ea8ac3047b33d8ea51efb4c1` = Wave 7A/8A/9A/10A 同一份） |
| `Goldbach.UnconditionalMinorFiveSixths` | 3,517 | `OAI.Problem337.RealPhase.phase` |
| `Goldbach.FareyInitialSieveLower` | 2,780 | `FareyBrun.rank` / `primes` / `sifted` / `density` / `localMass` |
| `Cuts.Task7f8e9af21a4b2d0d31b4f289` | 673 | 次数 ≥ 2 多项式的对能量界（纯组合） |
| `Cuts.Task15427979739773da697a0459` | 106 | `r` 次矩正交恒等式（纯 Fourier） |
| `Goldbach.ChenPrescribedProgressions` | 1,970 | 目标（50 个顶层声明，其中 48 个 `private`） |

**与 `ChenSparseCubicTargets` 闭包的关系**：上游 10 个模块**完全相同**（真实行数 176,646），闭包 = 176,646 + 1,970 = **178,616**（`ChenSparseCubicTargets` 为 176,646 + 1,180 = 177,826）。**即：本轮没有引入任何新的上游模块或新的解析输入。**

### 2.4 是否消费 `FrontierNoSiegelZero` / `GRH`：是（NSZ），不是（GRH）

`closure_dep_trace.py`（跨模块、名字 ≥ 5 字符、点分后缀解析）从 `dyadic_of_boxes_mod` 出发可达 **3,858 个声明**，其中 `Taskbce67` 1,518、`RoughFifthMass` 1,503、**`FrontierNoSiegelZero` 382**、`Taske724…` 108、`FareyInitialSieveLower` 77、`B13BilateralVaughanReduction` 77、`UnconditionalMinorFiveSixths` 112、`FrontierSkirtPolylogModuli` 22、`Task7f8e…` 7、`Task154279…` 2。

到 NSZ 的**最短真实链（11 跳，跨 2 个文件）**：

```
ChenPrescribedProgressions:1864  dyadic_of_boxes_mod
  → :1729  box_exceptions_mod
  → :1554  block_saving_mod
  → Taskbce67:36500  physical_block
  → Taskbce67:34727  physical_windows
  → Taskbce67:30573  prime_window
  → Taskbce67:28535  logprime_rows
  → Taskbce67:21649  small_conductor_prime_intervals
  → Taskbce67:21534  primitive_interval_family
  → Taskbce67:21322  nonprincipal_window_zeros
  → Taskbce67:17915  low_conductor_zero_mass
  → Taskbce67:17869  nonprincipal_log_region      ← :17873  obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero
```

（与 Wave 10A 记录的 `ChenSparseCubicTargets` 链**完全相同**，只是入口从 `actual_blocks = block_saving` 换成 `block_saving_mod → physical_block`。）

**结论**：形式上零假设形参；**实质条件于「无 Siegel 零点」**（`FrontierNoSiegelZero` 自身由 `OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof` 给出，文件头署名 OpenAI Math / Joseph M. Reilly，仓内当定理证出）。`GRH` 无实质命中。

### 2.5 可复用工具提取（全部无条件、纯组合 / 傅里叶）

| 引理 | 位置 | 陈述要点 | 我方可用性 |
|---|---|---|---|
| `affine_card` / `affine_admissible` / `affine_density` | `:95` / `:108` / `:119` | 把筛的禁止剩余类 `R p ⊆ ZMod p` 沿 `n ↦ a + d·n` 拉回：`affineForbidden R a d p = ∅`（`p ∣ d`）否则是 `R p` 的单射像；`density (affineForbidden R a d) y = ∏_{p ≤ y, p ∤ d}(1 − localMass R p)` | **等差数列上的筛密度精确公式**——我方 `signed_divisor_sieve_lab` / `fss_parity_budget` 若要做「指定模数」版本可直接搬 |
| `density_le_affine` | `:132` | `density R y ≤ density (affineForbidden R a d) y`（去掉 `p ∣ d` 的因子只会增大乘积） | 平凡但常被漏写 |
| `fourier_mask` | `:262` | `FourierBound S f M → FourierBound S (mask d r f) M`，`mask d r f n = if n mod d = r then f n else 0`；证明经 `ChenSquareSample.SieveFourier.progression_bound`（把掩码写成 `1/d·Σ_j e((n−r)j/d)`） | **指数和上界对剩余类掩码的传递**——我方 B13 的「模 `b` 指标」步骤同型 |
| `primeSum_mul_eq_conv` | `:293` | `primeSum I u x · primeSum I g x = primeSum (range (4N+1)) (fun T => pairValue T u g) x`（`I = Ioc N 2N`，`pairValue T u g = Σ_n u n · g (T−n)`） | 卷积的指数和恒等式 |
| **`l2_conv_bound`** | `:368` | 若 `sup_x ‖Σ_{n∈I} u n e(nx)‖ ≤ M`，则 **`Σ_{T ≤ 4N} (u∗g)(T)² ≤ M²·Σ_{n∈I} g(n)²`**（Parseval + 逐点 `|·|²` 单调） | **本轮最有用的可迁移引理**：把「指数和上界」直接转成「卷积平方和上界」，正是我方 `hlc_z_conjugacy_lab` / `kloosterman_fraction_budget` 里「`ℓ²` 价格」的离散形式 |
| `lower_sieve_pair_asym` | `:388` | 掩码后的非对称下筛逐点不等式（`m + u − v ≤ ν` ⇒ 四个 `pairValue` 的线性组合 `≤ pairValue(ν,ν)`） | 与我方 `signed_divisor_sieve_lab` 的带符号筛权同族 |
| `rank_sum` | `:207` | `Σ_{j ∈ Index z} (2j+3)²/2^{deg}·(2^{j+1}/α)^D ≤ 18/(2^K α^D)` | 二进分层的几何级数记账 |
| `log_power_le` | `:249` | `∀ᶠN, (log N)^k ≤ c·N^e`（`isLittleO_log_rpow_rpow_atTop`） | 现成的小工具 |
| `gain_power_local` | `:1477` | `B^{1−ε} ≤ (a²/128)(log B)²·B·density(forbidden T) w` | 筛密度 vs 幂节省的接口 |

**没有** Bombieri–Vinogradov / 特征切换 / 线性筛的**新**内容——这些全部来自上游 `Taskbce67`（`B13BilateralVaughanReduction`、`FareyInitialSieveLower`、`RoughFifthMass`）。

### 2.6 对我方 1+1 / 例外集 / 奇偶墙的意义

- **正面**：这是仓库里第一个把「**任意多项式对数模数 + 指定剩余类**」写进主定理的陈氏型结果。方法论上，掩码三件套（`affine_density` / `fourier_mask` / `l2_conv_bound`）正是把「`p ≡ a (d)`、`q ≡ b (d)`」塞进圆法/筛法而不损失幂节省的标准做法；我方若要 formalize 任何「带模数条件」的 1+1 / Linnik–Goldbach 子引理，可直接复用。
- **负面（与 9A-E1 / 10A-E6 同源）**：① 条件于 NSZ；② 结论是「陈素数（`Ω(p+2) ≤ 2`）之和」而非 1+1，**`2 → 1` 的那一步正是奇偶墙**；③ 节省 `δ ≤ 1/8` 相对于候选数 `X/d`，对全体偶数（`d = 1`）只是 `X^{1−δ}` 级别的例外集，**不触及逐点 1+1**；④ 没有任何新解析输入（闭包与三次版完全同构）。
- **登记**：不构成新死路，构成「**已核验的上游工具复用点**」——`l2_conv_bound` 与 `affine_density` 建议纳入我方 Track B 工具索引（§5 N1）。

---

## 3. `Conjectures.Cuts.Refutedc1688472446b3e54b1bbea3`（`b38e6fa`，13:53:41 CST）

> 文件 `lean/Conjectures/Cuts/Refutedc1688472446b3e54b1bbea3.lean`，**16,367 行**，sha256 `c6ced47e8e02e40e947edeba726b376d8bab3d9db13cf6ffbd3328b2604aad7c`；贡献者 @yanze6767；`Task desk run: 1796017719800861`；任务 `L-goldbach-cut-5ea8347b6c2f2f2dec16a20c`。import：`BinaryShiftExceptionUnion`、`FrontierSkirtPolylogModuli`、`ShortProgressionsMeanTheta`、`AnalyticLargeSieve`、`FiniteMajorPhaseReducedParseval`、`Mathlib`、`UnconditionalMinorFiveSixths`。

### 3.1 被反驳的命题（人读形式）

`theorem Conjectures.Cuts.Refutedc1688472446b3e54b1bbea3 : ¬ (… ∀ x14 : ℝ, 0 < x14 → ∃ x16 : ℕ, ∀ x17 ≥ x16, Even x17 → |(∫₀¹ (x12 x17 ∩ x13 x17).indicator (x6 x17) x20).re| ≤ x14 · x17)`（`:16366`），其中

| 记号 | 定义 | 含义 |
|---|---|---|
| `x1` | `if Nat.Prime x1 then log x1 else 0` | **素数对数权**（`θ` 型，不是 `Λ`） |
| `x3 N w t` | `Σ_{m ≤ N} w m · e(m t)` | 指数和 `S_N(t)` |
| `x4 N` | `(Nat.log 2 (N+2))²` | `Q = log₂²(N+2)` |
| `x5 N` | `{t : ∃ 1 ≤ q ≤ Q, c ≤ q, (c,q)=1, |t − c/q| ≤ Q/(qN)}` | **经典主弧**（`q ≤ log²N`，宽 `log²N/(qN)`） |
| `x6 N t` | `S_N(t)² · e(−N t)` | 哥德巴赫被积函数 |
| `x7 N` | `⌊N^{1/3}⌋` | `U` |
| `x8 N` | `256·U·Q` | 宽弧宽度分子 |
| `x9 N` | `q ≤ U`，宽 `Q/(qN)` | 「窄弧」（`q ≤ N^{1/3}`） |
| `x10 N` | `q ≤ U`，宽 `256·U·Q/(qN)` | 「宽弧」（`q ≤ N^{1/3}`，宽 `≍ N^{-2/3}log²N/q`） |
| `x11 N` | `q ≤ Q`，宽 `256·U·Q/(qN)` | 经典主弧的**加宽** |
| **`x12 N`** | `(x10 N \ x9 N) \ (x11 N \ x5 N)` | **冻结裙带**（frozen near skirt）：分母 `≤ N^{1/3}` 的宽弧去掉窄弧，再去掉经典主弧加宽的部分 |
| `x13 N` | `q ≤ U`，宽 `Q·N^{1/6}/(qN)` | 更大的包络（保证 `x12 ⊆ x13`） |

在文件内部，同一集合是 `frozenSkirt X`（`:12161`）：`((arcs U wide \ arcs U narrow) \ (arcs Q wide \ arcs Q narrow)) ∩ arcs U near`，积分是 `primeMaskFourier N n A := (∫₀¹ A.indicator (fun x => frozenWave N x ^ 2 * Ex (−n x)) t).re`（`:12763`，`frozenWave N = coefficientWave (range (N+1)) gridPrimeWeight`，`gridPrimeWeight p = if p.Prime then log p else 0`（`:9006`））。

**被反驳的命题 P**：`∀ ε > 0, ∃ K, ∀ n ≥ K 偶数, |primeMaskFourier n n (frozenSkirt n)| ≤ ε·n`——即「**冻结裙带上的哥德巴赫积分是 `o(n)`**」。

### 3.2 父 Cut 与被切断的路线

`lean/Conjectures/Cuts/Cutfdfa1293b57603c4da6bfd99.lean`（**18 行**，加入于 `72d8741` 02:16:22 CST）是一个 2 子题 Cut：

- **子题 1**（`h₁`）：**正是 P**（「绝对界：冻结裙带的近中心部分在 dx 上满足 `|积分实部| ≤ εn`（对每个 `ε > 0` 与充分大的偶数 `n`）」）；
- **子题 2**（`h₂`）：`∀ e n y, |y| ≤ e·n → −(e·n) ≤ y`（平凡）；
- **结论**：`−εn ≤ (∫₀¹ (x12 n ∩ x13 n).indicator (x6 n) x20).re`（单侧下界）。

**子题 1 被反驳 ⇒ 父 Cut 结论死亡。** 该父 Cut 在仓内**没有任何其他 Lean 消费者**（全仓 `grep` 仅在 `Refuted` 文件的注释里出现）；被反驳命题的文件头注明「The frozen proposition is the first premise of the project cut `Cutfdfa1293b57603c4da6bfd99`」。

### 3.3 反例成因（不是数值反例，而是两尺度矛盾）

`refutes_frozen_near_skirt`（`:16356`）= `frozen_near_exact_of_motion eventually_frozen_symmDiff_energy_le`，其中

1. **`eventually_frozen_symmDiff_energy_le`（`:16310`，无条件）**：`N ≤ X ≤ n ≤ 2N`、`n − X ≤ packetBlockLength N = ⌊N^{9/10}⌋`、`movingSkirtCutoff X = movingSkirtCutoff n`（`= log₂²(·+2)`，即 `n` 与 `X` 落在同一对数二进层）时，**对称差的能量** `primeMaskEnergy N ((frozenSkirt n \ frozenSkirt X) ∪ (frozenSkirt X \ frozenSkirt n)) ≤ ε·N`——「裙带在块内几乎不动」。证明把对称差分解为内领、帽管、小外、大外四部分，各用格点 Parseval / 素数对数波冻结 / Vaughan 恒等式 / Bezout 互素性逐块控制。
2. **`frozen_near_exact_of_motion`（`:14296`）**：`hMove → ¬P`，证明为 `not_frozenSkirt_small_of_moving`（`:14245`）。
3. **`not_frozenSkirt_small_of_moving`（`:14245-14286`）** 的四步矛盾：
   - **(a) 冻结靶**（`eventually_exists_frozen_target_of_tail`，`:13148`）：由 primorial 尾引理，存在 `η > 0`，对 `N = 3·2^k` 存在 `X, n`（`N ≤ X ≤ n < X + N^{9/10}`、`n ≤ N + Δ ≤ 5N/4`、偶、`movingSkirtCutoff X = movingSkirtCutoff n`），使 **`η·N ≤ primeMaskFourier N n (frozenSkirt X)`**——用 `X` 处的裙带几何、`n` 处的目标，积分 `≍ N`。
   - **(b) 换掩码**：由 (1) 的 `hMove` 与 `abs_primeMaskFourier_change_mask_le`（`:14171`，`‖F(A) − F(B)‖ ≤ energy(A Δ B)`），把 `frozenSkirt X` 换成 `frozenSkirt n`，只损失 `εN`。
   - **(c) 换波**：由 `eventually_abs_primeMaskFourier_change_wave_le`（`:14192`），把截断 `N` 换成 `n`（`n ≤ N + packetTotalLength N`），只损失 `16N/log⁸N ≤ εN`。
   - **(d)** 于是 `primeMaskFourier n n (frozenSkirt n) ≥ ηN − 2εN > ε·n`（`ε := η/8`），与 P 矛盾。
4. **(a) 的来源 = primorial 除数质量尾**：`primorial_tail_for_frozen_spine`（`:14237`）⟸ `eventually_logarithmic_primorial_tail`（`:14142` / 一般形式 `:10127`）：
   `∃ c > 0, ∀ᶠ N, c·divisorMass P ≤ tailMass P (log N)⁴`，`P = primorial((log N)^{1/10})`，`divisorMass P = Σ_{d | P} 1/φ(d) = P/φ(P)`，`tailMass P r = Σ_{d | P, d > r} 1/φ(d)`。
   配合 `eventually_spine_fourier_block`（`:10440`）——网格 `G = grid X H P`（`H = ⌊N^{9/10}⌋`）上**全圆周**的加权哥德巴赫卷积均值 `≥ (1−ε)·N·P/φ(P)`——与 `eventually_frozenSkirt_complement_mean_le`（`:12851`）——**裙带补集**的均值 `≤ (N+1)·lowDivisorMass P ⌊log⁴N⌋ + εN`——得 `primeMaskMean N G (frozenSkirt X) > (c/2)·N`（`:13223 hFpos`），再取网格中的一点 `n`。
   **机制一句话**：对 `n` 为 primorial `P` 的倍数的情形，奇异级数 `𝔖(n) ≈ P/φ(P)` 的质量分布在 `P` 的**全部**除数 `q | P` 上（每个贡献 `1/φ(q)`）；`1/φ` 加权测度下典型除数 `≈ y = (log N)^{1/10}`，但**超过 `log⁴N` 的除数仍占一个正比例**——这些 `q`（`log⁴N < q ≤ P ≪ N^{1/3}`）的几何位置**恰好全部落在冻结裙带里**（宽弧 `q ≤ U` 减去窄弧，且不在经典主弧加宽部分内），所以裙带积分 `≥ cN/2`。

### 3.4 闭包与依赖

- **17 模块 / 205,042 行（扫描口径）/ 207,098 行（真实）**，0 缺失，**0 禁用构造**，`#print axioms` 0 次。
- 目标文件自身 16,367 行（845 个顶层声明）；`refutes_frozen_near_skirt` 在**文件内可达 455 个声明**，跨模块可达 **3,108 个声明**（`ShortProgressionsMeanTheta` 832、`EstermannAlmostAllPolylog` 432、**`FrontierNoSiegelZero` 382**、`MajorFixed144` 243、`UnconditionalMinorFiveSixths` 189、`BinaryShiftExceptionUnion` 149、`BinaryShiftShortMixedEnergy` 147、`DynThinWindowExceptions` 102、`FixedModulusZeroClassSquare` 63、`FrontierSkirtPolylogModuli` 32、`B13BilateralVaughanReduction` 23、`AnalyticLargeSieve` 14、`ThreeQuartersExceptionalDirichletWindows` 3、`FiniteMajorPhaseReducedParseval` 1；`ContinuousParseval` / `FareyHyperbolaRectangles` **0 可达**——即「头文件 import 了但主定理不消费」，与 Wave 10A 的审计注意一致）。
- **NSZ 承重链（in-file 11 跳，跨 1 个文件）**：
  `refutes_frozen_near_skirt:16356 → frozen_near_exact_of_motion:14296 → not_frozenSkirt_small_of_moving:14245 → eventually_exists_frozen_target_of_tail:13148 → eventually_frozenSkirt_complement_mean_le:12851 → eventually_highExcludedCollars_energy_le:11792 → eventually_high_denominator_collar_energy_le:11625 → eventually_primorial_unit_prime_log_prefix_le:11522 → eventually_prime_log_interval_error_small_log_modulus:8536 → prime_log_interval_error_in_rectangular_height:489 → twisted_mangoldt_error_in_rectangular_height:345 → primitive_low_gap:24`（`:30`：`obtain ⟨cReal, hRealPos, hReal⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`）。
  `primitive_low_gap` 是「有界高度零点分类 + 二次 Dirichlet 零点间隙 ⇒ 本原非主特征零点实部 `≤ 1 − c/log(2qT)`」，正是后续 `twisted_mangoldt_error_*`（素数对数权在短区间/矩形高度上的误差）的输入。
- 外部（非闭包）引用样本：`OAI.SiegelZeros.WeightedTorusJets.dirichletRealZeroBound_proof`、`OAI.Ostmann.{PrimitiveComplexCharacter, ComplexZeroEnumeration.count, V1, V1n, Vm6}`、`Vta.V10u`、`OAI.Problem337.Vaughan`、`OAI.LargePrimeGaps`、`Conjectures.Goldbach.{TwistedGoldbachSingularSeries, ShiftPairSieve.Foundation, PacketRationalPeakExcess_aux}`。

**判定**：这是一个**形式上零假设、实质条件于 NSZ 的反驳**。即「裙带 `o(n)` 为假」只在「无 Siegel 零点」成立时被证出。

### 3.5 我方独立数值复核（`work/scripts/primorial_tail_check.py` → `work/audit/primorial_tail_check.txt`）

`parity_auditor.py` 不适用（这不是筛的下界/奇偶问题，而是奇异级数尾的圆法问题）；改做**精确有理 + 对数空间 DP + 鞍点（Chernoff）估计**三层复核：

**(A) 精确有理（小 primorial）**：`y = 10…70`（`π(y) ≤ 19`）时 `B = y^{40} > P`，尾为空（`tail/M = 0`）——引理是「最终」陈述，小 `y` 无信息。

**(B) 对数空间 DP（`h = 0.02` 桶宽）+ 鞍点估计**，测度 `w(d) = 1/φ(d)/M`（等价于每个素数 `p | P` 以概率 `1/p` 独立选入）：

| `y` | `π(y)` | `log B = 40 log y` | `E[log d]` | `std` | `z` | `log₁₀(tail/M)` DP | `log₁₀` 鞍点 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 300 | 62 | 228.15 | 4.44 | 3.68 | 60.8 | −88.20 | −80.89 |
| 500 | 95 | 248.58 | 4.94 | 4.06 | 60.0 | −81.71 | −79.85 |
| 1,000 | 168 | 276.31 | 5.61 | 4.57 | 59.2 | −78.34 | −76.46 |
| 2,000 | 303 | 304.04 | 6.29 | 5.08 | 58.6 | −76.51 | −74.62 |
| 5,000 | 669 | 340.69 | 7.20 | 5.76 | 57.9 | −75.25 | −73.35 |
| 10,000 | 1,229 | 368.41 | 7.89 | 6.27 | 57.5 | **−74.70** | −72.80 |

（`y = 200` 时 `θ(200) = 188.6 < 40 log 200 = 211.9`，尾为空；DP 给 `−inf`，鞍点估计失效。）

解析极限：`t* ≈ c*/log y`，`c*` 解 `40c² = e^c(c−1)`（`c* ≈ 5.61`），率 `I → 40c* − e^{c*}/c* ≈ 175.2`，即 **`tail/M → e^{−175.2} ≈ 10^{−76.1}`**——与 DP 趋势一致（DP 在 `y = 10⁴` 给 `10^{−74.7}`，鞍点给上界 `10^{−72.8}`）。

**(C) 具体 primorial `n` 的奇异级数尾**（精确有理）：`M = Σ_{q | n} 1/φ(q)` 与 `𝔖(n) = 2C₂∏_{p|n,p>2}(p−1)/(p−2)` 之比 `M/𝔖` 从 `1.0355`（`n = 210`）单调降到 `1.0056`（`n = 7420738134810`），**验证「`Σ_{q | n} 1/φ(q)` 就是奇异级数的主项」**；小 `n` 时 `log²n > n`，故「经典主弧」包含全部除数（`L₂/M = L₄/M = 1`），**只有进入 `y ≥ 250`（即 `log N = y^{10} ≥ 10^{24}`）的渐近区，尾才是非空的**。

**(D) 适用区间**：`y = (log N)^{1/10} ≥ 250 ⟺ log N ≥ 9.5×10²³`。也就是说，这条「反驳」的全部内容都发生在 `N ≥ exp(10²⁴)` 之外——与形式化生态里其他渐近陈述一样，**没有任何可计算的数值足迹**。

### 3.6 定性判定

- **被反驳命题 P 确实是假的**（在 Lean 接受的证明意义下，且条件于 NSZ）：存在 `c > 0`（数值上 `c ≈ 10^{−75}`），使沿 `N = 3·2^k` 的 primorial 网格，裙带积分 `≥ (c/2)·N`。
- **但「假」的幅度是天文小常数**：`c/2 ≈ 10^{−76}`。换言之：
  - ✅ 真命题：`裙带积分 ≤ C·n`（`C` 为某固定常数，`C ≈ 1`）；
  - ❌ 假命题：`裙带积分 = o(n)`（被 `10^{−76}·n` 杀死）；
  - ❌ 同样假：`裙带积分 ≪ n/log^A n`（任何固定 `A`，因为 `10^{−76}` 是常数而 `log^A n → ∞`）。
- **这是一类新的伪命题类型**：「`∀ε > 0` 的 `o(·)` 陈述，被一个正比于主项但系数天文小的贡献杀死」。它与奇偶墙无关（不是筛的符号问题），而是**奇异级数在 primorial 目标上的尾**问题；它也解释了为什么「经典主弧 `q ≤ log^B N` 捕获全部主项」这句话对 `ω(n) → ∞` 的 `n` 只能以「误差项带 `2^{ω(n)}` 因子」的形式成立（`Σ_{q > Q} μ²(q)|c_q(n)|/φ(q)² ≪ Q^{-1+ε}Σ_{d | n} d^{1−ε}/φ(d)`，对 primorial `n` 该界 `≈ Q^{-1}2^{π(y)}` 无用，而真值是 `≈ e^{−175}·𝔖(n)`）。

### 3.7 沉淀（→ DEAD_ENDS §26）

- **11A-E1**：「冻结裙带（`q ≤ N^{1/3}` 的宽弧去掉窄弧）上的哥德巴赫积分是 `o(n)`」——**假**（`b38e6fa` 形式化反驳，条件于 NSZ）；反例机制 = primorial 除数质量尾；**幅度 `≈ 10^{−76}·n`**，无实际影响，但对「`∀ε` 极限陈述」是致命的。
- **11A-E2**：「`Refuted` Cut 的反驳是无条件的」——**不成立**：11 跳链到 `FrontierNoSiegelZero`。
- **11A-N1**（正面）：primorial 尾质量的三层独立数值复核（精确有理 / 对数空间 DP / 鞍点），给出 `tail/M → e^{−175.2}` 的解析极限与 `c ≈ 10^{−75}` 的可用常数；脚本 `work/scripts/primorial_tail_check.py`（纯标准库）可一键复跑。

---

## 4. `9ed9c82`（12:37:58 CST）：a-和 Ramanujan 工具 + 主弧全展开

> commit `9ed9c822035ad49ca0111e484483a52868afcb36`，作者 lifesize1，`3 files changed, 775 insertions(+), 6 deletions(-)`：`lean/Conjectures/Goldbach/ResidueASumRamanujan.lean`（286 行，sha256 `037a7979f32de152d…`）、`lean/Conjectures/Goldbach/MajorArcTotalExpansion.lean`（453 行，sha256 `479971c70d9432a2…`）、`research/notes/goldbach-import-tools-2026-11-29.md`（+42/−6）。

### 4.1 `ResidueASumRamanujan`（286 行）

- **定义**：`pairTerm n q a r s u β := E(r a/q)·E(s a/q)·(Sres n q r u β · Sres n q s u β · E(−nβ))`（`:43`）；`aSum n q u β := Σ_{a ∈ range q, (a,q)=1} Σ_{r<q} Σ_{s<q} pairTerm`（`:49`）。
- **定理**：
  - `pairTerm_phase`（`:55`）：`E(ra/q)E(sa/q) = E((r+s)a/q)`——**三角恒等式**；
  - `sum_phase_eq_cR`（`:67`）：`Σ_{a ∈ (ℤ/q)*} E(k a/q) = cR q k`（`2 ≤ q`）——**Ramanujan 和的定义本身**（`cR` 来自 `RamanujanSumBasics`（`eaea817`，11:05）：`cR q k = Σ_{a ∈ Icc 0 q, (a,q)=1} E(a k/q)`；因 `Icc 0 q` 含 `0` 与 `q` 两个与 1 互素的元素，**`cR 1 k = 2`**，故带 `2 ≤ q` 假设，`q = 1` 由 `aSum_one`（`:228`）单独处理）；
  - `aSum_eq_ramanujan`（`:80`）：`aSum = Σ_{r,s<q} cR q (r+s)·Sres_r·Sres_s·E(−nβ)`；
  - `aSum_diag`（`:98`）：拆成对角 `r = s`（算术因子 `cR q (2r)`）与非对角 `s ≠ r`；
  - `sum_S_sq_phase_eq_aSum`（`:137`）：`Σ_{a ∈ red} S(a/q+β)²·E(−nβ) = aSum`——把「平方指数和的 a-和」接到模型上；
  - **上界全部是三角不等式**：`norm_aSum_le_of`（`:155`，任给 `‖cR q k‖ ≤ C`）、`norm_aSum_le_totient`（`:191`，`‖aSum‖ ≤ φ(q)·(Σ_r ‖Sres_r‖)²`）、`norm_aSum_le_sum_cR`（`:198`）、`norm_diag_le`（`:211`，`≤ φ(q)·Σ_r ‖Sres_r‖²`）。
- **判定**：**纯恒等式 + 三角不等式**。没有奇异级数的显式计算（没有 `Σ_q μ(q)/φ(q)²` 之类的和，没有 `c_q(n)` 的求和），**非对角项没有任何抵消**——模块 docstring 与研究笔记都明说（「这里只做了三角不等式，非对角项**没有证明抵消**——真正的节省需要对 `r` 的正交性或双线性估计，本模块不提供」）。**不是新数学**：`Σ_{a ∈ (ℤ/q)*} e(ak/q) = c_q(k)` 是 Ramanujan 和的定义；`c_q(1) = μ(q)`、`|c_q(k)| ≤ (q,k)` 等性质在同日的 `RamanujanSumBasics` / `RamanujanSumBounds`（`d560cb8`）里。

### 4.2 `MajorArcTotalExpansion`（453 行）

- **定义**：`resIntegrand n u q a β := E(−n a/q)·Σ_{r,s<q} E(ra/q)E(sa/q)·(Sres_r β·Sres_s β·E(−nβ))`（`:51`）；`classMass n q r u := Σ_{k ≤ n, k ≡ r (q)} |u k|`（`:58`）。
- **定理**：`arc_residue_model`（`:72`，单弧平移换元）、`sum_residue_eq_sum_fU`（`:83`）、**`majorU_eq_residue_sum`（`:103`）**——主弧积分 `majorU n u`（`Q n = log₂²(n+2)`，`WeightArcSplit:13`）**精确地**等于各 `q ≤ Q`、`a ∈ redRange q` 上剩余类展开的区间积分（裁剪弧 `[arcLo1 − a/q, arcHi1 − a/q]`）；`sum_unclipped_residue_eq`（`:125`）——未裁剪版 = `majorU` + 两个边界积分 `[−Q/n, 0]` 与 `[1, 1+Q/n]`；`norm_sum_unclipped_residue_sub_majorU_le`（`:140`，`≤ 2Q/n·(Σ|u|)²`）；范数界 `norm_resIntegrand_le`（`:199`）、`norm_arc_residue_le_width` / `_clipped`（`:226` / `:244`）、`norm_majorU_le_class`（`:275`）、`norm_majorU_le`（`:306`）、`norm_majorU_le_clipped`（`:315`）、**`norm_majorU_le_arc_count`（`:323`）：`‖majorU n u‖ ≤ 4Q²/n·(Σ_{k ≤ n}|u_k|)²`**。
- **判定**：**精确恒等式 + 弧长 × ℓ¹ 质量的平凡界**。`‖majorU‖ ≤ 4Q²L²/n`（`L = Σ|u|`）对素数对数权给出 `≈ 4Q²n`，不依赖任何相消；按类质量保留结构的版本在总量上与 `L²` 版本相同（`classMass_double_sum`，`:299`），模块 docstring 自己指出这一点。**不含奇异级数、不含主弧渐近、不含任何非平凡估计**。

### 4.3 闭包

两模块联合闭包：**8 模块 / 2,451 行（扫描口径）**，外部依赖**只有 Mathlib**，**0 禁用构造**，0 缺失：`ResidueASumRamanujan`（248）、`MajorArcTotalExpansion`（405）、`RamanujanSumBasics`（483）、`MajorArcResidueModel`（238）、`MajorArcResidueSplit`（187）、`MajorArcLocalModel`（626）、`WeightArcSplit`（128）、`CircleCoefficient`（136）。**无条件、自包含的纯工具**（与 Wave 9A-N1 / 10A 的工具模块同类）。

### 4.4 判定与文档瑕疵

- **判定**：`9ed9c82` = **工程重构 + 经典恒等式的形式化打包**；**不是**非平凡的主弧奇异级数，也**不是** Ramanujan 和的新工具。真正的「Ramanujan 和工具」是同日上午的 `eaea817`（`RamanujanSumBasics`：`c_q(1) = μ(q)`、除数展开、周期性）与 `d560cb8`（`RamanujanSumBounds`：`|c_q(k)| ≤ (q,k)`、乘法性、素数幂显式值）——但即便这些也只是教科书内容。
- **迁移判定**：对我方 `signed_divisor_sieve_lab.py` / `hlc_z_conjugacy_lab.py` / `kloosterman_fraction_budget.py` 的预算符号 **0 处改变**（与 Wave 10A 对 `d560cb8` 的判定一致）。
- **文档 off-by-one**：commit message「The research note lists all twenty-three tool modules」与笔记正文「二十三个 / Twenty-three」**与实际不符**——`research/notes/goldbach-import-tools-2026-11-29.md` 的模块表格在 `9ed9c82` 前有 **22** 行、`9ed9c82` 后有 **24** 行（英文列表编号到 24）。纯文档瑕疵。

---

## 5. 本轮新死路 / 发现（已追加至 `DEAD_ENDS_AND_EXPLORATIONS.md` §26）

| ID | 路线 | 结论 | 证据 |
|---|---|---|---|
| **11A-E1** | 「冻结裙带（`q ≤ N^{1/3}` 的宽弧去窄弧）上的哥德巴赫积分是 `o(n)`」（父 Cut `Cutfdfa1293b57603c4da6bfd99` 子题 1） | **假**（`b38e6fa` 形式化反驳）。机制：primorial `P = ∏_{p ≤ (log N)^{1/10}} p` 的 `1/φ` 加权除数质量 `P/φ(P)` 中，分母 `> log⁴N` 的部分占正比例 `c ≈ 10^{−75}`（我方 DP：`-74.7` @ `y=10⁴`；解析极限 `e^{−175.2}`），这些弧全在裙带内 ⇒ 裙带积分 `≥ (c/2)N`。**幅度天文小、逻辑致命**；`≪ n/log^A n` 同样为假；真命题是 `≤ C·n` | ⚫ Lean 源码 + ⚫ 精确有理 / 对数空间 DP / 鞍点三层复算 |
| **11A-E2** | 「`Refuted` Cut 的反驳是无条件结论」 | **不成立**：11 跳链到 `primitive_low_gap:24` → `FrontierNoSiegelZero`（`:30` 真实 `obtain`）；闭包 17 模块 / 207,098 行，`FrontierNoSiegelZero` 可达 382 声明 | ⚫ 跨模块 `dep_trace` |
| **11A-E3** | 「`ChenPrescribedProgressions` 是 100% 无条件 / 带来新的解析输入」 | **前半不成立、后半不成立**。零假设形参但 11 跳链到 NSZ；闭包与 `ChenSparseCubicTargets` **同一组 10 个上游模块**（真实 176,646 行），**零新解析**；`δ = κ/2 ≤ 1/8`；`2 → 1` 的奇偶墙原样存在 | ⚫ 闭包扫描 + 跨模块 `dep_trace` |
| **11A-N1**（正面） | **指定等差数列掩码三件套**：`affine_density`（AP 上的筛密度精确公式）、`fourier_mask`（`FourierBound` 对 `n ≡ r (d)` 的传递）、`l2_conv_bound`（`sup|Σ u e(nx)| ≤ M ⇒ Σ_T (u∗g)(T)² ≤ M²Σ g²`） | 全部无条件、纯组合/傅里叶，可直接用于我方 Linnik–Goldbach / B13 / 带符号筛的「指定模数」版本；**不改变任何预算符号** | ⚫ 源码 `:95-388` |
| **11A-N2**（正面） | **primorial 尾质量的三层独立复核** + 「`∀ε` 极限陈述的脆弱性」教训 | 给出 `c ≈ 10^{−75}` 的可用常数与 `e^{−175.2}` 的解析极限；新伪命题类型入图谱（「被天文小常数杀死的 `o(·)`」） | ⚫ `work/scripts/primorial_tail_check.py` |
| **11A-N3**（正面） | **第 11 轮巡检的可操作情报** | ① Visio PR #17 首次给出「全库构建 + 公理 + 内核回放」全通过的第三方复现；② PR #18 给出无条件有限证书 `1+4` 到 `4.352×10¹⁹`、`1+14` 到 `4.56×10⁶⁵` 与纯 GRH 全体偶数 `1+4`；③ `goldbach-proofs` issue #6797 给出 `L-goldbach-mertens-mid-range-bjv16` 的反例 `x = 22026.5`（与我方 Mertens 线同族）；④ 我方 hub 于 13:34 CST 公开；⑤ arXiv 闭馆系感恩节长周末，下一公告预期 12-01 09:00 CST；⑥ `polymath8b.wordpress.com` 已被 WordPress 接管 | 🟢 HTTP 抓取 + 🟢 API |

---

## 6. 复现方法

```sh
# 1) 克隆（短路径，结束后清理）
git clone --depth=80 -c core.longpaths=true -c core.autocrlf=false \
  https://github.com/CGandGameEngineLearner/goldbach-proofs C:/temp/w11a_gp

# 2) 闭包扫描（3 组）
python -I work/scripts/closure_scan.py C:/temp/w11a_gp work/audit/closure_chen_prescribed.json \
  Conjectures.Goldbach.ChenPrescribedProgressions
python -I work/scripts/closure_scan.py C:/temp/w11a_gp work/audit/closure_refuted.json \
  Conjectures.Cuts.Refutedc1688472446b3e54b1bbea3
python -I work/scripts/closure_scan.py C:/temp/w11a_gp work/audit/closure_ramanujan_tools.json \
  Conjectures.Goldbach.ResidueASumRamanujan Conjectures.Goldbach.MajorArcTotalExpansion
python -I work/scripts/show_closure.py work/audit/<closure>.json C:/temp/w11a_gp

# 3) 依赖追链（跨模块）
python -I work/scripts/closure_dep_trace.py C:/temp/w11a_gp work/audit/closure_chen_prescribed.json \
  Conjectures.Goldbach.ChenPrescribedProgressions.dyadic_of_boxes_mod nonprincipal_log_region
python -I work/scripts/closure_dep_trace.py C:/temp/w11a_gp work/audit/closure_refuted.json \
  Conjectures.Cuts.Refutedc1688472446b3e54b1bbea3.refutes_frozen_near_skirt primitive_low_gap
#    文件内追链（Refuted，845 个声明 → 455 可达）
python -I work/scripts/dep_trace.py C:/temp/w11a_gp/lean/Conjectures/Cuts/Refutedc1688472446b3e54b1bbea3.lean \
  refutes_frozen_near_skirt primitive_low_gap

# 4) primorial 尾质量复核（纯标准库，~3 分钟）
python -I work/scripts/primorial_tail_check.py work/audit/primorial_tail_check.txt

# 5) 巡检抓取与解析
bash work/scripts/fetch_patrol.sh  work/net
bash work/scripts/fetch_patrol2.sh work/net
python -I work/scripts/parse_patrol.py  work/net work/audit/patrol_digest.md
python -I work/scripts/parse_patrol2.py work/net work/audit/patrol_digest2.md
```

**未做 / 局限（如实记录）**：L2 构建（`lake build` / `#print axioms`）本轮未跑；arXiv 5 组定向查询被 429/503 限流未取得；Lean Zulip 需登录、本轮未取得数据；`9ed9c82` 两模块的 `lake build` 未复核（闭包静态扫描 0 禁用构造）；Refuted 的数学正确性只做了 L1（命题转写）+ 关键算术输入的数值复核，未做 L2 内核回放。
