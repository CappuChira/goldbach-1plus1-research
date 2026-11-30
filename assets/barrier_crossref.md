# 开放目标 × 已知障碍 对照表

> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1
> 数据：`goldbach-work/research/gaps.json`（146 条开放缺口）× `Kuberwastaken/goldbach` 三道障碍分析
> **用途**：新提案立项前先查此表——若某 track 未指明它如何绕开对应障碍，应先补上这一环。

## 三道障碍速查

| # | 障碍 | 一句话 | 缺失的输入 |
|---|---|---|---|
| ① | **圆法 L² 障碍** | Parseval 把总质量钉在 ~N log N；二元缺三元那个 Hölder 上确界因子；**即使劣弧逐点平方根抵消仍高于主项**；GRH 只给大小不给相位 | 带符号积分 $\int_{\mathfrak m}S(\alpha)^2e(-N\alpha)\,d\alpha$ 中的抵消 —— 但它**本质上就是素数对相关本身（循环）** |
| ② | **筛法奇偶性障碍** | Selberg 的 $1\pm\lambda(n)$ 有相同 Type-I 信息但素数含量迥异；分布水平 1 下 $k=1$ 只能夹在 0 与 2×期望值之间；**即使完全 EH 也不给 1+1**；Tao 2014：关于 n 线性的论证在 Liouville 重加权下不变 | $\sum_{m\sim M,k\sim K}\alpha_m\beta_k\Lambda(N-mk)$ 的**双线性 / Type-II 估计** |
| ③ | **密度 / 转换障碍** | Alsetri–Shao 2024：相对密度 $1-\varepsilon$ 的素数子集，和集仍可漏掉正比例偶数 | 任何密度/遍历/转换假设都与失败相容，**不能证全称命题** |

> ⚠️ 这些「不可能性」针对**特定方法类**，不是「哥德巴赫不可证」。

## 对照表

| track | 开放数 | 对应障碍 | 说明 |
|---|---:|---|---|
| `exceptions` | 45 | ①/③ | 例外集：允许无穷稀疏例外，不能替代逐点 |
| `minor-truncation` | 22 | ① 圆法 L² 障碍 | 劣弧截断：需带符号抵消而非取绝对值 |
| `farey-inverse-sieve` | 9 | ② 筛法奇偶性障碍 | Farey 逆元筛：保持目标分母线与逆元标签 |
| `representations` | 9 | ③ 密度/转换障碍 | 表示问题：密度方法与全称命题不兼容 |
| `frontier-type2-dyadic-matrix` | 6 | ② 筛法奇偶性障碍 | 正面硬碰：Type-II 矩阵格点，(3,3) 即奇偶性障碍本源 |
| `modulus-certificates` | 5 | — | 有限模数证书（工程性） |
| `exceptional-set-four-sevenths` | 4 | ①/③ | 无条件 E(X) ≪ X^(4/7+ε) |
| `explicit-sieve-analytic-inputs` | 4 | ② 筛法奇偶性障碍 | 显式筛的解析输入 |
| `wide-arc-signed-remainder` | 4 | ① 圆法 L² 障碍 | 宽弧带符号余项 —— 正是 L² 障碍指出的出路 |
| `fourier` | 3 | ① 圆法 L² 障碍 | 傅里叶能量分配 |
| `progressions` | 3 | — | 算术级数 |
| `frontier-moment-antispike` | 3 | ① 圆法 L² 障碍 | 深次弧四阶矩 / 3/4 幂节省 / 反尖峰 |
| `linnik-all-range` | 3 | — | Linnik 二幂偏移表示（绕开 1+1 的替代目标） |
| `vaughan-bilinear` | 3 | ② 筛法奇偶性障碍 | Vaughan 双线性归约 —— 缺失输入的候选实现 |
| `(无 track)` | 2 | — | 终点缺口 `L-goldbach-binary-pointwise-positivity` 所在 |
| `series` | 2 | — | 级数 |
| `arc-budget` | 2 | ① 圆法 L² 障碍 | 主弧/次弧预算 |
| `rh-euler-loss` | 2 | — | RH 欧拉因子损失 |
| `odd-character-interference` | 2 | ②/③ | 奇特征交叉项：导子/高度截断后的一致单侧余量 |
| `frontier-grh-and-zero-chains` | 2 | ① 圆法 L² 障碍 | BV 水平 3/5、√n 模数带 —— 需相位信息 |
| `finite-rfc-third` | 2 | — | 有限范围 RFC（数值证书） |
| `rh-grh-windows` | 2 | — | RH/GRH 窗口 |
| `rough-fifth-parity` | 2 | ② 筛法奇偶性障碍 | 粗数第五因子奇偶性 |
| `integrals` | 1 | ① 圆法 L² 障碍 | 积分 |
| `frontier-medium-arc-scales` | 1 | ① 圆法 L² 障碍 | 中模宽弧裙边 |
| `frontier-spatial-sinc-conjectures` | 1 | ① 圆法 L² 障碍 | 对角主项与高模 Ramanujan-sinc 差额 |
| `dyadic-reflection` | 1 | ② 筛法奇偶性障碍 | 二幂反射 |
| `large-sieve-dispersion` | 1 | ② 筛法奇偶性障碍 | 大筛色散 |

