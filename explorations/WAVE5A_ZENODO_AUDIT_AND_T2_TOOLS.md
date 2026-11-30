# Wave 5A：2026-11-29 Zenodo 两批预印本深度审计 × T_2 / ZT-1 / ZT-3 原型攻关

> **Attempt**：`job_m78_wave5a_zenodo_audit_and_t2_tools_att_1`（claudecode / MiniMax-M78 max）· **contract_rev** 1 · 2026-11-30
> **配套**：`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md`（T_2 靶心、ZT-1/2/3 构想、M1′ 对抗模型）· `TRACK_A_PARITY_BARRIER.md`（`a* = 1.742262` 预算模型）·
> `DEAD_ENDS_AND_EXPLORATIONS.md` §13（本轮新增死路与伪证明特征；与并发的 Wave 5B §12 编号已错开）·
> `scripts/wave5a_{zhu_budget,t2_partition,zt3_efrt,zt1_stickelberger}.py` + `experiments/wave5a_*.out`（纯标准库，可复算）
> **证据强度分级**：🟢 同行评审/可复算 · 🟡 预印本/可复算 · 🟠 AI 生成或自出版、未评审 · 🔴 已撤回/自述有漏洞 · ⚫ 本轮原型可复算
> **执行分工**：Zenodo 24653682（Wenqi Zhu）由主 Agent 全文审计 + 独立复算；Zenodo 24658313/24658309/24658308（Yi Yu 三连发）由两个子代理做源码/正文级审计（结论均标注来源，主 Agent 复核关键项）；T_2 分割与 ZT-1/ZT-3 原型由 fork 承担。
> **只读红线**：全程未修改任何受保护本地仓库；下载物一律放入本 Attempt 的 `work/zenodo/<record>/` 独立目录，脚本置于别处并以 `python -I` 运行。

---

## 0. TL;DR（十二行）

1. **Zenodo 24653682（Wenqi Zhu，Oxford）声称无条件 1+1.73307428661835795213**（Li–Liu 的 Proposition (1+a)，`r ≤ q^{0.73307…}`，阈值无效）。
   它**不是** Track A 意义上的"固定预算重整"——它把**上界筛价格 `k` 从 8（常数水平 1/2）压到 6.7578**（等效模数水平 `T_eff = 4/k` 从 0.5 提到 0.5919），
   同时把无限制陈氏系数 `d` 从 0.9925 提到 2.0984；`a* = 1 + exp(−d/k)`。
2. **突破依据已精确定位并被我方独立核对到文献原文**：新输入是**短 Hecke 矩**（定理 1.1）
   `H_z(A;c,K) ≪ P·A^{7/64}(K²+√A/z)^{1/2}(K²+P²/z)^{1/2}`，它是 **Pascadi（Forum Math. Pi 14 (2026) e8 = arXiv:2404.04239）Lemma G + Deshouillers–Iwaniec Lemma H + Kim–Sarnak 点界** 经 Cauchy–Schwarz 的直接推论；
   配合 **Fricke 对合 `W_z T_A W_z^{-1} = T_A`（`(A,z)=1`）把 Hecke 特征值搬到 Poisson 侧**，使 Chan's (96) 的**两个符号**都能用，从而把"移动留数 `a_0 = N`"的代价从 `|a_0|^{7/32}` 降到 `|a_0|^{7/64}`（附 `|a_0|^{23/64}/S` 项）。
   我方逐字比对了 Lemma G / Lemma H 的原文陈述（§2.3），指数算术吻合。
3. **数值证书**：两个纯标准库检查器（印刷算例、印刷端点 + 两个负向对照）**全部通过**；用 `numpy 2.3.5 + python-flint 0.9.0` 的独立 venv 跑 12 组证书，
   **11 组 PASS**（含最重的 `matched --rebuild --controls` 218.7 s 与 `whole-tree-controls` 1063.3 s，以及全部负向对照被正确拒绝）；唯一未跑成的 `feedback-tables` 组仅因本机 MinGW 缺 `libubsan` 在**链接**阶段失败（§2.4、§2.4.1）。
   我方另用精确有理数独立复算了端点恒等式：`10^{20}m(b_+) = 5.829163637`、`10^{20}m(b_+−10^{−20}) = −3.389294304`，与论文印刷值一致。
4. **Lean 部分（部分形式化）**：`lake build Checked` 在我方独立环境（Lean 4.24.0 + Mathlib 缓存，短路径 `C:/temp/zl`）**构建成功：7563 jobs、退出码 0、23 分 32 秒、0 error、0 sorry 警告**。
   它覆盖的是**中间指数 `1.74386593082172237896`** 的有限算术与条件转移，**不是**标题指数；26 个 `axiom`（25 个文献输入 + `GB.MovingResidue.signedBlock96` 即定理 1.2(i) 的谱块），源码扫描 0 个 `sorry`/`admit`/`native_decide`；
   我方公理审计：有限证书与端点比较**只依赖三条标准公理**，430 步整数表重放**零公理**，条件转移定理额外依赖两条 Rosser–Schoenfeld 文献输入；顶层 `GB.reviewed` 仍留两个"物理筛策略"开目标（作者自述）。
5. **与 Track A 的关系（重要）**：Zhu–Chan 与 Track A 是**同一种架构**（"无限制陈氏下界 − 被排除半素数的上界"），代价都是 `k·log(1/b)` 型；
   Track A 的 `a* = 1.742262` 是**那套预算（`φ = 0.14488`）下的临界值**，不是普适常数：换算到 Track A 的代价泛函，Zhu 的 `a` 需要 `φ` 等价于 0.318015（**2.20 倍** k2 预算）。
   `a → 1` 的发散**原样成立**（`k·log(1/b) → ∞`），Zhu–Chan 自身的结构上界（`T_* = 233/384`、`L = 1/4`）把它锁在 **`a ≳ 1.727`**（§2.6）。
6. **判定（24653682）**：🟡 预印本、数值可复算、关键解析输入可追溯到同行评审文献；但**框架来自 Chan 的 AI 生成预印本（aiXiv:261111.000001）**、附录对其归约只给"证明或证明梗概"、无任何独立人工评审或第三方构建 → 四级阶梯 ①②部分达成、③④未达成。**不采信为定理，但作为"分布水平 > 1/2 的三因子符号估计"路线的高质量样本，值得跟踪。**
7. **Yi Yu 三连发（NYU）**：(a) 24658309 = **GRH ⟹ 1+2 对 `log N ≥ 200`**（同行评审的显式阈值是 Bordignon–Starichkova 的 `log N > e^14`）；
   (b) 24658308 = 在 (a) 之上补 `[42.83, 200)` 的七行整数模递推（249 内部 box、最小 margin **0.008138695163**），并把 GRH **当作定理引用**（Alpöge + Claude 的 Lean GRH 证明），从而声称"每个偶 `N ≥ 4`"；
   (c) 24658313 = (a) 的 Lean 4 项目，kernel 接受 `Chen.represented_of_log_ge_200_unconditional`（无假设），仅三条标准公理。
8. **Yi Yu 审计结论**：陈述忠实（且比经典 Chen **更强**：`m` 为素数或**两个不同**素数之积）、无 `sorry`/`axiom`/`native_decide`、
   证书的**两段主区间被我方子代理逐位独立复现**（`[200,468.438103]` 的 `D_0=278637908`、`U_S=120391711377`、margin `0.01837997987155553`；半直线 `K_4(468.438102)<0<K_4(468.438103)`、`K_6(640)=0.05749815`）、七行的 box 计数与 margin 全部核实；
   **未复现**：七行的 `O, S` 两列（需 `python-flint==0.9.0`）。方法论上**不是新方法**，而是线性筛 + Buchstab 机器的"确定性偏差递推"重参数化，渐近上被 `(F,f)` 夹住（对 1+1 无推进）。
9. **GRH 依赖的公开记录**：`leanprover-community/riemann-hypothesis` 存在（2026-11-20 创建，Apache-2.0，1,605 stars），pin 的 commit `9ddcda64` 有一次 green CI（含"无 sorry 报告 + 五定理公理表"检查）；
   但**该 commit 上没有一次完整的 comparator 判定**（workflow 404，仅 3 天前一次"彩排"）、REFERENCES 227 条中仅 67 条"对照原文确认"、**无任何人工数学审计声明**；其间接依赖 TauCeti 自述"AI 负责实现与 review"。Yi Yu 两个仓库 0 star / 0 fork / 0 issue。
10. **T_2 × Lichtman 素数区间分割（§4）**：可计算规模上 Lichtman 规范分割只有 `J = 5–6` 个区间、`S(n) ≤ ω(n) ≈ 2.4–3`，"≥3k 个成功区间"在 k=1 时已是抛硬币（例外密度 0.57–0.92），k=2 时**全部**为例外；
    例外集的带符号贡献 `≈ (0.47–0.67)·𝔖N` 已超过 0.25·𝔖N 的余量、ℓ¹ 质量是余量的 3.3–9.3 倍；典型部分经 Ramaré 抽取后化为 `Σ_q Σ_m α_q β_m Λ(N−dqm)`，模数水平 `θ>1/2` 的 ℓ¹ 质量占 0.84–0.87 —— **Lichtman 分割对 T_2 不产生节省**（负面，可复算）。
11. **ZT-3（Euler 因子刚性判据）原型**：`g = μ* * 1` 的最小非零系数就是"刚性破绽"（单个见证证伪 M1′，而 `R_GRH`、`R_I` 对 M1′ 与真 μ 同量级）；
    缺陷 `g` 在 `T_1` 中完全可见（`ΔT_1 = 2Σ_F Λ(N−p)log p`）、在 `T_2` 中对 M1′ **精确不可见**（`ΔT_2 = 0`）—— 与命题 4A.5 一致。EFRT 是判据，不是界。
12. **ZT-1（Stickelberger–Weil 分层）原型**：模 p 的 `μ(f) = χ_2(disc f)` 与 Weil 界逐点验证；ℤ 上"局部–整体桥"的相关系数 `≈ 0`（无信息），且 Goldbach 的线性情形 `disc = 1` 使工具**退化**——ZT-1 的撞墙点被数值坐实。

---

## 1. 先验检索闸门（本轮）

| # | 检索/抓取 | 结论 | 对本轮的影响 |
|---|---|---|---|
| S1 | Zenodo API：`24653682` / `24658313` / `24658309` / `24658308` / `24639668`（→ 302 到 24658309）/ `24603388` / `23755453` 元数据 + 全部附件下载 | 全部为 2026-11-27/29 新上传、0 引用、0 下载；24603388 = Li–Shen《The global 1+2 Goldbach conjecture》（Our Proof Project）；23755453 = Chan《Theorem (1+1.75)》+ 数值补充（225 MB） | 审计对象确定；Zhu 的证书依赖 Chan 的两个第三方档案 |
| S2 | arXiv API：`au:Pascadi` | **arXiv:2404.04239v3**（Forum Math. Pi 14 (2026) e8）"Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n²+1"；另有 2611.34917（Kloosterman fractions，2026-11-25）、2511.08445（非交换放大 + 双线性 Kloosterman）、2508.14888（GL_n 大筛） | Zhu 的主输入可追溯到同行评审文献（§2.3）；后三篇是**与我方 Track A 卡点 C 相关的新工具候选**（记入 §7 待办） |
| S3 | arXiv:2404.04239v3 **全文 HTML 抓取**，逐字定位 Lemma D / G / H、Theorem A / J | Lemma G（固定指标 Fourier 系数平方和）与 Lemma H（DI 正则谱大筛）的陈述与 Zhu 的用法**逐字吻合** | §2.3 的独立核对 |
| S4 | Web 检索：Zhu 1+1.733 | 无任何第三方讨论（发布 < 24 h）；检索到的同名 Zhu（朱建兵）系列是无关的"代谢因果场"类自出版 | 无外部信号可借；只能靠本轮审计 |
| S5 | Web 检索：Alpöge–Claude Lean GRH 证明（2026-11-20） | 多家二手报道：Lean FRO + Mathlib Initiative 联合声明"陈述与证明均正确"、Sutherland 的验证日志、多独立 checker（nanoda / con-leche / con-ron / lean4lean）；11-25 Sernau 发布 30 万行"可读版"；Clay 仍列为未解决；**数学界尚无人读懂论证** | Yi Yu 的"无条件"结论实质上是"相信该形式化证明"；我方立场：核验层面看 kernel，数学层面仍属 🟠 |
| S6 | 本地交叉核对 | `TRACK_A_PARITY_BARRIER.md` §H-B（`a* = 1.742262`）、`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md` §2–§5、`tools/parity_auditor.py`（Wave 4B，`li_liu_cost` / `li_liu_sweep`）、`WAVE4C` §3（Visio v3 / K2 生态） | §2.6 的预算换算；§3.7 的方法论比较 |

**排雷结论**：(i) 本轮两批预印本都**不是**"1+1 已证"类噪声，而是有明确技术内容的 1+a / 1+2 推进；(ii) Zhu 的关键解析输入有同行评审出处，**风险集中在 Chan 的框架与数值数据**；(iii) Yi Yu 的风险集中在**未审计的 GRH 形式化依赖**与**七行证书**；(iv) 两者都**不触及奇偶障碍**（见 §2.6、§3.7）。

---

## 2. Part I：Zenodo 24653682 —— Wenqi Zhu《Theorem (1+1.73307428661835795213)》

### 2.1 元数据与交付物结构

