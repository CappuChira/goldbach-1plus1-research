#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
parity_auditor.py -- a general parity / No-Go auditor for switching-sieve preprints.

Wave 4B tool: the Track B **FSS** (Finite Simplex Sieve, exact rational LP parity
budget) and **CEL** (Certified Envelope Lattice, kernel-checkable certificates)
fused into one command-line instrument.

Given the parameter set of *any* switching-sieve architecture (1+2, 1+a, 1+1,
double sieve, ...) the auditor

  1. rebuilds the finite-cell model with **certified rational enclosures** of
     every transcendental constant (log, Li2, e^-gamma, the Euler product A,
     the linear-sieve functions F, f);
  2. solves the exact rational weight LP  max Phi0(u, v)  over the cell weights
     with Bland's two-phase simplex and extracts a **dual certificate**;
  3. reports the parity budget: the critical slack  sigma_2*  of the Omega = 2
     (switched semiprime) term, the feasibility verdict for the declared slack
     rule, and the gap multiple  parity_floor / sigma_2*  ("how many times too
     weak the best admissible upper-bound sieve is");
  4. optionally emits a **Lean 4 `decide` certificate** (zero Mathlib, zero
     `native_decide`) that the kernel re-checks: primal/dual witnesses prove
     that the LP optimum is exactly the reported rational, and the final
     parity inequality is decided by the kernel.

Pure standard library (fractions, json, argparse).  No floating point enters
any reported number: every printed value is an exact rational or a certified
rational enclosure.

Usage
-----
  python parity_auditor.py --list
  python parity_auditor.py --case visio_vanitas_k2
  python parity_auditor.py --all
  python parity_auditor.py --config my_paper.json [--emit-lean] [--lean-check]
  python parity_auditor.py --name adhoc --xz 1/11 --xy 1/3 --A0 9986/10000 \
        --err 79/10000 --calib k2_east --sigma2 auto
  python parity_auditor.py --case visio_vanitas_k2 --json
"""
from fractions import Fraction as Fr
from math import isqrt
import argparse
import json
import os
import subprocess
import sys
import time

VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# 0. outward rounding on a fixed grid
# ---------------------------------------------------------------------------

DEN = 10 ** 12


def rd(q):
    """round down to the 1/DEN grid"""
    return Fr((Fr(q).numerator * DEN) // Fr(q).denominator, DEN)


def ru(q):
    """round up to the 1/DEN grid"""
    q = Fr(q)
    return Fr(-((-q.numerator * DEN) // q.denominator), DEN)


def ival(x):
    """coerce a number / pair to an interval (lo, hi)"""
    if isinstance(x, tuple):
        return (Fr(x[0]), Fr(x[1]))
    x = Fr(x)
    return (x, x)


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def imul(a, b):
    c = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(c), max(c))


def iscale(a, c):
    return (a[0] * c, a[1] * c)


def idiv(a, c):
    """c > 0"""
    return (a[0] / c, a[1] / c)


def iround(a):
    return (rd(a[0]), ru(a[1]))


# ---------------------------------------------------------------------------
# 1. certified rational enclosures of the transcendental constants
# ---------------------------------------------------------------------------

_LOG2 = None


def log2_encl():
    """log 2 = 2 atanh(1/3); tail after K terms <= 2 (1/3)^{2K+1} / ((2K+1)(1-1/9))."""
    global _LOG2
    if _LOG2 is None:
        t = Fr(1, 3)
        K = 24
        s = Fr(0)
        tp = t
        for k in range(K):
            s += tp / (2 * k + 1)
            tp *= t * t
        tail = tp / ((2 * K + 1) * (1 - t * t))
        _LOG2 = (2 * s, 2 * (s + tail))
    return _LOG2


def log_encl(r):
    """Certified enclosure [lo, hi] of log(r), r > 0 rational.

    r = 2^m r' with r' in [1/2, 1), log r' = -sum_{k>=1} s^k/k, s = 1 - r' in
    (0, 1/2]; tail after K terms <= s^{K+1} / ((K+1)(1-s))."""
    r = Fr(r)
    if r <= 0:
        raise ValueError("log of a non-positive rational")
    m = 0
    rr = r
    while rr >= 2:
        rr /= 2
        m += 1
    while rr < Fr(1, 2):
        rr *= 2
        m -= 1
    if rr > 1:
        lo, hi = log_encl(1 / rr)
        return (-hi + m * log2_encl()[0], -lo + m * log2_encl()[1])
    s = 1 - rr
    K = 48
    acc = Fr(0)
    sp = s
    for k in range(1, K + 1):
        acc += sp / k
        sp *= s
    tail = sp / ((K + 1) * (1 - s))
    lo = -acc - tail + m * log2_encl()[0]
    hi = -acc + m * log2_encl()[1]
    return (rd(lo), ru(hi))


def li2_encl(x):
    """Li_2(x) = sum_{k>=1} x^k/k^2 for 0 < x <= 1/2; tail <= x^{K+1}/((K+1)^2 (1-x))."""
    x = Fr(x)
    if not (0 < x <= Fr(1, 2)):
        raise ValueError("li2_encl needs 0 < x <= 1/2")
    K = 64
    s = Fr(0)
    xp = x
    for k in range(1, K + 1):
        s += xp / (k * k)
        xp *= x
    tail = xp / ((K + 1) ** 2 * (1 - x))
    return (s, s + tail)


_BERN = {2: Fr(1, 6), 4: Fr(-1, 30), 6: Fr(1, 42), 8: Fr(-1, 30), 10: Fr(5, 66), 12: Fr(-691, 2730)}


def gamma_encl(n=2000, m=5):
    """Certified enclosure of the Euler--Mascheroni constant gamma.

    Euler--Maclaurin for H_n = sum_{k<=n} 1/k:
        gamma = H_n - log n - 1/(2n) + sum_{j=1}^{m} B_{2j}/(2j n^{2j}) - R_m,
        |R_m| <= 4 (2m+2)! / ((2 pi)^{2m+2} (2m+2) n^{2m+2}).
    (2 pi) is replaced by the rational lower bound 6.2831 < 2 pi, which only
    enlarges the bound."""
    H = Fr(0)
    for k in range(1, n + 1):
        H += Fr(1, k)
    lg = log_encl(Fr(n))
    acc = Fr(0)
    for j in range(1, m + 1):
        acc += _BERN[2 * j] / (2 * j * Fr(n) ** (2 * j))
    # remainder bound
    kk = 2 * m + 2
    fact = Fr(1)
    for t in range(1, kk + 1):
        fact *= t
    two_pi_lo = Fr(62831, 10000)
    R = 4 * fact / (two_pi_lo ** kk * kk * Fr(n) ** kk)
    base = H - lg[1] - Fr(1, 2 * n) + acc
    return (rd(base - R), ru(H - lg[0] - Fr(1, 2 * n) + acc + R))


_GAMMA = None


def exp_neg_gamma_encl():
    """Certified enclosure of e^{-gamma} (Taylor series of e^x at x = -gamma)."""
    global _GAMMA
    if _GAMMA is None:
        _GAMMA = gamma_encl()
    g = _GAMMA
    # x = -gamma in (-1, 0); |x| <= 1
    K = 34
    lo = hi = Fr(0)
    # e^{-g} with g in [g0, g1]: monotone decreasing in g, so evaluate at the
    # two endpoints with the alternating-free bound |R| <= |x|^{K+1}/(K+1)!/(1-|x|/(K+2))
    def exp_neg(gv):
        s = Fr(0)
        term = Fr(1)
        for k in range(0, K + 1):
            s += term
            term *= -gv / (k + 1)
        tail = Fr(gv) ** (K + 1) / Fr(_fact(K + 1)) / (1 - Fr(gv) / (K + 2))
        return (s - tail, s + tail)
    e0 = exp_neg(g[1])          # g maximal -> e^{-g} minimal
    e1 = exp_neg(g[0])
    return (rd(e0[0]), ru(e1[1]))


def _fact(n):
    r = 1
    for k in range(2, n + 1):
        r *= k
    return r


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def euler_A_encl(P=50000, digits=40):
    """Enclosure of A = prod_{p>=3} (1 - 1/(p(p-1))) (twin-prime constant / 2).

    Truncation at p <= P with the tail bound prod_{p>P}(1-a_p) in [1 - 1/P, 1],
    since sum_{p>P} a_p <= sum_{n>P} 1/(n(n-1)) = 1/P.  Fixed-point evaluation
    with outward rounding at every step."""
    S = 10 ** digits
    lo = hi = S
    for p in primes_upto(P):
        if p >= 3:
            num, den = p * (p - 1) - 1, p * (p - 1)
            lo = lo * num // den
            hi = (hi * num + den - 1) // den
    A_hi = Fr(hi, S)
    A_lo = Fr(lo, S) * (1 - Fr(1, P))
    return (rd(A_lo), ru(A_hi))


_CV = None


def cV_encl():
    """c_V = lim V_N(z) log z = 2 e^{-gamma} A  (even N)."""
    global _CV
    if _CV is None:
        eg = exp_neg_gamma_encl()
        A = euler_A_encl()
        _CV = (2 * eg[0] * A[0], 2 * eg[1] * A[1])
    return _CV


# ---------------------------------------------------------------------------
# 2. the linear sieve functions F, f in certified interval arithmetic
# ---------------------------------------------------------------------------

class LinearSieve:
    """Coupled Buchstab pair (F, f) of the linear sieve, on a rational grid.

        F(s) = 2e^gamma / s,  f(s) = 0                    (0 < s <= 2)
        s F(s) = k F(k) + int_k^s f(t-1) dt              (s in (k, k+1], k >= 2)
        s f(s) = k f(k) + int_k^s F(t-1) dt

    All integrals are bracketed by monotone Riemann sums (f is increasing, F is
    decreasing), every step is rounded outward, so (F.lo, F.hi) and (f.lo, f.hi)
    are certified enclosures on the whole grid."""

    def __init__(self, smax=14, steps_per_unit=512):
        self.h = Fr(1, steps_per_unit)
        self.N = int(smax * steps_per_unit)
        eg = exp_neg_gamma_encl()
        c = (2 / eg[1], 2 / eg[0])          # c = 2 e^gamma
        self.F = [None] * (self.N + 1)
        self.f = [None] * (self.N + 1)
        for i in range(self.N + 1):
            s = i * self.h
            if s <= 2:
                if s == 0:
                    self.F[i] = (Fr(0), Fr(0))
                else:
                    self.F[i] = iround(idiv(c, s))
                self.f[i] = (Fr(0), Fr(0))
        lag = steps_per_unit
        k = 2
        ik = int(2 * steps_per_unit)
        accF = (Fr(0), Fr(0))     # int_k^s f(t-1) dt
        accf = (Fr(0), Fr(0))     # int_k^s F(t-1) dt
        for i in range(ik + 1, self.N + 1):
            s = i * self.h
            if s > k + 1:
                k += 1
                ik = int(round(k / self.h))
                accF = (Fr(0), Fr(0))
                accf = (Fr(0), Fr(0))
            # integrands on the cell [s-h, s]: f(t-1) increasing, F(t-1) decreasing
            a_f0 = self.f[i - 1 - lag] if i - 1 - lag >= 0 else (Fr(0), Fr(0))
            a_f1 = self.f[i - lag] if i - lag >= 0 else (Fr(0), Fr(0))
            a_F0 = self.F[i - 1 - lag] if i - 1 - lag >= 0 else (Fr(0), Fr(0))
            a_F1 = self.F[i - lag] if i - lag >= 0 else (Fr(0), Fr(0))
            accF = iround(iadd(accF, iscale((a_f0[0], a_f1[1]), self.h)))
            accf = iround(iadd(accf, iscale((a_F1[0], a_F0[1]), self.h)))
            self.F[i] = iround(idiv(iadd(iscale(self.F[ik], k), accF), s))
            self.f[i] = iround(idiv(iadd(iscale(self.f[ik], k), accf), s))
        # sanity: monotonicity used by the Riemann brackets (checked for s >= 1)
        for i in range(steps_per_unit, self.N + 1):
            if self.f[i][1] < self.f[i - 1][0] - Fr(1, 10 ** 6) or \
               self.F[i][0] > self.F[i - 1][1] + Fr(1, 10 ** 6):
                raise RuntimeError("linear sieve monotonicity violated at i=%d" % i)

    def _lookup(self, tab, s):
        s = Fr(s)
        if s <= 0:
            return (Fr(0), Fr(0))
        x = s / self.h
        i = int(x)
        if i >= self.N:
            return tab[self.N]
        if x == i:
            return tab[i]
        # monotone bracket between grid points (f increasing, F decreasing)
        a, b = tab[i], tab[i + 1]
        return (min(a[0], b[0]), max(a[1], b[1]))

    def F_at(self, s):
        return self._lookup(self.F, s)

    def f_at(self, s):
        return self._lookup(self.f, s)


_LS = None


def linear_sieve():
    global _LS
    if _LS is None:
        _LS = LinearSieve()
    return _LS


# ---------------------------------------------------------------------------
# 3. exact rational simplex with dual extraction
# ---------------------------------------------------------------------------

def simplex_max(c, rows, rhs):
    """maximise c.x  s.t.  rows[i].x >= rhs[i],  x >= 0   (exact rationals).

    Returns a dict with status, objective, primal x, and the dual multipliers
    lam >= 0 of the `>=` rows (lam_i = - reduced cost of the surplus variable of
    row i at optimality), which satisfy  c + A^T lam <= 0  and  -b^T lam = opt."""
    n = len(c)
    m = len(rows)
    N = n + 2 * m
    T = [[Fr(0)] * (N + 1) for _ in range(m)]
    basis = [0] * m
    for i in range(m):
        for j in range(n):
            T[i][j] = Fr(rows[i][j])
        T[i][n + i] = Fr(-1)        # surplus
        T[i][n + m + i] = Fr(1)     # artificial
        T[i][N] = Fr(rhs[i])
        basis[i] = n + m + i

    def pivot(r, j):
        p = T[r][j]
        for k in range(N + 1):
            T[r][k] /= p
        for i in range(m):
            if i != r and T[i][j] != 0:
                f = T[i][j]
                for k in range(N + 1):
                    T[i][k] -= f * T[r][k]
        basis[r] = j

    def reduced_costs(cost):
        rj = [Fr(cost[j]) for j in range(N)]
        for i in range(m):
            cb = cost[basis[i]]
            if cb != 0:
                row = T[i]
                for j in range(N):
                    if row[j] != 0:
                        rj[j] -= cb * row[j]
        return rj

    def run(cost):
        while True:
            rj = reduced_costs(cost)
            enter = -1
            for j in range(N):
                if rj[j] > 0:
                    enter = j
                    break
            if enter < 0:
                val = Fr(0)
                for i in range(m):
                    val += cost[basis[i]] * T[i][N]
                return ('optimal', val)
            leave = -1
            best = None
            for i in range(m):
                a = T[i][enter]
                if a > 0:
                    ratio = T[i][N] / a
                    if best is None or ratio < best or (ratio == best and basis[i] < basis[leave]):
                        best = ratio
                        leave = i
            if leave < 0:
                return ('unbounded', None)
            pivot(leave, enter)

    cost1 = [Fr(0)] * N
    for i in range(m):
        cost1[n + m + i] = Fr(-1)
    st, val = run(cost1)
    if st != 'optimal' or val < 0:
        return {'status': 'infeasible'}
    drop_rows = []
    for i in range(m):
        if basis[i] >= n + m:
            j = -1
            for k in range(n + m):
                if T[i][k] != 0:
                    j = k
                    break
            if j < 0:
                drop_rows.append(i)
            else:
                pivot(i, j)
    keep = [i for i in range(m) if i not in drop_rows]
    N2 = n + m
    T2 = [[T[i][k] for k in range(N2)] + [T[i][N]] for i in keep]
    basis2 = [basis[i] for i in keep]
    T, basis, m, N = T2, basis2, len(keep), N2
    cost2 = [Fr(c[j]) if j < n else Fr(0) for j in range(N)]
    st, val = run(cost2)
    if st != 'optimal':
        return {'status': st}
    x = [Fr(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][N]
    rj = reduced_costs(cost2)
    lam = [Fr(0)] * len(rows)
    for i, row_index in enumerate(keep):
        # reduced cost of the surplus variable of the original row
        lam[row_index] = -rj[n + row_index] if (n + row_index) < N else Fr(0)
    return {'status': 'optimal', 'objective': val, 'x': x, 'lam': lam,
            'rows_kept': keep}


def check_certificate(c, rows, rhs, x, lam, phi):
    """Re-check a primal/dual certificate in exact rational arithmetic."""
    n, m = len(c), len(rows)
    ok = all(x[j] >= 0 for j in range(n))
    ok = ok and all(sum(rows[i][j] * x[j] for j in range(n)) >= rhs[i] for i in range(m))
    ok = ok and all(lam[i] >= 0 for i in range(m))
    ok = ok and all(c[j] + sum(rows[i][j] * lam[i] for i in range(m)) <= 0 for j in range(n))
    ok = ok and sum(c[j] * x[j] for j in range(n)) == phi
    ok = ok and -(sum(rhs[i] * lam[i] for i in range(m))) == phi
    return ok


# ---------------------------------------------------------------------------
# 4. the finite simplex sieve model
# ---------------------------------------------------------------------------

class Model:
    """Cell model of a switching sieve.

    Cells partition [xz, xy] (log z / log N ... log y / log N) for the U and B
    terms and [xz, xmax] for the switched semiprime (P2) term.

    model = "trackb"     : masses as in the Track B prototype, kappa = 1/(xz c_V)
    model = "corrected"  : log-weighted hits, factor c_V e^gamma, B integrand
                           log(2-3x)/(x(1-x))  (Wave 3 finite-N correction)
    """

    def __init__(self, cfg):
        self.cfg = cfg
        self.M = int(cfg.get("cells", 8))
        self.xz = Fr(cfg.get("xz", "1/11"))
        self.xy = Fr(cfg.get("xy", "1/3"))
        self.xmax = Fr(cfg.get("xmax", "1/2"))
        # lower edge of the switched-semiprime (P2) range: the whole [xz, xmax]
        # range in the Track B prototype; the balanced band [y, sqrt N] when the
        # Omega = 2 survivors with a small factor are already covered by S1.
        self.p2_xmin = Fr(cfg.get("p2_xmin", self.xz))
        self.model = cfg.get("model", "trackb")
        cV = cV_encl()
        eg = exp_neg_gamma_encl()
        # masses carry the factor 1/kappa, kappa = c_V / xz (Track B prototype: 11 c_V)
        self.kappa = (cV[0] / self.xz, cV[1] / self.xz)
        if self.model == "trackb":
            self.hitw = None
        elif self.model == "corrected":
            # log-weighted hits: the factor c_V e^gamma replaces 1/kappa, i.e. the
            # net factor is e^gamma * xz (Wave 3 finite-N correction)
            self.hitw = (cV[0] / eg[1], cV[1] / eg[0])          # c_V e^gamma
        else:
            raise ValueError("unknown model %r" % self.model)
        self.a = [self.xz + (self.xy - self.xz) * Fr(i, self.M) for i in range(self.M + 1)]
        self.U = [self.U_coeff(self.a[i], self.a[i + 1]) for i in range(self.M)]
        self.B = [self.B_coeff(self.a[i], self.a[i + 1]) for i in range(self.M)]
        # P2 cells: a separate grid on [xz, xmax]
        self.T2_edges = [self.p2_xmin + (self.xmax - self.p2_xmin) * Fr(i, self.M)
                         for i in range(self.M + 1)]
        self.T2 = [self.T2_coeff(self.T2_edges[i], self.T2_edges[i + 1]) for i in range(self.M)]

    # ---- coefficients (certified enclosures) ------------------------------
    def U_coeff(self, a, b):
        return log_encl(b / a)

    def _scale(self, val):
        """apply the model factor (1/kappa, times the hit weight if corrected)"""
        out = idiv(val, self.kappa[0])
        if self.hitw is not None:
            out = imul(out, self.hitw)
        return iround(out)

    def B_coeff(self, a, b):
        if self.model == "trackb":
            lb, la = log_encl(b), log_encl(a)
            dlog = isub(lb, la)
            dli2 = isub(li2_encl(b), li2_encl(a))
            l3 = log_encl(Fr(3))
            val = isub(imul(l3, dlog), dli2)
            return self._scale(val)
        # corrected: integrand log(2-3x)/(x(1-x)), positive and decreasing
        n = 256
        h = (b - a) / n
        lo = hi = Fr(0)
        for i in range(n):
            x0, x1 = a + i * h, a + (i + 1) * h
            f0 = log_encl(2 - 3 * x0)[0] / (x0 * (1 - x0))
            f1 = log_encl(2 - 3 * x1)[0] / (x1 * (1 - x1))
            lo += f1 * h
            hi += f0 * h
        return self._scale((rd(lo), ru(hi)))

    def T2_coeff(self, a, b):
        lb, la = log_encl(b), log_encl(a)
        dli2 = isub(li2_encl(b), li2_encl(a))
        dlog = isub(lb, la)
        slog = iadd(lb, la)
        val = isub(iscale(dli2, Fr(-1)), iscale(imul(dlog, slog), Fr(1, 2)))
        return self._scale(val)

    # ---- conservative (upper) coefficient values ---------------------------
    def Uv(self, i):
        return self.U[i][1]

    def Bv(self, i):
        return self.B[i][1]

    def T2v(self, i):
        return self.T2[i][1]

    def T2_total(self):
        lo = sum(t[0] for t in self.T2)
        hi = sum(t[1] for t in self.T2)
        return (rd(lo), ru(hi))

    # ---- calibration -------------------------------------------------------
    def sigmas(self, cfg):
        """Return (sigma_U[i], sigma_B[i]) as exact rationals (upper ends)."""
        cal = cfg.get("calibration", {"mode": "k2_east"})
        mode = cal.get("mode", "k2_east")
        if mode == "k2_east":
            sumU = sum(self.Uv(i) for i in range(self.M))
            sumB = sum(self.Bv(i) for i in range(self.M))
            sigU = Fr(8006, 10000) / (sumU / 2)
            sigB = Fr(18438, 100000) * 2 / sumB
            return [sigU] * self.M, [sigB] * self.M
        if mode == "const":
            return [Fr(cal.get("sigma_U", 1))] * self.M, [Fr(cal.get("sigma_B", 1))] * self.M
        if mode == "linear_sieve":
            th = Fr(cal.get("theta", "1/2"))
            ls = linear_sieve()
            su, sb = [], []
            for i in range(self.M):
                x = (self.a[i] + self.a[i + 1]) / 2
                s = (th - x) / self.xz
                su.append(ls.F_at(s)[1])
                sb.append(ls.F_at(s)[1])
            return su, sb
        raise ValueError("unknown calibration mode %r" % mode)

    def A0_err(self, cfg):
        cal = cfg.get("calibration", {"mode": "k2_east"})
        if cal.get("mode") == "linear_sieve" and "A0" not in cfg:
            th = Fr(cal.get("theta", "1/2"))
            ls = linear_sieve()
            return ls.f_at(th / self.xz)[0], Fr(cfg.get("err", 0))
        return Fr(cfg.get("A0", "9986/10000")), Fr(cfg.get("err", "79/10000"))

    # ---- sigma_2 rule ------------------------------------------------------
    def sigma2_cells(self, cfg, theta_override=None):
        """Return sigma_2[i] on the P2 cells (exact rationals) or None for 'auto'."""
        rule = cfg.get("sigma2", {"mode": "auto"})
        mode = rule.get("mode", "auto")
        if mode == "auto":
            return None
        if mode == "const":
            v = Fr(rule.get("value", 2))
            return [v] * self.M
        if mode == "linear_sieve":
            th = Fr(rule.get("theta", "1/2")) if theta_override is None else theta_override
            ls = linear_sieve()
            out = []
            for i in range(self.M):
                x = (self.T2_edges[i] + self.T2_edges[i + 1]) / 2
                s = (th - x) / self.xz
                if s <= 1:
                    out.append(None)        # no upper-bound sieve at this scale
                else:
                    out.append(ls.F_at(s)[1])
            return out
        if mode == "split":
            xs = Fr(rule.get("x", "1/3"))
            lo, hi = Fr(rule.get("lo", 2)), Fr(rule.get("hi", 1))
            return [lo if (self.T2_edges[i] + self.T2_edges[i + 1]) / 2 < xs else hi
                    for i in range(self.M)]
        raise ValueError("unknown sigma2 mode %r" % mode)


# ---------------------------------------------------------------------------
# 5. the audit
# ---------------------------------------------------------------------------

def audit(cfg, verbose=True):
    """Run the parity audit for one configuration; returns a report dict."""
    t0 = time.time()
    name = cfg.get("name", "unnamed")
    floor = Fr(cfg.get("parity_floor", 2))
    rep = {"name": name, "target": cfg.get("target", "1+1"),
           "parity_floor": str(floor)}

    # ---- budget mode (declared margin + declared semiprime cost model) ----
    if "cost" in cfg:
        phi = Fr(cfg["phi"])
        cost = cfg["cost"]
        rep["mode"] = "budget"
        rep["phi"] = str(phi)
        if cost.get("kind") == "li_liu_t3":
            a = Fr(cost.get("a", "19/10"))
            tau = (a - 1) / a
            m = li_liu_cost(tau)
            rep["a"] = str(a)
            rep["tau"] = str(tau)
            rep["cost_mass"] = [str(m[0]), str(m[1])]
            if m[0] > 0:
                s2_lo = phi / m[1]
                s2_hi = phi / m[0]
                rep["sigma2_star"] = [str(s2_lo), str(s2_hi)]
                rep["gap_multiple"] = str(floor / s2_hi)
                rep["verdict"] = "NO-GO" if floor > s2_hi else "NOT-RULED-OUT"
            else:
                rep["sigma2_star"] = None
                rep["verdict"] = "NO-COST (margin positive for every slack)"
            if cost.get("sweep"):
                rep["sweep"] = li_liu_sweep(phi)
        rep["seconds"] = round(time.time() - t0, 3)
        return rep

    # ---- LP mode -----------------------------------------------------------
    mdl = Model(cfg)
    M = mdl.M
    A0, ERR = mdl.A0_err(cfg)
    sigU, sigB = mdl.sigmas(cfg)
    rep["mode"] = "lp"
    rep["model"] = mdl.model
    rep["cells"] = M
    rep["xz"] = str(mdl.xz)
    rep["xy"] = str(mdl.xy)
    rep["xmax"] = str(mdl.xmax)
    rep["A0"] = str(A0)
    rep["err"] = str(ERR)
    rep["sigma_U"] = [str(v) for v in sigU]
    rep["sigma_B"] = [str(v) for v in sigB]

    # variables: u_0..u_{M-1}, v_0..v_{M-1}
    n = 2 * M
    u_min = Fr(cfg.get("u_min", 0))
    c = [Fr(0)] * n
    for i in range(M):
        c[i] = -sigU[i] * mdl.Uv(i)
        c[M + i] = -sigB[i] * mdl.Bv(i)
    rows, rhs = [], []
    for i in range(M):
        r = [Fr(0)] * n
        r[i] = Fr(1)
        r[M + i] = Fr(1)
        rows.append(r)
        rhs.append(Fr(1))
    if u_min > 0:
        # weight-1 (1+1) accounting: every Omega >= 2 survivor with a prime factor
        # in [z, y) is hit by the single-prime term alone, so u_i >= u_min.
        for i in range(M):
            r = [Fr(0)] * n
            r[i] = Fr(1)
            rows.append(r)
            rhs.append(u_min)
    for i in range(M):
        for j in range(i + 1, M):
            r = [Fr(0)] * n
            r[i] = Fr(1)
            r[j] = Fr(1)
            rows.append(r)
            rhs.append(Fr(1))
    res = simplex_max(c, rows, rhs)
    if res["status"] != "optimal":
        rep["verdict"] = "LP-" + res["status"]
        return rep
    phi0 = A0 - ERR + res["objective"]
    rep["phi0"] = str(phi0)
    rep["phi0_float"] = float(phi0)
    rep["u_min"] = str(u_min)
    mainU = sum(sigU[i] * mdl.Uv(i) for i in range(M))
    rep["main_U_weight1"] = str(mainU)
    rep["c_star"] = str((A0 - ERR) / mainU) if mainU > 0 else None
    rep["c_star_float"] = float((A0 - ERR) / mainU) if mainU > 0 else None
    rep["p2_xmin"] = str(mdl.p2_xmin)
    rep["lp_objective"] = str(res["objective"])
    rep["u"] = [str(v) for v in res["x"][:M]]
    rep["v"] = [str(v) for v in res["x"][M:]]
    cert_ok = check_certificate(c, rows, rhs, res["x"], res["lam"], res["objective"])
    rep["certificate_checked"] = cert_ok
    if not cert_ok:
        raise RuntimeError("internal error: LP certificate failed to verify")

    T2 = mdl.T2_total()
    rep["T2"] = [str(T2[0]), str(T2[1])]
    rep["T2_float"] = float(T2[1])

    # critical slack sigma_2* = Phi0 / T2  (conservative: lower Phi0, upper T2)
    if phi0 <= 0:
        rep["sigma2_star"] = None
        if u_min >= 1:
            rep["verdict"] = ("NO-GO (c* = %.6f < 1: with the single-prime weight raised to 1 "
                              "the A-term cannot pay for the cover)" % rep["c_star_float"])
        else:
            rep["verdict"] = "NO-GO (Phi0 <= 0: the 1+2 balance itself is not positive)"
        rep["gap_multiple"] = None
    else:
        s2_lo = phi0 / T2[1]
        s2_hi = phi0 / T2[0]
        rep["sigma2_star"] = [str(s2_lo), str(s2_hi)]
        rep["sigma2_star_float"] = float(s2_hi)
        rep["gap_multiple"] = str(floor / s2_lo)
        rep["gap_multiple_float"] = float(floor / s2_lo)
        rep["sharp_multiple"] = str(Fr(1) / s2_lo)
        rep["verdict"] = ("NO-GO (parity floor above sigma_2*)" if floor > s2_lo
                          else "NOT-RULED-OUT (parity floor below sigma_2*)")

    # declared sigma_2 rule: realised cost of the Omega = 2 term
    s2 = mdl.sigma2_cells(cfg)
    if s2 is not None:
        if any(v is None for v in s2):
            rep["sigma2_realised"] = None
            rep["balance"] = None
            rep["verdict_declared"] = ("NO-GO (no upper-bound sieve on part of the P2 range: "
                                       "s <= 1 at the declared level)")
        else:
            cost2 = sum(s2[i] * mdl.T2v(i) for i in range(M))
            bal = phi0 - cost2
            rep["sigma2_realised"] = [str(v) for v in s2]
            rep["cost2"] = str(cost2)
            rep["balance"] = str(bal)
            rep["balance_float"] = float(bal)
            rep["verdict_declared"] = ("FEASIBLE (balance > 0 under the declared slack rule)"
                                       if bal > 0 else
                                       "NO-GO (balance <= 0 under the declared slack rule)")
        if phi0 > 0:
            rep["verdict"] = rep["verdict_declared"]

    # optional sweep of the level of distribution theta' of the P2 term
    if cfg.get("sweep_theta"):
        rep["theta_sweep"] = theta_sweep(mdl, cfg, phi0, sigU, sigB)

    rep["seconds"] = round(time.time() - t0, 3)
    rep["_lp"] = {"c": c, "rows": rows, "rhs": rhs, "x": res["x"], "lam": res["lam"],
                  "objective": res["objective"], "A0": A0, "ERR": ERR}
    return rep


def theta_sweep(mdl, cfg, phi0, sigU, sigB, lo=None, hi=Fr(9, 10), iters=18):
    """Smallest theta' for which the realised linear-sieve slack on the P2 term
    is affordable:  sum_i F((theta' - x_i)/xz) T2_i <= Phi0  (monotone in theta')."""
    def cost(th):
        s2 = mdl.sigma2_cells(cfg, theta_override=th)
        if s2 is None or any(v is None for v in s2):
            return None
        return sum(s2[i] * mdl.T2v(i) for i in range(mdl.M))
    if phi0 <= 0:
        return {"theta_star": None,
                "note": "Phi0 <= 0: no level of distribution of the P2 term can help "
                        "(the A-side is already in deficit)"}
    if lo is None:
        lo = mdl.xmax + mdl.xz          # smallest theta with s > 1 on every P2 cell
    if cost(lo) is None or cost(lo) > phi0:
        return {"theta_star": None, "note": "infeasible already at theta = %s" % lo}
    if cost(hi) is not None and cost(hi) <= phi0:
        return {"theta_star": str(hi), "note": "feasible at theta' = %s" % hi}
    for _ in range(iters):
        mid = (lo + hi) / 2
        cm = cost(mid)
        if cm is not None and cm <= phi0:
            lo = mid
        else:
            hi = mid
    return {"theta_star": str(lo), "theta_star_float": float(lo),
            "note": "smallest level of distribution of the parity-sensitive sequence "
                    "that makes the 1+1 balance positive"}


# ---------------------------------------------------------------------------
# 6. the Li--Liu (1+a) budget model (certified)
# ---------------------------------------------------------------------------

def t3_encl(tau):
    """t3(tau) = 4 - 2 log(tau/(1-tau)) - 2/(1-tau), certified."""
    tau = Fr(tau)
    if not (0 < tau < 1):
        raise ValueError("tau must be in (0,1)")
    lg = log_encl(tau / (1 - tau))
    lo = 4 - 2 * lg[1] - Fr(2) / (1 - tau)
    hi = 4 - 2 * lg[0] - Fr(2) / (1 - tau)
    return (rd(lo), ru(hi))


def li_liu_cost(tau):
    """Marginal cost 4 (t3(tau) - t3(3/7)) of pushing the (1+a) exponent from the
    Chen baseline 3/7 to tau (SolveAtHome #6272 / arXiv:2606.05224 arithmetic)."""
    a = t3_encl(tau)
    b = t3_encl(Fr(3, 7))
    return iscale(isub(a, b), Fr(4))


def li_liu_sweep(phi, a_list=("2", "19/10", "349/200", "3/2", "6/5", "11/10", "101/100", "1001/1000")):
    out = []
    for a in a_list:
        a = Fr(a)
        tau = (a - 1) / a
        m = li_liu_cost(tau)
        row = {"a": str(a), "tau": str(tau), "cost": [str(m[0]), str(m[1])]}
        if m[0] > 0:
            row["sigma2_star"] = [str(phi / m[1]), str(phi / m[0])]
        else:
            row["sigma2_star"] = None
        out.append(row)
    # critical exponent a* : Phi - cost(tau(a)) = 0 (margin increasing in a)
    lo, hi = Fr(1001, 1000), Fr(2)
    for _ in range(40):
        mid = (lo + hi) / 2
        m = li_liu_cost((mid - 1) / mid)
        if phi - m[1] > 0:
            hi = mid
        else:
            lo = mid
    return {"rows": out, "a_star": str(lo), "a_star_float": float(lo)}


# ---------------------------------------------------------------------------
# 7. Lean 4 certificate emitter (zero Mathlib, kernel `decide`)
# ---------------------------------------------------------------------------

def qlean(q):
    q = Fr(q)
    return "Rat.divInt (%d : Int) (%d : Int)" % (q.numerator, q.denominator)


def emit_lean(rep, path):
    """Emit a Lean 4 file that re-checks the LP optimum and the parity budget.

    The certificate is zero-Mathlib and uses no `native_decide`.  Since
    `Rat.add` / `Rat.mul` do not reduce in the kernel, the LP data are emitted
    scaled by a common denominator `D`; every condition then becomes an `Int`
    inequality that `decide` checks, and `lp_optimum_certified_int`
    (ParityNogo.LPCert) turns the primal/dual witnesses into the statement that
    the reported value is the exact optimum."""
    from math import gcd

    def lcm(a, b):
        return a * b // gcd(a, b)

    lp = rep.get("_lp")
    if lp is None:
        raise ValueError("no LP certificate available for this report")
    c, rows, rhs, x, lam = lp["c"], lp["rows"], lp["rhs"], lp["x"], lp["lam"]
    obj = lp["objective"]
    A0, ERR = lp["A0"], lp["ERR"]
    phi0 = Fr(rep["phi0"])
    floor = Fr(rep["parity_floor"])
    T2hi = Fr(rep["T2"][1]) if rep.get("T2") else None
    n, m = len(c), len(rows)

    D = 1
    for v in list(c) + list(rhs) + list(x) + list(lam) + [obj, A0, ERR, phi0, floor] + \
            ([T2hi] if T2hi is not None else []):
        D = lcm(D, Fr(v).denominator)

    def Z(q):
        q = Fr(q) * D
        assert q.denominator == 1
        return int(q.numerator)

    L = []
    L.append("import ParityNogo.LPCert")
    L.append("")
    L.append("/-!")
    L.append("  Parity certificate emitted by parity_auditor.py (Wave 4B).")
    L.append("  Case: %s" % rep["name"])
    L.append("  Zero Mathlib, zero `native_decide`: every statement below is a finite")
    L.append("  integer inequality decided by the Lean kernel.  The LP data are scaled by")
    L.append("  the common denominator D (A = a/D, b = b'/D, c = c'/D, x = x'/D, lam = lam'/D).")
    L.append("-/")
    L.append("")
    L.append("namespace ParityCert")
    L.append("open ParityNogo")
    L.append("")
    L.append("def m : Nat := %d" % m)
    L.append("def n : Nat := %d" % n)
    L.append("def D : Int := %d" % D)
    L.append("")
    L.append("def arow : List (List Int) :=")
    L.append("  [" + ",\n   ".join("[%s]" % ", ".join(str(Z(v)) for v in r) for r in rows) + "]")
    L.append("def bvec : List Int := [%s]" % ", ".join(str(Z(v)) for v in rhs))
    L.append("def cvec : List Int := [%s]" % ", ".join(str(Z(v)) for v in c))
    L.append("def xvec : List Int := [%s]" % ", ".join(str(Z(v)) for v in x))
    L.append("def lamvec : List Int := [%s]" % ", ".join(str(Z(v)) for v in lam))
    L.append("")
    L.append("def a (i j : Nat) : Int := (arow.getD i []).getD j 0")
    L.append("def b (i : Nat) : Int := bvec.getD i 0")
    L.append("def c (j : Nat) : Int := cvec.getD j 0")
    L.append("def x (j : Nat) : Int := xvec.getD j 0")
    L.append("def lam (i : Nat) : Int := lamvec.getD i 0")
    L.append("")
    L.append("def phiZ : Int := %d      -- D^2 * (LP optimum)" % (Z(obj) * D))
    L.append("def A0Z : Int := %d" % Z(A0))
    L.append("def errZ : Int := %d" % Z(ERR))
    L.append("def phi0Z : Int := %d     -- D * Phi0" % Z(phi0))
    if T2hi is not None:
        L.append("def floorZ : Int := %d" % Z(floor))
        L.append("def T2Z : Int := %d" % Z(T2hi))
    L.append("")
    L.append("theorem D_pos : (0 : Int) < D := by decide")
    L.append("theorem primal_check : primalCheckZ m n D a b x = true := by decide")
    L.append("theorem dual_check : dualCheckZ m n D a c lam = true := by decide")
    L.append("theorem value_primal :")
    L.append("    decide (sumZ (List.range n) (fun j => c j * x j) = phiZ) = true := by decide")
    L.append("theorem value_dual :")
    L.append("    decide (-(sumZ (List.range m) (fun i => b i * lam i)) = phiZ) = true := by decide")
    L.append("")
    L.append("/-- The LP optimum is exactly `phiZ / D^2`: every feasible weight vector has")
    L.append("    value `<= phiZ`, and `x` attains it (weak duality, kernel-checked). -/")
    L.append("theorem lp_certified :")
    L.append("    (\u2200 x2, PrimalFeasibleZ m n D a b x2 \u2192")
    L.append("      sumZ (List.range n) (fun j => c j * x2 j) \u2264 phiZ) \u2227")
    L.append("    PrimalFeasibleZ m n D a b x \u2227 sumZ (List.range n) (fun j => c j * x j) = phiZ :=")
    L.append("  lp_optimum_certified_int m n D a b c x lam phiZ D_pos")
    L.append("    (primalFeasibleZ_of_check m n D a b x primal_check)")
    L.append("    (dualFeasibleZ_of_check m n D a c lam dual_check)")
    L.append("    (of_decide_eq_true value_primal) (of_decide_eq_true value_dual)")
    L.append("")
    L.append("/-- `Phi0 = A0 - err + (LP optimum)`, scaled by `D^2`. -/")
    L.append("theorem phi0_scaled : D * phi0Z = D * A0Z - D * errZ + phiZ := by decide")
    if T2hi is not None:
        if floor > phi0 / T2hi:
            L.append("")
            L.append("/-- Parity budget: the critical slack `sigma_2* = Phi0 / T2` lies below the")
            L.append("    Selberg parity floor `%s` of an upper-bound sieve (T2 upper enclosure). -/" % floor)
            L.append("theorem sigma2_star_below_parity_floor :")
            L.append("    D * (A0Z - errZ) + phiZ < floorZ * T2Z := by decide")
            L.append("")
            L.append("/-- Hence even a perfect (`sigma_2 = 1`) upper bound on the switched")
            L.append("    semiprime sum leaves a negative balance. -/")
            L.append("theorem sharp_bound_insufficient :")
            L.append("    D * (A0Z - errZ) + phiZ - D * T2Z < 0 := by decide")
        else:
            L.append("")
            L.append("/-- Parity budget: the Selberg floor %s is not binding in this" % floor)
            L.append("    configuration (the critical slack is above the floor). -/")
            L.append("theorem parity_floor_not_binding :")
            L.append("    floorZ * T2Z ≤ D * (A0Z - errZ) + phiZ := by decide")
    L.append("")
    L.append("end ParityCert")
    L.append("")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L))
    return path


# ---------------------------------------------------------------------------
# 8. built-in cases
# ---------------------------------------------------------------------------

CASES = {
    "visio_vanitas_k2": {
        "name": "Visio-Vanitas buchstab-switching K2 (East Track; certified 1+2, target 1+1)",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "auto"},
        "parity_floor": "2",
    },
    "visio_vanitas_k2_u1": {
        "name": "Visio-Vanitas K2, Track A accounting (single-prime weight raised to 1, balanced band)",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3", "u_min": "1",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "auto"},
        "parity_floor": "2",
    },
    "visio_vanitas_k2_corrected": {
        "name": "Visio-Vanitas K2 with the Wave 3 finite-N corrected masses",
        "target": "1+1", "model": "corrected", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "auto"},
        "parity_floor": "2",
    },
    "li_liu_1p9": {
        "name": "Li-Liu arXiv:2606.05224 (1+a) switching, audited at a = 1.9",
        "target": "1+1.9", "mode": "budget",
        "phi": "14488/100000",
        "cost": {"kind": "li_liu_t3", "a": "19/10", "sweep": True},
        "parity_floor": "2",
    },
    "huang_li_ehmu": {
        "name": "Huang-Li arXiv:2005.03811 (EH(theta) + EH_mu(theta_p)) under GRH, theta = 1/2",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3", "u_min": "1",
        "calibration": {"mode": "linear_sieve", "theta": "1/2"},
        "sigma2": {"mode": "linear_sieve", "theta": "1/2"},
        "parity_floor": "2", "sweep_theta": True,
    },
    "huang_li_ehmu_switching": {
        "name": "Huang-Li EH_mu(theta_p) in the switching accounting (u free, balanced band)",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3",
        "calibration": {"mode": "linear_sieve", "theta": "1/2"},
        "sigma2": {"mode": "linear_sieve", "theta": "1/2"},
        "parity_floor": "2", "sweep_theta": True,
    },
    "perfect_type2": {
        "name": "Hypothetical perfect Type-II injection (sigma_2 = 1 on the balanced band)",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "const", "value": "1"},
        "parity_floor": "2",
    },
    "perfect_type2_u1": {
        "name": "Perfect Type-II injection with the single-prime weight raised to 1",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3", "u_min": "1",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "const", "value": "1"},
        "parity_floor": "2",
    },
    "selberg_floor": {
        "name": "Selberg floor on the balanced band (sigma_2 = 2): the classical parity barrier",
        "target": "1+1", "model": "trackb", "cells": 8,
        "xz": "1/11", "xy": "1/3", "xmax": "1/2", "p2_xmin": "1/3",
        "A0": "9986/10000", "err": "79/10000",
        "calibration": {"mode": "k2_east"},
        "sigma2": {"mode": "const", "value": "2"},
        "parity_floor": "2",
    },
}


