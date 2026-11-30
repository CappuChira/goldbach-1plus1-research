#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 3 / T1 -- B13 far-product, long-left-step remainder: numerical stress test.

Pure standard library, exact rational arithmetic for the identities.

Parts
  A. Source-level check of the repo identity
        #{t in [1,n-1] : u | t, h | n-t}
            = rightInverseRamp(n,u,h) + rightInverseRamp(n,h,u)
              + d*( n/(u h) - 1/(2u) - 1/(2h) )                     (d = gcd(u,h) | n)
     (B13InnerLowFarShortLeftSaving.lean: full_progression_pair_count_eq_centered_ramps,
      symmetric_count_main_eq_unreduced, symmetric_low_residue_decomposes)
  B. Toy far-region sums with the true Type-I x Type-I / Type-II weights:
        S(n) = sum_{u,h} W(u) * lam(h) * atom(n,u,h)
     compared with the trivial sum of absolute values and with n.
  C. Exponent phase diagram of the Weil-row architecture in (lambda, mu, x):
        lambda = log u / log n, mu = log h / log n, x = log d0 / log n.
     Four scenarios:
        (S0) the proven lemma            (u <= n^{217/512}, product cap via rShort)
        (S1) thin band                    (u h <= 2 n^{513/512})
        (S2) generalised two-parameter scale lemma (true S*M*D^2, no product cap)
        (S3) square-root cancellation     (row bound (A S)^{1/2})
