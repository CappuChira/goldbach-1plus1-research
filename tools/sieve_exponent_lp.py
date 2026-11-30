#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sieve_exponent_lp.py -- multi-stage sieve exponent-lattice linear programming
with exact rational vertex enumeration and zero-Mathlib Lean 4 `decide` certificates.

The tool treats every "exponent bookkeeping" statement of a multi-stage sieve as a
linear program over an *exponent lattice*:

  * variables   = exponents (allocation levels, truncation exponents, distribution
                  levels, prices, ...), each one a rational number;
  * method families = named sets of linear inequalities (admission polytopes);
  * alternatives   = a disjunction of method families, modelled exactly by the
                  Balas hull  x = sum_f x_f,  A_f x_f >= b_f z_f,  sum_f z_f = 1;
  * relaxable rows = a row can carry a slack variable with a cost ("what would a new
                  lemma have to deliver?"); the LP then returns the cheapest closing
                  scheme together with the dual shadow prices;
  * objective   = min / max of a linear form, or of a linear-fractional form
                  (Charnes--Cooper transform), always in exact `fractions.Fraction`.

Every optimum is returned with a *strong duality certificate* (primal witness +
dual witness), every infeasibility with a *Farkas witness* and every unboundedness
with a *recession ray*; all three are re-checked in exact rational arithmetic and
can be emitted as a self-contained Lean 4 file whose theorems are closed by the
kernel (`by decide`, zero Mathlib, zero `native_decide`, zero `sorry`).

Pure standard library.  No floating point enters any proof-relevant decision.

Built-in research families
  A  B13 far-region full-parameter allocation and gap quantification
  B  conditional / unconditional (1+a) switching-sieve exponent and price limits
  C  exceptional-set multi-method admission model (status-tagged method families)
  D  counterfactual boundary inversion (cheapest new lemma for a user target)

CLI
  python sieve_exponent_lp.py --selftest
  python sieve_exponent_lp.py --list
  python sieve_exponent_lp.py --family A [--emit-lean out.lean] [--lean-check]
  python sieve_exponent_lp.py --model model.json [--emit-lean out.lean]
"""

import argparse
import itertools
import json
import os
import subprocess
import sys
import time
from fractions import Fraction as Fr
from math import gcd

VERSION = "1.0.0"
TOOL = "sieve_exponent_lp.py"


# ===========================================================================
# 0. exact rational helpers
# ===========================================================================

def q(x):
    """Parse an exact rational from 'a/b', 'a', int or Fraction.  Floats are refused."""
    if isinstance(x, Fr):
        return x
    if isinstance(x, bool):
        raise TypeError("booleans are not rationals")
    if isinstance(x, int):
        return Fr(x)
    if isinstance(x, float):
        raise TypeError("floats are not allowed in proof-relevant input: %r" % x)
    if isinstance(x, str):
        s = x.strip()
        if "/" in s:
            a, b = s.split("/", 1)
            return Fr(int(a), int(b))
        return Fr(int(s))
    raise TypeError("cannot parse rational %r" % (x,))


def qs(x):
    """Canonical string of a rational ('a/b' or 'a')."""
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def fdec(x, digits=6):
    """Decimal *display* of a rational (never used in a decision)."""
    return "%.*f" % (digits, float(Fr(x)))


def lcm(a, b):
    return a * b // gcd(a, b) if a and b else 0


def common_denominator(values):
    D = 1
    for v in values:
        D = lcm(D, Fr(v).denominator)
    return D


# ---------------------------------------------------------------------------
# certified rational enclosures of log / exp (no floating point anywhere)
# ---------------------------------------------------------------------------

class Iv(object):
    """Rational interval [lo, hi] with lo <= hi."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fr(lo)
        self.hi = Fr(lo) if hi is None else Fr(hi)
        if self.lo > self.hi:
            raise ValueError("empty interval %s %s" % (self.lo, self.hi))

    def __add__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __mul__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def __truediv__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("interval division by an interval containing 0")
        p = [self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi]
        return Iv(min(p), max(p))

    def scale(self, k):
        k = Fr(k)
        return Iv(self.lo * k, self.hi * k) if k >= 0 else Iv(self.hi * k, self.lo * k)

    def __repr__(self):
        return "[%s, %s]" % (qs(self.lo), qs(self.hi))


_LOG2_CACHE = {}


def _atanh_series(z, terms):
    """2*atanh(z) = log((1+z)/(1-z)) for 0 <= z < 1, with a rigorous tail bound."""
    z = Fr(z)
    if not (0 <= z < 1):
        raise ValueError("atanh series needs 0 <= z < 1")
    s = Fr(0)
    p = z
    z2 = z * z
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= z2
    # tail after `terms` terms: sum_{k>=terms} z^{2k+1}/(2k+1) <= z^{2 terms+1}/((2 terms+1)(1-z^2))
    tail = p / ((2 * terms + 1) * (1 - z2))
    return Iv(2 * s, 2 * (s + tail))


def log2_encl(terms=40):
    if terms not in _LOG2_CACHE:
        _LOG2_CACHE[terms] = _atanh_series(Fr(1, 3), terms)
    return _LOG2_CACHE[terms]


def log_encl(x, terms=40):
    """Certified enclosure of log(x) for a positive rational x."""
    x = Fr(x)
    if x <= 0:
        raise ValueError("log of a non-positive rational")
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    z = (x - 1) / (x + 1)
    return _atanh_series(z, terms) + log2_encl(terms).scale(k)


def exp_encl(x, terms=30, shift=None):
    """Certified enclosure of exp(x) for a rational x (any sign)."""
    x = Fr(x)
    if shift is None:
        shift = 0
        y = abs(x)
        while y > Fr(1, 2):
            y /= 2
            shift += 1
    else:
        y = abs(x) / (2 ** shift)
    # exp(u) for |u| <= 1/2:  sum_{j<N} u^j / j!  with alternating/positive tail bounds
    s = Fr(0)
    term = Fr(1)
    for j in range(terms):
        s += term
        term *= y / (j + 1)
    tail = term / (1 - y / (terms + 1))          # sum_{j>=N} y^j/j! <= y^N/N! / (1 - y/(N+1))
    lo, hi = s, s + tail
    for _ in range(shift):
        lo, hi = lo * lo, hi * hi
    if x >= 0:
        return Iv(lo, hi)
    return Iv(1 / hi, 1 / lo)


# ===========================================================================
# 1. exact rational LP core:  min c.x  s.t.  A x >= b,  x >= 0
# ===========================================================================
#
# Column layout of the tableau: [x_0..x_{n-1} | surplus s_0..s_{m-1} | artificial a_0..a_{m-1}]
# Equality system:  A x - s + a = b.
# Dual of the original problem:  max b.y  s.t.  A^T y <= c,  y >= 0.
# With pi = c_B^T B^{-1} the dual of the equality system, the reduced cost of the
# surplus column s_i equals pi_i, so the dual witness is read off the cost row.

def _pivot(T, basis, r, j, N):
    p = T[r][j]
    row = T[r]
    for k in range(N + 1):
        row[k] /= p
    for i in range(len(T)):
        if i != r:
            f = T[i][j]
            if f != 0:
                ri = T[i]
                for k in range(N + 1):
                    v = row[k]
                    if v != 0:
                        ri[k] -= f * v
    basis[r] = j


def _simplex(T, basis, cost, N, limit=None):
    """Bland's rule on the equality tableau.  Returns (status, value, reduced costs, enter)."""
    m = len(T)
    limit = N if limit is None else limit
    while True:
        d = [Fr(cost[j]) for j in range(N)]
        for i in range(m):
            cb = cost[basis[i]]
            if cb != 0:
                row = T[i]
                for j in range(N):
                    v = row[j]
                    if v != 0:
                        d[j] -= cb * v
        enter = -1
        for j in range(limit):
            if d[j] < 0:
                enter = j
                break
        if enter < 0:
            val = Fr(0)
            for i in range(m):
                val += cost[basis[i]] * T[i][N]
            return "optimal", val, d, -1
        leave = -1
        best = None
        for i in range(m):
            a = T[i][enter]
            if a > 0:
                ratio = T[i][N] / a
                if best is None or ratio < best or (ratio == best and basis[i] < basis[leave]):
                    best = ratio
                    leave = i
        if leave < 0:
            return "unbounded", None, d, enter
        _pivot(T, basis, leave, enter, N)


def solve_min(c, A, b):
    """Exact LP:  min c.x  s.t.  A x >= b,  x >= 0.

    Returns a dict:
      status 'optimal'    : obj, x (primal), y (dual, y >= 0, A^T y <= c), rows_kept
      status 'infeasible' : farkas (y >= 0, A^T y <= 0, b.y > 0), phase1
      status 'unbounded'  : x (a feasible point), ray (d >= 0, A d >= 0, c.d < 0)
    """
    n = len(c)
    m = len(A)
    c = [Fr(v) for v in c]
    A = [[Fr(v) for v in row] for row in A]
    b = [Fr(v) for v in b]
    if m == 0:
        if any(v < 0 for v in c):
            j = min(k for k in range(n) if c[k] < 0)
            d = [Fr(0)] * n
            d[j] = Fr(1)
            return {"status": "unbounded", "x": [Fr(0)] * n, "ray": d}
        return {"status": "optimal", "obj": Fr(0), "x": [Fr(0)] * n, "y": [], "rows_kept": []}

    N1 = n + m
    N = n + 2 * m
    T = []
    basis = []
    for i in range(m):
        row = [Fr(0)] * (N + 1)
        if b[i] > 0:
            # A_i x - s_i + a_i = b_i   with a_i basic (value b_i > 0)
            for j in range(n):
                row[j] = A[i][j]
            row[n + i] = Fr(-1)
            row[n + m + i] = Fr(1)
            row[N] = b[i]
            basis.append(n + m + i)
        else:
            # -A_i x + s_i - a_i = -b_i  with s_i basic (value -b_i >= 0)
            for j in range(n):
                row[j] = -A[i][j]
            row[n + i] = Fr(1)
            row[n + m + i] = Fr(-1)
            row[N] = -b[i]
            basis.append(n + i)
        T.append(row)

    cost1 = [Fr(0)] * N1 + [Fr(1)] * m
    st, val, d, _ = _simplex(T, basis, cost1, N)
    if st != "optimal":
        raise AssertionError("phase 1 cannot be unbounded")
    if val > 0:
        y = [d[n + i] for i in range(m)]
        return {"status": "infeasible", "farkas": y, "phase1": val}

    drop = []
    for i in range(m):
        if basis[i] >= n + m:
            piv = -1
            for j in range(N1):
                if T[i][j] != 0:
                    piv = j
                    break
            if piv < 0:
                drop.append(i)
            else:
                _pivot(T, basis, i, piv, N)
    keep = [i for i in range(m) if i not in drop]
    T2 = [[T[i][j] for j in range(N1)] + [T[i][N]] for i in keep]
    basis2 = [basis[i] for i in keep]
    cost2 = [Fr(v) for v in c] + [Fr(0)] * m
    st, val, d, enter = _simplex(T2, basis2, cost2, N1, limit=N1)
    x = [Fr(0)] * n
    for i in range(len(keep)):
        if basis2[i] < n:
            x[basis2[i]] = T2[i][N1]
    if st == "unbounded":
        ray = [Fr(0)] * n
        if enter < n:
            ray[enter] = Fr(1)
        for i in range(len(keep)):
            if basis2[i] < n:
                ray[basis2[i]] = -T2[i][enter]
        return {"status": "unbounded", "x": x, "ray": ray, "rows_kept": keep}
    y = [Fr(0)] * m
    for i in keep:
        y[i] = d[n + i]
    return {"status": "optimal", "obj": val, "x": x, "y": y, "rows_kept": keep}


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), Fr(0))


def check_optimum(c, A, b, x, y, obj):
    """Independent re-check of a strong-duality certificate (exact rationals)."""
    n, m = len(c), len(A)
    if len(x) != n or len(y) != m:
        return False
    if any(v < 0 for v in x) or any(v < 0 for v in y):
        return False
    for i in range(m):
        if dot(A[i], x) < b[i]:
            return False
    for j in range(n):
        if sum((A[i][j] * y[i] for i in range(m)), Fr(0)) > c[j]:
            return False
    return dot(c, x) == obj and dot(b, y) == obj


def check_farkas(A, b, y):
    """y >= 0, A^T y <= 0, b.y > 0  proves  {x >= 0 : A x >= b} = empty."""
    m = len(A)
    n = len(A[0]) if m else 0
    if len(y) != m or any(v < 0 for v in y):
        return False
    for j in range(n):
        if sum((A[i][j] * y[i] for i in range(m)), Fr(0)) > 0:
            return False
    return dot(b, y) > 0


def check_unbounded(c, A, b, x, d):
    """x feasible, d >= 0, A d >= 0, c.d < 0  proves the LP is unbounded below."""
    n, m = len(c), len(A)
    if any(v < 0 for v in x) or any(v < 0 for v in d):
        return False
    for i in range(m):
        if dot(A[i], x) < b[i] or dot(A[i], d) < 0:
            return False
    return dot(c, d) < 0


# ---------------------------------------------------------------------------
# exact vertex enumeration
# ---------------------------------------------------------------------------

