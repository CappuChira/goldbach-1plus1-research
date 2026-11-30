# 研究路线图（54 条 track）

> 自动生成自 `D:/hajimi/goldbach-work/research/gaps.json` 的 `tracks` 字段（2026-11-29 拉取）
> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1

共 **54** 条 track。每条含中英标题、描述与 `feeds`（它支撑哪条下游 track）。

## `theta-reflection`

- **标题**：Theta 提升与素数反射 / Theta lifts and prime reflection
- **描述（中文）**：固定测试向量，比较正负反射范数；核心缺口是同一归一化下的算术匹配与严格间隔。 建议从中心卷积一阶矩、上界筛或局部因子二阶均值开始；这些中间结果允许剩余例外。
- **Description**: Fix both test vectors and compare their norms with one normalization. Arithmetic matching and strict separation remain open. Start with the central first moment, the sieve envelope or the local second moment; these allow exceptional targets.
- **feeds**：`representations`

## `odd-character-interference`

- **标题**：奇特征零点干涉 / Odd-character zero interference
- **描述（中文）**：固定偶模数，保留相位、重数和原平均分母；目标是截断交叉项的逐点单侧裕量。
- **Description**: Keep phases, multiplicities and the original denominator. Seek a one-sided margin at each even modulus.
- **feeds**：`powers`, `exceptions`

## `representations`

- **标题**：把素数对变成可估计的量 / From prime pairs to a weighted sum
- **描述（中文）**：为傅里叶系数提取和换权误差提供有限卷积恒等式。
- **Description**: Finite convolution identities for coefficient extraction and changes of weight.
- **feeds**：`powers`, `integrals`, `exceptions`

## `powers`

- **标题**：剔除真素数幂 / Remove higher prime powers
- **描述（中文）**：将 Λ 卷积换回只含素数的卷积，并定量控制误差。
- **Description**: Convert the Mangoldt correlation to primes and bound the correction.
- **feeds**：`progressions`

## `residues`

- **标题**：计算每个模数的局部障碍 / Count admissible residue pairs
- **描述（中文）**：给奇异级数提供可证明的局部因子，从素模数推广到合数。
- **Description**: Supply local factors for the singular series, from primes through composite moduli.
- **feeds**：`series`, `rational-model`

## `series`

- **标题**：给局部修正乘积建立下界 / Lower-bound the local product
- **描述（中文）**：把有限局部计数归一化，控制乘积截断，以便估计主弧主项。
- **Description**: Normalize local counts and control truncated products for the major-arc main term.
- **feeds**：`arc-budget`

## `fourier`

- **标题**：建立有限傅里叶变换 / Build the finite Fourier transform
- **描述（中文）**：在有限循环群上验证正交性、反演与能量公式，为检查圆法系数提供独立模型。
- **Description**: Use character orthogonality, inversion and energy on a finite cyclic group as an independent coefficient model.
- **feeds**：`integrals`

## `integrals`

- **标题**：提取圆法积分系数 / Extract continuous Fourier coefficients
- **描述（中文）**：逐项验证单位圆、截断权和主次弧分割的积分操作。
- **Description**: Verify integration on the unit interval, truncated weights, and the partition into arcs.
- **feeds**：`arc-budget`, `exceptions`

## `progressions`

- **标题**：从同余类到主弧指数和 / From progressions to rational frequencies
- **描述（中文）**：先组织剩余类上的 Λ 质量，再通过分部求和传递误差。若采用 GRH，各结论保留该假设。
- **Description**: Organize Mangoldt mass by residue and transport errors by partial summation. Keep GRH explicit where used.
- **feeds**：`rational-model`

## `rational-model`

- **标题**：计算有理频率的主项 / Evaluate rational main terms
- **描述（中文）**：从单位根和与几何核出发，建立主弧近似的可计算模型。
- **Description**: Combine unit-root sums with the geometric kernel to model the main arcs.
- **feeds**：`arc-budget`

## `arc-budget`

- **标题**：主弧下界与次弧抵消 / Major-arc gain and minor-arc cancellation
- **描述（中文）**：两条攻关任务采用同一套弧宽、权和阈值定义。两项估计若都成立，可得到充分大偶数的结论，阈值以下仍需另证。
- **Description**: Both research targets use the same arcs and weights. Together they would cover sufficiently large evens. Values below the resulting threshold require a separate proof.

## `exceptions`

