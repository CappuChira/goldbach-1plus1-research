#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kloosterman_fraction_budget.py -- "Kloosterman fraction budget calculator" (Wave 7A tool).

A tiny, pure-standard-library library + CLI that evaluates every known bound for bilinear /
trilinear forms with Kloosterman fractions

    S = sum_{m ~ M} sum_{n ~ N, (m,n)=1} sum_{a ~ A} alpha_m beta_n nu_a e( vartheta * a * m^{-1} / n )

as an exact exponent: all lengths are powers of a base x, the function returns

    t = log_x ( |S| / ( ||alpha||_2 ||beta||_2 ||nu||_2 ) ),

so the saving over the l^2 Cauchy-Schwarz bound ||a|| ||b|| ||nu|| (M N A)^{1/2} is
(M N A)^{1/2} / x^t, i.e. exponent (a + m + n)/2 - t.

Sources (all verified against the arXiv HTML sources on 2026-11-30):
  DFI  1997   Duke-Friedlander-Iwaniec, Theorem 2 (single index a)
  BC   2018   Bettin-Chandee, Adv. Math. 328, Theorem 1 (arXiv:1502.00769)
  DRZ  2026   Dong-Robles-Zeindler, arXiv:2601.00292v3, Theorems 1.1 / 3.2
  W1   2026   Wright, arXiv:2604.25177v2, Theorem 2.1 (partially fixed modulus)
  W2   2026   Wright, arXiv:2608.27732v1, Theorem 2.1 (subdyadic intervals)
  P    2026   Pascadi, arXiv:2611.34917v1, Theorems 3.10 (Weil) / 4.7 (spectral)
  CONJ       DFI conjecture [DFI97b, (2.20)]: largest singular value <= (M+N)^{1/2+o(1)} |a|^{o(1)}

Usage
  python -I kloosterman_fraction_budget.py --M 0.6 --N 0.5 --A 0.1 --theta 1
  python -I kloosterman_fraction_budget.py --M 0.6 --N 0.5 --scan-theta 0 2 41
  python -I kloosterman_fraction_budget.py --selftest
  python -I kloosterman_fraction_budget.py --theta-i
  python -I kloosterman_fraction_budget.py --theta-i --theta-smooth 66/107
  python -I kloosterman_fraction_budget.py --theta-i-point 3/5 1/2
"""
import argparse
import sys
from fractions import Fraction as Fr

THETA_KS = Fr(7, 64)          # Kim-Sarnak bound towards Selberg's eigenvalue conjecture


# ---------------------------------------------------------------------------
# exponent functions:  t = log_x ( bound / (||alpha|| ||beta|| ||nu||) )
# v = log_x |vartheta|, a = log_x A, m = log_x M, n_ = log_x N  (all Fractions)
# ---------------------------------------------------------------------------
def t_dfi(v, a, m, n_):
    """DFI 1997 Thm 2 (single index a = vartheta*a, no separate multiplier):
       (a + MN)^{3/8} (M+N)^{11/48}."""
    return Fr(3, 8) * max(v, m + n_) + Fr(11, 48) * max(m, n_)


def t_bc(v, a, m, n_):
    """Bettin-Chandee 2018 Thm 1:
       (1 + |th|A/(MN))^{1/2} ( (AMN)^{7/20}(M+N)^{1/4} + (AMN)^{3/8}(A(M+N))^{1/8} )."""
    idx = max(Fr(0), (v + a - m - n_) / 2)
    t1 = Fr(7, 20) * (a + m + n_) + Fr(1, 4) * max(m, n_)
    t2 = Fr(3, 8) * (a + m + n_) + Fr(1, 8) * (a + max(m, n_))
    return idx + max(t1, t2)


def t_drz_thm11(a, m, n_):
    """DRZ arXiv:2601.00292 Thm 1.1 (vartheta = 1, 1/2 <= A <= X^{1/10}, X = max(M,N)):
       X^{15/16+eps} A^{3/8}.  None outside the index range."""
    X = max(m, n_)
    if a > X / 10:
        return None
    return Fr(15, 16) * X + Fr(3, 8) * a


def t_drz_thm32(a, m, n_):
    """DRZ Thm 3.2 with free amplifier length L (eq. (3.9): M >= N >= 2, 1/2 <= A < min(N,L)^2, M >= 2^26 L^4).
       |B|^2 <= ||a||^2 C_w(beta),  C_w <= 192 M (log L)^2 / L^2 D_w, hence
       |B|^2 << ||a||^2||b||^2||nu||^2 (log L)^2 ( M^2/L + A^{1/2}MN/L + ALN^{7/4} + AL^2 N^{3/2}
                                                   + A L^{25/16} M^{7/64} N^{3/2} ).
       Minimised over L = n^ell by bisection (largest decreasing term = largest increasing term)."""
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
    """Wright arXiv:2604.25177 Thm 2.1 (denominator = n R with a fixed factor R), valid for M << N^2:
       (AMN)^{1/2} R^{1/4} (1 + |th|A/(MN))^{1/4} ( 1/N^{1/8} + R^{1/8}N^{1/8}/M^{1/4}
         + M^{1/10}/(R^{3/20}A^{1/20}N^{3/20}) + N^{3/20}/(A^{3/20}M^{1/5}) + N^{3/8}/M^{1/2} ).
       r = log_x R, n_ = log_x N (the free part of the denominator)."""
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
    """Wright arXiv:2608.27732 Thm 2.1 (subdyadic intervals of density X^{-eta}, X = MN):
       (1 + |th|A/(NM))^{1/2} ( A^{1/2}(M^{1/2}N^{3/8} + M^{3/8}N^{1/2})
         + A^{7/20}(M^{3/5}N^{7/20} + M^{7/20}N^{3/5}) X^{-2eta/5} )."""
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
              + (K (M^3 A^2)^b)^{1/(2b+1)} + (K^3 (M^2 N^2 A)^b)^{1/(2b+3)} ) ),
       pairs (AN^{3/2},2), (|th|^{1/8}A^{9/8}M^{3/8}N^{9/8},1), (A M^{3th}N^{3/2-2th},2-7th),
       (|th|^{1/8}A^{9/8}M^{3/8+3th}N^{9/8-2th},1-7th).  theta_free=True is the variant (4.12)."""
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


