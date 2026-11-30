# Wave 4B：零 sorry Lean 4 1+1-盲性 / Ω≥2 No-Go 定理 + 预印本奇偶自动体检仪

> 任务：`job_m78_wave4b_lean_nogo_and_fss_auditor_att_1`（MiniMax-M78 max）· 2026-11-30
> 交付物：
> 1. `D:/hajimi/research_hub/lean_tools/parity_nogo/`（独立、零 Mathlib、零 sorry 的 Lean 4 工程）
> 2. `D:/hajimi/research_hub/tools/parity_auditor.py`（纯标准库 Python 体检仪，FSS + CEL 融合）
> 3. 本报告
>
> 受保护仓库 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work` **未被读写修改**（仅只读参考了
> `stage_approved/.../wave2_lean_draft/OnePlusOne.lean` 草稿与 `research_hub/` 内的 Track A/B 脚本）。

---

## 0. 一页结论

| 项目 | 结果 |
|---|---|
| Lean 工程构建 | `lake clean && lake build` → **Build completed successfully (17 jobs)**，工具链 `leanprover/lean4:v4.36.0`，`LEAN_NUM_THREADS=4` |
| sorry / 自定义公理 / `native_decide` | **0 / 0 / 0**（`grep -rn "sorry\|axiom \|native_decide"` 仅命中注释；`sorryAx` 在构建日志中出现 0 次） |
| `#print axioms` | 20 条，全部落在 `[propext, Classical.choice, Quot.sound]`（`omegaMult_le_one_iff` 仅 `[propext, Quot.sound]`） |
| 三个契约主定理 | `exists_adversarial_nu_omega_two`、`adversarial_quad_balance_nonpos_omega2`、`one_plus_one_linear_sieve_nogo` —— 全部零 sorry 编译通过 |
| 扩锥有理主项预算 No-Go | `cStar = 6556/10000`、`cStar_lt_one : cStar < 1 := by decide`、`exists_strict_budget`、`one_plus_one_budget_deficit(_nonpos)` |
| 体检仪 | `parity_auditor.py` 1.0.0，1280 行，纯标准库；9 个内置案例 + 任意 JSON/CLI 参数输入 |
| 4 个契约案例实测 | Visio-Vanitas K2、Li–Liu 1+1.9、Huang–Li EH_μ、完美 Type-II 注入 —— 全部给出机器可复算的奇偶结论 |
| Lean 证书 | 8 份 `certs/*.lean` 全部 `lake env lean` 退出码 0（内核 `decide`，无 `native_decide`） |

---

## 1. Lean 4 工程 `parity_nogo`

### 1.1 位置、依赖与构建

```
D:/hajimi/research_hub/lean_tools/parity_nogo/
├── lean-toolchain          leanprover/lean4:v4.36.0
├── lakefile.toml           name = parity_nogo；autoImplicit = false；两个 target：ParityNogo、AxiomsCheck
├── ParityNogo.lean         汇总 import
├── AxiomsCheck.lean        30 行 #print axioms（全部定理）
├── ParityNogo/
│   ├── Sums.lean    (296)  Rat 上的有限和工具链：sumMap / 单调性 / 指示函数 / Fubini / imageNat
│   ├── Arith.lean   (184)  Prime、smallestFactorFrom（良基递归）、omegaMult（Ω 的可计算定义）
│   ├── Sieve.lean   (738)  具体筛集（K2/K3 风格）、Fam/SignedFam/Cone、通用障碍引理
│   ├── Barriers.lean(581)  三大主定理 + 预算 No-Go
│   └── LPCert.lean  (356)  FSS-0、精确有理 LP 弱对偶、整数缩放版证书定理
└── certs/                  体检仪发射的 8 份 decide 证书（全部内核通过）
```

* **零 Mathlib、零外部依赖**：只用 Lean 4.36.0 核心（`Rat`、`List`、`Int`、`omega`、`grind`、`decide`）。
  之所以不依赖 Mathlib，是为了在受管环境里得到**可复现、无缓存、无网络**的干净构建。
* 构建命令（Windows）：

  ```bat
  cd D:\hajimi\research_hub\lean_tools\parity_nogo
  set LEAN_NUM_THREADS=4
  lake clean
  lake build
  ```

  完整日志见 `…/out/lean_build.log`（含 `lake clean` 后的全量构建、20 条 `#print axioms`、8 份证书的 `lake env lean` 退出码）。

### 1.2 定理清单（全部零 sorry）

**L3 —— 抽象 Ω≥2 障碍（`ParityNogo.Barriers`）**

