#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave6b_b13_hecke_fricke.py -- Wave 6B / experiment A.

Migration test of the Pascadi--Zhu weapon (short Hecke moment + Fricke involution,
Zenodo 24653682 Thm 1.1 / 1.2) onto the Wave 3 B13 far-product hard core
    lambda = log g / log n in (27/64, 511/768],  mu = log h / log n in (127/256, 37/64],
    g h > 2 n^{1+3/8192},  2 lambda + 3 mu >= 1361/512   (outside the S2 region).

Pure standard library, exact rational arithmetic.

Parts
  [1] exact S2 boundary 2 lambda + 3 mu < 1361/512 (re-derived from the Wave 3 row ledger)
  [2] can the Zhu--Chan medium chart (the only place the short Hecke moment is used)
      be realised on the hard core?  all assignments of (Type-I variable, modulus groups)
      x all admissible q-exponents t <= 1/16;  exact infeasibility margins
  [3] the level problem: M(A,S) = A^theta (1 + sqrt A / z)^{1/2} needs z >> sqrt n;
      the B13 modulus h = b q is squarefree, so the available levels are 1, q, b, q^2, b^2, b q
  [4] row-level exponent ledger: trivial, repo Weil row bound, KMS 2017, Blomer--Pascadi 2026,
      Hecke moment at level 1 (loss A^{9/128} in the norm vs the pointwise Kim--Sarnak bound),
      conjectural square-root cancellation
  [5] the Kloosterman-fraction reformulation of the completed left step (lead, not a bound)