BOUNDS = [
    ("DFI 1997 Thm 2", "single index a = th*a", lambda v, a, m, n_: t_dfi(v + a, 0, m, n_)),
    ("BC 2018 Thm 1", "any th, A", lambda v, a, m, n_: t_bc(v, a, m, n_)),
    ("DRZ 2026 Thm 1.1", "th = 1, A <= X^{1/10}",
     lambda v, a, m, n_: t_drz_thm11(a, m, n_) if v == 0 else None),
    ("DRZ 2026 Thm 3.2", "th = 1, A < min(N,L)^2",
     lambda v, a, m, n_: t_drz_thm32(a, m, n_) if v == 0 else None),
    ("Wright I Thm 2.1", "denominator nR, M << N^2",
     lambda v, a, m, n_: t_wright1(v, a, m, n_, Fr(0))),
    ("Wright II Thm 2.1", "subdyadic, eta = 0", lambda v, a, m, n_: t_wright2(v, a, m, n_)),
    ("Pascadi Thm 3.10", "Weil only", lambda v, a, m, n_: t_pascadi_weil(v, a, m, n_)),
    ("Pascadi Thm 4.7", "spectral, th = 7/64", lambda v, a, m, n_: t_pascadi_spectral(v, a, m, n_)),
    ("Pascadi Thm 4.7*", "spectral, theta-free", lambda v, a, m, n_: t_pascadi_spectral(v, a, m, n_, theta_free=True)),
    ("CONJECTURE DFI", "square-root cancellation", lambda v, a, m, n_: t_conjecture(v, a, m, n_)),
]


def budget(v, a, m, n_):
    """dict name -> (t, saving over the l^2 trivial bound); t is None when out of range."""
    triv = (a + m + n_) / 2
    out = {}
    for name, cond, f in BOUNDS:
        t = f(v, a, m, n_)
        out[name] = (t, None if t is None else triv - t)
    return out


# ---------------------------------------------------------------------------
# Wave 8C: "virtual" bounds for the two escape routes from the index saturation
# |vartheta| A ~ M N of the B13 far-product hard core.  None of them is a theorem:
# each is the exponent that the stated (proved or hypothetical) inequality would give.
# ---------------------------------------------------------------------------
def t_shift_avg_ls(v, a, m, n_):
    """(A) shift-average large sieve -- RIGOROUS for absolute-value coefficients.

    Average the B13 block sum over the Goldbach shift n in a window of length X = x^v (in B13
    v = 1: the window [n, 2n]).  The frequencies xi = a * m^{-1}/n (mod 1) are rationals with
    denominators <= N, hence min-spacing >= N^{-2}, and the large sieve gives
        sum_{shift} |S|^2  <<  (X + N^2) * sum |c|^2 ,
    so the L2 norm is  (X + N^2)^{1/2} ||alpha|| ||beta|| ||nu||:  t = max(v/2, n_).
    The coefficients w_g(n), lam_h(n) depend on n only through gcd conditions (gcd(h,n) <= n^{1/128}),
    which are fixed by residue classes at a cost n^{1/128 + eps}; the signs of mu, Lambda are NOT used."""
    return max(v / 2, n_)


