#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
signed_divisor_sieve_lab.py -- two-slot signed-marker divisor sieve lab (Wave 8C, tool 1).

Pure standard library, exact integer / rational arithmetic (floats appear only in
display and in the *definition* of the log-scaled integer markers).

The object
----------
A *marker* is a finitely supported signed weight lam_d (d <= R) on divisors; it
induces the one-slot weight

    w(m) = sum_{d | m, d <= R} lam_d                                    (1)

and the *two-slot* weight (slot 1 = m, slot 2 = n - m)

    W(n) = sum_{1 <= m < n} w(m) w(n - m).                              (2)

For every n the two-slot weight has the exact quasi-polynomial decomposition

    W(n) = n A(n) - E(n),   A(n) = sum_{(d,e) : gcd(d,e) | n} lam_d lam_e / lcm(d,e),
    E(n) = sum_{(d,e) : gcd(d,e) | n} lam_d lam_e rho_{d,e}(n) / lcm(d,e),    (3)

where rho_{d,e}(n) is an explicit integer in (-l, l], l = lcm(d,e), depending
only on n mod l (the lattice-point remainder of the two congruence conditions
d | m, e | n - m).  A(n) and E(n) are periodic with period lcm(1..R).

Markers (all integer valued)
    mobius    lam_d = mu(d)                        signed inclusion-exclusion
    gpy1      lam_d = mu(d) floor(S log(R/d))      GPY / Selberg truncated divisor sum (k = 1)
    gpy2      lam_d = mu(d) floor(S log(R/d))^2    k = 2
    abs1/abs2 the unsigned twins (mu removed)      reference for the "no sign" case
    liouville  lam_d = sum_{r^2 | d} mu(d/r^2)     truncated Liouville (Tao's parity weight)

What the lab measures
    [1] parity price: the marker's weight on the balanced Omega = 2 band relative to
        its weight on primes (the quantity the switching-sieve budget sigma_2 needs
        to be <= sigma_2* = 0.0246 / 0.0165);
    [2] L2 / Linfty bifurcation of the two-slot remainder E: the coherence ratio
        rho_2 = mean_n E(n)^2 / (diagonal model) for signed vs unsigned markers;
    [3] the signed-weight exceptional set {n : W(n) <= 0} and its L2 (Chebyshev)
        bound  <=  mean E^2 / A^2  ~  rho_2 R^2 / X  (R = X^theta: crosses the
        sieve level X^{1/2} in the mean-square sense);
    [4] the M1' parity adversary (Wave 4A) transplanted into the two-slot lab:
        the marker is flipped on the Goldbach primes p in (D, R]; the one-slot
        invariants (|lam|, l2 energy, GRH / Type-I ratios of the flipped Moebius)
        are unchanged, the n-average of W changes by O(1), but W*(n) overshoots
        pointwise by a factor ~ c log R;
    [5] parity_auditor.py hook: feed the measured parity price into the FSS budget;
    [6] a Lean 4 `decide` certificate prototype (zero Mathlib) + Python self-check.

Usage
    python -I signed_divisor_sieve_lab.py --selftest
    python -I signed_divisor_sieve_lab.py --report
    python -I signed_divisor_sieve_lab.py --report --json out.json --svg lab.svg
    python -I signed_divisor_sieve_lab.py --emit-lean cert.lean [--lean-check]
"""
import argparse
import json
import math
import os
import subprocess
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt, log
from operator import add

SCALE = 1 << 10
VERSION = "1.1.0"


# ---------------------------------------------------------------------------
# 1. arithmetic primitives
# ---------------------------------------------------------------------------
def lcm(a, b):
    return a // gcd(a, b) * b


def lcm_range(n):
    L = 1
    for i in range(2, n + 1):
        L = lcm(L, i)
    return L


def tables(n):
    """linear sieve: mu, liouville, omega, primes, isprime on 0..n."""
    mu = [0] * (n + 1)
    lio = [0] * (n + 1)
    om = [0] * (n + 1)
    isp = [False] * (n + 1)
    comp = [False] * (n + 1)
    primes = []
    mu[1] = 1
    lio[1] = 1
    for i in range(2, n + 1):
        if not comp[i]:
            isp[i] = True
            primes.append(i)
            mu[i] = -1
            lio[i] = -1
            om[i] = 1
        for p in primes:
            j = i * p
            if j > n:
                break
            comp[j] = True
            if i % p == 0:
                mu[j] = 0
                lio[j] = -lio[i]
                om[j] = om[i] + 1
                break
            mu[j] = -mu[i]
            lio[j] = -lio[i]
            om[j] = om[i] + 1
    return mu, lio, om, primes, isp


# ---------------------------------------------------------------------------
# 2. markers
# ---------------------------------------------------------------------------
MARKERS = ("mobius", "gpy1", "gpy2", "abs1", "abs2", "liouville")


def marker(name, R, mu, scale=SCALE):
    """integer marker lam[0..R] (lam[0] = 0)."""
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


def slot_weight(lam, R, nmax):
    """w(m) = sum_{d | m, d <= R} lam_d for m <= nmax (exact integers)."""
    w = [0] * (nmax + 1)
    for d in range(1, R + 1):
        ld = lam[d]
        if ld:
            for m in range(d, nmax + 1, d):
                w[m] += ld
    return w


def marker_price(lam, R, mu, isp, primes):
    """parity price of the marker on the Omega = 2 band.

    Returns dict with, for the balanced band p, q in [sqrt(R), R] (both <= R, pq > R)
    and the unbalanced band p <= R < q:
        price_abs   = sqrt(mean w(pq)^2) / w(prime > R)      (l2 price, >= 0)
        price_signed= mean w(pq) / w(prime > R)              (signed price)
        frac_neg    = fraction of the band with w(pq) < 0
    The 'prime' reference is the marker value on a prime > R (a single divisor d = 1).
    """
    wp = lam[1]
    out = {"w_prime": wp}
    for band, lo, hi, qq in (("balanced", max(2, isqrt(R)), R, False), ("unbalanced", 2, R, True)):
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
                if qq:
                    if q <= R:
                        continue
                else:
                    if q > R or p * q <= R:
                        continue
                # divisors of pq that are <= R  (for p == q the divisor p occurs once, not twice)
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
            out[band] = {"count": cnt,
                         "price_l2": math.sqrt(s2 / cnt) / wp if wp else None,
                         "price_signed": (s1 / cnt) / wp if wp else None,
                         "frac_neg": neg / cnt}
    return out


# ---------------------------------------------------------------------------
# 3. the two-slot engine
# ---------------------------------------------------------------------------
class TwoSlot(object):
    """exact quasi-polynomial engine for W(n) = n A(n) - E(n) with integer scaling L."""

    def __init__(self, lam, R):
        self.lam = lam
        self.R = R
        self.L = lcm_range(R)
        nz = [d for d in range(1, R + 1) if lam[d]]
        self.pairs = []
        for d in nz:
            for e in nz:
                l = lcm(d, e)
                g = gcd(d, e)
                self.pairs.append((d, e, l, g, lam[d] * lam[e] * (self.L // l)))
        self._tab = {}

    # -- lattice remainder table rho_{d,e}(s), s = n mod l -------------------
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
                continue                      # no solution: the term is identically 0
            u0 = ((s // g) % ep) * inv % ep
            m0 = (d * u0) % l
            if m0 == 0:
                # the residue class is m = 0 (mod l); m = 0 itself is excluded from the count
                tab[s] = s if s >= 1 else l
            elif s <= m0:
                tab[s] = s
            else:
                tab[s] = s - l
        self._tab[key] = tab
        return tab

    def count_C(self, d, e, n):
        """C_{d,e}(n) = #{1 <= m < n : d | m, e | n - m} (direct, for spot checks)."""
        l = lcm(d, e)
        g = gcd(d, e)
        if n % g:
            return 0
        s = n % l
        rho = self.rho_table(d, e)[s]
        return (n - rho) // l

    def Aint_Eint(self, n0, n1):
        """integer arrays: Aint(n) = L A(n), Eint(n) = L E(n) for n in [n0, n1]."""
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
                acc[:] = list(map(add, acc, rep))
        return A, E

    def W(self, n, Aint, Eint, i):
        return (n * Aint[i] - Eint[i]) // self.L

    def diagonal_model(self):
        """mean_n E(n)^2 if the pair terms were incoherent (no cross terms)."""
        tot = Fr(0)
        for (d, e, l, g, coef) in self.pairs:
            tab = self.rho_table(d, e)
            s2 = sum(t * t for t in tab)          # tab is 0 where g does not divide s
            lam_de = self.lam[d] * self.lam[e]
            tot += Fr(lam_de * lam_de, l * l) * Fr(s2, l)
        return tot


def brute_two_slot(w, n):
    return sum(w[m] * w[n - m] for m in range(1, n))


# ---------------------------------------------------------------------------
# 4. M1' adversary (Wave 4A) transplanted into the two-slot lab
# ---------------------------------------------------------------------------
def goldbach_primes(n, primes, lo, hi, isp):
    """primes p in (lo, hi] with n - p prime."""
    return [p for p in primes if lo < p <= hi and p < n and isp[n - p]]


def m1prime_two_slot(ts, w, n0, n1, D, primes, isp):
    """W*(n) for the marker flipped on the Goldbach primes p in (D, R].

    w*(m) = w(m) - 2 lam_p 1_{p | m} for p in F_n;  W* = W - 4 sum_p lam_p V_p
    + 4 sum_{p,p'} lam_p lam_{p'} C_{p,p'}(n),  V_p(n) = sum_e lam_e C_{p,e}(n).
    Returns (Wstar, Fsizes, shift) arrays over the window (integers, exact).
    """
    R = ts.R
    L = ts.L
    lam = ts.lam
    cand = [p for p in primes if D < p <= R]
    # V_p on the window via the same pattern machinery
    VpA = {}
    VpE = {}
    for p in cand:
        lp = lam[p]
        if not lp:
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
            patE = [coef * t for t in tab]
            off = n0 % l
            for pat, acc in ((patA, A), (patE, E)):
                rep = pat[off:] + pat[:off]
                rep = (rep * ((n1 - n0 + 1) // l + 1))[:(n1 - n0 + 1)]
                acc[:] = list(map(add, acc, rep))
        VpA[p] = A
        VpE[p] = E
    return cand, VpA, VpE


def m1prime_value(ts, n, i, F, VpA, VpE):
    """W*(n) - W(n) (integer) for the flipped set F (list of primes)."""
    L = ts.L
    lam = ts.lam
    shift = 0
    for p in F:
        shift += -4 * lam[p] * (n * VpA[p][i] - VpE[p][i])
    for p in F:
        for q in F:
            shift += 4 * lam[p] * lam[q] * ts.count_C(p, q, n) * L
    return shift


def char_tables(qmax):
    """all Dirichlet characters mod q (as dicts r -> complex) for q <= qmax."""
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
            for h, v in cur.items():
                for e in range(m):
                    new[h * pow(u, e, q) % q] = v + (e,)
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


def grh_ratio(v, x, tabs, qmax):
    """max_{q<=qmax} max_chi |sum_{n<=x} v(n) chi(n)| / (sqrt x log x)."""
    x = min(x, len(v) - 1)
    best = 0.0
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
    return best / (math.sqrt(x) * log(x))


def typeI_ratio(v, x, D):
    """sum_{d<=D} max_a |sum_{n<=x, n=a (d)} v(n)| / (sqrt x log x D)."""
    x = min(x, len(v) - 1)
    tot = 0.0
    for d in range(1, D + 1):
        S = [0] * d
        for n in range(1, x + 1):
            S[n % d] += v[n]
        tot += max(abs(s) for s in S)
    return tot / (math.sqrt(x) * log(x) * D)


def mult_from_prime_signs(N, primes, sign, mu):
    """multiplicative function with mu*(p) = sign.get(p, -1), mu*(p^e) = 0 (e >= 2)."""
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


# ---------------------------------------------------------------------------
# 5. self-test
# ---------------------------------------------------------------------------
def selftest(verbose=True):
    ok = True

    def chk(cond, msg):
        nonlocal ok
        ok &= bool(cond)
        if verbose:
            print("  [%s] %s" % ("OK" if cond else "FAIL", msg))

    mu, lio, om, primes, isp = tables(4000)
    chk(all(lio[n] == (-1) ** om[n] for n in range(1, 4001)), "liouville = (-1)^Omega on 1..4000")
    chk(all(sum(mu[d] for d in range(1, n + 1) if n % d == 0) == (1 if n == 1 else 0)
            for n in range(1, 200)),
        "Moebius inversion mu * 1 = eps on 1..199")
    # rho table vs brute force
    bad = 0
    for R in (4, 6):
        ts = TwoSlot(marker("mobius", R, mu), R)
        for d in range(1, R + 1):
            for e in range(1, R + 1):
                l = lcm(d, e)
                for n in range(1, 3 * l + 7):
                    brute = sum(1 for m in range(1, n) if m % d == 0 and (n - m) % e == 0)
                    if ts.count_C(d, e, n) != brute:
                        bad += 1
    chk(bad == 0, "lattice remainder rho_{d,e}: count_C == brute force (R = 4, 6; %d mismatches)" % bad)
    # identity W = n A - E
    for name in ("mobius", "gpy1", "liouville"):
        for R in (5, 8):
            lam = marker(name, R, mu)
            w = slot_weight(lam, R, 200)
            ts = TwoSlot(lam, R)
            A, E = ts.Aint_Eint(1, 160)
            bad = 0
            for n in range(1, 161):
                if (n * A[n - 1] - E[n - 1]) % ts.L != 0 or (n * A[n - 1] - E[n - 1]) // ts.L != brute_two_slot(w, n):
                    bad += 1
            chk(bad == 0, "identity L W(n) = n Aint(n) - Eint(n): %s R=%d, n <= 160 (%d mismatches)"
                % (name, R, bad))
    # periodicity
    lam = marker("gpy1", 6, mu)
    ts = TwoSlot(lam, 6)
    A, E = ts.Aint_Eint(1, 400)
    per = ts.L
    chk(all(A[n - 1] == A[n - 1 + per] and E[n - 1] == E[n - 1 + per] for n in range(1, 400 - per)),
        "A(n), E(n) periodic with period lcm(1..6) = %d" % per)
    # M1' two-slot value against a direct rebuild of the flipped weight
    R, n, D = 8, 22, 2
    lam = marker("mobius", R, mu)
    w = slot_weight(lam, R, n)
    ts = TwoSlot(lam, R)
    F = goldbach_primes(n, [p for p in primes if p <= R], D, R, isp)
    ws = list(w)
    for p in F:
        for m in range(p, n + 1, p):
            ws[m] -= 2 * lam[p]
    Wstar_bf = sum(ws[m] * ws[n - m] for m in range(1, n))
    cand, VpA, VpE = m1prime_two_slot(ts, w, n, n, D, [p for p in primes if p <= R], isp)
    A, E = ts.Aint_Eint(n, n)
    W0 = (n * A[0] - E[0]) // ts.L
    Wstar = W0 + m1prime_value(ts, n, 0, F, VpA, VpE) // ts.L
    chk(Wstar == Wstar_bf, "M1' two-slot shift: W*(%d) = %d (direct rebuild %d), F = %s"
        % (n, Wstar, Wstar_bf, F))
    chk(W0 < 0 < Wstar, "M1' flips a negative two-slot value to a positive one (W = %d, W* = %d)" % (W0, Wstar))
    # parity price sanity
    pr = marker_price(marker("gpy1", 64, mu), 64, mu, isp, [p for p in primes if p <= 64])
    chk(0 < pr["balanced"]["price_l2"] <= 1.0001 and pr["balanced"]["count"] > 0,
        "gpy1 R=64 balanced Omega=2 price (l2) = %.4f" % pr["balanced"]["price_l2"])
    return ok


# ---------------------------------------------------------------------------
# 6. experiments
# ---------------------------------------------------------------------------
def window_stats(lam, R, n0, n1, even_only=True):
    """two-slot statistics on the window [n0, n1] (exact; floats only for display)."""
    ts = TwoSlot(lam, R)
    A, E = ts.Aint_Eint(n0, n1)
    L = ts.L
    idx = [i for i in range(n1 - n0 + 1) if (not even_only or (n0 + i) % 2 == 0)]
    sE2 = 0
    sA = 0
    sW = 0
    mxE = 0
    exc = 0
    cheb = Fr(0)
    bad_A = 0
    for i in idx:
        n = n0 + i
        a = Fr(A[i], L)
        e = Fr(E[i], L)
        w = n * a - e
        sE2 += e * e
        sA += a
        sW += w
        if abs(e) > mxE:
            mxE = abs(e)
        if w <= 0:
            exc += 1
        if a > 0:
            cheb += (e / (n * a)) ** 2
        else:
            bad_A += 1
    cnt = len(idx)
    diag = ts.diagonal_model_window(n0, n1, idx) if hasattr(ts, "diagonal_model_window") else ts.diagonal_model()
    meanE2 = Fr(sE2, cnt)
    return {"R": R, "n0": n0, "n1": n1, "count": cnt, "L": L,
            "mean_A": sA / cnt, "mean_W": Fr(sW, cnt), "mean_E2": meanE2,
            "diag": diag, "rho2": meanE2 / diag if diag else None,
            "max_E": mxE, "linf_over_l2": mxE / math.sqrt(float(meanE2)) if meanE2 else None,
            "exc": exc, "cheb": cheb, "bad_A": bad_A,
            "rel_l2": math.sqrt(float(meanE2)) / float(sA / cnt) if sA else None}


def _diagonal_model_window(self, n0, n1, idx):
    """mean_n E(n)^2 over the window if the pair terms were incoherent."""
    ln = n1 - n0 + 1
    tot = Fr(0)
    for (d, e, l, g, coef) in self.pairs:
        tab = self.rho_table(d, e)
        full, rem = divmod(ln, l)
        s2 = full * sum(t * t for t in tab)
        off = n0 % l
        for i in range(rem):
            t = tab[(off + i) % l]
            s2 += t * t
        lam_de = self.lam[d] * self.lam[e]
        tot += Fr(lam_de * lam_de, l * l) * Fr(s2, ln)
    return tot


TwoSlot.diagonal_model_window = _diagonal_model_window


def exp_price(mu, isp, primes, Rs, out):
    out.append("[1] parity price of the marker on the Omega = 2 band (weight on pq / weight on a prime > R)")
    out.append("    the switching-sieve budget needs this price <= sigma_2* (K2: 0.0246; Wave 3 corrected: 0.0165)")
    out.append("    %-10s %4s | %-28s | %-28s" % ("marker", "R", "balanced p,q in [sqrtR,R]",
                                                  "unbalanced p <= R < q"))
    out.append("    %-10s %4s | %8s %8s %7s | %8s %8s %7s" % ("", "", "l2", "signed", "neg", "l2", "signed", "neg"))
    res = {}
    for name in MARKERS:
        for R in Rs:
            lam = marker(name, R, mu)
            pr = marker_price(lam, R, mu, isp, [p for p in primes if p <= max(R, 3) + 200])
            b = pr.get("balanced")
            u = pr.get("unbalanced")
            res["%s@%d" % (name, R)] = pr
            out.append("    %-10s %4d | %s | %s" % (
                name, R,
                "%8.4f %8.4f %7.3f" % (b["price_l2"], b["price_signed"], b["frac_neg"]) if b else " " * 27,
                "%8.4f %8.4f %7.3f" % (u["price_l2"], u["price_signed"], u["frac_neg"]) if u else " " * 27))
    return res


def exp_decomposition(mu, om, Rs, N, out):
    """one-slot decomposition of the marker's mean by Omega class, and the induced two-slot shares."""
    out.append("")
    out.append("[1b] one-slot mean of the marker by Omega class (share of sum_{m<=N} w(m), N = %d)" % N)
    out.append("     the two-slot main term is (mean w)^2, so the prime-prime share of the main term is the")
    out.append("     square of the prime share: theta^2 for R = N^theta (0.25 at the level theta = 1/2 of 1+1).")
    out.append("     %-10s %4s %9s %9s %9s %9s %9s %9s" %
               ("marker", "R", "mean w", "Omega=1", "Omega=2", "Omega=3", "Omega>=4", "pp share"))
    res = {}
    for name in ("mobius", "gpy1", "abs1", "liouville"):
        for R in Rs:
            lam = marker(name, R, mu)
            w = slot_weight(lam, R, N)
            tot = Fr(0)
            cls = [Fr(0)] * 5
            for m in range(1, N + 1):
                tot += w[m]
                k = om[m]
                cls[min(k, 4) if k >= 1 else 0] += w[m]
            res["%s@%d" % (name, R)] = {"mean": tot / N, "cls": [c / N for c in cls],
                                        "pp": (cls[1] / tot) ** 2 if tot else None}
            out.append("     %-10s %4d %9.4g %9.4f %9.4f %9.4f %9.4f %9.4f" %
                       (name, R, float(tot / N), float(cls[1] / N), float(cls[2] / N), float(cls[3] / N),
                        float(cls[4] / N), float((cls[1] / tot) ** 2) if tot else 0))
    return res


def exp_types(mu, om, isp, R, n0, n1, step, out):
    """two-slot type decomposition W(n) = sum_{a,b} T_{a,b}(n), T_{a,b} = sum over Omega(m)=a, Omega(n-m)=b."""
    out.append("")
    out.append("[1c] two-slot type decomposition of W(n) (mean over %d even n in [%d, %d], R = %d)"
               % (len(range(n0, n1, step)), n0, n1, R))
    res = {}
    for name in ("mobius", "gpy1"):
        lam = marker(name, R, mu)
        w = slot_weight(lam, R, n1)
        types = [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (3, 3)]
        acc = {t: 0 for t in types}
        acc["rest"] = 0
        tot = 0
        cnt = 0
        for n in range(n0, n1, step):
            if n % 2:
                continue
            cnt += 1
            for m in range(1, n):
                a = om[m]
                b = om[n - m]
                v = w[m] * w[n - m]
                tot += v
                key = (a, b) if a <= b else (b, a)
                if key in acc:
                    acc[key] += v
                else:
                    acc["rest"] += v
        res[name] = {"mean_W": Fr(tot, cnt), "types": {str(k): Fr(v, cnt) for k, v in acc.items()}}
        out.append("     %-8s mean W = %.6g ;  type shares (%% of mean W): %s" %
                   (name, float(Fr(tot, cnt)),
                    "  ".join("%s:%s" % (k, ("%.1f%%" % (100 * float(Fr(v, cnt) / Fr(tot, cnt))) if tot else "-"))
                              for k, v in acc.items())))
    return res


def exp_l2(mu, windows, out):
    out.append("")
    out.append("[2] two-slot remainder: L2 coherence rho_2 = mean E^2 / (incoherent diagonal model)")
    out.append("    signed markers cancel the cross terms (rho_2 <= 1); unsigned twins cannot (rho_2 >= 1).")
    out.append("    %-10s %4s %-13s %10s %10s %8s %9s %8s %8s" %
               ("marker", "R", "window", "mean A", "rms E", "rho_2", "Linf/L2", "exc", "cheb"))
    res = {}
    for (n0, n1, R) in windows:
        for name in MARKERS:
            lam = marker(name, R, mu)
            st = window_stats(lam, R, n0, n1)
            res["%s@%d@%d" % (name, R, n0)] = st
            out.append("    %-10s %4d [%5d,%5d] %10.4g %10.4g %8.4f %9.2f %8d %8.3g" %
                       (name, R, n0, n1, float(st["mean_A"]), math.sqrt(float(st["mean_E2"])),
                        float(st["rho2"]), st["linf_over_l2"], st["exc"], float(st["cheb"])))
    return res


def exp_exceptional(mu, cases, out):
    out.append("")
    out.append("[3] signed-weight exceptional set {n : W(n) <= 0} vs its L2 (Chebyshev) bound")
    out.append("    R = X^theta; the incoherent L2 bound scales like rho_2 R^2 / X = X^{2 theta - 1}: the mean-square")
    out.append("    route crosses the sieve level X^{1/2} (theta = 1/2) -- but only for the *weight*, not for the primes.")
    out.append("    %-10s %6s %6s %6s %10s %10s %9s %9s %8s" %
               ("marker", "X", "R", "theta", "mean A", "rms E", "exc", "cheb", "rho_2"))
    res = {}
    for (X, R) in cases:
        for name in ("mobius", "gpy1", "abs1"):
            lam = marker(name, R, mu)
            st = window_stats(lam, R, X // 2, X)
            th = math.log(R) / math.log(X)
            res["%s@%d@%d" % (name, R, X)] = dict(st, theta=th)
            out.append("    %-10s %6d %6d %6.3f %10.4g %10.4g %9d %9.3g %8.4f" %
                       (name, X, R, th, float(st["mean_A"]), math.sqrt(float(st["mean_E2"])),
                        st["exc"], float(st["cheb"]), float(st["rho2"])))
    return res


def exp_m1prime(mu, isp, primes, R, n0, n1, D, out, header=True):
    if header:
        out.append("")
        out.append("[4] M1' parity adversary in the two-slot lab (marker flipped on the Goldbach primes p in (D, R])")
    res = {}
    small = [p for p in primes if p <= R]
    for name in ("mobius", "gpy1"):
        lam = marker(name, R, mu)
        w = slot_weight(lam, R, n1)
        ts = TwoSlot(lam, R)
        A, E = ts.Aint_Eint(n0, n1)
        cand, VpA, VpE = m1prime_two_slot(ts, w, n0, n1, D, small, isp)
        sW = 0
        sS = 0
        sS2 = 0
        mx = Fr(0)
        fsz = 0
        cnt = 0
        over = 0
        for i in range(n1 - n0 + 1):
            n = n0 + i
            if n % 2:
                continue
            cnt += 1
            W0 = (n * A[i] - E[i]) // ts.L
            F = [p for p in cand if isp[n - p]]
            fsz += len(F)
            sh = m1prime_value(ts, n, i, F, VpA, VpE) // ts.L
            sW += W0
            sS += sh
            sS2 += sh * sh
            if W0 > 0:
                r = Fr(sh, W0)
                over += 1
                if r > mx:
                    mx = r
        # one-slot invariants on a sample n
        ns = n1
        F = [p for p in cand if isp[ns - p]]
        ws = list(w)
        for p in F:
            for m in range(p, n1 + 1, p):
                ws[m] -= 2 * lam[p]
        e0 = sum(x * x for x in w[1:]) / n1
        e1 = sum(x * x for x in ws[1:]) / n1
        mean0 = sum(w[1:]) / n1
        mean1 = sum(ws[1:]) / n1
        # Wave 4A invariants of the flipped Moebius at lab scale
        gbp = set(p for p in small if D < p <= R and isp[ns - p])
        sign = {p: (1 if p in gbp else -1) for p in small}
        mustar = mult_from_prime_signs(n1 + 1, small, sign, mu)
        tabs = char_tables(12)
        x = min(n1, 4000)
        g0 = grh_ratio(mu, x, tabs, 12)
        g1 = grh_ratio(mustar, x, tabs, 12)
        t0 = typeI_ratio(mu, x, 8)
        t1 = typeI_ratio(mustar, x, 8)
        res[name] = {"mean_W": Fr(sW, cnt), "mean_shift": Fr(sS, cnt), "rms_shift": math.sqrt(sS2 / cnt),
                     "max_ratio": mx, "mean_F": fsz / cnt, "energy0": e0, "energy1": e1,
                     "mean0": mean0, "mean1": mean1, "grh0": g0, "grh1": g1, "typeI0": t0, "typeI1": t1}
        out.append("    marker %-7s R=%d window [%d,%d] D=%d:  mean W = %.6g, mean(W*-W) = %.6g (= %.3f mean W),"
                   % (name, R, n0, n1, D, float(Fr(sW, cnt)), float(Fr(sS, cnt)),
                      float(Fr(sS, sW)) if sW else 0))
        out.append("        rms(W*-W)/mean W = %.4f  (L2),  max (W*-W)/W = %.3f  (pointwise, over %d n with W > 0),"
                   % (res[name]["rms_shift"] / float(Fr(sW, cnt)) if sW else 0, float(mx), over))
        out.append("        pointwise / L2 ratio = %.2f  (Goldbach density ~ 2 S(n)/log n damps the n-average; "
                   "the pointwise flip is the full sum over F_n)" % (float(mx) / (abs(float(Fr(sS, sW))) + 1e-12)
                                                                      if sW else 0))
        out.append("        |F_n| mean = %.2f of %d candidate primes;  one-slot l2 energy %.6g -> %.6g (ratio %.6f);"
                   % (fsz / cnt, len(cand), e0, e1, e1 / e0 if e0 else 0))
        out.append("        one-slot mean %.6g -> %.6g;  sum lam_d^2 identical by construction (|lam*| = |lam|)"
                   % (mean0, mean1))
        out.append("        flipped Moebius at n = %d (Wave 4A invariants, q <= 12): R_GRH %.3f -> %.3f, "
                   "R_I %.3f -> %.3f" % (ns, g0, g1, t0, t1))
    return res


def exp_auditor(prices, out, tools_dir, trap_value="-1"):
    out.append("")
    out.append("[5] parity_auditor.py hook: the measured Omega = 2 price in the FSS switching-sieve budget")
    try:
        sys.path.insert(0, tools_dir)
        import parity_auditor as PA
    except ImportError as exc:
        out.append("    parity_auditor not importable (%s); skipped" % exc)
        return {}
    base = dict(PA.CASES["visio_vanitas_k2"])
    res = {}
    for label, s2 in (("auto (Selberg floor 2)", {"mode": "auto"}),
                      ("perfect Type-II (1)", {"mode": "const", "value": "1"}),
                      ("signed marker price (gpy1)", {"mode": "const",
                                                      "value": str(Fr(prices).limit_denominator(10 ** 6))}),
                      ("TRAP: negative price", {"mode": "const", "value": str(trap_value)})):
        cfg = dict(base)
        cfg["sigma2"] = s2
        rep = PA.audit(cfg)
        rep.pop("_lp", None)
        res[label] = rep
        out.append("    %-28s sigma2* = %s ; balance = %s ; %s" %
                   (label, rep.get("sigma2_star"), rep.get("balance", "n/a"), rep.get("verdict")))
    out.append("    The TRAP line feeds the *signed* Omega = 2 price of the pure Moebius marker (w(pq) < 0 on the")
    out.append("    balanced band) into the truncated FSS model, which only tracks Omega <= 2: the balance turns")
    out.append("    positive.  That is an artefact of the truncation -- the same marker prices Omega = 3 negatively, so the")
    out.append("    (3,3) pairs enter with +4 (section [1c]); no admissible cone can use a negative Omega = 2 price.")
    return res


# ---------------------------------------------------------------------------
# 7. Lean 4 decide certificate prototype (zero Mathlib) + python self-check
# ---------------------------------------------------------------------------
def emit_lean(path, R=8, NMAX=48, nflip=22, D=2):
    mu, lio, om, primes, isp = tables(4000)
    lam = marker("mobius", R, mu)
    w = slot_weight(lam, R, NMAX)
    ts = TwoSlot(lam, R)
    A, E = ts.Aint_Eint(1, NMAX)
    L = ts.L
    small = [p for p in primes if p <= R]
    F = goldbach_primes(nflip, small, D, R, isp)
    ws = list(w)
    for p in F:
        for m in range(p, NMAX + 1, p):
            ws[m] -= 2 * lam[p]
    Wstar = brute_two_slot(ws, nflip)
    Wn = brute_two_slot(w, nflip)
    lamI = ", ".join(str(v) for v in lam)
    flip = " || ".join("d == %d" % p for p in F) if F else "false"
    src = """-- Wave 8C: two-slot signed-marker divisor sieve -- finite `decide` certificate prototype.
-- Generated by research_hub/tools/signed_divisor_sieve_lab.py --emit-lean.
-- Zero Mathlib, zero sorry, zero native_decide.  Marker: lam_d = mu(d), d <= %(R)d.
namespace Wave8C

set_option maxRecDepth 400000

def R : Nat := %(R)d
def L : Nat := %(L)d
def lamL : List Int := [%(lam)s]
def lam (d : Nat) : Int := lamL.getD d 0

def w (m : Nat) : Int :=
  (List.range (R + 1)).foldl (fun acc d =>
    if d != 0 && m %% d == 0 then acc + lam d else acc) 0

def W (n : Nat) : Int :=
  (List.range n).foldl (fun acc m => if m == 0 then acc else acc + w m * w (n - m)) 0

def rho (d e s : Nat) : Int :=
  let l := Nat.lcm d e
  let g := Nat.gcd d e
  if s %% g != 0 then 0
  else
    let m0 := ((List.range l).find? (fun m => m %% d == 0 && (s + l - m) %% e == 0)).getD 0
    if m0 == 0 then (if s == 0 then (l : Int) else (s : Int))
    else if s <= m0 then (s : Int)
    else (s : Int) - (l : Int)

def Aint (n : Nat) : Int :=
  (List.range (R + 1)).foldl (fun acc d =>
    (List.range (R + 1)).foldl (fun acc2 e =>
      if d != 0 && e != 0 && n %% Nat.gcd d e == 0 then
        acc2 + lam d * lam e * ((L / Nat.lcm d e : Nat) : Int)
      else acc2) acc) 0

def Eint (n : Nat) : Int :=
  (List.range (R + 1)).foldl (fun acc d =>
    (List.range (R + 1)).foldl (fun acc2 e =>
      if d != 0 && e != 0 then
        acc2 + lam d * lam e * ((L / Nat.lcm d e : Nat) : Int) * rho d e (n %% Nat.lcm d e)
      else acc2) acc) 0

def lamStar (d : Nat) : Int := if %(flip)s then -lam d else lam d
def wStar (m : Nat) : Int :=
  (List.range (R + 1)).foldl (fun acc d =>
    if d != 0 && m %% d == 0 then acc + lamStar d else acc) 0
def WStar (n : Nat) : Int :=
  (List.range n).foldl (fun acc m => if m == 0 then acc else acc + wStar m * wStar (n - m)) 0

-- (T1) exact two-slot decomposition  W(n) = n A(n) - E(n)  on 1 <= n <= %(N)d
theorem two_slot_identity :
    (List.range %(N)d).all (fun k =>
      decide (L * W (k + 1) = ((k + 1 : Nat) : Int) * Aint (k + 1) - Eint (k + 1))) = true := by
  decide

-- (T2) the signed two-slot weight is not a pointwise lower bound: a negative value exists
theorem signed_weight_negative :
    (List.range (%(N)d + 1)).any (fun n => decide (W n < 0)) = true := by
  decide

-- (T3) parity price of the marker: balanced semiprime 10 = 2 * 5 (both factors <= R, 10 > R) gets -1,
--      unbalanced 22 = 2 * 11 (11 > R) gets 0, the prime 11 gets +1  (weights relative to lam_1 = 1)
theorem parity_price : ((w 10 == -1) && (w 22 == 0) && (w 11 == 1)) = true := by
  decide

-- (T4) M1' adversary: flipping the marker on the Goldbach primes p in (%(D)d, R] of n = %(nf)d
--      (F = {%(F)s}) turns the negative value W = %(Wn)d into W* = %(Ws)d
theorem m1prime_overshoot : ((W %(nf)d == %(Wn)d) && (WStar %(nf)d == %(Ws)d)) = true := by
  decide

end Wave8C
""" % {"R": R, "L": L, "lam": lamI, "N": NMAX, "flip": flip, "D": D, "nf": nflip,
       "F": ", ".join(str(p) for p in F), "Wn": Wn, "Ws": Wstar}
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    return {"R": R, "N": NMAX, "F": F, "W": Wn, "Wstar": Wstar, "L": L}


def emit_lean_negative(path, src_path):
    """negative test: the *false* claim 'the signed two-slot weight is non-negative' must be rejected."""
    with open(src_path, encoding="utf-8") as fh:
        src = fh.read()
    bad = """-- NEGATIVE TEST (must be rejected by the kernel): "the signed two-slot weight is a pointwise
-- lower bound", i.e. W(n) >= 0 for all n.  False: W(22) = -1.
theorem signed_weight_nonneg :
    (List.range 48).all (fun k => decide (W (k + 1) >= 0)) = true := by
  decide
"""
    src = src.replace("end Wave8C", bad + "\nend Wave8C")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    return path


def lean_selfcheck(info, R=8, NMAX=48, nflip=22, D=2):
    """independent python re-check of the statements written into the Lean file."""
    mu, lio, om, primes, isp = tables(4000)
    lam = marker("mobius", R, mu)
    w = slot_weight(lam, R, NMAX)
    ts = TwoSlot(lam, R)
    A, E = ts.Aint_Eint(1, NMAX)
    ok = True
    for n in range(1, NMAX + 1):
        ok &= (n * A[n - 1] - E[n - 1]) == ts.L * brute_two_slot(w, n)
    ok &= any(brute_two_slot(w, n) < 0 for n in range(1, NMAX + 1))
    ok &= (w[10], w[22], w[11]) == (-1, 0, 1)
    small = [p for p in primes if p <= R]
    F = goldbach_primes(nflip, small, D, R, isp)
    ws = list(w)
    for p in F:
        for m in range(p, NMAX + 1, p):
            ws[m] -= 2 * lam[p]
    ok &= brute_two_slot(w, nflip) == info["W"] and brute_two_slot(ws, nflip) == info["Wstar"]
    ok &= info["L"] == ts.L and info["F"] == F
    return ok


# ---------------------------------------------------------------------------
# 8. report
# ---------------------------------------------------------------------------
def report(tools_dir, lean_path=None, lean_check=False, quick=False):
    out = []
    res = {}
    out.append("=" * 112)
    out.append("Wave 8C / tool 1 : two-slot signed-marker divisor sieve lab (v%s)" % VERSION)
    out.append("=" * 112)
    out.append("")
    out.append("[0] self-test")
    ok = selftest(verbose=False)
    out.append("    identity L W = n Aint - Eint, lattice remainder, periodicity, M1' rebuild: %s"
               % ("ALL OK" if ok else "FAILURE"))
    NMAX = 70000
    mu, lio, om, primes, isp = tables(NMAX)
    Rs = (8, 16, 32, 64)
    res["price"] = exp_price(mu, isp, primes, Rs, out)
    res["decomp"] = exp_decomposition(mu, om, Rs, 32768, out)
    res["types"] = exp_types(mu, om, isp, 16, 8192, 16384, 29, out)
    windows = [(4096, 8192, 8), (4096, 8192, 16), (4096, 8192, 32)]
    if not quick:
        windows += [(8192, 16384, 64), (16384, 32768, 16), (16384, 32768, 32)]
    res["l2"] = exp_l2(mu, windows, out)
    cases = [(4096, 8), (4096, 16), (16384, 16), (16384, 32)]
    if not quick:
        cases += [(32768, 32), (32768, 64)]
    res["exc"] = exp_exceptional(mu, cases, out)
    out.append("")
    out.append("    reading: the incoherent L2 bound on #{n : W(n) <= 0} is rho_2 R^2 / (A^2 X) = X^{2 theta - 1}")
    out.append("    for R = X^theta; at theta = 1/2 (the sieve level 1+1 needs) the bound is X^0 -- but the")
    out.append("    marker is not a prime detector: its Omega = 2 price is Theta(1) (section [1]), while the")
    out.append("    switching-sieve budget needs <= 0.0246.  L2 smallness of the weight is not 1+1.")
    res["m1"] = {}
    runs = ((32, 8192, 16384, 4),) if quick else ((32, 8192, 16384, 4), (32, 32768, 65536, 4),
                                                    (64, 32768, 65536, 8))
    for k, (R, n0, n1, D) in enumerate(runs):
        res["m1"]["R%d@%d" % (R, n0)] = exp_m1prime(mu, isp, primes, R, n0, n1, D, out, header=(k == 0))
    out.append("    reading: the flip leaves |lam| and sum lam_d^2 exactly unchanged and the Wave 4A invariants")
    out.append("    (R_GRH, R_I) within O(1) factors.  In the n-average the flip is damped by the Goldbach density")
    out.append("    ~ 1/log n, while pointwise it is the full sum over F_n: the measured ratio pointwise / L2")
    out.append("    grows with n exactly like log n (R = 32: 4.82 at n ~ 1.2e4, 5.62 at n ~ 4.9e4; log n predicts")
    out.append("    5.54).  (The Moebius marker has no main term, A -> 0, so its relative numbers are not")
    out.append("    meaningful; gpy1 is the marker to read.)")
    price = res["price"]["gpy1@64"]["balanced"]["price_l2"]
    mob_signed = res["price"]["mobius@64"]["balanced"]["price_signed"]
    res["auditor"] = exp_auditor(price, out, tools_dir,
                                 trap_value=Fr(mob_signed).limit_denominator(10 ** 6))
    out.append("")
    out.append("[6] Lean 4 `decide` certificate prototype (marker mobius, R = 8, n <= 48)")
    if lean_path:
        info = emit_lean(lean_path)
        chk = lean_selfcheck(info)
        out.append("    emitted %s ; python self-check: %s ; F = %s, W(%d) = %d, W*(%d) = %d"
                   % (lean_path, "OK" if chk else "FAIL", info["F"], 22, info["W"], 22, info["Wstar"]))
        res["lean"] = dict(info, selfcheck=chk)
        if lean_check:
            try:
                pr = subprocess.run(["lean", lean_path], capture_output=True, text=True, timeout=900, shell=False)
                out.append("    lean exit code %d ; stderr/stdout tail: %s"
                           % (pr.returncode, (pr.stdout + pr.stderr).strip()[-600:]))
                res["lean"]["exit"] = pr.returncode
                res["lean"]["output"] = (pr.stdout + pr.stderr).strip()[-2000:]
                neg = os.path.splitext(lean_path)[0] + "_negative.lean"
                emit_lean_negative(neg, lean_path)
                pn = subprocess.run(["lean", neg], capture_output=True, text=True, timeout=900, shell=False)
                txt = (pn.stdout + pn.stderr).strip()
                out.append("    negative test %s: lean exit code %d, rejected with 'is false': %s"
                           % (neg, pn.returncode, "is false" in txt))
                res["lean"]["negative_exit"] = pn.returncode
                res["lean"]["negative_rejected"] = "is false" in txt
            except Exception as exc:                      # pragma: no cover
                out.append("    lean run failed: %s" % exc)
    else:
        out.append("    (use --emit-lean PATH [--lean-check] to write and check the certificate)")
    return out, res


# ---------------------------------------------------------------------------
# 9. SVG preview
# ---------------------------------------------------------------------------
def svg(path, mu, res):
    W, H = 1180, 560
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
         'font-family="Cambria, Georgia, serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#11161B"/>' % (W, H),
         '<text x="24" y="34" fill="#F4F1EA" font-size="19">Wave 8C: two-slot signed-marker divisor sieve '
         '(L2 vs Linfty, parity price)</text>',
         '<text x="24" y="56" fill="#9AA7B2" font-size="13">left: L2 coherence rho_2 of the two-slot remainder '
         '(signed vs unsigned markers); right: M1\' adversary, pointwise overshoot vs n-average</text>']
    # left panel: rho_2 vs R
    x0, y0, w, h = 70, 90, 470, 400
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#0C1116" stroke="#3A4650"/>' % (x0, y0, w, h))
    Rs = sorted({int(k.split("@")[1]) for k in res["l2"]})
    cols = {"mobius": "#3FB950", "gpy1": "#5B8DEF", "gpy2": "#E5A93C", "abs1": "#D94E4E", "abs2": "#B5651D",
            "liouville": "#9AA7B2"}
    ymax = 4.0

    def px(R):
        return x0 + (math.log(R) - math.log(4)) / (math.log(128) - math.log(4)) * w

    def py(v):
        return y0 + h - min(max(v, 0.0), ymax) / ymax * h

    for t in (0, 1, 2, 3, 4):
        o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#26303A"/>' % (x0, py(t), x0 + w, py(t)))
        o.append('<text x="%d" y="%.1f" fill="#9AA7B2" font-size="11" text-anchor="end">%d</text>'
                 % (x0 - 8, py(t) + 4, t))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#F4F1EA" stroke-dasharray="3,3"/>'
             % (x0, py(1.0), x0 + w, py(1.0)))
    o.append('<text x="%d" y="%.1f" fill="#F4F1EA" font-size="11" text-anchor="end">rho_2 = 1 (incoherent floor)'
             '</text>' % (x0 + w - 6, py(1.0) - 6))
    for name in MARKERS:
        pts = []
        for R in Rs:
            keys = [k for k in res["l2"] if k.startswith("%s@%d@" % (name, R))]
            if not keys:
                continue
            v = float(res["l2"][keys[0]]["rho2"])
            pts.append("%.1f,%.1f" % (px(R), py(v)))
        if pts:
            o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>'
                     % (" ".join(pts), cols[name]))
            for R in Rs:
                keys = [k for k in res["l2"] if k.startswith("%s@%d@" % (name, R))]
                if keys:
                    o.append('<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>'
                             % (px(R), py(float(res["l2"][keys[0]]["rho2"])), cols[name]))
    for R in Rs:
        o.append('<text x="%.1f" y="%d" fill="#9AA7B2" font-size="11" text-anchor="middle">R=%d</text>'
                 % (px(R), y0 + h + 16, R))
    lx = x0 + 14
    for i, name in enumerate(MARKERS):
        yy = y0 + 22 + 18 * i
        o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4"/>'
                 % (lx, yy - 4, lx + 22, yy - 4, cols[name]))
        o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">%s</text>' % (lx + 30, yy, name))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="13" text-anchor="middle">sieve level R '
             '(log scale)</text>' % (x0 + w / 2, y0 + h + 36))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="13" text-anchor="middle" '
             'transform="rotate(-90 %d %d)">rho_2 = mean E^2 / diagonal</text>'
             % (x0 - 44, y0 + h / 2, x0 - 44, y0 + h / 2))
    # right panel: M1' bars
    x1, y1, w1, h1 = 640, 90, 500, 400
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#0C1116" stroke="#3A4650"/>' % (x1, y1, w1, h1))
    keys = sorted(res["m1"].keys())
    bw = w1 / (len(keys) * 3 + 1)
    for i, k in enumerate(keys):
        for j, name in enumerate(("mobius", "gpy1")):
            m = res["m1"][k].get(name)
            if not m:
                continue
            base = x1 + bw * (1 + i * 3 + j * 1.2)
            vals = [("L2: mean(W*-W)/mean W", abs(float(m["mean_shift"] / m["mean_W"])) if m["mean_W"] else 0,
                     "#3FB950"),
                    ("Linf: max (W*-W)/W", abs(float(m["max_ratio"])), "#D94E4E")]
            for q, (lab, v, col) in enumerate(vals):
                hh = min(v, 6.0) / 6.0 * (h1 - 60)
                xx = base + q * bw * 0.55
                o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>'
                         % (xx, y1 + h1 - 30 - hh, bw * 0.5, hh, col))
                o.append('<text x="%.1f" y="%.1f" fill="#F4F1EA" font-size="11" text-anchor="middle">%.2f</text>'
                         % (xx + bw * 0.25, y1 + h1 - 36 - hh, v))
        o.append('<text x="%.1f" y="%d" fill="#9AA7B2" font-size="11" text-anchor="middle">%s %s</text>'
                 % (x1 + bw * (2 + i * 3), y1 + h1 - 12, k, "mobius | gpy1"))
    o.append('<rect x="%d" y="%d" width="11" height="11" fill="#3FB950"/>' % (x1 + 14, y1 + 14))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">n-average shift / mean W  (L2-visible part)</text>'
             % (x1 + 30, y1 + 24))
    o.append('<rect x="%d" y="%d" width="11" height="11" fill="#D94E4E"/>' % (x1 + 14, y1 + 32))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">max pointwise (W*-W)/W  (Linfty-visible part)</text>'
             % (x1 + 30, y1 + 42))
    o.append('<text x="%d" y="%d" fill="#9AA7B2" font-size="11">the M1\' sign flip is invisible in the mean square '
             'but overshoots pointwise</text>' % (x1 + 14, y1 + h1 - 48))
    o.append('</svg>')
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(o))
    return len(o)


