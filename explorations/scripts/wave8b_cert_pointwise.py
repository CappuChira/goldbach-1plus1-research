#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wave 8B: independent pointwise re-check of the goldbach-frontier compact225 certificate.

Reads the four NatTables and the compactGrid straight out of
DoubleSieve6Data225Tables.lean, reimplements Grid.bin / primeCell / Table.score /
ResidualState / Chain.eval / corrected / tensorValue / terminalBound from the Lean
definitions, and then checks, on a dense deterministic sample of open types,

  (T) terminal bound:      state.left x <= peak            for every open left type x
  (S) off-prime sign:      tensorValue terms x y <= 0      for every open pair (x, y) != (prime, prime)

This is a check of the *combinatorial* core only; the mean (margin <= net) needs the
interval-arithmetic quadrature of NetBounds and is NOT recomputed here.

Usage: python -I wave8b_cert_pointwise.py <DoubleSieve6Data225Tables.lean>
"""
import itertools
import random
import re
import sys
from fractions import Fraction as Fr

PATH = sys.argv[1] if len(sys.argv) > 1 else "DoubleSieve6Data225Tables.lean"
SRC = open(PATH, encoding="utf-8").read()

# ---------------------------------------------------------------- grid
m = re.search(r"def compactGrid : Grid :=\s*⟨([^\n]*?)⟩", SRC)
gvals = [int(x.strip()) for x in m.group(1).split(",") if x.strip().isdigit()]
den, rough, typeILimit, shortLimit = gvals[0], gvals[1], gvals[2], gvals[3]
lists = re.findall(r"\[([0-9,\s]*)\]", m.group(1))
primeKnots = [int(x) for x in lists[0].split(",")]
groupKnots = [int(x) for x in lists[1].split(",")]
aggregateKnots = [int(x) for x in lists[2].split(",")]
sideKnots = [int(x) for x in lists[3].split(",")]
T = Fr(rough, den)
print(f"grid: den={den} rough={rough} typeILimit={typeILimit} shortLimit={shortLimit}")
print(f"      exponent={T} = {float(T):.6f}  (29/225 = {29/225:.6f})")
print(f"      primeKnots={primeKnots}\n      groupKnots={groupKnots}")
print(f"      aggregateKnots={aggregateKnots}\n      sideKnots={sideKnots}")
assert T == Fr(29, 225)


def bin_of(knots, u):
    """Grid.bin: #{b in knots : b <= den * u}"""
    return sum(1 for b in knots if Fr(b) <= den * u)


def prime_cell(u):
    return bin_of(primeKnots, u) - 1


# ---------------------------------------------------------------- tables
def parse_table(name):
    m = re.search(r"def %s : NatTable :=\s*⟨(\d+),\s*\[(.*?)\]\s*⟩" % name, SRC, re.S)
    scale = int(m.group(1))
    body = m.group(2)
    entries = []
    for key_s, pos, neg in re.findall(r"\((\.[^⟨]*?),\s*⟨(\d+),\s*(\d+)⟩\)", body):
        entries.append((key_s.strip(), int(pos), int(neg)))
    return scale, entries


def key_of(s):
    """'.typeI [0, 1] (some 0)' -> ('typeI', (0,1), 0); '.full 0' -> ('full', 0)"""
    s = s.strip()
    if s == ".constant":
        return ("constant",)
    mm = re.match(r"\.typeI \[([0-9,\s]*)\]\s*(none|\(some (\d+)\))", s)
    if mm:
        cells = tuple(int(x) for x in mm.group(1).split(",") if x.strip())
        agg = None if mm.group(2) == "none" else int(mm.group(3))
        return ("typeI", cells, agg)
    mm = re.match(r"\.full (\d+)", s)
    if mm:
        return ("full", int(mm.group(1)))
    mm = re.match(r"\.split (\d+) (\d+) (none|\(some (\d+)\))", s)
    if mm:
        larger = None if mm.group(3) == "none" else int(mm.group(4))
        return ("split", int(mm.group(1)), int(mm.group(2)), larger)
    raise ValueError(s)


class Table:
    def __init__(self, scale, entries):
        self.scale = scale
        self.d = {}
        for k, pos, neg in entries:
            kk = key_of(k)
            p, n = self.d.get(kk, (0, 0))
            self.d[kk] = (p + pos, n + neg)

    def coeff(self, key):
        p, n = self.d.get(key, (0, 0))
        return Fr(p - n, self.scale)