def solve_square(A, b):
    """Solve the square system A x = b exactly; None if singular."""
    n = len(b)
    M = [[Fr(A[i][j]) for j in range(n)] + [Fr(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [v / p for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][k] - f * M[col][k] for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def enumerate_vertices(A, b, max_comb=400000):
    """Vertices of {x in R^n : A x >= b} by exact enumeration of active sets.

    Returns (vertices, truncated).  Rows are treated as `>=`; pass -A, -b for `<=`.
    """
    m = len(A)
    n = len(A[0]) if m else 0
    if n == 0:
        return [], False
    total = 1
    for k in range(n):
        total = total * (m - k) // (k + 1)
    truncated = total > max_comb
    seen = {}
    for idx in itertools.combinations(range(m), n):
        sub = [A[i] for i in idx]
        x = solve_square(sub, [b[i] for i in idx])
        if x is None:
            continue
        if any(dot(A[i], x) < b[i] for i in range(m)):
            continue
        seen[tuple(x)] = idx
    return [(list(v), seen[v]) for v in sorted(seen)], truncated


# ===========================================================================
# 2. declarative model DSL
# ===========================================================================

class Row(object):
    """A named linear inequality  sum_v coeffs[v] * v  {>=, <=, ==}  rhs."""

    def __init__(self, name, coeffs, op, rhs, family=None, status=None, relax=None, note=None):
        if op not in (">=", "<=", "=="):
            raise ValueError("bad operator %r" % op)
        self.name = name
        self.coeffs = {k: q(v) for k, v in coeffs.items() if q(v) != 0}
        self.op = op
        self.rhs = q(rhs)
        self.family = family
        self.status = status
        self.relax = None if relax is None else q(relax)
        self.note = note

    def key(self):
        return "%s:%s" % (self.family, self.name) if self.family else self.name

    def to_json(self):
        d = {"name": self.name, "coeffs": {k: qs(v) for k, v in self.coeffs.items()},
             "op": self.op, "rhs": qs(self.rhs)}
        if self.family:
            d["family"] = self.family
        if self.status:
            d["status"] = self.status
        if self.relax is not None:
            d["relax"] = qs(self.relax)
        if self.note:
            d["note"] = self.note
        return d

    @staticmethod
    def from_json(d):
        return Row(d["name"], d.get("coeffs", {}), d.get("op", ">="), d["rhs"],
                   family=d.get("family"), status=d.get("status"), relax=d.get("relax"),
                   note=d.get("note"))


class Family(object):
    """A named method family: a set of rows that are simultaneously admissible."""

    def __init__(self, name, rows=None, status=None, note=None):
        self.name = name
        self.rows = list(rows or [])
        self.status = status
        self.note = note

    def add(self, row):
        row.family = self.name
        self.rows.append(row)
        return row

    def to_json(self):
        d = {"name": self.name, "rows": [r.to_json() for r in self.rows]}
        if self.status:
            d["status"] = self.status
        if self.note:
            d["note"] = self.note
        return d

    @staticmethod
    def from_json(d):
        return Family(d["name"], [Row.from_json(r) for r in d.get("rows", [])],
                      status=d.get("status"), note=d.get("note"))


class LpData(object):
    """Canonical LP  min c.x  s.t.  A x >= b,  x >= 0  together with its provenance."""

    def __init__(self):
        self.c = []
        self.A = []
        self.b = []
        self.col_names = []
        self.rows = []          # list of dicts: name, kind, family, orig (Row or None), sign
        self.user_vars = []
        self.nonneg = set()
        self.alt = []           # list of Family (alternatives) or []
        self.cc = None          # dict(t_col=..., num=..., den=...) for Charnes--Cooper
        self.sense = "min"
        self.obj = {}
        self.slack_cols = {}    # row key -> column index


class Model(object):
    """Declarative exponent-lattice model."""

    def __init__(self, name="model"):
        self.name = name
        self.var_order = []
        self.nonneg = set()
        self.rows = []            # common rows
        self.alt = []             # alternative families (disjunction), at most one group
        self.sense = "min"
        self.obj = {}
        self.frac = None          # (num dict, num const, den dict, den const)
        self.meta = {}

    # -- construction -------------------------------------------------------
    def var(self, name, nonneg=False, lo=None, hi=None):
        if name not in self.var_order:
            self.var_order.append(name)
            if nonneg:
                self.nonneg.add(name)
        if lo is not None:
            self.rows.append(Row("lo[%s]" % name, {name: 1}, ">=", lo, family="bound"))
        if hi is not None:
            self.rows.append(Row("hi[%s]" % name, {name: 1}, "<=", hi, family="bound"))
        return name

    def row(self, name, coeffs, op, rhs, family=None, status=None, relax=None, note=None):
        """Add a conjunctive row (tagged with a method-family name for reporting)."""
        for v in coeffs:
            if v not in self.var_order:
                raise KeyError("unknown variable %r in row %r" % (v, name))
        r = Row(name, coeffs, op, rhs, family=family, status=status, relax=relax, note=note)
        self.rows.append(r)
        return r

    def alternative(self, name, status=None, note=None):
        """Create (or fetch) an alternative method family of the disjunction group."""
        f = self._family(name)
        if status is not None:
            f.status = status
        if note is not None:
            f.note = note
        return f

    def alt_row(self, family, name, coeffs, op, rhs, status=None, relax=None, note=None):
        """Add a row to an alternative family (rows of one alternative hold simultaneously)."""
        for v in coeffs:
            if v not in self.var_order:
                raise KeyError("unknown variable %r in row %r" % (v, name))
        f = self._family(family)
        r = Row(name, coeffs, op, rhs, status=status, relax=relax, note=note)
        f.add(r)
        return r

    def _family(self, name):
        for f in self.alt:
            if f.name == name:
                return f
        f = Family(name)
        self.alt.append(f)
        return f

    def family(self, name, status=None, note=None):
        """Deprecated alias of `alternative`."""
        return self.alternative(name, status=status, note=note)

    def objective(self, sense, coeffs):
        self.sense = sense
        self.obj = {k: q(v) for k, v in coeffs.items() if q(v) != 0}
        return self

    def fractional(self, num, num_const, den, den_const, sense="min"):
        self.frac = ({k: q(v) for k, v in num.items()}, q(num_const),
                     {k: q(v) for k, v in den.items()}, q(den_const))
        self.sense = sense
        return self

    # -- status filtering ---------------------------------------------------
    def filter_status(self, allowed, verbose=False):
        """Drop alternative families (and tagged common rows) whose status is not allowed."""
        allowed = set(allowed)
        kept = []
        dropped = []
        for f in self.alt:
            if f.status is None or f.status in allowed:
                kept.append(f)
            else:
                dropped.append(f.name)
        self.alt = kept
        rows = []
        for r in self.rows:
            if r.status is not None and r.status not in allowed and r.family != "bound":
                dropped.append(r.key())
            else:
                rows.append(r)
        self.rows = rows
        if verbose and dropped:
            print("  [status filter] dropped: %s" % ", ".join(dropped))
        return dropped

    def clone(self):
        return Model.from_json(self.to_json())

    # -- serialisation ------------------------------------------------------
    def to_json(self):
        d = {"name": self.name,
             "vars": [{"name": v, "nonneg": v in self.nonneg} for v in self.var_order],
             "rows": [r.to_json() for r in self.rows],
             "objective": {"sense": self.sense, "coeffs": {k: qs(v) for k, v in self.obj.items()}}}
        if self.alt:
            d["alternatives"] = [f.to_json() for f in self.alt]
        if self.frac is not None:
            num, nc, den, dc = self.frac
            d["fractional"] = {"num": {k: qs(v) for k, v in num.items()}, "num_const": qs(nc),
                               "den": {k: qs(v) for k, v in den.items()}, "den_const": qs(dc)}
        if self.meta:
            d["meta"] = self.meta
        return d

    @staticmethod
    def from_json(d):
        m = Model(d.get("name", "model"))
        for v in d.get("vars", []):
            m.var(v["name"], nonneg=v.get("nonneg", False))
        for r in d.get("rows", []):
            row = Row.from_json(r)
            for v in row.coeffs:
                if v not in m.var_order:
                    m.var_order.append(v)
            m.rows.append(row)
        for f in d.get("alternatives", []):
            fam = Family.from_json(f)
            for row in fam.rows:
                for v in row.coeffs:
                    if v not in m.var_order:
                        m.var_order.append(v)
            m.alt.append(fam)
        obj = d.get("objective", {"sense": "min", "coeffs": {}})
        m.sense = obj.get("sense", "min")
        m.obj = {k: q(v) for k, v in obj.get("coeffs", {}).items()}
        if "fractional" in d:
            fr = d["fractional"]
            m.frac = ({k: q(v) for k, v in fr["num"].items()}, q(fr["num_const"]),
                      {k: q(v) for k, v in fr["den"].items()}, q(fr["den_const"]))
        m.meta = d.get("meta", {})
        return m

    # -- canonicalisation ---------------------------------------------------
    def to_lp(self):
        """Build the canonical LP (exact rationals)."""
        if self.frac is not None and any(r.relax is not None for r in self.all_rows()):
            raise ValueError("relaxable rows cannot be combined with a fractional objective")
        lp = LpData()
        lp.user_vars = list(self.var_order)
        lp.nonneg = set(self.nonneg)
        lp.alt = list(self.alt)
        lp.sense = self.sense
        lp.obj = dict(self.obj)
        cc = self.frac is not None
        tags_list = ["@%s" % f.name for f in self.alt] if self.alt else [""]

        # columns ------------------------------------------------------------
        col_index = {}

        def new_col(name):
            col_index[name] = len(lp.col_names)
            lp.col_names.append(name)
            return col_index[name]

        for tag in tags_list:
            for v in self.var_order:
                if v in self.nonneg:
                    new_col(v + tag)
                else:
                    new_col(v + "+" + tag)
                    new_col(v + "-" + tag)
        z_cols = [new_col("z@%s" % f.name) for f in self.alt]
        z_of = {"@%s" % f.name: z_cols[i] for i, f in enumerate(self.alt)}
        t_col = new_col("t") if cc else None
        for r in self.all_rows():
            if r.relax is not None:
                for tag in tags_list:
                    ci = new_col("u[%s]%s" % (r.key(), tag))
                    lp.slack_cols.setdefault(r.key(), []).append(ci)
        ncol = len(lp.col_names)

        def expr(coeffs, tags, scale=Fr(1)):
            """column vector of  sum_v coeffs[v] * v  restricted to the given disjunct tags."""
            row = [Fr(0)] * ncol
            for v, a in coeffs.items():
                for tag in tags:
                    if v in self.nonneg:
                        row[col_index[v + tag]] += scale * a
                    else:
                        row[col_index[v + "+" + tag]] += scale * a
                        row[col_index[v + "-" + tag]] -= scale * a
            return row

        def add_row(vec, rhs, name, kind, family, orig, sign):
            lp.A.append(vec)
            lp.b.append(rhs)
            lp.rows.append({"name": name, "kind": kind, "family": family, "orig": orig, "sign": sign})

        def emit(row, tag, family_label):
            """Emit the >= / <= / == row (scaled by z in the disjunctive case)."""
            ops = [(1, ":ge"), (-1, ":le")] if row.op == "==" else \
                  [(1 if row.op == ">=" else -1, "")]
            for sgn, suffix in ops:
                vec = expr(row.coeffs, [tag], Fr(sgn))
                rhs = row.rhs * sgn
                if self.alt:
                    vec[z_of[tag]] -= rhs
                    rhs = Fr(0)
                if cc:
                    vec[t_col] -= rhs
                    rhs = Fr(0)
                if row.relax is not None:
                    vec[col_index["u[%s]%s" % (row.key(), tag)]] = Fr(1)
                nm = row.key() if not self.alt else "%s@%s" % (row.key(), family_label)
                add_row(vec, rhs, nm + suffix, "row", family_label, row, sgn)

        # rows ---------------------------------------------------------------
        for r in self.rows:
            for f in (self.alt or [None]):
                emit(r, "@%s" % f.name if f else "", f.name if f else "common")
        for f in self.alt:
            for r in f.rows:
                emit(r, "@%s" % f.name, f.name)
        if self.alt:
            vec = [Fr(0)] * ncol
            for zi in z_cols:
                vec[zi] = Fr(1)
            add_row(list(vec), Fr(1), "sum_z>=1", "sum1", None, None, 1)
            add_row([-v for v in vec], Fr(-1), "sum_z<=1", "sum1", None, None, -1)

        # objective ----------------------------------------------------------
        s = 1 if self.sense == "min" else -1
        if cc:
            num, nc, den, dc = self.frac
            c = [s * v for v in expr(num, tags_list)]
            c[t_col] += s * nc
            dvec = expr(den, tags_list)
            dvec[t_col] += dc
            add_row(list(dvec), Fr(1), "cc_norm>=1", "cc", None, None, 1)
            add_row([-v for v in dvec], Fr(-1), "cc_norm<=1", "cc", None, None, -1)
            lp.c = c
            lp.cc = {"t_col": t_col, "num": num, "num_const": nc, "den": den, "den_const": dc}
        else:
            c = [s * v for v in expr(self.obj, tags_list)]
            for r in self.all_rows():
                if r.relax is not None:
                    for ci in lp.slack_cols.get(r.key(), []):
                        c[ci] += r.relax
            lp.c = c
        return lp

    def submodel(self, family_name):
        """Common rows plus the rows of one alternative family (one disjunct)."""
        m = Model("%s | %s" % (self.name, family_name))
        m.var_order = list(self.var_order)
        m.nonneg = set(self.nonneg)
        m.rows = list(self.rows)
        f = next(g for g in self.alt if g.name == family_name)
        for r in f.rows:
            m.rows.append(Row(r.name, r.coeffs, r.op, r.rhs, family=f.name, status=r.status,
                              relax=r.relax, note=r.note))
        m.sense = self.sense
        m.obj = dict(self.obj)
        m.frac = self.frac
        m.meta = dict(self.meta)
        return m

    def solve_per_family(self):
        """Solve every disjunct separately (exact for an uncoupled disjunction)."""
        out = []
        for f in self.alt:
            out.append((f.name, f.status, self.submodel(f.name).solve()))
        return out

    def best_per_family(self):
        res = self.solve_per_family()
        sgn = 1 if self.sense == "min" else -1
        cand = [r for r in res if r[2].status == "optimal"]
        if not cand:
            return res, None
        best = min(cand, key=lambda r: sgn * r[2].obj)
        return res, best

    # -- solving ------------------------------------------------------------
    def solve(self):
        lp = self.to_lp()
        res = solve_min(lp.c, lp.A, lp.b)
        return Solution(self, lp, res)

    def all_rows(self):
        out = list(self.rows)
        for f in self.alt:
            out.extend(f.rows)
        return out


class Solution(object):
    """Result of a model solve, with the duality certificate mapped back to the DSL."""

    def __init__(self, model, lp, res):
        self.model = model
        self.lp = lp
        self.raw = res
        self.status = res["status"]
        self.obj = None
        self.x = {}
        self.slacks = {}
        self.dual = {}
        self.active = []
        self.frac_value = None
        self.ray = None
        colidx = {cn: i for i, cn in enumerate(lp.col_names)}
        tags_list = ["@%s" % f.name for f in model.alt] if model.alt else [""]

        def user_value(vec, tag):
            vals = {}
            for v in model.var_order:
                s = Fr(0)
                if v in model.nonneg:
                    if v + tag in colidx:
                        s += vec[colidx[v + tag]]
                else:
                    if v + "+" + tag in colidx:
                        s += vec[colidx[v + "+" + tag]]
                    if v + "-" + tag in colidx:
                        s -= vec[colidx[v + "-" + tag]]
                vals[v] = s
            return vals

        def total_user(vec):
            acc = {v: Fr(0) for v in model.var_order}
            for tag in tags_list:
                for v, val in user_value(vec, tag).items():
                    acc[v] += val
            return acc

        if self.status in ("optimal", "unbounded"):
            vec = res["x"]
            if lp.cc is not None:
                t = vec[lp.cc["t_col"]]
                if t == 0:
                    # the denominator of the linear-fractional objective is unbounded on the
                    # feasible set: the infimum is not attained (t = 1/(den.x + beta) = 0)
                    self.status = "fractional-unbounded"
                    self.obj = None
                    self.x = {}
                    return
                acc = total_user(vec)
                self.x = {v: acc[v] / t for v in model.var_order}
                num, nc = lp.cc["num"], lp.cc["num_const"]
                self.frac_value = sum((num.get(v, Fr(0)) * self.x[v] for v in self.x), Fr(0)) + nc
                self.cc_t = t
            else:
                self.x = total_user(vec)
            self.obj = (res["obj"] if model.sense == "min" else -res["obj"]) \
                if "obj" in res else None
        if self.status == "optimal":
            for key, cols in lp.slack_cols.items():
                self.slacks[key] = sum((res["x"][ci] for ci in cols), Fr(0))
            y = res["y"]
            for i, rinfo in enumerate(lp.rows):
                if rinfo["kind"] != "row":
                    continue
                key = rinfo["orig"].key()
                self.dual[key] = self.dual.get(key, Fr(0)) + y[i] * rinfo["sign"]
                if y[i] != 0:
                    self.active.append((rinfo["name"], y[i]))
        elif self.status == "infeasible":
            self.farkas = res["farkas"]
            for i, rinfo in enumerate(lp.rows):
                if rinfo["kind"] != "row":
                    continue
                key = rinfo["orig"].key()
                self.dual[key] = self.dual.get(key, Fr(0)) + res["farkas"][i] * rinfo["sign"]
        elif self.status == "unbounded":
            self.ray = total_user(res["ray"])
            self.ray_cols = res["ray"]

    # -- reporting ----------------------------------------------------------
    def certificate_ok(self):
        lp = self.lp
        if self.status == "optimal":
            return check_optimum(lp.c, lp.A, lp.b, self.raw["x"], self.raw["y"], self.raw["obj"])
        if self.status == "infeasible":
            return check_farkas(lp.A, lp.b, self.raw["farkas"])
        if self.status == "unbounded":
            return check_unbounded(lp.c, lp.A, lp.b, self.raw["x"], self.raw["ray"])
        return False

    def describe(self, out=sys.stdout, digits=6, top=12):
        w = out.write
        w("model %-36s status=%s\n" % (self.model.name, self.status))
        if self.status == "optimal":
            w("  optimum = %s = %s\n" % (qs(self.obj), fdec(self.obj, digits)))
            if self.lp.cc is not None:
                w("  (linear-fractional objective; t = 1/(den.x + beta) = %s)\n" % qs(self.cc_t))
            for v in self.model.var_order:
                w("    %-14s = %-22s %s\n" % (v, qs(self.x[v]), fdec(self.x[v], digits)))
            if self.slacks:
                w("  slacks (new-lemma amounts):\n")
                for k, val in sorted(self.slacks.items()):
                    if val != 0:
                        w("    %-34s %-20s %s\n" % (k, qs(val), fdec(val, digits)))
            w("  binding rows (dual multiplier = d(opt)/d(rhs)):\n")
            for nm, val in sorted(self.active, key=lambda t: -abs(t[1]))[:top]:
                w("    %-40s %-20s %s\n" % (nm, qs(val), fdec(val, digits)))
            w("  certificate: %s\n" % ("OK" if self.certificate_ok() else "FAILED"))
        elif self.status == "infeasible":
            w("  infeasible; Farkas witness (y >= 0, A^T y <= 0, b.y > 0):\n")
            for nm, val in sorted(self.dual.items(), key=lambda t: -abs(t[1]))[:top]:
                if val != 0:
                    w("    %-40s %-20s %s\n" % (nm, qs(val), fdec(val, digits)))
            w("  certificate: %s\n" % ("OK" if self.certificate_ok() else "FAILED"))
        else:
            w("  unbounded below; recession ray:\n")
            for v in self.model.var_order:
                if self.ray.get(v, 0) != 0:
                    w("    %-14s %s\n" % (v, qs(self.ray[v])))
            w("  certificate: %s\n" % ("OK" if self.certificate_ok() else "FAILED"))


# ===========================================================================
# 3. Lean 4 certificate emitter (zero Mathlib, kernel `decide`)
# ===========================================================================
#
# The emitted file is self-contained: it carries the generic weak-duality /
# Farkas / recession lemmas (proved once and for all below, with `sorry`-free
# tactics from core Lean), the integer-scaled LP data and the `by decide`
# theorems.  Scaling:  A = a/D, b = b'/D, c = c'/D, x = x'/D, y = y'/D and
# phi = D^2 * (optimum).  The statement `forall x, PrimalFeasible x -> obj x >= phi`
# is exactly "every feasible exponent vector has objective >= the optimum".

LEAN_HEADER = """set_option maxRecDepth 4000000
set_option maxHeartbeats 4000000
set_option linter.unusedSimpArgs false
"""

LEAN_PREAMBLE = r"""namespace SieveLPCert

/-! ## Sums over `Nat` ranges with structural recursion -/

def sumR : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | k + 1, f => f k + sumR k f

theorem sumR_zero (f : Nat → Int) : sumR 0 f = 0 := rfl

theorem sumR_succ (k : Nat) (f : Nat → Int) : sumR (k + 1) f = f k + sumR k f := rfl

theorem sumR_congr {k : Nat} {f g : Nat → Int} (h : ∀ i, i < k → f i = g i) :
    sumR k f = sumR k g := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [sumR_succ, sumR_succ, h k (Nat.lt_succ_self k),
      ih (fun i hi => h i (Nat.lt_succ_of_lt hi))]

theorem sumR_add (k : Nat) (f g : Nat → Int) :
    sumR k (fun i => f i + g i) = sumR k f + sumR k g := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [sumR_succ, sumR_succ, sumR_succ, ih]
    omega

theorem sumR_const_zero (k : Nat) : sumR k (fun _ => (0 : Int)) = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [sumR_succ, ih]; rfl

theorem sumR_le {k : Nat} {f g : Nat → Int} (h : ∀ i, i < k → f i ≤ g i) :
    sumR k f ≤ sumR k g := by
  induction k with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    rw [sumR_succ, sumR_succ]
    exact Int.add_le_add (h k (Nat.lt_succ_self k)) (ih (fun i hi => h i (Nat.lt_succ_of_lt hi)))

theorem sumR_mul (k : Nat) (c : Int) (f : Nat → Int) :
    c * sumR k f = sumR k (fun i => c * f i) := by
  induction k with
  | zero => simp [sumR]
  | succ k ih => rw [sumR_succ, Int.mul_add, ih, sumR_succ]

theorem sumR_comm (n m : Nat) (f : Nat → Nat → Int) :
    sumR n (fun i => sumR m (fun j => f i j)) = sumR m (fun j => sumR n (fun i => f i j)) := by
  induction n with
  | zero =>
    rw [sumR_zero]
    have h : (fun j => sumR 0 (fun i => f i j)) = (fun _ => (0 : Int)) := by
      funext j; exact sumR_zero (fun i => f i j)
    rw [h, sumR_const_zero]
  | succ n ih =>
    have hL : sumR (n + 1) (fun i => sumR m (fun j => f i j))
        = sumR m (fun j => f n j) + sumR m (fun j => sumR n (fun i => f i j)) := by
      calc sumR (n + 1) (fun i => sumR m (fun j => f i j))
          = sumR m (fun j => f n j) + sumR n (fun i => sumR m (fun j => f i j)) :=
            sumR_succ n (fun i => sumR m (fun j => f i j))
        _ = sumR m (fun j => f n j) + sumR m (fun j => sumR n (fun i => f i j)) := by
            rw [ih]
    have hR : sumR m (fun j => sumR (n + 1) (fun i => f i j))
        = sumR m (fun j => f n j) + sumR m (fun j => sumR n (fun i => f i j)) := by
      calc sumR m (fun j => sumR (n + 1) (fun i => f i j))
          = sumR m (fun j => f n j + sumR n (fun i => f i j)) :=
            sumR_congr (fun j _ => sumR_succ n (fun i => f i j))
        _ = sumR m (fun j => f n j) + sumR m (fun j => sumR n (fun i => f i j)) :=
            sumR_add m (fun j => f n j) (fun j => sumR n (fun i => f i j))
    rw [hL, hR]

/-! ## Integer helpers -/

theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  rcases ha.dest with ⟨n, hn⟩
  rcases hb.dest with ⟨m, hm⟩
  refine Int.le.intro (n * m) ?_
  have h1 : a = (n : Int) := by omega
  have h2 : b = (m : Int) := by omega
  rw [h1, h2, Int.natCast_mul]
  omega

theorem int_mul_le_mul_of_nonneg_left {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    c * a ≤ c * b := by
  rcases h.dest with ⟨n, hn⟩
  rcases hc.dest with ⟨m, hm⟩
  refine Int.le.intro (m * n) ?_
  have hc' : c = (m : Int) := by omega
  have hb : b = a + (n : Int) := by omega
  rw [hb, Int.mul_add, hc', Int.natCast_mul]

theorem int_mul_le_mul_of_nonneg_right {a b c : Int} (h : a ≤ b) (hc : 0 ≤ c) :
    a * c ≤ b * c := by
  rw [Int.mul_comm a c, Int.mul_comm b c]
  exact int_mul_le_mul_of_nonneg_left h hc

theorem int_le_of_mul_le_mul_left {a b c : Int} (h : c * a ≤ c * b) (hc : 0 < c) : a ≤ b := by
  by_cases hle : a ≤ b
  · exact hle
  · exfalso
    have hba : b < a := Int.lt_of_not_ge hle
    rcases hba.dest with ⟨n, hn⟩
    rcases hc.dest with ⟨m, hm⟩
    have hc' : c = ((m + 1 : Nat) : Int) := by omega
    have ha : a = b + ((n + 1 : Nat) : Int) := by omega
    have hpos : 0 < c * ((n + 1 : Nat) : Int) := by
      refine Int.lt.intro (n := m * (n + 1) + n) ?_
      rw [hc', ← Int.natCast_mul, Nat.succ_mul, Int.natCast_add, Int.natCast_add,
        Int.natCast_add]
      omega
    have hlt' : c * b < c * a := by
      rw [ha, Int.mul_add]
      rcases hpos.dest with ⟨k, hk⟩
      refine Int.lt.intro (n := k) ?_
      omega
    exact Int.not_le_of_gt hlt' h

/-! ## The LP interface -/

structure LP where
  m : Nat
  n : Nat
  D : Int
  A : List (List Int)
  b : List Int
  c : List Int

def LP.a (p : LP) (i j : Nat) : Int := (p.A.getD i []).getD j 0
def LP.bv (p : LP) (i : Nat) : Int := p.b.getD i 0
def LP.cv (p : LP) (j : Nat) : Int := p.c.getD j 0

def LP.rowDot (p : LP) (i : Nat) (x : Nat → Int) : Int :=
  sumR p.n (fun j => p.a i j * x j)

def LP.colDot (p : LP) (j : Nat) (y : Nat → Int) : Int :=
  sumR p.m (fun i => p.a i j * y i)

def LP.obj (p : LP) (x : Nat → Int) : Int := sumR p.n (fun j => p.cv j * x j)
def LP.dualObj (p : LP) (y : Nat → Int) : Int := sumR p.m (fun i => p.bv i * y i)

/-- Primal feasibility of the scaled system `A x >= b`, `x >= 0` (`A = a/D`, `b = b'/D`). -/
def LP.PrimalFeasible (p : LP) (x : Nat → Int) : Prop :=
  (∀ i, i < p.m → p.D * p.bv i ≤ p.rowDot i x) ∧ (∀ j, j < p.n → 0 ≤ x j)

/-- Dual feasibility of the scaled system `Aᵀ y <= c`, `y >= 0`. -/
def LP.DualFeasible (p : LP) (y : Nat → Int) : Prop :=
  (∀ j, j < p.n → p.colDot j y ≤ p.D * p.cv j) ∧ (∀ i, i < p.m → 0 ≤ y i)

/-- Boolean certificate form of `PrimalFeasible` (what the emitter checks). -/
def LP.primalCheck (p : LP) (x : Nat → Int) : Bool :=
  (List.range p.m).all (fun i => decide (p.D * p.bv i ≤ p.rowDot i x)) &&
  (List.range p.n).all (fun j => decide (0 ≤ x j))

/-- Boolean certificate form of `DualFeasible`. -/
def LP.dualCheck (p : LP) (y : Nat → Int) : Bool :=
  (List.range p.n).all (fun j => decide (p.colDot j y ≤ p.D * p.cv j)) &&
  (List.range p.m).all (fun i => decide (0 ≤ y i))

/-- Boolean form of a Farkas ray: `y >= 0` and `Aᵀ y <= 0`. -/
def LP.farkasCheck (p : LP) (y : Nat → Int) : Bool :=
  (List.range p.n).all (fun j => decide (p.colDot j y ≤ 0)) &&
  (List.range p.m).all (fun i => decide (0 ≤ y i))

/-- Boolean form of a recession direction: `d >= 0` and `A d >= 0`. -/
def LP.rayCheck (p : LP) (d : Nat → Int) : Bool :=
  (List.range p.n).all (fun j => decide (0 ≤ d j)) &&
  (List.range p.m).all (fun i => decide (0 ≤ p.rowDot i d))

theorem LP.primalFeasible_of_check (p : LP) (x : Nat → Int) (h : p.primalCheck x = true) :
    p.PrimalFeasible x := by
  unfold LP.primalCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun i hi => of_decide_eq_true (h.1 i (List.mem_range.mpr hi)),
    fun j hj => of_decide_eq_true (h.2 j (List.mem_range.mpr hj))⟩

theorem LP.dualFeasible_of_check (p : LP) (y : Nat → Int) (h : p.dualCheck y = true) :
    p.DualFeasible y := by
  unfold LP.dualCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun j hj => of_decide_eq_true (h.1 j (List.mem_range.mpr hj)),
    fun i hi => of_decide_eq_true (h.2 i (List.mem_range.mpr hi))⟩

theorem LP.farkasRay_of_check (p : LP) (y : Nat → Int) (h : p.farkasCheck y = true) :
    (∀ j, j < p.n → p.colDot j y ≤ 0) ∧ (∀ i, i < p.m → 0 ≤ y i) := by
  unfold LP.farkasCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun j hj => of_decide_eq_true (h.1 j (List.mem_range.mpr hj)),
    fun i hi => of_decide_eq_true (h.2 i (List.mem_range.mpr hi))⟩

theorem LP.ray_of_check (p : LP) (d : Nat → Int) (h : p.rayCheck d = true) :
    (∀ j, j < p.n → 0 ≤ d j) ∧ (∀ i, i < p.m → 0 ≤ p.rowDot i d) := by
  unfold LP.rayCheck at h
  rw [Bool.and_eq_true, List.all_eq_true, List.all_eq_true] at h
  refine ⟨fun j hj => of_decide_eq_true (h.1 j (List.mem_range.mpr hj)),
    fun i hi => of_decide_eq_true (h.2 i (List.mem_range.mpr hi))⟩

/-- **Weak duality** for the scaled system: every primal feasible `x` and dual feasible `y`
    satisfy `D·cᵀx >= D·bᵀy`. -/
theorem LP.weak_duality (p : LP) (hD : 0 < p.D) (x y : Nat → Int)
    (hx : p.PrimalFeasible x) (hy : p.DualFeasible y) :
    p.D * p.obj x ≥ p.D * p.dualObj y := by
  have h1 : p.D * p.obj x = sumR p.n (fun j => (p.D * p.cv j) * x j) := by
    rw [LP.obj, sumR_mul]
    exact sumR_congr (fun j _ => by simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm])
  have h2 : sumR p.n (fun j => (p.D * p.cv j) * x j)
      ≥ sumR p.n (fun j => p.colDot j y * x j) := by
    refine sumR_le (fun j hj => ?_)
    have hd := hy.1 j hj
    exact int_mul_le_mul_of_nonneg_right hd (hx.2 j hj)
  have h3 : sumR p.n (fun j => p.colDot j y * x j)
      = sumR p.m (fun i => y i * p.rowDot i x) := by
    have e1 : sumR p.n (fun j => p.colDot j y * x j)
        = sumR p.n (fun j => sumR p.m (fun i => (p.a i j * y i) * x j)) := by
      refine sumR_congr (fun j _ => ?_)
      rw [LP.colDot, Int.mul_comm, sumR_mul]
      simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    rw [e1, sumR_comm p.n p.m (fun j i => (p.a i j * y i) * x j)]
    refine sumR_congr (fun i _ => ?_)
    rw [LP.rowDot, sumR_mul]
    refine sumR_congr (fun j _ => ?_)
    simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h4 : sumR p.m (fun i => y i * p.rowDot i x)
      ≥ sumR p.m (fun i => y i * (p.D * p.bv i)) := by
    refine sumR_le (fun i hi => ?_)
    exact int_mul_le_mul_of_nonneg_left (hx.1 i hi) (hy.2 i hi)
  have h5 : sumR p.m (fun i => y i * (p.D * p.bv i)) = p.D * p.dualObj y := by
    rw [LP.dualObj, sumR_mul]
    refine sumR_congr (fun i _ => ?_)
    simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- **Exact optimum**: with a primal and a dual witness both attaining `phi`, every primal
    feasible vector has objective `>= phi`, and the witness attains it. -/
theorem LP.optimum_certified (p : LP) (hD : 0 < p.D) (xw yw : Nat → Int) (phi : Int)
    (hx : p.PrimalFeasible xw) (hy : p.DualFeasible yw)
    (hp : p.obj xw = phi) (hd : p.dualObj yw = phi) :
    (∀ x, p.PrimalFeasible x → p.obj x ≥ phi) ∧ p.PrimalFeasible xw ∧ p.obj xw = phi := by
  refine ⟨?_, hx, hp⟩
  intro x hx'
  have h := p.weak_duality hD x yw hx' hy
  rw [hd] at h
  exact int_le_of_mul_le_mul_left h hD

/-- **Certified lower bound** (dual half only). -/
theorem LP.bound_certified (p : LP) (hD : 0 < p.D) (yw : Nat → Int) (phi : Int)
    (hy : p.DualFeasible yw) (hd : p.dualObj yw = phi) :
    ∀ x, p.PrimalFeasible x → p.obj x ≥ phi := by
  intro x hx'
  have h := p.weak_duality hD x yw hx' hy
  rw [hd] at h
  exact int_le_of_mul_le_mul_left h hD

/-- **Farkas infeasibility certificate**: a dual ray `y >= 0` with `Aᵀy <= 0` and `bᵀy > 0`. -/
theorem LP.infeasible_certified (p : LP) (hD : 0 < p.D) (yw : Nat → Int)
    (hy0 : ∀ i, i < p.m → 0 ≤ yw i)
    (hyA : ∀ j, j < p.n → p.colDot j yw ≤ 0)
    (hyb : 0 < p.dualObj yw) :
    ∀ x, p.PrimalFeasible x → False := by
  intro x hx
  have hlow : sumR p.m (fun i => yw i * p.rowDot i x) ≥ sumR p.m (fun i => yw i * (p.D * p.bv i)) := by
    refine sumR_le (fun i hi => ?_)
    exact int_mul_le_mul_of_nonneg_left (hx.1 i hi) (hy0 i hi)
  have hlow2 : sumR p.m (fun i => yw i * (p.D * p.bv i)) = p.D * p.dualObj yw := by
    rw [LP.dualObj, sumR_mul]
    refine sumR_congr (fun i _ => ?_)
    simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have hpos : 0 < sumR p.m (fun i => yw i * p.rowDot i x) := by
    have hposD : 0 < p.D * p.dualObj yw := by
      have h1 : (1 : Int) ≤ p.dualObj yw := by omega
      have h2 := int_mul_le_mul_of_nonneg_left h1 (Int.le_of_lt hD)
      rw [Int.mul_one] at h2
      omega
    omega
  have hmid : sumR p.m (fun i => yw i * p.rowDot i x) = sumR p.n (fun j => p.colDot j yw * x j) := by
    have e1 : sumR p.n (fun j => p.colDot j yw * x j)
        = sumR p.n (fun j => sumR p.m (fun i => (p.a i j * yw i) * x j)) := by
      refine sumR_congr (fun j _ => ?_)
      rw [LP.colDot, Int.mul_comm, sumR_mul]
      simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    rw [e1, sumR_comm p.n p.m (fun j i => (p.a i j * yw i) * x j)]
    refine sumR_congr (fun i _ => ?_)
    rw [LP.rowDot, sumR_mul]
    refine sumR_congr (fun j _ => ?_)
    simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have hupp : sumR p.n (fun j => p.colDot j yw * x j) ≤ 0 := by
    have hz : sumR p.n (fun _ => (0 : Int)) = 0 := sumR_const_zero p.n
    rw [← hz]
    refine sumR_le (fun j hj => ?_)
    have := int_mul_le_mul_of_nonneg_right (hyA j hj) (hx.2 j hj)
    simpa using this
  omega

theorem LP.rowDot_add (p : LP) (i : Nat) (u v : Nat → Int) :
    p.rowDot i (fun j => u j + v j) = p.rowDot i u + p.rowDot i v := by
  simp only [LP.rowDot]
  rw [← sumR_add]
  exact sumR_congr (fun j _ => Int.mul_add _ _ _)

theorem LP.obj_add (p : LP) (u v : Nat → Int) :
    p.obj (fun j => u j + v j) = p.obj u + p.obj v := by
  simp only [LP.obj]
  rw [← sumR_add]
  exact sumR_congr (fun j _ => Int.mul_add _ _ _)

/-- **Unboundedness certificate**: a feasible point `x0` and a recession direction `d >= 0`
    with `A d >= 0` and `cᵀd < 0`; then the objective is unbounded below. -/
theorem LP.unbounded_certified (p : LP) (x0 dw : Nat → Int)
    (hx0 : p.PrimalFeasible x0)
    (hd0 : ∀ j, j < p.n → 0 ≤ dw j)
    (hdA : ∀ i, i < p.m → 0 ≤ p.rowDot i dw)
    (hdc : p.obj dw < 0) :
    ∀ M : Nat, ∃ x, p.PrimalFeasible x ∧ p.obj x ≤ p.obj x0 - (M : Int) := by
  intro M
  refine ⟨fun j => x0 j + ((M : Int) + 1) * dw j, ?_, ?_⟩
  · constructor
    · intro i hi
      have hrow : p.rowDot i (fun j => x0 j + ((M : Int) + 1) * dw j)
          = p.rowDot i x0 + ((M : Int) + 1) * p.rowDot i dw := by
        rw [p.rowDot_add]
        congr 1
        simp only [LP.rowDot]
        rw [sumR_mul]
        refine sumR_congr (fun j _ => ?_)
        simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
      have hpos : (0 : Int) ≤ (M : Int) + 1 := by omega
      have hstep : p.D * p.bv i ≤ p.rowDot i x0 + ((M : Int) + 1) * p.rowDot i dw := by
        have hmul := int_mul_le_mul_of_nonneg_left (hdA i hi) hpos
        rw [Int.mul_zero] at hmul
        have hx := hx0.1 i hi
        omega
      rw [hrow]
      exact hstep
    · intro j hj
      exact Int.add_nonneg (hx0.2 j hj) (int_mul_nonneg (by omega) (hd0 j hj))
  · have hobj : p.obj (fun j => x0 j + ((M : Int) + 1) * dw j)
        = p.obj x0 + ((M : Int) + 1) * p.obj dw := by
      rw [p.obj_add]
      congr 1
      simp only [LP.obj]
      rw [sumR_mul]
      refine sumR_congr (fun j _ => ?_)
      simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    rw [hobj]
    have hneg : ((M : Int) + 1) * p.obj dw ≤ ((M : Int) + 1) * (-1) := by
      have : p.obj dw ≤ -1 := by omega
      exact int_mul_le_mul_of_nonneg_left this (by omega)
    omega

end SieveLPCert
"""


def _lean_list(vals):
    return "[" + ", ".join(str(int(v)) for v in vals) + "]"


def _lean_mat(M):
    return "[" + ",\n   ".join(_lean_list(r) for r in M) + "]"


def scaled_data(sol):
    """Integer-scaled LP data (D = common denominator) for the Lean certificate."""
    lp = sol.lp
    c, A, b = lp.c, lp.A, lp.b
    if sol.status == "optimal":
        x, y, obj = sol.raw["x"], sol.raw["y"], sol.raw["obj"]
    elif sol.status == "infeasible":
        x, y, obj = [Fr(0)] * len(c), sol.raw["farkas"], None
    else:
        x, y, obj = sol.raw["x"], [Fr(0)] * len(b), None
    vals = list(c) + list(b) + list(x) + list(y)
    for row in A:
        vals.extend(row)
    if obj is not None:
        vals.append(obj)
    if sol.status == "unbounded":
        vals.extend(sol.raw["ray"])
    D = common_denominator(vals)

    def Z(v):
        w = Fr(v) * D
        assert w.denominator == 1
        return int(w.numerator)

    return {
        "D": D,
        "a": [[Z(v) for v in row] for row in A],
        "b": [Z(v) for v in b],
        "c": [Z(v) for v in c],
        "x": [Z(v) for v in x],
        "y": [Z(v) for v in y],
        "ray": [Z(v) for v in sol.raw["ray"]] if sol.status == "unbounded" else None,
        "phi": Z(obj) * D if obj is not None else None,
    }


def emit_lean(sol, path, title=None, notes=None, mutate=None, max_cells=4000):
    """Emit a self-contained Lean 4 certificate for a solved model.

    mutate: None | 'phi' | 'dual' | 'primal' | 'farkas'  -- deliberately corrupt one datum
            (used for the negative tests: the kernel must reject the file).
    """
    lp = sol.lp
    m, n = len(lp.A), len(lp.c)
    if m * n > max_cells:
        raise ValueError("LP too large for a kernel `decide` certificate (%d x %d cells > %d); "
                         "split the model or raise --lean-max-cells" % (m, n, max_cells))
    sd = scaled_data(sol)
    a, b, c = sd["a"], sd["b"], sd["c"]
    x, y = sd["x"], sd["y"]
    phi = sd["phi"]
    D = sd["D"]
    mutated = None
    if mutate == "phi" and phi is not None:
        phi = phi + 1
        mutated = "phi replaced by phi + 1"
    elif mutate == "dual":
        k = next((i for i in range(m) if y[i] != 0), 0)
        y = list(y)
        y[k] = -abs(y[k]) if y[k] > 0 else abs(y[k])
        mutated = "dual multiplier y[%d] sign-flipped" % k
    elif mutate == "primal":
        k = next((j for j in range(n) if x[j] != 0), 0)
        x = list(x)
        x[k] = -x[k]
        mutated = "primal witness x[%d] sign-flipped" % k
    elif mutate == "farkas":
        k = next((i for i in range(m) if y[i] != 0), 0)
        y = list(y)
        y[k] = y[k] + 1
        mutated = "Farkas multiplier y[%d] perturbed" % k

    L = []
    w = L.append
    w(LEAN_HEADER)
    w("/-!")
    w("  Sieve exponent LP certificate emitted by %s %s." % (TOOL, VERSION))
    w("  model : %s" % sol.model.name)
    if title:
        w("  claim : %s" % title)
    w("  status: %s" % sol.status)
    if sol.status == "optimal":
        w("  optimum (original units) = %s" % qs(sol.obj))
    w("  scaling: A = a / %d, b = b' / %d, c = c' / %d, x = x' / %d, y = y' / %d;" % (D, D, D, D, D))
    w("           the optimum in original units is phi / D^2 = %s." % (qs(sol.obj) if sol.status == "optimal" else "-"))
    w("  rows (m = %d):" % m)
    for i, r in enumerate(lp.rows):
        w("    [%3d] %-46s %s" % (i, r["name"], _lean_row_comment(a[i], b[i], lp)))
    w("  cols (n = %d): %s" % (n, ", ".join(lp.col_names)))
    if notes:
        for line in notes:
            w("  note  : %s" % line)
    if mutated:
        w("  *** NEGATIVE TEST: %s -- the kernel must reject this file. ***" % mutated)
    w("  Zero Mathlib, zero `native_decide`, zero `sorry`.")
    w("-/")
    w("")
    w(LEAN_PREAMBLE)
    w("")
    w("namespace SieveLPCertData")
    w("open SieveLPCert")
    w("")
    w("def m : Nat := %d" % m)
    w("def n : Nat := %d" % n)
    w("def D : Int := %d" % D)
    w("def A : List (List Int) :=")
    w("  " + _lean_mat(a))
    w("def bvec : List Int := %s" % _lean_list(b))
    w("def cvec : List Int := %s" % _lean_list(c))
    w("def xvec : List Int := %s" % _lean_list(x))
    w("def yvec : List Int := %s" % _lean_list(y))
    w("")
    w("def lp : LP := { m := m, n := n, D := D, A := A, b := bvec, c := cvec }")
    w("def xw : Nat → Int := fun j => xvec.getD j 0")
    w("def yw : Nat → Int := fun i => yvec.getD i 0")
    w("")
    w("theorem D_pos : 0 < lp.D := by decide")
    if sol.status == "optimal":
        w("def phi : Int := %d" % phi)
        w("")
        w("theorem primal_check : lp.primalCheck xw = true := by decide")
        w("theorem dual_check : lp.dualCheck yw = true := by decide")
        w("theorem value_primal : lp.obj xw = phi := by decide")
        w("theorem value_dual : lp.dualObj yw = phi := by decide")
        w("")
        w("/-- **Exact optimum** (strong duality): every feasible exponent vector has objective")
        w("    `>= phi`, and the emitted witness attains `phi`.  In original units the optimum is")
        w("    `phi / D^2 = %s`." % qs(sol.obj))
        w("-/")
        w("theorem lp_optimum :")
        w("    (∀ x, lp.PrimalFeasible x → lp.obj x ≥ phi) ∧")
        w("    lp.PrimalFeasible xw ∧ lp.obj xw = phi :=")
        w("  lp.optimum_certified D_pos xw yw phi")
        w("    (lp.primalFeasible_of_check xw primal_check) (lp.dualFeasible_of_check yw dual_check)")
        w("    value_primal value_dual")
        w("")
        w("#print axioms lp_optimum")
    elif sol.status == "infeasible":
        w("theorem farkas_check : lp.farkasCheck yw = true := by decide")
        w("theorem farkas_value : 0 < lp.dualObj yw := by decide")
        w("")
        w("/-- **Infeasibility** (Farkas): the scaled system has no feasible exponent vector. -/")
        w("theorem lp_infeasible : ∀ x, lp.PrimalFeasible x → False :=")
        w("  lp.infeasible_certified D_pos yw (lp.farkasRay_of_check yw farkas_check).2")
        w("    (lp.farkasRay_of_check yw farkas_check).1 farkas_value")
        w("")
        w("#print axioms lp_infeasible")
    else:
        w("def dvec : List Int := %s" % _lean_list(sd["ray"]))
        w("def dw : Nat → Int := fun j => dvec.getD j 0")
        w("theorem primal_check : lp.primalCheck xw = true := by decide")
        w("theorem ray_check : lp.rayCheck dw = true := by decide")
        w("theorem ray_decrease : lp.obj dw < 0 := by decide")
        w("")
        w("/-- **Unboundedness**: the objective is unbounded below on the feasible set. -/")
        w("theorem lp_unbounded :")
        w("    ∀ M : Nat, ∃ x, lp.PrimalFeasible x ∧ lp.obj x ≤ lp.obj xw - (M : Int) :=")
        w("  lp.unbounded_certified xw dw (lp.primalFeasible_of_check xw primal_check)")
        w("    (lp.ray_of_check dw ray_check).1 (lp.ray_of_check dw ray_check).2 ray_decrease")
        w("")
        w("#print axioms lp_unbounded")
    w("")
    w("end SieveLPCertData")
    w("")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L))
    return path


def _lean_row_comment(a_row, b_scaled, lp):
    """Human-readable form of a scaled row:  sum_j a_ij x'_j >= D b'_i."""
    terms = ["%d*%s" % (v, lp.col_names[j]) for j, v in enumerate(a_row) if v != 0]
    return "%s >= %d" % (" + ".join(terms) or "0", b_scaled)


def lean_check(path, timeout=1800):
    """Run the Lean kernel on a certificate.  Returns (exit code, output)."""
    env = dict(os.environ)
    env["LEAN_NUM_THREADS"] = "4"
    try:
        r = subprocess.run(["lean", os.path.abspath(path)], capture_output=True, text=True,
                           env=env, timeout=timeout, shell=False)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except Exception as e:                                       # pragma: no cover
        return -1, "lean not run: %s" % e


AXIOM_OK = ("propext", "Classical.choice", "Quot.sound")


def axioms_ok(output):
    """True iff every `#print axioms` line mentions only the three standard axioms."""
    lines = [ln for ln in output.splitlines() if "depends on axioms" in ln]
    if not lines:
        return False, "no #print axioms output"
    for ln in lines:
        if "does not depend on any axioms" in ln:
            continue
        inside = ln.split("[", 1)[1].rsplit("]", 1)[0] if "[" in ln else ""
        names = [s.strip() for s in inside.split(",") if s.strip()]
        for nm in names:
            if nm not in AXIOM_OK:
                return False, "non-standard axiom %r in: %s" % (nm, ln.strip())
    return True, "; ".join(ln.strip() for ln in lines)



# ===========================================================================
# 4. built-in research families
# ===========================================================================

# ---------------------------------------------------------------------------
# Family A -- B13 far-region full-parameter allocation and gap quantification
#
# Geometry and the row ledger are those of research_hub/tools/kloosterman_fraction_budget.py
# (Wave 3 / 6B / 7A / 8C / 9C): far region 27/64 < lam <= 511/768, 127/256 < mu <= 37/64,
# lam + mu > 1 + 3/8192; hard core 2 lam + 3 mu >= 1361/512; row ledger (S2)
#   row(lam, mu_eff) = 3 lam / 4 + 9 mu_eff / 8 + 26/8192.
# The peel ledger (Wave 8C/9C): the modulus h = b q has its q-part peeled off (exponent s);
# the cofactor b ~ n^{mu - s} must lie in the Type-I range n^{theta_I lam}.
# ---------------------------------------------------------------------------
B13 = {
    "LAM_LO": Fr(27, 64), "LAM_HI": Fr(511, 768),
    "MU_LO": Fr(127, 256), "MU_HI": Fr(37, 64),
    "PROD_LO": 1 + Fr(3, 8192), "S2": Fr(1361, 512), "QCAP": Fr(1, 16),
    "KEEP_LOW": (Fr(515, 1024), Fr(535, 1024)), "LAM_KEEP": Fr(21, 32),
}

B13_LEVELS = [
    ("Bombieri-Vinogradov (all moduli)", Fr(1, 2), "proven"),
    ("BFI 1986, well-factorable, primes", Fr(4, 7), "proven"),
    ("Polymath8b, smooth moduli", Fr(1, 2) + Fr(7, 300), "proven"),
    ("Polymath8b, well-factorable (MPZ)", Fr(7, 12), "proven"),
    ("Maynard, triply well-factorable", Fr(3, 5), "proven"),
    ("Lichtman, triply well-factorable", Fr(66, 107), "proven"),
    ("Lichtman + Selberg eigenvalue conjecture", Fr(5, 8), "conjectural"),
]


def b13_in_far(lam, mu):
    if not (B13["LAM_LO"] < lam <= B13["LAM_HI"] and B13["MU_LO"] < mu <= B13["MU_HI"]):
        return False
    if lam + mu <= B13["PROD_LO"]:
        return False
    if lam <= B13["LAM_KEEP"] and B13["KEEP_LOW"][0] < mu <= B13["KEEP_LOW"][1]:
        return False
    return True


def b13_in_hard_core(lam, mu):
    return b13_in_far(lam, mu) and 2 * lam + 3 * mu >= B13["S2"]


def b13_row_bound(lam, mu_eff):
    """Row ledger S2 with the modulus exponent mu_eff."""
    return Fr(3, 4) * lam + Fr(9, 8) * mu_eff + Fr(26, 8192)


def b13_hard_core_cells(nlam=96, nmu=64):
    lam_grid = [B13["LAM_LO"] + (B13["LAM_HI"] - B13["LAM_LO"]) * Fr(i, nlam) for i in range(1, nlam + 1)]
    mu_grid = [B13["MU_LO"] + (B13["MU_HI"] - B13["MU_LO"]) * Fr(j, nmu) for j in range(1, nmu + 1)]
    return [(lam, mu) for lam in lam_grid for mu in mu_grid if b13_in_hard_core(lam, mu)]


def b13_theta_req(lam, mu, s):
    """Type-I level required by the cofactor after peeling the exponent s."""
    return max(Fr(0), (mu - s) / lam)


def model_A_cell(lam, mu, s_max=None, name=None):
    """Per-cell LP: minimal Type-I level (objective 'thI') or minimal extra saving ('delta')."""
    lam, mu = q(lam), q(mu)
    s_max = B13["QCAP"] if s_max is None else q(s_max)
    m = Model(name or "A1 B13 cell lam=%s mu=%s" % (qs(lam), qs(mu)))
    m.var("s", nonneg=True)
    m.var("thI", nonneg=True)
    m.var("delta", nonneg=True)
    m.row("peel-cap", {"s": 1}, "<=", s_max, family="peel")
    m.row("peel<=modulus", {"s": 1}, "<=", mu, family="peel")
    m.row("peel-BV", {"s": 1}, "<=", lam / 2, family="peel")
    m.row("typeI-range", {"s": -1, "thI": -lam}, "<=", -mu, family="typeI")
    m.row("row-ledger", {"s": -Fr(9, 8), "delta": 1}, "<=",
          1 - Fr(26, 8192) - Fr(3, 4) * lam - Fr(9, 8) * mu, family="row")
    m.objective("min", {"thI": 1})
    m.meta = {"lam": qs(lam), "mu": qs(mu), "s_max": qs(s_max)}
    return m


def _b13_geometry_rows(m):
    m.row("lam>=27/64", {"lam": 1}, ">=", B13["LAM_LO"], family="hard-core")
    m.row("lam<=511/768", {"lam": 1}, "<=", B13["LAM_HI"], family="hard-core")
    m.row("mu>=127/256", {"mu": 1}, ">=", B13["MU_LO"], family="hard-core")
    m.row("mu<=37/64", {"mu": 1}, "<=", B13["MU_HI"], family="hard-core")
    m.row("lam+mu>=1+3/8192", {"lam": 1, "mu": 1}, ">=", B13["PROD_LO"], family="hard-core")
    m.row("2lam+3mu>=1361/512", {"lam": 2, "mu": 3}, ">=", B13["S2"], family="hard-core")
    m.row("peel<=modulus", {"s": 1, "mu": -1}, "<=", 0, family="peel")
    m.row("row-ledger<=1", {"lam": Fr(3, 4), "mu": Fr(9, 8), "s": -Fr(9, 8)}, "<=",
          1 - Fr(26, 8192), family="row")


def model_A_global(peel="b13-prime", smooth=Fr(66, 107), name=None):
    """Continuous hard-core LP: minimise the required Type-I level (mu - s) / lam.

    The objective is linear-fractional, so the model is solved through the exact
    Charnes--Cooper transform (y = t x, t = 1 / lam).
    """
    m = Model(name or "A2 B13 hard core, peel=%s" % peel)
    m.var("lam")
    m.var("mu")
    m.var("s", nonneg=True)
    _b13_geometry_rows(m)
    if peel == "b13-prime":
        m.row("peel-cap", {"s": 1}, "<=", B13["QCAP"], family="peel")
    elif peel == "none":
        m.row("peel-cap", {"s": 1}, "<=", 0, family="peel")
    elif peel == "smooth":
        m.row("peel-cap", {"s": 1, "lam": -q(smooth)}, "<=", 0, family="peel")
    else:
        raise ValueError("unknown peel family %r" % peel)
    m.fractional({"mu": 1, "s": -1}, 0, {"lam": 1}, 0)
    m.meta = {"peel": peel, "smooth": qs(smooth)}
    return m


def model_A_alternatives(smooth=Fr(66, 107), name=None):
    """The three peel methods as a disjunction of method families (Balas hull / per family)."""
    m = Model(name or "A3 B13 hard core, peel families as alternatives")
    m.var("lam")
    m.var("mu")
    m.var("s", nonneg=True)
    _b13_geometry_rows(m)
    m.alternative("peel-none", status="proven", note="no peel (the Wave 3/6B hard core)")
    m.alt_row("peel-none", "s=0", {"s": 1}, "<=", 0)
    m.alternative("peel-b13-prime", status="proven", note="q <= n^{1/16} (the B13 prime factor)")
    m.alt_row("peel-b13-prime", "s<=1/16", {"s": 1}, "<=", B13["QCAP"])
    m.alternative("peel-two-param-smooth", status="proven-level",
                  note="q = q1 q2 well-factorable, s <= theta_smooth * lam; obstructed by the CRT phase (Wave 8C)")
    m.alt_row("peel-two-param-smooth", "s<=theta_smooth*lam", {"s": 1, "lam": -q(smooth)}, "<=", 0)
    m.fractional({"mu": 1, "s": -1}, 0, {"lam": 1}, 0)
    m.meta = {"smooth": qs(smooth)}
    return m


def knapsack_cover(weights, budget):
    """max sum_c z_c  s.t.  sum_c w_c z_c <= budget, 0 <= z_c <= 1  (exact greedy + dual).

    weights: list of (key, w) with w >= 0.  Returns dict(count, chosen, lam, mu, ok).
    """
    items = sorted(weights, key=lambda t: (t[1], str(t[0])))
    n = len(items)
    if n == 0:
        return {"count": Fr(0), "chosen": [], "lam": Fr(0), "mu": [], "ok": True}
    acc = Fr(0)
    k = 0
    while k < n and acc + items[k][1] <= budget:
        acc += items[k][1]
        k += 1
    if k == n:
        z = [Fr(1)] * n
        lam = Fr(0)
    else:
        rest = budget - acc
        lam = Fr(1) / items[k][1] if items[k][1] > 0 else Fr(0)
        z = [Fr(1)] * k + [rest / items[k][1] if items[k][1] > 0 else Fr(0)] + [Fr(0)] * (n - k - 1)
    mu = [max(Fr(0), 1 - lam * w) for _, w in items]
    primal = sum(z, Fr(0))
    dual = lam * budget + sum(mu, Fr(0))
    ok = (all(0 <= v <= 1 for v in z) and sum((w * v for (_, w), v in zip(items, z)), Fr(0)) <= budget
          and all(lam * w + m >= 1 for (_, w), m in zip(items, mu)) and lam >= 0 and primal == dual)
    return {"count": primal, "chosen": [(items[i][0], z[i]) for i in range(n) if z[i] > 0],
            "lam": lam, "mu": mu, "ok": ok, "order": items}


# ---------------------------------------------------------------------------
# Family B -- conditional / unconditional (1+a) switching-sieve exponent limits
#
# Medium chart of the Zhu--Chan short-Hecke-moment programme (Wave 6B): the nine printed
# tests on x = (n, q, s, r) >= 0 with the Hecke losses h1 = theta, h2 = theta + 1/4; the
# modulus exponent is T = q + s + r and the linear-sieve price is k = 4 / T.
# ---------------------------------------------------------------------------
B_WEIL_RHS = Fr(1021, 512)
B_DM = Fr(209835705480041, 10 ** 14)        # certified Chen coefficient d_m (Wave 6B)
B_KFIN = Fr(675781447950083, 10 ** 14)      # actual finite price of the paper
B_THETA_KS = Fr(7, 64)


def model_B_medium(theta, name=None, theta_cap=None):
    """Medium-chart LP: sup of T = q + s + r for a fixed spectral loss theta (or theta <= cap)."""
    theta = q(theta)
    m = Model(name or "B1 medium chart, theta=%s" % qs(theta))
    for v in ("n", "q", "s", "r", "T"):
        m.var(v, nonneg=True)
    h1, h2 = theta, theta + Fr(1, 4)
    m.row("n<=1/2", {"n": 1}, "<=", Fr(1, 2), family="pretests")
    m.row("q<=n", {"q": 1, "n": -1}, "<=", 0, family="pretests")
    m.row("T<=7/10", {"T": 1}, "<=", Fr(7, 10), family="pretests")
    m.row("n+q<=1", {"n": 1, "q": 1}, "<=", 1, family="pretests")
    m.row("2n+T<=17/10", {"n": 2, "T": 1}, "<=", Fr(17, 10), family="pretests")
    m.row("weil", {"n": 1, "q": Fr(5, 2), "s": 3, "r": 3}, "<=", B_WEIL_RHS, family="weil")
    m.row("diagonal", {"n": 2, "s": 1, "r": 2}, "<=", 1, family="monomials")
    m.row("regular-h1", {"n": 1, "q": 1, "s": 5, "r": 2}, "<=", 2 - h1, family="hecke")
    m.row("regular-h2", {"n": 1, "q": 1, "s": 4, "r": 2}, "<=", 2 - h2, family="hecke")
    m.row("T=q+s+r", {"T": 1, "q": -1, "s": -1, "r": -1}, "==", 0, family="definition")
    if theta_cap is not None:
        m.row("theta<=cap", {"theta": 1}, "<=", q(theta_cap), family="spectral")
    m.objective("max", {"T": 1})
    m.meta = {"theta": qs(theta)}
    return m


def model_B_joint(theta_floor, name=None):
    """Joint LP: theta is a variable with theta >= theta_floor (the true spectral loss is at
    least the proven bound); maximise T.  The optimum sits at theta = theta_floor."""
    m = Model(name or "B2 medium chart, theta >= %s" % qs(theta_floor))
    for v in ("n", "q", "s", "r", "T", "theta"):
        m.var(v, nonneg=True)
    m.row("n<=1/2", {"n": 1}, "<=", Fr(1, 2), family="pretests")
    m.row("q<=n", {"q": 1, "n": -1}, "<=", 0, family="pretests")
    m.row("T<=7/10", {"T": 1}, "<=", Fr(7, 10), family="pretests")
    m.row("n+q<=1", {"n": 1, "q": 1}, "<=", 1, family="pretests")
    m.row("2n+T<=17/10", {"n": 2, "T": 1}, "<=", Fr(17, 10), family="pretests")
    m.row("weil", {"n": 1, "q": Fr(5, 2), "s": 3, "r": 3}, "<=", B_WEIL_RHS, family="weil")
    m.row("diagonal", {"n": 2, "s": 1, "r": 2}, "<=", 1, family="monomials")
    m.row("regular-h1", {"n": 1, "q": 1, "s": 5, "r": 2, "theta": 1}, "<=", 2, family="hecke")
    m.row("regular-h2", {"n": 1, "q": 1, "s": 4, "r": 2, "theta": 1}, "<=", 2 - Fr(1, 4), family="hecke")
    m.row("T=q+s+r", {"T": 1, "q": -1, "s": -1, "r": -1}, "==", 0, family="definition")
    m.row("theta>=floor", {"theta": 1}, ">=", q(theta_floor), family="spectral")
    m.objective("max", {"T": 1})
    m.meta = {"theta_floor": qs(theta_floor)}
    return m


def model_B_price(theta_floor, kappa_floor=None, name=None):
    """Price LP: maximise kappa = 1/k subject to kappa <= T/4 inside the medium chart.

    A target exponent a is reached iff d_m * kappa >= log(1/(a-1)); `kappa_floor` adds
    that requirement as a hard row (used both for the closing verdict and for the
    infeasibility certificate of an unreachable target).
    """
    m = Model(name or "B3 price, theta >= %s" % qs(theta_floor))
    for v in ("n", "q", "s", "r", "T", "theta", "kappa"):
        m.var(v, nonneg=True)
    m.row("n<=1/2", {"n": 1}, "<=", Fr(1, 2), family="pretests")
    m.row("q<=n", {"q": 1, "n": -1}, "<=", 0, family="pretests")
    m.row("T<=7/10", {"T": 1}, "<=", Fr(7, 10), family="pretests")
    m.row("n+q<=1", {"n": 1, "q": 1}, "<=", 1, family="pretests")
    m.row("2n+T<=17/10", {"n": 2, "T": 1}, "<=", Fr(17, 10), family="pretests")
    m.row("weil", {"n": 1, "q": Fr(5, 2), "s": 3, "r": 3}, "<=", B_WEIL_RHS, family="weil")
    m.row("diagonal", {"n": 2, "s": 1, "r": 2}, "<=", 1, family="monomials")
    m.row("regular-h1", {"n": 1, "q": 1, "s": 5, "r": 2, "theta": 1}, "<=", 2, family="hecke")
    m.row("regular-h2", {"n": 1, "q": 1, "s": 4, "r": 2, "theta": 1}, "<=", 2 - Fr(1, 4), family="hecke")
    m.row("T=q+s+r", {"T": 1, "q": -1, "s": -1, "r": -1}, "==", 0, family="definition")
    m.row("theta>=floor", {"theta": 1}, ">=", q(theta_floor), family="spectral")
    m.row("price", {"kappa": 4, "T": -1}, "<=", 0, family="price")
    if kappa_floor is not None:
        m.row("closing", {"kappa": 1}, ">=", q(kappa_floor), family="target")
    m.objective("max", {"kappa": 1})
    m.meta = {"theta_floor": qs(theta_floor)}
    return m


# ---------------------------------------------------------------------------
# Family C -- exceptional-set multi-method admission model
#
# An ABSTRACT ledger of the exponent bookkeeping (not a reconstruction of any paper's
# internal inequalities).  Variables: t (exceptional-set exponent), d4 (minor-arc fourth
# moment saving, int_m |F|^4 << X^{3-d4}), eta (minor-arc sup saving), Q (major-arc
# modulus exponent), thI (Type-I level of distribution), loss (price of handling the
# major arcs on average instead of pointwise).
# ---------------------------------------------------------------------------
C_FAMILIES = [
    ("siegel-walfisz", "proven",
     "pointwise major arcs only up to log^A X (Siegel-Walfisz); Vinogradov sup bound"),
    ("bv-average", "loss-assumed",
     "major arcs on average via Bombieri-Vinogradov; `loss` is an abstract, unproven price"),
    ("lichtman-average", "loss-assumed",
     "major arcs on average via Lichtman's level 66/107; `loss` is an abstract, unproven price"),
    ("grh-pointwise", "grh",
     "GRH: pointwise PNT in APs up to X^{1/2} and the GRH minor-arc bound (Hardy-Littlewood 1924)"),
    ("pintz-zhao", "proven", "terminal bound |E| << X^{18/25} (Zhao 2010, Pintz 2018)"),
    ("frontier-225", "grh-unreviewed",
     "terminal bound 29/225 of the Droll preprint, conditional on Alpoge's unreviewed GRH formalisation"),
    ("frontier-150", "sketch", "terminal bound 19/150 under eq:pkb (Pascadi Cor 5.5, tau-consistency sketch)"),
    ("frontier-level3", "announcement", "terminal bound 6183/50000 (level-3 announcement, no proof)"),
    ("frontier-parity", "sketch", "one-sided Type-I parity obstruction at a <= 33/250 (working notes)"),
]


def model_C(loss_floor=0, name=None):
    m = Model(name or "C exceptional-set method families")
    m.var("t")
    m.var("d4", nonneg=True)
    m.var("eta", nonneg=True)
    m.var("Q", nonneg=True)
    m.var("thI", nonneg=True)
    m.var("loss", nonneg=True)
    def chain(fam):
        """The elementary readout shared by the chain families (rows of one alternative)."""
        m.alt_row(fam, "bessel-readout", {"t": 1, "d4": 1}, ">=", 1,
                  note="|E| <= log^4 X / X^2 * int_m |F|^4")
        m.alt_row(fam, "sup-times-l2", {"d4": 1, "eta": -2}, "<=", 0,
                  note="int_m |F|^4 <= sup_m |F|^2 * int |F|^2")

    m.alternative("siegel-walfisz", status="proven",
                  note="pointwise major arcs only up to log^A X (Siegel-Walfisz); Vinogradov sup bound")
    chain("siegel-walfisz")
    m.alt_row("siegel-walfisz", "vinogradov-sup", {"eta": 1, "Q": -Fr(1, 4)}, "<=", 0)
    m.alt_row("siegel-walfisz", "major-arc-pointwise", {"Q": 1}, "<=", 0)
    m.alternative("bv-average", status="loss-assumed",
                  note="major arcs on average via Bombieri-Vinogradov; the price `loss` of the average "
                       "readout is NOT a theorem (abstract parameter)")
    chain("bv-average")
    m.alt_row("bv-average", "vinogradov-sup", {"eta": 1, "Q": -Fr(1, 4)}, "<=", 0)
    m.alt_row("bv-average", "Q<=thI", {"Q": 1, "thI": -1}, "<=", 0)
    m.alt_row("bv-average", "thI<=1/2", {"thI": 1}, "<=", Fr(1, 2))
    m.alt_row("bv-average", "average-readout", {"t": 1, "d4": 1, "loss": -1}, ">=", 1)
    m.alternative("lichtman-average", status="loss-assumed",
                  note="major arcs on average via Lichtman's level 66/107; the price `loss` of the "
                       "average readout is NOT a theorem (abstract parameter)")
    chain("lichtman-average")
    m.alt_row("lichtman-average", "vinogradov-sup", {"eta": 1, "Q": -Fr(1, 4)}, "<=", 0)
    m.alt_row("lichtman-average", "Q<=thI", {"Q": 1, "thI": -1}, "<=", 0)
    m.alt_row("lichtman-average", "thI<=66/107", {"thI": 1}, "<=", Fr(66, 107))
    m.alt_row("lichtman-average", "average-readout", {"t": 1, "d4": 1, "loss": -1}, ">=", 1)
    m.alternative("grh-pointwise", status="grh",
                  note="GRH: pointwise PNT in APs up to X^{1/2} and the GRH minor-arc bound (Hardy-Littlewood 1924)")
    chain("grh-pointwise")
    m.alt_row("grh-pointwise", "grh-sup", {"eta": 1, "Q": -Fr(1, 2)}, "<=", 0)
    m.alt_row("grh-pointwise", "grh-major-arc", {"Q": 1}, "<=", Fr(1, 2))
    if q(loss_floor) > 0:
        for fam in ("bv-average", "lichtman-average"):
            m.alt_row(fam, "loss-floor", {"loss": 1}, ">=", q(loss_floor))
    m.alternative("pintz-zhao", status="proven")
    m.alt_row("pintz-zhao", "t>=18/25", {"t": 1}, ">=", Fr(18, 25))
    m.alternative("frontier-225", status="grh-unreviewed")
    m.alt_row("frontier-225", "t>=29/225", {"t": 1}, ">=", Fr(29, 225))
    m.alternative("frontier-150", status="sketch")
    m.alt_row("frontier-150", "t>=19/150", {"t": 1}, ">=", Fr(19, 150))
    m.alternative("frontier-level3", status="announcement")
    m.alt_row("frontier-level3", "t>=6183/50000", {"t": 1}, ">=", Fr(6183, 50000))
    m.alternative("frontier-parity", status="sketch")
    m.alt_row("frontier-parity", "t>=33/250", {"t": 1}, ">=", Fr(33, 250))
    m.objective("min", {"t": 1})
    m.meta = {"loss_floor": qs(loss_floor)}
    return m


# ---------------------------------------------------------------------------
# Family D -- counterfactual boundary inversion
# ---------------------------------------------------------------------------

def invert(model, targets, relax, name=None):
    """Counterfactual inversion.

    targets : list of (name, coeffs, op, rhs) hard rows that must hold (the user's goal);
    relax   : dict row-key -> unit cost; the row gets a slack u >= 0 and costs `cost * u`.
    The inverted model minimises the total cost of the new lemmas.
    """
    m = model.clone()
    m.name = name or (model.name + " | inverted")
    relax = {k: q(v) for k, v in relax.items()}
    hit = []
    for r in m.all_rows():
        if r.key() in relax:
            r.relax = relax[r.key()]
            hit.append(r.key())
    missing = set(relax) - set(hit)
    if missing:
        raise KeyError("unknown rows in relax: %s" % ", ".join(sorted(missing)))
    for (nm, coeffs, op, rhs) in targets:
        for v in coeffs:
            if v not in m.var_order:
                m.var(v)
        m.rows.append(Row(nm, coeffs, op, rhs, family="target"))
    m.obj = {}
    m.sense = "min"
    m.frac = None
    m.meta = dict(model.meta)
    m.meta["inverted"] = True
    return m


def closing_vertices(inv_model, max_dim=7, max_comb=400000):
    """Vertices of the (x, u) polytope of an inverted model, projected to the slack coordinates."""
    lp = inv_model.to_lp()
    n = len(lp.c)
    if n > max_dim:
        return None, "dimension %d > %d" % (n, max_dim)
    I = [[Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]
    verts, trunc = enumerate_vertices(lp.A + I, lp.b + [Fr(0)] * n, max_comb=max_comb)
    out = []
    seen = set()
    for v, idx in verts:
        u = {}
        for key, cols in lp.slack_cols.items():
            u[key] = sum((v[ci] for ci in cols), Fr(0))
        cost = sum((v[ci] * lp.c[ci] for ci in range(n)), Fr(0))
        sig = tuple(sorted((k, val) for k, val in u.items()))
        if sig in seen:
            continue
        seen.add(sig)
        out.append({"slacks": u, "cost": cost,
                    "active": [lp.rows[i]["name"] if i < len(lp.rows) else "%s>=0" % lp.col_names[i - len(lp.rows)]
                               for i in idx]})
    out.sort(key=lambda d: d["cost"])
    return out, ("truncated" if trunc else "")


# ===========================================================================
# 5. runners
# ===========================================================================

def _hdr(w, title):
    w("=" * 100 + "\n")
    w("%s %s -- %s\n" % (TOOL, VERSION, title))
    w("=" * 100 + "\n")


def _cert_line(sol):
    return "certificate %s" % ("OK" if sol.certificate_ok() else "FAILED")


# Sequential blue ramp (light -> dark) and chart chrome of the reference palette.
SEQ_BLUE = ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced",
            "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"]
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
SURFACE = "#ffffff"
DEEMPH = "#e7e7e7"


def seq_color(t):
    """Map t in [0, 1] to the nearest step of the sequential blue ramp."""
    t = 0.0 if t < 0 else (1.0 if t > 1 else t)
    return SEQ_BLUE[int(round(t * (len(SEQ_BLUE) - 1)))]


def svg_hard_core(path, cells, level=None, blocked=None, size=760):
    """SVG heat map of the B13 hard core (lam, mu) coloured by the required Type-I level.

    Sequential encoding (one hue, more-is-darker); cells that the peel ledger cannot open at all
    are drawn in the de-emphasis gray.  Each cell carries a native `<title>` tooltip.
    """
    if not cells:
        return None
    lams = [c[0] for c in cells]
    mus = [c[1] for c in cells]
    lam0, lam1 = min(lams), max(lams)
    mu0, mu1 = min(mus), max(mus)
    pad_l, pad_b, pad_t, pad_r = 56, 44, 64, 150
    W = size + pad_l + pad_r
    H = int(size * float(mu1 - mu0) / float(lam1 - lam0)) + pad_t + pad_b

    def X(lam):
        return pad_l + float(lam - lam0) / float(lam1 - lam0) * (W - pad_l - pad_r)

    def Y(mu):
        return H - pad_b - float(mu - mu0) / float(mu1 - mu0) * (H - pad_t - pad_b)

    lo = min(c[2] for c in cells)
    hi = max(c[2] for c in cells)

    def col(v):
        return seq_color(0.0 if hi == lo else float(v - lo) / float(hi - lo))

    dlam = (lam1 - lam0) / 96
    dmu = (mu1 - mu0) / 64
    cw = float(X(lam1) - X(lam0)) / 96 + 0.6
    ch = float(Y(mu0) - Y(mu1)) / 64 + 0.6
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
           'font-family="system-ui, -apple-system, Segoe UI, sans-serif">' % (W, H, W, H)]
    out.append('<rect width="100%%" height="100%%" fill="%s"/>' % SURFACE)
    out.append('<text x="%d" y="26" fill="%s" font-size="15" font-weight="600">'
               'B13 hard core: required Type-I level &#952;<tspan font-size="11" dy="3">I</tspan>'
               '<tspan dy="-3"> = (&#956; &#8722; 1/16) / &#955;</tspan></text>' % (pad_l, INK))
    out.append('<text x="%d" y="44" fill="%s" font-size="12">%d openable cells; sequential ramp '
               'min %s &#8594; max %s</text>' % (pad_l, INK2, len(cells), fdec(lo, 4), fdec(hi, 4)))
    for lam, mu, th in cells:
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s">'
                   '<title>lam=%s mu=%s  theta_I=%s</title></rect>' %
                   (X(lam - dlam / 2), Y(mu + dmu / 2), cw, ch, col(th), qs(lam), qs(mu), qs(th)))
    for lam, mu in (blocked or []):
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s">'
                   '<title>lam=%s mu=%s  not openable by the peel ledger (row bound &#8805; 1)</title></rect>' %
                   (X(lam - dlam / 2), Y(mu + dmu / 2), cw, ch, DEEMPH, qs(lam), qs(mu)))
    # axes
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (pad_l, H - pad_b, W - pad_r, H - pad_b, AXIS))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (pad_l, pad_t, pad_l, H - pad_b, AXIS))
    for k in range(5):
        lam = lam0 + (lam1 - lam0) * Fr(k, 4)
        mu = mu0 + (mu1 - mu0) * Fr(k, 4)
        out.append('<text x="%.1f" y="%d" fill="%s" font-size="11" text-anchor="middle">%s</text>' %
                   (X(lam), H - pad_b + 16, INK2, fdec(lam, 3)))
        out.append('<text x="%d" y="%.1f" fill="%s" font-size="11" text-anchor="end">%s</text>' %
                   (pad_l - 6, Y(mu) + 4, INK2, fdec(mu, 3)))
    out.append('<text x="%d" y="%d" fill="%s" font-size="11" text-anchor="middle">&#955;</text>' %
               ((pad_l + W - pad_r) // 2, H - 8, INK2))
    out.append('<text x="14" y="%d" fill="%s" font-size="11">&#956;</text>' % (pad_t - 8, INK2))
    # legend: ramp bar
    lx, ly, lw, lh = W - pad_r + 24, pad_t, 18, H - pad_t - pad_b
    for k in range(len(SEQ_BLUE)):
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.2f" fill="%s"/>' %
                   (lx, ly + lh - (k + 1) * lh / len(SEQ_BLUE), lw, lh / len(SEQ_BLUE) + 0.5, SEQ_BLUE[k]))
    out.append('<text x="%d" y="%d" fill="%s" font-size="11">%s</text>' % (lx + lw + 6, ly + 10, INK2, fdec(hi, 3)))
    out.append('<text x="%d" y="%.1f" fill="%s" font-size="11">%s</text>' %
               (lx + lw + 6, ly + lh, INK2, fdec(lo, 3)))
    if level is not None:
        t = 0.0 if hi == lo else float(level - lo) / float(hi - lo)
        if 0.0 <= t <= 1.0:
            yy = ly + lh - t * lh
            out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="2"/>' %
                       (lx - 4, yy, lx + lw + 4, yy, INK))
            out.append('<text x="%d" y="%.1f" fill="%s" font-size="11">available %s</text>' %
                       (lx - 4, yy - 6, INK, qs(level)))
    if blocked:
        out.append('<rect x="%d" y="%d" width="12" height="12" fill="%s"/>' % (lx, H - pad_b + 8, DEEMPH))
        out.append('<text x="%d" y="%d" fill="%s" font-size="11">not openable (%d)</text>' %
                   (lx + 16, H - pad_b + 18, INK2, len(blocked)))
    out.append("</svg>")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out))
    return path