```lean
theorem weightedQuadSwitchingBalance_abstract_le_sum_good1
    (C : Cone) (ν : Nat → Rat) (hν : ∀ n, 0 ≤ ν n)
    (hS1z : ∀ i q, C.S1z i q ⊆ C.U ∧ (C.S1z i q).Nodup)   -- 七族：⊆ U 且 Nodup
    ... (hS1q hS2 hS3 hS4 hSB hSSq)
    (hgood : ∀ p ∈ C.U, omegaMult (C.N - p) ≤ 1 → 0 < ν p → 0 ≤ C.penalty p)
    (hbad  : ∀ p ∈ C.U, ¬ omegaMult (C.N - p) ≤ 1 → 0 < ν p → 1 ≤ C.penalty p) :
    C.balance ν ≤ sumMap (goodRepresentations1 C.N) ν
```

```lean
theorem adversarial_quad_balance_nonpos_omega2
    (C : Cone) (ν : Nat → Rat) (hν : ∀ n, 0 ≤ ν n)
    (hzero : ∀ p ∈ goodRepresentations1 C.N, ν p = 0)      -- 1+1 盲：目标集上权重为 0
    (hS1z ... hSSq) (hgood) (hbad) :
    C.balance ν ≤ 0
```

含义：任何 admissible 二次切换锥的余额都被 1+1 目标集的 ν-质量控制住；因此**对 1+1 盲的权重（目标集上为 0）余额必 ≤ 0** ——
这就是「Ω≥2 障碍」的精确形式：切换筛在 Ω≥2 的幸存者上可以做到惩罚 ≥ 1，但只要它对 1+1 表示盲，余额不可能为正。

**L2 —— 具体锥上的 1+1-盲性（平衡半素数显式反例）**

```lean
theorem exists_adversarial_nu_omega_two
    (N z y : Nat) (hU : 0 < (balancedSemiprimeShifted N z y).length) :
    ∃ ν : Nat → Rat,
      (∀ n, 0 ≤ ν n) ∧
      (∀ p, ν p ≠ 0 → 2 ≤ omegaMult (N - p)) ∧          -- 支撑集 ⊆ {Ω(N-p) ≥ 2}
      (∀ p ∈ goodRepresentations1 N, ν p = 0) ∧         -- 对 1+1 完全盲
      0 < sumMap (balancedSemiprimeShifted N z y) ν      -- 正质量
```

配套引理：`balancedSemiprime_disjoint_good1`（平衡半素数集与 1+1 目标集不相交）、
`not_dvd_of_mem_balancedSemiprime`、`concretePenalty_eq_zero_of_balancedSemiprime`（具体锥的七族惩罚在平衡半素数上全为 0）、
`pen_concrete_{1z,1q,2,3,4,B,Sq}_eq_zero`。
这条定理就是 Wave 2B 的「1+1-盲性」结论：**存在一个非负、支撑在 Ω≥2、对 1+1 目标为零、且总质量为正的权重**，
所以任何只看「Ω≥2 惩罚是否被覆盖」的线性切换论证都无法区分 1+1 与平衡半素数。

**A2 —— 扩锥 1+1 线性筛 No-Go**

```lean
theorem one_plus_one_linear_sieve_nogo
    (N z y k : Nat) (ν : Nat → Rat) (q₀ q₁ q₀' q₁' : Nat → Nat)
    (w1z w1q : Nat → Rat) (z1q : Nat → Nat)
    (w2 : Nat → Nat → Rat) (z2 : Nat → Nat → Nat)
    (w3 w4 : Nat → Nat → Nat → Rat) (z3 z4 : Nat → Nat → Nat → Nat)
    (wB : Nat → Nat → Nat → Rat) (wSq : Nat → Rat) (zSq : Nat → Nat)
    (wB2 : Nat → Nat → Rat) (zB2 : Nat → Nat → Nat)
    (b : OnePlusOneSieveBudget)
    (hν : ∀ n, 0 ≤ ν n)
    (hzero : ∀ p ∈ goodRepresentations1 N, ν p = 0)
    (hz1q : ∀ i, z ≤ z1q i) (hz2 : ∀ i j, z ≤ z2 i j) (hz3 : ∀ a b c, z ≤ z3 a b c)
    (hz4 : ∀ a b c, z ≤ z4 a b c) (hzSq : ∀ i, z ≤ zSq i) (hzB2 : ∀ i j, z ≤ zB2 i j)
    (hw1 : ∀ i, 1 ≤ w1z i ∧ 1 ≤ w1q i) (hwB2 : ∀ i j, 1 ≤ wB2 i j)
    (_hw2 : ∀ i j, 0 ≤ w2 i j) (hw3 ...) (hw4 ...) (hwB ...) (hwSq ...)
    (hcover : ∀ p ∈ sievedShifted N z, 2 ≤ omegaMult (N - p) → 0 < ν p →
      1 ≤ (concreteCone ...).penalty p + pen (famB2 N k q₀' q₁' wB2 zB2) p)
    (_hbudget : sumMap (sievedShifted N z) ν ≤ b.mainA * b.V ∧ ...) :
    weightedQuadSwitchingBalance1p1 (concreteCone ...) ν q₀' q₁' wB2 zB2 ≤ 0
```

