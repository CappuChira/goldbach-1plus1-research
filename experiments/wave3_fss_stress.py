#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 3 / FSS -- Finite Simplex Sieve: cross-scale stress test.

Uses the Track B prototype (fss_parity_budget.py) and adds

  (1) cell-count scaling   M = 4 .. 32      (exact rational LP for M <= 8,
                                             float Bland simplex for M >= 10)
  (2) (z, y) parameter variation
  (3) calibration perturbation (A0, ERR0)
  (4) the feasible region in the slack space (sigma_U, sigma_B, sigma_2)
  (5) a finite-N check of the model: the exact switched semiprime mass
        P2(N)  = #{(q1,q2) : z <= q1 <= q2, q1 q2 < N, N - q1 q2 prime}
      and the exact U-mass  sum_{q in cell} 1/phi(q)  against the model
      integrals, in A-units  N V_N(z), for N = 1e6, 1e7 (and 1e8).
"""
from fractions import Fraction as Fr
from math import log
import bisect
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fss_parity_budget import (FSS, XZ, XY, cV_encl, log_encl, sieve_primes,
                               U_coeff, B_coeff, T2_coeff)


# ---------------------------------------------------------------------------
# float Bland simplex (same algorithm as fss_parity_budget.simplex_max)
# ---------------------------------------------------------------------------

def simplex_max_f(c, rows, rhs):
    n, m = len(c), len(rows)
    N = n + 2 * m
    T = [[0.0] * (N + 1) for _ in range(m)]
    basis = [0] * m
    for i in range(m):
        for j in range(n):
            T[i][j] = float(rows[i][j])
        T[i][n + i] = -1.0
        T[i][n + m + i] = 1.0
        T[i][N] = float(rhs[i])
        basis[i] = n + m + i

    def pivot(r, j):
        p = T[r][j]
        T[r] = [v / p for v in T[r]]
        for i in range(m):
            if i != r and T[i][j] != 0.0:
                f = T[i][j]
                T[i] = [a - f * b for a, b in zip(T[i], T[r])]
        basis[r] = j

    def run(cost):
        while True:
            rj = [cost[j] for j in range(N)]
            for i in range(m):
                cb = cost[basis[i]]
                if cb != 0.0:
                    row = T[i]
                    for j in range(N):
                        if row[j] != 0.0:
                            rj[j] -= cb * row[j]
            enter = -1
            for j in range(N):
                if rj[j] > 1e-12:
                    enter = j
                    break
            if enter < 0:
                return sum(cost[basis[i]] * T[i][N] for i in range(m))
            leave, best = -1, None
            for i in range(m):
                a = T[i][enter]
                if a > 1e-12:
                    ratio = T[i][N] / a
                    if best is None or ratio < best - 1e-15 or (abs(ratio - best) <= 1e-15 and basis[i] < basis[leave]):
                        best, leave = ratio, i
            if leave < 0:
                return None
            pivot(leave, enter)

    cost1 = [0.0] * N
    for i in range(m):
        cost1[n + m + i] = -1.0
    v1 = run(cost1)
    if v1 is None or v1 < -1e-9:
        return None, None
    keep = [i for i in range(m) if basis[i] < n + m]
    T2 = [[T[i][k] for k in range(n + m)] + [T[i][N]] for i in keep]
    basis2 = [basis[i] for i in keep]
    T, basis, m, N = T2, basis2, len(keep), n + m
    cost2 = [float(c[j]) if j < n else 0.0 for j in range(N)]
    val = run(cost2)
    x = [0.0] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][N]
    return val, x


class FSSf:
    """float mirror of fss_parity_budget.FSS (same certified inputs, rounded)."""

    def __init__(self, M, xz=XZ, xy=XY, A0=None, ERR0=None):
        self.M = M
        self.a = [xz + (xy - xz) * Fr(i, M) for i in range(M + 1)]
        cV = cV_encl()
        self.kappa = (cV[0] / xz, cV[1] / xz)
        self.U = [U_coeff(self.a[i], self.a[i + 1])[1] for i in range(M)]
        self.B = [B_coeff(self.a[i], self.a[i + 1], self.kappa[0])[1] for i in range(M)]
        self.T2 = [T2_coeff(self.a[i], self.a[i + 1], self.kappa[0])[1] for i in range(M)]
        self.T2_total = T2_coeff(xz, Fr(1, 2), self.kappa[0])[1]
        self.A0 = A0 if A0 is not None else Fr(9986, 10000)
        self.ERR0 = ERR0 if ERR0 is not None else Fr(79, 10000)

    def calibrate(self):
        sumU = sum(self.U)
        sumB = sum(self.B)
        sigU = Fr(8006, 10000) / (sumU / 2)
        sigB = Fr(18438, 100000) * 2 / sumB
        return float(sigU), float(sigB), float(sumU), float(sumB)

    def lp_K2(self, sigU, sigB):
        M = self.M
        n = 2 * M
        c = [0.0] * n
        for i in range(M):
            c[i] = -sigU * float(self.U[i])
            c[M + i] = -sigB * float(self.B[i])
        rows, rhs = [], []
        for i in range(M):
            r = [0.0] * n
            r[i] = r[M + i] = 1.0
            rows.append(r); rhs.append(1.0)
        for i in range(M):
            for j in range(i + 1, M):
                r = [0.0] * n
                r[i] = r[j] = 1.0
                rows.append(r); rhs.append(1.0)
        val, x = simplex_max_f(c, rows, rhs)
        if val is None:
            return None, None
        return val + float(self.A0) - float(self.ERR0), x

    def lp_K1(self, sigU, sigB, sig2):
        val, x = self.lp_K2(sigU, sigB)
        if val is None:
            return None, None
        return val - sig2 * float(self.T2_total), x


def fmt(v, d=6):
    return f"{float(v):.{d}f}"


def part1():
    print("[1] cell-count scaling (z = N^{1/11}, y = N^{1/3}, K2 calibration)")
    print(f"    {'M':>4} {'LP opt':>10} {'const':>10} {'LP-const':>11} {'T2':>10} {'sigma_2*':>10} {'sec':>6}")
    for M in (4, 6, 8, 10, 12, 16):
        t0 = time.time()
        if M <= 8:                                  # exact rational prototype
            fss = FSS(M=M)
            sumU = sum(fss.Uv(i) for i in range(M))
            sumB = sum(fss.Bv(i) for i in range(M))
            sigU = Fr(8006, 10000) / (sumU / 2)
            sigB = Fr(18438, 100000) * 2 / sumB
            st, val, x = fss.lp_K2(sigU, sigB)
            bal = fss.A0 - fss.ERR0 - sigU * (sumU / 2) - sigB * (sumB / 2)
            T2 = fss.T2_total[1]
            val = float(val); bal = float(bal); T2 = float(T2)
        else:
            f = FSSf(M)
            sigU, sigB, sumU, sumB = f.calibrate()
            val, x = f.lp_K2(sigU, sigB)
            bal = float(f.A0) - float(f.ERR0) - sigU * sumU / 2 - sigB * sumB / 2
            T2 = float(f.T2_total)
        print(f"    {M:4d} {fmt(val):>10} {fmt(bal):>10} {fmt(val - bal):>11} {fmt(T2):>10} "
              f"{fmt(val / T2):>10} {time.time() - t0:6.1f}", flush=True)


def part2():
    print("\n[2] (z, y) variation at M = 12")
    print(f"    {'z':>8} {'y':>8} {'sigma_U':>9} {'sigma_B':>9} {'LP opt':>10} {'T2':>9} {'sigma_2*':>10}")
    for xz, xy in ((Fr(1, 11), Fr(1, 3)), (Fr(1, 10), Fr(1, 3)), (Fr(1, 12), Fr(1, 3)),
                   (Fr(1, 11), Fr(3, 10)), (Fr(1, 11), Fr(7, 20)), (Fr(1, 9), Fr(3, 10))):
        f = FSSf(12, xz, xy)
        sigU, sigB, sumU, sumB = f.calibrate()
        val, x = f.lp_K2(sigU, sigB)
        print(f"    {fmt(xz, 4):>8} {fmt(xy, 4):>8} {fmt(sigU, 4):>9} {fmt(sigB, 4):>9} "
              f"{fmt(val):>10} {fmt(f.T2_total):>9} {fmt(val / float(f.T2_total)):>10}", flush=True)


def part3():
    print("\n[3] calibration perturbation at M = 12 (K2 numbers +-)")
    print(f"    {'A0':>9} {'ERR0':>9} {'LP opt':>10} {'sigma_2*':>10}")
    base_A, base_E = Fr(9986, 10000), Fr(79, 10000)
    for da, de in ((Fr(1), Fr(1)), (Fr(11, 10), Fr(1)), (Fr(9, 10), Fr(1)),
                   (Fr(1), Fr(3, 2)), (Fr(1), Fr(1, 2)), (Fr(9, 10), Fr(3, 2))):
        f = FSSf(12, A0=base_A * da, ERR0=base_E * de)
        sigU, sigB, sumU, sumB = f.calibrate()
        val, x = f.lp_K2(sigU, sigB)
        print(f"    {fmt(f.A0, 5):>9} {fmt(f.ERR0, 5):>9} {fmt(val):>10} "
              f"{fmt(val / float(f.T2_total)):>10}", flush=True)


def part4():
    print("\n[4] feasible region: largest sigma_U with a positive 1+1 balance (M = 12)")
    f = FSSf(12)
    print(f"    {'sigma_B':>9} " + " ".join(f"s2={s:>4}" for s in ('1', '2')))
    for sb in (1.0, 1.5, 2.0, 2.5, 3.0):
        row = []
        for s2 in (1.0, 2.0):
            lo, hi = 0.0, 20.0
            for _ in range(30):
                mid = (lo + hi) / 2
                v, _ = f.lp_K1(mid, sb, s2)
                if v is not None and v > 0:
                    lo = mid
                else:
                    hi = mid
            row.append(f"{fmt(lo, 4):>7}")
        print(f"    {fmt(sb, 3):>9} " + " ".join(row), flush=True)


def vN(z, N, primes):
    v = Fr(1)
    for p in primes:
        if p >= z:
            break
        if N % p == 0:
            continue
        v *= Fr(p - 2, p - 1)
    return v


def part5(Ns):
    print("\n[5] finite-N check of the model (exact counts vs the PNT + Mertens model)")
    print(f"    {'N':>10} {'z':>8} {'A-exact/model':>14} {'P2-exact/model':>16} {'P2^L-exact/model':>18} "
          f"{'U-mass ex./mod.':>16} {'sec':>6}")
    f12 = FSSf(12)
    T2 = float(f12.T2_total)
    for N in Ns:
        t0 = time.time()
        L = log(N)
        z = N ** (1 / 11)
        isp = bytearray([1]) * (N + 1)
        isp[0] = isp[1] = 0
        i = 2
        while i * i <= N:
            if isp[i]:
                isp[i * i::i] = bytearray(len(isp[i * i::i]))
            i += 1
        primes = [k for k in range(N + 1) if isp[k]]
        V = float(vN(z, N, [p for p in primes if p < z + 2]))
        zpr = [p for p in primes if p < z and N % p]
        A = 0.0
        for p in primes:
            ok = True
            for q in zpr:
                if (N - p) % q == 0:
                    ok = False
                    break
            if ok:
                A += log(p)
        Amodel = N * V
        p2 = 0
        p2L = 0.0
        zq = bisect.bisect_left(primes, z)
        for i in range(zq, len(primes)):
            q1 = primes[i]
            if q1 * q1 >= N:
                break
            top = N // q1
            for j in range(i, len(primes)):
                q2 = primes[j]
                if q2 > top:
                    break
                m = N - q1 * q2
                if isp[m]:
                    p2 += 1
                    p2L += log(q1) + log(q2)
        P2model = N * V * T2
        P2Lmodel = N * V * T2 * L
        a0, a1 = f12.a[0], f12.a[1]
        lo, hi = int(N ** float(a0)) + 1, int(N ** float(a1))
        Uexact = float(sum(Fr(1, q - 1) for q in primes if lo <= q < hi))
        Umodel = float(log_encl(a1 / a0)[1])
        print(f"    {N:10d} {z:8.2f} {A / Amodel:14.5f} {p2 / P2model:16.5f} {p2L / P2Lmodel:18.5f} "
              f"{Uexact / Umodel:16.5f} {time.time() - t0:6.1f}", flush=True)



def J_encl(n=256):
    """certified enclosure of  J = int_{1/11}^{1/3} log(2-3x)/(x(1-x)) dx
    (integrand is positive and decreasing on the interval)."""
    from fss_parity_budget import log_encl, round_down, round_up
    a, b = Fr(1, 11), Fr(1, 3)
    h = (b - a) / n
    lo = hi = Fr(0)
    for i in range(n):
        x0, x1 = a + i * h, a + (i + 1) * h
        f0 = log_encl(2 - 3 * x0)[0] / (x0 * (1 - x0))
        f1 = log_encl(2 - 3 * x1)[0] / (x1 * (1 - x1))
        lo += f1 * h
        hi += f0 * h
    return (round_down(lo), round_up(hi))


def part6():
    """Correction of the Track B model found by the finite-N check.

    Track B writes the B / semiprime masses with the factor 1/kappa, kappa = 11 c_V.
    In A-units (A-term = sum_{p in A} log p ~ N V_N(z), i.e. *log weighted* hits) a hit
    contributes Lambda(N - q1 q2) ~ L, while the hit probability is
    V_N(z) * e^gamma * log z / L, so the mass is
        T2 = (e^gamma / 11) * int log((1-x)/x) dx/x          (factor c_V e^gamma vs 1/kappa)
        B  = (e^gamma / 11) * int_{1/11}^{1/3} log(2-3x) / (x(1-x)) dx
    (the Track B B-integrand log(3(1-x))/x is also wrong: the lower cut q2 >= y gives
     log(2-3x), and the q2 <= q3 subtraction is a finite-N correction)."""
    from fss_parity_budget import cV_encl, log_encl
    cV = cV_encl()
    eg_lo = Fr(56145948356688510, 10 ** 17)
    eg_hi = Fr(56145948356688520, 10 ** 17)
    egam = (Fr(1) / eg_hi, Fr(1) / eg_lo)
    hitw = (cV[0] * egam[0], cV[1] * egam[1])
    f8 = FSS(M=8)
    T2_TB = f8.T2_total
    B_TB = (sum(f8.B[i][0] for i in range(8)), sum(f8.B[i][1] for i in range(8)))
    J = J_encl()
    T2_c = (T2_TB[0] * hitw[0], T2_TB[1] * hitw[1])
    B_c = (B_TB[0] * hitw[0] * J[0] / Fr(11542, 10000), B_TB[1] * hitw[1] * J[1] / Fr(11542, 10000))
    Phi2 = Fr(143, 25000)
    sumU = sum(f8.Uv(i) for i in range(8))
    print("\n[6] model correction found by the finite-N check (log-weighted A-units)")
    print(f"    c_V e^gamma in [{float(hitw[0]):.7f}, {float(hitw[1]):.7f}]")
    print(f"    T2 : TrackB [{float(T2_TB[0]):.6f}, {float(T2_TB[1]):.6f}]  ->  corrected "
          f"[{float(T2_c[0]):.6f}, {float(T2_c[1]):.6f}]")
    print(f"    B  : TrackB [{float(B_TB[0]):.6f}, {float(B_TB[1]):.6f}]  ->  corrected "
          f"[{float(B_c[0]):.6f}, {float(B_c[1]):.6f}]   (J in [{float(J[0]):.6f}, {float(J[1]):.6f}])")
    print(f"    sigma_2* : TrackB {float(Phi2 / T2_TB[1]):.6f}  ->  corrected {float(Phi2 / T2_c[1]):.6f}")
    print(f"    sigma_B  : TrackB {float(Fr(36876, 100000) / B_TB[1]):.4f}  ->  corrected "
          f"{float(Fr(36876, 100000) / B_c[1]):.4f}")
    sh_TB = (f8.A0 - f8.ERR0 - B_TB[1] / 2 - T2_TB[1]) / (sumU / 2)
    sh_c = (f8.A0 - f8.ERR0 - B_c[1] / 2 - T2_c[1]) / (sumU / 2)
    print(f"    sharp regime sigma_U bound : TrackB {float(sh_TB):.4f}  ->  corrected {float(sh_c):.4f}"
          f"   ({'< 1: even perfect B / semiprime bounds cannot close 1+1' if sh_c < 1 else '>= 1'})")
    print("    validation (exact hits / model):")
    for N, exact, V in ((10 ** 5, 3408, 1.0), (10 ** 6, 17691, 0.5), (10 ** 7, 142190, 0.5)):
        L = log(N)
        print(f"      N={N:9d}  exact={exact:7d}  TrackB={N * V * float(T2_TB[1]):10.0f} "
              f"(x{exact / (N * V * float(T2_TB[1])):.3f})  corrected={N * V * float(T2_c[1]) / L:10.0f} "
              f"(x{exact / (N * V * float(T2_c[1]) / L):.3f})")
    return hitw, T2_c, B_c, J


def main():
    print("=" * 78)
    print("Wave 3 / FSS : finite simplex sieve -- cross-scale stress test")
    print("=" * 78)
    part1()
    part2()
    part3()
    part4()
    part5([10 ** 5, 10 ** 6, 10 ** 7])
    part6()


if __name__ == '__main__':
    main()