D = {n: Table(*parse_table("compact" + n)) for n in ("D1", "D2", "D3", "D4")}
for n, t in D.items():
    print(f"{n}: scale={t.scale} entries={len(t.d)} constant={t.coeff(('constant',))}")

# ---------------------------------------------------------------- score
def proper_groups(k):
    idx = list(range(k))
    out = []
    for r in range(1, k):
        out.extend(itertools.combinations(idx, r))
    return out


def score(tab, ty):
    """ty = ('prime',) or ('comp', k, (u_0..u_{k-1})) with ascending coordinates"""
    if ty[0] == "prime":
        return tab.coeff(("constant",))
    k, u = ty[1], ty[2]
    cell = [prime_cell(x) for x in u]
    old = Fr(0)
    for s in proper_groups(k):
        w = sum((u[i] for i in s), Fr(0))
        if den * w < typeILimit:
            cells = tuple(sorted(cell[i] for i in s))
            agg = None if (len(s) == 1 or not aggregateKnots) else bin_of(aggregateKnots, w)
            old += tab.coeff(("typeI", cells, agg))
    marked = [i for i in range(k) if den * u[i] < shortLimit]
    full = Fr(0)
    splits = Fr(0)
    for i in marked:
        rest = [j for j in range(k) if j != i]
        sides = [s for s in proper_groups(len(rest))]  # nonempty proper subsets of rest
        sides = [tuple(rest[j] for j in s) for s in sides]
        full += len(sides) * tab.coeff(("full", cell[i]))
        for s in sides:
            a = sum((u[j] for j in s), Fr(0))
            b = sum((u[j] for j in rest if j not in s), Fr(0))
            lo = bin_of(sideKnots, min(a, b))
            hi = bin_of(sideKnots, max(a, b))
            splits += tab.coeff(("split", cell[i], lo, None))
            splits += tab.coeff(("split", cell[i], lo, hi))
    return tab.coeff(("constant",)) + old + full + splits / 2


# ---------------------------------------------------------------- chain
def chain_state(x, y):
    """ResidualState after ⟨D1, [(D2,D3)], some D4⟩; x,y are RoughTypes."""
    L = lambda z: score(D["D1"], z)
    R = lambda z: score(D["D2"], z)
    D3s = lambda z: score(D["D3"], z)
    D4s = lambda z: score(D["D4"], z)
    ind = lambda z: Fr(1) if z[0] == "prime" else Fr(0)
    left = lambda z: max(Fr(0), L(z) - ind(z))
    right = lambda z: ind(z)
    terms = [(1, L, ind)]           # (coefficient, leftFn, rightFn)
    # subtractRight D2
    terms.append((-1, left, R))
    right = (lambda rprev: (lambda z: max(Fr(0), rprev(z) - R(z))))(right)
    # subtractLeft D3
    terms.append((-1, D3s, right))
    left = (lambda lprev: (lambda z: max(Fr(0), lprev(z) - D3s(z))))(left)
    # subtractRight D4
    terms.append((-1, left, D4s))
    right = (lambda rprev: (lambda z: max(Fr(0), rprev(z) - D4s(z))))(right)
    return terms, left, right


PEAK = Fr(6)
TERMINAL_LEFT = True


def corrected_tensor(terms, left, right, x, y):
    t = sum((c * lf(x) * rf(y) for c, lf, rf in terms), Fr(0))
    t -= PEAK * right(y)          # terminalSlot = .left  =>  <-peak, 1, right>
    return t


# ---------------------------------------------------------------- open types
def walls_ok(u):
    for x in u:
        for b in [shortLimit] + primeKnots:
            if den * x == Fr(b):
                return False
    for s in proper_groups(len(u)):
        w = sum((u[i] for i in s), Fr(0))
        for b in groupKnots:
            if den * w == Fr(b):
                return False
    return True


def open_type(u):
    return len(u) >= 2 and all(u[i] <= u[i + 1] for i in range(len(u) - 1)) \
        and sum(u, Fr(0)) == 1 and all(x >= T for x in u) and walls_ok(u)


def rand_type(rng, k):
    """random ascending type with k coordinates, all >= t, sum 1"""
    while True:
        z = sorted(rng.uniform(T, 1.0 / k) for _ in range(k))
        # repair to sum 1 by scaling the last coordinate
        s = sum(z[:-1])
        if s >= 1 - T:
            continue
        z[-1] = 1 - s
        if z[-1] < T or z[-1] < z[-2]:
            continue
        if sum(z) != 1:
            continue
        return tuple(Fr(x) for x in z)


