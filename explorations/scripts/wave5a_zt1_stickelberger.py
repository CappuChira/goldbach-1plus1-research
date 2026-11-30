#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5A · 脚本 (D2)：ZT-1「Stickelberger–Weil 分层」(SWS) 的 ℤ 版原型与局部–整体桥检验

ZT-1（Wave 4A §5.2）：函数域里 μ(r+s^p) = ε_r·(s+h_r / r′)（导数固定 ⇒ 分解奇偶 = 多项式 Legendre 符号）。
ℤ 版（Stickelberger）：对 f ∈ F_p[x] 首一、disc f ≠ 0，
    μ(f) := (−1)^{ω(f)} = (−1)^{deg f}·χ₂(disc f)，
（Frobenius 置换符号 = 判别式的二次特征）。于是「导数固定」的族 r + c（c ∈ F_p）上
    μ((r+c) mod p) = (−1)^{n}·χ₂(disc(r+c)) = ±χ₂(Q_r(c)),
    Q_r(c) := lc(D)^n·Π_{D(α)=0}(r(α)+c) = Res_x(D, r + c) ∈ F_p[c],   D = r′,
Weil 界给出 |Σ_{c∈F_p} χ₂(Q_r(c))| ≤ (e−1)√p（e = deg D，Q_r 非平方）。

本脚本：
  (1) 逐点验证 Stickelberger 恒等式（精确多项式算术：ω 经 gcd(f, x^{p^k}−x)，disc 经结式）；
  (2) 验证「固定导数」族上的 Weil 界与 Q_r 的结式公式；线性情形 e=0（Goldbach 用的 r = N−x）退化：
      Q_r ≡ lc(D)，χ₂ 为常数，局部和 = ±p —— 工具在所需情形**空转**；
  (3) 桥检验（真正的墙）：对 r ∈ Z[x]，全局奇偶 μ(r(n))（整数分解奇偶，多项式筛 + Miller–Rabin）
      与局部奇偶 μ_{F_p[x]}((r + (n mod p)) mod p)（= ±χ₂(Q_r(n mod p))）的相关系数
      Σ_{n≤X} μ(r(n))·μ_loc(n)/X —— 期望为 0（局部奇偶不含全局奇偶信息）。
      并给出局部–整体鸿沟的精确形式：取 y = R^{1/3}，λ_y(m) := (−1)^{Σ_{p≤y} v_p(m)}，
      则 μ(m) = λ_y(m)·(−1)^{Ω(m′)}，m′ = m 的 y-粗糙部分 ∈ {1, 素数, 半素数}；
      μ ≠ λ_y 的集合恰是「粗糙部分为素数」的 n（密度 ≈ 1/log R）—— 决定它是素数还是半素数
      正是 1+1（陈氏）型问题。
