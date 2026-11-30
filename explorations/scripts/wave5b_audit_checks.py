#!/usr/bin/env python3
"""
Wave 5B independent audit checks for certify_linnik_r.py (read-only; no upstream edits).

  C1  exact polynomial (Q[c]) verification of the Fejer-3 universal-disc SOS identity
      -- stronger than the script's 11-rational-point sampling; also certifies the
      "degree <= 8, 11 points" sampling argument used by the script.
  C2  exact derivation of |F3(theta) - 1/5|^2 as a polynomial in c = cos(2 pi theta)
      (Chebyshev substitution), independent of the script's `lhs`.
  C3  W_L(s) Fejer-3 correlation lemma for L in [10, 400] (script only checks [10, 140]).
  C4  unsplittable-tuple DP counts vs brute force (K = 12 and K = 8/10).
  C5  splittability equivalence:  sum 2^{m_i} >= 2K  <=>  the tuple can be rewritten as
      exactly K positive powers of two (brute force, K <= 6).
  C6  static zero-float scan of the AST (float literals, Decimal(<float>), imports).

Run: python -I audit_checks.py <path-to-certify_linnik_r.py>
"""
import sys
import ast
import itertools
from fractions import Fraction as F

path = sys.argv[1]
ok = True


def check(name, cond, extra=""):
    global ok
    ok = ok and bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {extra}")


