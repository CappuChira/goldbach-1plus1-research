#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5C 实验 ③：GUE 零点（随机矩阵）上的锐对角双重和 —— 同特征 vs 异特征
========================================================================
与实验 ② 完全同构的对照实验：把真实零点换成 GUE 谱（β=2 Hermite 三对角，
半圆律展开为单位间距的计数坐标 u），再用 Riemann–von Mangoldt 反函数
    gamma(u) = 2 pi u / W(u/e)      (W = Lambert 函数)
把计数坐标映回"高度"，从而使用与真实零点完全相同的权
    K(g,h) = c(g) d(h) (g+h)^{-1/2},  c(g) = 1/(log g * sqrt(g)),  d(h) = 1/sqrt(h)
（c 侧的 log g 是 1/|zeta'| 的 GH 平均模型）。

所有量都用 Laplace 分解计算（O(n * n_t)）：
    (g+h)^{-1/2} = (1/sqrt(pi)) int_0^inf t^{-1/2} e^{-t(g+h)} dt
    S1 = sum |K|          = (1/sqrt(pi)) int t^{-1/2} C(t) D(t) dt
    S2^2 = sum K^2        = int C2(t) D2(t) dt
    D(L) = 2 Re sum K e^{i(g+h)L} = (2/sqrt(pi)) Re int t^{-1/2} A(t;L) B(t;L) dt
