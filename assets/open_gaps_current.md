# 开放缺口全表 · **当前版本**（146 条）

> ⚠️ **本表取代 `open_gaps_index.md`**（后者基于 2026-11-25 的 `D:/hajimi/unproved_gaps.json`，已过时）。
> 数据源：`D:/hajimi/goldbach-work/research/gaps.json`（2026-11-29 20:30 拉取，1,161 条已发布命题）
> 判定方法：命题的 `module` 出现在 `goldbach.tech/verified-imports.json`（5,564 个已核验模块）中即视为已证。
> 交叉验证：`verified-imports.json` 中 `Conjectures.Goldbach.*` 恰为 **1,015** 个，与本表 PROVED 数**完全吻合**。
> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1

## 总览

| 项 | 值 |
|---|---|
| 已发布命题总数 | **1161** |
| 已证（module 已核验） | **1015** |
| **开放（待证）** | **146** |
| track 总数 | **54** |

### 开放缺口分布

| 维度 | 分布 |
|---|---|
| program | `correlation`=89 · `exceptions`=42 · `foundation`=8 · `grh`=7 |
| role | `target`=108 · `lemma`=32 · `conditional`=4 · `endpoint`=1 · `None`=1 |
| track（top 15） | `exceptions`=45 · `minor-truncation`=22 · `farey-inverse-sieve`=9 · `representations`=9 · `frontier-type2-dyadic-matrix`=6 · `modulus-certificates`=5 · `exceptional-set-four-sevenths`=4 · `explicit-sieve-analytic-inputs`=4 · `wide-arc-signed-remainder`=4 · `fourier`=3 · `progressions`=3 · `frontier-moment-antispike`=3 · `linnik-all-range`=3 · `vaughan-bilinear`=3 · `None`=2 |

### 与旧快照（2026-11-25）的对比

| | 旧快照 `unproved_gaps.json` | 当前 `gaps.json` |
|---|---|---|
| 开放数 | 164 | **146** |
| program | `correlation` = 164（**100%**） | `correlation` 89 · `exceptions` 42 · `foundation` 8 · `grh` 7 |
| track 数 | **2**（θ-反射 82 / 奇特征干扰 78） | **28** 条有开放缺口（全集 54 条） |
| role | lemma 155 · target 4 · conditional 3 · endpoint 1 | **target 108** · lemma 32 · conditional 4 · endpoint 1 |

> 🎯 **结构性变化**：旧快照里开放缺口几乎全是 `lemma`（155/164），当前**108/146 是 `target`**。
> 即：过去 4 天里**大量引理已被攻克**，剩下的主要是**开放目标/子猜想**——难度层级上移了。
> 同时 program 从单一 `correlation` 扩展到 4 个，track 从 2 条扩展到 28 条——**战线显著拓宽**。

## ⭐ 终点缺口（role=endpoint，唯一）

### `L-goldbach-binary-pointwise-positivity`

- **中文**：对每一个不小于 4 的偶数 n，证明仅取素数对数权的二元加法卷积在 n 处严格为正。
- **English**：Prove the prime-only logarithmic additive convolution is strictly positive at every even n ≥ 4.
- **track**：`None` · **source**：https://arxiv.org/abs/2607.27282v2
- **Lean 命题**：

```lean
∀ n : ℕ, 4 ≤ n → Even n → let w : ℕ → ℝ := fun k => if Nat.Prime k then Real.log (k : ℝ) else 0; 0 < Finset.sum (Finset.range (n + 1)) (fun p => w p * w (n - p))
```

> 🎯 **主目标终点**：证明「仅取素数对数权的二元加法卷积在每个偶数 n≥4 处严格为正」，自述**等价于强哥德巴赫猜想**。

## 开放目标（role=target，108 条）

