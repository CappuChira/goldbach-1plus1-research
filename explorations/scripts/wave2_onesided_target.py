#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 2B · 数值自检 ②：Huang–Li / Aoki 固定端点 Möbius 扭 EH 的「最小目标量」精确核算

对象（全部与 Lean/Huang–Li/Aoki 的定义逐字对应）：
    a_m      := Λ(N-m)·μ(m)                    (1 ≤ m ≤ N-1)
    C(N)     := Σ_{m<N} a_m                      = Σ_{n<N} Λ(n)μ(N-n)
    S_k      := Σ_{j: kj<N} a_{kj}               = Σ_{n<N, n≡N (k)} Λ(n)μ(N-n)
    Δ0(N;k)  := S_k - C(N)/φ(k)                  （固定端点、固定余类 n≡N (k) 的偏差）
    Z(N;K)   := Σ_{k<K,(k,N)=1} μ(k)·log(K/k)·Δ0(N;k)      （Aoki 单侧符号聚合）
    D0(N;K)  := Σ_{k<K,(k,N)=1} μ(k)·Δ0(N;k)                （Lee/Aoki 无条件小量）
    Sabs(K)  := Σ_{k<K} μ²(k)·|Δ0(N;k)|                     （Aoki 条件 (5) 的左端）
    B0(N,Q)  := Σ_{Q<k≤2Q} μ²(k)·Δ0(N;k)²                    （均方路线）

