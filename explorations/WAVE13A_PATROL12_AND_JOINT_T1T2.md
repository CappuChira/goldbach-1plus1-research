# Wave 13A — 第 12 轮全网广度巡检（18:00）× 外部激进声明核伪 × `T1+T2` 联合涨落低模边界实测

> Attempt `job_f5bb972e_att_1` · 模型 MiniMax-M78 (max) · 2026-11-30 18:00–20:10（北京时间）
> 契约：`research_hub/contracts/wave13a.md`（rev 2）。**未触碰** `D:\hajimi\buchstab-switching`、`D:\hajimi\goldbach-work`、`D:\hajimi\our-proof-work`；外部仓克隆于 `C:\temp\w13a_*`（只读审计）。
> 本报告同步拷贝于 Attempt `out/`；巡检与四链接快照已追加至 `NEWS_WATCH.md`，核实结论已追加至 `explorations/DEAD_ENDS_AND_EXPLORATIONS.md`。

---

## 0. 摘要（TL;DR）

1. **arXiv 开馆**（11-26 感恩节停摆结束）：`math.NT` 11-30 公告 74 条；`abs:goldbach` 仍停在 `2611.18825`（11-13）。相邻重要动态：**Beurling 猜想被证伪**（`2611.37453`，Pavlenkov）、**Cramér ⇒ ¬Beurling**（`2611.36417`）、**`h = 3·2^k` 端点三元奇异级数对数主项**（`2611.37224`，与我方奇异级数涨落分析直接相邻）。
2. **外部激进声明四仓 L1/L3 审计**：
   - `gfhdhytghd/goldbach-conjecture`（76 包 / 1,660 文件 / 175,112 行 / 9,304 定理，**0 `sorry`/0 `axiom`/0 `native_decide`**）——**不是伪造，但也不是"已机器验证的无条件 1+1"**：旗舰定理在 Lean 里都是带解析前提的有限归约（`Sandwich` = 素数质量的 CRT 桶分布、`ArcGrid.uniform` = 次弧 Fourier 谱上界、`ClassEvidence` = 逐块主/次弧分解），"θ ≥ 2773/5000" 的 Lean 定理 `parameters_exact` 只是 Nat 常数相除的有理恒等式；有限证书**独立重放通过**；解析核心是未评审的 AI 撰写证明（仓内 `THEOREMS.md` 自述未形式化）。`‖T_N^win‖ ≤ 761·𝔖(N)` 是**真实无条件 Lean 定理**（Selberg 上界筛）。
   - `lluiseriksson/frontier-knowledge-hub`（`log N ≥ 4600 → 1400`）：有限引理 1.1 **独立复算确认**（5,129 个素数上最小比值 1.000150 @ p = 19373），但 Lean 稿自述 **Compile Pending**，且 1400 只是 Li–Shen 第 3 节链在同前提下的**重参数化**，不是新的 1+2 结果。
   - `wufangsihan-bit/goldbach-lean-work`：诚实骨架（HEAD 已无 `sorry`，README 滞后）；16 条 Cut 抽查 4/4 上游存在。上游 `LinnikTwelveWeightedLowerGrh.lean` 已 31,402 行 / 0 禁用构造。
   - `kangheng-trulyform/goldbach-ultrashort`：**正面线索**——冻结命题 ⇒ Oppermann 型素数间隙 `≤ (1+o(1))√x`（RH 下也未知）的干净硬度归约。
3. **主目标 `T1+T2` 低模对抗实测**（新脚本 `explorations/scripts/wave13a_joint_lowmode.py`，28/28 自检）：
   - **先修正了一个上游工具 bug**：`tools/hlc_z_conjugacy_lab.py` 的 `sing_series` 把试除后的剩余因子 `m` 当素数处理并施加 `(m−1)/(m−2)`，对 `N = 4·(奇素数连乘)` 膨胀 **3/2**（如 108300、423444），对 `N = 2·3·5·7·11·13·17` 反而**低估 3.3%**。Wave 9B/11C 窗口受影响 ≤ 3.3%（`N = 100000` 处 1.0333），结论方向不变；Wave 13A 对抗族受影响 3–50%。
   - 宽区间基线（599 个对数均匀偶数 `N ∈ [10⁵, 10⁶]`）：`α = 1/2` 时 `m1 = 0.9979, m2 = 0.9651, rms x1 = 0.0112, rms x2 = 0.0270, rms y = 0.0280, corr(x1,x2) = 0.12, min b* = 0.0267, 最小余量 0.1058，0 违例`。
   - **低模分解**（`1_{p|N}`，`p ≤ 31`，10 个素数）：`R²(t2) = 0.83, R²(y) = 0.73, R²(g) = 0.9995, R²(ct) = 0.03, R²(t1) = 0.017`——`g` 与 `T2` 侧是低模的，**Goldbach 侧 `x1` 与单系数 `ct` 不是**。
   - **对抗族**（`[10⁵, 1.1×10⁶]` 中 `ω(N) ≥ 6` 的 297 个 `N` + 素数连乘 `19# = 9699690`）：`g(N)` 从 0.25（2 的幂）塌到 **`g(19#) = 0.01052`**，`b*(N)` 逼近其**理论下确界 `δ + inf ct` 并变负**（`min b* = −0.0115`）；但 `y(N)` 同步塌得更低（`y ∈ [−0.165, −0.023]`），**最小余量 0.0941（在 19# 处），0 违例**。
   - **回答契约问题**：`1024` 个低模特签名中**最坏签名是 `{3,5,7}`**（理论余量 `M_low = 0.1235`），不是全素数连乘（`0.1994`）；**仅靠有限个 `1_{p|N}` 条件确实能把 `b*(N)` 压到理论下界，但同一组条件同时把 `y` 压得更低**。要破坏 `y ≤ b*` 必须让高频残余 `R_{>31}` 超过 `0.1235`——是样本实测残余包络（`sup |R| = 0.0603`）的 **2.0 倍**、对抗族正向残余（`0.0313`）的 **3.9 倍**。即：**必须由未知的大素数对撞机制（Goldbach 侧高频涨落）破坏，有限小素因子条件本身不够**。
   - **单侧 `T2` 对比**：样本上 `sup x2 / min a* = 0.88`（兼容），但把对抗族并入后 `α = 0.5, 0.6` **不可行**（`sup x2 = 0.0363 > min a* = −0.0155`；`0.0674 > 0.0296`），`α = 0.75` 可行（`0.1501 ≤ 0.2254`）。**联合表述是必要的**；这在正确归一化与修正后的奇异级数下、以"多小素因子 `N` 使 `a*(N)` 变负"为机制，重新确立了 Wave 9B `9B-E1` 的结论方向（不是其原始的归一化伪影机制）。
   - **Farkas / 证书基准**（`tools/sieve_exponent_lp.py --model`）：把"联合涨落 vs 单侧 `T2`"编码成两个 1024 行、1 变量的精确有理 LP。联合 LP 最优 `ρ* = 1502936/12171875 = 0.123476`（绑定行 = 签名 `1110000000` = `{3,5,7}`，证书 OK）；单侧 LP 在 `α = 0.5, 0.6` **infeasible + Farkas 见证**，`α = 0.75` 最优 `28397/200000 = 0.141985`。Lean `decide` 证书可发射（213,792 字节），但 1024 行的内核检查在本机 **> 17 分钟未完成**（与 KB「Lean decide 对 >4000 项列表易超时」一致）——如实记录为边界陷阱。