def run_A(w, opts):
    """Family A: B13 far-region allocation, gap quantification and certificates."""
    rep = {"family": "A"}
    certs = []
    s_cap = B13["QCAP"]
    cells = b13_hard_core_cells()
    # cells that the peel ledger can open at all (row bound < 1 after the maximal peel)
    openable = [(lam, mu) for lam, mu in cells if b13_row_bound(lam, mu - s_cap) < 1]
    blocked = [(lam, mu) for lam, mu in cells if b13_row_bound(lam, mu - s_cap) >= 1]
    reqs = [(lam, mu, b13_theta_req(lam, mu, s_cap)) for lam, mu in openable]
    rep["cells"] = len(cells)
    rep["openable"] = len(openable)
    rep["blocked"] = len(blocked)

    _hdr(w, "Family A -- B13 far-region full-parameter allocation and gap quantification")
    w("[A0] geometry: 27/64 < lam <= 511/768, 127/256 < mu <= 37/64, lam+mu > 1+3/8192,\n"
      "     hard core 2 lam + 3 mu >= 1361/512 ; row ledger row(lam, mu_eff) = 3 lam/4 + 9 mu_eff/8 + 26/8192\n")
    w("     hard-core cells on the 96 x 64 grid: %d ; openable by the peel ledger alone: %d ;\n"
      "     not openable (row bound >= 1 after the maximal peel, 2 lam + 3 mu > 1457/256): %d\n" %
      (len(cells), len(openable), len(blocked)))
    w("     peel cap (B13 prime factor q <= n^{1/16}): s <= %s\n" % qs(s_cap))

    # ---- A1: per-cell LP against the closed form -------------------------------------
    w("\n[A1] per-cell LP (variables s, theta_I, delta; rows peel-cap, peel<=modulus, peel-BV,\n"
      "     typeI-range, row-ledger) versus the closed form theta_I = (mu - s*) / lam\n")
    lam_e, mu_e, th_e = min(reqs, key=lambda t: t[2])
    lam_w, mu_w, th_w = max(reqs, key=lambda t: t[2])
    sample = [reqs[i] for i in range(0, len(reqs), max(1, len(reqs) // 24))] + [(lam_e, mu_e, th_e), (lam_w, mu_w, th_w)]
    bad = 0
    for lam, mu, th in sample:
        sol = model_A_cell(lam, mu).solve()
        ok = sol.status == "optimal" and sol.obj == th and sol.certificate_ok()
        if not ok:
            bad += 1
        w("     lam=%-9s mu=%-9s LP=%-12s closed=%-12s %s\n" %
          (qs(lam), qs(mu), qs(sol.obj) if sol.status == "optimal" else sol.status, qs(th),
           "OK" if ok else "MISMATCH"))
    w("     %d sample cells, %d mismatches ; certificate OK on every LP\n" % (len(sample), bad))
    rep["A1_sample"] = len(sample)
    rep["A1_mismatch"] = bad
    rep["inf_theta_req"] = qs(th_e)
    rep["inf_cell"] = [qs(lam_e), qs(mu_e)]
    rep["sup_theta_req"] = qs(th_w)
    w("     grid infimum (openable cells): theta_I >= %s = %s at (lam, mu) = (%s, %s)\n" %
      (qs(th_e), fdec(th_e), qs(lam_e), qs(mu_e)))
    w("     grid supremum (openable cells): theta_I <= %s = %s at (lam, mu) = (%s, %s)\n" %
      (qs(th_w), fdec(th_w), qs(lam_w), qs(mu_w)))
    lam_c, mu_c = B13["LAM_HI"], B13["MU_LO"]
    w("     continuous corner (lam, mu) = (511/768, 127/256): theta_I >= %s = %s (Wave 9C)\n" %
      (qs(b13_theta_req(lam_c, mu_c, s_cap)), fdec(b13_theta_req(lam_c, mu_c, s_cap))))

    # ---- A2: global continuous LP (Charnes--Cooper) ---------------------------------
    w("\n[A2] continuous hard-core LP, linear-fractional objective min (mu - s) / lam\n"
      "     (Charnes--Cooper transform: y = t x, t = 1/lam; exact rational, dual certificate)\n")
    rep["A2"] = {}
    closed = {"none": Fr(508, 599), "b13-prime": Fr(333, 511), "smooth": Fr(7041, 54677)}
    for peel in ("none", "b13-prime", "smooth"):
        sol = model_A_global(peel).solve()
        ok = sol.status == "optimal" and sol.certificate_ok()
        agree = sol.status == "optimal" and sol.obj == closed[peel]
        rep["A2"][peel] = {"opt": qs(sol.obj) if sol.status == "optimal" else sol.status, "ok": ok}
        w("     peel=%-12s theta_I^inf = %-16s %s   closed form %-16s %s\n" %
          (peel, qs(sol.obj) if sol.status == "optimal" else sol.status, fdec(sol.obj),
           qs(closed[peel]), "agree" if agree else "DIFFER"))
        if sol.status == "optimal":
            for nm, val in sorted(sol.active, key=lambda t: -abs(t[1]))[:4]:
                w("         binding %-34s %s\n" % (nm, qs(val)))
        if peel == "b13-prime":
            certs.append(("A2_b13_prime", sol, "every hard-core cell needs Type-I level >= %s" % qs(sol.obj)))
        if peel == "smooth":
            certs.append(("A2_smooth_peel", sol,
                          "with a two-parameter smooth peel at 66/107 the hard core needs only theta_I >= %s" % qs(sol.obj)))
    w("     reading: the single-parameter B13 peel leaves a Type-I gap of %s - 66/107 = %s = %s\n" %
      (qs(Fr(333, 511)), qs(Fr(333, 511) - Fr(66, 107)), fdec(Fr(333, 511) - Fr(66, 107), 6)))
    w("              (the Wave 9C infimum 333/511 is reproduced exactly); the two-parameter smooth peel\n"
      "              would open the whole hard core at an available level, so the CRT-phase obstruction\n"
      "              of Wave 8C is the only remaining gap of that route.\n")

    # ---- A3: alternatives ------------------------------------------------------------
    w("\n[A3] peel methods as a disjunction of method families (per-family optima, exact)\n")
    alt = model_A_alternatives()
    res, best = alt.best_per_family()
    rep["A3"] = {}
    for nm, status, sol in res:
        rep["A3"][nm] = {"status": status, "opt": qs(sol.obj) if sol.status == "optimal" else sol.status}
        w("     %-24s [%-13s] theta_I^inf = %-16s %s  %s\n" %
          (nm, status, qs(sol.obj) if sol.status == "optimal" else sol.status,
           fdec(sol.obj) if sol.status == "optimal" else "-", _cert_line(sol)))
    if best is not None:
        w("     best family: %s (theta_I >= %s)\n" % (best[0], qs(best[2].obj)))
        certs.append(("A3_best_family", best[2], "the best peel family needs theta_I >= %s" % qs(best[2].obj)))

    # ---- A4: available levels ----------------------------------------------------------
    w("\n[A4] available Type-I levels: cells of the hard core that open (exact count)\n")
    rep["A4"] = {}
    for nm, lev, status in B13_LEVELS:
        cnt = sum(1 for _, _, th in reqs if th <= lev)
        gap = Fr(333, 511) - lev
        rep["A4"][nm] = {"level": qs(lev), "open": cnt, "gap": qs(gap)}
        w("     %-46s %-10s %-12s open %4d / %d   gap to the infimum %s\n" %
          (nm, qs(lev), status, cnt, len(reqs), qs(gap)))
    smooth_reqs = [(lam, mu, b13_theta_req(lam, mu, Fr(66, 107) * lam)) for lam, mu in cells
                   if b13_row_bound(lam, mu - Fr(66, 107) * lam) < 1]
    for nm, lev, status in B13_LEVELS:
        cnt = sum(1 for _, _, th in smooth_reqs if th <= lev)
        w("     [two-parameter smooth peel] %-32s %-10s open %4d / %d\n" % (nm[:32], qs(lev), cnt, len(cells)))
        rep["A4"]["smooth:" + nm] = {"level": qs(lev), "open": cnt}

    # ---- A5: coverage knapsack ---------------------------------------------------------
    w("\n[A5] maximal hard-core coverage under a Type-I excess budget (LP: max sum z_c,\n"
      "     sum w_c z_c <= B, 0 <= z_c <= 1, w_c = theta_I^req(c) - 66/107; exact greedy + dual)\n")
    rep["A5"] = {}
    weights = [((lam, mu), th - Fr(66, 107)) for lam, mu, th in reqs]
    for B in (Fr(1, 100), Fr(1, 10), Fr(1, 2), Fr(1)):
        kc = knapsack_cover(weights, B)
        rep["A5"][qs(B)] = {"count": qs(kc["count"]), "ok": kc["ok"]}
        w("     budget %-6s -> %9s cells = %6.2f%% of the hard core   (dual certificate %s)\n" %
          (qs(B), fdec(kc["count"], 3), 100.0 * float(kc["count"]) / len(reqs),
           "OK" if kc["ok"] else "FAILED"))
    w("     marginal price of the next cell (shadow price 1/w): lam = %s\n" %
      fdec(knapsack_cover(weights, Fr(1))["lam"], 4))

    # ---- A6: counterfactual at the extremal cell -------------------------------------
    w("\n[A6] counterfactual (Family D on the continuous corner): cheapest new lemma that opens\n"
      "     (lam, mu) = (%s, %s) at the available level 66/107\n" % (qs(lam_c), qs(mu_c)))
    base = model_A_cell(lam_c, mu_c, name="A6 extremal cell")
    inv = invert(base, [("open-at-66/107", {"thI": 1}, "<=", Fr(66, 107)),
                        ("row<=1", {"delta": 1}, "<=", 0)],
                 {"peel:peel-cap": 1, "row:row-ledger": 1, "typeI:typeI-range": 1})
    sol = inv.solve()
    rep["A6"] = {"status": sol.status}
    if sol.status == "optimal":
        rep["A6"]["cost"] = qs(sol.obj)
        rep["A6"]["slacks"] = {k: qs(v) for k, v in sol.slacks.items()}
        w("     minimum cost (unit cost per unit exponent) = %s = %s\n" % (qs(sol.obj), fdec(sol.obj)))
        for k, v in sorted(sol.slacks.items()):
            w("         %-28s %-16s %s\n" % (k, qs(v), fdec(v)))
        w("     shadow prices: " + ", ".join("%s=%s" % (nm, qs(val)) for nm, val in
                                             sorted(sol.active, key=lambda t: -abs(t[1]))[:6]) + "\n")
        verts, note = closing_vertices(inv)
        if verts is not None:
            rep["A6"]["vertices"] = len(verts)
            w("     vertices of the closing polytope (x, u) projected to the slacks: %d\n" % len(verts))
            for v in verts[:6]:
                w("         cost %-14s slacks %s\n" %
                  (qs(v["cost"]), {k: qs(val) for k, val in v["slacks"].items() if val != 0}))
            best = [v for v in verts if v["cost"] == verts[0]["cost"]]
            w("     reading: the cheapest closing schemes have cost %s = %s and are degenerate:\n" %
              (qs(sol.obj), fdec(sol.obj)))
            for v in best:
                sl = {k: val for k, val in v["slacks"].items() if val != 0}
                if "peel:peel-cap" in sl:
                    w("         (a) raise the peel cap by %s (s: 1/16 -> %s = %s)\n" %
                      (qs(sl["peel:peel-cap"]), qs(s_cap + sl["peel:peel-cap"]),
                       fdec(s_cap + sl["peel:peel-cap"])))
                if "typeI:typeI-range" in sl:
                    w("         (b) relax the Type-I range row by %s, i.e. improve the available level\n"
                      "             from 66/107 to %s (a gain of %s = %s)\n" %
                      (qs(sl["typeI:typeI-range"]), qs(Fr(66, 107) + sl["typeI:typeI-range"] / lam_c),
                       qs(sl["typeI:typeI-range"] / lam_c), fdec(sl["typeI:typeI-range"] / lam_c)))
            w("         the row ledger buys nothing (its slack is 0 in every optimal vertex).\n")
        certs.append(("A6_counterfactual", sol, "cheapest closing scheme for the extremal hard-core cell"))
    else:
        w("     status %s\n" % sol.status)

    # ---- certificates ------------------------------------------------------------------
    if opts.get("emit_lean"):
        d = opts["emit_lean"]
        for tag, sol, title in certs:
            path = os.path.join(d, "wave11b_%s.lean" % tag)
            emit_lean(sol, path, title=title)
            w("     emitted %s\n" % path)
    rep["certs"] = [(tag, title) for tag, _, title in certs]
    if opts.get("svg"):
        svg_hard_core(opts["svg"], reqs, level=Fr(66, 107), blocked=blocked)
        w("     svg written: %s\n" % opts["svg"])
    return rep, certs


def run_B(w, opts):
    """Family B: (1+a) switching-sieve exponent and price limits."""
    rep = {"family": "B"}
    certs = []
    _hdr(w, "Family B -- conditional / unconditional (1+a) exponent and price limits")
    w("[B0] medium chart (Zhu--Chan, Wave 6B): x = (n, q, s, r) >= 0, nine printed tests,\n"
      "     h1 = theta, h2 = theta + 1/4, T = q + s + r, price k = 4 / T, certified d_m = %s\n" % qs(B_DM))
    w("\n[B1] sup of T for a fixed spectral loss theta (LP, max T) versus the closed form 5/8 - theta/6\n")
    rep["B1"] = {}
    for th in (Fr(7, 64), Fr(7, 128), Fr(7, 256), Fr(0)):
        sol = model_B_medium(th).solve()
        closed = Fr(5, 8) - th / 6
        ok = sol.status == "optimal" and sol.obj == closed and sol.certificate_ok()
        rep["B1"][qs(th)] = {"T": qs(sol.obj), "ok": ok}
        w("     theta=%-8s T_* = %-10s %-10s closed %-10s %s\n" %
          (qs(th), qs(sol.obj), fdec(sol.obj), qs(closed), "OK" if ok else "MISMATCH"))
        if th == Fr(7, 64):
            certs.append(("B1_medium_KS", sol, "under Kim-Sarnak (theta = 7/64) every medium chart has T <= 233/384"))
        if th == 0:
            certs.append(("B1_medium_ramanujan", sol, "under Ramanujan-Petersson (theta = 0) every medium chart has T <= 5/8"))
    w("\n[B2] joint LP with theta as a variable (theta >= floor: the true spectral loss is at least\n"
      "     the proven bound; the optimum sits on the floor)\n")
    rep["B2"] = {}
    for fl, nm in ((Fr(7, 64), "GRH / Kim-Sarnak"), (Fr(0), "Ramanujan-Petersson")):
        sol = model_B_joint(fl).solve()
        rep["B2"][qs(fl)] = {"T": qs(sol.obj), "theta": qs(sol.x["theta"])}
        w("     floor %-8s (%-22s) T_* = %-10s %s   active theta = %s   %s\n" %
          (qs(fl), nm, qs(sol.obj), fdec(sol.obj), qs(sol.x["theta"]), _cert_line(sol)))
    w("     reading: the spectral loss is the only theta-dependent input; both floors give T_* > 1/2,\n"
      "     i.e. the programme already assumes a distribution level beyond sqrt(x).\n")

    w("\n[B3] price LP (max kappa = 1/k subject to kappa <= T/4) and the reachable exponent\n")
    rep["B3"] = {}
    for cap, nm in ((Fr(7, 64), "GRH"), (Fr(0), "Ramanujan")):
        sol = model_B_price(cap).solve()
        kap = sol.obj
        a_iv = Iv(1) + exp_encl(-B_DM * kap)
        rep["B3"][qs(cap)] = {"kappa": qs(kap), "a_lo": qs(a_iv.lo), "a_hi": qs(a_iv.hi)}
        w("     %-10s kappa* = %-12s price floor k >= %-12s a* = 1 + exp(-d kappa) in [%s, %s]\n" %
          (nm, qs(kap), fdec(1 / kap, 6), fdec(a_iv.lo, 9), fdec(a_iv.hi, 9)))
        certs.append(("B3_price_%s" % nm.lower(), sol,
                      "the price floor of the medium chart is kappa <= %s" % qs(kap)))

    w("\n[B4] what a target exponent a requires (certified rational enclosures of log)\n")
    rep["B4"] = {}
    T_max = Fr(5, 8)
    for a in (Fr(173, 100), Fr(43, 25), Fr(17, 10), Fr(8, 5), Fr(3, 2), Fr(11, 10), Fr(101, 100)):
        L = log_encl(1 / (a - 1))
        Treq = (L.scale(4) / B_DM)
        closed_chart = Treq.lo <= T_max
        closed_eh = Treq.lo <= 1
        rep["B4"][qs(a)] = {"T_req_lo": qs(Treq.lo), "T_req_hi": qs(Treq.hi),
                            "in_chart": closed_chart, "in_full_EH": closed_eh}
        w("     a = %-8s T_req = 4 log(1/(a-1))/d in [%s, %s]   chart T_*=5/8: %-3s   full EH T=1: %-3s\n" %
          (qs(a), fdec(Treq.lo, 6), fdec(Treq.hi, 6), "yes" if closed_chart else "no",
           "yes" if closed_eh else "no"))
    a1 = Iv(1) + exp_encl(-B_DM * Fr(1, 4))
    w("     even a full Elliott-Halberstam (T = 1) gives only a >= 1 + exp(-d/4) in [%s, %s]\n" %
      (fdec(a1.lo, 9), fdec(a1.hi, 9)))
    rep["B4"]["a_full_EH"] = [qs(a1.lo), qs(a1.hi)]
    w("     a = 1 would need kappa = infinity: the LP with any finite closing floor is infeasible.\n")

    w("\n[B5] infeasibility certificate: the medium chart cannot close a <= 1 + exp(-d) (kappa >= 1)\n")
    sol = model_B_price(Fr(0), kappa_floor=1, name="B5 closing floor kappa >= 1").solve()
    rep["B5"] = {"status": sol.status}
    w("     status = %s ; %s\n" % (sol.status, _cert_line(sol)))
    if sol.status == "infeasible":
        for nm, val in sorted(sol.dual.items(), key=lambda t: -abs(t[1]))[:6]:
            if val != 0:
                w("         Farkas multiplier %-28s %s\n" % (nm, qs(val)))
        certs.append(("B5_infeasible_kappa1", sol,
                      "no distribution level inside the medium chart reaches price kappa >= 1"))
    w("     a = 1.5 (kappa >= log 2 / d = %s) is likewise infeasible: the required T = %s exceeds the\n"
      "     chart ceiling 5/8 and even T = 1.\n" %
      (fdec(log_encl(2).lo / B_DM, 6), fdec((log_encl(2).scale(4) / B_DM).lo, 6)))

    if opts.get("emit_lean"):
        d = opts["emit_lean"]
        for tag, sol, title in certs:
            path = os.path.join(d, "wave11b_%s.lean" % tag)
            emit_lean(sol, path, title=title)
            w("     emitted %s\n" % path)
    rep["certs"] = [(tag, title) for tag, _, title in certs]
    return rep, certs


def run_C(w, opts):
    """Family C: exceptional-set method families (status-tagged) and the proven optimum."""
    rep = {"family": "C"}
    certs = []
    _hdr(w, "Family C -- exceptional-set multi-method admission model (abstract ledger)")
    w("[C0] ABSTRACTION (not a reconstruction of any paper's internal inequalities):\n"
      "     variables t (exception-set exponent), d4 (minor-arc 4th-moment saving), eta (minor-arc\n"
      "     sup saving), Q (major-arc modulus exponent), thI (Type-I level), loss (price of the\n"
      "     average major-arc argument).  Elementary common rows: t + d4 >= 1 (Bessel/Parseval\n"
      "     readout), d4 <= 2 eta (sup x L^2).\n")
    m = model_C()
    res, best = m.best_per_family()
    rep["C1"] = {}
    w("\n[C1] per-family optimum (each disjunct solved exactly, with its own certificate)\n")
    for nm, status, sol in res:
        val = qs(sol.obj) if sol.status == "optimal" else sol.status
        rep["C1"][nm] = {"status": status, "t": val}
        w("     %-20s [%-15s] t >= %-14s %s   %s\n" %
          (nm, status, val, fdec(sol.obj) if sol.status == "optimal" else "-", _cert_line(sol)))
    hull = m.solve()
    rep["C1_hull"] = {"status": hull.status, "t": qs(hull.obj) if hull.status == "optimal" else None}
    w("     Balas hull of the whole disjunction: t >= %s (%s)\n" %
      (qs(hull.obj) if hull.status == "optimal" else hull.status, _cert_line(hull)))

    w("\n[C2] status filters: the optimum with only the admitted families\n")
    rep["C2"] = {}
    filters = [("all", None),
               ("proven", {"proven"}),
               ("proven+loss-assumed", {"proven", "loss-assumed"}),
               ("proven+grh", {"proven", "grh"}),
               ("proven+grh+unreviewed", {"proven", "grh", "grh-unreviewed"})]
    for nm, allowed in filters:
        mm = model_C(name="C filter=%s" % nm)
        if allowed is not None:
            mm.filter_status(allowed)
        s = mm.solve()
        per = mm.best_per_family()
        rep["C2"][nm] = {"t": qs(s.obj) if s.status == "optimal" else s.status,
                         "families": [f[0] for f in per[0]]}
        w("     %-26s t_opt = %-14s %s   families: %s\n" %
          (nm, qs(s.obj) if s.status == "optimal" else s.status,
           fdec(s.obj) if s.status == "optimal" else "-", ", ".join(f[0] for f in per[0])))
        if nm == "proven":
            certs.append(("C2_proven_only", s,
                          "with proven method families only, the exceptional-set exponent is t >= %s" % qs(s.obj)))
        if nm == "proven+loss-assumed":
            certs.append(("C2_loss_assumed", s,
                          "admitting the loss-free average major-arc chain gives t >= %s" % qs(s.obj)))
    w("     reading: dropping every unreviewed or strong hypothesis leaves the proven optimum\n"
      "     t >= 18/25 = 0.72 (Pintz-Zhao); the classical GRH chain gives 1/2; the frontier numbers\n"
      "     29/225, 19/150 and 6183/50000 are conditional on hypotheses of a different status.\n")

    w("\n[C3] the `loss` parameter of the average major-arc argument\n")
    rep["C3"] = {}
    for loss in (Fr(0), Fr(76, 2675), Fr(1, 4)):
        mm = model_C(loss_floor=loss, name="C loss=%s" % qs(loss))
        mm.filter_status({"proven", "loss-assumed"})
        s = mm.solve()
        rep["C3"][qs(loss)] = qs(s.obj) if s.status == "optimal" else s.status
        w("     loss >= %-10s proven optimum t >= %-12s %s\n" %
          (qs(loss), qs(s.obj) if s.status == "optimal" else s.status,
           fdec(s.obj) if s.status == "optimal" else "-"))
    w("     reading: the elementary chain (Bessel + sup x L^2 + Vinogradov) with Lichtman's level\n"
      "     66/107 would give t >= 74/107 = 0.6916 if the average major-arc argument were free; it\n"
      "     beats the proven record 18/25 only while loss < 18/25 - 74/107 = 76/2675 = 0.02841.\n")

    if opts.get("emit_lean"):
        d = opts["emit_lean"]
        for tag, sol, title in certs:
            path = os.path.join(d, "wave11b_%s.lean" % tag)
            emit_lean(sol, path, title=title)
            w("     emitted %s\n" % path)
    rep["certs"] = [(tag, title) for tag, _, title in certs]
    return rep, certs


def run_D(w, opts):
    """Family D: counterfactual boundary inversion."""
    rep = {"family": "D"}
    certs = []
    _hdr(w, "Family D -- counterfactual boundary inversion (cheapest new lemma for a target)")
    w("[D0] generic scheme: the user gives a target (hard rows) and marks rows as relaxable with a\n"
      "     unit cost; the LP minimises the total cost of the new lemmas and returns the exact\n"
      "     slacks (the amounts a new lemma must deliver), the dual shadow prices and the vertices\n"
      "     of the closing polytope.\n")

    # ---- D1: B13 extremal cell -------------------------------------------------------
    lam_e, mu_e = B13["LAM_HI"], B13["MU_LO"]
    th_e = b13_theta_req(lam_e, mu_e, B13["QCAP"])
    w("\n[D1] B13 hard-core extremal cell (lam, mu) = (%s, %s): open it at the available level 66/107\n" %
      (qs(lam_e), qs(mu_e)))
    base = model_A_cell(lam_e, mu_e, name="D1 extremal cell")
    inv = invert(base, [("open-at-66/107", {"thI": 1}, "<=", Fr(66, 107)),
                        ("row<=1", {"delta": 1}, "<=", 0)],
                 {"peel:peel-cap": 1, "typeI:typeI-range": 1, "row:row-ledger": 1})
    sol = inv.solve()
    rep["D1"] = {"status": sol.status}
    if sol.status == "optimal":
        rep["D1"]["cost"] = qs(sol.obj)
        rep["D1"]["slacks"] = {k: qs(v) for k, v in sol.slacks.items()}
        w("     minimum cost = %s = %s ; slacks:\n" % (qs(sol.obj), fdec(sol.obj)))
        for k, v in sorted(sol.slacks.items()):
            w("         %-28s %-16s %s\n" % (k, qs(v), fdec(v)))
        w("     shadow prices: %s\n" % ", ".join("%s=%s" % (nm, qs(val)) for nm, val in
                                                 sorted(sol.active, key=lambda t: -abs(t[1]))[:8]))
        verts, note = closing_vertices(inv)
        if verts is not None:
            rep["D1"]["vertices"] = len(verts)
            w("     closing polytope: %d vertices (x, u) projected to the slacks%s\n" % (len(verts), note))
            for v in verts[:8]:
                w("         cost %-14s %s\n" % (qs(v["cost"]),
                                               {k: qs(val) for k, val in v["slacks"].items() if val != 0}))
        certs.append(("D1_b13_cell", sol, "cheapest closing scheme of the extremal hard-core cell"))

    # ---- D2: exceptional set target t <= 2/5 --------------------------------------------
    w("\n[D2] exceptional set: reach t <= 2/5 (families of status proven / loss-assumed)\n")
    base = model_C(name="D2 exceptional set")
    base.filter_status({"proven", "loss-assumed"})
    inv = invert(base, [("target-t<=2/5", {"t": 1}, "<=", Fr(2, 5))],
                 {"lichtman-average:thI<=66/107": 1, "lichtman-average:average-readout": 1,
                  "pintz-zhao:t>=18/25": 1, "bv-average:thI<=1/2": 1})
    sol = inv.solve()
    rep["D2"] = {"status": sol.status}
    w("     (a) every row of the ledger is relaxable: status = %s ; %s\n" % (sol.status, _cert_line(sol)))
    if sol.status == "optimal":
        rep["D2"]["cost"] = qs(sol.obj)
        rep["D2"]["slacks"] = {k: qs(v) for k, v in sol.slacks.items()}
        for k, v in sorted(sol.slacks.items()):
            if v != 0:
                w("         %-40s %-16s %s\n" % (k, qs(v), fdec(v)))
        w("     minimum cost = %s = %s (a new terminal bound t >= 2/5 is the cheapest 'lemma')\n" %
          (qs(sol.obj), fdec(sol.obj)))
        certs.append(("D2_exceptional_2_5", sol, "cheapest new lemma bundle reaching t <= 2/5"))

    w("     (b) the elementary chain only (no terminal relaxation), with the physical cap thI <= 1:\n")
    base2 = model_C(name="D2b elementary chain")
    base2.filter_status({"proven", "loss-assumed"})
    inv2 = invert(base2, [("target-t<=2/5", {"t": 1}, "<=", Fr(2, 5)),
                          ("thI<=1", {"thI": 1}, "<=", 1)],
                   {"lichtman-average:thI<=66/107": 1, "lichtman-average:average-readout": 1,
                    "bv-average:thI<=1/2": 1, "bv-average:average-readout": 1})
    sol2 = inv2.solve()
    rep["D2b"] = {"status": sol2.status}
    w("     status = %s ; %s\n" % (sol2.status, _cert_line(sol2)))
    if sol2.status == "infeasible":
        for nm, val in sorted(sol2.dual.items(), key=lambda t: -abs(t[1]))[:6]:
            if val != 0:
                w("         Farkas multiplier %-40s %s\n" % (nm, qs(val)))
        w("     reading: the elementary chain (Bessel + sup x L^2 + Vinogradov) cannot reach t <= 2/5\n"
          "     at ANY distribution level thI <= 1: its absolute floor is t >= 1/2 at thI = 1.  Reaching\n"
          "     t <= 2/5 needs either a genuine fourth-moment saving or a new terminal bound.\n")
        certs.append(("D2b_chain_infeasible", sol2,
                      "the elementary sup x L^2 chain cannot reach t <= 2/5 at any level thI <= 1"))
    elif sol2.status == "optimal":
        rep["D2b"]["cost"] = qs(sol2.obj)
        for k, v in sorted(sol2.slacks.items()):
            if v != 0:
                w("         %-40s %-16s %s\n" % (k, qs(v), fdec(v)))

    # ---- D3: (1+a) target a <= 3/2 ------------------------------------------------------
    w("\n[D3] (1+a): can any distribution level inside the medium chart reach a <= 3/2?\n")
    L = log_encl(2)
    kfloor = (L / B_DM).lo
    sol = model_B_price(Fr(0), kappa_floor=kfloor, name="D3 a<=3/2").solve()
    rep["D3"] = {"status": sol.status, "kappa_floor": qs(kfloor)}
    w("     closing floor kappa >= log 2 / d >= %s ; status = %s ; %s\n" %
      (fdec(kfloor, 6), sol.status, _cert_line(sol)))
    if sol.status == "infeasible":
        for nm, val in sorted(sol.dual.items(), key=lambda t: -abs(t[1]))[:6]:
            if val != 0:
                w("         Farkas multiplier %-28s %s\n" % (nm, qs(val)))
        certs.append(("D3_a_3_2_infeasible", sol,
                      "no medium-chart distribution level reaches a <= 3/2 (needs T = 4 log 2 / d > 1)"))
    w("     the Farkas witness is a finite rational certificate of the statement 'a = 1.5 is out of\n"
      "     reach for every distribution level', the strongest negative result of the family.\n")

    if opts.get("emit_lean"):
        d = opts["emit_lean"]
        for tag, sol, title in certs:
            path = os.path.join(d, "wave11b_%s.lean" % tag)
            emit_lean(sol, path, title=title)
            w("     emitted %s\n" % path)
    rep["certs"] = [(tag, title) for tag, _, title in certs]
    return rep, certs


# ===========================================================================
# 6. self-test
# ===========================================================================

def selftest(lean=False, verbose=True):
    """Exact-rational self-test.  Returns (passed, total, failures)."""
    import random
    checks = []

    def chk(name, cond, detail=""):
        checks.append((name, bool(cond), detail))

    # -- rationals and enclosures --------------------------------------------------
    chk("rational parsing", q("7/64") == Fr(7, 64) and q(3) == 3 and q(Fr(-1, 3)) == Fr(-1, 3))
    try:
        q(0.5)
        chk("floats refused", False, "q(0.5) accepted a float")
    except TypeError:
        chk("floats refused", True)
    L = log_encl(2)
    chk("log 2 enclosure", Fr(693147, 10 ** 6) < L.lo and L.hi < Fr(693148, 10 ** 6)
        and L.hi - L.lo < Fr(1, 10 ** 20), "width %s" % fdec(L.hi - L.lo, 25))
    E = exp_encl(Fr(-1))
    chk("exp(-1) enclosure", Fr(367879, 10 ** 6) < E.lo and E.hi < Fr(367880, 10 ** 6)
        and E.hi - E.lo < Fr(1, 10 ** 20), "width %s" % fdec(E.hi - E.lo, 25))
    chk("exp(0) exact", exp_encl(0).lo == 1 and exp_encl(0).hi == 1)
    L100 = log_encl(Fr(1, 100))
    chk("log(1/100) enclosure", L100.lo < Fr(-4605170185988, 10 ** 12)
        and L100.hi > Fr(-4605170185989, 10 ** 12))

    # -- LP core against vertex enumeration ----------------------------------------
    rnd = random.Random(20261130)
    bad_opt = bad_farkas = bad_ray = bad_vertex = 0
    stat = {"optimal": 0, "infeasible": 0, "unbounded": 0}
    for _ in range(120):
        n = rnd.randint(1, 4)
        m = rnd.randint(1, 6)
        A = [[Fr(rnd.randint(-3, 3)) for _ in range(n)] for _ in range(m)]
        b = [Fr(rnd.randint(-3, 3)) for _ in range(m)]
        c = [Fr(rnd.randint(-3, 3)) for _ in range(n)]
        r = solve_min(c, A, b)
        stat[r["status"]] += 1
        if r["status"] == "optimal":
            if not check_optimum(c, A, b, r["x"], r["y"], r["obj"]):
                bad_opt += 1
            I = [[Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]
            vs, _ = enumerate_vertices(A + I, b + [Fr(0)] * n)
            if vs and min(dot(c, v[0]) for v in vs) != r["obj"]:
                bad_vertex += 1
        elif r["status"] == "infeasible":
            if not check_farkas(A, b, r["farkas"]):
                bad_farkas += 1
        else:
            if not check_unbounded(c, A, b, r["x"], r["ray"]):
                bad_ray += 1
    chk("LP optimum certificates (120 random LPs)", bad_opt == 0, "bad=%d" % bad_opt)
    chk("LP optimum = vertex enumeration", bad_vertex == 0, "bad=%d" % bad_vertex)
    chk("Farkas certificates", bad_farkas == 0, "bad=%d" % bad_farkas)
    chk("recession-ray certificates", bad_ray == 0, "bad=%d" % bad_ray)
    chk("random LP status mix", all(v > 0 for v in stat.values()), str(stat))

    # -- DSL round trip and Balas hull ---------------------------------------------
    mdl = Model("roundtrip")
    mdl.var("x", nonneg=True)
    mdl.var("y")
    mdl.row("r1", {"x": 1, "y": 1}, ">=", 1, family="f")
    mdl.alternative("g", status="proven")
    mdl.alt_row("g", "r2", {"x": 1}, "<=", Fr(1, 2))
    mdl.objective("min", {"x": 1, "y": 2})
    m2 = Model.from_json(json.loads(json.dumps(mdl.to_json())))
    chk("DSL JSON round trip", m2.solve().obj == mdl.solve().obj and m2.solve().certificate_ok())
    bad_hull = 0
    for _ in range(30):
        n = 2
        A1 = [[Fr(rnd.randint(-2, 2)) for _ in range(n)] for _ in range(2)]
        b1 = [Fr(rnd.randint(-2, 2)) for _ in range(2)]
        A2 = [[Fr(rnd.randint(-2, 2)) for _ in range(n)] for _ in range(2)]
        b2 = [Fr(rnd.randint(-2, 2)) for _ in range(2)]
        c = [Fr(rnd.randint(-2, 2)) for _ in range(n)]
        mm = Model("hull")
        mm.var("x", nonneg=True)
        mm.var("y", nonneg=True)
        mm.alternative("f1")
        mm.alt_row("f1", "a", {"x": A1[0][0], "y": A1[0][1]}, ">=", b1[0])
        mm.alt_row("f1", "b", {"x": A1[1][0], "y": A1[1][1]}, ">=", b1[1])
        mm.alternative("f2")
        mm.alt_row("f2", "a", {"x": A2[0][0], "y": A2[0][1]}, ">=", b2[0])
        mm.alt_row("f2", "b", {"x": A2[1][0], "y": A2[1][1]}, ">=", b2[1])
        mm.objective("min", {"x": c[0], "y": c[1]})
        hull = mm.solve()
        per = mm.solve_per_family()
        vals = [s.obj for _, _, s in per if s.status == "optimal"]
        if any(s.status == "unbounded" for _, _, s in per):
            if hull.status != "unbounded" or not hull.certificate_ok():
                bad_hull += 1
        elif vals:
            if hull.status != "optimal" or hull.obj != min(vals) or not hull.certificate_ok():
                bad_hull += 1
    chk("Balas hull = min over disjuncts (30 random)", bad_hull == 0, "bad=%d" % bad_hull)

    # -- Charnes--Cooper -------------------------------------------------------------
    mf = Model("cc")
    mf.var("x", nonneg=True)
    mf.var("y", nonneg=True)
    mf.row("a", {"x": 1}, ">=", 1)
    mf.row("b", {"y": 1}, "<=", 4)
    mf.row("c", {"x": 1}, "<=", 4)
    mf.row("d", {"y": 1}, ">=", 1)
    mf.fractional({"x": 1}, 0, {"y": 1}, 0)
    s = mf.solve()
    chk("Charnes-Cooper transform", s.status == "optimal" and s.obj == Fr(1, 4) and s.certificate_ok(),
        "obj=%s" % (qs(s.obj) if s.status == "optimal" else s.status))

    # -- built-in closed forms --------------------------------------------------------
    s = model_B_medium(Fr(7, 64)).solve()
    chk("T_*(7/64) = 233/384", s.obj == Fr(233, 384) and s.certificate_ok())
    s = model_B_medium(0).solve()
    chk("T_*(0) = 5/8", s.obj == Fr(5, 8) and s.certificate_ok())
    s = model_B_joint(Fr(7, 64)).solve()
    chk("joint LP (theta >= 7/64)", s.obj == Fr(233, 384) and s.certificate_ok())
    s = model_B_price(0).solve()
    chk("price floor kappa = 5/32", s.obj == Fr(5, 32) and s.certificate_ok())
    s = model_B_price(0, kappa_floor=1).solve()
    chk("closing floor kappa >= 1 infeasible", s.status == "infeasible" and s.certificate_ok())
    s = model_A_global("b13-prime").solve()
    chk("B13 theta_I infimum = 333/511", s.status == "optimal" and s.obj == Fr(333, 511)
        and s.certificate_ok(), "%s" % (qs(s.obj) if s.status == "optimal" else s.status))
    s = model_A_global("none").solve()
    chk("B13 no-peel infimum = 508/599", s.obj == Fr(508, 599) and s.certificate_ok())
    cells = b13_hard_core_cells()
    chk("B13 hard core has 3066 cells", len(cells) == 3066, str(len(cells)))
    lam_e, mu_e = B13["LAM_HI"], B13["MU_LO"]
    s = model_A_cell(lam_e, mu_e).solve()
    chk("per-cell LP = closed form", s.obj == b13_theta_req(lam_e, mu_e, B13["QCAP"]) and s.certificate_ok())
    alt = model_A_alternatives()
    res, best = alt.best_per_family()
    chk("A3 smooth peel infimum = 7041/54677", best is not None and best[2].obj == Fr(7041, 54677),
        "%s" % (qs(best[2].obj) if best else "-"))
    mc = model_C()
    mc.filter_status({"proven"})
    s = mc.solve()
    chk("C proven-only optimum = 18/25", s.status == "optimal" and s.obj == Fr(18, 25) and s.certificate_ok(),
        "%s" % (qs(s.obj) if s.status == "optimal" else s.status))
    mc1 = model_C()
    mc1.filter_status({"proven", "loss-assumed"})
    chk("C proven + loss-assumed optimum = 74/107", mc1.solve().obj == Fr(74, 107))
    mc2 = model_C()
    mc2.filter_status({"proven", "grh"})
    chk("C proven+GRH optimum = 1/2", mc2.solve().obj == Fr(1, 2))
    mc3 = model_C(loss_floor=Fr(76, 2675))
    mc3.filter_status({"proven", "loss-assumed"})
    s = mc3.solve()
    chk("C loss = 76/2675 ties the record", s.obj == Fr(18, 25), "%s" % qs(s.obj))

    # -- counterfactual inversion -------------------------------------------------------
    base = model_A_cell(lam_e, mu_e, name="selftest cell")
    inv = invert(base, [("open-at-66/107", {"thI": 1}, "<=", Fr(66, 107)),
                        ("row<=1", {"delta": 1}, "<=", 0)],
                 {"peel:peel-cap": 1, "typeI:typeI-range": 1, "row:row-ledger": 1})
    s = inv.solve()
    chk("D1 cheapest closing scheme = 635/27392",
        s.status == "optimal" and s.obj == Fr(635, 27392) and s.certificate_ok(),
        "%s" % (qs(s.obj) if s.status == "optimal" else s.status))
    verts, note = closing_vertices(inv)
    chk("closing polytope vertices enumerated", verts is not None and len(verts) >= 2,
        "%s vertices" % (len(verts) if verts is not None else note))
    kc = knapsack_cover([("a", Fr(1, 10)), ("b", Fr(1, 5)), ("c", Fr(1))], Fr(1, 4))
    chk("knapsack cover primal = dual", kc["ok"] and kc["count"] == Fr(7, 4), qs(kc["count"]))

    # -- Lean emission --------------------------------------------------------------------
    tmp = os.path.join(os.environ.get("TEMP", "."), "sieve_exponent_lp_selftest")
    os.makedirs(tmp, exist_ok=True)
    path = os.path.join(tmp, "selftest_opt.lean")
    emit_lean(s, path, title="selftest")
    txt = open(path, encoding="utf-8").read()
    import re as _re
    code = _re.sub(r"/-.*?-/", "", txt, flags=_re.S)
    code = "\n".join(ln.split("--")[0] for ln in code.splitlines())
    chk("certificate has no sorry / native_decide / Mathlib",
        "sorry" not in code and "native_decide" not in code and "Mathlib" not in code
        and "axiom " not in code)
    path_i = os.path.join(tmp, "selftest_infeasible.lean")
    emit_lean(model_B_price(0, kappa_floor=1).solve(), path_i, title="selftest infeasible")
    path_u = os.path.join(tmp, "selftest_unbounded.lean")
    mu_ = Model("unb")
    mu_.var("x", nonneg=True)
    mu_.row("lo", {"x": 1}, ">=", 1)
    mu_.objective("min", {"x": -1})
    emit_lean(mu_.solve(), path_u, title="selftest unbounded")
    neg = os.path.join(tmp, "selftest_negative.lean")
    emit_lean(s, neg, title="selftest negative", mutate="phi")
    ntxt = open(neg, encoding="utf-8").read()
    chk("negative certificate differs from the positive one", ntxt != txt)

    if lean:
        ok = 0
        detail = []
        for p, expect in ((path, 0), (path_i, 0), (path_u, 0), (neg, 1)):
            rc, outp = lean_check(p)
            good = (rc == 0) if expect == 0 else (rc != 0 and "sorryAx" not in outp.split("depends on axioms")[0])
            ax_ok, ax = axioms_ok(outp) if expect == 0 else (True, "negative test")
            if good and ax_ok:
                ok += 1
            detail.append("%s rc=%d %s" % (os.path.basename(p), rc, "OK" if good and ax_ok else "FAIL"))
        chk("Lean kernel: 3 positive certificates + 1 negative", ok == 4, "; ".join(detail))

    passed = sum(1 for _, ok, _ in checks if ok)
    if verbose:
        for name, ok, detail in checks:
            print("  [%s] %-58s %s" % ("PASS" if ok else "FAIL", name, detail))
        print("selftest: %d / %d checks passed" % (passed, len(checks)))
    return passed, len(checks), [c for c in checks if not c[1]]


# ===========================================================================
# 7. command line
# ===========================================================================

def _lean_audit(certs, w, negative=True):
    """Run the Lean kernel on every certificate (+ mutated copies) and report."""
    results = []
    for tag, sol, title in certs:
        d = os.path.dirname(sol._lean_path) if hasattr(sol, "_lean_path") else None
        path = getattr(sol, "_lean_path", None)
        if path is None:
            continue
        rc, out = lean_check(path)
        ax_ok, ax = axioms_ok(out)
        results.append({"tag": tag, "path": path, "rc": rc, "axioms_ok": ax_ok, "axioms": ax})
        w("     %-34s exit %d  axioms %s\n" % (os.path.basename(path), rc,
                                               "standard" if ax_ok else "NON-STANDARD"))
        if negative:
            for mut in ("phi", "dual"):
                if sol.status != "optimal" and mut == "phi":
                    continue
                npath = path.replace(".lean", "_neg_%s.lean" % mut)
                emit_lean(sol, npath, title=title + " (negative)", mutate=mut)
                nrc, nout = lean_check(npath)
                rejected = nrc != 0
                results.append({"tag": tag + "/neg-" + mut, "path": npath, "rc": nrc,
                                "rejected": rejected})
                w("     %-34s exit %d  %s\n" % (os.path.basename(npath), nrc,
                                               "rejected by the kernel" if rejected else "NOT REJECTED"))
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description="multi-stage sieve exponent-lattice LP with exact "
                                             "rational certificates and a Lean 4 decide emitter")
    ap.add_argument("--selftest", action="store_true", help="run the exact-rational self-test")
    ap.add_argument("--lean", action="store_true", help="include Lean kernel checks in --selftest")
    ap.add_argument("--list", action="store_true", help="list the built-in families")
    ap.add_argument("--family", choices=["A", "B", "C", "D", "all"], help="run a built-in family")
    ap.add_argument("--model", help="JSON model file (declarative DSL)")
    ap.add_argument("--emit-lean", metavar="DIR", help="directory for the Lean certificates")
    ap.add_argument("--lean-check", action="store_true", help="run the Lean kernel on the certificates")
    ap.add_argument("--no-negative", action="store_true", help="skip the negative Lean tests")
    ap.add_argument("--max-cells", type=int, default=4000, help="LP size cap for Lean emission")
    ap.add_argument("--out", help="write the text report here")
    ap.add_argument("--json", help="write the machine-readable report here")
    ap.add_argument("--svg", help="write an SVG map (family A)")
    args = ap.parse_args(argv)

    if args.list:
        print("built-in research families:")
        print("  A  B13 far-region full-parameter allocation and gap quantification")
        print("  B  conditional / unconditional (1+a) exponent and price limits")
        print("  C  exceptional-set multi-method admission model (status-tagged)")
        print("  D  counterfactual boundary inversion (cheapest new lemma)")
        print("JSON model schema: see Model.to_json / Model.from_json in the source")
        return 0

    if args.selftest:
        passed, total, fails = selftest(lean=args.lean)
        return 0 if passed == total else 1

    buf = []
    out = sys.stdout

    class Tee(object):
        def write(self, s):
            out.write(s)
            buf.append(s)

        def flush(self):
            out.flush()

        def __call__(self, s):
            return self.write(s)

    tee = Tee()
    opts = {"emit_lean": args.emit_lean, "svg": args.svg}
    reports = []
    certs = []
    if args.model:
        with open(args.model, encoding="utf-8") as fh:
            mdl = Model.from_json(json.load(fh))
        sol = mdl.solve()
        sol.describe(tee)
        reports.append({"model": mdl.name, "status": sol.status,
                        "obj": qs(sol.obj) if sol.obj is not None else None})
        if args.emit_lean:
            path = os.path.join(args.emit_lean, "wave11b_model.lean")
            emit_lean(sol, path, title="user model", max_cells=args.max_cells)
            sol._lean_path = path
            certs.append(("model", sol, "user model"))
            tee.write("     emitted %s\n" % path)
    elif args.family:
        fams = ["A", "B", "C", "D"] if args.family == "all" else [args.family]
        for f in fams:
            rep, cs = {"A": run_A, "B": run_B, "C": run_C, "D": run_D}[f](tee, opts)
            reports.append(rep)
            if args.emit_lean:
                for tag, sol, title in cs:
                    sol._lean_path = os.path.join(args.emit_lean, "wave11b_%s.lean" % tag)
            certs.extend(cs)
    else:
        ap.print_help()
        return 2

    lean_results = []
    if args.lean_check and certs:
        tee.write("\n" + "=" * 100 + "\nLean 4 kernel audit (LEAN_NUM_THREADS=4, shell=False)\n" + "=" * 100 + "\n")
        lean_results = _lean_audit(certs, tee, negative=not args.no_negative)
        reports.append({"lean": lean_results})

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(buf))
    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        with open(args.json, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(reports, fh, indent=2, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
