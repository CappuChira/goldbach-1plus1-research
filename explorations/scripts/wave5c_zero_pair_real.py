#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5C 实验 ②：锐对角零点对双重和 —— 真实低阶零点上的 ℓ¹/ℓ²/相消实验
======================================================================
对象（Wave 2B 死路 E4 / M1）：
    D_T(L) = 2 Re sum_{0<g<=T} sum_{0<h<=T} K(g,h) exp(i (g+h) L),  L = log N,
    K(g,h) = 1 / (|zeta'(rho)| * sqrt(g h (g+h)))          ("arith" 权)
    K(g,h) = 1 / sqrt(g h (g+h))                            ("pure" 权)
异号零点对被 Gamma 因子指数压低，故只保留同号（正纵坐标）对。

检验的四条命题：
  P1  l1 范数发散：S1(T) ~ c T^{1/2} log^3 T（Wave 2 表 B 的指数 1/2）
  P2  l2 范数收敛：S2(T)^2 -> 常数（双重级数属于 l2 \ l1）
  P3  相消把 T^{1/2} 压到 O(1)：RMS_L D_T 不随 T 衰减，且 RMS ~ sqrt(2) |K|_2
  P4  低阶零点主导：S2^2 的绝大部分来自 g+h <= 100 的"低零点对"
"""
import cmath
import math
import sys

CACHE = sys.argv[1] if len(sys.argv) > 1 else "wave5c_zeros_cache.txt"


def load():
    fam = {}
    for line in open(CACHE, encoding="utf-8"):
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        fam.setdefault(p[0], []).append((float(p[2]), float(p[3])))
    return fam


FAM = load()
ZETA = FAM["zeta"]
CHI3 = FAM["chi_3_k1"]
CHI4 = FAM["chi_-4"]
CHI5A = FAM["chi_5_k1"]
CHI5B = FAM["chi_5_k2"]
CHI7A = FAM["chi_7_k1"]
CHI8 = FAM["chi_8"]
CHIM8 = FAM["chi_-8"]


def K_pure(g, h, zg=1.0):
    return 1.0 / math.sqrt(g * h * (g + h))


def K_arith(g, h, zg=1.0):
    return 1.0 / (zg * math.sqrt(g * h * (g + h)))


def pairs(A, B, T, wfun):
    """返回 [(u, K)]，A/B 为 [(gamma, |L'|)]，只取 gamma<=T。"""
    a = [x for x in A if x[0] <= T]
    b = [x for x in B if x[0] <= T]
    out = []
    for g, zg in a:
        for h, zh in b:
            out.append((g + h, wfun(g, h, zg)))
    return out


def stats(pk):
    s1 = sum(k for _, k in pk)
    s2 = sum(k * k for _, k in pk)
    return s1, s2


def mean_square_formula(pk):
    """Bohr 均方：mean_L D(L)^2 = 2 sum_u |A_u|^2，A_u = sum_{u_j=u} K_j。
    （D = 2 Re sum_j K_j e^{i u_j L}；u 相同者相干叠加。）"""
    acc = {}
    for u, k in pk:
        key = round(u, 7)
        acc[key] = acc.get(key, 0.0) + k
    return 2.0 * sum(v * v for v in acc.values())


def D_of_L(pk, L):
    s = 0j
    for u, k in pk:
        s += k * cmath.exp(1j * u * L)
    return 2.0 * s.real


def rms_over(pk, Ls):
    vals = [D_of_L(pk, L) for L in Ls]
    return math.sqrt(sum(v * v for v in vals) / len(vals)), min(vals), max(vals), vals


# ---- Laplace 分解（精确恒等式）：(g+h)^{-1/2} = (1/sqrt(pi)) int_0^inf t^{-1/2} e^{-t(g+h)} dt
GL_X = [-0.09501250983763744, 0.09501250983763744, -0.2816035507792589, 0.2816035507792589,
        -0.4580167776572274, 0.4580167776572274, -0.6178762444026438, 0.6178762444026438,
        -0.7554044083550030, 0.7554044083550030, -0.8656312023878318, 0.8656312023878318,
        -0.9445750230732326, 0.9445750230732326, -0.9894009349916499, 0.9894009349916499]
GL_W = [0.1894506104550685, 0.1894506104550685, 0.1826034150449236, 0.1826034150449236,
        0.1691565193950025, 0.1691565193950025, 0.1495959888165767, 0.1495959888165767,
        0.1246289712555339, 0.1246289712555339, 0.09515851168249278, 0.09515851168249278,
        0.06225352393864789, 0.06225352393864789, 0.02715245941175409, 0.02715245941175409]


def _panels(s_lo, s_hi, per=0.5):
    m = max(8, int((s_hi - s_lo) / per) + 1)
    out = []
    for i in range(m):
        a = s_lo + (s_hi - s_lo) * i / m
        b = s_lo + (s_hi - s_lo) * (i + 1) / m
        for x, w in zip(GL_X, GL_W):
            out.append((0.5 * (b - a) * x + 0.5 * (a + b), 0.5 * (b - a) * w))
    return out


def D_laplace(A, B, T, L, wfun):
    """D(L) = (2/sqrt(pi)) Re int_0^inf t^{-1/2} A(t) B(t) dt（t = e^s 换元）。"""
    a = [x for x in A if x[0] <= T]
    b = [x for x in B if x[0] <= T]

    def cg(g, zg):
        return 1.0 / (zg * math.sqrt(g)) if wfun is K_arith else 1.0 / math.sqrt(g)
    s_lo = -math.log(max(a[-1][0], b[-1][0])) - 22.0
    s_hi = math.log(14.0 / (a[0][0] + b[0][0])) + 1.0
    ea = [cmath.exp(1j * g * L) for g, zg in a]
    eb = [cmath.exp(1j * h * L) for h, zh in b]
    tot = 0j
    for s, w in _panels(s_lo, s_hi):
        t = math.exp(s)
        At = sum(cg(g, zg) * e * cmath.exp(-t * g) for (g, zg), e in zip(a, ea))
        Bt = sum((1.0 / math.sqrt(h)) * e * cmath.exp(-t * h) for (h, zh), e in zip(b, eb))
        tot += w * math.exp(0.5 * s) * At * Bt
    return 2.0 * (tot / math.sqrt(math.pi)).real


def main():
    print("== Wave 5C 实验 ②：真实零点上的锐对角双重和 ==")
    print("缓存: %s" % CACHE)
    print("zeta: %d 个零点 (T<=200)，chi_3: %d，chi_-4: %d" % (len(ZETA), len(CHI3), len(CHI4)))

    print("\n[表 1] l1 / l2 范数随截断 T（权 = arith: 1/(|zeta'| sqrt(gh(g+h)))；非 zeta 侧用 pure）")
    print("  pair        T     n1   n2      S1        S1/(T^.5 log^3T)     S2^2      S2^2(200)")
    for name, A, B in (("zeta x zeta", ZETA, ZETA), ("zeta x chi3", ZETA, CHI3),
                       ("chi3 x chi3", CHI3, CHI3), ("chi3 x chi4", CHI3, CHI4),
                       ("zeta x chi-4", ZETA, CHI4), ("chi5a x chi5b", CHI5A, CHI5B)):
        s2full = stats(pairs(A, B, 200.0, K_pure if name[0] != "z" else K_arith))[1]
        for T in (25.0, 50.0, 100.0, 150.0, 200.0):
            wf = K_arith if name[0] == "z" else K_pure
            pk = pairs(A, B, T, wf)
            s1, s2 = stats(pk)
            n1 = len([1 for x in A if x[0] <= T])
            n2 = len([1 for x in B if x[0] <= T])
            print("  %-12s %5.0f %4d %4d  %10.4f   %10.4f      %9.5f   %9.5f"
                  % (name, T, n1, n2, s1, s1 / (math.sqrt(T) * math.log(T) ** 3), s2, s2full))

    print("\n[表 2] D_T(L) 的 L-统计（L = log N；网格 1：log 10^k, k=1..120；网格 2：[60,260] 步长 0.1）")
    print("  pair         T     |K|_2    预测RMS=sqrt(均方)   RMS(网格1)  min     max    RMS(网格2)")
    Ls1 = [k * math.log(10.0) for k in range(1, 121)]
    Ls2 = [60.0 + 0.1 * i for i in range(2001)]
    store = {}
    for name, A, B in (("zeta x zeta", ZETA, ZETA), ("zeta x chi3", ZETA, CHI3),
                       ("chi3 x chi3", CHI3, CHI3), ("chi3 x chi4", CHI3, CHI4),
                       ("chi5a x chi5b", CHI5A, CHI5B), ("chi8 x chi-8", CHI8, CHIM8)):
        for T in (25.0, 50.0, 100.0, 200.0):
            wf = K_arith if name[0] == "z" else K_pure
            pk = pairs(A, B, T, wf)
            _, s2 = stats(pk)
            ms = mean_square_formula(pk)
            r1, mn, mx, _ = rms_over(pk, Ls1)
            r2, _, _, _ = rms_over(pk, Ls2)
            store[(name, T)] = (pk, s2, ms)
            print("  %-12s %5.0f  %7.4f   %9.4f        %8.4f  %7.3f %7.3f  %8.4f"
                  % (name, T, math.sqrt(s2), math.sqrt(ms), r1, mn, mx, r2))

    print("\n[表 3] 低零点对主导性（zeta x chi3，arith 权，T=200）：S2^2 中 g+h<=U0 的占比与尾部 RMS")
    pk, s2, ms = store[("zeta x chi3", 200.0)]
    for U0 in (30.0, 50.0, 100.0, 200.0, 400.0):
        part = sum(k * k for u, k in pk if u <= U0)
        tail = sum(k * k for u, k in pk if u > U0)
        print("  U0=%5.0f: 累计 S2^2 占比 = %.4f，尾部 sqrt(2*sum_{u>U0}K^2) = %.4f"
              % (U0, part / s2, math.sqrt(2.0 * tail)))

    print("\n[表 3b] S2^2 的区域分解（zeta x chi3，arith 权，T=200）")
    a = [x for x in ZETA if x[0] <= 200.0]
    b = [x for x in CHI3 if x[0] <= 200.0]
    reg = [0.0, 0.0, 0.0]
    cnt = [0, 0, 0]
    for g, zg in a:
        for h, zh in b:
            k2 = K_arith(g, h, zg) ** 2
            if g < h / 2.0:
                reg[0] += k2
                cnt[0] += 1
            elif g > 2.0 * h:
                reg[1] += k2
                cnt[1] += 1
            else:
                reg[2] += k2
                cnt[2] += 1
    tot = sum(reg)
    print("  g<h/2（低 zeta 零点 + 高 chi 零点）: 占比 %.4f（%d 对）" % (reg[0] / tot, cnt[0]))
    print("  g>2h（高 zeta 零点 + 低 chi 零点）: 占比 %.4f（%d 对）" % (reg[1] / tot, cnt[1]))
    print("  g~h （真正成对区域）             : 占比 %.4f（%d 对）" % (reg[2] / tot, cnt[2]))

    print("\n[表 4] D(log N) 不衰减（N = 10^k）：zeta x chi3, T=200")
    pk = store[("zeta x chi3", 200.0)][0]
    vals = []
    for kk in range(1, 61):
        L = kk * math.log(10.0)
        vals.append(D_of_L(pk, L))
    print("  k=1..10 : " + " ".join("%+.3f" % v for v in vals[:10]))
    print("  k=11..20: " + " ".join("%+.3f" % v for v in vals[10:20]))
    print("  k=21..30: " + " ".join("%+.3f" % v for v in vals[20:30]))
    print("  k=31..40: " + " ".join("%+.3f" % v for v in vals[30:40]))
    print("  k=41..50: " + " ".join("%+.3f" % v for v in vals[40:50]))
    print("  k=51..60: " + " ".join("%+.3f" % v for v in vals[50:60]))
    av = [abs(v) for v in vals]
    print("  |D| 的 min/mean/max = %.4f / %.4f / %.4f ；|D|<0.05 的比例 = %.3f"
          % (min(av), sum(av) / len(av), max(av), sum(1 for v in av if v < 0.05) / len(av)))

    print("\n[表 5] 相消率 RMS/S1 ~ T^{-1/2}（zeta x chi3，arith 权）")
    for T in (25.0, 50.0, 100.0, 200.0):
        pkT, s2T, msT = store[("zeta x chi3", T)]
        s1T, _ = stats(pkT)
        r2 = math.sqrt(msT)
        print("  T=%5.0f: S1=%9.3f  RMS=%7.4f  RMS/S1=%.5f   (RMS/S1)*sqrt(T)*log^3T=%.4f"
              % (T, s1T, r2, r2 / s1T, r2 / s1T * math.sqrt(T) * math.log(T) ** 3))

    print("\n[表 6] Laplace 分解恒等式数值检验（zeta x chi3，T=200，arith 权）")
    for L in (2.302585, 6.907755, 13.815511, 27.631021, 55.262042, 110.524084):
        direct = D_of_L(store[("zeta x chi3", 200.0)][0], L)
        lap = D_laplace(ZETA, CHI3, 200.0, L, K_arith)
        print("  L=%9.5f: 直接求和 = %+.10f, Laplace 分解 = %+.10f, 相对误差 = %.2e"
              % (L, direct, lap, abs(direct - lap) / max(1e-12, abs(direct))))


if __name__ == "__main__":
    main()