---

## 1. 第 12 轮全网广度巡检（18:00 CST 窗口）

原始落盘：`work/net/`（78 次 HTTP 抓取 + `_fetch_log.txt`）；机器可读摘要：`work/audit/patrol_digest.md`（1,119 行）。抓取脚本 `work/scripts/fetch_patrol12.sh`（curl-only）、解析脚本 `work/scripts/parse_patrol12.py`（纯标准库）。

| 信源 | 端点 | 本轮结果 |
|---|---|---|
| arXiv `math.NT` | `list/math.NT/recent`、`rss.arxiv.org/atom/math.NT`、`export.arxiv.org/api/query`（6 组定向） | **开馆**：`Mon, 30 Nov 2026` 74 条（总 247 条 / 5 天）；RSS 111 条；API 最新 `2611.37951`（11-27 18:59Z）；`abs:goldbach` 最新仍 `2611.18825`（11-13）。**6 组定向检索全部 200**（`goldbach` / `sieve` / `linnik`+`siegel` / `kloosterman` / `carmichael` / `lcm`+`divisor`），无 429 |
| Zenodo | `api/records?q=…&sort=newest` + `created:[2026-11-30 TO 2026-12-01]` | Goldbach 新增 13 条（见 §1.2）；`q=prime` 157 条中约 50 条为 Zixuan He 批量灌水（13:35–14:45）→ 必须保留 `created` + 类型过滤；`size` 上限 25（>25 返回 400） |
| MathOverflow | `api.stackexchange.com/2.3/search/advanced` | `q=goldbach` 最新 **Q518247**（11-27，0 回答，score −5）；**Q501900 仍 0 回答**；`q=sieve` Q518076（11-22）；`q=siegel zero` Q516950（11-17）；`q=linnik` 无新题；11-29 以来 100 条新题无 Goldbach 相关（最近接：Q518319，ζ 积分，11-30 16:16） |
| Tao 博客 / Polymath | `terrytao.wordpress.com/feed/`、tag feeds、`polymath8b.wordpress.com` | 博客最新仍 **11-25《G.R.H. Polymath》**；tag feeds 无新条目；polymath8b 仍被 WordPress 接管 |
| Lean Zulip / Lean 生态 | Zulip API、`search/repositories?q=goldbach language:lean` | **Zulip 仍 401（未取得）**；GitHub 67 仓（`language:lean`）、6 仓（11-29 后新建） |
| 重点仓 | 见 §2–§3 | 四链接快照 + 四外部仓 L1/L3 |

### 1.1 arXiv 11-30 公告中与本项目相邻的条目

| ID | 标题 / 作者 | 与本项目的关系 |
|---|---|---|
| `2611.37453` | *A Counterexample to Beurling's Conjecture*（Volodymyr Pavlenkov） | 删去 2,3,5 并把一列素数换成其平方根，得 `N(x) = x + O((log x)^β)`，`β = log2/log(201/100) < 1`（用 Gafni–Tao 短区间 PNT 例外集估计）⇒ **Beurling 猜想为假**；提出修正版 `o((log x)^{log2/log3})`。**随机模型/广义素数基础层面的重要负面结果** |
| `2611.36417` | *Cramér's Conjecture and Beurling's Conjecture Are Incompatible*（同作者） | 若素数间隙 `O(p_n^θ)`、`θ < 1/2` ⇒ Beurling 猜想为假；反之 Beurling 成立 ⇒ `(p_{n+1}−p_n)/p_n^{1/2−ε}` 无界 |
| `2611.37224` | *Fixed-endpoint triple singular series along a dyadic family*（Bahar Uğurdoğan） | `h = 3·2^k` 端点：`Σ_{1≤a<h} 𝔖({0,a,h}) = 𝔖({0,h})(h − log h) + O_ε((log h)^{8/9+ε})`——**奇异级数涨落的精确对数主项**，正是我方 `T1+T2` 低模分析所依赖的对象族（可作为后续工具：奇异级数平均/涨落的精确控制） |
| `2611.37138` | *Higher Kloosterman sums in finite semi-simple algebras*（Daqing Wan） | 高阶 Kloosterman 和渐近 + 平方根误差；与 B13 硬核的 Kloosterman 分数路线同族 |
| `2611.35240` | *Lattice Trapezoids of Prime Gaps*（R. A. Gonzalez Castillo） | 素数间隙二阶矩的恒等式与格点计数；与 1+1 无直接关系 |

