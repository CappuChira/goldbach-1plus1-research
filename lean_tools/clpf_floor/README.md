# clpf_floor — 系数级奇偶地板（CLPF）有限 Bohr 地板的零 Mathlib Lean 4 形式化

> Wave 6C 产物（`job_m78_wave6c_frontier_audit_and_zaeh_clpf`）。Lean 4.36.0，**零 Mathlib / 零 sorry / 零 axiom / 零 native_decide**。

## 形式化的是什么

Wave 5C 提出的 **CLPF（系数级奇偶地板）No-Go 原理**：极点全在 `Re s = σ₀` 的 Dirichlet 级数，其锐系数
`a_N = N^{σ₀}·D(log N) + o(N^{σ₀})`，其中 `D` 是非零概周期函数；因而 `a_N = o(N^{σ₀})` 不可能，
除非所有 Bohr 系数精确相消为零。引擎是一个引理：

> 有限概周期（三角多项式）函数的**均方能量 = Bohr 系数平方和**，
> 故 `sup|D| ≥ √(Σ|c_k|²)`，且 `|D| ≥ √(Σ|c_k|²/2)` 在**正密度**的样本集上成立。

本工程把该引理在 **有限群 (ℤ/2)^d 上的 Walsh 三角多项式** 模型中精确证明（纯整数、无极限、无实数、无开方）：

| 定理 | 内容 |
|---|---|
| `Clpf.sum_chi_mul_eq` / `sum_chi_mul_ne` | Walsh 特征正交性：`Σ_t χ_m(t)χ_{m'}(t) = 2^d·[m = m']` |
| `Clpf.parseval` | **有限 Parseval 恒等式**：频率互异（`NodupMask`）时 `Σ_t D_l(t)² = 2^d·Σ_m c_m²` |
| `Clpf.sup_floor` | **地板**：`∃ t, Σ_m c_m² ≤ D_l(t)²`（即 `sup|D| ≥ ‖c‖₂`） |
| `Clpf.density_floor` | **正密度地板**：记 `S = Σc²`、`L = Σ|c|`，则 `#{t : 2D(t)² ≥ S} · (2L² − S + 1) ≥ 2^d(S+1)` |
| `Clpf.dup_cancel` | **必要性**：频率重复时系数相干叠加，地板可消失（`D [(m,1),(m,−1)] ≡ 0`） |
| `Clpf.no_small` | **不能处处小**：系数不全为零 ⟹ `∃ t, 1 ≤ |D(t)|`（整数值意义下的「非 o(1)」） |

`dup_cancel` 正是 CLPF 原理中「除非 `D ≡ 0`」的形式对应物：只有当**按频率聚合后**的 Bohr 系数全部为零时地板才消失。

## 与连续陈述的关系

* 连续时间 `D(t) = 2Re Σ_j c_j e^{iω_j t}` 的均方恒等式 `mean|D|² = 2Σ|c_j|²` 是本模型的连续类比；
  这里用「离散时间 + 有限群」代替「长窗口」（见 `research_hub/explorations/scripts/wave6c_clpf_floor.py`
  的精确有理/符号框架：有理频率的精确 cyclotomic 恒等式 + 实零点数据的显式窗口界）。
* 频率互异 ⟺ 无精确重合（LI）；频率重合时系数相干叠加，均方是 `Σ_u |A_u|²`（`A_u` 为按频率聚合的系数），
  可以小于 `Σ|c|²`，极端情形为 0。

## 构建与公理审计

```bash
cd research_hub/lean_tools/clpf_floor
LEAN_NUM_THREADS=4 lake build      # 9 jobs
```

`AxiomsCheck.lean` 报告（2026-11-30 本机）：

```
'Clpf.sum_chi_mul_eq'  depends on axioms: [propext, Quot.sound]
'Clpf.sum_chi_mul_ne'  depends on axioms: [propext, Quot.sound]
'Clpf.parseval'        depends on axioms: [propext, Quot.sound]
'Clpf.sup_floor'       depends on axioms: [propext, Classical.choice, Quot.sound]
'Clpf.density_floor'   depends on axioms: [propext, Classical.choice, Quot.sound]
'Clpf.dup_cancel'      depends on axioms: [propext, Quot.sound]
'Clpf.no_small'        depends on axioms: [propext, Classical.choice, Quot.sound]
```

无 `sorryAx`、无自定义 `axiom`、无 `native_decide`。

## 踩坑记录（零 Mathlib Lean 4.36.0）

* `ring` / `linarith` / `by_contra` / `set … with` 均**不在** Lean 核心；改用 `ac_rfl` + `Int.mul_add`/`Int.add_mul`/
  `Int.mul_sub` 的显式改写、`omega`、`Classical.byContradiction`、`let`。
* `Nat.cast_add` / `Int.ofNat_mul` / `Int.abs_add_le` 不存在；用 `Int.natCast_add` / `Int.natCast_mul` /
  `Int.natAbs_add_le`；`exact_mod_cast` 在核心可用。
* `List.sum_const` / `List.sum_le_sum` / `List.map_length` / `List.nodup_map` 不在核心：全部自证（`sum_const'`、
  `sum_le_const_of`、`sum_swap`、`sum_map_mul_left'`、`sum_map_add'`）。
* `DecidableEq (Fin d → Bool)` 无法由核心实例合成：正交性拆成 `m = m'` 与 `m ≠ m'` 两条引理。
* `rw` 对**高阶模式**（`fun x => c * f x`）无法合一：辅助引理一律显式传入函数参数。
