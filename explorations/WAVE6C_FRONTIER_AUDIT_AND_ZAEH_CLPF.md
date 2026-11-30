# Wave 6C：前沿仓库四级审计 + ZAEH 真实零点实测 + CLPF 地板形式化

> 作业：`job_m78_wave6c_frontier_audit_and_zaeh_clpf_att_1`（contract_rev = 1）· 执行者：MiniMax-M78 max · 2026-11-30
> 配套脚本：`research_hub/explorations/scripts/wave6c_{zaeh_real,clpf_floor,summary_preview}.py`（纯标准库）
> 输出：`research_hub/experiments/wave6c/`（`wave6c_zaeh_real.out` 146 KB、`wave6c_clpf_floor.out`、`wave6c_zaeh_summary.{md,json}`、`audit/`、`previews/`）
> Lean 工程：`research_hub/lean_tools/clpf_floor/`（Lean 4.36.0，零 Mathlib）
> 死路登记：`DEAD_ENDS_AND_EXPLORATIONS.md` §16（6C-E1 … 6C-N2）；巡检汇总：`NEWS_WATCH.md` 末尾「Wave 6C」节

---

## 0. 一页结论

| 目标 | 本轮结论 | 层级 |
|---|---|---|
| ① `2batsloverandomartifactromps-dotcom/goldbach-frontier` @`5d25f215`（自述无假设 29/225、K=4） | **L1 通过**（标题级陈述与教科书定义逐字一致）；**L2 未执行**（最小可读闭包 677 模块 + Mathlib `0df444a`，全量 6,675 模块，`lean/heavy` 需 29 GB/模块，本机无专用构建机）；**L3 部分通过**（`Goldbach.Unconditional` 依赖锥 5,220 模块 / 711,393 行 **0 个禁用构造**；vendored GRH `Statements.lean`/`Main.lean` 与上游 git blob **字节一致**；两份 level-3 证书 **从零独立重算成功**）；**L4 未执行**。数学可信度**全部归结**到 vendored GRH 形式化证明 + 其上的「大谱 + 带标记除数筛 + 有限 LP 证书」新论证（无可读证明、未经评审、本轮未构建） | 🟠 未采信为已验证 |
| ② `yumehanab1/goldbach-wide-signed-unconditional` @`02495b62` | **诚实的阶段归档**（自述「原题的无条件下界仍未证明」）；两份快照 0 禁用构造；`GRH ⟹ 原题下界` 的链条逐行核对无误；与本地受保护仓 `goldbach-work` 的定义**只读比对一致**；奇素数障碍（`Re D_p/n → −e^{−6c}`，`n=2p³`）手算复核 → **吸收进障碍库**（6C-E3） | 🟢 |
| ③ `bill137sxj/goldbach-1-plus-1.74695` @`3ad33a5`（Su & ChatGPT） | **L2 通过**：6 个 `.lean` 在本机 Lean 4.36.0 全部编译，仅标准三公理；但 Lean 部分只是**计数蕴含**（Li 下界与 Chan 上界作为假设），解析内容全在假设里。`parity_auditor.py` 预算模式：**四个目标全部 NO-GO**（所需分布水平距 Selberg 地板 2 差 2.3×10⁴–1.4×10⁵ 倍；固定预算的临界指数 `a* ≈ 1.749999`，四个目标都够不着） | 🟢 Lean / 🔴 奇偶 |
| Zenodo 24660098（Reece Stout，GRH 后果综述与分类） | 摘录分类表第 28 行、Thm 7.1/7.2、Linnik `L` 现状；**综述明确：GRH 库约 1700 万行、无人类可读证明** | ⚪ 文献 |
| CLPF（系数级奇偶地板） | **严格定理陈述 + 零 Mathlib Lean 形式化**（Walsh 模型：Parseval、sup 地板、正密度地板、`dup_cancel` 必要性、`no_small`）+ **精确有理/符号框架**（ℚ[x]/Φ_Q 恒等式 4/4 OK、显式 N 序列）+ **真实零点上的显式窗口界**（`L₀ = 2C/S = 17.8595`，`sup|D| ≥ 0.059322`，`N ≥ 5.7×10⁷`） | ⚫ 精确 |
| ZAEH（零点可加能量） | **首次在真实零点上的实测**（ζ + 34 个本原 L 函数，24 个零点对）：**未发现算术异常峰**。高度坐标计数能量 `V_det` 真实/GUE-CROSS ≈ 1.5–2.9（CROSS 22 对均值 1.76），即真实零点在和坐标**并不**是次 Poisson 的 GUE-CROSS 行为，而接近 GUE-SAME / Poisson；细尺度近重合能量 `R(δ)` 与 GUE-CROSS、Poisson 在 1–4% 内一致（δ=0.005 时真实/GUE-C = 0.95–0.98）；无 LI 违例迹象。**Wave 5C 报告中的基线 0.26/0.55/1.17 无法由其脚本复现，本轮更正** | 🟢 可复算 |

**一句话**：三个新仓里没有能改变我方路线图的东西——frontier 是「形式化外壳完整、数学论证未验证」的高价值待复核目标；wide-signed 给了我们一条**条件性 Siegel 型障碍**；Su–ChatGPT 的 Lean 是干净的但结论被奇偶预算否决。原创侧：CLPF 地板从「数值观察」升级为**Lean 定理 + 精确有理定理**；ZAEH 从「GUE 基线」升级为**真实零点实测**，并顺带纠正了 Wave 5C 的三个基线数字。

---

## 1. 审计方法与本轮实际达到的层级

### 1.1 捕获与红线

* 06:00 巡检标记的三个仓在**独立工作区** `work/audit_clones/` 做 shallow clone（`--depth 1`），不接触任何受保护本地仓。
* 需要与本地对照时只做**只读**比对（`D:\hajimi\goldbach-work` 的 `narrow/cutoff/width/integrand/primeWeight/cap` 定义；未修改、未 `git reset`、未覆盖）。
* 下载的第三方产物（GRH release-lib 481 模块、Zenodo PDF/文本）各自放在独立新目录，脚本放在别处并以路径参数传入；读取它们的 Python 以 `-I` 运行。

### 1.2 四级阶梯（本库 Wave 4B/5B 沿用的定义）

| 级 | 含义 | 本轮手段 |
|---|---|---|
| **L1** 陈述保真 | 形式陈述是否就是它声称的数学命题（定义展开、量词、阈值、常数） | 读 `Challenge.lean`/`STATEMENTS.md`/定理体；与教科书定义和我方仓逐字比对 |
| **L2** 第三方构建 | 在**我方**机器、我方工具链下从源码构建并让内核检查 | `lean`/`lake build`；`#print axioms` |
| **L3** 独立比对器 | 不依赖对方的构建系统/脚本的独立核验 | 禁用构造扫描、依赖锥闭包、上游 blob 摘要比对、证书从零重算、我方 `parity_auditor.py` |
| **L4** 多内核 | 第二内核 / 独立检查器（`lean4lean`、`nanoda`、`con-leche`、export + replay） | 本轮无（无构建产物可 replay） |

### 1.3 禁用构造扫描

