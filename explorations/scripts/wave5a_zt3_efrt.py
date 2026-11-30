#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5A · 脚本 (D1)：ZT-3「Euler 因子刚性判据」(EFRT) 的可计算原型

判据（Wave 4A §5.2 ZT-3）：对乘法候选 μ*，
    L(s,χ)·Σ μ*(n)χ(n)n^{−s} = Σ c(n)n^{−s},   c(n) = χ(n)·g(n),   g := μ* * 1
（Dirichlet 卷积）。于是
    μ* = μ  ⟺  g = δ  ⟺  每个 Euler 因子刚性：μ*(p) = −1，μ*(p^e) = 0 (e ≥ 2)。
显式地（g 乘法）：
    g(n) = Π_{p|n} (1 + μ*(p)) = 2^{ω_F(n)}·1_{n ∈ ⟨F⟩},
    F = {p : μ*(p) ≠ −1}（翻转素数集），⟨F⟩ = F 生成的乘法半群（「F-光滑」整数）。
EFRT 因此是**单见证**判据：最小见证 = min F。
（注意：符号扭曲 h := μ*/μ 满足 h(n) = (−1)^{ω_F(n)}，h ≠ g；ΔT1 用 h 表达。）

本脚本：
  (1) efrt_defect()：乘法筛计算 g = μ* * 1，输出最小刚性见证、缺陷范数、局部 Euler 因子缺陷；
  (2) 对 Wave 4A 的对抗族 M0/M1/M1′/M2/M3，在同一 (N,K) 上并列 EFRT 指标与线性信息指标
      R_GRH、R_I（EFRT 一眼看穿伪 Möbius，线性信息不能），并验证
      ΔT1 = 2Σ_{p∈F}Λ(N−p)log p（+u>1 修正）与 ΔT2 = 0（M1′）、以及缺陷在分解中的可见性；
  (3) 函数域 F_q[t] 交叉检验：真 μ 的 Σ_f μ(f)χ(f)T^{deg f} = 1/L(T,χ) 是多项式恒等式，
      翻转 μ* 破坏它；g = μ* * 1 = 2^{ω_F}·1_{⟨F⟩} 在多项式环上同样成立。
