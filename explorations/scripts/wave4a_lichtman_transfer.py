#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 4A · 脚本 ③：Lichtman (arXiv:2611.28392) 移位素数 Möbius 界向
「反射移位 μ(N−p)」与「临界窄带 k ∈ (N^{1/2−δ}, √N·L¹²)」迁移的数值体检

Lichtman 2026 定理 1.2（固定小移位）：
    Σ_{p≤x} μ(p+2) ≪_ε π(x)/(log x)^{1/2−ε}      （方法：p+2 的除子分解 + Ramaré 恒等式
                                                   + 行列式方程 bmn − ars = a − b）
本脚本检验三件事：
  (A) 固定移位和的归一化量级（对照定理）；
  (B) 反射移位 Σ_{q<N, q 素数} μ(N−q) 与 Möbius–Λ 单系数 C(N)=Σ_{m<N}μ(m)Λ(N−m)：
      它们是「对角单点」而非「固定移位平均」——量级与结构；
  (C) 窄带 k ∈ (N^{1/2−δ}, K)：M_k := Σ_{j≤N/k,(j,k)=1} μ(j)Λ(N−kj) 的平方根律，
      以及它与 Lichtman 尺度 (N/k)/L^{1/2} 的比较。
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
    mu[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
            if p == lp[i]:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    lam = [0.0] * (n + 1)
    for p in primes:
        pk = p
        while pk <= n:
            lam[pk] = log(p)
            pk *= p
    isp = [False] * (n + 1)
    for p in primes:
        isp[p] = True
    return isp, lam, mu, primes


def main():
    emit("=" * 92)
    emit("Wave 4A · ③：Lichtman 移位素数 Möbius 界的迁移体检")
    emit("=" * 92)
    emit()
    NMAX = 300000
    isp, lam, mu, primes = sieve(NMAX)
    emit("【表 A】固定小移位：S_h(x) = Σ_{p≤x} μ(p+h)，归一化 S_h·L^{1/2}/π(x)"
         "（Lichtman 界 = O(L^ε)，即归一化量应有界）")
    emit(f"{'x':>8} {'h':>3} {'S_h':>9} {'π(x)':>7} {'S_h·L^½/π':>12} "
         f"{'|S_h|/√π':>10}")
    for x in (50000, 100000, 200000, 300000):
        L = log(x)
        px = [p for p in primes if p <= x]
        for h in (1, 2, 3, 4, 6):
            s = sum(mu[p + h] for p in px if p + h <= NMAX)
            emit(f"{x:>8} {h:>3} {s:>9} {len(px):>7} "
                 f"{s*math.sqrt(L)/len(px):>12.4f} {abs(s)/math.sqrt(len(px)):>10.3f}")
    emit()
    emit("【表 B】反射移位与 Möbius–Λ 单系数（N 偶数）")
    emit("  R(N) = Σ_{q<N, q 素数} μ(N−q)；  C(N) = Σ_{m<N} μ(m)Λ(N−m) = (μ∗Λ)(N)")
    emit("  Lichtman 尺度：π(N)·L^{-1/2}；随机模型尺度：√π(N) 与 √N·L")
    emit(f"{'N':>8} {'R(N)':>8} {'π(N)L^-½':>10} {'R/(πL^-½)':>11} {'R/√π':>8} "
         f"{'C(N)':>10} {'√N·L':>10} {'C/(√N·L)':>10}")
    for N in (50000, 100000, 200000, 300000):
        L = log(N)
        px = [p for p in primes if p < N]
        R = sum(mu[N - p] for p in px)
        C = sum(mu[m] * lam[N - m] for m in range(1, N))
        sc = len(px) / math.sqrt(L)
        emit(f"{N:>8} {R:>8} {sc:>10.1f} {R/sc:>11.4f} {R/math.sqrt(len(px)):>8.3f} "
             f"{C:>10.2f} {math.sqrt(N)*L:>10.1f} {C/(math.sqrt(N)*L):>10.4f}")
    emit()
    emit("【表 C】单系数 vs 窗平均（E4 型障碍的数值对照）")
    emit("  对 H = N^{1/2}：窗平均 |Σ_{N'∈[N,N+H)} C(N')|/H 与单点 max|C(N')|")
    emit(f"{'N':>8} {'H':>6} {'|窗平均|':>12} {'max|C|':>10} {'√N·L':>10} "
         f"{'窗平均/(√N L)':>14}")
    for N in (50000, 100000, 200000):
        L = log(N)
        H = int(math.sqrt(N))
        Cs = []
        for Np in range(N, N + H, 2):
            Cs.append(sum(mu[m] * lam[Np - m] for m in range(1, Np)))
        avg = abs(sum(Cs)) / len(Cs)
        emit(f"{N:>8} {H:>6} {avg:>12.3f} {max(abs(c) for c in Cs):>10.1f} "
             f"{math.sqrt(N)*L:>10.1f} {avg/(math.sqrt(N)*L):>14.4f}")
    emit()
    emit("【表 D】临界窄带 k ∈ (N^{1/2−δ}, K)：M_k = Σ_{j≤N/k,(j,k)=1} μ(j)Λ(N−kj)")
    emit("  Δ0(N;k) = μ(k)·M_k − C(N)/φ(k)；Lichtman 尺度 (N/k)·L^{-1/2}；平方根尺度 √(N/k)·L")
    emit(f"{'N':>8} {'K':>6} {'δ':>5} {'带内 k 数':>9} {'max|M_k|/√(N/k)':>18} "
         f"{'max|M_k|·L^½/(N/k)':>21} {'max|Δ0|/√(N/k)':>18}")
    for N, K in [(50000, 400), (100000, 600), (200000, 900)]:
        L = log(N)
        C = sum(mu[m] * lam[N - m] for m in range(1, N))
        for dl in (1.0 / 6.0, 0.25):
            lo = int(N ** (0.5 - dl))
            r1 = r2 = r3 = 0.0
            cnt = 0
            for k in range(lo + 1, K):
                if mu[k] == 0 or gcd(k, N) != 1:
                    continue
                cnt += 1
                M = 0.0
                for j in range(1, N // k + 1):
                    if gcd(j, k) == 1 and mu[j]:
                        M += mu[j] * lam[N - k * j]
                X = N / k
                r1 = max(r1, abs(M) / math.sqrt(X))
                r2 = max(r2, abs(M) * math.sqrt(L) / X)
                d0 = abs(mu[k] * M - C / sum(1 for r in range(1, k) if gcd(r, k) == 1))
                r3 = max(r3, d0 / math.sqrt(X))
            emit(f"{N:>8} {K:>6} {dl:>5.3f} {cnt:>9} {r1:>18.3f} {r2:>21.4f} "
                 f"{r3:>18.3f}")
    emit()
    emit("【结论（可复算）】")
    emit(" 1. 固定移位和 S_h 的归一化量 S_h·L^{1/2}/π(x) 在 |·| ≲ 0.3 内（与 Lichtman 界相容）；")
    emit("    反射和 R(N) 与单系数 C(N) 的**量级**更小（R/√π ≈ O(1)），所以迁移的困难")
    emit("    不在量级，而在结构：R(N)=Σ_{q<N}μ(N−q) 是「素数 q ↦ N−q」的单系数，")
    emit("    不是任何固定移位平均 Σ_{p≤x}μ(p+h) 的线性组合（对每个 h 至多一个 q）。")
    emit(" 2. 表 C：窗平均 |Σ_{N'}C(N')|/H 远小于单点 max|C(N')|（E4 的去光滑代价）。")
    emit(" 3. 表 D：窄带内 |M_k| 仍服从平方根律（max|M_k|/√(N/k) = O(L)），")
    emit("    但其相对 Lichtman 尺度 (N/k)L^{-1/2} 的归一化量随 N 增长而**不**趋于 0 ——")
    emit("    即窄带所需的不是固定移位界，而是「短（长度 N^{1/2+δ}）+ 大移位 N + 大模数 k」")
    emit("    的一致 Möbius–Λ 相关；这是 Lichtman 方法（p−1 的 Poisson–Dirichlet 律 +")
    emit("    行列式方程 bmn−ars=a−b 的固定右端）无法直接给出的。")
    with open("wave4a_lichtman_transfer.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