`work/scripts/lean_scan.py` 与 `closure_scan.py`（已复制到 `experiments/wave6c/audit/scripts/`）在**去注释、去字符串**后的源码上匹配：
`sorry`、`admit`、`axiom`、`native_decide`、`unsafe`、`opaque`、`extern`、`implemented_by`、`ofReduceBool`、`skipKernelTC`、`partial`、`sorryAx`。
依赖锥按多 `srcDir`（`lean/`、`lean/vendor/grh-compact/src`、`release-lib`、`bridge`、`pnt`、`heavy`）解析 `import`，从根模块做闭包。

---

## 2. 仓库 ①：`goldbach-frontier`（自述无假设 29/225 + K=4）

### 2.1 捕获信息

| 项 | 值 |
|---|---|
| commit | `5d25f215`（2026-11-29 21:52Z pushed，06:00 巡检捕获） |
| 规模 | 6,434 个文件；6,376 个 `.lean`；912,354 行 |
| 工具链 | Lean `v4.33.1` + Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` |
| 上游依赖 | `lsernau/grh-lean` @`72fead10`（compact 版，vendored）+ `leanprover-community/riemann-hypothesis` @`40e56bab`（481 模块，不随仓分发，靠 `fetch_original_library.sh` 下载） |
| 自述状态 | 113 条 level-1 定理 + 3 条 level-2（19/150）+ 2 份 level-3 精确有理证书 |

### 2.2 L1：陈述保真 —— **通过（标题级）**

关键定义（`lean/Goldbach/Defs.lean:118`、`lean/Goldbach/ClassicalForm.lean:10`）：

```lean
noncomputable def sumFailures (X : ℕ) : Finset ℕ :=
  (Icc X (2 * X)).filter (fun n => Even n ∧ ¬ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n)

def classicalFailures (X : ℕ) : Finset ℕ :=
  (Finset.Icc 4 X).filter (fun n => Even n ∧ ¬ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n)
```

* 两者都是**教科书定义**（二进例外集 / 初始区间例外集），无偷换（没有把「不是两个素数之和」弱化成「不是两个素数或 1 之和」之类）。
* 标题定理（`Goldbach.Unconditional.goldbach_unconditional_classical_twenty_nine_225ths`）：
  `∀ θ > 29/225, ∃ C > 0, ∀ X ≥ 1, |classicalFailures X| ≤ C·X^θ`。`29/225` 的字面在 `Challenge` abbrev、`DoubleSieve6Compact225`、`Unconditional`、`ClassicalForm225` 四处**逐字一致**。
* 教科书形式由已证引理 `classical_bound_of_dyadic_bound`（几何级数，`r = (1/2)^θ`）从二进形式推出——这一步是标准推导，文本核对无误。
* `linnik_four_powers_grh_unconditional`（`lean/Goldbach/Unconditional/Companions.lean:368`）：

```lean
∃ N₀ : ℕ, ∀ N ≥ N₀, Even N →
  ∃ p q ν₁ ν₂ ν₃ ν₄ : ℕ,
    Nat.Prime p ∧ Nat.Prime q ∧ 1 ≤ ν₁ ∧ 1 ≤ ν₂ ∧ 1 ≤ ν₃ ∧ 1 ≤ ν₄ ∧
    p + q + 2 ^ ν₁ + 2 ^ ν₂ + 2 ^ ν₃ + 2 ^ ν₄ = N
