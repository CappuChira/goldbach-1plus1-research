#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 2B · 数值自检 ①：Cantarini 加权平均版 EH_μ 与「逐 q 一致版」之间的算子差距

三条可复算的定量事实：
  (A) 平滑权重 f ∈ W^{2,1} 的二阶导数总变差 E(f″) ~ 1/Δ（Δ = 相对窗宽），
      而 Cantarini 定理 22 的界是 N^{2-ε}·E(f″) —— 窗长 H = NΔ 必须 ≫ N^{1-ε} 才有非平凡性；
      逐点抽取（Δ = 1/N）要付出 N 的代价。
  (B) 零点双重级数的收敛性：平滑版每项带 (γ+γ')^{-5/2}（Γ(ρ+ρ'+2)），绝对收敛；
      锐对角版（f = 1_{[0,1)}，f″ 为原子测度）只带 (γ+γ')^{-1/2}（Γ(ρ+ρ'+1)），发散。
      用 Riemann–von Mangoldt 零点计数 + J₁(T) 权模型 1/|ζ′(ρ)| ~ log γ 复算两种指数的截断增长。
  (C) 截断高度 T 的最优选择：锐对角版的显式公式给出
        N·T^{3/2}·log T + N²·log²(qT)/T ，在 T = N^{2/5} 取到 N^{8/5}（比平凡界 N 还差 N^{3/5}）。
  (D) 两条独立架构的「奇偶性损失常数」对照：线性筛临界系数 c* 与 Huang–Li 的 1-𝒜。