| 项 | 值 |
|---|---|
| DOI / 记录 | `10.5281/zenodo.24653682` / 24653682（2026-11-29T14:23Z 创建；**0 下载 / 0 浏览**；无 related identifier、无 arXiv） |
| 作者 | Wenqi Zhu（Mathematical Institute, University of Oxford；EPSRC EP/Y028872/1 "Mathematical Foundations of Intelligence"） |
| 许可 / 类型 | CC BY 4.0 / preprint |
| 声明 | 对 Li–Liu 的 Proposition (1+a) 证明 `a = 1.73307428661835795213`，**无条件、阈值无效**；`liminf D_{1,a}(N)/H_N > 5.82916×10^{−20}` |
| 附件 | `main.pdf`（1,177,048 B）、`release.zip`（2,879,407 B）= 论文 TeX 源 + 证书 + 部分 Lean + `reproduce.py` |
| 规模 | 证书 `certificate/`：98 文件（94 个 `.py` + 3 个 `.cpp`）；Lean：214 个 `.lean`（含 `TableTrace/` 152 个转移文件）、8,936 行 |
| AI 使用声明 | 明确声明使用 Claude / Codex / Qwen / DeepSeek 生成构造与代码、做精确与区间计算、交叉核对；"定理由书面证明建立，数值输入由精确有理/区间算术与 fail-closed 检查器认证" |
| 生态 | 框架来自 **Slava Chan《Theorem (1+1.75) on the Goldbach Conjecture》**（aiXiv:261111.000001，v1.0，2026-11；Zenodo 23755453 数值补充）；引用 Li–Liu arXiv:2606.05224v2、Maynard II/III（arXiv:2006.07088 / 2006.08250）、Lichtman arXiv:2309.08522、Wu（Acta Arith. 131）、Su–ChatGPT 1+1.73808 笔记 |

### 2.2 证明架构：论文自己的"新输入"是什么

**架构（与 Track A 同构）**：`D_{1,a}(N) = D_{1,2}(N) − B_{b,1}(N)`（命题 2.2，精确恒等式；`B_{c,d}` 计数 `N − rq` 为素数、`r ≤ q`、`c < log r/log q ≤ d` 的有序对）。
下界来自 Chan 的**十一项带符号陈氏权**（正权切换积族 + 上/下线性筛策略），上界是**被排除半素数**的上界筛；
角向测度 `du/[u(1−u)]` 给出被排除扇区的质量 `log(1/b)`，于是 **`m(b) = d + k log b`，临界指数 `a* = 1 + exp(−d/k)`**（`d` = `liminf D_{1,2}/H_N` 的下界系数，`k` = 一般上界价格，单位 `H_N`；常数水平 1/2 时 `k = 8`，即 `V_N(z)F(2) = 4C(N)/(T log x)`）。

**论文明确指出 Chan 印刷证明的两处需要补全**（§1.3）：
- **(96)**：需要"系数依赖水平、两侧共用一个 Poisson 区间、**对两个符号**、留数随乘积尺度变化"的带符号 Kuznetsov 界——Maynard 的固定留数素数定理与 Lichtman 的大留数素数定理都给不出这种**切换乘积**估计；
- **(18)**：要把该界经 dispersion 与系数分解**送回**实际的带标记素数乘积，并保持"同一个带符号模数系数同时出现在级数与其互素均值里"。

**本论文的新输入（两个）**：
1. **定理 1.1（短 Hecke 矩）**：`H_z(A;c,K) = Σ_{|t_j|≤K} |λ_j(A)|²/cosh(πt_j)·|Σ_{P<m≤2P} c_m R_j(m)|² ≪_ε (2zAPK)^ε P A^{7/64}(K²+√A/z)^{1/2}(K²+P²/z)^{1/2}`；
   `z ≍ S²`、`P ≪ S` 时化为 `PK²·M(A,S)`，`M(A,S) = A^{7/64}(1+√A/S²)^{1/2} ≤ A^{7/64} + A^{23/64}/S`。
2. **定理 1.2（移动留数）**：(i) 对**任意固定 `B`**、任意 `0 < |a_0| ≤ x^B`、**两个符号**的带符号 Kloosterman 块界（`ϑ = 7/32`）；
   (ii) 在 (portable-pretests) + (portable-monomials) 条件下，带符号三模数组的乘积级数偏差 `≪ x(log x)^{−J}`，**对每个 `x` 逐个留数成立**（`|a_0| ≍ x`，即 Goldbach 目标 `N` 本身）。
3. 再加上**联合优化**（§joint：十一项里哪些负项可移除、四素数余项的例外收费、`K_w` 退款、局部缺陷增量；§matched：第一素数后改上界筛，"物理树价格" `k = K_r − G`）。

**为什么 Hecke 矩是"关键一跃"**（我方独立推导，与论文 §hecke 一致）：
`H = Σ_f w_f|λ_f(A)|²|F_f|² ≤ (Σ_f w_f|λ_f(A)|⁴)^{1/2}(Σ_f w_f|F_f|⁴)^{1/2}`，其中 `w_f = |R_f(1)|²/cosh(πt_f)`。
- 第一因子：`Σ w_f|λ_f(A)|⁴ ≤ τ(A)²A^{7/32}·Σ w_f|λ_f(A)|² ≪ A^{7/32}(K²+√A/z)` —— **Pascadi Lemma G**（固定指标 `n=A`）+ **Kim–Sarnak 点界** `|λ_f(A)| ≤ τ(A)A^{7/64}`（`(A,z)=1`）；
- 第二因子：`F_f² = Σ_{k≤4P²} b_kλ_f(k)`（Hecke 关系，`(d,q_0)=1` 修正），`|b_k| ≤ 2Pτ(k)/√k`，`Σ|b_k|² ≪ P²` ⟹ **DI 大筛（Lemma H）** `Σ w_f|F_f|⁴ ≪ P²(K²+P²/z)`。
两者相乘即 `(portable-hecke)`。**要点**：点界单独用要付 `A^{7/32}`（平方范数），大筛把它**平方根化**为 `A^{7/64}` —— 这正是"移动留数 `a_0 = N`"的代价减半。
"两个符号"靠 `W_z T_A W_z^{-1} = T_A`（`(A,z)=1`，Atkin–Lehner）与酉反射 `f(w) ↦ f(−w̄)`（改变 Fourier 指标符号、与 `T_A` 交换）实现：Hecke 特征值 `λ_j(A)`（实，由自伴性）可以**整体搬到 Poisson 侧**，而 Poisson 多项式的系数 `c_m = 1_I(m)e(mω)` **对所有水平相同**。

**我方对定理 1.2(i) 异常谱段的代数核对**（论文 §spectral 的关键一步）：
`U_0 = 1+Z/L`、`V_0 = (P+Z)²/P`、`X = 1/Y_0`、`Y_0 = 4π√(T_0/Z)`、`T_0 = |a_0|PY/C²`、`A = |a_0|ν`、`L = Y/ν`，
则 `A X²/(U_0V_0) = C²Z/(16π²(L+Z)(P+Z)²)`（`νL = Y` 消去）—— 论文所谓"cancels the squared Hecke loss"是**恒等式**（`A^ϑ·(X²/(U_0V_0))^ϑ = (C²Z)^ϑ/((16π²)^{ϑ}(L+Z)^ϑ(P+Z)^{2ϑ})`），**不需要** `AX²/(U_0V_0) ≤ 1`；结果正是 `(portable-signed)` 的第二行 `(C²Z)^ϑ(Y+Z)^{1−ϑ}(P+Z)^{1−2ϑ}B_1²`。核对通过。

**指数算术（我方独立复算）**：基线（点界 `7/32`）的中等图条件为 `2n+s+2r<1`、`7/32+2n+5s+2r<2`、`(39/16)(n+r)+(73/16)s<2`（`q=n`），最大化 `T = q+s+r` 得 **`T ≤ 153/256 = 0.597656`**（在 `s = 25/128`）—— 与论文 §matched 印刷的"unaveraged medium bound in (direct-level) has supremum 153/256"**完全一致**。
Hecke 矩后两条正则条件变为 `7/64+2T−2+δ+3s<0` 与 `23/64+2T−2+δ+2s<0`，与对角条件 `2T−1+2δ<s` 组合给 `6T < 4 − 23/64 − 5δ`，即 **`T_* = 233/384 = 0.606771`**（命题 medium-ceiling，且被证明是该族内的上确界）。
**净效果**：中等图模数上确界 0.5977 → 0.6068，直接上界价格 `4/T` 的地板 6.6928 → 6.5923；再叠加联合优化与"第一素数后改上界筛"，实际价格 `k = 6.7578`（`T_eff = 0.5919`）。

### 2.3 关键文献输入的独立核对（抓取原文比对）

| 论文的引用 | 用途 | 我方核对 |
|---|---|---|
| Pascadi, *Large sieve inequalities for exceptional Maass forms…*, Forum Math. Pi 14 (2026) e8 = **arXiv:2404.04239v3** | Lemma G（固定指标）、Lemma H（DI 正则谱大筛）、Lemma D（Bessel 变换）、Thm A（固定水平异常大筛）、Thm J（水平平均异常大筛） | **抓取 v3 全文 HTML 逐字定位**：Lemma G 为 `Σ_{|κ_j|≤K}|ρ_{j𝔞}(n)|²/cosh(πκ_j) ≪_ε K² + (qnK)^ε(q,n)^{1/2}μ(𝔞)n^{1/2}`（无穷尖点 `μ(𝔞)=1/q`，`(A,z)=1` ⟹ `K²+√A/z` ✓）；Lemma H 为 `(K²+μ(𝔞)N^{1+ε})‖a‖₂²`（`N = 4P²` ⟹ `K²+P²/z` ✓）；Thm A 的 `X ≪ max(1,q/L,q²/L³)`、Thm J 的 `(Q+L)L` 与依赖表一致。**结论：定理 1.1 的两个矩估计确为已发表结果的直接推论。** 🟢 |
| Kim–Sarnak, *Refined estimates…* (JAMS 2003) App. 2 | `|λ_f(A)| ≤ τ(A)A^{7/64}`（`p ∤ q_0`）；`λ_1 ≥ 975/4096`、`|Im t_f| ≤ 7/64` | 标准结果，与依赖表一致 🟢 |
| Drappeau, *Sums of Kloosterman sums in APs…* (PLMS 2017) Lemma 4.3 / 4.5 | 带符号 Kuznetsov（正指标在无穷远、负指标在第二尖点）、换尖点 | 与 §spectral 的用法一致（论文逐条给出双陪集验证）🟢 |
| Maynard II / III（arXiv:2006.07088 / 2006.08250） | 第一行 `a = 1.8776` 的两因子 Type-II 与三因子素数估计、BV | 🟢（已发表） |
| Lichtman arXiv:2309.08522 Thm 1.7 | 仅作为"大留数素数定理**不能**给出切换乘积估计"的对照 | 🟢 |
| Chan aiXiv:261111.000001（App. A.1–A.4 / C.1–C.5 / D.3 / E / F / H） | dispersion 恒等式 (61)–(94)、带符号系数划分、(111)/(118)、长变量、尖锐原素数端点 | **🟠 AI 生成、未评审**；论文附录 A 重述/重导（`chan-coefficients`/`chan-products` 含 8 个证明环境；`chan-dispersion`/`chan-sieve` 无 `proof` 环境，为带方程号的归约叙述） |
| Li–Liu arXiv:2606.05224v2 Lemma 2.3 / 2.5 | 线性筛 `(F,f)`、可分解上界筛的余项 | 🟡（用户已判定"山东大学路线无法走通"；此处只用其筛引理与 (1+a) 表述，**不依赖其 1+1.9 证明**） |
| Rosser–Schoenfeld、Weil 界、Montgomery–Vaughan 大筛、Shiu、Pollack、Young、Assing–Blomer–Li、Atkin–Lehner、Deligne、FI *Opera de Cribro*、Kurlberg–Lester–Rosenzweig | 显式常数与谱/筛工具 | 🟢 |

### 2.4 数值证书的独立复算（⚫）

**证书结构**：`certificate/reproduce.py`（12 组）→ `check.py`（从 `sources.json` 的内容寻址存储导出各组程序）→ `checks/*`（94 个 `.py` + 3 个 `.cpp`）。
第三方数据：October 档案（`UyNewNas/chen-imbalanced-semiprimes` release v2026.10.10，**无许可**）与 November 补充（Zenodo 23755453，CC BY 4.0），均以 SHA-256 校验。

**我方执行**（独立 venv：`numpy 2.3.5` + `python-flint 0.9.0`；两个 ZIP 下载并校验：`8f1bdf63…` 323,605,374 B、`dcdd96cd…` 225,601,793 B）：

| 组 | 结果 |
|---|---|
| `feedback-tables`（`checks/feedback/reproduce.py`，含 `check_compact.cpp` / `fifth_refined.cpp`） | ❌ **仅链接失败**：`g++ 15.2.0 (MinGW-Builds, Git for Windows)` 找不到 `-lubsan`（本机无 `libubsan`，系统内全盘搜索无结果）。编译参数 `-std=c++20 -O2 -fsanitize=undefined -fno-sanitize-recover=all`。**未改动归档代码**；未用桩库替代（会关闭 UB 检测） |
| `whole-tree-controls`（`checks/physical/verify_continuation.py --group all`） | ✅ **PASS**（含 `outer113`、`uniform_joint` 等的负向对照被正确拒绝） |
| `matched --rebuild --controls` | ✅ **PASS（218.7 s）**：重算 `d_m`、`k`、验证两端点符号，并通过"降一格指数 / 降 `10^{−18}` 系数 / overlap / misattribute"等负向对照 |
| 其余 9 组（`omitted-estimates`、`pointwise`、`weights-and-quartets`、`structural-limits`、`joint-prices`、`half-level`、`original-wu`、`endpoint-previous`、`endpoint-final`） | 见 §2.4.1 |

**纯标准库检查器（无需 flint）**：

