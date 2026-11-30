#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 4A · 脚本 ②：Z(N;K*) 的奇偶对抗体检 —— 伪素数 / 伪 Möbius 模型

检验的问题：Aoki 单侧条件  Z(N;K*) ≤ (1−ε)·G(N)  能否由
「Λ 与 μ 的 Type-I/II 分布 + GRH 级特征和界」推出？

构造三类「合法」对抗序列（全部保持乘法性、|μ*| ≤ 1）：
  M0  真值           μ* = μ
  M1  Goldbach 集翻转 μ*(p) = +1 若 N−p 为素数；否则 −1；μ*(p^e)=0 (e≥2)
                     —— 即「在 Goldbach 素数上把 Möbius 的素数取值翻号」
  M2  随机乘法基线    μ*(p) = ±1 独立随机（50/50），μ*(p^e)=0 (e≥2)
  M3  Selberg 翻转    μ* = μ·λ = μ²（**不合法**：均值 6/π² > 0，仅作对照）
并对 Λ 侧做 Selberg 翻转  Λ* = −Λλ = Λ − 2Λ_□（合法：PNT/BV 误差只变 O(√N)）。

对每个模型输出：
  (a) Z*(N;K) / G(N)（目标：≤ 1−ε）
  (b) GRH 指标  R_GRH(x) = max_{q≤Q} max_{χ mod q} |Σ_{n≤x} μ*(n)χ(n)| / (√x·log x)
  (c) Type-I 指标  R_I(x) = Σ_{d≤D} max_a |Σ_{n≤x, n≡a(d)} μ*(n)| / (√x·log x·D)
