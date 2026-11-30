#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ADG -- Anti-Diagonal Gowers diagnostic (Track B, tool TB-3).

Measures, in finite models Z/mZ, the quantities that decide whether
Gowers-norm / structure-randomness machinery can say anything about the
*binary* Goldbach problem.

Facts checked here (all exact integer arithmetic, no floating point except
for the final printing):

(1) circle-method identity.  For f = 1_P (primes in [0,m)) and
    R(n) = sum_x f(x) f(n-x),
        R(n) = (1/m) sum_k fhat(k)^2 e(-kn/m),
    i.e. the "anti-diagonal signed statistic" *is* the circle-method
    integral: Gowers norms (unsigned) cannot see it.

(2) U^2 Goldbach criterion (proved in TRACK_B_NEW_TOOLS.md, Prop. ADG-1).
    Write f = fbar + g.  Then  f*f(n) = m fbar^2 + (g*g)(n)  and, with
    ||g||_{U^2}^4 = m^{-3} sum_k |ghat(k)|^4,
        |(g*g)(n)| <= (1/m) sum_k |ghat(k)|^2 <= (1/m) m^2 ||g||_{U^2}^2 = m ||g||_{U^2}^2 ,
    so  min_n (f*f)(n) >= m fbar^2 - m ||g||_{U^2}^2 .
    The criterion is non-vacuous iff ||g||_{U^2} < fbar, and the exceptional
    set obeys  #{n : (f*f)(n) = 0} <= ||g||_{U^2}^4 / fbar^4 .

(3) For the primes the criterion fails by a *constant factor*: the major arcs
    alone (frequencies k ~ a m / q, q <= Q) contribute
        ||g||_{U^2}^4  >=  (sum_{q<=Q} phi(q)^{-3}) * m / log^4 m ,
    while the threshold is fbar^4 = 1 / log^4 m.  Since
    sum_{q>=1} phi(q)^{-3} = 1 + 1 + 1/4 + 1/4 + 1/16 + ... > 2,
    the deficit is a factor > c_Q * m in the fourth power (m^{1/4} in the
    norm) no matter how the minor arcs behave.

(4) Liouville parity dictionary.  lambda = (-1)^Omega is (conjecturally)
    U^k-uniform for every k (Chowla); the primes are not.  Sieve weights are
    blind exactly to U^k-uniform functions, which is the parity barrier; and
    1_P is U^2-non-uniform only because of the major arcs.  The script prints
    ||lambda - lambdabar||_{U^2} and ||1_P - fbar||_{U^2} side by side, and the
    two-point correlations  sum_n lambda(n) lambda(n+h)  (finite Chowla) and
    sum_n 1_P(n) lambda(n+h).