```

  证明体是 `Goldbach.linnik_four_powers_grh LFunction_eq_zero_re`——即 **GRH 作为定理**（vendored compact 版）代入。无假设、无 `sorry`。
* 「无假设」的含义因此是：**把 Dirichlet GRH 当作已证定理**。这与 2026-11-20 Alpöge–Claude 的形式化 GRH 发布是同一件事；本轮**没有**审计 GRH 证明本身（17M 行级）。

### 2.3 L2：第三方构建 —— **未执行**（资源不足，非否决）

* `Goldbach.Challenge`（纯陈述文件）的依赖锥 677 模块 / 126,710 行，其中 **481 个是 GRH release-lib**（要下载）+ bridge 81 + pnt 6 + `lean/` 108 + compact 1；再加 Mathlib `0df444a` 本身。
* README 自述全量默认构建 **6,675 模块**；`lean/heavy/` 的 178 个模块（`23/160`、`1/7` 里程碑）在默认构建之外，**每个证书文件需 29 GB 内存**。
* 本机（Windows 11，无 ≥32 GB 专用构建机、无 29 GB 可用内存）不具备条件；按 Wave 5B/6A 惯例，**L2 留给专用构建机**，本轮不冒充通过。

### 2.4 L3：独立比对器 —— **部分通过**

**(a) 禁用构造扫描（全部 6,376 个 `.lean`）**

| 构造 | 命中 | 说明 |
|---|---|---|
| `sorry` / `sorryAx` / `axiom` / `native_decide` / `opaque` / `extern` / `implemented_by` / `ofReduceBool` / `skipKernelTC` / `partial` | **0** | — |
| `admit` | 29 | 全部是标识符 `Layout.admit`（布局 DSL 的字段名），非 `admit` 战术 |
| `unsafe` | 1 | `scripts/ReplayRoots.lean`（`unsafe` 声明的 replay 工具，不在证明依赖里） |

**(b) 依赖锥（从 `Goldbach.Unconditional` 出发）**

| 区域 | 模块数 | 行数 |
|---|---:|---:|
| `lean/`（本仓） | 3,833 | 506,099 |
| `grh-compact`（vendored） | 795 | 100,694 |
| `release-lib`（抓取的上游 481 模块） | 481 | 83,429 |
| `bridge` | 105 | 16,792 |
| `pnt` | 6 | 4,379 |
| **合计** | **5,220** | **711,393** |

闭包内禁用构造 **0**（同上 29 个 `Layout.admit`）。另有 **135 个外部 Mathlib/Batteries 模块**不在仓内、未扫描（Mathlib 的无 `sorry` 保证来自上游 CI，不是本轮结论）。

**(c) 上游一致性**

* `fetch_grh_release.py`（我方独立实现：去 CR、URL 编码、逐文件 sha256）：`total=481 ok=481 bad=0 miss=0`。
* vendored `grh-compact/Statements.lean`（sha256 `79ef7ca7…`）与 `Main.lean`（`e831c518…`）与上游 `leanprover-community/riemann-hypothesis` 的 git blob **字节一致**（`git show` 直接取 blob 比对，绕开工作区换行转换）。
* 即：仓内「GRH 定理」不是改写过的版本。

**(d) level-3 精确有理证书：从零独立重算 —— 成功**

`scripts/level3/recompute_nets.py`（仓方脚本，我方在 LF 规范化的 blob 上运行）：

| 证书 | 目标 | 基础室 / 单形 | 细签名 | 独立 `Q=10²⁶` correlated net | outward net | 归档 `Q=10²²` correlated | 耗时 |
|---|---|---:|---:|---:|---:|---:|---:|
| `last66c.json`（spectral） | 6183/50000 | 45,307 / 2,030,921 | 68,929 | **6.69724397893729e-05** | 6.59006309508628e-05 | 6.651512840637624e-05 | 724 s |
| `d128418win.json`（Dirichlet-only） | 64209/500000 | 28,529 / 1,735,672 | 38,079 | **2.9978268394851063e-06** | 2.6841875135416564e-06 | 2.2780716941398984e-06 | 680 s |

日志末行：`FULL END-TO-END INDEPENDENT RECOMPUTATION OF BOTH CERTIFICATES SUCCEEDED.`
辅助核验全部通过：`check_admissions`（`ALL ADMISSIONS INDEPENDENTLY VERIFIED.`）、`check_comparison`（`COMPARISON AND EXCHANGE CHECKS ALL PASSED.`）、`check_accounting`（`ALL ACCOUNTING AND SIGN CHECKS PASSED.`）、`cert_audit.py --verify`（两份均 exit 0）。

**结论**：证书的**有限部分**是真实、可独立重算的精确有理数结果；证书声称的**指数**（0.12366 / 0.128418）还需要「解析部分」（哪一类项承认哪个估计、如何从证书导出指数），README 自己写明这部分**不在发布范围内、未经评审、也无 Lean 形式化**。

### 2.5 发现的问题清单

1. **README 自相矛盾**：「Verification status of this tree」说 *"This tree has been rebuilt in full … on 29 November 2026 … All 6,675 modules … 0 failures"*；而「Provenance」末句说 *"full rebuild and replay of this cleaned tree are pending"*。两处对同一事实给出相反陈述。
2. **无 `.gitattributes` → Windows 可移植性缺陷**（本轮实测）：
   * `core.autocrlf=true`（Git for Windows 默认）检出后 `MANIFEST.sha256` 变 CRLF，`fetch_original_library.sh` 的 `while read -r sum path` 把 `\r` 带进 URL → `curl: URL rejected: Malformed input to a URL function`；
   * 同一原因使 `certificates/last66c.json` 的工作区 sha256（`798b8c12…`）≠ blob（`0c5722fd…`，也是 `*-audit.json` 里记录的 `score_sha256`）→ `cert_audit.py --verify` 断言失败。
   * **两者在 LF blob 上都通过**（见 2.4d）。这是可移植性缺陷，不是数学问题，但会让任何 Windows 复核者第一眼看到「失败」。
3. **CI 只做 Markdown link-check**（`.github/workflows/ci.yml` → `lychee-action`），**不构建 Lean**；所以「CI 绿」不提供任何内核证据。
4. 6 个 release-lib 模块路径含非 ASCII 目录名（`…/AutomorphicForms₂/`），部分 Windows 工具链需要 URL 编码。
5. **29/225 的数学论证是新的且未验证**：README 自述路线为「例外集迫使素数指数和的质量集中到结构化大谱 → 带标记除数的筛 → 有限 LP 证书封口」。Lean 内有有限证书（DS6：96 个素数胞腔表、1,153 室、9,996 单形、余量 `> 1/87000`），但**从这些证书到指数的论证没有可读证明**；本轮无法在未构建的条件下核验。该指数（≈0.1289）远低于 GRH 下经典 1/2，若成立是重大突破——正因如此，「未构建 + 未评审」不能按「已验证」采信。
6. **K=4 若是新纪录**：README 记 Li–Liu（arXiv:2610.15784）无条件 6 个 2 的幂、GRH 下 5 个；Johnston–Trudgian（arXiv:2605.17825）GRH 下 6 个。K=4 低于所有已知值。
7. **level-3 证书不是 Lean 形式化**（README 自己标注 status (3)）。

### 2.6 评级

| 级 | 结论 |
|---|---|
| L1 | ✅ 通过（标题级；教科书形式经已证引理导出） |
| L2 | ⬜ 未执行（资源不足；需专用构建机：Mathlib `0df444a` + 6,675 模块） |
| L3 | 🟡 部分通过（依赖锥 0 禁用构造、上游字节一致、level-3 证书从零重算成功；Lean 证明体本身未构建） |
| L4 | ⬜ 未执行 |

**采信建议**：把 `goldbach-frontier` 登记为「**高价值待复核目标**」——外壳（无 `sorry`、上游一致、证书可重算）质量高于本库此前审计过的多数 AI 辅助仓；但其数学内容（29/225、K=4）在**专用构建机完成 L2 + 人类可读论证出现**之前，不得作为事实引用。登记为 6C-E1。

---

## 3. 仓库 ②：`goldbach-wide-signed-unconditional`

### 3.1 捕获信息与自述

* commit `02495b62`；两份快照：`8276e84c`（3,949 行 / 212,637 B）与 `99dda518`（22,288 行 / 1,143,101 B）；均为 Lean 4.36.0 单文件快照，**不能独立构建**（依赖上游 `goldbach-proofs@c16478b4` 工程）。
* README 首段即声明：「**原题的无条件下界仍未证明；两个快照均未提交研究台，也未通过研究台核验**」——这是诚实的阶段归档，不是伪证明。
* 禁用构造扫描：两份快照 **0 命中**。

### 3.2 陈述保真（与本地受保护仓只读比对）

原题：$Q=\lfloor\log_2(n+2)\rfloor^2$，$U=\lfloor n^{1/3}\rfloor$，$H=256UQ$，$D_n=\mathcal A_n(U,H)\setminus\mathcal A_n(Q,Q)$，要求 $\Re\int_{D_n}S_n(t)^2e(-nt)\,dt\ge-\varepsilon n$（**复平方**，不是模平方；逐个偶数，不是平均）。

本地 `D:\hajimi\goldbach-work`（只读）核对一致：`narrow n = (Nat.log 2 (n+2))²`、`cutoff n = ⌊n^{1/3}⌋`、`width n = 256·cutoff·narrow`、`integrand n t = primeSum n t ^ 2 * phase (−n t)`、`primeWeight k = if k.Prime then log k else 0`、`cap = GoldbachFourthGeometry.wide`。

### 3.3 已核验的结论

* **GRH ⟹ 原题下界**：`wideBand_of_GRH`（显式 GRH 前提）→ `SevenEighths`（把半平面缩到 `Re s > 7/8`）→ `rightEnergy Y = 0` → `Riesz.of_seven_eighths` → `band n ≥ −ε n`。逐行读通，前提类型与上游 `LFunction_ne_zero_of_half_lt_re` 完全匹配。**这是条件性定理**，不是无条件结果。
* **无条件部分**：`strip_total` 控制带 `1−η ≤ Re ρ ≤ 1−d(Y)`（`η=1/10000`，`d(Y)=125/2·log log Y/log Y`）内零点能量为 `O(Y/(1+log Y)²²)`，把原题归约到剩余能量。**不是**「该带里没有零点」。

### 3.4 奇素数障碍（手算复核 → 吸收进障碍库）

取素数 $p\equiv3\pmod4$，$n=2p^3$，Legendre 特征 $\chi_p=(\cdot/p)$（本原、奇、二次、$\chi_p^{-1}=\chi_p$）。宽弧中只有 $q=p$ 一行能容纳导子 $p$。**假设**沿这列存在实零点 $0<\beta_p<1$ 且 $(1-\beta_p)\log p\to c<\infty$，则单个自配对项

$$\frac{\Re D_p}{n}=-\frac{p}{p-1}\,n^{2\beta_p-2}B(\beta_p,\beta_p)+o(1)\longrightarrow -e^{-6c},$$

（指数 6 来自 $(2\beta_p-2)\log n=-2(1-\beta_p)(3\log p+\log2)$；`B(β,β)→B(1,1)=1`）。有理模型补不回来（$q=p$ 行系数只有 $1/(p-1)$，平方自由分母系数 `1/φ(q)²` 的总和收敛）。于是原题沿这列**需要** $\liminf \Re R_p/(2p^3)\ge e^{-6c}$——现有成果既没证明也没否证。

**吸收为 6C-E3**：这是一条**条件性 Siegel 型近 1 实零点障碍**——与 Wave 6B 6B-E5 里 `FrontierNoSiegelZero`（`∃c>0, ∀χ²=1, L(β,χ)≠0 (β>1−c/log(q+2))`）同族。**用途**：任何声称「宽弧带符号下界无条件成立」的路线，必须先给出该补偿下界或排除这类零点列；排除的充分条件是「每个 $A>0$ 存在 $P(A)$，使 $p\ge P(A)$ 的每个实零点满足 $(1-\beta)\log p>A$」，而外部 `23/24` 无零定理不覆盖 `(7/8, 23/24]`。

---

## 4. 仓库 ③：`goldbach-1-plus-1.74695`（Xingjian Su & ChatGPT）

### 4.1 L2：第三方构建 —— **通过**

本机 Lean 4.36.0（`elan` 工具链），6 个 `.lean` 全部编译通过（`Goldbach174695.lean` 先 `lean -o` 出 `.olean`，其余用 `LEAN_PATH`）：

| 文件 | `#print axioms` |
|---|---|
| `Goldbach174695.lean` | `log_substitution_checked`、`nearby_margin_checked`、`target_74695_of_sieve_bounds` ⊆ `[propext, Classical.choice, Quot.sound]` |
| `Goldbach173.lean` | 9 条声明 ⊆ 标准三公理 |
| `GoldbachPairedWeight.lean` | 7 条声明 ⊆ 标准三公理（`markedTripleWeight` 无公理） |
| `GoldbachMomentWeights.lean` | 5 条声明 ⊆ 标准三公理 |
| `Goldbach1738.lean` | 3 条声明 ⊆ 标准三公理 |
| `Goldbach173808.lean` | 7 条声明 ⊆ 标准三公理 |