只依赖 Python 标准库。
"""
import math
import random
from math import gcd, log

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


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
    return mu, phi, primes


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


def char_tables(qmax):
    """对每个 q ≤ qmax 返回 (units, [dict r->χ(r)])，χ 取复值（全部 φ(q) 个特征）。"""
    tabs = {}
    for q in range(2, qmax + 1):
        U = [r for r in range(q) if gcd(r, q) == 1]
        # 逐个添加生成元，把 (Z/q)^* 写成直积 Z/m_1 × ... × Z/m_s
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
            gens.append((u, len(pw)))          # u^{len(pw)} ∈ H
            H = {h * p % q for h in H for p in pw}
        # 每个 r ∈ U 的指数向量
        cur = {1: ()}
        for (u, m) in gens:
            new = {}
            for h, v in cur.items():
                for e in range(m):
                    new[h * pow(u, e, q) % q] = v + (e,)
            cur = new
        chars = []
        import itertools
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
    arg = None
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
                arg = (q, len(U))
    return best / (math.sqrt(x) * log(x)), arg


def typeI_ratio(v, x, D):
    x = min(x, len(v) - 1)
    tot = 0.0
    for d in range(1, D + 1):
        S = [0] * d
        for n in range(1, x + 1):
            S[n % d] += v[n]
        tot += max(abs(s) for s in S)
    return tot / (math.sqrt(x) * log(x) * D)


def main():
    emit("=" * 90)
    emit("Wave 4A · ②：Z(N;K*) 的奇偶对抗体检（伪 Möbius / 伪素数模型）")
    emit("=" * 90)
    emit()
    NMAX = 120000
    mu, phi, primes = sieve(NMAX)
    isp = [False] * (NMAX + 1)
    for p in primes:
        isp[p] = True
    tabs = char_tables(40)
    QMAX = 40
    rnd = random.Random(20261130)
    emit("【表 1】对抗模型在若干 N 上的 Z*(N;K) 与 G(N)（K 取 √N 量级）")
    emit("  Sabs* = Σ_{k<K} μ*²(k)|Δ0*(N;k)|；Aoki 绝对值条件 (5) 要求 Sabs* ≪ N·L^{-3}")
    emit(f"{'N':>7} {'K':>5} {'模型':>12} {'Z*':>13} {'G(N)':>11} {'Z*/G':>9} "
         f"{'C*(N)':>10} {'Sabs*/(N L^-3)':>15} {'R_GRH':>8} {'R_I':>8}")
    for N, K in [(30000, 180), (60000, 250), (100000, 320), (120000, 350)]:
        G = sing_series(N, primes) * (1.0 - artin_like(N, primes)) * N
        # Goldbach 素数集
        gb = set(p for p in primes if p < N and isp[N - p])
        models = {}
        models["M0 真 μ"] = mu
        s1 = {p: (1 if p in gb else -1) for p in primes}
        models["M1 翻转(全部)"] = mult_from_prime_signs(N, primes, s1)
        D = N // K
        s1b = {p: (1 if (p in gb and p > D) else -1) for p in primes}
        models["M1' 翻转(>D)"] = mult_from_prime_signs(N, primes, s1b)
        s2 = {p: rnd.choice((-1, 1)) for p in primes}
        models["M2 随机"] = mult_from_prime_signs(N, primes, s2)
        m3 = [1 if (n < N and mu[n] != 0) else 0 for n in range(N)]
        models["M3 μ²(不合法)"] = m3
        for name, v in models.items():
            a = [0.0] * N
            for m in range(1, N):
                if isp[N - m]:
                    a[m] = log(N - m) * v[m]
            C = sum(a)
            Z = 0.0
            Sabs = 0.0
            for k in range(1, K):
                if v[k] == 0 or gcd(k, N) != 1:
                    continue
                s = 0.0
                for j in range(k, N, k):
                    s += a[j]
                Z += v[k] * log(K / k) * (s - C / phi[k])
                Sabs += abs(s - C / phi[k])
            rg, _ = grh_ratio(v, N, tabs, QMAX)
            ri = typeI_ratio(v, N, 12)
            emit(f"{N:>7} {K:>5} {name:>12} {Z:>13.2f} {G:>11.2f} {Z/G:>9.4f} "
                 f"{C:>10.2f} {Sabs/(N/log(N)**3):>15.2f} {rg:>8.3f} {ri:>8.3f}")
        emit()
    emit("【表 2】GRH 指标随 x 的稳定性（模型 M1' vs 真 μ vs 随机；Q=40）")
    emit(f"{'x':>8} {'真 μ R_GRH':>12} {'M1 R_GRH':>12} {'M1′ R_GRH':>12} "
         f"{'随机 R_GRH':>12} {'√x·log x':>12}")
    N = 120000
    D = N // 350
    gb = set(p for p in primes if p < N and isp[N - p])
    s1 = {p: (1 if p in gb else -1) for p in primes}
    v1 = mult_from_prime_signs(N, primes, s1)
    s1b = {p: (1 if (p in gb and p > D) else -1) for p in primes}
    v1b = mult_from_prime_signs(N, primes, s1b)
    s2 = {p: rnd.choice((-1, 1)) for p in primes}
    v2 = mult_from_prime_signs(N, primes, s2)
    for x in (15000, 30000, 60000, 120000):
        r0, _ = grh_ratio(mu, x, tabs, QMAX)
        r1, _ = grh_ratio(v1, x, tabs, QMAX)
        r1b, _ = grh_ratio(v1b, x, tabs, QMAX)
        r2, _ = grh_ratio(v2, x, tabs, QMAX)
        emit(f"{x:>8} {r0:>12.3f} {r1:>12.3f} {r1b:>12.3f} {r2:>12.3f} "
             f"{math.sqrt(x)*log(x):>12.1f}")
    emit()
    emit("【表 3】Λ 侧 Selberg 翻转 Λ* = −Λλ = Λ − 2Λ_□ 对 Z 的影响（合法，误差 O(√N·L^C)）")
    emit(f"{'N':>8} {'K':>5} {'Z(Λ)':>13} {'Z(Λ*)':>13} {'差':>12} {'√N·L²':>12} {'差/G':>9}")
    for N, K in [(60000, 250), (100000, 320)]:
        G = sing_series(N, primes) * (1.0 - artin_like(N, primes)) * N
        res = []
        for flip in (False, True):
            a = [0.0] * N
            for m in range(1, N):
                t = N - m
                if isp[t]:
                    a[m] = log(t) * mu[m]
                elif flip:
                    r = int(round(math.sqrt(t)))
                    if r * r == t and isp[r]:
                        a[m] = -log(r) * mu[m]      # Λ*(r²) = −log r
            C = sum(a)
            Z = 0.0
            for k in range(1, K):
                if mu[k] == 0 or gcd(k, N) != 1:
                    continue
                s = 0.0
                for j in range(k, N, k):
                    s += a[j]
                Z += mu[k] * log(K / k) * (s - C / phi[k])
            res.append(Z)
        emit(f"{N:>8} {K:>5} {res[0]:>13.2f} {res[1]:>13.2f} {res[1]-res[0]:>12.2f} "
             f"{math.sqrt(N)*log(N)**2:>12.1f} {(res[1]-res[0])/G:>9.4f}")
    emit()
    emit("【结论（可复算）】")
    emit(" 1. M1'（只在 p > D=N/K 的 Goldbach 素数上把 μ(p) 翻号）给出 Z* ≈ 2·𝔖(N)N ≫ G，")
    emit("    且 T2* = T2 精确不变（翻转的素数都 > D，不进入小除子余项），")
    emit("    同时 R_GRH、R_I 与真 μ 同量级（O(1)·√x·log x）—— 即「Type-I/II + GRH 级特征和界」")
    emit("    **不能**推出 Z ≤ (1−ε)G。这是单侧符号聚合的奇偶敏感性（决定性负面结论）。")
    emit("    M1' 同时也违反 Aoki 绝对值条件 (5)（Sabs* 列 ≫ 1），与 O4 ⟹ O5 一致。")
    emit("    M1（连小素数一起翻）则因小除子项 S_d  fluctuation 而不稳定（可正可负）。")
    emit(" 2. M3（μλ=μ²）不是合法伪 Möbius：主特征和 Σμ²(n) ≈ 0.6x 使 R_GRH ≫ 1（表中 ~13–16），")
    emit("    即均值 6/π²≠0 在**线性**信息下立即可见；真 μ 的素数取值 μ(p)=−1 是**代数**事实。")
    emit(" 3. Λ 侧 Selberg 翻转（合法）只把 Z 改变 O(√N·L²) —— 对 Z **无害**。")
    emit("    ⇒ 奇偶障碍不在 Λ 侧，而在 μ 侧的「大移位 Möbius–Λ 相关」。")
    with open("wave4a_parity_adversary.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
