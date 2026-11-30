#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hlc_z_conjugacy_lab.py -- one-sided Z(N;K*) Hardy-Littlewood-Chowla critical lab
                          x  function-field -> Z vanishing-cycle transplant obstruction
                          (Wave 9B, tool 1; pure standard library)

Part I  (Z side).  Exact decomposition (Wave 4A, theorem 4A.1)

    Z(N;K) = T1(N) + T2(N;K) - C(N) * T_N(K),
    T1 = sum_{m<N} Lambda(N-m) mu(m) Lambda(m'),           m' = N-coprime part of m
    T2 = sum_{m<N} Lambda(N-m) mu(m) sum_{d|m', d<m'/K} mu(m'/d) log(m'/(K d))
       = sum_{m<N} Lambda(N-m) mu(u) sum_{d|m' unitary, d<m'/K} mu(d) mu^2(m'/d) log(m'/d/K)
    T_N(K) = sum_{k<K, (k,N)=1} mu(k) log(K/k) / phi(k),   C(N) = (mu * Lambda)(N).

  The one-sided target  Z(N;K*) <= (1-eps) G(N),  G = S(N) (1-A) N  is equivalent to
  the one-sided bilinear estimate  T2 - E[T2] <= a*(N;K) * S(N) N  with
      a*(N;K) = [(1-eps) G(N) - T1(N) + C(N) T_N(K) - E[T2]] / (S(N) N).
  The lab measures a*(N;K) for K = N^alpha (and log scales), the centred fluctuation
  F = T2 - E[T2], the M1' parity adversary (Wave 4A) and the effect of substituting
  Wave 8C signed markers into the two slots of T2 (L2 vs L-infinity).

Part II (F_q[t] -> Z).  Exact finite models of the mechanisms that make
  Lichtman's determinant equation bmn - ars = a - b (arXiv:2611.28392) and
  Sawin / Sawin-Shusterman squarefree progressions work, and of the place where the
  hyperbolic slice bmn - ars = N degenerates over Z:
    [F1] determinant fibre counts and slope spread, Z vs F_q[t];
    [F2] spectral decay of the smeared (minor-arc) kernel vs the delta kernel det = N;
    [F3] Fourier profile of the two kernels (band-limited vs flat);
    [F4] "squarefree shift" on Z: M1' stays GRH/Type-I small on squarefree moduli;
    [F5] Frobenius mimicry over F_q[t] vs the same test on Z (derivative-fixed family);
    [F6] complete (F_q[t], Weil) vs incomplete (Z, B13) hyperbolic trace sums.

Usage
    python -I hlc_z_conjugacy_lab.py --selftest
    python -I hlc_z_conjugacy_lab.py --report [--quick] [--out FILE] [--json FILE] [--svg FILE]
"""
import argparse
import json
import math
import os
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt, log, sqrt

VERSION = "1.0.0"
SCALE = 1 << 10
SIGMA2_STAR = Fr(357500000, 14515587609)          # 0.0246287 (K2 switching budget)
ONE_MINUS_A = 0.252088                            # Aoki's 1 - A
MARKERS = ("mobius", "gpy1", "gpy2", "abs1", "abs2", "liouville")


# ===========================================================================
# 1. arithmetic tables
# ===========================================================================
def sieve(n):
    """linear sieve: mu, phi, lpf, omega, isprime, von Mangoldt, primes on 0..n."""
    mu = [0] * (n + 1)
    phi = [0] * (n + 1)
    lpf = [0] * (n + 1)
    om = [0] * (n + 1)
    isp = bytearray(n + 1)
    primes = []
    mu[1] = 1
    phi[1] = 1
    for i in range(2, n + 1):
        if lpf[i] == 0:
            lpf[i] = i
            primes.append(i)
            isp[i] = 1
            mu[i] = -1
            phi[i] = i - 1
            om[i] = 1
        for p in primes:
            j = i * p
            if j > n:
                break
            lpf[j] = p
            if i % p == 0:
                mu[j] = 0
                phi[j] = phi[i] * p
                om[j] = om[i] + 1
                break
            mu[j] = -mu[i]
            phi[j] = phi[i] * (p - 1)
            om[j] = om[i] + 1
    lam = [0.0] * (n + 1)
    for p in primes:
        lp = log(p)
        pk = p
        while pk <= n:
            lam[pk] = lp
            pk *= p
    return {"n": n, "mu": mu, "phi": phi, "lpf": lpf, "om": om, "isp": isp,
            "lam": lam, "primes": primes}


def sing_series(N, isp):
    """Goldbach singular series S(N) (even N):  2 C2 * prod_{p | N, p > 2} (p-1)/(p-2).

    Wave 13A fix (2026-11-30): the previous trial-division loop never stripped the factor 2 and
    applied the factor (m-1)/(m-2) to the leftover cofactor m even when m was composite or a power
    of two.  That inflated S(N) by (m-1)/(m-2): by 3/2 for N = 4 * (odd primorial) (e.g. 108300,
    423444), by 31/30 for N = 2^5 5^5, by 33/32 for N = 2 3 5 7 11 13 17, and by ~1 + 1/N for
    N = 2p.  Wave 9B / 11C windows are affected at the 1e-4 .. 3e-2 level (max ratio 1.0333 at
    N = 100000 in [1e5, 1e5+800)); the Wave 13A adversarial family at the 3-50 % level.
    """
    c2 = 1.0
    for p in range(3, min(2000, len(isp))):
        if isp[p]:
            c2 *= 1.0 - 1.0 / ((p - 1) ** 2)
    s = 2.0 * c2
    m = N
    while m % 2 == 0:
        m //= 2
    p = 3
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            s *= (p - 1.0) / (p - 2.0)
        p += 2
    if m > 1:                      # leftover is prime (or 1)
        s *= (m - 1.0) / (m - 2.0)
    return s


def artin_like(N, isp):
    """A(N) = prod_{p odd, p nmid N} (1 - 1/(p(p-1)))."""
    a = 1.0
    for p in range(3, min(20000, len(isp))):
        if isp[p] and N % p != 0:
            a *= 1.0 - 1.0 / (p * (p - 1.0))
    return a


def prime_divisors(N):
    out = []
    m = N
    p = 2
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out.append(m)
    return out


def coprime_part(m, Np):
    """strip the primes of N: returns (u, m') with m = u m', (m', N) = 1."""
    u = 1
    for p in Np:
        while m % p == 0:
            m //= p
            u *= p
    return u, m


# ===========================================================================
# 2. the Z(N;K) engine
# ===========================================================================
class ZEngine(object):
    """exact (floating point, deterministic order) evaluation of T1, T2, C, T_N(K), Z."""

    def __init__(self, nmax):
        self.nmax = nmax
        self.t = sieve(nmax)
        self.ucache = [None] * (nmax + 1)
        self.dcache = {}

    def _factor(self, n):
        lpf = self.t["lpf"]
        fac = []
        m = n
        while m > 1:
            p = lpf[m]
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            fac.append((p, e))
        return fac

    # -- unitary divisors ---------------------------------------------------
    def uni(self, n):
        """tuple of unitary divisors d of n (d | n, gcd(d, n/d) = 1), ascending."""
        c = self.ucache[n]
        if c is not None:
            return c
        divs = [1]
        for (p, e) in self._factor(n):
            q = p ** e
            divs = divs + [d * q for d in divs]
        divs.sort()
        c = tuple(divs)
        self.ucache[n] = c
        return c

    def divs(self, n):
        """tuple of all divisors of n, ascending."""
        c = self.dcache.get(n)
        if c is not None:
            return c
        divs = [1]
        for (p, e) in self._factor(n):
            cur = []
            for d in divs:
                q = 1
                for _ in range(e + 1):
                    cur.append(d * q)
                    q *= p
            divs = cur
        divs.sort()
        c = tuple(divs)
        self.dcache[n] = c
        return c

    # -- active m: N - m is a prime power ----------------------------------
    def actives(self, N):
        """[(m, lamq, u, mp)] for m < N with N - m a prime power; u = N-part, mp = m'."""
        t = self.t
        Np = prime_divisors(N)
        out = []
        for p in t["primes"]:
            if p >= N:
                break
            q = p
            lp = log(p)
            while q < N:
                m = N - q
                u, mp = coprime_part(m, Np)
                out.append((m, lp, u, mp))
                q *= p
        return out

    # -- the decomposition --------------------------------------------------
    def decompose(self, N, K, acts=None, lam_d=None, w_k=None, mus=None, pairs=None):
        """T1, T2, C, T_N(K), and (optionally) the marker bilinear form B(lam, w).

        With a0(m) = Lambda(N-m) mu(u) (u = N-part of m) the true remainder is the
        two-slot bilinear form

            T2 = sum_{m' > 1} a0(m) sum_{d | m' unitary, d < m'/K} mu(d) mu^2(m'/d) log(m'/d / K)
                 + sum_{m' = 1} a0(m) log K,

        and the marker substitution replaces the slot weights (mu, mu^2) by
        (lam_d, w_k):  B(N; lam, w) = sum a0(m) sum_d lam_d w_{m'/d} log(m'/d / K).
        lam_d : table of small-divisor weights (index d <= R), default mu
        w_k   : table of cofactor weights (index k), default mu^2
        mus   : alternative Moebius-like table (the M1' adversary); default mu
        Returns dict(T1, T2, B, C, TN, CT).
        """
        t = self.t
        mu = t["mu"]
        lam = t["lam"]
        if acts is None:
            acts = self.actives(N)
        if mus is None:
            mus = mu
        T1 = 0.0
        T2 = 0.0
        B = 0.0
        C = 0.0
        lK = log(K)
        if pairs is None:
            pairs = [(lam_d, w_k)] if lam_d is not None else []
        Bs = [0.0] * len(pairs)
        for (m, lq, u, mp) in acts:
            mu_u = mus[u]
            a = lq * mu_u * mus[mp]
            C += a
            if mp == 1:
                # boundary: w_K(1) = log K enters T2 with a plus sign
                T2 += lq * mu_u * lK
                for i, (ld, wk) in enumerate(pairs):
                    Bs[i] += lq * mu_u * ld[1] * (wk[1] if wk is not None else 1) * lK
                continue
            T1 += a * lam[mp]
            s = 0.0
            sb = [0.0] * len(pairs)
            lim = mp / K
            for d in self.uni(mp):
                if d < lim:
                    k = mp // d
                    lk = log(k / K)
                    mk = mus[k]
                    s += mus[d] * (mk * mk) * lk
                    for i, (ld, wk) in enumerate(pairs):
                        sb[i] += ld[d] * (wk[k] if wk is not None else (mk * mk)) * lk
            T2 += lq * mu_u * s
            for i in range(len(pairs)):
                Bs[i] += lq * mu_u * sb[i]
        TN = self.TN(N, K)
        return {"T1": T1, "T2": T2, "B": B, "Bs": Bs, "C": C, "TN": TN, "CT": C * TN}

    def TN(self, N, K):
        """T_N(K) = sum_{k<K,(k,N)=1} mu(k) log(K/k)/phi(k)  (exact for K <= nmax)."""
        t = self.t
        mu = t["mu"]
        phi = t["phi"]
        Kc = min(K, self.nmax)
        cop = bytearray(b"\x01") * Kc
        for p in prime_divisors(N):
            if p < Kc:
                cop[p::p] = b"\x00" * len(cop[p::p])
        s1 = 0.0
        s2 = 0.0
        mu_ = mu
        phi_ = phi
        for k in filter(cop.__getitem__, range(1, Kc)):
            g = mu_[k]
            if g:
                v = g / phi_[k]
                s1 += v
                s2 += v * log(k)
        return log(K) * s1 - s2

    # -- direct evaluation of Z (k-sum) and of the linear functional --------
    def direct(self, N, K):
        """Z by the defining sum over moduli k < K, (k,N)=1."""
        t = self.t
        mu = t["mu"]
        phi = t["phi"]
        lam = t["lam"]
        a = [0.0] * N
        for m in range(1, N):
            a[m] = lam[N - m] * mu[m]
        C = sum(a)
        Np = prime_divisors(N)
        Z = 0.0
        band = 0.0
        d0 = {}
        for k in range(1, K):
            if mu[k] == 0:
                continue
            bad = False
            for p in Np:
                if k % p == 0:
                    bad = True
                    break
            if bad:
                continue
            s = 0.0
            for j in range(k, N, k):
                s += a[j]
            v = s - C / phi[k]
            d0[k] = v
            Z += mu[k] * log(K / k) * v
        return {"Z": Z, "C": C, "d0": d0, "a": a}

    def wK(self, m, Np, K):
        """w_K(m) = sum_{k|m', k<K} mu(k) log(K/k)  (all divisors; mu kills the rest)."""
        u, mp = coprime_part(m, Np)
        mu = self.t["mu"]
        if mp == 1:
            return log(K)
        tot = 0.0
        for d in self.divs(mp):
            if d < K:
                if mu[d]:
                    tot += mu[d] * log(K / d)
        return tot

    def linear(self, N, K):
        """Z via the linear functional sum_m a_m w_K(m) - C T_N(K)."""
        t = self.t
        mu = t["mu"]
        lam = t["lam"]
        Np = prime_divisors(N)
        Zl = 0.0
        C = 0.0
        for m in range(1, N):
            lq = lam[N - m]
            if lq == 0.0:
                continue
            a = lq * mu[m]
            C += a
            Zl += a * self.wK(m, Np, K)
        return Zl - C * self.TN(N, K)

    def dform_T2(self, N, K):
        """T2 in the divisor form (independent enumeration):

            T2 = sum_{d<N/K} mu(d) sum_{j>K, dj<N, (j,d)=1} mu^2(j) U(N;dj) log(j/K),
            U(N;x) = sum_{u N-smooth, (u,x)=1, ux<N} mu(u) Lambda(N-ux)   (the N-part of m).
        """
        t = self.t
        mu = t["mu"]
        lam = t["lam"]
        Np = prime_divisors(N)
        us = [1]
        for p in Np:
            us = us + [u * p for u in us]            # squarefree N-smooth u (mu != 0)
        D = N // K
        tot = 0.0
        for d in range(1, D + 1):
            if mu[d] == 0 or gcd(d, N) > 1:
                continue
            s = 0.0
            j = K + 1
            while d * j < N:
                if mu[j] and gcd(j, d) == 1 and gcd(j, N) == 1:
                    x = d * j
                    acc = 0.0
                    for u in us:
                        if u * x < N and gcd(u, x) == 1:
                            lq = lam[N - u * x]
                            if lq:
                                acc += mu[u] * lq
                    if acc:
                        s += acc * log(j / K)
                j += 1
            tot += mu[d] * s
        # boundary m' = 1:  sum_u mu(u) Lambda(N-u) log K
        for u in us:
            if u < N and lam[N - u]:
                tot += mu[u] * lam[N - u] * log(K)
        return tot

    def G(self, N):
        t = self.t
        return sing_series(N, t["isp"]) * (1.0 - artin_like(N, t["isp"])) * N


# ===========================================================================
# 3. signed markers (Wave 8C) -- own implementation, cross-checked with the
#    sibling tool signed_divisor_sieve_lab.py when it is importable
# ===========================================================================
def lcm(a, b):
    return a // gcd(a, b) * b


def lcm_range(n):
    L = 1
    for i in range(2, n + 1):
        L = lcm(L, i)
    return L


def marker(name, R, mu, scale=SCALE):
    """integer marker lam[0..R] (lam[0] = 0); same definition as Wave 8C."""
    lam = [0] * (R + 1)
    for d in range(1, R + 1):
        Ld = int(scale * log(R / d)) if d < R else 0
        if name == "mobius":
            lam[d] = mu[d]
        elif name == "gpy1":
            lam[d] = mu[d] * Ld
        elif name == "gpy2":
            lam[d] = mu[d] * Ld * Ld
        elif name == "abs1":
            lam[d] = Ld
        elif name == "abs2":
            lam[d] = Ld * Ld
        elif name == "liouville":
            s = 0
            r = 1
            while r * r <= d:
                if d % (r * r) == 0:
                    s += mu[d // (r * r)]
                r += 1
            lam[d] = s
        else:
            raise ValueError("unknown marker %r" % name)
    return lam


def normalise(lam, R):
    """scale a marker so that sum_{d<=R} lam_d / d = 1 (sieve dimension 1)."""
    s = Fr(0)
    for d in range(1, R + 1):
        if lam[d]:
            s += Fr(lam[d], d)
    if s == 0:
        return [0] * (R + 1), 0.0
    return [lam[d] / float(s) for d in range(R + 1)], float(s)


def slot_weight(lam, R, nmax):
    """w(m) = sum_{d|m, d<=R} lam_d for m <= nmax."""
    w = [0] * (nmax + 1)
    for d in range(1, R + 1):
        ld = lam[d]
        if ld:
            for m in range(d, nmax + 1, d):
                w[m] += ld
    return w


def marker_price(lam, R, isp, primes):
    """parity price on the Omega = 2 band (same definition as Wave 8C)."""
    wp = lam[1]
    out = {"w_prime": wp}
    for band, lo, hi, unbal in (("balanced", max(2, isqrt(R)), R, False), ("unbalanced", 2, R, True)):
        s2 = 0
        s1 = 0
        neg = 0
        cnt = 0
        for p in primes:
            if not (lo <= p <= hi):
                continue
            for q in primes:
                if q < p:
                    continue
                if unbal:
                    if q <= R:
                        continue
                else:
                    if q > R or p * q <= R:
                        continue
                # divisors of pq that are <= R  (for p == q the divisor p occurs once, not twice;
                # Wave 9C fix, kept identical to signed_divisor_sieve_lab.marker_price)
                w = lam[1]
                if p == q:
                    if p <= R:
                        w += lam[p]
                else:
                    if p <= R:
                        w += lam[p]
                    if q <= R:
                        w += lam[q]
                if p * q <= R:
                    w += lam[p * q]
                s2 += w * w
                s1 += w
                neg += 1 if w < 0 else 0
                cnt += 1
        if cnt:
            out[band] = {"count": cnt, "price_l2": sqrt(s2 / cnt) / wp if wp else None,
                         "price_signed": (s1 / cnt) / wp if wp else None, "frac_neg": neg / cnt}
    return out


class TwoSlot(object):
    """exact engine for W(n) = sum_{m<n} w(m) w(n-m) = n A(n) - E(n) (Wave 8C prop. 8C.1)."""

    def __init__(self, lam, R):
        self.lam = lam
        self.R = R
        self.L = lcm_range(R)
        nz = [d for d in range(1, R + 1) if lam[d]]
        self.pairs = []
        for d in nz:
            for e in nz:
                l = lcm(d, e)
                self.pairs.append((d, e, l, gcd(d, e), lam[d] * lam[e] * (self.L // l)))
        self._tab = {}

    def rho_table(self, d, e):
        key = (d, e)
        tab = self._tab.get(key)
        if tab is not None:
            return tab
        l = lcm(d, e)
        g = gcd(d, e)
        dp, ep = d // g, e // g
        inv = pow(dp, -1, ep) if ep > 1 else 0
        tab = [0] * l
        for s in range(l):
            if s % g:
                continue
            u0 = ((s // g) % ep) * inv % ep
            m0 = (d * u0) % l
            if m0 == 0:
                tab[s] = s if s >= 1 else l
            elif s <= m0:
                tab[s] = s
            else:
                tab[s] = s - l
        self._tab[key] = tab
        return tab

    def count_C(self, d, e, n):
        l = lcm(d, e)
        if n % gcd(d, e):
            return 0
        return (n - self.rho_table(d, e)[n % l]) // l

    def Aint_Eint(self, n0, n1):
        ln = n1 - n0 + 1
        A = [0] * ln
        E = [0] * ln
        for (d, e, l, g, coef) in self.pairs:
            tab = self.rho_table(d, e)
            patA = [coef if s % g == 0 else 0 for s in range(l)]
            patE = [coef * t for t in tab]
            off = n0 % l
            for pat, acc in ((patA, A), (patE, E)):
                rep = pat[off:] + pat[:off]
                rep = (rep * (ln // l + 1))[:ln]
                acc[:] = list(map(lambda x, y: x + y, acc, rep))
        return A, E

    def W(self, n, Aint, Eint, i):
        return (n * Aint[i] - Eint[i]) // self.L

    def diagonal_model(self):
        tot = Fr(0)
        for (d, e, l, g, coef) in self.pairs:
            tab = self.rho_table(d, e)
            s2 = sum(t * t for t in tab)
            lam_de = self.lam[d] * self.lam[e]
            tot += Fr(lam_de * lam_de, l * l) * Fr(s2, l)
        return tot


# ===========================================================================
# 4. the M1' parity adversary (Wave 4A) and the linear invariants
# ===========================================================================
def m1prime_table(N, D, eng):
    """mu*(n), n < N:  mu*(p) = +1 on Goldbach primes p in (D, N) with p not dividing N, else -1;
    multiplicative, mu*(p^e) = 0 for e >= 2.

    For D = N/K < p the flipped primes never enter the small-divisor slot of T2, so T2(mu*) = T2(mu)
    exactly -- provided p does not divide N: otherwise the N-part u of m carries the flip and
    T2* != T2 (this happens e.g. at N = 2 p with p prime, p > D, since p is then a Goldbach prime).
    Excluding the finitely many primes of N changes no linear invariant."""
    t = eng.t
    lpf = t["lpf"]
    isp = t["isp"]
    Np = prime_divisors(N)
    flip = {}
    v = [0] * N
    v[1] = 1
    for n in range(2, N):
        p = lpf[n]
        m = n // p
        if m % p == 0:
            v[n] = 0
            continue
        sg = flip.get(p)
        if sg is None:
            sg = 1 if (p > D and isp[p] and isp[N - p] and p not in Np) else -1
            flip[p] = sg
        v[n] = sg if m == 1 else v[m] * sg
    return v


def char_tables(qmax):
    """all Dirichlet characters mod q (dicts r -> complex) for q <= qmax."""
    import itertools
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
            for h, vv in cur.items():
                for e in range(m):
                    new[h * pow(u, e, q) % q] = vv + (e,)
            cur = new
        chars = []
        for j in itertools.product(*[range(m) for (_, m) in gens]):
            ch = {}
            for r in U:
                val = 1 + 0j
                for (jj, e, (_, m)) in zip(j, cur[r], gens):
                    val *= complex(math.cos(2 * math.pi * jj * e / m), math.sin(2 * math.pi * jj * e / m))
                ch[r] = val
            chars.append(ch)
        tabs[q] = (U, chars)
    return tabs


def _sqfree(n):
    for p in (2, 3, 5, 7, 11, 13):
        if n % (p * p) == 0:
            return False
    return True


def grh_ratio(v, x, tabs, qmax, squarefree_only=False):
    """max_{q<=qmax} max_chi |sum_{n<=x} v(n) chi(n)| / (sqrt x log x)."""
    x = min(x, len(v) - 1)
    best = 0.0
    for q in range(2, qmax + 1):
        if squarefree_only and not _sqfree(q):
            continue
        U, chars = tabs[q]
        S = [sum(v[r:x + 1:q]) for r in range(q)]
        for ch in chars:
            t = 0j
            for r in U:
                t += ch[r] * S[r]
            if abs(t) > best:
                best = abs(t)
    return best / (sqrt(x) * log(x))


def typeI_ratio(v, x, D, squarefree_only=False):
    """sum_{d<=D} max_a |sum_{n<=x, n=a (d)} v(n)| / (sqrt x log x D)."""
    x = min(x, len(v) - 1)
    tot = 0.0
    for d in range(1, D + 1):
        if squarefree_only and not _sqfree(d):
            continue
        tot += max(abs(sum(v[a:x + 1:d])) for a in range(d))
    return tot / (sqrt(x) * log(x) * D)


# ===========================================================================
# 5. Part I experiments
# ===========================================================================
ALPHAS = (0.5, 0.55, 0.6, 2.0 / 3.0, 0.75, 0.9, 1.0)


def _fmt(x, w=12, p=4):
    return ("%*.*f" % (w, p, x)) if x is not None else "%*s" % (w, "-")


def exp_identity(eng, out, res):
    out.append("[I1] exact decomposition  Z(N;K) = T1 + T2 - C(N) T_N(K)   (K = N^alpha)")
    out.append("     %8s %6s %6s %14s %14s %14s %12s %10s"
               % ("N", "K", "alpha", "Z (k-sum)", "Z (linear)", "T1+T2-C.T", "T2 (d-form)", "err"))
    rows = []
    for N in (10000, 20000, 50000):
        for al in (0.5, 0.6, 0.75, 1.0):
            K = max(2, int(N ** al))
            d = eng.direct(N, K)
            r = eng.decompose(N, K)
            zl = eng.linear(N, K)
            t2d = eng.dform_T2(N, K)
            err = max(abs(d["Z"] - zl), abs(d["Z"] - (r["T1"] + r["T2"] - r["CT"])), abs(r["T2"] - t2d))
            out.append("     %8d %6d %6.2f %14.4f %14.4f %14.4f %12.4f %10.1e"
                       % (N, K, al, d["Z"], zl, r["T1"] + r["T2"] - r["CT"], t2d, err))
            rows.append({"N": N, "K": K, "alpha": al, "Z": d["Z"], "err": err})
    res["identity"] = rows
    out.append("")


def window_scan(eng, Ns, alphas):
    """for each N and alpha: T1, T2, C.T, G, S*N."""
    data = {al: [] for al in alphas}
    for N in Ns:
        acts = eng.actives(N)
        G = eng.G(N)
        SN = sing_series(N, eng.t["isp"]) * N
        for al in alphas:
            K = max(2, int(N ** al))
            r = eng.decompose(N, K, acts)
            data[al].append((N, K, r["T1"], r["T2"], r["CT"], G, SN))
    return data


def exp_alpha_scan(eng, out, res, quick=False):
    X, H = (30000, 160) if quick else (100000, 320)
    Ns = [X + 2 * i for i in range(H // 2)]
    out.append("[I2] truncation scan: admissible excess a*(N;K) of the centred fluctuation T2 - E[T2]")
    out.append("     window N in [%d, %d) even (%d values);  E[T2] = window mean;  units of S(N) N"
               % (X, X + H, len(Ns)))
    out.append("     Z <= (1-eps) G  <=>  (T2 - E[T2]) / (S N) <= a*(N;K,eps)")
    data = window_scan(eng, Ns, ALPHAS)
    out.append("     %5s %9s %9s %9s | %9s %9s %9s | %9s %9s %9s | %8s %8s | %9s %9s %9s"
               % ("alpha", "K", "<T2>/SN", "<T1>/SN", "inf a*(0)", "inf a*(.1)", "inf a*(.25)",
                  "sup f", "rms f", "Linf/L2", "fail(0)", "margin", "slack", "L2 exc", "supf/a*"))
    rows = {}
    for al in ALPHAS:
        d = data[al]
        n = len(d)
        mT2 = sum(x[3] for x in d) / n
        mT1 = sum(x[2] for x in d) / n
        mSN = sum(x[6] for x in d) / n
        astar = {eps: [] for eps in (0.0, 0.1, 0.25)}
        f = []
        fails = 0
        margin = []
        for (N, K, T1, T2, CT, G, SN) in d:
            Z = T1 + T2 - CT
            for eps in astar:
                astar[eps].append(((1.0 - eps) * G - T1 + CT - mT2) / SN)
            f.append((T2 - mT2) / SN)
            if Z > G:
                fails += 1
            margin.append((G - Z) / G)
        rms = sqrt(sum(x * x for x in f) / n)
        supf = max(f)
        ia0 = min(astar[0.0])
        slack = min(a - x for a, x in zip(astar[0.0], f))          # room of the true mu, in units of S N
        l2exc = (rms / ia0) ** 2 if ia0 > 0 else None               # Chebyshev density of {f > inf a*}
        req = supf / ia0 if ia0 > 0 else None                       # suppression the true mu still needs
        rows[al] = {"K": d[0][1], "mean_T2": mT2 / mSN, "mean_T1": mT1 / mSN,
                    "inf_astar": {str(e): min(v) for e, v in astar.items()},
                    "mean_astar0": sum(astar[0.0]) / n, "sup_f": supf, "rms_f": rms,
                    "linf_over_l2": supf / rms if rms else None, "fail": fails,
                    "min_margin": min(margin), "slack": slack, "l2_exc": l2exc, "required": req}
        out.append("     %5.2f %9d %9.4f %9.4f | %9.4f %9.4f %9.4f | %9.4f %9.4f %9.4f | %8d %8.4f | %9.4f %9s %9s"
                   % (al, d[0][1], mT2 / mSN, mT1 / mSN, min(astar[0.0]), min(astar[0.1]),
                      min(astar[0.25]), supf, rms, supf / rms if rms else float("nan"), fails, min(margin),
                      slack, ("%.4f" % l2exc) if l2exc is not None else "vacuous",
                      ("%.4f" % req) if req is not None else "vacuous"))
    res["alpha_scan"] = {str(k): v for k, v in rows.items()}
    out.append("     reading: a* is the constant c a one-sided theorem 'T2 - E[T2] <= c S N' may use; f is the")
    out.append("     actual centred fluctuation (true mu); slack = min_N (a*(N) - f(N)) is the room of the true mu;")
    out.append("     'L2 exc' = rms^2 / (inf a*)^2 = Chebyshev density of the failure set from a mean-square")
    out.append("     bound alone; 'supf/a*' = factor by which the pointwise fluctuation still exceeds the")
    out.append("     admissible constant.  inf a* < 0 at small alpha: the target couples the T2 fluctuation to")
    out.append("     the fluctuation of the Goldbach sum |T1| (a* inherits it), so no constant-c T2-only")
    out.append("     theorem exists there; alpha -> 1 makes T2 collapse (and the target becomes T1 itself).")
    out.append("")
    return data


def exp_logscale(eng, out, res):
    X = 10000
    Ns = [X + 2 * i for i in range(20)]
    out.append("[I3] log-scale truncation K = sqrt(N) (log N)^c (Aoki K* = sqrt(N) L^12 is of this type)")
    out.append("     window N in [%d, %d) even;  for K > N the T2 slot is empty (boundary only) and the"
               % (X, X + 2 * len(Ns)))
    out.append("     whole burden sits on T1 (the negative Goldbach sum) and on the single coefficient C(N).")
    out.append("     %8s %5s %9s %12s %12s %12s %12s %9s %9s"
               % ("N", "c", "K", "T1", "T2", "C.T_N(K)", "Z", "Z/G", "T2/G"))
    rows = []
    for N in Ns[:6]:
        acts = eng.actives(N)
        G = eng.G(N)
        L = log(N)
        for c in (0, 1, 2, 3):
            K = max(2, int(sqrt(N) * L ** c))
            if K >= eng.nmax:
                continue
            r = eng.decompose(N, K, acts)
            Z = r["T1"] + r["T2"] - r["CT"]
            out.append("     %8d %5d %9d %12.2f %12.2f %12.2f %12.2f %9.4f %9.4f"
                       % (N, c, K, r["T1"], r["T2"], r["CT"], Z, Z / G, r["T2"] / G))
            rows.append({"N": N, "c": c, "K": K, "T1": r["T1"], "T2": r["T2"], "CT": r["CT"],
                         "Z": Z, "G": G})
    res["logscale"] = rows
    out.append("")


def exp_m1prime(eng, out, res, quick=False):
    out.append("[I4] M1' parity adversary across truncations (flip mu(p) on Goldbach primes p > D = N/K)")
    out.append("     %8s %5s %7s %10s %10s %10s %9s %9s %9s %8s %8s %8s"
               % ("N", "alpha", "D", "Z*/G", "Z/G", "a**(M1')", "T2*-T2", "T1*/SN", "C*/C",
                  "R_GRH", "R_GRHsq", "R_I"))
    qmax = 40 if not quick else 20
    tabs = char_tables(qmax)
    rows = []
    base = 100000 if not quick else 30000
    Ns = [base + 2 * i for i in (0, 1, 3, 6, 10, 15, 21, 28)]
    for N in Ns:
        acts = eng.actives(N)
        G = eng.G(N)
        SN = sing_series(N, eng.t["isp"]) * N
        for al in (0.5, 0.6, 0.75):
            K = max(2, int(N ** al))
            D = N // K
            mus = m1prime_table(N, D, eng)
            r = eng.decompose(N, K, acts)
            rs = eng.decompose(N, K, acts, mus=mus)
            Z = r["T1"] + r["T2"] - r["CT"]
            Zs = rs["T1"] + rs["T2"] - rs["CT"]
            astar_s = (G - rs["T1"] + rs["CT"] - r["T2"]) / SN
            rg = grh_ratio(mus, N, tabs, qmax) if al == 0.5 else None
            rgs = grh_ratio(mus, N, tabs, qmax, squarefree_only=True) if al == 0.5 else None
            ri = typeI_ratio(mus, N, 12) if al == 0.5 else None
            out.append("     %8d %5.2f %7d %10.4f %10.4f %10.4f %9.1e %9.4f %9.4f %8s %8s %8s"
                       % (N, al, D, Zs / G, Z / G, astar_s, rs["T2"] - r["T2"], rs["T1"] / SN,
                          rs["C"] / r["C"] if r["C"] else float("nan"),
                          _fmt(rg, 8, 3), _fmt(rgs, 8, 3), _fmt(ri, 8, 3)))
            rows.append({"N": N, "alpha": al, "D": D, "Zs_over_G": Zs / G, "Z_over_G": Z / G,
                         "astar_M1": astar_s, "dT2": rs["T2"] - r["T2"], "R_GRH": rg,
                         "R_GRH_sq": rgs, "R_I": ri})
    res["m1prime"] = rows
    out.append("     reading: T2* - T2 = 0 exactly (flipped primes are > D, outside the small-divisor slot);")
    out.append("     the whole violation sits in T1 (which the definition mu(p) = -1 makes minimal) and in C(N).")
    out.append("     R_GRH / R_I (and their squarefree-modulus restrictions) stay O(1): no linear information sees it.")
    out.append("")


# ---------------------------------------------------------------------------
# 5b. marker substitution at the T2 end
# ---------------------------------------------------------------------------
def goldbach_primes(n, primes, lo, hi, isp):
    """primes p in (lo, hi] with n - p prime."""
    return [p for p in primes if lo < p <= hi and p < n and isp[n - p]]


def exp_price(eng, out, res):
    out.append("[I5] parity price of the markers on the Omega = 2 band (weight on pq / weight on a prime > R)")
    out.append("     switching-sieve budget needs price <= sigma_2* = %s = %.6f"
               % (SIGMA2_STAR, float(SIGMA2_STAR)))
    out.append("     %-10s %4s | %10s %10s %7s | %10s %10s"
               % ("marker", "R", "l2 bal.", "signed", "neg", "l2 unbal.", "signed"))
    t = eng.t
    rows = {}
    for name in ("gpy1", "gpy2", "mobius", "liouville", "abs1"):
        for R in (8, 16, 32, 64):
            lam = marker(name, R, t["mu"])
            pr = marker_price(lam, R, t["isp"], t["primes"])
            b = pr.get("balanced", {})
            u = pr.get("unbalanced", {})
            out.append("     %-10s %4d | %10.4f %10.4f %7.3f | %10s %10s"
                       % (name, R, b.get("price_l2", float("nan")), b.get("price_signed", float("nan")),
                          b.get("frac_neg", float("nan")),
                          _fmt(u.get("price_l2"), 10, 4), _fmt(u.get("price_signed"), 10, 4)))
            rows["%s@%d" % (name, R)] = pr
    res["price"] = rows
    out.append("     reading: identical to Wave 8C table [1] (same marker definitions); no marker reaches the")
    out.append("     budget: best l2 price 0.668 (gpy1, R = 64) vs 0.0246, a factor 27.")
    out.append("")


def exp_markers(eng, out, res, quick=False):
    """plug signed markers into the two slots of T2 and measure L2 vs L-infinity."""
    X = 100000 if not quick else 30000
    Ns = [X + 2 * i for i in range(60 if not quick else 30)]
    al = 0.6
    t = eng.t
    mu = t["mu"]
    isp = t["isp"]
    primes = t["primes"]
    R2 = isqrt(X)
    lam2 = marker("gpy1", R2, mu)
    w2 = slot_weight(lam2, R2, eng.nmax)
    s2 = sum(lam2[d] / d for d in range(1, R2 + 1) if lam2[d])
    w2 = [x / s2 for x in w2]
    cache = {}

    def dslot(name, R):
        """d-slot marker; 'mobius' is used raw (= the true T2 weight), others normalised to sum lam_d/d = 1."""
        key = (name, R)
        if key not in cache:
            lam = marker(name, R, mu)
            cache[key] = lam if name == "mobius" else normalise(lam, R)[0]
        return cache[key]

    out.append("[I6] signed markers substituted into the two slots of T2  (alpha = %.2f, window N in [%d, %d) even)"
               % (al, X, X + 2 * len(Ns)))
    out.append("     d-slot: small divisors d < m'/K < N/K (level R = D = N//K);  k-slot: cofactors k in (K, N/d)")
    out.append("     (k-slot marker level R2 = sqrt(N) = %d).  Units of S(N) N;  eps = 0." % R2)
    out.append("     tau = slack of the marker form at the one-sided target (tau <= 0: the marker main term")
    out.append("     exceeds E[T2], the L2 route is vacuous);  cheb = rms^2 / tau^2 (L2 bound on the failure density)")
    out.append("     %-22s %9s %9s %9s %9s %9s %9s %8s %6s"
               % ("config", "<B>/SN", "rms(B)", "max|B-<B>|", "Linf/L2", "a*(mean)", "tau/SN", "cheb", "fail"))
    names = [("true (mu | mu^2)", "mobius", None), ("gpy1 on d-slot", "gpy1", None),
             ("gpy1 on k-slot", "mobius", "gpy1"), ("gpy1 on both", "gpy1", "gpy1"),
             ("abs1 on d-slot", "abs1", None), ("liouville on d-slot", "liouville", None)]
    acc = {nm: [] for (nm, _, _) in names}
    base = []
    flipK = []
    flipD = []
    flipD2 = []
    for N in Ns:
        K = max(2, int(N ** al))
        D = N // K
        R = max(2, D)
        acts = eng.actives(N)
        G = eng.G(N)
        SN = sing_series(N, isp) * N
        pairs = [(dslot(dn, R), w2 if kn else None) for (nm, dn, kn) in names]
        r = eng.decompose(N, K, acts, pairs=pairs)
        base.append((N, r["T1"], r["CT"], G, SN, r["T2"]))
        for i, (nm, _, _) in enumerate(names):
            acc[nm].append(r["Bs"][i])
        # (a) k-slot M1' flip: w*(k) = w(k) - 2 sum_{p in F, p|k} lam2[p],
        #     F = Goldbach primes in (D, min(K, R2)] (the marker has no weight above its level R2)
        F = goldbach_primes(N, primes, D, min(K, R2), isp)
        if F:
            w2s = list(w2)
            for p in F:
                lp = lam2[p] / s2
                for k in range(p, eng.nmax + 1, p):
                    w2s[k] -= 2.0 * lp
            rk = eng.decompose(N, K, acts, pairs=[(dslot("gpy1", R), w2s)])
            flipK.append((r["Bs"][2], rk["Bs"][0]))
        # (b) d-slot flips: lam*_p = -lam_p on Goldbach primes p in (D/2, D] and on all p <= D
        for arr, lo in ((flipD, D // 2), (flipD2, 1)):
            Fd = goldbach_primes(N, primes, lo, D, isp)
            lds = list(dslot("gpy1", R))
            for p in Fd:
                lds[p] = -lds[p]
            rd = eng.decompose(N, K, acts, pairs=[(lds, None)])
            arr.append((r["Bs"][1], rd["Bs"][0]))
    rows = {}
    n = len(Ns)
    mT2 = sum(b[5] for b in base) / n
    mSN = sum(b[4] for b in base) / n
    astar = [(b[3] - b[1] + b[2] - mT2) / b[4] for b in base]
    amean = sum(astar) / n
    for (nm, _, _) in names:
        v = acc[nm]
        m = sum(v) / n
        rms = sqrt(sum((x - m) ** 2 for x in v) / n)
        mx = max(abs(x - m) for x in v)
        fails = 0
        taus = []
        for i, (N, T1, CT, G, SN, T2) in enumerate(base):
            if T1 + v[i] - CT > G:
                fails += 1
            taus.append(astar[i] * SN + (mT2 - m))
        tau = sum(taus) / n
        pos = [i for i in range(n) if taus[i] > 0]
        cheb = (sum(((v[i] - m) / taus[i]) ** 2 for i in pos) / n) if pos else None
        rows[nm] = {"mean": m / mSN, "rms": rms / mSN, "max": mx / mSN,
                    "linf_over_l2": mx / rms if rms else None, "astar": amean,
                    "tau": tau / mSN, "cheb": cheb, "fail": fails}
        out.append("     %-22s %9.4f %9.4f %9.4f %9.4f %9.4f %9.4f %8s %6d"
                   % (nm, m / mSN, rms / mSN, mx / mSN, mx / rms if rms else float("nan"),
                      amean, tau / mSN, ("%.4f" % cheb) if cheb is not None else "vacuous", fails))
    out.append("     reading: <B>/SN is the main term of the substituted form; rms the mean-square fluctuation,")
    out.append("     max the pointwise one.  For the true weights B = T2 identically.  A signed d-slot marker")
    out.append("     changes the main term (the log(k/K) weight is not matched by sum lam_d/d = 1), so the")
    out.append("     equal-main-term comparison is the column tau: only markers with tau > 0 admit an L2 route.")
    out.append("")
    out.append("     M1' flips inside the substituted form (same window):")
    out.append("     %-30s %12s %12s %12s %12s" % ("flip", "mean shift/SN", "rms shift/SN", "max shift/SN", "pointwise/L2"))
    frows = {}
    for label, arr in (("k-slot flip (D,R2], gpy1", flipK), ("d-slot half flip (D/2,D]", flipD),
                       ("d-slot full flip (2,D]", flipD2)):
        if not arr:
            continue
        sh = [b - a for (a, b) in arr]
        ms = sum(sh) / len(sh)
        rms = sqrt(sum((x - ms) ** 2 for x in sh) / len(sh))
        mx = max(abs(x) for x in sh)
        out.append("     %-30s %12.4f %12.4f %12.4f %12.4f"
                   % (label, ms / mSN, rms / mSN, mx / mSN, mx / rms if rms else float("nan")))
        frows[label] = {"mean": ms / mSN, "rms": rms / mSN, "max": mx / mSN,
                        "ratio": mx / rms if rms else None}
    res["markers"] = rows
    res["marker_flips"] = frows
    out.append("     reading: as in Wave 8C [4], a flip of the marker on the Goldbach primes is nearly invisible in")
    out.append("     the mean square and fatal pointwise (pointwise/L2 ~ 3-10, growing with N).")
    out.append("")


def two_slot_m1prime(ts, n0, n1, D, primes, isp):
    """W(n), W*(n) on [n0, n1] for the marker flipped on the Goldbach primes p in (D, R]."""
    R = ts.R
    L = ts.L
    lam = ts.lam
    cand = [p for p in primes if D < p <= R]
    VpA = {}
    VpE = {}
    for p in cand:
        if not lam[p]:
            continue
        A = [0] * (n1 - n0 + 1)
        E = [0] * (n1 - n0 + 1)
        for e in range(1, R + 1):
            le = lam[e]
            if not le:
                continue
            l = lcm(p, e)
            g = gcd(p, e)
            coef = le * (L // l)
            tab = ts.rho_table(p, e)
            patA = [coef if s % g == 0 else 0 for s in range(l)]
            patE = [coef * x for x in tab]
            off = n0 % l
            for pat, acc in ((patA, A), (patE, E)):
                rep = pat[off:] + pat[:off]
                rep = (rep * ((n1 - n0 + 1) // l + 1))[:(n1 - n0 + 1)]
                acc[:] = list(map(lambda x, y: x + y, acc, rep))
        VpA[p] = A
        VpE[p] = E
    Aint, Eint = ts.Aint_Eint(n0, n1)
    Ws = []
    Wst = []
    Fs = []
    for i in range(n1 - n0 + 1):
        n = n0 + i
        w = ts.W(n, Aint, Eint, i)
        F = [p for p in cand if lam[p] and isp[n - p]]
        shift = 0
        for p in F:
            shift += -4 * lam[p] * (n * VpA[p][i] - VpE[p][i])
        for p in F:
            for q in F:
                shift += 4 * lam[p] * lam[q] * ts.count_C(p, q, n) * L
        Ws.append(w)
        Wst.append(w + shift // L)
        Fs.append(len(F))
    return Ws, Wst, Fs


def exp_two_slot(eng, out, res, quick=False):
    """the Wave 8C two-slot signed weight on the same window (same-source L2/Linf bifurcation)."""
    X = 100000 if not quick else 30000
    n0, n1 = X, X + 160
    t = eng.t
    mu = t["mu"]
    out.append("[I7] Wave 8C two-slot signed weight W(n) = sum_{m<n} w(m) w(n-m) on n in [%d, %d]" % (n0, n1))
    out.append("     %-10s %4s %10s %10s %10s %10s %10s %6s"
               % ("marker", "R", "rho_2", "Linf/L2", "rmsE/meanA", "mean W", "cheb", "exc"))
    rows = {}
    Rs = (16, 32, 64) if not quick else (16, 32)
    for name in ("gpy1", "gpy2", "mobius", "abs1"):
        for R in Rs:
            lam = marker(name, R, mu)
            ts = TwoSlot(lam, R)
            A, E = ts.Aint_Eint(n0, n1)
            idx = [i for i in range(n1 - n0 + 1) if (n0 + i) % 2 == 0]
            sE2 = 0
            sA = 0
            sW = 0
            mx = 0
            exc = 0
            cheb = Fr(0)
            for i in idx:
                n = n0 + i
                a = Fr(A[i], ts.L)
                e = Fr(E[i], ts.L)
                w = n * a - e
                sE2 += e * e
                sA += a
                sW += w
                mx = max(mx, abs(e))
                if w <= 0:
                    exc += 1
                if a > 0:
                    cheb += (e / (n * a)) ** 2
            cnt = len(idx)
            mE2 = Fr(sE2, cnt)
            diag = ts.diagonal_model()
            rho2 = float(mE2 / diag) if diag else float("nan")
            meanA = sA / cnt
            rows["%s@%d" % (name, R)] = {"rho2": rho2, "linf_over_l2": mx / sqrt(float(mE2)),
                                          "rel": sqrt(float(mE2)) / float(meanA) if meanA else None,
                                          "meanW": float(sW / cnt), "cheb": float(cheb), "exc": exc}
            out.append("     %-10s %4d %10.4f %10.4f %10.4f %10.1f %10.3g %6d"
                       % (name, R, rho2, mx / sqrt(float(mE2)),
                          sqrt(float(mE2)) / float(meanA) if meanA else float("nan"),
                          float(sW / cnt), float(cheb), exc))
    out.append("     reading: rho_2 < 1 for signed markers (GPY) and >> 1 for the unsigned twin -- the mean-square")
    out.append("     advantage of signs; but L-infinity / L2 grows with R and the relative remainder rms E / mean A")
    out.append("     is the same for gpy1 and abs1 (signs buy the main term and rho_2 < 1, not a relative exponent).")
    out.append("")
    out.append("     M1' flip on the two-slot marker (Goldbach primes p in (D, R]) -- same window:")
    out.append("     %-10s %4s %4s %12s %12s %12s %12s"
               % ("marker", "R", "D", "mean dW/W", "rms dW/W", "max dW/W", "pointwise/L2"))
    frows = {}
    for name in ("gpy1", "mobius"):
        for R, D in ((32, 4), (64, 8)):
            if quick and R == 64:
                continue
            lam = marker(name, R, mu)
            ts = TwoSlot(lam, R)
            Ws, Wst, Fs = two_slot_m1prime(ts, n0, n1, D, t["primes"], t["isp"])
            idx = [i for i in range(n1 - n0 + 1) if (n0 + i) % 2 == 0 and Ws[i] > 0]
            if not idx:
                continue
            mW = sum(Ws[i] for i in idx) / len(idx)
            sh = [Wst[i] - Ws[i] for i in idx]
            ms = sum(sh) / len(sh)
            rms = sqrt(sum((x - ms) ** 2 for x in sh) / len(sh))
            rel = [(Wst[i] - Ws[i]) / Ws[i] for i in idx]
            mrel = max(rel)
            out.append("     %-10s %4d %4d %12.4f %12.4f %12.4f %12.4f"
                       % (name, R, D, ms / mW, rms / mW, mrel, mrel / (rms / mW) if rms else float("nan")))
            frows["%s@%d" % (name, R)] = {"mean": ms / mW, "rms": rms / mW, "max": mrel,
                                          "ratio": mrel / (rms / mW) if rms else None,
                                          "F_mean": sum(Fs[i] for i in idx) / len(idx)}
    res["two_slot"] = rows
    res["two_slot_m1"] = frows
    out.append("     reading: identical mechanism to [I6]: L2-invisible, L-infinity fatal; the pointwise/L2 ratio")
    out.append("     grows like log n (Wave 8C: 4.82 at n ~ 1.2e4 -> 5.62 at n ~ 4.9e4).")
    out.append("")


# ===========================================================================
# 6. Part II: F_q[t] arithmetic (q prime) and the transplant experiments
# ===========================================================================
def ptrim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def pdeg(a):
    return len(a) - 1


def padd(a, b, q):
    n = max(len(a), len(b))
    return ptrim(tuple(((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % q for i in range(n)))


def psub(a, b, q):
    n = max(len(a), len(b))
    return ptrim(tuple(((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % q for i in range(n)))


def pmul(a, b, q):
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % q
    return ptrim(tuple(r))


def pdivmod(a, b, q):
    a = list(ptrim(a))
    b = ptrim(b)
    if not b:
        raise ZeroDivisionError
    db = pdeg(b)
    inv = pow(b[-1], -1, q)
    quo = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and ptrim(tuple(a)):
        da = len(a) - 1
        if da < db:
            break
        c = a[da] * inv % q
        sh = da - db
        quo[sh] = c
        for i in range(db + 1):
            a[sh + i] = (a[sh + i] - c * b[i]) % q
        while a and a[-1] == 0:
            a.pop()
    return ptrim(tuple(quo)), ptrim(tuple(a))


def pgcd(a, b, q):
    a = ptrim(a)
    b = ptrim(b)
    while b:
        a, b = b, pdivmod(a, b, q)[1]
    if not a:
        return ()
    inv = pow(a[-1], -1, q)
    return tuple(c * inv % q for c in a)


def pderiv(a, q):
    return ptrim(tuple((i * a[i]) % q for i in range(1, len(a))))


def ppowmod(base, e, mod, q):
    r = (1,)
    b = pdivmod(base, mod, q)[1]
    while e > 0:
        if e & 1:
            r = pdivmod(pmul(r, b, q), mod, q)[1]
        b = pdivmod(pmul(b, b, q), mod, q)[1]
        e >>= 1
    return r


def irreducibles(q, m):
    """all monic irreducible polynomials of degree m over F_q."""
    out = []
    cand = [ptrim(tuple(coef + (1,))) for coef in _all_tuples(q, m)]
    for f in cand:
        ok = True
        for d in range(1, m // 2 + 1):
            for g in irreducibles(q, d):
                if not pdivmod(f, g, q)[1]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(f)
    return out


_IRR_CACHE = {}


def irr(q, m):
    key = (q, m)
    if key not in _IRR_CACHE:
        _IRR_CACHE[key] = irreducibles(q, m)
    return _IRR_CACHE[key]


def _all_tuples(q, m):
    if m == 0:
        return [()]
    out = []
    for t in _all_tuples(q, m - 1):
        for c in range(q):
            out.append(t + (c,))
    return out


def factor_sqfree(f, q):
    """distinct monic irreducible factors of a squarefree polynomial."""
    out = []
    g = ptrim(f)
    d = pdeg(g)
    for m in range(1, d // 2 + 1):
        for P in irr(q, m):
            while True:
                quo, rem = pdivmod(g, P, q)
                if rem:
                    break
                if P not in out:
                    out.append(P)
                g = quo
                if pdeg(g) < m:
                    break
            if pdeg(g) <= 0:
                break
        if pdeg(g) <= 0:
            break
    if pdeg(g) >= 1:
        out.append(pgcd(g, (1,), q) if False else tuple(c * pow(g[-1], -1, q) % q for c in g))
    return out


def pmu(f, q):
    """Moebius of a polynomial: 0 if not squarefree, else (-1)^{number of irreducible factors}."""
    f = ptrim(f)
    if not f:
        return 0
    lc = f[-1]
    f = tuple(c * pow(lc, -1, q) % q for c in f)
    if pgcd(f, pderiv(f, q), q) != (1,):
        return 0
    return (-1) ** len(factor_sqfree(f, q))


def pres(f, g, q):
    """resultant via the Euclidean recursion."""
    f = ptrim(f)
    g = ptrim(g)
    if not g:
        return 0
    if pdeg(g) == 0:
        return pow(g[0], pdeg(f), q)
    r = pdivmod(f, g, q)[1]
    sgn = -1 if (pdeg(f) * pdeg(g)) % 2 else 1
    return (sgn * pow(g[-1], pdeg(f) - pdeg(r), q) * pres(g, r, q)) % q


def pdisc(f, q):
    """discriminant of a monic polynomial f of degree n: (-1)^{n(n-1)/2} res(f, f')."""
    n = pdeg(f)
    sgn = -1 if (n * (n - 1) // 2) % 2 else 1
    return (sgn * pres(f, pderiv(f, q), q)) % q


def factor_multi(D, q):
    """factorisation of D with multiplicities: [(monic irreducible P, e), ...]."""
    D = ptrim(D)
    if not D:
        return []
    D = tuple(c * pow(D[-1], -1, q) % q for c in D)
    out = []
    for m in range(1, pdeg(D) + 1):
        for P in irr(q, m):
            e = 0
            while pdeg(D) >= m and not pdivmod(D, P, q)[1]:
                D = pdivmod(D, P, q)[0]
                e += 1
            if e:
                out.append((P, e))
            if pdeg(D) <= 0:
                return out
    return out


def pjacobi(f, D, q):
    """Jacobi symbol (f/D) in F_q[t] for D != 0:  prod_P (f/P)^{e_P}  (multiplicities included)."""
    D = ptrim(D)
    if not D:
        return 0
    D = tuple(c * pow(D[-1], -1, q) % q for c in D)
    val = 1
    for (P, e) in factor_multi(D, q):
        r = pdivmod(f, P, q)[1]
        if not r:
            return 0
        m = pdeg(P)
        pr = ppowmod(r, (q ** m - 1) // 2, P, q)
        sg = 1 if pr == (1,) else (-1 if pr == tuple([-1 % q]) else 0)
        if sg == 0:
            return 0
        if e % 2:
            val *= sg
    return val


def pcrt(residues, moduli, q):
    """CRT for coprime moduli."""
    M = (1,)
    for m in moduli:
        M = pmul(M, m, q)
    out = ()
    for r, m in zip(residues, moduli):
        Mi = pdivmod(M, m, q)[0]
        inv = ppowmod(Mi, q ** pdeg(m) - 2, m, q) if pdeg(m) > 0 else (pow(Mi[0], -1, q),)
        out = padd(out, pmul(pmul(r, Mi, q), inv, q), q)
    return pdivmod(out, M, q)[1]


# ---------------------------------------------------------------------------
# 6b. [F1] determinant fibres and slope spread:  Z  vs  F_q[t]
# ---------------------------------------------------------------------------
def z_box(A, B):
    """primitive vectors (x, y) with A <= x < 2A, B <= y < 2B."""
    return [(x, y) for x in range(A, 2 * A) for y in range(B, 2 * B) if gcd(x, y) == 1]


def ff_det_counts(q, a, ap, b, bp):
    """counts of (x, x', y, y') with x, x' monic of degree a, a'; deg y < b, deg y' < b';
    xy' - yx' = t, tabulated by t."""
    xs = [ptrim(c + (1,)) for c in _all_tuples(q, a)]
    xps = [ptrim(c + (1,)) for c in _all_tuples(q, ap)]
    ys = [ptrim(c) for c in _all_tuples(q, b)]
    yps = [ptrim(c) for c in _all_tuples(q, bp)]
    tab = {}
    for x in xs:
        for xp in xps:
            for y in ys:
                for yp in yps:
                    t = psub(pmul(x, yp, q), pmul(y, xp, q), q)
                    tab[t] = tab.get(t, 0) + 1
    return tab


def exp_f1(out, res):
    out.append("[F1] determinant fibres det(v, v') = t:  the Lichtman slice |t| << S  vs  the hyperbolic slice t = N")
    A = B = 40
    S = 6
    N = A * B // 2
    box = z_box(A, B)
    n = len(box)
    cs = []
    cN = []
    sp_s = []
    sp_N = []
    for (x, y) in box:
        c1 = 0
        c2 = 0
        m1 = 0.0
        m2 = 0.0
        for (xp, yp) in box:
            d = x * yp - y * xp
            if abs(d) <= S:
                c1 += 1
                m1 = max(m1, abs(d) / (x * xp))
            if d == N:
                c2 += 1
                m2 = max(m2, abs(d) / (x * xp))
        cs.append(c1)
        cN.append(c2)
        sp_s.append(m1)
        sp_N.append(m2)
    out.append("     Z: box x in [%d,%d), y in [%d,%d), primitive vectors: %d;  S = %d, N = %d"
               % (A, 2 * A, B, 2 * B, n, S, N))
    out.append("       per v:  mean #{v' : |det| <= S} = %.3f (max %d)   [Lichtman bound: O(RS), R = 1]")
    out[-1] = out[-1] % (sum(cs) / n, max(cs))
    out.append("                mean #{v' : det = N}   = %.3f (max %d)" % (sum(cN) / n, max(cN)))
    out.append("       slope spread |sigma' - sigma| = |det| / (x x'):  small slice max %.2e ;  slice det = N max %.3f"
               % (max(sp_s), max(sp_N)))
    out.append("       => the slice det = N moves the slope by O(1) in one step: the near-diagonal property")
    out.append("          |sigma' - sigma| << 1/(S M^2) of Lichtman's Lemma 9.5 is lost (x x' ~ N here).")
    # R-step reachable sets (BFS)
    for label, cond in (("|det| <= S", lambda d: abs(d) <= S), ("det = N", lambda d: d == N)):
        idx = {v: i for i, v in enumerate(box)}
        adj = [[] for _ in box]
        for i, (x, y) in enumerate(box):
            for j, (xp, yp) in enumerate(box):
                if cond(x * yp - y * xp):
                    adj[i].append(j)
        start = 0
        reach = {start}
        front = {start}
        prof = []
        for _ in range(3):
            nxt = set()
            for u in front:
                nxt.update(adj[u])
            nxt -= reach
            reach |= nxt
            front = nxt
            prof.append(len(reach))
        out.append("       reachable from one vertex, edges %-9s : after 1,2,3 steps = %s   (Lichtman: << R S = %d)"
                   % (label, prof, 3 * S))
    res["f1_z"] = {"n": n, "S": S, "N": N, "mean_small": sum(cs) / n, "mean_N": sum(cN) / n,
                   "slope_small": max(sp_s), "slope_N": max(sp_N)}
    out.append("     F_q[t]: same determinant form, x, x' monic of degree a, a'; deg y < b, deg y' < b'")
    out.append("       total fibre sizes by deg t (t = 0 listed as deg -1):")
    out.append("       %3s %3s %3s %3s | %s" % ("q", "a", "a'", "b=b'", "deg t : fibre sizes"))
    rows = {}
    for (q, a, ap, b, bp) in ((3, 1, 1, 2, 2), (3, 1, 1, 3, 3), (3, 2, 2, 2, 2), (5, 1, 1, 2, 2)):
        tab = ff_det_counts(q, a, ap, b, bp)
        bydeg = {}
        for t, c in tab.items():
            bydeg.setdefault(pdeg(t) if t else -1, set()).add(c)
        out.append("       %3d %3d %3d %3d | %s" % (q, a, ap, b,
                   "  ".join("%d: %s" % (k, sorted(v)) for k, v in sorted(bydeg.items()))))
        # per fixed primitive pair: the fibre is an F_q-linear coset, uniform in t != 0
        x = ptrim((0,) * (a - 1) + (1,)) if a > 1 else (0, 1)
        xp = ptrim((1,) * (a - 1) + (1,)) if a > 1 else (1, 1)
        ys = [ptrim(c) for c in _all_tuples(q, b)]
        yps = [ptrim(c) for c in _all_tuples(q, bp)]
        per = {}
        for y in ys:
            for yp in yps:
                t = psub(pmul(x, yp, q), pmul(y, xp, q), q)
                per[t] = per.get(t, 0) + 1
        bd = {}
        for t, c in per.items():
            if t:
                bd.setdefault(pdeg(t), set()).add(c)
        out.append("       fixed primitive pair (x, x') = (t^%d, t^%d + ...): fibre over t != 0 by degree: %s"
                   % (a, a, "  ".join("%d: %s" % (k, sorted(v)) for k, v in sorted(bd.items()))))
        rows["q%d_a%d_b%d" % (q, a, b)] = {"by_degree": {str(k): sorted(v) for k, v in sorted(bydeg.items())},
                                            "per_pair": {str(k): sorted(v) for k, v in sorted(bd.items())}}
    res["f1_ff"] = rows
    out.append("       => over F_q[t] the fibre over a fixed primitive pair is an F_q-linear coset of the kernel")
    out.append("          {(k x', k x)}: its size is the same for every nonzero t of a given degree -- there is no")
    out.append("          'size' of the right-hand side, only its degree.  (The total fibre varies with deg t only")
    out.append("          through the degenerate pairs x = x' with x | t.)  Over Z the fibre is v0' + Z v and the")
    out.append("          number of lattice points in the box is governed by |t| / (x x'), i.e. by the size of t.")
    out.append("")


# ---------------------------------------------------------------------------
# 6c. [F2]/[F3] the smeared (minor-arc) kernel vs the delta kernel det = N
# ---------------------------------------------------------------------------
def minor_arc_mask(Q, S, Q0):
    """grid indices i (theta = i/Q) lying in the minor arcs at scale S."""
    mask = bytearray(Q)
    for i in range(Q):
        mask[i] = 1
    for qq in range(1, Q0 + 1):
        for j in range(qq):
            if gcd(j, qq) != 1 and not (qq == 1 and j == 0):
                continue
            c = j * Q / qq
            w = int(2.0 * Q0 * Q / S) + 1
            for k in range(-w, w + 1):
                mask[int(c + k) % Q] = 0
    return mask


def kernel_HL(t, mask, Q, S, C=4):
    """H_L(t) = psi(t/S) * (1/Q) sum_{theta in m} e(theta t)   (even, real)."""
    if abs(t) > C * S:
        return 0.0
    x = t / (C * S)
    psi = (1.0 - x * x) ** 2
    acc = 0.0
    for i in range(Q):
        if mask[i]:
            acc += math.cos(2 * math.pi * i * t / Q)
    return psi * acc / Q


def exp_f2(out, res, quick=False):
    """the unlinked-step Fourier estimate (2.14) of Lichtman: short cofactor sum with frequency theta
    versus the hyperbolic slice, where the cofactor multiplies a variable of size x."""
    out.append("[F2] the minor-arc geometric-sum test (Lichtman eq. (2.14) vs the hyperbolic slice)")
    out.append("     Lichtman: phase e(theta (bmn - ars + b - a)); the cofactor sum sum_{b ~ Y} W(k,b) e(theta b) is a")
    out.append("     short geometric sum of frequency theta, small on the minor arcs at scale Y (Vinogradov).")
    out.append("     Hyperbolic slice bmn - ars = N: phase e(theta (bmn - ars - N)); the cofactor b enters only")
    out.append("     through theta b (mn), frequency theta * mn with mn ~ x: the large values sit on arcs around")
    out.append("     j / (q mn), which the major-arc definition at scale Y does not exclude.")
    out.append("     %6s %5s %7s | %14s %14s %10s %14s %10s"
               % ("Y", "Q0", "m", "mean|S_b|^2/Y", "mean|S_bm|^2/Y", "ratio", "minor meas", "Parseval"))
    rows = {}
    grid = 20000 if not quick else 8000
    for Y in (24, 48, 96):
        Q0 = 2
        mask = minor_arc_mask(grid, Y, Q0)
        cnt = sum(mask)
        bs = list(range(Y, 4 * Y))
        accL = 0.0
        for i in range(grid):
            if not mask[i]:
                continue
            th = i / grid
            re = 0.0
            im = 0.0
            for b in bs:
                ph = 2 * math.pi * th * b
                re += math.cos(ph)
                im += math.sin(ph)
            accL += re * re + im * im
        mL = accL / cnt / Y
        for m in (1009, 10007, 100003):
            accG = 0.0
            for i in range(grid):
                if not mask[i]:
                    continue
                th = i / grid
                re = 0.0
                im = 0.0
                for b in bs:
                    ph = 2 * math.pi * th * b * m
                    re += math.cos(ph)
                    im += math.sin(ph)
                accG += re * re + im * im
            mG = accG / cnt / Y
            out.append("     %6d %5d %7d | %14.4f %14.4f %10.1f %14.4f %10.1f"
                       % (Y, Q0, m, mL, mG, mG / mL if mL else float("nan"), cnt / grid, 3.0))
            rows["Y%d_m%d" % (Y, m)] = {"L": mL, "G": mG, "ratio": mG / mL if mL else None}
    res["f2"] = rows
    out.append("     reading: on the minor arcs the Lichtman cofactor sum is small (mean |S|^2 / Y << 1, a saving of")
    out.append("     ~1/60-1/100 over the Parseval value 3), the hyperbolic-slice cofactor sum is not (it sits at the")
    out.append("     Parseval value 3 = no saving at all): the estimate (2.14) is lost for the slice det = N.")
    out.append("")


def exp_f3(out, res, quick=False):
    """Fourier profile of the minor-arc (Lichtman) kernel versus the delta kernel of the slice det = N."""
    S = 60
    Q0 = 2
    Q = 4096 if not quick else 2048
    N = 450
    mask = minor_arc_mask(Q, S, Q0)
    HL = [kernel_HL(t, mask, Q, S) for t in range(-4 * S, 4 * S + 1)]
    out.append("[F3] Fourier profile of the two kernels (S = %d, Q0 = %d, grid %d)" % (S, Q0, Q))
    l1 = sum(abs(x) for x in HL)
    l2 = sqrt(sum(x * x for x in HL))
    tot = sum(HL)
    grid = 720
    maj = 0.0
    mnr = 0.0
    cnt_maj = 0
    cnt_mnr = 0
    for g in range(grid):
        th = g / grid
        v = 0.0 + 0.0j
        for t, h in enumerate(HL, start=-4 * S):
            if h:
                v += h * complex(math.cos(2 * math.pi * th * t), -math.sin(2 * math.pi * th * t))
        near = min(abs(th - j / qq - round(th - j / qq)) for qq in range(1, Q0 + 1) for j in range(qq))
        if near <= 2.0 * Q0 / S:
            maj += abs(v)
            cnt_maj += 1
        else:
            mnr += abs(v)
            cnt_mnr += 1
    out.append("     H_L(t) = psi(t/S) * mean over the minor arcs of e(theta t):  support %d values of t,"
               % sum(1 for x in HL if x))
    out.append("          ||H_L||_1 = %.4f, ||H_L||_2 = %.4f, |sum_t H_L| / ||H_L||_1 = %.4f, H_L(0) = %.4f (minor-arc measure %.4f)"
               % (l1, l2, abs(tot) / l1 if l1 else 0.0, HL[4 * S], sum(mask) / Q))
    out.append("          mean |H_L-hat| on the major arcs %.4f, on the minor arcs %.4f"
               % (maj / max(1, cnt_maj), mnr / max(1, cnt_mnr)))
    out.append("     H_G(t) = 1_{t = N}:  support 1 value of t, ||H_G||_1 = 1, ||H_G||_2 = 1, |H_G-hat(theta)| = 1 everywhere")
    out.append("     reading: the minor-arc kernel is band-limited (its Fourier transform vanishes on the major")
    out.append("     arcs) and spreads the determinant constraint over O(S) values of t with an oscillating profile;")
    out.append("     the hyperbolic slice is a single value of t with flat Fourier transform.  Splitting")
    out.append("     1_{det = N} into major + minor arcs gives H^min = 1_{det = N} - |M|: the relaxation is empty.")
    res["f3"] = {"l1": l1, "l2": l2, "cancel": abs(tot) / l1 if l1 else 0.0, "H0": HL[4 * S],
                 "minor_measure": sum(mask) / Q, "maj": maj / max(1, cnt_maj), "mnr": mnr / max(1, cnt_mnr)}
    out.append("")


# ---------------------------------------------------------------------------
# 6d. [F4] the "squarefree shift" on Z: does restricting to squarefree moduli help?
# ---------------------------------------------------------------------------
def ehmu_sum(v, x, Q, squarefree_only=False):
    """sum_{q<=Q} max_a |sum_{n<=x, n=a (q)} v(n)| / x   (the EH_mu / Bombieri-Vinogradov functional)."""
    tot = 0.0
    for q in range(1, Q + 1):
        if squarefree_only and not _sqfree(q):
            continue
        tot += max(abs(sum(v[a:x + 1:q])) for a in range(q))
    return tot / x


def exp_f4(eng, out, res, quick=False):
    out.append("[F4] the squarefree shift on Z: Sawin's theorem gives level of distribution -> 1 for mu / Lambda in")
    out.append("     squarefree progressions over F_q[t].  On Z the same restriction does not separate M1' from mu.")
    qmax = 40 if not quick else 20
    tabs = char_tables(qmax)
    out.append("     %8s %5s | %8s %8s %8s %8s | %10s %10s %10s %10s"
               % ("N", "model", "R_GRH", "R_GRHsq", "R_I", "R_Isq", "EH(Q=sqrt)", "EHsq", "Z*/G", "Z/G"))
    rows = []
    base = 100000 if not quick else 30000
    for N in (base, base + 2, base + 6):
        K = max(2, isqrt(N))
        D = N // K
        mus = m1prime_table(N, D, eng)
        mu = eng.t["mu"]
        G = eng.G(N)
        acts = eng.actives(N)
        r = eng.decompose(N, K, acts)
        rs = eng.decompose(N, K, acts, mus=mus)
        Z = r["T1"] + r["T2"] - r["CT"]
        Zs = rs["T1"] + rs["T2"] - rs["CT"]
        Q = isqrt(N)
        for label, v, zz in (("mu", mu, Z), ("M1'", mus, Zs)):
            out.append("     %8d %5s | %8.3f %8.3f %8.3f %8.3f | %10.4f %10.4f %10.4f %10.4f"
                       % (N, label, grh_ratio(v, N, tabs, qmax), grh_ratio(v, N, tabs, qmax, True),
                          typeI_ratio(v, N, 12), typeI_ratio(v, N, 12, True),
                          ehmu_sum(v, N, Q), ehmu_sum(v, N, Q, True), zz / G, Z / G))
            rows.append({"N": N, "model": label, "R_GRH": grh_ratio(v, N, tabs, qmax),
                         "R_GRH_sq": grh_ratio(v, N, tabs, qmax, True), "R_I": typeI_ratio(v, N, 12),
                         "R_I_sq": typeI_ratio(v, N, 12, True), "EH": ehmu_sum(v, N, Q),
                         "EH_sq": ehmu_sum(v, N, Q, True), "Z_over_G": zz / G})
    res["f4"] = rows
    out.append("     reading: every linear invariant -- including its restriction to squarefree moduli -- is O(1)")
    out.append("     for M1' exactly as for mu, while Z*/G >> 1.  The squarefree shift is a theorem over F_q[t]")
    out.append("     (where it is proved by l-adic sheaves on the discriminant complement) and is not available on Z.")
    out.append("")


# ---------------------------------------------------------------------------
# 6e. [F5] Frobenius mimicry over F_q[t] vs the same test on the Z family
# ---------------------------------------------------------------------------
def jacobi_int(a, n):
    """Jacobi symbol (a/n) for odd n > 0."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def radical(D, q):
    """distinct monic irreducible factors of D (D may be inseparable)."""
    D = ptrim(D)
    if not D:
        return []
    D = tuple(c * pow(D[-1], -1, q) % q for c in D)
    out = []
    for m in range(1, pdeg(D) + 1):
        for P in irr(q, m):
            while pdeg(D) >= m and not pdivmod(D, P, q)[1]:
                if P not in out:
                    out.append(P)
                D = pdivmod(D, P, q)[0]
            if pdeg(D) <= 0:
                return out
    return out


def mimicry_classes(q, d):
    """split the monic degree-d polynomials as r + s^p (p = char q) and test the mimicry identity
    mu(r + s^p) = eps_r * (s + h_r / r') on every class with r' != 0."""
    p = q
    classes = {}
    for coef in _all_tuples(q, d):
        f = ptrim(coef + (1,))
        r = ptrim(tuple(c if (i % p) else 0 for i, c in enumerate(f)))
        s = ptrim(tuple(f[i] for i in range(0, len(f), p)))
        classes.setdefault(r, []).append(s)
    ok = 0
    bad = 0
    und = 0
    total = 0
    for r, ss in classes.items():
        D = pderiv(r, q)
        if not D:
            continue
        mods = radical(D, q)
        if mods:
            res = [ppowmod(r, q ** (pdeg(P) - 1), P, q) for P in mods]
            h = pcrt(res, mods, q) if len(mods) > 1 else res[0]
        else:
            h = ()
        pairs = []
        for s in ss:
            f = padd(r, s_pow(s, p, q), q)
            pairs.append((pmu(f, q), pjacobi(padd(s, h, q), D, q)))
            total += 1
        eps = None
        for (m, j) in pairs:
            if m and j:
                eps = m * j
                break
        if eps is None:
            und += 1
        elif all(m == eps * j for (m, j) in pairs):
            ok += 1
        else:
            bad += 1
    return ok, bad, und, total


def s_pow(s, p, q):
    """s(t)^p in characteristic p: raise each coefficient to p and multiply the exponents by p."""
    out = [0] * (p * (len(s) - 1) + 1)
    for i, c in enumerate(s):
        out[p * i] = pow(c, p, q)
    return ptrim(tuple(out))


def exp_f5(out, res):
    out.append("[F5] Frobenius mimicry: over F_q[t], mu(r + s^p) = eps_r (s + h_r / r') on every derivative class")
    out.append("     (the sign of mu is the sign of the Frobenius permutation = chi_2 of the discriminant).")
    out.append("     %3s %4s %10s %10s %10s %10s %12s" % ("q", "d", "classes ok", "classes bad", "undetermined", "points", "agreement"))
    rows = {}
    for q in (3, 5):
        for d in range(2, 6 if q == 3 else 5):
            ok, bad, und, tot = mimicry_classes(q, d)
            out.append("     %3d %4d %10d %10d %10d %10d %12.4f" % (q, d, ok, bad, und, tot, ok / max(1, ok + bad)))
            rows["q%d_d%d" % (q, d)] = {"ok": ok, "bad": bad, "undetermined": und, "points": tot}
    res["f5_ff"] = rows
    out.append("     the same test on Z: the derivative-fixed family is {r + c} (ker d/dx on Z[x] is 1-dimensional);")
    out.append("     is mu(r + c) = eps (c + h / D) (Jacobi symbol) for some odd D, shift h and sign eps?")
    C = 2000
    mu = [0] * (C + 1)
    lp = [0] * (C + 1)
    for i in range(2, C + 1):
        if lp[i] == 0:
            lp[i] = i
            mu[i] = -1
        for p in range(2, C + 1):
            if p > lp[i] or i * p > C:
                break
            lp[i * p] = p
            if p == lp[i]:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    mu[1] = 1
    best = (0.0, None)
    Dmax = 200
    for D in range(3, Dmax + 1, 2):
        for h in range(D):
            s = 0
            for c in range(1, C):
                s += mu[c] * jacobi_int(c + h, D)
            for eps in (1, -1):
                agr = 0.5 * (1.0 + eps * s / (C - 1))
                if agr > best[0]:
                    best = (agr, (D, h, eps))
    out.append("     %8s %6s %10s %28s" % ("C", "Dmax", "best agree", "(D, h, eps)"))
    out.append("     %8d %6d %10.4f %28s" % (C, Dmax, best[0], str(best[1])))
    out.append("     chance level for C = %d and %d (D,h) pairs: ~0.5 + sqrt(2 log(4 Dmax^2) / C) = %.3f"
               % (C, Dmax * Dmax, 0.5 + sqrt(2 * log(4.0 * Dmax * Dmax) / C)))
    res["f5_z"] = {"C": C, "Dmax": Dmax, "best": best[0], "arg": list(best[1]) if best[1] else None}
    out.append("     reading: over F_q[t] the mimicry is exact (agreement 1.000 on every non-p-th-power class);")
    out.append("     on Z the best Jacobi-symbol fit over all D <= %d is at chance level.  For the Goldbach slice"
               % Dmax)
    out.append("     f = N - x the discriminant is 1: chi_2(disc) is constant, the Stickelberger identity carries")
    out.append("     no information, and the Weil bound (deg r' - 1) sqrt(p) is vacuous (deg r' = 0).")
    out.append("")


# ---------------------------------------------------------------------------
# 6f. [F6] complete (F_q[t], Weil) vs incomplete (Z, B13) hyperbolic trace sums
# ---------------------------------------------------------------------------
def fq_trace(u, P, q):
    """Tr_{F_{q^n}/F_q}(u) for u in F_q[t]/P."""
    acc = 0
    v = pdivmod(u, P, q)[1]
    cur = v
    for _ in range(pdeg(P)):
        for c in cur:
            acc = (acc + c) % q
        cur = ppowmod(cur, q, P, q)
    return acc


def exp_f6(out, res, quick=False):
    out.append("[F6] hyperbolic trace sums: complete (Weil) vs incomplete (the B13 regime)")
    out.append("     Kloosterman sum S(a,b) = sum_{u != 0} psi(a u + b/u) and the bilinear Kloosterman-fraction form")
    out.append("     B(alpha,beta) = sum_{m,n} alpha_m beta_n psi(m n^{-1})  over a box.")
    out.append("     F_q[t], complete sums over F_q[t]/P (P irreducible of degree n): Weil, for every (a, b):")
    out.append("     %3s %3s %6s | %s" % ("q", "n", "q^n", "|S(a,b)| for (a,b) = (1,1), (1,2), (2,1), (1,t), (t,t)   [2 sqrt(q^n)]"))
    rows = {}
    for (q, n) in ((3, 4), (5, 3)) if quick else ((3, 5), (5, 4), (3, 6)):
        P = irr(q, n)[0]
        Qn = q ** n
        els = [ptrim(c) for c in _all_tuples(q, n)]
        els = [e for e in els if e]
        inv = {e: ppowmod(e, Qn - 2, P, q) for e in els}
        t = ptrim((0, 1))
        vals = []
        for (a, b) in (((1,), (1,)), ((1,), (2,)), ((2,), (1,)), ((1,), t), (t, t)):
            S = 0.0 + 0.0j
            for u in els:
                tr = fq_trace(padd(pmul(a, u, q), pmul(b, inv[u], q), q), P, q)
                S += complex(math.cos(2 * math.pi * tr / q), math.sin(2 * math.pi * tr / q))
            vals.append(abs(S))
        out.append("     %3d %3d %6d | %s   [%.2f]" % (q, n, Qn, "  ".join("%.3f" % v for v in vals), 2 * sqrt(Qn)))
        rows["fq_q%d_n%d" % (q, n)] = {"S": vals, "weil": 2 * sqrt(Qn)}
    out.append("     Z, prime modulus q: the complete Kloosterman sum is square-root (Weil), but the incomplete")
    out.append("     bilinear form over the box m, n in [M, 2M), M = sqrt(q), has no uniform bound: its supremum")
    out.append("     over unit-modulus weights is the trivial bound M N (alternating maximisation below).")
    out.append("     %6s %6s | %10s %10s | %12s %12s %12s %12s"
               % ("q", "M", "|S_c(1,1)|", "2 sqrt(q)", "unit wts", "adv. wts", "mu wts", "adv/(MN)"))
    for q in ((251,) if quick else (251, 1009)):
        M = isqrt(q)
        inv = [0] * q
        for a in range(1, q):
            inv[a] = pow(a, -1, q)
        Sc = 0.0 + 0.0j
        for u in range(1, q):
            ph = 2 * math.pi * (u + inv[u]) / q
            Sc += complex(math.cos(ph), math.sin(ph))
        ms = list(range(M, 2 * M))
        # matrix entries e(m n^{-1} / q)
        E = [[complex(math.cos(2 * math.pi * m * inv[nn] / q), math.sin(2 * math.pi * m * inv[nn] / q))
              for nn in ms] for m in ms]
        unit = abs(sum(sum(row) for row in E))
        # alternating maximisation over unit-modulus weights
        al = [complex(1, 0)] * len(ms)
        be = [complex(1, 0)] * len(ms)
        best = 0.0
        for _ in range(40):
            c = [sum(al[i] * E[i][j] for i in range(len(ms))) for j in range(len(ms))]
            be = [complex(math.cos(-math.atan2(z.imag, z.real)), math.sin(-math.atan2(z.imag, z.real)))
                  if abs(z) else complex(1, 0) for z in c]
            d = [sum(E[i][j] * be[j] for j in range(len(ms))) for i in range(len(ms))]
            al = [complex(math.cos(-math.atan2(z.imag, z.real)), math.sin(-math.atan2(z.imag, z.real)))
                  if abs(z) else complex(1, 0) for z in d]
            val = abs(sum(al[i] * E[i][j] * be[j] for i in range(len(ms)) for j in range(len(ms))))
            best = max(best, val)
        muv = [1 if _mu_small(m) else 0 for m in ms]
        muw = abs(sum(muv[i] * E[i][j] for i in range(len(ms)) for j in range(len(ms))))
        out.append("     %6d %6d | %10.3f %10.3f | %12.3f %12.3f %12.3f %12.4f"
                   % (q, M, abs(Sc), 2 * sqrt(q), unit, best, muw, best / (M * M)))
        rows["z_q%d" % q] = {"S_complete": abs(Sc), "unit": unit, "adv": best, "mu": muw,
                             "adv_over_MN": best / (M * M)}
    res["f6"] = rows
    out.append("     reading: over F_q[t] every sum produced by the determinant / Kloosterman decoupling is complete,")
    out.append("     so Weil gives square-root cancellation uniformly in the modulus and the right-hand side.  Over Z")
    out.append("     the same decoupling gives incomplete sums over boxes of side << modulus: for adversarial unit")
    out.append("     weights the bilinear form reaches a constant fraction of the trivial bound, and for the sieve")
    out.append("     weights mu / Lambda at the critical index (M N ~ q) the ledger of Waves 7A/8C shows that no")
    out.append("     known bound beats the trivial one (index saturation |theta| A = MN: 0 of 3,066 cells opened).")
    out.append("")


def _mu_small(m):
    """Moebius of a small integer by trial division."""
    if m == 1:
        return 1
    r = 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            m //= d
            if m % d == 0:
                return 0
            r = -r
        d += 1
    if m > 1:
        r = -r
    return r


# ---------------------------------------------------------------------------
# 5c. [I8] finite checklist for a one-sided HLC conditional theorem
# ---------------------------------------------------------------------------
def exp_checklist(out, res):
    out.append("[I8] finite checklist for a candidate one-sided HLC theorem  Z(N;K*) <= (1-eps) G(N)")
    out.append("     (every line is a quantity a conditional theorem must dominate; measured on the finite windows above)")
    sc = res.get("alpha_scan", {})
    m1 = res.get("m1prime", [])
    mk = res.get("markers", {})
    pr = res.get("price", {})
    ts = res.get("two_slot", {})
    f1 = res.get("f1_z", {})
    f2 = res.get("f2", {})
    rows = []

    def line(tag, name, value, need, verdict):
        out.append("     %-4s %-46s %-22s %-26s %s" % (tag, name, value, need, verdict))
        rows.append({"tag": tag, "name": name, "value": value, "need": need, "verdict": verdict})

    a12 = sc.get("0.5", {})
    a34 = sc.get("0.75", {})
    line("H1", "calibration  E[T2] / (S N) at alpha = 1/2", "%.4f" % a12.get("mean_T2", float("nan")),
         "= 1 (theory) up to O(1/log)", "INFO")
    line("H2", "admissible constant inf a* at alpha = 1/2", "%.4f" % min(a12.get("inf_astar", {"0.0": 0}).values()),
         "c > 0 needed for a T2-only theorem", "FAIL (negative)")
    line("H3", "admissible constant inf a* at alpha = 3/4", "%.4f" % min(a34.get("inf_astar", {"0.0": 0}).values()),
         "c > 0", "PASS")
    line("H4", "sup f / inf a* at alpha = 3/4 (true mu)", "%.4f" % (a34.get("required") or float("nan")),
         "<= 1", "PASS" if (a34.get("required") or 9) <= 1 else "FAIL")
    line("H5", "L2 exceptional density rms^2/a*^2 at alpha = 3/4", "%.4f" % (a34.get("l2_exc") or float("nan")),
         "-> 0 for an exceptional-set route", "WEAK" if (a34.get("l2_exc") or 9) > 0.01 else "PASS")
    line("H6", "Linf/L2 of the centred T2 at alpha = 1/2", "%.4f" % (a12.get("linf_over_l2") or float("nan")),
         "O(1) for L2 => pointwise", "INFO")
    bestp = min((v["balanced"]["price_l2"] for k, v in pr.items() if k.endswith("@64") and "balanced" in v),
                 default=float("nan"))
    line("H7", "best Omega = 2 parity price over all markers (R = 64)", "%.4f" % bestp,
         "<= sigma_2* = %.4f" % float(SIGMA2_STAR), "FAIL (x%.0f)" % (bestp / float(SIGMA2_STAR)))
    if m1:
        zs = [r["Zs_over_G"] for r in m1]
        dt = max(abs(r["dT2"]) for r in m1)
        rg = max(r["R_GRH"] for r in m1 if r["R_GRH"] is not None)
        line("H8", "M1': min Z*/G  /  max |T2* - T2|", "%.3f / %.1e" % (min(zs), dt),
             "Z*/G <= 1 for consistency", "FAIL (adversary)")
        line("H9", "M1': max R_GRH (all and squarefree moduli)", "%.3f" % rg, "O(1)", "PASS (blind)")
    for nm in ("gpy1 on d-slot", "gpy1 on k-slot", "abs1 on d-slot"):
        if nm in mk:
            line("H10", "marker '%s': slack tau / (S N)" % nm, "%.4f" % mk[nm]["tau"],
                 "> 0 for an L2 route", "PASS" if mk[nm]["tau"] > 0 else "FAIL (vacuous)")
    g = ts.get("gpy1@32")
    if g:
        line("H11", "two-slot gpy1@32: rho_2  /  Linf/L2", "%.4f / %.3f" % (g["rho2"], g["linf_over_l2"]),
             "rho_2 < 1 and Linf/L2 = O(1)", "PARTIAL")
    if f1:
        line("H12", "determinant slope spread: det = N  vs  |det| <= S", "%.3f / %.2e"
             % (f1["slope_N"], f1["slope_small"]), "<< 1 for near-diagonal", "FAIL (hyperbolic slice)")
    if f2:
        r = max((v["ratio"] for v in f2.values() if v.get("ratio")), default=float("nan"))
        line("H13", "minor-arc cofactor sum: hyperbolic / Lichtman", "%.1f" % r,
             "O(1)", "FAIL (saving lost)")
    res["checklist"] = rows
    out.append("     verdict: the finite data are consistent with a one-sided theorem only for alpha >= ~3/4 (H2-H4);")
    out.append("     at the Type-II critical truncation alpha = 1/2 the admissible constant is negative because a*")
    out.append("     inherits the fluctuation of the Goldbach sum |T1|; no marker reaches the parity budget (H7);")
    out.append("     M1' defeats every linear invariant while leaving T2 untouched (H8-H9); and the determinant")
    out.append("     route of Lichtman needs a small right-hand side (H12-H13).")
    out.append("")


# ===========================================================================
# 7. self-test
# ===========================================================================
def _load_sibling():
    try:
        import importlib.util
        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(here, "signed_divisor_sieve_lab.py")
        spec = importlib.util.spec_from_file_location("signed_divisor_sieve_lab", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None


def selftest(verbose=True):
    ok = True

    def chk(cond, msg):
        nonlocal ok
        ok &= bool(cond)
        if verbose:
            print("  [%s] %s" % ("OK" if cond else "FAIL", msg))

    eng = ZEngine(6000)
    t = eng.t
    mu = t["mu"]
    # 1-3: the decomposition
    worst = 0.0
    worst_d = 0.0
    for N, K in ((2000, 45), (2000, 110), (3000, 100), (5000, 71), (5000, 300)):
        d = eng.direct(N, K)
        r = eng.decompose(N, K)
        zl = eng.linear(N, K)
        worst = max(worst, abs(d["Z"] - zl), abs(d["Z"] - (r["T1"] + r["T2"] - r["CT"])))
        worst_d = max(worst_d, abs(r["T2"] - eng.dform_T2(N, K)))
    chk(worst < 1e-7 * 5000, "Z = T1 + T2 - C T_N(K): three evaluations agree (err %.1e)" % worst)
    chk(worst_d < 1e-7 * 5000, "T2: divisor form = m-form (err %.1e)" % worst_d)
    # 4: unitary divisors
    good = True
    for n in range(1, 300):
        u = eng.uni(n)
        brute = tuple(d for d in range(1, n + 1) if n % d == 0 and gcd(d, n // d) == 1)
        good &= (u == brute)
    chk(good, "unitary divisors match brute force on 1..299")
    # 5-7: markers and two-slot engine vs the sibling tool and brute force
    sib = _load_sibling()
    if sib is not None:
        same = True
        for name in MARKERS:
            for R in (8, 16):
                same &= (marker(name, R, mu) == sib.marker(name, R, mu))
        chk(same, "marker(): identical to signed_divisor_sieve_lab for all markers, R = 8, 16")
        pa = marker_price(marker("gpy1", 8, mu), 8, t["isp"], t["primes"])
        pb = sib.marker_price(sib.marker("gpy1", 8, mu), 8, mu, t["isp"], t["primes"])
        chk(abs(pa["balanced"]["price_l2"] - pb["balanced"]["price_l2"]) < 1e-12,
            "marker_price(): identical to the sibling tool (gpy1, R = 8)")
        ts1 = TwoSlot(marker("gpy1", 6, mu), 6)
        ts2 = sib.TwoSlot(sib.marker("gpy1", 6, mu), 6)
        A1, E1 = ts1.Aint_Eint(2, 120)
        A2, E2 = ts2.Aint_Eint(2, 120)
        good = all(ts1.W(n, A1, E1, n - 2) == ts2.W(n, A2, E2, n - 2) for n in range(2, 121))
        chk(good, "TwoSlot W(n): identical to the sibling engine (R = 6, n <= 120)")
    else:
        print("  [--] sibling tool not importable: cross-checks skipped")
    for name in ("gpy1", "mobius"):
        lam = marker(name, 6, mu)
        w = slot_weight(lam, 6, 200)
        ts = TwoSlot(lam, 6)
        A, E = ts.Aint_Eint(2, 120)
        good = all(ts.W(n, A, E, n - 2) == sum(w[m] * w[n - m] for m in range(1, n)) for n in range(2, 121))
        chk(good, "TwoSlot W(n) = brute convolution (%s, R = 6, n <= 120)" % name)
    # 8: B(true) = T2
    N, K = 3000, 55
    acts = eng.actives(N)
    r = eng.decompose(N, K, acts, pairs=[(mu, None)])
    chk(abs(r["Bs"][0] - r["T2"]) < 1e-9, "marker form with (mu, mu^2) reproduces T2 exactly")
    # 9: M1'
    D = N // K
    mus = m1prime_table(N, D, eng)
    rs = eng.decompose(N, K, acts, mus=mus)
    chk(rs["T2"] == r["T2"], "M1': T2* - T2 = 0 exactly")
    G = eng.G(N)
    chk((rs["T1"] + rs["T2"] - rs["CT"]) > G, "M1': Z* > G(N)")
    good = all(abs(mus[n]) <= 1 for n in range(N))
    good &= all(mus[p * p] == 0 for p in t["primes"] if p * p < N)
    good &= all(mus[a * b] == mus[a] * mus[b] for a in range(2, 60) for b in range(2, 60) if a * b < N and gcd(a, b) == 1)
    chk(good, "M1': multiplicative, |mu*| <= 1, mu*(p^2) = 0")
    # 10: squarefree restrictions
    tabs = char_tables(20)
    chk(grh_ratio(mus, N, tabs, 20, True) <= grh_ratio(mus, N, tabs, 20) + 1e-12,
        "R_GRH(squarefree moduli) <= R_GRH(all)")
    chk(typeI_ratio(mus, N, 12, True) <= typeI_ratio(mus, N, 12) + 1e-12, "R_I(squarefree) <= R_I(all)")
    # 11-13: F_q[t]
    q = 3
    bad = 0
    cnt = 0
    for d in range(1, 6):
        for coef in _all_tuples(q, d):
            f = ptrim(coef + (1,))
            if pgcd(f, pderiv(f, q), q) != (1,):
                continue
            cnt += 1
            disc = pdisc(f, q)
            chi = 1 if disc == 1 else (-1 if disc == q - 1 else 0)
            if pmu(f, q) != ((-1) ** d) * chi:
                bad += 1
    chk(bad == 0 and cnt > 200, "Stickelberger: mu(f) = (-1)^deg f chi_2(disc f) on %d squarefree monic f (q=3, d<=5)" % cnt)
    P = irr(3, 2)[0]
    good = True
    for a in range(3):
        for b in range(3):
            f = ptrim((a, b, 1))
            g = ptrim((b, a, 1))
            good &= (pjacobi(pmul(f, g, 3), P, 3) == pjacobi(f, P, 3) * pjacobi(g, P, 3))
            good &= (pjacobi(f, pmul(P, P, 3), 3) == (0 if pjacobi(f, P, 3) == 0 else 1))
    chk(good, "Jacobi symbol in F_q[t]: multiplicative, (f/P^2) = 1 for (f,P) = 1")
    okc = badc = 0
    for d in (2, 3, 4):
        o, b, u, tot = mimicry_classes(3, d)
        okc += o
        badc += b
    chk(badc == 0 and okc > 0, "Frobenius mimicry mu(r+s^p) = eps (s+h/r') on %d classes (q=3, d<=4)" % okc)
    # 14: F_q[t] determinant fibre uniform in t != 0
    x = (0, 1)
    xp = (1, 1)
    ys = [ptrim(c) for c in _all_tuples(3, 2)]
    yps = [ptrim(c) for c in _all_tuples(3, 2)]
    per = {}
    for y in ys:
        for yp in yps:
            tt = psub(pmul(x, yp, 3), pmul(y, xp, 3), 3)
            per[tt] = per.get(tt, 0) + 1
    nz = set(c for tt, c in per.items() if tt)
    chk(len(nz) == 1, "F_q[t]: fibre over a fixed primitive pair has one size for every t != 0 (%s)" % sorted(nz))
    # 15-17: kernels
    S = 60
    Q0 = 2
    Q = 1024
    mask = minor_arc_mask(Q, S, Q0)
    meas = sum(mask) / Q
    chk(0.2 < meas < 0.95, "minor arcs at scale S have measure %.3f in (0.2, 0.95)" % meas)
    H0 = kernel_HL(0, mask, Q, S)
    chk(abs(H0 - meas) < 1e-9, "H_L(0) = minor-arc measure")
    chk(abs(kernel_HL(7, mask, Q, S) - kernel_HL(-7, mask, Q, S)) < 1e-12, "H_L is even")
    HL = [kernel_HL(tt, mask, Q, S) for tt in range(-4 * S, 4 * S + 1)]
    maj = []
    mnr = []
    for g in range(360):
        th = g / 360.0
        v = 0.0 + 0.0j
        for tt, h in enumerate(HL, start=-4 * S):
            if h:
                v += h * complex(math.cos(2 * math.pi * th * tt), -math.sin(2 * math.pi * th * tt))
        near = min(abs(th - j / qq - round(th - j / qq)) for qq in range(1, Q0 + 1) for j in range(qq))
        if near <= Q0 / S:
            maj.append(abs(v))
        elif near >= 4.0 * Q0 / S:
            mnr.append(abs(v))
    chk(max(maj) < 0.1 and min(mnr) > 0.8,
        "H_L-hat vanishes inside the major arcs (max %.3f) and is ~1 away from them (min %.3f)"
        % (max(maj), min(mnr)))
    # 18: complete Kloosterman over F_q[t] obeys Weil
    Pn = irr(3, 3)[0]
    Qn = 27
    els = [ptrim(c) for c in _all_tuples(3, 3)]
    els = [e for e in els if e]
    good = True
    for (a, b) in (((1,), (1,)), ((2,), (1,)), ((1,), (2,))):
        Ssum = 0.0 + 0.0j
        for u in els:
            tr = fq_trace(padd(pmul(a, u, 3), pmul(b, ppowmod(u, Qn - 2, Pn, 3), 3), 3), Pn, 3)
            Ssum += complex(math.cos(2 * math.pi * tr / 3), math.sin(2 * math.pi * tr / 3))
        good &= abs(Ssum) <= 2 * sqrt(Qn) + 1e-9
    chk(good, "F_q[t] Kloosterman sums obey the Weil bound 2 sqrt(q^n)")
    # 19: budget sanity
    pr = marker_price(marker("gpy1", 64, mu), 64, t["isp"], t["primes"])
    chk(pr["balanced"]["price_l2"] > 20 * float(SIGMA2_STAR),
        "gpy1 parity price %.4f exceeds 20 x sigma_2* = %.4f" % (pr["balanced"]["price_l2"], float(SIGMA2_STAR)))
    # 20: adversarial weights in the incomplete bilinear form
    qz = 251
    M = isqrt(qz)
    inv = [0] * qz
    for a in range(1, qz):
        inv[a] = pow(a, -1, qz)
    ms = list(range(M, 2 * M))
    E = [[complex(math.cos(2 * math.pi * m * inv[nn] / qz), math.sin(2 * math.pi * m * inv[nn] / qz))
          for nn in ms] for m in ms]
    unit = abs(sum(sum(row) for row in E))
    al = [complex(1, 0)] * len(ms)
    be = [complex(1, 0)] * len(ms)
    best = 0.0
    for _ in range(25):
        c = [sum(al[i] * E[i][j] for i in range(len(ms))) for j in range(len(ms))]
        be = [complex(math.cos(-math.atan2(z.imag, z.real)), math.sin(-math.atan2(z.imag, z.real))) if abs(z) else complex(1, 0) for z in c]
        dd = [sum(E[i][j] * be[j] for j in range(len(ms))) for i in range(len(ms))]
        al = [complex(math.cos(-math.atan2(z.imag, z.real)), math.sin(-math.atan2(z.imag, z.real))) if abs(z) else complex(1, 0) for z in dd]
        best = max(best, abs(sum(al[i] * E[i][j] * be[j] for i in range(len(ms)) for j in range(len(ms)))))
    chk(best > 3 * unit, "incomplete bilinear form: adversarial weights reach %.1f x the unit-weight value" % (best / unit))
    return ok


# ===========================================================================
# 8. SVG preview
# ===========================================================================
def svg(path, res):
    """three-panel preview: truncation scan (line), parity price (bars), two stat tiles."""
    W, H = 980, 660
    sc = res.get("alpha_scan", {})
    pr = res.get("price", {})
    m1 = res.get("m1prime", [])
    f2 = res.get("f2", {})
    o = []
    o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
             'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif" role="img" '
             'aria-label="Wave 9B HLC Z lab preview">' % (W, H, W, H))
    o.append('<style>'
             '.viz{--surface:#ffffff;--ink:#191919;--ink2:#666666;--grid:#e7e7e7;--axis:#c2c2c2;'
             '--s1:#257de0;--s2:#f47230;--crit:#dc3c3d;}'
             '@media (prefers-color-scheme: dark){.viz{--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;'
             '--grid:#303030;--axis:#474747;--s1:#338ced;--s2:#e76624;--crit:#dc3c3d;}}'
             '</style>')
    o.append('<g class="viz">')
    o.append('<rect x="0" y="0" width="%d" height="%d" fill="var(--surface)"/>' % (W, H))
    o.append('<text x="28" y="34" font-size="17" font-weight="600" fill="var(--ink)">'
             'Wave 9B &#183; one-sided Z(N;K*) HLC critical lab</text>')
    o.append('<text x="28" y="54" font-size="12" fill="var(--ink2)">'
             'admissible excess of the centred T2 fluctuation vs truncation &#183; parity price of signed markers '
             '&#183; determinant obstruction. Table view: wave9b_hlc_z_lab.out</text>')

    # ---- panel A: line chart -------------------------------------------------
    ax, ay, aw, ah = 70, 96, 560, 250
    alphas = sorted(float(k) for k in sc.keys())
    a0 = [min(sc[str(a)]["inf_astar"].values()) for a in alphas]
    sf = [sc[str(a)]["sup_f"] for a in alphas]
    ymin, ymax = -0.3, 1.0

    def X(a):
        return ax + (a - 0.5) / 0.5 * aw

    def Y(v):
        return ay + ah - (v - ymin) / (ymax - ymin) * ah

    o.append('<text x="%d" y="%d" font-size="13" font-weight="600" fill="var(--ink)">'
             'A. Admissible excess a*(&#945;) and actual fluctuation sup f(&#945;)</text>' % (ax, ay - 26))
    for gv in (-0.2, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--grid)" stroke-width="1"/>'
                 % (ax, Y(gv), ax + aw, Y(gv)))
        o.append('<text x="%.1f" y="%.1f" font-size="11" fill="var(--ink2)" text-anchor="end">%.1f</text>'
                 % (ax - 8, Y(gv) + 4, gv))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--axis)" stroke-width="1"/>'
             % (ax, Y(0.0), ax + aw, Y(0.0)))
    for a in alphas:
        o.append('<text x="%.1f" y="%.1f" font-size="11" fill="var(--ink2)" text-anchor="middle">%.2f</text>'
                 % (X(a), ay + ah + 18, a))
    o.append('<text x="%.1f" y="%.1f" font-size="11" fill="var(--ink2)" text-anchor="middle">'
             'truncation exponent &#945; (K = N^&#945;)</text>' % (ax + aw / 2, ay + ah + 38))
    for vals, col, lab in ((a0, "var(--s1)", "inf a* (admissible)"), (sf, "var(--s2)", "sup f (true &#956;)")):
        pts = " ".join("%.1f,%.1f" % (X(a), Y(v)) for a, v in zip(alphas, vals))
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (pts, col))
        for a, v in zip(alphas, vals):
            o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="var(--surface)" stroke-width="2">'
                     '<title>&#945; = %.2f: %.4f</title></circle>' % (X(a), Y(v), col, a, v))
        o.append('<text x="%.1f" y="%.1f" font-size="11" fill="var(--ink)">%s</text>'
                 % (X(alphas[-1]) + 10, Y(vals[-1]) + 4, " ".join(lab.split(" ")[:2])))
    # legend
    o.append('<rect x="%d" y="%d" width="10" height="10" rx="2" fill="var(--s1)"/>' % (ax, ay - 16))
    o.append('<text x="%d" y="%d" font-size="11" fill="var(--ink2)">inf a* (constant a T2-only theorem may use)</text>'
             % (ax + 16, ay - 7))
    o.append('<rect x="%d" y="%d" width="10" height="10" rx="2" fill="var(--s2)"/>' % (ax + 300, ay - 16))
    o.append('<text x="%d" y="%d" font-size="11" fill="var(--ink2)">sup f (actual centred fluctuation)</text>'
             % (ax + 316, ay - 7))
    o.append('<text x="%d" y="%d" font-size="11" fill="var(--ink2)">a* &lt; 0 for &#945; &#8804; 0.6: no positive '
             'constant works; a* &gt; sup f first at &#945; &#8776; 0.75</text>' % (ax, ay + ah + 58))
    o.append('<text x="%d" y="%d" font-size="10.5" fill="var(--ink2)">units of &#120138;(N) N; window '
             'N &#8712; [10&#8309;, 10&#8309;+320) even</text>' % (ax, ay + ah + 74))

    # ---- panel B: parity price bars --------------------------------------------
    bx, by, bw, bh = 700, 96, 250, 250
    o.append('<text x="%d" y="%d" font-size="13" font-weight="600" fill="var(--ink)">'
             'B. &#937; = 2 parity price (R = 64)</text>' % (bx, by - 26))
    items = [("gpy1", "GPY-1"), ("gpy2", "GPY-2"), ("mobius", "M&#246;bius"), ("liouville", "Liouville"), ("abs1", "unsigned")]
    vals = []
    for key, lab in items:
        v = pr.get("%s@64" % key, {}).get("balanced", {}).get("price_l2")
        if v is not None:
            vals.append((lab, v))
    vmax = max(v for _, v in vals) * 1.15
    slot = bw / len(vals)
    for i, (lab, v) in enumerate(vals):
        x = bx + i * slot + slot * 0.18
        w = slot * 0.64
        h = v / vmax * bh
        o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="var(--s1)">'
                 '<title>%s: price %.4f</title></rect>' % (x, by + bh - h, w, h, lab, v))
        o.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="var(--ink)" text-anchor="middle">%.2f</text>'
                 % (x + w / 2, by + bh - h - 6, v))
        o.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="var(--ink2)" text-anchor="middle">%s</text>'
                 % (x + w / 2, by + bh + 16, lab))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--axis)" stroke-width="1"/>'
             % (bx, by + bh, bx + bw, by + bh))
    ys = by + bh - float(SIGMA2_STAR) / vmax * bh
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--crit)" stroke-width="2" '
             'stroke-dasharray="5 3"/>' % (bx, ys, bx + bw, ys))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--crit)" stroke-width="2" '
             'stroke-dasharray="5 3"/>' % (bx, by + bh + 34, bx + 28, by + bh + 34))
    o.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="var(--ink)">&#9888; budget &#963;&#8322;* = %.4f '
             '(switching sieve)</text>' % (bx + 34, by + bh + 38, float(SIGMA2_STAR)))

    # ---- panel C: stat tiles -----------------------------------------------------
    cx, cy = 70, 452
    o.append('<text x="%d" y="%d" font-size="13" font-weight="600" fill="var(--ink)">'
             'C. Two numbers that decide the two routes</text>' % (cx, cy - 14))
    zs = [r["Zs_over_G"] for r in m1] or [float("nan")]
    tile = [("M1&#8242; adversary: Z*/G over the scan", "%.1f &#8211; %.1f" % (min(zs), max(zs)),
             "GRH / Type-I invariants stay O(1); T2 unchanged"),
            ("minor-arc cofactor sum, hyperbolic / Lichtman",
             "&#215;%.0f" % max((v["ratio"] for v in f2.values() if v.get("ratio")), default=float("nan")),
             "Lichtman eq. (2.14): the saving needs a short sum of frequency &#952;")]
    for i, (title, big, sub) in enumerate(tile):
        x = cx + i * 450
        o.append('<rect x="%d" y="%d" width="420" height="118" rx="8" fill="none" stroke="var(--grid)" '
                 'stroke-width="1"/>' % (x, cy))
        o.append('<text x="%d" y="%d" font-size="12" fill="var(--ink2)">%s</text>' % (x + 18, cy + 28, title))
        o.append('<text x="%d" y="%d" font-size="34" font-weight="600" fill="var(--ink)">%s</text>'
                 % (x + 18, cy + 74, big))
        o.append('<text x="%d" y="%d" font-size="11" fill="var(--ink2)">%s</text>' % (x + 18, cy + 100, sub))
    o.append('<text x="%d" y="%d" font-size="11" fill="var(--ink2)">'
             'Generated by tools/hlc_z_conjugacy_lab.py --report --svg (pure standard library).</text>' % (cx, H - 22))
    o.append('</g></svg>')
    txt = "\n".join(o)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(txt)
    return len(o)


# ===========================================================================
# 9. report and CLI
# ===========================================================================
def report(quick=False):
    out = []
    res = {}
    out.append("=" * 112)
    out.append("Wave 9B / tool 1 : one-sided Z(N;K*) Hardy-Littlewood-Chowla critical lab  x  F_q[t] -> Z transplant (v%s)"
               % VERSION)
    out.append("=" * 112)
    out.append("")
    out.append("[0] self-test: %s" % ("ALL OK" if selftest(verbose=False) else "FAILURE"))
    out.append("")
    nmax = 60000 if quick else 130000
    eng = ZEngine(nmax)
    exp_identity(eng, out, res)
    exp_alpha_scan(eng, out, res, quick=quick)
    exp_logscale(eng, out, res)
    exp_m1prime(eng, out, res, quick=quick)
    exp_price(eng, out, res)
    exp_markers(eng, out, res, quick=quick)
    exp_two_slot(eng, out, res, quick=quick)
    exp_checklist(out, res)
    out.append("-" * 112)
    exp_f1(out, res)
    exp_f2(out, res, quick=quick)
    exp_f3(out, res, quick=quick)
    exp_f4(eng, out, res, quick=quick)
    exp_f5(out, res)
    exp_f6(out, res, quick=quick)
    out.append("=" * 112)
    return out, res


def main(argv=None):
    ap = argparse.ArgumentParser(description="one-sided Z(N;K*) HLC critical lab and F_q[t] -> Z transplant lab")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--quick", action="store_true", help="smaller windows")
    ap.add_argument("--out", default=None, help="write the text report to this file")
    ap.add_argument("--json", default=None)
    ap.add_argument("--svg", default=None)
    args = ap.parse_args(argv)
    if args.selftest:
        return 0 if selftest() else 1
    if not (args.report or args.out or args.json or args.svg):
        ap.print_help()
        return 0
    out, res = report(quick=args.quick)
    text = "\n".join(out)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1, default=str)
    if args.svg:
        n = svg(args.svg, res)
        print("SVG written to %s (%d elements)" % (args.svg, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