| # | id | track | 中文 | source |
|---:|---|---|---|---|
| 1 | `L-goldbach-arc-minor-saving` | `arc-budget` | 研究目标：对任意 ε>0，这组次弧的带符号实贡献对所有充分大偶数都至少为 −εn。 | https://arxiv.org/abs/2607.27282 |
| 2 | `L-goldbach-bulk-signed-floor` | `minor-truncation` | 只对高高项证明逐偶数单侧抵消 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 3 | `L-goldbach-dyadic-central-prime-mass` | `odd-character-interference` | 新路线 · 奇特征干涉 · OC-0005 · 二次幂子族的中心素数对数质量下界（开放目标） | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |
| 4 | `L-goldbach-frontier-skirt-medium-moduli` | `frontier-medium-arc-scales` | 开放子猜想（中模宽弧裙边）：扣除低模裙边后的剩余中弧裙边带满足单侧下界 −εn。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 5 | `L-goldbach-frontier-type2-b1-b1` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,1)：双因子均在平衡前缘带 (n^(1/16), n^(1/4)] 时，深次弧积分范数为 o(n)。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 6 | `L-goldbach-frontier-type2-b1-b2` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,2)：(n^(1/16), n^(1/4)] 与 (n^(1/4), n^(1/3)] 交叉项在深次弧积分范数为 o(n)。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 7 | `L-goldbach-frontier-type2-b2-b2` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (2,2)：双因子均在关键过渡带 (n^(1/4), n^(1/3)] 时，深次弧积分范数为 o(n)。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 8 | `L-goldbach-frontier-type2-b1-b3` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (1,3)：(n^(1/16), n^(1/4)] 与奇偶性核心带 (n^(1/3), n^(2/3)] 的交叉积分范数为 o(n)。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 9 | `L-goldbach-frontier-type2-b2-b3` | `frontier-type2-dyadic-matrix` | Type-II 矩阵格点 (2,3)：过渡带 (n^(1/4), n^(1/3)] 与核心带 (n^(1/3), n^(2/3)] 交叉积分范数为 o(n)。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 10 | `L-goldbach-frontier-type2-b3-b3-parity` | `frontier-type2-dyadic-matrix` | Type-II 矩阵核心格点 (3,3)（筛法奇偶性障碍本源）：双因子均处于中心带 (n^(1/3), n^(2/3)] 时，深次弧积分实部至少为 −εn。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 11 | `L-goldbach-frontier-deep-fourth-moment-conjecture` | `frontier-moment-antispike` | 开放子猜想（深次弧拟最优四阶矩）：S_n(w) 在深次弧 (wideArcs n)ᶜ 上的四次积分至多为 n^(2+η)。 | https://arxiv.org/html/2610.15559v1 |
| 12 | `L-goldbach-frontier-deep-three-quarters-saving` | `frontier-moment-antispike` | 开放子猜想（深次弧 3/4 幂逐点估计）：在宽弧补集上将已知的 5/6 幂节省推进至 n^(3/4+η)。 | https://arxiv.org/abs/2607.27282v2 |
| 13 | `L-goldbach-frontier-antispike-shift-transfer` | `frontier-moment-antispike` | 开放子猜想（反尖峰局部加权平滑）：任意坏偶数 n 处深次弧贡献不显著低于 [n, 2n] 内的局部非负加权平均（权 L² 范数 ≤ (ε/2)² n^(-2/3-η)）。 | https://arxiv.org/html/2610.15559v1 |
| 14 | `L-goldbach-frontier-bv-three-fifths-level` | `frontier-grh-and-zero-chains` | 开放前沿猜想（突破 1/2 障壁至水平 3/5 的 Bombieri-Vinogradov）：分布水平超过 X^(1/2) 达 X^(3/5)（比完整 Elliott-Halberstam 弱）。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 15 | `L-goldbach-frontier-sqrt-modulus-arc-band` | `frontier-grh-and-zero-chains` | 开放子猜想（推进至 √n 模数的扩展次弧带）：在 n^(1/3) < q ≤ √n / (log₂ n)⁴ 带域上单侧贡献至少 −εn。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 16 | `L-goldbach-frontier-spatial-diag-series-margin` | `frontier-spatial-sinc-conjectures` | 开放子猜想（对角主项与高模 Ramanujan-sinc 差额单侧界）：高模带与截断奇异级数之和超出对角零模项的余量至多为 εn。 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 17 | `L-goldbach-balanced-chen-prime-pairs` | `dyadic-reflection` | 在模 6 余 4 的目标中，除 O(X^(1−δ)) 个例外，每个 n 都有一对陈素数之和表示，且两素数之差至多 √n。 | https://arxiv.org/html/2508.16400v1#S1 |
| 18 | `L-goldbach-dyadic-exception-little-o-sqrt` | `exceptional-set-four-sevenths` | 待证：在每个充分大的倍增区间 (X,2X] 中，强哥猜例外偶数的个数为 o(√X)。 | https://arxiv.org/html/2610.26756v1#S1 |
| 19 | `L-goldbach-exception-four-sevenths-unconditional` | `exceptional-set-four-sevenths` | 无条件证明 E(X) ≪ε X^(4/7+ε)。 | https://arxiv.org/abs/2610.15559v1 |
| 20 | `L-goldbach-log-square-window-density` | `exceptional-set-four-sevenths` | 待证：存在绝对常数 c>0，对每个实数 x≥2，区间 (x,x+123(log x)²] 至少含 1+⌊c(log x)²⌋ 个不同的两奇素数和。命题不假定黎曼猜想。 | https://doi.org/10.1007/s40993-026-00767-6 |
| 21 | `L-goldbach-balanced-linear-square-root` | `exceptions` | 在 [N,2N] 中，除去 O(N/logᴱ N) 个共同例外，对所有不超过 logᶜ N 的互素正系数 a,b 和满足局部条件的 n，找到素数 p,q，使 ap+bq=n 且两项距离 n/2 均不超过 √n。 | https://www.giovannicoppola.name/files/articoli/8_giovanni_coppola_number_theory_seminar_politecnico_torino_245.pdf |
| 22 | `L-goldbach-binary-shift-central-hit` | `exceptions` | 猜想：一次小移位可命中中心素数对 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f4f754c4709c0c1b2dbc67e4c8f74ce2475b8935/research/ROADMAP.md |
| 23 | `L-goldbach-binary-shift-cross-band-overlap` | `exceptions` | 猜想：低、高指数带在素数平移中有正的混合质量 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f4f754c4709c0c1b2dbc67e4c8f74ce2475b8935/research/ROADMAP.md |
| 24 | `L-goldbach-binary-shift-dyadic-band-mass` | `exceptions` | 猜想：二次幂目标的中段移位有线性平均质量 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f4f754c4709c0c1b2dbc67e4c8f74ce2475b8935/research/ROADMAP.md |
| 25 | `L-goldbach-binary-shift-shared-exponent` | `exceptions` | 猜想：相邻偶目标能共用一个非零移位 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f4f754c4709c0c1b2dbc67e4c8f74ce2475b8935/research/ROADMAP.md |
| 26 | `L-goldbach-binary-shift-simultaneous-richness` | `exceptions` | 要求每个小二幂移位同时拥有 ≫X/log²X 个二素数表示，且例外数至多 O(X^(3/4))。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/4220 |
| 27 | `L-goldbach-chen-common-prime-two-targets` | `exceptions` | 为 n、n+6 找到共享一端陈素数的两个双陈表示。 | https://arxiv.org/html/2508.16400v2 |
| 28 | `L-goldbach-chen-coprime-shift-products` | `exceptions` | 要求两个陈素数的移位数 p+2 与 q+2 互素，仍有幂节省例外界。 | https://arxiv.org/html/2508.16400v2 |
| 29 | `L-goldbach-chen-cubic-residue-summands` | `exceptions` | 对通过模 91 局部相容检验的 4 mod 6 目标，要求 p、q 分别为模 7、13 的立方剩余，并保留双陈例外幂节省。 | https://arxiv.org/html/2508.16400v2 |
| 30 | `L-goldbach-chen-forced-three` | `exceptions` | 对所有偶数类同时研究两素数表示。对每个加数 p>3，仅当 p+2 含有因子 3 时剥去一个 3，禁止 9 整除，剩余部分至多有两个素因子（计重数）。要求 X 以内例外总数为 O(X^(1−1/10000))。 | https://arxiv.org/html/2508.16400v1 |
| 31 | `L-goldbach-chen-moving-asymmetric-band` | `exceptions` | 把一端陈素数限定在 n^(1/2) 到 n^(2/3) 之间，另一端贴近目标。 | https://arxiv.org/html/2508.16400v2 |
| 32 | `L-goldbach-chen-opposite-shifts` | `exceptions` | 为 6 的倍数建立反向双陈表示，两端分别控制 p+2 和 q−2。 | https://arxiv.org/html/2508.16400v2 |
| 33 | `L-goldbach-chen-prescribed-progressions` | `exceptions` | 在对数幂范围的模数上预先指定两个陈素数的剩余类，给出一致的例外界。 | https://arxiv.org/html/2508.16400v1#S1 |
| 34 | `L-goldbach-chen-short-target-window` | `exceptions` | 在每个长度至少 √X 的目标短窗内证明双陈素数表示的幂节省例外界。 | https://arxiv.org/html/2508.16400v1#S1 |
| 35 | `L-goldbach-chen-sparse-cubic-targets` | `exceptions` | 在三次稀疏目标 6n³+4 上，对指标本身证明双陈例外幂节省。 | https://arxiv.org/html/2508.16400v2 |
| 36 | `L-goldbach-chen-square-targets` | `exceptions` | 在稀疏目标 6t²+4 上证明双陈素数表示，仅允许对参数 t 有幂节省的例外。 | https://arxiv.org/html/2508.16400v1#S1 |
| 37 | `L-goldbach-chen-twin-on-one-side` | `exceptions` | 在两端为陈素数的基础上，要求其中一端产生真正孪生素数。 | https://arxiv.org/html/2508.16400v2 |
| 38 | `L-goldbach-chen-two-factor-windows` | `exceptions` | 要求 p+2 和 q+2 各恰有两个素因子，且各有一个落在自身的 1/6 至 1/5 次幂之间。 | https://arxiv.org/html/2508.16400v1#S1 |
| 39 | `L-goldbach-cubic-balanced-goldbach-values` | `exceptions` | 对两倍三次多项式值，在保持 5/8 例外指数的同时将素数对限制到 |p−q|≤m^(2/3)。 | https://arxiv.org/html/2611.09386v1 |
| 40 | `L-goldbach-digit-set-intrinsic-square-root` | `exceptions` | 对每个固定进制和至少含两个数字的字母表 D，证明缺少双素数表示的允许偶数，至多为所有允许正整数个数的平方根乘以常数。 | https://arxiv.org/abs/2402.07921 |
| 41 | `L-goldbach-digital-central-representations` | `exceptions` | 数字受限的偶数，用距中心至多 O(n^(2/3)) 的素数给出表示，保留族内幂节省。 | https://arxiv.org/abs/2402.07921 |
| 42 | `L-goldbach-digital-forbidden-neighbors` | `exceptions` | 在相邻位必须不同的数字族内部控制哥猜例外。 | https://arxiv.org/abs/2402.07921 |
| 43 | `L-goldbach-digital-sparse-weight-slices` | `exceptions` | 在只许 0、1 的数字中固定恰有 j 个 1，按每一重量层单独取得幂节省。 | https://arxiv.org/abs/2402.07921 |
| 44 | `L-goldbach-digital-unbalanced-prime` | `exceptions` | 数字受限的目标要求有一个素数不超过目标平方根，保留内在幂节省。 | https://arxiv.org/abs/2402.07921 |
| 45 | `L-goldbach-fixed-shift-sextic-goldbach` | `exceptions` | 证明每个充分大的 2n⁶ 都有两个素数之和的表示。 | https://arxiv.org/html/2611.09386v1 |
| 46 | `L-goldbach-linnik-asymmetric-support-surplus` | `exceptions` | 无条件证明一个素数加两个或三个二幂的两类奇目标，其支撑大小之和超过奇目标总数一个固定比例。 | https://arxiv.org/html/2610.15784v1#S2 |
| 47 | `L-goldbach-local-density-half-endpoint` | `exceptions` | 若素数子集 A 在每个固定既约剩余类中的相对下密度都至少为 1/2，证明几乎所有偶数都能表示为 A 中两素数之和，或构造临界反例。 | https://arxiv.org/html/2405.18576v1 |
| 48 | `L-goldbach-polynomial-eighth-moment-support` | `exceptions` | 对任意三次及以上整系数多项式和任意指标子集，证明指数和八阶矩至多为 C M^ε |A|⁵（三次）或 C M^ε |A|⁴（四次及以上）。 | https://arxiv.org/html/2611.09386v1 |
| 49 | `L-goldbach-polynomial-triple-collisions` | `exceptions` | 对三次及以上固定整系数多项式 P 与 [1,M] 中任意有限指标集 A，证明两组有序三元组的 P 值之和相等的配对数至多为 C M^ε |A|³。允许重复指标，并计入所有对角解。 | https://arxiv.org/html/2611.09386v1 |
| 50 | `L-goldbach-quadratic-values-many-prime-pairs` | `exceptions` | 对每个正首项的整系数二次多项式，大部分 2P(n) 至少有 c·2P(n)/log²(2P(n)) 个有序素数表示，坏指标不超过 O(N^(3/7+ε))。 | https://arxiv.org/html/2611.09386v1 |
| 51 | `L-goldbach-quartic-progression-goldbach-values` | `exceptions` | 对四次多项式目标同时指定两个素数的既约剩余类，保留 3/4 例外指数，对对数幂大小的模数一致。 | https://arxiv.org/html/2611.09386v1 |
| 52 | `L-goldbach-romanov-local-unique` | `exceptions` | 在每个平方根长度以上的窗口，唯一表示为素数加一个正指数二幂的奇数都有正比例。 | https://tugraz.elsevierpure.com/en/publications/on-romanovs-constant/ |
| 53 | `L-goldbach-romanov-separated-band-support` | `exceptions` | 低指数带和高指数带各有一个表示的不同奇目标占正比例。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/4314 |
| 54 | `L-goldbach-romanov-short-window-density` | `exceptions` | 每个长度至少 √X 的窗口中，至少 13% 的全部整数是奇素数加一个正指数二幂。 | https://arxiv.org/html/2605.17825v2#S4 |
| 55 | `L-goldbach-thin-prime-reservoir` | `exceptions` | 构造一个固定素数集 B，至 X 只用 O(log X·log log X) 个元素。在每个长度 √X≤H≤X 的窗口 (X,X+H]，除 O(H/log² X) 个偶数外，每个偶数至少有 c log log X 个不同的 | https://www.impan.pl/shop/en/publication/transaction/download/product/83028 |
| 56 | `L-goldbach-two-gaussian-norm-prime-exceptions` | `exceptions` | 对模 9 非 5、8 的偶数，证明不能写成两个 x²+y²+1 型素数之和的例外总数具有幂节省。 | https://www.cambridge.org/core/journals/mathematika/article/abs/goldbach-problem-for-primes-that-are-sums-of-two-squares-plus-one/4A5250357B50082F9203DAE01A3CDAC3 |
| 57 | `L-goldbach-window-admissible-prime-classes` | `exceptions` | 在每个短目标区间中同时指定两个素数的剩余类，对对数幂模数一致。 | https://arxiv.org/html/1910.05187v2 |
| 58 | `L-goldbach-window-moving-prime-center` | `exceptions` | 在每个短目标区间内，对几乎所有偶数同时要求两素数相距不超过 n^(3/4)。 | https://arxiv.org/html/1910.05187v2 |
| 59 | `L-goldbach-window-one-eighteenth` | `exceptions` | 把每个短区间的例外估计门槛从 7/120+ε 降至 1/18+ε，保留任意对数幂节省。 | https://arxiv.org/html/1910.05187v2 |
| 60 | `L-goldbach-window-power-exception` | `exceptions` | 在 7/120+ε 的短区间门槛，把对数节省加强到区间长度的固定幂节省。 | https://arxiv.org/html/1910.05187v2 |
| 61 | `L-goldbach-window-shared-prime-offset` | `exceptions` | 让 n 和 n+6 的两个表示共享一个素数，在每个短区间控制失败数。 | https://arxiv.org/html/1910.05187v2 |
| 62 | `L-goldbach-window-thin-basis` | `exceptions` | 构造单个平方根规模的稀疏素数集，作为每个短区间几乎所有目标的一端。 | https://arxiv.org/html/1910.05187v2 |
| 63 | `L-goldbach-central-rough-chen-mass` | `farey-inverse-sieve` | 待证：每个充分大偶数 N 的中央半区间内，至少有 1.98 C(N)N/(log N)² 个素数 p，使 N−p 是素数或两个均大于 N^(1/6) 的素数之积。允许平方，每个 p 只计一次。 | https://doi.org/10.59277/mrar.2026.28.78.1.2.39 |
| 64 | `L-goldbach-farey-buchstab-reflected-limit` | `farey-inverse-sieve` | 对每个充分大的偶数，确定中央反射窗口中立方根粗糙数对的归一化极限。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3819 |
| 65 | `L-goldbach-farey-first-hit-late` | `farey-inverse-sieve` | 新路线 · Farey 分母对与逆元筛 · HD-8015 · 挑战 · 末段首次命中的二分之一终筛预算 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/farey-inverse-sieve/README.md |
| 66 | `L-goldbach-farey-first-hit-middle-lower` | `farey-inverse-sieve` | 中段首次命中的下界筛：z1=n^(1/3) 处幸存数不少于主项减终端误差八分之一（HD6 的 parity/level barrier）。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/farey-inverse-sieve/README.md |
| 67 | `L-goldbach-farey-first-hit-middle` | `farey-inverse-sieve` | 新路线 · Farey 分母对与逆元筛 · HD-8012 · 挑战 · 中段首次命中的四分之一终筛预算 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/farey-inverse-sieve/README.md |
| 68 | `L-goldbach-farey-late-positive-excess` | `farey-inverse-sieve` | 按最小命中素数 p 将立方根到平方根之间的末段拆开。对所有充分大偶数，证明各个 p 的实际命中数超出模型减少量的正部之和至多为终筛主项的 9/20。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3819 |
| 69 | `L-goldbach-farey-matched-semiprime-cofactors` | `farey-inverse-sieve` | 在立方根筛后，两个半素数的最小素因子相差不超过两倍；证明多数偶目标仍有 ≫n/log³n 个这样的表示，并取得幂节省例外界。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3819 |
| 70 | `L-goldbach-farey-short-window-rough-variance` | `farey-inverse-sieve` | 在每个长度至少 √X 的目标窗口，证明立方根粗糙数对模型的均方误差趋零。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3819 |
| 71 | `L-goldbach-moving-window-two-factor-chen` | `farey-inverse-sieve` | 在充分大偶数 N 的每个允许窗口 [A,A+H] 内，证明至少 c C(N)H/(log N)² 个素数 p 的补数是素数或半素数。同一个正常数适用于全部窗口：起点为零时 H≥N^0.817，其他 0<A≤N/2 时 H | https://runbolicarey.com/assets/downloads/On_Chen_s_theorem__Goldbach_s_conjecture_and_almost_prime_twins_III.pdf |
| 72 | `L-goldbach-finite-minor-fixed-105-dstar` | `finite-rfc-third` | 新路线 · 小偶数覆盖第三批 · FR-9015 · 在 D* 上控制固定 105 分母弧的实际补集 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/finite-rfc-third/README.md#fixed-major-arcs |
| 73 | `L-goldbach-finite-weighted-sieve-two-factor-dstar` | `finite-rfc-third` | 新路线 · 小偶数覆盖第三批 · FR-9018 · 在 D* 上用原加权筛寻求最多两个因子的正余量 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/finite-rfc-third/README.md#weighted-sieve-and-chen-counts |
| 74 | `L-goldbach-fraction-shifted-mangoldt-second-moment` | `large-sieve-dispersion` | 在整段 D 至 2D 的分母与全部剩余类上，对平移 Mangoldt 指数和的平方求和，将次弧误差 D²X^(−1/3) 改进为 D²X^(−3/8)。 | https://arxiv.org/html/2606.29559v1#S2 |
| 75 | `L-goldbach-linnik-twelve-all-even-grh` | `linnik-all-range` | 在 Dirichlet L 函数的 GRH 与 4·10¹⁸ 以内二元哥德巴赫验证这两个假设下，每个偶数 N ≥ 28 都可写成 N = p + q + 2^{k₁} + … + 2^{k₁₂}，其中 p、q 为素数，k | https://github.com/Visio-Vanitas/buchstab-switching/blob/00452dcaecaf65745301ae0013a5e173d2c97699/1%2B1/manuscript/linnik_goldbach_all_range.pdf |
| 76 | `L-goldbach-bulk-binary-defect` | `minor-truncation` | 开放瓶颈：移频平均回原频率的带符号修正 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2325 |
| 77 | `L-goldbach-bulk-binary-packet` | `minor-truncation` | 猜想：冻结筛权与弧后，对称二次幂移频平均守住 n/576 预算 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2325 |
| 78 | `L-goldbach-bulk-fixed-288` | `minor-truncation` | 固定预算猜想：高高项在原频率至少为 −n/288 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2325 |
| 79 | `L-goldbach-bulk-off-coherence` | `minor-truncation` | 开放：控制相位偏差超过阈值处的带符号余项 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 80 | `L-goldbach-dyadic-tail-entropy-floor` | `minor-truncation` | 证明倍频指数和的高值不能过少：从某个 L 起，单位区间中 |Σⱼe(2ʲx)|>0.744L 的点集，其勒贝格测度至少为 2^(−0.582L)。 | https://arxiv.org/html/2605.17825v2#S3.SS3 |
| 81 | `L-goldbach-linnik-five-unconditional` | `minor-truncation` | 无条件把每个充分大偶数表示为两个素数与恰好五个正指数二幂之和。 | https://arxiv.org/html/2610.15784v1#S1 |
| 82 | `L-goldbach-linnik-six-subpower-shift` | `minor-truncation` | 把六幂偏移的总和压进任意固定的 N^ε 窗口，对每个充分大偶数成立。 | https://arxiv.org/html/2610.15784v1#S1 |
| 83 | `L-goldbach-linnik-six-unconditional` | `minor-truncation` | 无条件证明每个充分大的偶数都是两个素数与恰好六个二的正整数次幂之和；允许幂重复。 | https://arxiv.org/html/2610.15784v1#S1 |
| 84 | `L-goldbach-linnik-triple-centered-energy` | `minor-truncation` | 无条件证明：一个素数加三个二幂的对数加权表示函数，在奇数上的中心二阶矩，比临界值 2N⌊log₂N⌋⁶ 至少小一个固定比例。 | https://arxiv.org/html/2605.17825v2#S3.SS1 |
| 85 | `L-goldbach-packet-capped-signed-floor` | `minor-truncation` | 中间猜想：削平正峰后，移频积分的单侧下界 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 86 | `L-goldbach-packet-deep-late-levels` | `minor-truncation` | 只控制能消耗预算的深次弧峰高层 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 87 | `L-goldbach-packet-deep-spike-energy` | `minor-truncation` | 深次弧上超过截断线的素数峰值总能量 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 88 | `L-goldbach-packet-deep-weak-levels` | `minor-truncation` | 深次弧大峰值的分层面积猜想 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 89 | `L-goldbach-packet-long-wheel-excess` | `minor-truncation` | 中间猜想：长间距素数对相对模 30 模型的带符号超额 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 90 | `L-goldbach-packet-mangoldt-resonant-energy` | `minor-truncation` | 完整冯·芒戈尔特指数和的共振能量预算 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 91 | `L-goldbach-packet-resonant-prime-energy` | `minor-truncation` | 中间猜想：高段素数在正共振次弧上的能量预算 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 92 | `L-goldbach-shifted-prime-pair-sieve-566` | `minor-truncation` | 一致控制所有 0<h<N 的素数差对计数，把显式筛上界中的常数从 6.7814 降至 5.66，保留局部奇异因子和任意 ε 损失。 | https://arxiv.org/html/2605.17825v2#S2.SS2 |
| 93 | `L-goldbach-dyadic-cell-reflected-cancellation` | `odd-character-interference` | 新路线 · 奇特征干涉 · OC-0105 · 反射块内差分的逐尺度单侧下界（开放） | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/afb1c3cdad86ce7a6814e4a9c3429b38ac66f6c7/research/gaps.json |
| 94 | `L-goldbach-chen-pair-admissible-shifts` | `progressions` | 对两个独立的正负偶移位 h、k（绝对值至多为对数幂），在所有局部可容许偶数中证明一致的幂节省例外界，使 p+h 与 q+k 同为至多两个素因子的正数。 | https://arxiv.org/html/2508.16400v1#S1 |
| 95 | `L-goldbach-prescribed-residues-square-root-moduli` | `progressions` | 在几乎所有不超过 √N/对数幂的模数 q 上，同时对每一对互素剩余类 a、b 证明：至 N 的可容许偶数中，没有指定两素数表示的仅为 o(N/q)。同一批例外模数适用于所有剩余类。 | https://doi.org/10.1093/qmath/haac008 |
| 96 | `L-goldbach-balanced-three-factor-gap` | `representations` | 除去任意对数幂节省的例外，每个偶数 n 都可写成 p+q，其中 0<p−q≤√n，且 p−q+1 至多有三个素因子（计重）。 | https://arxiv.org/html/2606.29559v1#S1 |
| 97 | `L-goldbach-beatty-common-exceptions` | `representations` | 固定 1<α<2 的有限型无理斜率，寻找大小仅 Oα(√X) 的共同例外集；对集外每个偶数及每个实平移 β，都有两个同一 Beatty 序列中素数的表示。 | https://arxiv.org/abs/math/0701285 |
| 98 | `L-goldbach-dyn-short-restricted-power-saving` | `representations` | 短窗内平方根量级加数的漏点数有幂次节省 | https://arxiv.org/html/2308.04458v8#S7 |
| 99 | `L-goldbach-dyn-ultrashort-restricted-hit` | `representations` | 每个超短窗都有一个带平方根量级素数加数的哥德巴赫数 | https://arxiv.org/html/2308.04458v8#S7 |
| 100 | `L-goldbach-centered-triangle-log-saving` | `rh-grh-windows` | 只假设黎曼猜想，将正整数三角域 a+b≤N 上中心化冯·曼戈尔特乘积的有符号和控制在 O(N log² N)。 | https://arxiv.org/abs/1601.06902 |
| 101 | `L-goldbach-selberg-theta-single-log` | `rh-grh-windows` | 在黎曼猜想假设下，保留定理 3 的 x、δ 范围及常数 2.5571，将素数切比雪夫函数短区间方差上界中的 log²(2.0001/δ) 改为一次对数。 | https://doi.org/10.1007/s40993-026-00767-6 |
| 102 | `L-goldbach-rough-fifth-liouville` | `rough-fifth-parity` | 存在固定的 0<η<2/5，对每个充分大偶数 N，同一粗糙候选集 C 上补数的 Liouville 符号之和至多为 (2/5−η)|C|。 | https://arxiv.org/abs/2005.03811 |
| 103 | `L-goldbach-rough-fifth-triples` | `rough-fifth-parity` | 对每个充分大偶数 N，同一中央粗糙候选集 C 中，补数恰有三个素因子（按重数计）的候选数至多为 3|C|/10。 | https://www.numdam.org/article/AST_1975__24-25__281_0.pdf |
| 104 | `L-goldbach-mangoldt-denominator-decay` | `vaughan-bilinear` | 对每个 Dirichlet 有理逼近 x=a/q+e，证明 Mangoldt 指数和只有 N^(1+o(1))/√B 这一项，其中 B=max(q,qN|e|)，q²≤N 且 |e|≤1/(q√N)。 | https://arxiv.org/abs/2608.14777 |
| 105 | `L-goldbach-prime-square-denominator-cancellation` | `vaughan-bilinear` | 在 q=p² 且 √N/2≤q≤√N 的所有标准有理逼近弧上，对每个既约分子无条件证明 N^(3/4+η) 的冯·曼戈尔特指数和界。 | https://arxiv.org/html/2608.14777v1 |
| 106 | `L-goldbach-worst-numerator-quadratic-mean` | `vaughan-bilinear` | 对 √N/2≤q≤√N 的素分母，每个 q 任选最坏的既约分子，要求相应冯·曼戈尔特指数和的平方和至多为 N^(23/12+η)。 | https://arxiv.org/html/2608.14777v1 |
| 107 | `L-goldbach-skirt-omitted-prime-negative-mass` | `wide-arc-signed-remainder` | 对剔除一个固定奇素数的素数连乘目标，在首个二倍分母段证明裙边模型负部至少为 cₚN。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3806 |
| 108 | `L-goldbach-wide-signed-unconditional` | `wide-arc-signed-remainder` | 证明扩宽弧区去掉原主弧后的整个积分，实部无条件至少为 −εn。 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2992 |