def t_modulus_ls(v, a, m, n_):
    """(B) Kloosterman-fraction large sieve over the modulus -- HYPOTHETICAL (not in the literature).

    If  sum_{h <= N} | sum_{m <= M} c_m e(a m^{-1}/h) |^2  <<  (N + M) N^eps sum |c_m|^2  held for
    every index a, then Cauchy-Schwarz over h (||beta||_2^2 ~ N) would give  t = (n_ + max(m, n_))/2.
    This is the strongest possible large-sieve-type decoupling of the modulus."""
    return (n_ + max(m, n_)) / 2


def t_qpeel(v, a, m, n_, tq):
    """(C) q-peel with Cauchy-Schwarz over the prime factor q ~ x^tq of the modulus h = b q.

    |S|^2 <= (sum_q Lambda(q)^2) * sum_q |S_q|^2, so the q-sum costs x^{tq} on top of the best 2026
    bound applied to the b-part (modulus range N' = x^{n_ - tq}, same index).  In B13 q <= n^{1/16}."""
    best = None
    for name, cond, f in BOUNDS:
        if name.startswith("CONJ") or name.startswith("DFI"):
            continue
        t = f(v, a, m, n_ - tq)
        if t is not None and (best is None or t < best):
            best = t
    return None if best is None else tq + best


def t_titchmarsh_conj(v, a, m, n_):
    """(D) index-robust square-root cancellation over the modulus (Titchmarsh-type CONJECTURE).

    Hooley's bound  sum_{h <= H} S(a, b; h) << H^{3/2+eps}  is uniform in the index only up to the
    implicit constant (a fixed); Drappeau: any unconditional power saving uniform in a would improve
    the knowledge on Siegel zeros.  The conjectural index-robust version is  t = (a+m+n_)/2 - n_/2."""
    return (a + m + n_) / 2 - n_ / 2


def t_completion_weil(v, a, m, n_, u=Fr(1, 16)):
    """(E) Type-I^2 completion of the numerator sum modulo h + Weil -- requires m > n_ and a
    Type-I level of distribution for the left-step weight up to moduli h ~ x^{n_} (Bombieri-Vinogradov
    gives only h <= M^{1/2}, i.e. n_ < m/2).  With the Type-I cutoff U = x^u of B13 the incomplete
    remainder costs  G h^{1/2}/U  per modulus, hence  t = (m + n_)/2 - u."""
    if m <= n_ or n_ >= m / 2:
        return None
    return (m + n_) / 2 - u


VIRTUAL = [
    ("A shift-avg LS", "rigorous, |coeff|", lambda v, a, m, n_: t_shift_avg_ls(v, a, m, n_)),
    ("B modulus LS", "hypothetical", lambda v, a, m, n_: t_modulus_ls(v, a, m, n_)),
    ("C q-peel (tq=1/16)", "Cauchy-Schwarz over q", lambda v, a, m, n_: t_qpeel(v, a, m, n_, Fr(1, 16))),
    ("D Titchmarsh conj", "conjecture", lambda v, a, m, n_: t_titchmarsh_conj(v, a, m, n_)),
    ("E completion+Weil", "needs Type-I level", lambda v, a, m, n_: t_completion_weil(v, a, m, n_)),
]


# ---------------------------------------------------------------------------
# B13 far-product hard core (geometry of Wave 3 / 6B / 7A) and the block ledger
# ---------------------------------------------------------------------------
LAM_LO, LAM_HI = Fr(27, 64), Fr(511, 768)
MU_LO, MU_HI = Fr(127, 256), Fr(37, 64)
PROD_LO = 1 + Fr(3, 8192)
S2_BOUND = Fr(1361, 512)                    # S2 feasible region: 2 lam + 3 mu < 1361/512
T_QCAP = Fr(1, 16)                          # right step h = b q, q prime <= n^{1/16}
KEEP_LOW = (Fr(515, 1024), Fr(535, 1024))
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
    return in_far_region(lam, mu) and 2 * lam + 3 * mu >= S2_BOUND


def s2_best(lam, mu):
    """Wave 3 / 6B row ledger (S2), optimised over the block exponent: 3lam/4 + 9mu/8 + 26/8192."""
    return Fr(3, 4) * lam + Fr(9, 8) * mu + Fr(26, 8192)