无 `sorry` / `axiom` / `native_decide`。

### 4.2 Lean 实际证明了什么

主定理（`Goldbach174695.lean:109`）是一个**纯计数蕴含**：

```lean
theorem target_74695_of_sieve_bounds (n₀ : Nat) (scale : Nat → Nat)
    (estimates : ∀ n, n₀ ≤ n → n % 2 = 0 →
      0 < scale n ∧ 1972790 * scale n ≤ 1000000 * countBelow (ChenAt n) n ∧
      1000000 * countBelow (BadAtExponent n 14939 20000) n ≤ 1972786 * scale n) :
    ∃ start : Nat, ∀ n, start ≤ n → n % 2 = 0 → RepresentsWith n 14939 20000
```

即：**若** Li 的下界（`#Chen ≥ 1.972790·scale`）**且** Chan 的上界（`#Bad ≤ 1.972786·scale`）成立，**则** 每个充分大偶数有 `N = p + r·q`（`r=1` 或素数，`r^{20000} ≤ q^{14939}`）。解析内容（Li 定理 1.1、Chan 式 (54)）全部在假设里；Lean 只核验了「下界 > 上界 ⟹ 存在好表示」这一步。相对余量 $\Phi=\dfrac{1972790-1972786}{2\cdot1972790}=\dfrac{2}{986395}$。

### 4.3 `parity_auditor.py` 预算模式 —— **四个目标全部 NO-GO**

成本模型 `li_liu_t3`：把 `(1+a)` 指数从 Chen 基线 `τ=3/7`（`a=7/4=1.75`）压到 `τ=(a−1)/a` 的边际代价 `4(t₃(τ)−t₃(3/7))`，`t₃(τ)=4−2log(τ/(1−τ))−2/(1−τ)`（认证区间）；Selberg 奇偶地板 = 2。

| 目标 | `Φ` | `cost` | `σ₂* = Φ/cost` | 距地板 2 的倍数 | 临界指数 `a*` | 判定 |
|---|---:|---:|---:|---:|---:|---|
| 1+1.73789（`r^{100000} ≤ q^{73789}`） | 1.946141e-05 | 0.227108 | 8.569246e-05 | **23,339×** | 1.7499990 | NO-GO |
| 1+1.74695（`r^{20000} ≤ q^{14939}`） | 2.027585e-06 | 0.057000 | 3.557188e-05 | **56,224×** | 1.7499999 | NO-GO |
| 1+1.73808（`r^{6250} ≤ q^{4613}`） | 4.690841e-06 | 0.223528 | 2.098548e-05 | **95,304×** | 1.7499997 | NO-GO |
| 1+1.738173（`r^{1000000} ≤ q^{738173}`） | 3.175841e-06 | 0.221776 | 1.432004e-05 | **139,664×** | 1.7499998 | NO-GO |

读法：在「完美 Type-II + 声明余量」的**最有利**假设下，要让这些 `(1+a)` 结果通过奇偶审计，筛的分布水平需要比 Selberg 地板 2 高 2.3 万–14 万倍——**不可能**。`a*` 是固定预算 `Φ` 能买到的最低指数（`Φ − cost(τ(a*)) = 0`）：四个目标全部**低于** `a*`，即这些余量连把指数压到 Chen 基线 1.75 以下都买不起，更不用说 1.737–1.747。

**这是伪证明特征 6C-E2**：论文里的「归一化 liminf > 4.69e-6 / 3.17e-6」是**相对余量**，不是筛的分布水平；相对余量在奇偶审计里要乘以 `cost` 才能换算成 `σ₂*`，差 4–5 个数量级。

---

## 5. Zenodo 24660098（Reece Stout，2026-11-29）摘录

*Consequences of the Generalized Riemann Hypothesis for Dirichlet L-Functions: A Survey and Classification*（纯文本抽取 1,622 行）。

| 条目 | 综述陈述 |
|---|---|
| GRH 形式化 | 2026-11-20 Alpöge（与 Claude）发布约 **1700 万行** Lean 4 库；11-21 Lean/Mathlib 社区联合声明**只认证了 RH**（Mathlib 的 `RiemannHypothesis`），**不覆盖 Dirichlet 叙述**；Dirichlet 两条由 A. V. Sutherland 独立核验（175,187 模块编译、导出字节一致、公理审计、`leanchecker`/`nanoda`/`lean4lean`/`con-leche`），**默认/paranoid 内核与 `lake comparator` 端到端在 11-22 仍未跑完**；**无人类可读证明** |
| Thm 7.1 | `E(x) ≪ x^{1/2} log³x`（Hardy–Littlewood 1924；Goldston 1992；用 GRH）——「现已无条件」 |
| 分类表第 28 行 | Goldbach 例外集：原证用「全部 Dirichlet L」，现为定理；**最佳已评审无条件界 `x^{0.879}`（Lu 2010）**；Pintz 2018 预印本 `x^{0.72}`、Zhao 2025 预印本 `x^{7/10}`（常数无效） |
| Thm 7.2 | 三元哥德巴赫（Deshouillers–Effinger–te Riele–Zinoviev 1997，用 GRH）；Helfgott 2013 无条件 |
| Linnik 常数 | GRH 下**每个 `L > 2` 都可取**；最佳已评审无条件 `L ≤ 5.18`（Xylouris 2011a），`L=5` 在其博士论文；2026 年有未评审的 AI 辅助预印本声称更小 |

**对 frontier 的对照**：综述（11-22）说「GRH 下 1/2 以下无先例」；frontier README（11-29）说 Alpha Squared Labs 11-28 发布 `69/200` 的 Lean 证明并宣布纸面 `343/1000`，本仓以 `29/225 ≈ 0.1289` 走不同论证。两条都**未经评审**。