### 1.2 Zenodo（`created ≥ 2026-11-30T05:00Z`）

* **`10.5281/zenodo.24676275`（16:25，Wang Jianzhao）《The (1+1.74602) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight》**——摘要实为：「至少 `1.98805·H_N` 个素数 `p < N` 使 `N − p` 至多两个素因子（按重数）；其中至少 `(3/5000)·H_N` 个满足 `N = p + rq`、`q` 素、`r = 1` 或素数且 `r ≤ q^{0.74602}`」。即 **Chen 型显式常数 + 弱尺寸限制**；`r ≤ q^{0.74602}` 等价 `r ≤ N^{0.427}`，**远弱于 Chen 自身的 `q₁ ≤ N^{0.2695}`**（更弱于后续改进）。**标题的 "1+1.74602" 不是通常意义的 `1+a` 纪录**，登记为"标题夸大、待核验"。
* **`10.5281/zenodo.24677873`（17:54，Maliki）《The parity barrier on the eight-level wheel…》**——在 mod 30 八级轮上重述 Selberg 奇偶例子：权重 `1 ± λ` 的波数据在 `d ≤ 10⁴`、10⁷ 窗口、`10⁹–10¹³` 高度上差异为纯噪声（RMS 0.99–1.03σ），Goldbach 对 `(n, 2s−n)` 与孪生对 `(n, n+2)` 同样如此。**独立的奇偶墙确认**（自出版，无定理）。
* `24679633`（17:56，Chur Chin《Multiplicative Stability of the Goldbach Confinement Operator》，Wave 11A 登记的 `24671262` 的新版本，仍属思辨）；`24676993`/`24676952`/`24676904`（16:18–16:19，KenRui Lin 三连）；`24674735`（15:54，Muzzini）；`24678417`（17:08，Rathod）；`24667804`（10:06，Lluis Eriksson）；`24667774`（10:07，Luo Zhengwang Lean 1+2 under GRH）；`24665102`（08:35，Allouch，Akeno 常数）。

### 1.3 GitHub 生态（13:00–18:00 CST）

新建：`nondev10/goldbach-bot`（18:05，「verified to 10^11 + 直接测量圆法劣弧」）、`eollz/goldbach-task-3044`（16:41）、`woshishabi-dashabi/polynomial-eighth-moment-research`（16:43）、`tokg-venv/goldbach-liu-structural`（17:57，Li–Liu 残差算子结构结果）、`alingse/goldbach-subproblems`（18:02）、`UyNewNas/goldbach-formalization`（17:14）、`NOELOO6/lean-conjecture-proofs`（18:03）。`goldbach-frontier` 仍 `c4d6a49c`（09:21）。`gfhdhytghd/goldbach-conjecture` 17:52 仍在推（Wave 21）。

---

## 2. 四链接 18:00 快照

1. **`CGandGameEngineLearner/goldbach-proofs`**：17:20 后 1 笔新合并 `3580c405`（17:51:05，《Add the Ramanujan expansion of the major arcs》）；新开放 PR `#6859`（18:02，近平方素数任务拆分 #4）、`#6858`（17:50，`Prove L-goldbach-cut-5970c127…`）、`#6854`（17:45，Three one-line theta task proofs）、**`#6855`（17:45，《Fix local rejection of GRH imports accepted by the verifier》——直接回应 Wave 12B 的 `#6841` 信任边界）**、`#6857`（17:49，psi interval difference bridge）、`#6852`（17:42，Mertens 中段上界反例 + ψ 下侧误差界）、`#6850`（17:37，von Mangoldt→ψ 桥）、`#6853`（17:43，孪生素数任务拆分 #4）；`#6718` 18:04:59 合入。**`#6841` 仍 open、17:09 后无更新；`#6795`（RFC1 第四批：1+14 / 1+58 / 1+229）仍 open、13:54 后无更新。**
2. **`Visio-Vanitas/buchstab-switching`**：`main` 仍 `fd72934e`（17:19:13）。`feat/twin-chen` 推进到 **`00035558`（17:51:28）**：`41e9cda4`（17:35，GRH 下孪生 Chen `log x ≥ 4600` 的 Lean 证明，改编自 Our-Proof 第 3 节）、`7d21b145`（17:29，GRH 射线证书）、`b40d3cb7`/`8834af51`（17:46–17:49，float-interval 射线证书 + `paper/twin` 草稿）、`00035558`（**"state results under GRH; unconditional entry point not reproduced"**）。**新 PR `#23`**（17:54:08，open）：`k2: strengthen the 1+2 statement to 1 < m`（`fix/k2-statement-m-gt-1@eda75c55`）。`#17`、`#18`、`#21`、`#22` 仍 open、无更新。
3. **`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`**：无变化（`main@d5de7d82`，连续第九轮）。
4. **`https://our-proof.com/goldbach`**：无内容变化——HTTP 200，71,071 字节（17:20 快照 75,641 字节，差异仅来自内联脚本/样式）；剥离 script/style 后与 Wave 11A 14:00 快照 **121 行逐行相同（0 diff）**；评估时间/进度仍 `2026年11月24日 22:51` / `35%`。

---

## 3. 外部激进声明四仓 L1 / L3 审计

口径：**L1** = 静态源码扫描（剥离注释/字符串后检索 `sorry`/`admit`/`axiom`/`native_decide`/`opaque`/`unsafe`/`extern`/`implemented_by`/`ofReduceBool`/`trustCompiler` 等）+ 旗舰定理陈述逐字阅读；**L3** = 独立复算（自带脚本重放证书 / 独立数值复算 / 上游存在性核对）。**未做 L2 独立构建**（gfhdhytghd 全仓 76 包构建成本过高），如实标注。