| 检查 | 结果 |
|---|---|
| `check_examples.py`（印刷算例 vs 文本） | ✅ `PASS: projected intersection at n=197/512, T=617/1024; all six direct groups; floor=38750712733` / `PASS: all printed examples` |
| `check_printed_endpoint.py`（从 TeX 读出 `d`、`k`、端点，做有向 `log` 级数） | ✅ `Printed unrestricted coefficient 22530937314246640995447062449100376396661274257345242499351009/10737418240000000000000000000000000000000000000000000000000000`、`Printed upper price 675781447950082997837/100000000000000000000`、`Verified the factor exponent, open interval, and strict theorem margin` |
| 同上 `--negative-control endpoint` / `coefficient` | ✅ 两次都 `FAIL: comparison does not prove the printed theorem margin`（退出码 1）—— 对照有效 |

**我方的独立端点复算**（`scripts/wave5a_zhu_budget.py`，精确有理数 + 60 项 `atanh` 级数下界）：
取 `R_0 = 22530937314246640995447062449100`、`R_1 = 376396661274257345242499351009`、`d_m = (10^{30}R_0+R_1)/(1073741824·10^{52})`、`k = 675781447950082997837/10^{20}`，
得 `10^{20}(d_m + k·log b_+) = 5.829163637`（论文 `5.829163637465…466`）、`10^{20}(d_m + k·log(b_+−10^{−20})) = −3.389294304`（论文 `−3.389294304463…462`）。**一致。**

#### 2.4.1 证书其余各组的结果（逐组单独执行，⚫）

> 说明：`reproduce.py` 用 `ThreadPoolExecutor.map`，首组（`feedback-tables`）抛异常后其余**尚未开始**的 future 被 `cancel()`，
> 因此我方把余下 9 组**逐组单独执行**（`run_zhu_cert_rest.sh`，日志在 `work/zhu_cert_logs/`）。

| 组 | 退出码 | 用时 | 关键输出（节选） |
|---|---:|---:|---|
| `omitted-estimates`（`check.py ablations --jobs 2`） | 0 | 194 s | 复现表 2 全部消融：`no-ordinary`…、`no-kw-refunds ('terminal', 299) a in 1.73722835065648139268…269`、`no-local-defect ('terminal', 302) a in 1.73587868919050350171…172`、`no-quartets ('terminal', 306) a in 1.73590998550112049811…812` |
| `pointwise`（`check.py weights --controls`） | 0 | 157 s | 五个负向对照（`no-quartet` / `waived-protect` / `low-wall` / `double-refund` / `boundary`）全部按预期被拒绝 |
| `weights-and-quartets`（`checks/four_prime_weight/check_107.py`） | 0 | 40 s | `[Z] quartet only: zero 1.7485045887938525166`、`[Z] one-mark only: zero 1.7439824882034258229`、`PASS` |
| `structural-limits`（`check.py structure --controls`） | 0 | 20 s | 楔形代价 `19999/100000 229/1000 113/500 [7.085072278769549089216802887092316274 ± 8.88e−37]`；`wedge_cost_floor` 的 `rank`/`price` 对照被拒绝 |
| `joint-prices`（`check.py prices`） | 0 | 88 s | `Maximizing cutoff: 301/1000`、`d = 178186921176869072743871099485191414752892419327636887144501/85899345920000000000000000000000000000000000000000000000000`、`K = 676076607655016121/10^{17}`、`E = 0`、`Open zero between 1.73577970734211833970 and 1.73577970734211833971` —— **与表 1 第 4 行逐位一致** |
| `half-level`（`check.py half-level`） | 0 | 4 s | `Constant-level conservative margin [0.005220565088494025, 0.005220565088494026]`、`printed margin [0.006020565088494025, …]`；`check_maynard_caps.py wrong-headline` 被拒绝 |
| `original-wu`（`checks/quadrature/check_wu.py`） | 0 | 1 s | `coefficient 899/1000, crossing [1.8937090537584244047305764439259210612 ± 5.05e−38], passes at a = 1.893709053759`；`using Wu's published count, a = 1.894, coefficient 0.0026039695…` —— 与论文"修正后的 Wu 双筛给 `a = 1.894`"一致 |
| `endpoint-previous`（`check.py endpoint --previous --controls`） | 0 | 1 s | `PASS: open zero of d + K log b lies in (17357797073421183397/10^{19}, 173577970734211833971/10^{20})`；`--negative-control` 与 `--corrupt-d` 被拒绝 |
| `endpoint-final`（`check.py endpoint --controls`） | 0 | 1 s | 端点符号 + `--negative-control` + `--corrupt-d` + "Rejected a one-unit lower exponent and a reduced coefficient." |

**汇总：12 组中 11 组 PASS；唯一未运行的 `feedback-tables` 组仅因本机 MinGW 缺 `libubsan` 在链接阶段失败（`g++` 15.2.0 支持 C++20 与 `__int128`，但 `-fsanitize=undefined` 无运行库）。**
`matched` 组（218.7 s）与 `whole-tree-controls` 组（1063.3 s，19 个 `PASS`，含全部负向对照）是本轮最重要的两组：前者重算 `d_m`、`k` 并验证端点，后者验证"物理树"上界筛的完整延续。

### 2.5 Lean 部分（部分形式化）的范围与判定

| 项 | 事实 |
|---|---|
| 工具链 | `leanprover/lean4:v4.24.0`，依赖 Mathlib `f897ebcf…`（v4.24.0）等 9 个包 |
| 目标 | `lake build Checked` = 59 个 root（212 个本地模块）+ `TableTrace`（152 个转移文件，`-j1`）；`lake build`（默认 `GB`）**预期失败**（`GB.reviewed` 的两个开目标） |
| 覆盖范围 | **中间指数 `b = 74386593082172237896/10^{20}`（`a = 1.74386593082172237896`）** 的：定向四元组积分、82 个 cell-price 下界、200 条 Buchstab 行权与 `1858+4050` 个单步/两步单点积分界、430 步整数表重放（**零公理**，`TableReplay.firstGeneration` / `endpointFixed` 不依赖任何公理）、有限小值函数与"条件转移"定理 |
| **不覆盖** | 标题指数 `1.73307…` 的端点符号（由独立的 Python 有理程序认证）；`106` 个解析截距与 `5852` 个两标记积分界（"still need kernel proofs"，作者自述） |
| 公理 | **26 个 `axiom`**：25 个文献输入（Rosser–Schoenfeld ×3、BV、Maynard III ×2、Maynard I、Buchstab、线性筛 ×2、β 筛、Shiu、Weil、原始大筛、Drappeau ×2、Pascadi ×4、Kim–Sarnak ×2、Young、Deligne）+ **`GB.MovingResidue.signedBlock96`**（定理 1.2(i) 的谱块，docstring：*"Own analytic input. The paper gives an analytic proof; this file takes the estimate as an axiom."*） |
| 源码扫描（⚫ 我方脚本，剥离注释/字符串） | 214 文件 / 8,936 行：`sorry` 0、`admit` 0、`native_decide` 0、`unsafe` 0、`opaque` 0、`implemented_by` 0、`extern` 0、`ofReduceBool` 0；`set_option` 仅 `maxRecDepth` / `maxHeartbeats` |
| 陈述 | `GB.ReviewedClaim := ∃ N₀, ∀ N ≥ N₀, Even N → ∃ p q r, p.Prime ∧ q.Prime ∧ (r = 1 ∨ r.Prime) ∧ N = p + r*q ∧ (r:ℝ) ≤ (q:ℝ)^reviewedB` —— **忠实于 Proposition (1+a)**（`b = 0.74386593082172237896`） |
| 转移定理 | `reviewed_of_physical_policies (lower …) (upper …) : ReviewedClaim` —— 两个"物理筛策略"前提（十一项下界在真实素数上的构造；被排除对上的上界除数系数及其密度/例外质量/互素修正/带符号偏差）**是开目标** |
| 我方构建 | 见 §2.5.1 |

#### 2.5.1 `lake build Checked` 的独立构建（⚫ 本轮完成）

**环境**：Lean `v4.24.0`（elan 已有工具链）+ `lake exe cache get`（7,335 个 Mathlib 缓存文件）+ `LEAN_NUM_THREADS=4 lake -K jobs=4 build Checked`。
**第一次尝试失败的原因（工程教训，已记入 §6）**：在 Attempt 工作区（路径长度 ≈ 260）构建时，Mathlib 的长模块名
（如 `Mathlib/CategoryTheory/Localization/DerivabilityStructure/OfFunctorialResolutions.olean.hash`）**写入失败**
（`error: no such file or directory (error code: 2)` / `failed to create file … .olean`）—— Windows `MAX_PATH`。
把工程整体复制到短路径 `C:/temp/zl` 后重建。

**结果**：`Build completed successfully (7563 jobs)`，**退出码 0，23 分 32 秒，`error` 计数 0，`sorry` 警告 0**（`work` 日志 `build_checked2.log`）。
构建日志中的 axiom 报告（节选）：`GB.TableReplay.firstGeneration` / `endpointFixed` **不依赖任何公理**。

**我方独立写入的公理审计文件**（`AuditAxioms.lean`，非归档内容）：

| 声明 | 公理 |
|---|---|
| `GB.Certificate.reducedLedger` / `price_pos` / `unrestricted_floor` / `endpoint_positive` / `previous_endpoint_negative` / `endpoint_margin` | `[propext, Classical.choice, Quot.sound]` —— **中间指数的有限证书与端点比较只依赖三条标准公理** |
| `GB.TableReplay.firstGeneration` / `endpointFixed` / `GB.TableReplay.replay430` | **不依赖任何公理**（430 步整数表重放） |
| `GB.Combination.reviewed_of_sector_bounds` | `[propext, Classical.choice, Quot.sound]` |
| `GB.reviewed_of_physical_policies`（条件转移定理） | `[propext, Classical.choice, Quot.sound, GB.Literature.primeMertensSum, GB.Literature.primeNumberBounds]` —— 仅两条 Rosser–Schoenfeld 文献输入；**不依赖 `signedBlock96`** |
| `GB.MovingResidue.signedBlock96` | 自身即公理（定理 1.2(i) 的谱块，论文给出解析证明） |

**判定**：`Checked` 目标（中间指数 `1.74386593082172237896` 的有限算术 + 条件转移）**在我方独立环境中从源码构建通过**；
这构成 Wave 5A 对该归档的 **②级（第三方可复现构建）正面证据**，但**范围仅限中间指数**，且谱块是公理、两个物理筛策略是开目标。

### 2.6 与 Track A 预算模型的对照（`scripts/wave5a_zhu_budget.py`，⚫）

**Track A 模型**（SolveAtHome #6272 / `tools/parity_auditor.py`）：代价 `c(b) = 4(t₃(κ(b)) − t₃(3/7))`，`t₃(τ) = 4 − 2log(τ/(1−τ)) − 2/(1−τ)`，`κ(b) = b/(1+b)`，预算 `φ = 0.14488`。
我方用认证包络 + 二分复算：**`a* = 1.742261542423`**（Track A 记录 `1.742262` ✓）。
Wave 4B 的体检仪独立给出同一结论：`python parity_auditor.py --case li_liu_1p9` → `declared margin Phi = 1811/12500`、
`critical exponent a* = 1.742262 (fixed budget cannot go below)`，并列出 `(1+a)` 扫描（`a = 3/2` 代价 `5.243721`、`a = 101/100` 代价 `40.459905`）。

**Zhu–Chan 模型**：`m(b) = d + k log b`，零点 `a* = 1 + exp(−d/k)`。表 1 的每一行都满足 `d_i + k_i·log(a_i−1) = 0`，由此**反推的 `k_i` 与论文印刷的 `K_r`、`k` 到 11 位一致**（这是对表 1 的独立一致性检验）：

| 步骤 | `a` | `d`（`D_{1,2}/H_N` 下界系数） | 反推 `k` | 印刷 `k` | `T_eff = 4/k` |
|---|---|---:|---:|---:|---:|
| Trimmed Wu + Maynard | 1.8776 | 0.99247114 | 7.601393395759 | — | 0.526219 |
| Reduced switched tree（移动留数） | 1.748622 | 1.95738554941 | 6.760770037581 | — | 0.591649 |
| Rank changes | 1.743866 | 2.00047323346 | 6.760768201424 | — | 0.591649 |
| Joint estimates at `K_r` | 1.73577970734211833971 | 2.07436877741 | 6.760766076532 | 6.76076607655016121 | 0.591649 |
| Final estimates at `K_r` | 1.73326899952808830172 | 2.09747805168 | 6.760766076521 | 6.76076607655016121 | 0.591649 |
| **Final estimates at `k`** | **1.73307428661835795213** | 2.09835705480 | 6.757814479499 | 675781447950082997837/10²⁰ | **0.591907** |

（`d` 列为论文"向下取整显示"的值，故反推 `k` 有 `10^{−11}` 量级偏差；端点符号用精确 `d_m` 复算，见 §2.4。）

**读法**：
1. **增益的两个来源**：价格 `k` 8 → 6.7578（**−15.5%**，等效水平 0.5 → 0.5919）与系数 `d` 0.9925 → 2.0984（**+111%**）。`d/k`：0.1306 → 0.2896 → 0.2960 → 0.3068 → 0.3102 → **0.3105**。
   其中"移动留数 + 切换积族"一步（1.8776 → 1.748622）同时改了 `d` 与 `k`；"联合权重"（→ 1.73578）主要来自**普通一项一标记的 Hecke 改进**（消融表：去掉它 `a` 退化到 1.74104779）与 `K_w` 退款（1.73722835）；最后一步（→ 1.73307）来自"第一素数后改上界筛"（`G = 295159704933123163/10^{20}`）。
2. **换算到 Track A 的预算单位**：Track A 代价在 `b = 0.7330742866` 处为 `0.318015`（`φ/代价 = 0.4556`）—— 即在 Track A 的代价泛函下，Zhu 的指数需要 **2.20 倍**的 k2 预算。**Track A 的 `a* = 1.742262` 不是普适常数，而是那套预算下的临界值**；但两者的代价泛函不同（Track A 的 `4(t₃(τ)−t₃(3/7))` 还含主项随 `b` 的变化 `8(1−b)`），所以只能做**定性**比较：Zhu 的路线**没有**绕过"固定预算"框架，而是**换了预算来源**（三因子符号分布 + 移动留数）。
3. **结构上界（Zhu–Chan 自身的极限）**：