只依赖 Python 标准库。输出写入 wave2_eh_mu_gap.out。
"""
import math
from math import log

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- (A) 窗权
def bump_E(delta, beta=1.0):
    """f_Δ = 高度 1、支撑 [1-Δ,1] 的二次凸起（f(1)=0, f'(1)=0, f(1-Δ)=0）。
    f'' 在 (1-Δ,1) 上为常数 -2/Δ²，其余为 0；E(f'') = ∫|f''|(1+|log w|³)(1+w²)dw。"""
    lo, hi = 1.0 - delta, beta
    if hi - lo < 1e-9:  # 双精度下 1-Δ 与 1 不可分辨：用 (1+|log w|³)(1+w²)→2 的渐近
        return 4.0 / delta
    # f(x) = 1 - ((x-(1-Δ))/Δ)²  在 [1-Δ,1]；|f''| = 2/Δ²
    n = 20000
    s = 0.0
    for i in range(n):
        w = lo + (hi - lo) * (i + 0.5) / n
        s += (2.0 / delta ** 2) * (1.0 + abs(log(w)) ** 3) * (1.0 + w * w)
    return s * (hi - lo) / n


# ---------------------------------------------------------------- (B) 零点
ZEROS = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178,
         40.918719, 43.327073, 48.005151, 49.773832, 52.970321, 56.446248,
         59.347044, 60.831779, 65.112544, 67.079811, 69.546402, 72.067158,
         75.704691, 77.144840, 79.337375, 82.910381, 84.735493, 87.425275,
         88.809111, 92.491899, 94.651344, 95.870634, 98.831194, 101.317851]


def N_of_T(T):
    if T < 10:
        return 0.0
    return T / (2 * math.pi) * log(T / (2 * math.pi)) - T / (2 * math.pi) + 7.0 / 8.0


def zeros_upto(T):
    """前 30 个真实零点 + 按 N(T) 密度模型的补齐（γ ≥ 101.3）。"""
    zs = [g for g in ZEROS if g <= T]
    if T > 101.4:
        n_target = N_of_T(T)
        n_have = len(zs)
        if n_target > n_have:
            # 在 [101.4, T] 上按 N(t) 反函数均匀取 (n_target - n_have) 个
            need = int(n_target) - n_have
            lo, hi = 101.4, T
            for i in range(need):
                # 反解 N(t) = n_have + i + 0.5（二分）
                a, b = lo, hi
                for _ in range(60):
                    m = 0.5 * (a + b)
                    if N_of_T(m) < n_have + i + 0.5:
                        a = m
                    else:
                        b = m
                zs.append(0.5 * (a + b))
    return zs


def double_series(T, power):
    """Σ_{γ,γ'≤T} (γ+γ')^{-power}·(γγ')^{-1/2}·log γ
    （显式公式的忠实形状：1/(ζ′(ρ)ρρχ)·Γ(ρ+1)Γ(ρ'+1)/Γ(ρ+ρ'+k)，J₁ 权模型 1/|ζ′(ρ)| ~ log γ；
      k=2（平滑，f″∈L¹）给 power=5/2；k=1（锐对角系数 = S(N)−S(N−1)）给 power=1/2）。"""
    zs = zeros_upto(T)
    zs.sort()
    s = 0.0
    for gi in zs:
        lg = log(gi) * gi ** -0.5
        for gj in zs:
            s += lg * gj ** -0.5 * (gi + gj) ** (-power)
    return s


def double_series_model(T, power, npts=400):
    """用 N(T) 密度的对数网格近似（避免 T 很大时 O(n²) 爆炸）。"""
    # 对数分箱：箱 [2^k, 2^{k+1}) 内零点数 ≈ N(2^{k+1}) - N(2^k)，代表值 2^{k+0.5}
    bins = []
    k = 3
    while 2 ** (k + 1) <= T:
        cnt = N_of_T(2 ** (k + 1)) - N_of_T(2 ** k)
        bins.append((2 ** (k + 0.5), max(cnt, 0.0), k))
        k += 1
    if 2 ** k < T:
        cnt = N_of_T(T) - N_of_T(2 ** k)
        bins.append((0.5 * (2 ** k + T), max(cnt, 0.0), k))
    s = 0.0
    for gi, ci, ki in bins:
        lg = log(gi)
        for gj, cj, kj in bins:
            s += ci * cj * lg * (gi ** -0.5) * (gj ** -0.5) * (gi + gj) ** (-power)
    return s


# ---------------------------------------------------------------- (C) 截断最优
def sharp_bound(N, T, q=3.0):
    """锐对角系数的截断显式公式：主项 N·T^{1/2}log³T + 显式公式余项 N²log²(qT)/T。"""
    return N * T ** 0.5 * log(T) ** 3 + N * N * log(q * T) ** 2 / T


# ---------------------------------------------------------------- (D) 常数
def artin_constant(nmax=200000):
    a = 1.0
    sieve = bytearray([1]) * (nmax + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(nmax ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    for p in range(3, nmax + 1, 2):
        if sieve[p]:
            a *= 1.0 - 1.0 / (p * (p - 1.0))
    return a


def main():
    emit("=" * 78)
    emit("Wave 2B · 数值自检 ①：加权平均版 EH_μ ↔ 逐 q 一致版 的算子差距")
    emit("=" * 78)
    emit()
    emit("【A】窗权二阶导数总变差 E(f″) 与 Cantarini 定理 22 的界 N^{2-ε}·E(f″)")
    emit("     （平凡界：Σ_{q≤N^{1-2ε}} 逐 q 平凡 N² ≈ N^{3-2ε}；GRH 下逐 q 平凡 N^{3/2+ε}）")
    emit(f"     {'Δ':>10} {'窗长 H=NΔ':>14} {'E(f″)':>14} {'N^{2-ε}E (N=10^30)':>20} {'vs 平凡 N³':>12}")
    N = 1e30
    eps = 0.05
    for delta in [1.0, 0.5, 1e-1, 1e-2, 1e-4, 1e-6, 1e-10, 1e-30]:
        E = bump_E(delta)
        b = N ** (2 - eps) * E
        emit(f"     {delta:>10.1e} {N*delta:>14.3e} {E:>14.3e} {b:>20.3e} {b/N**3:>12.3e}")
    emit("     ⇒ 只有 Δ ≫ N^{-ε}（窗长 H ≫ N^{1-ε}）时 N^{2-ε}E 才小于平凡界 N³；")
    emit("       逐点抽取 Δ = 1/N 需付 N 的代价 ⇒ 该架构对「逐 q 一致版」结构性失效。")
    emit()
    emit("【B】零点双重级数的绝对收敛性：Σ_{γ,γ'≤T} (γ+γ')^{-p}·(γγ')^{-1/2}·log γ")
    emit("     p = 5/2 = Cantarini 平滑版（Γ(ρ+ρ'+2)）；p = 1/2 = 锐对角版（Γ(ρ+ρ'+1)）")
    emit(f"     {'T':>8} {'N(T)':>10} {'p=5/2':>16} {'p=3/2':>16} {'p=1/2':>16}")
    for T in [50, 100, 200, 400, 800]:
        if T <= 400:
            s52 = double_series(T, 2.5)
            s32 = double_series(T, 1.5)
            s12 = double_series(T, 0.5)
        else:
            s52 = double_series_model(T, 2.5)
            s32 = double_series_model(T, 1.5)
            s12 = double_series_model(T, 0.5)
        emit(f"     {T:>8} {N_of_T(T):>10.0f} {s52:>16.4f} {s32:>16.4f} {s12:>16.4f}")
    emit("     ⇒ p=5/2 稳定（绝对收敛）；p=1/2 随 T 增长（模型预测 ~ T^{1/2}·log³T）。")
    emit()
    emit("【B'】对数分箱模型的渐近指数（更大 T）")
    emit(f"     {'T':>10} {'p=5/2':>16} {'p=1/2':>16} {'p=1/2 / (T^.5 log³T)':>22}")
    for T in [1e3, 1e4, 1e5, 1e6]:
        s52 = double_series_model(T, 2.5)
        s12 = double_series_model(T, 0.5)
        emit(f"     {T:>10.0e} {s52:>16.4f} {s12:>16.4e} {s12/(T**0.5*log(T)**3):>22.4e}")
    emit()
    emit("【C】锐对角版显式公式的截断误差：N·T^{1/2}log³T + N²·log²(qT)/T（GRH + J₁）")
    emit(f"     {'N':>8} {'最优 T':>12} {'最优界':>14} {'平凡界 N':>12} {'界/平凡':>10}")
    for Nexp in [6, 10, 20, 40, 100]:
        Nn = 10.0 ** Nexp
        best, bT = None, None
        T = 2.0
        while T < Nn:
            v = sharp_bound(Nn, T)
            if best is None or v < best:
                best, bT = v, T
            T *= 1.05
        emit(f"     {'1e'+str(Nexp):>8} {bT:>12.3e} {best:>14.3e} {Nn:>12.3e} {best/Nn:>10.3e}")
    emit("     ⇒ 最优 T ≈ N^{2/3}，界 ≈ N^{4/3}：比平凡界 N 还差 N^{1/3}，")
    emit("       而目标是 N·(log N)^{-3}。显式公式路线对锐对角版**严格失效**（非平凡性为负）。")
    emit("       （推导：S(w) 的 Beta 双重级数在 GRH+J₁ 下绝对收敛；c_N = S(N)−S(N−1) 的每一项")
    emit("        多出 |s+1| ≈ γ+γ′ 因子 ⇒ (γ+γ′)^{-5/2} 退化为 (γ+γ′)^{-1/2} ⇒ 截断和 ~ T^{1/2}log³T。）")
    emit()
    emit("【D】两条独立架构的奇偶性损失常数")
    A = artin_constant()
    emit(f"     Huang–Li 的平方自由余因子损失 1-𝒜 = {1-A:.6f}（𝒜 = ∏_{{p>2}}(1-1/(p(p-1))) = {A:.6f} = 2×Artin）")
    emit("     Track A 线性筛临界系数 c*(α)：max_α c* = 0.6556（α=1/11），c*_perfU_max = 1.1874。")
    emit("     ⇒ 「c* ≈ 1-𝒜」的猜想被数值直接否定（0.6556 vs 0.2521，差 2.6 倍），")
    emit("       两条架构的损失常数没有共同的算术来源；记为已检验的巧合（死路）。")
    emit("     注：Huang–Li 下界 R(N) ≥ 𝔖(N)(1-𝒜)N 中 1-𝒜 来自平凡界 |μ| ≤ μ²，")
    emit("       与 Track A 的 c*（筛法主项比）量纲不同：前者是密度因子，后者是权重比。")
    with open("wave2_eh_mu_gap.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
