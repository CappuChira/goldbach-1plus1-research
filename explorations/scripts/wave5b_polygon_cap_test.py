#!/usr/bin/env python3
"""
Wave 5B audit probe: latent soundness hole in polygon_max_Q_and_R2_rigorous.

The 28-direction polygon K(c) = cap_m { z : u_m . z <= c_m } is built from the square
[-1,1]^2 by clipping.  With c_m = 1 for all m it is the 28-gon CIRCUMSCRIBING the unit
disc, whose vertices sit at radius sec(pi/28) = 1.00629... > 1.  The routine then bounds
|Q(z)| = |z|^{K-2-d} |(z-1/5)/(4/5)|^d on each edge by  min(1, max|z|^2)^{p} * min(1, max|(z-1/5)/(4/5)|^2)^{d},
i.e. it SILENTLY CAPS the two convex factors at 1.  On the parts of the polygon outside the
unit disc that cap is an UNDER-estimate, so H is not an upper bound for max_K |Q| there.
The shipped K=12 certificate never triggers the cap (c_m <= xmax <= 0.99, see K12_diag_out.txt),
but the code contains no assertion protecting the invariant.

This probe demonstrates the failure mode with c_m = 1 (which the code itself allows:
`if best_c > Decimal(1): best_c = Decimal(1)` and `if num_c > 100000: num_c = 100000`).

Run: python -I polygon_cap_test.py <path-to-certify_linnik_r.py>
"""
import sys
import importlib.util
from fractions import Fraction as F
from decimal import Decimal

path = sys.argv[1]
spec = importlib.util.spec_from_file_location("clr", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

K, d = 12, 9
for cval in [F(1), F(995, 1000), F(99, 100)]:
    verts = m.exact_rational_polygon_vertices_28([cval] * 28)
    H_code, R2_code = m.polygon_max_Q_and_R2_rigorous(verts, K, d, n_sub=24)
    # brute-force true max |Q| over the polygon boundary (dense sampling of every edge)
    p_exp = K - 2 - d
    best = 0.0
    n = len(verts)
    for i in range(n):
        x1, y1 = verts[i]
        x2, y2 = verts[(i + 1) % n]
        for s in range(0, 4001):
            u = s / 4000.0
            x = float(x1) + u * (float(x2) - float(x1))
            y = float(y1) + u * (float(y2) - float(y1))
            q = (x * x + y * y) ** (p_exp / 2.0) * (((x - 0.2) ** 2 + y * y) / 0.64) ** (d / 2.0)
            best = max(best, q)
    r2max = max(float(x * x + y * y) for x, y in verts)
    print(f"c_m = {str(cval):>6}: code H = {H_code}  | brute max_K |Q| = {best:.8f}  "
          f"| code R2 = {R2_code}  vertex |z|^2 = {r2max:.8f}  "
          f"| {'OK' if float(H_code) >= best - 1e-9 else '*** UNDER-ESTIMATE (cap invalid) ***'}")