### 3.1 `gfhdhytghd/goldbach-conjecture`（HEAD `15251e1f`，17:52）

**规模**：76 个 Lean 包、1,660 个 `.lean`、175,112 行、9,304 条 `theorem`、18,829 条 `def`、495 个 `structure`；README 114,521 字节；`tracks/` 105 个 Python 脚本。组织者自述：Coordinator *Gemini 4 Carbon*，Research Team *gpt-6.2-astra*。

**L1（静态）**：`sorry` 0、`admit` 0、`axiom` 0、`native_decide` 0、`opaque` 0、`unsafe` 0、`extern` 0、`implemented_by` 0、`ofReduceBool` 0、`trustCompiler` 0；`partial` 8 处（全部是 `VerifyAxioms.lean` 的目录遍历辅助）；`elab` 1 处（VerifyAxioms 命令）；`decide +kernel` 广泛使用（内核检查，非 `native_decide`）。每个包都有 `VerifyAxioms.lean`，用 `collectAxioms` 遍历包内全部常量并只允许 `[propext, Classical.choice, Quot.sound]`。**内核卫生干净**。

**L1（逻辑）——旗舰结论的真实形式**：

| README 表述 | Lean 中的真实陈述 | 判断 |
|---|---|---|
| 「无条件中心化 `1+1`，`θ ≥ 2773/5000`」（Track AH3） | `Grid.parameters_exact : (window:Rat)/scale = 2773/5000 ∧ (z:Rat)/scale = 131/1200 ∧ … ∧ (21/40:Rat) < 2773/5000 ∧ …`（`by decide +kernel`）——**只是作者选定的 Nat 常数相除 + 有理数比较** | **恒等式，非数学命题** |
| 同上（端到端） | `AJ3.centered_goldbach` / `PhysicalTransfer.centered_from_certificate` / `centered_power_windows`：前提含 `sand : Sandwich ps t rows (primesLeft u h) a norm delta C`（素数质量在 CRT 桶上的下/上界 = **Bombieri–Vinogradov 型分布输入**）、`g : ArcGrid …`（其中 `uniform : ∀ r∈freq, spectrum ys e (c r) (s r) ≤ B²` = **次弧 Fourier 谱上界**）、`pairCap`、`minor`；结论是"除两个坏集外每个 `n` 有 `Prime p ∧ Prime q ∧ n = p+q ∧ centered`"。docstring 自述"**The measured analytic family for the physical minorant is an explicit hypothesis**" | **带解析前提的有限归约**（前提未被任何定理实例化） |
| 「无条件有效 `E(Z) ≤ C·Z^{21/26}`」（Track AI3） | `Transfer.effective_21_26_goldbach`：前提 `blocks : ∀ k, start ≤ k → ClassEvidence R (block (2^k))`（逐二进块的点态解析数据 `ArcData`：主/次弧分解、高度、能量预算）+ `discard`/`normal`/`attenuated` 能量不等式；结论 `(E Z)^26 ≤ (…)·Z^21` | **带解析前提的归约** |
| 「无条件 `‖T_N^win‖_op ≤ ‖T_N^win‖_HS ≤ 761·𝔖(N)`」 | `Window.Sieve.natural_scale` / `all_even_natural`：**无解析前提**，由 `goldbach_harmonic_sieve`（Selberg 上界筛对 Goldbach 对数目的平凡上界 `siftCount ≤ N·c/h + D⁴`）推出 `normEnvelope N D R even ≤ 761` | **真实无条件定理**（意义取决于 Li–Liu 谱路线的后续——该路线已被用户判定走不通） |

**L3（独立复算）**：
* `tracks/wave14_1plus1_unconditional_sub56_centered/unconditional_sub56_lab.py --verify`：**通过**——独立重放存储树，输出 `exponent = 2773/5000`、`root_charge = 999050651742`（/10¹² < 1）、`model_coefficient = 474674129/10¹²`、计数 `f 11593 / e 5173 / o 197 / s 18780 / b 70 / five_boxes 497 / six_boxes 368`；本机 23.2 s（文档自述 7.2 s）。
* `tracks/wave15_1plus1_effective_sub56/effective_sub56_lab.py --verify`：**通过**（"7 rectangle cases, 8 Bernstein strips, 4 annuli and the global and local conductor schedules"，0.19 s）——即 21/26 的"证书"只是指数算术表。
* 文档中的证据文件 SHA-256 `4377e46b…` **不是** `results.json` 的原始字节摘要（原始为 `96eb3cd4…`），而是 `json.dumps(obj, separators=(',',':')) + '\n'` 的规范序列化摘要——文档措辞含糊，非数学问题。
* **未做 L2**（`lake build` 76 包）——报告不声称构建通过。

**结论**：`gfhdhytghd/goldbach-conjecture` **不是幻觉/伪造**（内核卫生干净、有限证书可重放、docstring 诚实），但 README 顶部"无条件推进结果"表格**把带解析前提的归约呈现为无条件定理**；其真正无条件的内容只有 Selberg 筛给出的 `761·𝔖(N)` 算子范数界。`2773/5000` 中心化 `1+1`（几乎所有偶数）与有效 `E(Z) ≤ C·Z^{21/26}` 是**未评审的 AI 撰写解析证明**（`THEOREMS.md` 明言"invokes published estimates … The package does not contain a Lean formalization of the published analytic estimates or a closed unconditional asymptotic Goldbach declaration"）。若其解析链成立，前者将优于 Coppola–Laporta 的 `5/8`（但后者是对二进区间整体而非逐短区间），后者将是首个**有效**的无条件例外集幂节省（已知 `X^{0.72}` 是无效的）。**定级：隐藏前提（Lean 侧显式、README 侧夸大）+ 拼贴（大量已发表估计的拼接）+ 未验证**；建议由人类数论学家审 `THEOREMS.md` §1–§7，**在审前不得作为事实引用**。

