#!/usr/bin/env python3
"""
Wave 5B audit probe: does the B-bit scaled-int Fejer-3 transfer automaton really upper-bound
the MGF  E_theta[ exp( t * sum_{m=1}^{L} w_m cos(2 pi 2^m theta - phi) ) ]  that the Markov /
layer-cake step needs?  (The layer-cake step is:  meas{ alpha : Re(e^{-i phi} G~_L(alpha)) > c L_eff }
<= e^{-t c L_eff} * E[exp(t ...)] .)

The DP uses (a) cos_up[j] = sup of cos over the 2^{-B}-bin, (b) uniform initial state, (c) a final
factor 2 (`tot_fin *= 2` / `u = [2*x ...]`) that is nowhere explained.  This probe recomputes the
true MGF by brute-force quadrature for the pure (non-dyadic) branch and checks J_DP >= MGF.

Run: python -I automaton_probe.py <path-to-certify_linnik_r.py>
"""
import sys
import math
import importlib.util
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING

path = sys.argv[1]
spec = importlib.util.spec_from_file_location("clr", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

const = m.AnalyticConstants()
B = 8
L_min, L_pure, L_tail = 10, 14, 20
J_dyad, J_pure, CW = m.build_fejer3_transfer_sweep_int(const, B=B, L_min=L_min, L_pure=L_pure,
                                                      L_tail=L_tail, K0_dyad=36, M_run_dyad=35)

print(f"B = {B}; pure branch L in [{L_pure}, {L_tail - 1}]")
print("dir key 0 = (1,0,1) -> phi = 0")
key = 0
p, q, r = m.PYTH_HALF[key]
assert (p, q) == (1, 0)
phi = 0.0
NTH = 1 << 16
for L in range(L_pure, L_tail):
    Leff = L - 2
    w = [1.0] * L
    w[0] = w[-1] = 1.0 / 3.0
    w[1] = w[-2] = 2.0 / 3.0
    row = {t: lnJ for t, lnJ in J_pure[L][key]}
    for tD, lnJ in sorted(row.items()):
        t = float(tD)
        # alignment A: step m (weight w[m-1]) multiplies cos(2 pi 2^{m-1} theta)
        accA = 0.0
        accB = 0.0
        for i in range(NTH):
            th = (i + 0.5) / NTH
            sA = 0.0
            sB = 0.0
            ph = th
            for mm in range(1, L + 1):
                # alignment A: step m carries phase 2^{m-1} theta ; alignment B: 2^m theta
                sA += w[mm - 1] * math.cos(2 * math.pi * ph - phi)
                ph = (2.0 * ph) % 1.0
                sB += w[mm - 1] * math.cos(2 * math.pi * ph - phi)
            accA += math.exp(t * sA)
            accB += math.exp(t * sB)
        mgfA = accA / NTH
        mgfB = accB / NTH
        Jdp = math.exp(float(lnJ))
        okA = Jdp >= mgfA
        okB = Jdp >= mgfB
        print(f"  L={L:3d} t={t:5.2f}: J_DP={Jdp:12.5f}  MGF(align A)={mgfA:12.5f} ({'OK' if okA else 'FAIL'})"
              f"  MGF(align B)={mgfB:12.5f} ({'OK' if okB else 'FAIL'})  ratio A={Jdp/mgfA:6.3f} B={Jdp/mgfB:6.3f}")