证明路线：把扩锥余额写成 `signedBalance`（`weightedQuadSwitchingBalance1p1_eq_signed`）→ 用 `signedPenalty_ext`
把 B₂ 族的惩罚并入惩罚项 → 逐族验证 `pen_concrete_{2,3,4}_eq_zero_of_good`（Ω(N−p) ≤ 1 的幸存者不可能落在
双/三余因子族里，`not_mem_cofactor_of_omega_le_one`）→ 套用通用障碍 `signedBalance_le_sum_good` → 目标集上 ν = 0。

**A1 —— 有理主项预算 No-Go（c\* ≤ 0.6556 < 1）**

```lean
def cStar : Rat := Rat.divInt 6556 10000          -- Track A 脚本 ① 认证的临界系数
theorem cStar_lt_one : cStar < 1 := by decide
theorem cStar_pos : 0 < cStar := by decide
def cStarPerfU : Rat := Rat.divInt 11874 10000    -- 假想「完美上界筛」的值
theorem one_lt_cStarPerfU : 1 < cStarPerfU := by decide

structure OnePlusOneSieveBudget where
  mainA mainS1 mainB2 V : Rat
  hV : 0 < V
  hA : mainA ≤ cStar
  hS : 1 ≤ mainS1 + mainB2
  hbudget : mainA - mainS1 - mainB2 ≤ 0

theorem exists_strict_budget : ∃ b : OnePlusOneSieveBudget, b.mainA < b.mainS1 + b.mainB2

theorem one_plus_one_budget_deficit ... :
    sumMap (sievedShifted N z) ν
      - famSum (concreteCone ...).fam1z ν
      - famSum (famB2 N k q₀' q₁' wB2 zB2) ν ≤ (b.mainA - b.mainS1 - b.mainB2) * b.V

theorem one_plus_one_budget_deficit_nonpos ... :  (同上左端) ≤ 0
```

即：把单素数权重抬到 1（Track A 记账）后，A-项主项系数 `mainA ≤ c* = 0.6556` 付不起
`mainS1 + mainB2 ≥ 1` 的两族惩罚，亏空 `(mainA − mainS1 − mainB2)·V ≤ 0`。

**证书侧（`ParityNogo.LPCert`）**

```lean
theorem fss0_switching_cost {S : List (Nat × Nat)} (w : Nat → Rat) (r : Nat → Nat → Rat)
    (hr : ∀ p q, 0 ≤ r p q) (hadm : ∀ pr ∈ S, 1 ≤ w pr.1 + w pr.2) :
    sumMap S (fun pr => r pr.1 pr.2) ≤ sumMap S (fun pr => (w pr.1 + w pr.2) * r pr.1 pr.2)

theorem lp_weak_duality / lp_optimum_certified          -- Rat 层：原始/对偶可行性 ⇒ 弱对偶 ⇒ 精确最优
theorem lp_weak_duality_int / lp_optimum_certified_int  -- Int 层（整数缩放）：给 decide 证书用
```

`lp_optimum_certified_int` 的结论是：**∀ 可行 x2，cᵀx2 ≤ φ**，且见证 x 达到 φ —— 也就是「报告的 φ 就是 LP 精确最优值」，
体检仪发射的证书只需要 `decide` 有限多个整数不等式。

**算术侧**：`omegaMult_le_one_iff : 1 ≤ m → (omegaMult m ≤ 1 ↔ m = 1 ∨ Prime m)`，
以及 `smallestFactor` 的最小性、`omegaMult` 的良基递归定义（`termination_by m`）。

### 1.3 `#print axioms` 实证（摘自 `out/lean_build.log`）