| 约束 | 模数上确界 | 价格地板 `4/T` | `d = d_m` 固定时的 `a_max` |
|---|---:|---:|---:|
| 点界 Kim–Sarnak 中等图（`7/32`） | `153/256 = 0.597656` | 6.692810 | 1.730867 |
| **Hecke 矩中等图 `T_*`（`7/64`、`23/64`）** | `233/384 = 0.606771` | **6.592275** | **1.727381** |
| 第一素数 cutoff 上确界 | `L = 1/4` | — | — |

4. **继续压低 `a` 的代价**（`d` 固定）：`a = 1.73` 需 `k = 6.667574`（**−1.335%**，与论文 §framework-limits 的 `0.09024087673` 一致）；`a = 1.72` 需 `−5.478%`；`a = 1.7` 需 `−12.944%`（`T_eff = 0.68`）；`a = 1.5` 需 `k = 3.027`（`T_eff = 1.32`，**不可能**）；`a = 1.1` 需 `k = 0.911`（`T_eff = 4.39`）。
   **用 Wave 3 的 FSS 语言说**：Zhu–Chan 程序的"奇偶余量"只有 `k / (4/T_*) = 6.7578/6.5923 = 1.025` —— 即实际价格距其**自身结构地板**只剩 **2.5%**；
   整个 `1.8776 → 1.73307` 的推进可以读作"把价格从 `8` 压到离地板 2.5% 的地方"。
5. **发散原样成立**：`k log(1/b)` 在 `b = 1/2` 为 4.684、`b = 0.1` 为 15.560、`b = 10^{−4}` 为 245.93 —— `a → 1` 需要 `k` 本身以 `1/log(1/b)` 衰减，即需要**新的解析输入**，与 Track A 的结论一致。**奇偶障碍未被触及**：全部上界都是线性筛 `F(2) = e^γ` 的 `4/T` 价格。

### 2.7 漏洞 / 风险登记（24653682）

| # | 位置 | 类型 | 说明与教训 |
|---|---|---|---|
| **Z1** | Chan 框架（aiXiv:261111.000001） | 依赖未评审的 AI 生成来源 | 论文附录 A 重述/重导 Chan's (61)–(94)、(111)、(118)、App. C–F、H；`chan-coefficients`/`chan-products` 有 8 个 `proof` 环境，`chan-dispersion`/`chan-sieve` 是带方程号的归约叙述（无 `proof` 环境）。正文措辞是 "statements and proofs **or proof sketches**"。**教训**：框架层的任何错误都会原样传播到 `1.73307`；该层目前只有作者一方的重述 |
| **Z2** | 数值数据 | 第三方数据 + 部分不可复算 | 闭胞表与积分的原始数据来自 Chan 的 October GitHub release（**无许可**）与 November Zenodo 补充；`feedback-tables` 组在本机因缺 `libubsan` 未能运行（仅链接失败，非数值失败）。证书本身用 SHA-256 校验数据并"重生成"闭胞表（`d4ae802c…`） |
| **Z3** | Lean 范围 | 形式化覆盖不足 | 只覆盖中间指数 `1.74386593082172237896`；定理 1.2(i) 的谱块是 `axiom`；两个"物理筛策略"开目标；`106` 个解析截距与 `5852` 个两标记积分界未进 kernel。**标题指数的端点符号只有 Python 有理程序认证**（我方已独立复算通过） |
| **Z4** | 端点余量 | 极小余量 + `o(1)` 误差 | `5.82916×10^{−20}` 的正余量；论文的处理是"先固定所有严格水平与 cutoff 近似使总归一化误差小于余量的一半，再令 `N` 充分大"。逻辑上成立（极限顺序正确），但要求所有 `o(1)`（Mertens 局部因子、`V_N(z)` 的 `o_{v_0}(1)`、筛精度 `ξ→0`）**一致地**可控；这是该类证明的标准弱点 |
| **Z5** | 移动留数的适用范围 | 范围匹配 | 定理 1.2(i) 对 `|a_0| ≤ x^B`（任意固定 `B`）；回到 (18) 需要 `c_0x ≤ |a_0| ≤ x^{1+κ}`，`κ ≤ σ/100`；应用里 `a_0 = N ≍ x`。论文对此逐条给出（`hecke-tests`）。**未发现范围被悄悄扩大** |
| **Z6** | 消融表 | 增益集中 | 五个消融中"普通一项一标记的 Hecke 改进"贡献最大（`1.74104779` vs `1.73577971`，`Δa ≈ 5.3×10^{−3}`），其次是 `K_w` 退款（`1.73722835`）；四标记直接节省 < `1.9×10^{−5}`。即**最终增益主要来自"一项一标记"上 Hecke 矩的应用**，而非切换积族本身 |
| **Z7** | 措辞 | "This improves on the best previously established exponent we are aware of" | 未给出比较表；已知的公开声称：Li–Liu 1+1.9（🟡）、Wu 双筛 1.894、Chan 1.74816865（🟠）、SolveAtHome #6272 1+1.745（🟠）、Su–ChatGPT 1.73808（🟠）。**我方立场**：这些都未评审，不能作为"已被超越"的基准 |

### 2.8 四级核验阶梯判定（24653682）

| 级 | 判定 | 证据 |
|---|---|---|
| ① 命题保真 | ✅ | 论文陈述 = Li–Liu Proposition (1+a)（`r ≤ q^{a−1}`，`r` 为素数或 1）；Lean 的 `ReviewedClaim`（中间指数）逐字对应；无隐藏前提（除无效阈值） |
| ② 第三方可复现 | ✅（数值） / ✅（Lean，范围受限） | 我方独立跑通：两个纯标准库检查器 + 12 组证书中的 11 组（含 `matched`、`whole-tree-controls`、`joint-prices`、`endpoint-*`、全部负向对照）+ 独立端点复算 + **Lean `Checked` 目标从源码构建成功（7563 jobs，0 error，0 sorry）** + 公理审计；`feedback-tables` 因环境缺 `libubsan` 未跑 |
| ③ 独立 comparator | ❌ | 无第三方验证日志、无 comparator、无人工评审 |
| ④ 多独立内核 | ❌ | 单一 Lean 内核（且只覆盖中间指数） |

**综合**：🟡（预印本、数值可复算、关键解析输入可追溯到同行评审）；**框架层 🟠**（Chan 的 AI 生成预印本）。**不采信为定理**；作为"三因子符号分布 + 移动留数"路线的**高质量样本**登记，并把其可复用部件（§2.9）纳入我方工具箱。

### 2.9 可迁移工具（次目标）

1. **短 Hecke 矩不等式（定理 1.1）**：对**任意**"固定指标 `A` 的 Hecke 特征值 × 短 Poisson 多项式"的双线性场景都适用；我方 Track A 卡点 C（Type-II × Type-II 高高项）与 Wave 3 的 B13 硬核（`λ > (2.6582−3μ)/2`，等价于双线性 Kloosterman 平方根抵消）都属于同一谱族。
2. **Fricke 搬运技巧**：`W_z T_A W_z^{-1} = T_A`（`(A,z)=1`）+ 酉反射 `f ↦ f(−w̄)` ⟹ Hecke 特征值可在 Kuznetsov 的**任一符号**下移到 Poisson 侧；这是"带符号 Kuznetsov + 移动留数"的标准配方，可直接用于我方对 `Δ₀(N;k)` 的谱分析。
3. **代价模型 `m(b) = d + k log b` 与价格 `4/T`**：把"1+a 程序"统一成两个可测量的量（`d`、`k`），使不同预印本之间可以**逐行对照**（§2.6 的表）。
4. **结构上确界的证明模板**（命题 medium-ceiling / first-ceiling）：`6T < 4 − h_2 − 5δ` 型的线性规划 + 构造性取等；以及"端点容量/装箱"的有限验证。
5. **"提议 + 内核认证"的有限表模式**（`TableTrace/` 152 个转移文件 + `TableReplay` 零公理重放）：与我方 CEL 路线同族，但其"零公理整数递推重放"更轻量。

---

## 3. Part II：Yi Yu 三连发（NYU）—— 确定性权 / 整数模递推陈氏 1+2 + Lean 4

> 本节由两个子代理做源码/正文级审计（`work/audit_yu_lean/`、`work/audit_yu_papers/` 下的独立脚本，`python -I`），主 Agent 复核关键结论并统一评级。

### 3.1 元数据与生态

| 记录 | 标题 / 版本 | 关键声明 | 许可 |
|---|---|---|---|
| **24658309**（concept 24639668） | *Chen's Goldbach 1+2 under GRH for `log N ≥ 200` via a deterministic-weight inequality*，v1.3 | **GRH ⟹** 每个 `log N ≥ 200` 的偶数 `N = p + m`，`m` 为素数或**两个不同**素数之积；两段：`[200, 468.438103]`（`> 0.01225·U_N N/L²`）与 `≥ 468.438103`（`≥ K(L)U_N N/(2L²)`，`K(4600) > 0.0532`） | CC BY 4.0（文）/ MIT（码） |
| **24658308**（concept 24649898） | *Chen's theorem for every even `N ≥ 4` via a deterministic recursion on integer moduli*，v1.2 | **无假设**声明"每个偶 `N ≥ 4`"；实际结构：`N < 4·10^{18}` 用 OHP 2014；`log N ≥ 42.83` 证 **GRH ⟹** 结论（三段：七行 `[42.83,200]`、`[200,468.438103]`、半直线）；**GRH 取自 Alpöge + Claude 的 Lean 证明** | CC BY 4.0 / MIT |
| **24658313**（concept 24650020） | *A Lean 4 proof of Chen's 1+2 theorem for `log N ≥ 200`*，software v1.1 | kernel 接受 `Chen.represented_of_log_ge_200_unconditional`（**无假设**），仅 `propext`/`Classical.choice`/`Quot.sound`；依赖 `leanprover-community/riemann-hypothesis@9ddcda64` | Apache-2.0 |
| 24603388（对照） | Li–Shen（Our Proof Project）*The global 1+2 Goldbach conjecture*，2026-11-27 | 同样声称"每个偶 `N ≥ 4`"，同样依赖被公告的 Lean GRH；Yu 借用其 `α = 1.93` 等参数与若干技术步骤 | CC BY 4.0 |

共同点：三者都**不触及 1+1**；核心新意是把 GRH 下的显式陈氏阈值从同行评审的 `log N > e^14`（Bordignon–Starichkova, Ramanujan J. 64 (2024)）压到 `200`（并在 24658308 中补 `[42.83,200)`）。

### 3.2 24658309 的架构："确定性权不等式"是什么

- **权**：对 `< x` 的合格奇素数，`I_p = 1_{p|m}`，比较模型 `E` 中独立、`E I_p = g_p = 1/(p−1)`；对整数上限 `D` 递推 `U ← U_old − I_p A_old(⌊D/p⌋)`、`B ← A_old − I_p U_old(⌊D/p⌋)`、`A ← B`（若 `E B > 0`）否则 0。系数 ∈ {−1,0,1}，支撑在平方自由 `d ≤ D`。**"确定性"= 选择只依赖模型，不依赖 `N` 的数据**。
- **被夹逼的对象**（Prop 3.3）：在坐标 `X_p = W(x)log x/W(p)`、`T = kB + β`（`k = 0.99978`、`β = 1.542`）下，`E U/V ≤ F(T/X)`、`E A/V ≥ f(T/X)` —— **半直线段被一维线性筛 `(F,f)` 严格夹住**。
- **两段的差别**：`[200,468.438103]` 用**整数偏差数组上的递推**（`2^{−38}` 网格、`G = 8000`、`J = 1024`；停止规则扣掉已认证的级数误差），素数权 `Λ(v)W_0(v/N)`、`W_0(t) = t(1−t)`，`z = N^{0.094}`、切换 `x = N^{0.17}`；半直线用解析不等式（延迟方程积分 + `LK_j(L)` 单调性），`w(v) = (1−v/N)_+ − (1−v/√N)_+`（Mellin 核 `(N^s − N^{s/2})/(s(s+1))` 在 `s=0` 无极点）。
- **解析输入**（§2）：Lee–Nosal（RH）、Schoenfeld（RH；作者指出 [BS] Lemma 1 印的 `x ≥ 3` 是错的，实际 `x ≥ 2657`）、[BS] Lemma 3（GRH 下的 `π(x;d,a)`）、Lee（GRH 下 `|ϑ(x,χ)| < 0.25√x log²x`，系数算术 `< 0.2401837`）、乘法大筛（无条件，IK Thm 7.13）、**自证的平滑显式公式**（`α = 1.93` 取自 Li–Shen）、线性筛 `(F,f)`（FI Ch. 11）、Halberstam 1975 切换原理、自证的平滑模数密度表。
- **没有用到** BV / EH / Siegel–Walfisz：水平分布**全部来自逐模数 GRH 界**（模数个数由平滑模数密度 `d_1 < 0.000121077`、`d_2 < 0.03670131` 控制）。这是该方法的结构性特征：**内在依赖逐模数 GRH**。
- **显式阈值**：468.438103 是 `10^{−6}` 的最小倍数使 `K_4 > 0`（代码只保证 `K_4(468.438102) < 0 < K_4(468.438103)` + 二分中 `assert val < 0`，"最小"未被独立认证 —— 轻微超出证书的措辞）。

### 3.3 24658308 的架构："整数模上的确定性递推"