def nu_exp(lam, mu, kappa):
    """log_n of the l^2 norm of the kernel coefficients c_k on the block k ~ n^kappa."""
    return min(kappa / 2 + 1 - lam - mu, -kappa / 2)


def block_trivial(lam, mu, kappa):
    return (lam + mu) / 2 + nu_exp(lam, mu, kappa) + (lam + mu + kappa) / 2


def block_bound(lam, mu, kappa, t):
    return None if t is None else (lam + mu) / 2 + nu_exp(lam, mu, kappa) + t


def row_block(lam, mu, kappa, mu_eff=None):
    """repo Weil row bound applied to the kernel truncated to |k| ~ n^kappa (modulus range n^mu_eff)."""
    mu_eff = mu if mu_eff is None else mu_eff
    k0 = lam + mu - 1
    row = s2_best(lam, mu_eff)
    return row if kappa > k0 else row - (k0 - kappa)


def b13_dfi(lam, mu, kappa):
    return t_dfi(1 + kappa, 0, lam, mu)


def b13_bc(lam, mu, kappa):
    return t_bc(1, kappa, lam, mu)


def b13_drz11(lam, mu, kappa):
    return t_drz_thm11(1 + kappa, lam, mu)


def b13_drz32(lam, mu, kappa):
    return t_drz_thm32(1 + kappa, lam, mu)


def b13_wright1(lam, mu, kappa):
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


B13_2026 = [b13_bc, b13_drz11, b13_drz32, b13_wright1, b13_wright2, b13_pascadi_weil,
            b13_pascadi_spectral, b13_pascadi_spectral_tf]
B13_PROVEN = [b13_dfi] + B13_2026


def b13_virtual(name, lam, mu, kappa):
    v, a, m, n_ = Fr(1), kappa, lam, mu
    for nm, cond, f in VIRTUAL:
        if nm.startswith(name):
            return f(v, a, m, n_)
    raise KeyError(name)


def b13_cell(lam, mu, kappas):
    """worst-block exponents of every scheme on one (lam, mu) cell.

    Returns dict scheme -> (worst block exponent, kappa at which it is attained).
    Schemes: 'trivial', 'row', 'hybrid' (row + DFI + 2026), 'row+2026', 'conj',
    'A'..'E' (each added to the hybrid), 'rowpeel' (counterfactual: row bound with the modulus
    peeled to b = h/q, q = n^{1/16}; needs a Type-I level (mu - 1/16)/lam for the left-step weight).
    """
    out = {}

    def upd(key, val, kappa):
        if val is None:
            return
        if key not in out or val > out[key][0]:
            out[key] = (val, kappa)

    for kappa in kappas:
        triv = block_trivial(lam, mu, kappa)
        row = row_block(lam, mu, kappa)
        upd("trivial", triv, kappa)
        upd("row", row, kappa)
        b26 = min([triv, row] + [b for b in (block_bound(lam, mu, kappa, f(lam, mu, kappa))
                                             for f in B13_2026) if b is not None])
        ball = min([b26] + [block_bound(lam, mu, kappa, b13_dfi(lam, mu, kappa))])
        upd("row+2026", b26, kappa)
        upd("hybrid", ball, kappa)
        cj = min([ball, block_bound(lam, mu, kappa, b13_conjecture(lam, mu, kappa))])
        upd("conj", cj, kappa)
        for nm, cond, f in VIRTUAL:
            t = f(Fr(1), kappa, lam, mu)
            if t is None:
                continue
            upd(nm[0], min(ball, block_bound(lam, mu, kappa, t)), kappa)
        upd("rowpeel", min([triv, row_block(lam, mu, kappa, mu - T_QCAP)] +
                           [b for b in (block_bound(lam, mu, kappa, f(lam, mu, kappa))
                                        for f in B13_PROVEN) if b is not None]), kappa)
    return out


def b13_kappa_grid(lam, mu, nkappa=32):
    """dyadic grid on [0, mu] *plus the crossover kappa_0* (the virtual bounds peak there)."""
    ks = [mu * Fr(i, nkappa) for i in range(nkappa + 1)]
    ks.append(lam + mu - 1)
    return sorted(set(ks))


