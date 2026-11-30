#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 6C 实验 ①：ZAEH（零点可加能量假设）在【真实零点】上的首次实测
=====================================================================
对象：Wave 5C 缓存的 zeta（79 个零点，T<=200）与 34 个本原 Dirichlet L 函数
      （q = 3,4,5,7,8,11,13）各 110-165 个零点。

统计量（全部在【和坐标】 u = gamma + gamma' 上）：
  (S1s) 【光滑展开坐标】u = N_smooth(gamma)（L 函数的光滑零点计数函数），计数能量
        E_j = #{ (g,h): u_g + u_h 落在箱 j }，二次去趋势后的方差/均值比 V_det、
        差分型估计 V_diff —— 纯涨落结构比较，是与 GUE 基线最干净的可比量。
  (S1h) 【高度坐标】同一统计量，但直接用真实高度 gamma+gamma'（CLPF 频率坐标）。
  (S2)  细尺度近重合能量 R(delta) = #{ |s-s'| < delta } / (2 delta ∫mu^2)，
        即「和坐标可加能量」相对 Poisson 独立基线的比值（delta->0 探测精确重合 / LI）。
  (S3)  相干 l2 能量 C(delta) = sum_bins (sum_{pairs in bin} K)^2 / sum K^2，
        有限窗口 L ~ 2pi/delta 的 Bohr 均方 / 平方和（CLPF 地板直接相关量）。
  (S4)  尖峰检验：窗口内最大标准化残差 max_j (n_j - fit_j)/sqrt(fit_j)。

基线（与真实零点密度剖面一致）：
  GUE-CROSS：两份独立 Dumitriu-Edelman beta=2 三对角谱（对角 iid N(0,2)、次对角
             b_i^2 ~ Gamma(n-i,1)），半圆律展开；高度坐标下再经 L 函数的光滑计数函数
             N(T,chi) = (T/2pi) log(qT/2pi e) + (a-1)/2 映回高度；
  GUE-SAME ：同一份谱自配对；POIS：独立 Poisson 点集。
真实零点与基线使用同一窗口、同一箱宽、同一估计量。

注：共轭特征 chi, chibar 的零点集并不相同——L(s,chibar) 的零点高度是 L(s,chi) 零点
高度的【相反数】（L(s,chibar)=conj L(conj s, chi)），故正高度零点集互相独立。

