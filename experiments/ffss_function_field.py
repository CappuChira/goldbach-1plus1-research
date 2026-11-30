#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FFSS -- Function-Field Switching Sandbox (Track B, tool TB-2).

Ground-truth testbed for switching-sieve architectures: run the K2-style
one-step Chen switching *exactly* in F_q[t], where

  * every quantity is an exact integer (no analytic input at all),
  * binary Goldbach for polynomials is a theorem in the large-q regime
    (Sawin-Shusterman, Annals 2022, Remark 1.2), the parity barrier being
    removed there by Frobenius / etale cohomology rather than by a sieve,
  * so one can *measure* the realised slack of the switched sums and compare
    it with the slack the architecture needs.

For a monic N of degree n, thresholds dz <= dy (degrees), z = {irreducibles of
degree < dz}, y = {irreducibles of degree < dy}, with n < 3*dy:

  A        = {P monic irreducible, deg P < n : N-P has no irreducible factor of degree < dz}
  U_Q      = #{P in A : Q | N-P}                       (Q mid: dz <= deg Q < dy)
  B        = #{(Q1,Q2,Q3) : dz <= deg Q1 < dy <= deg Q2 <= deg Q3, deg Q1Q2Q3 < n,
                         N - Q1Q2Q3 irreducible}        (exact switched triple sum)
  B_rough  = same with "N - Q1Q2Q3 has no irreducible factor of degree < dy"
  P2       = #{(Q1,Q2) : dz <= deg Q1 <= deg Q2, deg Q1 < dy, deg Q1Q2 < n,
                         N - Q1Q2 irreducible}          (exact switched semiprime sum)
  P2_rough = same with the roughness test

Chen switching identity (u = v = w = 1/2, admissible):

  good_K >= |A| - (1/2) sum_Q U_Q - (1/2) B - (1/2) [P2 if K = 1]

Exact counts give a *valid* lower bound for good_K (an exact finite proof for
that N).  Replacing B, P2 by B_rough, P2_rough is what an upper-bound sieve to
level y can actually see; the ratio

  sigma_B = B_rough / B ,  sigma_2 = P2_rough / P2

is the *realised slack* of the switched sums.  The architecture needs
sigma_2 < sigma_2* = (|A| - (1/2)sum U_Q - (1/2)B) / ((1/2) P2).

