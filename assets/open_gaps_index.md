# 开放缺口全表（164 条）

> 自动生成自 `D:/hajimi/unproved_gaps.json`（2026-11-25 15:35:44 快照）
> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1
> **本表是 goldbach-proofs 研究台当前待证引理的全量清单**，是主目标「攻克 1+1」的**可执行工作面**。

## 统计

| 维度 | 分布 |
|---|---|
| program | `correlation`=164 |
| track | `theta-reflection`=82 · `odd-character-interference`=78 · `None`=2 · `arc-budget`=1 · `minor-truncation`=1 |
| role | `lemma`=155 · `target`=4 · `conditional`=3 · `endpoint`=1 · `None`=1 |
| parallel | `True`=164 |
| assigned | `False`=158 · `True`=6 |
| source | `https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md`=160 · `https://arxiv.org/abs/2607.27282v2`=2 · `https://arxiv.org/abs/2607.27282`=1 · `https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap`=1 |

> ⚠️ **注意**：`program` 字段 164 条**全部**为 `correlation`；`parallel` **全部**为 true；
> 158 条未认领、6 条已认领。`track` 只有两个大簇（θ-反射 82 / 奇特征干扰 78）加 4 条杂项。
> 这说明当前路线是**单一 program 下的两条并行赛道**，而非多条独立战线。

## ⭐ 终点缺口（role=endpoint）

### `L-goldbach-binary-pointwise-positivity`

- **中文**：对每一个不小于 4 的偶数 n，证明仅取素数对数权的二元加法卷积在 n 处严格为正。
- **English**：Prove the prime-only logarithmic additive convolution is strictly positive at every even n ≥ 4.
- **brief**：Open endpoint equivalent to strong Goldbach. A major/minor-arc argument, a sieve, or a new correlation estimate would have to deliver strict positivity at each input.
- **brief（中文）**：开放终点，等价于强哥德巴赫猜想。主弧与次弧分割、筛法或新的相关估计均可尝试。逐点严格正性是尚缺的输入。
- **track**：`None` · **assigned**：`False` · **source**：https://arxiv.org/abs/2607.27282v2
- **Lean 命题**：

```lean
∀ n : ℕ, 4 ≤ n → Even n → let w : ℕ → ℝ := fun k => if Nat.Prime k then Real.log (k : ℝ) else 0; 0 < Finset.sum (Finset.range (n + 1)) (fun p => w p * w (n - p))
```

> 🎯 **这是整个研究台的主目标终点**：证明「仅取素数对数权的二元加法卷积在每个偶数 n≥4 处严格为正」，
> 页面自述**等价于强哥德巴赫猜想**。其余 163 条都是通向它的引理。

## 目标与条件缺口（role=target / conditional）

| id | role | track | 中文 | source |
|---|---|---|---|---|
| `L-goldbach-arc-minor-saving` | target | `arc-budget` | 研究目标：对任意 ε>0，这组次弧的带符号实贡献对所有充分大偶数都至少为 −εn。 | https://arxiv.org/abs/2607.27282 |
| `L-goldbach-bulk-signed-floor` | target | `minor-truncation` | 只对高高项证明逐偶数单侧抵消 | https://www.goldbach.tech/?lemma=L-goldbach-arc-minor-saving#roadmap |
| `L-goldbach-rallis-gap-budget` | conditional | `theta-reflection` | 新路线 · Theta 反射 · TH-0004 · 同一尺度上的谱间隔推出正性引理 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |
| `L-goldbach-cross-margin-transfer` | conditional | `odd-character-interference` | 新路线 · 奇特征干涉 · OC-0004 · 截断裕量与素数幂误差合成引理 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |
| `L-goldbach-dyadic-central-prime-mass` | target | `odd-character-interference` | 新路线 · 奇特征干涉 · OC-0005 · 二次幂子族的中心素数对数质量下界（开放目标） | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |
| `L-goldbach-bulk-density-one` | target | `theta-reflection` | 新路线 · Theta 反射 · TH-0044 · 内窗口中无中心素数对的偶数为零密度（开放目标） | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |
| `L-goldbach-diagonal-quantitative-assembly` | conditional | `odd-character-interference` | 新路线 · 奇特征干涉 · OC-0084 · 一维切比雪夫平方根误差推出归一化对角的渐近式引理 | https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md |