纯标准库（Python 3.11）。
用法: python wave6c_zaeh_real.py <zeros_cache.txt> [n_samples] [out_path]
"""
import bisect
import math
import random
import sys
from fractions import Fraction

random.seed(20261130)


# ----------------------------------------------------------------------
# 0. 读缓存
# ----------------------------------------------------------------------
def load_cache(path):
    Z = {}
    D = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            name, idx, g, d = line.rstrip("\n").split("\t")
            Z.setdefault(name, []).append(float(g))
            try:
                D.setdefault(name, []).append(float(d))
            except ValueError:
                D.setdefault(name, []).append(1.0)
    for k in Z:
        Z[k].sort()
    return Z, D


def char_info(name):
    """返回 (q, a)：a=0 偶特征，a=1 奇特征。"""
    if name == "zeta":
        return 1, 0
    if name == "chi_-4":
        return 4, 1
    if name == "chi_8":
        return 8, 0
    if name == "chi_-8":
        return 8, 1
    if name.startswith("chi_"):
        body = name[4:]
        q, k = body.split("_k")
        return int(q), (int(k) % 2)      # chi_k(-1) = (-1)^k
    raise ValueError(name)


def N_smooth(T, q, a):
    if T <= 0:
        return 0.0
    return T / (2 * math.pi) * math.log(q * T / (2 * math.pi * math.e)) + (a - 1) / 2.0


def N_inv(u, q, a):
    lo, hi = 1e-6, 1.0
    while N_smooth(hi, q, a) < u:
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if N_smooth(mid, q, a) < u:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ----------------------------------------------------------------------
# 1. GUE / Poisson
# ----------------------------------------------------------------------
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


def gue_counts(n, trim=0.06):
    """n 个 GUE 特征值 -> 半圆律展开 -> 截尾 -> 线性重标到 [1, m]（均值间距 1）。"""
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
    seg = us[lo:hi]
    m = len(seg)
    a, b = seg[0], seg[-1]
    return [1.0 + (u - a) * (m - 1) / (b - a) for u in seg]


def pois_counts(n):
    return sorted(random.uniform(1.0, n) for _ in range(n))


def to_heights(counts, q, a, first_gamma):
    c0 = N_smooth(first_gamma, q, a) - 1.0
    return [N_inv(u + c0, q, a) for u in counts]


# ----------------------------------------------------------------------
# 2. 统计量
# ----------------------------------------------------------------------
def sums_of(A, B):
    return sorted(x + y for x in A for y in B)


def bin_counts(sums, U0, Lw, Delta):
    m = int(round(Lw / Delta))
    bins = [0] * m
    lo = bisect.bisect_left(sums, U0)
    hi = bisect.bisect_left(sums, U0 + Lw)
    for s in sums[lo:hi]:
        j = int((s - U0) / Delta)
        if 0 <= j < m:
            bins[j] += 1
    return bins


def polyfit_resid(bins, deg=2):
    m = len(bins)
    xs = [Fraction(j) for j in range(m)]
    ys = [Fraction(b) for b in bins]
    k = deg + 1
    A = [[sum(x ** (i + j) for x in xs) for j in range(k)] for i in range(k)]
    bvec = [sum(y * x ** i for x, y in zip(xs, ys)) for i in range(k)]
    for col in range(k):
        piv = None
        for r in range(col, k):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return ys, ys
        A[col], A[piv] = A[piv], A[col]
        bvec[col], bvec[piv] = bvec[piv], bvec[col]
        for r in range(k):
            if r != col and A[r][col] != 0:
                f = A[r][col] / A[col][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]
                bvec[r] = bvec[r] - f * bvec[col]
    coef = [bvec[i] / A[i][i] for i in range(k)]
    fit = [sum(c * x ** i for i, c in enumerate(coef)) for x in xs]
    return [y - f for y, f in zip(ys, fit)], fit


def stats(bins, deg=2):
    m = len(bins)
    mu = sum(bins) / float(m)
    if mu <= 0:
        return float("nan"), float("nan"), float("nan"), 0.0, float("nan")
    var_raw = sum((b - mu) ** 2 for b in bins) / float(m)
    res, fit = polyfit_resid(bins, deg)
    var_res = float(sum(r * r for r in res)) / m
    fit_mean = float(sum(fit)) / m
    vdiff = sum((bins[j + 1] - bins[j]) ** 2 for j in range(m - 1)) / (2.0 * (m - 1))
    zmax = max(float(r) / math.sqrt(f) for r, f in zip(res, fit) if f > 0)
    return var_raw / mu, var_res / (fit_mean if fit_mean > 0 else mu), vdiff / mu, mu, zmax


def near_coincidence(sums, deltas):
    """R(delta) = #{ 有序对 |s-s'| < delta } / (2 delta ∫mu^2)（Poisson 独立基线 = 1）。
    两指针只数 j>=i 的对，故有序对数 = 2*cnt - n（含 i=j 自对）。"""
    n = len(sums)
    lo, hi = sums[0], sums[-1]
    h = 4.0
    nb = int((hi - lo) / h) + 2
    hist = [0] * nb
    for s in sums:
        hist[int((s - lo) / h)] += 1
    sm = []
    for i in range(nb):
        acc = 0.0
        wsum = 0.0
        for d in range(-2, 3):
            j = i + d
            if 0 <= j < nb:
                w = 3 - abs(d)
                acc += w * hist[j]
                wsum += w
        sm.append(acc / wsum / h)
    dens2 = sum(v * v for v in sm) * h
    out = []
    for delta in deltas:
        cnt = 0
        j = 0
        for i in range(n):
            while j < n and sums[j] < sums[i] + delta:
                j += 1
            cnt += j - i
        out.append((2.0 * cnt - n) / (2.0 * delta * dens2))
    return out


def coherent_l2(A, B, deltas):
    """C(delta) = sum_bins (sum K in bin)^2 / sum K^2，K = 1/sqrt(g h (g+h))。"""
    pairs = sorted((x + y, 1.0 / math.sqrt(x * y * (x + y))) for x in A for y in B)
    tot = sum(w * w for _, w in pairs)
    out = []
    for delta in deltas:
        acc = 0.0
        cur = 0.0
        start = pairs[0][0]
        for s, w in pairs:
            if s - start >= delta:
                acc += cur * cur
                cur = 0.0
                start = s
            cur += w
        acc += cur * cur
        out.append(acc / tot)
    return out


def mean_sd(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((x - m) ** 2 for x in v) / max(1, len(v) - 1))
    return m, s


# ----------------------------------------------------------------------
# 3. 主流程
# ----------------------------------------------------------------------
PAIRS = [
    ("zeta", "chi_3_k1", "CROSS q1 x q3"),
    ("zeta", "chi_-4", "CROSS q1 x q4"),
    ("zeta", "chi_5_k2", "CROSS q1 x q5 (quad)"),
    ("zeta", "chi_11_k5", "CROSS q1 x q11 (quad)"),
    ("zeta", "zeta", "SAME zeta"),
    ("chi_3_k1", "chi_3_k1", "SAME chi3"),
    ("chi_3_k1", "chi_5_k1", "CROSS q3 x q5"),
    ("chi_3_k1", "chi_7_k1", "CROSS q3 x q7"),
    ("chi_3_k1", "chi_-4", "CROSS q3 x q4"),
    ("chi_5_k1", "chi_5_k2", "CROSS same q5 (conj pair)"),
    ("chi_5_k1", "chi_5_k3", "CROSS same q5 (conj pair)"),
    ("chi_7_k1", "chi_7_k2", "CROSS same q7"),
    ("chi_7_k1", "chi_7_k3", "CROSS same q7 (quad)"),
    ("chi_7_k1", "chi_7_k5", "CROSS same q7 (conj pair)"),
    ("chi_11_k1", "chi_11_k2", "CROSS same q11"),
    ("chi_11_k1", "chi_11_k3", "CROSS same q11"),
    ("chi_11_k1", "chi_11_k5", "CROSS same q11 (quad)"),
    ("chi_11_k1", "chi_11_k9", "CROSS same q11 (conj pair)"),
    ("chi_11_k1", "chi_13_k1", "CROSS q11 x q13"),
    ("chi_13_k1", "chi_13_k2", "CROSS same q13"),
    ("chi_13_k1", "chi_13_k6", "CROSS same q13 (quad)"),
    ("chi_13_k1", "chi_13_k11", "CROSS same q13 (conj pair)"),
    ("chi_11_k5", "chi_13_k6", "CROSS quad q11 x quad q13"),
    ("chi_-4", "chi_8", "CROSS q4 x q8 (quad)"),
]

SMOOTH_WINDOWS = [(50, 100), (100, 150), (150, 200), (200, 250)]
HEIGHT_WINDOWS = [(100.0, 150.0), (150.0, 200.0), (200.0, 250.0), (250.0, 300.0), (300.0, 350.0)]
DELTAS = [1.0, 0.5]
FINE = [1.0, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005]
COH = [1.0, 0.5, 0.2, 0.1]


def s1_count_coord(ua, ub, windows, ns, out, tag, intwin=True):
    """光滑展开（计数）坐标下的 S1：真实 vs GUE-CROSS / GUE-SAME / POIS。"""
    na, nb = len(ua), len(ub)
    ss = sums_of(ua, ub)
    out.append("  [%s] 光滑展开坐标计数能量（真实 | GUE-CROSS 均值±sd, z | GUE-SAME | POIS）" % tag)
    out.append("     窗口         Delta    mu    V_raw   V_det  V_diff   zmax |  GUE-C V_det    z     GUE-S V_det   POIS V_det   GUE-C zmax")
    summ = {"real": [], "cross": [], "same": [], "pois": []}
    for (U0, U1) in windows:
        if U1 > ss[-1] + 1:
            continue
        for Delta in DELTAS:
            bins = bin_counts(ss, U0, U1 - U0, Delta)
            vr, vd, vdf, mu, zmax = stats(bins)
            if mu < 3:
                continue
            acc = {"CROSS": [], "SAME": [], "POIS": [], "ZC": []}
            for _ in range(ns):
                ga = gue_counts(na + 8)[:na]
                gb = gue_counts(nb + 8)[:nb]
                ga = [1.0 + (u - ga[0]) * (na - 1) / (ga[-1] - ga[0]) for u in ga]
                gb = [1.0 + (u - gb[0]) * (nb - 1) / (gb[-1] - gb[0]) for u in gb]
                ha = pois_counts(na)
                hb = pois_counts(nb)
                for key, (X, Y) in (("CROSS", (ga, gb)), ("SAME", (ga, ga)), ("POIS", (ha, hb))):
                    b2 = bin_counts(sums_of(X, Y), U0, U1 - U0, Delta)
                    _, vd2, _, _, zm2 = stats(b2)
                    acc[key].append(vd2)
                    if key == "CROSS":
                        acc["ZC"].append(zm2)
            mc, sc = mean_sd(acc["CROSS"])
            msm, ssm = mean_sd(acc["SAME"])
            mp, sp = mean_sd(acc["POIS"])
            mz, sz = mean_sd(acc["ZC"])
            z = (vd - mc) / sc if sc > 0 else float("nan")
            summ["real"].append(vd)
            summ["cross"].append(mc)
            summ["same"].append(msm)
            summ["pois"].append(mp)
            out.append("     [%3.0f,%3.0f)   %4.2f  %6.1f  %6.3f  %6.3f  %6.3f  %+5.2f |  %6.3f±%.3f %+6.2f  %6.3f±%.3f  %6.3f±%.3f   %5.2f±%.2f"
                       % (U0, U1, Delta, mu, vr, vd, vdf, zmax, mc, sc, z, msm, ssm, mp, sp, mz, sz))
    if summ["real"]:
        mr = sum(summ["real"]) / len(summ["real"])
        mcr = sum(summ["cross"]) / len(summ["cross"])
        out.append("     [汇总 %s] V_det 均值：真实 %.3f | GUE-CROSS %.3f | GUE-SAME %.3f | POIS %.3f；真实/GUE-C = %.2f"
                   % (tag, mr, mcr, sum(summ["same"]) / len(summ["same"]), sum(summ["pois"]) / len(summ["pois"]),
                      mr / mcr if mcr else float("nan")))
    return summ


def s1_height_coord(za, zb, qa, pa, qb, pb, windows, ns, out, tag):
    """高度（CLPF 频率）坐标下的 S1。"""
    na, nb = len(za), len(zb)
    sh = sums_of(za, zb)
    out.append("  [%s] 高度坐标计数能量（真实 | GUE-CROSS, z | GUE-SAME | POIS）" % tag)
    out.append("     窗口            Delta    mu    V_raw   V_det  V_diff   zmax |  GUE-C V_det    z     GUE-S V_det   POIS V_det")
    summ = {"real": [], "cross": [], "same": [], "pois": []}
    for (U0, U1) in windows:
        for Delta in DELTAS:
            bins = bin_counts(sh, U0, U1 - U0, Delta)
            vr, vd, vdf, mu, zmax = stats(bins)
            if mu < 3:
                continue
            acc = {"CROSS": [], "SAME": [], "POIS": []}
            for _ in range(ns):
                ga = to_heights(gue_counts(na + 8), qa, pa, za[0])
                gb = to_heights(gue_counts(nb + 8), qb, pb, zb[0])
                ha = to_heights(pois_counts(na), qa, pa, za[0])
                hb = to_heights(pois_counts(nb), qb, pb, zb[0])
                for key, (X, Y) in (("CROSS", (ga, gb)), ("SAME", (ga, ga)), ("POIS", (ha, hb))):
                    b2 = bin_counts(sums_of(X, Y), U0, U1 - U0, Delta)
                    _, vd2, _, _, _ = stats(b2)
                    acc[key].append(vd2)
            mc, sc = mean_sd(acc["CROSS"])
            msm, ssm = mean_sd(acc["SAME"])
            mp, sp = mean_sd(acc["POIS"])
            z = (vd - mc) / sc if sc > 0 else float("nan")
            summ["real"].append(vd)
            summ["cross"].append(mc)
            summ["same"].append(msm)
            summ["pois"].append(mp)
            out.append("     [%3.0f,%3.0f)   %4.2f  %6.1f  %6.3f  %6.3f  %6.3f  %+5.2f |  %6.3f±%.3f %+6.2f  %6.3f±%.3f  %6.3f±%.3f"
                       % (U0, U1, Delta, mu, vr, vd, vdf, zmax, mc, sc, z, msm, ssm, mp, sp))
    if summ["real"]:
        mr = sum(summ["real"]) / len(summ["real"])
        mcr = sum(summ["cross"]) / len(summ["cross"])
        out.append("     [汇总 %s] V_det 均值：真实 %.3f | GUE-CROSS %.3f | GUE-SAME %.3f | POIS %.3f；真实/GUE-C = %.2f"
                   % (tag, mr, mcr, sum(summ["same"]) / len(summ["same"]), sum(summ["pois"]) / len(summ["pois"]),
                      mr / mcr if mcr else float("nan")))
    return summ


def run_pair(A, B, Z, ns, label, out):
    qa, pa = char_info(A)
    qb, pb = char_info(B)
    za, zb = Z[A], Z[B]
    na, nb = len(za), len(zb)
    sh = sums_of(za, zb)
    out.append("\n=== %s x %s  [%s]  n=%d x %d；和坐标范围 [%.2f, %.2f] ==="
               % (A, B, label, na, nb, sh[0], sh[-1]))

    # ---- S1s: 光滑展开坐标 u = N_smooth(gamma)
    ua = [N_smooth(g, qa, pa) - N_smooth(za[0], qa, pa) + 1.0 for g in za]
    ub = [N_smooth(g, qb, pb) - N_smooth(zb[0], qb, pb) + 1.0 for g in zb]
    s1_count_coord(ua, ub, SMOOTH_WINDOWS, ns, out, "S1s")
    # ---- S1h: 高度坐标
    s1_height_coord(za, zb, qa, pa, qb, pb, HEIGHT_WINDOWS, max(6, ns // 2), out, "S1h")
    # ---- S1 bulk: 只用 gamma >= 100 的零点（检验异常是否由低阶零点驱动）
    za2 = [g for g in za if g >= 100.0]
    zb2 = [g for g in zb if g >= 100.0]
    if len(za2) >= 30 and len(zb2) >= 30:
        ua2 = [N_smooth(g, qa, pa) - N_smooth(za2[0], qa, pa) + 1.0 for g in za2]
        ub2 = [N_smooth(g, qb, pb) - N_smooth(zb2[0], qb, pb) + 1.0 for g in zb2]
        s1_count_coord(ua2, ub2, [(50, 100), (100, 150)], ns, out, "S1s-bulk(g>=100)")
        s1_height_coord(za2, zb2, qa, pa, qb, pb, [(300.0, 350.0), (350.0, 400.0)],
                        max(6, ns // 2), out, "S1h-bulk(g>=100)")

    # ---- S2: 细尺度近重合（高度坐标）
    out.append("  [S2] 细尺度近重合能量 R(delta)（真实 | GUE-CROSS | GUE-SAME | POIS；1 = Poisson 独立）")
    r_real = near_coincidence(sh, FINE)
    accC = [[] for _ in FINE]
    accS = [[] for _ in FINE]
    accP = [[] for _ in FINE]
    for _ in range(max(6, ns // 3)):
        ga = to_heights(gue_counts(na + 8), qa, pa, za[0])
        gb = to_heights(gue_counts(nb + 8), qb, pb, zb[0])
        rc = near_coincidence(sums_of(ga, gb), FINE)
        rs = near_coincidence(sums_of(ga, ga), FINE)
        ha = to_heights(pois_counts(na), qa, pa, za[0])
        hb = to_heights(pois_counts(nb), qb, pb, zb[0])
        rp = near_coincidence(sums_of(ha, hb), FINE)
        for i in range(len(FINE)):
            accC[i].append(rc[i])
            accS[i].append(rs[i])
            accP[i].append(rp[i])
    for i, d in enumerate(FINE):
        mc, sc = mean_sd(accC[i])
        ms_, _ = mean_sd(accS[i])
        mp, _ = mean_sd(accP[i])
        out.append("     delta=%6.3f: 真实 %7.4f | GUE-C %7.4f±%.4f | GUE-S %7.4f | POIS %7.4f | 真实/GUE-C = %.3f"
                   % (d, r_real[i], mc, sc, ms_, mp, r_real[i] / mc if mc else float("nan")))

    # ---- S2b: 最小间距（LI 探针）
    gaps = [sh[i + 1] - sh[i] for i in range(len(sh) - 1)]
    gmin = min(gaps)
    imin = gaps.index(gmin)
    out.append("  [S2b] 和坐标最小相邻间距 = %.3e（s≈%.6f）；间距 < 1e-6 的个数 = %d；< 1e-3 的个数 = %d"
               % (gmin, sh[imin], sum(1 for g in gaps if g < 1e-6), sum(1 for g in gaps if g < 1e-3)))

    # ---- S3: 相干 l2
    c_real = coherent_l2(za, zb, COH)
    acc = [[] for _ in COH]
    accS3 = [[] for _ in COH]
    for _ in range(max(6, ns // 3)):
        ga = to_heights(gue_counts(na + 8), qa, pa, za[0])
        gb = to_heights(gue_counts(nb + 8), qb, pb, zb[0])
        cc = coherent_l2(ga, gb, COH)
        cs = coherent_l2(ga, ga, COH)
        for i in range(len(COH)):
            acc[i].append(cc[i])
            accS3[i].append(cs[i])
    out.append("  [S3] 相干 l2 能量 C(delta)=sum_bins(sum K)^2/sum K^2（真实 / GUE-CROSS / GUE-SAME）")
    for i, d in enumerate(COH):
        mc, sc = mean_sd(acc[i])
        ms_, _ = mean_sd(accS3[i])
        out.append("     delta=%4.2f: 真实 %8.4f | GUE-C %8.4f±%.4f | GUE-S %8.4f | 真实/GUE-C = %.3f"
                   % (d, c_real[i], mc, sc, ms_, c_real[i] / mc if mc else float("nan")))


def main():
    cache = sys.argv[1]
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    out_path = sys.argv[3] if len(sys.argv) > 3 else "wave6c_zaeh_real.out"
    Z, D = load_cache(cache)
    out = []
    out.append("== Wave 6C 实验 ①：ZAEH 真实零点实测（基线与真实零点密度剖面一致） ==")
    out.append("零点缓存: %s ；GUE 样本数 ns=%d（S1s/bulk 每格）/ %d（S1h）/ %d（S2,S3）"
               % (cache, ns, max(6, ns // 2), max(6, ns // 3)))
    out.append("V_det = 二次去趋势方差/均值；V_diff = 差分型方差估计/均值；zmax = 最大标准化残差；"
               "z = (真实 - GUE均值)/GUE sd")
    out.append("\n[表 0] 零点集恒等性/共轭性检查（chi_5_k1 与 k3 共轭：零点高度应互为相反数而非相等）")
    for a, b in (("chi_5_k1", "chi_5_k3"), ("chi_7_k1", "chi_7_k5"), ("chi_11_k1", "chi_11_k9")):
        za, zb = Z[a], Z[b]
        m = min(len(za), len(zb))
        out.append("  %s vs %s: n=%d/%d, max|Δγ| = %.3f（>0：正高度零点集不同，符合共轭反射）"
                   % (a, b, len(za), len(zb), max(abs(x - y) for x, y in zip(za[:m], zb[:m]))))
    for (A, B, label) in PAIRS:
        run_pair(A, B, Z, ns, label, out)
        print("\n".join(out[-3:]), flush=True)
    text = "\n".join(out)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print("\n[done] 写入 %s" % out_path)


if __name__ == "__main__":
    main()