## 条件性缺口（role=conditional，4 条）

| id | track | 中文 | source |
|---|---|---|---|
| `L-goldbach-wheel-two-shift-floor` | `exceptions` | 假设 GRH。问是否存在统一常数 c>0，使对每个充分大的偶数 N 及事先给定的偶平方自由轮模 W（W¹²≤N），两点 N、N+W 的素数对数权表示数之和至少为 cNW·#U/φ(W)²。 | https://arxiv.org/abs/2405.18576v2 |
| `L-goldbach-gm-unsmooth-psi-ap` | `explicit-sieve-analytic-inputs` | Grenié–Molteni（2019，推论 1）算术级数显式 GRH 界：对 x ≥ 100、d ≥ 3 且 gcd(a, d) = 1，成立 |ψ(x; d, a) − x/φ(d)| ≤ √x (log² x / (8π) + log d log x / | https://doi.org/10.1016/j.jnt.2018.12.005 |
| `L-goldbach-linnik-twelve-high-range-grh` | `linnik-all-range` | 在 GRH 下，每个偶数 N > (2¹³ − 2)·2⁶¹ + 4·10¹⁸ 都是两个素数加恰好 12 个二的正整数次幂之和。 | https://github.com/Visio-Vanitas/buchstab-switching/blob/00452dcaecaf65745301ae0013a5e173d2c97699/1%2B1/notes/LINNIK_GOLDBACH_SPEC.md |
| `L-goldbach-linnik-twelve-weighted-lower-grh` | `linnik-all-range` | 在 GRH 下，对每个偶数 N > 1.89·10²²，存在 7 ≤ d ≤ 10 使加权表示数 W 严格大于不可拆分上界 U（W、U 的定义与 L-goldbach-linnik-twelve-unsplit-upper 相同）。 | https://github.com/Visio-Vanitas/buchstab-switching/blob/00452dcaecaf65745301ae0013a5e173d2c97699/1%2B1/manuscript/linnik_goldbach_all_range.tex |

## 开放引理（role=lemma，32 条）

| id | track | program | 中文 |
|---|---|---|---|
| `L-goldbach-dyadic-correlation-floor` | `None` | `correlation` | 寻找 c>0 和自然数 N，使每个 X≥N 的二倍区间 [X,2X) 内，每个偶数 n 的素数对数权二元卷积至少为 cn。 |
| `L-goldbach-euler-telescope` | `series` | `correlation` | 连续整数上的对照乘积有显式望远镜公式。 |
| `L-goldbach-euler-subproduct` | `series` | `correlation` | 整数对照乘积的任意子乘积都至少为 1/2。 |
| `L-goldbach-phase-add` | `fourier` | `correlation` | 频率相加对应相位相乘。 |
| `L-goldbach-character-orthogonal` | `fourier` | `correlation` | 沿全部频率求和可以检测模 M 整除性。 |
| `L-goldbach-cyclic-alias-free` | `fourier` | `correlation` | 在模 2n+1 上提取第 n 个系数时不会将别的和折叠进来。 |
| `L-goldbach-harmonic-integral` | `integrals` | `correlation` | 整数频率积分只保留零频。 |
| `L-goldbach-phase-variation` | `progressions` | `grh` | 离有理中心偏移 b 的相位序列，其总变差至多为 2πN|b|。 |
| `L-goldbach-arc-error-budget` | `arc-budget` | `correlation` | 把主项、主弧近似误差和带符号次弧预算合成严格正性。 |
| `L-goldbach-exception-zero-weight` | `exceptions` | `exceptions` | 无表示的指标恰是对数素数卷积的零点。 |
| `L-goldbach-exception-ltwo-split` | `exceptions` | `exceptions` | 把总误差的均方预算拆给两种误差来源。 |
| `L-goldbach-euler-loss-unit-disc` | `rh-euler-loss` | `grh` | 收缩因子的非消失 |
| `L-goldbach-euler-loss-inv-loss` | `rh-euler-loss` | `grh` | 逆局部因子的偏差 |
| `L-goldbach-cert-18` | `modulus-certificates` | `foundation` | 模 18 主弧的精确归一化系数 |
| `L-goldbach-cert-49` | `modulus-certificates` | `foundation` | 模 49 主弧的精确归一化系数 |
| `L-goldbach-cert-64` | `modulus-certificates` | `foundation` | 模 64 主弧的精确归一化系数 |
| `L-goldbach-cert-121` | `modulus-certificates` | `foundation` | 模 121 主弧的精确归一化系数 |
| `L-goldbach-cert-125` | `modulus-certificates` | `foundation` | 模 125 主弧的精确归一化系数 |
| `L-goldbach-exception-four-sevenths-negative-energy` | `exceptional-set-four-sevenths` | `correlation` | 在固定二进区间上证明次弧负贡献的平方和为 O(X^(18/7+ε))。 |
| `L-goldbach-mertens-mid-range-bjv16` | `explicit-sieve-analytic-inputs` | `foundation` | 无条件中段 Mertens 界（BJV22 引理 16 与 JS 引理 3.2）：对 exp(10) < x ≤ 10¹²，成立 log log x + M₀ − 2.964×10⁻⁶ / log x ≤ ∑_{p <  |
| `L-goldbach-mertens-premise-assembly` | `explicit-sieve-analytic-inputs` | `foundation` | 无条件三段总装 MertensPrimeSumPremise meisselMertensConst：拼接 [2, exp 10]、(exp 10, 10¹²] 与 (10¹², ∞) 三段显式 Mertens 界，直接 |
| `L-goldbach-mertens-tail-js32` | `explicit-sieve-analytic-inputs` | `foundation` | 无条件大尺度 Mertens 尾项（Johnston–Starichkova 引理 3.2）：对 x > 10¹²，成立 log log x + M₀ − 2.964×10⁻⁶ / log x ≤ ∑_{p < x} 1 |
| `L-goldbach-adaptive-minor-negative-tail` | `minor-truncation` | `correlation` | 自适应弧宽下次弧负贡献的 4/7 尾界 |
| `L-goldbach-major-denominator-dilation-refute` | `minor-truncation` | `correlation` | 证伪：逐分母调宽后仍有 n 主弧下界 |
| `L-goldbach-major-dilation-oscillation` | `minor-truncation` | `correlation` | 独立调宽能否只改变 o(n) 的主弧实部？ |
| `L-goldbach-major-numerator-dilation-refute` | `minor-truncation` | `correlation` | 证伪：逐个既约分数调宽后仍有 n 主弧下界 |
| `L-goldbach-beaumont-central-local-prediction` | `representations` | `correlation` | 猜想：相邻中央命中的局部主项具有低均方误差 |
| `L-goldbach-beaumont-three-target-window` | `representations` | `correlation` | 探索猜想：中心步长在三个相邻偶数中至少命中一个 |
| `L-goldbach-fixed-ap-bmor-psi` | `representations` | `correlation` | 把 BMOR 定理 1.1 的小模数 ψ 估计形式化 |
| `L-goldbach-grimmelt-log-endpoint` | `representations` | `correlation` | 待证：把 Grimmelt 短窗例外集定理的幂次余量降为对数余量 |
| `L-goldbach-short-window-power-exceptions` | `representations` | `correlation` | 在 Grimmelt 的全部短窗尺度上获得幂次例外界 |
| `L-goldbach-wide-remainder-inner-floor` | `wide-arc-signed-remainder` | `correlation` | 剩余扩宽弧区的近有理部分具有无条件单侧下界。 |
| `L-goldbach-wide-remainder-outer-floor` | `wide-arc-signed-remainder` | `correlation` | 剩余扩宽弧区的远有理部分具有无条件单侧下界。 |

## 开放缺口的 source 分布（top 15）

| 次数 | source |
|---:|---|
| 11 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| 8 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2327 |
| 7 | https://arxiv.org/html/2508.16400v2 |
| 6 | https://arxiv.org/abs/2607.27282 |
| 6 | https://arxiv.org/html/2508.16400v1#S1 |
| 6 | https://arxiv.org/html/2611.09386v1 |
| 6 | https://arxiv.org/html/1910.05187v2 |
| 5 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ebb95f6/research/gaps.json |
| 5 | https://arxiv.org/abs/2402.07921 |
| 4 | https://arxiv.org/abs/1305.2897 |
| 4 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f4f754c4709c0c1b2dbc67e4c8f74ce2475b8935/research/ROADMAP.md |
| 4 | https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/3819 |
| 3 | https://arxiv.org/abs/2607.27282v2 |
| 3 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/problems/goldbach/routes/farey-inverse-sieve/README.md |
| 3 | https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/2325 |