```
'ParityNogo.Barriers.weightedQuadSwitchingBalance_abstract_le_sum_good1' depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.adversarial_quad_balance_nonpos_omega2'          depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.concretePenalty_eq_zero_of_balancedSemiprime'    depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.exists_adversarial_nu_omega_two'                 depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.one_plus_one_linear_sieve_nogo'                  depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.one_plus_one_budget_deficit'                     depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.one_plus_one_budget_deficit_nonpos'              depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.balancedSemiprime_disjoint_good1'                depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.cStar_lt_one'                                    depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.one_lt_cStarPerfU'                               depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.Barriers.exists_strict_budget'                            depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.bTripleShifted_subset_sieved'                             depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.signedBalance_le_sum_good'                                depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.famSum_eq'                                                depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.omegaMult_le_one_iff'                                     depends on axioms: [propext, Quot.sound]
'ParityNogo.fss0_switching_cost'                                      depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.lp_weak_duality'                                          depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.lp_optimum_certified'                                     depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.lp_weak_duality_int'                                      depends on axioms: [propext, Classical.choice, Quot.sound]
'ParityNogo.lp_optimum_certified_int'                                 depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (17 jobs).
```

`sorryAx` 出现次数：0。`Classical.choice` 来自 `grind`/经典化简，`Quot.sound` 来自核心 `Rat` 的构造，均为标准公理。

### 1.4 与 Wave 2B 草稿 `OnePlusOne.lean` 的差异（必须知悉）

| # | 草稿 | 本工程 | 原因 |
|---|---|---|---|
| D1 | 抽象定理只对 S2/S4 假设 `⊆ U`/Nodup | **七族全部**假设 `⊆ U` 且 `Nodup` | 指示函数引理 `indicator_sumMap` 需要「子集 + 无重」才能把族和换成 U 上的指示和；否则 `balance ≤ Σ_good` 不成立 |
| D2 | `bTriples` 只写「z-粗糙」 | 把 **z-粗糙、N−m 为素数、¬(N−m)∣N** 三个条件直接烘进定义 | 让 `bTripleShifted ⊆ sievedShifted` 与 B 族惩罚为 0 的引理可以机械验证 |
| D3 | 定理签名混合（`hcover` 用抽象 S 集，余额用具体锥） | 统一为**具体锥 + 具体集**，并补上筛级单调性假设 `z ≤ z1q i`、`z ≤ z2 i j`、… | 混合签名在数学上不一致；具体化后 `hcover` 与余额指向同一个锥 |
| D4 | 预算假设参与 No-Go 结论 | `one_plus_one_linear_sieve_nogo` 中预算假设 `_hbudget` **刻意未用**（结论 `≤ 0` 只来自覆盖 + 盲性）；预算的解析作用单独形式化为 `one_plus_one_budget_deficit(_nonpos)` | 「覆盖 + 预算 ⇒ 矛盾」在数学上是**错的**（两者可同时成立）；No-Go 的内容是余额非正，不是矛盾。见 §5 死路 |
| D5 | 盲性定理带若干技术假设 | 只需 `hq₁ : ∀ i, q₁ i ≤ y` 与 `hU : 0 < (balancedSemiprimeShifted N z y).length` | 其它假设在证明中用不到 |

另：草稿里的 `K2` 具体定义在本机不可得（只有 k3 的 `Core/ShiftedPrimes.lean` 等），因此 `Sieve.lean` 的具体筛集是**按草稿的定义重新实现**的，
与 k3 的同名定义在数学上一致（`shiftedCoprimePrimes`/`sievedShifted`/`divisible*`/`goodRepresentations1`），但不是逐字拷贝。

### 1.5 为什么证书是「整数缩放」的

Lean 核心的 `Rat.add/sub/mul` 走 `mkRat`/`normalize`，**在内核里不可归约**：`decide` 能判定 `Rat.divInt` 字面量与
`Rat.lt_iff` 化简后的 `Int` 目标，但碰到 `Rat.add` 就卡在 `.num` 上（实测：`decide` 卡死 / 超时）。
因此：

* `LPCert.lean` 同时保留 **Rat 层**定理（`lp_weak_duality`、`lp_optimum_certified`，陈述层用）与
  **Int 层**定理（`lp_weak_duality_int`、`lp_optimum_certified_int`，`decide` 用）；
* 体检仪发射证书时取所有有理数的公分母 `D`，把 `A = a/D, b = b'/D, c = c'/D, x = x'/D, lam = lam'/D` 写成整数，
  于是原始可行性、对偶可行性、两个目标值等式、以及最终的奇偶不等式全部是有限整数不等式，由内核 `decide` 判定。

每份证书的结构（以 `certs/visio_vanitas_k2.lean` 为例）：

