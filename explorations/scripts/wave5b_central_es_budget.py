#!/usr/bin/env python3
"""
Wave 5B / part (b): can the certify_linnik_r.py engine (Fejer-3 sibling machinery) be
transferred to the Wave-3 CENTRAL Goldbach exceptional-set fourth-moment route (T2-L2/L3)?

This script does NOT modify the upstream certifier; it imports it read-only and re-uses
  * _certify_mellin_sin2_restricted  -- rigorous outward upper bounds on the Mellin moments
        M0 = int g_d(u) u^{-1/2} du,  M1 = int |g_d'(u)| u^{1/2} du,  M2 = int |g_d''(u)| u^{3/2} du
    of g_d(u) = sin^2(pi u) sin^2(pi (u+d)) supported on [0, 1-d], uniformly for d in [0, c_bridge];
  * exact_Czero_mellin_sin2        -- the zero-sum constant  C_0(q) = sum_rho |M_w(rho)|  for the
        weight w = sin^2(pi t/N) (unconditional BMOR / Amberger zero counting);
  * the exact nonnegativity identity rho_N(beta) = M_w(beta)^2 e(-N beta) / E_2 >= 0.

For the CENTRAL block I_j = [X r^{j+1}/3, 2 X r^j/3] (r in [1,2)) the relative shift between the
two sin^2 factors is d = 1 - r/2 in (0, 1/2], i.e. the upstream restricted-delta range
[0, 101/800] is TOO SMALL: we must extend it to [0, 1/2].  We compute the resulting constants
and the GRH budget  |E_c cap block| <= C_1^2 * (3/8) / c^2 * (log X)^5  for the fourth-moment route.

Run:  python -I central_es_budget.py <path-to-certify_linnik_r.py>
"""
import sys
import importlib.util
from fractions import Fraction
from decimal import Decimal

path = sys.argv[1]
spec = importlib.util.spec_from_file_location("clr", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

fmt = m.fmt_ceil
const = m.AnalyticConstants()

print("=== (b1) restricted-delta Mellin moments M0,M1,M2 of g_d(u)=sin^2(pi u) sin^2(pi(u+d)) ===")
print("    upstream certified range: d in [0, 101/800]  (bridge alignment c = 101/800)")
print("    central block needs:      d = 1 - r/2 in (0, 1/2]  (r in [1,2))")
rows = []
for c in [Fraction(0), Fraction(101, 800), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5), Fraction(1, 2)]:
    M0, M1, M2 = const._certify_mellin_sin2_restricted(c)
    rows.append((c, M0, M1, M2))
    print(f"  d <= {str(c):>10}:  M0 <= {fmt(M0, 6)}   M1 <= {fmt(M1, 6)}   M2 <= {fmt(M2, 6)}")

print()
print("=== (b2) zero-sum constant C_0(q) = sum_rho |M_w(rho)| for w = sin^2(pi t/N) ===")
print("    (unconditional BMOR 2021 + Amberger 2026 route; NOT needed under GRH)")
for q in ["1e4", "1e6", "1e8", "1e10", "1e12"]:
    c0 = m.exact_Czero_mellin_sin2(const, Decimal(q))
    print(f"  q = {q:>5}:  C_0 <= {fmt(c0, 6)}")