---

## 6. CLPF：严格定理陈述与形式化

### 6.1 背景（Wave 5C 命题 5C.3）

极点全在 `Re s = σ₀` 的 Dirichlet 级数，其**锐系数**满足 `a_N = N^{σ₀}·D(log N) + o(N^{σ₀})`，`D` 是非零概周期函数；于是 `a_N = o(N^{σ₀})` **不可能**，除非所有 Bohr 系数按频率聚合后精确为零。引擎是有限概周期函数的均方恒等式。本轮把它从数值观察升级为定理。

### 6.2 严格定理陈述

**定理 CLPF-1（有限 Bohr 地板）.** 设 $G$ 为有限交换群，$\chi_1,\dots,\chi_m:G\to\mathbb C$ 为**互异**特征，$c_1,\dots,c_m\in\mathbb C$，$D(t)=\sum_{k=1}^m c_k\chi_k(t)$。则

1. **均方（Parseval）**：$\dfrac{1}{|G|}\sum_{t\in G}|D(t)|^2=\sum_{k=1}^m|c_k|^2$；
2. **地板**：$\max_{t\in G}|D(t)|\ge\Big(\sum_k|c_k|^2\Big)^{1/2}$；
3. **正密度**：记 $S=\sum|c_k|^2$、$L=\sum|c_k|$，则 $\#\{t:|D(t)|^2\ge S/2\}\ge\dfrac{|G|\,(S+1)}{2L^2-S+1}$（整数系数时；实数系数时去掉 `+1`）；
4. **必要性**：若频率不互异，则 (1) 右端换成**按频率聚合**的 $\sum_u|A_u|^2$，且可以为零（`D ≡ 0`）。

*证明.* (1) 展开 $|D|^2$，用 $\sum_t\chi_k\bar\chi_l=|G|\,[k=l]$。(2) 均方 ≤ 最大值平方。(3) 设 $B=\{t:2|D(t)|^2\ge S\}$，则 $\sum_{t\notin B}|D(t)|^2<\frac S2|G|$，故 $\sum_{t\in B}|D(t)|^2>\frac S2|G|$；又 $|D(t)|\le L$。整数情形把严格不等式换成 `≥ S+1` 的整数账（Lean 版本）。(4) 同频相干叠加：$c_1=1,c_2=-1$ 在同一频率上给出 $D\equiv0$。∎

**定理 CLPF-2（有理频率的精确地板）.** 设 $\omega_j=2\pi a_j/Q$（$a_j$ 互异 $\bmod Q$，且不与 $-a_j$ 重复），$D(t)=\sum_j c_j\cos(\omega_jt)$，$c_j\in\mathbb Q$。则 $D$ 以 $Q$ 为周期，且在环 $\mathbb Q[x]/(\Phi_Q)$ 中

$$\frac1Q\sum_{n<Q}\bigl|D(\zeta_Q^{\,n})\bigr|^2=\frac12\sum_u A_u^2\ \in\ \mathbb Q,$$

其中 $A_u$ 是按频率 $u\sim -u$ 聚合后的系数（自共轭频率 $2u\equiv0$ 时系数为 1 而非 1/2）。于是 $\sup_t|D(t)|\ge\sqrt{S}$，$S=\frac12\sum_uA_u^2$。

**定理 CLPF-3（无理频率的显式窗口界）.** 设 $u_1,\dots,u_m\in\mathbb R$ 互异，$K_j\in\mathbb R$，$D(t)=2\sum_jK_j\cos(u_jt)$，$S=2\sum_jK_j^2$，$C=\sum_{j\ne k}\dfrac{K_jK_k}{|u_j-u_k|}$。则对任意 $L>0$

$$\frac1L\int_0^L D^2=S+\frac1L\sum_{j\ne k}K_jK_k\frac{\sin((u_j-u_k)L)}{u_j-u_k}\ \ge\ S-\frac CL,$$

故 $L\ge L_0:=2C/S$ 时 $\sup_t|D(t)|\ge\sqrt{S/2}$；对应 N 方向：取 $N=\lfloor e^t\rfloor$，$t\in[L_0,\infty)$，则 $|D(\log N)-D(t)|\le e^{-t}\cdot 2\sum|K_j|u_j$。

### 6.3 形式化 A：零 Mathlib Lean 4 工程 `research_hub/lean_tools/clpf_floor`

模型：$G=(\mathbb Z/2)^d$（`Bit d = Fin d → Bool`），Walsh 特征 `chi m t = Π_i (−1)^{m_i t_i}`，频率表是 `List (Bit d × Int)`，`NodupMask` = 频率互异。**纯整数、无极限、无实数、无开方**。

| 定理 | 内容 | 公理 |
|---|---|---|
| `Clpf.sum_chi_mul_eq` / `sum_chi_mul_ne` | Walsh 正交性 `Σ_t χ_m χ_{m'} = 2^d [m=m']` | `propext, Quot.sound` |
| `Clpf.parseval` | **有限 Parseval**：`NodupMask l → Σ_t D_l(t)² = 2^d·Σ c²` | `propext, Quot.sound` |
| `Clpf.sup_floor` | **地板**：`∃ t ∈ allVecs d, Σc² ≤ D_l(t)²` | + `Classical.choice` |
| `Clpf.density_floor` | **正密度地板**：`#{t : 2D(t)² ≥ S}·(2L²−S+1) ≥ 2^d(S+1)` | + `Classical.choice` |
| `Clpf.dup_cancel` | **必要性**：`D [(m,1),(m,−1)] t = 0` | `propext, Quot.sound` |
| `Clpf.no_small` | 系数不全为零 ⟹ `∃ t, 1 ≤ |D(t)|` | + `Classical.choice` |

构建：`cd research_hub/lean_tools/clpf_floor && LEAN_NUM_THREADS=4 lake build` → `Build completed successfully (9 jobs)`；`AxiomsCheck.lean` 报告如上表，**无 `sorryAx`、无自定义 `axiom`、无 `native_decide`**（`Clpf/Walsh.lean` 562 行）。踩坑记录见该目录 `README.md`（零 Mathlib 下没有 `ring`/`linarith`/`by_contra`/`set … with`；`DecidableEq (Fin d → Bool)` 不可合成；`rw` 不能合一高阶模式等）。

### 6.4 形式化 B：精确有理/符号框架（`wave6c_clpf_floor.py`）

**A. 有理频率（定理 CLPF-2 的机器验证）**——在 $\mathbb Q[x]/(\Phi_Q)$（$\Phi_Q$ 由 Möbius 反演精确生成，共轭 = 环同态 $x\mapsto x^{-1}$）中计算：

| Q | 系数 | 环内 `(1/Q)Σ|D(ζⁿ)|²` | 理论 `½ΣA_u²` | 判定 | 地板 `√S` |
|---:|---|---|---|---|---:|
| 5 | `{1: 3/2, 2: −1/3}` | 85/72 | 85/72 | OK | 1.086534 |
| 8 | `{1: 1, 3: 2, 4: −1/2}` | 11/4 | 11/4 | OK | 1.658312 |
| 12 | `{1: 5/4, 5: −2/3, 7: 1/2}` | 229/288 | 229/288 | OK | 0.891706 |
| 16 | `{1: 1, 3: −1/2, 5: 2, 7: 1/3}` | 193/72 | 193/72 | OK | 1.637240 |

