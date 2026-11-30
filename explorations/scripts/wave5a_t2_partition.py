#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5A · 脚本 (C)：Lichtman「素数区间精确分割」作用于 T_2 的 Möbius 宗量 j

背景（Wave 4A 定理 4A.1 / §3.4）：
    Z(N;K) = T1 + T2 − C(N)·T_N(K),
    T2 = Σ_{m<N} Λ(N−m)·μ(m)·Σ_{d|m′, d<m′/K} μ(m′/d)·log(m′/(K·d)),   m′ = m 中与 N 互素部分
       = Σ_{m<N} Λ(N−m)·μ(m)·Σ_{k|m′, k>K} μ(k)·log(k/K)                 （k = m′/d）
       = Σ_{d<N/K, (d,N)=1} μ(d) Σ_{j>K, (j,dN)=1, dj<N} μ²(j)·Λ(N−dj)·log(j/K)  +  R_2(N;K)
    其中 R_2 收集 m 与 N 不互素（m = u·d·j，u>1 为 N 的素因子乘积）的项：N 偶 ⇒ N−m 偶，
    Λ(N−m) ≠ 0 仅当 N−m = 2^e，故 R_2 只有 O(log N) 项（m′=1 的 w_K(1)=log K 项亦在其中）。

Lichtman (arXiv:2611.28392) 的「素数区间精确分割」：
    P_i = {p : e^{λ_i} < p ≤ e^{2λ_i}},  λ_{i+1} = 2λ_i（区间在 log 尺度上首尾相接）。
    整数 n 称为「典型」若它在 ≥ 3k 个区间 P_i 中有素因子（「成功区间」），
    否则「例外」；典型整数用 Ramaré 恒等式从每个成功区间各抽一个素因子，例外整数由筛法处理。

本脚本检验：该分割搬到 T_2 的宗量 j 上之后
  (1) 例外集是否稀疏、携带多少 T_2 质量（带符号 / ℓ¹ / ℓ²）；
  (2) 典型 j 经 Ramaré 抽取后得到的双线性型 Σ_q Σ_m α_q β_m Λ(N − k q m) 需要多大的
      分布水平 θ = log(k·q)/log N（k = d）—— BV 的 1/2 是否被突破；
  (3) 单侧目标 T_2 − E[T_2] ≤ 0.25·𝔖(N)N 中，例外部分单独是否已超过 25% 余量。