## track = `(无 track)`（2 条）



| # | id | role | assigned | 中文命题 |
|---:|---|---|---|---|
| 1 | `L-goldbach-binary-pointwise-positivity` | 终点（endpoint） | 否 | 对每一个不小于 4 的偶数 n，证明仅取素数对数权的二元加法卷积在 n 处严格为正。 |
| 2 | `L-goldbach-dyadic-correlation-floor` | None | 否 | 寻找 c>0 和自然数 N，使每个 X≥N 的二倍区间 [X,2X) 内，每个偶数 n 的素数对数权二元卷积至少为 cn。 |

## track = `arc-budget`（1 条）

主弧预算（arc-budget）

| # | id | role | assigned | 中文命题 |
|---:|---|---|---|---|
| 1 | `L-goldbach-arc-minor-saving` | 目标（target） | 是 | 研究目标：对任意 ε>0，这组次弧的带符号实贡献对所有充分大偶数都至少为 −εn。 |

## track = `minor-truncation`（1 条）

劣弧截断（minor-truncation）

| # | id | role | assigned | 中文命题 |
|---:|---|---|---|---|
| 1 | `L-goldbach-bulk-signed-floor` | 目标（target） | 否 | 只对高高项证明逐偶数单侧抵消 |

## track = `theta-reflection`（82 条）

θ-反射（theta-reflection）

