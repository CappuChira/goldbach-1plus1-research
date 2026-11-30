#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent recomputation of the finite (certificate) layer of
Conjectures.Cuts.Task20c84ec9385d1d3d93b0cb34 (LinnikSixUnconditional, K=6).

Pure standard library (no numpy).  Reads the Lean source only to *extract data*
(the headShort row list); every number is recomputed from the mathematical
definitions, not copied from Lean.

Definitions recomputed (file:line in lean/Conjectures/Cuts/Task20c84ec9385d1d3d93b0cb34.lean):
  sequence a k          = e(a*2^(k+1)/d)                              (:12278)
  periodAverage hcop a  = (1/t) * sum_{k<t} sequence a k, t=ord_d(2)  (:12294)
  oddOrbitLimit q a     = periodAverage (a : ZMod q)   (q odd)        (:22676)
  cubic z               = 1.5621 z^3 - 0.3878 z^2 - 0.1355 z
                          - 0.0388 conj(z)                            (:14408)
  modulusBinaryGram q   = sum_{a in (Z/q)*} |z_q(a)|^2 / phi(q)^2     (:22783)
  modulusCubicGram q    = sum_{a in (Z/q)*} |cubic z_q(a)|^2 / phi(q)^2 (:22786)
  dualModuli            = {3,5,7,15,31}                               (:28016)
  dualIndex (q,a)       = (3255/q)*a  in ZMod 3255                    (:28020)
  dualCoefficient k     = mixedResidueCoefficient 0 k on the support  (:28026)
                        = (c_3255(k)/phi(3255)) * cubic(Z_3255(k))
  testSignal A s r      = Re(spec A r + spec A (s-r))                 (:21236)
  spectrum A x          = sum_k A k e(-k x / M)                       (:15010)
  testSignalEnergy A s  = (sum_r testSignal A s r)^2 / (2M)           (:27860)

Checks:
  C1  paper cross-check: A_11(q),A_22(q),A_33(q) for q=3,5,7,15,31 vs Li-Liu Table 3
  C2  paper cross-check: v^T A_* v with v=(-1/16,-1/4,1) vs 54590609909/2799360000000
  C3  certificate_Gram_bounds.1 : sum_{q in K} modulusBinaryGram q >= 265661292999/1e12
  C4  certificate_Gram_bounds.2 : sum_{q in K\D} modulusCubicGram q <= 2407966216/1e12
  C5  dualCoefficient_zero, dualCoefficient_conj
  C6  dualCoefficient_l1_bound  : sum_{k!=0} |A k| <= 1
  C7  dualCoefficient_testEnergy_bound :
        2 + sum_{q in D} modulusCubicGram q - 17248/1e6 <= testSignalEnergy A s  (all s)