**显式 N 序列**（Q=8，t₀=0.37，N_m=⌊e^{t₀+mQ}⌋）：m=1 时 `N=4315`、`|logN−(t₀+mQ)|=1.47e-4`、`D(logN)=+2.046762999` vs `D(t₀)=+2.046410684`；m=2 误差 6.1e-8；m=3 误差 1.1e-11；m=5（`N≈3.4×10¹⁷`）误差 0。即**存在一列显式整数 N 使 `|D(log N)|` 达到地板**，且 `|log N_m − (t₀+mQ)| ≤ e^{−t₀−mQ}`。
**反例**：同一频率上 `c=+1` 与 `−1`（模 8 同频的 `a=1` 与 `a=9`）→ 环内均方 **= 0**（对应 Lean `dup_cancel`）。

**B. 真实零点上的显式窗口界（定理 CLPF-3 的实例）**——ζ×χ₃，按权 `K=1/(|ζ′(ρ)|√(gh(g+h)))` 取前 40 对：

| 量 | 值 |
|---|---|
| 频率范围 `u_j = γ+γ_χ` | `[22.174, 71.719]`，最小频差 **0.0029** |
| `S = 2ΣK²` | 7.038150e-03 |
| `C = Σ_{j≠k}K_jK_k/|u_j−u_k|` | 6.284900e-02 |
| **显式窗口界 `L₀ = 2C/S`** | **17.8595** ⟹ `(1/L)∫₀ᴸD² ≥ S/2` |
| **地板 `sup|D| ≥ √(S/2)`** | **0.059322**（`√S = 0.083894`） |
| 对应 `N ≥ e^{L₀}` | **5.705×10⁷** |

数值核验（梯形 2×10⁵ 点）：均方/S = 1.0520（L=L₀）→ 1.0374（4L₀）→ 1.0265（16L₀）→ 0.9976（64L₀），从上方收敛到 1；下界 `S−C/L` 逐行成立。
N 方向（`t∈[40,60]`，`N=⌊e^t⌋`，`N ~ 10¹⁷..10²⁶`）：`min/mean/max |D(log N)| = 0.000003 / 0.067808 / 0.328758`，`max/√S = 3.9187 ≥ 1`——**地板在 N 方向被实际达到**，且无衰减趋势。`D(log 10^k)`（k=1..12）：`+0.067 +0.053 +0.020 −0.111 −0.100 −0.002 +0.021 −0.038 +0.059 +0.023 −0.016 −0.078`。

### 6.5 结论

CLPF 的有限核心现在是**定理**（Lean 内核检查 + 精确有理验证），并带**显式常数**。对哥德巴赫锐对角的含义不变且更强：`o(N)` 需要前 ~30 个零点对的 Bohr 系数**按频率聚合后精确为零**；`dup_cancel` 说明「频率重复」是唯一能让地板消失的机制，而 LI（零点无精确重合）恰好排除它。**这是确定性障碍，不是统计问题**——与零点用什么统计模型无关。

---

## 7. ZAEH：真实零点上的首次实测

### 7.1 设计

对象：Wave 5C 缓存 `experiments/wave5c/wave5c_zeros_cache.txt`——ζ（79 个零点，带真实 `|ζ′(ρ)|`）+ 34 个本原 Dirichlet L 函数（q = 3,4,5,7,8,11,13；各 110–165 个零点，T ≤ 200）。**24 个零点对**（22 个 CROSS、2 个 SAME），和坐标 `u = γ+γ′`。

| 统计量 | 定义 | 探测什么 |
|---|---|---|
| **S1s** | 光滑展开坐标 `u = N_smooth(γ)+N_smooth(γ′)`（`N(T,χ)=(T/2π)log(qT/2πe)+(a−1)/2`）下箱计数的二次去趋势方差/均值 `V_det`（+差分估计 `V_diff`、最大标准化残差 `zmax`） | 涨落结构（最干净的可比量） |
| **S1h** | 同上，但直接用真实高度 `γ+γ′`（= CLPF 频率坐标） | CLPF 相关涨落 |
| **S1s/S1h-bulk** | 只用 `γ ≥ 100` 的零点 | 去掉低零点的非渐近效应 |
| **S2** | 细尺度近重合能量 `R(δ)=#{|s−s′|<δ}/(2δ∫μ²)`（有序对，`2·cnt − n`） | 精确重合 / LI 违例 / 异常聚集 |
| **S2b** | 和坐标最小相邻间距、`#间距<10⁻⁶`、`<10⁻³` | LI 直接探针 |
| **S3** | 相干 ℓ² 能量 `C(δ)=Σ_bins(ΣK)²/ΣK²`（`K=1/√(gh(g+h))`） | 有限窗口 Bohr 均方（CLPF 地板的直接对应量） |

基线（与真实零点**密度剖面一致**、同窗口、同箱宽、同估计量）：**GUE-CROSS** = 两份独立 Dumitriu–Edelman β=2 三对角谱（对角 iid `N(0,2)`、`b_i²~Gamma(n−i,1)`），半圆律展开，再经 `N(T,χ)` 映回高度；**GUE-SAME** = 同一份谱自配对；**POIS** = 独立 Poisson 点集。样本数 `ns=12`（S1s/bulk）、6（S1h、S2、S3）。

**零点集恒等性检查**（表 0）：共轭特征 χ₅_k1/k3、χ₇_k1/k5、χ₁₁_k1/k9 的正高度零点集**互不相同**（`max|Δγ| = 2.051 / 2.689 / 1.358`）——因为 `L(s,χ̄)` 的零点高度是 `L(s,χ)` 零点高度的**相反数**。所以「共轭对」必须按 CROSS 处理，Wave 5C 的标签已更正。

### 7.2 结果（完整表见 `experiments/wave6c/wave6c_zaeh_summary.md`）

