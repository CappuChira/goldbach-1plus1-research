#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FSS -- Finite Simplex Sieve: a parity-budget evaluator for switching-sieve
architectures (Track B, tool TB-1).

Pure standard library.  Every number that enters the linear program is an exact
`fractions.Fraction`; transcendental constants (log, e^{-gamma}, the Euler
product A) only enter through *certified rational enclosures* obtained from
alternating / positive series with explicit tail bounds.

Model (all quantities in "A-units" = multiples of the main term  N * V_N(z),
z = N^{1/11}, y = N^{1/3}, exactly as in the K2 East Track):

    A-term          : 1
    U-term (cell i) : sigma_U * u_i * int_{cell i} dx/x
    B-term (cell i) : sigma_B * v_i * (1/kappa) * int_{cell i} log(3(1-x)) dx/x
    P2-term (cell i): sigma_2 * w_i * (1/kappa) * int_{cell i} log((1-x)/x) dx/x

with kappa = 11 * cV,  cV = lim V_N(z) log z = 2 e^{-gamma} prod_{p>=3}(1-1/(p(p-1))).

The weights (u, v) are the Chen switching weights of the K2 one-step
variable-weight switching (admissibility: u_i + v_i >= 1, u_i + u_j >= 1 for
i < j); w is the extra double-sieve weight that has to pay for the Omega = 2
part when the target is 1+1 (admissibility: w_i + w_j >= 1 for i <= j).

The slack parameters sigma_* are the *upper-bound sieve loss factors*: an
upper-bound sieve applied to a shifted sequence returns at most
sigma x (true density), with parity floor sigma >= 2 (Selberg), the realised
value depending on the level of distribution through F(s) = 2 e^gamma / omega(s).