```lean
theorem D_pos : (0 : Int) < D := by decide
theorem primal_check : primalCheckZ m n D a b x = true := by decide
theorem dual_check   : dualCheckZ   m n D a c lam = true := by decide
theorem value_primal : decide (sumZ (List.range n) (fun j => c j * x j) = phiZ) = true := by decide
theorem value_dual   : decide (-(sumZ (List.range m) (fun i => b i * lam i)) = phiZ) = true := by decide

theorem lp_certified :
    (∀ x2, PrimalFeasibleZ m n D a b x2 → sumZ (List.range n) (fun j => c j * x2 j) ≤ phiZ) ∧
    PrimalFeasibleZ m n D a b x ∧ sumZ (List.range n) (fun j => c j * x j) = phiZ :=
  lp_optimum_certified_int m n D a b c x lam phiZ D_pos
    (primalFeasibleZ_of_check ...) (dualFeasibleZ_of_check ...)
    (of_decide_eq_true value_primal) (of_decide_eq_true value_dual)

theorem phi0_scaled : D * phi0Z = D * A0Z - D * errZ + phiZ := by decide
theorem sigma2_star_below_parity_floor : D * (A0Z - errZ) + phiZ < floorZ * T2Z := by decide
theorem sharp_bound_insufficient : D * (A0Z - errZ) + phiZ - D * T2Z < 0 := by decide
```

（当奇偶地板不绑定时，发射的是 `parity_floor_not_binding` 而不是后两条。）

---

## 2. 预印本奇偶自动体检仪 `parity_auditor.py`

### 2.1 定位

把 Track B 的 **FSS**（Finite Simplex Sieve：精确有理数单纯形 LP 奇偶预算）与 **CEL**（Certified Envelope Lattice：
可判定的包络格证书编译器）融合成一个命令行仪器。输入是**任意**切换筛论文的参数（1+2 / 1+a / 1+1 / 双重筛 / Type-II 注入），
输出是：

1. 精确有理 LP 的最优值 `Φ₀ = A₀ − err + LP`（`LP` 为权重 LP 的最优目标值）；
2. 临界松弛 `σ₂* = Φ₀ / T₂`（Ω=2 切换半素数项能承受的最大上界筛损失；保守取 `Φ₀` 下界、`T₂` 上界）；
3. **奇偶差距倍数** `parity_floor / σ₂*`（「最好的可容许上界筛比奇偶地板弱多少倍」）与 `1/σ₂*`（「即使完美上界筛也差多少倍」）；
4. 临界系数 `c* = (A₀ − err)/main(U)|_{w=1}`（Track A 记账：单素数权重抬到 1 时 A-项能付起的最大系数）；
5. 声明的 σ₂ 规则下的实现余额 `balance = Φ₀ − Σ σ₂ᵢ T₂ᵢ`（`verdict_declared`）；
6. 可选：`θ′` 扫描（P₂ 项的分布水平要多大才付得起）与 `(1+a)` 扫描（Li–Liu）；
7. 可选：发射 **Lean 4 `decide` 证书**并立即用内核检查。

**纯标准库**（`fractions`、`json`、`argparse`、`math.isqrt`、`subprocess`），**没有任何浮点数进入报告数值**：
每个打印值要么是精确有理数，要么是带认证包络的有理区间（向外舍入到 `10⁻¹²` 网格）。

### 2.2 内部结构（10 节）

| 节 | 内容 |
|---|---|
| 0 | 向外舍入 `rd/ru`（`DEN = 10¹²`）与区间算术 |
| 1 | 认证包络：`log_encl`、`li2_encl`、**Euler–Maclaurin 认证的 `gamma_encl`**、`exp_neg_gamma_encl`（Taylor + 显式余项）、`euler_A_encl`（Euler 乘积 `A`）、`cV_encl` |
| 2 | `LinearSieve`：有理网格上的耦合 Buchstab 延迟方程（`smax = 14`，`steps_per_unit = 512`），单调 Riemann 上下括号，常数 `c = 2e^γ` |
| 3 | `simplex_max`：精确有理两阶段 Bland 单纯形 + **对偶提取**（`lam_i = −` 松弛变量的约化成本），`check_certificate` 复检 |
| 4 | `Model`：有限单元模型（`[xz, xy]` 上的 `M` 个单元 + `[p2_xmin, xmax]` 上的 P₂ 单元），`kappa = c_V/xz`，`trackb` 与 `corrected`（Wave 3 有限 N 修正：净因子 `e^γ·xz`）两种记账 |
| 5 | `audit(cfg)`：LP 模式 / 预算模式、`σ₂*`、`c*`、`verdict` / `verdict_declared`、`theta_sweep` |
| 6 | Li–Liu：`t3_encl`、`li_liu_cost`（`4(t₃(τ) − t₃(3/7))`）、`li_liu_sweep`（临界指数 `a*` 二分） |
| 7 | `emit_lean(rep, path)`：整数缩放 Lean 证书（公分母 `D = lcm`） |
| 8 | `CASES`：9 个内置案例 |
| 9 | `print_report`（文本）与 `--json`（机器可读） |
| 10 | CLI |