只依赖 Python 标准库。
"""
import itertools
import math
import random
import sys
from math import gcd, log
from pathlib import Path

OUT = []
OUTFILE = Path(__file__).resolve().parent.parent.parent / "experiments" / "wave5a_zt3_efrt.out"


def emit(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- 整数侧筛法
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


def sing_series(N, primes):
    c2 = 1.0
    for p in primes:
        if p > 2000:
            break
        if p >= 3:
            c2 *= 1.0 - 1.0 / ((p - 1) ** 2)
    s = 2.0 * c2
    m = N
    for p in primes:
        if p * p > m:
            break
        if p > 2 and m % p == 0:
            while m % p == 0:
                m //= p
            s *= (p - 1.0) / (p - 2.0)
    if m > 2:
        s *= (m - 1.0) / (m - 2.0)
    return s


def artin_like(N, primes):
    a = 1.0
    for p in primes:
        if p > 20000:
            break
        if p > 2 and N % p != 0:
            a *= 1.0 - 1.0 / (p * (p - 1.0))
    return a


def coprime_part(m, N):
    g = gcd(m, N)
    while g > 1:
        m //= g
        g = gcd(m, N)
    return m


# ---------------------------------------------------------------- EFRT 核心
def efrt_defect(mu_star, x):
    """g = μ* * 1（Dirichlet 卷积）在 [1, x] 上的乘法筛。返回统计字典。"""
    g = [0] * (x + 1)
    for d in range(1, x + 1):
        v = mu_star[d]
        if v:
            for m in range(d, x + 1, d):
                g[m] += v
    witness = None
    for n in range(2, x + 1):
        if g[n]:
            witness = n
            break
    nz = sum(1 for n in range(1, x + 1) if g[n])
    l2 = sum(v * v for v in g)
    mx = max(abs(v) for v in g)
    return dict(g=g, witness=witness, nz=nz, l2=l2, mx=mx)


def euler_factor_defect(mu_star, primes, x):
    """局部 Euler 因子缺陷向量：1 + μ*(p)（真 μ 时恒 0）。"""
    bad = [p for p in primes if p <= x and mu_star[p] != -1]
    return bad


def mult_from_prime_signs(N, primes, sign):
    """由素数符号表 sign[p] ∈ {+1,−1} 生成乘法函数 μ*(n)（非平方自由处为 0）。"""
    v = [0] * N
    v[1] = 1
    for n in range(2, N):
        p = None
        m = n
        for q in primes:
            if q * q > m:
                break
            if m % q == 0:
                p = q
                break
        if p is None:
            v[n] = sign.get(n, -1)
            continue
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        v[n] = 0 if e >= 2 else v[m] * sign.get(p, -1)
    return v


# ---------------------------------------------------------------- 线性信息指标（与 Wave 4A 脚本 ② 相同）
def char_tables(qmax):
    tabs = {}
    for q in range(2, qmax + 1):
        U = [r for r in range(q) if gcd(r, q) == 1]
        gens = []
        H = {1}
        while len(H) < len(U):
            u = next(x for x in U if x not in H)
            pw = [1]
            x = 1
            while True:
                x = x * u % q
                if x in H:
                    break
                pw.append(x)
            gens.append((u, len(pw)))
            H = {h * p % q for h in H for p in pw}
        cur = {1: ()}
        for (u, m) in gens:
            new = {}
            for h, v in cur.items():
                for e in range(m):
                    new[h * pow(u, e, q) % q] = v + (e,)
            cur = new
        chars = []
        for j in itertools.product(*[range(m) for (_, m) in gens]):
            ch = {}
            for r in U:
                val = 1 + 0j
                for (jj, e, (_, m)) in zip(j, cur[r], gens):
                    val *= complex(math.cos(2 * math.pi * jj * e / m),
                                   math.sin(2 * math.pi * jj * e / m))
                ch[r] = val
            chars.append(ch)
        tabs[q] = (U, chars)
    return tabs


def grh_ratio(v, x, tabs, qmax):
    x = min(x, len(v) - 1)
    best = 0.0
    for q in range(2, qmax + 1):
        U, chars = tabs[q]
        S = [0] * q
        for n in range(1, x + 1):
            S[n % q] += v[n]
        for ch in chars:
            t = 0j
            for r in U:
                t += ch[r] * S[r]
            if abs(t) > best:
                best = abs(t)
    return best / (math.sqrt(x) * log(x))


def typeI_ratio(v, x, D):
    x = min(x, len(v) - 1)
    tot = 0.0
    for d in range(1, D + 1):
        S = [0] * d
        for n in range(1, x + 1):
            S[n % d] += v[n]
        tot += max(abs(s) for s in S)
    return tot / (math.sqrt(x) * log(x) * D)


# ---------------------------------------------------------------- Z 的结构分解（一般 μ*）
def w_small(mm, K, v):
    """Σ_{k|mm, k>K} v(k)·log(k/K)（mm>1）；mm=1 时 w_K(1) = log K。"""
    if mm == 1:
        return log(K)
    tot = 0.0
    d = 1
    while d * d <= mm:
        if mm % d == 0:
            ds = (d,) if d * d == mm else (d, mm // d)
            for dd in ds:
                k = mm // dd
                if k > K and v[k]:
                    tot += v[k] * log(k / K)
        d += 1
    return tot


def decompose(N, K, lam, v, phi):
    """返回 (T1, T2, C, Z)：T1 = Σ Λ(N−m)μ*(m)Λ(m′)，T2 = Σ Λ(N−m)μ*(m)·w_K(m′)。"""
    T1 = 0.0
    T2 = 0.0
    C = 0.0
    for m in range(1, N):
        lw = lam[N - m]
        if not lw or not v[m]:
            continue
        a = lw * v[m]
        C += a
        mm = coprime_part(m, N)
        T1 += a * lam[mm]
        T2 += a * w_small(mm, K, v)
    Z = 0.0
    for k in range(1, K):
        if v[k] == 0 or gcd(k, N) != 1:
            continue
        s = 0.0
        for j in range(k, N, k):
            s += lam[N - j] * v[j]
        Z += v[k] * log(K / k) * (s - C / phi[k])
    return T1, T2, C, Z


def f_smooth_stats(F, x):
    """F-光滑整数 n ≤ x（全部素因子 ∈ F）的个数与 Σ 4^{ω_F(n)}（即 g 的支撑与 Σg²）。"""
    sm = bytearray(x + 1)
    cnt = [0] * (x + 1)
    sm[1] = 1
    for p in sorted(F):
        if p > x:
            break
        for m in range(p, x + 1, p):
            if sm[m // p]:
                sm[m] = 1
                cnt[m] = cnt[m // p] + (0 if (m // p) % p == 0 else 1)
    tot = sum(sm)
    l2 = sum(4 ** cnt[n] for n in range(1, x + 1) if sm[n])
    return tot, l2


def omega_F(n, Fset, spf):
    """ω_F(n) = n 的不同素因子中属于 F 的个数；并返回 (ω_F, 是否 F-光滑)。"""
    wF = 0
    smooth = True
    t = n
    while t > 1:
        p = spf[t]
        if p not in Fset:
            smooth = False
        else:
            wF += 1
        while t % p == 0:
            t //= p
    return wF, smooth


def main_int():
    emit("=" * 104)
    emit("Wave 5A · (D1)：ZT-3 Euler 因子刚性判据（EFRT）原型 —— 整数侧")
    emit("=" * 104)
    emit(f"命令行：python {' '.join(sys.argv)}")
    emit("g := μ* * 1（Dirichlet 卷积）= Π_{p|n}(1+μ*(p)) = 2^{ω_F(n)}·1_{n∈⟨F⟩}，F = {p : μ*(p) ≠ −1}；")
    emit("最小刚性见证 = min F；EFRT 是**单见证**判据。符号扭曲 h := μ*/μ，h(n) = (−1)^{ω_F(n)}。")
    emit("R_GRH、R_I 与 wave4a_parity_adversary.py 同口径。")
    emit()
    NMAX = 120000
    isp, lam, mu, phi, primes, spf = sieve(NMAX)
    tabs = char_tables(40)
    QMAX = 40
    rnd = random.Random(20261130)

    emit("【表 1】EFRT 指标 vs 线性信息指标（同一 (N,K)、同一对抗族）")
    emit("  |F| = #{p ≤ N : μ*(p) ≠ −1}；见证 = min F；#{g≠0} = #{n ≤ N : g(n) ≠ 0}（含 n=1）；")
    emit("  预测 = F-光滑整数个数；Σg² 预测 = Σ_{n∈⟨F⟩} 4^{ω_F(n)}；两者应与实测逐位相等")
    emit(f"{'N':>7} {'K':>5} {'模型':>13} {'|F|':>7} {'见证':>7} {'#{g≠0}':>9} {'预测':>9} "
         f"{'Σg²':>10} {'预测':>10} {'max|g|':>7} {'R_GRH':>7} {'R_I':>7} {'Z*/G':>9}")
    store = {}
    for N, K in [(30000, 180), (60000, 250), (100000, 320), (120000, 350)]:
        G = sing_series(N, primes) * (1.0 - artin_like(N, primes)) * N
        gb = set(p for p in primes if p < N and isp[N - p])
        D = N // K
        models = {}
        models["M0 真 μ"] = mu
        models["M1 翻转(全部)"] = mult_from_prime_signs(
            N, primes, {p: (1 if p in gb else -1) for p in primes})
        models["M1' 翻转(>D)"] = mult_from_prime_signs(
            N, primes, {p: (1 if (p in gb and p > D) else -1) for p in primes})
        models["M2 随机"] = mult_from_prime_signs(
            N, primes, {p: rnd.choice((-1, 1)) for p in primes})
        models["M3 μ²(不合法)"] = [1 if (n < N and mu[n] != 0) else 0 for n in range(N)]
        for name, v in models.items():
            F = euler_factor_defect(v, primes, N - 1)
            e = efrt_defect(v, N - 1)
            ptot, pl2 = f_smooth_stats(F, N - 1)
            rg = grh_ratio(v, N, tabs, QMAX)
            ri = typeI_ratio(v, N, 12)
            T1, T2, C, Z = decompose(N, K, lam, v, phi)
            store[(N, K, name)] = (v, F, e, T1, T2, C, Z, G, D, gb)
            emit(f"{N:>7} {K:>5} {name:>13} {len(F):>7} {str(e['witness']):>7} {e['nz']:>9} "
                 f"{ptot:>9} {e['l2']:>10} {pl2:>10} {e['mx']:>7} {rg:>7.3f} {ri:>7.3f} {Z / G:>9.4f}")
        emit()

    emit("【表 2】缺陷在 Wave 4A 分解中的可见性（命题 4A.5 的数值核对）")
    emit("  ΔT1 = T1(μ*) − T1(μ)；预测 = 2Σ_{p∈F}Λ(N−p)log p（+ u>1 修正：m = u·p，u|N^∞，N−up 为素数幂）；")
    emit("  h 形式 = Σ_m Λ(N−m)Λ(m′)μ(m)(h(m) − 1)，h = μ*/μ；ΔT2 = T2(μ*) − T2(μ)（M1′ 应精确为 0）")
    emit(f"{'N':>7} {'K':>5} {'模型':>13} {'ΔT1':>13} {'2Σ_F Λ(N−p)log p':>18} {'差(u>1)':>11} "
         f"{'h 形式':>13} {'|h形式−ΔT1|':>12} {'ΔT2':>13} {'ΔT2/G':>10}")
    for N, K in [(30000, 180), (100000, 320), (120000, 350)]:
        T1_0, T2_0, C_0, Z_0 = decompose(N, K, lam, mu, phi)
        for name in ["M1 翻转(全部)", "M1' 翻转(>D)", "M2 随机", "M3 μ²(不合法)"]:
            v, F, e, T1, T2, C, Z, G, D, gb = store[(N, K, name)]
            Fset = set(F)
            pred = 0.0
            for p in F:
                if p < N and lam[N - p]:
                    pred += 2.0 * lam[N - p] * log(p)
            hf = 0.0
            for m in range(1, N):
                lw = lam[N - m]
                if not lw or not mu[m]:
                    continue
                mm = coprime_part(m, N)
                wF, _ = omega_F(m, Fset, spf)
                hf += lw * lam[mm] * mu[m] * ((-1) ** wF - 1)
            emit(f"{N:>7} {K:>5} {name:>13} {T1 - T1_0:>13.3f} {pred:>18.3f} "
                 f"{(T1 - T1_0) - pred:>11.3f} {hf:>13.3f} {abs(hf - (T1 - T1_0)):>12.2e} "
                 f"{T2 - T2_0:>13.4f} {(T2 - T2_0) / G:>10.5f}")
        emit()

    emit("【表 3】g 的逐点结构：g(n) = 2^{ω_F(n)}·1_{n∈⟨F⟩}，h(n) = (−1)^{ω_F(n)}（逐点核对）")
    emit(f"{'N':>7} {'K':>5} {'模型':>13} {'核对 n 数':>9} {'g 不符':>8} {'h 不符':>8} "
         f"{'min F':>7} {'D=N/K':>7} {'min F > D ?':>11}")
    for N, K in [(30000, 180), (100000, 320), (120000, 350)]:
        for name in ["M0 真 μ", "M1 翻转(全部)", "M1' 翻转(>D)", "M2 随机", "M3 μ²(不合法)"]:
            v, F, e, T1, T2, C, Z, G, D, gb = store[(N, K, name)]
            g = e["g"]
            Fset = set(F)
            bad_g = 0
            bad_h = 0
            for n in range(1, N):
                wF, smooth = omega_F(n, Fset, spf)
                want = (2 ** wF) if smooth else 0
                if g[n] != want:
                    bad_g += 1
                if mu[n] != 0 and v[n] != mu[n] * (-1) ** wF:
                    bad_h += 1
            mf = min(F) if F else None
            emit(f"{N:>7} {K:>5} {name:>13} {N - 1:>9} {bad_g:>8} {bad_h:>8} "
                 f"{str(mf):>7} {D:>7} {str(mf > D) if mf else '—':>11}")
    emit()
    return store


# ---------------------------------------------------------------- 函数域 F_q[t] 交叉检验
Q = 3


def pdeg(f):
    return len(f) - 1 if f else -1


def ptrim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return tuple(f)


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim(tuple(((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % Q
                       for i in range(n)))


def pneg(a):
    return tuple((-x) % Q for x in a)


def pmul(a, b):
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % Q
    return ptrim(tuple(r))


def pdivmod(a, b):
    a = list(ptrim(a))
    b = ptrim(b)
    db = pdeg(b)
    inv = pow(b[-1], Q - 2, Q)
    q = [0] * max(0, len(a) - db)
    while ptrim(tuple(a)) and len(a) - 1 >= db:
        da = len(a) - 1
        c = a[da] * inv % Q
        q[da - db] = c
        for i in range(db + 1):
            a[da - db + i] = (a[da - db + i] - c * b[i]) % Q
        a = list(ptrim(tuple(a)))
    return ptrim(tuple(q)), ptrim(tuple(a))


def pmonic(f):
    if not f:
        return f
    inv = pow(f[-1], Q - 2, Q)
    return tuple(x * inv % Q for x in f)


def monics(n):
    """全部首一 deg = n 多项式（n ≥ 0）。"""
    if n == 0:
        return [(1,)]
    return [tuple(c) + (1,) for c in itertools.product(range(Q), repeat=n)]


def irreducibles_upto(dmax):
    irr = {0: []}
    for n in range(1, dmax + 1):
        lst = []
        for f in monics(n):
            ok = True
            for m in range(1, n // 2 + 1):
                for P in irr[m]:
                    if not pdivmod(f, P)[1]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                lst.append(f)
        irr[n] = lst
    return irr


def factor(f, irr):
    """首一 f 的分解：返回 [(P, e), ...]。"""
    out = []
    g = f
    for n in range(1, pdeg(f) + 1):
        for P in irr.get(n, []):
            e = 0
            while pdeg(g) >= n and not pdivmod(g, P)[1]:
                g = pdivmod(g, P)[0]
                e += 1
            if e:
                out.append((P, e))
        if pdeg(g) <= 0:
            break
    if pdeg(g) > 0:
        out.append((g, 1))
    return out


def divisors_from_fac(fac):
    ds = [(1,)]
    for P, e in fac:
        pw = [(1,)]
        for _ in range(e):
            pw.append(pmul(pw[-1], P))
        ds = [pmul(d, pk) for d in ds for pk in pw]
    return [pmonic(d) for d in ds]


def char_mod_P(P):
    """(F_q[t]/P)^× 上的一个本原乘法特征。返回 (chi, 阶, 生成元)。"""
    m = pdeg(P)
    elems = [ptrim(f) for f in itertools.product(range(Q), repeat=m) if any(f)]
    order = len(elems)
    gen = None
    for g in elems:
        seen = set()
        x = (1,)
        for _ in range(order):
            x = pdivmod(pmul(x, g), P)[1]
            seen.add(x)
        if len(seen) == order:
            gen = g
            break
    ind = {}
    x = (1,)
    for k in range(order):
        ind[x] = k
        x = pdivmod(pmul(x, gen), P)[1]
    zeta = complex(math.cos(2 * math.pi / order), math.sin(2 * math.pi / order))

    def chi(f):
        r = pdivmod(f, P)[1]
        if not r:
            return 0j
        return zeta ** ind[r]

    return chi, order, gen


def main_ff():
    emit("=" * 104)
    emit("Wave 5A · (D1)：函数域 F_q[t] 交叉检验（q = 3）")
    emit("=" * 104)
    emit("恒等式（真 μ）：Σ_{f 首一} μ(f)χ(f)T^{deg f} = Π_P (1 − χ(P)T^{deg P}) = 1/L(T,χ)（多项式倒数）。")
    emit("翻转 μ*（在 F = t^d 的「Goldbach 不可约元」P、deg P > d−D_K 上取 μ*(P) = +1）破坏它；")
    emit("g = μ* * 1 在多项式环上同样等于 2^{ω_F}·1_{⟨F⟩}（F-光滑多项式）。")
    emit()
    dmax = 6
    irr = irreducibles_upto(dmax)
    emit("不可约多项式个数（q=3）：" + ", ".join(f"deg {n}: {len(irr[n])}" for n in range(1, dmax + 1)))
    chars = []
    for P in [(0, 1), (1, 1), (1, 0, 1)]:          # t, t+1, t²+1
        chi, order, gen = char_mod_P(P)
        chars.append((P, chi, order))
    emit()
    emit(f"{'d':>3} {'D_K':>4} {'χ 模':>10} {'阶':>4} {'|F|':>5} {'真μ: max|LHS−1/L|':>20} "
         f"{'μ*: max|LHS−Euler|':>19} {'μ*: max|LHS−1/L|':>18} {'g=h 不符':>9} {'g≠0 占比':>9}")
    for d in range(2, dmax + 1):
        DK = 3
        Fp = tuple([0] * d + [1])                      # F = t^d
        gb = set()
        for n in range(1, d + 1):
            if n <= d - DK:
                continue
            for P in irr[n]:
                r = padd(Fp, pneg(P))
                if r in set(irr.get(pdeg(r), [])):
                    gb.add(P)
        polys = [(n, f) for n in range(0, d + 1) for f in monics(n)]
        facs = {f: factor(f, irr) for _, f in polys}
        mu_t = {}
        mu_s = {}
        for _, f in polys:
            fac = facs[f]
            if any(e >= 2 for _, e in fac):
                mu_t[f] = 0
                mu_s[f] = 0
            else:
                mu_t[f] = (-1) ** sum(e for _, e in fac)
                v = 1
                for Pp, e in fac:
                    v *= (1 if Pp in gb else -1)
                mu_s[f] = v
        gdef = {}
        bad = 0
        nz = 0
        for _, f in polys:
            g = 0
            for h in divisors_from_fac(facs[f]):
                g += mu_s[h]
            gdef[f] = g
            wF = sum(1 for Pp, e in facs[f] if Pp in gb)
            smooth = all(Pp in gb for Pp, e in facs[f])
            if g != ((2 ** wF) if smooth else 0):
                bad += 1
            if g:
                nz += 1
        for P, chi, order in chars:
            lhs = [0j] * (d + 1)
            lhs_s = [0j] * (d + 1)
            for n, f in polys:
                if mu_t[f]:
                    lhs[n] += mu_t[f] * chi(f)
                if mu_s[f]:
                    lhs_s[n] += mu_s[f] * chi(f)
            ser = [0j] * (d + 1)
            ser[0] = 1 + 0j
            ser_s = [0j] * (d + 1)
            ser_s[0] = 1 + 0j
            for n in range(1, d + 1):
                for Pp in irr[n]:
                    c = chi(Pp)
                    cs = c * (1 if Pp in gb else -1)
                    for k in range(d, n - 1, -1):
                        ser[k] -= c * ser[k - n]
                        ser_s[k] += cs * ser_s[k - n]
            e1 = max(abs(lhs[n] - ser[n]) for n in range(d + 1))
            e2 = max(abs(lhs_s[n] - ser_s[n]) for n in range(d + 1))
            e3 = max(abs(lhs_s[n] - ser[n]) for n in range(d + 1))
            emit(f"{d:>3} {DK:>4} {str(P):>10} {order:>4} {len(gb):>5} {e1:>20.2e} {e2:>19.2e} "
                 f"{e3:>18.3f} {bad:>9} {nz / len(polys):>9.4f}")
    emit()


def main():
    main_int()
    main_ff()
    emit("【EFRT 能做什么、不能做什么（诚实说明）】")
    emit(" 1. EFRT 是**结构判据**而非界：g = μ* * 1 的第一个非零系数（= min F）就是伪 Möbius 的「刚性破绽」，")
    emit("    单个见证即可证伪 M1′（表 1：见证 = min F；R_GRH、R_I 对 M1′ 与真 μ 同量级，线性信息看不出）。")
    emit(" 2. 它与 Wave 4A 的结构分解相容：符号扭曲 h = μ*/μ 在 T1 中完全可见（ΔT1 = 2Σ_F Λ(N−p)log p，表 2），")
    emit("    在 T2 中对 M1′ **不可见**（ΔT2 = 0：d < D 无翻转素数、μ*(k)² = μ²(k) 吸收翻转）——")
    emit("    即「Euler 因子刚性」这一代数事实只控制 T1 ≤ 0，不控制 T2（与命题 4A.5 一致）。")
    emit(" 3. 它**不给任何新界**：真 μ 通过 EFRT 只说明 μ 是合法 Möbius，不说明 Σμ(n)χ(n) 有界；")
    emit("    ℤ 上 1/L(s,χ) 的临界线零点正是 Wave 4A (D3) 的障碍。EFRT 的用途是排除伪模型、")
    emit("    并强制任何新工具**显式使用 1/L(s,χ) 的结构**（显式公式 / 零点和 / Vaughan 恒等式）。")
    emit(" 4. 函数域（上方表）：真 μ 的 ΣμχT^deg = 1/L(T,χ) 是**多项式**恒等式（误差 ~1e-14），")
    emit("    翻转 μ* 的 Euler 乘积与 1/L 的差是 O(1)（刚性被破坏），而 g = 2^{ω_F}·1_{⟨F⟩} 逐点成立 —— 与 ℤ 侧平行。")
    emit("VERDICT(D1)：EFRT 可计算且单见证有效（见证 = min F），但只是判据：它把伪 Möbius 与真 μ 区分开，"
         "不提供任何新的界；缺陷在 T1 可见、在 T2 对 M1′ 精确不可见（可复算）。")
    OUTFILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")
    print(f"[written] {OUTFILE}")


if __name__ == "__main__":
    main()