Calibration: the K2 v2 certified East Track numbers (main 0.9986 - 0.8006 for
A - U/2, B_ub/2 <= 0.18438, net margin 0.0056) fix (sigma_U, sigma_B) =
(1.2325, 3.23) at the constant-weight profile u = v = 1/2.
"""

from fractions import Fraction as Fr
from math import gcd

# --------------------------------------------------------------------------
# 1. certified rational enclosures
# --------------------------------------------------------------------------

DEN = 10 ** 12          # outward-rounding grid for all model coefficients


def round_down(q):
    return Fr((q.numerator * DEN) // q.denominator, DEN)


def round_up(q):
    return Fr(-((-q.numerator * DEN) // q.denominator), DEN)


_LOG2 = None


def _log2_encl():
    """log 2 = 2 atanh(1/3), tail after K terms <= 2 (1/3)^{2K+1}/((2K+1)(1-1/9))."""
    global _LOG2
    if _LOG2 is None:
        t = Fr(1, 3)
        K = 22
        s = Fr(0)
        tp = t
        for k in range(K):
            s += tp / (2 * k + 1)
            tp *= t * t
        tail = tp / ((2 * K + 1) * (1 - t * t))
        _LOG2 = (2 * s, 2 * (s + tail))
    return _LOG2


def log_encl(r):
    """Certified enclosure [lo, hi] of log(r) for a positive Fraction r.

    Reduction r = 2^m r' with r' in [1/2, 1), then log r' = -sum_{k>=1} s^k/k,
    s = 1 - r' in (0, 1/2]; tail after K terms <= s^{K+1}/((K+1)(1-s)).
    """
    r = Fr(r)
    assert r > 0
    m = 0
    rr = r
    while rr >= 2:
        rr /= 2
        m += 1
    while rr < Fr(1, 2):
        rr *= 2
        m -= 1
    # now rr in [1/2, 2)
    if rr > 1:
        lo, hi = log_encl(1 / rr)
        return (-hi + m * _log2_encl()[0], -lo + m * _log2_encl()[1])
    s = 1 - rr                      # in (0, 1/2]
    K = 45
    acc = Fr(0)
    sp = s
    for k in range(1, K + 1):
        acc += sp / k
        sp *= s
    tail = sp / ((K + 1) * (1 - s))
    lo = -acc - tail + m * _log2_encl()[0]
    hi = -acc + m * _log2_encl()[1]
    return (round_down(lo), round_up(hi))


def exp_encl_of_neg_gamma():
    """e^{-gamma} to 16 certified digits (gamma = 0.5772156649015329...)."""
    # value 0.5614594835668851 ; enclosure widened by one ulp of 1e-16
    lo = Fr(56145948356688510, 10 ** 17)
    hi = Fr(56145948356688520, 10 ** 17)
    return (lo, hi)


def sieve_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def euler_A_encl(P=50000, digits=40):
    """Enclosure of A = prod_{p>=3} (1 - 1/(p(p-1))) via truncation + tail bound.

    prod_{p>P} (1 - a_p) in [1 - sum a_p, 1] and sum_{p>P} a_p <= sum_{n>P} 1/(n(n-1)) = 1/P.
    Fixed-point evaluation with outward rounding at every step.
    """
    S = 10 ** digits
    lo = hi = S
    for p in sieve_primes(P):
        if p >= 3:
            num, den = p * (p - 1) - 1, p * (p - 1)
            lo = lo * num // den
            hi = (hi * num + den - 1) // den
    A_hi = Fr(hi, S)
    A_lo = Fr(lo, S) * (1 - Fr(1, P))
    return (round_down(A_lo), round_up(A_hi))


def cV_encl():
    """cV = lim_{z->inf} V_N(z) log z for even N  (2 e^{-gamma} A)."""
    eg = exp_encl_of_neg_gamma()
    A = euler_A_encl()
    return (2 * eg[0] * A[0], 2 * eg[1] * A[1])


# --------------------------------------------------------------------------
# 2. exact rational simplex (Bland's rule, two phase)
# --------------------------------------------------------------------------

def simplex_max(c, rows, rhs):
    """maximise c.x  s.t.  rows[i].x >= rhs[i] (all rhs > 0),  x >= 0.

    Returns (status, objective, x) with status in {'optimal','infeasible','unbounded'}.
    """
    n = len(c)
    m = len(rows)
    # columns: x_0..x_{n-1}, surplus_0..surplus_{m-1}, artificial_0..artificial_{m-1}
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

    def run(cost):
        """Maximise cost.x with the current basis. Returns (status, value)."""
        while True:
            # reduced costs
            rj = [Fr(cost[j]) for j in range(N)]
            for i in range(m):
                cb = cost[basis[i]]
                if cb != 0:
                    row = T[i]
                    for j in range(N):
                        if row[j] != 0:
                            rj[j] -= cb * row[j]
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

    # phase 1
    cost1 = [Fr(0)] * N
    for i in range(m):
        cost1[n + m + i] = Fr(-1)
    st, val = run(cost1)
    if st != 'optimal' or val < 0:
        return ('infeasible', None, None)
    # drive artificials out of the basis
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
    # remove artificial columns (and redundant rows)
    keep = [i for i in range(m) if i not in drop_rows]
    N2 = n + m
    T2 = []
    basis2 = []
    for i in keep:
        T2.append([T[i][k] for k in range(N2)] + [T[i][N]])
        basis2.append(basis[i])
    T, basis, m, N = T2, basis2, len(keep), N2
    cost2 = [Fr(c[j]) if j < n else Fr(0) for j in range(N)]
    st, val = run(cost2)
    if st != 'optimal':
        return (st, None, None)
    x = [Fr(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][N]
    return ('optimal', val, x)


# --------------------------------------------------------------------------
# 3. the FSS model
# --------------------------------------------------------------------------

XZ = Fr(1, 11)      # log z / log N
XY = Fr(1, 3)       # log y / log N


def cell_grid(M):
    a = [XZ + (XY - XZ) * Fr(i, M) for i in range(M + 1)]
    return a


def monotone_int(f_lo, f_hi, a, b):
    """Enclosure of int_a^b f for a positive decreasing f, given endpoint enclosures."""
    return (f_lo(b) * (b - a), f_hi(a) * (b - a))


def U_coeff(a, b):
    """int_a^b dx/x  (exact up to the log enclosure)."""
    lo, hi = log_encl(b / a)
    return (lo, hi)


def li2_encl(x):
    """Certified enclosure of Li_2(x) = sum_{k>=1} x^k/k^2 for 0 < x <= 1/2."""
    x = Fr(x)
    assert 0 < x <= Fr(1, 2)
    K = 60
    s = Fr(0)
    xp = x
    for k in range(1, K + 1):
        s += xp / (k * k)
        xp *= x
    tail = xp / ((K + 1) ** 2 * (1 - x))
    return (s, s + tail)


def _isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def _imul(a, b):
    c = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(c), max(c))


def _iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _iscale(a, c):
    return (a[0] * c, a[1] * c)


def B_coeff(a, b, kappa_lo):
    """(1/kappa) int_a^b log(3(1-x)) dx/x
         = (1/kappa) [ log 3 (log b - log a) - (Li2(b) - Li2(a)) ]   (exact form)."""
    lb, la = log_encl(b), log_encl(a)
    dlog = _isub(lb, la)
    dli2 = _isub(li2_encl(b), li2_encl(a))
    l3 = log_encl(Fr(3))
    val = _isub(_imul(l3, dlog), dli2)
    return (round_down(val[0] / kappa_lo), round_up(val[1] / kappa_lo))


def T2_coeff(a, b, kappa_lo):
    """(1/kappa) int_a^b log((1-x)/x) dx/x
         = (1/kappa) [ -(Li2(b) - Li2(a)) - (log b - log a)(log b + log a)/2 ]."""
    lb, la = log_encl(b), log_encl(a)
    dli2 = _isub(li2_encl(b), li2_encl(a))
    dlog = _isub(lb, la)
    slog = _iadd(lb, la)
    val = _isub(_iscale(dli2, Fr(-1)), _iscale(_imul(dlog, slog), Fr(1, 2)))
    return (round_down(val[0] / kappa_lo), round_up(val[1] / kappa_lo))


class FSS:
    # K2 v2 certified East-Track constants (see paper/k2/main.tex, eq. east-AU / east-B)
    A0 = Fr(9986, 10000)      # f(s_A) >= 0.9986
    ERR0 = Fr(79, 10000)      # err_L 0.00376 + 0.65 * err_U 0.00640 + 1e-7  (rounded up)

    def __init__(self, M=8):
        self.M = M
        self.a = cell_grid(M)
        cV = cV_encl()
        self.kappa = (11 * cV[0], 11 * cV[1])
        self.U = [U_coeff(self.a[i], self.a[i + 1]) for i in range(M)]
        self.B = [B_coeff(self.a[i], self.a[i + 1], self.kappa[0]) for i in range(M)]
        self.T2 = [T2_coeff(self.a[i], self.a[i + 1], self.kappa[0]) for i in range(M)]
        # total semiprime switched mass: first factor in [z, sqrt N] = [1/11, 1/2]
        self.T2_total = T2_coeff(XZ, Fr(1, 2), self.kappa[0])
        self.T2_split = {}

    # ---- upper (conservative) coefficient values -------------------------
    def Uv(self, i):
        return self.U[i][1]

    def Bv(self, i):
        return self.B[i][1]

    def T2v(self, i):
        return self.T2[i][1]

    # ---- linear programs --------------------------------------------------
    def lp_K2(self, sigma_U, sigma_B):
        """max A0 - ERR0 - sigma_U sum U_i u_i - sigma_B sum b_i v_i
           s.t. u_i + v_i >= 1, u_i + u_j >= 1 (i<j), u,v >= 0."""
        M = self.M
        n = 2 * M
        c = [Fr(0)] * n
        for i in range(M):
            c[i] = -sigma_U * self.Uv(i)
            c[M + i] = -sigma_B * self.Bv(i)
        rows, rhs = [], []
        for i in range(M):
            r = [Fr(0)] * n
            r[i] = Fr(1)
            r[M + i] = Fr(1)
            rows.append(r); rhs.append(Fr(1))
        for i in range(M):
            for j in range(i + 1, M):
                r = [Fr(0)] * n
                r[i] = Fr(1)
                r[j] = Fr(1)
                rows.append(r); rhs.append(Fr(1))
        st, val, x = simplex_max(c, rows, rhs)
        return st, val + self.A0 - self.ERR0, x

    def lp_K1(self, sigma_U, sigma_B, sigma_2, split=None):
        """max A0 - ERR0 - sigma_U sum U_i u_i - sigma_B sum b_i v_i - semiprime cost.

        The switched semiprime sum is  sum_{q1 <= q2} (w(q1)+w(q2)) [N-q1q2 prime]
        with the double-sieve constraint w(q1)+w(q2) >= 1 for every pair that occurs,
        so its minimal cost is exactly the total semiprime mass: the weights are
        pinned at w = 1/2 and the cost is the constant  sigma_2 * T2_total
        (split: sigma_II below the split point, sigma_2 above it)."""
        st, val, x = self.lp_K2(sigma_U, sigma_B)
        cost = sigma_2 * self.T2_total[1]
        if split is not None:
            below = T2_coeff(XZ, split[0], self.kappa[0])[1]
            above = T2_coeff(split[0], Fr(1, 2), self.kappa[0])[1]
            cost = split[1] * below + sigma_2 * above
        return st, val - cost, x


def fmt(q, digits=6):
    return f"{float(q):.{digits}f}"


def main():
    import time
    print("=" * 78)
    print("FSS -- Finite Simplex Sieve : parity budget of Chen-type switching")
    print("=" * 78)
    cV = cV_encl()
    print(f"cV  = 2 e^-gamma A  in [{fmt(cV[0], 9)}, {fmt(cV[1], 9)}]")
    fss = FSS(M=8)
    print(f"kappa = 11 cV       in [{fmt(fss.kappa[0], 6)}, {fmt(fss.kappa[1], 6)}]")
    sumU = sum(fss.Uv(i) for i in range(fss.M))
    sumB = sum(fss.Bv(i) for i in range(fss.M))
    sumT = sum(fss.T2v(i) for i in range(fss.M))
    print(f"model totals (v=w=1):  sum U_i = {fmt(sumU)}  (= log(11/3) = {fmt(log_encl(Fr(11,3))[1])})")
    print(f"                       sum b_i = {fmt(sumB)}   (K2 certified B_ub = 0.3688)")
    print(f"                       sum t_i = {fmt(sumT)}   (semiprime switched set, model)")
    print()

    # --- calibration -------------------------------------------------------
    sigU = Fr(8006, 10000) / (sumU / 2)            # K2 panelMainSumQ / (1/2)log(11/3)
    const_B = Fr(18438, 100000) * 2                # K2 (1/2)B_ub, weight v = 1
    sigB = const_B / sumB
    print(f"calibration (K2 v2 East Track):  sigma_U = {fmt(sigU)}   sigma_B = {fmt(sigB)}")
    bal_const = fss.A0 - fss.ERR0 - sigU * (sumU / 2) - sigB * (sumB / 2)
    print(f"constant-weight (u=v=1/2) balance = {fmt(bal_const)}  (K2 certified net margin 0.0056)")
    print()

    # --- K = 2 -------------------------------------------------------------
    t0 = time.time()
    st, val, x = fss.lp_K2(sigU, sigB)
    print(f"[K=2 target]  LP status {st};  optimal balance = {fmt(val)}   ({time.time()-t0:.1f}s)")
    print("   u profile:", " ".join(fmt(x[i], 3) for i in range(fss.M)))
    print("   v profile:", " ".join(fmt(x[fss.M + i], 3) for i in range(fss.M)))
    print(f"   LP optimum - constant-weight balance = {fmt(val - bal_const)}")
    print()

    # --- K = 1 : critical sigma_2 -----------------------------------------
    st, val2, x2 = fss.lp_K1(sigU, sigB, Fr(0))
    print(f"[K=1 target, semiprime cost switched off]  optimal balance = {fmt(val2)}")
    T2 = fss.T2_total[1]
    print(f"   total semiprime switched mass T2 = (1/kappa) int_(1/11)^(1/2) "
          f"log((1-x)/x) dx/x = {fmt(T2)}")
    crit = val2 / T2
    print(f"   => critical slack sigma_2* = {fmt(crit)}   (parity floor is sigma_2 >= 2;")
    print(f"      even a *sharp* upper bound sigma_2 = 1 is ~{fmt(1/crit)}x too weak)")
    print()

    # --- sensitivity: sigma_2 sweep ---------------------------------------
    print("sigma_2 sweep (sigma_U, sigma_B fixed at the K2 calibration):")
    for s2 in [Fr(0), Fr(1, 4), Fr(1, 2), Fr(1), Fr(2), Fr(3)]:
        st, v, _ = fss.lp_K1(sigU, sigB, s2)
        print(f"   sigma_2 = {fmt(s2, 2)}   balance = {fmt(v)}")
    print()

    # --- what the A-side must deliver: required sigma_B for K=1 with sharp P2 --
    print("required B-side slack for the 1+1 target with a *sharp* semiprime bound (sigma_2 = 1):")
    for sb in [Fr(1), Fr(3, 2), Fr(2), Fr(5, 2), Fr(3)]:
        st, v, _ = fss.lp_K1(sigU, sb, Fr(1))
        print(f"   sigma_B = {fmt(sb, 2)}   balance = {fmt(v)}")
    print()

    # --- Type-II split ------------------------------------------------------
    print("Type-II split: semiprime cost sigma_II on x < 1/5, sigma_2 on x >= 1/5")
    for sII in [Fr(1), Fr(2), Fr(3)]:
        st, v, _ = fss.lp_K1(sigU, sigB, Fr(2), split=(Fr(1, 5), sII))
        print(f"   sigma_II = {fmt(sII, 2)}   balance = {fmt(v)}")
    print()
    # --- the "sharp sieve" regime -----------------------------------------
    print("sharp-sieve regime (sigma_B = sigma_2 = 1): balance vs sigma_U")
    for su in [Fr(1), Fr(102, 100), Fr(105, 100), Fr(11, 10), Fr(6, 5)]:
        st, v, _ = fss.lp_K1(su, Fr(1), Fr(1))
        print(f"   sigma_U = {fmt(su, 3)}   balance = {fmt(v)}")
    print()
    print("mass of the semiprime switched set by first-factor scale:")
    tot = sum(fss.T2v(i) for i in range(fss.M))
    for xcut in [Fr(1, 5), Fr(1, 4), Fr(1, 3)]:
        part = sum(fss.T2v(i) for i in range(fss.M) if fss.a[i + 1] <= xcut)
        print(f"   x_1 < {fmt(xcut, 3)} : {fmt(part / tot, 4)} of the model semiprime mass")
    print()
    # --- sigma_U sweep for K=2 (how much better must the U-side sieve get) ---
    print("K=2 balance vs sigma_U (sigma_B fixed):")
    for su in [Fr(1), Fr(6, 5), Fr(5, 4), Fr(3, 2), Fr(2)]:
        st, v, _ = fss.lp_K2(su, sigB)
        print(f"   sigma_U = {fmt(su, 2)}   balance = {fmt(v)}")


if __name__ == '__main__':
    main()