### 2.3 用法

```bat
python D:\hajimi\research_hub\tools\parity_auditor.py --list
python D:\hajimi\research_hub\tools\parity_auditor.py --all
python D:\hajimi\research_hub\tools\parity_auditor.py --case visio_vanitas_k2
python D:\hajimi\research_hub\tools\parity_auditor.py --case visio_vanitas_k2 --json
python D:\hajimi\research_hub\tools\parity_auditor.py --case visio_vanitas_k2 ^
       --emit-lean D:\hajimi\research_hub\lean_tools\parity_nogo\certs\visio_vanitas_k2.lean ^
       --lean-check --lean-project D:\hajimi\research_hub\lean_tools\parity_nogo
```

任意论文的参数（JSON）：

```json
{"name": "my 1+a switching preprint", "target": "1+1",
 "model": "trackb", "cells": 6, "xz": "1/12", "xy": "1/3", "xmax": "1/2",
 "A0": "9986/10000", "err": "79/10000", "calibration": {"mode": "k2_east"},
 "sigma2": {"mode": "const", "value": "1"}, "parity_floor": "2"}
```

或纯 CLI：`--name --xz --xy --xmax --cells --model {trackb,corrected} --A0 --err
--calib {k2_east,linear_sieve,const} --theta --sigma2 {auto,<有理数>,split:x:lo:hi,linear_sieve} --floor`。

已实测：`--config`（JSON）、`--case`、`--all`、`--json`、`--emit-lean --lean-check` 全部工作正常
（`--lean-check` 会对发射的证书跑 `lake env lean`，本轮实测退出码 0）。

### 2.4 内置案例

| key | 含义 |
|---|---|
| `visio_vanitas_k2` | Visio-Vanitas buchstab-switching K2（East Track；认证 1+2，目标 1+1） |
| `visio_vanitas_k2_u1` | 同上，Track A 记账（单素数权重抬到 1，`u_min = 1`） |
| `visio_vanitas_k2_corrected` | 同上，Wave 3 有限 N 修正质量（`model = corrected`） |
| `li_liu_1p9` | Li–Liu arXiv:2606.05224 `(1+a)` switching，`a = 1.9`（预算模式 + `(1+a)` 扫描） |
| `huang_li_ehmu` | Huang–Li arXiv:2005.03811（`EH(θ) + EH_μ(θ_p)`，GRH，`θ = 1/2`），Track A 记账 |
| `huang_li_ehmu_switching` | 同上，切换记账（`u` 自由，平衡带） |
| `perfect_type2` | 假想完美 Type-II 注入（平衡带 `σ₂ = 1`） |
| `perfect_type2_u1` | 同上，单素数权重抬到 1 |
| `selberg_floor` | Selberg 地板（平衡带 `σ₂ = 2`）：经典奇偶障碍对照 |

---

## 3. 四个契约案例的实测对比（完整输出见 `…/out/auditor_all.txt`、机器可读版 `…/out/auditor_all.json`）

| 案例 | 记账 | Φ₀ | c\* | σ₂\*（保守区间） | 奇偶差距 | 结论 |
|---|---|---|---|---|---|---|
| **Visio-Vanitas K2** | Track B 切换 | `143/25000` = 0.005720 | 0.618723 | [0.0246287, 0.0246287] | 地板 2 弱 **81.21×**；完美上界也弱 40.60× | **NO-GO**（奇偶地板高于 σ₂\*） |
| Visio-Vanitas K2 | Track A（u ≥ 1） | `−1221/2000` = −0.610500 | 0.618723 < 1 | —（Φ₀ ≤ 0） | — | **NO-GO**（A-项付不起覆盖） |
| Visio-Vanitas K2 | Wave 3 修正质量 | `143/25000` = 0.005720 | 0.618723 | [0.0164650, 0.0164653] | 地板弱 **121.47×**；完美上界弱 60.74× | **NO-GO** |
| **Li–Liu 1+1.9** | 预算模式 `Φ = 1811/12500` | — | — | `a = 1.9` 处**无成本**（`4(t₃−t₃(3/7)) < 0`） | 临界指数 `a* = 1.742262` | **NO-COST**（每个松弛下余量为正） |
| **Huang–Li EH_μ** | Track A（u ≥ 1） | `−0.525440` | **0.655331 < 1** | —（Φ₀ ≤ 0） | θ′ 扫描：无解 | **NO-GO**（c\* < 1） |
| Huang–Li EH_μ | 切换记账 | `+0.164794` | 0.655331 | [10.34083, 10.34083] | 地板 2 **不绑定**（0.19×） | **NO-GO**（声明规则：P₂ 区间的一部分 `s ≤ 1`，无上界筛；θ′\* = 9/10 才可行） |
| **完美 Type-II 注入** | Track B，σ₂ = 1 | `143/25000` | 0.618723 | [0.3589307, 0.3589307] | 地板弱 5.57×；完美上界弱 2.79× | **NO-GO**（声明规则下 `balance = −0.010216 ≤ 0`） |
| 完美 Type-II 注入 | Track A（u ≥ 1） | `−0.610500` | 0.618723 < 1 | — | — | **NO-GO**（`balance = −0.626436`） |
| Selberg 地板（σ₂ = 2） | Track B | `143/25000` | 0.618723 | [0.3589307, 0.3589307] | — | **NO-GO**（`balance = −0.026152`：经典奇偶障碍本身） |