### 3.2 `lluiseriksson/frontier-knowledge-hub`（HEAD `df093e89`，17:08）

**声明**（Contribution #11，12:53）：用与 Li–Shen 完全相同的前提把 Our-Proof 1+2 的解析半线阈值从 `log N ≥ 4600` 压到 `1400`（消除 `[106, 4600]` 的 71.2%），并把 `log N ≥ 4600` 处的显式密度常数从 `0.0059` 提到 `0.4219`（71×）。

**L1**：Contribution 目录含 `NOTE.md`（14.6 KB）、`src/verify_global_chen_sharpenings.py`（643 行，纯 `fractions`）、`lean/GlobalChenSharpenings.lean`（144 行）、`certs/…json`。Lean 稿自述"**Staged zero-dependency Lean 4.36.0 draft (pending … compilation)**"；其内容是 (i) 1-项 Poisson 障碍 `15c² ≥ 4` 的 Nat 证明、(ii) 2-项 Poisson 核 SOS 的整数系数恒等式（`by decide`）、(iii) 5 条有理不等式检查（`997·7000 > 479·14000 + 36·997` 等）。**没有 1+2 或 `C(N)` 的陈述**。

**L3（独立复算，自写脚本 `work/scripts/w13a_indep_rosser.py`，50 位 Decimal）**：
* `C_∞ = ∏_{q>2}(1 − 1/(q−1)²)` 乘到 5×10⁵ = `0.66016190969`（区间 `[C(1−2/N), C]` 含已知值 `0.66016181585`）；`U₁ = 2e^{−γ}C_∞ ∈ [0.74130536, 0.74130833]`；
* `R(p) = U₁/(log p · ∏_{3≤q<p}(1 − g(q)))` 在 `{7} ∪ [13, 50000]` 的 **5,129** 个素数上**最小值 1.000150（p = 19373）> 1**（其声明的界 1.000088 更保守）；低于 0.9970 的只有 p = 3, 5, 11；`{5, 11}` 合计亏损 **0.1405 < 0.15**。**引理 1.1 的有限部分独立确认**；
* 其自带验证器 0.8 s 复现，证书 SHA-256 不变；
* 尾部（`p > 50000`）依赖 Li–Shen 的 `O(p^{−1/4})` 凸性估计 (3.2)：`(0.44·50000^{−1/4} + 0.36·50000^{−1/2})/log 50000 + 1/49998 + 10⁻¹⁰ = 0.00274 < 0.00292 < 0.0030`，`e^{−0.0030} = 0.9970045 ≥ 0.9970`——算术自洽。

**结论**：`4600 → 1400` 是 **Li–Shen 第 3 节链在同前提（Dirichlet GRH + 其引用的素数计数界）下的重参数化**，只把计算机辅助区间从 `[43, 4600]` 缩到 `[43, 1400]`（仍需该区间的逐区间证书），**不是新的 1+2 结果，也不触及 Our-Proof 的 GRH 前提**。Lean 稿未编译。定级：**正面但有限**（Rosser 标签的零亏损有限验证是干净的、可复算的）。

### 3.3 `wufangsihan-bit/goldbach-lean-work`（HEAD `8ddab53d`，13:46）

**L1**：6 个 `.lean`、1,447 行；`dev/LinnikTwelveWeightedLowerDev.lean`（1,391 行）**HEAD 已无 `sorry`**（README 仍写"目标定理处保留一个 sorry"，文档滞后）；终点是条件归约 `LinnikTwelveWeightedLowerGrh_of_density`（前提：存在 `d ∈ [7,10]` 与中间带素数对族使 `((4¹²+1)(3/2)^d N log²N) < csieve d 0 · ((1/3)/Lefn N)¹² · (1/16) Σ log p log q`）。README 自述"**不能替代主弧计算本身**"。

**L3**：16 条已接受 Cut 抽查 4 条在 `goldbach-proofs` 上游 `lean/Conjectures/Cuts/` 均 200 存在；README 排除的 `Cut81d07671dcc1ba2e63b96f0d` 确为 404；上游 `lean/Conjectures/Goldbach/LinnikTwelveWeightedLowerGrh.lean` 现为 **31,402 行 / 2,083,161 字节、0 禁用构造**（由 `Cuts.Task*` 装配），`LinnikSixUnconditional.lean` 510 字节（`obtain` 自 `Task20c84ec…`）。**定级：诚实骨架，无夸大**。

### 3.4 `kangheng-trulyform/goldbach-ultrashort`（HEAD `4e1da59e`，12:34）

**L1/L3**：1,386 行 Lean、0 `sorry`/`axiom`/`native_decide`；`tools/verify.log` 记录三条主定理 `exit=0` 且仅 `[propext, Classical.choice, Quot.sound]`（273/248/143 s）。README 明确"**None of this proves the original target**"。

**正面线索**：冻结命题 `L-goldbach-dyn-ultrashort-restricted-hit`（每个 `[y, y+⌊y^{26/1075}⌋] ⊆ [X,2X]` 含 `p+q`，`p ∈ [√X, 2√X]`）⇒ **Oppermann 型素数间隙 `≤ (1+o(1))√x`**（RH 下也未知）——干净的**硬度归约**，可直接作为 1+1 方向"不可达性"的参照；并给出 `β > 0.52` 时由 R. Li 两条已发表定理推出、`β ∈ (1/2, 0.52)` 时推出 `x^{0.52}` 素数间隙（超出现有无条件纪录）的**分界线**。

---

## 4. 主目标：`T1+T2` 联合涨落的低模主导分解与对抗性边界

### 4.1 口径

沿用 Wave 4A 定理 4A.1 / Wave 9B 实验台 / Wave 11C 的逐 `N` 归一化：