def main():
    rng = random.Random(20261130)
    print("\n=== (T) terminal bound  state.left x <= peak = 6, for open left types ===")
    worst = None
    cnt = 0
    for k in range(2, 8):
        for _ in range(4000):
            u = rand_type(rng, k)
            if not open_type(u):
                continue
            ty = ("comp", k, u)
            terms, left, right = chain_state(ty, ty)
            v = left(ty)
            cnt += 1
            if worst is None or v > worst[0]:
                worst = (v, k, tuple(float(x) for x in u))
    # prime type
    terms, left, right = chain_state(("prime",), ("prime",))
    print(f"  sampled open types: {cnt}   max state.left = {float(worst[0]):.6f} "
          f"(k={worst[1]}, u={tuple(round(x,4) for x in worst[2])})   peak = 6")
    print(f"  prime: state.left = {float(left(('prime',))):.6f}")
    okT = worst[0] <= PEAK
    print(f"  (T) {'PASS' if okT else 'FAIL'}")

    print("\n=== (S) off-prime sign  tensorValue terms x y <= 0 ===")
    bad = 0
    checked = 0
    worstS = None
    for kx in range(1, 8):
        for ky in range(1, 8):
            for _ in range(400):
                if kx == 1:
                    x = ("prime",)
                else:
                    u = rand_type(rng, kx)
                    if not open_type(u):
                        continue
                    x = ("comp", kx, u)
                if ky == 1:
                    y = ("prime",)
                else:
                    v = rand_type(rng, ky)
                    if not open_type(v):
                        continue
                    y = ("comp", ky, v)
                if x[0] == "prime" and y[0] == "prime":
                    continue
                terms, left, right = chain_state(x, y)
                t = corrected_tensor(terms, left, right, x, y)
                checked += 1
                if t > 0:
                    bad += 1
                    if worstS is None or t > worstS[0]:
                        worstS = (t, x, y)
    print(f"  checked off-prime pairs: {checked}   violations: {bad}")
    if worstS:
        print("  worst:", float(worstS[0]), worstS[1], worstS[2])
    print(f"  (S) {'PASS' if bad == 0 else 'FAIL'}")

    print("\n=== prime-prime value (must be > 0 for a positive mean) ===")
    terms, left, right = chain_state(("prime",), ("prime",))
    pp = corrected_tensor(terms, left, right, ("prime",), ("prime",))
    print(f"  tensor(prime,prime) = {float(pp):.6f}")

    print("\n=== (S2) off-prime sign on wall-adjacent types (y_i or group sums within 1e-4 of a knot) ===")
    bad2 = 0
    checked2 = 0
    for kx in range(2, 5):
        for ky in range(2, 5):
            for _ in range(300):
                ux = rand_type(rng, kx)
                uy = rand_type(rng, ky)
                # snap one coordinate to just below / above a knot
                b = rng.choice(primeKnots)
                ux = list(ux)
                ux[0] = Fr(b - 1, den) if rng.random() < 0.5 else Fr(b + 1, den)
                s = sum(ux[1:], Fr(0))
                if s >= 1 - T:
                    continue
                ux[-1] = 1 - s - (ux[0] - Fr(0)) + (ux[0] - ux[0])
                # renormalise: keep first coordinate fixed, scale the rest
                rest = sum(ux[1:], Fr(0))
                if rest <= 0:
                    continue
                scale = (1 - ux[0]) / rest
                ux = [ux[0]] + [v * scale for v in ux[1:]]
                ux = tuple(sorted(ux))
                if sum(ux) != 1 or not open_type(ux):
                    continue
                if not open_type(uy):
                    continue
                x = ("comp", kx, ux)
                y = ("comp", ky, uy)
                terms, left, right = chain_state(x, y)
                t = corrected_tensor(terms, left, right, x, y)
                checked2 += 1
                if t > 0:
                    bad2 += 1
    print(f"  checked wall-adjacent pairs: {checked2}   violations: {bad2}")
    print(f"  (S2) {'PASS' if bad2 == 0 else 'FAIL'}")

    print("\n=== distinct score vectors visited (sanity: sample is not degenerate) ===")
    seen = set()
    for k in range(2, 8):
        for _ in range(2000):
            u = rand_type(rng, k)
            if open_type(u):
                seen.add((k, tuple(score(D[n], ("comp", k, u)) for n in ("D1", "D2", "D3", "D4"))))
    print(f"  distinct (k, D1..D4) score vectors: {len(seen)}")


if __name__ == "__main__":
    main()
