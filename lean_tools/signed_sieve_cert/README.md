# `signed_sieve_cert` — 第五套零 Mathlib Lean 4 库（Wave 9C）

> 双槽带符号标记除数筛（Wave 8C 工具 1 `tools/signed_divisor_sieve_lab.py`）的**工程化内核版本**。
> 零 Mathlib、零 `sorry`、零自定义 `axiom`、零 `native_decide`；`#print axioms` 仅标准三公理。
> Lean 4.36.0，`lake build` 19 jobs ≈ 90 s（`LEAN_NUM_THREADS=4`）。

## 模块

| 模块 | 内容 | 证明方式 |
|---|---|---|
| `SignedSieve/Sum.lean` | 有限整数和 `sumMap` 的代数规则（加法/减法/常数因子/append/reverse/map/双重和交换/区间反射 `m ↦ n−m`/单点指示子）与核心恒等式 `(a−2b)(c−2d) = ac − 2(ad+bc) + 4bd` | 列表归纳（构造性） |
| `SignedSieve/Defs.lean` | 标记表（Möbius / Liouville / GPY-1 / GPY-2 / 无符号孪生 / **机器定义的二进制 GPY**）、`slot`、`two`、`rho`、`Aint`、`Eint`、M1′ 翻转；**构造性引理** `slot_flip`、`flip_energy`、`flipLam_natAbs`、`two_flip`（对一切 `n` 与一切翻转表成立） | 构造性 |
| `SignedSieve/Identity.lean` | **T1** 精确拟多项式分解 `L·W(n) = n·Aint(n) − Eint(n)`（4 个标记，`1 ≤ n ≤ 48`）、逐对格点余项证书 `pair_count`、双重和展开 `two_slot_expansion`、周期性、`W` 取负见证 | 内核 `decide` |
| `SignedSieve/Price.lean` | **T2** 平衡 `Ω=2` 带价格矩阵 vs K2 阈值 `σ₂* = 357500000/14515587609`：6 个标记全部 `> σ₂*`（且 `> 23·σ₂*`、`> 575/1000`）、带符号价格符号、`Ω=3` 价格为负（TRAP） | 内核 `decide` |
| `SignedSieve/M1Prime.lean` | **T3** M1′ 翻转：均方隐形（`Σ shift·100 < 85·Σ W`）vs 逐点过冲（`n=16` 处 `> 200%`）、逐点/L² `> 2.38`、Möbius 见证 `W(22) = −1 → W*(22) = 19`、构造性翻转恒等式的实例化 | 构造性 + `decide` |
| `SignedSieve/Cert.lean` | 证书模块：标记表 = 从零计算的 `mu` / `(−1)^Ω`、无符号孪生 = `|GPY-1|`、二进制 GPY 表 = `μ(d)·Nat.log 2 (8^1024/d^1024)`、`L = lcm(1..8)`、素性检验 | 内核 `decide` |
| `AxiomsCheck.lean` | 全部 69 条定理的 `#print axioms` | — |
| `Negative/` | 5 条负向测试（均须 exit 1 + `is false`） | — |

## 负向测试

| 文件 | 被篡改的命题 | 反例 |
|---|---|---|
| `BadSignedNonneg.lean` | 带符号双槽权逐点非负 | `W(16) = −2`, `W(22) = −1` |
| `BadPriceBelowSigma.lean` | GPY-1 的 `Ω=2` 价格 `≤ σ₂*` | 价格 `0.5756 = 23.4·σ₂*` |
| `BadM1PrimeL2.lean` | M1′ 过冲被均方控制（`W* ≤ 2W`） | `n = 16`：`W*/W = 3.01` |
| `BadIdentityAtZero.lean` | 分解在 `n = 0` 也成立 | `W(0) = 0` 但 `Eint(0) ≠ 0` |
| `BadMarkerTampered.lean` | 篡改的标记表（`λ_6 = −1`）是 Möbius | `μ(6) = +1` |

## 复现

```powershell
cd D:\hajimi\research_hub\lean_tools\signed_sieve_cert
$env:LEAN_NUM_THREADS = "4"
lake clean; lake build                       # 19 jobs
lake env lean AxiomsCheck.lean               # 69 条 #print axioms
lake env lean Negative/BadSignedNonneg.lean  # 每条都必须 exit 1
python -I tools/emit_markers.py --check      # Python 侧独立复算 decide 见证
```

`tools/emit_markers.py` 只说明数据来源；库本身不信任它——`Cert.lean` 在内核里重新导出每一张表。

## 与 Wave 8C 原型的差异

1. 标记从「`lam : List Int`」升级为函数 `Nat → Int`，翻转表 `F` 成为一等参数；
2. `slot_flip` / `two_flip` / `flip_energy` 是**对一切 `n`、一切翻转表**的构造性定理（原型只有 `n = 22` 的 `decide`）；
3. 价格矩阵用**精确除数和** `w(pq) = Σ_{d | pq, d ≤ R} λ_d`（Wave 8C 实验台的 `marker_price` 在 `p = q` 时把 `λ_p` 计了两次，见 Wave 9C 报告 §2.3）；
4. 增加逐对格点余项证书、双重和展开、周期性、4 个标记的分解与机器定义的二进制 GPY 标记。
