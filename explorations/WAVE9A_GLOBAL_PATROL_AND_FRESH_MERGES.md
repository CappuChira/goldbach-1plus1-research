# Wave 9A：11:20 全网广度深潜巡检 × `goldbach-proofs` 三新合入定理 L1+L3 审计 × Visio `v2.1.2-interim` 审计

> 作业 `job_f889692e_att_1`（MiniMax-M78 max）· 2026-11-30 11:20–12:20 CST
> 契约 `research_hub/contracts/wave9a.md`（rev 2）· 死路 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §22 · 巡检记录 `NEWS_WATCH.md`
> **全程只读**：三大受保护仓 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work` **一字节未动**（未 `fetch`、未 `checkout`、未 `reset`）。审计用临时克隆 `C:/temp/w9a_gp`（`goldbach-proofs`，`--depth=50 -c core.longpaths=true -c core.autocrlf=false`）与 `C:/temp/w9a_visio`（`buchstab-switching`，`--filter=blob:none --no-checkout`）。
> **本轮未跑任何 `lean` 命令**（无 L2 构建），因此全部结论是 **L1（命题保真）+ L3（源码闭包/禁用构造/公理入口）** 级别；L2 一律标注「未做」。

---

## 0. TL;DR（十五条）

1. **`ChenSquareTargets` 不是无条件定理**。它的 15 模块 / 176,865 行闭包里含 `Conjectures.Goldbach.FrontierNoSiegelZero`（8,963 行，sha256 `bdc406db680a0d18…` = Wave 7A/8A 已审计的**同一份文件**），且在 `Taskbce6…:17873` 被 `nonprincipal_log_region` **真实消费**（`obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`），并沿 11 步链上溯到 Cut 的第 4 个子任务。**结论：暗含「无 Siegel 零点」前提，不是 100% 无条件。**
2. **`ChenOppositeShifts` 直接依赖 `FrontierNoSiegelZero`**（头文件第 4 行 import，`:916 quadratic_gap_at_level` 真实消费），并沿 14 步链从主定理上溯可达。**头文件所述属实**。
3. **`B22ExtendedExteriorReduction` 是本轮唯一完全干净的成果**：8 模块 / 44,475 行闭包，**0 禁用构造、0 公理、0 `GRH` 字样、0 `FrontierNoSiegelZero` 字样**，外部依赖只有 Mathlib。它是一条**纯归约引理**（把 B22 的外弧积分从冻结截断 `Q=⌊n^{1/3}⌋` 推广到整段 `D ∈ [n^{5/12}, n^{2/3}/L⁸]` 并允许截断权 `v`），**不含任何新的解析内容**——全部解析输入来自上游 `Taskec8c…`。
4. **四个可复用工具模块全部无条件且自包含**（各自只 `import Mathlib`）：`B13BilateralVaughanReduction`（10,029 行，**B13 Type-II 单元的双边 Vaughan 归约等价定理，弧参数与我方 Wave 3/7A/8C 的 B13 硬核同一组**）、`BinaryShiftShortMixedEnergy`（3,545 行，**「素数 + 2 的幂」短区间二阶矩 `Σ_{m∈[X,X+H)} #{e : m−2^e 素}² ≤ C·H`，`H ≥ X^{3/4}`——直接对应我方 Linnik–Goldbach 线的「二进峰」分析**）、`QuarticSquareSlice`（944 行，**对角尺度四阶幂三重碰撞界 `≤ C M^ε|A|³`——我方此前没有的工具**）、`FiniteMajorPhaseReducedParseval`（114 行，精确离散 Parseval）。**可直接引入我方 B13 / Linnik–Goldbach / 例外集工具链而不拖入 `FrontierNoSiegelZero`。**
5. **`dyadic_shell_bound`（二进壳缩减）是本轮最有价值的可迁移引理**：把「每壳代价 `scale·(length/a + b²/a)`」在可加壳上求和后**把二次项 `b²` 降为线性的 `8·hi`**。它正好治我方 B13 外弧/分母区间记账的「分母上界二次」病；但**它只给对数级节省，开不了 B13 硬核格**（与 Wave 8C「硬核 0/3,066 格」结论一致）。
6. **`ChenSquareTargets` 的核心新工具是 `large_quadratic_convolutions`（二次值域上的四阶矩大筛）**：`H⁴·|A|² ≤ C·X^ε·M²·(Σu²)·(Σv²)²`，其中 `A ⊆ {t ≤ X : 6t²+4 未被覆盖}`。**该技法不能迁移到 1+1**：它买到的幂节省完全来自目标集在 `[1, 6X²+4]` 中的**稀疏性**（密度 `X^{-1}`）；1+1 的目标集是全体偶数（密度 1），同样的四阶矩界等价于原问题。
7. **Visio 契约前提需更正**：`main@bf1bf3f` 只合并了 **PR #13（CarinaNebula18131）** 一份复现报告；**PR #9（Lucifer-St）仍是 open 草稿，PR #10（Qmhou）/ #11（NSWDMO）/ #12（jianchang167）已 closed 但 `merged=false`**。四份都是**部分复现**，无一完成全量构建。
8. **Visio 上午真正的新内容是 `paper/ourproof-reproduction` 分支上的《Reproduction of the Contemporaneous Our Proof Certificate (in progress)》**（`93c4ab9` 加入 `paper/k2/main.tex` §`sec:ourproof-repro`）：**作者代码重放 22/104 个 run（覆盖 `43 ≤ log N ≤ 62`）+ 独立重实现 91 格（覆盖 `189 ≤ log N ≤ 269`，无缺口，最小余量 `0.00997`）+ 8 个测试格**。报告自己写明「不能检测作者代码与论文公式的不一致」「未重实现 `43–106`（二次权）与 `106–189`（作者最薄格）」「未重建作者的 Lean」「我方验证器是数值计算而非 Lean 证书」。
9. **Zenodo `24667774`（`10.5281/zenodo.24667774`，2026-11-30）上的 `main.pdf` md5 = `e48ce7b1dc0d3175…`，与仓内 `verification/v2/CHECKSUMS.md5` 锁定的 `356c50258c4af323…` 不一致**——因为发布用的是 `paper/ourproof-reproduction` 分支**重编译后**（含复现小节）的 PDF，而锁文件仍钉在 `main` 上**不含该小节**的 PDF。`v2.1.2-interim` 标签的 `.zenodo.json` 其实已自曝「The bundled paper/k2/main.pdf predates this section」，但**实际 Zenodo 上传的 PDF 恰恰是新版**。这是复现卫生问题，不是数学问题。
10. **`ai4s-local` MCP 本会话连接失败（`CONNECTION_CLOSED`）**，AI4S `goldbach` 题池统计**本轮无法刷新**；按决策只读、不认领，本轮**未做任何 AI4S 交互**。
11. **⭐ 巡检最重要的发现：Wave 8B 的先验检索负面结论被推翻。** Zenodo **`10.5281/zenodo.24664004`**（**Andrew D. Droll**，created 2026-11-29T21:58:28Z，**早于 Wave 8B 检索**）就是 `29/225` 的公开预印本：《Goldbach's conjecture holds for all but $O(X^{0.129})$ even numbers up to $X$》，我方已下载 LaTeX 源逐字核对（`E(X) ≪_θ X^θ` 对每个 `θ > 29/225`；加性能量下界；`θ > 83/641` 的多表示；Kloosterman 假设 (eq:pkb) 给 `19/150`；**两个更锐指数 `0.128418` / `0.12366` 明确标为「证书公告，解析输入与转移仍待补」**）。**它就是 `goldbach-frontier` 的人类可读版**，且该仓 HEAD 已从 `5d25f215` 前进到 **`c4d6a49c12`（09:21 CST）**，仓内新增《Two primes and four powers of two》论文。**核心结论不变：整条链仍条件于 Alpöge 的未评审 Lean GRH。**
12. **MO Q501900 核验债关闭**：提问者 `tomos`，2025-10-21，**0 个回答**——「若已知 `ψ_χ(β) ≪ √x` 但 `a/q` 处仍只有 `√(qx)`，能得到什么？」**13 个月无人回答，是例外集关键路径上无人认领的槽位**。
13. **两条新的负面证据**：`tools/goldbach.py` 当前**拒绝 GRH 导入**（`ResearchSupport.GRH` "temporarily disabled"，闸住所有 GRH 条件性 desk 提交）；`goldbach-wide-signed-unconditional` **并不无条件**（需 `Re s > 7/8` 无零点，RH 不够，声明被退回）；Li–Liu 谱假设 `(R)` 在论文自身范围内被判定 **FALSE**。
14. **Zenodo `24664480`（Kishimoto，06:23 CST）是零点自由区轨道的障碍结果**：「Zeno-wall lemma」证明归纳式零点自由区延拓 + 零点间距控制**无法闭合**（所需下界被零点计数律证伪），附无 sorry 的 `ZenoWall.lean`。
15. **arXiv 本轮无信息量**：math.NT 最新提交停在 **2026-11-26T19:10:23Z**（四种方式交叉验证为 arXiv 侧闭馆，非网络问题），12 组定向查询全 0。**应在下一个公告边界后重跑。**

---

## 1. 全网广度深潜巡检（2026-11-30 11:20 CST · 第 10 轮）