"""
from fractions import Fraction as Fr
from math import gcd, log
import random
import sys
import time

# ---------------------------------------------------------------------------
# A. exact modular-hyperbola discrepancy and the repo's ramp identity
# ---------------------------------------------------------------------------


def ramp(m, r):
    """ramp m r = (m-1)/(2m) - (r mod m)/m   (B13InnerLowFarShortLeftSaving.lean)"""
    return Fr(m - 1, 2 * m) - Fr(r % m, m)


def right_inverse_ramp(n, u, v):
    """rightInverseRamp n u v = ramp (v/d) ( (n/d) * gcdA (u/d) (v/d) - 1 ), d = gcd(u,v)."""
    d = gcd(u, v)
    g, h = u // d, v // d
    if h == 1:
        return Fr(0)
    inv = pow(g, -1, h)                 # gcdA g h mod h
    return ramp(h, (n // d) * inv - 1)


def count_crt(n, u, h):
    """#{t in [1,n-1] : u | t, h | n-t} by CRT (independent of the ramp formula)."""
    d = gcd(u, h)
    if n % d:
        return 0
    L = u * h // d
    # t = u s, u s = n (mod h)  ->  (u/d) s = n/d (mod h/d)
    g, hh = u // d, h // d
    if hh == 1:
        s0 = 0
    else:
        s0 = ((n // d) * pow(g, -1, hh)) % hh
    t0 = (u * s0) % L
    if t0 == 0:
        return (n - 1) // L
    if t0 > n - 1:
        return 0
    return (n - 1 - t0) // L + 1


def atom(n, u, h):
    """innerLowFarAtom n u h = count - gcd(u,h) n/(u h)   (exact Fraction)."""
    d = gcd(u, h)
    return Fr(count_crt(n, u, h)) - Fr(d * n, u * h)


def part_a(trials=4000, seed=20261129):
    rng = random.Random(seed)
    bad = 0
    maxdev = Fr(0)
    for _ in range(trials):
        n = rng.randrange(2, 200000, 2)
        u = rng.randrange(1, 3000)
        h = rng.randrange(1, 3000)
        d = gcd(u, h)
        if n % d:
            continue
        lhs = Fr(count_crt(n, u, h))
        rhs = (right_inverse_ramp(n, u, h) + right_inverse_ramp(n, h, u)
               + d * (Fr(n, u * h) - Fr(1, 2 * u) - Fr(1, 2 * h)))
        if lhs != rhs:
            bad += 1
        # the uncut atom lies in (-1,1) and its mean over the residue is 1/2
        a = atom(n, u, h)
        maxdev = max(maxdev, abs(a - Fr(1, 2)))
        assert -1 < a <= 1, (n, u, h, a)
    return bad, maxdev


# ---------------------------------------------------------------------------
# B. toy far-region sums
# ---------------------------------------------------------------------------


def sieve_spf(N):
    spf = list(range(N + 1))
    i = 2
    while i * i <= N:
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def mobius_table(N, spf):
    mu = [1] * (N + 1)
    mu[0] = 0
    for m in range(2, N + 1):
        p = spf[m]
        if m % (p * p) == 0:
            mu[m] = 0
        else:
            mu[m] = -mu[m // p]
    return mu


def factorise(m, spf):
    fs = []
    while m > 1:
        p = spf[m]
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        fs.append((p, e))
    return fs


def divisors_from_factors(fs):
    ds = [1]
    for p, e in fs:
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds


def left_weight(u, U, B1, PL, mu, spf, cache):
    """W(u) = sum_{d0 | u, U < d0 <= B1} W1(d0) * FPrime(PL, u/d0)
       W1(d0)      = sum_{d | d0, d > U} mu(d)
       FPrime(P,m) = sum_{p | m, p > P, m/p > P} mu(m/p) log p        (integers, log kept symbolic)"""
    if u in cache:
        return cache[u]
    fs = factorise(u, spf)
    ds = divisors_from_factors(fs)
    tot = 0.0
    for d0 in ds:
        if not (U < d0 <= B1):
            continue
        w1 = sum(mu[d] for d in divisors_from_factors(factorise(d0, spf)) if d > U)
        if w1 == 0:
            continue
        m = u // d0
        fprime = 0.0
        for p, e in factorise(m, spf):
            if p > PL and m // p > PL:
                fprime += mu[m // p] * log(p)
        tot += w1 * fprime
    cache[u] = tot
    return tot


def right_items(n, spf, mu):
    """longLow-like right steps h = q*b, q prime <= U, q not | n,
       b in (n^{111/256}, n^{33/64}], h > stepCap = n^{127/256}; weight -mu(b)."""
    U = max(5, int(n ** (1 / 16)))          # toy floor: n^{1/16} < 3 for n < 4.3e7
    lo = n ** (111 / 256)
    hi = n ** (33 / 64)
    stepcap = n ** (127 / 256)
    items = []
    q = 2
    while q <= max(U, 2):
        if all(q % p for p in range(2, int(q ** 0.5) + 1)):
            if n % q:
                b0 = max(int(lo) + 1, int(stepcap / q) + 1, 2)
                for b in range(b0, int(hi) + 1):
                    if mu[b]:
                        items.append((q * b, -mu[b]))
        q += 1
    return items


def part_b(ns):
    rows = []
    for n in ns:
        t0 = time.time()
        spf = sieve_spf(int(n ** 0.67) + 10)
        mu = mobius_table(len(spf) - 1, spf)
        U = max(5, int(n ** (1 / 16)))      # toy floor, see right_items
        B1 = max(3 * U, int(n ** (1 / 4)))
        PL = max(1, int(n ** (1 / 96)))
        ulo = n ** (27 / 64)
        uhi = n ** (511 / 768)
        hlo = n ** (127 / 256)
        hhi = n ** (37 / 64)
        prod = 2 * n ** (1 + 3 / 8192)
        items = right_items(n, spf, mu)
        cache = {}
        S = Fr(0)
        T = Fr(0)
        pairs = 0
        for (h, lam) in items:
            if not (hlo < h <= hhi):
                continue
            for u in range(int(ulo) + 1, int(uhi) + 1):
                if u * h <= prod:
                    continue
                d = gcd(u, h)
                if n % d or d > max(1, int(n ** (1 / 16))):
                    continue
                w = left_weight(u, U, B1, PL, mu, spf, cache)
                if w == 0:
                    continue
                a = atom(n, u, h)
                S += w * lam * a
                T += abs(w * lam * a)
                pairs += 1
        rows.append((n, pairs, S, T, time.time() - t0))
    return rows


# ---------------------------------------------------------------------------
# C. exponent phase diagram
# ---------------------------------------------------------------------------

LAM_LO, LAM_HI = 27 / 64, 511 / 768          # u-range in the far region
MU_LO, MU_HI = 127 / 256, 37 / 64            # h-range (stepCap, U*K)
PROD_LO = 1 + 3 / 8192                       # u h > 2 n^{1+3/8192}
PROD_HI = 1 + 1 / 512                        # thin band cap  u h <= 2 n^{513/512}
XBLOCKS = [k / 256 - 1 / 4096 for k in range(16, 64)]
EPS_A = 17 / 4096
EPS_G = 1 / 8192


def keep_low(mu, lam):
    """keepLow excludes (mu in (515/1024, 133/256]] and (133/256, 535/1024]] when lam <= 21/32."""
    if lam <= 21 / 32:
        if 515 / 1024 < mu <= 535 / 1024:
            return False
    return True


def row_exponents(lam, mu, x, generalised):
    """Exponents of the two Weil-row terms for the first ramp (modulus M = h/g).

    S = n^{lam-x} (cofactor cap), A = n^{x+EPS_A}, M = n^{mu}, G = n^{1/2048}.
    Returns (diag, off) of  M*D*(S sqrt A + A sqrt S (M G)^{1/4})  with S*M*D^2 = n^{rho},
    rho = 1 + 1/512 - x  (capped, thin band) or rho = lam + mu - x (generalised).
    The factor M*D = h is exactly the normalisation of the window lemma, so the row
    bound is  n^{max(diag,off)} / h  and the h-sum costs only log factors."""
    if generalised:
        rho = lam + mu - x
    else:
        rho = 1 + 1 / 512 - x
    diag = rho + (x + EPS_A) / 2
    off = (x + EPS_A) + rho / 2 + 3 * mu / 4 + EPS_G
    return diag, off


def block_split_exponents(lam, mu, x):
    """S > M case (lam - x > mu): split the cofactor interval into S/M blocks.
    bound = M*D*X*(Q sqrt A + A sqrt Q (M G)^{1/4}),  X = S/M, Q = M."""
    diag = (lam - x) + mu + (x + EPS_A) / 2
    off = (lam - x) + (x + EPS_A) + 3 * mu / 4 + EPS_G
    return diag, off


def second_ramp_exponents(lam, qcut):
    """Second ramp: modulus M = u = n^{lam}, a = q in (n^{qcut}, n^{1/16}] (A = n^{1/16}),
    b in [1, n^{37/64 - qcut}].  Bound  M*D*X*(Q sqrt A + A sqrt Q (M G)^{1/4})."""
    s_exp = 37 / 64 - qcut
    A = 1 / 16
    if s_exp <= lam:                      # S <= M
        diag = lam + s_exp + A / 2
        off = A + (s_exp + lam) / 2 + 3 * lam / 4 + EPS_G
    else:                                 # S > M : X = S/M, Q = M
        diag = s_exp + lam + A / 2
        off = s_exp + A + 3 * lam / 4 + EPS_G
    return diag, off


def scenario(lam, mu, x):
    """scenario -> total exponent of the far-region contribution (must be < 1 for o(n))."""
    out = {}
    # S0: proven lemma  (u <= n^{217/512}, product cap derived from rShort)
    if lam <= 217 / 512 and lam + mu <= PROD_HI:
        d, o = row_exponents(lam, mu, x, generalised=False)
        out['S0'] = max(d, o)
    # S1: thin band (u h <= 2 n^{513/512}), first ramp, any lam
    if lam + mu <= PROD_HI:
        d, o = row_exponents(lam, mu, x, generalised=False)
        out['S1'] = max(d, o)
    # S2: generalised two-parameter scale lemma, first ramp, no product cap
    if lam - x <= mu:
        d, o = row_exponents(lam, mu, x, generalised=True)
    else:
        d, o = block_split_exponents(lam, mu, x)
    out['S2'] = max(d, o)
    # S2b: second ramp (modulus u) with q-cut n^{1/24} resp. n^{1/16}
    d, o = second_ramp_exponents(lam, 1 / 24)
    out['S2b'] = max(d, o)
    d, o = second_ramp_exponents(lam, 1 / 16)
    out['S2c'] = max(d, o)
    # S4: two-ramp architecture, generalised: needs BOTH ramps
    if 'S2' in out and 'S2c' in out:
        out['S4'] = max(out['S2'], out['S2c'])
    # S3: square-root cancellation in the bilinear sawtooth-Kloosterman sum
    out['S3'] = lam / 2
    return out


def part_c():
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * i / 48 for i in range(1, 49)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * i / 32 for i in range(1, 33)]
    stats = {k: [0, 0] for k in ('S0', 'S1', 'S2', 'S2b', 'S2c', 'S4', 'S3')}
    cover = {k: {} for k in ('S1', 'S2', 'S2c', 'S4', 'S3')}
    best = {}
    for lam in lam_grid:
        for mu in mu_grid:
            if lam + mu <= PROD_LO or not keep_low(mu, lam):
                continue
            for x in XBLOCKS:
                sc = scenario(lam, mu, x)
                for k, v in sc.items():
                    stats[k][0] += 1
                    if v < 1:
                        stats[k][1] += 1
                        cover.setdefault(k, {}).setdefault(round(mu, 4), 0.0)
                        cover[k][round(mu, 4)] = max(cover[k][round(mu, 4)], lam)
                    if k not in best or v < best[k][0]:
                        best[k] = (v, lam, mu, x)
    return stats, best, cover


def ascii_map(key):
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * i / 24 for i in range(1, 25)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * i / 16 for i in range(1, 17)]
    lines = []
    lines.append("    mu \\ lam " + "".join(f"{lam:5.3f} " for lam in lam_grid[::3]))
    for mu in reversed(mu_grid):
        row = f"    {mu:6.4f}  "
        for lam in lam_grid:
            if lam + mu <= PROD_LO or not keep_low(mu, lam):
                row += "  .   "
                continue
            vals = [scenario(lam, mu, x)[key] for x in XBLOCKS if key in scenario(lam, mu, x)]
            if not vals:
                row += "  -   "
            elif min(vals) < 1:
                row += f" {min(vals):5.3f}"
            else:
                row += f" {min(vals):5.3f}"
        lines.append(row)
    return "\n".join(lines)


def main():
    print("=" * 78)
    print("Wave 3 / T1 : B13 far product, long left step -- numerical stress test")
    print("=" * 78)
    bad, maxdev = part_a()
    print("[A] ramp identity  #{t: u|t, h|n-t} = ramps + main   :",
          f"{'OK' if bad == 0 else 'FAIL'}  ({bad} mismatches / 4000 trials)")
    print(f"    uncut atom in (-1,1]; max |atom - 1/2| = {float(maxdev):.4f}")
    print()
    print("[B] toy far-region sums (true Type-IxI / Type-II weights, gcd | n)")
    print(f"    {'n':>9} {'pairs':>9} {'|S|':>12} {'sum|.|':>12} {'|S|/n':>10} {'cancel':>9} {'sec':>6}")
    ns = [1000, 10000, 100000, 1000000]
    if "--quick" in sys.argv:
        ns = ns[:3]
    for (n, pairs, S, T, sec) in part_b(ns):
        print(f"    {n:9d} {pairs:9d} {float(abs(S)):12.4f} {float(T):12.4f} "
              f"{float(abs(S)) / n:10.5f} {float(T / abs(S)) if S else 0:9.2f} {sec:6.1f}")
    print()
    print("[C] exponent phase diagram (best block x per cell; '.' = outside far region)")
    stats, best, cover = part_c()
    for k in ('S0', 'S1', 'S2', 'S2b', 'S2c', 'S4', 'S3'):
        tot, ok = stats[k]
        b = best.get(k)
        if b is None:
            print(f"    {k}: feasible {ok}/{tot} cells  (no cell on the grid)")
        else:
            print(f"    {k}: feasible {ok}/{tot} cells  best exponent {b[0]:.4f} "
                  f"at (lam,mu,x)=({b[1]:.4f},{b[2]:.4f},{b[3]:.4f})")
    print()
    print("    largest lambda covered (exponent < 1) per mu:")
    for k in ('S1', 'S2', 'S2c', 'S4', 'S3'):
        row = cover.get(k, {})
        items = sorted(row.items())
        print(f"    {k:4s} " + "  ".join(f"mu={m:.4f}:{l:.3f}" for m, l in items[::4]))
    print()
    print("    S2 map (generalised first ramp, indicator kernel):")
    print(ascii_map('S2'))
    print()
    print("    S2c map (second ramp, modulus u, q-cut n^{1/16}):")
    print(ascii_map('S2c'))
    print()
    print("    S3 map (square-root cancellation):")
    print(ascii_map('S3'))


if __name__ == '__main__':
    main()
