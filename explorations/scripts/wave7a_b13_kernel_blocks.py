#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave7a_b13_kernel_blocks.py -- Wave 7A / experiment A, finite-scale check.

Toy realisation of the B13 far-product remainder at small n, to test the frequency-block
model used in wave7a_kloosterman_b13.py:

    atom(g,h) = 1_{r <= X} - X/h',   r = z (g')^{-1} mod h',  z = n/d,  X = n/g,  d = gcd(g,h),
    atom      = sum_{k != 0} c_k(h') e(k r / h'),   |c_k| <= min(X/h', 1/(2|k|)),

  * trivial size of the block k ~ K:   G * H * sum_{k ~ K} |c_k|   (l^1)  =  n^{min(1+kappa, lam+mu)}
  * crossover:  K_0 ~ h' g / n = n^{lam+mu-1}   (the block whose index k*n equals M*N)
  * the index of the block k ~ K is k*n;  the 2026 bounds need k*n << G*H.

For a sample of admissible (g, h) pairs the script prints, per dyadic block of reduced
frequencies, the l^1 mass of the coefficients, the signed block sum, and the share of the
total l^1 mass.  Pure standard library.  This is finite-scale evidence for the mass profile,
not a proof.
"""
from math import gcd, isqrt, log
from cmath import exp, pi


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def mobius_table(n):
    spf = [0] * (n + 1)
    for i in range(2, n + 1):
        if spf[i] == 0:
            for j in range(i, n + 1, i):
                if spf[j] == 0:
                    spf[j] = i
    mu = [1] * (n + 1)
    for i in range(2, n + 1):
        p = spf[i]
        mu[i] = -mu[i // p] if (i // p) % p else 0
    return mu


def admissible(n, G, H, qmax, gstride, hstride):
    primes = [p for p in primes_upto(qmax) if n % p]
    mu_tab = mobius_table(H + 1)
    hs = []
    for q in primes:
        for b in range(max(1, H // (2 * q) + 1), H // q + 1, hstride):
            hs.append((b * q, -mu_tab[b] * log(q)))
    out = []
    for g in range(G // 2 + 1, G + 1, gstride):
        if gcd(g, n) != 1:
            continue
        for h, lam_h in hs:
            if gcd(g, h) != 1 or g * h <= 2 * n:
                continue
            X = n // g
            if 2 * X >= h:
                continue
            r = (n * pow(g, -1, h)) % h
            out.append((g, h, X, r, lam_h))
    return out


def run(n, lam, mu, qmax, gstride, hstride):
    G = int(n ** lam)
    H = int(n ** mu)
    pairs = admissible(n, G, H, qmax, gstride, hstride)
    if not pairs:
        print("  no admissible pairs")
        return
    blocks = {}
    tot_l1 = 0.0
    k0s = []
    for (g, h, X, r, lam_h) in pairs:
        k0s.append(h * g / n)
        for k in range(1, h // 2 + 1):
            ang = -2j * pi * k / h
            ck = (1 - exp(ang * X)) / (1 - exp(ang)) / h
            term = ck * exp(2j * pi * k * r / h)
            blk = 1 << (k.bit_length() - 1)
            e = blocks.setdefault(blk, [0.0, 0j, 0])
            e[0] += abs(term) * abs(lam_h)
            e[1] += term * lam_h
            e[2] += 1
            tot_l1 += abs(term) * abs(lam_h)
    K0 = sum(k0s) / len(k0s)
    print(f"  n={n}: G={G}, H={H}, {len(pairs)} sampled (g,h) pairs, mean crossover K_0 = h g/n = {K0:.1f}")
    print(f"    {'block K':>9s} {'#freqs':>7s} {'sum|term|':>13s} {'|signed sum|':>13s} {'share l1':>9s} "
          f"{'K/K_0':>7s} {'index k*n':>11s}")
    for blk in sorted(blocks):
        l1, s, cnt = blocks[blk]
        print(f"    {blk:9d} {cnt:7d} {l1:13.3f} {abs(s):13.3f} {l1 / tot_l1:9.3f} {blk / K0:7.2f} "
              f"{blk * n:11.3g}")
    tot = sum(blocks[b][1] for b in blocks)
    print(f"    total signed remainder over the sample = {abs(tot):.3f};  sum of |terms| = {tot_l1:.3f};  "
          f"cancellation ratio {tot_l1 / abs(tot) if tot else 0:.1f}")
    print(f"    (the block with K = K_0 has index k*n = G*H = {G * H:.3g}; blocks above it have index > G*H)")


def main():
    print("=" * 100)
    print("Wave 7A / A : finite-scale check of the B13 frequency-block model")
    print("=" * 100)
    for n, lam, mu, qmax, gs, hs in ((10 ** 6, 0.6, 0.5, 3, 37, 7), (10 ** 7, 0.6, 0.5, 4, 151, 23)):
        print(f"\n  lambda = {lam}, mu = {mu}  (far region g h > 2 n)")
        run(n, lam, mu, qmax, gs, hs)


if __name__ == "__main__":
    main()