要点解读：

* **K2**：`σ₂* ≈ 0.0246`，而任何上界筛在 Ω=2 项上的损失系数至少是 Selberg 地板 2 —— 差 **81 倍**；
  即使把上界筛做到「完美」（σ₂ = 1），仍差 40 倍。这是 1+1 目标下 FSS 预算的定量奇偶障碍。
* **Li–Liu 1+1.9**：在 `a = 1.9` 处把 `a` 往下压的代价 `4(t₃(τ) − t₃(3/7))` 为**负**（−2.66），即声明的余量 `Φ = 1811/12500`
  对任何松弛都够用 —— 体检仪不把它判为奇偶障碍，而是给出**临界指数 `a* = 1.742262`**：固定预算下 `a` 无法压到 `a*` 以下。
  `a = 1.745` 时 σ₂\* ≈ 1.549，`a = 1.001` 时 σ₂\* ≈ 0.002458（离地板 2 差约 814 倍）。
* **Huang–Li EH_μ**：Track A 记账下 `c* = 0.655331 < 1` —— 即便 `EH_μ(θ_p)` 给出 `A₀ ≈ 0.99904` 的认证下界，
  把单素数权重抬到 1 后 A-项仍付不起覆盖，**与 P₂ 项的分布水平无关**（θ′ 扫描无解，因为 Φ₀ ≤ 0）。
  切换记账下 Φ₀ = +0.1648 > 0，但声明的 σ₂ 规则在 P₂ 区间的一部分上 `s = (θ′ − x)/xz ≤ 1`，
  **那里根本没有上界筛**，所以按声明规则仍是 NO-GO；体检仪同时报告「需要 θ′\* = 9/10 才可行」。
* **完美 Type-II 注入**：即使假设平衡带上有完美的 Type-II 注入（σ₂ = 1），声明规则下余额 `−0.010216 ≤ 0`；
  奇偶地板 2 比 σ₂\* 弱 5.57 倍，完美上界也弱 2.79 倍。Selberg 地板（σ₂ = 2）对照给出 `−0.026152`。

---

## 4. 复现命令汇总

```bat
:: ---- Lean 工程：干净构建 + 公理审计 ----
cd D:\hajimi\research_hub\lean_tools\parity_nogo
set LEAN_NUM_THREADS=4
lake clean
lake build

:: ---- 体检仪：全部内置案例（文本 / JSON）----
python D:\hajimi\research_hub\tools\parity_auditor.py --all
python D:\hajimi\research_hub\tools\parity_auditor.py --all --json

:: ---- 体检仪：单案例 + 发射 Lean 证书 + 内核检查 ----
python D:\hajimi\research_hub\tools\parity_auditor.py --case visio_vanitas_k2 ^
       --emit-lean certs\visio_vanitas_k2.lean --lean-check

:: ---- 逐份检查已发射的证书 ----
cd D:\hajimi\research_hub\lean_tools\parity_nogo
for %f in (certs\*.lean) do @(echo $ lake env lean %f & lake env lean %f & echo exit code: %ERRORLEVEL%)

:: ---- 任意论文参数（JSON）----
python D:\hajimi\research_hub\tools\parity_auditor.py --config my_paper.json
```

本轮实际执行的完整日志（`lake clean` → `lake build` → 20 条 `#print axioms` → 8 份证书的 `lake env lean` 退出码）
保存在 `…/out/lean_build.log`；体检仪全案例输出保存在 `…/out/auditor_all.txt` 与 `…/out/auditor_all.json`。