- **标题**：估计例外集合并识别平均界的局限 / Control exceptional sets and track what averages imply
- **描述（中文）**：这些任务可给出几乎处处的结果。要排除最后一个例外，还需要逐点输入或把整数计数严格压到一以下。
- **Description**: These estimates can give almost-all results. Eliminating the last exception needs pointwise information or an exceptional count strictly below one.

## `rh-strip-geometry`

- **标题**：临界带与反射零点 / Strip geometry and reflected zeros
- **描述（中文）**：对照 prim_reflect 和 strip；把所需的零点条件写在前提中。
- **Description**: Trace prim_reflect and strip; keep the zero-location input explicit.
- **feeds**：`progressions`

## `rh-zero-blocks`

- **标题**：带重数的截断零点和 / Truncated zero sums with multiplicity
- **描述（中文）**：以有限指标记录重数；从 LFunction_eq_zero_re 只取实部信息，再处理各块系数。
- **Description**: Index multiplicities separately; extract real parts from LFunction_eq_zero_re and estimate the coefficients.
- **feeds**：`progressions`

## `rh-euler-loss`

- **标题**：从本原特征转回原模数 / Euler-factor losses under change of modulus
- **描述（中文）**：从 prim_zero 的有限欧拉因子出发，区分单个因子的非消失、有限乘积的误差与总预算。
- **Description**: Follow prim_zero; separate nonvanishing, product stability and the total cost.
- **feeds**：`progressions`

## `rh-residue-blocks`

- **标题**：把剩余类的估计合并成频率估计 / From residue-class errors to frequency bounds
- **描述（中文）**：借鉴 everyCharacter_of_row 逐块归并；保持模数、权函数与频率统一。
- **Description**: Use the block assembly in everyCharacter_of_row; keep the modulus, weight and frequency fixed.
- **feeds**：`progressions`

## `rh-moving-weights`

- **标题**：把区间误差转成平滑权误差 / Transfer interval bounds to smooth weights
- **描述（中文）**：先控制权的离散差分，再用已知的前缀和误差做分部求和。
- **Description**: Bound discrete variation before summation by parts against prefix discrepancies.
- **feeds**：`arc-budget`

## `rh-pair-errors`

- **标题**：将单侧素数误差传给二元卷积 / Propagate one-variable errors into binary convolution
- **描述（中文）**：固定同一个目标偶数；在有限反射卷积内展开两个输入，保留交叉项的符号。
- **Description**: Keep the target fixed, expand both inputs in the reflected convolution, and track the cross term.
- **feeds**：`arc-budget`

## `rh-grh-windows`

- **标题**：从 GRH 分布估计到区间主项 / GRH progression estimates on moving windows
- **描述（中文）**：先核对上游任意模数的零点命题，再从本项目 grh-progression-error 的单端点界推导；保留 GRH 前提。
- **Description**: Check the upstream all-moduli zero statement and derive from the project's grh-progression-error endpoint bound. Keep GRH explicit.
- **feeds**：`progressions`

## `rh-central-support`

- **标题**：中央表示的支撑、重数和逐点缺口 / Central support, multiplicity and pointwise gaps
- **描述（中文）**：在中央窗口做集合计数；将密度输入同真正的逐点配对输入分开。
- **Description**: Count candidates on the central window. Distinguish marginal density from a pointwise overlap bound.
- **feeds**：`arc-budget`

## `arc-perturbation`

- **标题**：从单变量主弧逼近到二元系数误差 / Propagate major-arc approximation into the binary coefficient
- **描述（中文）**：沿用有理频率附近的 Λ 指数和估计，量化平方、积分和多个弧段累加的损失。最后仍须单独证明逐点次弧下界。
- **Description**: Start with the Mangoldt estimate near a rational frequency. Track the cost of squaring and integrating across arcs; pointwise minor-arc cancellation remains open.
- **feeds**：`arc-budget`

## `modulus-certificates`

- **标题**：为主弧模型建立模数系数表 / Build the major-arc coefficient table
- **描述（中文）**：调用一般 Ramanujan 和，再核对 Möbius 值与单位类数；频率分子保持任意互素。
- **Description**: Apply the Ramanujan sum identity and certify the totient and Möbius coefficient.
- **feeds**：`arc-budget`

## `minor-truncation`

- **标题**：次弧：先剔除立方根以下的素数 / Minor arcs after removing small primes
- **描述（中文）**：保持原题的弧和频率；先用低段长度与 Parseval 控制低低、低高项，再单独攻高高项的有符号下界。
- **Description**: Keep the original arcs and frequency. Use the short support and Parseval on the small terms, then study the signed bulk.
- **feeds**：`arc-budget`

