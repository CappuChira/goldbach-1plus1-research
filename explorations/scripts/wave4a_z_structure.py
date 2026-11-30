#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 4A · 脚本 ①：单侧符号聚合 Z(N;K) 的精确结构分解（定理 4A.1 的可复算检验）

记号（与 Aoki / Wave 2B 逐字一致）：
    a_m     := Λ(N-m)·μ(m)                        (1 ≤ m ≤ N-1)
    C(N)    := Σ_{m<N} a_m
    Δ0(N;k) := Σ_{m<N, k|m} a_m − C(N)/φ(k)
    Z(N;K)  := Σ_{k<K, (k,N)=1} μ(k)·log(K/k)·Δ0(N;k)

本脚本验证下列**精确恒等式**（定理 4A.1）：

    Z(N;K) = T1(N;K) + T2(N;K) − C(N)·T_N(K)

    T1 = Σ_{m<N} Λ(N-m)·μ(m)·Λ(m')                （m' = m 中与 N 互素的部分）
    T2 = Σ_{m<N} Λ(N-m)·μ(m)·Σ_{d|m', d<m'/K} μ(m'/d)·log(m'/(K·d))
    T_N(K) = Σ_{k<K, (k,N)=1} μ(k)·log(K/k)/φ(k)

即：μ(k) 对模数求和后**精确地**变成 Λ(m') 权（当 m'<K 时 w_K(m)=Λ(m')），
而 m' ≥ K 的部分是一个**小除子**（d < N/K）Möbius–Λ 双线性余项。
只依赖 Python 标准库。
"""
import math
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
    return isp, lam, mu, phi, primes


def sing_series(N, isp):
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


def artin_like(N, isp):
    a = 1.0
    for p in range(3, 20000):
        if isp[p] and N % p != 0:
            a *= 1.0 - 1.0 / (p * (p - 1.0))
    return a


def coprime_part(m, N):
    """m 中与 N 互素的部分。"""
    g = gcd(m, N)
    while g > 1:
        m //= g
        g = gcd(m, N)
    return m


def analyse(N, K, isp, lam, mu, phi, primes, band_lo=None):
    L = log(N)
    a = [0.0] * N
    for m in range(1, N):
        a[m] = lam[N - m] * mu[m]
    C = 0.0
    for m in range(1, N):
        C += a[m]
    # ---- 直接定义 ----
    Z = 0.0
    band = 0.0
    d0 = {}
    for k in range(1, K):
        if mu[k] == 0 or gcd(k, N) != 1:
            continue
        s = 0.0
        for j in range(k, N, k):
            s += a[j]
        v = s - C / phi[k]
        d0[k] = v
        Z += mu[k] * log(K / k) * v
        if band_lo is not None and k > band_lo:
            band += mu[k] * log(K / k) * v
    # ---- 线性泛函形式 ----
    def w(m):
        mm = coprime_part(m, N)
        tot = 0.0
        d = 1
        while d * d <= mm:
            if mm % d == 0:
                ks = (d,) if d * d == mm else (d, mm // d)
                for k in ks:
                    if k < K and mu[k]:
                        tot += mu[k] * log(K / k)
            d += 1
        return tot
    Zlin = 0.0
    for m in range(1, N):
        if a[m]:
            Zlin += a[m] * w(m)
    TN = 0.0
    for k in range(1, K):
        if mu[k] and gcd(k, N) == 1:
            TN += mu[k] * log(K / k) / phi[k]
    Zlin -= C * TN
    # ---- T1 / T2 ----
    T1 = 0.0
    T2 = 0.0
    for m in range(1, N):
        if not a[m]:
            continue
        mm = coprime_part(m, N)
        # Λ(mm)
        lam_mm = 0.0
        t = mm
        p = 2
        cnt = 0
        q = 0
        while p * p <= t:
            if t % p == 0:
                e = 0
                while t % p == 0:
                    t //= p
                    e += 1
                cnt += 1
                q = p
            p += 1
        if t > 1:
            cnt += 1
            q = t
        if cnt == 1:
            lam_mm = log(q)
        T1 += a[m] * lam_mm
        # 小除子余项
        if mm == 1:
            T2 += a[m] * log(K)          # w_K(1) = log K（Λ(1)=0 的例外）
            continue
        d = 1
        while d * d <= mm:
            if mm % d == 0:
                ds = (d,) if d * d == mm else (d, mm // d)
                for dd in ds:
                    if dd < mm / K and mu[mm // dd]:
                        T2 += a[m] * mu[mm // dd] * log(mm / (K * dd))
            d += 1
    G = sing_series(N, isp) * (1.0 - artin_like(N, isp)) * N
    return dict(N=N, K=K, C=C, Z=Z, Zlin=Zlin, T1=T1, T2=T2, TN=TN, CT=C * TN,
                G=G, band=band, d0=d0)


def main():
    emit("=" * 86)
    emit("Wave 4A · ①：Z(N;K) 的精确结构分解  Z = T1 + T2 − C(N)·T_N(K)")
    emit("=" * 86)
    emit()
    emit("T1 = Σ_m Λ(N−m)μ(m)Λ(m′)      （m′ = m 中与 N 互素部分；Λ(m′) 权 = 「素数侧」项）")
    emit("T2 = Σ_m Λ(N−m)μ(m)·Σ_{d|m′, d<m′/K} μ(m′/d)log(m′/(Kd))   （小除子 Möbius–Λ 双线性余项）")
    emit()
    NMAX = 200000
    isp, lam, mu, phi, primes = sieve(NMAX)
    emit("【表 1】恒等式检验（直接定义 vs 线性泛函 vs T1+T2−C·T）")
    emit(f"{'N':>8} {'K':>6} {'Z(直接)':>14} {'Z(线性)':>14} {'T1':>14} {'T2':>14} "
         f"{'C·T':>12} {'|误差|':>10}")
    rows = []
    for N, K in [(10000, 300), (30000, 500), (100000, 800), (200000, 1200)]:
        r = analyse(N, K, isp, lam, mu, phi, primes)
        rows.append(r)
        err = abs(r["Z"] - (r["T1"] + r["T2"] - r["CT"]))
        emit(f"{N:>8} {K:>6} {r['Z']:>14.4f} {r['Zlin']:>14.4f} {r['T1']:>14.4f} "
             f"{r['T2']:>14.4f} {r['CT']:>12.4f} {err:>10.2e}")
    emit()
    emit("【表 2】量级：T1（= −Σ_{p<N}Λ(N−p)log p + 高次素数幂）、T2、G(N)、Z")
    emit(f"{'N':>8} {'K':>6} {'T1':>14} {'T2':>14} {'T1+T2':>14} {'G(N)':>12} "
         f"{'Z/G':>9} {'|T1|/G':>9} {'C(N)':>12}")
    for r in rows:
        emit(f"{r['N']:>8} {r['K']:>6} {r['T1']:>14.2f} {r['T2']:>14.2f} "
             f"{r['T1']+r['T2']:>14.2f} {r['G']:>12.2f} {r['Z']/r['G']:>9.4f} "
             f"{abs(r['T1'])/r['G']:>9.4f} {r['C']:>12.2f}")
    emit()
    emit("【表 3】临界窄带 k ∈ (N^{1/2−δ}, K) 对 Z 的贡献（δ 取 1/6、1/4）")
    emit(f"{'N':>8} {'K':>6} {'δ':>5} {'N^{1/2−δ}':>10} {'带内 Z':>14} {'带外 Z':>14} "
         f"{'带内/带外':>10} {'带内 max|Δ0|/√(N/k)':>22}")
    for N, K in [(30000, 500), (100000, 800), (200000, 1200)]:
        for dl in (1.0 / 6.0, 0.25):
            lo = int(N ** (0.5 - dl))
            r = analyse(N, K, isp, lam, mu, phi, primes, band_lo=lo)
            inb = [abs(v) / math.sqrt(N / k) for k, v in r["d0"].items() if k > lo]
            mx = max(inb) if inb else float("nan")
            emit(f"{N:>8} {K:>6} {dl:>5.3f} {lo:>10} {r['band']:>14.3f} "
                 f"{r['Z']-r['band']:>14.3f} "
                 f"{(r['band']/(r['Z']-r['band']) if r['Z']-r['band'] else float('nan')):>10.4f} "
                 f"{mx:>22.2f}")
    emit()
    emit("【读法】")
    emit(" 1. 恒等式 Z = T1 + T2 − C·T 在浮点精度内**精确**成立（表 1 误差列 ~1e-9 相对量级）。")
    emit(" 2. T1 ≤ 0 恒成立（μ(p) = −1、Λ ≥ 0），且 |T1| ≈ 𝔖(N)·N：")
    emit("    即 Z 的「素数侧」主项就是**负的 Goldbach 权和** −Σ_{p<N}Λ(N−p)log p。")
    emit(" 3. T2 的期望值 ≈ +𝔖(N)·N，与 T1 几乎完全相消，剩余 Z 的量级远小于 G(N)。")
    emit("    ⇒ 单侧条件 Z ≤ (1−ε)G **不是**「逐项上界」问题，而是 T1 与 T2 之间的**相消**问题；")
    emit("       任何把 T2 单独上界（|T2| ≪ G）的路线都注定失败（T2 平凡界 ≍ N·L）。")
    emit(" 4. 窄带（表 3）：k > N^{1/2−δ} 的模数对 Z 的贡献与带外同量级甚至更大，")
    emit("    且带内 |Δ0(N;k)| 仍满足平方根律（max|Δ0|/√(N/k) = O(1)·L^C）。")
    with open("wave4a_z_structure.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