| # | 零点对 | 类型 | S1s 真实/GUE-C | **S1h 真实/GUE-C** | S1h 真实 | GUE-C | GUE-S | POIS | S1h-bulk 真实/GUE-C | R(.005) 真实/GUE-C | 最小间距 | <1e-6 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | ζ × χ₃_k1 | CROSS q1×q3 | 0.71 | **1.95** | 1.119 | 0.575 | 1.247 | 1.000 | 1.30 | 0.963 | 2.32e-06 | 0 |
| 2 | ζ × χ₋₄ | CROSS q1×q4 | 1.36 | **1.97** | 1.103 | 0.560 | 1.221 | 0.970 | 1.07 | 0.984 | 1.42e-06 | 0 |
| 3 | ζ × χ₅_k2 | CROSS q1×q5 | 0.75 | **1.95** | 0.984 | 0.506 | 1.180 | 0.922 | 1.05 | 0.971 | 2.93e-06 | 0 |
| 4 | ζ × χ₁₁_k5 | CROSS q1×q11 | 1.25 | **1.78** | 0.907 | 0.509 | 1.203 | 0.978 | 1.00 | 0.962 | 6.46e-08 | 1 |
| 5 | ζ × ζ | SAME | 1.57 | **2.92** | 1.817 | 0.622 | 1.232 | 0.982 | 2.11 | 1.756 | 0 | 3081 |
| 6 | χ₃ × χ₃ | SAME | 2.56 | **2.55** | 1.243 | 0.487 | 0.998 | 0.945 | 2.10 | 1.604 | 0 | 6442 |
| 7 | χ₃ × χ₅_k1 | CROSS q3×q5 | 1.77 | 1.89 | 0.899 | 0.476 | 1.002 | 0.937 | 1.09 | 0.958 | 6.15e-07 | 1 |
| 8 | χ₃ × χ₇_k1 | CROSS q3×q7 | 1.06 | 1.74 | 0.805 | 0.463 | 1.010 | 0.936 | 1.10 | 0.962 | 1.10e-06 | 0 |
| 9 | χ₃ × χ₋₄ | CROSS q3×q4 | 0.82 | 2.22 | 1.041 | 0.470 | 0.985 | 0.923 | 0.91 | 0.970 | 2.58e-07 | 1 |
| 10 | χ₅_k1 × χ₅_k2 | CROSS 同 q5 | 1.43 | 1.79 | 0.791 | 0.442 | 0.977 | 1.017 | 1.03 | 0.961 | 5.17e-07 | 2 |
| 11 | χ₅_k1 × χ₅_k3 | CROSS 同 q5（共轭） | 0.67 | 1.73 | 0.821 | 0.475 | 0.921 | 0.996 | 1.27 | 0.965 | 1.05e-07 | 4 |
| 12 | χ₇_k1 × χ₇_k2 | CROSS 同 q7 | 0.81 | 1.83 | 0.808 | 0.442 | 0.913 | 0.968 | 1.07 | 0.964 | 4.09e-07 | 2 |
| 13 | χ₇_k1 × χ₇_k3 | CROSS 同 q7 | 1.00 | 1.65 | 0.729 | 0.443 | 0.888 | 0.985 | 0.83 | 0.972 | 6.22e-07 | 3 |
| 14 | χ₇_k1 × χ₇_k5 | CROSS 同 q7（共轭） | 1.02 | 1.65 | 0.702 | 0.424 | 0.860 | 0.981 | 0.91 | 0.965 | 2.68e-07 | 2 |
| 15 | χ₁₁_k1 × χ₁₁_k2 | CROSS 同 q11 | 1.15 | 1.59 | 0.669 | 0.419 | 0.830 | 0.930 | 1.09 | 0.960 | 1.15e-06 | 0 |
| 16 | χ₁₁_k1 × χ₁₁_k3 | CROSS 同 q11 | 1.06 | 1.51 | 0.610 | 0.404 | 0.814 | 1.002 | 1.10 | 0.970 | 1.89e-07 | 3 |
| 17 | χ₁₁_k1 × χ₁₁_k5 | CROSS 同 q11 | 0.88 | 1.70 | 0.694 | 0.408 | 0.833 | 1.022 | 0.96 | 0.962 | 6.26e-07 | 1 |
| 18 | χ₁₁_k1 × χ₁₁_k9 | CROSS 同 q11（共轭） | 1.10 | 1.65 | 0.659 | 0.400 | 0.793 | 0.957 | 1.19 | 0.953 | **4.06e-08** | 4 |
| 19 | χ₁₁_k1 × χ₁₃_k1 | CROSS q11×q13 | 1.01 | 1.48 | 0.583 | 0.393 | 0.819 | 1.027 | 0.98 | 0.952 | 6.42e-07 | 2 |
| 20 | χ₁₃_k1 × χ₁₃_k2 | CROSS 同 q13 | 0.86 | 1.58 | 0.635 | 0.402 | 0.796 | 0.973 | 1.24 | 0.957 | 1.21e-07 | 2 |
| 21 | χ₁₃_k1 × χ₁₃_k6 | CROSS 同 q13 | 0.79 | 1.67 | 0.648 | 0.389 | 0.793 | 0.982 | 1.17 | 0.951 | 1.44e-06 | 0 |
| 22 | χ₁₃_k1 × χ₁₃_k11 | CROSS 同 q13（共轭） | 0.99 | 1.65 | 0.646 | 0.392 | 0.774 | 0.989 | 0.87 | 0.967 | 2.14e-07 | 3 |
| 23 | χ₁₁_k5 × χ₁₃_k6 | CROSS q11×q13 | 0.97 | 1.62 | 0.653 | 0.402 | 0.814 | 1.029 | 0.79 | 0.959 | 1.56e-06 | 0 |
| 24 | χ₋₄ × χ₈ | CROSS q4×q8 | 0.88 | 2.02 | 0.926 | 0.459 | 0.977 | 0.952 | 1.21 | 0.967 | 6.44e-07 | 1 |

| 组 | 对数 | S1s 真实/GUE-C | S1h 真实/GUE-C | S1h-bulk | S1s-bulk | R(.005) | C(1.0) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CROSS | 22 | 1.02 | **1.76** | 1.06 | 1.07 | 0.963 | 1.059 |
| SAME | 2 | 2.06 | **2.73** | 2.10 | 2.47 | 1.680 | 1.150 |
| 全部 | 24 | 1.10 | 1.84 | 1.14 | 1.19 | 1.023 | 1.066 |

### 7.3 读法

1. **高度坐标（S1h）：真实零点不是次 Poisson 的 GUE-CROSS。** 22 个 CROSS 对的 `V_det` 真实/GUE-CROSS 均值 **1.76**（范围 1.48–2.22），真实值落在 GUE-SAME 与 Poisson 附近（真实 0.58–1.12，GUE-S 0.77–1.25，POIS 0.92–1.03）。**bulk（γ≥100）后比值降到 1.06**（范围 0.79–1.30，多数 0.9–1.3）——说明高度坐标的超出主要来自低零点（γ<100）的非渐近结构，不是渐近异常。
2. **光滑展开坐标（S1s）：** CROSS 均值 1.02，范围 0.67–1.77（SAME 1.57–2.56）：低零点让 ζ×χ₃ 看起来**次 GUE**（0.71；窗口 [50,100) 真实 0.158/0.293 vs GUE-C 0.291/0.463），而 χ₃×χ₃ 看起来**超 Poisson**（2.56）。bulk 后 CROSS 均值 1.07。这是有限高度（T≤200）的非渐近效应，**不是**算术信号。
3. **细尺度近重合能量 R(δ)：无异常。** δ=1.0→0.005 全部 8 档，真实 ≈ GUE-CROSS ≈ POIS，真实/GUE-C 在 **0.951–1.038**；δ=0.005 时 CROSS 对一致落在 0.951–0.984（略低于 1，即比 GUE-CROSS **更少**近重合）。SAME 对的 1.60–1.76 是**平凡对称**（对角线精确重合：3081 / 6442 个零间距）。
4. **LI 探针（S2b）：无精确重合迹象。** 22 个 CROSS 对的最小和坐标间距在 `4.06e-8`–`2.93e-6`，每对 `#间距<10⁻⁶` 为 0–4；与「n 个间距 ~ 1/n²」的独立预期同量级（例如对 19 号对 `n = 155×155 = 24,025`，`1/n² ≈ 1.7e-9`）。**没有任何对出现 `< 1e-8` 的间距**。
5. **相干 ℓ² 能量 C(δ)：真实略高于 GUE-CROSS**（δ=1.0 时 1.04–1.11，均值 1.059），与 S1h 的结论一致；GUE-SAME 在大 δ 低于真实、在小 δ 高于真实。
6. **zmax 尖峰**：全部 24 对、460 个窗口格中，真实的最大标准化残差 S1s 为 0.245–3.58、S1h 为 0.583–3.92（ζ×χ₃ 的 S1h 为 1.80–3.07，GUE-CROSS 均值 1.2–1.8）。**没有**任何 5σ 以上的孤立异常峰。