```
Z(N;K) = T1(N) + T2(N;K) − C(N)·T_N(K),   T1 < 0,   G(N) = S(N)(1 − A(N))·N
t1 = |T1|/(S·N),  t2 = T2/(S·N),  ct = C·T_N(K)/(S·N),  g = G/(S·N) = 1 − A(N)
x1 = t1 − m1,  x2 = t2 − m2（样本均值）,  y = x2 − x1,  b*(N) = g(N) + (m1 − m2) + ct(N)
单侧目标 Z ≤ G  ⟺  y(N) ≤ b*(N)  ⟺  x2(N) ≤ a*(N) = b*(N) + x1(N)
```

其中 `A(N) = ∏_{p 奇, p∤N}(1 − 1/(p(p−1))) ≤ 2·Artin = 0.7479116…`，故

```
g(N) = 1 − C_A · ∏_{p|N, p>2}(1 − 1/(p(p−1)))⁻¹,   C_A = 2·Artin
```

**`g` 是 `N` 的小素因子的精确函数**，且沿素数连乘 `N = ∏_{p≤P₀} p` 有 `g → 0`（`g(19#) = 0.01052`，`g(31#) = 0.00649`）；`ct(N) = C(N)·T_N(K)/(S·N)` 是真正的加性卷积涨落（`C(N) = Σ_{m<N} Λ(N−m)μ(m)`）。

### 4.2 先修正一个上游工具 bug（`sing_series`）

`tools/hlc_z_conjugacy_lab.py` 的 `sing_series` 试除循环**不剥离因子 2**，并对剩余因子 `m` 无条件施加 `(m−1)/(m−2)`——当 `m` 是合数或 2 的幂时产生伪因子：

| `N` | 旧 `S(N)` | 正确 `S(N)` | 比值 |
|---|---|---|---|
| `108300 = 2²·3·5·19²` | 5.59229 | 3.72819 | **1.50000**（伪因子 `(4−1)/(4−2)`） |
| `423444 = 2²·3·7·71²` | 4.82233 | 3.21489 | **1.50000** |
| `100000 = 2⁵·5⁵` | 1.81922 | 1.76053 | 1.03333 |
| `510510 = 2·3·5·7·11·13·17` | 5.28160 | 5.46299 | 0.96680（漏掉 17 的因子） |
| `1021020`、`9699690` | — | — | 0.95170、0.97068 |

影响范围（实测）：Wave 11C 窗口 `[10⁵, 10⁵+800)` 400 个偶数中 292 个偏差 > 10⁻⁴，**最大比值 1.0333（`N = 100000`）**；`[10⁵, 10⁶)` 全区间最大比值 1.5。已修复（`while m % 2 == 0: m //= 2` + `if m > 1`），并用暴力分解在 14 个测试 `N` 上逐位核对。**Wave 11C 修正后重跑**（`work/audit/w11c_fixed.out`）：`α = 1/2` 时 `m1 = 0.9965, m2 = 0.9491, rms x1 = 0.0152, rms x2 = 0.0344, rms y = 0.0376, corr = +0.003, sup y = 0.0910, min b* = 0.0537, slack = 0.1438, sup x2/min b* = 0.827`（原报告 `0.9996 / 0.9519 / 0.0171 / 0.0325 / 0.0379 / −0.081 / 0.0913 / 0.0552 / 0.1439 / 0.754`）——**结论方向全部不变**（`min b* > 0`、`var ratio ≈ 1`、`|corr| < 0.2`、`R²(u2; p≤31) = 0.951`、`corr(Z_{≤7}, Z) = 0.797`）。

### 4.3 [A1] 宽区间基线（599 个对数均匀偶数 `N ∈ [10⁵, 10⁶]`）

| α | K~ | m1 | m2 | rms x1 | rms x2 | rms y | corr | var ratio | corr（去 log N 趋势） | sup y | sup x2 | min b* | 最小余量 | 违例 | min g | min ct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 562 | 0.9979 | 0.9651 | 0.0112 | 0.0270 | 0.0280 | 0.121 | 0.915 | 0.091 | 0.0634 | 0.0363 | 0.0267 | 0.1058 | 0 | 0.0321 | −0.0383 |
| 0.60 | 1995 | 0.9979 | 0.9166 | 0.0112 | 0.0507 | 0.0510 | 0.086 | 0.964 | 0.054 | 0.0929 | 0.0674 | 0.0741 | 0.1722 | 0 | 0.0321 | −0.0394 |
| 0.75 | 13341 | 0.9979 | 0.7185 | 0.0112 | 0.0984 | 0.0982 | 0.078 | 0.982 | 0.046 | 0.1631 | 0.1501 | 0.2716 | 0.3704 | 0 | 0.0321 | −0.0401 |

* 与 Wave 11C 短窗口（`[10⁵, 10⁵+800)`）相比：宽区间里 `x1` 与 `x2` 的相关从 ≈ 0 升到 0.12（去趋势后 0.09），`var ratio` 从 ≈ 1.0 降到 0.92——**宽区间上的部分抵消主要来自跨数量级的慢漂移**（`m2` 从 0.9527 升到 0.9769），不是局部相消。
* 逐半数量级（α = 0.5）：`[10⁵, 2·10⁵)` 最小余量 0.1344，`[2·10⁵, 4·10⁵)` 0.1178，`[4·10⁵, 7·10⁵)` 0.1113，`[7·10⁵, 10⁶)` 0.1058——**余量随 `N` 缓慢下降**（`g` 与 `ct` 的相对涨落随 `N` 增大）。

### 4.4 [A2] 低模分解（`1_{p|N}`，`p ≤ 31`）

| α | R²(t1) | R²(t2) | R²(y) | R²(ct) | R²(g) | R²(M) | rms R(y) | rms R(M) | rms R(t1) |
|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 0.0167 | 0.8267 | 0.7348 | 0.0317 | 0.9995 | 0.9545 | 0.01441 | 0.01187 | 0.01112 |
| 0.60 | 0.0167 | 0.8723 | 0.8411 | 0.0328 | 0.9995 | 0.8108 | 0.02032 | 0.01846 | 0.01112 |
| 0.75 | 0.0167 | 0.9099 | 0.9018 | 0.0333 | 0.9995 | 0.6003 | 0.03078 | 0.03034 | 0.01112 |