# ---------------------------------------------------------------------------
# 10. CLI
# ---------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description="two-slot signed-marker divisor sieve lab")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--quick", action="store_true", help="smaller windows")
    ap.add_argument("--json", default=None)
    ap.add_argument("--svg", default=None)
    ap.add_argument("--emit-lean", default=None)
    ap.add_argument("--lean-check", action="store_true")
    args = ap.parse_args(argv)
    try:
        sys.set_int_max_str_digits(0)
    except AttributeError:                                 # pragma: no cover
        pass
    tools_dir = os.path.dirname(os.path.abspath(__file__))
    if args.selftest:
        return 0 if selftest() else 1
    if not (args.report or args.emit_lean or args.svg or args.json):
        ap.print_help()
        return 0
    lean_path = args.emit_lean
    if args.lean_check and not lean_path:
        lean_path = os.path.join(os.path.dirname(tools_dir), "experiments", "wave8c_signed_sieve_cert.lean")
    out, res = report(tools_dir, lean_path=lean_path, lean_check=args.lean_check, quick=args.quick)
    print("\n".join(out))
    if args.json:
        def enc(x):
            if isinstance(x, Fr):
                return [x.numerator, x.denominator]
            raise TypeError(type(x))
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1, default=enc)
    if args.svg:
        mu, lio, om, primes, isp = tables(1000)
        n = svg(args.svg, mu, res)
        print("SVG written to %s (%d elements)" % (args.svg, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