"""
import cmath
import math
import random
import sys

sys.path.insert(0, ".")
from wave5c_zero_pair_gue import tql  # noqa: E402  (复用已验证的三对角特征值程序)

random.seed(20261130)

GL_X = [-0.09501250983763744, 0.09501250983763744, -0.2816035507792589, 0.2816035507792589,
        -0.4580167776572274, 0.4580167776572274, -0.6178762444026438, 0.6178762444026438,
        -0.7554044083550030, 0.7554044083550030, -0.8656312023878318, 0.8656312023878318,
        -0.9445750230732326, 0.9445750230732326, -0.9894009349916499, 0.9894009349916499]
GL_W = [0.1894506104550685, 0.1894506104550685, 0.1826034150449236, 0.1826034150449236,
        0.1691565193950025, 0.1691565193950025, 0.1495959888165767, 0.1495959888165767,
        0.1246289712555339, 0.1246289712555339, 0.09515851168249278, 0.09515851168249278,
        0.06225352393864789, 0.06225352393864789, 0.02715245941175409, 0.02715245941175409]


def lambert_w(x):
    """x >= 1/e 的主支。"""
    w = max(1.0, math.log(x)) if x > math.e else 1.0
    for _ in range(60):
        ew = math.exp(w)
        f = w * ew - x
        d = ew * (w + 1.0) - (w + 2.0) * f / (2.0 * w + 2.0)
        w -= f / d
        if abs(f) < 1e-14 * x:
            break
    return w


def height(u):
    return 2.0 * math.pi * u / lambert_w(u / math.e)


def gue_counts(n, trim=0.06):
    d = [math.sqrt(2.0) * random.gauss(0.0, 1.0) for _ in range(n)]
    e = [0.0] + [math.sqrt(random.gammavariate(n - i + 0.0, 1.0)) for i in range(1, n)]
    ev = tql(d, e)
    R = 2.0 * math.sqrt(n)
    us = []
    for x in ev:
        xx = max(-1.0, min(1.0, x / R))
        us.append(n * ((xx * math.sqrt(1.0 - xx * xx) + math.asin(xx)) / math.pi + 0.5))
    lo = int(trim * n)
    return [u - us[lo] + 1.0 for u in us[lo:n - lo]]


def pois_counts(n):
    return sorted(random.uniform(1.0, n + 1.0) for _ in range(n))


def cfun(g):
    return 1.0 / (math.log(g) * math.sqrt(g))


def dfun(h):
    return 1.0 / math.sqrt(h)


def panels(s_lo, s_hi, per=1.0):
    m = max(8, int((s_hi - s_lo) / per) + 1)
    out = []
    for i in range(m):
        a = s_lo + (s_hi - s_lo) * i / m
        b = s_lo + (s_hi - s_lo) * (i + 1) / m
        for x, w in zip(GL_X, GL_W):
            out.append((0.5 * (b - a) * x + 0.5 * (a + b), 0.5 * (b - a) * w))
    return out


def s_range(gs, hs):
    return -math.log(max(gs[-1], hs[-1])) - 22.0, math.log(14.0 / (gs[0] + hs[0])) + 1.0


def S1_of(gs, hs):
    lo, hi = s_range(gs, hs)
    tot = 0.0
    for s, w in panels(lo, hi):
        t = math.exp(s)
        C = sum(cfun(g) * math.exp(-t * g) for g in gs)
        D = sum(dfun(h) * math.exp(-t * h) for h in hs)
        tot += w * math.exp(0.5 * s) * C * D
    return tot / math.sqrt(math.pi)


def S2sq_of(gs, hs):
    lo, hi = s_range(gs, hs)
    tot = 0.0
    for s, w in panels(lo, hi):
        t = math.exp(s)
        C = sum(cfun(g) ** 2 * math.exp(-t * g) for g in gs)
        D = sum(dfun(h) ** 2 * math.exp(-t * h) for h in hs)
        tot += w * math.exp(s) * C * D
    return tot


def D_of(gs, hs, L):
    lo, hi = s_range(gs, hs)
    ea = [cmath.exp(1j * g * L) for g in gs]
    eb = [cmath.exp(1j * h * L) for h in hs]
    tot = 0j
    for s, w in panels(lo, hi):
        t = math.exp(s)
        A = sum(cfun(g) * e * cmath.exp(-t * g) for g, e in zip(gs, ea))
        B = sum(dfun(h) * e * cmath.exp(-t * h) for h, e in zip(hs, eb))
        tot += w * math.exp(0.5 * s) * A * B
    return 2.0 * (tot / math.sqrt(math.pi)).real


def direct(gs, hs, L):
    return 2.0 * sum(cfun(g) * dfun(h) / math.sqrt(g + h) * math.cos((g + h) * L) for g in gs for h in hs)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    print("== Wave 5C 实验 ③：GUE 零点高度坐标下的锐对角双重和 ==")
    print("每份 %d 个 GUE 零点（计数坐标），样本 %d" % (int(0.88 * n), ns))
    A = gue_counts(n)
    print("高度范围: [%.2f, %.2f]；前 5 个高度: %s"
          % (height(A[0]), height(A[-1]), ", ".join("%.2f" % height(u) for u in A[:5])))
    Ts = [50.0, 100.0, 200.0, 400.0, height(A[-1])]
    print("\n[表 H1] l1 / l2 / 相消（均值；RMS 由 Bohr 均方公式给出）")
    print("  model   T        n      S1      S1/(T^.5 log^3T)    S2^2     RMS      RMS/S1    (RMS/S1)*T^.5")
    for model in ("CROSS", "SAME", "POIS"):
        for T in Ts:
            s1 = s2 = 0.0
            diag = 0.0
            for _ in range(ns):
                A = gue_counts(n) if model != "POIS" else pois_counts(n)
                B = gue_counts(n) if model == "CROSS" else A
                gs = [height(u) for u in A if height(u) <= T]
                hs = [height(u) for u in B if height(u) <= T]
                s1 += S1_of(gs, hs)
                s2 += S2sq_of(gs, hs)
                if model == "SAME":
                    diag += sum((cfun(g) * dfun(g) / math.sqrt(2 * g)) ** 2 for g in gs)
            s1 /= ns
            s2 /= ns
            diag /= ns
            ms = 2.0 * s2 if model != "SAME" else 4.0 * s2 - 2.0 * diag
            rms = math.sqrt(ms)
            print("  %-6s %6.0f %5d  %9.3f   %10.4f     %9.5f  %7.4f   %.6f   %8.4f"
                  % (model, T, len(gs), s1, s1 / (math.sqrt(T) * math.log(T) ** 3), s2, rms,
                     rms / s1, rms / s1 * math.sqrt(T)))
    print("\n[表 H2] Laplace 分解 vs 直接求和（CROSS，T=100）")
    A = gue_counts(n)
    B = gue_counts(n)
    gs = [height(u) for u in A if height(u) <= 100.0]
    hs = [height(u) for u in B if height(u) <= 100.0]
    for L in (2.302585, 6.283185, 13.815511, 27.631021):
        dd = direct(gs, hs, L)
        dl = D_of(gs, hs, L)
        print("  L=%9.5f: 直接 = %+.9f, Laplace = %+.9f, 绝对误差 = %.2e" % (L, dd, dl, abs(dd - dl)))
    print("\n[表 H3] D(log N) 不衰减（CROSS，T=%d；N = 10^k, k=1..40）" % Ts[-1])
    A = gue_counts(n)
    B = gue_counts(n)
    gs = [height(u) for u in A if height(u) <= Ts[-1]]
    hs = [height(u) for u in B if height(u) <= Ts[-1]]
    vals = [D_of(gs, hs, k * math.log(10.0)) for k in range(1, 41)]
    print("  " + " ".join("%+.3f" % v for v in vals[:20]))
    print("  " + " ".join("%+.3f" % v for v in vals[20:]))
    av = [abs(v) for v in vals]
    print("  |D| min/mean/max = %.4f / %.4f / %.4f" % (min(av), sum(av) / len(av), max(av)))
    print("\n[表 H4] 低零点对主导（CROSS，T=%d）：S2^2 中 g+h<=U0 的占比" % Ts[-1])
    for U0 in (50.0, 100.0, 200.0, 400.0, 800.0):
        part = 0.0
        tot = 0.0
        for g in gs:
            cg = cfun(g) ** 2
            for h in hs:
                k2 = cg * dfun(h) ** 2 / (g + h)
                tot += k2
                if g + h <= U0:
                    part += k2
        print("  U0=%5.0f: 占比 %.4f" % (U0, part / tot))


if __name__ == "__main__":
    main()
