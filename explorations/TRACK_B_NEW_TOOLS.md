# Track B · 新数学工具发明与原型实验

> 作业：`job_m78_track_b_tools_att_1`（claudecode / **MiniMax-M78 (max)**）· 2026-11-29
> 契约：`contract_rev=3` · 目标：次要目标「发明新的数学工具」
> 铁律遵守：每个方向构想前先做全网先验检索（arXiv / MathOverflow / GitHub / Lean 生态），结果见 §1；
> 吸收 Visio-Vanitas `buchstab-switching` `origin/feat/k2-pure-grh-v436 @ e30b263`（K2 v2，纯 GRH 1+2）
> 的形式化技巧（9.95M 素数内核筛、East/West Track 桥接、LP 射线证书、停止树最大权）；
> 规避山东大学（李嘉旻–刘建亚）路线。
> 死路与反例全部记入 `DEAD_ENDS_AND_EXPLORATIONS.md`。

---

## 0. 摘要（TL;DR）

本轮提出并原型验证了 **4 个新数学工具构想**（前 3 个为数学工具，第 4 个为形式化工程工具），
全部带 Python 玩具数值实验（纯标准库、精确有理数、零浮点），其中一个附带 **Lean 内核 `decide` 证书并已通过 `lean` 编译**。

| 编号 | 工具 | 一句话 | 原型关键数字 | 结论 |
|---|---|---|---|---|
| **TB-1** | **FSS 有限单纯形筛**（Finite Simplex Sieve） | 把陈氏切换写成有限维精确有理数 LP，输出「奇偶预算」σ\* | 复现 K2 认证余量 0.0057（K2：0.0056）；LP 最优 = 常权 ½；1+1 需 σ₂ < **0.0246**（奇偶下限是 2） | **可量化的奇偶障碍**：双筛架构需要「渐近筛级」上界，差 40 倍 |
| **TB-2** | **FFSS 函数域切换沙盒**（Function-Field Switching Sandbox） | 在 F_q[t] 里**精确**跑 K2 式切换，那里的 1+1 是定理（可作 ground truth） | 54 个样本恒等式全部成立；σ₂^{real}≈1.38–1.52；σ₂\* 随尺度降到 0.047 | 切换架构在函数域同样被「切换半素数和」压垮；Frobenius 路线提供 σ=1 |
| **TB-3** | **ADG 反对角 Gowers 诊断** | 严格证明 Gowers 范数对「二点反对角」盲，并给出可计算的判据 | U² 判据对素数**空转 m^{1/4} 倍**（4.72 → 6.68，m=1009→4001）；λ 的 U² 超出随机 0.94，素数 6.9–18.9 | 加性组合**不可能**给出逐点 1+1；只对例外集有（非平凡）意义 |
| **TB-4** | **CEL 可判定包络格**（Certified Envelope Lattice） | 算术函数包络做成格 + 证书编译器，直接吐出 Lean `decide` 项 | `lean CEL_Demo.lean` 退出码 0，4 条定理公理仅 `[propext]` | 可复用的形式化基础设施（对应 INDEX 的 T8） |

**一句话结论**：本轮没有找到绕过奇偶障碍的正面工具，但把「奇偶障碍」从定性口号变成了
**可计算、有理数精确、可用 Lean 内核核验的工程量**（σ\*），并给出了三条**可执行的负面判据**，
可以直接为 Track A / 后续 Track B 省掉三类注定失败的路线（符号切换权、Gowers 逐点、朴素双筛）。

---

## 1. 先验检索记录（Prior-Art Search Gate）

> 检索时间 2026-11-29（WebSearch）。证据等级沿用 `INDEX.md` 约定。
> ⚠️ 检索摘要由检索工具生成，**未逐篇通读原文**；凡要引用请先打开链接核对。

