#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 3 / T2 -- central Goldbach exceptional set: numerical stress test.

H(n) = #{p <= n : p prime, n-p prime, n <= 3p, 3p <= 2n}      (goldbach-work,
       BeaumontCentralGapDensity.lean:10714)   i.e. p, n-p in [n/3, 2n/3].

Parts
  A. source-level identities for H(n) (two-sided window, p=q correction, and the
     block lower bound  H(n) >= #{p,q in I_j : p+q = n}  used by lemma T2-L1)
  B. empirical central / full exceptional sets and the major-arc margin
  C. fourth-moment route: for each geometric block j,
        R_j(n)     = sum_{p,q in I_j, p+q=n} log p log q
        major_j(n) = S(n) * |[a_j,b_j] cap [n-b_j, n-a_j]|          (idealised major arcs)
        minor_j(n) = R_j(n) - major_j(n)
     and the Bessel bound   #{n in block : R_j(n) = 0} <= sum |minor_j|^2 / (min major_j)^2.
     The same for the unrestricted problem (one convolution) as a control.
"""
from math import log, sqrt
import cmath
import sys
import time


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def singular_series(n, C2):
    """S(n) = 2 C2 prod_{p|n, p>2} (p-1)/(p-2) for even n."""
    if n % 2:
        return 0.0
    m = n // 2
    f = 1.0
    p = 3
    while p * p <= m:
        if m % p == 0:
            f *= (p - 1) / (p - 2)
            while m % p == 0:
                m //= p
        p += 2
    if m > 2:
        f *= (m - 1) / (m - 2)
    return 2 * C2 * f


def H_central(n, isprime):
    """H(n) as in the Lean source (both primes in [n/3, 2n/3])."""
    c = 0
    for p in range(2, n + 1):
        if isprime[p] and isprime[n - p] and n <= 3 * p and 3 * p <= 2 * n:
            c += 1
    return c



def blocks(X, K):
    """geometric blocks [X r^j, X r^{j+1}) with r = 1 + 1/K and the common
    summand interval  I_j = [X r^{j+1}/3, 2 X r^j / 3]."""
    r = 1 + 1 / K
    out = []
    j = 0
    lo = X
    while lo < 2 * X:
        hi = lo * r
        a = int(X * r ** (j + 1) / 3)
        b = int(2 * X * r ** j / 3)
        if b > a:
            out.append((lo, min(hi, 2 * X), a, b))
        lo = hi
        j += 1
    return out


def fft(a):
    n = len(a)
    if n == 1:
        return a
    even = fft(a[0::2])
    odd = fft(a[1::2])
    t = [cmath.exp(-2j * cmath.pi * k / n) * odd[k] for k in range(n // 2)]
    return [even[k] + t[k] for k in range(n // 2)] + [even[k] - t[k] for k in range(n // 2)]


def ifft(a):
    n = len(a)
    return [x.conjugate() for x in fft([x.conjugate() for x in a])]


def convolution(w, size):
    n = 1
    while n < size:
        n *= 2
    a = [complex(x) for x in w] + [0j] * (n - len(w))
    fa = fft(a)
    c = ifft([x * x for x in fa])
    return [x.real / n for x in c]


def part_a(X, K, isprime, primes):
    bad_id = 0
    bad_block = 0
    blks = blocks(X, K)
    for n in range(X, 2 * X + 1, 2):
        H = H_central(n, isprime)
        R = sum(1 for p in primes if p <= n and isprime[n - p])
        low = sum(1 for p in primes if p < n / 3 and isprime[n - p])
        # H = R - 2*#{p < n/3}   (p = n/2 is counted once on both sides)
        if H != R - 2 * low:
            bad_id += 1
        for (lo, hi, a, b) in blks:
            if lo <= n < hi:
                cnt = sum(1 for p in primes if a <= p <= b and a <= n - p <= b and isprime[p] and isprime[n - p])
                if cnt > H:
                    bad_block += 1
    return bad_id, bad_block, len(blks)


def part_b(Xs, isprime, primes, C2):
    """log-weighted central / full representation counts and the idealised
    major-arc main terms  S(n) n/3  (central)  and  S(n) n  (full)."""
    rows = []
    lim = 2 * max(Xs)
    pr = [p for p in primes if p <= lim]
    lg = {p: log(p) for p in pr}
    for X in Xs:
        ec = ef = 0
        minH = 10 ** 9
        maxrel_c = 0.0
        maxrel_f = 0.0
        minmarg_c = 10 ** 9
        for n in range(X, 2 * X + 1, 2):
            S = singular_series(n, C2)
            H = 0.0
            Hc = 0
            R = 0.0
            Rc = 0
            for p in pr:
                if p > n:
                    break
                q = n - p
                if q < 2 or not isprime[q]:
                    continue
                w = lg[p] * lg[q]
                R += w
                Rc += 1
                if n <= 3 * p and 3 * p <= 2 * n:
                    H += w
                    Hc += 1
            minH = min(minH, Hc)
            if Hc == 0:
                ec += 1
            if Rc == 0:
                ef += 1
            maj_c = S * n / 3
            maj_f = S * n
            if maj_c > 0:
                maxrel_c = max(maxrel_c, abs(H - maj_c) / maj_c)
                minmarg_c = min(minmarg_c, H / maj_c)
            if maj_f > 0:
                maxrel_f = max(maxrel_f, abs(R - maj_f) / maj_f)
        rows.append((X, ec, ef, minH, maxrel_c, maxrel_f, minmarg_c))
    return rows


def part_c(X, K, isprime, primes, C2):
    blks = blocks(X, K)
    out = []
    for (lo, hi, a, b) in blks:
        lo, hi = int(lo), int(hi)
        pl = [p for p in primes if a <= p <= b]
        lg = {p: log(p) for p in pl}
        R = {}
        for p in pl:
            for q in pl:
                n = p + q
                if lo <= n < hi:
                    R[n] = R.get(n, 0.0) + lg[p] * lg[q]
        m4 = 0.0
        zeros = 0
        minmajor = None
        maxrel = 0.0
        for n in range(lo, hi):
            if n % 2:
                continue
            S = singular_series(n, C2)
            meas = min(b, n - a) - max(a, n - b)
            major = S * max(meas, 0)
            r = R.get(n, 0.0)
            minor = r - major
            if r == 0.0:
                zeros += 1
            if major > 0:
                minmajor = major if minmajor is None else min(minmajor, major)
                maxrel = max(maxrel, abs(minor) / major)
            m4 += minor * minor
        out.append((lo, hi, a, b, len(pl), zeros, m4, minmajor, maxrel))
    return out


def main():
    t0 = time.time()
    print("=" * 78)
    print("Wave 3 / T2 : central Goldbach exceptional set -- numerical stress test")
    print("=" * 78)
    XMAX = 20000 if "--quick" not in sys.argv else 4000
    primes = primes_upto(2 * XMAX + 10)
    isprime = bytearray(2 * XMAX + 11)
    for p in primes:
        isprime[p] = 1
    C2 = 1.0
    for p in primes:
        if p > 2:
            C2 *= 1 - 1 / (p - 1) ** 2
    print(f"C2 = prod_{{p>2}} (1 - 1/(p-1)^2) = {C2:.6f}   (tail ~ 1 + O(1/(X log X)))")
    K = 8
    X = XMAX // 5
    bad_id, bad_block, nb = part_a(X, K, isprime, primes)
    print(f"[A] X={X}, K={K}: identity H = R - 2*#{{p<n/3}} - [n/2 prime]: "
          f"{'OK' if bad_id == 0 else 'FAIL'} ({bad_id} bad);  block lower bound: "
          f"{'OK' if bad_block == 0 else 'FAIL'} ({bad_block} bad, {nb} blocks)")
    print()
    print("[B] empirical exceptional sets and major-arc margin")
    print(f"    {'X':>7} {'E_c':>5} {'E':>5} {'min H':>7} {'max|m_c|/maj_c':>16} {'max|m_f|/maj_f':>16} {'min H/maj_c':>13}")
    ladder = [XMAX // 8, XMAX // 4, XMAX // 2, XMAX]
    for (X, ec, ef, minH, mrc, mrf, mmc) in part_b(ladder, isprime, primes, C2):
        print(f"    {X:7d} {ec:5d} {ef:5d} {minH:7d} {mrc:16.3f} {mrf:16.3f} {mmc:13.3f}")
    print()
    print("[C] fourth-moment route, block version (K=8)")
    for X in (XMAX // 5, XMAX // 2, XMAX):
        rows = part_c(X, K, isprime, primes, C2)
        tot4 = sum(r[6] for r in rows)
        zeros = sum(r[5] for r in rows)
        minmaj = min(r[7] for r in rows if r[7])
        maxrel = max(r[8] for r in rows)
        print(f"    X={X:6d}: blocks={len(rows):2d}  actual zeros={zeros:3d}  "
              f"sum|minor|^2={tot4:12.3e}  min major={minmaj:10.2f}  "
              f"Bessel bound={tot4 / minmaj ** 2:10.3e}  max|minor|/major={maxrel:.3f}")
    print()
    # control: unrestricted problem via one convolution
    print("[C'] unrestricted control (single convolution, FFT)")
    for X in (XMAX // 5, XMAX // 2, XMAX):
        w = [0.0] * (2 * X + 1)
        for p in primes:
            if p <= 2 * X:
                w[p] = log(p)
        R = convolution(w, 4 * X + 2)
        m4 = 0.0
        zeros = 0
        minmaj = None
        for n in range(X, 2 * X + 1, 2):
            S = singular_series(n, C2)
            major = S * n
            minor = R[n] - major
            if R[n] == 0.0:
                zeros += 1
            minmaj = major if minmaj is None else min(minmaj, major)
            m4 += minor * minor
        print(f"    X={X:6d}: zeros={zeros:3d}  sum|minor|^2={m4:12.3e}  "
              f"min major={minmaj:10.2f}  Bessel bound={m4 / minmaj ** 2:10.3e}")
    print(f"\n({time.time() - t0:.1f}s)")


if __name__ == '__main__':
    main()