def b13_scan(nlam=96, nmu=64, nkappa=32, schemes=("trivial", "row", "row+2026", "hybrid", "conj",
                                                  "A", "B", "C", "D", "E", "rowpeel")):
    """full far-region scan; returns (far cells, hard-core cells, {scheme: (cells pointwise, cells L2,
    hard-core pointwise, hard-core L2, min worst exponent over hard core)})."""
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * Fr(i, nlam) for i in range(1, nlam + 1)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * Fr(j, nmu) for j in range(1, nmu + 1)]
    far = hc = 0
    cnt = {s: [0, 0, 0, 0, None] for s in schemes}
    hcw = {s: [] for s in schemes}
    for lam in lam_grid:
        for mu in mu_grid:
            if not in_far_region(lam, mu):
                continue
            far += 1
            hard = in_hard_core(lam, mu)
            hc += hard
            res = b13_cell(lam, mu, b13_kappa_grid(lam, mu, nkappa))
            for s in schemes:
                if s not in res:
                    continue
                w = res[s][0]
                c = cnt[s]
                c[0] += w < 1
                c[1] += w < Fr(1, 2)
                if hard:
                    c[2] += w < 1
                    c[3] += w < Fr(1, 2)
                    hcw[s].append(w)
                    if c[4] is None or w < c[4]:
                        c[4] = w
    return far, hc, cnt, hcw


# ---------------------------------------------------------------------------
# Wave 9C: the Type-I level of distribution theta_I required by the row-peel ledger
#
# Row-peel ledger (Wave 8C, scheme "rowpeel"):  the right step is h = b*q; the q-part of the
# modulus is peeled off and the repo Weil row bound is applied to the cofactor
# b ~ n^{mu - s},  s = log_n q.  Two independent hypotheses:
#   (H1) the peeled part is free, provided the left-step weight w_g = (mu_{>U} * 1) has a
#        level of distribution theta_q to the peeled moduli   (s <= theta_q * lam);
#   (H2) the cofactor b is inside the Type-I range G^{theta_I} = n^{theta_I * lam}, i.e.
#        mu - s <= theta_I * lam.
# The row bound with modulus exponent mu_eff = mu - s is  s2_best(lam, mu_eff)  and the cell
# opens iff that is < 1 (the worst block is the crossover block kappa >= kappa_0, where the
# row bound is flat; the 2026 Kloosterman bounds and the trivial bound never beat it there).
#
#   * single-parameter B13 peel:  q is the B13 prime factor, s <= T_QCAP = 1/16  (theta_q
#     irrelevant: q <= n^{1/16} <= G^{1/2} is Bombieri-Vinogradov accessible);
#   * two-parameter / smooth peel:  q = q1*q2 well-factorable, s = mu1 + mu2 <= theta_smooth*lam.
# ---------------------------------------------------------------------------
LIT_LEVELS = [
    ("Bombieri-Vinogradov (all moduli)", Fr(1, 2)),
    ("Wright I Cor 2.2(i), conv. fixed class, arXiv:2604.25177", Fr(1, 2) + Fr(1, 66)),
    ("Pascadi Cor 1.4, conv. fixed class, arXiv:2611.34917", Fr(207, 389)),
    ("BFI 1986, well-factorable, primes", Fr(4, 7)),
    ("Zhang 2013, smooth moduli, primes", Fr(1, 2) + Fr(1, 584)),
    ("Polymath8b, smooth moduli, arXiv:1402.0811", Fr(1, 2) + Fr(7, 300)),
    ("Polymath8b, well-factorable (MPZ), arXiv:1407.4897", Fr(7, 12)),
    ("Maynard, triply well-factorable, arXiv:2006.07088", Fr(3, 5)),
    ("Lichtman, triply well-factorable, arXiv:2309.08522", Fr(66, 107)),
    ("Lichtman + Selberg eigenvalue conjecture", Fr(5, 8)),
]


def peel_s(lam, mu, s_max):
    """largest peelable modulus exponent s <= mu."""
    return min(mu, s_max)


def row_peel_bound(lam, mu, s):
    """repo Weil row bound with the modulus peeled to b ~ n^{mu - s} (worst block)."""
    return s2_best(lam, mu - s)


def peel_opens(lam, mu, s):
    """the peeled row scheme has every block o(n)."""
    return row_peel_bound(lam, mu, s) < 1


def theta_i_req(lam, mu, s_max=T_QCAP):
    """weakest Type-I level theta_I = (mu - s*)/lam for the cofactor, s* = min(mu, s_max);
    returns (theta_I, opens) where opens = False means that no theta_I opens the cell
    (the peeled row bound is >= 1 already)."""
    s = peel_s(lam, mu, s_max)
    return max(Fr(0), (mu - s) / lam), peel_opens(lam, mu, s)


