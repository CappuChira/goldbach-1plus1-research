#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 5C 工具 ①：纯标准库 Dirichlet L-函数低阶真实零点引擎
==========================================================
用途：为「锐对角零点对双重和」实验提供 *真实* 低阶零点
      (zeta 与若干本原 Dirichlet L(s,chi)) 以及 |zeta'(rho)|。

方法（全部标准库，无 numpy/mpmath）：
  * Bernoulli 数 B_2..B_2K 用精确有理递推求出；
  * Hurwitz zeta 用 Euler-Maclaurin（自适应项数 N(t)，K=16 尾项），
    同时给出解析导数 d/ds zeta(s,a)；
  * L(s,chi) = q^{-s} * sum_{a=1..q} chi(a) zeta(s, a/q)；
  * 完成函数 Lambda(s,chi) = (q/pi)^{(s+a)/2} Gamma((s+a)/2) L(s,chi)，
    Gamma 用「移位 + Stirling 渐近级数」；
  * 临界线上 e^{-i phi} Lambda(1/2+it,chi) 为实值（phi = arg(eps)/2，
    eps = tau(chi)/(i^a sqrt q)），扫描变号 + 二分求零点。

输出：wave5c_zeros_cache.txt（制表符分隔），并在 stdout 打印自检表。
"""
import cmath
import math
import sys
from fractions import Fraction

# ----------------------------------------------------------------------
# 0. Bernoulli 数（精确）
# ----------------------------------------------------------------------
def bernoulli_even(kmax):
    """返回 [B_2, B_4, ..., B_{2*kmax}]（Fraction 精确值）。"""
    B = [Fraction(0)] * (2 * kmax + 2)
    B[0] = Fraction(1)
    for n in range(1, 2 * kmax + 2):
        acc = Fraction(0)
        for k in range(n):
            acc += Fraction(math.comb(n + 1, k)) * B[k]
        B[n] = -acc / Fraction(n + 1)
    return [B[2 * k] for k in range(1, kmax + 1)]


KTAIL = 16
BEV = bernoulli_even(KTAIL + 1)           # B_2 .. B_{2(KTAIL+1)}
COEF = [BEV[k - 1] / Fraction(math.factorial(2 * k)) for k in range(1, KTAIL + 1)]
COEF_F = [float(c) for c in COEF]
STIR = [float(BEV[k - 1]) / (2 * k * (2 * k - 1)) for k in range(1, 13)]  # Stirling 尾项


# ----------------------------------------------------------------------
# 1. Hurwitz zeta 及其导数（Euler-Maclaurin）
# ----------------------------------------------------------------------
def _em_N(t):
    return max(40, int(0.5 * t) + 30)


def hurwitz(s, a, want_deriv=False):
    """zeta(s,a) (a>0)。s 为 complex。返回 zeta 或 (zeta, zeta')。"""
    t = abs(s.imag)
    N = _em_N(t)
    x = N + a
    lx = math.log(x)
    tot = 0j
    dtot = 0j
    for n in range(N):
        ln = math.log(n + a)
        w = cmath.exp(-s * ln)
        tot += w
        if want_deriv:
            dtot -= ln * w
    # (N+a)^{1-s}/(s-1)
    xw = cmath.exp((1 - s) * lx)
    tot += xw / (s - 1)
    if want_deriv:
        dtot += -lx * xw / (s - 1) - xw / ((s - 1) ** 2)
    # (1/2)(N+a)^{-s}
    xs = cmath.exp(-s * lx)
    tot += 0.5 * xs
    if want_deriv:
        dtot += -0.5 * lx * xs
    # 尾项 sum_k B_2k/(2k)! (s)_{2k-1} (N+a)^{-s-2k+1}
    poch = s                      # (s)_1
    powx = xs / x                 # (N+a)^{-s-1}
    x2 = 1.0 / (x * x)
    for k in range(1, KTAIL + 1):
        if k > 1:
            poch = poch * (s + (2 * k - 3)) * (s + (2 * k - 2))
            powx = powx * x2
        c = COEF_F[k - 1]
        term = c * poch * powx
        tot += term
        if want_deriv:
            harm = 0j
            for j in range(2 * k - 1):
                harm += 1.0 / (s + j)
            dtot += c * powx * (poch * harm - lx * poch)
    if want_deriv:
        return tot, dtot
    return tot


def zeta(s, want_deriv=False):
    return hurwitz(s, 1.0, want_deriv)


# ----------------------------------------------------------------------
# 2. Gamma（移位 + Stirling）
# ----------------------------------------------------------------------
def log_gamma(z):
    m = 0
    zz = z
    while zz.real < 14.0:
        zz = zz + 1.0
        m += 1
    lz = cmath.log(zz)
    res = (zz - 0.5) * lz - zz + 0.5 * math.log(2 * math.pi)
    inv = 1.0 / (zz * zz)
    pw = 1.0 / zz
    for k in range(1, 13):
        res += STIR[k - 1] * pw
        pw = pw * inv
    for j in range(m):
        res -= cmath.log(z + j)
    return res


# ----------------------------------------------------------------------
# 3. Dirichlet 特征
# ----------------------------------------------------------------------
def make_character(q, values):
    """values: dict r -> complex, r=1..q（未列出的 r 视为 0）。"""
    chi = [0j] * (q + 1)
    for r, v in values.items():
        chi[r] = complex(v)
    parity = 0 if (q == 1 or abs(chi[q - 1] - 1.0) < 1e-12) else 1
    return {"q": q, "chi": chi, "a": parity}


def chars_prime_mod(q):
    """素数模 q 的全部本原特征（取 (Z/q)^* 的生成元 g）。"""
    units = [r for r in range(1, q) if math.gcd(r, q) == 1]
    phi = len(units)
    g = None
    for cand in units:
        seen = set()
        x = 1
        for _ in range(phi):
            x = (x * cand) % q
            seen.add(x)
        if len(seen) == phi:
            g = cand
            break
    out = []
    for k in range(phi):
        vals = {}
        x = 1
        for j in range(phi):
            vals[x] = cmath.exp(2j * math.pi * k * j / phi)
            x = (x * g) % q
        out.append(make_character(q, vals))
    return out


def gauss_sum(ch):
    q = ch["q"]
    return sum(ch["chi"][r] * cmath.exp(2j * math.pi * r / q) for r in range(1, q + 1))


def L_val(ch, s, want_deriv=False):
    q = ch["q"]
    tot = 0j
    dtot = 0j
    for r in range(1, q + 1):
        c = ch["chi"][r]
        if abs(c) < 1e-14:
            continue
        if want_deriv:
            z, dz = hurwitz(s, r / q, True)
            tot += c * z
            dtot += c * dz
        else:
            tot += c * hurwitz(s, r / q)
    qs = cmath.exp(-s * math.log(q))
    if want_deriv:
        return qs * tot, qs * (dtot - math.log(q) * tot)
    return qs * tot


def completed(ch, t):
    """e^{-i phi} Lambda(1/2+it, chi)，临界线上为实值。"""
    q = ch["q"]
    a = ch["a"]
    s = complex(0.5, t)
    tau = gauss_sum(ch)
    eps = tau / ((1j ** a) * math.sqrt(q))
    phi = cmath.phase(eps) / 2.0
    lg = log_gamma((s + a) / 2.0)
    pref = cmath.exp((s + a) / 2.0 * math.log(q / math.pi) + lg)
    return cmath.exp(-1j * phi) * pref * L_val(ch, s)


# ----------------------------------------------------------------------
# 4. 零点搜索
# ----------------------------------------------------------------------
def find_zeros(ch, tmax, step=0.2, tmin=0.6, tol=1e-11):
    zs = []
    t = tmin
    fprev = completed(ch, t).real
    while t < tmax:
        t2 = t + step
        f2 = completed(ch, t2).real
        if fprev == 0.0:
            zs.append(t)
        elif fprev * f2 < 0:
            lo, hi, flo = t, t2, fprev
            while hi - lo > tol:
                mid = 0.5 * (lo + hi)
                fm = completed(ch, mid).real
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            zs.append(0.5 * (lo + hi))
        t, fprev = t2, f2
    return zs


# ----------------------------------------------------------------------
# 5. 主流程
# ----------------------------------------------------------------------
KNOWN_ZETA = [14.134725141734693, 21.022039638771555, 25.010857580145688,
              30.424876125859513, 32.935061587739190, 37.586178158825671,
              40.918719012147495, 43.327073280914999, 48.005150881167159,
              49.773832477672302, 52.970321477713460, 56.446247697063394,
              59.347044002602353, 60.831778524052809, 65.112544048081607,
              67.079810529494173, 69.546401711173979, 72.067157674481907,
              75.704690699083933, 77.144840068874805, 79.337375020249367,
              82.910380854086030, 84.735492980517050, 87.425274613082229,
              88.809111207584465, 92.491899271558474, 94.651344040519886,
              95.870634228245323, 98.831194218193692, 101.317851005731391]


def main():
    tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 200.0
    out_path = sys.argv[2] if len(sys.argv) > 2 else "wave5c_zeros_cache.txt"
    print("== Wave 5C 工具 ①：真实低阶零点引擎 (Euler-Maclaurin Hurwitz) ==")
    print("Bernoulli 尾项阶 K=%d，N(t)=max(40, 0.5t+30)" % KTAIL)
    # --- zeta ---
    zch = make_character(1, {1: 1.0})
    gz = find_zeros(zch, tmax)
    print("\n[zeta] T<=%g: %d 个零点" % (tmax, len(gz)))
    err = max(abs(a - b) for a, b in zip(gz, KNOWN_ZETA))
    print("  与前 %d 个已知零点最大偏差 = %.3e" % (len(KNOWN_ZETA), err))
    print("  前 8 个: " + ", ".join("%.6f" % g for g in gz[:8]))
    # |zeta'(rho)|
    zp = []
    for g in gz:
        _, d = zeta(complex(0.5, g), True)
        zp.append(abs(d))
    print("  |zeta'(rho_1..5)| = " + ", ".join("%.5f" % v for v in zp[:5]))
    rows = [("zeta", i + 1, gz[i], zp[i]) for i in range(len(gz))]
    # --- Dirichlet L ---
    fam = []
    for q in (3, 5, 7, 11, 13):
        for k, ch in enumerate(chars_prime_mod(q)):
            if k == 0:
                continue          # 跳过主特征
            fam.append(("chi_%d_k%d" % (q, k), ch))
    fam.append(("chi_-4", make_character(4, {1: 1.0, 3: -1.0})))
    fam.append(("chi_8", make_character(8, {1: 1.0, 3: -1.0, 5: -1.0, 7: 1.0})))
    fam.append(("chi_-8", make_character(8, {1: 1.0, 3: 1.0, 5: -1.0, 7: -1.0})))
    for name, ch in fam:
        zs = find_zeros(ch, tmax)
        print("\n[%s] q=%d, a=%d, T<=%g: %d 个零点；前 5 个: %s"
              % (name, ch["q"], ch["a"], tmax, len(zs), ", ".join("%.5f" % g for g in zs[:5])))
        for i, g in enumerate(zs):
            rows.append((name, i + 1, g, float("nan")))
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("# name\tindex\tgamma\t|L'(rho)|\n")
        for r in rows:
            fh.write("%s\t%d\t%.12f\t%.12e\n" % r)
    print("\n缓存写入 %s（%d 行）" % (out_path, len(rows)))


if __name__ == "__main__":
    main()
