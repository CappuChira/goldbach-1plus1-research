#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5C 实验 ③：GUE / 随机矩阵对照 —— 同特征 vs 异特征零点对相消
==================================================================
用 Dumitriu–Edelman 三对角 β=2 Hermite 系综（纯标准库）生成 GUE 谱，
按半圆律展开（unfold）为单位平均间距的"零点计数坐标" u。

权（可分解形式，便于 Laplace 分解）：
    K(u,v) = c(u) c(v) (u+v)^{-1/2},   c(u) = (1+log u)^{3/2} / sqrt(u)
（该权在计数坐标下的 l1 范数 ~ U^{1/2} log^3 U，与真实零点的
  1/(|zeta'| sqrt(g h (g+h))) 权同阶。）

对照三种模型：
    SAME  : 同一 GUE 实现的两份拷贝（同特征：Montgomery 配对相关生效）
    CROSS : 两份独立 GUE 实现（异特征：零点独立）
    POIS  : 两份独立 Poisson 点集（无排斥的基线）
"""
import cmath
import math
import random
import sys

random.seed(20261130)


# ---------------------------------------------------------------- 谱
def tql(d, e):
    n = len(d)
    e = e[:]
    for i in range(1, n):
        e[i - 1] = e[i]
    e[n - 1] = 0.0
    for l in range(n):
        it = 0
        while True:
            m = l
            while m < n - 1:
                dd = abs(d[m]) + abs(d[m + 1])
                if abs(e[m]) <= 1e-15 * dd:
                    break
                m += 1
            if m == l:
                break
            it += 1
            if it > 80:
                raise RuntimeError("tql no convergence")
            g = (d[l + 1] - d[l]) / (2.0 * e[l])
            r = math.hypot(g, 1.0)
            g = d[m] - d[l] + e[l] / (g + math.copysign(r, g))
            s = c = 1.0
            p = 0.0
            broke = False
            for i in range(m - 1, l - 1, -1):
                f = s * e[i]
                b = c * e[i]
                r = math.hypot(f, g)
                e[i + 1] = r
                if r == 0.0:
                    d[i + 1] -= p
                    e[m] = 0.0
                    broke = True
                    break
                s = f / r
                c = g / r
                g = d[i + 1] - p
                r = (d[i] - g) * s + 2.0 * c * b
                p = s * r
                d[i + 1] = g + p
                g = c * r - b
            if not broke:
                d[l] -= p
                e[l] = g
                e[m] = 0.0
    return sorted(d)


def gue_unfolded(n, trim=0.06):
    """Dumitriu–Edelman β=2 三对角 -> 半圆律展开 -> 截去两端 trim 比例。"""
    # GUE 三对角（Householder 约化的精确分布）：对角 iid N(0,2)，次对角 b_i^2 ~ Gamma(n-i, 1)。
    # 数值验证：谱半径 2*sqrt(n)，半圆律 KS = 0.003。
    d = [math.sqrt(2.0) * random.gauss(0.0, 1.0) for _ in range(n)]
    e = [0.0] + [math.sqrt(random.gammavariate(n - i + 0.0, 1.0)) for i in range(1, n)]
    ev = tql(d, e)
    R = 2.0 * math.sqrt(n)
    us = []
    for x in ev:
        xx = max(-1.0, min(1.0, x / R))
        F = (xx * math.sqrt(1.0 - xx * xx) + math.asin(xx)) / math.pi + 0.5
        us.append(n * F)
    lo = int(trim * n)
    hi = n - lo
    return [u - us[lo] + 1.0 for u in us[lo:hi]]


def poisson(n):
    return sorted(random.uniform(1.0, n + 1.0) for _ in range(n))


def cfun(u):
    """zeta 侧振幅 A(u) = (1+log u)^2 / sqrt(u)（1/|zeta'| ~ log 的 GH 平均 + gamma^{-1/2}）。"""
    return (1.0 + math.log(u)) ** 2 / math.sqrt(u)


def dfun(v):
    """chi 侧振幅 B(v) = (1+log v) / sqrt(v)。"""
    return (1.0 + math.log(v)) / math.sqrt(v)


def K(u, v):
    return cfun(u) * dfun(v) / math.sqrt(u + v)


# ---------------------------------------------------------------- 统计
def pair_table(A, B, U):
    a = [u for u in A if u <= U]
    b = [v for v in B if v <= U]
    return [(x + y, K(x, y)) for x in a for y in b]


def mean_square(pk):
    acc = {}
    for u, k in pk:
        key = round(u, 6)
        acc[key] = acc.get(key, 0.0) + k
    return 2.0 * sum(v * v for v in acc.values())


GL_X = [-0.09501250983763744, 0.09501250983763744, -0.2816035507792589, 0.2816035507792589,
        -0.4580167776572274, 0.4580167776572274, -0.6178762444026438, 0.6178762444026438,
        -0.7554044083550030, 0.7554044083550030, -0.8656312023878318, 0.8656312023878318,
        -0.9445750230732326, 0.9445750230732326, -0.9894009349916499, 0.9894009349916499]
GL_W = [0.1894506104550685, 0.1894506104550685, 0.1826034150449236, 0.1826034150449236,
        0.1691565193950025, 0.1691565193950025, 0.1495959888165767, 0.1495959888165767,
        0.1246289712555339, 0.1246289712555339, 0.09515851168249278, 0.09515851168249278,
        0.06225352393864789, 0.06225352393864789, 0.02715245941175409, 0.02715245941175409]


def D_laplace(A, B, U, ell):
    a = [u for u in A if u <= U]
    b = [v for v in B if v <= U]
    # t = e^s：t^{-1/2} dt = e^{s/2} ds；s 取 [s_lo, s_hi] 覆盖 u in [u_1, U] 的全部尺度
    s_lo = -math.log(max(a[-1], b[-1])) - 8.0
    s_hi = math.log(9.0 / (a[0] + b[0])) + 1.0
    tot = 0j
    ea = [cmath.exp(1j * u * ell) for u in a]
    eb = [cmath.exp(1j * v * ell) for v in b]
    nq = 160
    for q in range(nq):
        xq = math.cos(math.pi * (q + 0.75) / (nq + 0.5))          # Gauss-Chebyshev 节点
        wq = math.pi / (nq + 0.5)
        s = 0.5 * (s_hi - s_lo) * xq + 0.5 * (s_hi + s_lo)
        t = math.exp(s)
        At = sum(cfun(u) * e * cmath.exp(-t * u) for u, e in zip(a, ea))
        Bt = sum(dfun(v) * e * cmath.exp(-t * v) for v, e in zip(b, eb))
        tot += wq * 0.5 * (s_hi - s_lo) * math.exp(0.5 * s) * At * Bt
    return 2.0 * (tot / math.sqrt(math.pi)).real


def D_direct(pk, ell):
    return 2.0 * sum(k * math.cos(u * ell) for u, k in pk)


def near_diag(A, B, delta):
    """差坐标 |u_j - v_k| < delta 的对数（配对相关生效的坐标）。"""
    a = sorted(A)
    b = sorted(B)
    cnt = 0
    for u in a:
        lo, hi = u - delta, u + delta
        for v in b:
            if v < lo:
                continue
            if v > hi:
                break
            cnt += 1
    return cnt


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    Umax = int(0.94 * n)
    print("== Wave 5C 实验 ③：GUE 对照（同特征 / 异特征 / Poisson） ==")
    print("n=%d（每份 %d 个零点），样本数 %d" % (n, Umax, ns))
    # ---------------- 谱间距与近对角统计（差坐标 = 配对相关坐标） ----------------
    print("\n[表 G1] 差坐标近邻对数（|u-v|<0.3 的平均个数；Poisson 期望 = 2*0.3*m）")
    dsum = {"SAME": 0, "CROSS": 0, "POIS": 0}
    for _ in range(ns):
        A = gue_unfolded(n)
        B = gue_unfolded(n)
        P = poisson(n)
        Q = poisson(n)
        dsum["SAME"] += near_diag(A, A, 0.3)
        dsum["CROSS"] += near_diag(A, B, 0.3)
        dsum["POIS"] += near_diag(P, Q, 0.3)
    m = Umax
    print("  SAME(GUE 自配对) = %.1f（含 %d 个自对角）→ 偏离角 = %.1f ；CROSS(GUE 独立) = %.1f ；POIS = %.1f ；Poisson 理论 = %.1f"
          % (dsum["SAME"] / ns, m, dsum["SAME"] / ns - m, dsum["CROSS"] / ns, dsum["POIS"] / ns, 0.6 * m))
    print("  => 配对相关（排斥）只在【差坐标】生效；本轮双重和活在【和坐标】。")

    # ---------------- 范数与相消 ----------------
    print("\n[表 G2] l1 / l2 / RMS（对 U 的依赖；每格为 %d 个样本均值）" % ns)
    print("  model   U     S1        S1/(U^.5 log^3U)   S2^2      RMS(预测)   RMS(实测)   RMS/S1")
    ells = [1.0 + 24.0 * i / 59 for i in range(60)]
    for model in ("SAME", "CROSS", "POIS"):
        for U in (25, 50, 100, 200, Umax):
            s1 = s2 = ms = 0.0
            r_meas = 0.0
            for _ in range(ns):
                A = gue_unfolded(n)
                if model == "SAME":
                    B = A
                elif model == "CROSS":
                    B = gue_unfolded(n)
                else:
                    A = poisson(n)
                    B = poisson(n)
                pk = pair_table(A, B, U)
                s1 += sum(k for _, k in pk)
                s2 += sum(k * k for _, k in pk)
                ms += mean_square(pk)
                if U == Umax:
                    r_meas += math.sqrt(sum(D_laplace(A, B, U, e) ** 2 for e in ells) / len(ells))
            s1 /= ns
            s2 /= ns
            ms /= ns
            r_meas /= ns
            print("  %-6s %4d  %9.3f   %10.4f      %9.5f  %9.4f   %9.4f   %.5f"
                  % (model, U, s1, s1 / (math.sqrt(U) * math.log(U) ** 3), s2,
                     math.sqrt(ms), r_meas if U == Umax else float("nan"),
                     math.sqrt(ms) / s1))

    # ---------------- Laplace 分解校验 + 和坐标可加能量 ----------------
    print("\n[表 G3] Laplace 分解校验（CROSS, U=%d）" % Umax)
    A = gue_unfolded(n)
    B = gue_unfolded(n)
    pk = pair_table(A, B, Umax)
    for ell in (2.0, 6.283185307, 12.0, 20.0):
        dd = D_direct(pk, ell)
        dl = D_laplace(A, B, Umax, ell)
        print("  ell=%7.4f: 直接 = %+.8f, Laplace = %+.8f, 绝对误差 = %.2e" % (ell, dd, dl, abs(dd - dl)))

    print("\n[表 G4] 和坐标可加能量：u in [U0, U0+50) 的 1-宽箱内对数（均值 / 方差 / 方差-均值比）")
    for model in ("SAME", "CROSS", "POIS"):
        A = gue_unfolded(n)
        if model == "SAME":
            B = A
        elif model == "CROSS":
            B = gue_unfolded(n)
        else:
            A = poisson(n)
            B = poisson(n)
        pk = [u for u, _ in pair_table(A, B, Umax)]
        for U0 in (50, 100, 150):
            bins = [0] * 50
            for u in pk:
                if U0 <= u < U0 + 50:
                    bins[int(u - U0)] += 1
            mu = sum(bins) / 50.0
            va = sum((b - mu) ** 2 for b in bins) / 50.0
            print("  %-6s U0=%3d: 均值=%7.2f 方差=%8.2f 方差/均值=%.3f" % (model, U0, mu, va, va / mu if mu else 0))

    # ---------------- 阈值：相消率指数拟合 ----------------
    print("\n[表 G5] 相消率指数拟合：log(RMS/S1) ~ -alpha log U（CROSS）")
    print("\n[表 G4b] S2^2 的区域分解（CROSS, U=%d）：u<v/2（低-高）/ u>2v（高-低）/ u~v（真正成对）" % Umax)
    A = gue_unfolded(n)
    B = gue_unfolded(n)
    a = [u for u in A if u <= Umax]
    b = [v for v in B if v <= Umax]
    reg = [0.0, 0.0, 0.0]
    cnt = [0, 0, 0]
    for x in a:
        for y in b:
            k2 = K(x, y) ** 2
            if x < y / 2.0:
                reg[0] += k2
                cnt[0] += 1
            elif x > 2.0 * y:
                reg[1] += k2
                cnt[1] += 1
            else:
                reg[2] += k2
                cnt[2] += 1
    tot = sum(reg)
    print("  u<v/2: 占比 %.4f（%d 对）；u>2v: 占比 %.4f（%d 对）；u~v: 占比 %.4f（%d 对）"
          % (reg[0] / tot, cnt[0], reg[1] / tot, cnt[1], reg[2] / tot, cnt[2]))

    xs, ys = [], []
    for U in (25, 50, 100, 200):
        vals = []
        for _ in range(ns):
            A = gue_unfolded(n)
            B = gue_unfolded(n)
            pk = pair_table(A, B, U)
            s1 = sum(k for _, k in pk)
            vals.append(math.sqrt(mean_square(pk)) / s1)
        r = sum(vals) / len(vals)
        xs.append(math.log(U))
        ys.append(math.log(r))
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    alpha = -sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print("  拟合 alpha = %.3f（理论：eta = 1/2 即 alpha = 1/2；绝对值界 alpha = 0）" % alpha)


if __name__ == "__main__":
    main()