- **状态**：`(P, m)`，`P` = 合格素数前缀，`m = q_0 m_0` = **实际整数外模数**；递推 `u' ≥ R_p u_m + (R_p−1) l_{mp}`、`l' ≥ min{1, R_p l_m + (R_p−1) u_{mp}}`、`R_p = (1−g_p)^{−1}`（式 (3.9)），配 `(1−l)MV_P/φ(m) ≤ S(P,m) ≤ (1+u)MV_P/φ(m)`；`log m > L/2` 时取 `l = 1, u = ∞`。
- **与经典连续 Buchstab / 线性筛的差别**（子代理的精确结论）：线性筛的 `f` 是**最坏情况**包络；这里对**具体** Buchstab 权逐步计算相对模型质量的偏差 `(u,l)`，并把**已认证的级数误差**计入停止规则（下界候选只有在扣掉误差后仍为正才保留）——**在有限区间内可以优于 `f`**；但 Prop 3.3 证明半直线上仍被 `(F,f)` 夹住，**渐近上零优势**。
- **row / internal box / margin**：row = 闭区间 `[λ,Λ] ⊂ [42.83,200]` + 四个精确十进制 `(a,b,ϱ,d)` + 两套网格；internal box = 把 row 再切成 `H/A ≤ ς` 的子区间，**每 box 一次 slab sweep**，各 box 的终端数组逐点取最大构成 row 的包络；margin `μ = 1 − O − S`（`O` = 普通和的总损失上界，`S` = 切换扣减的总上界，**行均匀**）。关键技巧（§7.9）：`+½(Δ(aL)+τ_N)` 在普通界与切换界中**对同一 `L` 精确抵消**，故 `O`、`S` 可在不同 `L` 处取到。
- **Table 4（我方核实）**：七行 `[42.83,45] [45,48] [48,53] [53,60] [60,80] [80,120] [120,200]`，boxes `13+9, 17+11, 25+17, 32+21, 15+10, 21+14, 26+18` = **249**（普通 149 + 切换 100）；**最小 margin = `0.008138695163`**（第一行 `O ≤ 0.837049172196`、`S ≤ 0.154812132641`）。
- **`4·10^{18} ≤ N < e^{42.83}` 不存在**：`log(4·10^{18}) = 42.8328260350… > 42.83`（两区间重叠）。
- **GRH 的进入点**：半直线显式公式导子 `f_0 ≤ N`；§6 `log f_0 < 3L/4`；§7 `log f ≤ L/2 + 200`。取用 Lean GRH 的原句：`main.tex:91` "It rests on the formal proof of GRH, written in Lean by Levent Alpöge with Claude and announced on 20 November 2026"；`main.tex:99` "**We did not run a second proof checker (kernel) on these builds, and we did not audit the whole proof.**"；相关构建日志与 axiom 输出**不在压缩包内**（`CLAIMS.md:3, 38–39`）。

### 3.4 证书审计（子代理实际运行 + 独立复算）

**原样运行**：❌ 全部 `ModuleNotFoundError: No module named 'flint'`（本机无 flint/numba；`run_all.sh` 还硬性要求 `python-flint == 0.9.0` 并拒绝 `-O`）。**未安装任何包**（子代理守则）。
**完整性**：24658308 的 `anc/SHA256SUMS`（17 源 + 8 输出）**26 项全部匹配**；24658309 的 `SHA256SUMS` **不覆盖 `out/`**。

**子代理的独立复算（自己的代码、自己的算术，⚫）**：

| 复算对象 | 结果 |
|---|---|
| 七行 / 249 boxes / 七个 margin / 最小 margin `0.008138695163` | ✅ 全部与存档输出、论文 Table 4 一致（精确 `Fraction`） |
| `[200, 468.438103]` 整条证书（60 位 `Decimal` 重写 `finite_weights`/`cap_options`/`fee_vectors`/`capped_head`/`step`/`table`/`medium_integral`） | ✅ **逐位复现**：2472 / 3079 slab、各 37 次 head entry、`D_0 = 278637908`、`U_S = 120391711377`、medium half-charge `0.7812385708540292`、triple surface `1.084746174096976`、ordinary `2.3160308278377339`、switched `2.2965430744295992`、elementary `0.001107773536579197`、**margin `0.01837997987155553`**（63.9 s） |
| 半直线证书（Romberg 求积替代 `acb.integral`） | ✅ **逐位复现**：`d_1 = 0.00012107672212159`、`d_2 = 0.0367013087980997`、`O = 3.0115623596186741`、`M = 1.524797197252627`、`S = −2.6128383796343516`、`K_4(468.438102) = −5.972899344587e−10`、`K_4(468.438103) = 8.492085903150e−10`、`K_6(640) = 0.0574981511346`、以及 `@467/469/500/827.47/4600` 的全部 margin |
| 素数坐标假设 | ✅ `10^8` 以下奇素数 **5,761,454**；`min_p log(u_0/W(p))/(k log p) = 2.106×10^{−4} > 0`（最小富余因子 1.0002107）；解析尾因子 `0.999780019342324939 > k = 0.99978`（若用 `u_0` 坐标则 `< 0.99977`） |
| 零点常数 | ✅ slope `1/12+1/(2√17)+1/20 = 0.2546011458514998200927865643913944223082`（与 `codex_kernel.py` 的 40 位一致）；pole `7/12`；intercept `−0.09378402`（尾界内）；`q=59` 平均 `−0.2971816778` |
| Lemma 7.1（倒数素数偏差）可枚举范围 | ✅ (i)(ii)(iii) 在 `log 10^6 ≤ t ≤ log 10^7` 成立（最小富余 `3.26×10^{−5}`） |
| 7 行的条件 (7.2)、head 导子界、`467a`/`a+2b`/`a+3b`/`1.93²`/`6·468.438103·0.055/1.086` 等算术 | ✅ 全部成立 |
| **未复现** | ❌ 七行的 `O`、`S` 两列本身（`p11_uniform_*` 完整管线：Mertens 双侧表、head options、`2^{−33}` 整数扫描、`SwitchPrice`/`poisson`、moments、`144` 对阈值 × `64` 段）；`trace_slabs` 的逐调用检验；`65`/`384` 个精确有限检查；`p8_crosscheck` |

**`check_revision.py` 检查什么**（子代理逐条读）：`boundary_repair()`（Lemma 5.1 —— 旧的整体切线界 `H(t) ≤ H(1)+(t−1)H'(1)` 在 `t < 1` **为假**：`H(1)+(t_0−1)H'(1) = −0.0499487… < 0 = H(t_0)`）、`input_ranges()`（Schoenfeld 在 `x=3` 失败）、`tail_factor()`、`contour_constants()`、`monotonicity_exponents()`、`table_one/three()`、`trace_slabs()`（对 2472/3079 次调用逐次检验 Lemma A.1 的假设）。

### 3.5 24658313（Lean 4 项目）审计

| 项 | 结论 |
|---|---|
| 陈述 | `Chen.P2 m := m.Prime ∨ ∃ q r, q.Prime ∧ r.Prime ∧ q ≠ r ∧ m = q*r`；`Chen.Represented N := ∃ p m, p.Prime ∧ P2 m ∧ N = p + m`；`Chen.DirichletGRH := ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q), χ.IsPrimitive → ∀ s, 0 < s.re → s.re < 1 → χ.LFunction s = 0 → s.re = 1/2`。**比经典 Chen 更强**（排除 `m = 1` 与 `m = q²`），且该强化在 `WP1_pointwise`（`square_witness`、`positive_bad_triple`、`squarePrimes`）中被实质处理；`200 ≤ Real.log N` 强制 `N ≥ ⌈e^{200}⌉ ≈ 7.2×10^{86}`，无空真 |
| 桥接 | `Unconditional.lean:6-8` `Chen.dirichletGRH := by intro q _ χ hχ s h0 h1 hz; exact LFunction_eq_zero_re_of_isPrimitive q χ hχ s h0 h1 hz`。子代理拉取 GRH 包 `src/Statements.lean` 核对：`PrimitiveDirichletLZerosOnLine` 与 `Chen.DirichletGRH` **逐字等价**，且上游 `LFunction_eq_zero_re` 更强；toolchain / Mathlib `31ce06ea…` / TauCeti `2a9233e5…` 三方一致 |
| 禁用词扫描（⚫ 子代理脚本，剥离嵌套注释与字符串） | 723 文件 / 58,520 行：`sorry` 0、`admit` 0、`axiom` 0、`native_decide` 0、`implemented_by` 0、`extern` 0、`ofReduceBool` 0、`trustCompiler` 0、`skipKernelTC` 0；`unsafe` 1（`WP6_certs/P12PackedBlocks.lean:24` 的 **elaboration 期** `word_value%` 提议器，其产物由 `decide +kernel` 认证）、`opaque` 1（`P12Sweep.lean:74`，kernel 仍受检、等式经 `terminalRow_eq` 暴露）；`set_option` 672 处仅 `maxRecDepth`/`maxHeartbeats`/`exponentiation.threshold`/`Elab.async`；`#print axioms` 173 处、`decide +kernel` 1,328 处 —— **与 VERIFICATION.md 自述完全吻合** |
| 架构 | WP1 点态（1,349 行，无条件）→ WP2 显式公式（6,877 行，全部由 GRH 导出）→ WP3 素数/Mertens 显式界（19,017 行，~130 个 `decide` 认证表）→ WP4 线性筛 + Buchstab + 自适应权（5,837 行）→ WP5 切换/大筛（6,829 行，含**无条件** `sharp_multiplicative_large_sieve` 常数 `X+Q²`）→ WP6 区间算术与认证表（9,772 行）→ WP7 实例化（3,482 行）→ WP8 有限素数表（5,090 行）→ WP9 接线（8 行）。**最终定理除 `Chen.DirichletGRH` 外没有未消解的 `Prop` 前提**（名字级可达性分析 + 手工核对） |
| `[200,468.438103]` 的"不同筛法" | README:62 原文：Lean **直接对真实筛质量用 Buchstab 恒等式**（质量非负 ⟹ 下误差 ≤ 1，`max 0`/`min 1` 截断），取代论文"下权置 0"的规则；更新规则、费用、表扫描、margin 相同。**"This proves that a representation exists, but it does not certify the paper's adaptive weights on this range."** |
| 死分支 | 24 个 `Prop` 接口不在最终定理路径上，含 `FiniteThetaSqrt`（Büthe 有限 θ 估计，11 个站点全是假设、0 个 provider）、`Assembly.lean` 的 `FiniteGoldbach`/`Round3Bound`/`Round4Bound`/`P8Bound`/`P9Panel` 框架、`Sources.lean` 的四个 `*Estimate`。**README:96 披露"None of these unproved hypotheses appear in either theorem above"，静态分析支持** |
| 验证记录 | VERIFICATION.md 极其详尽且诚实：单工程构建 26,267 jobs / 60 min（作者自述，日志不在仓库）；**nanoda 与 leanchecker 跑在"较早的分别构建"产物上**；TauCeti 提交无法从日志确认；nanoda 版本/哈希未记录；`verification/nanoda_check.sh` 自述 "**UNTESTED CLEANED COPY. This file has never been run.**"；leanchecker 不是独立 kernel；两个 kernel 都用大整数快速内建算术而本证明大量依赖它 |
| 可复现性 | **未构建**（子代理按指示不构建）。`SHA256SUMS` 732 项**全部匹配**（⚫） |
| 第三方痕迹 | 两个 GitHub 仓库 **0 star / 0 fork / 0 issue**；无 comparator/challenge 文件（只有 `Unconditional.lean` 的自检 `example`） |

### 3.6 GRH 依赖的公开记录（只读 `curl`）

| 项 | 事实 |
|---|---|
| `leanprover-community/riemann-hypothesis` | 存在；description "Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20) being cleaned up by members of the Lean community"；创建 2026-11-20T14:47Z；Apache-2.0；1,605 stars / 565 forks / 1,045 open issues+PRs |
| commit `9ddcda64e7f405eff4b09da041e7e8f4585011a8` | 存在，签名已验证；Kim Morrison，2026-11-29T04:10Z；树 1,008 entries / **806 个 `.lean`**；README 自述 ~300,000 行代码（477,000 行含注释）；`Challenge.lean`（五定理用 `sorry`，无人 import）+ `comparator.json`（`enable_nanoda: true`） |
| CI | `build.yml` 在该 commit 存在，**明确检查"任一模块报告 `sorry` 即失败"与"五定理公理表恰为 `[propext, Classical.choice, Quot.sound]`"**；该 SHA 上有一次 `success`（2026-11-29T04:13:36Z）。**但 `comparator.yml` 在该 commit 返回 404**，comparator workflow 总共只有 1 次运行（2026-11-26，feature 分支，job 名 "a rehearsal of the judge"） |
| 人工审计 | **无**。`GUIDE.md`："To trust the result, read `Statements.lean`, the five statements of `Main.lean` and the list of axioms"；`REFERENCES.md`：227 条引用中"对照原文确认"仅 **67** 条、"work found, no place given" 117 条；`NOTICE`：Copyright 2026 Anthropic, PBC |
| 间接依赖 | `TauCetiProject/TauCeti`（2,465 个模块被编译）自述 "An AIs-welcome Lean library downstream of Mathlib: **AI handle the implementation and review**, humans write the roadmaps and review rubrics" |
| 另一个版本 | `lsernau/grh-lean@72fead10`（Lean 4.35.0）—— **"another version of the same GRH proof, not a second, independent proof"**（Yu 自述） |

### 3.7 与 Visio-Vanitas K2 的异同；可迁移工具