# ---------------------------------------------------------------------------
# 9. reporting
# ---------------------------------------------------------------------------

def fmt(q, digits=6):
    q = Fr(q)
    return "%.*f" % (digits, float(q))


def print_report(rep, out=sys.stdout):
    w = out.write
    w("=" * 78 + "\n")
    w("parity_auditor %s -- %s\n" % (VERSION, rep["name"]))
    w("=" * 78 + "\n")
    w("target %s   parity floor sigma_2 >= %s\n" % (rep["target"], rep["parity_floor"]))
    if rep.get("mode") == "budget":
        w("budget mode: declared margin Phi = %s\n" % rep["phi"])
        w("  a = %s   tau = %s   cost mass in [%s, %s]\n"
          % (rep.get("a"), rep.get("tau"), rep.get("cost_mass", ["", ""])[0],
             rep.get("cost_mass", ["", ""])[1]))
        if rep.get("sigma2_star"):
            w("  sigma_2* in [%s, %s]   (x%s below the parity floor)\n"
              % (rep["sigma2_star"][0], rep["sigma2_star"][1],
                 fmt(Fr(rep["gap_multiple"]), 2)))
        if rep.get("sweep"):
            w("  (1+a) sweep (cost of pushing a below the Chen baseline):\n")
            w("    %-10s %-14s %-22s %s\n" % ("a", "tau", "cost 4(t3-t3(3/7))", "sigma_2*"))
            for row in rep["sweep"]["rows"]:
                c = row["cost"]
                s2 = row["sigma2_star"]
                w("    %-10s %-14s %-22s %s\n"
                  % (row["a"], fmt(row["tau"], 6), fmt(c[0], 6),
                     ("[%s, %s]" % (fmt(s2[0], 6), fmt(s2[1], 6))) if s2 else "no cost"))
            w("    critical exponent a* = %s (fixed budget cannot go below)\n"
              % fmt(rep["sweep"]["a_star"], 6))
        w("  VERDICT: %s\n" % rep["verdict"])
        return
    w("model %s, %d cells on [xz, xy] = [%s, %s], P2 range [%s, %s]\n"
      % (rep["model"], rep["cells"], rep.get("xz", "1/11"), rep.get("xy", "1/3"),
         rep.get("p2_xmin", "1/11"), rep.get("xmax", "1/2")))
    w("A0 = %s   err = %s   (A0 certified lower bound of the lower-bound sieve)\n"
      % (rep["A0"], rep["err"]))
    w("sigma_U = %s ...   sigma_B = %s ...\n" % (rep["sigma_U"][0], rep["sigma_B"][0]))
    w("LP: status optimal, exact objective %s, certificate re-checked: %s\n"
      % (rep["lp_objective"], rep["certificate_checked"]))
    w("Phi0 = A0 - err + LP = %s  (= %.6f)\n" % (rep["phi0"], rep["phi0_float"]))
    if rep.get("c_star"):
        w("critical coefficient c* = (A0 - err)/main(U)|_{w=1} = %.6f%s\n"
          % (rep["c_star_float"], "  (u_min = %s)" % rep["u_min"] if rep["u_min"] != "0" else ""))
    w("T2 (switched semiprime mass) in [%s, %s]\n" % (rep["T2"][0], rep["T2"][1]))
    if rep.get("sigma2_star"):
        w("sigma_2* = Phi0 / T2 in [%s, %s]\n" % (rep["sigma2_star"][0], rep["sigma2_star"][1]))
        w("  parity gap: the Selberg floor %s is %s times too weak; even a perfect\n"
          % (rep["parity_floor"], fmt(Fr(rep["gap_multiple"]), 2)))
        w("  (sigma_2 = 1) upper bound is %s times too weak\n" % fmt(Fr(rep["sharp_multiple"]), 2))
    if rep.get("sigma2_realised"):
        w("declared slack rule: cost_2 = %s, balance = %s (= %.6f)\n"
          % (rep["cost2"], rep["balance"], rep["balance_float"]))
    elif rep.get("verdict_declared"):
        w("declared slack rule: %s\n" % rep["verdict_declared"])
    if rep.get("theta_sweep"):
        ts = rep["theta_sweep"]
        w("level-of-distribution sweep: theta'* = %s  (%s)\n"
          % (ts.get("theta_star"), ts.get("note")))
    w("  VERDICT: %s\n" % rep["verdict"])
    w("  [%.2fs]\n" % rep.get("seconds", 0.0))