* `g` 按构造是低模的（`R² = 0.9995`；残差只来自 `p > 31` 的欧拉因子）。
* `T2` 侧（`t2`）**强低模**（`R² = 0.83–0.91`）——`T2` 携带 `m` 的 `N`-光滑部分 `μ(u)` 与归一化 `S(N)N`。
* **Goldbach 侧 `t1` 完全不是低模**（`R² = 0.017`，残差 rms 0.0111 ≈ rms x1 0.0112）；**单系数 `ct` 也不是**（`R² = 0.03`）。因此 `y` 的低模解释度（0.73–0.90）全部来自 `T2` 侧与 `g`。
* 系数（α = 0.5，`δ = m1 − m2 = 0.0328`）：`y` 的截距 0.02743，各素数系数全为负（`p=3: −0.0409, 5: −0.0253, 7: −0.0216, 11: −0.0183, 13: −0.0194, 17: −0.0140, 19: −0.0101, 23: −0.0129, 29: −0.0143, 31: −0.0150`）；`ct` 的截距 0.00059，系数在 `10⁻³` 量级。

### 4.5 [A3] 对抗族（`ω(N) ≥ 6`）

组成：`[10⁵, 1.1×10⁶]` 中全部 `ω ≥ 7`（11 个）、每 3 个取 1 个 `ω = 6` 且奇部 31-光滑（226 个）、60 个均匀抽取的 `ω = 6` 且含 > 31 素因子（对照"大素因子"），外加 **`19# = 9699690`**（独立引擎 `nmax = 9,699,700`）。以样本均值 `m1, m2` 为中心。

| α | n | min g | min ct | min b* | y 范围 | x1 范围 | 最小余量 | 违例 | min M_low | max \|R\| |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 298 | 0.01052 | −0.06133 | **−0.01148** | [−0.1648, −0.0225] | [−0.0165, 0.0138] | **0.09406** | 0 | 0.12347 | 0.0698 |
| 0.60 | 298 | 0.01052 | −0.06475 | 0.03364 | [−0.2484, −0.0479] | [−0.0165, 0.0138] | 0.19608 | 0 | 0.23012 | 0.1284 |
| 0.75 | 298 | 0.01052 | −0.06704 | 0.22944 | [−0.3352, −0.0909] | [−0.0165, 0.0138] | 0.48582 | 0 | 0.54884 | 0.2398 |

* **`19#`（α = 0.5）**：`g = 0.01052, ct = −0.00962, b* = 0.03370, x1 = +0.0027, x2 = −0.0577, y = −0.0604, 余量 = 0.09406`；低模预测 `M_low = 0.16381`，**残差 `R = −0.0698`**（加性低模模型**高估**全素数连乘处的余量——交互项饱和，`y` 的实际下降比加性外推小）。
* `b*(N)` 沿对抗族**塌到理论下确界 `δ + inf ct` 以下**（`min b* = −0.0115 < 0`）；但 `y` 同步塌得更低：`x2` 在整族上为负（`t2` 随小素因子个数下降），`x1 ≈ 0`。**联合不等式在全部 298 个对抗 `N` 上以 ≥ 0.094 的余量成立**。

### 4.6 [A4]–[A6] 低模最坏签名、残余预算、单侧对比

* **[A4] 全部 `2¹⁰ = 1024` 个签名**：`M_low(c) = g(c) + δ + ct_low(c) − y_low(c)` 的最小值在 `α = 0.5` 为 **`0.12347`，取到签名为 `{3,5,7}`**（`α = 0.6`：`{3}`，`0.21122`；`α = 0.75`：空签名，`0.42900`）；全素数连乘签名 `M_low(all) = 0.19938 / 0.39037 / 0.81763`；`min g(c) = 0.00627`（十个素数全开）。
* **[A5] 残余预算**：破坏 `y ≤ b*` 需要 `R_{>31} > min M_low = 0.1235`（α = 0.5）；样本实测 `sup |R| = 0.0603`（`q99 = 0.0293`，`rms = 0.0120`），对抗族 `sup R = +0.0313`。**需要量是实测包络的 2.0 倍**；在 `19#` 处需 `R > +0.094`，是实测最大 \|R\| 的 1.35 倍且方向相反（实测 `R = −0.070`）。
* **[A6] 单侧 `T2` 常数定理**（`x2 ≤ c`，`c ≤ a*(N) = b*(N) + x1(N)` ∀N）：

| α | sup x2（样本） | min a*（样本） | sup x2（对抗） | min a*（对抗） | 合并判定 |
|---|---|---|---|---|---|
| 0.50 | 0.0363 | 0.0415 | −0.0275 | **−0.0155** | **不可行**（0.0363 > −0.0155） |
| 0.60 | 0.0674 | 0.0894 | −0.0529 | **0.0296** | **不可行**（0.0674 > 0.0296） |
| 0.75 | 0.1501 | 0.2872 | −0.0959 | 0.2254 | 可行 |

### 4.7 [A7] 精确有理 LP 基准（`tools/sieve_exponent_lp.py --model`）

把"联合涨落 vs 单侧 `T2`"编码成两个 1024 行、1 变量的 LP（系数与 `g(c)` 有理化到 10⁻⁶ / `C_A = 747911/1000000`）：

* **联合 LP**：`max ρ` s.t. `ρ ≤ g(c) + δ + ct_low(c) − y_low(c)` ∀ 签名 `c`。
  `α = 0.5`：`status=optimal, optimum = 1502936/12171875 = 0.123476`，绑定行 `sig:cell-1110000000`（`{3,5,7}`），`certificate: OK`；
  `α = 0.6`：`528057/2500000 = 0.211223`；`α = 0.75`：`429007/1000000 = 0.429007`。