## `frontier-medium-arc-scales`

- **标题**：前沿一：中弧 Siegel/Gallagher/BV 模数带子猜想 / Frontier 1: Medium-arc Siegel, Gallagher, and BV modulus-band sub-conjectures
- **描述（中文）**：将主弧补集分为中弧核、中弧裙边与深次弧，无条件证明 Ramanujan-Fejér 模型非负性，并将中弧按模数尺度精细拆分为 Siegel 准多项式带、Gallagher 无对数零点密度带与 Bombieri-Vinogradov 越界带五个开放子猜想。
- **Description**: Partition minor arcs into medium core, skirt, and deep zones; prove unconditional Fejér model positivity; and split medium-arc approximation into 5 open sub-conjectures across Siegel, Gallagher, and BV modulus bands.
- **feeds**：`arc-budget`

## `frontier-type2-dyadic-matrix`

- **标题**：前沿二：深次弧 Vaughan 双线性 Type-II 十格点猜想矩阵 / Frontier 2: Ten-cell dyadic Type-II × Type-II bilinear conjecture matrix
- **描述（中文）**：在深次弧上先无条件完成 L² Parseval 换权并消去所有初段与 Type-I 交叉项，将未知核心压缩为四段 Type-II 二分带交织出的十个双线性元胞，精准分离可攻克角格点与真正的奇偶性核心 (n^(1/3), n^(2/3)]。
- **Description**: Unconditionally swap to Λ and eliminate all Type-I terms on deep minor arcs, compressing the open core to 10 dyadic Type-II × Type-II cells that isolate the parity core (n^(1/3), n^(2/3)].
- **feeds**：`frontier-medium-arc-scales`, `arc-budget`

## `frontier-moment-antispike`