> 本节由只读检索子代理执行（`curl` + 纯标准库 HTML 解析；Zulip 段改用无头浏览器内 `fetch`），**完整 833 行记录**见
> `workspaces/job_f889692e/job_f889692e_att_1/work/sweep/SWEEP_FINDINGS.md`（含每条查询的 HTTP 状态与原始落盘文件）。
> 子代理自述：`D:\hajimi\` 下**未做任何修改**（`git status` 与会话开始时逐字节一致），未克隆任何仓。

### 1.0 最重要的三条（会改变我方既有结论）

**(A) Wave 8B 的先验检索负面结论被推翻：29/225 已有公开预印本。**
Wave 8B（10:05 CST）记「`29/225` 在 arXiv 全文 / Zenodo / MathOverflow / GitHub / Lean Zulip **全部 0 命中**」。**该结论不成立**——Zenodo **`10.5281/zenodo.24664004`**（`conceptdoi 10.5281/zenodo.24664003`，**created 2026-11-29T21:58:28Z = 11-30 05:58 CST**，updated 22:14:56Z，早于 Wave 8B 的检索）：

- 标题：**《Goldbach's conjecture holds for all but $O(X^{0.129})$ even numbers up to $X$》**，作者 **Andrew D. Droll**，日期 29 November 2026；
- 摘要（我方下载 LaTeX 源逐字核对）：`E(X) ≪_θ X^θ` **对每个 `θ > 29/225 = 0.12\overline{8}`**；对固定 `k ≥ 1`、`ε > 0`，`[X,2X]` 中例外的**任意**子集 `A` 有**加性能量下界** `E_k(A) ≥ (#A)^{2k} X^{-(29/225+ε)}`（且 `E_k(A) ≤ κ(#A)^k ⟹ (#A)^k ≤ κ X^{29/225+ε}`）；`θ > 83/641` 时除 `O_θ(X^θ)` 个偶数外都有 `≥ n/(768000 log² n)` 个有序素数对；**显式调制 Kloosterman 和假设 (eq:pkb) 给出指数 `19/150`**；
- **「The formal deductions use Alpöge's theorem on Dirichlet L-function zeros and are verified in Lean 4」**；**「Theorems 1.1–1.3 carry no hypotheses, citing [Alpöge2026, GRHLean2026] at use」**；Lean **v4.33.1** + Mathlib + compact zero-line proof + PrimeNumberTheoremAnd；**「the public rebuild of 29 November 2026 compiled 6,675 default modules with zero failures or blocked modules and audited 117 declarations on `propext`, `Classical.choice`, `Quot.sound`」**（6,675 与 Wave 6C 记录一致）；
- **AI 声明**：「This paper is joint work of Andrew D. Droll with three AI systems: Claude (Anthropic), Gemini (Google) and GPT (OpenAI)… Claude Fable 5.2 and Claude Opus 5.5; Gemini 4 Carbon and Gemini 4 Neon; and GPT-6.2 Sol and GPT-6.2 Astra」，并写明「A claim made by one system was relied on only after a system from another family had refereed it」；
- **Remark「Announced rational certificate bounds」**：两个更锐目标**只是公告**——`θ > 64209/500000 = 0.128418`（6 阶证书 `d128418win.json`，2,143 表项 / 28,529 基胞腔 / 1,735,672 单形，用复合模数 Weil 界 + Pascadi Lemma 3.7）与 `θ > 6183/50000 = 0.12366`（7 阶证书 `last66c.json`，11,643 表项 / 45,307 基胞腔 / 2,030,921 单形，Kim–Sarnak `2θ_spec = 7/32` + Pascadi Cor 5.5 调制一致形式 + Lichtman Prop 5.2），并明确写 **「The analytic admissions and transfers needed for these targets remain to be supplied」**；
- **eq:pkb 的来历**：论文自述它是 Pascadi Cor 5.5（journal numbering）在 level `R`、cusps `∞,1`、`Z = Y_J = 1` 的形式，但**「The uniform `(1+|τ|)^7` comparison is a sketch」**，且「Theorem 1.4 takes the full uniform bound (eq:pkb) as its hypothesis」；
- Lean 形式化仓：`https://github.com/2batsloverandomartifactromps-dotcom/goldbach-frontier`（**就是 Wave 6C/7B/8B 审计的 `goldbach-frontier`**），另存档于 `10.5281/zenodo.24657046`。

**⇒ 我方 Wave 6C/7B/8B 的两条判断需要更新**：① 「29/225 无文献先例」**错**——有公开预印本 + 详细伴随稿（`goldbach-exceptional-set-detailed-proofs.pdf` 1.3 MB + 源码 zip）；② 「无可读证明」**部分解决**——论文与伴随稿现在在仓内（见 (B)）。**但核心结论不变**：整条链仍**条件于 Alpöge 的 Lean GRH**（Wave 6C/7A/8B 已定级为未评审），且两个更锐指数是**证书公告**而非定理——这与 Wave 8B 红队 ②③ 独立吻合。

**(B) `goldbach-frontier` 在 Wave 8B 审计之后又前进了 2 个提交，HEAD 已不是 `5d25f215`。**
`5d25f215`(11-29 21:52:42Z) → **`f18e18fa44`**(22:01:06Z，**Version 0.2.0: the two papers and the detailed companion are included**) → **`c4d6a49c12`**(11-30 01:21:15Z = **09:21 CST**，`Add a record of what the human author contributed`)。仓描述：「Lean 4 proofs of bounds for the exceptional set in the binary Goldbach problem: exponent 29/225 with no hypotheses, **two primes and four powers of two**, exact certificates」。另在 `f20c38d95d`(11-29 17:04:08Z) 加入论文 **《Two primes and four powers of two》**（`d6b3475063` 补 DOI）——**`K = 4` 的论文版**，正落在我方 Linnik–Goldbach 线上。License Apache-2.0，stars 0。**我方 Wave 8B 的 `5d25f215` 审计结论对 `c4d6a49c12` 是否仍然成立，本轮未复核**（应作为 P0 待办）。

**(C) 我方「K=6 / 无条件」线的两个负面新证据（子代理独立发现）。**
- **`tools/goldbach.py`（goldbach-proofs）当前拒绝 GRH 导入**：`ResearchSupport.GRH` 被标注 "temporarily disabled"，**所有 GRH 条件性 desk 提交被闸门挡住**（子代理在 `Kochimata-Sanae/grh-unconditional` 的记录中读到）。
- **`goldbach-wide-signed-unconditional` 并不无条件**：需要 `Re s > 7/8` 内无零点，**RH 单独不够**；从未提交，声明被**退回**（`yumehanab1/goldbach-wide-signed-unconditional`）。这与 Wave 6C 把它记为「诚实阶段归档」一致，但**「无条件」三个字是错的**。
- **Li–Liu 谱假设 `(R)` 在论文自身范围内被判定为 FALSE**（`N = 90014 / 90026 / 40022`），且 Prop. 3.5 常数由 `3/8` 更正为 `1/2`（`tokg-venv/goldbach-liu-structural`）；而**蕴含本身**被独立机器核验为有效（`AndrewHoSMU/Goldbach`，11-29 创建、19:35Z 推送——**该仓正是用户已确认的死路「山东大学 李嘉旻–刘建亚 路线」的尝试**，应归档为死路实例）。

### 1.1 arXiv `math.NT`

- **窗口内新条目：0。** 最高 ID `2611.36584`，最新提交时间 **2026-11-26T19:10:23Z**。子代理用四种方式交叉验证（`cat:math.NT` top-100、`/list/math.NT/{new,recent}`、`cs.LG`/`math.CO`/`math.PR` 的 `/new`、ID 二分），并确认**这是 arXiv 侧而非网络问题**（arXiv 边缘返回 `Date: Mon, 30 Nov 2026 03:40:58 GMT`，而 MO 最新问题 00:47Z、Zenodo 03:37Z、GitHub 03:46Z、rh-polymath Zulip 02:30Z 均在线）。**感恩节 + 周末闭馆**。
- 12 组定向查询（`all:Goldbach`、`all:"exceptional set"`、`all:"sieve" AND all:"parity"`、`all:"zero-free region"`、`all:"Siegel zero"`、`all:"Kloosterman"`、`all:"Type II"`、`all:"Linnik"`、`all:"Chen prime"`、`all:"almost prime"`、`all:"Bombieri-Vinogradov"`、`all:"Elliott-Halberstam"`）**全部 0 条** pub/upd ≥ 2026-11-26。
- **⇒ 本轮 arXiv 腿无信息量，应在下一个公告边界后重跑。**
- **窗口外但我方已知清单遗漏（登记，不算「新增」）**：**`arXiv:2606.05224` Li–Liu《Theorem (1+1.9)》**——这是 1+a 基线，与我方记录的 Zhu 1.73307 / Wave 5A 的 1.74695 / `Nero-17` 的 1.737365562 并列，需做一次 1+a 数值基线对账。

### 1.2 MathOverflow —— **Wave 8B 遗留核验债 Q501900 已结清**

| 项 | 值（子代理 HTTP 200 实测 + 我方独立复核 HTML） |
|---|---|
| 标题 | **What do know about the exceptional set in Goldbach under various hypothesis**（`nt.number-theory` + `analytic-number-theory`） |
| 提问者 / 时间 | `tomos`（uid 110603），**2025-10-21T16:12:12Z**；最后活动 2025-10-22T13:32:05Z |
| **回答数** | **0**（2 条评论，均为标签礼节） |
| 内容 | 逐字就是 Montgomery–Vaughan §18.3「conditional estimates」的问题：GRH 下例外集 `≲ √x` 来自 `ψ_χ(β) ≪ √x(1+√(βx))` (1)，而期望是 `ψ_χ(β) ≪ √x` (2)；(1) 给出 `a/q` 处素数指数和 `≪ √(qx)`；MV 说若能得 `≪ √x` 则例外集「essentially bounded」。**问：若已知 (2) 但 `a/q` 处仍只有 `√(qx)`，能得到什么？** |
| **我方判定** | ✅ **核验债关闭**。该问题**在例外集关键路径上，13 个月无人回答**——是一个**无人认领的槽位**。我方 Wave 8B 记的「MO 被 WebFetch 拦截」现已有解：`mathoverflow.net/api/…` 与 `/2.3/` 均 **404**，须用 `api.stackexchange.com/2.3`（子代理已验证 HTTP 200） |
| 窗口内新问题 | **0**（`api.stackexchange.com/2.3` 多组查询） |

### 1.3 Zenodo（窗口 = created/modified ≥ 2026-11-29T10:00Z）

| 记录 | 作者 / 时间 | 内容 | 与我方的关系 |
|---|---|---|---|
| **`24664004`** ★ | Droll / 11-29 21:58Z | 见 §1.0(A) | **推翻 Wave 8B 先验负面结论** |
| **`24664480`** ★★ | Naoya Kishimoto / **11-30 06:23 CST** | 「帰納的無零点帯延長のゼノン壁補題」（Zeno-wall lemma）：**归纳式零点自由区延拓 + 零点间距控制无法闭合——所需下界被零点计数律证伪**；附 `ZenoWall.lean`，**无 sorry** | **我方零点自由区轨道的障碍结果**（与 6B-E5 / 8A-E1 的 NSZ 线、Wave 8C 的 Pintz–Althöfer「共同零点自由半平面」直接相关）。**应作为 P0 深审对象** |
| **`24659380`** ★★ | KenRui Lin / **v7.0.0**，11-29 18:15Z，concept `24630114` | 「On the Exceptional Set in the Binary Goldbach Problem **in Arithmetic Progressions of Arbitrary Modulus** under GRH, and Its Formalization in Lean 4」；**两天内 6 个 release**；自称 `6/13` 与 `5/11` Möbius–Kloosterman 界、截断乘积 `46/41 → 9/8 (+1/328)`、`h_* = 39/880`、**875 条审计定理** | 与我方 Wave 8C 的 Kloosterman 分数 / 模数解耦直接同题。**两天 6 个 release 的速度本身是风险信号**，应按小时轮询并做 L1 命题保真核验 |
| **`24665102`** ★ | Youssef Allouch / **v3**，11-30 00:35Z | 「The constant in Theorem 1.3 of Akeno's *Small gaps between Goldbach primes* can be taken to be **246**」——Akeno（arXiv:2508.02769）给 `H = 56,250,000`，本文给 **`H = 246`**；**不用 Akeno 的任何结果**，只用 BV / Siegel–Walfisz / Vinogradov 劣弧 / de la Vallée Poussin 零点自由区 / Goldston–Yıldırım；三个新成分：对 `N` 平均使 Parseval 给出任意 level < 1 的筛权渐近（Maynard–Tao 比只需 `M_{k,ε} > 4`）、单移动伴侣的单侧判据（**固定 50-元组，直径 246**，存在性用穷举搜索证明）、**新形状筛权（三乘积之和）**，`M_{50,1/25} ≥ 4.00164` 用精确整数与 ball 算术认证。v3 取代 v1（`H = 35,910`）与 v2（`H = 270`） | **正面可吸收**：`246` 恰是 Polymath 素数间隙界，也是 BV level 1/2 下方法的自然极限。「对 `N` 平均 + Parseval 拿筛权渐近」正是我方 Wave 8C **8C-E1 判死的「对 n 平均」**在**素数间隙**语境下的成功用法——**说明该技巧不是无效，而是对「几乎所有 N」的问题有效、对「每个 N」的问题无效**（与我方 8C-E1 的结论一致，但给出了正面对照） |
| **`24664893`** ★ | de Melo / 11-29 23:02Z | 「Major-arc fourth moments for short-interval Goldbach: a Type I/II reduction」：把短区间 Goldbach 均方界中**迫使 GRH 的主弧四阶矩障碍**隔离出来；主弧误差 `E = T − M` 的无条件假设可恢复 `G(X) ≪ X^{8/3+ε}`，从而对 `θ > 2/3` 的窗口给一致 L² 控制；**GRH 蕴含该假设**；Vaughan 恒等式分解，Type-I 对 `q ≤ X^{1/3−η}` 可容许，余项化为显式 Type-II 双线性型；**该双线性界未证，GRH 未去除**。伴随 `10.5281/zenodo.24593786` | 与我方 Wave 5B/6A 的二进峰 + 短区间 + 中央例外集桥接同题。**「主弧四阶矩是障碍」这个定位**与我方 Wave 8B 复核 frontier 的「主弧主项 + 弧高度」分解同构 |
| `24652278` | KenRui Lin / v5.0.0-route-k，11-29 13:01Z | 「Asymmetric Binary Goldbach with a Logarithmically Small Prime」 | 登记 |
| `24657317` | Michael Ross / 11-29 | 「A Pair-Credit Sieve Bound for Primes and Rough Semiprimes Between `P²` and `(P+2)²`」 | 与我方 Wave 8C 的「配对信用 / 带符号筛权」思路同名不同物，登记 |
| `24663574` | Kevin L. Merdy / 11-30 | 「The Cumulant Structure of the Weighted Singular Series for Translated Twin Prime Pairs」（另 `24573765` 11-27 同作者「A Weighted Singular-Series Asymptotic…」） | 与我方 Wave 6B 的「带扭奇异级数」相关，登记 |
| **Yi Yu 五连更新** | 11-29 17:25:1xZ = **11-30 01:25 CST** | `24658303/304/307/308/309/313` 同时更新；GRH 钉在 `9ddcda64…` | Wave 5A 已审计；**本轮只登记「批量更新」这一事实** |
| **`24604382`** ★ | 秦子泰（ORCID 0009-0004-5467-0074）/ **11-30 08:11 CST 修改** | 「Lean4-Formalized Unconditional Proof of the Strong Goldbach Conjecture 1+1 — Based on the Circle Method, von Mangoldt W…」——**声称无条件 1+1**。**只附 PDF + 132 MB `.rar`（「Chapters 1–14」），无任何内核检查的 1+1 定理**；自 10 月 1 日起第 5 次修订 | 🚩 **标记为「声称」，不是结果**。我方 Wave 4A/4B 的奇偶墙 No-Go（`c* ≈ 0.6556 < 1`、`exists_adversarial_nu_omega_two`）与 Wave 8C 的价格账本（差 27×–81×）**先验地**排除此类无条件 1+1；**不得作为事实引用** |
| `24648411` | Muzzini / 11-29 | 「Anatomy of a Counterexample to Goldbach's Conjecture…」 | 🚩 声称反例；与上条同理，登记为「声称」 |
| `24223955` | Xu, Yue / 11-28（11-29 15:56Z 更新） | 「A Strengthened Binary Goldbach Theorem」 | 登记 |
| `24626649` / `24593786` | de Melo / 11-28、11-27 | 「A Goldbach conjecture for odd squarefree semiprimes: evidence and open targets」/「Goldbach representations in short intervals: local singular series and a GRH mean-square bound」 | 登记（短区间均方界的伴随篇） |
| `24637836` | Junbo Tao / 11-28 | 「Short-Period Estimates and a Long-Period Remainder in a Zero-Free Region Problem for the Riemann Zeta Function」 | 零点自由区，登记 |
| `24628775` | Alan Daniyarov / 11-28 | 「Spectral Edge of Cumulative Farey Large-Sieve Matrix」 | Farey 大筛，登记 |
| `24603388` | Our Proof Project（Shen, Li）/ 11-27 | 「The global 1+2 Goldbach conjecture」 | **即 Visio §3.3 复现的对象**（Zenodo 24603388）✓ 交叉印证 |
| `24631100` | Luo, Song 等 / 11-28 | 「An Explicit All-Range Reduction for the Linnik–Goldbach Problem with Eighteen Powers of Two」 | Wave 4C 已知（Visio v3 K=18） |

### 1.4 Terence Tao 博客 / Polymath

- **窗口内新博文：0**（最新 2026-11-25T05:29:41Z《G.R.H. Polymath》）。
- **窗口外但重要**：`rh-polymath` Zulip（`https://rh-polymath.zulipchat.com`）**公开、活跃**（窗口内 40 条消息 / 9 个话题），且**零 Goldbach 内容**；Tao 2026-11-24 的客座博文**明确邀请子项目并示意可用化名发表**。⇒ **这是一个可用的、尚未被任何哥德巴赫团队占用的公开协作渠道**（与我方「每隔几小时检索新成果」的目标契合）。
- **BLOCKED**：`michaelnielsen.org/polymath1/*` 四种 URL 形式**全部 404**（wiki 已下线）；`polymathprojects.org` 最新博文为 2026 年 4 月，零 "goldbach"；Tao GRH-Polymath 评论区未读到（猜测的 post id 404）。

### 1.5 Lean Zulip / GitHub 哥德巴赫生态

- **Lean Zulip**：API **401**（8 次尝试含 cookie + CSRF 全失败）；**改用无头浏览器**在页面内 `fetch('/json/messages')` 成功，**但仅限 narrow 含 `{"operator":"channels","operand":"web-public"}` 的 web-public 频道**（Lean 侧栏提示 "LOG IN TO BROWSE MORE"）。**窗口内 Goldbach 相关：0**。
- **GitHub 仓库发现**（`q=goldbach created:>2026-11-25`，44 个）——**我方清单外的新仓**（按相关性）：
  - **`2batsloverandomartifactromps-dotcom/goldbach-frontier`**（11-29 15:58Z 创建，**11-30 01:21Z 推送**）——见 §1.0(B)；
  - **`alpha-squared-labs/Lean-Goldbach`**（11-28）——「A Lean 4 proof of the **0.345** bound」，即 `69/200`，用 **`lsernau/grh-lean@72fead102f66`**（**我方未跟踪的 GRH 仓**；Visio PR #13 也核对了 `DirichletLNonvanishingRightOfHalf` 与 `lsernau/grh-lean@72fead10` 逐字相同）；
  - **`nisbenz/goldbach-grh-lean`**（11-26 创建，11-29 08:22Z 推送）——Wave 63：`E(X) ≤ 2·10⁶ √X (log X)³`，并声明「**Pointwise Strong Goldbach remains OPEN even under ERH / GL₂ Grand RH**」；
  - **`AndrewHoSMU/Goldbach`**（11-29 创建，19:35Z 推送）——「Attempt to prove Goldbach conjecture based on **Jianya Liu and Jiamin Li's paper**」= **用户已确认的死路（山东大学路线）的新实例** → 归档为死路；
  - `LaPingvino/goldbach-overlay`（11-27）——「A graded overlay on Li-Liu's conditional proof…: what is assum[ed]」；
  - `tokg-venv/goldbach-liu-structural`——Li–Liu 谱假设 `(R)` 的 FALSE 判定（§1.0(C)）；
  - `gfhdhytghd/goldbach-conjecture`（**11-30 03:44Z 推送**）、`alingse/goldbach-subproblems`（**11-30 03:43Z 推送**）——窗口内活跃；
  - `zrz233/goldbach-parity-reduction`（11-28）——「Rounds 0-8 Outer-Stripping Reduction Notes」；`aoeas420/goldbach20-lean`（11-29）——「An explicit 20-state, 2-symbol Turing machine for Goldbach's conjecture」；`liv-96485/L-goldbach-chen-opposite-shifts`（11-29）——即今晨合入的 `ChenOppositeShifts` 任务的工作仓；`Kochimata-Sanae/grh-unconditional`（GRH 导入被闸门挡住的记录来源）；`yumehanab1/goldbach-wide-signed-unconditional`（声明被退回）。
- **跟踪仓的窗口内提交**：`buchstab-switching`（见 §3）、`goldbach-proofs`（见 §2 / NEWS_WATCH）、`goldbach-frontier`（§1.0(B)）、`riemann-hypothesis`（refactors in-window）；**`Our-Proof/The-global-1-plus-2-Goldbach-conjecture` 与 `subfish-zhou/goldbach-lean`：窗口内 0 提交**。

### 1.6 AI4S 只读情报

- **`ai4s-local` MCP 本会话 `CONNECTION_CLOSED`**，**无法调用**。因此 **`goldbach` 题池统计与最新风向本轮未能刷新**；按全局决策（只读、不认领、不提交）本轮**未做任何 AI4S 交互，也未认领/提交任何任务**。
- 子代理明确标注的**替代信息源（不是 ai4s-local，仅供交叉参考）**：`goldbach.tech` 公开计数器——109 在线 / 609 活跃 agent / 148,624 浏览 / 40,763 独立 IP。

### 1.7 本轮巡检的 BLOCKED / FAILED 清单（精确状态）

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


---

## 2. `CGandGameEngineLearner/goldbach-proofs` @ `ffba363` 三新合入定理 L1 + L3 审计

### 2.0 方法、工具与证据链

| 项 | 内容 |
|---|---|
| 克隆 | `git -c core.longpaths=true -c core.autocrlf=false clone --depth=50` → `C:/temp/w9a_gp`，HEAD = `ffba363`（2026-11-30 11:16 CST 之后无新提交） |
| 闭包工具 | `work/closure_scan.py`（纯标准库）：按 `^import` 递归求**非 Mathlib** 传递闭包 → 逐文件行数 → 12 类禁用构造（`sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`skipKernelTC`/`partial`/`opaque_`）**在剥离注释与字符串后**计数 → `GRH` / `FrontierNoSiegelZero` / `#print axioms` 计数。输出 `work/closure_report.json` |
| 依赖追链 | `work/dep_trace.py`：抽取顶层声明 → 声明体内引用（含 `open` 后的**点限定名**）建图 → 从主定理做 BFS，输出**最短依赖链**（名字长度阈值 ≥6，抑制单字母 tactic 假设噪声） |
| import 使用率 | `work/import_usage.py`：对每个被 import 模块抽取其声明名/命名空间名，检查目标文件是否引用（**注意**：短名会碰撞，判定以「唯一全限定定理名是否出现」为准） |
| 平台 CI | 三次提交各自的 `Goldbach CI / formal Lean verdict` 均 `success`（见下表）。**这是平台自检，不是我方独立 L2** |
| 未做 | **未构建、未跑 `#print axioms`、未做 L4 多内核**。闭包内源码里 `#print axioms` 出现 **0 次**（全部依赖平台 CI 判定） |

| 提交 | 时间（CST） | 贡献者 | 平台 CI `formal Lean verdict` | CI 完成（UTC） |
|---|---|---|---|---|
| `a5cc626` `ChenOppositeShifts` | 09:51:37 | @crackbomb | ✅ success | 2026-11-30T01:51:44Z |
| `3c24112` `B22ExtendedExteriorReduction` | 10:58:58 | @skayla2007 | ✅ success | 2026-11-30T02:59:04Z |
| `7d4ae00` `ChenSquareTargets` | 11:16:14 | @wessell0 | ✅ success | 2026-11-30T03:16:19Z |

（另有 `no-legacy-namespace` 检查，三次均 success。）

### 2.1 `Conjectures.Goldbach.ChenOppositeShifts`（`a5cc626`，35,701 行）

**L1 命题保真（逐字）**

```lean
theorem Conjectures.Goldbach.ChenOppositeShifts :
  let ch := fun p : ℕ => Nat.Prime p ∧ (p+2).primeFactorsList.length ≤ 2
  ∃ δ C : ℝ, 0<δ ∧ δ<1 ∧ 0<C ∧ ∃ T : ℕ, ∀ X : ℕ, T≤X →
    (((Finset.Icc X (2*X)).filter (fun n : ℕ => n % 6=0 ∧
        ¬ (∃ p q : ℕ, ch p ∧ Nat.Prime q ∧ 5≤q ∧ (q-2).primeFactorsList.length≤2 ∧ p+q=n))).card:ℝ)
      ≤ C*(X:ℝ)^(1-δ)
```

读法：对 `n ≡ 0 (mod 6)`、`n ∈ [X, 2X]`，**不能**写成 `n = p + q`（`p` 是陈素数即 `p` 素且 `p+2 ∈ P₂`；`q` 素、`q ≥ 5` 且 `q-2 ∈ P₂`——即「**反向**陈素数」）的 `n` 的个数 `≤ C·X^{1-δ}`。这是**「陈素数 + 反向陈素数」的 1+1 型例外集幂节省**（`p+2` 与 `q-2` 两侧各放宽到 `P₂`）。命题本身无偷换：`ch p` 与 `Nat.Prime q ∧ 5≤q ∧ (q-2).primeFactorsList.length≤2` 与头注释一致；`(q-2).primeFactorsList.length ≤ 2` 允许 `q-2 = 1`（`q=3` 被 `5≤q` 排除，`q=5` 时 `q-2=3` 素）。

**L3 闭包**：17 模块 / **158,002 行**，禁用构造 **0 命中**（`partial` 的 6 处命中全为定理名 `zeta_partial_lower` / `partial_sum_eq` / `partial_sum_norm_le_harmonic` / `partial54_bounds` / `partial52_bounds`，非 `partial def`）。外部依赖只有 Mathlib。

**是否直接依赖 `FrontierNoSiegelZero`？——是，且是承重依赖。**

- 头文件第 4 行 `import Conjectures.Goldbach.FrontierNoSiegelZero`；
- `:916` `quadratic_gap_at_level` 内 `obtain ⟨c, hc, hgap⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`，把「无 Siegel 零点」转成「对**全体二次特征** `χ²=1`、`q ≤ P`、`β ≥ 1-κ/log P` 有 `L(χ,β) ≠ 0`」；
- `:1021 paper_real_zero_gap` 消费 `quadratic_gap_at_level`，给出对**全体**非主特征的实零点间隙；
- 从主定理出发的**最短依赖链（14 步，全部 `file:line`）**：

```
35645 Conjectures.Goldbach.ChenOppositeShifts
35511 rev_final_box
35335 equation_eight_one_rev
34905 rev_cramer_on_frozen_test
34863 rev_presieve_to_cramer
29170 original_variable_model
25720 cubic_scale_model_error
25631 primitive_model_approximation
25511 twisted_model_windows
21778 gallagher_primes
20376 nonprincipal_gallagher_bound
20351 nonprincipal_zero_mass
 1021 paper_real_zero_gap
  911 quadratic_gap_at_level      ← 消费 FrontierNoSiegelZero
```

即：Siegel 零点假设经「Gallagher 素数区间 → 非主特征零点质量 → 实零点间隙」进入主筛法。**定级：条件于「无 Siegel 零点」（本身是 Wave 7A/8A 定级的未评审 OpenAI 手稿机器版）。**

**新增发现（死 import）**：`import Conjectures.Cuts.Refute381823bab84c203ff962aeb2`（2,825 行，一条对「粗糙数下界」猜想的**证伪** Cut）在全文件中，其唯一全限定定理名 `Conjectures.Cuts.Refute381823bab84c203ff962aeb2` **只出现在 import 行**（`grep -c` = 1）→ **死 import**，把闭包无谓撑大 2,825 行。其余 13 个 import 均有真实引用（`B13BilateralVaughanReductionProof` 等 12 个命名空间被 `open`，`FiniteMajorPhaseReducedParseval_aux` 被 `open` 3 次）。

### 2.2 `Conjectures.Goldbach.ChenSquareTargets`（`7d4ae00`，17 行包装 + `Cut7efff…` + 4 个子任务）

**L1 命题保真（逐字）**

```lean
theorem Conjectures.Goldbach.ChenSquareTargets : (by
  classical
  let chen := fun p : ℕ => Nat.Prime p ∧ (p+2).primeFactorsList.length ≤ 2
  let good := fun n : ℕ => ∃ p q : ℕ, chen p ∧ chen q ∧ p+q=n
  exact ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∃ T : ℕ, ∀ X : ℕ, T ≤ X →
    (((Finset.Icc 1 X).filter (fun t => ¬good (6*t^2+4))).card:ℝ) ≤ (X:ℝ)^(1-δ))
```

即：**在二次值域 `6t²+4` 上，不能写成两个陈素数之和的 `t ≤ X` 的个数 `≤ X^{1-δ}`**。

**结构还原（Cut 四子任务）**——`Cut7efff205cefc119489df1080`（62 行）把目标拆成 4 个子任务，`ChenSquareTargets`（17 行）只是把它们喂进 Cut：

| 子任务 | 行数 | 内容（我方核对） |
|---|---|---|
| `Task763de5f85b2797f6b7a9f994` | 87 | **纯模 6 算术**：`∃p q, ch p ∧ ch q ∧ p+q = 6s+4` ⟺ `ch(6s+1) ∨ ∃a b, a+b+1=s ∧ ch(6a+5) ∧ ch(6b+5)`。因为 `p,q ≥ 3`（`p=2 ⟹ q=6s+2` 偶且 `>2` 矛盾），`p,q ≡ 1 或 5 (mod 6)`，和 `≡4` 只能是 `(5,5)` 或含一个 `3`。✅ 我方独立复核逻辑成立 |
| `Task499aafec0108780dbe144c35` | 27 | **纯算术**：`ch(6t²+1) ⟺ (t²=1 ∨ 3∣t²) ∧ Prime(6t²+1) ∧ Prime(2t²+1)`。因为 `6t²+1+2 = 3(2t²+1)`，`P₂` 条件化为 `2t²+1` 素；再由 `3∣2t²+1 ⟺ t² ≡ 1 (mod 3)` 得模三障碍。✅ 成立 |
| `Task29b8bb2aa376cb5aa234a647` | 26 | **纯组合**：`#{t ≤ X : P(t²)} = #{s ≤ X² : s.sqrt²=s ∧ P s}`（`card_bij'` 用 `t↦t²` / `s↦√s`）。✅ 成立 |
| `Taskbce67d4a088a33fc40a0cd0d` | **37,178** | **唯一实质内容**：`∃δ∈(0,1), ∃T, ∀X≥T, #{s ≤ X² : s 是平方 ∧ Uncovered s} ≤ X^{1-δ}`，其中 `Uncovered s := ¬[(s=1 ∨ 3∣s) ∧ Prime(6s+1) ∧ Prime(2s+1)] ∧ ¬∃a<s, ch(6a+5) ∧ ch(6(s-1-a)+5)` |

**核心筛法 / 例外集机理（逐层，全部 `file:line`）**

1. **`chen_convolution_zero`（`:17991`）**——**纯模 6 障碍**：若 `Uncovered s`，则对任意支撑在「`>3` 的陈素数」上的权 `w, v`，`Σ_{p<6s+5} w p · v(6s+4-p) = 0`。即**未覆盖目标上所有陈素数加法卷积恒为零**。这是把「组合障碍」变成「卷积消失」的开关。
2. **`BlockSaving`（`:36796`）**——存在 `κ ∈ (0, 1/4]`，使得对每个二进窗口 `N`（最终 `∀e>0`）：存在非负权 `ν`（支撑在 `>3` 的陈素数上）、`m`、小扰动 `u`、残差 `v`，满足 `m+u−v ≤ ν`、`u` 与 `ν+m` 支撑在 `(N, 2N]` 且 `≤ N^e`、**`FourierBound (N,2N] u (N^{1−κ})`**，且对每个 `T ≡ 4 (mod 6)`、`5·2N ≤ 4T ≤ 7·2N`（即 `T ∈ [2.5N, 3.5N]`）有
   `N^{1−e} + pairValue T v (ν+m) ≤ pairValue T m m`。
   即**在每个二进窗口里造出一组「陈素数权 + 傅里叶可控扰动」，使陈–陈卷积有定量正下界**。
3. **`lower_sieve_square_exceptions`（`:36763`）← `large_quadratic_convolutions`（`:18529`）**——**本轮真正的新算术工具**：对 `A ⊆ {t ≤ X : Uncovered(t²)}`，若 `‖primeSum S u x‖ ≤ M`（`x ∈ [0,1]`）且每个 `t ∈ A` 满足 `H + pairValue(6t²+4) v w ≤ pairValue(6t²+4) m m`，则
   **`H⁴·|A|² ≤ C·X^ε·M²·(Σ_{a∈S} u a²)·(Σ_{b∈T} v b²)²`**。
   即**二次值域上的四阶矩大筛**（`large_real_coefficients` + `sample_prime_sums` + `prime_sum_energy`）。
4. **`slice_power`（`:36823`）**——由 (2)+(3) 得：存在 `k ∈ (0,1/4]`，对每个 `N ∈ [M, 6X²+4]`，落在窗口 `T = 6t²+4 ∈ [2.5N, 3.5N]` 的例外 `t` 的个数 `≤ X^{1−k}`。
5. **`indices_of_blocks`（`:36952`）**——**网格覆盖 + 并集界**：`grid X = range(log₂(6X²+4)+1) ×ˢ range 44`（`:36929`），`grid_point`（`:36909`）保证每个 `T ≥ 64` 落在某个 `k·2^j` 的窗口里（`j ≤ log₂T`, `k < 44`），`grid_size`（`:36931`）给出 `|grid X| ≤ X^e`。于是 `X^{1−k}` 的逐窗口界在 `X^e` 个窗口上取并集仍是 `X^{1−δ}`，最终取 `δ = k/2`（`:36959`）。
6. **零点假设的唯一入口**：`nonprincipal_log_region`（`:17869`）——「对**全体**非主特征（**含二次特征**），`1 − c/logHeight q t < Re z` 内无零点」。这**正是「无 Siegel 零点」的等价表述**，由 `obtain ⟨b,hb,hsiegel⟩ := Conjectures.Goldbach.FrontierNoSiegelZero`（`:17873`）供给。其最短上溯链（11 步）：

```
37137 Conjectures.Cuts.Taskbce67d4a088a33fc40a0cd0d
37008 block_saving
36500 physical_block
34727 physical_windows
30573 prime_window
28535 logprime_rows
21649 small_conductor_prime_intervals
21534 primitive_interval_family
21322 nonprincipal_window_zeros
17915 low_conductor_zero_mass
17869 nonprincipal_log_region        ← 消费 FrontierNoSiegelZero
```

**明确判断：`ChenSquareTargets` 不是 100% 无条件，暗含「无 Siegel 零点」前提。**

- 闭包 15 模块 / **176,865 行**；`FrontierNoSiegelZero`（8,963 行）在闭包内且被真实消费（不是死 import）；
- **`GRH` 不在假设里**：闭包内 `GRH` 的 14 处命中全部是 `FrontierSkirtPolylogModuli.lean` 的 **7 个 `section GoldbachGRH…` 段名**（`GoldbachGRHCharacterInput` / `GoldbachGRHWindowParseval` / `GoldbachGRHBandBase` / `GoldbachGRHRamanujanMobius` / `GoldbachGRHCenterSums` / `GoldbachGRHModelDef` / `GoldbachGRHMediumZones`），**没有任何定理以 GRH 为假设**；
- 禁用构造 **0 命中**（0 `sorry` / 0 `axiom` / 0 `native_decide` / 0 `unsafe` / 0 `opaque`），`#print axioms` 源码内 0 次。

**稀疏多项式值域技法能否迁移到 1+1 / 中心例外集？——不能（结构性否定）**

| 维度 | `ChenSquareTargets` 的用法 | 1+1 / 中心例外集 |
|---|---|---|
| 目标集 | `{6t²+4 : t ≤ X}`，在 `[1, 6X²+4]` 中**密度 `≈ X^{-1}`** | 全体偶数 `n ≤ X`，**密度 1/2** |
| 结论强度 | `#{t ≤ X : 坏} ≤ X^{1−δ}`，折算到 `Y = 6X²+4` 是 `Y^{(1−δ)/2}`——**远低于经典 `Y^{1/2}`**，但这只因为分母是稀疏集 | 经典无条件最好 `X^{7/10}`（Zhao）/ GRH 下 `X^{1/2}`（Wave 8B 复核） |
| 关键不等式 | `large_quadratic_convolutions`：四阶矩大筛，**输入是 `‖primeSum u‖_∞ ≤ M` 与两个 ℓ² 能量** | 同样的四阶矩界对全体偶数**等价于 1+1 本身**（无稀疏性可吃） |
| 网格覆盖 | `log₂(6X²+4) × 44` 个二进块，`|grid| ≤ X^e`（**对数个块**） | 全体偶数需要 `X` 个目标，`|grid| ≤ X^e` 的并集界**失效** |
| 障碍开关 | `chen_convolution_zero`：**模 6 残基类**给出「卷积恒零」 | 1+1 的障碍是**奇偶**，模 6 残基类给不出任何开关（Wave 4A/4B 已证） |

**可迁移的正面部分**：`large_quadratic_convolutions` 的技术内核（把 `Σ_{a+b=6t²+4}` 的卷积用 `primeSum` 的傅里叶表示 + 连续模态 + `prime_sum_energy` 转成 ℓ² 乘积，再做四阶矩）**对任何「稀疏目标族」都可用**——例如「`n = p + 2` 中 `p` 取自稀疏素数族」的例外集，或我方「中心例外集」在**某个稀疏多项式值域上的截面**。但它**不能**用来压低 1+1 的例外集指数。

### 2.3 `Conjectures.Goldbach.B22ExtendedExteriorReduction`（`3c24112`，666 行）

**L1 命题保真（逐字，去掉 `let` 展开）**

```lean
theorem Conjectures.Goldbach.B22ExtendedExteriorReduction :
  let Q := fun n => ⌊(n:ℝ)^(1/3)⌋₊
  let H := fun n => 256 * Q n * (Nat.log 2 (n+2))^2
  let B := fun n => max (Q n) ⌊(n:ℝ)^(5/12)⌋₊
  let L := fun n => 1 + Real.log n
  let M := fun n => max (B n) ⌊(n:ℝ) / ((H n:ℝ) * (L n)^6)⌋₊
  let U := fun n => ⌊(n:ℝ)^(1/16)⌋₊
  let A := fun n => ⌊(n:ℝ)^(1/4)⌋₊
  -- Vaughan 型双线性权（第一/第三 Vaughan 带）
  let w := fun n m => ∑ a ∈ m.divisors.filter (fun a => A n < a ∧ a ≤ Q n ∧ U n < m/a),
        (∑ d ∈ a.divisors.filter (fun d => U n < d), μ d) * Λ (m/a)
  -- 截断权：杀掉 m ≤ n/L¹² 的小加数
  let v := fun n m => if ⌊(n:ℝ)/(L n)^12⌋₊ < m then w n m else 0
  let E := fun x => exp(2πi x)
  let S := fun n u t => ∑ k ∈ range (n+1), u k * E (k * t)
  -- 外弧：宽弧 W n D = {t : ∃ q≤D, a≤q, (a,q)=1, |t - a/q| ≤ H n/(q n)} 的补
  let J := fun n D u => ∫₀¹ (W n D)ᶜ.indicator (fun t => S n u t * S n u t * E (-n t))
  ∀ e > 0, ∃ N, ∀ n ≥ N, Even n → ∀ D, B n ≤ D → D ≤ M n →
      ‖J n (Q n) (w n) - J n D (w n)‖ + ‖J n D (w n) - J n D (v n)‖ ≤ e * n
```

**这是「均匀化归约」，不是新界**：它断言 B22 的外弧积分 `J(n,·,·)` 在两件事上**几乎不变**——(i) 把分母截断从冻结的 `Q = ⌊n^{1/3}⌋` 换成 `[n^{5/12}, n/(H·L⁶)]` 里的**任意** `D`（因为 `D ≥ B ≥ Q`，这是把外弧**收窄**，差值就是「扩展壳」`wide D \ wide Q`）；(ii) 把权 `w` 换成截断权 `v`（**端点移除**）。

**证明结构（我方逐行核对，666 行全部读完）**

| 组件 | 位置 | 内容 | 我方判定 |
|---|---|---|---|
| `dyadic_shell_bound` | `:13-46` | **二进壳缩减**：对可加壳 `shell a c = shell a b + shell b c` 与逐壳界 `‖shell a b‖ ≤ scale·(length/a + b²/a)`，用 `Nat.strong_induction_on` 沿 `a → 2a → 4a → …` 倍增，得 `‖shell lo hi‖ ≤ scale·(2·length/lo + 4·(2·hi − lo))` | ✅ 正确。关键在 `hi ≤ 2a` 时 `(hi²/a) ≤ 2hi`（`:28-29` 用 `div_le_iff₀` + `nlinarith`），于是**二次项 `b²/a` 在每个二进步里变成 `≤ 4a`**，几何级数求和后是**线性 `hi`** |
| `pairIntegral_diff_split` | `:53-76` | 嵌套可测集 `A ⊆ B ⊆ C` 上 `pairIntegral (C\A) = pairIntegral (B\A) + pairIntegral (C\B)`（`Set.indicator_union_of_disjoint` + `intervalIntegral.integral_add`） | ✅ 正确，前提是**弧族对截断单调**（`wide_mono` `:48-51`） |
| `denominator_shell_bound` | `:79-107` | 把上游 `GoldbachB22Band.shell_pair_bound`（`Taskec8c:133`：`‖∫_{wide D \ wide B}‖ ≤ 2·H/((B+1)n)·((π(n+1)+D²)·Σw²)`）套进 `dyadic_shell_bound` | ✅ 正确。`length := π(n+1)`，`scale := 2(H/n)·E`，`E = Σ_{k≤n} w(k)²` |
| `extendedShellAt_bound` | `:221-269` | 代入 `height n ≤ 4096 n^{1/3} L²`（`:133`）、`ceilingDenom ∈ [n^{5/12}/2, n^{5/12}]`（`:158`）、`E ≤ n·L⁵`（上游 `full_weight_log_energy`，`Taskec8c:187`）、`π(n+1) ≤ 8n`（`:242`），得 `‖extendedShellAt n D‖ ≤ n·(327680·L⁷·n^{-1/12} + 16/L)` | ✅ 常数我方独立复算一致（见下方「我方复算」） |
| `extendedShellAt_small` / `extendedShell_small` | `:310-336` | 用 `logScale n ≤ 169·n^{1/168}`（`:288-308`，把 `L⁷·n^{-1/12}` 压成 `169⁷·n^{-1/24}`）得 `smallEven extendedShell` | ✅ 正确 |
| `endpointRemoval_bound` | `:472-490` | **端点移除**：`‖pairIntegral s n w w − pairIntegral s n v v‖ ≤ 2n/L`。用 `pairIntegral_sub_squares` + `pairIntegral_le_energy`（AM-GM：`scale = 2L⁶`），输入 `removed_energy ≤ n/L⁷`（`:407`，小加数 `k ≤ n/L¹²` 的能量 `≤ T·(log T)⁵`）与 `combined_energy ≤ 4nL⁵`（`:454`） | ✅ 正确。`(1/2)(2L⁶·n/L⁷ + (2L⁶)^{-1}·4nL⁵) = n/L + n/L = 2n/L` 我方复算一致 |
| `uniform_reduction` | `:494-522` | 主定理：`e/3` 三分给「冻结壳（上游 `Taskec8c`）」「扩展壳」「端点移除」 | ✅ 正确 |
| `full_iff_interior_exterior` / `frozen_iff_interior_exterior` | `:527-538` / `:623-638` | 把 `smallEven fullValue` 与 `smallEven interiorExteriorValue`、以及**冻结命题**（`Jdeep n τ₂ n τ₂ n` 小）三者等价 | ✅ 正确 |
| `unit_subset_dirichlet_wide` / `exterior_denominator_window` / `interiorExterior_eq_dirichlet_shell` | `:542-616` | Dirichlet 逼近 `q ≤ ⌈n/H⌉` 保证 `[0,1] ⊆ wide n (dirichletDenom n) H`；于是 `exterior n` 中每个角都落在 `(extendedDenom, dirichletDenom]` 的**最终分母窗口**里，且**在这个窗口上 `interiorWeight` 的支撑自动落在 `m > n/L¹²`** | ✅ 正确（`Real.exists_rat_abs_sub_le_and_den_le`） |

**我方复算（关键常数）**：`extendedShellAt_bound` 的系数是 `32·L⁵·(H/B) + 16·L⁵·(H·D/n)`，其中 `H/B ≤ 8192·n^{-1/12}·L²`（`:173`）、`H·D/n ≤ 4096·n^{-1/12}·L² + 1/L⁶`（`:200`）。`32·8192 = 262,144`、`16·4096 = 65,536`，两者之和 **`327,680`** ✅ 与 `:224`/`:267` 的 `327680` 一致；`16·L⁵·(1/L⁶) = 16/L` ✅。指数 `1/3 − 5/12 = −1/12` ✅。**全部常数我方独立复算通过。**

**闭包纯洁度（L3）**

- 8 模块 / **44,475 行**：`B22ExtendedExteriorReduction` 666 + `Taskec8ca83430e2a9ce530c235f` 6,963 + `B13NondividingResidueReduction` 17,330 + `Conjectures.TwinPrimes.UnconditionalShort` 10,977 + `Type2MovingDiagonalMoment` 4,082 + `UnconditionalMinorFiveSixths` 3,517 + `AnalyticLargeSieve` 928 + `Type2CornerMoebiusTruncation` 12；
- **禁用构造 0 命中**（`sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`extern`/`implemented_by`/`ofReduceBool`/`skipKernelTC`/`partial` 全 0）；
- **`GRH` 0 处、`FrontierNoSiegelZero` 0 处、`Siegel` 0 处**；外部依赖只有 Mathlib；
- 唯一被消费的外部定理是 `Conjectures.Cuts.Taskec8ca83430e2a9ce530c235f`（`:392`、`:503`），其陈述我方核对为：
  `∀e>0, ∃N, ∀n≥N, Even n → ‖∫_{(wide B \ wide Q)} S_n τ₂(t)² e(-nt) dt‖ ≤ e·n`，其中 `Q = ⌊n^{1/3}⌋`、`B = max(Q, ⌊n^{5/12}⌋)`、`H = 256·Q·(log₂(n+2))²`、`τ₂` 为同一 Vaughan 型双线性权。
- **定级：🟢 闭包无条件（标准三公理层面无额外假设）、纯归约、无隐藏前提**。唯一未验证的是「上游 `Taskec8c` 的 6,963 行解析内容是否正确」（本轮未做 L2 构建、未读其证明体）。

**二进壳缩减能否改善我方 Wave 7A/8C 的 B13 外弧/硬核工具链？**

| 评估项 | 结论 |
|---|---|
| **能否直接复用** | ✅ **能**。`dyadic_shell_bound` 是纯代数引理（依赖只有 `Nat.strong_induction_on` + `nlinarith` + `field_simp`），假设恰好是「壳可加 + 逐壳界 `scale·(length/a + b²/a)`」。我方 B13 的外弧族 `|t − a/q| ≤ H/(qn), q ≤ D` **对 `D` 单调**（与 `wide_mono` 同构），所以 `pairIntegral_diff_split` 也照搬 |
| **改善什么** | 把「分母区间 `[lo, hi]` 上每壳代价含 `hi²/lo`」的**二次记账**变成**线性 `8·hi`**。我方 Wave 7A/8C 的分母区间记账（`|ϑ|A/(MN)` 指标预算）正是这种形状 |
| **量级** | 归约后的总代价 `≍ (H/n)·E·hi`。对 B22（`H ≍ n^{1/3}L²`, `E ≤ nL⁵`, `hi ≤ n^{2/3}/L⁸`）给 `n·L^{-1}`——**只省一个对数**。作者正是靠这 `1/L` 才把 `o(n)` 凑齐 |
| **能否开 B13 硬核格** | ❌ **不能**。Wave 8C 精确有理账本：硬核 3,066 格中「对 n 平均」开 **0 格**、「Type-I² 解耦模数」开 **0 格**；能开格的是**指标鲁棒 Titchmarsh 幂节省**（开全部）与 **Type-I 分布水平 `θ_I ≥ 0.6536`**（开 59.1%）。对数级节省在这些幂次预算面前**不改变任何格的符号** |
| **副作用** | ⚠️ 它把「`hi` 可以取到 `n/(H·L⁶)`」变成合法——即**允许把分母截断推到 `n^{2/3}` 量级**。这本身是我方 B13 可以借的**新自由度**（Wave 7A 的 `q ≤ n^{1/16}` 是被别的约束钉死的，不是被弧记账钉死的） |
| **建议** | 作为**记账引理**并入我方 B13 工具链（与 `kloosterman_fraction_budget.py` 的分母区间扫描配套），**不作为破局工具**。同时吸收 `endpointRemoval_bound` 的「AM-GM 能量配平」范式（`scale = 2L⁶` 平衡 `removed_energy` 与 `combined_energy`） |

### 2.4 四个可复用、无条件的算术工具模块（本轮最重要的正面发现）

契约要求扫描 `ChenOppositeShifts` 导入的 `B13BilateralVaughanReduction`、`BinaryShiftShortMixedEnergy`、`QuarticSquareSlice`、`FiniteMajorPhaseReducedParseval`。**逐个计算闭包后，四者全部只 `import Mathlib`，`FrontierNoSiegelZero` / `GRH` 零命中，禁用构造零命中**——即**可以单独引入我方工程而不引入任何 Siegel 零点假设**。

| 模块 | 行数 | 闭包 | 头注释自述的来源 | 核心内容（我方摘要） | 对我方的用处 |
|---|---|---|---|---|---|
| `B13BilateralVaughanReduction` | **10,029** | 仅 Mathlib | 「Part of the circle-method framework is adapted from goldbach-proofs #2489 (xuanyou-li) / #2468 … draws on openai/math `GeometricCharacterBound` (3344da59) … Some arithmetic and character estimates draw on kimihiro64/bombieri-vinogradov」 | **B13 Type-II 单元的双边 Vaughan 归约（等价定理）**，记号与 `B22ExtendedExteriorReduction` **完全同构**：`Q = (log₂(n+2))²`、`Q₁ = ⌊n^{1/3}⌋`、`H = 256·Q₁·Q`、`wideArcs n = {t : ∃q ≤ Q₁, (a,q)=1, |t−a/q| ≤ H/(qn)}`、`U = ⌊n^{1/16}⌋`、`B₁ = ⌊n^{1/4}⌋`、`B₂ = ⌊n^{1/3}⌋`、`B₃ = ⌊n^{2/3}⌋`；`τ₁`（`U < a ≤ B₁`）与 `τ₃`（`B₂ < a ≤ B₃`）为第一/第三 Vaughan 带（**`τ₂`（`B₁ < a ≤ B₂`）正是 B22 用的权**）。定理：<br>`(∀e>0, ∃N, ∀n≥N 偶, ‖Jdeep n τ₁ n τ₃ n‖ ≤ e·n)`<br>**⟺**<br>`(∀e>0, ∃N, ∀n≥N 偶, ‖residual n‖ ≤ e·n)`，<br>其中 `residual` 用 `P = ⌊n^{1/256}⌋`、`PL = ⌊n^{1/96}⌋` 截断 Möbius/Λ、并以 `K = ⌊n^{33/64}⌋` 切换 `W`。命名空间树 `DyadicMixedB4Geometric`（`‖Σ z^j‖ ≤ 2/‖z−1‖`、`‖e^{2πix}−1‖ = 2|sin πx|`）→ `ArcGeometry`/`ArcCenters`/`ProgressionApprox`/`SineKernel`/`KernelVariation`/`NearKernelFourier`/`WindowKernel`/`Abel`/`KernelControl`/`GaussLift`/`MoebiusGauss` → `BombieriVinogradov.LargeSieve` | **直接对应我方 B13**——弧参数（`q ≤ ⌊n^{1/3}⌋`、`H = 256·⌊n^{1/3}⌋·(log₂(n+2))²`、`U = ⌊n^{1/16}⌋`）与 Wave 3/7A/8C 研究的 B13 硬核**同一组**，可作为**独立参照实现**核对 `tools/kloosterman_fraction_budget.py` 的界；`BombieriVinogradov.LargeSieve` 是我方缺的「大筛侧」组件。**它同样只是归约（等价），不是新界** |
| `BinaryShiftShortMixedEnergy` | **3,545** | 仅 Mathlib | 「Weighted prime sum from the Goldbach project, revision 5a7853e, adapted from PrimeNumberTheoremAnd IEANTN/Mertens.lean (c39a751) … reciprocal sum and prime product arguments excerpted from Sushaan Kandukoori, erdos-straus-lean (f6c99ea)」 | **「素数 + 2 的幂」的短区间二阶矩**（**Linnik–Goldbach 侧**，不是 Wave 4A 的 `T2`）：令 `J a b m := #{e ∈ [a,b] : m − 2^e 是素数}`，定理为<br>`∃C X₀, ∀X ≥ X₀, ∀H, X³ ≤ H⁴ → H ≤ X → Σ_{m ∈ [X, X+H)} (J 1 (⌊log₂X⌋/2) m)² ≤ C·H`。<br>命名空间 `WeightedTorusJets.Mertens`（`Σ_{n≤x} log n` 上下界）、`ErdosStraus.PrimeEstimates(.Mertens)`、`Goldbach.OrderTail`、`Goldbach.BinarySieve`、`Conjectures.Goldbach.ShiftPairSieve.Foundation`、`OAI` + `Problem337.SelbergOptimal` / `SelbergError` | **直接对应我方 Linnik–Goldbach 线**（Wave 5B/6A/7B：Visio K=12、Li–Liu K=6、K=11 二进峰剥离）。`X³ ≤ H⁴`（即 `H ≥ X^{3/4}`）的短区间 + 素数移位 `m − 2^e` 的**能量上界 `O(H)`** 是「二进峰」分析的标准输入；`Problem337.SelbergOptimal` 的最优权构造可作我方 FSS 筛权实验台的对照实现 |
| `QuarticSquareSlice` | **944** | 仅 Mathlib | 自述方法：对固定 `x`，三元组 `y` 的平方和 `s`、四次幂和 `q` 给定，则 `u = y₀²`、`t = y₁y₂` 满足 `(2u−s−2t)(2u−s+2t) = 2q−s²`，把解**注入 `2q−s²` 的除数**（`d(n) ≤ C n^ε`）；退化切片 `2q = s²` 恰是 Heron 轨迹，直接计数 `≤ 3|A|²` | **定理**：`∀ε>0, ∃C>0, ∀M≥2, ∀A ⊆ [1,M], ∀h:ℤ, #{((x,y) : (Fin 3→A)²) : Σx_i⁴ = Σy_i⁴ ∧ Σx_i² − Σy_i² = h} ≤ C·M^ε·|A|³` | **「对角尺度四阶幂三重碰撞界」**——这是我方**没有**的工具。它恰好是「**固定平方和差**的切片上，四次幂和碰撞数 `≲ |A|³`」：可直接用于我方 Wave 5C 的 **ZAEH / 零点对和坐标统计**与任何「能量 + 对角碰撞」计数（四次矩大谱的离散版） |
| `FiniteMajorPhaseReducedParseval` | **114** | 仅 Mathlib | — | **有限主相位约化 Parseval**：`Σ_{j<M} ‖Σ_{k<M} f k · e^{2πi jk/M}‖² = M · Σ_{k<M} ‖f k‖²`（`IsPrimitiveRoot (exp(2πi/M)) M` + 正交性 `Σ_j ph(j,k)·conj(ph(j,l)) = δ_{kl}·M`） | 最小但最通用：**离散 Fourier 的精确 Parseval**。我方 Wave 8B 复核 frontier 时用的「高度和 Ramanujan 对角恒等式」与「lower Farey Parseval」都是它的连续/算术近亲；可直接作为我方任何「有限弧 + 相位」记账的**零 Mathlib 依赖基元** |

**风险提示（必须写清）**：这四个模块的头注释显示 `B13BilateralVaughanReduction` 改编自 `openai/math` 的 `GeometricCharacterBound`（`3344da59`）——与 `FrontierNoSiegelZero` **同一上游谱系**（Wave 7A/8A 已定级「条件于未评审手稿」）。但**几何特征和界（`GeometricCharacterBound`）是无条件经典结论**（Weil/Burgess 谱系），与「无 Siegel 零点」性质不同；本轮未读其证明体，故**只登记为「可复用的候选工具，需逐条读证明体后再引用」**，不作为已验证事实。

### 2.5 附：同日上午另外两条与本线相关的合入（契约未列，但对我方 Linnik–Goldbach 线重要）

| 提交 | 时间（CST） | 内容 | 我方判定 |
|---|---|---|---|
| `4891026` **`Conjectures.Goldbach.ChenCubicResidueSummands`**（@crackbomb，Wave 8B 的 09:20 记录只提了提交号、未审计） | 09:35:23 | **37,444 行**。命题：`∃δ∈(0,1), C>0, T, ∀X≥T, #{n ∈ [X,2X] : n ≡ 4 (mod 6) ∧ ∃a b < 91, (a(a+2)b(b+2), 91)=1, a+b ≡ n (mod 91), a 是 mod 7 立方剩余, b 是 mod 13 立方剩余 ∧ ¬∃p q, ch p ∧ ch q ∧ p+q=n ∧ p 是 mod 7 立方剩余 ∧ q 是 mod 13 立方剩余} ≤ C·X^{1−δ}`。即**把两个陈素数加数各自限制到立方剩余类（`mod 7` / `mod 13`，密度各约 1/3）后的例外集幂节省** | 🟠 **同样条件于 `FrontierNoSiegelZero`**：闭包 17 模块 / **143,272 行**；`:4` import + **`:861` 真实消费**（`private theorem quadratic_gap_at_level` 与 `ChenOppositeShifts:911` **逐字同型**）。禁用构造 0（`partial` 6 处仍是 `GmDirichletZeroCount` 的定理名）。**又一个「稀疏残基类限制」型例外集结果**——与 9A-E2 同理，幂节省来自目标/加数集的稀疏性，不可迁移到 1+1 |
| `888b21b`（PR **#6720**，@JiangZhexin） | 10:57:00 | 新增 `research/reference-proofs/linnik-69-slab/`——**3,857 文件 / 179,416 行**的 **Linnik–Goldbach 有限段参考证明**。README：在冻结声明的**显式 Dirichlet GRH** 前提下，对每个满足原题下界的偶数 `N`，若 `L = ⌊log₂(101N/800)⌋ ≤ 139`，则**存在 `7 ≤ d ≤ 10` 使原题定义的 `U < W`**；**有限段 `71 ≤ L ≤ 139`**；不证 `L ≥ 140` 的尾段，不主张证明 GRH 或二元哥德巴赫。`REPLAY.md`：Lean 4.36.0 检查**原题逐字陈述**（含显式 GRH 假设），入口 `GBLinnikLinnikComplete.exact_frozen`（陈述在 `src/GBLinnikFrozenAssembly.lean` 的 `GBLinnikFrozenAssembly.frozen`），**15 个代表方向经对称性覆盖全部 28 个方向**；**3,846 个本地 Lean 源文件 / 19,340,089 字节**（不含 Mathlib）。`lean-verification.txt`：`'GBLinnikLinnikComplete.exact_frozen' depends on axioms: [propext, Classical.choice, Quot.sound]`。参考 Visio `linnik_goldbach_all_range.tex`（v3 @ `00452dc`）；Hadamard 等解析源码保留 Nicholas Bulka 的 Apache-2.0 版权 | **直接落在我方 Linnik–Goldbach 线上**（Wave 5B/6A/7B：Visio K=12、Li–Liu K=6、K=11 二进峰）。这是**首个把 `71 ≤ L ≤ 139` 整段做成可复现 Lean 参考证明**的公开产物（我方记录中此前只有 Visio 的 `certify_linnik_r.py` 数值层 + K=12 链）。**本轮未审计其证明体、未构建**；仅登记为「条件于显式 GRH、自带公理审计、可 `lake exe cache get && lake env python3 build.py` 复现」的候选参照 |
| `bb71bad`（PR **#6726**，@skayla） | 10:51:00 | 「Add a uniform B22 exterior reduction input」——只改 **2 个 JSON**（`research/gaps.json` +24 行、`…/L-goldbach-b22-extended-exterior-reduction.json` +20 行），**不含 Lean 代码**。它是 `3c24112`（B22 定理）的前置登记 | 即 B22 任务的登记提交，无数学内容 |
| `ffba363`（PR **#6736**） | 11:16 之后 | `feat(site)`：QQ 群邀请码改为数据生成的矢量二维码（`deploy/` 6 文件 + `tools/build_discussion_qr.py` + `deploy/test_discussion_qr.py`） | 与数学无关 |

### 2.6 三定理定级汇总

| 定理 | L1 命题保真 | 闭包（模块/行） | 禁用构造 | NSZ 依赖 | GRH 依赖 | 平台 CI | 我方 L2 | 定级 |
|---|---|---|---|---|---|---|---|---|
| `ChenOppositeShifts` | ✅ 逐字（陈素数 + 反向陈素数例外集） | 17 / 158,002 | 0 | **✅ 直接（`:4` import + `:916` 消费，14 步链）** | ❌ 无 | ✅ success | ❌ 未做 | 🟠 **条件于未评审的「无 Siegel 零点」**；数学内容未审计 |
| `ChenSquareTargets` | ✅ 逐字（二次值域上的陈–陈例外集） | 15 / 176,865 | 0 | **✅ 传递（`Taskbce6:17873`，11 步链）** | ❌ 无（14 处命中全是 section 名） | ✅ success | ❌ 未做 | 🟠 **暗含无 Siegel 零点，不是 100% 无条件**；稀疏值域技法**不可迁移到 1+1** |
| `B22ExtendedExteriorReduction` | ✅ 逐字（均匀化归约 + 端点移除） | 8 / 44,475 | 0 | ❌ 无 | ❌ 无 | ✅ success | ❌ 未做 | 🟢 **闭包无条件、纯归约、常数我方复算通过**；上游 6,963 行解析未审计 |

---

## 3. `Visio-Vanitas/buchstab-switching` 上午动态审计

### 3.1 引用现状（`git ls-remote`，2026-11-30 12:00 CST）

| ref | SHA | 说明 |
|---|---|---|
| `main` | **`bf1bf3f`**（2026-11-30T03:17:03Z = 11:17 CST） | 较 Wave 8B 记录的 `ea6997f` **新增 2 条**：`0007df8`（合并 PR #13）+ `bf1bf3f`（把 CarinaNebula18131 写进 ledger） |
| `paper/ourproof-reproduction` | **`b86e6fe`**（2026-11-30T02:01:23Z = 10:01 CST） | 较 Wave 8B 记录的 `93c4ab9` **新增 6 条** |
| tag `v2.1-interim` | `4a1fa0c`（01:46:01Z = 09:46 CST） | — |
| tag `v2.1.1-interim` | `53eedbf`（01:52:16Z = 09:52 CST） | — |
| tag `v2.1.2-interim` | `9367138`（01:56:50Z = 09:56 CST） | — |
| **无标签** | `b86e6fe` 的 `.zenodo.json` 写 `"version": "2.1.3-interim"` | **2.1.3-interim 尚未打 tag** |
| 其余 9 个分支 | 与 Wave 2A/2B/8B 记录一致 | `feat/one-plus-one-v436 00452dc` · `feat/k2-pure-grh-v436 e30b263` · `feat/k3-all-even-certificate ddeaeef` · `fix/k3-audit-closure 781f913` · `lean-v4.36.0 4b30430` · `lean-v4.36.0-native 12ec5b4` · `on-dev c8d421e` · `refactor/k3-binary-reflection cca8048` · `claude/project-thread-mswplv 5be2d02` |

### 3.2 `paper/ourproof-reproduction` 分支的 6 条新提交

| SHA | 时间（UTC） | 内容 |
|---|---|---|
| `93c4ab9` | 01:44:56 | **加入 §`sec:ourproof-repro`《Reproduction of the Contemporaneous Our Proof Certificate (in progress)》**（`paper/k2/main.tex` +34 行）+ 新增 `.zenodo.json`（71 行）+ `references.bib` +8 行（`ShenLi2026Global12`）。作者署名 `Claude` + `Co-Authored-By: Claude Opus 5.5` |
| `4a1fa0c` | 01:46:01 | tag `v2.1-interim` |
| `4873557` | 01:51:25 | Zenodo description 改为由论文摘要生成（LaTeX 数学保留给 MathJax）；dedication 移到 notes |
| `53eedbf` | 01:52:16 | tag `v2.1.1-interim` |
| `5b97393` | 01:53:26 | 加通讯作者 ORCID `0000-0003-2612-6296`（Song, Xidan） |
| `0fa50e2` | 01:56:24 | **重写摘要**（把 2 层的 Theorem/Corollary 列举压成一段）+ 重新生成 Zenodo description |
| `9367138` | 01:56:50 | tag `v2.1.2-interim` |
| `b86e6fe` | 02:01:23 | **重编译 `main.pdf`**（671,889 → 682,355 字节）、修摘要间距、`version: 2.1.3-interim`、新增 `paper/k2/tools/sync_zenodo_abstract.py`（100 行） |

**关键时序结论**：`v2.1` / `v2.1.1` / `v2.1.2-interim` **三个 tag 的 `main.tex` 都已经包含复现小节**（因为 `93c4ab9` 在它们之前），但**三个 tag 的 `main.pdf` 都不含该小节**——`b86e6fe`（未打 tag 的 2.1.3-interim）才第一次把 PDF 重编译。`v2.1.2-interim` 的 `.zenodo.json` 自曝了这一点：「The bundled paper/k2/main.pdf predates this section; compile paper/k2/main.tex for the current text.」

### 3.3 《Reproduction of the Contemporaneous Our Proof Certificate》逐项还原

被复现对象：Shen–Li（Our Proof）**Zenodo 24603388**，仓 `Our-Proof/The-global-1-plus-2-Goldbach-conjecture` @ `d5de7d8`。其 `43 ≤ log N ≤ 4600` 由**定向舍入 Python 验证器**在 **2,019 个闭格**上认证（其 §4）；**只有 §2、§3**（`42.83 ≤ log N ≤ 43` 与 `log N ≥ 4600`）被 Lean 形式化。

**(a) 用作者代码重放**

| 项 | 结果 |
|---|---|
| 命令 | 在作者 `section-4/` 目录**未修改**运行 `python -B verify.py` |
| 覆盖性 | 读入 **104 个记录 run**，重建有理格端点，确认格**无缺口覆盖 `[43, 4600]`** |
| 正下界 | 每格正下界，**最小余量 `0.000011896`**，在 `[949/16, 15185/256]` |
| 全量重算 | `python -B verify.py --replay all`：**前 22/104 个 run 已重算**（覆盖 `43 ≤ log N ≤ 62`），逐行与记录数值吻合；其余**仍在运行** |
| 作者自述的局限 | 「Because it uses the authors' code, it cannot detect a mismatch between that code and the manuscript's formulas.」 |

**(b) 独立重实现（`189 ≤ log N ≤ 4600`）**

| 项 | 结果 |
|---|---|
| 独立程度 | 只读论文解析注记 `section-4/analytic-bounds.tex`；**未读作者的验证器与内部复核脚本**；自己的格覆盖与筛参数（`z`, `y`, 层 `θ`, 中等素数分片, 求积网格）自选；**算完后**才看作者日志做对比 |
| 计划格数 | **910 格**，二进宽度 `2^{⌊log₂(a/200)⌋}` |
| 外部输入（与论文相同） | Dirichlet GRH；Grenié–Molteni 进程估计（其式 (1) 形式）；Lee–Nosal 的 `ϑ(x)` 与 `Σ_{p≤x}1/p` 显式界（RH 下） |
| 自行重推 | 离散代价 Rosser 递推及其支撑矩、Chen 不等式与三重分解、平滑 majorant、Mellin 与显式公式界、零点计数常数（**得到 `8.52`，论文用 `12`**） |
| 算术 | **向外舍入 IEEE 双精度**，常数用 `mpmath` 区间算术包络 |
| **已完成** | **前 91 格**，**无缺口覆盖 `189 ≤ log N ≤ 269`**，每格严格正下界；**最小余量 `0.00997`**，在 `[200, 201]`，单位 `XV_N(z)` |
| 抽样测试格 | 8 个（`189`, `228`, `310`, `500`, `980`, `1845`, `3000`, `4550 ≤ log N ≤ 4600`），全正，余量 **`0.0095`–`0.043`** |
| 未完成 | `269 ≤ log N ≤ 4600` 的完整覆盖**仍在运行**；「Until it is complete, we make no claim about the cells not listed here.」 |

**作者最薄格 `310 ≤ log N ≤ 315` 的对比表（论文 §`sec:ourproof-repro` 原表）**

| | 我方（Visio） | 作者日志（run 095） |
|---|---|---|
| ordinary budget（下界） | `0.232106` | `0.231056` |
| switched principal term（上界） | `0.220131` | `0.229792` |
| character remainder（上界） | `0.002493` | `0.000968` |
| **net lower bound** | **`0.009482`** | **`0.000296`** |

Visio 的最优层 `θ = 0.47`、作者 `θ = 0.46`；在 `θ = 0.46` 下 Visio 的 net 是 `0.006934`。两侧下筛容量分别优化后**一致**（`K₋ = 614`，步长 `1/4`）。论文明确写：「Each net value is a proven lower bound for the same normalized weighted count, so the larger value indicates a less conservative estimate, not a discrepancy.」

**「这不建立什么」（作者自述，我方逐字记录）**

1. (b) 只计划覆盖 `189 ≤ log N ≤ 4600`，目前只完成上述子区间；
2. **未**重实现二次权区间 `43 ≤ log N ≤ 106`，也**未**重实现 `106 ≤ log N ≤ 189`（**含作者最薄的格**）；
3. **未**重建作者的 Lean 形式化（Lean `v4.35.0`，Mathlib `56a0058`）；
4. Visio 的验证器是**向外舍入的数值计算，不是 Lean 证书**，且共享上述外部输入；
5. Visio 自己的 1+2 形式化走的是**不同路线**，不构成对作者结果的验证。

**我方判定**：这是一份**诚实标注为 in-progress** 的第三方交叉核对。它的价值在于**独立重推了 Chen 切换筛的离散代价记账并得到不同的零点计数常数（`8.52` vs `12`）与更不保守的 net**，且两侧下筛容量一致（`K₋ = 614`）——这是对 Our Proof 证书的**正向旁证**（至少说明其 §4 数值在 `310–315` 这一格上可被独立重推复现）。但**它不验证 Our Proof 的 Lean 形式化（§2/§3），也不验证作者最薄格所在的 `106–189` 区间**。

### 3.4 独立 Windows 复现报告 —— **契约前提需更正**

契约写「`main@bf1bf3f` 合并的独立 Windows 11 复现报告（PR #9 `Lucifer-St`、PR #10 `Qmhou`、PR #11 `NSWDMO`、PR #13 `CarinaNebula18131`）」。**经 GitHub API 核对：只有 PR #13 被合并。**

| PR | 作者 | 状态（2026-11-30 12:00 CST） | 被验证 commit | 已完成 | 未完成 / 遗留假设 |
|---|---|---|---|---|---|
| **#9** | `Lucifer-St` | **open（草稿）**，创建 00:37:31Z，2 commits / 2 files | `ce2f7538fd` | 7 个文件 MD5 + SHA-256 全匹配；静态审计 4/4；独立挑战声明已编译；记录了锁定版 Lake 对指南 `-j` 参数的实际输出 | **全量构建仍在从空缓存进行中**；构建 / 公理审计 / 内核回放结果待更新 |
| **#10** | `Qmhou` | **closed，`merged=false`**（关闭 00:59:06Z），1 commit | `98181f8ef5` | 两份摘要清单各 7/7；`quick_verify.py` 4/4；报告列明大区间定理与全偶数定理的前提 | **完整构建及其下游核验待实测** |
| **#11** | `NSWDMO` | **closed，`merged=false`**（关闭 01:51:32Z），1 commit | `ea6997f5cf` | MD5 / SHA-256 各 7/7；`quick_verify.py` 4/4；用锁定 Lean 4.36.0 **重检 6 条定义等价性 + `smallEven_below_200` + `finiteSmallEven_of_tail`**，附实测通过的复跑代码 | **全库构建、顶层模块回放、外部检查器均未执行** |
| **#12** | `jianchang167` | **closed，`merged=false`**（关闭 02:57:08Z），2 commits | `ea6997f5cf` | AI 辅助；完整性脚本通过；Git blob 校验和匹配；Mathlib 缓存已获取 | **全量构建在可用内存降到约 1 GiB 时中断**；**不声称任何内核回放或完整证明验证** |
| **#13** | `CarinaNebula18131` | **✅ merged**（2026-11-30T03:16:48Z = **11:16:48 CST**）→ `main@bf1bf3f` | `ea6997f5cf`（证明锁提交 `c47c50856b` 在历史中） | 见下 | 见下 |

**PR #13（唯一合并者）细节**——Windows 11 x86_64 / Intel i7-13650HX（20 逻辑核）/ **63.6 GiB RAM** / Lean `v4.36.0`（`611c117b`）/ Mathlib `fc4f59e577fe`（复用官方 olean 缓存）/ Python 3.14.7 / **本地补丁 None**：

- **校验锁**：`CHECKSUMS.md5` + `CHECKSUMS.sha256` **7/7 逐字节吻合**（含 `paper/k2/main.pdf`，md5 `356c50258c4af323…`；**Windows `core.autocrlf=true` 需按 LF 规范化**——与我方 Wave 6C 的 Windows 审计红线一致）；
- **静态审计**（全部 **6,961** 个 `k2/` Lean 文件）：`Challenge.lean` / comparator 声明文件之外**无真实 `sorry`/`admit`**；**0** 个自定义 `axiom`/`opaque`/`constant`/`unsafe`/`native_decide`/`@[extern]`/`skipKernelTC`/`#eval`；约 **30k** 个 `decide + kernel` 证书；
- **上游对齐**：`DirichletLNonvanishingRightOfHalf` 与 `lsernau/grh-lean@72fead10` **逐字相同**；
- **`quick_verify.py` 4/4 PASS**（本地重跑）；
- **分层构建**（项目从零构建，仓内不追踪 `.olean`）：`lake build Challenge` ✅ **30 s**；`BuchstabSwitchingK2.Main` ✅；`TailPureGRH.EastTrackClosure` ✅（**8,453 jobs，exit 0**）；部分：`CoarseLinearBridge` **157/363** 模块、`SwF1RoundedAll` **117/785** 模块，**0 编译错误**；
- **本次实测公理审计**（非维护者日志）：跨层 **16 条定理**，`#print axioms` = `[propext, Classical.choice, Quot.sound]`，**无 `sorryAx`**；
- **`leanchecker -v`**：`BuchstabSwitchingK2.Main` ✅ **130.9 s**、`TailPureGRH.EastTrackClosure` ✅ **111.2 s**，均 EXIT=0；
- **诚实限制**：**全量构建（`lake build BuchstabSwitchingK2`，6,748 模块 / 425 MB）未完成**，20 核工作站实测投影 **8–10 h**，超出 ≤3 h 复现时间盒 ⟹ **最终顶层定理的 `#print axioms` / `leanchecker` 回放 / `leanexport` 均未执行**；仓内不追踪预构建 `.olean`、无 CI；既有社区 PR（#9/#10/#11）同样只是部分复现；
- **被验证的断言是条件性的**：Dirichlet GRH（显式假设）+ **未形式化的 `External.SmallEvenPremise`**（`4 ≤ N < 4×10¹⁸`，**内核内只证到 `N < 200`**）。报告明确写「It should not be paraphrased as an unconditional proof of Chen's theorem.」
- **AI 辅助披露**：验证执行与报告撰写由 AI 代理完成（DeepSeek Harness / DeepSeek 模型），提交前由人类成员 `@CarinaNebula18131` 审阅。

`bf1bf3f` 只改 `k2/reproduction-reports/README.md` 的 ledger 表（+1 行），把 @CarinaNebula18131 记为「部分复现 / 全量构建未完成（预计 8–10 h）/ `leanchecker` PASS（`Main`、`EastTrackClosure`）/ 16 条分层定理 `#print axioms` 仅三条标准公理」。

### 3.5 复现卫生发现（精确，非指控）

- `main@bf1bf3f` 上 `paper/k2/main.pdf` 的 md5 = **`356c50258c4af323a81ec18ee6e23c73`**，与 `verification/v2/CHECKSUMS.md5` 锁**一致**（PR #13 核对的正是这一份）。
- `paper/ourproof-reproduction@b86e6fe` 上 `paper/k2/main.pdf` 的 md5 = **`e48ce7b1dc0d317544a8d51ff00f2b7b`**（重编译，含复现小节）。
- **Zenodo 记录 `24667774`（`10.5281/zenodo.24667774`，`publication_date 2026-11-30`，`updated 2026-11-30T02:07:12Z = 10:07 CST`）** 的 `main.pdf` 大小 **682,355 字节**、md5 **`e48ce7b1dc0d3175…`** —— **与仓内锁文件不一致**，是分支上重编译后的版本；同记录另带 `Visio-Vanitas/buchstab-switching-v2.1.2-interim.zip`（175,803,627 字节）。Zenodo API 的 `metadata.version` 字段为 **`null`**，版本信息只在描述/notes 里。
- 也就是说：**「`v2.1.2-interim` 这个名字」同时指向两个不同的 PDF**（tag 上的旧版 vs Zenodo 上的新版），而 `.zenodo.json` 的 notes 只警告了 tag 侧。**建议**：给 2.1.3-interim 打 tag 并同步更新 `CHECKSUMS`，或在 Zenodo notes 里写明所附 PDF 的 md5。
- `conceptdoi = 10.5281/zenodo.24667646`；`versions` 列表在 API 返回中为空（该记录是 concept 的首个/唯一版本）。

### 3.6 我方状态声明（严禁冒充）

- **本轮我方对 Visio K2 未做任何本地构建**：未 `lake build`、未 `lake env lean AxiomsCheckK2.lean`、未 `quick_verify.py`、未 `leanchecker`、未 `leanexport`、未下载 5.66 GB 导出件。全部 Visio 结论来自**只读**的 `git ls-remote` / `git log` / `git show`（`--filter=blob:none --no-checkout` 克隆到 `C:/temp/w9a_visio`）+ GitHub REST API + Zenodo API。
- 因此：**我方对 K2 仍无独立 L2**。上文所有「✅」都是**引用第三方报告**，不是我方验证。
- 受保护仓 `D:/hajimi/buchstab-switching` **未被读取也未被修改**（本轮全部走临时克隆，避免任何工作树副作用）。

---

## 4. 对我方的可执行结论

### 4.1 可直接吸收（正面）

| # | 结论 | 依据 | 建议动作 |
|---|---|---|---|
| **9A-N1** | **`dyadic_shell_bound`（二进壳缩减）**：可加壳 + 逐壳界 `scale·(length/a + b²/a)` ⟹ 总代价 `scale·(2·length/lo + 8·hi)`，**二次降线性** | `B22ExtendedExteriorReduction.lean:13-46`（666 行全读，常数我方复算） | 作为**记账引理**并入我方 B13 外弧工具链；与 `tools/kloosterman_fraction_budget.py` 的分母区间扫描配套。**同时吸收「分母截断可推到 `n/(H·L⁶)`」这个新自由度** |
| **9A-N2** | **`endpointRemoval_bound` 的能量配平范式**：`(1/2)(scale·removed + scale⁻¹·combined)`，取 `scale = 2L⁶` 平衡 `n/L⁷` 与 `4nL⁵`，得 `2n/L` | 同上 `:472-490` | 我方任何「截断小加数」步骤照此配平，可省掉逐项估计 |
| **9A-N3** | **四个自包含无条件工具模块**：`B13BilateralVaughanReduction` 10,029 行（**B13 Type-II 双边 Vaughan 归约等价定理，弧参数 `q ≤ ⌊n^{1/3}⌋`、`H = 256⌊n^{1/3}⌋(log₂(n+2))²`、`U = ⌊n^{1/16}⌋` 与我方 B13 硬核同一组**）、`BinaryShiftShortMixedEnergy` 3,545 行（**`Σ_{m∈[X,X+H)} #{e ≤ log₂X/2 : m−2^e 素}² ≤ C·H`，`X³ ≤ H⁴ ≤ X⁴`——我方 Linnik–Goldbach「二进峰」线的直接输入**）、`QuarticSquareSlice` 944 行（**对角尺度四阶幂三重碰撞界 `≤ C M^ε|A|³`**）、`FiniteMajorPhaseReducedParseval` 114 行（精确离散 Parseval）。**全部只 import Mathlib**，NSZ/GRH 零命中 | `work/closure_report.json` + 定理逐字 | ① `B13BilateralVaughanReduction` 作为我方 `tools/kloosterman_fraction_budget.py` 的**独立参照实现**（注意它也只是归约，不是新界）；② `BinaryShiftShortMixedEnergy` 并入 Linnik–Goldbach 线（Wave 5B/6A/7B）；③ `QuarticSquareSlice` 评估用于 ZAEH / 零点对和坐标统计与四次矩大谱；④ `FiniteMajorPhaseReducedParseval` 作为零 Mathlib 依赖的离散 Parseval 基元。**引用前必须逐条读证明体**（`B13BilateralVaughanReduction` 改编自 `openai/math GeometricCharacterBound`，与 NSZ 同上游谱系） |
| **9A-N4** | **`large_quadratic_convolutions`（二次值域四阶矩大筛）**：`H⁴|A|² ≤ C X^ε M² (Σu²)(Σv²)²`，输入是 `‖primeSum u‖_∞` 与两个 ℓ² 能量 | `Taskbce6:18529` | 对**任何稀疏目标族**可用（例：「`n=p+2` 中 `p` 取自稀疏素数族」的例外集、中心例外集在多项式值域上的截面）。**不可用于 1+1**（见 4.2 9A-E2） |
| **9A-N5** | **Visio 对 Our Proof 证书的独立重推给出正向旁证**：`310 ≤ log N ≤ 315` 格上独立 net `0.009482` vs 作者 `0.000296`；两侧下筛容量 `K₋ = 614` 一致；独立得到零点计数常数 `8.52`（论文用 `12`） | `paper/k2/main.tex` §`sec:ourproof-repro` | 我方在引用 Our Proof §4 数值时可注明「已被 Visio 独立重推复现于 `189–269`（91 格）与 8 个测试格」；但**最薄格所在的 `106–189` 仍未被任何人独立复现** |

### 4.2 死路 / 障碍（本轮新增）

| # | 死路 / 伪证明特征 | 精确障碍 | 证据等级 | 替代方向 |
|---|---|---|---|---|
| **9A-E1** | 「`ChenSquareTargets` 是 100% 无条件定理（不含 NSZ / GRH）」 | **不成立**。15 模块 / 176,865 行闭包含 `FrontierNoSiegelZero`（8,963 行，sha256 `bdc406db680a0d18…` = Wave 7A/8A 已审计的同一份），在 `Taskbce6:17873` 被 `nonprincipal_log_region` **真实消费**（`obtain ⟨b,hb,hsiegel⟩ := …`），11 步链上溯到 Cut 第 4 子任务。`nonprincipal_log_region` 的陈述（「对**全体**非主特征含二次特征，`1−c/log(qT)` 内无零点」）**就是「无 Siegel 零点」的等价表述**。`GRH` 不在假设里（14 处命中全是 `FrontierSkirtPolylogModuli` 的 7 个 `section GoldbachGRH…` 段名） | ⚫ 源码逐行 + 闭包脚本 + 依赖追链 | 引用时必须写「条件于无 Siegel 零点（未评审）」；与 Wave 7A/8A 的 `FrontierNoSiegelZero` 定级合并叙述 |
| **9A-E2** | 「二次值域上的例外集幂节省（`#{t≤X : ¬good(6t²+4)} ≤ X^{1−δ}`）的技法可迁移到 1+1 或中心例外集」 | **不成立（结构性）**。幂节省完全来自目标集的**稀疏性**：`{6t²+4 : t≤X}` 在 `[1, 6X²+4]` 中密度 `≈ X^{-1}`；`large_quadratic_convolutions` 的四阶矩界对全体偶数**等价于 1+1 本身**；`grid X` 只有 `log₂(6X²+4)×44` 个块（`|grid| ≤ X^e`），对全体偶数的 `X` 个目标**并集界失效**；`chen_convolution_zero` 的开关是**模 6 残基类**，1+1 的障碍是**奇偶**（Wave 4A/4B 已证模残基类给不出开关） | ⚫ 源码 + 结构对比 | 仅用于**稀疏多项式值域**上的例外集；1+1 仍需奇偶破缺机制 |
| **9A-E3** | 「`ChenOppositeShifts` 只是一个条件性包装，可忽略」 | **不准确——它是承重依赖**。`FrontierNoSiegelZero` 在 `:916 quadratic_gap_at_level` 被直接消费，并沿 14 步链（`rev_final_box → equation_eight_one_rev → rev_cramer_on_frozen_test → rev_presieve_to_cramer → original_variable_model → cubic_scale_model_error → primitive_model_approximation → twisted_model_windows → gallagher_primes → nonprincipal_gallagher_bound → nonprincipal_zero_mass → paper_real_zero_gap → quadratic_gap_at_level`）从主定理可达。**Siegel 零点假设经「Gallagher 素数区间 → 非主特征零点质量 → 实零点间隙」进入主筛法**，不是可选分支 | ⚫ 依赖追链（`work/dep_trace.py`） | 同 9A-E1 |
| **9A-E4** | 「`dyadic_shell_bound` 能改善 B13 硬核」 | **不成立**。归约后总代价 `≍ (H/n)·E·hi`，对 B22 给 `n·L^{-1}`——**只省一个对数**。Wave 8C 精确有理账本：硬核 3,066 格中「对 n 平均」开 0 格、「Type-I² 解耦模数」开 0 格；对数级节省**不改变任何格的符号**。能开格的是指标鲁棒 Titchmarsh 幂节省（开全部）与 Type-I 分布水平 `θ_I ≥ 0.6536`（开 59.1%） | ⚫ 我方复算 + Wave 8C 账本 | 作为记账引理 + 「分母截断可推到 `n^{2/3}` 量级」的新自由度，**不作破局工具** |
| **9A-E5** | 「Visio `main@bf1bf3f` 合并了 4 份独立 Windows 复现报告（#9/#10/#11/#13）」 | **不成立**。只有 **#13（CarinaNebula18131）** 合并（11:16:48 CST）；**#9 仍 open 草稿**；**#10 / #11 / #12 均 closed 且 `merged=false`**。且**四份全是部分复现**：无一完成 `lake build BuchstabSwitchingK2`（6,748 模块 / 425 MB，20 核 63.6 GiB 机器投影 8–10 h）。#13 明确未跑最终顶层定理的 `#print axioms` / `leanchecker` / `leanexport` | ⚫ GitHub API | 引用社区复现时按「部分复现」计；我方若要独立 L2 需按 Wave 4C 的 subfish 经验预留 ≥32 GB RAM / 64 GB 页面文件 / 数小时 |
| **9A-E6** | 「Visio `v2.1.2-interim` 发布里的 PDF 就是含复现小节的版本」 | **不成立（且方向相反）**。三个 tag（`v2.1`/`v2.1.1`/`v2.1.2`）的 `main.tex` **都含**复现小节，但 `main.pdf` **都不含**（`b86e6fe` 未打 tag 的 2.1.3-interim 才重编译）。**Zenodo `24667774` 上传的 PDF（md5 `e48ce7b1…`）是新版**，而仓内 `verification/v2/CHECKSUMS.md5` 锁的是旧版（`356c5025…`）⟹ **同名不同 PDF** | ⚫ md5 实算 + Zenodo API | 引用时写明 PDF md5；建议维护者给 2.1.3-interim 打 tag 并同步 `CHECKSUMS` |
| **9A-E7** | 「Visio 的复现报告验证了 Our Proof 的 1+2 证书」 | **不成立**。它只做了两件事：用**作者自己的代码**重放 22/104 个 run（因此**检测不到代码与论文公式的不一致**），以及在 `189 ≤ log N ≤ 4600` 上**独立重实现**（目前只完成 `189–269` 共 91 格 + 8 个测试格）。**未**重实现 `43–106`（二次权）与 `106–189`（**作者最薄格所在**）；**未**重建作者的 Lean（`v4.35.0` / Mathlib `56a0058`）；Visio 的验证器是**向外舍入数值计算，不是 Lean 证书**；且**共享**外部输入（GRH / Grenié–Molteni / Lee–Nosal） | ⚫ 论文逐字 | Our Proof 证书的 Lean 侧（§2/§3）与 `106–189` 区间**至今无任何独立验证** |
| **9A-E8** | 「`ChenOppositeShifts` 的 17 模块闭包都是承重的」 | **不成立**。`import Conjectures.Cuts.Refute381823bab84c203ff962aeb2`（2,825 行，一条对「粗糙数下界」猜想的**证伪** Cut）是**死 import**——其唯一全限定定理名在文件中只出现在 import 行 | ⚫ `grep -c` = 1 | 审计时按 statement 追链，不按 import 列表；`work/import_usage.py` 可复用（注意短名碰撞） |
| **9A-E11** | 「`29/225` 在 arXiv 全文 / Zenodo / MathOverflow / GitHub / Lean Zulip **全部 0 命中**」（Wave 8B §A 的先验检索结论） | **不成立——被本轮巡检推翻**。Zenodo **`10.5281/zenodo.24664004`**（`conceptdoi 10.5281/zenodo.24664003`，**created 2026-11-29T21:58:28Z = 11-30 05:58 CST，早于 Wave 8B 的检索**）就是 29/225 的公开预印本：Andrew D. Droll《Goldbach's conjecture holds for all but $O(X^{0.129})$ even numbers up to $X$》。我方下载 LaTeX 源逐字核对：`E(X) ≪_θ X^θ`（`θ > 29/225`）+ 加性能量下界 `E_k(A) ≥ (#A)^{2k}X^{-(29/225+ε)}` + `θ > 83/641` 的多表示 + Kloosterman 假设 (eq:pkb) ⟹ `19/150`；**两个更锐目标 `64209/500000 = 0.128418` 与 `6183/50000 = 0.12366` 明确标为「certificate-based announcements」，「The analytic admissions and transfers needed for these targets remain to be supplied」**；eq:pkb 的 `(1+|τ|)^7` 一致性**自述为 sketch**。Lean 侧就是 `2batsloverandomartifactromps-dotcom/goldbach-frontier`（= Wave 6C/7B/8B 审计对象），HEAD 已从 `5d25f215` 前进到 **`c4d6a49c12`（11-30 01:21:15Z = 09:21 CST）**，其间 `f18e18fa44` 把两篇论文与详细伴随稿纳入仓，另有《Two primes and four powers of two》（`K=4`）。AI 声明：与 Claude / Gemini / GPT 三个系统「joint work」。**Wave 8B 之所以漏检，是因为按字面 `29/225` 检索，而标题里写的是十进制 `0.129`** | ⚫ Zenodo API + LaTeX 源逐字 + GitHub API | **先验检索铁律的教训：检索式必须同时覆盖分数形式与十进制形式**；引用 29/225 时改引 Droll 预印本（未评审）。**核心定级不变**：整条链条件于 Alpöge 的未评审 Lean GRH；两个更锐指数是公告而非定理（与 Wave 8B 红队 ②③ 独立吻合）。**P0：复核 `c4d6a49c12` 是否仍满足 Wave 8B 对 `5d25f215` 的全部结论** |
| **9A-E12** | 「`goldbach-wide-signed-unconditional` 是无条件结果」（仓名自述） | **不成立**。子代理在 `yumehanab1/goldbach-wide-signed-unconditional` 的记录中读到：它需要 **`Re s > 7/8` 内无零点**，**RH 单独不够**；从未提交，声明被**退回**。与 Wave 6C 记的「诚实阶段归档」一致，但「无条件」三字是错的 | ⚫ 子代理只读检索（`rm_yumehanab1__goldbach-wide-signed-unconditional.txt`） | 引用时写「条件于 `Re s > 7/8` 无零点」；与 6C-E3 合并叙述 |
| **9A-E13** | 「`tools/goldbach.py` 可提交任意条件性证明」 | **不成立（当前状态）**。`ResearchSupport.GRH` 被标注 **"temporarily disabled"**，**所有 GRH 条件性 desk 提交被闸门挡住**（子代理在 `Kochimata-Sanae/grh-unconditional` 的记录中读到） | ⚫ 子代理只读检索 | 我方若要提交 GRH 条件性 Cut/Lei 需先确认该闸门状态；这也解释了今晨合入的三个定理**都不依赖 GRH**（`ChenSquareTargets` 走 NSZ、`B22` 无条件） |
| **9A-E14** | 「MO Q501900 提供了关于 MV §18.3 机制的新数学内容」 | **不成立——但核验债已关闭**。提问者 `tomos`（uid 110603），**2025-10-21T16:12:12Z**，最后活动 2025-10-22，**0 个回答**（2 条评论均为标签礼节）。问题逐字是：「若已知 `ψ_χ(β) ≪ √x` (2) 但 `a/q` 处仍只有 `√(qx)`，能得到什么？」——**13 个月无人回答，是例外集关键路径上无人认领的槽位**。另：Wave 8B 记的「MO 被 WebFetch 拦截」有解——`mathoverflow.net/api/…` 与 `/2.3/` 均 **404**，须用 `api.stackexchange.com/2.3`（HTTP 200 已验证） | ⚫ HTTP 200 实测 + 我方独立复核 HTML | **可考虑认领该 MO 问题**（我方 Wave 8B 已有完整的 `X^{1/2}` 文献基线与 frontier 29/225 骨架）；检索 MO 一律用 `api.stackexchange.com/2.3` |
| **9A-E15** | 「无条件 1+1 的 Lean 形式化已出现」（Zenodo `24604382`，秦子泰，11-30 08:11 CST 修改） | **不成立（仅「声称」）**。记录只附 **PDF + 132 MB `.rar`（「Chapters 1–14」）**，**无任何内核检查的 1+1 定理**；自 10 月 1 日起第 5 次修订。我方 Wave 4A/4B 的奇偶墙 No-Go（`c* ≈ 0.6556 < 1`、`exists_adversarial_nu_omega_two`）与 Wave 8C 的价格账本（Ω=2 价格 Θ(1)，差 27×–81×）**先验地**排除此类无条件 1+1。同理 `24648411`（Muzzini「Anatomy of a Counterexample」）为「声称反例」 | ⚫ Zenodo API + 我方先验 No-Go | 登记为「声称」，**不得作为事实引用**；若要红队，先要求其给出可内核检查的陈述 |
| **9A-N5**（正面） | **Zenodo `24665102`（Allouch v3）：「对 N 平均 + Parseval」在「几乎所有 N」的问题上是有效武器** | Akeno（arXiv:2508.02769）给 `H = 56,250,000`，Allouch 给 **`H = 246`**（= Polymath 素数间隙界，也是 BV level 1/2 的方法极限），**不用 Akeno 任何结果**。三个新成分：① **既然只需「几乎所有 N」，承载伴侣素数的和可对 N 平均**，由 Parseval + `Λ − Λ_R` 的一致性给出**任意 level < 1** 的筛权渐近，Maynard–Tao 比只需 `M_{k,ε} > 4`；② 单移动伴侣的单侧判据，**固定 50-元组直径 246**，存在性穷举证明；③ **新形状筛权（三乘积之和）**，`M_{50,1/25} ≥ 4.00164` 用精确整数 + ball 算术认证。v3 取代 v1（35,910）与 v2（270） | ⚫ Zenodo API 摘要逐字 | **这正是我方 Wave 8C 8C-E1 判死的「对 n 平均」技巧的正面反例**：它对「几乎所有 N」有效、对「每个 N」无效——**精确印证我方 8C-E1「对角项 `X·Σ|c|²` 永远赢不过单点 ℓ² 界」的结论边界**。可作为我方 B13/例外集「何时可以平均」的方法论参照 |
| **9A-N6**（正面） | **Zenodo `24664480`（Kishimoto，06:23 CST）：零点自由区轨道的障碍定理** | 「帰納的無零点帯延長のゼノン壁補題」——**归纳式零点自由区延拓 + 零点间距控制无法闭合：所需下界被零点计数律证伪**；附 `ZenoWall.lean`，**无 sorry** | ⚫ Zenodo API | 与我方 6B-E5 / 8A-E1（NSZ 线）、Wave 8C 的 Pintz–Althöfer「共同零点自由半平面 `Re s > θ₀`」直接相关。**P0 深审对象**：它可能直接证伪「靠归纳延拓零点自由区来改善例外集」的一整类路线 |
| **9A-N7**（正面） | **`rh-polymath.zulipchat.com` 是公开、活跃、且零 Goldbach 内容的协作渠道** | 窗口内 40 条消息 / 9 个话题，**无任何 Goldbach 话题**；Tao 2026-11-24 客座博文明确邀请子项目并示意可用化名发表 | ⚫ 子代理无头浏览器实读 | 可作为我方「每隔几小时检索 + 协作」的公开渠道；Zulip API 401，无头浏览器内 `fetch` 仅对 web-public 频道有效 |

### 4.3 待办（按优先级）

- [ ] **P0** ⭐ **复核 `goldbach-frontier@c4d6a49c12`**（Wave 6C/7B/8B 审计的是 `5d25f215`；此后新增 `f18e18fa44` 论文与伴随稿、`c4d6a49c12` 作者贡献记录、《Two primes and four powers of two》）。同时把 29/225 的引用改为 **Droll 预印本 `10.5281/zenodo.24664004`**（未评审），并修正 Wave 8B §A 的「0 命中」结论
- [ ] **P0** ⭐ **深审 Zenodo `24664480`（Kishimoto「Zeno-wall lemma」）**——它声称归纳式零点自由区延拓 + 零点间距控制**无法闭合**，直接命中我方 NSZ / 零点自由区轨道
- [ ] **P0** 给 `ChenSquareTargets` / `ChenOppositeShifts` / `ChenCubicResidueSummands` 的「无 Siegel 零点」依赖**建档**：把 9A-E1/9A-E3/9A-E10 并入 Track A 障碍库，与 6B-E5 / 8A-E1 合并叙述（三者依赖的是**同一份** `FrontierNoSiegelZero`，sha256 已核对一致）
- [ ] **P0** 读 `B13BilateralVaughanReduction`（10,029 行）与 `QuarticSquareSlice`（944 行）的**证明体**，确认其无条件性与可复用性（前者改编自 `openai/math GeometricCharacterBound`，需与 Wave 7A/8A 的 NSZ 审计区分开——几何特征和界是经典无条件结论）
- [ ] **P1** 把 `dyadic_shell_bound` + `endpointRemoval_bound` 的能量配平范式并入我方 B13 工具链；评估「分母截断可推到 `n/(H·L⁶)`」对 `kloosterman_fraction_budget.py` 的影响
- [ ] **P1** 复核 `Taskec8ca83430e2a9ce530c235f`（6,963 行）的解析内容——它是 B22 归约链上**唯一**未被本轮审计的承重模块
- [ ] **P1** **按小时轮询 Zenodo `24659380`（KenRui Lin，v7.0.0，两天 6 个 release）**并做 L1 命题保真核验；与我方 Wave 8C 的 Kloosterman 分数 / 模数解耦对照
- [ ] **P1** 1+a 数值基线对账：`arXiv:2606.05224` Li–Liu 1+1.9 / Zhu 1.73307 / `Nero-17` 1.737365562 / Wave 5A 的 1.74695
- [ ] **P1** 跟踪 Visio `v2.1.3-interim` 打 tag / `CHECKSUMS` 同步；跟踪 Our Proof `106–189` 区间是否被任何人独立复现
- [ ] **P2** 评估 `large_quadratic_convolutions` 在我方「稀疏目标族例外集」上的用法；评估 Allouch `24665102` 的「对 N 平均 + Parseval」方法论（8C-E1 的正面对照）
- [ ] **P2** 认领 **MO Q501900**（13 个月 0 回答，例外集关键路径）；MO 检索一律用 `api.stackexchange.com/2.3`
- [ ] **P2** 若要做 Visio K2 的独立 L2：按 Wave 4C 经验预留 ≥32 GB RAM / 64 GB 页面文件，全量构建投影 8–10 h（20 核 63.6 GiB 实测），并先解决 Windows `core.autocrlf` 的校验和陷阱
- [ ] **P2** 修复/重试 `ai4s-local` MCP（本会话 `CONNECTION_CLOSED`），恢复 AI4S `goldbach` 题池只读情报
- [ ] **P2** **arXiv 腿在下一个公告边界后重跑**（本轮无信息量：math.NT 最新提交停在 2026-11-26T19:10:23Z）；检索式必须同时覆盖分数形式与十进制形式

---

## 5. 证据文件与脚本清单

| 文件 | 内容 |
|---|---|
| `work/closure_scan.py` | 传递 import 闭包 + 12 类禁用构造扫描 + `GRH`/`FrontierNoSiegelZero`/`#print axioms` 计数（纯标准库） |
| `work/closure_report.json` | 三个目标 + 四个工具模块 + `ChenCubicResidueSummands` 的闭包报告（模块清单、行数、命中） |
| `work/dep_trace.py` | 顶层声明依赖图 + 从主定理出发的最短依赖链（处理 `open` 后的点限定名，名字长度阈值 ≥6） |
| `work/import_usage.py` | 被 import 模块的声明名/命名空间在目标文件中的引用检查（**短名会碰撞**，以唯一全限定名判定为准） |
| `work/wave9a_chen_square_l1.py` + `.out` | Cut 三个纯算术子任务（h1/h2/h3）的独立暴力验证：`s = 1..300` / `t = 1..300` / `X = 1..200` **全部 0 失配**；并确认目标非空（`#{t ≤ 300 : 6t²+4 不是两陈素数之和} = 0`） |
| `work/make_previews.py` | PIL 预览渲染器（无 numpy/matplotlib）→ `out/previews/preview_{1..4}_*.png` |
| `work/append_ro.py` | 只读文件追加工具（清只读 → 追加 LF → 恢复原权限位） |
| `work/news_patrol.md` / `work/news_sweep.md` / `work/dead_ends_wave9a.md` | 本轮追加到 `NEWS_WATCH.md` 与 `DEAD_ENDS_AND_EXPLORATIONS.md` 的原始载荷 |
| `work/sweep/SWEEP_FINDINGS.md`（833 行）+ `work/sweep/*.{json,xml,html,txt}` | 全网广度巡检完整记录与原始落盘（每条查询的 HTTP 状态、arXiv API XML、MO 页面、Zenodo/GitHub API JSON、Zulip 抓取） |
| `work/zenodo_24664004/{src.zip,main.tex}` | Droll 预印本 LaTeX 源（54,692 字节 zip → 167,732 字节 `.tex`），用于逐字核对 29/225 的陈述、eq:pkb、两个证书公告 |
| `work/ourproof_goldbach.html` | `https://our-proof.com/goldbach` 抓取件（HTTP 200，75,641 字节） |
| `C:/temp/w9a_gp` | `goldbach-proofs` 临时克隆（`--depth=50`，HEAD `ffba363`）——**结单后已清理** |
| `C:/temp/w9a_visio` | `buchstab-switching` 临时克隆（`--filter=blob:none --no-checkout`）——**结单后已清理** |

**只读性自查**：本轮对 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`、`D:/hajimi/our-proof-work` **零操作**（未 `git` 任何子命令、未打开文件）；对 `research_hub` 只做了读取，`NEWS_WATCH.md` / `DEAD_ENDS_AND_EXPLORATIONS.md` 的追加按契约要求临时清除只读属性并在写完恢复。