### 7.4 对 Wave 5C 基线数字的更正（重要）

Wave 5C 报告（§3、§4 T1、§14 5C-E2）写「和坐标去趋势方差/均值：GUE-CROSS **0.26**、GUE-SAME **0.55**、Poisson **1.17**（U₀=100）」。本轮复核：

* `wave5c_zero_pair_gue.py` 的表 G4 **不做去趋势**，只算单样本的原始方差/均值。同一脚本（n=300）重跑得 CROSS 1.747 / SAME 2.186 / POIS 3.567（U₀=100；换随机流为 1.837 / 2.069 / 2.414）——**全部 > 1**，被和坐标密度剖面的增长主导。
* `wave5c_gue_heights.py` **不含任何可加能量代码**。
* 因此 0.26/0.55/1.17 **无法由 Wave 5C 的脚本复现**。本轮用**真正的二次去趋势**、密度剖面一致的基线重新测得：GUE-CROSS ≈ 0.39–0.62、GUE-SAME ≈ 0.77–1.25、POIS ≈ 0.92–1.03（高度坐标）；即「GUE-CROSS 在和坐标次 Poisson」这一定性结论**仍然成立**（0.4–0.6 < 1），但数值不是 0.26/0.55/1.17。

**更正登记为 6C-E4**；`WAVE5C_ZERO_PAIR_AND_BEYOND_PARITY.md` 的三处数字以本报告为准。

### 7.5 结论

**ZAEH 在真实零点上没有发现算术异常峰。** 细尺度（LI / 精确重合 / 异常聚集）层面，真实零点与独立 GUE、与 Poisson 在 1–4% 内一致；涨落层面，真实零点在 T≤200 的高度坐标比 GUE-CROSS 更「软」（≈GUE-SAME/Poisson），bulk 后趋近 GUE-CROSS。结合 Wave 5C 命题 5C.4（均方恒等式与零点统计无关），**ZAEH 不会成为 1+1 的通道**：它既不提供相消，也未被观测到异常。保留为判据语言（「任何声称用零点对相消的证明，必须先说明它用的是差坐标 PCC 还是和坐标 ZAEH」）。

---

## 8. 死路 / 伪证明特征登记（摘要；全文见 `DEAD_ENDS_AND_EXPLORATIONS.md` §16）

| # | 内容 | 等级 |
|---|---|---|
| 6C-E1 | `goldbach-frontier` 29/225 & K=4：外壳干净（0 禁用构造、上游一致、level-3 证书可重算）但**未构建**、新论证未评审；README 自相矛盾；Windows CRLF 可移植性缺陷；CI 不构建 | 🟠 源码级 |
| 6C-E2 | Su–ChatGPT `(1+a)` 系列：Lean 干净但只证计数蕴含；奇偶预算 NO-GO（差 2.3×10⁴–1.4×10⁵ 倍，`a*≈1.749999`） | 🔴 精确 |
| 6C-E3 | wide-signed 奇素数障碍：条件性 Siegel 型近 1 实零点使 `Re D_p/n → −e^{−6c}`；补偿下界未证 | 🟢 手算复核 |
| 6C-E4 | ZAEH 真实零点实测：无异常峰；**Wave 5C 基线 0.26/0.55/1.17 更正** | 🟢 可复算 |
| 6C-E5 | 共轭特征零点集「相同」的假设错误（正高度零点集互相独立，高度互为相反数）；Wave 5C 标签更正 | 🟢 可复算 |
| 6C-E6 | 跨平台可移植性：`fetch_original_library.sh`/`cert_audit --verify` 在 Windows autocrlf 检出下失败（LF blob 上通过） | ⚫ 可复算 |
| 6C-N1 | CLPF 有限地板 Lean 形式化（6 定理，零 Mathlib，仅标准公理） | ⚫ 内核 |
| 6C-N2 | CLPF 精确有理框架（ℚ[x]/Φ_Q 恒等式 4/4、显式 N 序列、真实零点显式窗口界 `L₀=17.86`） | ⚫ 精确 |

---

## 9. 复现命令

```bash
# ① 禁用构造扫描 + 依赖锥
python work/scripts/lean_scan.py <repo> <out.json>
python work/scripts/closure_scan.py <repo> <release-lib> <out.json> Goldbach.Unconditional
python work/scripts/fetch_grh_release.py <manifest> <dest>     # 481/481 sha256 ok

# ② level-3 证书（在 LF blob 上）
cd <frontier>; python -B scripts/level3/cert_audit.py last66c last66c --verify --cert-dir <certs_lf>
python -B scripts/level3/check_admissions.py; python -B scripts/level3/check_comparison.py
python -B scripts/level3/check_accounting.py; python -B scripts/level3/recompute_nets.py --jobs 4

# ③ Su–ChatGPT Lean + 奇偶审计
lean -o .lean-check/Goldbach174695.olean Goldbach174695.lean
LEAN_PATH=.lean-check lean 1-plus-1.73808/Goldbach173808.lean
python tools/parity_auditor.py --config <su_chatgpt_cases.json>   # 预算模式 li_liu_t3

# ④ CLPF
cd research_hub/lean_tools/clpf_floor && LEAN_NUM_THREADS=4 lake build
python research_hub/explorations/scripts/wave6c_clpf_floor.py \
       research_hub/experiments/wave5c/wave5c_zeros_cache.txt \
       research_hub/experiments/wave6c/wave6c_clpf_floor.out

# ⑤ ZAEH + 汇总/预览
python research_hub/explorations/scripts/wave6c_zaeh_real.py \
       research_hub/experiments/wave5c/wave5c_zeros_cache.txt 12 \
       research_hub/experiments/wave6c/wave6c_zaeh_real.out
python research_hub/explorations/scripts/wave6c_summary_preview.py research_hub/experiments/wave6c
```

## 10. 产物清单

| 路径 | 内容 |
|---|---|
| `explorations/WAVE6C_FRONTIER_AUDIT_AND_ZAEH_CLPF.md` | 本报告 |
| `explorations/scripts/wave6c_zaeh_real.py` / `.out`（146 KB）/ `.log` | ZAEH 实测 |
| `explorations/scripts/wave6c_clpf_floor.py` / `experiments/wave6c/wave6c_clpf_floor.out` | CLPF 精确有理框架 |
| `explorations/scripts/wave6c_summary_preview.py` | 汇总表 + 预览图生成 |
| `experiments/wave6c/wave6c_zaeh_summary.{md,json}` | 24 对紧凑汇总 |
| `experiments/wave6c/previews/wave6c_zaeh_preview.png`、`wave6c_clpf_preview.png` | 预览图 |
| `experiments/wave6c/audit/` | `frontier_scan.json`、`frontier_closure_{uncond,challenge}.json`、`grh_release_scan.json`、`wide_signed_scan.json`、`upstream_grh/`、`level3/`（证书 JSON + 4 份检查日志 + `recompute_nets.{json,log}`）、`su_lean/`（编译日志 + 奇偶审计 JSON）、`scripts/` |
| `lean_tools/clpf_floor/` | 零 Mathlib Lean 工程（`Clpf.lean`、`Clpf/Walsh.lean` 562 行、`AxiomsCheck.lean`、`README.md`） |