Pure standard library, exact integer arithmetic.
"""

import sys
from itertools import product


# --------------------------------------------------------------------------
# F_q[t] arithmetic: coefficient lists, index = degree
# --------------------------------------------------------------------------

def padd(a, b, q):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r[i] = (x + y) % q
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def psub(a, b, q):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r[i] = (x - y) % q
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(a, b, q):
    if not a or not b:
        return [0]
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    r[i + j] = (r[i + j] + x * y) % q
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmod(a, b, q):
    """remainder of a divided by monic b (b[-1] == 1)."""
    r = list(a)
    db = len(b) - 1
    while len(r) - 1 >= db and any(r):
        if r[-1] == 0:
            r.pop()
            continue
        c = r[-1]
        sh = len(r) - 1 - db
        for i in range(db + 1):
            r[sh + i] = (r[sh + i] - c * b[i]) % q
        while len(r) > 1 and r[-1] == 0:
            r.pop()
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pdivmod(a, b, q):
    r = list(a)
    db = len(b) - 1
    out = [0] * max(1, len(a) - db)
    while len(r) - 1 >= db and any(r):
        if r[-1] == 0:
            r.pop()
            continue
        c = r[-1]
        sh = len(r) - 1 - db
        out[sh] = c
        for i in range(db + 1):
            r[sh + i] = (r[sh + i] - c * b[i]) % q
        while len(r) > 1 and r[-1] == 0:
            r.pop()
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return out, r


def monic_polys(q, d):
    """all monic polys of degree exactly d (coefficient lists)."""
    for rest in product(range(q), repeat=d):
        yield list(rest) + [1]


def encode(a, q):
    v = 0
    for i, c in enumerate(a):
        v += c * (q ** i)
    return v


def irreducibles_upto(q, D):
    """monic irreducibles of degree <= D."""
    irr = []
    for d in range(1, D + 1):
        for f in monic_polys(q, d):
            ok = True
            for g in irr:
                if len(g) - 1 > d // 2:
                    break
                if not any(pmod(f, g, q)):
                    ok = False
                    break
            if ok:
                irr.append(f)
    return irr


class Field:
    def __init__(self, q, n, dz, dy):
        self.q, self.n, self.dz, self.dy = q, n, dz, dy
        self.irr = irreducibles_upto(q, n // 2)             # for irreducibility tests
        self.irr_all = irreducibles_upto(q, n - 1)          # primes of degree < n
        self.small = [P for P in self.irr_all if len(P) - 1 < dz]
        self.mid = [P for P in self.irr_all if dz <= len(P) - 1 < dy]
        self.yprimes = [P for P in self.irr_all if len(P) - 1 < dy]
        self.by_deg = {}
        for P in self.irr_all:
            self.by_deg.setdefault(len(P) - 1, []).append(P)
        # per-degree tables for monic polys: index = encode(f) - q^deg
        self.red = {}
        self.rough = {}
        for d in range(1, n + 1):
            r = bytearray(q ** d)
            ro = bytearray(q ** d)
            for P in self.irr:
                e = len(P) - 1
                if e > d // 2:
                    break
                self._mark(P, r, d)
                if e < dy:
                    self._mark(P, ro, d)
            self.red[d] = r
            self.rough[d] = ro

    @staticmethod
    def _monic_index(f, q):
        """(degree, index) of the monic associate of a nonzero polynomial, or None."""
        while f and f[-1] == 0:
            f = f[:-1]
        if not f:
            return None
        d = len(f) - 1
        inv = pow(f[-1], q - 2, q)
        g = [(c * inv) % q for c in f]
        return d, encode(g, q) - q ** d

    def is_irred_poly(self, f):
        t = self._monic_index(f, self.q)
        if t is None or t[0] == 0:
            return False
        return not self.red[t[0]][t[1]]

    def is_rough_poly(self, f):
        t = self._monic_index(f, self.q)
        if t is None:
            return False
        if t[0] == 0:
            return True                      # units have no prime factor
        return not self.rough[t[0]][t[1]]

    def _mark(self, P, table, d):
        """mark every multiple P*M, M monic of degree k = d - deg P, of a monic
        degree-d polynomial (incremental enumeration of M in base q)."""
        q = self.q
        e = len(P) - 1
        k = d - e
        base = q ** d
        Psh = [[0] * j + P for j in range(k + 1)]
        digits = [0] * k
        cur = [0] * k + P
        for _ in range(q ** k):
            table[encode(cur, q) - base] = 1
            i = 0
            while i < k and digits[i] == q - 1:
                i += 1
            if i == k:
                break
            for j in range(i + 1):
                cur = padd(cur, Psh[j], q)
            digits[i] += 1
            for j in range(i):
                digits[j] = 0

    def omega(self, f):
        """number of irreducible factors with multiplicity of a monic f of degree n."""
        q = self.q
        rem = list(f)
        cnt = 0
        for P in self.irr:
            while len(rem) - 1 >= len(P) - 1:
                quo, r = pdivmod(rem, P, q)
                if any(r):
                    break
                rem = quo
                cnt += 1
            if len(rem) == 1 and rem[0] == 1:
                break
        return cnt


def analyse(F, N, verbose=False):
    q, n, dz, dy = F.q, F.n, F.dz, F.dy
    base = q ** n
    idxN = encode(N, q)
    # ---- A ----------------------------------------------------------------
    A = []
    for P in F.irr_all:
        if len(P) - 1 >= n:
            continue
        M = psub(N, P, q)
        ok = True
        for Q in F.small:
            if not any(pmod(M, Q, q)):
                ok = False
                break
        if ok:
            A.append(P)
    small_in_A = sum(1 for P in A if len(P) - 1 < dy)
    good1 = good2 = semi_bad = triple_bad = 0
    for P in A:
        M = psub(N, P, q)
        if F.is_irred_poly(M):
            good1 += 1
            good2 += 1
        else:
            om = F.omega(M)
            if om <= 2:
                good2 += 1
                semi_bad += 1
            else:
                triple_bad += 1
    # ---- U-term -------------------------------------------------------------
    sumU = 0
    for Q in F.mid:
        r = pmod(N, Q, q)
        for P in A:
            if pmod(P, Q, q) == r:
                sumU += 1
    # ---- B (switched triples): Q1 mid, deg Q2, Q3 >= dy, Q2 <= Q3 ------------
    B = B_rough = 0
    for Q1 in F.mid:
        d1 = len(Q1) - 1
        for d2 in range(dy, n):
            for d3 in range(d2, n):
                if d1 + d2 + d3 > n:
                    continue
                L2 = F.by_deg.get(d2, [])
                L3 = F.by_deg.get(d3, [])
                for i2, Q2 in enumerate(L2):
                    Q12 = pmul(Q1, Q2, q)
                    for i3, Q3 in enumerate(L3):
                        if d2 == d3 and i3 < i2:
                            continue
                        m = pmul(Q12, Q3, q)
                        D = psub(N, m, q)
                        if F.is_irred_poly(D):
                            B += 1
                        if F.is_rough_poly(D):
                            B_rough += 1
    # ---- P2 (switched semiprimes): dz <= deg Q1 <= deg Q2, deg sum < n ------
    P2 = P2_rough = 0
    for d1 in range(dz, n):
        for d2 in range(d1, n):
            if d1 + d2 > n:
                continue
            L1 = F.by_deg.get(d1, [])
            L2 = F.by_deg.get(d2, [])
            for i1, Q1 in enumerate(L1):
                for i2, Q2 in enumerate(L2):
                    if d1 == d2 and i2 < i1:
                        continue
                    m = pmul(Q1, Q2, q)
                    D = psub(N, m, q)
                    if F.is_irred_poly(D):
                        P2 += 1
                    if F.is_rough_poly(D):
                        P2_rough += 1
    halfU = sumU / 2
    bal2_exact = len(A) - small_in_A - halfU - B / 2
    bal1_exact = bal2_exact - P2
    bal2_rough = len(A) - small_in_A - halfU - B_rough / 2
    bal1_rough = bal2_rough - P2_rough
    sigB = (B_rough / B) if B else float('nan')
    sig2 = (P2_rough / P2) if P2 else float('nan')
    sig2_star = (bal2_exact / P2) if P2 else float('nan')
    return dict(N=idxN, A=len(A), small=small_in_A, good1=good1, good2=good2,
                semi_bad=semi_bad, triple_bad=triple_bad, sumU=sumU, B=B,
                B_rough=B_rough, P2=P2, P2_rough=P2_rough, bal2_exact=bal2_exact,
                bal1_exact=bal1_exact, bal1_rough=bal1_rough, bal2_rough=bal2_rough,
                sigB=sigB, sig2=sig2, sig2_star=sig2_star)


def main():
    import random
    cases = [(3, 8, 1, 3, 40), (3, 10, 1, 4, 8), (5, 8, 1, 3, 6)]
    if len(sys.argv) > 1 and sys.argv[1] == '--quick':
        cases = [(3, 8, 1, 3, 10)]
    print("=" * 100)
    print("FFSS -- Function-Field Switching Sandbox: Chen switching in F_q[t], exact counts")
    print("=" * 100)
    for (q, n, dz, dy, samples) in cases:
        F = Field(q, n, dz, dy)
        print(f"\nq = {q}, n = {n}, dz = {dz}, dy = {dy}  (n < 3*dy = {3*dy}: {n < 3*dy})")
        print(f"  |A| universe: irreducibles of degree < n = {len(F.irr_all)};  "
              f"mid primes = {len(F.mid)};  y-primes = {len(F.yprimes)}")
        rnd = random.Random(20261129)
        Ns = []
        seen = set()
        while len(Ns) < samples:
            f = [rnd.randrange(q) for _ in range(n)] + [1]
            key = tuple(f)
            if key not in seen:
                seen.add(key)
                Ns.append(f)
        rows = [analyse(F, N) for N in Ns]
        print(f"  sampled {len(rows)} monic N of degree {n}")
        hdr = ("   N(enc) |A| sm good1 good2 semiB triB sumU   B  B_r   P2  P2_r  "
               "bal2ex bal1ex bal1ro  sigB  sig2  sig2*")
        print(hdr)
        for r in rows[:12]:
            print(f"  {r['N']:7d} {r['A']:4d} {r['small']:2d} {r['good1']:5d} {r['good2']:5d} "
                  f"{r['semi_bad']:5d} {r['triple_bad']:4d} {r['sumU']:4d} "
                  f"{r['B']:4d} {r['B_rough']:4d} {r['P2']:4d} {r['P2_rough']:4d} "
                  f"{r['bal2_exact']:7.1f} {r['bal1_exact']:6.1f} {r['bal1_rough']:6.1f} "
                  f"{r['sigB']:5.2f} {r['sig2']:5.2f} {r['sig2_star']:6.3f}")
        def stat(key):
            vals = [r[key] for r in rows]
            return min(vals), sum(vals) / len(vals), max(vals)
        print("  --- aggregates over the sample ---")
        for key, lab in [('good1', 'good_1 (true Goldbach count, restricted to A)'),
                         ('bal2_exact', 'exact balance, target Omega<=2'),
                         ('bal1_exact', 'exact balance, target Omega<=1 (sigma=1)'),
                         ('bal1_rough', 'y-rough (sieve-visible) balance, target Omega<=1'),
                         ('sigB', 'realised slack sigma_B = B_rough/B'),
                         ('sig2', 'realised slack sigma_2 = P2_rough/P2'),
                         ('sig2_star', 'required slack sigma_2* (architecture)')]:
            lo, av, hi = stat(key)
            print(f"    {lab:52s} min {lo:8.3f}  mean {av:8.3f}  max {hi:8.3f}")
        bad2 = sum(1 for r in rows if r['bal2_exact'] > r['good2'] + 1e-9)
        bad1 = sum(1 for r in rows if r['bal1_exact'] > r['good1'] + 1e-9)
        print(f"    identity check: bal2 > good2 in {bad2}/{len(rows)} cases; "
              f"bal1 > good1 in {bad1}/{len(rows)} cases (must be 0)")
        pos_exact = sum(1 for r in rows if r['bal1_exact'] > 0)
        pos_rough = sum(1 for r in rows if r['bal1_rough'] > 0)
        pos_gold = sum(1 for r in rows if r['good1'] > 0)
        print(f"    N with good_1 > 0                     : {pos_gold}/{len(rows)}")
        print(f"    N with positive exact 1+1 balance      : {pos_exact}/{len(rows)}")
        print(f"    N with positive y-rough 1+1 balance    : {pos_rough}/{len(rows)}")
        print("    verdict: sigma_2 (what a level-y upper-bound sieve sees) vs sigma_2* "
              "(what the architecture needs)")


if __name__ == '__main__':
    main()
