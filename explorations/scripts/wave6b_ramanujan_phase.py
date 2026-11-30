#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave6b_ramanujan_phase.py -- Wave 6B / experiment B.

Exact (rational) phase diagram of the Zhu--Chan (1+a) programme with the
Kim--Sarnak parameter theta swept from 7/64 down to 0 (Ramanujan--Petersson),
plus the structural walls (medium-chart ceiling T_*, first-prime cutoff L).

Everything is derived from the printed inequalities of Zenodo 24653682
(Prop. medium-ceiling, Prop. first-ceiling, eq. (hecke-tests), eq.
(portable-pretests), eq. (portable-monomials)) with the two Hecke exponents
        h1 = theta,          h2 = theta + 1/4
(M(A,S) = A^theta (1 + sqrt(A)/S^2)^{1/2} <= A^theta + A^{theta+1/4}/S).
No floating point is used for the structural statements: the LP is solved by
exact rational vertex enumeration and the exponentials are evaluated in
50-digit directed-rounding decimal arithmetic.

Usage:  python wave6b_ramanujan_phase.py [--svg out.svg]
"""
import importlib.util
import itertools
import os
import sys
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "tools", "parity_auditor.py"))
_spec = importlib.util.spec_from_file_location("parity_auditor", TOOLS)
pa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pa)

# ---------------------------------------------------------------------------
# printed constants of the preprint (exact rationals)
# ---------------------------------------------------------------------------
R0 = 22530937314246640995447062449100
R1 = 376396661274257345242499351009
D_M = Fr(10 ** 30 * R0 + R1, 1073741824 * 10 ** 52)      # eq. (matched-d)
K_FIN = Fr(675781447950082997837, 10 ** 20)               # final upper price
K_R = Fr("6.76076607655016121")                           # price at the reference cutoff
A_HEAD = Fr("1.73307428661835795213")                     # headline exponent
THETA_KS = Fr(7, 64)                                      # Kim--Sarnak
T_STAR_KS = Fr(233, 384)                                  # Prop. medium-ceiling
L_FIRST = Fr(1, 4)                                        # Prop. first-ceiling
WEIL_RHS = Fr(1021, 512)                                  # last line of (portable-pretests)

# ---------------------------------------------------------------------------
# 0. directed-rounding exp / log in 50 digits (pure stdlib decimal)
# ---------------------------------------------------------------------------
PREC = 50
CTX_LO = Context(prec=PREC, rounding=ROUND_FLOOR)
CTX_HI = Context(prec=PREC, rounding=ROUND_CEILING)


def dexp_encl(x):
    """certified enclosure [lo, hi] of exp(x) for a rational x, |x| <= 2."""
    x = Fr(x)
    lo = CTX_LO.exp(CTX_LO.divide(Decimal(x.numerator), Decimal(x.denominator)))
    hi = CTX_HI.exp(CTX_HI.divide(Decimal(x.numerator), Decimal(x.denominator)))
    return lo, hi


def dlog_encl(x):
    """certified enclosure [lo, hi] of log(x) for a positive rational x."""
    x = Fr(x)
    lo = CTX_LO.ln(CTX_LO.divide(Decimal(x.numerator), Decimal(x.denominator)))
    hi = CTX_HI.ln(CTX_HI.divide(Decimal(x.numerator), Decimal(x.denominator)))
    return lo, hi


def fmt_dec(d, digits=10):
    q = Decimal(10) ** (-digits)
    return str(d.quantize(q))


# ---------------------------------------------------------------------------
# 1. the medium chart: exact LP for the modulus ceiling T_*(theta)
# ---------------------------------------------------------------------------
def medium_constraints(theta):
    """Rows A x <= b for x = (n, q, s, r) >= 0 (all printed tests at |a_0| ~ X).

    (portable-pretests)   sigma < n < 1/2, q < n, T < 7/10, n+q < 1, 2n+T < 17/10,
                          n + 5q/2 + 3(s+r) < 1021/512        (preliminary Weil sum)
    (portable-monomials)  U^2 Q2 Q3^2 < X          -> 2n + s + 2r < 1
                          |a_0|^{h1} U Q1 Q2^5 Q3^2 < X^2 -> h1 + n + q + 5s + 2r < 2
                          |a_0|^{h2} U Q1 Q2^4 Q3^2 < X^2 -> h2 + n + q + 4s + 2r < 2
    """
    h1, h2 = Fr(theta), Fr(theta) + Fr(1, 4)
    return [
        ("n <= 1/2",            [1, 0, 0, 0], Fr(1, 2)),
        ("q <= n",              [-1, 1, 0, 0], Fr(0)),
        ("T <= 7/10",           [0, 1, 1, 1], Fr(7, 10)),
        ("n + q <= 1",          [1, 1, 0, 0], Fr(1)),
        ("2n + T <= 17/10",     [2, 1, 1, 1], Fr(17, 10)),
        ("Weil n+5q/2+3(s+r)",  [1, Fr(5, 2), 3, 3], WEIL_RHS),
        ("diagonal 2n+s+2r",    [2, 0, 1, 2], Fr(1)),
        ("regular h1",          [1, 1, 5, 2], Fr(2) - h1),
        ("regular h2",          [1, 1, 4, 2], Fr(2) - h2),
    ]


def lp_sup_T(theta):
    """sup of T = q+s+r over the closure of the medium chart, by exact vertex
    enumeration (4 variables).  Returns (T, vertex, active-set)."""
    cons = medium_constraints(theta)
    rows = [[Fr(v) for v in c[1]] for c in cons] + [[Fr(-1), Fr(0), Fr(0), Fr(0)], [Fr(0), Fr(-1), Fr(0), Fr(0)],
                                                    [Fr(0), Fr(0), Fr(-1), Fr(0)], [Fr(0), Fr(0), Fr(0), Fr(-1)]]
    rhs = [Fr(c[2]) for c in cons] + [Fr(0)] * 4
    names = [c[0] for c in cons] + ["n>=0", "q>=0", "s>=0", "r>=0"]
    best = None
    for idx in itertools.combinations(range(len(rows)), 4):
        A = [rows[i] for i in idx]
        b = [rhs[i] for i in idx]
        # solve 4x4 by Fraction Gaussian elimination
        M = [A[i][:] + [b[i]] for i in range(4)]
        ok = True
        for col in range(4):
            piv = None
            for r in range(col, 4):
                if M[r][col] != 0:
                    piv = r
                    break
            if piv is None:
                ok = False
                break
            M[col], M[piv] = M[piv], M[col]
            p = M[col][col]
            M[col] = [v / p for v in M[col]]
            for r in range(4):
                if r != col and M[r][col] != 0:
                    f = M[r][col]
                    M[r] = [M[r][k] - f * M[col][k] for k in range(5)]
        if not ok:
            continue
        x = [M[i][4] for i in range(4)]
        if any(v < 0 for v in x):
            continue
        if any(sum(rows[i][j] * x[j] for j in range(4)) > rhs[i] for i in range(len(rows))):
            continue
        T = x[1] + x[2] + x[3]
        if best is None or T > best[0]:
            best = (T, x, [names[i] for i in idx])
    return best


def T_star_closed(theta):
    """(4 - h2)/6 = 5/8 - theta/6: the dual bound reg2 + 2 * diagonal."""
    return Fr(5, 8) - Fr(theta) / 6


def dual_certificate(theta):
    """(reg2) + 2 (diagonal):  h2 + 6T + 5(n-q) <= 4  ->  T <= (4-h2-5 delta)/6."""
    h2 = Fr(theta) + Fr(1, 4)
    # row combination: reg2 (n+q+4s+2r <= 2-h2) + 2 * diagonal (2n+s+2r <= 1)
    comb = [Fr(1) + 2 * Fr(2), Fr(1), Fr(4) + 2 * Fr(1), Fr(2) + 2 * Fr(2)]
    rhs = (Fr(2) - h2) + 2 * Fr(1)
    # comb . x = 5n + q + 6s + 6r = 6T + 5(n - q)
    assert comb == [5, 1, 6, 6]
    return comb, rhs, (Fr(4) - h2) / 6


# ---------------------------------------------------------------------------
# 2. the (1+a) budget:  m(b) = d + k log b,  a* = 1 + exp(-d/k)
# ---------------------------------------------------------------------------
def a_of(d, k):
    """certified enclosure of 1 + exp(-d/k)"""
    lo, hi = dexp_encl(-Fr(d) / Fr(k))
    return Decimal(1) + lo, Decimal(1) + hi


def k_floor(theta):
    return 4 / T_star_closed(theta)


def k_actual_scaled(theta):
    """physical-tree price if the excess over the floor keeps its ratio"""
    rho = K_FIN / (4 / T_STAR_KS)
    return rho * k_floor(theta)


def k_actual_excess(theta):
    """physical-tree price if the excess over the floor stays an absolute constant"""
    return k_floor(theta) + (K_FIN - 4 / T_STAR_KS)


def required_T(d, a):
    """level T_eff = 4/k needed to reach exponent a at coefficient d (as Decimals)"""
    lo, hi = dlog_encl(1 / (Fr(a) - 1))
    dd = Decimal(Fr(d).numerator) / Decimal(Fr(d).denominator)
    return 4 * hi / dd, 4 * lo / dd


def required_d(k, a):
    """price k needed at coefficient d = 1, i.e. k = d / log(1/(a-1)) per unit d (as Decimals)"""
    lo, hi = dlog_encl(1 / (Fr(a) - 1))
    kk = Decimal(Fr(k).numerator) / Decimal(Fr(k).denominator)
    return kk * lo, kk * hi


# ---------------------------------------------------------------------------
# 3. reports
# ---------------------------------------------------------------------------
THETA_GRID = [Fr(7, 64) * Fr(16 - j, 16) for j in range(17)] + [Fr(1, 5), Fr(3, 16), Fr(1, 8)]


def part1():
    print("=" * 104)
    print("[1] Medium-chart modulus ceiling T_*(theta)   (exact rational LP, 4 variables, 9 tests + x >= 0)")
    print("=" * 104)
    comb, rhs, bound = dual_certificate(0)
    print(f"    dual certificate (reg2) + 2*(diagonal):  5n + q + 6s + 6r <= 4 - h2,  i.e. 6T + 5(n-q) <= 4 - h2")
    print(f"    => T <= (4 - h2)/6 = 5/8 - theta/6   (h2 = theta + 1/4)")
    print(f"    {'theta':>10s} {'T_* (LP)':>14s} {'5/8-theta/6':>14s} {'match':>6s} {'4/T_*':>12s} {'Weil slack':>11s}  active set at the optimum")
    for th in THETA_GRID:
        T, x, act = lp_sup_T(th)
        Tc = T_star_closed(th)
        weil = WEIL_RHS - (Fr(1, 10) + 3 * T)         # the paper's construction point n = q = 1/5
        print(f"    {str(th):>10s} {str(T):>14s} {str(Tc):>14s} {'OK' if T == Tc else 'FAIL':>6s}"
              f" {float(4 / Tc):12.6f} {float(weil):11.6f}  {', '.join(act)}")
        assert T == Tc, (th, T, Tc)
    print("    Kim--Sarnak check: T_*(7/64) = 233/384 (printed), price floor 4/T_* = 384*4/233 =",
          f"{float(4 / T_STAR_KS):.6f}")
    print("    Ramanujan--Petersson limit: T_*(0) = 5/8, price floor 6.4  (Weil test 1/10 + 3T = 1.975 < 1021/512 =",
          f"{float(WEIL_RHS):.6f} still strict)")
    print("    Note: T_* is a supremum, not attained: at theta = 0 the diagonal and BOTH regular tests are tight.")


def part2():
    print()
    print("=" * 104)
    print("[2] Minimal reachable exponent a(theta)  (d = d_m certified, three price models)")
    print("=" * 104)
    print(f"    d_m = {float(D_M):.14f}   k_fin = {float(K_FIN):.14f}   headline a = {A_HEAD}")
    lo, hi = a_of(D_M, K_FIN)
    print(f"    check: 1 + exp(-d_m/k_fin) in [{fmt_dec(lo, 18)}, {fmt_dec(hi, 18)}]  (printed 1.73307428661835795213)")
    print(f"    {'theta':>10s} {'T_*':>10s} {'k floor':>10s} {'a floor':>14s} {'a scaled':>14s} {'a excess':>14s}"
          f" {'T_eff scaled':>13s}")
    rows = []
    for th in THETA_GRID[:17]:
        T = T_star_closed(th)
        a0 = a_of(D_M, k_floor(th))
        a1 = a_of(D_M, k_actual_scaled(th))
        a2 = a_of(D_M, k_actual_excess(th))
        rows.append((th, T, a0, a1, a2))
        print(f"    {str(th):>10s} {float(T):10.6f} {float(k_floor(th)):10.6f} {fmt_dec(a0[1], 9):>14s}"
              f" {fmt_dec(a1[1], 9):>14s} {fmt_dec(a2[1], 9):>14s} {float(4 / k_actual_scaled(th)):13.6f}")
    return rows


def part3():
    print()
    print("=" * 104)
    print("[3] What would a = 1.6 / 1.5 / 1.1 / 1.01 require?   (d = d_m unless stated)")
    print("=" * 104)
    print(f"    {'a':>8s} {'k needed':>12s} {'T_eff=4/k':>11s} {'vs floor 6.4':>13s} {'d needed at T_*=5/8':>21s}")
    for a in ("1.73", "1.72", "1.7", "1.6", "1.5", "1.1", "1.01"):
        a = Fr(a)
        llo, lhi = dlog_encl(1 / (a - 1))                 # log(1/b) in [llo, lhi]
        dm = Decimal(D_M.numerator) / Decimal(D_M.denominator)
        kd = dm / llo                                     # k needed = d / log(1/b), upper end
        dlo, dhi = required_d(4 / T_star_closed(0), a)     # d needed at the Ramanujan floor price 6.4
        print(f"    {str(a):>8s} {float(kd):12.6f} {float(4 / kd):11.6f}"
              f" {float(kd - Decimal(64) / Decimal(10)):+13.6f} {fmt_dec(dhi, 6):>21s}")
    print("    (a = 1.5 needs T_eff = 1.32 > 1: impossible at ANY distribution level; a = 1.6 needs T_eff = 0.974.)")
    print("    a -> 1: k log(1/b) diverges; with k >= 6.4 the margin d_m - k log(1/b) is positive only for")
    for b in ("0.72", "0.5", "0.1", "0.01"):
        lo, hi = dlog_encl(Fr(b))
        dm = Decimal(D_M.numerator) / Decimal(D_M.denominator)
        print(f"        b = {b:>5s}: 6.4*log(1/b) = {fmt_dec(-Decimal(64) / Decimal(10) * hi, 6):>12s}"
              f"   margin = {fmt_dec(dm + Decimal(64) / Decimal(10) * lo, 6):>12s}")


def part4():
    print()
    print("=" * 104)
    print("[4] First-prime cutoff L = 1/4 and its price  (theta-independent: the obstruction already drops h1)")
    print("=" * 104)
    # the necessary tests of Prop. first-ceiling, with the Hecke loss discarded
    cons = [("q < n", [-1, 1, 0, 0], Fr(0)), ("2n+s+2r < 1", [2, 0, 1, 2], Fr(1)),
            ("n+q+5s+2r < 2", [1, 1, 5, 2], Fr(2)), ("n <= 1/4 (singleton)", [1, 0, 0, 0], Fr(1, 4))]
    # two primes x, y in (1/4, H) close to 1/4 placed on the medium chart, n > 1/8
    # enumerate the placements of the two primes into the three groups
    import itertools as it
    placements = {"both in Q2": (0, 1, 1, 0), "both in Q3": (0, 0, 1, 1), "one in Q2, one in Q3": (0, 0, 1, 1),
                  "one in Q1, one in Q2": (1, 1, 0, 0), "one in Q1, one in Q3": (1, 0, 1, 0),
                  "both in Q1": (2, 0, 0, 0)}
    print("    With two mandatory first primes of exponent x, y > 1/4 (so their sum x+y > 1/2 > n <= 1/4):")
    print("      q < n forces Q1 to stay empty unless the medium variable is a union (then n >= 757/2000 > 3/8);")
    print("      with Q1 empty, both primes in Q2 violate n+q+5s+2r < 2 (s > 1/2), both in Q3 violate")
    print("      2n+s+2r < 1 (2r > 1/2 is fine, but r > 1/2 forces 2r > 1), one in each gives 2n+s+2r > 1.")
    print("    => the obstruction uses only q < n, 2n+s+2r < 1, n+q+5s+2r < 2, i.e. h1 = 0: L = 1/4 for every theta.")
    rho = Fr(19, 96)
    u = 1 - rho / L_FIRST
    l1 = pa.log_encl(1 - u)
    l2 = pa.log_encl(u)
    li2 = pa.li2_encl(u)
    # Delta = 16 { -1/2 log^2(1-u) + log u log(1-u) + Li2(u) }
    L1 = (Decimal(l1[0].numerator) / Decimal(l1[0].denominator), Decimal(l1[1].numerator) / Decimal(l1[1].denominator))
    L2 = (Decimal(l2[0].numerator) / Decimal(l2[0].denominator), Decimal(l2[1].numerator) / Decimal(l2[1].denominator))
    LI = (Decimal(li2[0].numerator) / Decimal(li2[0].denominator), Decimal(li2[1].numerator) / Decimal(li2[1].denominator))
    lo = Decimal(16) * (-Decimal(1) / Decimal(2) * L1[1] * L1[1] + L2[0] * L1[1] + LI[0])
    hi = Decimal(16) * (-Decimal(1) / Decimal(2) * L1[0] * L1[0] + L2[1] * L1[0] + LI[1])
    print(f"    price of the extension: Delta = 16{{-1/2 log^2(1-u) + log u log(1-u) + Li2(u)}}, u = 1 - (19/96)/(1/4) = {u}")
    print(f"      certified: {fmt_dec(lo, 15)} < Delta < {fmt_dec(hi, 15)}   (printed 8.951821883791215991824519..520)")


def part5():
    """(theta, T) -> a phase diagram: a = 1 + exp(-d_m T / 4); feasible region T <= T_*(theta)."""
    print()
    print("=" * 104)
    print("[5] Phase diagram (theta, T) -> a = 1 + exp(-d_m * T / 4);  '#' = outside the medium-chart ceiling")
    print("=" * 104)
    Ts = [Fr(1, 2) + Fr(i, 40) for i in range(0, 21)]            # T = 0.500 ... 1.000
    ths = [Fr(7, 64) * Fr(16 - j, 16) for j in range(0, 17, 2)]  # 8 rows
    head = "    theta \ T " + "".join(f"{float(T):6.3f}" for T in Ts[::2])
    print(head)
    for th in ths:
        row = f"    {float(th):9.5f} "
        for T in Ts:
            if T > T_star_closed(th):
                row += "     #"
            else:
                a = a_of(D_M, 4 / T)[1]
                row += f" {float(a):5.3f}"
        print(row)
    print("    iso-a levels:  " + "   ".join(
        f"a={a}: T={float(required_T(D_M, Fr(a))[0]):.4f}" for a in ("1.8", "1.75", "1.73", "1.72", "1.7", "1.6", "1.5")))
    print("    reading: the whole feasible band T <= T_*(theta) <= 5/8 sits above a = 1.7205; the 1.6 and 1.5")
    print("    iso-lines (T = 0.974, 1.322) lie outside even the theta = 0 ceiling, and 1.5 beyond T = 1 itself.")


def svg(path):
    """pure-stdlib SVG of the phase diagram (theta on x, T on y, colour = a)."""
    W, H = 900, 560
    x0, y0, x1, y1 = 90, 60, 860, 480
    th_lo, th_hi = 0.0, float(THETA_KS)
    T_lo, T_hi = 0.5, 1.0

    def X(th):
        return x0 + (th - th_lo) / (th_hi - th_lo) * (x1 - x0)

    def Y(T):
        return y1 - (T - T_lo) / (T_hi - T_lo) * (y1 - y0)

    def col(a):
        # 1.72 (green) -> 2.0 (red); a in [1.70, 2.0]
        t = max(0.0, min(1.0, (a - 1.70) / 0.30))
        r = int(60 + 195 * t)
        g = int(200 - 130 * t)
        b = int(110 - 60 * t)
        return f"rgb({r},{g},{b})"

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           '<rect width="100%" height="100%" fill="#11161b"/>',
           '<text x="450" y="30" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="17" text-anchor="middle">'
           'Wave 6B: minimal reachable 1+a exponent, Zhu–Chan medium chart (d = d_m = 2.09836)</text>']
    # cells
    nth, nT = 48, 50
    for i in range(nth):
        th = th_lo + (th_hi - th_lo) * (i + 0.5) / nth
        for j in range(nT):
            T = T_lo + (T_hi - T_lo) * (j + 0.5) / nT
            a = float(a_of(D_M, 4 / Fr(T).limit_denominator(10 ** 6))[1])
            cx, cy = X(th), Y(T)
            cw = (x1 - x0) / nth + 0.6
            ch = (y1 - y0) / nT + 0.6
            feasible = T <= float(T_star_closed(Fr(th).limit_denominator(10 ** 6)))
            out.append(f'<rect x="{cx - cw / 2:.2f}" y="{cy - ch / 2:.2f}" width="{cw:.2f}" height="{ch:.2f}" '
                       f'fill="{col(a)}" fill-opacity="{0.95 if feasible else 0.22}"/>')
    # ceiling curve T_*(theta) = 5/8 - theta/6
    pts = " ".join(f"{X(th):.2f},{Y(0.625 - th / 6):.2f}" for th in [th_lo + (th_hi - th_lo) * k / 60 for k in range(61)])
    out.append(f'<polyline points="{pts}" fill="none" stroke="#e5a93c" stroke-width="3"/>')
    out.append(f'<text x="{X(0.02):.1f}" y="{Y(0.625) - 8:.1f}" fill="#e5a93c" font-family="Segoe UI, Arial" font-size="13">'
               'T*(θ) = 5/8 − θ/6  (medium-chart ceiling)</text>')
    # iso-a lines
    for a, lab in ((1.7205, "a = 1.7205 (θ=0 floor)"), (1.7274, "a = 1.7274 (θ=7/64 floor)"),
                   (1.7331, "a = 1.73307 (achieved)"), (1.6, "a = 1.6"), (1.5, "a = 1.5")):
        T = float(required_T(D_M, Fr(a).limit_denominator(10 ** 6))[0])
        if T_lo <= T <= T_hi:
            out.append(f'<line x1="{x0}" y1="{Y(T):.2f}" x2="{x1}" y2="{Y(T):.2f}" stroke="#f4f1ea" '
                       f'stroke-width="1" stroke-dasharray="5,4"/>')
            out.append(f'<text x="{x1 - 6}" y="{Y(T) - 5:.1f}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="12" '
                       f'text-anchor="end">{lab}</text>')
    # axes
    out.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="#f4f1ea" stroke-width="1.2"/>')
    for k in range(0, 8):
        th = th_hi * k / 7
        out.append(f'<text x="{X(th):.1f}" y="{y1 + 20}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="12" '
                   f'text-anchor="middle">{th:.4f}</text>')
    for k in range(0, 11):
        T = T_lo + (T_hi - T_lo) * k / 10
        out.append(f'<text x="{x0 - 8}" y="{Y(T) + 4:.1f}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="12" '
                   f'text-anchor="end">{T:.2f}</text>')
    out.append(f'<text x="{(x0 + x1) / 2}" y="{H - 20}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="14" '
               f'text-anchor="middle">Kim–Sarnak parameter θ (0 = Ramanujan–Petersson, 7/64 = Kim–Sarnak)</text>')
    out.append(f'<text x="22" y="{(y0 + y1) / 2}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="14" '
               f'text-anchor="middle" transform="rotate(-90 22 {(y0 + y1) / 2})">modulus level T (price k = 4/T)</text>')
    out.append(f'<text x="{x0 + 10}" y="{y0 + 20}" fill="#f4f1ea" font-family="Segoe UI, Arial" font-size="12">'
               'dim = above the ceiling (infeasible in this architecture); colour: green a≈1.70 → red a≈2.00</text>')
    out.append('</svg>')
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return path


def part6():
    """Envelope for the Chen coefficient d under theta -> 0 (heuristic, from the ablation table)."""
    print()
    print("=" * 104)
    print("[6] Does the coefficient d also improve when theta -> 0?  (envelope from the paper's own ablation table)")
    print("=" * 104)
    a_joint = Fr("1.73577970734211833971")       # Table 1, 'Joint estimates at K_r' (with the Hecke improvement)
    a_no_ord = Fr("1.74104779")                  # ablation 'no-ordinary' (ordinary one-mark Hecke improvement removed)
    l_lo, l_hi = dlog_encl(a_no_ord - 1)
    l2_lo, l2_hi = dlog_encl(a_joint - 1)
    Kr = Decimal(K_R.numerator) / Decimal(K_R.denominator)
    d_joint = -Kr * l2_hi                        # d = K_r log(1/(a-1)) = -K_r log(a-1)
    d_no = -Kr * l_lo
    gain = d_joint - d_no                        # value of the whole ordinary one-mark Hecke improvement
    dm = Decimal(D_M.numerator) / Decimal(D_M.denominator)
    print(f"    d(joint, K_r) = K_r log(1/(a-1)) = {fmt_dec(d_joint, 9)}   (printed 2.07436877741)")
    print(f"    d(no-ordinary)                     = {fmt_dec(d_no, 9)}   -> the entire ordinary one-mark Hecke")
    print(f"    improvement is worth Delta d <= {fmt_dec(gain, 6)} (Delta a = 0.005268 at T_eff = 0.5916).")
    print("    Under theta -> 0 the ordinary one-mark cap (eq. hecke-ordinary-cap)")
    print("      lambda(KS) = min{0.595, (1+l)/2, 1-7/128-3h/2, 1-23/128-h, (32-17h)/39} - 1e-4")
    print("      lambda(0)  = min{0.595, (1+l)/2, 1-3h/2, 7/8-h} - 1e-4,   25/128 <= l < h <= 0.279,")
    print("    so the cap rises only on h > 0.2335 (and by at most 0.055); the whole theta-gain of d is therefore")
    print("    bounded by the KS gain above.  Optimistic envelope:")
    for label, d in (("d = d_m (no gain)", dm), ("d = d_m + 0.0483 (full KS gain)", dm + gain)):
        a = a_of(Fr(d).limit_denominator(10 ** 12), k_floor(0))
        print(f"      {label:32s} -> a(theta = 0, floor price 6.4) = {fmt_dec(a[1], 6)}")
    print("    (heuristic envelope, not a theorem: it assumes the ordinary one-mark term carries all theta-dependence of d.)")


def main():
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    if "--svg" in sys.argv:
        p = svg(sys.argv[sys.argv.index("--svg") + 1])
        print(f"\n    SVG phase diagram written to {p}")
    print("\nVERDICT (experiment B): removing the whole exceptional-spectrum loss (theta: 7/64 -> 0, i.e. assuming")
    print("Ramanujan--Petersson) lifts the medium-chart ceiling only from 233/384 to 5/8 and lowers the price floor")
    print("from 6.5923 to 6.4; with the certified Chen coefficient d_m the programme stops at a = 1.7205 (floor)")
    print("or 1.7261 (physical-tree price).  GRH does not enter any exponent of this architecture.  1.6 would need")
    print("level 0.974, 1.5 level 1.32 > 1: the wall is the linear-sieve price 4/T together with the finite")
    print("coefficient d, i.e. the parity barrier, not the exceptional spectrum.")


if __name__ == "__main__":
    main()