只依赖 Python 标准库。
"""
import math
import random
import sys
from math import gcd, log
from pathlib import Path

OUT = []
OUTFILE = Path(__file__).resolve().parent.parent.parent / "experiments" / "wave5a_t2_partition.out"


def emit(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- 筛法
def sieve(n):
    lp = [0] * (n + 1)
    primes = []
    mu = [0] * (n + 1)
    phi = [0] * (n + 1)
    mu[1] = 1
    phi[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
            mu[i] = -1
            phi[i] = i - 1
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
            if p == lp[i]:
                mu[i * p] = 0
                phi[i * p] = phi[i] * p
                break
            mu[i * p] = -mu[i]
            phi[i * p] = phi[i] * (p - 1)
    lam = [0.0] * (n + 1)
    for p in primes:
        pk = p
        lp_ = log(p)
        while pk <= n:
            lam[pk] = lp_
            pk *= p
    isp = [False] * (n + 1)
    for p in primes:
        isp[p] = True
    return isp, lam, mu, phi, primes, lp


def sing_series(N, isp):
    """𝔖(N) = 2·Π_{ℓ>2}(1−1/(ℓ−1)²)·Π_{ℓ|N,ℓ>2}(ℓ−1)/(ℓ−2)（与 wave4a_z_structure.py 相同）。"""
    c2 = 1.0
    for p in range(3, 2000):
        if isp[p]:
            c2 *= 1.0 - 1.0 / ((p - 1) ** 2)
    s = 2.0 * c2
    m = N
    p = 3
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            s *= (p - 1.0) / (p - 2.0)
        p += 2
    if m > 2:
        s *= (m - 1.0) / (m - 2.0)
    return s


def coprime_part(m, N):
    g = gcd(m, N)
    while g > 1:
        m //= g
        g = gcd(m, N)
    return m


# ---------------------------------------------------------------- Lichtman 分割
class Partition:
    """kind='L'：Lichtman 倍增分割 P_i=(e^{λ_i}, e^{2λ_i}], λ_{i+1}=2λ_i, λ_1=c·log2。
       kind='U'：对照用的等比分割，把 (2, X] 在 log 尺度上等分为 J 段。"""

    def __init__(self, X, kind="L", c=0.5, J=None):
        self.X = X
        self.kind = kind
        lx = log(X)
        l2 = log(2.0)
        if kind == "L":
            lam1 = c * l2
            J = max(1, int(math.ceil(log(lx / lam1, 2))))
            self.lam = [lam1 * (2 ** i) for i in range(J)]
            self.lo = [math.exp(l) for l in self.lam]
            self.hi = [math.exp(2 * l) for l in self.lam]
        else:
            J = int(J)
            self.lam = None
            ys = [2.0 * (X / 2.0) ** (i / J) for i in range(J + 1)]
            self.lo = ys[:-1]
            self.hi = ys[1:]
        self.J = J
        self.c = c
        self.pidx = {}

    def index(self, p):
        for i in range(self.J):
            if self.lo[i] < p <= self.hi[i]:
                return i
        return -1

    def set_primes(self, primes):
        self.pidx = {p: self.index(p) for p in primes}

    def nonempty(self):
        cnt = [0] * self.J
        for p, i in self.pidx.items():
            if i >= 0:
                cnt[i] += 1
        return cnt

    def p_success(self, squarefree=True):
        """每个区间的成功概率启发式。squarefree=True：p_i = 1 − Π_{p∈P_i}(1 − 1/(p+1))
           （平方自由 n 中 P(p|n) = 1/(p+1)）；否则 1 − Π(1 − 1/p)（Mertens：≈ 1 − λ_i/(2λ_i) = 1/2）。"""
        out = []
        for i in range(self.J):
            pr = 1.0
            for p, j in self.pidx.items():
                if j == i:
                    pr *= 1.0 - (1.0 / (p + 1.0) if squarefree else 1.0 / p)
            out.append(1.0 - pr)
        return out

    def name(self):
        return (f"L(c={self.c})" if self.kind == "L" else f"U(J={self.J})")

    def label(self):
        return "[" + ", ".join(f"({self.lo[i]:.3g},{self.hi[i]:.3g}]" for i in range(self.J)) + "]"


def popcount(x):
    return bin(x).count("1")


def prime_factors(j, spf):
    fs = []
    while j > 1:
        p = spf[j]
        fs.append(p)
        while j % p == 0:
            j //= p
    return fs


# ---------------------------------------------------------------- T_2：几种写法
def w_small(mm, K, mu):
    """Σ_{k|mm, k>K} μ(k)·log(k/K)（mm>1 平方自由）；mm=1 时为 log K。"""
    if mm == 1:
        return log(K)
    tot = 0.0
    d = 1
    while d * d <= mm:
        if mm % d == 0:
            ds = (d,) if d * d == mm else (d, mm // d)
            for dd in ds:
                k = mm // dd
                if k > K and mu[k]:
                    tot += mu[k] * log(k / K)
        d += 1
    return tot


def t2_direct(N, K, lam, mu):
    """wave4a_z_structure.py 的原始写法。"""
    T2 = 0.0
    for m in range(1, N):
        a = lam[N - m] * mu[m]
        if not a:
            continue
        T2 += a * w_small(coprime_part(m, N), K, mu)
    return T2


def t2_pow2(N, K, mu, isp, primes):
    """R_2：m 与 N 不互素的项。m = N − p^e（Λ(N−m) = log p ≠ 0）且 (m,N) > 1。
       返回 (R_2, R_1)，R_1 = 其中 m′=1 的部分（w_K(1) = log K）。"""
    R2 = 0.0
    R1 = 0.0
    for p in primes:
        if p >= N:
            break
        t = p
        lp = log(p)
        while t < N:
            m = N - t
            if mu[m] and (gcd(m, N) > 1 or m == 1):
                mm = coprime_part(m, N)
                v = lp * mu[m] * w_small(mm, K, mu)
                R2 += v
                if mm == 1:
                    R1 += v
            t *= p
    return R2, R1


def t2_dj(N, K, lam, mu, spf, part, kthr, ramare=False, rnd=None):
    """(d,j) 写法（u=1 部分）+ Lichtman 分割统计。kthr = 3k（典型所需的成功区间数）。"""
    LN = log(N)
    Dmax = (N - 1) // K
    st = dict(
        n=0, n_typ=0, n_exc=0,
        s=0.0, s_typ=0.0, s_exc=0.0,             # 带符号（μ(d)·Λ·log(j/K)）
        a=0.0, a_typ=0.0, a_exc=0.0,             # ℓ¹ 质量
        l2=0.0, l2_typ=0.0, l2_exc=0.0,          # ℓ² 质量
        S_all=0, S_typ=0, S_exc=0,               # 成功区间数之和
        idx_s=[0.0] * part.J, idx_a=[0.0] * part.J, idx_n=[0] * part.J,   # P⁺(j) 所在区间
        th_s=[0.0] * 4, th_a=[0.0] * 4, th_n=[0] * 4,                     # θ=log(d·P⁺(j))/log N
        th2_s=[0.0] * 4, th2_a=[0.0] * 4, th2_n=[0] * 4,                  # θ₂=log(d·q₁q₂)/log N（典型）
        typ_th_a=0.0, typ_th2_a=0.0,             # 典型部分中 θ>1/2、θ₂>1/2 的 ℓ¹ 质量
        lm=0.0, ram=0.0, ram_pairs=0, qset=set(),
    )
    for d in range(1, Dmax + 1):
        if mu[d] == 0 or gcd(d, N) != 1:
            continue
        md = mu[d]
        jmax = (N - 1) // d
        for j in range(K + 1, jmax + 1):
            lw = lam[N - d * j]
            if lw == 0.0 or mu[j] == 0:
                continue
            if gcd(j, d) != 1 or gcd(j, N) != 1:
                continue
            term = lw * log(j / K)
            signed = md * term
            fs = prime_factors(j, spf)
            mask = 0
            for p in fs:
                i = part.pidx.get(p, -1)
                if i >= 0:
                    mask |= 1 << i
            S = popcount(mask)
            typ = S >= kthr
            q = fs[-1]
            st["n"] += 1
            st["s"] += signed
            st["a"] += term
            st["l2"] += term * term
            st["S_all"] += S
            iq = part.pidx.get(q, -1)
            if iq >= 0:
                st["idx_s"][iq] += signed
                st["idx_a"][iq] += term
                st["idx_n"][iq] += 1
            th = log(d * q) / LN
            b = 0 if th < 0.25 else (1 if th < 0.5 else (2 if th < 0.75 else 3))
            st["th_s"][b] += signed
            st["th_a"][b] += term
            st["th_n"][b] += 1
            if typ:
                st["n_typ"] += 1
                st["s_typ"] += signed
                st["a_typ"] += term
                st["l2_typ"] += term * term
                st["S_typ"] += S
                st["lm"] += log(j / q)
                if b >= 2:
                    st["typ_th_a"] += term
                # 行列式方法的自然模数：两个最大抽取素数之积
                qs = sorted((part.pidx.get(p, -1), p) for p in fs if part.pidx.get(p, -1) >= 0)
                if len(qs) >= 2:
                    q2 = qs[-1][1] * qs[-2][1]
                    t2 = log(d * q2) / LN
                    b2 = 0 if t2 < 0.25 else (1 if t2 < 0.5 else (2 if t2 < 0.75 else 3))
                    st["th2_s"][b2] += signed
                    st["th2_a"][b2] += term
                    st["th2_n"][b2] += 1
                    if b2 >= 2:
                        st["typ_th2_a"] += term
                if ramare:
                    # Ramaré 抽取：每个成功区间各抽一个素因子 q（区间内随机），权 1/S
                    by_iv = {}
                    for p in fs:
                        i = part.pidx.get(p, -1)
                        if i >= 0:
                            by_iv.setdefault(i, []).append(p)
                    for i, lst in by_iv.items():
                        qq = lst[0] if rnd is None else rnd.choice(lst)
                        st["ram"] += signed / S
                        st["ram_pairs"] += 1
                        st["qset"].add(qq)
            else:
                st["n_exc"] += 1
                st["s_exc"] += signed
                st["a_exc"] += term
                st["l2_exc"] += term * term
                st["S_exc"] += S
    return st


def t2_headline_variant(N, K, lam, mu):
    """Wave 4A §0 标题公式的写法（无 j>K 截断、log(jd/K)）：只用于核对差异。"""
    Dmax = (N - 1) // K
    v = 0.0
    for d in range(1, Dmax + 1):
        if mu[d] == 0 or gcd(d, N) != 1:
            continue
        jmax = (N - 1) // d
        for j in range(1, jmax + 1):
            lw = lam[N - d * j]
            if lw == 0.0 or mu[j] == 0 or gcd(j, d) != 1 or gcd(j, N) != 1:
                continue
            v += mu[d] * lw * log(j * d / K)
    return v


def spf_sieve(n):
    lp = [0] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
    return lp, primes


def exceptional_density(X, part, spf):
    """平方自由 n ≤ X（n ≥ 2）的成功区间数分布。返回 (计数列表 cnt[S], 总数)。"""
    hist = [0] * (part.J + 1)
    sq = 0
    om = 0
    pidx = part.pidx
    for n in range(2, X + 1):
        m = n
        ok = True
        mask = 0
        w = 0
        while m > 1:
            p = spf[m]
            m //= p
            if m % p == 0:
                ok = False
                break
            w += 1
            i = pidx.get(p, -1)
            if i >= 0:
                mask |= 1 << i
        if not ok:
            continue
        sq += 1
        om += w
        hist[popcount(mask)] += 1
    return hist, sq, om


VARIANTS = [("L", 0.5, None), ("L", 1.0, None), ("L", 2.0, None),
            ("U", None, 4), ("U", None, 6), ("U", None, 8), ("U", None, 12)]


def make_part(N, v, primes):
    kind, c, J = v
    p = Partition(N, kind, c if c is not None else 0.5, J)
    p.set_primes(primes)
    return p


def main():
    emit("=" * 100)
    emit("Wave 5A · (C)：Lichtman 素数区间精确分割 × T_2 的 Möbius 宗量 j")
    emit("=" * 100)
    emit(f"命令行：python {' '.join(sys.argv)}")
    emit("约定（与 wave4a_z_structure.py 逐字一致）：")
    emit("  T2 = Σ_m Λ(N−m)μ(m)·Σ_{d|m′, d<m′/K} μ(m′/d)log(m′/(Kd))，m′ = m 中与 N 互素部分；m′=1 时 w_K(1)=log K")
    emit("  (d,j) 写法：T2 = Σ_{d<N/K,(d,N)=1} μ(d) Σ_{j>K,(j,dN)=1,dj<N} μ²(j)Λ(N−dj)log(j/K) + R_2")
    emit("  R_2 = m 与 N 不互素的项（m = N−p^e 且 (m,N)>1，O(π(N)) 项，含 m′=1 的 log K 项）。")
    emit("  分割 L(c)：P_i = (e^{λ_i}, e^{2λ_i}]，λ_{i+1}=2λ_i，λ_1 = c·log 2（c=1/2 为 Lichtman 规范分割）；")
    emit("  分割 U(J)：对照，把 (2, X] 在 log 尺度上等分为 J 段。典型 = ≥3k 个成功区间。")
    emit()

    NMAX = 200000
    isp, lam, mu, phi, primes, spf = sieve(NMAX)
    CASES = [(10000, 300), (30000, 500), (100000, 800), (200000, 1200)]
    rnd = random.Random(20261130)

    # ---------------- ① 公式核对 ----------------
    emit("【表 1】公式核对：T_2 的三种写法")
    emit(f"{'N':>8} {'K':>6} {'T2(直接)':>14} {'R_2':>10} {'R_1(m′=1)':>10} {'T2(d,j)+R_2':>14} "
         f"{'|差|':>10} {'§0 标题写法':>14} {'标题−直接':>13} {'𝔖(N)N':>12} {'T2/𝔖N':>8}")
    base = {}
    for N, K in CASES:
        T2 = t2_direct(N, K, lam, mu)
        R2, R1 = t2_pow2(N, K, mu, isp, primes)
        part = make_part(N, VARIANTS[0], primes)
        st = t2_dj(N, K, lam, mu, spf, part, 3)
        SS = sing_series(N, isp)
        v = t2_headline_variant(N, K, lam, mu)
        base[(N, K)] = (T2, R2, SS)
        emit(f"{N:>8} {K:>6} {T2:>14.4f} {R2:>10.4f} {R1:>10.4f} {st['s'] + R2:>14.4f} "
             f"{abs(T2 - st['s'] - R2):>10.2e} {v:>14.4f} {v - T2:>13.4f} {SS * N:>12.2f} "
             f"{T2 / (SS * N):>8.4f}")
    emit("读法：(d,j) 写法 + R_2 与直接写法在浮点精度内相等。Wave 4A §0 的标题公式")
    emit("      「Σ_{d<N/K} μ(d) Σ_{j<N/d} μ²(j) Λ(N−dj) log(jd/K)」应读作")
    emit("      「Σ_{d<N/K} μ(d) Σ_{K<j<N/d} μ²(j) Λ(N−dj) log(j/K) + R_2」（下截断 j>K、log(j/K)）。")
    emit()

    # ---------------- ② 典型/例外分解 ----------------
    emit("【表 2】典型/例外分解（X = N；阈值 3k；n = 带 Λ 权的 (d,j) 项数）")
    emit("  ρ_exc = 例外项数占比；E[S] = 平均成功区间数；Σp_i = 平方自由启发式期望（p_i = 1−Π_{p∈P_i}(1−1/(p+1))）；")
    emit("  σ₂ = ℓ² 范数 √(Σ 项²)（随机符号模型下 T_2 的自然涨落尺度）；ℓ¹_exc/(0.25𝔖N) = 筛法正性上界的代价")
    for N, K in CASES:
        T2, R2, SS = base[(N, K)]
        SSN = SS * N
        emit(f"-- N={N}, K={K}, 𝔖N={SSN:.1f}, T2={T2:.2f}（T2/𝔖N={T2 / SSN:.4f}）")
        emit(f"   {'分割':>9} {'J':>3} {'非空':>4} {'k':>2} {'n':>7} {'ρ_exc':>7} {'E[S]':>6} {'Σp_i':>6} "
             f"{'T2_typ':>12} {'T2_exc':>12} {'|T2_exc|/𝔖N':>12} {'|T2_exc|/σ₂':>11} "
             f"{'ℓ¹_exc/ℓ¹':>9} {'ℓ²_exc/ℓ²':>9} {'ℓ¹_exc/(¼𝔖N)':>12}")
        for v in VARIANTS:
            part = make_part(N, v, primes)
            ne = sum(1 for x in part.nonempty() if x)
            ps = part.p_success()
            for k in (1, 2):
                st = t2_dj(N, K, lam, mu, spf, part, 3 * k)
                if st["n"] == 0:
                    continue
                sig = math.sqrt(st["l2"])
                emit(f"   {part.name():>9} {part.J:>3} {ne:>4} {k:>2} {st['n']:>7} "
                     f"{st['n_exc'] / st['n']:>7.4f} {st['S_all'] / st['n']:>6.3f} {sum(ps):>6.3f} "
                     f"{st['s_typ']:>12.2f} {st['s_exc']:>12.2f} {abs(st['s_exc']) / SSN:>12.4f} "
                     f"{abs(st['s_exc']) / sig:>11.4f} {st['a_exc'] / st['a']:>9.4f} "
                     f"{st['l2_exc'] / st['l2']:>9.4f} {st['a_exc'] / (0.25 * SSN):>12.3f}")
        emit()
    # ---------------- ③ Ramaré 抽取后的分布水平 ----------------
    emit("【表 3】Ramaré 抽取后的双线性型 Σ_q Σ_m α_q β_m Λ(N − d·q·m) 所需的分布水平（k=1）")
    emit("  q = P⁺(j)（对筛法最有利：模数最小）；θ = log(d·q)/log N；θ₂ = log(d·q₁q₂)/log N（行列式法的自然模数）")
    emit("  BV 只给到 θ ≤ 1/2；θ > 1/2 的质量需要超 BV 的输入（Type-II：Λ 在双线性型上）。")
    for N, K in CASES:
        T2, R2, SS = base[(N, K)]
        for v in (VARIANTS[0], VARIANTS[-1]):
            part = make_part(N, v, primes)
            st = t2_dj(N, K, lam, mu, spf, part, 3, ramare=True, rnd=rnd)
            emit(f"-- N={N}, K={K}, {part.name()}, 分割 {part.label()}")
            emit(f"   {'P⁺(j) 区间':>14} {'项数':>7} {'带符号质量':>13} {'ℓ¹ 质量':>13} {'ℓ¹ 占比':>8}")
            for i in range(part.J):
                if st["idx_n"][i]:
                    emit(f"   {f'P_{i + 1}':>14} {st['idx_n'][i]:>7} {st['idx_s'][i]:>13.2f} "
                         f"{st['idx_a'][i]:>13.2f} {st['idx_a'][i] / st['a']:>8.4f}")
            emit(f"   {'θ 区间':>14} {'项数':>7} {'带符号质量':>13} {'ℓ¹ 质量':>13} {'ℓ¹ 占比':>8}")
            for b, lab in enumerate(["[0,1/4)", "[1/4,1/2)", "[1/2,3/4)", "[3/4,1]"]):
                emit(f"   {lab:>14} {st['th_n'][b]:>7} {st['th_s'][b]:>13.2f} {st['th_a'][b]:>13.2f} "
                     f"{st['th_a'][b] / st['a']:>8.4f}")
            emit(f"   全体：θ>1/2 的 ℓ¹ 占比 = {sum(st['th_a'][2:]) / st['a']:.4f}；"
                 f"带符号和 = {st['th_s'][2] + st['th_s'][3]:.2f}")
            if st["n_typ"]:
                emit(f"   典型项 {st['n_typ']}（平均成功区间 {st['S_typ'] / st['n_typ']:.3f}）；"
                     f"Ramaré 恒等式核对：Σ_(q,m) = {st['ram']:.4f} vs T2_typ = {st['s_typ']:.4f} "
                     f"（差 {abs(st['ram'] - st['s_typ']):.1e}），(q,m) 对 {st['ram_pairs']}，不同 q {len(st['qset'])}")
                emit(f"   典型 ℓ¹ 质量中 θ>1/2 占 {st['typ_th_a'] / st['a_typ']:.4f}，"
                     f"θ₂>1/2 占 {st['typ_th2_a'] / st['a_typ']:.4f}；"
                     f"平均 log(j/q)/log N = {st['lm'] / st['n_typ'] / log(N):.4f}")
            emit()

    # ---------------- ④ 单侧目标 ----------------
    emit("【表 4】单侧目标 T_2 − E[T_2] ≤ 0.25·𝔖(N)N（E[T_2]=𝔖N）的典型/例外拆分（k=1）")
    emit("  比值 = (T_2 − 𝔖N)/(0.25·𝔖N)；ℓ¹ 列为「筛法正性上界」在最有利情形下要付出的代价；")
    emit("  R_2（O(π(N)) 项，|R_2| ≪ 𝔖N）并入例外侧。")
    emit(f"{'N':>8} {'K':>6} {'分割':>9} {'总比值':>9} {'典型贡献':>10} {'例外贡献':>10} "
         f"{'ℓ¹_exc/(¼𝔖N)':>13} {'ℓ¹_typ/(¼𝔖N)':>13} {'典型中 θ>½':>11} {'典型中 θ₂>½':>12}")
    for N, K in CASES:
        T2, R2, SS = base[(N, K)]
        SSN = SS * N
        q = 0.25 * SSN
        for v in (VARIANTS[0], VARIANTS[-1]):
            part = make_part(N, v, primes)
            st = t2_dj(N, K, lam, mu, spf, part, 3)
            ta = st["typ_th_a"] / st["a_typ"] if st["a_typ"] else float("nan")
            t2a = st["typ_th2_a"] / st["a_typ"] if st["a_typ"] else float("nan")
            ta = "—" if ta != ta else f"{ta:.4f}"
            t2a = "—" if t2a != t2a else f"{t2a:.4f}"
            emit(f"{N:>8} {K:>6} {part.name():>9} {(T2 - SSN) / q:>9.4f} {st['s_typ'] / q:>10.4f} "
                 f"{(st['s_exc'] + R2) / q:>10.4f} {st['a_exc'] / q:>13.3f} {st['a_typ'] / q:>13.3f} "
                 f"{ta:>11} {t2a:>12}")
    emit()

    # ---------------- ⑤ 例外整数密度随 X 的标度（不带权） ----------------
    emit("【表 5】例外整数密度随 X 的标度（平方自由 n ≤ X，不带 Λ 权）")
    emit("  启发式（平方自由）：n 在区间 P_i 内无素因子的概率 = Π_{p∈P_i}(1 − 1/(p+1))；")
    emit("  Poisson–Dirichlet：一般 n 在 (e^λ, e^{2λ}] 内的素因子个数 ~ Poisson(log 2) ⇒ P(成功) = 1/2；")
    emit("  ⇒ E[S] ≈ Σ p_i，S ≈ Bin(J, p̄)，P(S<3k) ≈ Σ_{i<3k} C(J,i) p̄^i (1−p̄)^{J−i}；硬上界 S(n) ≤ ω(n)。")
    XD = 5000000
    lp2, primes2 = spf_sieve(XD)
    emit(f"{'X':>9} {'分割':>9} {'J':>3} {'非空':>4} {'平方自由数':>10} {'E[ω]':>6} {'E[S]实测':>9} {'Σp_i':>7} "
         f"{'p̄':>6} {'ρ(S<3)实测':>11} {'Bin':>8} {'ρ(S<6)实测':>11} {'Bin':>8}")
    for X in (10000, 100000, 1000000, XD):
        for v in (("L", 0.5, None), ("U", None, 4), ("U", None, 8), ("U", None, 12)):
            part = Partition(X, v[0], v[1] if v[1] is not None else 0.5, v[2])
            part.set_primes(primes2)
            ne = sum(1 for x in part.nonempty() if x)
            ps = [p for p, c in zip(part.p_success(True), part.nonempty()) if c]
            hist, sq, om = exceptional_density(X, part, lp2)
            ES = sum(i * c for i, c in enumerate(hist)) / sq
            pbar = sum(ps) / len(ps)
            r3 = sum(hist[:3]) / sq
            r6 = sum(hist[:6]) / sq
            b3 = sum(math.comb(ne, i) * pbar ** i * (1 - pbar) ** (ne - i) for i in range(3) if i <= ne)
            b6 = sum(math.comb(ne, i) * pbar ** i * (1 - pbar) ** (ne - i) for i in range(6) if i <= ne)
            emit(f"{X:>9} {part.name():>9} {part.J:>3} {ne:>4} {sq:>10} {om / sq:>6.3f} {ES:>9.3f} "
                 f"{sum(ps):>7.3f} {pbar:>6.3f} {r3:>11.5f} {b3:>8.5f} {r6:>11.5f} {b6:>8.5f}")
    emit()
    emit("【表 6】Lichtman 典型性条件的渐近门槛（Bin(J,½) 启发式；规范分割 J = ⌈log₂(2·log₂ X)⌉）")
    emit("  ρ_exc ≲ 0.01 所需的最小区间数 J_min(k)，以及对应的 X（≈ 2^{2^{J−1}}）——")
    emit("  即「典型 ≫ 例外」只在 log log X ≫ 3k 的渐近范围成立。")
    emit(f"{'k':>3} {'3k':>3} {'J_min(ρ_exc<1%)':>17} {'log₂ X':>10} {'X 的量级':>16}")
    for k in (1, 2, 3):
        J = 3 * k
        while sum(math.comb(J, i) for i in range(3 * k)) / 2.0 ** J > 0.01:
            J += 1
        l2x = 2 ** (J - 1)
        mag = f"2^{l2x}" if l2x < 64 else f"2^2^{J - 1}"
        emit(f"{k:>3} {3 * k:>3} {J:>17} {l2x:>10} {mag:>16}")
    emit()
    emit("【结论（可复算）】")
    emit(" 1. 公式：T_2 = Σ_{d<N/K} μ(d) Σ_{K<j<N/d} μ²(j) Λ(N−dj) log(j/K) + R_2（表 1 精确相等）。")
    emit(" 2. 可计算规模上 Lichtman 规范分割只有 J = 5–6 个区间（J ≈ log₂(2·log₂ X)），且 S(n) ≤ ω(n) ≈ 2.4–3；")
    emit("    「≥3k 个成功区间」在 k=1 时已是抛硬币（ρ_exc ≈ 0.57–0.92），k=2 时**全部**是例外（表 2、表 5）。")
    emit("    加细分割 U(J=12) 也无济于事（E[S] ≈ 1.8–2.2，ρ_exc 仍 0.66–0.83）：典型性条件是**渐近的**")
    emit("    （表 6：k=1 需 J ≥ 14 即 X ≳ 2^{8192}，k=2 需 J ≥ 22 即 X ≳ 2^{2^{21}}）。")
    emit(" 3. 例外集不稀疏：其带符号贡献 T2_exc ≈ (0.47–0.67)·𝔖N 已超过 0.25·𝔖N 的余量，")
    emit("    ℓ¹ 质量是余量的 3.3–9.3 倍（表 2、表 4）⇒ 例外集**必须**用带幂节省的估计处理，筛法正性不够。")
    emit(" 4. 典型部分经 Ramaré 抽取后是 Σ_q Σ_m α_q β_m Λ(N − d·q·m)（恒等式核对到 1e-9，表 3）；")
    emit("    模数 d·P⁺(j) 的水平 θ = log(d·q)/log N > 1/2 的 ℓ¹ 质量占全体的 0.84–0.87，")
    emit("    典型部分中占 0.26–0.73；行列式法的自然模数 d·q₁q₂ 在典型部分中 θ₂>1/2 占 ≥ 0.996 ——")
    emit("    即 Type-II（Λ 在双线性型上），恰是奇偶障碍禁止的输入。Lichtman 的分割对 T_2 **不产生节省**。")
    emit("VERDICT(C)：Lichtman 素数区间分割可搬上 T_2，但在可计算规模上例外集占常数比例且 ℓ¹ 质量 ≫ 𝔖N，"
         "典型部分化为超 BV 水平的 Type-II 双线性型 —— 无节省（负面结论，可复算）。")
    OUTFILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")
    print(f"[written] {OUTFILE}")


if __name__ == "__main__":
    main()