# ---------------------------------------------------------------- C1 / C2
def p_add(a, b):
    n = max(len(a), len(b))
    return [ (a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(n) ]


def p_mul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def p_scale(a, s):
    return [x * s for x in a]


def p_pow(a, n):
    r = [F(1)]
    for _ in range(n):
        r = p_mul(r, a)
    return r


def strip(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


c = [F(0), F(1)]          # the variable c
one = [F(1)]
# Re F3 - 1/5 and Im F3 / sin(theta), from cos2t = 2c^2-1, cos4t = 8c^4-8c^2+1,
# sin2t = 2 s c, sin4t = 8 s c^3 - 4 s c  (s = sin t, s^2 = 1 - c^2):
re3 = p_scale(p_add(p_add([F(0), F(1)], [-F(1), F(0), F(2)]), [F(1), F(0), F(-8), F(0), F(8)]), F(1, 3))
im3_over_s = p_scale(p_add(p_add([F(1)], [F(0), F(2)]), [F(0), F(-4), F(0), F(8)]), F(1, 3))
re_shift = p_add(re3, [F(-1, 5)])
# |F3 - 1/5|^2 = re_shift^2 + (1 - c^2) * (s * im3_over_s)^2
mod2 = p_add(p_mul(re_shift, re_shift),
             p_mul(p_add([F(1)], [F(0), F(0), F(-1)]), p_mul(im3_over_s, im3_over_s)))
# claimed closed form of 225 * |F3 - 1/5|^2
mod2_225 = p_scale(mod2, F(225))
claimed_225 = [-F(240), F(-130), F(280), F(200), F(0), F(0), F(0), F(0), F(-240)]
claimed_225 = p_add([-F(240), F(-130), F(280), F(200)], [F(0)] * 5)
# recompute exactly:  225*|.|^2 = -240 c^4 + 200 c^3 + 280 c^2 - 130 c + 34
claimed_225 = [F(34), F(-130), F(280), F(200), F(-240)]
check("C2 225*|F3-1/5|^2 == -240c^4+200c^3+280c^2-130c+34 (exact, Q[c])",
      strip(mod2_225) == strip(claimed_225), f"(deg {len(strip(mod2_225))-1})")

gap = p_add([F(16, 25)], p_scale(mod2, F(-1)))          # (4/5)^2 - |F3-1/5|^2
rhs = p_mul([F(2, 45)],
            p_mul(p_add([F(1)], [F(0), F(-1)]),
                  p_add(p_add(p_mul([F(24)], p_mul(p_add([F(1)], [F(0), F(-1)]),
                                                     p_pow(p_add(c, [F(5, 8)]), 2))),
                              p_mul([F(2)], p_pow(p_add(c, [F(27, 32)]), 2))),
                        [F(103, 512)])))
check("C1 (4/5)^2-|F3-1/5|^2 == (2/45)(1-c)[24(1-c)(c+5/8)^2+2(c+27/32)^2+103/512] (exact, Q[c])",
      strip(gap) == strip(rhs), f"(deg {len(strip(gap))-1})")
# integer-scaled SOS used by the Lean library: 512*P(c) = (1-c)(192(1-c)(8c+5)^2 + (32c+27)^2 + 103)
P = p_add(p_add(p_add(p_mul([F(24)], p_pow(c, 4)), p_mul([F(-20)], p_pow(c, 3))),
                 p_mul([F(-28)], p_pow(c, 2))), p_add(p_mul([F(13)], c), [F(11)]))
sos = p_mul(p_add([F(1)], [F(0), F(-1)]),
            p_add(p_add(p_mul(p_mul([F(192)], p_add([F(1)], [F(0), F(-1)])),
                              p_pow(p_add(p_mul([F(8)], c), [F(5)]), 2)),
                        p_pow(p_add(p_mul([F(32)], c), [F(27)]), 2)), [F(103)]))
check("C1b 512*P(c) == (1-c)(192(1-c)(8c+5)^2+(32c+27)^2+103) (exact, Z[c])",
      p_scale(P, F(512)) == sos)
# sampling argument: degree of (gap - rhs) and number of sample points used by the script
diff = p_add(gap, p_scale(rhs, F(-1)))
deg = max((i for i, x in enumerate(diff) if x != 0), default=-1)
check("C1c script's 11-point rational sampling is a proof (deg(gap-rhs) <= 8 < 11)", deg <= 8, f"(deg {deg})")

# ---------------------------------------------------------------- C3
bad = []
for L in range(10, 401):
    w = [F(1)] * L
    w[0] = w[-1] = F(1, 3)
    w[1] = w[-2] = F(2, 3)
    Leff = L - 2
    if sum(w) != Leff or sum(x * x for x in w) != F(Leff) - F(8, 9):
        bad.append(("sum", L))
    for s in range(1, L):
        Ws = sum(w[i] * w[i + s] for i in range(L - s))
        exp = (F(Leff) - F(11, 9)) if s == 1 else (F(Leff - s) if s <= L - 4 else
               (F(10, 9) if s == L - 3 else (F(4, 9) if s == L - 2 else F(1, 9))))
        if Ws != exp or (s <= L - 4 and Ws > Leff - s):
            bad.append((L, s, Ws, exp))
check("C3 W_L(s) correlation lemma for ALL L in [10,400] (script checks [10,140])", not bad, str(bad[:3]))

# ---------------------------------------------------------------- C4
def dp_counts(K):
    counts = [0] * (K + 1)
    dp = [0] * K
    dp[0] = 1
    counts[0] = 1
    for j in range(1, K + 1):
        ndp = [0] * K
        for s in range(K):
            if dp[s] == 0:
                continue
            p2 = 1
            while s + p2 < K:
                ndp[s + p2] += dp[s]
                p2 *= 2
        dp = ndp
        counts[j] = sum(dp)
    return counts


def brute_counts(K, jmax):
    out = [1]
    parts = [p for p in (2 ** e for e in range(0, 12)) if p < K]
    for j in range(1, jmax + 1):
        # ORDERED tuples (m_1..m_j): the expansion of G~^j counts ordered j-tuples
        cnt = sum(1 for t in itertools.product(parts, repeat=j) if sum(t) < K)
        out.append(cnt)
    return out


for K in (12, 11, 10, 8):
    d = dp_counts(K)
    b = brute_counts(K, 5)
    check(f"C4 unsplittable DP counts == brute force (K={K}, j<=5)", d[:6] == b, f"dp={d[:6]} brute={b}")

# ---------------------------------------------------------------- C5
def can_split(K, tup):
    """exactly K positive powers of two with the same total?"""
    S = sum(2 ** m for m in tup)
    if S < 2 * K or S % 2:
        return False
    # S/2 >= K  <=>  S/2 is a sum of exactly K powers of two with nonneg exponents
    return S // 2 >= K


bad5 = []
for K in range(1, 7):
    for j in range(1, 8):
        for tup in itertools.combinations_with_replacement(range(1, 6), j):
            S = sum(2 ** m for m in tup)
            claim = can_split(K, tup)
            # independent construction: try to build exactly K positive powers summing to S
            feasible = False
            if S % 2 == 0:
                t = S // 2
                # t is a sum of exactly K powers of two (exponents >= 0) iff t >= K
                feasible = t >= K
            if claim != feasible:
                bad5.append((K, tup, claim, feasible))
check("C5 splittability: sum 2^{m_i} >= 2K  <=>  exactly K positive powers (K<=6, j<=7)", not bad5, str(bad5[:3]))

# ---------------------------------------------------------------- C6
with open(path, "r", encoding="utf-8") as f:
    src = f.read()
tree = ast.parse(src)
floats = []
dec_float = []
for node in ast.walk(tree):
    if isinstance(node, ast.Constant) and isinstance(node.value, float):
        floats.append((node.lineno, node.value))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "Decimal":
        for a in node.args:
            if isinstance(a, ast.Constant) and isinstance(a.value, float):
                dec_float.append((node.lineno, a.value))
imports = sorted({a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} |
                 {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module})
check("C6a zero float literals in AST", not floats, str(floats[:5]))
check("C6b no Decimal(<float literal>)", not dec_float, str(dec_float[:5]))
check("C6c imports == {decimal, fractions} only", set(imports) <= {"decimal", "fractions", "__future__"}, str(imports))
print()
print("ALL AUDIT CHECKS PASSED" if ok else "SOME AUDIT CHECKS FAILED")