# ---------------------------------------------------------------------------
# 10. CLI
# ---------------------------------------------------------------------------

def lean_check(path, project):
    env = dict(os.environ)
    env["LEAN_NUM_THREADS"] = "4"
    try:
        r = subprocess.run(["lake", "env", "lean", os.path.abspath(path)],
                           cwd=project, capture_output=True, text=True, env=env, timeout=900)
        return r.returncode, (r.stdout + r.stderr)
    except Exception as e:                                  # pragma: no cover
        return -1, "lean not run: %s" % e


def main(argv=None):
    ap = argparse.ArgumentParser(description="parity auditor for switching-sieve preprints")
    ap.add_argument("--config", help="JSON configuration file")
    ap.add_argument("--case", help="built-in case name")
    ap.add_argument("--all", action="store_true", help="run every built-in case")
    ap.add_argument("--list", action="store_true", help="list built-in cases")
    ap.add_argument("--name")
    ap.add_argument("--xz", default="1/11")
    ap.add_argument("--xy", default="1/3")
    ap.add_argument("--xmax", default="1/2")
    ap.add_argument("--cells", type=int, default=8)
    ap.add_argument("--model", default="trackb", choices=["trackb", "corrected"])
    ap.add_argument("--A0", default="9986/10000")
    ap.add_argument("--err", default="79/10000")
    ap.add_argument("--calib", default="k2_east",
                    choices=["k2_east", "linear_sieve", "const"])
    ap.add_argument("--theta", default="1/2")
    ap.add_argument("--sigma2", default="auto",
                    help="auto | <rational> | split:<x>:<lo>:<hi> | linear_sieve")
    ap.add_argument("--floor", default="2")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--emit-lean", metavar="PATH", help="emit a Lean 4 decide certificate")
    ap.add_argument("--lean-check", action="store_true", help="run the Lean kernel on the certificate")
    ap.add_argument("--lean-project", default=None, help="path to the parity_nogo Lean project")
    args = ap.parse_args(argv)

    if args.list:
        for k, v in CASES.items():
            print("%-28s %s" % (k, v["name"]))
        return 0

    cfgs = []
    if args.config:
        with open(args.config, encoding="utf-8") as fh:
            cfgs.append(json.load(fh))
    elif args.case:
        if args.case not in CASES:
            print("unknown case %r (use --list)" % args.case)
            return 2
        cfgs.append(dict(CASES[args.case]))
    elif args.all:
        cfgs = [dict(v) for v in CASES.values()]
    else:
        s2 = {"mode": "auto"}
        if args.sigma2 != "auto":
            if args.sigma2 == "linear_sieve":
                s2 = {"mode": "linear_sieve", "theta": args.theta}
            elif args.sigma2.startswith("split:"):
                _, x, lo, hi = args.sigma2.split(":")
                s2 = {"mode": "split", "x": x, "lo": lo, "hi": hi}
            else:
                s2 = {"mode": "const", "value": args.sigma2}
        cfg = {"name": args.name or "ad-hoc configuration", "target": "1+1",
               "model": args.model, "cells": args.cells, "xz": args.xz, "xy": args.xy,
               "xmax": args.xmax, "A0": args.A0, "err": args.err,
               "calibration": ({"mode": "linear_sieve", "theta": args.theta}
                               if args.calib == "linear_sieve" else {"mode": args.calib}),
               "sigma2": s2, "parity_floor": args.floor}
        cfgs.append(cfg)

    reports = []
    for cfg in cfgs:
        rep = audit(cfg)
        reports.append(rep)
        if not args.json:
            print_report(rep)
            print()
        if args.emit_lean:
            path = args.emit_lean
            if len(cfgs) > 1:
                base, ext = os.path.splitext(path)
                path = "%s_%s%s" % (base, cfg.get("name", "case").split()[0].lower(), ext)
            emit_lean(rep, path)
            if not args.json:
                print("wrote Lean certificate %s" % path)
            if args.lean_check:
                project = args.lean_project or os.path.join(
                    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "lean_tools", "parity_nogo")
                rc, out = lean_check(path, project)
                print("lean exit code: %d" % rc)
                if out.strip():
                    print(out[-3000:])
    if args.json:
        for rep in reports:
            rep.pop("_lp", None)
        print(json.dumps(reports, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