## 按障碍汇总

| 障碍 | 开放缺口数 | 占比 |
|---|---:|---:|
| ①/③ | 49 | 33.6% |
| ① 圆法 L² 障碍 | 39 | 26.7% |
| ② 筛法奇偶性障碍 | 26 | 17.8% |
| — | 21 | 14.4% |
| ③ 密度/转换障碍 | 9 | 6.2% |
| ②/③ | 2 | 1.4% |
| **合计** | **146** | 100% |

## 正面硬碰奇偶性障碍的开放目标（**最值得投入**）

| id | track | 中文 |
|---|---|---|
| `L-goldbach-frontier-type2-b1-b1` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,1)：双因子均在平衡前缘带 (n^(1/16), n^(1/4)] 时，深次弧积分范数为 o(n)。 |
| `L-goldbach-frontier-type2-b1-b2` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,2)：(n^(1/16), n^(1/4)] 与 (n^(1/4), n^(1/3)] 交叉项在深次弧积分范数为 o(n)。 |
| `L-goldbach-frontier-type2-b2-b2` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (2,2)：双因子均在关键过渡带 (n^(1/4), n^(1/3)] 时，深次弧积分范数为 o(n)。 |
| `L-goldbach-frontier-type2-b1-b3` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,3)：(n^(1/16), n^(1/4)] 与奇偶性核心带 (n^(1/3), n^(2/3)] 的交叉积分范数为 o(n)。 |
| `L-goldbach-frontier-type2-b2-b3` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (2,3)：过渡带 (n^(1/4), n^(1/3)] 与核心带 (n^(1/3), n^(2/3)] 交叉积分范数为 o(n)。 |
| `L-goldbach-frontier-type2-b3-b3-parity` | `frontier-type2-dyadic-matrix` | Type-II 矩阵核心格点 (3,3)（筛法奇偶性障碍本源）：双因子均处于中心带 (n^(1/3), n^(2/3)] 时，深次弧积分实部至少为 −εn。 |
| `L-goldbach-balanced-chen-prime-pairs` | `dyadic-reflection` | 在模 6 余 4 的目标中，除 O(X^(1−δ)) 个例外，每个 n 都有一对陈素数之和表示，且两素数之差至多 √n。 |
| `L-goldbach-gm-unsmooth-psi-ap` | `explicit-sieve-analytic-inputs` | Grenié–Molteni（2019，推论 1）算术级数显式 GRH 界：对 x ≥ 100、d ≥ 3 且 gcd(a, d) = 1，成立 |ψ(x; d, a) − x/φ(d)| ≤ √x (log² x / (8π) + log |
| `L-goldbach-central-rough-chen-mass` | `farey-inverse-sieve` | 待证：每个充分大偶数 N 的中央半区间内，至少有 1.98 C(N)N/(log N)² 个素数 p，使 N−p 是素数或两个均大于 N^(1/6) 的素数之积。允许平方，每个 p 只计一次。 |
| `L-goldbach-farey-buchstab-reflected-limit` | `farey-inverse-sieve` | 对每个充分大的偶数，确定中央反射窗口中立方根粗糙数对的归一化极限。 |
| `L-goldbach-farey-first-hit-late` | `farey-inverse-sieve` | 新路线 · Farey 分母对与逆元筛 · HD-8015 · 挑战 · 末段首次命中的二分之一终筛预算 |
| `L-goldbach-farey-first-hit-middle-lower` | `farey-inverse-sieve` | 中段首次命中的下界筛：z1=n^(1/3) 处幸存数不少于主项减终端误差八分之一（HD6 的 parity/level barrier）。 |
| `L-goldbach-farey-first-hit-middle` | `farey-inverse-sieve` | 新路线 · Farey 分母对与逆元筛 · HD-8012 · 挑战 · 中段首次命中的四分之一终筛预算 |
| `L-goldbach-farey-late-positive-excess` | `farey-inverse-sieve` | 按最小命中素数 p 将立方根到平方根之间的末段拆开。对所有充分大偶数，证明各个 p 的实际命中数超出模型减少量的正部之和至多为终筛主项的 9/20。 |
| `L-goldbach-farey-matched-semiprime-cofactors` | `farey-inverse-sieve` | 在立方根筛后，两个半素数的最小素因子相差不超过两倍；证明多数偶目标仍有 ≫n/log³n 个这样的表示，并取得幂节省例外界。 |
| `L-goldbach-farey-short-window-rough-variance` | `farey-inverse-sieve` | 在每个长度至少 √X 的目标窗口，证明立方根粗糙数对模型的均方误差趋零。 |
| `L-goldbach-moving-window-two-factor-chen` | `farey-inverse-sieve` | 在充分大偶数 N 的每个允许窗口 [A,A+H] 内，证明至少 c C(N)H/(log N)² 个素数 p 的补数是素数或半素数。同一个正常数适用于全部窗口：起点为零时 H≥N^0.817，其他 0<A≤N/2 时 H≥N^0.87125 |
| `L-goldbach-fraction-shifted-mangoldt-second-moment` | `large-sieve-dispersion` | 在整段 D 至 2D 的分母与全部剩余类上，对平移 Mangoldt 指数和的平方求和，将次弧误差 D²X^(−1/3) 改进为 D²X^(−3/8)。 |
| `L-goldbach-rough-fifth-liouville` | `rough-fifth-parity` | 存在固定的 0<η<2/5，对每个充分大偶数 N，同一粗糙候选集 C 上补数的 Liouville 符号之和至多为 (2/5−η)|C|。 |
| `L-goldbach-rough-fifth-triples` | `rough-fifth-parity` | 对每个充分大偶数 N，同一中央粗糙候选集 C 中，补数恰有三个素因子（按重数计）的候选数至多为 3|C|/10。 |
| `L-goldbach-mangoldt-denominator-decay` | `vaughan-bilinear` | 对每个 Dirichlet 有理逼近 x=a/q+e，证明 Mangoldt 指数和只有 N^(1+o(1))/√B 这一项，其中 B=max(q,qN|e|)，q²≤N 且 |e|≤1/(q√N)。 |
| `L-goldbach-prime-square-denominator-cancellation` | `vaughan-bilinear` | 在 q=p² 且 √N/2≤q≤√N 的所有标准有理逼近弧上，对每个既约分子无条件证明 N^(3/4+η) 的冯·曼戈尔特指数和界。 |
| `L-goldbach-worst-numerator-quadratic-mean` | `vaughan-bilinear` | 对 √N/2≤q≤√N 的素分母，每个 q 任选最坏的既约分子，要求相应冯·曼戈尔特指数和的平方和至多为 N^(23/12+η)。 |

## 绕开 1+1 的替代目标（**结论强度较低但可达**）

| id | track | 中文 |
|---|---|---|
| `L-goldbach-euler-telescope` | `series` | 连续整数上的对照乘积有显式望远镜公式。 |
| `L-goldbach-euler-subproduct` | `series` | 整数对照乘积的任意子乘积都至少为 1/2。 |
| `L-goldbach-phase-variation` | `progressions` | 离有理中心偏移 b 的相位序列，其总变差至多为 2πN|b|。 |
| `L-goldbach-euler-loss-unit-disc` | `rh-euler-loss` | 收缩因子的非消失 |
| `L-goldbach-euler-loss-inv-loss` | `rh-euler-loss` | 逆局部因子的偏差 |
| `L-goldbach-cert-18` | `modulus-certificates` | 模 18 主弧的精确归一化系数 |
| `L-goldbach-cert-49` | `modulus-certificates` | 模 49 主弧的精确归一化系数 |
| `L-goldbach-cert-64` | `modulus-certificates` | 模 64 主弧的精确归一化系数 |
| `L-goldbach-cert-121` | `modulus-certificates` | 模 121 主弧的精确归一化系数 |
| `L-goldbach-cert-125` | `modulus-certificates` | 模 125 主弧的精确归一化系数 |
| `L-goldbach-finite-minor-fixed-105-dstar` | `finite-rfc-third` | 新路线 · 小偶数覆盖第三批 · FR-9015 · 在 D* 上控制固定 105 分母弧的实际补集 |
| `L-goldbach-finite-weighted-sieve-two-factor-dstar` | `finite-rfc-third` | 新路线 · 小偶数覆盖第三批 · FR-9018 · 在 D* 上用原加权筛寻求最多两个因子的正余量 |
| `L-goldbach-linnik-twelve-all-even-grh` | `linnik-all-range` | 在 Dirichlet L 函数的 GRH 与 4·10¹⁸ 以内二元哥德巴赫验证这两个假设下，每个偶数 N ≥ 28 都可写成 N = p + q + 2^{k₁} + … + 2^{k₁₂}，其中 p、q 为素数，k_i ≥ 1（允许重 |
| `L-goldbach-linnik-twelve-high-range-grh` | `linnik-all-range` | 在 GRH 下，每个偶数 N > (2¹³ − 2)·2⁶¹ + 4·10¹⁸ 都是两个素数加恰好 12 个二的正整数次幂之和。 |
| `L-goldbach-linnik-twelve-weighted-lower-grh` | `linnik-all-range` | 在 GRH 下，对每个偶数 N > 1.89·10²²，存在 7 ≤ d ≤ 10 使加权表示数 W 严格大于不可拆分上界 U（W、U 的定义与 L-goldbach-linnik-twelve-unsplit-upper 相同）。 |
| `L-goldbach-chen-pair-admissible-shifts` | `progressions` | 对两个独立的正负偶移位 h、k（绝对值至多为对数幂），在所有局部可容许偶数中证明一致的幂节省例外界，使 p+h 与 q+k 同为至多两个素因子的正数。 |
| `L-goldbach-prescribed-residues-square-root-moduli` | `progressions` | 在几乎所有不超过 √N/对数幂的模数 q 上，同时对每一对互素剩余类 a、b 证明：至 N 的可容许偶数中，没有指定两素数表示的仅为 o(N/q)。同一批例外模数适用于所有剩余类。 |
| `L-goldbach-centered-triangle-log-saving` | `rh-grh-windows` | 只假设黎曼猜想，将正整数三角域 a+b≤N 上中心化冯·曼戈尔特乘积的有符号和控制在 O(N log² N)。 |
| `L-goldbach-selberg-theta-single-log` | `rh-grh-windows` | 在黎曼猜想假设下，保留定理 3 的 x、δ 范围及常数 2.5571，将素数切比雪夫函数短区间方差上界中的 log²(2.0001/δ) 改为一次对数。 |