**相同的机器**：Chen/Halberstam 的 `½` 加权 + 切换原理 + 线性筛 `(F,f)` + Buchstab 迭代 + 显式公式处理级数误差。Yu 的权重（`½` medium 素数、`¼` 有序大素数对、`1/6` 三个大素数）与 K2 的组合学**完全一致**。
**不是新方法**：Prop 3.3 证明其归一化质量被 `(F,f)` 夹住；半直线主项常数由 `f(t_1/a)`、`F((t−u)/a)` 经延迟方程积分得到。作者自己也说 "Neither determinism nor adaptive stopping is new in itself"。
**不触及 1+1 的 No-Go**：Yu 只需要 `½` 权重；我方 `c* = main(A)/main(U) ≈ 0.6556 < 1` 的障碍是关于把 `½` 提到 `1`，**完全不适用**；论文里没有任何指向 1+1 的内容。子代理的判断：**"扣掉已认证级数误差后的截断"不改变主项比值 `c*`**（主项只依赖模型质量），因此不能把 `c*` 推过 1。
**真正不同（且有用）的**：
1. **偏差递推 (3.9)/(6.1)**：`u' ≥ R_p u_m + (R_p−1) l_{mp}`、`l' ≥ min{1, R_p l_m + (R_p−1) u_{mp}}`，把**级数误差**带过 Buchstab 迭代，可在 `2^{−33}`/`2^{−38}` 整数网格上做，天然给出可认证 margin；
2. **Lemma A.1 + Cor A.2**（slab domination + 后缀最小值）：对连续筛坐标做**严格离散化**的模板（向下取整网格 `x_{k+1} ≤ r x_k`、shift `j_k ≥ G x_{k+1}/0.9982`、从高指标向低扫描、在真实坐标前提前输入 head 数组、后缀最小值去掉 head 单调性假设）；
3. **对 `L` 均匀的费用规则**：费用 = `e^{−(1/2−ξ)L} ×`（`ξL` 的非负系数多项式），按 `(1/2−ξ)λ` 与次数比较取端点；
4. **平滑模数密度表**（Chebyshev–Hildebrand 型递推）：让"GRH + **逐模数** `√N log N` 误差"可用（模数个数从 `H` 降到 `d·H`）；
5. **差分权** `w(v) = (1−v/N)_+ − (1−v/√N)_+`（去掉 `L/2` 的平凡零点费用）；
6. **带符号的边界一阶修正** `S = ℓH'(1) − ½H'(D_*) + C_2/(4·467) < −2.61283`（整体切线在 `t < 1` 失效的修补）；
7. **Lemma B.1**（围道高度同时避开 `±γ`）、**Lemma 3.13**（completed residues）、三 resolvent 零点界 `Z(χ) ≤ 0.254602 log f_0 − 0.09378 + 7/12·δ_χ`；
8. **Lean 侧**：`WP6_certs/Enclosure.lean` + `Scalar.lean`（**带证明的外向舍入有理区间算术**，`Scalar.sound` 保证 `decide +kernel` 判的是真实实数不等式）；`P12PackedBlocks`/`P12RefreshBlocks`（"elaboration 提议 + kernel 认证"的大表宏模式）；`SharpLargeSieve`（无条件乘性大筛 `X+Q²`）；`Linear.lean` + Buchstab；`WP3_primes` 的显式 GRH 素数估计 API；认证到 `2·10^8` 的素数/θ/Mertens 表；`Decay` 单调性传播框架。

### 3.8 四级核验阶梯与伪证明特征（Yi Yu）

| 级 | 24658309 | 24658308 | 24658313（Lean） |
|---|---|---|---|
| ① 命题保真 | ✅（GRH 为假设；Corollary 1.2 的 `[42.83,200)` 外部证书明示"not verified in this paper"） | 🟠 Theorem 1.1 无假设，**全部无条件性押在未审计的 Lean GRH 上**（摘要首句强于"条件于 GRH"的含义，但同段披露） | ✅（比经典 Chen 更强且被实质处理；`DirichletGRH` 忠实；桥接强度足够） |
| ② 第三方可复现 | 🟡 原样运行需 `python-flint==0.9.0`；**两段主区间已被我方子代理逐位独立复现** | 🟡 同上 + 七行的 box/margin 核实；**`O,S` 两列未复现** | 🟠 未构建；`SHA256SUMS` 732 项全对；无第三方构建痕迹（0 star/fork/issue） |
| ③ 独立 comparator | 🟠 包内 `REVIEW_of_CODEX_ROUND*` 自标 "not externally reviewed"；外部 AI 审稿报告不在包内 | 🟠 同左；**无一份报告涉及七行** | ❌ 无 comparator/challenge |
| ④ 多独立内核 | ❌（本文无形式化） | ❌ | 🟠 Lean kernel（作者）+ nanoda（自述、不可复现）+ leanchecker（**非独立** kernel） |

**伪证明特征 / 隐藏假设登记**：

| # | 位置 | 类型 | 教训 |
|---|---|---|---|
| **Y1** | 24658308 的"无假设" | 依赖未审计的外部定理 | 形式上成立，实质等价于"GRH 已被证明"。作者自承未跑第二 kernel、未审计；构建日志不在包内。**我方立场**：核验层面看 kernel（社区仓库 + CI），数学层面 🟠 |
| **Y2** | 24658309 v1.3 遗留缺口 | 缺引理 | head 谱费用的折叠界只有一句引用、无引理、无"外模数与 `N` 互素"条件（`main.tex:432–436`）；24658308 已补为 Lemma 3.9 + §6.4 的验证句，但 **24658309 的 corrections 列表未列此项** |
| **Y3** | v0.1 → v1.0 的修正 | 自报实质错误 | "a false global tangent bound"（`H(t) ≤ H(1)+(t−1)H'(1)` 在 `t<1` 为假）、"质量比较假设强于证书所证"、"自适应证书无一般性证明"、"引用范围过宽"（Schoenfeld `x≥3` 实为 `x≥2657`）—— 由外部 AI 审稿人发现。**说明同一作者的同一批证书脚本曾出过实质错误**；修正属真修补（定理与常数不变） |
| **Y4** | 24658309 摘要 vs 定理 | 措辞 | 摘要"keeps GRH as a hypothesis"（忠实）；24658308 摘要首句"We prove that every even integer N ≥ 4…"（同段披露 GRH 来源）。**均未把未证写成已证**，但读者必须读到第二句 |
| **Y5** | 逐模数 GRH | 范围 | 导子 `f_0 ≤ N`（半直线）、`log f_0 < 3L/4`、`log f ≤ L/2+200` —— 是**全部模数**的 GRH，不是有限族。去掉 GRH 则整条链断裂（无条件显式阈值仍是 BJS 的 `exp exp 32.7`） |
| **Y6** | 网格 vs 连续统 | 离散化 | `[200,468.438103]` 有 `trace_slabs` 式逐调用检验；**七行段没有**，只靠 `anchored()`/`certify()` 内的断言。浮点只用于分支选择（`poisson()`、七个 `α`），两支都有效 |
| **Y7** | 死分支 | 文档风险 | chen200 的 24 个 `Prop` 接口（含 Büthe 的 `FiniteThetaSqrt`）不在最终定理路径上；`represented_of_bounded_certificates` 的签名挂着未用的 `FiniteThetaSqrt` 前提。**易被误读为"依赖 Büthe / OHP"** |
| **Y8** | 未运行的验证脚本 | 自承 | `verification/nanoda_check.sh` 第 2 行 "UNTESTED CLEANED COPY. This file has never been run."，却被 VERIFICATION.md 列为复现步骤 |
| **Y9** | "least multiple of 10^{−6}" | 超出证书的措辞 | 代码只保证 `K_4(468.438102) < 0 < K_4(468.438103)` 与二分中的符号断言，未独立证明"最小" |

**下一步应当独立重算的三件事**（子代理建议，主 Agent 采纳）：
1. 在 `python-flint==0.9.0`（+ Numba）沙箱里跑 24658308 的 `anc/run_all.sh`，逐字节 diff `out/*.txt`，重点是七行的 `O, S` 与 `check_revision.py` 的逐调用 slab 追踪；
2. 独立重写 §7 管线最脆弱的两块：`p11_uniform_primes.envelopes()`（`e^{16}` 以下的双侧 Mertens 表，因为 `z` 小到 `e^{4.32}`）与 `SwitchPrice`/`poisson`（七个 `α`、Poisson 常数、moments、"两种乘积取最小"），并对 §7.9 的 `±½(Δ(aL)+τ_N)` 精确抵消做符号级核对；
3. 对纯证明部分做第三方审读：Lemma 3.9（fold）、Lemma A.1/Cor A.2、Lemma 7.6/7.7、Prop 5.2 的单调性记账；**并且**把 Yu 的"确定性递推 + 偏差数组 + 非负截断"移植到 K2 的 `quadAbstractBalance` 锥里，用 `parity_auditor.py` 扫一遍 `c*`（先验判断：不会改变主项比值，但"扣掉已认证级数误差后的截断"是一个新的可量化自由度）。

---

## 4. Part III：Lichtman 素数区间精确分割对 T_2 的数值效果（⚫）

### 4.1 设定（与 Wave 4A 逐字一致的约定）

`T_2` 的 `(d,j)` 写法（本轮核对，⚫）：`T_2 = Σ_{d<N/K,(d,N)=1} μ(d) Σ_{K<j<N/d,(j,dN)=1} μ²(j) Λ(N−dj) log(j/K) + R_2`，
`R_2` = `m` 与 `N` 不互素的项（`O(π(N))` 项，含 `m′=1` 的 `log K`）。与直接写法在浮点精度内相等（`N ≤ 2×10⁵` 误差 `≤ 2.8×10⁻⁹`）。
> **对 Wave 4A §0 标题公式的更正**：`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md` TL;DR 第 1 行写的
> `T2 = Σ_{d<N/K}μ(d)Σ_{j<N/d,(j,d)=1}μ²(j)Λ(N−dj)log(jd/K)` **应读作** `Σ_{d<N/K}μ(d)Σ_{K<j<N/d}μ²(j)Λ(N−dj)log(j/K) + R_2`
> （下截断 `j > K`、对数 `log(j/K)`）。`wave4a_z_structure.py` 内部用的是正确约定（其恒等式误差 `≤ 3×10⁻⁹`），**只有 TL;DR 的文字写法有误**；按标题写法算出的值与直接值相差 `−1.05×10⁴`（`N=10⁴`）到 `−3.05×10⁵`（`N=2×10⁵`）。记入 §6 的更正登记。

Lichtman 的分割：`P_i = (e^{λ_i}, e^{2λ_i}]`，`λ_{i+1} = 2λ_i`（规范分割 `L(c=0.5)`：`λ_1 = (log 2)/2`），把 `(2, X]` 覆盖；对照分割 `U(J)`：在 log 尺度上等分 `J` 段。
"成功区间" = `P_i` 中含 `j` 的某个素因子；**典型** = 成功区间数 `S(j) ≥ 3k`；其余为**例外**。

### 4.2 典型性条件是渐近的（表 5、表 6）

| `X` | 分割 | `J` | 平方自由数 | `E[ω]` | `E[S]` 实测 | `Σp_i` | `p̄` | `ρ(S<3)` 实测 | Bin 启发式 | `ρ(S<6)` 实测 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10⁴ | `L(c=0.5)` | 5 | 6,082 | 2.247 | 1.980 | 1.926 | 0.385 | 0.762 | 0.708 | 1.000 |
| 10⁵ | `L(c=0.5)` | 6 | 60,793 | 2.448 | 2.192 | 2.207 | 0.368 | 0.662 | 0.611 | 1.000 |
| 10⁶ | `L(c=0.5)` | 6 | 607,925 | 2.616 | 2.345 | 2.207 | 0.368 | 0.581 | 0.611 | 1.000 |
| 5×10⁶ | `L(c=0.5)` | 6 | 3,039,632 | 2.719 | 2.387 | 2.207 | 0.368 | 0.567 | 0.611 | 1.000 |
| 10⁵ | `U(J=12)` | 12 | 60,793 | 2.448 | 1.999 | 1.898 | 0.158 | 0.759 | 0.707 | 1.000 |
| 5×10⁶ | `U(J=12)` | 12 | 3,039,632 | 2.719 | 2.191 | 2.108 | 0.176 | 0.656 | 0.645 | 0.990 |

**读法**：规范分割在可计算规模上只有 `J = 5–6` 个区间，且 `S(n) ≤ ω(n) ≈ 2.4–3`（硬上界）；`k = 1` 时"≥3 个成功区间"已是抛硬币（例外密度 0.57–0.92），`k = 2` 时**全部**是例外。
加细到 `J = 12` 也无济于事（`E[S] ≈ 1.8–2.2`，例外密度仍 0.66–0.83）。按 `Bin(J, ½)` 启发式，例外密度 `< 1%` 需要 `J ≥ 14`（k=1）即 `X ≳ 2^{8192}`、`J ≥ 22`（k=2）即 `X ≳ 2^{2^{21}}`。
**Lichtman 的典型/例外二分在 `T_2` 的可计算范围内是空的**（它的效力是 `log log X ≫ 3k` 的渐近事实）。

### 4.3 例外集不稀疏，且 ℓ¹ 质量远超 25% 余量（表 2、表 4）

| `N` | `K` | 分割 | `T_2/𝔖N` | `ρ_exc` | `T2_exc` | `\|T2_exc\|/𝔖N` | `\|T2_exc\|/σ₂` | `ℓ¹_exc/(¼𝔖N)` | `(T_2−𝔖N)/(¼𝔖N)` 总比值 | 典型贡献 | 例外贡献 |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10⁴ | 300 | `L(c=0.5)`,k=1 | 0.7290 | 0.918 | 11,629.4 | 0.617 | 16.2 | 5.05 | −1.084 | +0.451 | +2.465 |
| 3×10⁴ | 500 | `U(J=12)`,k=1 | 0.6739 | 0.953 | 69,995.1 | 0.619 | 41.8 | 3.30 | −1.304 | +0.223 | +2.473 |
| 10⁵ | 800 | `L(c=0.5)`,k=1 | 0.8876 | 0.872 | 100,620.1 | 0.553 | 24.8 | 8.55 | −0.450 | +1.338 | +2.212 |
| 2×10⁵ | 1200 | `U(J=12)`,k=1 | 0.9216 | 0.795 | 169,753.1 | 0.475 | 26.4 | 8.58 | −0.314 | +1.788 | +1.899 |

