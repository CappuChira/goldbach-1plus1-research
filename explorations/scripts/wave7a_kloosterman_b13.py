#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave7a_kloosterman_b13.py -- Wave 7A / experiment A.

Can the 2026 Kloosterman-fraction literature (arXiv:2611.34917 Pascadi,
2601.00292 Dong-Robles-Zeindler, 2604.25177 Wright I, 2608.27732 Wright II)
cut the B13 far-product hard core of Wave 3 / Wave 6B?

    hard core:  lambda = log g/log n in (27/64, 511/768],  mu = log h/log n in (127/256, 37/64],
                g h > 2 n^{1+3/8192},  2 lambda + 3 mu >= 1361/512   (outside the S2 region),
                h = b q squarefree, gcd(h, n) <= n^{1/128}, gcd(g, n) <= n^{1/2048}.

Pure standard library, exact rational arithmetic (fractions.Fraction).

Dictionary (Wave 6B section 2.6, re-derived here):
    far-region atom(g, h) = 1_{r <= X} - X/h',   r = z * (g')^{-1} mod h',  z = n/d,  X = n/g,
    d = gcd(g, h) | n,  g' = g/d,  h' = h/d.
    Fourier expansion of the indicator kernel on Z/h'Z:
        1_{r <= X} - X/h' = sum_{k != 0} c_k e(k r / h'),   |c_k| <= min(X/h', 1/(2|k|)),
    so the phase is the Kloosterman fraction  e( (k n) * g'^{-1} / h' ):
        numerator   m = g'  (range M = n^lambda),
        denominator n = h'  (range N = n^mu, squarefree),
        INDEX       a = k * z = k * n / d,  i.e. multiplier vartheta = n, index variable a = k.

Parts
  [0] kernel Fourier coefficients: numerical check of the block-norm model
  [1] the 2026 bounds as exact exponent functions + self-checks against the papers' headline savings
  [2] the index budget: trivial size of each frequency block and the index-to-length ratio
  [3] frequency-block ledger at representative hard-core points
  [4] full hard-core scan: does any 2026 bound open a new feasible region?  hybrids with the repo row bound
  [5] what would be needed (index-robust Kloosterman fraction bound), and the conjectural baseline
  [6] reusable value: level of distribution for convolutions with a fixed residue, vs the Track A parity budget
  [7] SVG preview (phase diagram + block curves)
"""
import sys
from fractions import Fraction as Fr
from math import sin, pi

# ---------------------------------------------------------------------------
# B13 geometry (B13InnerLowFarShortLeftSaving.lean; WAVE3 / WAVE6B reports)
# ---------------------------------------------------------------------------
LAM_LO, LAM_HI = Fr(27, 64), Fr(511, 768)
MU_LO, MU_HI = Fr(127, 256), Fr(37, 64)
PROD_LO = 1 + Fr(3, 8192)
S2_BOUND = Fr(1361, 512)                    # S2 feasible region: 2 lam + 3 mu < 1361/512
T_QCAP = Fr(1, 16)                          # right step h = b q, q prime <= n^{1/16}
EPS_A, EPS_G = Fr(17, 4096), Fr(1, 8192)
X_MIN, X_MAX = Fr(16, 256) - Fr(1, 4096), Fr(63, 256) - Fr(1, 4096)
KEEP_LOW = (Fr(515, 1024), Fr(535, 1024))
LAM_KEEP = Fr(21, 32)
THETA_KS = Fr(7, 64)                        # Kim-Sarnak


def in_far_region(lam, mu):
    if not (LAM_LO < lam <= LAM_HI and MU_LO < mu <= MU_HI):
        return False
    if lam + mu <= PROD_LO:
        return False
    if lam <= LAM_KEEP and KEEP_LOW[0] < mu <= KEEP_LOW[1]:
        return False
    return True


def in_hard_core(lam, mu):
    return in_far_region(lam, mu) and 2 * lam + 3 * mu >= S2_BOUND


def s2_best(lam, mu):
    """Wave 3 / 6B row ledger (S2), optimised over the block exponent x: 3lam/4 + 9mu/8 + 26/8192."""
    return Fr(3, 4) * lam + Fr(9, 8) * mu + Fr(26, 8192)


def s2_row_exponents(lam, mu):
    x = lam / 2 - mu / 4 - Fr(9, 4096)
    xc = min(max(x, X_MIN), X_MAX)
    rho = lam + mu - xc
    diag = rho + (xc + EPS_A) / 2
    off = (xc + EPS_A) + rho / 2 + 3 * mu / 4 + EPS_G
    return diag, off, xc


# ---------------------------------------------------------------------------
# [0] kernel Fourier coefficients (numerical check)
# ---------------------------------------------------------------------------
def sin_pi(q):
    return Fr(sin(pi * float(q))).limit_denominator(10 ** 12)


def kernel_coeffs(hp, X):
    """c_k = (1/h') sum_{r <= X} e(-k r / h')  for k = 1 .. h'-1; |c_k| = |sin(pi k X/h')| / (h' |sin(pi k/h')|)."""
    out = []
    for k in range(1, hp):
        den = sin_pi(Fr(k, hp))
        out.append(abs(sin_pi(Fr(k * X, hp))) / den / hp if den != 0 else Fr(0))
    return out


# ---------------------------------------------------------------------------
# [1] the 2026 bounds as exponent functions
#     every function returns t = log_n (bound / (||alpha|| ||beta|| ||nu||))
#     arguments are exponents: v = log_n|vartheta|, a = log_n A, m = log_n M, n_ = log_n N
# ---------------------------------------------------------------------------
def t_dfi(v, a, m, n_):
    """Duke-Friedlander-Iwaniec 1997 Thm 2 (single index a, no multiplier):  (a + MN)^{3/8} (M+N)^{11/48}."""
    return Fr(3, 8) * max(v, m + n_) + Fr(11, 48) * max(m, n_)


def t_bc(v, a, m, n_):
    """Bettin-Chandee 2018 Thm 1 (as quoted in Wright II Thm 1.2):
       (1 + |th|A/(MN))^{1/2} ( (AMN)^{7/20}(M+N)^{1/4} + (AMN)^{3/8}(A(M+N))^{1/8} )."""
    idx = max(Fr(0), (v + a - m - n_) / 2)
    t1 = Fr(7, 20) * (a + m + n_) + Fr(1, 4) * max(m, n_)
    t2 = Fr(3, 8) * (a + m + n_) + Fr(1, 8) * (a + max(m, n_))
    return idx + max(t1, t2)


def t_drz_thm11(a, m, n_):
    """Dong-Robles-Zeindler arXiv:2601.00292 Thm 1.1 (vartheta = 1, A <= X^{1/10}, X = max(M,N)):
       X^{15/16+eps} A^{3/8}.  None outside the index range."""
    X = max(m, n_)
    if a > X / 10:
        return None
    return Fr(15, 16) * X + Fr(3, 8) * a


def t_drz_thm32(a, m, n_):
    """DRZ Thm 3.2 with free amplifier length L (eq. (3.9): M >= N >= 2, 1/2 <= A < min(N,L)^2, M >= 2^26 L^4).
       |B|^2 <= ||a||^2 C_w(beta),  C_w <= 192 M (log L)^2 / L^2 * D_w,  so
       |B|^2 << ||a||^2||b||^2||nu||^2 (log L)^2 ( M^2/L + A^{1/2}MN/L + ALN^{7/4} + AL^2 N^{3/2}
                                                   + A L^{25/16} M^{7/64} N^{3/2} ).
       Minimise over L = n^ell by bisection on (largest decreasing) = (largest increasing)."""
    if m < n_:
        return None
    if a >= 2 * min(n_, m / 4):            # A < min(N, L)^2 with L <= M^{1/4}
        return None
    lo, hi = a / 2, m / 4

    def dec(ell):
        return max(2 * m - ell, a / 2 + m + n_ - ell)

    def inc(ell):
        return max(a + ell + Fr(7, 4) * n_, a + 2 * ell + Fr(3, 2) * n_,
                   a + Fr(25, 16) * ell + Fr(7, 64) * m + Fr(3, 2) * n_)

    for _ in range(40):
        mid = (lo + hi) / 2
        if dec(mid) > inc(mid):
            lo = mid
        else:
            hi = mid
    ell = (lo + hi) / 2
    return max(dec(ell), inc(ell)) / 2


def t_wright1(v, a, m, n_, r):
    """Wright arXiv:2604.25177 Thm 2.1 (partially fixed modulus: denominator = n R):
       (AMN)^{1/2} R^{1/4} (1 + |th|A/(MN))^{1/4} ( 1/N^{1/8} + R^{1/8}N^{1/8}/M^{1/4}
         + M^{1/10}/(R^{3/20}A^{1/20}N^{3/20}) + N^{3/20}/(A^{3/20}M^{1/5}) + N^{3/8}/M^{1/2} ),
       valid for M << N^2.  r = log_n R, n_ = log_n N (free part of the denominator)."""
    if m >= 2 * n_:
        return None
    idx = max(Fr(0), (v + a - m - n_) / 4)
    terms = [-n_ / 8,
             r / 8 + n_ / 8 - m / 4,
             m / 10 - 3 * r / 20 - a / 20 - 3 * n_ / 20,
             3 * n_ / 20 - 3 * a / 20 - m / 5,
             3 * n_ / 8 - m / 2]
    return (a + m + n_) / 2 + r / 4 + idx + max(terms)


def t_wright2(v, a, m, n_, eta=Fr(0)):
    """Wright arXiv:2608.27732 Thm 2.1 (subdyadic intervals, density X^{-eta}):
       (1 + |th|A/(NM))^{1/2} ( A^{1/2}(M^{1/2}N^{3/8} + M^{3/8}N^{1/2})
         + A^{7/20}(M^{3/5}N^{7/20} + M^{7/20}N^{3/5}) X^{-2eta/5} ),  X = MN."""
    idx = max(Fr(0), (v + a - m - n_) / 2)
    t1 = a / 2 + max(m / 2 + 3 * n_ / 8, 3 * m / 8 + n_ / 2)
    t2 = Fr(7, 20) * a + max(3 * m / 5 + 7 * n_ / 20, 7 * m / 20 + 3 * n_ / 5) - Fr(2, 5) * eta * (m + n_)
    return idx + max(t1, t2)


def t_pascadi_weil(v, a, m, n_):
    """Pascadi arXiv:2611.34917 Thm 3.10 (Weil bound only):
       (MNA)^{1/2} ( |th|A/(MN) + (M+N)^{3/5}(N+A^2)^{3/5}/(M^{2/5}N^{9/10}A^{3/5})
                     + N^{3/8}/(M^{1/2}A^{1/4}) + N^{3/4}/M )^{1/2}."""
    terms = [v + a - m - n_,
             Fr(3, 5) * max(m, n_) + Fr(3, 5) * max(n_, 2 * a) - Fr(2, 5) * m - Fr(9, 10) * n_ - Fr(3, 5) * a,
             Fr(3, 8) * n_ - m / 2 - a / 4,
             Fr(3, 4) * n_ - m]
    return (a + m + n_) / 2 + max(terms) / 2


def _pascadi_pairs(v, a, m, n_, theta, theta_free):
    pairs = [(a + Fr(3, 2) * n_, Fr(2)),
             (v / 8 + Fr(9, 8) * a + Fr(3, 8) * m + Fr(9, 8) * n_, Fr(1))]
    if not theta_free:
        pairs.append((a + 3 * theta * m + (Fr(3, 2) - 2 * theta) * n_, 2 - 7 * theta))
        pairs.append((v / 8 + Fr(9, 8) * a + (Fr(3, 8) + 3 * theta) * m + (Fr(9, 8) - 2 * theta) * n_,
                      1 - 7 * theta))
    return pairs


def t_pascadi_spectral(v, a, m, n_, theta=THETA_KS, theta_free=False):
    """Pascadi Thm 4.7 (spectral; stated for M >= N, swap otherwise):
       |S|^2 << ||a||^2||b||^2||nu||^2 ( |th|A^2 + sum_{(K,b)} ( K + (K M^{2b})^{1/(b+1)}
              + (K (M^3 A^2)^b)^{1/(2b+1)} + (K^3 (M^2 N^2 A)^b)^{1/(2b+3)} ) )
       with the four pairs (AN^{3/2},2), (|th|^{1/8}A^{9/8}M^{3/8}N^{9/8},1),
       (A M^{3th} N^{3/2-2th}, 2-7th), (|th|^{1/8}A^{9/8}M^{3/8+3th}N^{9/8-2th}, 1-7th).
       theta_free=True drops the two theta-dependent pairs (the variant (4.12))."""
    if m < n_:
        m, n_ = n_, m
    out = [v + 2 * a]
    for K, b in _pascadi_pairs(v, a, m, n_, theta, theta_free):
        out.append(K)
        out.append((K + 2 * b * m) / (b + 1))
        out.append((K + b * (3 * m + 2 * a)) / (2 * b + 1))
        out.append((3 * K + b * (2 * m + 2 * n_ + a)) / (2 * b + 3))
    return max(out) / 2


def t_conjecture(v, a, m, n_):
    """DFI conjecture [DFI97b, (2.20)]: largest singular value <= (M+N)^{1/2+o(1)} |a|^{o(1)}."""
    return max(m, n_) / 2


# ---------------------------------------------------------------------------
# B13-specific wrappers (multiplier vartheta = n; index variable a = k, A = n^kappa)
# ---------------------------------------------------------------------------
def b13_dfi(lam, mu, kappa):
    """DFI Thm 2 has a single index a = k n (no multiplier): exponent 1 + kappa."""
    return t_dfi(1 + kappa, 0, lam, mu)


def b13_bc(lam, mu, kappa):
    return t_bc(1, kappa, lam, mu)


def b13_drz11(lam, mu, kappa):
    return t_drz_thm11(1 + kappa, lam, mu)          # index variable is a = k n, so A = n^{1+kappa}


def b13_drz32(lam, mu, kappa):
    return t_drz_thm32(1 + kappa, lam, mu)


def b13_wright1(lam, mu, kappa):
    """modulus h = b q: fixed factor R = q (exponent t <= 1/16), free part N = b (exponent mu - t).
       Summing the per-q bound over q ~ n^t costs an extra n^t, so the exponent relative to the
       norms is  t_wright1(v,a,lam,mu-t,t) + t  (the R^{1/4} factor is inside t_wright1)."""
    best = None
    for i in range(0, 5):
        t = T_QCAP * Fr(i, 4)
        val = t_wright1(1, kappa, lam, mu - t, t)
        if val is None:
            continue
        val = val + t
        if best is None or val < best:
            best = val
    return best


def b13_wright2(lam, mu, kappa):
    """subdyadic decomposition of the g-range into n^eta pieces: cost n^{eta/2} on top of Thm 2.1."""
    best = None
    for i in (0, 1, 2, 4):
        eta = Fr(i, 32)
        val = t_wright2(1, kappa, lam, mu, eta) + eta / 2
        if best is None or val < best:
            best = val
    return best


def b13_pascadi_weil(lam, mu, kappa):
    return t_pascadi_weil(1, kappa, lam, mu)


def b13_pascadi_spectral(lam, mu, kappa):
    return t_pascadi_spectral(1, kappa, lam, mu)


def b13_pascadi_spectral_tf(lam, mu, kappa):
    return t_pascadi_spectral(1, kappa, lam, mu, theta_free=True)


def b13_conjecture(lam, mu, kappa):
    return t_conjecture(1, kappa, lam, mu)


THEOREMS = [
    ("DFI 1997", b13_dfi, "base"),
    ("BC 2018", b13_bc, "2026"),
    ("DRZ Thm1.1", b13_drz11, "2026"),
    ("DRZ Thm3.2", b13_drz32, "2026"),
    ("Wright I", b13_wright1, "2026"),
    ("Wright II", b13_wright2, "2026"),
    ("Pascadi Weil", b13_pascadi_weil, "2026"),
    ("Pascadi spec", b13_pascadi_spectral, "2026"),
    ("Pascadi thfree", b13_pascadi_spectral_tf, "2026"),
    ("conj DFI", b13_conjecture, "conj"),
]
NAMES = [nm for nm, _, _ in THEOREMS]
nm_tag = {nm: tag for nm, _, tag in THEOREMS}
PROVEN = [(nm, f) for nm, f, tag in THEOREMS if tag != "conj"]
Y2026 = [(nm, f) for nm, f, tag in THEOREMS if tag == "2026"]


# ---------------------------------------------------------------------------
# [2] B13 frequency-block ledger
# ---------------------------------------------------------------------------
def nu_exp(lam, mu, kappa):
    """log_n of the l^2 norm of the kernel coefficients c_k on the block k ~ n^kappa:
       |c_k| <= min(X/h', 1/(2k)),  X/h' = n^{1-lam-mu},  so ||nu|| = n^{kappa/2} min(n^{1-lam-mu}, n^{-kappa})."""
    return min(kappa / 2 + 1 - lam - mu, -kappa / 2)


def block_trivial(lam, mu, kappa):
    """trivial size of the block: ||a|| ||b|| ||nu|| (M N A)^{1/2} = n^{min(1+kappa, lam+mu)}."""
    return (lam + mu) / 2 + nu_exp(lam, mu, kappa) + (lam + mu + kappa) / 2


def block_bound(lam, mu, kappa, t):
    if t is None:
        return None
    return (lam + mu) / 2 + nu_exp(lam, mu, kappa) + t


def row_block(lam, mu, kappa):
    """repo Weil row bound applied to the kernel truncated to |k| ~ n^kappa:
       kappa <= kappa_0:  max(diag,off) - (kappa_0 - kappa);   kappa > kappa_0:  max(diag,off)."""
    k0 = lam + mu - 1
    row = s2_best(lam, mu)
    return row if kappa > k0 else row - (k0 - kappa)


def best_block(lam, mu, kappa, pool):
    """min over the trivial bound, the repo row bound and the theorems in `pool`."""
    cands = [block_trivial(lam, mu, kappa), row_block(lam, mu, kappa)]
    who = ["trivial", "row(W)"]
    for nm, f in pool:
        b = block_bound(lam, mu, kappa, f(lam, mu, kappa))
        if b is not None:
            cands.append(b)
            who.append(nm)
    i = min(range(len(cands)), key=lambda j: cands[j])
    return cands[i], who[i]


def needed_saving(lam, mu, kappa):
    return block_trivial(lam, mu, kappa) - 1


def kappa_grid(mu, steps=48):
    return [mu * Fr(i, steps) for i in range(steps + 1)]


def fmt(x, w=10, p=4):
    return " " * (w - 1) + "-" if x is None else f"{float(x):{w}.{p}f}"


def report():
    print("=" * 112)
    print("Wave 7A / A : 2026 Kloosterman fractions vs the B13 far-product hard core")
    print("=" * 112)

    # ---------------- [0] kernel check ----------------
    print()
    print("[0] indicator kernel 1_{r<=X} - X/h' : |c_k| <= min(X/h', 1/(2k))  (exact geometric sums)")
    for hp, X in ((4096, 37), (8192, 53)):
        cs = kernel_coeffs(hp, X)
        worst = max(cs)
        half = hp // 2
        viol = sum(1 for k, c in enumerate(cs[:half], start=1)
                   if c > min(Fr(X, hp), Fr(1, 2 * k)) + Fr(1, 10 ** 9))
        sym = max(abs(cs[k - 1] - cs[hp - k - 1]) for k in range(1, half + 1))
        lo = sum(1 for k, c in enumerate(cs, start=1) if k <= hp // X and c >= Fr(X, hp) / 4)
        print(f"    h'={hp:5d} X={X:3d}: max|c_k|={float(worst):.5f} (X/h'={float(Fr(X,hp)):.5f}), "
              f"violations for 1<=k<=h'/2: {viol};  max||c_k|-|c_h'-k|| = {float(sym):.2e};  "
              f"#k<=h'/X with |c_k| >= X/(4h'): {lo}/{hp // X}")
    print("    => for k <= h'/X the coefficients are of size X/h' = n^{1-lam-mu} ('low' frequencies),")
    print("       for k > h'/X they decay like 1/(2k); the crossover is k ~ h'g/n = n^{lam+mu-1}.")
    print("       (c_{h'-k} = conj(c_k): only reduced frequencies 1 <= k <= h'/2 occur; the dyadic blocks")
    print("        k ~ n^kappa below are blocks of reduced frequencies.)")

    # ---------------- [1] self-checks ----------------
    print()
    print("[1] self-checks of the exponent functions against the papers' headline savings")
    print("    balanced M = N = X, single small index a = 1, trivial bound X^1:")
    X = Fr(1)
    rows = [
        ("DFI 1997 Thm 2", t_dfi(0, 0, X, X), Fr(1, 48)),
        ("Bettin-Chandee 2018 Thm 1", t_bc(0, 0, X, X), Fr(1, 20)),
        ("DRZ 2026 Thm 1.1", t_drz_thm11(0, X, X), Fr(1, 16)),
        ("Pascadi Thm 3.10 (Weil)", t_pascadi_weil(0, 0, X, X), Fr(1, 20)),
        ("Pascadi Thm 4.7 (spectral)", t_pascadi_spectral(0, 0, X, X), Fr(1, 12)),
        ("Pascadi Thm 4.7 (theta-free)", t_pascadi_spectral(0, 0, X, X, theta_free=True), Fr(1, 12)),
    ]
    for name, t, expect in rows:
        got = 1 - t
        print(f"      {name:30s} saving X^{float(got):+.6f}   expected X^{float(expect):+.6f}   "
              f"{'OK' if got == expect else 'MISMATCH'}")
    for A in (Fr(1, 40), Fr(1, 14)):
        t = t_pascadi_spectral(0, A, X, X)
        triv = X + A / 2
        print(f"      Pascadi Thm 4.7, A = N^{float(A):.4f}: saving N^{float(triv - t - Fr(1, 3) * A):+.6f}"
              f" A^{float(Fr(1, 3)):.4f}   (Thm 1.2 claims N^{{1/12}}A^{{1/3}}; "
              f"discrepancy {float((triv - t) - Fr(1, 12) - Fr(1, 3) * A):+.6f})")
        print(f"      BC,            A = N^{float(A):.4f}: saving N^{float(X + A / 2 - t_bc(0, A, X, X) - Fr(3, 20) * A):+.6f}"
              f" A^{float(Fr(3, 20)):.4f}   (BC claims N^{{1/20}}A^{{3/20}})")
        print(f"      DRZ Thm 1.1,   A = N^{float(A):.4f}: saving N^{float(X + A / 2 - t_drz_thm11(A, X, X) - Fr(1, 8) * A):+.6f}"
              f" A^{float(Fr(1, 8)):.4f}   (DRZ claims N^{{1/16}}A^{{1/8}})")
    for A in (Fr(1, 40), Fr(1, 10)):
        t32 = t_drz_thm32(A, X, X)
        ref = Fr(15, 16) + Fr(3, 8) * A
        print(f"      DRZ Thm 3.2 (free L), A = N^{float(A):.4f}: t = {float(t32):.6f}   "
              f"(Thm 1.1 gives 15/16 + 3A/8 = {float(ref):.6f})   "
              f"{'OK' if abs(float(t32 - ref)) < 1e-9 else 'MISMATCH'}")
    # cross-check against the reusable tool research_hub/tools/kloosterman_fraction_budget.py
    import os
    tool_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools")
    if not os.path.isdir(tool_dir):
        tool_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools")
    try:
        sys.path.insert(0, os.path.abspath(tool_dir))
        import kloosterman_fraction_budget as KFB
        agree = disagree = 0
        pts = [(Fr(i, 20), Fr(j, 20), Fr(k, 20), Fr(l, 20))
               for i in range(0, 21, 3) for j in range(0, 21, 5) for k in range(1, 21, 4) for l in range(1, 21, 7)]
        for v, a, m, n_ in pts:
            pairs = [(t_dfi(v + a, 0, m, n_), KFB.t_dfi(v + a, 0, m, n_)),
                     (t_bc(v, a, m, n_), KFB.t_bc(v, a, m, n_)),
                     (t_drz_thm11(a, m, n_), KFB.t_drz_thm11(a, m, n_)),
                     (t_drz_thm32(a, m, n_), KFB.t_drz_thm32(a, m, n_)),
                     (t_wright1(v, a, m, n_, Fr(0)), KFB.t_wright1(v, a, m, n_, Fr(0))),
                     (t_wright2(v, a, m, n_, Fr(0)), KFB.t_wright2(v, a, m, n_, Fr(0))),
                     (t_pascadi_weil(v, a, m, n_), KFB.t_pascadi_weil(v, a, m, n_)),
                     (t_pascadi_spectral(v, a, m, n_), KFB.t_pascadi_spectral(v, a, m, n_)),
                     (t_pascadi_spectral(v, a, m, n_, theta_free=True),
                      KFB.t_pascadi_spectral(v, a, m, n_, theta_free=True)),
                     (t_conjecture(v, a, m, n_), KFB.t_conjecture(v, a, m, n_))]
            for u, w in pairs:
                if (u is None) != (w is None):
                    disagree += 1
                elif u is None or u == w or abs(float(u - w)) < 1e-12:
                    agree += 1
                else:
                    disagree += 1
        print(f"      cross-check vs tools/kloosterman_fraction_budget.py on {len(pts)} parameter points "
              f"x 10 bounds: {agree} agree, {disagree} disagree")
    except ImportError as exc:
        print(f"      cross-check vs tools/kloosterman_fraction_budget.py skipped ({exc})")
    print("      index range (Cor 4.9): saving = max(N^{-1/12}, |th|^{1/32}N^{-1/8}, |th|^{1/2}/N)")
    for v in (Fr(4, 3), Fr(3, 2), Fr(2) - Fr(1, 100), Fr(2)):
        t = t_pascadi_spectral(v, 0, X, X, theta_free=True)
        print(f"        |th| = N^{float(v):.4f}: saving N^{float(1 - t):+.6f}")
    print("      (Thm 1.1: uniform saving N^{1/12} for |a| << N^{4/3}; the saving vanishes as |a| -> N^2 = MN.)")
    print("      DFI Thm 2 at large index (a = N^gamma, M = N = X): saving X^{1 - 3gamma/8 - 11/48}, "
          "positive up to gamma = 37/18")
    for g in (Fr(3, 2), Fr(2), Fr(37, 18)):
        print(f"        gamma = {float(g):.4f}: saving X^{float(1 - Fr(3, 8) * g - Fr(11, 48)):+.6f}")

    # ---------------- [2] index budget ----------------
    print()
    print("[2] the index budget: B13's phase has index vartheta*a = k*n, lengths M = n^lam, N = n^mu")
    print("    crossover frequency kappa_0 = lam + mu - 1 (k ~ h'g/n);  index-to-length ratio |th|A/(MN) = n^{1+kappa-lam-mu}")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64)),
                    (Fr(511, 768), Fr(37, 64))):
        k0 = lam + mu - 1
        print(f"    lam={float(lam):.4f} mu={float(mu):.4f}  hard core: {in_hard_core(lam, mu)}   "
              f"kappa_0 = {float(k0):.4f}   trivial block size n^{{min(1+kappa, lam+mu)}}")
        for kappa in (Fr(0), k0 / 3, k0, k0 + Fr(1, 20), mu):
            idx = 1 + kappa - lam - mu
            print(f"        kappa={float(kappa):.4f}: trivial n^{float(block_trivial(lam, mu, kappa)):.4f}, "
                  f"needed saving n^{float(needed_saving(lam, mu, kappa)):.4f}, "
                  f"|th|A/(MN) = n^{float(idx):+.4f}  "
                  f"{'index <= MN' if idx <= 0 else 'INDEX EXCEEDS MN'}")

    # ---------------- [3] block ledger ----------------
    print()
    print("[3] frequency-block ledger (block bound exponent, must be < 1); trivial = n^{min(1+kappa, lam+mu)}")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        print(f"    --- lam = {float(lam):.4f}, mu = {float(mu):.4f}   (S2 row bound "
              f"{float(s2_best(lam, mu)):.5f}; hard core: {in_hard_core(lam, mu)})")
        k0 = lam + mu - 1
        ks = [Fr(0), k0 / 4, k0 / 2, 2 * k0 / 3, k0, k0 + Fr(1, 20), Fr(2, 5), mu]
        print("        kappa  trivial  needed |    row(W) | " + " ".join(f"{nm[:10]:>10s}" for nm in NAMES))
        for kappa in ks:
            vals = [fmt(block_bound(lam, mu, kappa, f(lam, mu, kappa))) for _, f, _ in THEOREMS]
            print(f"        {float(kappa):.4f} {float(block_trivial(lam, mu, kappa)):8.4f} "
                  f"{float(needed_saving(lam, mu, kappa)):7.4f} | {float(row_block(lam, mu, kappa)):9.4f} | "
                  + " ".join(vals))
        print("        (row(W) = repo Weil row bound on the kernel truncated to this block: max(diag,off) for "
              "kappa > kappa_0,")
        print("         max(diag,off) - (kappa_0 - kappa) for kappa <= kappa_0)")
        print(f"        accessible kappa range (block bound < 1), kappa_0 = {float(k0):.4f}, "
              f"grid step mu/48 = {float(mu / 48):.4f}:")
        grid = kappa_grid(mu)
        for nm, f, tag in THEOREMS:
            acc = [kk for kk in grid if (lambda b: b is not None and b < 1)(block_bound(lam, mu, kk, f(lam, mu, kk)))]
            if acc:
                # contiguous from 0?
                lo = min(acc)
                hi = max(acc)
                print(f"            {nm:16s} [{float(lo):.4f}, {float(hi):.4f}]  ({len(acc)}/{len(grid)} grid points)")
            else:
                print(f"            {nm:16s} none")

    # ---------------- [4] full scan ----------------
    print()
    print("[4] full far-region scan (96 x 64 grid): does any 2026 bound open a new feasible region?")
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * Fr(i, 96) for i in range(1, 97)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * Fr(j, 64) for j in range(1, 65)]
    far = hc = 0
    cnt = {nm: [0, 0] for nm in NAMES}
    best_any = {nm: None for nm in NAMES}
    hyb = {"row+2026": 0, "row+DFI+2026": 0, "row+DFI+2026+conj": 0}
    hyb_new = {"row+2026": 0, "row+DFI+2026": 0, "row+DFI+2026+conj": 0}
    gap_stats = []
    for lam in lam_grid:
        for mu in mu_grid:
            if not in_far_region(lam, mu):
                continue
            far += 1
            hard = in_hard_core(lam, mu)
            hc += hard
            ks = kappa_grid(mu, 32)
            per_thm_worst = {nm: None for nm in NAMES}
            worst = {"row+2026": None, "row+DFI+2026": None, "row+DFI+2026+conj": None}
            gap = []
            for kappa in ks:
                vals = {}
                for nm, f, tag in THEOREMS:
                    b = block_bound(lam, mu, kappa, f(lam, mu, kappa))
                    vals[nm] = b
                    if b is None:
                        continue
                    w = per_thm_worst[nm]
                    per_thm_worst[nm] = b if w is None else max(w, b)
                triv = block_trivial(lam, mu, kappa)
                rowb = row_block(lam, mu, kappa)
                b26 = min([triv, rowb] + [v for nm, v in vals.items()
                                          if v is not None and nm_tag[nm] == "2026"])
                ball = min([triv, rowb] + [v for nm, v in vals.items()
                                           if v is not None and nm_tag[nm] != "conj"])
                bconj = min([triv, rowb] + [v for nm, v in vals.items() if v is not None])
                for key, b in (("row+2026", b26), ("row+DFI+2026", ball), ("row+DFI+2026+conj", bconj)):
                    worst[key] = b if worst[key] is None else max(worst[key], b)
                if ball >= 1:
                    gap.append((kappa, ball))
            for nm in NAMES:
                w = per_thm_worst[nm]
                cnt[nm][1] += 1
                if w is not None and w < 1:
                    cnt[nm][0] += 1
                if w is not None and (best_any[nm] is None or w < best_any[nm][0]):
                    best_any[nm] = (w, lam, mu)
            for key in worst:
                if worst[key] < 1:
                    hyb[key] += 1
                    if hard:
                        hyb_new[key] += 1
            if hard and gap:
                gap_stats.append((lam, mu, gap[0][0], gap[-1][0], max(g for _, g in gap)))
    print(f"    far-region cells: {far};  hard-core cells: {hc}")
    print("    theorem alone (every frequency block o(n), i.e. max_kappa block bound < 1):")
    for nm in NAMES:
        ok, tot = cnt[nm]
        b = best_any[nm]
        extra = (f";  best max-block exponent {float(b[0]):.4f} at lam={float(b[1]):.4f}, mu={float(b[2]):.4f}"
                 if b else "")
        print(f"      {nm:16s} {ok:4d}/{tot} cells{extra}")
    print("    hybrids (per block: min of trivial, repo row bound, and the listed theorems):")
    for key in ("row+2026", "row+DFI+2026", "row+DFI+2026+conj"):
        print(f"      {key:22s} {hyb[key]:4d}/{far} cells, hard-core cells opened: {hyb_new[key]}")
    print("    => 'row+DFI+2026' is exactly the S2 region (2lam+3mu < 1361/512); no hard-core cell opens")
    print("       without the conjecture.  Frequency gap of the proven hybrid on hard-core cells:")
    gs = sorted(gap_stats, key=lambda r: r[4])
    print(f"       {len(gs)} hard-core cells have a gap; smallest worst-in-gap exponent: "
          f"{float(gs[0][4]):.4f} at lam={float(gs[0][0]):.4f}, mu={float(gs[0][1]):.4f}; "
          f"median {float(gs[len(gs) // 2][4]):.4f}; largest {float(gs[-1][4]):.4f}")
    for lam, mu, klo, khi, w in (gs[0], gs[len(gs) // 2], gs[-1]):
        print(f"         lam={float(lam):.4f} mu={float(mu):.4f}: gap kappa in "
              f"[{float(klo):.4f}, {float(khi):.4f}], worst proven exponent in the gap {float(w):.4f} "
              f"(kappa_0 = {float(lam + mu - 1):.4f}, lambda - lambda_S2 = "
              f"{float(lam - (S2_BOUND - 3 * mu) / 2):.4f})")

    print()
    print("    low-frequency blocks (kappa <= kappa_0): best proven 2026 bound vs repo row bound")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        k0 = lam + mu - 1
        row = s2_best(lam, mu)
        print(f"      lam={float(lam):.4f} mu={float(mu):.4f}  kappa_0={float(k0):.4f}  row(full)={float(row):.4f}")
        for kappa in (Fr(0), k0 / 4, k0 / 2, 3 * k0 / 4, k0):
            best, who = None, None
            for nm, f in Y2026:
                b = block_bound(lam, mu, kappa, f(lam, mu, kappa))
                if b is not None and (best is None or b < best):
                    best, who = b, nm
            cj = block_bound(lam, mu, kappa, b13_conjecture(lam, mu, kappa))
            print(f"        kappa={float(kappa):.4f}: trivial {float(block_trivial(lam, mu, kappa)):.4f} | "
                  f"row {float(row - (k0 - kappa)):.4f} | best 2026 {float(best):.4f} ({who}) | "
                  f"conjecture {float(cj):.4f}")

    # ---------------- [5] what would be needed ----------------
    print()
    print("[5] what would be needed: an index-robust bilinear Kloosterman-fraction bound")
    print("    needed saving over trivial for the block k ~ n^kappa:  s = min(1+kappa, lam+mu) - 1;")
    print("    index |th|A = n^{1+kappa}, lengths M = n^lam, N = n^mu.  BC / Wright / Pascadi give at most")
    print("    (lam+mu-1-kappa)/2 (the (1+|th|A/(MN))^{1/2} resp. |th|A^2 index term), so they reach only")
    print("    kappa < (lam+mu-1)/3 and are worse than trivial for kappa >~ kappa_0 + 0.09.  DFI 1997 has a")
    print("    different shape (a + MN)^{3/8}(M+N)^{11/48}: its saving over the l^2-trivial is")
    print("    13lam/48 + mu/2 - 3/8 + kappa/8, which grows with kappa and covers the top of the frequency")
    print("    range, but leaves a middle gap.  The gap width is proportional to the distance from S2:")
    print("    row covers kappa < kappa_0 - (row - 1), DFI covers kappa > kappa_0 + 8(29lam/48 + 3mu/8 - 1/2),")
    print("    and on the S2 boundary these two intervals just touch.")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        k0 = lam + mu - 1
        row = s2_best(lam, mu)
        dfi_lo = k0 + 8 * (Fr(29, 48) * lam + Fr(3, 8) * mu - Fr(1, 2))
        row_hi = k0 - (row - 1)
        print(f"      lam={float(lam):.4f} mu={float(mu):.4f}: kappa_0={float(k0):.4f};  row covers kappa < "
              f"{float(row_hi):.4f};  DFI covers kappa > {float(dfi_lo):.4f};  gap width "
              f"{float(dfi_lo - row_hi):.4f} = {float((dfi_lo - row_hi) / (row - 1)):.2f} x (row - 1);  "
              f"conjectural DFI block exponent at kappa_0 "
              f"{float(block_bound(lam, mu, k0, b13_conjecture(lam, mu, k0))):.4f}")

    # ---------------- [6] reusable value ----------------
    print()
    print("[6] reusable value: level of distribution for convolutions with a FIXED residue (Q = x^{1/2+delta})")
    print("    (the residue a is small in all four papers; the Goldbach / B13 residue is the target n ~ x)")
    print("    Wright I  Cor 2.2(i) : N <= Q^{-33/28} x^{17/28}       -> N <= x^{1/56 - (33/28) delta}, delta <= 1/66")
    print("    Wright I  Cor 2.2(ii): N <= x^{7/90}, Q <= x^{45/89}    -> delta = 45/89 - 1/2 = 1/178")
    print("    Wright II Thm 2.2    : N = x^{1/2+delta}, 0 < delta < 1/68  (nearly balanced)")
    print("    DRZ       Thm 1.4    : |a|^6 Q^{27} N^{35} <= x^{14}     -> Q <= x^{14/27} N^{-35/27} (a = 1)")
    print("    Pascadi   Cor 1.4    : Q <= x^{207/389} N^{-468/389}, |a| <= x^{175/389}")
    for name, dmax, nu01 in (("Wright I (i)", Fr(1, 66), Fr(1, 56) - Fr(33, 28) * Fr(1, 100)),
                             ("Wright I (ii)", Fr(45, 89) - Fr(1, 2), Fr(7, 90)),
                             ("Pascadi Cor 1.4", Fr(207, 389) - Fr(1, 2),
                              (Fr(207, 389) - Fr(1, 2) - Fr(1, 100)) * Fr(389, 468)),
                             ("DRZ Thm 1.4", Fr(14, 27) - Fr(1, 2),
                              (Fr(14, 27) - Fr(1, 2) - Fr(1, 100)) * Fr(27, 35))):
        print(f"      {name:18s} delta_max at N = x^{{o(1)}}: {float(dmax):.5f};"
              f"   N <= x^{float(nu01):.4f} at delta = 0.01"
              + ("   (stated at delta = 1/178 with N <= x^{7/90})" if name == "Wright I (ii)" else ""))
    print("      Wright II: delta < 1/68 = 0.01471 in the nearly balanced range N = x^{1/2+delta}")
    print("      => beyond-1/2 distribution is available for N <= x^{0.006} (delta = 0.01), for N <= x^{7/90} at")
    print("         delta = 1/178, and for N within 1/68 of x^{1/2}; the Track A Type-II band N in [x^{1/3}, x^{1/2}]")
    print("         is covered only in its top sliver [x^{1/2-1/68}, x^{1/2}].")
    print("    Track A parity budget (tools/parity_auditor.py):")
    print("      --case huang_li_ehmu_switching: theta'* = 9/10 (sweep hits the upper end of the search range);")
    print("      --case huang_li_ehmu: 'no level of distribution of the P2 term can help'.")
    print("      => the 2026 best theta' = 207/389 = 0.5321 is far below what the 1+1 parity budget needs;")
    print("         the parity barrier is not a level-of-distribution problem.")


# ---------------------------------------------------------------------------
# [7] SVG preview
# ---------------------------------------------------------------------------
def svg(path):
    W, H = 1180, 560
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Cambria, Georgia, serif">',
           f'<rect width="{W}" height="{H}" fill="#11161B"/>',
           f'<text x="24" y="34" fill="#F4F1EA" font-size="19">Wave 7A: 2026 Kloosterman fractions vs the B13 '
           f'far-product hard core</text>',
           f'<text x="24" y="56" fill="#9AA7B2" font-size="13">left: (lambda, mu) phase diagram — S2 region '
           f'(repo Weil row bound) vs hard core; right: block bound vs Fourier frequency kappa</text>']

    # ---- left panel: phase diagram ----
    x0, y0, w, h = 70, 90, 470, 400
    lam0, lam1 = float(LAM_LO), float(LAM_HI)
    mu0, mu1 = float(MU_LO), float(MU_HI)

    def px(lam):
        return x0 + (float(lam) - lam0) / (lam1 - lam0) * w

    def py(mu):
        return y0 + h - (float(mu) - mu0) / (mu1 - mu0) * h

    out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#0C1116" stroke="#3A4650"/>')
    step = 4
    for i in range(0, 97, step):
        for j in range(0, 65, step):
            lam = LAM_LO + (LAM_HI - LAM_LO) * Fr(min(i + step // 2, 96), 96)
            mu = MU_LO + (MU_HI - MU_LO) * Fr(min(j + step // 2, 64), 64)
            if not in_far_region(lam, mu):
                continue
            col = "#D94E4E" if in_hard_core(lam, mu) else "#3FB950"
            cx, cy = px(lam), py(mu)
            out.append(f'<rect x="{cx - 2.6:.1f}" y="{cy - 2.6:.1f}" width="5.2" height="5.2" fill="{col}" '
                       f'fill-opacity="0.85"/>')
    # S2 boundary line 2 lam + 3 mu = 1361/512
    pts = []
    for k in range(0, 41):
        mu = MU_LO + (MU_HI - MU_LO) * Fr(k, 40)
        lam = (S2_BOUND - 3 * mu) / 2
        if LAM_LO < lam <= LAM_HI:
            pts.append(f"{px(lam):.1f},{py(mu):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#E5A93C" stroke-width="2.2"/>')
    # far-region boundary lam + mu = 1 + 3/8192
    pts = []
    for k in range(0, 41):
        mu = MU_LO + (MU_HI - MU_LO) * Fr(k, 40)
        lam = PROD_LO - mu
        if LAM_LO < lam <= LAM_HI:
            pts.append(f"{px(lam):.1f},{py(mu):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#5B8DEF" stroke-width="1.4" '
               f'stroke-dasharray="5,4"/>')
    for lam, mu, lab in ((Fr(3, 5), Fr(1, 2), "P1 (0.6, 0.5)"), (Fr(11, 20), Fr(11, 20), "P2 (0.55, 0.55)"),
                         (Fr(1, 2), Fr(37, 64), "P3 (0.5, 0.578)")):
        out.append(f'<circle cx="{px(lam):.1f}" cy="{py(mu):.1f}" r="5" fill="#F4F1EA" stroke="#11161B"/>')
        out.append(f'<text x="{px(lam) + 8:.1f}" y="{py(mu) - 6:.1f}" fill="#F4F1EA" font-size="12">{lab}</text>')
    out.append(f'<text x="{x0}" y="{y0 + h + 26}" fill="#F4F1EA" font-size="13" text-anchor="middle">'
               f'lambda = log g / log n</text>')
    out.append(f'<text x="{x0 - 44}" y="{y0 + h / 2}" fill="#F4F1EA" font-size="13" text-anchor="middle" '
               f'transform="rotate(-90 {x0 - 44} {y0 + h / 2})">mu = log h / log n</text>')
    for t in (0.45, 0.5, 0.55, 0.6, 0.65):
        out.append(f'<text x="{x0 + (t - lam0) / (lam1 - lam0) * w:.1f}" y="{y0 + h + 16}" fill="#9AA7B2" '
                   f'font-size="11" text-anchor="middle">{t:.2f}</text>')
    for t in (0.50, 0.52, 0.54, 0.56, 0.58):
        out.append(f'<text x="{x0 - 8}" y="{y0 + h - (t - mu0) / (mu1 - mu0) * h + 4:.1f}" fill="#9AA7B2" '
                   f'font-size="11" text-anchor="end">{t:.2f}</text>')
    out.append(f'<rect x="{x0 + 12}" y="{y0 + 12}" width="11" height="11" fill="#3FB950"/>')
    out.append(f'<text x="{x0 + 28}" y="{y0 + 22}" fill="#F4F1EA" font-size="12">S2: 2lam+3mu &lt; 1361/512 '
               f'(row+DFI+2026 hybrid works)</text>')
    out.append(f'<rect x="{x0 + 12}" y="{y0 + 30}" width="11" height="11" fill="#D94E4E"/>')
    out.append(f'<text x="{x0 + 28}" y="{y0 + 40}" fill="#F4F1EA" font-size="12">hard core: no proven tool '
               f'(2026 bounds add nothing)</text>')
    out.append(f'<text x="{x0 + 12}" y="{y0 + 60}" fill="#E5A93C" font-size="12">— S2 boundary;  '
               f'<tspan fill="#5B8DEF">- -</tspan> far-region edge lam+mu = 1+3/8192</text>')

    # ---- right panel: block curves ----
    x1, y1, w1, h1 = 640, 90, 500, 400
    out.append(f'<rect x="{x1}" y="{y1}" width="{w1}" height="{h1}" fill="#0C1116" stroke="#3A4650"/>')
    cols = {"trivial": "#9AA7B2", "row(W)": "#E5A93C", "Pascadi spec": "#3FB950", "DFI 1997": "#5B8DEF",
            "conj DFI": "#D94E4E"}
    lam, mu = Fr(3, 5), Fr(1, 2)
    ks = [mu * Fr(i, 120) for i in range(121)]
    ymin, ymax = 0.6, 1.45

    def qx(k):
        return x1 + float(k) / float(mu) * w1

    def qy(v):
        return y1 + h1 - (min(max(v, ymin), ymax) - ymin) / (ymax - ymin) * h1

    for nm in cols:
        pts = []
        for k in ks:
            if nm == "trivial":
                v = float(block_trivial(lam, mu, k))
            elif nm == "row(W)":
                v = float(row_block(lam, mu, k))
            else:
                f = dict((n, fn) for n, fn, _ in THEOREMS)[nm]
                b = block_bound(lam, mu, k, f(lam, mu, k))
                v = float(b) if b is not None else ymax
            pts.append(f"{qx(k):.1f},{qy(v):.1f}")
        dash = ' stroke-dasharray="6,4"' if nm in ("trivial", "conj DFI") else ""
        out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{cols[nm]}" stroke-width="2"{dash}/>')
    out.append(f'<line x1="{x1}" y1="{qy(1.0):.1f}" x2="{x1 + w1}" y2="{qy(1.0):.1f}" stroke="#F4F1EA" '
               f'stroke-width="1" stroke-dasharray="3,3"/>')
    out.append(f'<text x="{x1 + w1 - 6}" y="{qy(1.0) - 6:.1f}" fill="#F4F1EA" font-size="11" text-anchor="end">'
               f'block bound = n^1 (o(n) below)</text>')
    k0 = float(lam + mu - 1)
    out.append(f'<line x1="{qx(k0):.1f}" y1="{y1}" x2="{qx(k0):.1f}" y2="{y1 + h1}" stroke="#5B8DEF" '
               f'stroke-width="1" stroke-dasharray="2,4"/>')
    out.append(f'<text x="{qx(k0) + 5:.1f}" y="{y1 + 16}" fill="#5B8DEF" font-size="11">kappa_0 = lam+mu-1 '
               f'= {k0:.3f} (index = MN)</text>')
    out.append(f'<text x="{x1 + w1 / 2}" y="{y1 + h1 + 26}" fill="#F4F1EA" font-size="13" text-anchor="middle">'
               f'Fourier frequency exponent kappa = log k / log n  (block k ~ n^kappa)</text>')
    out.append(f'<text x="{x1 - 44}" y="{y1 + h1 / 2}" fill="#F4F1EA" font-size="13" text-anchor="middle" '
               f'transform="rotate(-90 {x1 - 44} {y1 + h1 / 2})">block bound exponent (log_n)</text>')
    for t in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        out.append(f'<text x="{x1 + t / float(mu) * w1:.1f}" y="{y1 + h1 + 16}" fill="#9AA7B2" font-size="11" '
                   f'text-anchor="middle">{t:.1f}</text>')
    for t in (0.6, 0.8, 1.0, 1.2, 1.4):
        out.append(f'<text x="{x1 - 8}" y="{qy(t) + 4:.1f}" fill="#9AA7B2" font-size="11" text-anchor="end">{t:.1f}</text>')
    lx = x1 + 14
    for i, nm in enumerate(cols):
        yy = y1 + 22 + 18 * i
        out.append(f'<line x1="{lx}" y1="{yy - 4}" x2="{lx + 22}" y2="{yy - 4}" stroke="{cols[nm]}" '
                   f'stroke-width="2.4"/>')
        out.append(f'<text x="{lx + 30}" y="{yy}" fill="#F4F1EA" font-size="12">{nm}</text>')
    out.append(f'<text x="{x1 + 14}" y="{y1 + h1 - 14}" fill="#9AA7B2" font-size="11">'
               f'point P1 = (0.6, 0.5): 2026 bounds help only for kappa &lt; 0.03; the row bound covers '
               f'kappa &lt; 0.084;</text>')
    out.append(f'<text x="{x1 + 14}" y="{y1 + h1 - 30}" fill="#9AA7B2" font-size="11">'
               f'DFI 1997 covers kappa &gt; 0.5; the middle band stays above n^1 (hard core).</text>')
    out.append('</svg>')
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out))
    print()
    print(f"[7] SVG preview written to {path} ({len(out)} elements)")


if __name__ == "__main__":
    report()
    if "--svg" in sys.argv:
        svg(sys.argv[sys.argv.index("--svg") + 1])