def theta_i_scan(nlam=96, nmu=64, s_max=T_QCAP):
    """per-cell (lam, mu, theta_I required, opens) over the hard core; returns
    (far cells, hard-core cells, rows)."""
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * Fr(i, nlam) for i in range(1, nlam + 1)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * Fr(j, nmu) for j in range(1, nmu + 1)]
    far = hc = 0
    rows = []
    for lam in lam_grid:
        for mu in mu_grid:
            if not in_far_region(lam, mu):
                continue
            far += 1
            if not in_hard_core(lam, mu):
                continue
            hc += 1
            th, op = theta_i_req(lam, mu, s_max)
            rows.append((lam, mu, th, op))
    return far, hc, rows


def theta_i_infimum(s_max=T_QCAP):
    """continuous infimum of theta_I^req over the hard core (closed form): the minimum of
    (mu - s_max)/lam over lam <= LAM_HI, mu > MU_LO, 2 lam + 3 mu >= S2_BOUND is attained at
    lam = LAM_HI, mu -> MU_LO+ provided that point is inside the far region."""
    lam, mu = LAM_HI, MU_LO
    if lam + mu <= PROD_LO or 2 * lam + 3 * mu < S2_BOUND:
        return None
    if lam <= LAM_KEEP and KEEP_LOW[0] < mu <= KEEP_LOW[1]:
        return None
    return max(Fr(0), (mu - s_max) / lam)


def hard_core_cells(nlam=96, nmu=64):
    """all (lam, mu) cells of the hard core."""
    lam_grid = [LAM_LO + (LAM_HI - LAM_LO) * Fr(i, nlam) for i in range(1, nlam + 1)]
    mu_grid = [MU_LO + (MU_HI - MU_LO) * Fr(j, nmu) for j in range(1, nmu + 1)]
    return [(lam, mu) for lam in lam_grid for mu in mu_grid
            if in_far_region(lam, mu) and in_hard_core(lam, mu)]