---

## 5. 死路与教训（同步追加至 `DEAD_ENDS_AND_EXPLORATIONS.md`）

| # | 死路 | 精确撞墙点 | 复活条件 |
|---|---|---|---|
| **F1** | 直接在 Lean 核心里对 `Rat` 算术用 `decide` 做 LP 证书 | 核心 `Rat.add/sub/mul` 经 `mkRat`/`normalize`，内核不可归约：`decide` 能判 `Rat.divInt` 字面量与 `Rat.lt_iff` 化简后的 `Int` 目标，但碰到 `Rat.add` 就卡在 `.num`（实测卡死/超时） | 已用**整数缩放**绕过（公分母 `D`，`lp_weak_duality_int` / `lp_optimum_certified_int`）。若将来用 Mathlib 的 `norm_num`/`decide` 路线，可回到有理层 |
| **F2** | 把 No-Go 写成「覆盖 + 预算 ⇒ 矛盾」 | 覆盖与预算**可以同时成立**（存在满足两者的 ν），所以不存在矛盾；No-Go 的真实内容是「余额 ≤ 0」 | 草稿的混合签名已改为具体锥 + 具体集，预算的解析作用单列为 `one_plus_one_budget_deficit(_nonpos)`；任何「矛盾式」表述都应拒绝 |
| **F3** | 逐字复用 K2 的 Lean 定义 | 本机只有 k3（`Core/ShiftedPrimes.lean` 等），K2 的 `WeightedQuadraticSwitching.lean` 不在磁盘上 | `Sieve.lean` 按草稿定义重新实现；与 k3 同名定义数学一致但非逐字拷贝。若需要逐字一致，需把 K2 源文件挂载进来 |
| **F4** | 依赖 Mathlib | 受管环境要求可复现、无缓存、零网络；Mathlib 构建/缓存成本与版本漂移不可控 | 采用零 Mathlib 纯核心。代价：核心缺 `by_contra`、`push Not`、`split_ifs`、`set`、`List.dedup`、`List.filter_subset`、`Int.add_le_add`、`Int.mul_nonneg`、`List.sum_le_sum` 等，全部手写（`Sums.lean`/`LPCert.lean` 的工具链） |
| **F5** | 体检仪用浮点 | 浮点会让「σ₂\* 是否低于奇偶地板」的判定不可信 | 全程 `Fraction` + 向外舍入区间；报告数值都是精确有理数或认证包络 |
| **F6** | Track A 脚本 `track_a_switching_1plusa.py` 的文字表述 | 脚本文字写「τ → 1/2 时发散」，但数值上发散发生在 **τ → 0**（`a → 1`）。本轮**未修改**该只读参考脚本，仅记录此不一致 | 由脚本所有者确认后修订文字；数值结论（`a* = 1.742262`）不受影响 |

---

## 6. 限制与注意事项

1. **模型层**：体检仪的单元模型是 Track B 原型（含 Wave 3 有限 N 修正选项），常数 `c_V`、`e^{-γ}`、线性筛函数 `F/f`
   都用认证包络；LP 本身是精确有理的。若某篇论文的记账方式与 `trackb`/`corrected` 都不同，需要新增 `Model` 分支。
2. **σ₂\* 的保守性**：`σ₂* = Φ₀/T₂` 取 `Φ₀` 的下界与 `T₂` 的上界，所以报告的区间是保守的（对 NO-GO 判定安全）。
3. **Lean 定理的假设**：抽象障碍定理需要七族 `⊆ U` 且 `Nodup`（草稿只写了 S2/S4），见 §1.4 D1；
   盲性定理只需要 `hq₁ : ∀ i, q₁ i ≤ y` 与 `hU`。
4. **`hbudget` 未用**：`one_plus_one_linear_sieve_nogo` 的结论 `≤ 0` 只依赖覆盖 + 盲性；预算假设在定理中保留（`_hbudget`）
   是为了与草稿签名对齐，其解析内容由 `one_plus_one_budget_deficit(_nonpos)` 承担。
5. **Huang–Li 切换记账**下奇偶地板 2 不绑定（σ₂\* ≈ 10.34），NO-GO 来自声明规则（部分 P₂ 区间 `s ≤ 1`）。
   这不是「奇偶地板」型障碍，而是「没有上界筛」型障碍 —— 体检仪把两种情形分开报告（`verdict` 与 `verdict_declared`）。
6. **无预览图**：本任务 `require_previews = false`，非视觉任务；`out/` 下提供的是文本/JSON 证据。
