#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave5a_zhu_budget.py -- map the Zhu (Zenodo 24653682) 1+a programme onto the
Track A fixed-budget model and extract the structural ceilings of the
Zhu-Chan switching architecture.

Pure standard library.  The Track A certified enclosures (t3, cost, bisection)
are imported from research_hub/tools/parity_auditor.py (Wave 4B tool); every
other number is an exact rational taken from the preprint (Table 1, eqs.
(physical-k), (matched-d), Props. medium-ceiling / first-ceiling) or derived
here by exact rational arithmetic.

Usage:  python wave5a_zhu_budget.py
"""
import importlib.util
import os
import sys
from fractions import Fraction as Fr
from math import log, exp

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "tools", "parity_auditor.py"))
_spec = importlib.util.spec_from_file_location("parity_auditor", TOOLS)
pa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pa)


def kappa(b):
    """u = log r / log t  for r = t^b  ->  kappa(b) = b/(1+b)."""
    return Fr(b) / (1 + Fr(b))


def track_a_cost(b):
    """Track A marginal cost 4 (t3(kappa(b)) - t3(3/7)), certified enclosure."""
    return pa.li_liu_cost(kappa(b))


def track_a_astar(phi):
    lo, hi = Fr(1001, 1000), Fr(2)
    for _ in range(60):
        mid = (lo + hi) / 2
        if phi - track_a_cost(mid - 1)[1] > 0:
            hi = mid
        else:
            lo = mid
    return lo


def log_lo(b, terms=80):
    """directed lower bound for log(b), 0<b<1, by the atanh series"""
    b = Fr(b)
    y = (b - 1) / (b + 1)
    y2 = y * y
    power = y
    partial = Fr(0)
    for j in range(terms):
        partial += power / (2 * j + 1)
        power *= y2
    return 2 * partial - 2 * abs(power) / ((2 * terms + 1) * (1 - y2))


def main():
    print("=" * 100)
    print("wave5a_zhu_budget.py -- Zhu (Zenodo 24653682) 1+a vs Track A fixed-budget model")
    print("=" * 100)

    # ------------------------------------------------------------------ Track A
    phi = Fr(14488, 100000)            # SolveAtHome #6272 budget, Track A record
    a_star = track_a_astar(phi)
    print("\n[1] Track A model  cost(b) = 4 (t3(kappa(b)) - t3(3/7)),  budget phi = 0.14488")
    print(f"    a* (bisection, certified)            = {float(a_star):.12f}   (Track A record 1.742262)")
    print(f"    cost at b = 3/4 (a = 1.75)           = {float(track_a_cost(Fr(3, 4))[1]):.12f}")
    for a in ("1.9", "1.8776", "1.748622", "1.743866", "1.73577970734211833971",
              "1.73326899952808830172", "1.73307428661835795213", "1.73", "1.5", "1.1"):
        a = Fr(a)
        b = a - 1
        c = track_a_cost(b)
        print(f"    a = {str(a):24s} b = {float(b):.10f}  Track A cost = {float(c[0]):.9f}"
              f"   phi/cost = {float(phi / c[1]):.6f}")

    # ------------------------------------------------- Zhu's own budget language
    # m(b) = d + k log b ;  a* = 1 + exp(-d/k).  d, k from Table 1 / eqs.
    rows = [
        ("Trimmed Wu sieve + Maynard", Fr("1.8776"), Fr("0.99247114"), None),
        ("Reduced switched tree", Fr("1.748622"), Fr("1.95738554941"), None),
        ("Rank changes", Fr("1.743866"), Fr("2.00047323346"), None),
        ("Joint estimates at K_r", Fr("1.73577970734211833971"), Fr("2.07436877741"),
         Fr("6.76076607655016121")),
        ("Final estimates at K_r", Fr("1.73326899952808830172"), Fr("2.09747805168"),
         Fr("6.76076607655016121")),
        ("Final estimates at k", Fr("1.73307428661835795213"), Fr("2.09835705480"),
         Fr(675781447950082997837, 10 ** 20)),
    ]
    print("\n[2] Zhu-Chan budget language  m(b) = d + k log b, zero at a* = 1 + exp(-d/k)")
    print("    (d = lower coefficient of D_{1,2}/H_N;  k = general upper price, units of H_N;")
    print("     constant level 1/2 corresponds to k = 8, i.e. price 4/T with T the modulus level)")
    print(f"    {'step':34s} {'a':>24s} {'d':>16s} {'k implied':>16s} {'k printed':>16s} {'T_eff=4/k':>10s}")
    for name, a, d, k in rows:
        b = a - 1
        lb = log_lo(b)                      # log b <= 0
        k_imp = d / (-lb)                   # d + k log b = 0
        kp = f"{float(k):.12f}" if k is not None else "-"
        print(f"    {name:34s} {str(a):>24s} {float(d):16.11f} {float(k_imp):16.12f} {kp:>16s}"
              f" {float(4 / k_imp):10.6f}")

    # exact terminal data, eq. (matched-d):  d_m = (10^30 R0 + R1)/(1073741824 10^52)
    R0 = 22530937314246640995447062449100
    R1 = 376396661274257345242499351009
    d_m = Fr(10 ** 30 * R0 + R1, 1073741824 * 10 ** 52)
    k_fin = Fr(675781447950082997837, 10 ** 20)
    K_r = Fr("6.76076607655016121")
    print(f"\n    check of the terminal identity: d_m + k log b at b = 0.73307428661835795213")
    b = Fr("0.73307428661835795213")
    print(f"      d_m = {d_m}")
    print(f"      k   = {k_fin}")
    print(f"      10^20 (d_m + k log_lo(b)) = {float(10 ** 20 * (d_m + k_fin * log_lo(b))):.9f}"
          f"   (paper: -3.389294 at b - 1e-20, +5.829164 at b)")
    a_zero = 1 + exp(-float(d_m / k_fin))
    print(f"      1 + exp(-d_m/k) = {a_zero:.20f}   (paper: 1.73307428661835795213)")
    b_lo = Fr("0.73307428661835795212")
    print(f"      10^20 (d_m + k log_lo(b - 1e-20)) = {float(10 ** 20 * (d_m + k_fin * log_lo(b_lo))):.9f}"
          f"   (paper: -3.389294304463..-3.389294304462)")

    # ------------------------------------------------------- structural ceilings
    print("\n[3] Structural ceilings of the Zhu-Chan architecture (Props. medium/first-ceiling)")
    T_point = Fr(153, 256)       # unaveraged medium bound, quoted in Sec. matched
    T_hecke = Fr(233, 384)       # Hecke-moment medium ceiling T_*
    L_first = Fr(1, 4)           # first-prime cutoff supremum
    for name, T in (("pointwise Kim-Sarnak medium (7/32)", T_point),
                    ("Hecke-moment medium T_* (7/64, 23/64)", T_hecke)):
        kmin = 4 / T
        amax = 1 + exp(-float(d_m / kmin))
        print(f"    {name:38s} T = {str(T):>8s} = {float(T):.6f}   price floor 4/T = {float(kmin):.6f}"
              f"   a_max(d_m fixed) = {amax:.6f}")
    print(f"    first-prime cutoff supremum L      = {L_first} = {float(L_first)}")
    print("    => even the most optimistic price (4/T_*) with the achieved d_m leaves a hard wall")
    print("       a_max = 1 + exp(-d_m/(4/T_*)) ~ 1.7274;  a = 1 would need k -> 0 like 1/log(1/b).")

    # ------------------------------------------- what would a = 1.73 / 1.5 require
    print("\n[4] Price cuts required for further exponents (d = d_m fixed)")
    for a in ("1.73", "1.72", "1.7", "1.5", "1.1", "1.01"):
        a = Fr(a)
        b = a - 1
        k_need = d_m / (-log_lo(b))
        print(f"    a = {str(a):6s}  k needed = {float(k_need):12.6f}   cut from k = {float(k_fin):.6f}:"
              f" {float(k_fin - k_need):+.6f}  ({float((k_fin - k_need) / k_fin) * 100:+.3f}%)"
              f"   T_eff needed = {float(4 / k_need):.4f}")
    print("    (paper, Sec. framework-limits: at a = 1.73 a decrease of the general upper coefficient")
    print("     exceeding 0.09024087673 is required -- reproduced above.)")

    # ---------------------------------------------- k log(1/b) divergence at b -> 0
    print("\n[5] Divergence of the subtracted sector as b -> 0 (k fixed at the achieved price)")
    for b in ("0.73307428661835795213", "0.5", "0.1", "0.01", "0.0001"):
        b = Fr(b)
        print(f"    b = {str(b):24s}  k log(1/b) = {float(-k_fin * log_lo(b)):12.6f}"
              f"   margin d_m - k log(1/b) = {float(d_m + k_fin * log_lo(b)):+12.6f}")
    print("\nVERDICT: the Zhu-Chan programme is the same 'lower bound for D_{1,2} minus an upper bound")
    print("for the excluded semiprimes' architecture as Track A; its claimed gain comes from a")
    print("LOWER PRICE (k: 8 -> 6.7578, i.e. effective modulus level 0.5 -> 0.5919) and a LARGER")
    print("unrestricted coefficient (d: 0.9925 -> 2.0984), not from a parity-breaking input.")
    print("Its own structural ceilings (T_* = 233/384, L = 1/4) cap it near a ~ 1.727.")


if __name__ == "__main__":
    main()