| # | id | role | assigned | 中文命题 |
|---:|---|---|---|---|
| 1 | `L-goldbach-reflection-energy` | 引理（lemma） | 是 | 新路线 · Theta 反射 · TH-0001 · 反射能量差等于四倍卷积引理 |
| 2 | `L-goldbach-reflection-phase` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0002 · 反射的傅里叶相位引理 |
| 3 | `L-goldbach-reflection-mask` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0003 · 中心权卷积剔除非素数支撑引理 |
| 4 | `L-goldbach-rallis-gap-budget` | 条件（conditional） | 是 | 新路线 · Theta 反射 · TH-0004 · 同一尺度上的谱间隔推出正性引理 |
| 5 | `L-goldbach-reflect-half` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0006 · 非中心反射配对引理 |
| 6 | `L-goldbach-reflect-isometry` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0007 · 区间反射的平方范数等距性引理 |
| 7 | `L-goldbach-reflect-orthogonal` | 引理（lemma） | 是 | 新路线 · Theta 反射 · TH-0008 · 正负反射分量的实内积正交引理 |
| 8 | `L-goldbach-reflect-period-alias` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0009 · 周期延拓在端点的混叠校正引理 |
| 9 | `L-goldbach-reflect-unit-support` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0010 · 互素筛在反射下稳定引理 |
| 10 | `L-goldbach-reflect-badpair-diagonal` | 引理（lemma） | 是 | 新路线 · Theta 反射 · TH-0011 · 素数对被互素筛排除时必在对角引理 |
| 11 | `L-goldbach-reflect-unit-mass` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0012 · 素数卷积的非单位对角修正引理 |
| 12 | `L-goldbach-central-window-reflection` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0013 · 中心窗支撑在反射下封闭引理 |
| 13 | `L-goldbach-central-window-units` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0014 · 中心窗单位筛的素数对提取引理 |
| 14 | `L-goldbach-reflection-even-odd-energy` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0016 · 正负反射能量之和恢复原范数引理 |
| 15 | `L-goldbach-reflection-conjugate-phase` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0018 · 单位圆相位反号等于共轭引理 |
| 16 | `L-goldbach-central-block-prime-input` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0023 · 窄素数块的切比雪夫权质量下界引理 |
| 17 | `L-goldbach-central-block-moment-transfer` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0024 · 把窄块素数质量转移到偶目标一阶矩引理 |
| 18 | `L-goldbach-central-first-moment` | 引理（lemma） | 是 | 新路线 · Theta 反射 · TH-0025 · 中心素数卷积在偶数上的一阶矩下界引理 |
| 19 | `L-goldbach-central-sieve-upper` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0026 · 中心素数对数权卷积的上界筛估计引理 |
| 20 | `L-goldbach-central-factor-square` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0027 · 偶目标上奇异因子平方的均值有界引理 |
| 21 | `L-goldbach-central-second-moment` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0028 · 中心素数卷积二阶矩的立方界引理 |
| 22 | `L-goldbach-central-positive-density` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0029 · 正比例偶数拥有线性规模的中心素数质量引理 |
| 23 | `L-goldbach-sieve-residue-dimension` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0030 · 双线性筛的局部禁类重合判别引理 |
| 24 | `L-goldbach-sieve-residue-crt` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0031 · 互素筛模的禁类根数乘法性引理 |
| 25 | `L-goldbach-sieve-residue-boundary` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0032 · 有限区间筛余项由局部根数控制引理 |
| 26 | `L-goldbach-sieve-square-majorant` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0033 · Selberg 平方权支配双素筛的幸存指标引理 |
| 27 | `L-goldbach-sieve-lcm-quadratic` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0034 · 筛平方和展开为最小公倍数二次型引理 |
| 28 | `L-goldbach-sieve-euler-increment` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0035 · 局部因子平方增量具有可求和加权主控引理 |
| 29 | `L-goldbach-sieve-divisor-expansion` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0036 · 奇异因子平方展开为平方自由除数和引理 |
| 30 | `L-goldbach-sieve-squarefree-average` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0037 · 以非负除数权交换倍数平均引理 |
| 31 | `L-goldbach-sieve-moment-superlevel` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0038 · 带阈值的二阶矩超水平集下界引理 |
| 32 | `L-goldbach-bulk-overlap-floor` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0039 · 内区间目标有线性长度的双窗交集引理 |
| 33 | `L-goldbach-bulk-no-alias` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0040 · 零填充后的循环卷积与区间卷积一致引理 |
| 34 | `L-goldbach-bulk-exception-budget` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0041 · 模型均方误差控制零表示目标数引理 |
| 35 | `L-goldbach-bulk-patch-cover` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0042 · 有限个缩放窗口能覆盖整个二倍区间引理 |
| 36 | `L-goldbach-bulk-rounded-cover` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0043 · 取整后中心窗口仍覆盖大规模偶目标引理 |
| 37 | `L-goldbach-bulk-density-one` | 目标（target） | 否 | 新路线 · Theta 反射 · TH-0044 · 内窗口中无中心素数对的偶数为零密度（开放目标） |
| 38 | `L-goldbach-theta-coset-factor` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0045 · 局部单位指标的反射相关精确计数引理 |
| 39 | `L-goldbach-theta-fiber-projection` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0046 · 陪集平均是平方误差最小的近似引理 |
| 40 | `L-goldbach-theta-reflected-fiber` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0047 · 反射交换的纤维平均保持正负分量引理 |
| 41 | `L-goldbach-theta-orthogonal-residual` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0048 · 等变纤维模型的反射误差等于残差自相关引理 |
| 42 | `L-goldbach-theta-partition-refinement` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0049 · 细化局部标签时的平方误差递减量引理 |
| 43 | `L-goldbach-coset-sum-reflection` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0050 · 区间余类反射的精确计数引理 |
| 44 | `L-goldbach-coset-prime-gram` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0051 · 局部模型的素数反射质量化为余类和引理 |
| 45 | `L-goldbach-coset-ap-mass` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0052 · 固定模数各单位余类的归一化素数质量引理 |
| 46 | `L-goldbach-coset-nonunit-bias` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0053 · 非单位余类的素数质量由模数素因子控制引理 |
| 47 | `L-goldbach-coset-model-limit` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0054 · 固定余类模型逼近显式反射局部主项引理 |
| 48 | `L-goldbach-coset-primepower-lift` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0055 · 单位反射对从素模提升到素数幂模引理 |
| 49 | `L-goldbach-coset-unit-crt` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0056 · 互素模的局部反射系数相乘引理 |
| 50 | `L-goldbach-coset-normalized-euler` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0057 · 投影主项的局部 Euler 乘积公式引理 |
| 51 | `L-goldbach-coset-local-obstruction` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0058 · 有限单位模型的唯一奇偶局部障碍引理 |
| 52 | `L-goldbach-coset-rounding-profile` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0059 · 端点余类计数的中心化平方和引理 |
| 53 | `L-goldbach-coset-rounding-singular` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0060 · 局部主项取整误差依赖于有效余类数引理 |
| 54 | `L-goldbach-coset-l2-transfer` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0061 · 用余类素数质量的均方误差控制反射主项引理 |
| 55 | `L-goldbach-coset-nonunit-l2` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0062 · 所有非单位类的平方污染统一受素因子质量控制引理 |
| 56 | `L-goldbach-coset-mean-square-rounding` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0063 · 从标准素数主项过渡到按纤维基数的均方预算引理 |
| 57 | `L-goldbach-coset-logrange-ap` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0064 · 对数幂模数范围的统一余类素数质量估计引理 |
| 58 | `L-goldbach-coset-logrange-model` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0065 · 反射局部主项在对数幂模数上一致成立引理 |
| 59 | `L-goldbach-coset-primepower-ap-budget` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0066 · 统一模数下的真素数与 Mangoldt 质量差引理 |
| 60 | `L-goldbach-coset-primepower-ap-energy` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0067 · 同一模数上的素数幂误差能量界引理 |
| 61 | `L-goldbach-coset-full-period-floor` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0068 · 带反权的余类均方误差转为普通平方和引理 |
| 62 | `L-goldbach-coset-bdh-calibration` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0069 · 大模数平均上的素数余类方差预算引理 |
| 63 | `L-goldbach-coset-most-weighted` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0070 · 大多数模数上的纤维加权误差小于目标尺度引理 |
| 64 | `L-goldbach-coset-sparse-power-block` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0071 · 稀疏素数幂在长模数块上的能量损失引理 |
| 65 | `L-goldbach-coset-euler-lower` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0072 · 所有偶目标的有限局部主项有统一正常数下界引理 |
| 66 | `L-goldbach-coset-unit-energy-upper` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0073 · 单位局部密度模型的能量随模数缓慢增长引理 |
| 67 | `L-goldbach-coset-block-energy-rate` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0074 · 平均纤维误差保留五个对数幂节省引理 |
| 68 | `L-goldbach-coset-block-model-l1` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0075 · 大模数块上反射主项的平均绝对误差趋零引理 |
| 69 | `L-goldbach-coset-block-most-positive` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0076 · 每个大偶数在几乎所有该块模数上具有正投影质量引理 |
| 70 | `L-goldbach-coset-alias-mass` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0077 · 余类反射实际累计哪些不同的素数和引理 |
| 71 | `L-goldbach-coset-alias-rounding` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0078 · 将精确投影质量转成常分母邻和模型引理 |
| 72 | `L-goldbach-coset-zero-shift-share` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0079 · 孤立原目标在常分母投影中的权重引理 |
| 73 | `L-goldbach-coset-divisor-switch` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0080 · 按互补小除数重写非零偏移的模数权引理 |
| 74 | `L-goldbach-coset-block-shift-transform` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0081 · 模数块上的非零偏移质量化为小除数加权的邻和引理 |
| 75 | `L-goldbach-coset-phase-fiber-factor` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0082 · 把偏移相位分配到原始的两个素数余类和引理 |
| 76 | `L-goldbach-coset-phase-decimation` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0083 · 平移相位取有限平均后仅保留倍数偏移引理 |
| 77 | `L-goldbach-coset-twist-l2` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0084 · 去掉中心项后相位能量等于邻和平方质量引理 |
| 78 | `L-goldbach-coset-phase-collision-correction` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0085 · 低采样率的二阶矩含有可计算的交叉偏移引理 |
| 79 | `L-goldbach-residual-class-affine` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0086 · 局部中心化残差卷积消去各余类的仿射观测引理 |
| 80 | `L-goldbach-residual-quadratic-signal` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0087 · 二次观测残留为两个一阶纤维矩的乘积引理 |
| 81 | `L-goldbach-residual-polynomial-order` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0088 · 高阶中心化后卷积的消矩阶数相加引理 |
| 82 | `L-goldbach-residual-test-approximation` | 引理（lemma） | 否 | 新路线 · Theta 反射 · TH-0089 · 将平滑目标权的多项式逼近误差转成残差偏差引理 |