"""

import sys
from math import gcd


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def liouville_upto(n):
    """lambda(k) = (-1)^Omega(k) for 0 <= k <= n (lambda(0) := 0)."""
    spf = list(range(n + 1))
    i = 2
    while i * i <= n:
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    om = [0] * (n + 1)
    for k in range(2, n + 1):
        om[k] = om[k // spf[k]] + 1
    return [0] + [1 if om[k] % 2 == 0 else -1 for k in range(1, n + 1)]


def conv(f, m):
    """(f*f)(n) for n in Z/mZ, exact integers."""
    out = [0] * m
    idx = [i for i in range(m) if f[i]]
    for i in idx:
        fi = f[i]
        for j in idx:
            out[(i + j) % m] += fi * f[j]
    return out


def u2_norm4(f, m):
    """||f||_{U^2}^4 = (1/m^3) sum_k |fhat(k)|^4 = (1/m^2) sum_n (f*f)(n)^2."""
    c = conv(f, m)
    return sum(v * v for v in c), c


def phi(n):
    r = n
    p = 2
    nn = n
    while p * p <= nn:
        if nn % p == 0:
            while nn % p == 0:
                nn //= p
            r -= r // p
        p += 1
    if nn > 1:
        r -= r // nn
    return r


def fhat_at(f, k, m):
    """fhat(k) = sum_x f(x) e(-kx/m), returned as (Re, Im) floats."""
    import cmath
    w = cmath.exp(-2j * cmath.pi * k / m)
    acc = 0j
    for x in range(m):
        if f[x]:
            acc += f[x] * (w ** x)
    return acc


def major_arc_indices(m, Q):
    ks = {}
    for q in range(1, Q + 1):
        for a in range(1, q):
            if gcd(a, q) == 1:
                k = round(a * m / q) % m
                ks.setdefault(k, []).append((a, q))
    return ks


def run(m):
    print("=" * 92)
    print(f"ADG diagnostic on Z/{m}Z")
    print("=" * 92)
    P = primes_upto(m - 1)
    f = [0] * m
    for p in P:
        f[p] = 1
    pi_m = len(P)
    fbar = pi_m / m
    E, R = u2_norm4(f, m)
    u2_4 = E / (m * m)                      # ||1_P||_{U^2}^4
    # g = f - fbar : (g*g)(n) = (f*f)(n) - m fbar^2
    g2 = [R[n] - pi_m * pi_m / m for n in range(m)]
    Eg = sum(v * v for v in g2)
    u2g_4 = Eg / (m * m)                    # ||g||_{U^2}^4
    print(f"  pi(m) = {pi_m},  fbar = {fbar:.6f}")
    print(f"  R(n) = (1_P * 1_P)(n):  min {min(R)}  max {max(R)}  "
          f"zeros {sum(1 for v in R if v == 0)} / {m}")
    print(f"  ||1_P||_U2^4         = {u2_4:.6g}     (trivial bound fbar^4*m = {fbar**4*m:.6g})")
    print(f"  ||1_P - fbar||_U2^4  = {u2g_4:.6g}")
    got = u2g_4 ** 0.5                      # ||g||_U2^2
    print(f"  criterion: ||g||_U2 = {got**0.5:.6g}   threshold fbar = {fbar:.6g}"
          f"   -> deficit factor {got**0.5/fbar:.3f}")
    print(f"  lower bound  m fbar^2 - m ||g||_U2^2 = {m*fbar*fbar - m*got:.6g}"
          f"   (min_n R(n) = {min(R)})")
    print(f"  exceptional-set bound  ||g||_U2^4 / fbar^4 = {u2g_4/fbar**4:.6g}"
          f"   (true zeros: {sum(1 for v in R if v == 0)})")
    # major arcs
    for Q in (1, 2, 3, 6, 10):
        ks = major_arc_indices(m, Q)
        s4 = 0.0
        for k in ks:
            fh = fhat_at(f, k, m)
            if k == 0:
                continue
            s4 += abs(fh) ** 4
        cQ = sum(1.0 / (phi(q) ** 3) for q in range(1, Q + 1))
        print(f"  major arcs q <= {Q:2d}: sum |fhat|^4 = {s4:.6g}  of total {m*E:.6g}"
              f"   (prediction c_Q m^4/log^4 m = {cQ*m**4/(__import__('math').log(m)**4):.6g},"
              f"  c_Q = {cQ:.4f})")
    # Liouville
    lam = liouville_upto(m - 1)
    lam = lam[:m]
    lbar = sum(lam) / m
    El, Cl = u2_norm4(lam, m)
    gl2 = [Cl[n] - (sum(lam) ** 2) / m for n in range(m)]
    Elg = sum(v * v for v in gl2)
    u2l = Elg / (m * m)
    # random model: for a random +-1 function ||g||_U2^4 ~ 2 ; for a random set of
    # density delta, ||g||_U2^4 ~ 2 delta^2
    print(f"  Liouville: mean {lbar:+.6f}   ||lam - lbar||_U2^4 = {u2l:.6g}"
          f"   excess over random (+-1): {u2l/2:.3f}")
    print(f"  primes   : ||1_P - fbar||_U2^4 = {u2g_4:.6g}"
          f"   excess over random set of the same density: {u2g_4/(2*fbar*fbar):.3f}")
    # two-point correlations
    def corr(a, b, h):
        return sum(a[x] * b[(x + h) % m] for x in range(m))
    print("  h :  sum lam(n)lam(n+h)   sum 1_P(n)lam(n+h)   sum 1_P(n)1_P(n+h)")
    for h in (1, 2, 3, 5, 7):
        print(f"  {h:2d}:  {corr(lam,lam,h):+8d}            {corr(f,lam,h):+8d}"
              f"              {corr(f,f,h):8d}")
    print()


def main():
    ms = [1009, 4001]
    if len(sys.argv) > 1:
        ms = [int(a) for a in sys.argv[1:]]
    for m in ms:
        run(m)


if __name__ == '__main__':
    main()