"""
from fractions import Fraction as Fr
from math import log

# ---------------------------------------------------------------------------
# B13 geometry (B13InnerLowFarShortLeftSaving.lean, see WAVE3_B13_AND_CENTRAL_ES.md)
# ---------------------------------------------------------------------------
LAM_LO, LAM_HI = Fr(27, 64), Fr(511, 768)
MU_LO, MU_HI = Fr(127, 256), Fr(37, 64)
PROD_LO = 1 + Fr(3, 8192)
T_QCAP = Fr(1, 16)                 # right step h = b q with q prime <= U = n^{1/16}
EPS_A, EPS_G = Fr(17, 4096), Fr(1, 8192)
X_MAX = Fr(63, 256) - Fr(1, 4096)
X_MIN = Fr(16, 256) - Fr(1, 4096)
KEEP_LOW = (Fr(515, 1024), Fr(535, 1024))     # excluded h-band when lambda <= 21/32
LAM_KEEP = Fr(21, 32)


def in_far_region(lam, mu):
    if not (LAM_LO < lam <= LAM_HI and MU_LO < mu <= MU_HI):
        return False
    if lam + mu <= PROD_LO:
        return False
    if lam <= LAM_KEEP and KEEP_LOW[0] < mu <= KEEP_LOW[1]:
        return False
    return True


def in_hard_core(lam, mu):
    return in_far_region(lam, mu) and 2 * lam + 3 * mu >= Fr(1361, 512)


# ---------------------------------------------------------------------------
# [1] the S2 boundary, re-derived
# ---------------------------------------------------------------------------
def row_exponents(lam, mu, x):
    """Wave 3 generalised row ledger (S2): rho = lam + mu - x."""
    rho = lam + mu - x
    diag = rho + (x + EPS_A) / 2
    off = (x + EPS_A) + rho / 2 + 3 * mu / 4 + EPS_G
    return diag, off


def s2_best(lam, mu):
    """min over admissible x of max(diag, off) (closed form: diag = off)."""
    x = lam / 2 - mu / 4 - Fr(9, 4096)
    xc = min(max(x, X_MIN), X_MAX)
    d, o = row_exponents(lam, mu, xc)
    return max(d, o), xc


# ---------------------------------------------------------------------------
# [2] the Zhu--Chan medium chart on the B13 modulus
# ---------------------------------------------------------------------------
H1, H2 = Fr(7, 64), Fr(23, 64)          # Kim--Sarnak; under Ramanujan both -> 0, 1/4
WEIL_RHS = Fr(1021, 512)


def medium_tests(n, q, s, r, h1=H1, h2=H2):
    """All printed tests of Thm 1.2(ii) at |a_0| ~ x (alpha = 1), sig -> 0.
    Returns (ok, list of (name, slack))."""
    T = q + s + r
    tests = [
        ("n < 1/2", Fr(1, 2) - n),
        ("q < n", n - q),
        ("T < 7/10", Fr(7, 10) - T),
        ("n+q < 1", Fr(1) - n - q),
        ("2n+T < 17/10", Fr(17, 10) - 2 * n - T),
        ("Weil n+5q/2+3(s+r)", WEIL_RHS - (n + Fr(5, 2) * q + 3 * (s + r))),
        ("diagonal 2n+s+2r < 1", Fr(1) - 2 * n - s - 2 * r),
        ("regular h1", Fr(2) - h1 - n - q - 5 * s - 2 * r),
        ("regular h2", Fr(2) - h2 - n - q - 4 * s - 2 * r),
    ]
    return all(v > 0 for _, v in tests), tests


def assignments(lam, mu, t):
    """All ways to feed the B13 bilinear sum into the three-group template.
    U = Type-I variable (g or r), modulus groups = (b, q, 1) in the six orders.
    Exponents: g -> lam, r -> 1-lam, b -> mu - t, q -> t."""
    out = []
    for uname, n in (("U=g", lam), ("U=r", 1 - lam)):
        for order in ("b,q,1", "b,1,q", "q,b,1", "q,1,b", "1,b,q", "1,q,b"):
            groups = {"b": mu - t, "q": t, "1": Fr(0)}
            qe, se, re = (groups[k] for k in order.split(","))
            out.append((f"{uname}; Q1,Q2,Q3 = {order}", n, qe, se, re))
    return out


def best_slack(lam, mu, t, h1=H1, h2=H2):
    """largest slack over the assignments (positive => the medium chart is realisable)."""
    best = None
    for name, n, q, s, r in assignments(lam, mu, t):
        ok, tests = medium_tests(n, q, s, r, h1, h2)
        worst = min(tests, key=lambda kv: kv[1])
        if best is None or worst[1] > best[0]:
            best = (worst[1], name, worst[0])
    return best


# ---------------------------------------------------------------------------
# [3] levels available in B13 and the moment multiplier
# ---------------------------------------------------------------------------
def moment_norm_exponent(zeta, theta=Fr(7, 64)):
    """log_n of M(A,S)^{1/2} with A = n, z = n^zeta:  M = A^theta (1 + sqrt A / z)^{1/2}."""
    extra = max(Fr(0), (Fr(1, 2) - zeta) / 2)          # (sqrt A / z)^{1/2} inside M, then sqrt
    return theta / 2 + extra / 2


def pointwise_norm_exponent(theta=Fr(7, 64)):
    return theta


def level_table(lam, mu, t):
    """candidate levels z (as exponents) and the Kloosterman modulus c that goes with them."""
    b = mu - t
    rows = [
        ("level 1 (direct Kuznetsov, c = h)", Fr(0), mu),
        ("z = q  (level the prime factor, c = b)", t, b),
        ("z = b  (level the rough factor, c = q)", b, t),
        ("z = q^2 (disperse over q, c = b)", 2 * t, b),
        ("z = b^2 (disperse over b, c = q)", 2 * b, t),
        ("z = b q = h (whole modulus as level, c = 1)", mu, Fr(0)),
        ("z = h^2 (disperse over h, c = 1)", 2 * mu, Fr(0)),
    ]
    return rows


# ---------------------------------------------------------------------------
# [4] row-level ledger
# ---------------------------------------------------------------------------
def ledger(lam, mu, x):
    """global exponents (total bound on the far-region contribution, must be < 1)."""
    out = {}
    out["trivial (|atom|<=1)"] = lam + mu
    d, o = row_exponents(lam, mu, x)
    out["repo Weil row bound (S2 ledger)"] = max(d, o)
    out["KMS 2017 Type II"] = mu + max(lam / 2, Fr(13, 16) * lam + Fr(11, 64) * mu)
    # Blomer--Pascadi 2026: trivial bound for the bilinear Kloosterman sum times c^{-1/32}
    # in the critical range (N ~ sqrt c); here the trivial row size is AS = n^lam and c = h = n^mu.
    out["Blomer--Pascadi 2026 (c^{-1/32})"] = lam + mu - mu / 32
    # short Hecke moment at level 1: the moving residue a_0 = n costs M(n,1)^{1/2} = n^{23/128}
    # in the norm where the pointwise Kim--Sarnak bound costs n^{7/64}: extra n^{9/128}.
    out["KMS x n^{9/128} (moment at level 1)"] = out["KMS 2017 Type II"] + Fr(9, 128)
    out["BKS conjecture (sqrt cancellation)"] = lam / 2
    return out


def report():
    print("=" * 104)
    print("[1] exact S2 boundary of the Wave 3 ledger")
    print("=" * 104)
    print("    diag = lam + mu - x/2 + 17/8192,  off = x/2 + (lam+mu)/2 + 3mu/4 + 35/8192  (rho = lam+mu-x)")
    print("    diag = off  <=>  x = lam/2 - mu/4 - 9/4096;  value 3lam/4 + 9mu/8 + 26/8192 < 1")
    print("    <=>  2 lam + 3 mu < 1361/512 = 2.658203125     (x in [16/256-1/4096, 63/256-1/4096] not binding)")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        v, x = s2_best(lam, mu)
        print(f"      lam={float(lam):.4f} mu={float(mu):.4f}: best exponent {float(v):.6f} at x={float(x):.5f}"
              f"   hard core: {in_hard_core(lam, mu)}")

    print()
    print("=" * 104)
    print("[2] Is the Zhu--Chan medium chart realisable on the hard core?  (short Hecke moment lives there)")
    print("=" * 104)
    print("    Template (Thm 1.2(ii) / eq. hecke-tests): x = UV, U = x^n Type-I, modulus d = Q1 Q2 Q3 = x^{q+s+r},")
    print("    moving residue a_0 ~ x;  tests  q<n, n<1/2, n+q<1, 2n+s+2r<1, h1+n+q+5s+2r<2, h2+n+q+4s+2r<2,")
    print("    Weil n+5q/2+3(s+r) < 1021/512, T<7/10, 2n+T<17/10.   B13: U = g (n = lam) or r (n = 1-lam);")
    print("    modulus h = b q with b = n^{mu-t}, q = n^t, t <= 1/16 (q <= U_repo = n^{1/16}), third group 1.")
    best = None
    cells = 0
    for i in range(1, 97):
        lam = LAM_LO + (LAM_HI - LAM_LO) * Fr(i, 97)
        for j in range(1, 65):
            mu = MU_LO + (MU_HI - MU_LO) * Fr(j, 65)
            if not in_hard_core(lam, mu):
                continue
            for k in range(0, 33):
                t = T_QCAP * Fr(k, 32)
                cells += 1
                sl, name, tname = best_slack(lam, mu, t)
                if best is None or sl > best[0]:
                    best = (sl, lam, mu, t, name, tname)
    print(f"    scanned {cells} (lam, mu, t) cells x 12 assignments: maximum slack = {float(best[0]):+.6f}"
          f"  at lam={float(best[1]):.5f}, mu={float(best[2]):.5f}, t={best[3]}")
    print(f"      closest assignment: {best[4]};  binding test: {best[5]}")
    print("    analytic near miss (U = r, Q1 = b, Q2 = q, Q3 = 1):  the three binding inequalities are")
    print("      hard core  2lam + 3mu >= 1361/512,   diagonal  lam > (1+t)/2,   pretest q < n:  lam + mu < 1 + t,")
    print("      compatible iff  337/512 - 2t < mu < (1+t)/2,  i.e.  t > 81/1280 = 0.06328125.")
    print(f"      the repo cap is t <= 1/16 = 80/1280:  SHORT BY EXACTLY 1/1280 = {float(Fr(1,1280)):.8f}.")
    print("    (with U = g the three binding tests give mu > (1.6582+t)/3 and mu < (1+t)/2, i.e. t > 0.0793;")
    print("     every other ordering of (b, q, 1) fails the diagonal by more than 0.05.)")
    print("    => the short Hecke moment cannot open any part of the B13 hard core as the repo stands.")
    print("    Raising the right-step prime cap from n^{1/16} to n^{81/1280+eps} would only expose the sliver")
    t0 = Fr(81, 1280) + Fr(1, 1000)
    lo, hi = Fr(1361, 512) - 2 - 2 * t0, (1 + t0) / 2
    print(f"      mu in ({float(lo):.5f}, {float(hi):.5f}), lam in ({float((Fr(1361,512) - 3*hi) / 2):.5f},"
          f" {float(1 + t0 - hi):.5f}): width {float(1 + t0 - hi - (Fr(1361,512) - 3*hi) / 2):.5f} in lam -- negligible.")

    print()
    print("=" * 104)
    print("[3] the level problem: B13's modulus h = b q is squarefree, so no large square level exists")
    print("=" * 104)
    print("    Moment multiplier M(A,S) = A^theta (1 + sqrt A / z)^{1/2}, A = |a_0| = n, z = n^zeta; in the norm")
    print("    it is M^{1/2} = n^{theta/2 + max(0, 1/2-zeta)/4}, against the pointwise Kim--Sarnak factor n^theta.")
    print("    It beats the pointwise bound iff  theta/2 + max(0, 1/2-zeta)/4 < theta,  i.e. zeta > 1/2 - 2 theta")
    print(f"    = 9/32 = {float(Fr(9,32)):.5f} (Kim--Sarnak)  [Ramanujan: zeta > 1/2].")
    print("    The spectral block (portable-signed) carries the level through (Z + T_0)(P + Z + T_0); with")
    print("    variables filling the Kloosterman modulus (P ~ Y ~ c) it beats the trivial bound only if")
    print("        vartheta + zeta < 3 * (exponent of c)        (ratio spectral/trivial = n^{(vartheta+zeta-3c)/2}).")
    print(f"    {'level z (Kloosterman modulus c)':40s} {'zeta':>7s} {'c':>7s} {'M^1/2':>8s} {'vs pt':>7s} {'spec<triv':>10s}")
    for lam, mu, t in ((Fr(3, 5), Fr(1, 2), Fr(1, 16)), (Fr(1, 2), Fr(37, 64), Fr(1, 16))):
        print(f"    -- lam={float(lam):.3f}, mu={float(mu):.4f}, t={float(t):.4f}   (b = n^{mu-t} = n^{float(mu-t):.4f})")
        for name, zeta, cexp in level_table(lam, mu, t):
            m12 = moment_norm_exponent(zeta)
            beats_pt = m12 < pointwise_norm_exponent()
            spec = (Fr(7, 32) + zeta) < 3 * cexp and cexp > 0
            print(f"    {name:40s} {float(zeta):7.4f} {float(cexp):7.4f} {float(m12):8.5f}"
                  f" {'gain' if beats_pt else 'loss':>7s} {'yes' if spec else 'NO':>10s}")
    print(f"    pointwise Kim--Sarnak norm factor: {float(pointwise_norm_exponent()):.5f}  (Ramanujan: 0)")
    print("    reading: the two requirements are incompatible for every level B13 can offer.  At level 1 the")
    print("    moment costs n^{23/128} where the pointwise bound costs n^{7/64} (loss n^{9/128}); at z = q, q^2")
    print("    (Kloosterman modulus c = b, spectral bound non-trivial) the loss is n^{0.055} resp. n^{0.039};")
    print("    at z = b, b^2, h (moment better than pointwise) the Kloosterman modulus is q <= n^{1/16} or 1,")
    print("    where the spectral block is worse than the trivial bound by n^{(vartheta+zeta-3c)/2} >= n^{0.116}.")
    print("    The Fricke involution W_z T_A W_z^{-1} = T_A needs (A, z) = 1: satisfied for A = n, z | h with")
    print("    gcd(h, n) <= n^{1/128} (the repo gate), so the Fricke step itself is not the obstruction -- the")
    print("    squarefree two-factor modulus is.")

    print()
    print("=" * 104)
    print("[4] row-level exponent ledger on the hard core (global exponent, must be < 1)")
    print("=" * 104)
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        x = lam / 2 - mu / 4 - Fr(9, 4096)
        xc = min(max(x, X_MIN), X_MAX)
        print(f"    lam = {float(lam):.4f}, mu = {float(mu):.4f}, x = {float(xc):.5f}   (hard core: {in_hard_core(lam, mu)})")
        for k, v in ledger(lam, mu, xc).items():
            print(f"        {k:40s} {float(v):8.5f}   {'OK' if v < 1 else 'no'}")
    print("    (KMS = pointwise-Hecke-based bilinear Kloosterman bound; the moment at level 1 multiplies it by")
    print("     n^{9/128}; Blomer--Pascadi = trivial x c^{-1/32}; Wave 3 quoted n^{-0.035} / n^{-0.018} in its own")
    print("     row normalisation -- same order, same conclusion: all short of the n^{-0.016}..n^{-0.085} needed.)")
    print("    saving over the trivial bound at lam=0.6, mu=0.5:")
    L = ledger(Fr(3, 5), Fr(1, 2), Fr(3, 5) / 2 - Fr(1, 2) / 4 - Fr(9, 4096))
    for k, v in L.items():
        print(f"        {k:40s} n^{float(v - L['trivial (|atom|<=1)']):+.5f}")

    print()
    print("=" * 104)
    print("[5] lead: the completed left step is a Kloosterman fraction (Pascadi, arXiv:2611.34917)")
    print("=" * 104)
    print("    For G >= h the left step g is complete mod h:  sum_{g<=G} w_g e(a g^{-1}/h) = (G/h) c_h(a) w_hat(0)")
    print("    + an incomplete Kloosterman fraction of length G mod h < h with index a = k n (k = Fourier")
    print("    frequency of the indicator kernel, |c_k| <= min(X/h, 1/(2|k|))).  Bilinear/trilinear bounds for")
    print("    Kloosterman fractions (DFI; Bettin--Chandee; Pascadi 2026-11, saving N^{1/12} A^{1/3} when M = N)")
    print("    are the natural tool for this piece; they do NOT need a square level and therefore survive the")
    print("    squarefree modulus h = b q.  Matching their parameters to the B13 row is left for the next wave.")
    print("\nVERDICT (experiment A): the short Hecke moment + Fricke involution does not transfer to the B13 hard")
    print("core: (i) the medium chart is infeasible there by exactly 1/1280 in the q-exponent, (ii) at the only")
    print("levels B13 offers the moment is worse than the pointwise Kim--Sarnak bound (level 1) or worse than")
    print("trivial (levels b^2, h^2).  No new feasible region; the hard core stays a conditional gap (BKS or")
    print("GRH + Drappeau).  Positive by-product: the exact near-miss threshold t > 81/1280 and the")
    print("Kloosterman-fraction reformulation of the completed left step.")


if __name__ == "__main__":
    report()