- **标题**：前沿三：四阶矩、3/4 幂 saving 与反尖峰平滑传递猜想 / Frontier 3: Fourth-moment, 3/4 power-saving, and anti-spike transfer conjectures
- **描述（中文）**：深次弧四阶矩上界收到反证（#2508），暂停该题的正向领取，等待 Lean 对冻结声明的否定进行核验。3/4 逐点估计与二阶矩—反尖峰传递仍分别开放。
- **Description**: A refutation of the deep fourth-moment bound is under review (#2508). Positive claims on that task are paused pending kernel verification. The three-quarters estimate and second-moment/anti-spike transfer remain open.
- **feeds**：`arc-budget`

## `frontier-grh-and-zero-chains`

- **标题**：前沿四：GRH 压缩等价链、无 Siegel 零点与 3/5-BV 水平 / Frontier 4: GRH equivalence chain, no Siegel zeros, and 3/5-BV level
- **描述（中文）**：用 GRH 将中弧彻底消去并把深次弧的开放困难隔离出来，同时独立刻画排除 Siegel 零点、水平 3/5 的 Bombieri-Vinogradov 分布与扩展至 √n 尺度的次弧带等经典前沿猜想。
- **Description**: Use GRH to clear the medium zones and isolate deepMinor, while formalizing classic frontier conjectures on Siegel zeros, level-3/5 BV distribution, and √n-scale arcs.
- **feeds**：`frontier-medium-arc-scales`, `arc-budget`

## `frontier-spatial-sinc-conjectures`

- **标题**：前沿五：物理空间素数关联与 Ramanujan-sinc 核子猜想 / Frontier 5: Spatial prime correlation and Ramanujan-sinc kernel sub-conjectures
- **描述（中文）**：完全脱离指数和平方估计，将次弧积分精确拆解为对角主项与低模近带、低模远带、高模带三个空间 Ramanujan-sinc 卷积和，提供纯物理空间攻关接口。
- **Description**: Bypass exponential-sum squaring by splitting the minor-arc integral into the diagonal prime-pair term minus three explicit spatial Ramanujan-sinc regimes.
- **feeds**：`arc-budget`

## `bilinear-minor-dispersion`

- **标题**：有理逼近与次弧指数和 / Rational approximation and minor-arc sums
- **描述（中文）**：为每个次弧点找到既约有理逼近，控制该逼近下一个分母长度区间上的倒弦长之和，并将指数和的一致估计转化为三元傅里叶系数的上界。
- **Description**: Locate a reduced rational on each minor arc, bound a block of reciprocal chords near that rational, and turn a uniform exponential-sum estimate into a ternary coefficient bound.
- **feeds**：`arc-budget`

## `character-arc-windows`

- **标题**：特征与分母扩窗 / Characters and extended arcs
- **描述（中文）**：在有限特征和与实际弧带上核验例外项、模数扩窗和均方预算。
- **Description**: Compute exceptional character terms, arc extensions and mean-square budgets with the actual denominators and masks.
- **feeds**：`frontier-grh-and-zero-chains`, `frontier-medium-arc-scales`, `odd-character-interference`

## `deep-moment-refutation`

- **标题**：深次弧四次矩反驳 / Deep fourth-moment refutation
- **描述（中文）**：用独立 ID 提交旧上界的严格否定。
- **Description**: Submit a proof of the exact negation of the retired upper bound under a distinct ID.
- **feeds**：`frontier-moment-antispike`

## `deuring-heilbronn-and-25b-cert`

- **标题**：二次高斯和与二百五十亿验证 / Quadratic Gauss sums and a 25-billion certificate
- **描述（中文）**：计算素数模二次高斯和的范数，展示例外误差预算中统一导子阈值的障碍，并以有限证书验证素数对数卷积的正性。
- **Description**: Evaluate the prime-modulus quadratic Gauss norm, exhibit the obstruction to a uniform conductor cutoff in the exceptional budget, and certify finite prime-log positivity.
- **feeds**：`rational-model`, `arc-budget`, `representations`

## `dyadic-reflection`

- **标题**：二进反射与 Levent GRH 零点公式 / Dyadic reflection and the Levent GRH explicit formula
- **描述（中文）**：固定一个偶数，按二进余类拆出反射相关，再用本原特征和与带重数的零点和替换细层。粗层预算、零点替换误差与真实零点相位是三项独立工作。
- **Description**: Fix the even target. Expand its reflected correlation by dyadic residue classes and use primitive character sums and zeros with multiplicity on fine layers. The coarse budget, the replacement error and the actual zero phases require separate estimates.
- **feeds**：`odd-character-interference`, `representations`

## `effective-threshold-bridge`

- **标题**：显式截断与哥德巴赫终点 / Effective cutoffs and the Goldbach endpoint
- **描述（中文）**：给出保证弧不相交的数值阈值，拼接连续区间的有限证书，并在同一阈值处衔接有限范围的正性与主弧、次弧估计。
- **Description**: Make the arc-disjointness cutoff numerical, join consecutive finite certificates, and connect finite positivity to major- and minor-arc bounds at a common threshold.
- **feeds**：`arc-budget`

## `exception-density-bridge`

- **标题**：次弧矩与二元哥德巴赫例外数 / Minor-arc moments and binary Goldbach exceptions
- **描述（中文）**：对指示函数截取的素数指数和平方，其傅里叶系数的模平方可求和估计。结合各主弧系数的下界与次弧指数和的上界，可控制倍增区间内的例外数。
- **Description**: Sum the squared Fourier coefficients of the masked prime square. A lower bound on each major coefficient and an upper bound on the minor-arc sum then bound the number of exceptions in a dyadic interval.
- **feeds**：`exceptions`, `arc-budget`

## `exceptional-set-four-sevenths`

- **标题**：无条件哥德巴赫例外集 4/7 界 / An unconditional 4/7 Goldbach exceptional-set bound
- **描述（中文）**：在同一例外集口径下，把 Pintz–Althöfer 公开预印本的 7/12 指数降至 4/7。
- **Description**: Improve the exponent 7/12 in Pintz–Althöfer v1 to 4/7 on the same set without zero-free hypotheses.
- **feeds**：`arc-budget`

## `explicit-major-and-ten-billion`

- **标题**：显式主弧估计与百亿验证 / Explicit major arcs and the ten-billion certificate
- **描述（中文）**：给出主弧模型的数值下界，用等差数列的偏差控制逼近误差，并验证至一百亿的素数对数卷积正性。
- **Description**: Give the modeled major arcs a numerical lower bound, bound their approximation error by discrepancies in arithmetic progressions, and certify prime-log positivity through ten billion.
- **feeds**：`rational-model`, `arc-budget`, `representations`

## `explicit-sieve-analytic-inputs`

- **标题**：显式筛法与素数分布解析输入 / Explicit sieve and prime-counting analytic inputs
- **描述（中文）**：面向显式哥德巴赫与陈氏筛的完整解析与筛法前置题组（共 21 题）：Schoenfeld RH 素数计数链（L-A1..L-A6）、Grenié–Molteni / Johnston–Starichkova GRH 算术级数素数链（L-B1..L-B6）、无条件显式 Mertens 素数倒数和链（L-C1..L-C5）、Montgomery–Vaughan 乘性大筛不等式（πN + Q² 与锐利 N + Q²），以及潘承洞–丁夏畦/陈景润无条件切换半素数经典上界。
- **Description**: Complete explicit analytic & sieve prerequisite suite (21 tasks): Schoenfeld RH prime-counting (L-A1..L-A6), Grenié–Molteni / Johnston–Starichkova GRH primes in arithmetic progressions (L-B1..L-B6), unconditional explicit Mertens reciprocal prime sums (L-C1..L-C5), Montgomery–Vaughan multiplicative large sieve (πN + Q² and sharp N + Q²), and unconditional Pan–Ding / Chen switched semiprime upper bounds.
- **feeds**：`rh-grh-windows`, `progressions`, `finite-rfc-third`, `large-sieve-dispersion`

## `explicit-skirt-inputs`

- **标题**：裙边与显式算术输入 / Skirts and explicit arithmetic inputs
- **描述（中文）**：隔离第四带自由变量、小分母裙边核及显式等差数列常数。
- **Description**: Isolate the free variable in band four, the small-modulus skirt kernel and explicit progression constants.
- **feeds**：`frontier-type2-dyadic-matrix`, `frontier-medium-arc-scales`, `representations`

## `farey-inverse-sieve`

- **标题**：新路线 · Farey 分母对与逆元筛 / New route · Farey denominator pairs and the inverse sieve
- **描述（中文）**：在同一个偶数的 Farey 插入层上给中心窗分母加上逆元标记。比较全窗 CRT 和分窗模双曲线计数，再按最小素因子计算筛损失。
- **Description**: Label the central denominator pairs on a single Farey insertion layer by their inverses. Compare full-window CRT counts with modular hyperbola counts in subwindows, then group sieve losses by the least prime factor.
- **feeds**：`representations`

## `finite-and-ternary-bridges`

- **标题**：有限验证、三元素数表示与例外集 / Finite verification, ternary representations, and exceptions
- **描述（中文）**：验证一百万以内的二元哥德巴赫命题，将三元主弧下界转化为素数表示，并由倍增区间内的例外数推出累积上界。
- **Description**: Verify binary Goldbach through one million, turn a ternary major-arc lower bound into a representation, and pass from dyadic exception counts to a cumulative bound.
- **feeds**：`arc-budget`, `exceptions`, `representations`

## `finite-rfc-second`

- **标题**：小偶数覆盖续批 / Finite-range coverage II
- **描述（中文）**：在计算边界外核验真素数对，提升粗数轮模，并精确计数陈氏候选中的平方余项。
- **Description**: Verify prime pairs above the computation boundary, lift the rough-number wheel and count square remainders among Chen candidates.
- **feeds**：`representations`

## `finite-rfc-third`

- **标题**：小偶数覆盖第三批 / Finite-range coverage III
- **描述（中文）**：核验已发表端点以后的素数对，推进固定主弧的误差和余量，并改进有限范围的素因子数与陈氏计数界。
- **Description**: Verify further prime pairs above the published cutoff, bound errors on fixed major arcs and improve the finite-range factor and Chen count estimates.
- **feeds**：`representations`

## `large-sieve-dispersion`

- **标题**：法里分数间距与解析大筛 / Farey spacing and the analytic large sieve
- **描述（中文）**：估计三角和在分母不超过 Q 的既约分数处的模平方总和。该估计对起始频率一致成立。
- **Description**: Bound the total squared size of a trigonometric sum sampled at reduced fractions with denominator at most Q. The estimate is uniform in the starting frequency.
- **feeds**：`arc-budget`

## `linnik-all-range`

- **标题**：全范围显式 Linnik–Goldbach / All-range explicit Linnik–Goldbach
- **描述（中文）**：在 GRH 与已发表的 4·10¹⁸ 以内二元哥德巴赫验证下，证明每个偶数 N ≥ 28 都是两个素数加恰好 12 个二的正整数次幂之和。父题按 4·10¹⁸ 二进制桥梁与高区圆法输入拆分；高区再拆为初等的不可拆分元组上界与 GRH 下的加权表示数下界。解析部分复用 explicit-sieve-analytic-inputs 路线中的显式公式、零点计数与算术级数素数题。
- **Description**: Under GRH and the published binary Goldbach verification up to 4·10¹⁸, show that every even N ≥ 28 is two primes plus exactly 12 positive powers of two. The target splits into a binary-expansion bridge below about 1.89·10²² and a high-range circle-method input; the high range splits further into an elementary unsplittable-tuple upper bound and a GRH lower bound for a weighted representation count. The analytic side reuses the explicit-formula, zero-counting and primes-in-progressions tasks of explicit-sieve-analytic-inputs.
- **feeds**：`minor-truncation`

## `liouville-dilation`

- **标题**：Liouville 相关的整除膨胀 / Dilation of Liouville correlations
- **描述（中文）**：对固定目标量化素因子整除条件下的二元 Liouville 相关。一般偶数的符号和与真素数对的联系仍开放。
- **Description**: Quantify two-point Liouville correlation under prime divisibility at a fixed target. Its sign for general even targets and its relation to prime pairs remain open.

## `major-arc-model-assembly`

- **标题**：主弧模型 / The major-arc model
- **描述（中文）**：确定既约频率处的拉马努金因子，以等差数列上的偏差估计有理中心附近的素数指数和，并给出截断核积分的显式下界。
- **Description**: Identify the reduced-frequency Ramanujan factor, control the prime sum near a rational center by progression discrepancies, and give an explicit floor for the truncated kernel integral.
- **feeds**：`rational-model`, `arc-budget`

## `rough-fifth-parity`

- **标题**：在固定偶数上区分素数与三因子补数 / Distinguish primes from triple products at a fixed even target
- **描述（中文）**：在同一粗筛候选集上估计三因子项数和反射的刘维尔函数和，以恢复中央素数对的下界。
- **Description**: Control triple products and the reflected Liouville sum on the same sifted support to recover central prime pairs.
- **feeds**：`representations`, `arc-budget`

## `selberg-large-sieve-and-power-saving`

- **标题**：尖锐大筛不等式与次弧幂次节省 / Sharp large sieve and power-saving minor arcs
- **描述（中文）**：控制分离点上的指数和及次弧素数指数和，并将更强的全圆模型误差估计转化为二元哥德巴赫例外的累积计数界。
- **Description**: Control exponential sums at separated points and on minor arcs. Relate a stronger uniform circle-model estimate to the cumulative number of binary Goldbach exceptions.
- **feeds**：`arc-budget`, `exceptions`

## `signed-factor-windows`

- **标题**：有符号因子与移位窗 / Signed factors and shift windows
- **描述（中文）**：展开真实双线性权，比较冻结深弧遮罩上的偶移平均与指定系数。
- **Description**: Unfold the arithmetic bilinear weights and compare even-shift averages with the prescribed coefficient under a fixed deep-arc mask.
- **feeds**：`frontier-type2-dyadic-matrix`, `frontier-moment-antispike`

## `type2-dyadic-corner`

- **标题**：Type-II 二进角胞的结构输入 / Structural inputs for the Type-II dyadic corner cell
- **描述（中文）**：把 Type-II 角胞 (1,1) 的深次弧积分拆成三块可独立验证的结构输入：宽弧带的闭性、Fejér 核的平方展开，以及 Möbius 截断恒等式。
- **Description**: Split the deep-minor integral of the Type-II corner cell (1,1) into three independently checkable inputs: closedness of the wide-arc band, the Fejér square expansion, and the truncated Möbius identity.
- **feeds**：`frontier-type2-dyadic-matrix`

## `unconditional-circle-milestones`

- **标题**：圆法的无条件里程碑 / Unconditional circle-method milestones
- **描述（中文）**：素数指数和的对数节省给出三素数表示，并控制二元哥德巴赫例外的个数。
- **Description**: Logarithmic savings for prime exponential sums give ternary representations and bound the number of binary exceptions.
- **feeds**：`arc-budget`, `exceptions`

## `vaughan-bilinear`

- **标题**：沃恩恒等式与双线性指数和 / Vaughan’s identity and bilinear exponential sums
- **描述（中文）**：在次弧系数的一类和二类指数和中保留乘积截断与频率间距。
- **Description**: Retain product cutoffs and frequency spacing in the Type I and Type II sums that enter the minor-arc coefficient.
- **feeds**：`arc-budget`

## `wide-arc-signed-remainder`

- **标题**：扩宽弧区的无条件积分下界 / Unconditional signed bounds on widened arcs
- **描述（中文）**：保留已证低模数弧带，按距有理数的尺度拆分其余扩宽弧区，控制总积分中的负贡献。
- **Description**: Reuse the proved low-modulus skirt and split the remaining widened arcs by distance to rational points.
- **feeds**：`frontier-medium-arc-scales`