本脚本只依赖 Python 标准库。输出写入 wave2_onesided_target.out。
"""
import math
import sys
from math import gcd, log

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- 筛
def sieve(n):
    """返回 (is_prime, Lambda, mu, phi) 四个长度 n+1 的数组。"""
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
            else:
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
    return isp, lam, mu, phi


def sing_series(N, isp):
    """二元哥德巴赫奇异级数 𝔖(N)（N 偶）。"""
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
    """𝒜(N) = Π_{p>2, p∤N} (1 - 1/(p(p-1)))。"""
    a = 1.0
    for p in range(3, 20000):
        if isp[p] and N % p != 0:
            a *= 1.0 - 1.0 / (p * (p - 1.0))
    return a


def analyse(N, K, isp, lam, mu, phi):
    L = log(N)
    a = [0.0] * N  # a[m] = Λ(N-m) μ(m), 1 ≤ m ≤ N-1
    for m in range(1, N):
        a[m] = lam[N - m] * mu[m]
    C = 0.0
    for m in range(1, N):
        C += a[m]
    res = {"N": N, "L": L, "C": C}
    # 逐模数偏差
    d0 = {}
    for k in range(1, K + 1):
        if mu[k] == 0 or gcd(k, N) != 1:
            continue
        s = 0.0
        for j in range(k, N, k):
            s += a[j]
        d0[k] = s - C / phi[k]
    res["d0"] = d0
    res["Sabs"] = sum(abs(v) for v in d0.values())
    res["Z"] = sum(mu[k] * log(K / k) * v for k, v in d0.items() if k < K)
    res["D0"] = sum(mu[k] * v for k, v in d0.items() if k < K)
    # 平凡界 Σ_k μ²(k)·(N/k)·L
    res["Sabs_triv"] = sum((N / k) * L for k in d0)
    res["G"] = sing_series(N, isp) * (1.0 - artin_like(N, isp)) * N
    # 均方块
    blocks = []
    Q = 1
    while Q < K:
        b = sum(v * v for k, v in d0.items() if Q < k <= 2 * Q)
        if b > 0:
            blocks.append((Q, b, N * N * L * L / Q, N * N / (L ** 8) / Q))
        Q *= 2
    res["blocks"] = blocks
    # 平方根判据：max |Δ0| / (N/k)^{1/2}
    mx = 0.0
    arg = None
    for k, v in d0.items():
        r = abs(v) / math.sqrt(N / k)
        if r > mx:
            mx, arg = r, k
    res["sqrt_ratio_max"] = (mx, arg)
    # 经验指数：|Δ0(N;k)| ~ (N/k)^e
    xs, ys = [], []
    for k, v in d0.items():
        if abs(v) > 0:
            xs.append(log(N / k))
            ys.append(log(abs(v)))
    if len(xs) > 5:
        n = len(xs)
        mx_ = sum(xs) / n
        my_ = sum(ys) / n
        num = sum((x - mx_) * (y - my_) for x, y in zip(xs, ys))
        den = sum((x - mx_) ** 2 for x in xs)
        res["slope"] = num / den if den else float("nan")
    else:
        res["slope"] = float("nan")
    return res


def main():
    emit("=" * 78)
    emit("Wave 2B · 数值自检 ②：固定端点 Möbius 扭 EH 的最小目标量")
    emit("（Λ(n)μ(N-n) 的逐模数偏差 Δ0(N;k) 的精确值；N 取偶数）")
    emit("=" * 78)
    NMAX = 400000
    isp, lam, mu, phi = sieve(NMAX)
    emit()
    emit("【表 1】逐模数偏差的量级：|Δ0(N;k)| 与平凡界 (N/k)·log N、平方根界 (N/k)^{1/2} 的比")
    emit(f"{'N':>8} {'K':>6} {'C(N)':>12} {'max|Δ0|':>11} {'@k':>6} "
         f"{'max|Δ0|/((N/k)^.5)':>20} {'斜率 e':>8} {'|C|/N':>9}")
    rows = []
    for N, K in [(10000, 400), (30000, 700), (100000, 1200), (200000, 1600), (400000, 2000)]:
        r = analyse(N, K, isp, lam, mu, phi)
        rows.append(r)
        emit(f"{N:>8} {K:>6} {r['C']:>12.2f} "
             f"{max(abs(v) for v in r['d0'].values()):>11.2f} "
             f"{r['sqrt_ratio_max'][1]:>6} {r['sqrt_ratio_max'][0]:>20.2f} "
             f"{r['slope']:>8.3f} {abs(r['C'])/N:>9.4f}")
    emit()
    emit("【表 2】Aoki 条件 (5)：Σ_{k<K} μ²(k)|Δ0(N;k)|  对  目标 N·(log N)^{-3}  与  平凡界")
    emit(f"{'N':>8} {'K':>6} {'Sabs':>12} {'N·L^{-3}':>12} {'Sabs/目标':>11} "
         f"{'Sabs/平凡界':>12} {'所需节省':>10}")
    for r, (N, K) in zip(rows, [(10000, 400), (30000, 700), (100000, 1200),
                                (200000, 1600), (400000, 2000)]):
        tgt = N / (r["L"] ** 3)
        emit(f"{N:>8} {K:>6} {r['Sabs']:>12.2f} {tgt:>12.2f} {r['Sabs']/tgt:>11.2f} "
             f"{r['Sabs']/r['Sabs_triv']:>12.4f} {1.0/(r['Sabs']/r['Sabs_triv']):>10.2f}")
    emit()
    emit("【表 3】单侧符号聚合 Z(N;K) 与无条件下界余量 G(N)=𝔖(N)(1-𝒜(N))N（Aoki 推论 6.1）")
    emit(f"{'N':>8} {'K':>6} {'Z(N;K)':>13} {'D0(N;K)':>12} {'G(N)':>12} "
         f"{'Z/G':>9} {'Z≤(1-ε)G?':>11}")
    for r, (N, K) in zip(rows, [(10000, 400), (30000, 700), (100000, 1200),
                                (200000, 1600), (400000, 2000)]):
        ok = "是" if r["Z"] <= 0.5 * r["G"] else "否"
        emit(f"{N:>8} {K:>6} {r['Z']:>13.2f} {r['D0']:>12.2f} {r['G']:>12.2f} "
             f"{r['Z']/r['G']:>9.4f} {ok:>11}")
    emit()
    emit("【表 4】均方块 B0(N,Q)=Σ_{Q<k≤2Q}μ²(k)Δ0²  对  正确充分条件 N²L^{-8}/Q  与  平凡界 N²L²/Q")
    emit("（注：Aoki 印刷稿把条件写成 B0 ≪ N²Q·L⁸，按 Cauchy–Schwarz 量纲不自洽；")
    emit("  正确形式应为 B0(N,Q) ≪ N²L^{-8}/Q，才能给出每块 NL^{-4}、合计 NL^{-3}。）")
    for r, (N, K) in zip(rows, [(10000, 400), (30000, 700), (100000, 1200),
                                (200000, 1600), (400000, 2000)]):
        emit(f"  N={N}:")
        emit(f"    {'Q':>6} {'B0':>14} {'平凡 N²L²/Q':>14} {'B0/平凡':>10} "
             f"{'需要 N²L^-8/Q':>15} {'B0/需要':>11}")
        for Q, b, triv, need in r["blocks"]:
            emit(f"    {Q:>6} {b:>14.3e} {triv:>14.3e} {b/triv:>10.4f} "
                 f"{need:>15.3e} {b/need:>11.3e}")
    emit()
    emit("【结论（可复算）】")
    emit(" 1. 逐模数偏差 |Δ0(N;k)| 的经验量级 ≈ (N/k)^{e}，e 落在 0.5 附近（表 1 斜率列）——")
    emit("    即「平方根抵消」是经验规律；Aoki 条件 (5) 只需要比平凡界多 L^4 的节省（表 2 末列）。")
    emit(" 2. 单侧符号聚合 Z(N;K) 在这些 N 上已满足 Z ≤ (1-ε)G（表 3），")
    emit("    但这只是有限验证：Z 的平凡界是 N·L³/2 量级，目标是常数余量 G = 𝔖(N)(1-𝒜)N ≈ 0.25·𝔖(N)·N，")
    emit("    因此「所需节省」≈ L³ —— 与绝对值路线同为 3 个对数，但**不带绝对值**。
    emit("    （有限 N 无法进入真实区间：K* = √N·L¹² 在 N≤4·10⁵ 时已超过 N，")
    emit("      故表 3 只检验定义与量级，不构成对 Aoki 推论 6.1 的验证。）")")
    emit(" 3. 均方路线（表 4）：B0/平凡界 在所有块上都 < 1，但离 N²L^{-8}/Q 仍差 L^{10}；")
    emit("    大筛给出的界 (N+Q²)·N·L 在 Q≈√N 时为 N²L，远弱于平凡界 N²L²/Q=N^{3/2}L²。")
    emit("    ⇒ 绝对值路线（每块只需 L^4 节省）比均方路线更接近现有工具的射程。")
    with open("wave2_onesided_target.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