"""
import cmath
import math
import re
import sys
from fractions import Fraction

LEAN = sys.argv[1] if len(sys.argv) > 1 else "Task20c84ec9385d1d3d93b0cb34.lean"

# ---------------------------------------------------------------- Lean data
src = open(LEAN, encoding="utf-8", errors="replace").read()
rows = re.findall(r"⟨(\d+),\s*(\d+),\s*\[([0-9,\s]*)\]\s*⟩", src)
head = []
for m, p, pf in rows:
    primes = [int(x) for x in pf.split(",") if x.strip()]
    head.append((int(m), int(p), primes))
# dedupe, keep first occurrence (headShort is a concatenation of 20 parts)
seen = set()
head_rows = []
for r in head:
    if r[0] not in seen:
        seen.add(r[0])
        head_rows.append(r)
K_MODULI = sorted(seen)
D_MODULI = [3, 5, 7, 15, 31]
print(f"[data] headShort rows parsed: {len(head)} (distinct moduli {len(K_MODULI)}), "
      f"max modulus {max(K_MODULI)}")
print(f"[data] certificateModuli K = {K_MODULI}")

# ------------------------------------------------------------ arithmetic
def phi(n):
    r = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            r -= r // p
        p += 1
    if x > 1:
        r -= r // x
    return r


def ord2(q):
    """multiplicative order of 2 mod q (q odd)."""
    t = 1
    x = 2 % q
    while x != 1:
        x = (x * 2) % q
        t += 1
        if t > q:
            raise ValueError("2 not invertible")
    return t


def zq(q, a):
    """periodAverage over one period: (1/t) sum_{k<t} exp(2 pi i a 2^(k+1)/q)."""
    t = ord2(q)
    s = 0j
    for k in range(t):
        s += cmath.exp(2j * math.pi * (a * pow(2, k + 1, q) % q) / q)
    return s / t


def cubic_f(z):
    return (1.5621 * z ** 3 - 0.3878 * z ** 2 - 0.1355 * z - 0.0388 * z.conjugate())


def grams(q):
    """(A11(q), A22(q), A33(q), modulusBinaryGram, modulusCubicGram) for odd squarefree q."""
    ph = phi(q)
    a11 = a22 = a33 = 0.0
    bin_g = cub_g = 0.0
    for a in range(q):
        if math.gcd(a, q) != 1:
            continue
        z = zq(q, a)
        a11 += abs(z) ** 2
        a22 += abs(z) ** 4
        a33 += abs(z) ** 6
        bin_g += abs(z) ** 2
        cub_g += abs(cubic_f(z)) ** 2
    return (a11 / ph ** 2, a22 / ph ** 2, a33 / ph ** 2, bin_g / ph ** 2, cub_g / ph ** 2)


# --------------------------------------------------------------- C1 / C2
PAPER_T3 = {  # q: (A11, A22, A33) exact rationals, Li-Liu Table 3
    3: (Fraction(1, 8), Fraction(1, 32), Fraction(1, 128)),
    5: (Fraction(1, 64), Fraction(1, 1024), Fraction(1, 16384)),
    7: (Fraction(1, 27), Fraction(2, 243), Fraction(4, 2187)),
    15: (Fraction(1, 32), Fraction(1, 128), Fraction(1, 512)),
    31: (Fraction(13, 2250), Fraction(77, 56250), Fraction(499, 1406250)),
}
PAPER_VTA = {  # q: v^T A(q) v with v = (-1/16,-1/4,1)
    3: Fraction(25, 2048), 5: Fraction(1, 16384), 7: Fraction(2101, 559872),
    15: Fraction(25, 8192), 31: Fraction(154309, 360000000),
}

print("\n=== C1: paper Table 3 cross-check (A_ii(q), q in {3,5,7,15,31}) ===")
ok_c1 = True
G = {}
for q in D_MODULI:
    a11, a22, a33, bg, cg = grams(q)
    G[q] = (bg, cg)
    exp = PAPER_T3[q]
    got = (a11, a22, a33)
    err = max(abs(got[i] - float(exp[i])) for i in range(3))
    flag = "OK " if err < 1e-12 else "FAIL"
    ok_c1 &= err < 1e-12
    print(f"  q={q:>2}: A11={a11:.15f} ({exp[0]})  A22={a22:.15f} ({exp[1]})  "
          f"A33={a33:.15f} ({exp[2]})  maxerr={err:.2e} {flag}")
print("C1", "PASS" if ok_c1 else "FAIL")

print("\n=== C2: paper v^T A_* v cross-check (v = (-1/16,-1/4,1)) ===")
# v^T A(q) v = (1/phi^2) sum_a |sum_i v_i z^i|^2 with v = (-b,-a,1), b=1/16, a=1/4
v = (Fraction(-1, 16), Fraction(-1, 4), Fraction(1))
tot = 0.0
for q in D_MODULI:
    ph = phi(q)
    s = 0.0
    for a in range(q):
        if math.gcd(a, q) != 1:
            continue
        z = zq(q, a)
        w = float(v[0]) * z + float(v[1]) * z * z + float(v[2]) * z ** 3
        s += abs(w) ** 2
    s /= ph ** 2
    e = float(PAPER_VTA[q])
    tot += s
    print(f"  q={q:>2}: v^TA(q)v = {s:.15f}  paper {PAPER_VTA[q]} = {e:.15f}  "
          f"err={abs(s-e):.2e}")
paper_total = Fraction(54590609909, 2799360000000)
print(f"  sum = {tot:.18f}")
print(f"  paper v^T A_* v = 54590609909/2799360000000 = {float(paper_total):.18f}  "
      f"err={abs(tot-float(paper_total)):.2e}")
print(f"  sum < 1/50 ? {tot < 1/50}  (1/50 = {1/50})")
print("C2", "PASS" if abs(tot - float(paper_total)) < 1e-12 else "FAIL")

# --------------------------------------------------------------- C3 / C4
print("\n=== C3/C4: certificate_Gram_bounds (K = certificateModuli) ===")
sum_bin = 0.0
sum_cub_out = 0.0
per_q = []
for q in K_MODULI:
    if q in (1,):
        continue
    # sanity: rows must be valid (odd squarefree, period = ord_q(2), primeFactors)
    mrow = [r for r in head_rows if r[0] == q][0]
    prod = 1
    for p in mrow[2]:
        prod *= p
    assert prod == q, (q, mrow)
    assert ord2(q) == mrow[1], (q, mrow, ord2(q))
    assert q % 2 == 1 and len(set(mrow[2])) == len(mrow[2]), (q, mrow)
    a11, a22, a33, bg, cg = grams(q)
    sum_bin += bg
    if q not in D_MODULI:
        sum_cub_out += cg
    per_q.append((q, bg, cg))
lb = Fraction(265661292999, 1000000000000)
ub = Fraction(2407966216, 1000000000000)
print(f"  sum_{{q in K}} modulusBinaryGram q      = {sum_bin:.18f}")
print(f"  Lean hypothesis  >= {float(lb):.18f}   -> {'PASS' if sum_bin >= float(lb) else 'FAIL'}"
      f"  (margin {sum_bin - float(lb):+.3e})")
print(f"  sum_{{q in K\\D}} modulusCubicGram q     = {sum_cub_out:.18f}")
print(f"  Lean hypothesis  <= {float(ub):.18f}   -> {'PASS' if sum_cub_out <= float(ub) else 'FAIL'}"
      f"  (margin {float(ub) - sum_cub_out:+.3e})")
print("  top-8 moduli by modulusCubicGram (outside D):")
for q, bg, cg in sorted([t for t in per_q if t[0] not in D_MODULI], key=lambda t: -t[2])[:8]:
    print(f"    q={q:>4}  binGram={bg:.12f}  cubicGram={cg:.12f}")
print("  D moduli:")
for q in D_MODULI:
    bg, cg = G[q]
    print(f"    q={q:>4}  binGram={bg:.12f}  cubicGram={cg:.12f}")
print("C3", "PASS" if sum_bin >= float(lb) else "FAIL")
print("C4", "PASS" if sum_cub_out <= float(ub) else "FAIL")

# ------------------------------------------------------- C5/C6/C7 dual test
print("\n=== C5/C6/C7: dual certificate on ZMod 3255 ===")
M = 3255
phM = phi(M)
tM = ord2(M)
print(f"  M={M} phi={phM} ord_M(2)={tM}")
support = {}
for q in D_MODULI:
    for a in range(q):
        if math.gcd(a, q) != 1:
            continue
        k = ((M // q) * a) % M
        support[k] = (q, a)
print(f"  |dualSupport| = {len(support)} (expected {sum(phi(q) for q in D_MODULI)})")


def ramanujan_over_phi(k):
    """c_M(k)/phi(M) for M squarefree."""
    g = math.gcd(M, k)
    r = M // g
    # c_M(k) = mu(r) * phi(M)/phi(r)
    mu = 1
    x = r
    p = 2
    cnt = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            cnt += 1
            if x % p == 0:
                return Fraction(0)
        p += 1
    if x > 1:
        cnt += 1
    mu = -1 if cnt % 2 else 1
    return Fraction(mu, phi(r))


def Zfull(k):
    s = 0j
    for j in range(tM):
        s += cmath.exp(2j * math.pi * ((k * pow(2, j + 1, M)) % M) / M)
    return s / tM


A = [0j] * M
for k in range(M):
    if k == 0 or k in support:
        A[k] = complex(float(ramanujan_over_phi(k))) * cubic_f(Zfull(k))
# C5
print(f"  A(0) = {A[0]!r}  -> {'PASS' if abs(A[0]-1) < 1e-12 else 'FAIL'}")
maxasym = max(abs(A[(-k) % M] - A[k].conjugate()) for k in range(M))
print(f"  max_k |A(-k) - conj A(k)| = {maxasym:.2e} -> {'PASS' if maxasym < 1e-12 else 'FAIL'}")
# C6
l1 = sum(abs(A[k]) for k in range(1, M))
print(f"  sum_{{k!=0}} |A k| = {l1:.18f}  <= 1 ? {'PASS' if l1 <= 1 else 'FAIL'} (margin {1-l1:+.3e})")
# cross-check against the row formula |A(dualIndex(q,a))| = |cubic z_q(a)|/phi(q)
maxrow = 0.0
for k, (q, a) in support.items():
    exp = abs(cubic_f(zq(q, a))) / phi(q)
    maxrow = max(maxrow, abs(abs(A[k]) - exp))
print(f"  row-formula cross-check max |‖A‖ - ‖cubic z_q(a)‖/phi(q)| = {maxrow:.2e}")
# spectrum via direct DFT
spec = [0j] * M
for x in range(M):
    s = 0j
    for k in range(M):
        if A[k] != 0:
            s += A[k] * cmath.exp(-2j * math.pi * ((k * x) % M) / M)
    spec[x] = s
# testSignalEnergy
target = 2 + sum(G[q][1] for q in D_MODULI) - 17248 / 1000000
worst = None
emin = None
for s in range(M):
    tot_s = 0.0
    for r in range(M):
        ts = (spec[r] + spec[(s - r) % M]).real
        tot_s += ts * ts
    e = tot_s / (2 * M)
    if emin is None or e < emin:
        emin = e
        worst = s
print(f"  min_s testSignalEnergy = {emin:.18f} at s={worst}")
print(f"  Lean target 2 + sum_D cubicGram - 17248/1e6 = {target:.18f}")
print(f"  margin = {emin - target:+.6e} -> {'PASS' if emin >= target else 'FAIL'}")
print("C5 PASS" if maxasym < 1e-12 and abs(A[0] - 1) < 1e-12 else "C5 FAIL")
print("C6", "PASS" if l1 <= 1 else "FAIL")
print("C7", "PASS" if emin >= target else "FAIL")