**读法**：(i) 例外集的带符号贡献 `|T2_exc| ≈ (0.47–0.67)·𝔖N` **已超过 `0.25·𝔖N` 的余量**（`O5 ⇔ T_2 − E[T_2] ≤ 0.25𝔖N`）；
(ii) 用"筛法正性"给例外集上界要付 ℓ¹ 质量，是余量的 **3.3–9.3 倍**；`ℓ²` 范数下例外集是自然涨落尺度 `σ₂` 的 **14–51 倍**；
(iii) 典型部分即使全部消去也不够（典型贡献 `+0.45…+1.79` × 余量，例外贡献 `+1.9…+2.7` × 余量）。
⇒ **例外集必须用带幂节省的估计处理，筛法正性不够**；而 Lichtman 的引理 4.1 类比（例外对由筛法处理）在 `T_2` 上没有对应的"免费"结构。

### 4.4 典型部分经 Ramaré 抽取后是超 BV 的 Type-II（表 3）

对典型 `j` 从每个成功区间抽一个素因子 `q | j`，`T_2^{typ}` 精确重组为 `Σ_q Σ_m α_q β_m Λ(N − d·q·m)`（恒等式核对到 `4.5×10^{−13}`，`N=10⁴`；`1.3×10^{−9}`，`N=2×10⁵`）。
取对筛法最有利的 `q = P⁺(j)`（模数最小），`θ = log(dq)/log N`：

| `N` | 分割 | 典型项数 | 全体 `θ>1/2` 的 ℓ¹ 占比 | 典型中 `θ>1/2` | 典型中 `θ₂ = log(dq₁q₂)/log N > 1/2` |
|---:|---|---:|---:|---:|---:|
| 10⁴ | `L(c=0.5)` | 137 | 0.872 | 0.722 | 1.000 |
| 10⁴ | `U(J=12)` | 233 | — | 0.552 | 1.000 |
| 10⁵ | `L(c=0.5)` | — | 0.844 | 0.729 | 0.998 |
| 2×10⁵ | `U(J=12)` | 6,584 | 0.844 | 0.586 | 0.997 |

**读法**：BV 只给到 `θ ≤ 1/2`；典型部分经 Ramaré 抽取后，**模数水平超过 1/2 的 ℓ¹ 质量占 0.55–0.73**（全体 0.84–0.87），
而行列式法的自然模数 `d·q₁q₂` 在典型部分中 `θ₂ > 1/2` 的占比 **≥ 0.996**。
即：Lichtman 的"抽素因子"步骤把 `T_2` 的典型部分**精确地变成奇偶障碍所禁止的 Type-II（Λ 在双线性型上）**，
且所需分布水平远超 BV —— 与 Wave 4A §3.4 的定性结论一致，现在有了定量版本。

### 4.5 结论

**E16（新增死路）**：「Lichtman 2611.28392 的『素数区间精确分割 + 典型/例外二分』能给 `T_2` 带来节省」。
撞墙点（精确）：(i) 典型性条件是 `log log X ≫ 3k` 的渐近事实，可计算规模上例外集占 57–92%（k=1）或 100%（k=2）；
(ii) 例外集的 ℓ¹ 质量是 25% 余量的 3.3–9.3 倍，筛法正性不够；
(iii) 典型部分经 Ramaré 抽取后是 `Σ_q Σ_m α_q β_m Λ(N−dqm)`，模数水平 `θ > 1/2` 的 ℓ¹ 质量占 0.55–0.73、`θ₂ > 1/2` 占 ≥ 0.996 —— Type-II。
复活条件：需要"长度 `N^{1/2+δ}`、移位 `≈ N`、模数 `≈ √N`"的一致 Möbius–Λ 相关（Wave 2B 的 M2 判据 / Wave 4A 的单侧版本），或与 `> 1/2` 水平 Type-II 估计匹配的**新分割**；这与 1+1 本身同难度。

**两个意外（对 Wave 4A 的补充观察）**：
1. **`T_2` 在任何分割之前就已超 BV**：全体 ℓ¹ 质量中 `θ = log(d·P⁺(j))/log N > 1/2` 占 **84–87%**，`θ ∈ [3/4, 1]` 占 **43–46%**。
   也就是说"被排除的半素数"这一侧从一开始就需要超平方根水平的分布输入 —— 这与 Zhu–Chan 程序把价格从 8 压到 6.7578（`T_eff = 0.5919`）是同一件事的两个侧面。
2. **`T_2/𝔖N` 实测 0.67–0.92**（`N = 10⁴…2×10⁵`），`E[T_2] = 𝔖N` 只是粗略期望；单侧目标 `T_2 − E[T_2] ≤ 0.25·𝔖N` 的余量因此本身带有 `O(0.1)` 量级的模型不确定性（不影响负面结论：例外侧贡献是余量的 1.9–2.7 倍，ℓ¹ 代价 3.3–9.3 倍）。

**本轮原型自身的两处教训（记入 §6 的 P30–P33）**：平方自由启发式必须用 `P(p | n) = 1/(p+1)`（用一般整数 Mertens 会把 `E[S]` 高估 15–60%）；多项式筛在 `r(n) = 0` 处 `while m % p == 0` 会死循环（本轮卡住 20 分钟）；`F_q[t]` 的 `μ` 对非平方自由必须取 0（否则每个 `r` 的 `Σ_c μ(r+c)` 偏 ±1，见 §5.2 末）。

---

## 5. Part IV：ZT-3 Euler 因子刚性判据 与 ZT-1 Stickelberger–Weil 分层原型（⚫）

### 5.1 ZT-3 · Euler 因子刚性判据（EFRT）原型（`wave5a_zt3_efrt.py`，⚫）

**判据的精确形式**。对乘性候选 `μ*` 与特征 `χ`，`L(s,χ)·Σ μ*(n)χ(n)n^{−s}` 的系数是 `c(n) = χ(n)·g(n)`，`g = μ* * 1`。
故 `μ* = μ ⟺ g = δ ⟺` 每个 Euler 因子刚性（`μ*(p) = −1`、`μ*(p^e) = 0 (e ≥ 2)`）。对"在素数集 `F` 上翻号"的伪 Möbius，`g(n) = 2^{ω_F(n)}·1_{n∈⟨F⟩}`（`F`-光滑整数），`h := μ*/μ = (−1)^{ω_F}`。
**最小刚性见证 = `min F`** —— 单个见证即可证伪。

**表 1：EFRT 指标 vs 线性信息指标**（同一 `(N,K)`、与 `wave4a_parity_adversary.py` 同口径；`#{g≠0}`、`Σg²` 与"预测"逐位相等）

| `N` | `K` | 模型 | `\|F\|` | 见证 | `#{g≠0}` | `Σg²` | `max\|g\|` | `R_GRH` | `R_I` | `Z*/G` |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30000 | 180 | M0 真 μ | 0 | — | 1 | 1 | 1 | 0.208 | 0.025 | −2.181 |
| 30000 | 180 | M1 翻转(全部) | 1204 | 11 | 1616 | 11645 | 8 | 0.512 | 0.078 | 0.275 |
| 30000 | 180 | **M1′ 翻转(>D)** | 1193 | **167** | 1195 | 4777 | 2 | 0.480 | 0.065 | **4.380** |
| 30000 | 180 | M2 随机 | 1604 | 5 | 3489 | 52545 | 16 | 0.217 | 0.036 | −0.017 |
| 30000 | 180 | M3 `μ²`（不合法） | 3245 | 2 | 29999 | 2154881 | 32 | **9.947** | **3.089** | −0.637 |
| 60000 | 250 | M1′ | 2158 | 257 | 2159 | 8633 | 2 | 0.523 | 0.094 | 5.427 |
| 100000 | 320 | M1′ | 1610 | 389 | 1611 | 6441 | 2 | 1.743 | 0.201 | 2.967 |
| 120000 | 350 | M1′ | 3759 | 347 | 3760 | 15037 | 2 | 0.649 | 0.084 | 6.308 |

**读法**：EFRT 用**一个整数**（`min F`）把 M1′ 与真 μ 分开；而 `R_GRH`、`R_I` 对 M1′ 与真 μ **同量级**（0.48–1.74 vs 0.17–0.21），线性信息看不出差别。
M3（`μ²`）被 `R_GRH ≈ 10–17` 立刻排除（主特征和 `Σμ² ≈ 0.6x`），与 Wave 4A §2.2 一致。

> **对 Wave 4A 的一处文字更正（记入 §6 的 P29）**：`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md` §2.3 定理 4A.3 写 `R_GRH ≤ 0.65`，
> 但其**自身输出文件** `experiments/wave4a_parity_adversary.out` 在 `N = 10⁵, K = 320` 处给出 `R_GRH = 1.743`（TL;DR 第 4 条写的 `≤ 1.8√x·log x` 才是对的）。
> 结论（**绝对常数**的 GRH 级界，因而 M1′ 满足"GRH + Type-I/II"的假设）**不变**，只是常数应读作 `≤ 1.75`。

**表 2：缺陷在 Wave 4A 分解中的可见性（命题 4A.5 的数值核对）**

| `N` | 模型 | `ΔT_1` | `2Σ_F Λ(N−p)log p` | 差(`u>1`) | `h` 形式 | `\|h形式−ΔT_1\|` | `ΔT_2` | `ΔT_2/G` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30000 | M1 | 204684.504 | 204684.504 | 0 | 204684.504 | 0 | 15678.81 | 2.507 |
| 30000 | **M1′** | 203739.347 | 203739.347 | 0 | 203739.347 | 0 | **0.0000** | **0.000** |
| 100000 | M1′ | 351194.767 | 351194.767 | 0 | 351194.767 | 5.8e−11 | **0.0000** | **0.000** |
| 120000 | M1′ | 851037.575 | 851037.575 | 0 | 851037.575 | 1.2e−10 | **0.0000** | **0.000** |
| 100000 | M2 随机 | 181825.781 | 181840.780 | −14.999 | 181825.781 | 1.8e−10 | 92225.69 | 2.383 |

**读法**：`ΔT_1 = 2Σ_{p∈F} Λ(N−p) log p` 精确成立（`h` 形式 `Σ_m Λ(N−m)Λ(m′)μ(m)(h(m)−1)` 与之逐位相同）；
**`ΔT_2` 对 M1′ 精确为 0**（`d < D` 无翻转素数、`μ*(k)² = μ²(k)` 吸收翻转）—— 即"Euler 因子刚性"这一代数事实**只控制 `T_1 ≤ 0`，不控制 `T_2`**（命题 4A.5 的精确形式）。

**表 3：`g` 的逐点结构**：`g(n) = 2^{ω_F(n)}1_{n∈⟨F⟩}`、`h(n) = (−1)^{ω_F(n)}` 在全部 `n ≤ N`（3 万 / 10 万 / 12 万）上**逐点零不符**；`min F > D = N/K` 对 M1′ 成立（167 > 166、389 > 312、347 > 342）。

**函数域交叉检验（`q = 3`，`d = 2…6`，`D_K = 3`）**：真 μ 的 `Σ_f μ(f)χ(f)T^{deg f} = 1/L(T,χ)` 是**多项式恒等式**（最大误差 `≤ 5.3×10^{−14}`）；
翻转 `μ*`（在 `F = t^d` 的"Goldbach 不可约元"上取 `+1`）的 Euler 乘积与 `1/L` 的差是 `O(1)`（`2.000–18.000`），**刚性被破坏**；`g = 2^{ω_F}1_{⟨F⟩}` 逐点成立（`g = h` 不符数 0）。与 ℤ 侧完全平行。

**EFRT 能做什么、不能做什么**（诚实说明）：它是**结构判据而非界** —— 排除伪模型、强制任何新工具**显式使用 `1/L(s,χ)` 的结构**（显式公式 / 零点和 / Vaughan 恒等式）；
真 μ 通过 EFRT 只说明 μ 是合法 Möbius，不说明 `Σμ(n)χ(n)` 有界；`1/L(s,χ)` 的临界线零点正是 Wave 4A (D3) 的障碍。

### 5.2 ZT-1 · Stickelberger–Weil 分层（SWS）原型（`wave5a_zt1_stickelberger.py`，⚫）

**(D2)-1 · Stickelberger 恒等式的逐点验证**（精确 `F_p[x]` 算术：`ω` 由 `gcd(f, x^{p^k}−x)`、`disc` 由 Sylvester 结式）：
`p ∈ {5,7,11,13,17,23,31,47,61,101,257,1009,2003,4001}`、次数 2–6（小 p 全度、大 p 每度抽样 120 个），**合计检查 9,772 个首一 `f`（`disc ≠ 0`），不符 0 个**：
`μ(f) = (−1)^{ω(f)} = (−1)^{deg f}·χ₂(disc f)`（等价于 Frobenius 置换符号 `= χ₂(disc)`）。

**(D2)-2 · "固定导数"族 `r + c` 上的 Weil 界**（`Q_r(c) = Res_x(r′, r+c)`，次数 `e = deg r′`）：
`Σ_c μ((r+c) mod p) = s·Σ_c χ₂(Q_r(c))` **逐行精确相等（差 = 0）**；`Q_r` 平方自由且 `e ≥ 2` 时 `|Σχ₂|/((e−1)√p)` 的最大值 = **0.9707 ≤ 1**（Weil 界成立，含 `p = 13, n = 4` 的 0.971）。
**线性情形 `e = 0`（Goldbach 用的 `r = N − x`）退化**：`Q_r ≡ lc(r′)`，`χ₂` 为常数，局部和 `= p`，Weil 界 `(e−1)√p = −√p` 空转 —— **ZT-1 在所需情形没有任何非平凡信息**（与 Wave 4A §5.2 的定性判断一致）。

