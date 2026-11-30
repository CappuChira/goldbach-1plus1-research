#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emit_markers.py -- print the marker tables of `SignedSieve/Defs.lean` and the numbers quoted
in the library, straight from the Wave 8C lab (`research_hub/tools/signed_divisor_sieve_lab.py`).

The Lean library does NOT trust this script: `SignedSieve/Cert.lean` re-derives the Möbius and
Liouville tables from scratch (`mu`, `liou`), checks the unsigned twin against the GPY-1 table
and checks the dyadic marker `lamD` against its own integer definition `Nat.log 2 (8^1024/d^1024)`.
This script only documents where the numbers come from.

    python -I tools/emit_markers.py            # marker tables
    python -I tools/emit_markers.py --check    # also re-check the decide witnesses in Python
"""
import argparse
import math
import os
import sys

HUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(HUB, "tools"))
import signed_divisor_sieve_lab as S  # noqa: E402

R = 8
L = 840
SIG_P, SIG_Q = 357500000, 14515587609          # K2 threshold sigma_2* = P/Q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    mu, lio, om, primes, isp = S.tables(4000)
    print("R = %d,  L = lcm(1..R) = %d" % (R, S.lcm_range(R)))
    for name in S.MARKERS:
        print("  %-10s %s" % (name, S.marker(name, R, mu)))
    lamd = [mu[d] * int(1024 * math.log2(R / d)) if d else 0 for d in range(R + 1)]
    print("  %-10s %s   (mu(d) * floor(1024 log2(8/d)))" % ("lamD", lamd))

    # band products and prices (exact divisor sums)
    w = {name: S.slot_weight(S.marker(name, R, mu), R, R * R) for name in S.MARKERS}
    band = []
    for p in primes:
        for q in primes:
            if p <= q <= R and p * q > R and p >= 2:
                band.append(p * q)
    print("band products:", band)
    for name in S.MARKERS:
        s2 = sum(w[name][x] ** 2 for x in band)
        s1 = sum(w[name][x] for x in band)
        wp = S.marker(name, R, mu)[1]
        print("  %-10s s2 = %d  s1 = %d  price_l2 = %.6f  signed = %+.6f  price/sigma2* = %.2f"
              % (name, s2, s1, math.sqrt(s2 / len(band)) / wp, s1 / len(band) / wp,
                 math.sqrt(s2 / len(band)) / wp / (SIG_P / SIG_Q)))
    if not args.check:
        return 0
    ok = True
    lam = S.marker("mobius", R, mu)
    wm = S.slot_weight(lam, R, 200)
    neg = [n for n in range(1, 49) if S.brute_two_slot(wm, n) < 0]
    ok &= len(neg) == 17
    ok &= [S.brute_two_slot(wm, n) for n in (16, 22, 46)] == [-2, -1, -3]
    ok &= (wm[70], wm[105], wm[30], wm[42]) == (-2, -2, -1, -1)
    small = [p for p in primes if p <= R]
    F = S.goldbach_primes(22, small, 2, R, isp)
    ws = list(wm)
    for p in F:
        for m in range(p, 49, p):
            ws[m] -= 2 * lam[p]
    ok &= F == [3, 5] and S.brute_two_slot(ws, 22) == 19
    g = S.marker("gpy1", R, mu)
    wg = S.slot_weight(g, R, 200)
    win = list(range(4, 49, 2))
    sumW = sumS = 0
    for n in win:
        Fn = S.goldbach_primes(n, small, 2, R, isp)
        wn = list(wg)
        for p in Fn:
            for m in range(p, 49, p):
                wn[m] -= 2 * g[p]
        sumW += S.brute_two_slot(wg, n)
        sumS += S.brute_two_slot(wn, n) - S.brute_two_slot(wg, n)
    ok &= (sumW, sumS) == (888192147, 750206588)
    w16 = S.brute_two_slot(wg, 16)
    ws16 = list(wg)
    for p in S.goldbach_primes(16, small, 2, R, isp):
        for m in range(p, 49, p):
            ws16[m] -= 2 * g[p]
    s16 = S.brute_two_slot(ws16, 16) - w16
    ok &= (w16, s16) == (20353016, 40930824)
    ok &= 100 * sumS < 85 * sumW and s16 > 2 * w16
    ok &= s16 * sumW * 100 > 238 * w16 * sumS
    print("python re-check of the decide witnesses:", "OK" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