* **单侧 LP**：`max ρ₁` s.t. `ρ₁ ≤ g_min + δ + ct_min − x2_low(c)` ∀ 签名。
  `α = 0.5`、`0.6`：**`status=infeasible` + Farkas 见证**（`y ≥ 0, Aᵀy ≤ 0, b·y > 0`，列出全部 1024 个单元的乘子 −1）；`α = 0.75`：`28397/200000 = 0.141985`。
* **边界陷阱**：联合 LP 的零 Mathlib Lean `decide` 证书可发射（`lp/wave11b_model.lean`，213,792 字节），但 1024 行的内核检查在本机 **> 17 分钟未完成**（手动终止）；与 KB「Lean decide 对 >4000 项列表易超时」一致。**可行的替代**：把签名族缩到 `ω ≤ 3`（176 行，含最坏签名 `{3,5,7}`）或 `ω ≥ 5` 的 638 行，再做内核检查。

### 4.8 结论（对契约 §2.1 的直接回答）

1. **有限个小素因子的单点条件 `1_{p|N}`（`p ≤ 31`）确实能把 `b*(N)` 逼近到其理论下界**：`g(N)` 是小素因子的精确欧拉函数，沿素数连乘 `g → 0`，对抗族上 `min b* = −0.0115 < 0`（`α = 0.5`）。
2. **但同一组条件不能破坏联合不等式**：最坏低模签名是 `{3,5,7}`（不是素数连乘），理论余量 `0.1235`；实测对抗族最小余量 `0.0941`（`19#`），全样本 0 违例。原因是 `T2` 的低模部分随小素因子个数**下降**（`x2 < 0`），而 `x1 ≈ 0`。
3. **要破坏 `y ≤ b*` 必须由未知的大素数对撞机制（`R_{>31}`，即 Goldbach 侧 `x1` 与 `ct` 的高频涨落）产生超过 `0.1235` 的正残余**——是实测残余包络的 2 倍以上。这与 Wave 11C 的结论一致（"the hard part of the joint variable is exactly the Goldbach sum"），并把"硬核"精确定位为：**`x1`（`R² = 0.017`）与 `ct`（`R² = 0.03`）的低模不可解释性**。
4. **单侧 `T2` 常数定理在 `α ≤ 0.6` 被合并数据（样本 ∪ 对抗族）证否**（`sup x2 > min a*`），`α = 0.75` 仍兼容。**联合表述是必要的**——这在修正后的奇异级数与正确归一化下，以"多小素因子 `N` 使 `a*(N)` 变负"为机制重新成立（不是 Wave 9B 原始的归一化伪影机制）。
5. **方法论**：奇异级数 `S(N)` 的任何"按剩余因子补 `(m−1)/(m−2)`"的实现都必须在 2 的幂与合数剩余上验证（本轮实测到 3/2 的偏差）；`b*(N)` 的"理论下界"只能在对抗族上测，不能在随机窗口上测。

---

## 5. 实际运行的脚本、自检与 L1/L3 口径

| 脚本 | 用途 | 状态 |
|---|---|---|
| `work/scripts/fetch_patrol12.sh` | 第 12 轮巡检抓取（curl-only，78 次） | 全部落盘 `work/net/` |
| `work/scripts/parse_patrol12.py` | 巡检摘要（纯标准库） | `work/audit/patrol_digest.md` |
| `work/scripts/scan_lean.py` | Lean 仓静态扫描（剥离注释/字符串） | gfhdhytghd `audit/gfhd_scan.txt`；另三仓 |
| `work/scripts/w13a_indep_rosser.py` | frontier-knowledge-hub 引理 1.1 独立复算（50 位 Decimal） | `audit/w13a_indep_rosser.out` |
| `explorations/scripts/wave13a_joint_lowmode.py`（新，v1.0.0） | `T1+T2` 低模分解 + 对抗边界 + LP 基准 | **自检 28/28 OK**；完整报告 `work/audit/w13a_full.out`（378.9 s）、JSON、SVG |
| `tools/sieve_exponent_lp.py --model`（已有工具） | 1024 行精确有理 LP + Farkas/对偶证书 + Lean 发射 | 6 个模型全部求解（`work/audit/lp/`） |
| `explorations/scripts/wave11c_joint_fluctuation.py`（已有） | 修正 `sing_series` 后重跑 Wave 11C | `work/audit/w11c_fixed.out` |
| `work/scripts/make_preview_w13a.py` | 预览图（PIL） | `out/previews/wave13a_joint_lowmode.png` |

**L1/L3 口径**：L1 = 静态源码扫描 + 旗舰定理陈述逐字阅读；L3 = 独立复算（自带脚本重放证书 / 独立数值复算 / 上游存在性核对 / LP 精确有理证书）。**L2（独立构建）本轮未做**：gfhdhytghd 全仓 76 包、Visio 与 goldbach-proofs 大仓构建成本超出本轮窗口；kangheng 仓有作者自带的 `verify.log`（exit 0）。

---

## 6. 交付物

1. 本报告：`research_hub/explorations/WAVE13A_PATROL12_AND_JOINT_T1T2.md`（副本 `out/`）。
2. `research_hub/NEWS_WATCH.md` 追加：第 12 轮全网巡检 + 四链接 18:00 快照（保持 `+R`）。
3. `research_hub/explorations/DEAD_ENDS_AND_EXPLORATIONS.md` 追加新节（保持 `+R`）。
4. 工具修复：`research_hub/tools/hlc_z_conjugacy_lab.py::sing_series`（bug 修复 + 注释）；新脚本 `research_hub/explorations/scripts/wave13a_joint_lowmode.py`。
5. 原始数据：`work/net/`、`work/audit/`（含 `w13a_full.out/json/svg`、`w11c_fixed.out`、`lp/`、`patrol_digest.md`）。