print()
print("=== (b3) GRH budget for the central fourth-moment route (T2-L2 + T2-L3 under GRH) ===")
print("  Weight on the block: w_j(n) = sin^2(pi (n-a)/(b-a)) 1_{[a,b]},  E_2 = (3/8)(b-a).")
print("  Exact identity (the transferable 'zero boundary loss' device, cf. Fejer/Visio Thm 1B):")
print("      rho_j(beta) := M_{w_j}(beta)^2 e(-(a+b) beta) / E_2  >= 0  is a probability density,")
print("      E_{rho_j}[|e(beta) - 1|^2] = (4/3) sin^2(pi/(b-a)) <= 4 pi^2 / (3 (b-a)^2).")
print("  Major arcs Q = X^{1/2-eps} under GRH  psi(x;q,a) = x/phi(q) + O(C_1 x^{1/2} log^2(qx)):")
print("      cross error  <= 2 C_1 X^{1/2} log^2 X * sum_{q<=Q} |c_q(n)|/phi(q)^2 * int|M_w|")
print("                   <= 2 C_1 X^{1/2} log^3 X * (int|M_w| / (b-a))          [sum 1/phi(q) << log Q]")
print("      quad  error  <= 2 Q C_1^2 log^4 X * sum_{q} 1/(q phi(q))  << C_1^2 X^{1/2-eps} log^4 X")
print("      => T2-L2 holds under GRH with main term  >= (2 C_2 - O(1/Q)) * E_2 * (1 - O(1/Q)),")
print("         since the error is o(X) while E_2 ~ (3/8)(b-a) ~ X/8.")
print("  Minor arcs (GRH + smooth weight), CORRECTED error term: on alpha = a/q + beta the character")
print("  expansion gives  S_w = (mu(q)/phi(q)) M_w(beta) + (1/phi(q)) sum_chi tau(chi_bar) chi(a) E_chi,")
print("  |E_chi| <= C_1 X^{1/2} log^2 X (1 + |beta| X)^{1/2}, |tau(chi)| <= q^{1/2}; with q <= Q and")
print("  Dirichlet |beta| <= 1/(q X^{1/2}) this is  <= C_1 X^{1/2} log^2 X * q^{1/2} * (X^{1/2}/q)^{1/2}")
print("      =>  U := sup_m |S_{w_j}|  <=  C_1 X^{3/4} log^2 X   (NOT X^{1/2}: the q^{1/2} and |beta|X factors")
print("          are exactly what the classical GRH minor-arc bound X^{3/4+eps} encodes).")
print("      T2-L3:  int_m |S_{w_j}|^4 <= U^2 * int |S_{w_j}|^2 <= C_1^2 X^{3/2} log^4 X * (3/8)(b-a) log X")
print("      T2-L4:  |E_c cap block| <= C_1^2 X^{3/2} (3/8)(b-a) log^5 X / (c (b-a))^2")
print("                          = (3 C_1^2 / (8 c^2)) * X^{1/2} * (log X)^5 * (X/(3(b-a)))")
C2 = const.C2_dn
for C1 in [Decimal("8.0"), Decimal("6.7814")]:
    # c = 2*C2 * (3/8)^2 * 1/2  (main term constant: singular series * E_2 weight * central overlap 1/2)
    c_main = m.floor_mul(m.floor_mul(m.floor_mul(Decimal(2), C2), m.frac_floor(Fraction(9, 64))), m.frac_floor(Fraction(1, 2)))
    k = m.ceil_div(m.ceil_mul(m.frac_ceil(Fraction(3, 8)), m.ceil_mul(C1, C1)), m.floor_mul(c_main, c_main))
    print(f"  C_1 = {C1}:  c_main = 2 C_2 (3/8)^2 /2 >= {fmt(c_main, 6)}   =>   |E_c cap block| <= {fmt(k, 1)} * X^(1/2) * (log X)^5")
print("  PRIOR ART (gate): the same conclusion is classical under GRH -- E(X) << X^{1/2} log^3 X (Goldston;")
print("  Hardy-Littlewood X^{1/2+eps}); the fourth-moment route itself is Li-Liu arXiv:2610.26756")
print("  (quasi-RH: E_+-(N) << N^{1/2} (log N)^100).  => NO headroom: this is a reproduction, not a new bound.")
print()
print("=== (b4) where the Fejer-3 LACUNARY disc kernel does NOT transfer ===")
print("  G~_L(alpha) = (1/(L-2)) sum_{m<=L-2} F_3(2^m alpha) is a convex combination of F_3 evaluated on")
print("  the LACUNARY orbit 2^m alpha.  The central exceptional-set generating function is the prime sum")
print("  S_j(alpha) = sum_{p in I_j} log p e(p alpha): no lacunary orbit, no disc D_{1/5} to exploit.")
print("  => fejer3_universal_disk itself has NO direct purchase on T2-L2/L3; what transfers is the")
print("     sin^2 self-convolution weight (exact rho_j >= 0) and the restricted-delta Mellin engine above.")