def selftest():
    """checks against the headline savings printed in the papers (balanced M = N = X, a = 1)."""
    X = Fr(1)
    cases = [
        ("DFI 1997 Thm 2", t_dfi(0, 0, X, X), Fr(1, 48)),
        ("BC 2018 Thm 1", t_bc(0, 0, X, X), Fr(1, 20)),
        ("DRZ 2026 Thm 1.1", t_drz_thm11(0, X, X), Fr(1, 16)),
        ("Pascadi Thm 3.10", t_pascadi_weil(0, 0, X, X), Fr(1, 20)),
        ("Pascadi Thm 4.7", t_pascadi_spectral(0, 0, X, X), Fr(1, 12)),
        ("Pascadi Thm 4.7*", t_pascadi_spectral(0, 0, X, X, theta_free=True), Fr(1, 12)),
    ]
    ok = True
    for name, t, expect in cases:
        got = 1 - t
        flag = "OK" if got == expect else "MISMATCH"
        ok &= got == expect
        print(f"  {name:22s} saving X^{float(got):+.6f}  expected X^{float(expect):+.6f}  {flag}")
    for A in (Fr(1, 40), Fr(1, 14)):
        t = t_pascadi_spectral(0, A, X, X)
        d = (X + A / 2 - t) - Fr(1, 12) - Fr(1, 3) * A
        ok &= d == 0
        print(f"  Pascadi Thm 4.7 at A = N^{float(A):.4f}: N^{{1/12}}A^{{1/3}} reproduced: {d == 0}")
    for A in (Fr(1, 40), Fr(1, 10)):
        t32 = t_drz_thm32(A, X, X)
        ref = Fr(15, 16) + Fr(3, 8) * A
        flag = abs(float(t32 - ref)) < 1e-9
        ok &= flag
        print(f"  DRZ Thm 3.2 at A = N^{float(A):.4f}: t = {float(t32):.6f} vs Thm 1.1 {float(ref):.6f}  "
              f"{'OK' if flag else 'MISMATCH'}")
    # Wave 8C virtual bounds
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        k0 = lam + mu - 1
        bA = block_bound(lam, mu, k0, t_shift_avg_ls(1, k0, lam, mu))
        flag = bA == mu + Fr(1, 2)
        ok &= flag
        print(f"  (A) shift-avg LS at lam={float(lam):.3f} mu={float(mu):.3f}: crossover block n^{float(bA):.4f} "
              f"= mu + 1/2  {'OK' if flag else 'MISMATCH'}")
        bB = block_bound(lam, mu, k0, t_modulus_ls(1, k0, lam, mu))
        flag = bB == Fr(1, 2) + (mu + max(lam, mu)) / 2
        ok &= flag
        print(f"  (B) modulus LS (hypothetical): crossover block n^{float(bB):.4f} = 1/2 + (mu+max(lam,mu))/2  "
              f"{'OK' if flag else 'MISMATCH'}")
        bD = block_bound(lam, mu, k0, t_titchmarsh_conj(1, k0, lam, mu))
        flag = bD == lam + mu / 2
        ok &= flag
        print(f"  (D) Titchmarsh conj: crossover block n^{float(bD):.4f} = lam + mu/2  "
              f"{'OK' if flag else 'MISMATCH'}")
    flag = t_completion_weil(1, Fr(1, 10), Fr(3, 5), Fr(1, 2)) is None
    ok &= flag
    print(f"  (E) completion+Weil out of range in the hard core (needs mu < lam/2): {flag}")
    m26 = min(t for t in (f(1, Fr(1, 10), Fr(3, 5), Fr(7, 16)) for nm, _, f in BOUNDS
                          if not (nm.startswith("CONJ") or nm.startswith("DFI"))) if t is not None)
    flag = t_qpeel(1, Fr(1, 10), Fr(3, 5), Fr(1, 2), Fr(1, 16)) == Fr(1, 16) + m26
    ok &= flag
    print(f"  (C) q-peel = tq + min_2026(N') : {flag}")
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser(description="Kloosterman fraction budget calculator (exponents in log_x).")
    ap.add_argument("--M", type=str, default="1", help="log_x M (numerator range)")
    ap.add_argument("--N", type=str, default="1", help="log_x N (denominator / modulus range)")
    ap.add_argument("--A", type=str, default="0", help="log_x A (index range; A = 1/2 is the single-index case)")
    ap.add_argument("--theta", type=str, default="0", help="log_x |vartheta| (multiplier; 0 = no multiplier)")
    ap.add_argument("--scan-theta", nargs=3, metavar=("LO", "HI", "STEPS"), default=None)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--b13", action="store_true", help="scan the B13 far-product hard core with the virtual bounds")
    ap.add_argument("--b13-point", nargs=2, metavar=("LAM", "MU"), default=None,
                    help="block ledger of one B13 cell (log_n exponents)")
    ap.add_argument("--theta-i", action="store_true",
                    help="Wave 9C: Type-I level required by the row-peel ledger on the hard core")
    ap.add_argument("--theta-i-point", nargs=2, metavar=("LAM", "MU"), default=None,
                    help="Wave 9C: peel ledger of one hard-core cell")
    ap.add_argument("--theta-smooth", type=str, default=None,
                    help="peel cap theta_smooth for --theta-i (default: the B13 prime peel 1/16)")
    args = ap.parse_args(argv)
    if args.selftest:
        return 0 if selftest() else 1
    if args.b13_point:
        lam, mu = Fr(args.b13_point[0]), Fr(args.b13_point[1])
        k0 = lam + mu - 1
        print(f"lam = {float(lam):.4f}, mu = {float(mu):.4f}  (hard core: {in_hard_core(lam, mu)}), "
              f"kappa_0 = {float(k0):.4f}")
        print(f"  {'kappa':>8s} {'trivial':>9s} {'row(W)':>9s} {'hybrid':>9s} " +
              " ".join(f"{nm[:12]:>13s}" for nm, _, _ in VIRTUAL) + f" {'conj':>9s}")
        for kappa in (Fr(0), k0 / 4, k0 / 2, k0, k0 + Fr(1, 20), Fr(2, 5), mu):
            res = b13_cell(lam, mu, [kappa])
            row = [res.get(k, (None,))[0] for k in ("trivial", "row", "hybrid")]
            vir = []
            for nm, _, f in VIRTUAL:
                t = f(Fr(1), kappa, lam, mu)
                vir.append(None if t is None else block_bound(lam, mu, kappa, t))
            print(f"  {float(kappa):8.4f} " + " ".join(f"{float(x):9.4f}" if x is not None else f"{'-':>9s}"
                                                       for x in row) + " " +
                  " ".join(f"{float(x):13.4f}" if x is not None else f"{'-':>13s}" for x in vir) +
                  f" {float(res['conj'][0]):9.4f}")
        return 0
    if args.theta_i_point:
        lam, mu = Fr(args.theta_i_point[0]), Fr(args.theta_i_point[1])
        s_max = T_QCAP if args.theta_smooth is None else Fr(args.theta_smooth) * lam
        th, op = theta_i_req(lam, mu, s_max)
        s = peel_s(lam, mu, s_max)
        print(f"lam = {float(lam):.4f}, mu = {float(mu):.4f}  (hard core: {in_hard_core(lam, mu)})")
        print(f"  peel s* = {float(s):.4f}, cofactor mu - s* = {float(mu - s):.4f}, "
              f"row bound = {float(row_peel_bound(lam, mu, s)):.4f}  (opens: {op})")
        print(f"  theta_I required = {float(th):.6f}   (= {th})")
        for name, lev in LIT_LEVELS:
            print(f"    {name:58s} {float(lev):.4f}  {'OPEN' if (op and th <= lev) else 'closed'}"
                  f"   deficit {float(th - lev):+.4f}")
        return 0
    if args.theta_i:
        if args.theta_smooth is None:
            far, hc, rows = theta_i_scan()
            ths = sorted(r[2] for r in rows if r[3])
            print(f"row-peel ledger, B13 prime peel (s <= 1/16): far {far}, hard core {hc}, "
                  f"openable {len(ths)}")
            print(f"  theta_I^req over openable cells: min {float(ths[0]):.4f}, "
                  f"median {float(ths[len(ths) // 2]):.4f}, max {float(ths[-1]):.4f}")
            inf = theta_i_infimum()
            print(f"  continuous infimum over the hard core: {inf} = {float(inf):.6f}")
            for name, lev in LIT_LEVELS:
                n = sum(1 for t in ths if t <= lev)
                print(f"    {name:58s} {float(lev):.4f}  opens {n:5d} / {hc}"
                      f"   min deficit {float(ths[0] - lev):+.4f}")
            return 0
        ts = Fr(args.theta_smooth)
        cells = hard_core_cells()
        n_open = 0
        ths = []
        for lam, mu in cells:
            th, op = theta_i_req(lam, mu, ts * lam)
            if op:
                ths.append(th)
                n_open += 1
        ths.sort()
        print(f"two-parameter smooth peel, theta_smooth = {ts} = {float(ts):.4f}: "
              f"openable hard-core cells {n_open} / {len(cells)}")
        if ths:
            print(f"  theta_I^req: min {float(ths[0]):.4f}, median {float(ths[len(ths) // 2]):.4f}, "
                  f"max {float(ths[-1]):.4f}")
            for name, lev in LIT_LEVELS:
                n = sum(1 for t in ths if t <= lev)
                print(f"    {name:58s} {float(lev):.4f}  opens {n:5d} / {len(cells)}")
        return 0
    if args.b13:
        far, hc, cnt, _ = b13_scan()
        print(f"B13 far-region scan (96 x 64): far cells {far}, hard-core cells {hc}")
        print(f"  {'scheme':12s} {'pointwise<1':>12s} {'L2<1/2':>9s} {'hc<1':>7s} {'hc<1/2':>8s} "
              f"{'best hc exponent':>17s}")
        for s, c in cnt.items():
            print(f"  {s:12s} {c[0]:12d} {c[1]:9d} {c[2]:7d} {c[3]:8d} "
                  + (f"{float(c[4]):17.4f}" if c[4] is not None else f"{'-':>17s}"))
        return 0
    m, n_, a, v = Fr(args.M), Fr(args.N), Fr(args.A), Fr(args.theta)
    if args.scan_theta:
        lo, hi, steps = Fr(args.scan_theta[0]), Fr(args.scan_theta[1]), int(args.scan_theta[2])
        print(f"scan of log_x|vartheta| with M = x^{float(m)}, N = x^{float(n_)}, A = x^{float(a)}")
        print(f"  {'v':>8s} {'index/MN':>10s} " + " ".join(f"{name[:12]:>13s}" for name, _, _ in BOUNDS))
        for i in range(steps + 1):
            vv = lo + (hi - lo) * Fr(i, steps)
            b = budget(vv, a, m, n_)
            print(f"  {float(vv):8.4f} {float(vv + a - m - n_):10.4f} "
                  + " ".join(f"{float(b[name][1]):13.5f}" if b[name][1] is not None else f"{'-':>13s}"
                             for name, _, _ in BOUNDS))
        print("  (entries are the saving exponents over the l^2 trivial bound; '-' = out of range;")
        print("   DFI has no separate multiplier -- its index is the single integer th*a; DRZ is stated for")
        print("   th = 1 only, so its rows are constant in this scan)")
        return 0
    triv = (a + m + n_) / 2
    print(f"M = x^{float(m)}, N = x^{float(n_)}, A = x^{float(a)}, |vartheta| = x^{float(v)};  "
          f"l^2 trivial bound x^{float(triv):.6f}")
    b = budget(v, a, m, n_)
    for name, cond, _ in BOUNDS:
        t, sav = b[name]
        if t is None:
            print(f"  {name:22s} [{cond:28s}]  out of range")
        else:
            print(f"  {name:22s} [{cond:28s}]  bound x^{float(t):.6f}   saving x^{float(sav):+.6f}"
                  + ("   (worse than trivial)" if sav < 0 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
