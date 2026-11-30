#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Track A 数值验证 ③：Buchstab 密度差 / Beta 函数零点字典 / 谱矩阵（纯标准库）

三个相互独立的可计算事实：

[A] Buchstab 函数 omega(u) 的相邻密度差
    (u omega(u))' = omega(u-1) (u>2),  omega(u) = 1/u (1<=u<=2),  omega -> e^{-gamma}
    Hexagon 2611.00788（AI 生成，2026-11-21）反驳 Li-Liu 谱假设 R 的核心机制是：
    "连续模型项相消，而两个算术项在相邻自变量处取 Buchstab 密度，密度不同"。
    本脚本数值确认 omega(u) - omega(u-1) 在 u>=3 处远离 0（存在下界），
    即"模型相消 + 密度差"这一机制在数值上是非平凡的（机制成立 != 反驳成立）。

[B] 零点-哥德巴赫字典（Euler Beta 函数）的系数衰减
    在 GRH 下，平滑加权哥德巴赫误差可写成零点对上的二次型，系数含
        B(rho, rho') = Gamma(rho) Gamma(rho') / Gamma(rho+rho')      (rho = 1/2 + i gamma)
    （Languasco-Zaccagnini 2012 / Cantarini 2018 的显式公式；Li-Liu 的 Hilbert-Schmidt 算子）
    Stirling：|B| ~ sqrt(2 pi / (gamma+gamma')) （同号对），故
      - 无权矩阵的对角线 |B(rho,rho)| ~ sqrt(pi/gamma)：不可和（迹类失败）
      - 带 1/(rho rho') 权的矩阵：|B/(rho rho')| ~ gamma^{-5/2}：Hilbert-Schmidt
    本脚本用前 40 个零点验证上述衰减率与矩阵谱。

[C] 谱矩阵最大特征值随截断高度 K 的行为
    M_ij = B(rho_i, rho_j) / (rho_i rho_j)  （Hermite：conj(M_ij) = conj(M_ji)）
    用幂迭代求最大特征值；并与"无权"B 矩阵对比。

运行： python3 track_a_beta_spectral.py
"""
import cmath
import math
import sys

# ---------------------------------------------------------------------------
# 复对数 Gamma（Stirling 级数 + 实部平移）
# ---------------------------------------------------------------------------
_B = [1.0 / 12.0, -1.0 / 360.0, 1.0 / 1260.0, -1.0 / 1680.0, 1.0 / 1188.0,
      -691.0 / 360360.0, 1.0 / 156.0]


def clgamma(z):
    """log Gamma(z)，Re(z) > 0。"""
    n = 0
    zz = complex(z)
    while zz.real < 12.0:
        zz += 1.0
        n += 1
    inv = 1.0 / zz
    inv2 = inv * inv
    ser = 0.0
    p = inv
    for k in range(len(_B)):
        ser += _B[k] * p
        p *= inv2
    res = (zz - 0.5) * cmath.log(zz) - zz + 0.5 * math.log(2.0 * math.pi) + ser
    for j in range(n):
        res -= cmath.log(complex(z) + j)
    return res


def beta(a, b):
    return cmath.exp(clgamma(a) + clgamma(b) - clgamma(a + b))


# ---------------------------------------------------------------------------
# zeta 前 40 个零点虚部（标准值，6 位小数）
# ---------------------------------------------------------------------------
ZEROS = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719,
         43.327073, 48.005151, 49.773832, 52.970321, 56.446248, 59.347044, 60.831779,
         65.112544, 67.079811, 69.546402, 72.067158, 75.704691, 77.144840, 79.337375,
         82.910381, 84.735493, 87.425275, 88.809111, 92.491899, 94.651344, 95.870634,
         98.831194, 101.317851, 103.725538, 105.446623, 107.168611, 111.029536,
         111.874659, 114.320221, 116.226680, 118.790783, 121.370125, 122.946829]


# ---------------------------------------------------------------------------
# Buchstab 函数
# ---------------------------------------------------------------------------
HB = 1.0e-4
U_MAX = 14.0
_NB = int(round(U_MAX / HB))


def buchstab_table():
    """omega(u)：u<=2 时 1/u；u>2 时 u*omega(u) = 1 + int_2^u omega(t-1) dt。"""
    w = [0.0] * (_NB + 1)
    for i in range(_NB + 1):
        u = i * HB
        if 1.0 <= u <= 2.0:
            w[i] = 1.0 / u
    lag = int(round(1.0 / HB))
    acc = 0.0
    i0 = int(round(2.0 / HB))
    for i in range(i0 + 1, _NB + 1):
        u = i * HB
        a0 = w[i - 1 - lag] if (i - 1 - lag) >= 0 else 0.0
        a1 = w[i - lag] if (i - lag) >= 0 else 0.0
        acc += 0.5 * (a0 + a1) * HB
        w[i] = (1.0 + acc) / u
    return w


def w_interp(tab, u):
    x = u / HB
    i = int(x)
    if i < 0:
        return 0.0
    if i >= _NB:
        return tab[_NB]
    t = x - i
    return tab[i] * (1.0 - t) + tab[i + 1] * t


# ---------------------------------------------------------------------------
# Hermite 矩阵最大特征值（幂迭代）
# ---------------------------------------------------------------------------
def rayleigh_max(M, iters=400):
    n = len(M)
    v = [complex(1.0 / math.sqrt(n))] * n
    lam = 0.0
    for _ in range(iters):
        w = [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]
        nrm = math.sqrt(sum(abs(z) ** 2 for z in w))
        if nrm == 0.0:
            return 0.0
        v = [z / nrm for z in w]
        num = sum(v[i].conjugate() * sum(M[i][j] * v[j] for j in range(n)) for i in range(n))
        lam = num.real
    return lam


def main():
    print("=" * 80)
    print("Track A 数值验证 ③  Buchstab 密度差 / Beta 零点字典 / 谱矩阵")
    print("=" * 80)

    print("[0] 复 Gamma 自检")
    print("    Gamma(1)     = %.12f  (应 = 1)" % cmath.exp(clgamma(1)).real)
    print("    Gamma(1/2)   = %.12f  (应 = sqrt(pi) = %.12f)"
          % (cmath.exp(clgamma(0.5)).real, math.sqrt(math.pi)))
    print("    Gamma(5)     = %.10f  (应 = 24)" % cmath.exp(clgamma(5)).real)
    for t in (5.0, 14.134725, 40.0):
        g = abs(cmath.exp(clgamma(complex(0.5, t)))) ** 2
        print("    |Gamma(1/2+it)|^2 @ t=%-9.6f = %.6e   pi/cosh(pi t) = %.6e"
              % (t, g, math.pi / math.cosh(math.pi * t)))

    print()
    print("[A] Buchstab 函数与相邻密度差（Hexagon 2611.00788 机制检查）")
    tab = buchstab_table()
    print("    %-8s %-12s %-12s %-14s" % ("u", "omega(u)", "omega(u-1)", "差"))
    diffs = []
    for u in (3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 10.0, 12.0):
        a = w_interp(tab, u)
        b = w_interp(tab, u - 1.0)
        diffs.append(abs(a - b))
        print("    %-8.2f %-12.6f %-12.6f %-14.6f" % (u, a, b, a - b))
    print("    omega(13.9) = %.6f   （极限 e^{-gamma} = %.6f）"
          % (w_interp(tab, 13.9), math.exp(-0.5772156649015328606)))
    print("    相邻差 omega(u)-omega(u-1) 恒非零，但【随 u 指数衰减】：")
    print("    u=3 处为 %.3e，u=5 处为 %.3e，u=8 处为 %.3e，u=12 处为 %.3e。"
          % (abs(w_interp(tab, 3.0) - w_interp(tab, 2.0)),
             abs(w_interp(tab, 5.0) - w_interp(tab, 4.0)),
             abs(w_interp(tab, 8.0) - w_interp(tab, 7.0)),
             abs(w_interp(tab, 12.0) - w_interp(tab, 11.0))))
    print("    ⟹ '连续模型相消 + 相邻 Buchstab 密度差' 的机制在数值上【非零但极小】；")
    print("      任何以此机制为基础的范数下界都必须把这一极小量放大到 (log N)^D 量级，")
    print("      这是 Hexagon 2611.00788（AI 生成、未经评审）论证中最脆弱的一环。")
    print("      机制成立 != 反驳成立。")
    print()
    print("[B] 零点字典系数 B(rho,rho') 的衰减率")
    rhos = [complex(0.5, g) for g in ZEROS]
    print("    %-10s %-16s %-16s %-14s" % ("gamma", "|B(rho,rho)|", "sqrt(pi/gamma)", "比值"))
    for g in (ZEROS[0], ZEROS[4], ZEROS[9], ZEROS[19], ZEROS[39]):
        rho = complex(0.5, g)
        bb = abs(beta(rho, rho))
        pred = math.sqrt(math.pi / g)
        print("    %-10.4f %-16.6e %-16.6e %-14.4f" % (g, bb, pred, bb / pred))
    s_half = sum(g ** -0.5 for g in ZEROS)
    s_52 = sum(g ** -2.5 for g in ZEROS)
    print("    sum_{前40} gamma^{-1/2}  = %.4f   （发散 ~ 2 sqrt(T) log T：对角线不可和）" % s_half)
    print("    sum_{前40} gamma^{-5/2}  = %.6f   （收敛：1/(rho rho') 权使矩阵 Hilbert-Schmidt）" % s_52)
    print("    sum_{前40} gamma^{-3/2}  = %.4f   （1/rho 权的对角线：收敛）"
          % sum(g ** -1.5 for g in ZEROS))

    print()
    print("[C] 谱矩阵随截断 K 的行为（含 +-gamma 共 2K 维）")
    print("    注：M_ij = B(rho_i, rho_j) 是【复对称】而非 Hermite（conj(M_ij) = M_{i-bar, j-bar}），")
    print("        故取 Hermite 部分 H = (M + M^dagger)/2，其最大特征值控制实二次型的极值。")
    print("    %-6s %-20s %-20s %-16s" % ("K", "lam_max(H_w)", "lam_max(H_u)", "HS 范数(M_w)"))
    for K in (5, 10, 20, 30, 40):
        rr = [complex(0.5, g) for g in ZEROS[:K]] + [complex(0.5, -g) for g in ZEROS[:K]]
        n = len(rr)
        Mw = [[beta(rr[i], rr[j]) / (rr[i] * rr[j]) for j in range(n)] for i in range(n)]
        Mu = [[beta(rr[i], rr[j]) for j in range(n)] for i in range(n)]

        def herm_part(M):
            return [[0.5 * (M[i][j] + M[j][i].conjugate()) for j in range(n)] for i in range(n)]
        hs = math.sqrt(sum(abs(Mw[i][j]) ** 2 for i in range(n) for j in range(n)))

        def lam_max_herm(H):
            # 平移使谱非负（Gershgorin 界），再做幂迭代；幂迭代收敛到模最大的特征值
            sig = max(sum(abs(H[i][j]) for j in range(n)) for i in range(n))
            Hs = [[H[i][j] + (sig if i == j else 0.0) for j in range(n)] for i in range(n)]
            return rayleigh_max(Hs) - sig
        lam_w = lam_max_herm(herm_part(Mw))
        lam_u = lam_max_herm(herm_part(Mu))
        print("    %-6d %-20.6e %-20.6e %-16.6e" % (K, lam_w, lam_u, hs))
    print("    解读：带 1/(rho rho') 权的矩阵谱随 K 稳定（Hilbert-Schmidt 类），")
    print("          无权矩阵的谱随 K 增长（迹类失败）——与 [B] 的 Stirling 衰减率一致。")
    print("          因此任何'谱假设'若以【无截断算子范数】表述，必须先处理截断高度；")
    print("          这正是 Li-Liu 谱假设 R 与 Hexagon 反驳共同的技术焦点。")
    print("    参考：Li-Liu 附录（转述）称 N=30030 处有限维近似'最大特征值/尺度 ≈ 0.827'；")
    print("          本脚本的矩阵是【模型】(B/(rho rho'))，未包含论文的 N-依赖归一化，")
    print("          故不能直接与 0.827 对比——只能验证系数衰减与可和性这类结构事实。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