## track = `odd-character-interference`（78 条）

奇特征干扰（odd-character-interference）

| # | id | role | assigned | 中文命题 |
|---:|---|---|---|---|
| 1 | `L-goldbach-zero-index-cross` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0001 · 带重数的非对角和恒等式引理 |
| 2 | `L-goldbach-zero-phase-product` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0002 · 零点对的相位化成频差引理 |
| 3 | `L-goldbach-conductor-average-split` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0003 · 按导子截断保留原平均分母引理 |
| 4 | `L-goldbach-cross-margin-transfer` | 条件（conditional） | 否 | 新路线 · 奇特征干涉 · OC-0004 · 截断裕量与素数幂误差合成引理 |
| 5 | `L-goldbach-dyadic-central-prime-mass` | 目标（target） | 否 | 新路线 · 奇特征干涉 · OC-0005 · 二次幂子族的中心素数对数质量下界（开放目标） |
| 6 | `L-goldbach-unit-anti-range` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0007 · 负同余在支撑内等价于和为模数引理 |
| 7 | `L-goldbach-unit-diagonal-disjoint` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0008 · 大于二的模数上两个单位对角不交引理 |
| 8 | `L-goldbach-odd-kernel-quadratic` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0009 · 奇投影核二次型提取反射卷积引理 |
| 9 | `L-goldbach-cross-repeated-height` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0010 · 同高不同零点副本的正贡献引理 |
| 10 | `L-goldbach-cross-upper-triangle` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0013 · 实交叉项收缩到严格上三角引理 |
| 11 | `L-goldbach-cross-tail-mixed` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0014 · 截断遗漏的双线性交叉项引理 |
| 12 | `L-goldbach-cross-tail-error` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0015 · 截断误差由尾质量和主块幅度控制引理 |
| 13 | `L-goldbach-pp-base-cutoff` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0016 · 素数幂底数的平方根界引理 |
| 14 | `L-goldbach-pp-exp-cutoff` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0017 · 真幂指数的对数上界引理 |
| 15 | `L-goldbach-pp-cubic-base` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0018 · 高次幂底数的立方根界引理 |
| 16 | `L-goldbach-pp-base-unique` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0019 · 非平凡素数幂的底数唯一引理 |
| 17 | `L-goldbach-pp-divisor-coprime` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0021 · 素数幂单位筛化为底数单位筛引理 |
| 18 | `L-goldbach-pp-true-nonprime` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0023 · 真素数幂与素数支撑不交引理 |
| 19 | `L-goldbach-pp-count-squares` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0024 · 平方污染支撑基数界引理 |
| 20 | `L-goldbach-pp-count-cubes` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0025 · 高次幂候选底数的稀疏性引理 |
| 21 | `L-goldbach-pp-reflected-union` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0027 · 反射污染支撑的并集计数引理 |
| 22 | `L-goldbach-pp-l1-budget` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0028 · 归一化有限污染和的上界引理 |
| 23 | `L-goldbach-conductor-dyadic-sum` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0030 · 二次幂的导子损失精确求和引理 |
| 24 | `L-goldbach-conductor-dyadic-scale` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0031 · 二次幂修正的有效衰减阈值引理 |
| 25 | `L-goldbach-conductor-odd-split` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0032 · 反号配对的奇投影平方等于自身引理 |
| 26 | `L-goldbach-conductor-odd-image` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0033 · 奇投影像具有反对称性引理 |
| 27 | `L-goldbach-conductor-odd-fixed` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0034 · 反对称函数在负号固定点为零引理 |
| 28 | `L-goldbach-conductor-high-edge` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0035 · 导子严格阈值的四次幂等价式引理 |
| 29 | `L-goldbach-height-near-phase` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0037 · 近邻零点相位偏离一的线性界引理 |
| 30 | `L-goldbach-height-quadratic-loss` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0038 · 近邻频差的实部二阶损失引理 |
| 31 | `L-goldbach-height-real-product` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0039 · 带复权的实部干涉公式引理 |
| 32 | `L-goldbach-cluster-coherent-energy` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0041 · 一个零点簇的相干能量上界引理 |
| 33 | `L-goldbach-cluster-balanced-energy` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0042 · 簇内能量亏损等于成对距离平方引理 |
| 34 | `L-goldbach-cluster-block-remainder` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0043 · 簇间交叉项由块总幅度恢复引理 |
| 35 | `L-goldbach-signed-positive-spectrum` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0044 · 固定向量二次型的正谱上界引理 |
| 36 | `L-goldbach-signed-cutoff-projector` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0045 · 超过阈值的正谱单独计费引理 |
| 37 | `L-goldbach-signed-norm-insufficient` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0046 · 算子范数与指定方向二次型的反例引理 |
| 38 | `L-goldbach-cross-block-l2-tail` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0047 · 用均方控制跨特征的截断混合误差引理 |
| 39 | `L-goldbach-pp-uniform-removal` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0048 · 对所有有界中心权统一消去真幂污染引理 |
| 40 | `L-goldbach-characters-odd-card` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0049 · 模 n 奇特征的精确计数引理 |
| 41 | `L-goldbach-characters-odd-kernel` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0050 · 真实 Dirichlet 奇特征的有符号正交核引理 |
| 42 | `L-goldbach-characters-primitive-parity` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0051 · 原始诱导特征保持奇性引理 |
| 43 | `L-goldbach-characters-low-conductor-card` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0052 · 按整除关系计算低导子奇特征数引理 |
| 44 | `L-goldbach-characters-dyadic-primitive-count` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0053 · 二幂高层的本原奇特征数引理 |
| 45 | `L-goldbach-characters-dyadic-low-fraction` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0054 · 二次幂子族低导子奇特征的比例界引理 |
| 46 | `L-goldbach-characters-odd-parseval` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0055 · 单位群奇特征 Parseval 的反对角修正引理 |
| 47 | `L-goldbach-characters-diagonal-correction` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0056 · 单位群反射卷积拉回自然数闭区间引理 |
| 48 | `L-goldbach-characters-power-weighted-loss` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0057 · 二幂模数上奇特征的平均对数导子亏损引理 |
| 49 | `L-goldbach-conductor-deficit-layer` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0058 · 每个特征的对数导子亏损按素数层分解引理 |
| 50 | `L-goldbach-conductor-exception-small-level` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0059 · 小商模的奇特征层为空引理 |
| 51 | `L-goldbach-conductor-mean-exact` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0060 · 一般偶模数的平均对数导子亏损公式引理 |
| 52 | `L-goldbach-conductor-small-markov` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0061 · 对数导子亏损控制一般模数的低导子质量引理 |
| 53 | `L-goldbach-mellin-log-support` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0062 · 对数坐标中的对称窗实际支撑引理 |
| 54 | `L-goldbach-mellin-log-identification` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0063 · 临界线 Mellin 权的实对数变量积分公式引理 |
| 55 | `L-goldbach-mellin-derivative-transport` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0064 · 对数窗导数在零点频率侧的乘子引理 |
| 56 | `L-goldbach-mellin-decay-seminorm` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0065 · 由导数半范数给出可核对的频率衰减引理 |
| 57 | `L-goldbach-mellin-phase-regularity` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0066 · 由对数窗一阶矩控制近邻零点的 Mellin 权差引理 |
| 58 | `L-goldbach-mellin-unit-bin-budget` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0067 · 带重数单位高度块的衰减质量估计引理 |
| 59 | `L-goldbach-mellin-weight-tail` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0068 · 由局部零点计数推出带重数高尾一致界引理 |
| 60 | `L-goldbach-mellin-autocorr-diagonal` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0069 · 临界线的对数窗能量恰为中心权平方积分引理 |
| 61 | `L-goldbach-mellin-support-exact-edge` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0070 · 临界位移 log 2 处的自相关也消失引理 |
| 62 | `L-goldbach-mellin-wiener-khinchin` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0071 · 有限窗自相关与平方频谱的精确变换引理 |
| 63 | `L-goldbach-mellin-parseval-constant` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0072 · 校准零点测试函数的 Plancherel 常数引理 |
| 64 | `L-goldbach-mellin-eliminate-prime-side` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0073 · 中心窗使显式公式的素数幂侧完全消失引理 |
| 65 | `L-goldbach-mellin-archimedean-budget` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0074 · 平方 Mellin 权乘对数增长仍可积引理 |
| 66 | `L-goldbach-primitive-window-powers` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0075 · 中心窗内一个坏素点最多留下两个幂次引理 |
| 67 | `L-goldbach-primitive-ramified-total` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0076 · 中心窗中模数坏素点的 Mangoldt 总质量界引理 |
| 68 | `L-goldbach-primitive-ramified-square` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0077 · 中心窗中删去坏素点的平方权代价引理 |
| 69 | `L-goldbach-primitive-induced-discrepancy` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0078 · 诱导特征与原始母特征在中心素数和上的差引理 |
| 70 | `L-goldbach-primitive-mean-power-replacement` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0079 · 按原分母平均的特征功率替换误差引理 |
| 71 | `L-goldbach-diagonal-abel-error` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0080 · 用切比雪夫前缀误差精确表示加权素数对角偏差引理 |
| 72 | `L-goldbach-diagonal-window-variation` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0081 · 对角离散权的总变差只损失一个对数引理 |
| 73 | `L-goldbach-diagonal-riemann-constant` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0082 · 等距采样恢复对角主项中的常数项引理 |
| 74 | `L-goldbach-diagonal-square-power-budget` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0083 · 对角改用真素数时的归一化平方权损失引理 |
| 75 | `L-goldbach-diagonal-quantitative-assembly` | 条件（conditional） | 否 | 新路线 · 奇特征干涉 · OC-0084 · 一维切比雪夫平方根误差推出归一化对角的渐近式引理 |
| 76 | `L-goldbach-mellin-admissible-witness` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0085 · 构造中心有平台的非零对称光滑窗引理 |
| 77 | `L-goldbach-mellin-diagonal-floor` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0086 · 中心平台给对角常数显式的正下界引理 |
| 78 | `L-goldbach-mellin-low-frequency-floor` | 引理（lemma） | 否 | 新路线 · 奇特征干涉 · OC-0087 · 固定中心窗在原点附近保持非退化频谱引理 |