**(D2)-3 · 桥检验：局部奇偶 vs 全局奇偶**（全局 `μ(r(n))` 由多项式筛到 `y = ⌊R^{1/3}⌋` + 确定性 Miller–Rabin；局部 `μ_loc(n) = μ_{F_p[x]}((r + (n mod p)) mod p) = s·χ₂(Q_r(n mod p))`）

| `r` | `X` | `Σμ(r(n))/X` | `Σλ_y/X` | `Σμ·λ_y/X` | `±1/√X` | 粗糙部分密度（=1 / 素数 / 半素数 / 素数平方） | `μ ≠ λ_y` 密度 | 局部平均 `Σμ_loc/X`（p=5→97） | 相关系数 `Σμ·μ_loc/X` 的最大绝对值 |
|---|---:|---:|---:|---:|---:|---|---:|---|---:|
| `x²+x+1` | 2×10⁵ | −0.000915 | +0.020880 | −0.571785 | 0.002236 | 0.0525 / 0.8061 / 0.1414 / 0.00003 | 0.8185 | `0` → `±2×10⁻⁵` | 0.00297 |
| `x²−x+2` | 2×10⁵ | −0.000945 | −0.031740 | −0.302415 | 0.002236 | 0.0634 / 0.8157 / 0.1209 / 0.00004 | 0.9084 | `0` → `±2×10⁻⁵` | 0.00323 |
| `x³−x+1` | 5×10³ | −0.035400 | +0.098400 | −0.556200 | 0.014142 | 0.0672 / 0.8018 / 0.1310 / 0 | 0.8186 | `−0.200, +0.143, −0.091, +0.077, −0.059, −0.043, +0.032, −0.021, +0.016, +0.011`（`O(e/√p)`） | 0.0294 |
| `N−x`（N=2×10⁵） | 2×10⁵ | −0.000005 | +0.033295 | −0.373115 | 0.002236 | 0.0775 / 0.7974 / 0.1220 / 0.00306 | 0.8826 | **恒 −1**（读法 B）/ 读法 A 为 `1_{p∤r(n)}` | 0.000005 |

**读法**：
1. 局部平均 `Σμ_loc/X = O(e/√p)`（Weil），随 `p` 衰减符合预期（`x³−x+1`：`0.200 → 0.011`）。
2. **相关系数 `Σμ(r(n))·μ_loc(n)/X` 在误差棒 `±1/√X` 量级内为 0**（`X = 2×10⁵` 时最大 0.003，棒 0.0022；`X = 5×10³` 时最大 0.029，棒 0.014 —— 样本小、个别值达 2 倍棒）。**局部奇偶不含全局奇偶信息。**
3. 读法 A（整数残基 `μ(r(n) mod p) = 1_{p∤r(n)}`）是平凡示性函数，相关系数只是全局平均的平移。
4. **局部–整体鸿沟的精确形式**：`μ(m) = λ_y(m)·(−1)^{Ω(m′)}`，`m′` = `m` 的 `y`-粗糙部分 `∈ {1, 素数, 半素数}`（`y = R^{1/3}`）。
   小素数局部数据 `λ_y` 已携带几乎全部奇偶信息（`Σμ·λ_y/X ≈ 1 − 2·密度(粗糙部分为素数)`：实测 `−0.572` vs 预测 `1 − 2×0.806 = −0.612`）；
   **剩下的"粗糙部分是素数还是半素数"恰是 1+1（陈氏）型判定** —— 没有免费午餐。
5. Goldbach 的 `r = N − x` 是线性的：局部奇偶恒 `−1`（读法 B）/ 恒 `1`（读法 A），Stickelberger 只给常数 `χ₂(1) = 1` —— **ZT-1 在所需情形空转**。

**结论（E17）**：ZT-1 的 ℤ 版（Stickelberger 恒等式 + 固定导数族的 Weil 界）**逐点可验证且无条件成立**，
但 (i) 桥检验为负（局部–整体零相关），(ii) 鸿沟精确落在 `y`-粗糙部分的素性判定上（即 1+1/陈氏型问题本身），(iii) Goldbach 的线性情形使工具**空转**。
这与 Wave 4A §5.2 的撞墙点完全一致，本轮把它从定性判断变成了**可复算的数值事实**。

> **本轮原型自身的一处 bug 与修复（工程教训）**：(D2)-2 的第一版把"非平方自由成员"上的局部 `μ` 算成 `±1`（应为 0），导致恒等式出现
> `差 = #roots(Q_r in F_p)`（1 或 2）的假不符；修正 `mu_ff`（`gcd(f, f′)` 次数 > 0 ⟹ 0）后**全部行差 = 0**。最终 `.out` 为修正版。

---

## 6. 本轮新增死路与伪证明特征（已同步写入 `DEAD_ENDS_AND_EXPLORATIONS.md` §13）

本轮新增（完整表格见 `DEAD_ENDS_AND_EXPLORATIONS.md` §13）：

**新增死路**
- **E15** Zhu–Chan 架构（`d − k·log(1/b)`）推到 1+1 —— `k log(1/b)` 发散 + 自身结构上界 `T_* = 233/384`、`L = 1/4` ⟹ `a ≳ 1.7274`（⚫ `wave5a_zhu_budget.py`）。
- **E16** Lichtman 素数区间分割给 `T_2` 带来节省 —— 典型性渐近（例外密度 0.57–0.92）、例外 ℓ¹ 质量是余量的 3.3–9.3 倍、典型部分化为超 BV 的 Type-II（`θ₂ > 1/2` 占 ≥ 0.996）（⚫ `wave5a_t2_partition.py`）。
- **E17** ZT-1 Stickelberger–Weil 分层作为 ℤ 奇偶工具 —— 局部–整体桥的相关系数 `≈ 0`，Goldbach 线性情形 `disc = 1` 退化（⚫ `wave5a_zt1_stickelberger.py`，见 §5）。
- **E18** Yi Yu 的确定性权/整数模递推是"新方法" —— 半直线上被线性筛 `(F,f)` 夹住，渐近零优势，不改变 `c*`。
- **E19** Alpöge–Claude 的 Lean GRH 证明作为无条件输入 —— comparator 未在 pin 的 commit 上运行、无人工数学审计、依赖自述"AI review"的 TauCeti。
- **E20 / E21**（工程教训）长路径构建 Mathlib 工程（`MAX_PATH`）；Git for Windows 的 MinGW 缺 `libubsan`。

**新增伪证明特征**：**P21**（把 `a* = 1.742262` 当普适上界）、**P22**（把 Zhu 的部分形式化当作标题指数的形式化）、**P23**（把 Chan 框架当已验证文献）、
**P24**（把 Yi Yu 的"无假设"读作不依赖 GRH）、**P25**（把 chen200 死分支接口当最终定理前提）、**P26**（"least multiple of 10^{−6}"超出证书）、**P27**（证书依赖版本）、
**P28**（**更正 Wave 4A §0 TL;DR 的 `T_2` 标题公式**：应为 `Σ_{d<N/K}μ(d)Σ_{K<j<N/d}μ²(j)Λ(N−dj)log(j/K) + R_2`，脚本内部约定正确）、
**P29**（**更正 Wave 4A §2.3 的 `R_GRH ≤ 0.65`**：其自身输出文件在 `N=10⁵` 处为 `1.743`；结论不变）、
**P30**（逐点乘积与 Dirichlet 卷积混同：`(μ·h)*1 ≠ h·(μ*1)`）、**P31**（Lichtman 型典型性的规模陷阱：数值失败不能反驳渐近方法）、
**P32**（平方自由启发式归一化 `P(p|n) = 1/(p+1)`）、**P33**（多项式筛 / 多项式 μ 的实现陷阱：`r(n)=0` 死循环、`ω` 的 Möbius 反演、非平方自由必须取 0）。

---

## 6'. 本轮产出清单

| 文件 | 内容 | 运行时 |
|---|---|---:|
| `explorations/WAVE5A_ZENODO_AUDIT_AND_T2_TOOLS.md` | 本文件（审计 + 实验 + 死路） | — |
| `explorations/scripts/wave5a_zhu_budget.py` → `experiments/wave5a_zhu_budget.out` | Zhu 1+a ↔ Track A 预算换算、表 1 一致性检验、端点符号独立复算、结构上界 | 秒级 |
| `explorations/scripts/wave5a_t2_partition.py` → `experiments/wave5a_t2_partition.out` | T_2 公式核对 + Lichtman 分割典型/例外 + Ramaré 抽取水平 + 单侧目标拆分（292 行输出） | 47 s |
| `explorations/scripts/wave5a_zt3_efrt.py` → `experiments/wave5a_zt3_efrt.out` | ZT-3 Euler 因子刚性判据原型（ℤ + 函数域，111 行输出） | 19 s |
| `explorations/scripts/wave5a_zt1_stickelberger.py` → `experiments/wave5a_zt1_stickelberger.out` | ZT-1 Stickelberger–Weil 分层 + 桥检验（213 行输出） | 26 s |
| `explorations/DEAD_ENDS_AND_EXPLORATIONS.md` §13 | E15–E21、P21–P33（**追加**，原 74,958 字节前缀 SHA-256 不变，ReadOnly 属性已恢复） | — |
| Attempt `work/zenodo/` | 7 个 Zenodo 记录的元数据 JSON + 全部附件（各自独立目录）；`work/audit_yu_lean/`、`work/audit_yu_papers/`（子代理脚本）；`work/zhu_cert_logs/`（证书 12 组日志）；`C:/temp/zl/`（Lean 构建，短路径） | — |

---

## 7. 复现

```bash
cd D:/hajimi/research_hub/experiments
python ../explorations/scripts/wave5a_zhu_budget.py        # ① Zhu 1+a ↔ Track A 预算换算（秒级）
python ../explorations/scripts/wave5a_t2_partition.py      # ② T_2 × Lichtman 素数区间分割（约 1 分钟）
python ../explorations/scripts/wave5a_zt3_efrt.py          # ③ ZT-3 Euler 因子刚性判据原型（约 1 分钟）
python ../explorations/scripts/wave5a_zt1_stickelberger.py # ④ ZT-1 Stickelberger–Weil 分层与桥检验（约 1 分钟）
```

全部脚本**只依赖 Python 标准库**（`wave5a_zhu_budget.py` 另以 `importlib` 载入 `research_hub/tools/parity_auditor.py` 的认证包络）。输出：`experiments/wave5a_*.out`。

Zenodo 归档的独立复算（本 Attempt 的 `work/zenodo/` 下）：
- 纯标准库：`python -I -B <release>/check_examples.py <tex 目录>`；`python -I -B <release>/check_printed_endpoint.py <tex 目录> [--negative-control endpoint|coefficient]`
- 完整证书：独立 venv（`uv venv --python 3.11`；`numpy==2.3.5`、`python-flint==0.9.0`）+ 两个第三方 ZIP（SHA-256 校验）+ `g++ -std=c++20`（**需 `libubsan`**，本机 MinGW 缺失，`feedback-tables` 组仅在链接阶段失败）
- Lean：`cd lean && lake exe cache get && LEAN_NUM_THREADS=4 lake -K jobs=4 build Checked`（**必须放在短路径**，否则 Mathlib 的长模块名 `.olean.hash` 写入失败）

---

## 8. 参考文献

**本轮抓取 / 核对**
- W. Zhu, *Theorem (1+1.73307428661835795213) on the Goldbach Conjecture*, Zenodo 24653682（2026-11-29）：<https://zenodo.org/records/24653682>
- S. Chan, *Theorem (1+1.75) on the Goldbach Conjecture*, aiXiv:261111.000001（v1.0, 2026-11）；数值补充 Zenodo 23755453；October 档案 `UyNewNas/chen-imbalanced-semiprimes` release v2026.10.10
- Y. Yu, Zenodo 24658309 / 24658308 / 24658313（2026-11-29）；仓库 `yy5652-hash/chen-1plus2-grh`、`yy5652-hash/chen200-lean`
- Li–Shen (Our Proof Project), *The global 1+2 Goldbach conjecture*, Zenodo 24603388（2026-11-27）
- `leanprover-community/riemann-hypothesis` @ `9ddcda64`（L. Alpöge with Claude，2026-11-20 公告；Apache-2.0）；`TauCetiProject/TauCeti` @ `2a9233e5`
- A. Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n²+1*, Forum Math. Pi 14 (2026) e8 = arXiv:2404.04239v3（Lemma D/G/H、Thm A/J 逐字核对）
- A. Pascadi, arXiv:2611.34917（Kloosterman fractions，2026-11-25）、arXiv:2511.08445（非交换放大 + 双线性 Kloosterman）、arXiv:2508.14888（GL_n 大筛）—— **新工具候选，待先验检索**
- J. Maynard, *Primes in arithmetic progressions to large moduli II / III*, arXiv:2006.07088 / 2006.08250；J. D. Lichtman, arXiv:2309.08522
- S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions…*, PLMS 114 (2017)；H. Kim, P. Sarnak, JAMS 16 (2003) App. 2
- J. Li, J. Liu, arXiv:2606.05224v2；J. Wu, Acta Arith. 131 (2008)；J.-R. Chen, Sci. Sinica 16 (1973)
- T. Oliveira e Silva, S. Herzog, S. Pardi, Math. Comp. 83 (2014) 2033–2060；M. Bordignon, V. Starichkova, Ramanujan J. 64 (2024)
- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*, arXiv:2611.28392（Wave 4A §3）

**本地交叉引用**
- `TRACK_A_PARITY_BARRIER.md` §H-B（`a* = 1.742262`）、`WAVE3_B13_AND_CENTRAL_ES.md`（B13 硬核 = 双线性 Kloosterman 平方根抵消）、`WAVE4A_Z_PARITY_AND_FF_BRIDGE.md` §2–§5、`WAVE4C_INTEL_AND_1P19_AUDIT.md` §2–§3
- `tools/parity_auditor.py`（Wave 4B）、`DEAD_ENDS_AND_EXPLORATIONS.md` §13