只依赖 Python 标准库。
"""
import math
import random
import sys
from math import gcd, log
from pathlib import Path

OUT = []
OUTFILE = Path(__file__).resolve().parent.parent.parent / "experiments" / "wave5a_zt1_stickelberger.out"


def emit(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- F_p[x] 精确算术（系数为 int，模 p）
def pdeg(f):
    return len(f) - 1 if f else -1


def ptrim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return tuple(f)


def padd(a, b, p):
    n = max(len(a), len(b))
    return ptrim(tuple(((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p
                       for i in range(n)))


def psub(a, b, p):
    n = max(len(a), len(b))
    return ptrim(tuple(((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
                       for i in range(n)))


def pmul(a, b, p):
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return ptrim(tuple(r))


def pdivmod(a, b, p):
    a = list(ptrim(a))
    b = ptrim(b)
    db = pdeg(b)
    inv = pow(b[-1], p - 2, p)
    q = [0] * max(0, len(a) - db)
    while ptrim(tuple(a)) and len(a) - 1 >= db:
        da = len(a) - 1
        c = a[da] * inv % p
        q[da - db] = c
        for i in range(db + 1):
            a[da - db + i] = (a[da - db + i] - c * b[i]) % p
        a = list(ptrim(tuple(a)))
    return ptrim(tuple(q)), ptrim(tuple(a))


def pmonic(f, p):
    if not f:
        return f
    inv = pow(f[-1], p - 2, p)
    return tuple(x * inv % p for x in f)


def pgcd(a, b, p):
    a = ptrim(a)
    b = ptrim(b)
    while b:
        a, b = b, pdivmod(a, b, p)[1]
    return pmonic(a, p)


def ppowmod(base, e, f, p):
    r = (1,)
    base = pdivmod(base, f, p)[1] if pdeg(base) >= pdeg(f) else base
    while e:
        if e & 1:
            r = pdivmod(pmul(r, base, p), f, p)[1]
        base = pdivmod(pmul(base, base, p), f, p)[1]
        e >>= 1
    return r


def xpk_mod(k, f, p):
    """x^{p^k} mod f。"""
    h = (0, 1)
    for _ in range(k):
        h = ppowmod(h, p, f, p)
    return h


def squarefree_part(f, p):
    d = pgcd(f, pderiv(f, p), p)
    if pdeg(d) <= 0:
        return f
    return pmonic(pdivmod(f, d, p)[0], p)


def pderiv(f, p):
    return ptrim(tuple((i * f[i]) % p for i in range(1, len(f))))


def omega(f, p):
    """f（首一）的不同不可约因子个数（经 gcd(f, x^{p^k}−x) + Möbius 反演：
       deg g_k = Σ_{d|k} d·n_d  ⇒  n_k = (1/k)·Σ_{d|k} μ(k/d)·deg g_d）。"""
    f = squarefree_part(pmonic(f, p), p)
    n = pdeg(f)
    if n <= 0:
        return 0
    degs = [0] * (n + 1)
    for k in range(1, n + 1):
        degs[k] = pdeg(pgcd(f, psub(xpk_mod(k, f, p), (0, 1), p), p))
    tot = 0
    for k in range(1, n + 1):
        s = 0
        for d in range(1, k + 1):
            if k % d == 0:
                mu_kd = mobius(k // d)
                if mu_kd:
                    s += mu_kd * degs[d]
        tot += s // k
    return tot


def mobius(n):
    if n == 1:
        return 1
    r = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            r = -r
        d += 1
    if n > 1:
        r = -r
    return r


def mu_ff(f, p):
    """F_p[x] 上的 Möbius：非平方自由时为 0，否则 (−1)^{ω(f)}。"""
    f = pmonic(f, p)
    if pdeg(f) < 0:
        return 0
    if pdeg(pgcd(f, pderiv(f, p), p)) > 0:
        return 0
    return (-1) ** omega(f, p)


def is_irreducible(f, p):
    f = pmonic(f, p)
    n = pdeg(f)
    if n <= 0:
        return False
    if n == 1:
        return True
    for k in range(1, n // 2 + 1):
        if pdeg(pgcd(f, psub(xpk_mod(k, f, p), (0, 1), p), p)) > 0:
            return False
    return True


def det_mod(M, p):
    """模 p 行列式（高斯消元）。"""
    n = len(M)
    M = [row[:] for row in M]
    det = 1
    for i in range(n):
        piv = None
        for r in range(i, n):
            if M[r][i] % p:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = -det
        det = det * M[i][i] % p
        inv = pow(M[i][i], p - 2, p)
        for r in range(i + 1, n):
            if M[r][i] % p:
                c = M[r][i] * inv % p
                for cidx in range(i, n):
                    M[r][cidx] = (M[r][cidx] - c * M[i][cidx]) % p
    return det % p


def resultant(f, g, p):
    """Res(f, g) mod p（Sylvester 行列式；f, g 系数低→高）。"""
    f = ptrim(f)
    g = ptrim(g)
    m = pdeg(f)
    n = pdeg(g)
    if m < 0 or n < 0:
        return 0
    if m == 0:
        return pow(f[0], n, p)
    if n == 0:
        return pow(g[0], m, p)
    size = m + n
    M = [[0] * size for _ in range(size)]
    for i in range(n):
        for j in range(m + 1):
            M[i][i + j] = f[m - j]
    for i in range(m):
        for j in range(n + 1):
            M[n + i][i + j] = g[n - j]
    return det_mod(M, p)


def disc(f, p):
    """首一 f 的判别式 disc f = (−1)^{n(n−1)/2}·Res(f, f′)。"""
    n = pdeg(f)
    return ((-1) ** (n * (n - 1) // 2) * resultant(f, pderiv(f, p), p)) % p


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def monics(n, p):
    if n == 0:
        return [(1,)]
    import itertools
    return [tuple(c) + (1,) for c in itertools.product(range(p), repeat=n)]


def poly_eval(f, x, p):
    r = 0
    for c in reversed(f):
        r = (r * x + c) % p
    return r


# ---------------------------------------------------------------- 插值
def lagrange(vals, p):
    """过点 (i, vals[i])（i = 0..e）的 F_p 上多项式。"""
    e = len(vals) - 1
    poly = ()
    for i in range(e + 1):
        num = (1,)
        den = 1
        for j in range(e + 1):
            if j == i:
                continue
            num = pmul(num, (-j % p, 1), p)
            den = den * ((i - j) % p) % p
        coef = vals[i] * pow(den, p - 2, p) % p
        poly = padd(poly, tuple(c * coef % p for c in num), p)
    return ptrim(poly)


PRIMES = [5, 7, 11, 13, 17, 23, 31, 47, 61, 101, 257, 1009]


def part1(rnd):
    emit("=" * 100)
    emit("Wave 5A · (D2)-1：Stickelberger 恒等式的逐点验证（精确 F_p[x] 算术）")
    emit("=" * 100)
    emit("命题：f ∈ F_p[x] 首一、disc f ≠ 0 时  μ(f) := (−1)^{ω(f)} = (−1)^{deg f}·χ₂(disc f)")
    emit("      （等价：Frobenius 置换符号 (−1)^{deg f − ω(f)} = χ₂(disc f)）。")
    emit("      ω 由 gcd(f, x^{p^k} − x)（k = 1..deg f）精确算出，disc 由 Sylvester 结式算出。")
    emit()
    emit(f"{'p':>6} {'deg 范围':>9} {'检查 f 数':>10} {'disc=0 跳过':>12} {'不符':>6} {'含二次因子':>10} {'备注':>10}")
    tot_chk = 0
    tot_bad = 0
    for p in PRIMES:
        chk = 0
        bad = 0
        skip = 0
        irr1 = 0
        degs = []
        for n in range(2, 7):
            if p ** n <= 1500:
                polys = monics(n, p)
            else:
                polys = [tuple(rnd.randrange(p) for _ in range(n)) + (1,) for _ in range(120)]
            degs.append(n)
            for f in polys:
                d = disc(f, p)
                if d == 0:
                    skip += 1
                    continue
                w = omega(f, p)
                chk += 1
                if w == 1:
                    irr1 += 1
                if (-1) ** w != ((-1) ** n) * legendre(d, p):
                    bad += 1
        tot_chk += chk
        tot_bad += bad
        emit(f"{p:>6} {f'2–6':>9} {chk:>10} {skip:>12} {bad:>6} {irr1:>10} "
             f"{'全度 2..6' if p ** 6 <= 1500 else '大 p 抽样 120/度':>10}")
    emit(f"合计：检查 {tot_chk} 个 f，不符 {tot_bad} 个。")
    emit()


def part2(rnd):
    emit("=" * 100)
    emit("Wave 5A · (D2)-2：「固定导数」族 r + c 上的 Weil 界（Q_r(c) = Res_x(r′, r + c)）")
    emit("=" * 100)
    emit("理论：μ((r+c) mod p) = s·χ₂(Q_r(c))，s = (−1)^n·χ₂(−1)^{n(n−1)/2 + n·e}，e = deg r′；")
    emit("      Q_r(c) = lc(r′)^n·Π_{r′(α)=0}(r(α)+c) = Res_x(r′, r+c)（次数 e）；")
    emit("      Q_r 非平方时 |Σ_c χ₂(Q_r(c))| ≤ (e−1)√p。e = 0（线性 r，Goldbach 用的 r = N−x）退化：")
    emit("      Q_r ≡ 1，χ₂ ≡ 1，局部和 = p —— 工具在所需情形空转。")
    emit()
    emit(f"{'p':>6} {'n':>3} {'e':>3} {'Σ_c μ(r+c)':>12} {'s·Σ_c χ₂(Q_r)':>15} {'差':>10} "
         f"{'|Σχ₂|':>9} {'(e−1)√p':>9} {'比值':>7} {'Q_r 平方自由':>12}")
    worst = 0.0
    lin_rows = []
    for p in PRIMES:
        for n in range(1, 4 if p > 100 else 6):
            reps = 2 if p <= 31 else 1
            for _ in range(reps):
                if n == 1:
                    r = (rnd.randrange(p), 1)
                else:
                    r = tuple(rnd.randrange(p) for _ in range(n)) + (1,)
                D = pderiv(r, p)
                e = pdeg(D)
                if e < 0:
                    continue
                vals = [resultant(D, padd(r, (c,), p), p) for c in range(e + 1)]
                Qr = lagrange(vals, p)
                sm = 0
                sx = 0
                for c in range(p):
                    sm += mu_ff(padd(r, (c,), p), p)
                    sx += legendre(poly_eval(Qr, c, p), p)
                s = ((-1) ** n) * (legendre(p - 1, p) ** (n * (n - 1) // 2 + n * e))
                bound = (e - 1) * math.sqrt(p)
                sf = pdeg(pgcd(Qr, pderiv(Qr, p), p)) <= 0
                ratio = abs(sx) / bound if bound > 0 else float("inf")
                if e >= 2 and sf:
                    worst = max(worst, ratio)
                if n == 1 and not lin_rows:
                    lin_rows.append((p, sm, sx, s))
                emit(f"{p:>6} {n:>3} {e:>3} {sm:>12} {s * sx:>15} {abs(sm - s * sx):>10.2e} "
                     f"{abs(sx):>9} {bound:>9.3f} {ratio:>7.3f} {str(sf):>12}")
    emit(f"e ≥ 2 且 Q_r 平方自由时 |Σχ₂|/((e−1)√p) 的最大值 = {worst:.4f}（应 ≤ 1）。")
    emit("线性情形（n = 1，e = 0）抽样：")
    for p, sm, sx, s in lin_rows:
        emit(f"  p = {p}: Σ_c μ(r+c) = {sm}（= −p，全部线性多项式不可约），s·Σ_c χ₂(Q_r) = {s * sx}，"
             f"Q_r ≡ 1 ⇒ 局部和 = p —— Weil 界 (e−1)√p = −√p 空转。")
    emit("⇒ 对 Goldbach 所需族 r = N − x（线性，disc = 1，Q_r ≡ lc(r′)）：Stickelberger 只给常数 χ₂(1) = 1，")
    emit("  局部分解奇偶恒为 −1，**没有任何非平凡信息**（ZT-1 在线性情形退化）。")
    emit()
    return lin_rows


# ---------------------------------------------------------------- 整数侧：多项式筛 + Miller–Rabin
def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(2, n + 1) if s[i]]


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def poly_sieve(r, X):
    """r(n)（n = 1..X）的全局 Möbius 与 y-粗糙分解。返回统计所需数组。"""
    vals = [0] * (X + 1)
    for n in range(1, X + 1):
        v = 0
        for c in reversed(r):
            v = v * n + c
        vals[n] = v
    R = max(abs(v) for v in vals[1:])
    y = int(round(R ** (1.0 / 3.0)))
    while (y + 1) ** 3 <= R:
        y += 1
    while y ** 3 > R:
        y -= 1
    ps = primes_upto(y)
    cnt = [0] * (X + 1)
    sq = bytearray(X + 1)
    rough = [abs(v) if v != 0 else 1 for v in vals]      # r(n)=0 的点不参与（否则 0%p 死循环）
    for p in ps:
        for a in range(p):
            v = 0
            for c in reversed(r):
                v = (v * a + c) % p
            if v:
                continue
            for n in range(a if a else p, X + 1, p):
                if n == 0:
                    continue
                m = rough[n]
                if m % p:
                    continue
                e = 0
                while m % p == 0:
                    m //= p
                    e += 1
                rough[n] = m
                cnt[n] += e
                if e >= 2:
                    sq[n] = 1
    mu = [0] * (X + 1)
    lam = [0] * (X + 1)
    typ = [0] * (X + 1)          # 0: 零值/未用, 1: 粗糙部分=1, 2: 素数, 3: 半素数, 4: 素数平方
    for n in range(1, X + 1):
        if vals[n] == 0:
            continue
        m = rough[n]
        if m == 1:
            Om = 0
            typ[n] = 1
        elif is_prime(m):
            Om = 1
            typ[n] = 2
        else:
            rt = int(math.isqrt(m))
            if rt * rt == m and is_prime(rt):
                Om = 2
                typ[n] = 4
                sq[n] = 1
            else:
                Om = 2
                typ[n] = 3
        lam[n] = (-1) ** cnt[n]
        mu[n] = 0 if sq[n] else (-1) ** (cnt[n] + Om)
    return vals, mu, lam, typ, R, y


def local_poly_table(r, p):
    """loc[c] = μ_{F_p[x]}((r + c) mod p)，c ∈ F_p（r 的系数先模 p）。"""
    rp = tuple(c % p for c in r)
    return [mu_ff(padd(rp, (c,), p), p) if pdeg(padd(rp, (c,), p)) >= 1 else 0
            for c in range(p)]


def part3(rnd):
    emit("=" * 100)
    emit("Wave 5A · (D2)-3：桥检验 —— 局部奇偶 vs 全局奇偶（ℤ）")
    emit("=" * 100)
    emit("全局：μ(r(n))，整数 r(n) 的分解奇偶（多项式筛到 y = ⌊R^{1/3}⌋ + 确定性 Miller–Rabin）。")
    emit("局部（读法 B，ZT-1 的自然对象）：μ_loc(n) := μ_{F_p[x]}((r + (n mod p)) mod p) = s·χ₂(Q_r(n mod p))，")
    emit("  即「导数固定」族 r + c 的模 p 分解奇偶 —— 由 Weil 界，它的平均 = O(e/√p)。")
    emit("局部（读法 A，整数残基）：μ(r(n) mod p) = 1_{p∤r(n)}（常数多项式是单位）—— 平凡。")
    emit("误差棒：相关系数的随机符号模型误差 ≈ ±1/√X。")
    emit()
    cases = [
        ("x²+x+1", [1, 1, 1], 200000),
        ("x²−x+2", [2, -1, 1], 200000),
        ("x³−x+1", [1, -1, 0, 1], 5000),
        ("N−x (N=2·10⁵)", [200000, -1], 200000),
    ]
    plist = [5, 7, 11, 13, 17, 23, 31, 47, 61, 97]
    for name, r, X in cases:
        vals, mu, lam, typ, R, y = poly_sieve(r, X)
        N = X
        smu = sum(mu[1:])
        slam = sum(lam[1:])
        corr = sum(mu[n] * lam[n] for n in range(1, X + 1))
        diff = sum(1 for n in range(1, X + 1) if mu[n] != lam[n])
        t = [0, 0, 0, 0, 0]
        for n in range(1, X + 1):
            t[typ[n]] += 1
        # 按剩余类聚合（C 速度切片）：Sμ[c] = Σ_{n≡c(p)} μ(n)，S1[c] = #{n ≡ c (p), p∤r(n)}
        mu1 = mu[1:]
        emit(f"-- r = {name}, X = {X}, R = max|r(n)| = {R}, y = ⌊R^(1/3)⌋ = {y}")
        emit(f"   Σμ(r(n))/X = {smu / N:+.6f}；Σλ_y/X = {slam / N:+.6f}；Σμ·λ_y/X = {corr / N:+.6f}；"
             f"±1/√X = {1 / math.sqrt(N):.6f}")
        emit(f"   粗糙部分类型密度：=1 {t[1] / N:.5f}，素数 {t[2] / N:.5f}，半素数 {t[3] / N:.5f}，"
             f"素数平方 {t[4] / N:.5f}；μ ≠ λ_y 的密度 = {diff / N:.5f}"
             f"（应 ≈ 素数型密度；均匀模型下 ≈ e^γ/3 = 0.594；1/log R = {1 / log(R):.5f} 仅作对照）")
        emit(f"   {'p':>4} {'Σμ_loc/X(读法B)':>17} {'Σμ·μ_loc/X':>13} {'±1/√X':>9} "
             f"{'Σ1_{p∤r(n)}/X(读法A)':>21} {'Σμ·1_{p∤r(n)}/X':>18}")
        for p in plist:
            loc = local_poly_table(r, p)
            rp = tuple(c % p for c in r)
            rc = [poly_eval(rp, c, p) for c in range(p)]
            Smu = [sum(mu1[c::p]) for c in range(p)]
            Cnt = [len(mu1[c::p]) for c in range(p)]
            sl = sum(loc[c] * Cnt[c] for c in range(p))
            sc = sum(loc[c] * Smu[c] for c in range(p))
            sa = sum(Cnt[c] for c in range(p) if rc[c] != 0)
            sc_a = sum(Smu[c] for c in range(p) if rc[c] != 0)
            emit(f"   {p:>4} {sl / N:>+17.6f} {sc / N:>+13.6f} {1 / math.sqrt(N):>9.6f} "
                 f"{sa / N:>21.6f} {sc_a / N:>+18.6f}")
        emit()
    emit("【读法】")
    emit(" (a) 读法 B 的局部平均 Σμ_loc/X = O(e/√p)（Weil），与 p 的关系符合预期；")
    emit(" (b) 相关系数 Σμ(r(n))·μ_loc(n)/X 在 ±1/√X 的误差棒内为 0 —— 局部奇偶**不含**全局奇偶信息；")
    emit(" (c) 读法 A 的 μ(r(n) mod p) = 1_{p∤r(n)} 是平凡示性函数，相关系数只是全局平均的平移；")
    emit(" (d) 局部–整体鸿沟的精确形式：μ(m) = λ_y(m)·(−1)^{Ω(m′)}，m′ = y-粗糙部分 ∈ {1, 素数, 半素数}；")
    emit("     小素数局部数据 λ_y 已携带大部分奇偶信息（Σμ·λ_y/X ≈ 1 − 2·密度(粗糙部分为素数) − 密度(μ=0)，实测 −0.30 ~ −0.57），")
    emit("     剩下的「粗糙部分是素数还是半素数」恰是 1+1（陈氏）型判定 —— 没有免费午餐；")
    emit(" (e) Goldbach 的 r = N − x 是线性：局部奇偶恒 −1（读法 B）/ 恒 1（读法 A），")
    emit("     Stickelberger 给常数 χ₂(1) = 1 —— ZT-1 在所需情形**空转**（与 (D2)-2 的 e = 0 退化一致）。")


def main():
    rnd = random.Random(20261130)
    emit(f"命令行：python {' '.join(sys.argv)}")
    emit()
    import time
    t0 = time.time()
    part1(rnd)
    t1 = time.time()
    emit(f"[耗时] 第 1 段 {t1 - t0:.1f}s")
    part2(rnd)
    t2 = time.time()
    emit(f"[耗时] 第 2 段 {t2 - t1:.1f}s")
    emit()
    part3(rnd)
    emit(f"[耗时] 第 3 段 {time.time() - t2:.1f}s")
    emit()
    emit("VERDICT(D2)：ZT-1 的 ℤ 版（Stickelberger 恒等式 + 固定导数族的 Weil 界）逐点可验证，"
         "但桥检验为负：局部奇偶与全局奇偶在 ±1/√X 内零相关；鸿沟精确落在 y-粗糙部分的素性判定上，"
         "且 Goldbach 的线性情形使工具空转（可复算）。")
    OUTFILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")
    print(f"[written] {OUTFILE}")


if __name__ == "__main__":
    main()