| # | 方向 | 检索到的最相关结果 | 对构想的影响 |
|---|---|---|---|
| S1 | Buchstab 恒等式的新迭代规则 | Runbo Li《A note on variants of Buchstab's identity》[arXiv:2504.07974](https://arxiv.org/abs/2504.07974)（🟡，推广 Brady 2017 博士论文的迭代规则，二项式恒等式 1−(k−1)/k·C(n,1)+…=∏(1−n/j)）；Weingartner [arXiv:2607.21883](https://arxiv.org/abs/2607.21883)（INDEX T11） | 「新 Buchstab 迭代」已有主攻方向 → 本轮**不**重复造轮子，改做「切换的 LP 化」 |
| S2 | 非对称/高阶筛权 + 陈氏切换 | Matomäki–Zuniga Alterman《Weighted sieves with switching》[arXiv:2405.19063](https://arxiv.org/abs/2405.19063)（🟢 MPCPS 2025，p+P₃，分布水平 ≥0.267）；Runbo Li [arXiv:2405.05727](https://arxiv.org/abs/2405.05727)（D₁,₂≥1.9728）、[arXiv:2309.03218](https://arxiv.org/html/2309.03218v1)；Grimmelt–Teräväinen [arXiv:2508.16400](https://arxiv.science/abs/2508.16400) | 「加权切换」本身是活跃领域 → TB-1 的定位改为**诊断/预算工具**而非新筛界 |
| S3 | 符号化（Liouville）切换权 | Friedlander–Iwaniec《Using a parity-sensitive sieve…》PNAS 1997（[PMC19742](https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/)，🟢）；Friedlander–Iwaniec《Exceptional zeros, sieve parity, Goldbach》ENT 2023（🟢）；Tao《A general parity problem obstruction》（[readpipe](https://readpipe.org/posts/ba5f1944-5b55-45d3-b4ee-95259fabd9c3)，🟢）；**Arneth《PIHR-Goldbach-VIII》[Zenodo 23011093](https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.23011093)（🔴 未评审，自述已证伪「带符号 λ-切换」：三素数胞腔上 Liouville 符号恒定）** | **记入死路**（`DEAD_ENDS_AND_EXPLORATIONS.md` §7.1）；TB-1 改用「slack 参数」而不是符号权 |
| S4 | 筛法作为 LP / SDP | 《A Semidefinite Framework for the Sieve》[arXiv:2112.02722](https://arxiv-vanity.com/papers/2112.02722)（🟡，把线性筛框架当作 baseline，指出「一般无法高效验证一组筛权确实给出有效不等式」） | 直接先验。TB-1 的差异点：**有限维、有理数精确、以已认证 1+2 常数标定、输出奇偶预算** |
| S5 | Type-II 必要性 | Ford–Maynard [arXiv:2407.14368](https://arxiv.org/abs/2407.14368)（🟢，107 页）；Huang–Li [arXiv:2005.03811](https://arxiv.org/html/2005.03811)；Lichtman [arXiv:2309.08522](https://arxiv.org/abs/2309.08522) | TB-1 把「需要多少 Type-II」变成数字 σ\*（§2.3 命题 FSS-3） |
| S6 | 函数域哥德巴赫 | Effinger–Hayes 1991（🟢，**三素数**问题完全解决）；Bender–Pollack [arXiv:0912.1702](https://arxiv.org/pdf/0912.1702v1)（🟡，q 大时二元成立，**固定 q 仍 open**）；**Sawin–Shusterman [arXiv:1808.04001](https://arxiv.org/html/1808.04001)（🟢 Annals 2022，Remark 1.2：同时解决函数域 Goldbach，奇偶障碍由 Frobenius/étale 上同调移除）**；char 2 反例 t²+t+α；[MO 43434](https://mathoverflow.net/q/43434) | **纠正了我最初的错误假设**（见 `DEAD_ENDS_AND_EXPLORATIONS.md` §7.4）；TB-2 定位为「架构沙盒」而非新证明 |
| S7 | Gowers 范数 / 结构-随机 / 转换 | Gowers [arXiv:0811.3103](https://ar5iv.labs.arxiv.org/html/0811.3103)（🟢）；Green–Tao 转换原理；Gowers 范数百科条目 | **未检索到任何「用 Gowers 范数处理二元哥德巴赫」的成果** → TB-3 做成「诊断 + 障碍定理」 |
| S8 | Buchstab 方程的谱 | [MSE 3438793](https://math.stackexchange.com/questions/3438793)（Laplace 变换 L(ω)(λ)=exp(E₁(λ))−1）；DDE 特征根文献（arXiv:0801.2869 等） | 「Buchstab 算子谱」已有自然入口 → 本轮**放弃**该方向（避免重复），改做切换 LP |
| S9 | Lean 内核可计算核 / 区间认证 | 本地 `buchstab-switching` K2（`SciHi` 归一化算术、SWAR 素数位掩码 9,950,345 个素数、`decide +kernel`）；`INDEX.md` §2.2 | TB-4 做成**通用格 + 证书编译器**（K2 是逐模块特制） |

---

## 2. TB-1 · FSS 有限单纯形筛（奇偶预算计算器）

### 2.1 动机

Ford–Maynard（🟢 arXiv:2407.14368）把奇偶障碍精确化：**相当宽的 Type-II 范围总是必要的**，
且最优界跳跃式不连续。但文献里没有把这句话变成**可计算、有理数精确**的工程量。
K2 v2 的 East Track 给出 1+2 的全部认证常数（`A−½U ≥ 0.1900 N V(z)`，`½B_ub ≤ 0.185 N V(z)`，
净余量 0.0056），于是可以问一个定量问题：

> **如果把目标从 Ω≤2 换成 Ω≤1（1+1），同一套切换架构需要上界筛的「损失因子」σ 小到多少？**

FSS 就是回答这个问题的有限维 LP。

### 2.2 数学定义

固定偶数 N，L=log N，z=N^{1/11}，y=N^{1/3}（与 K2 East Track 完全相同）。
记 V_N(z)=∏_{p<z,\,p∤N}(1−1/(p−1))，并令

$$\kappa := \lim_{z\to\infty} V_N(z)\,L = 11\,c_V,\qquad c_V = 2e^{-\gamma}\prod_{p\ge 3}\Bigl(1-\frac{1}{p(p-1)}\Bigr)\approx 0.83984 .$$

以 **A-单位**（= N·V_N(z) 的倍数，von Mangoldt 权）度量一切量。把 [1/11,1/3) 切成 M 个有理格
cell_i=[a_i,a_{i+1})，x=log q/log N。模型密度（P NT + Mertens 的一阶项）：

| 项 | 模型值（A-单位） | 推导 |
|---|---|---|
| A-项 | 1 | Σ_{p∈A_N(z)} log p ≈ N V_N(z) |
| U-项（cell i） | Û_i = ∫_{cell_i} dx/x | Σ_{q∈cell_i} 1/φ(q) ≈ log(a_{i+1}/a_i) |
| B-项（cell i） | B̂_i = (1/κ)∫_{cell_i} log(3(1−x))dx/x | 三元组 (q₁,q₂,q₃)，q₁∈cell_i，y≤q₂≤q₃，q₁q₂q₃<N 的个数 ≈ (N/L)∫log(3(1−x))dx/x；每个命中素数贡献 von Mangoldt 权 1 |
| 半素数切换项（全体） | T̂₂ = (1/κ)∫_{1/11}^{1/2} log((1−x)/x)dx/x | 二元组 (q₁,q₂)，z≤q₁≤q₂，q₁q₂<N 的个数 ≈ (N/L)∫log((1−x)/x)dx/x |

闭式：∫log((1−x)/x)dx/x = −Li₂(x) − ½log²x，∫log(3(1−x))dx/x = log3·log x − Li₂(x)；
Li₂ 用 60 项级数 + 尾项界，log 用 atanh/约化级数 + 尾项界，**全部是有理数区间**（原型里 `Fraction`）。

**损失因子（slack）** σ：上界筛对移位序列 𝒜 只能给出 S(𝒜,w) ≤ σ·(真实密度)·|𝒜|。
线性筛给出 σ = F(s)·(J 修正)，s = log D/log w，F(s)=2e^γ/ω(s) → 2（s→∞）。
**奇偶下限：σ ≥ 2**（Selberg 1949；这是「上界筛数素数」的奇偶障碍本身）。

**切换 LP（K=2 目标）**：变量 u_i,v_i ≥ 0（K2 `VarWeightSwitchingAdmissible` 的可容许性）：

$$u_i+v_i\ge 1\ (i),\qquad u_i+u_j\ge 1\ (i<j),$$

$$\Phi_{2}(\sigma_U,\sigma_B) \;=\; \max_{u,v}\Bigl\{A_0-\varepsilon_0-\sigma_U\sum_i \hat U_i u_i-\sigma_B\sum_i \hat B_i v_i\Bigr\},$$

其中 A₀=0.9986、ε₀=0.0079 取自 K2 v2 认证值（f(s_A) 与 err_L+0.65·err_U）。

**切换 LP（K=1 目标，双筛）**：再加上半素数切换和
Σ_{q₁≤q₂}(w(q₁)+w(q₂))·1[N−q₁q₂ 素数]，约束 w(q₁)+w(q₂) ≥ 1。

> **引理 FSS-0（半素数切换代价是常数）**　对每对出现的 (q₁,q₂) 约束 w(q₁)+w(q₂) ≥ 1，
> 故最小代价恰为该对的质量；取 w≡½ 达到。于是
> $$\Phi_{1}(\sigma_U,\sigma_B,\sigma_2)=\Phi_2(\sigma_U,\sigma_B)-\sigma_2\,\hat T_2 .$$
> （原型第一版曾把权重只放在 w(q₁) 上，**低估 2 倍**——已修正，见 `DEAD_ENDS_AND_EXPLORATIONS.md` §7.7。）

### 2.3 命题（原型数值验证）

* **FSS-1（标定）**　取 (σ_U,σ_B)=(1.2324, 2.9514)，常权剖面 u=v=½ 给出
  Φ₂ = **0.005720**，与 K2 v2 认证净余量 0.0056 一致（差 2%）。
* **FSS-2（常权 LP 最优）**　M=8…12 格上精确有理数单纯形（Bland 规则）求得 LP 最优值 = 0.005720，
  最优解就是 u≡v≡½。**即：在该模型里 K2 的常权选择已是最优，权重工程无法再挤出余量；
  只能靠更锐的解析输入（更小的 σ）。**
* **FSS-3（1+1 的奇偶预算）**　在 K2 标定下
  $$\sigma_2^{*} = \frac{\Phi_2}{\hat T_2} = \frac{0.005720}{0.232249} = \mathbf{0.0246},$$
  即需要把「p+半素数」切换和压到其**真实期望值的 2.5%**——任何上界都 ≥ 真值，故**不可能**。
  若同时把 B 侧与半素数侧都取到理想 sharp（σ_B=σ₂=1），则需 σ_U < **1.0714**；
  奇偶下限 σ≥2 使这两条都不可达。
* **FSS-4（Type-II 注入的定量需求）**　半素数切换质量按首因子尺度分布：
  x₁<1/5 占 **66.3%**，x₁<1/4 占 **85.3%**。但即使在 x₁<1/5 上给「完美 Type-II」（σ_II=1），
  其余部分仍取奇偶下限 σ₂=2，余额为 **−0.30**；σ_II=1 全程也只到 **−0.23**。
  **结论：单靠给半素数侧注入 Type-II，无法在该架构内闭合 1+1。**

### 2.4 与传统筛法 / 圆法 / 文献的差异

| | 经典线性筛 / 陈氏切换 | Ford–Maynard 2407.14368 | arXiv:2112.02722（LP/SDP 筛） | **FSS** |
|---|---|---|---|---|
| 产出 | 筛界常数 | 「Type-II 必要」的定性+不连续性定理 | 凸优化框架本身 | **架构级奇偶预算 σ\*** |
| 形式 | 渐近不等式 | 构造性反例 | 框架 | **有限维精确有理数 LP** |
| 标定 | — | — | 玩具模型（素数独立） | **K2 v2 已认证常数** |
| 用途 | 证明 | 排除路线 | 找新界 | **排除路线 + 指出需要多强的解析输入** |

FSS **不提供任何新的筛界**；它是一个**决策/诊断工具**：给定架构（哪些切换、哪些权剖面）
与一组 slack，输出最优余量与临界 slack。

### 2.5 Python 原型

`research_hub/experiments/fss_parity_budget.py`（纯标准库；`Fraction`；自写两阶段 Bland 单纯形；
log/Li₂/欧拉积常数全部为**带尾项界的有理数区间**）。运行 `python fss_parity_budget.py`，
完整输出见 `experiments/fss_output.txt`：

```
cV = 2 e^-gamma A  in [0.839828783, 0.839845580]      kappa = 11 cV in [9.238117, 9.238301]
model totals: sum U_i = 1.299283 (= log(11/3))   sum b_i = 0.124945   sum t_i = 0.216313
calibration: sigma_U = 1.232372  sigma_B = 2.951374
constant-weight (u=v=1/2) balance = 0.005720   (K2 certified net margin 0.0056)
[K=2] LP optimal balance = 0.005720 ;  u = v = 0.5 (LP optimum - constant weight = 0.000000)
[K=1] T2 = 0.232249  =>  sigma_2* = 0.024629   (sharp sigma_2 = 1 is 40.6x too weak)
sharp-sieve regime (sigma_B = sigma_2 = 1):  sigma_U = 1.00 -> +0.0463 ; 1.05 -> +0.0139 ; 1.10 -> -0.0186
semiprime mass:  x_1 < 1/5 : 66.3% ;  x_1 < 1/4 : 85.3%
```

### 2.6 适用场景与局限

* 适用：评估任何「切换型」筛架构（一步/二步/二次角色反转、变权、双筛）；为 Track A 的
  `frontier-type2-dyadic-matrix`、`vaughan-bilinear` 提供**定量目标值**（需要把哪一段的 σ 压到多少）。
* 局限（必须诚实声明）：(i) 密度是 PNT+Mertens 一阶模型，**不是证明**；
  (ii) slack 标定把 K2 的误差项吸收进 σ_U,σ_B，因此 σ 的绝对值有 ±10% 量级的不确定性，
  但 **σ₂\* 与 1、2 的相对关系（差 40 倍）不受影响**；
  (iii) 未建模素数幂污染、特征和与对角项；(iv) 只处理「上界筛 slack」，不处理下界筛 f(s)。

---

## 3. TB-2 · FFSS 函数域切换沙盒

### 3.1 动机与 ground truth

函数域 F_q[t] 是唯一同时满足以下三条的试验台：

1. **1+1 是定理**（至少在 q 相对次数充分大时）：Sawin–Shusterman（🟢 Annals 2022，
   [arXiv:1808.04001](https://arxiv.org/html/1808.04001) Remark 1.2）在证明 Chowla 时一并解决了
   函数域 Goldbach，**其奇偶障碍由 Frobenius / étale 上同调移除，而不是由筛法移除**；
2. 一切量都是**精确整数**（没有解析输入、没有 GRH、没有 PNT 误差）；
3. 「上界筛能看见什么」是**可枚举**的：把「N−m 是素数」换成「N−m 没有次数 < d_y 的不可约因子」，
   就得到筛法在水平 y 上能给出的上界。

于是可以**测量**切换和的「实际 slack」，并与架构所需 slack 比较：
**σ_2^{real} = P2_rough / P2**，**σ_2\* = bal₂ / P2**。

> ⚠️ 纠正初始假设：函数域**二元** Goldbach 并未被完全解决——Effinger–Hayes 1991 解决的是**三素数**问题；
> 固定 q 的二元情形仍 open（[arXiv:0912.1702](https://arxiv.org/pdf/0912.1702v1)），char 2 有反例 t²+t+α。
> 因此 FFSS 只把「q 较大时已知成立」当作**定性 ground truth**，并对每个样本直接验证 good₁>0。详见 `DEAD_ENDS_AND_EXPLORATIONS.md` §7.4。

### 3.2 数学定义

取 q 为奇素数，N 首一、deg N = n，阈值 dz ≤ dy（按**次数**），z={deg<dz 的不可约元}，y={deg<dy}，n<3·dy：

```
A        = {P 首一不可约, deg P < n : N−P 没有次数 < dz 的不可约因子}
U_Q      = #{P∈A : Q | N−P}                       (Q mid: dz ≤ deg Q < dy)
B        = #{(Q₁,Q₂,Q₃): Q₁ mid, deg Q₂,deg Q₃ ≥ dy, Q₂≤Q₃, deg Q₁Q₂Q₃ ≤ n, N−Q₁Q₂Q₃ 不可约}
B_rough  = 同上但要求 N−Q₁Q₂Q₃ 没有次数 < dy 的不可约因子
P2       = #{(Q₁,Q₂): dz ≤ deg Q₁ ≤ deg Q₂, deg Q₁Q₂ ≤ n, N−Q₁Q₂ 不可约}
P2_rough = 同上（粗糙版本）
```

**切换恒等式**（u=v=w=½ 的可容许性直接来自 K2 `VarWeightSwitchingAdmissible`）：

$$\mathrm{good}_2 \;\ge\; |A| - \#\{P\in A:\deg P<d_y\} - \tfrac12\sum_{Q\ \mathrm{mid}} U_Q - \tfrac12 B,$$
$$\mathrm{good}_1 \;\ge\; \mathrm{bal}_2 - P2 .$$

（第一式是陈氏切换在 F_q[t] 上的逐字翻译；第二式是双筛。两者都是**精确有限不等式**。）

### 3.3 原型结果（`experiments/ffss_function_field.py`，输出 `ffss_output.txt`）

| 参数 | 样本 | good₁>0 | 恒等式检查 | bal₂ 精确 | bal₁ 精确（σ₂=1） | bal₁ 粗糙（筛可见） | σ_B^{real} | σ₂^{real} | **σ₂\*** |
|---|---|---|---|---|---|---|---|---|---|
| q=3, n=8, dz=1, dy=3 | 40 | 40/40 | 0 违例 | 均值 +108.5（最小 −18） | 均值 **−293.0** | 均值 −493.3 | 1.42 | 1.45 | 均值 **0.220** |
| q=3, n=10, dz=1, dy=4 | 8 | 8/8 | 0 违例 | 均值 +402.6（最小 −500） | 均值 **−2110** | 均值 −3126 | 1.37 | 1.38 | 均值 **0.047** |
| q=5, n=8, dz=1, dy=3 | 6 | 6/6 | 0 违例 | 均值 +1491.6（最小 −408） | 均值 **−20657** | 均值 −33709 | 1.49 | 1.52 | 均值 **0.059** |

**读法**：

1. **恒等式 54/54 通过**（bal₂ ≤ good₂、bal₁ ≤ good₁ 无一违例）→ 沙盒是可靠的；
2. **good₁ > 0 全部成立**（函数域 1+1 的 ground truth）；
3. **即使使用精确计数（σ=1），1+1 的双筛余额也全为负**——架构失败不是（只）因为奇偶 slack，
   而是因为**切换半素数和 P2 本身太大**：它统计的是「N = 素数 + 半素数」的表示数，与 Goldbach 表示数同阶甚至更大；
4. **σ₂\* 随尺度下降**（0.22 → 0.047/0.059），而 **σ₂^{real} 稳定在 1.38–1.52 并随 u=n/d_y 增大**，
   渐近趋向 e^{−γ}u 与筛的 F(s)≥2——**差距随尺度拉大**，与 TB-1 在 ℤ 上的结论（σ₂\*=0.0246）方向一致；
5. bal₂（1+2 目标）在小尺度上也不总是正（3/8、2/6 为负）——**有限次数下常权陈氏余额本身会失效**，
   这解释了 K2 为什么必须用 2,436 个有限胞腔 + 停止树精确权。

### 3.4 差异与适用场景

* 与「函数域 Goldbach 的证明」（Sawin–Shusterman）完全不同：FFSS **不证明**任何东西，
  它问的是「**如果**只有筛法可见的信息，切换架构能不能闭合 1+1」。答案是不能，
  而 Frobenius 路线恰好提供 σ=1+o(1) 的切换和——**这正是 ℤ 上缺失的成分**。
* 适用：(a) 在投入形式化之前**先在 F_q[t] 里跑一遍新架构**（便宜、精确、无解析输入）；
  (b) 测量任何候选上界筛的**实际** slack；(c) 作为 K2 恒等式（`switchingBalance1p2` 等）的独立交叉验证。

---

## 4. TB-3 · ADG 反对角 Gowers 诊断

### 4.1 动机

契约要求探索「加性组合（Gowers 范数 / 结构-随机分解 / 熵方法）与素数耦合」。
先验检索（S7）**没有**找到任何用 Gowers 范数处理二元哥德巴赫的结果。
本工具给出**严格的障碍定理 + 可计算的判据**，把「为什么不行」定量说清。

### 4.2 命题

设 f : Z/mZ → ℝ，f̄ 为均值，g=f−f̄，‖g‖_{U²}⁴ = m^{-3}Σ_k|ĝ(k)|⁴。

> **命题 ADG-1（U² Goldbach 判据）**
> $$(f*f)(n) = m\bar f^2 + (g*g)(n),\qquad |(g*g)(n)|\le \frac1m\sum_k|\hat g(k)|^2\le m\,\|g\|_{U^2}^2 .$$
> 故 **min_n (f∗f)(n) ≥ m f̄² − m‖g‖_{U²}²**；判据非空 ⟺ ‖g‖_{U²} < f̄。
> 且例外集满足 **#{n : (f∗f)(n)=0} ≤ ‖g‖_{U²}⁴ / f̄⁴**。
> *证明*：卷积展开 + Cauchy–Schwarz（Σ|ĝ|² ≤ m^{1/2}(Σ|ĝ|⁴)^{1/2}）+ Parseval。∎

> **命题 ADG-2（对素数空转 m^{1/4} 倍）**　取 f=1_P（[0,m) 内素数）。
> 主弧（k≈am/q，q≤Q）给出 |f̂(k)| ≈ π(m)/φ(q)，于是
> $$\|g\|_{U^2}^4 \;\ge\; \Bigl(\sum_{q\le Q}\varphi(q)^{-3}\Bigr)\frac{m}{\log^4 m},\qquad \sum_{q\ge1}\varphi(q)^{-3}=1+1+\tfrac14+\tfrac14+\tfrac1{16}+\cdots>2 .$$
> 判据要求 ‖g‖_{U²}⁴ < f̄⁴ = 1/log⁴m，故**仅主弧就使判据失败 c_Q·m 倍**（范数层面 m^{1/4} 倍），
> **与劣弧估计无关**。例外集界退化为 ≥ c·m（平凡）。

> **命题 ADG-3（Gowers 奇偶字典）**　λ(n)=(−1)^{Ω(n)} 的 U^k-均匀性 ⟺ Chowla 型相关性；
> 筛权对 U^k-均匀函数**盲**（这正是奇偶障碍）；而 1_P 的 U²-非均匀性**全部来自主弧**。
> 因此「用 Gowers 范数打破奇偶」等价于「证明一个 Λ–λ 的结构化相关」，即 Chowla / Möbius 扭 EH 一侧
> （与 Huang–Li 🟢 arXiv:2005.03811 的最干净条件路线一致）。

### 4.3 原型结果（`experiments/adg_gowers_diagnostic.py`，输出 `adg_output.txt`）

| m | π(m) | R(n) 零点 | ‖g‖_{U²} / f̄（判据赤字） | 下界 m f̄²−m‖g‖²_{U²} | 例外集界 / 真零点 | 素数 U² 超出随机 | λ 的 U² 超出随机 |
|---|---|---|---|---|---|---|---|
| 1009 | 168 | 21/1009 | **4.716** | −594（空转） | 494.7 / 21 | **6.86×** | 0.946 |
| 4001 | 550 | 41/4001 | **6.684** | −3302（空转） | 1995 / 41 | **18.85×** | 0.938 |

* 赤字因子 4.716 → 6.684，比值 1.417 ≈ (4001/1009)^{1/4}=1.414，**精确符合 m^{1/4} 律**；
* 主弧 q≤2 单独贡献 Σ|f̂|⁴=1.19×10⁸，而阈值 m³f̄⁴=7.9×10⁵——**差 150 倍**；
* λ 的 U² 范数 ≈ 随机 ±1 函数的 0.94 倍（**Gowers-均匀**），素数是同密度随机集的 6.9–18.9 倍（**非均匀**）——
  命题 ADG-3 的数值体现；
* 两点相关 Σλ(n)λ(n+h)（h=1,2,3,5,7）在 m=4001 上为 +75,−49,−39,+21,−75，量级 √m=63——
  **有限尺度上已是 Chowla 随机**。

### 4.4 结论（负面但可执行）

加性组合工具**不可能**给出逐点 1+1：U^k（k≥2）范数控制 (k+1)-项构型，而二元哥德巴赫是
**固定目标的二点反对角构型**；它的符号系数正是圆法积分（原型中数值验证了
R(n)=(1/m)Σ_k f̂(k)²e(−kn/m) 的恒等式），因此 U² 判据 ⟺ 圆法 L² 障碍的改写。
**可用之处**：例外集方向（需先做「主弧手术」），以及作为「λ 是否 Gowers-均匀」的**有限模型检验器**。

---

## 5. TB-4 · CEL 可判定包络格

### 5.1 定义

算术函数 f 在有限网格上的**包络**是一对有理数阶梯函数 (lo,hi)，满足 lo ≤ f ≤ hi（逐胞腔）。
包络在逐点 min/max 下构成**格**，并对筛法所需运算封闭：加法、数乘（带认证常数）、
按胞腔积分（求和）、经认证 log 表与 1/log 复合。全部运算是有理数的，
因此**证书可以编译成 Lean `decide` 项**，由内核重放——无 Mathlib、无 `native_decide`、无浮点。

### 5.2 原型（`experiments/cel_envelope.py` → `experiments/CEL_Demo.lean`）

* Python 端：`Env` 类（`join/meet/scale/integral`）+ 由素数表与认证 Mertens 尾界构造的
  Σ_{p∈cell}1/p 包络（宽度 10⁻¹² 量级）；
* Lean 端（**已用 `lean` 实际编译，退出码 0**）：

```
'pi_le_envU'    depends on axioms: [propext]     -- ∀ n ≤ 500, π(n) ≤ envU[cell n]
'envL_le_pi'    depends on axioms: [propext]     -- envL[cell n] ≤ π(n)
'recip_le_envR' depends on axioms: [propext]     -- 每胞腔 ⌊10⁶/p⌋ 求和 ≤ 认证上界
'join_upper'    depends on axioms: [propext]     -- 格闭包（join 规则）在有限网格上成立
```

**零 `sorryAx`、零 `Lean.ofReduceBool`**（即没有 `native_decide`）。

### 5.3 差异与适用

| | K2 现有做法 | **CEL** |
|---|---|---|
| 素数表 | 16 个 SWAR 分片（9.95M 素数），逐模块特制 | 通用包络格 + 证书编译器 |
| 上界 | `PrimeGridMidSound` 等特制模块 | 任意算术函数的 (lo,hi) 阶梯 |
| 组合 | 手工 | 格运算（join/meet）自动生成 |
| 目标 | 1+2 的具体射线 | 可复用基础设施（对应 `INDEX.md` T8：命题保真度 / 证书自动化） |

适用：把 TB-1/TB-2 的有理数结论**搬进 Lean**；为 Track A 的 `modulus-certificates`、
`explicit-sieve-analytic-inputs` 提供统一的证书格式。
局限：当前只演示了 toy 规模（N≤500）；格运算的 `decide` 成本随网格线性增长，
需要 K2 式分片（`Elab.async false`、SciHi 归一化）才能上规模。

---

## 6. 四个工具的关系与后续路线

```
        TB-3 ADG（负面判据：加性组合不可能逐点）
                 │  排除
                 ▼
   TB-1 FSS（ℤ 上的奇偶预算 σ*） ◄──标定── K2 v2 认证常数（0.1900 / 0.185 / 0.0056）
        │                                   ▲
        │ 预测 σ₂* → 0                       │ 交叉验证恒等式
        ▼                                   │
   TB-2 FFSS（F_q[t] 精确沙盒：σ₂^{real}≈1.4–1.5，σ₂*→0.05）
                 │
                 ▼
        TB-4 CEL（把有理数结论编译成 Lean decide 证书）
```

**建议的下一步（按性价比）**：

1. 把 FSS 扩展到**二步 / 二次角色反转**架构（K2 的 `quadAbstractBalance`），
   重新计算 σ\*——这是判断「是否值得形式化」的最便宜手段；
2. 在 FFSS 里加入「Frobenius 理想」：直接给切换和乘上 σ=1 的精确计数，验证余额转正，
   作为「ℤ 上需要什么」的定量陈述；
3. 用 CEL 把 σ\* 的有理数不等式写成 Lean 定理（10 分钟工作量），使「奇偶预算」本身成为**可核验资产**；
4. Track A 的 `frontier-type2-dyadic-matrix` 应把 FSS-4 的数字（x₁<1/5 占 66% 质量）当作目标设定依据。

---

## 7. 复现方式

```bash
cd D:/hajimi/research_hub/experiments
python fss_parity_budget.py        # TB-1，约 1 秒
python ffss_function_field.py      # TB-2，约 2.5 分钟（纯标准库）
python adg_gowers_diagnostic.py    # TB-3，约 30 秒
python cel_envelope.py             # TB-4，生成并调用 lean 编译 CEL_Demo.lean
```

全部脚本**只用 Python 标准库**（`fractions`、`math`、`random`），无 numpy/scipy；
所有进入 LP / 证书的数都是 `Fraction` 或其带尾项界的区间。

## 8. 证据等级

| 结论 | 等级 |
|---|---|
| TB-1 的 LP 数值（标定、最优性、σ\*） | ⚫ **本轮原型可复现**（精确有理数）；模型本身是 🟠 启发式（PNT+Mertens 一阶 + K2 标定） |
| TB-2 的恒等式检查与 slack 测量 | ⚫ **本轮原型可复现**（精确整数） |
| 函数域 1+1 已知成立（q 大） | 🟢 Sawin–Shusterman Annals 2022 |
| Gowers 范数对逐点 1+1 无效 | ⚫ 命题 ADG-1/2 已证明 + 数值验证；ADG-3 的「λ 均匀」部分依赖 Chowla（🟡 猜想） |
| CEL 的 Lean 证书 | ⚫ `lean` 退出码 0，公理仅 `[propext]` |
| 检索到的文献状态 | 见 §1 表格的逐条标记；🔴 项（Arneth、矩阵值筛等）**不得作为证据** |

> ⚠️ 本文件**没有**证明任何新的筛界，也**没有**触及 1+1 本身；全部价值在于
> 「把奇偶障碍工程化」与「排除三类路线」。

