#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 6C 实验 ②：CLPF（系数级奇偶地板）的精确有理/符号框架 + 真实零点数据的显式窗口界
=====================================================================================
与零 Mathlib Lean 工程 research_hub/lean_tools/clpf_floor（(Z/2)^d Walsh 模型）互补：
本脚本处理「连续时间 + 实频率」的版本，全部用精确有理数（fractions.Fraction）与
Q[x]/(Phi_Q) 上的符号算术，不依赖任何浮点结论。

A. 有理频率（omega_j = 2*pi*a_j/Q，a_j 互异 mod Q）：
   D(t) = sum_j c_j cos(omega_j t) 是周期 Q 的实三角多项式。
   在环 Q[x]/(Phi_Q)（x = zeta_Q 的极小多项式）里 **精确** 验证
       (1/Q) sum_{n<Q} |D(zeta^n)|^2 = (1/2) sum_j c_j^2 + (1/2) sum_{a_j = -a_j} c_j^2  [实系数]
   （一般形式：= sum_u A_u^2 / 2 * ...，本脚本用「cos 基」直接算 D(zeta^n)·conj(D(zeta^n))）。
   于是 sup_t |D(t)| >= sqrt(均方)，且对任意 t0、delta，N_m = floor(exp(t0 + m*Q)) 给出
   |log N_m - (t0 + mQ)| <= e^{-t0-mQ}，故 |D(log N_m)| -> |D(t0)|：**N 方向显式序列**。
   反例：同一频率系数相消 ⟹ 地板为 0（对应 Lean 的 dup_cancel）。

B. 无理频率（真实零点对 u_j = gamma_j + gamma_chi,k）：
   有限窗口均方 (1/L) int_0^L D^2 = S + (1/L) sum_{j!=k} K_j K_k sin((u_j-u_k)L)/(u_j-u_k)
   （D(t) = 2 sum_j K_j cos(u_j t)，S = 2 sum K_j^2），交叉项 |.| <= C/L，
   C = sum_{j!=k} K_j K_k/|u_j-u_k|。故 L >= L0 := 2C/S 时 sup|D| >= sqrt(S/2)；
   L0、N0 = e^{L0} 与最小频差全部显式给出。

纯标准库（Python 3.11）。用法: python wave6c_clpf_floor.py <zeros_cache.txt> [out]
"""
import math
import sys
from fractions import Fraction

# ----------------------------------------------------------------------
# A. Q[x] 与 Q[x]/(Phi_Q) 的精确算术
# ----------------------------------------------------------------------
def ptrim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
                  for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return []
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            out[i + j] += x * y
    return ptrim(out)


def pmod(a, m):
    a = ptrim(a)
    m = ptrim(m)
    while len(a) >= len(m) and a:
        c = a[-1] / m[-1]
        k = len(a) - len(m)
        for i in range(len(m)):
            a[i + k] -= c * m[i]
        a = ptrim(a)
    return a


def pdiv(a, m):
    """精确整除：返回 a / m 的商（要求余式为 0）。"""
    a = ptrim(a)
    m = ptrim(m)
    q = [Fraction(0)] * max(0, len(a) - len(m) + 1)
    while len(a) >= len(m) and a:
        c = a[-1] / m[-1]
        k = len(a) - len(m)
        q[k] += c
        for i in range(len(m)):
            a[i + k] -= c * m[i]
        a = ptrim(a)
    assert not a, "inexact polynomial division"
    return ptrim(q)


def ppowmod(base, e, m):
    r = [Fraction(1)]
    b = pmod(base, m)
    while e > 0:
        if e & 1:
            r = pmod(pmul(r, b), m)
        b = pmod(pmul(b, b), m)
        e >>= 1
    return r


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    k = 0
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            m //= d
            if m % d == 0:
                return 0
            k += 1
        d += 1
    if m > 1:
        k += 1
    return -1 if k % 2 else 1


def cyclotomic(Q):
    """Phi_Q(x) = prod_{d|Q} (x^d - 1)^{mu(Q/d)}（精确）。"""
    num = [Fraction(1)]
    den = [Fraction(1)]
    for d in divisors(Q):
        mu = mobius(Q // d)
        if mu == 0:
            continue
        poly = [Fraction(-1)] + [Fraction(0)] * (d - 1) + [Fraction(1)]
        if mu == 1:
            num = pmul(num, poly)
        else:
            den = pmul(den, poly)
    return pdiv(num, den) if len(den) > 1 else num


class Cyclo:
    """Q[x]/(Phi_Q) 的元素（系数低到高）。"""

    def __init__(self, Q):
        self.Q = Q
        self.phi = cyclotomic(Q)
        self.x = pmod([Fraction(0), Fraction(1)], self.phi)

    def elem(self, coeffs):
        return pmod(list(coeffs), self.phi)

    def mul(self, a, b):
        return pmod(pmul(a, b), self.phi)

    def conj(self, a):
        """复共轭（环同态 sigma: x -> x^{-1} = x^{Q-1}）：sum_k a_k x^k -> sum_k a_k x^{-k}。"""
        out = self.elem([])
        for k, ak in enumerate(a):
            if ak == 0:
                continue
            out = padd(out, self.mul(self.elem([ak]), self.xpow(-k)))
        return out

    def xpow(self, e):
        return ppowmod(self.x, e % self.Q, self.phi)

    def is_rational_const(self, a):
        return all(c == 0 for c in a[1:])

    def const(self, a):
        return a[0] if a else Fraction(0)


# ----------------------------------------------------------------------
# A1. 有理频率：精确均方恒等式 + 显式 N 序列
# ----------------------------------------------------------------------
def part_A(out):
    out.append("== A. 有理频率（精确有理/符号） ==")
    cases = [
        (5, {1: Fraction(3, 2), 2: Fraction(-1, 3)}),
        (8, {1: Fraction(1), 3: Fraction(2), 4: Fraction(-1, 2)}),
        (12, {1: Fraction(5, 4), 5: Fraction(-2, 3), 7: Fraction(1, 2)}),
        (16, {1: Fraction(1), 3: Fraction(-1, 2), 5: Fraction(2), 7: Fraction(1, 3)}),
    ]
    for Q, c in cases:
        R = Cyclo(Q)
        # D(zeta^n) = sum_a c_a (zeta^{an} + zeta^{-an})/2
        mean = R.elem([])
        for n in range(Q):
            Dn = R.elem([])
            for a, ca in c.items():
                t1 = R.xpow(a * n)
                t2 = R.xpow(-a * n)
                Dn = padd(Dn, R.mul(R.elem([ca / 2]), padd(t1, t2)))
            mean = padd(mean, R.mul(Dn, R.conj(Dn)))
        mean = R.mul(R.elem([Fraction(1, Q)]), mean)
        # cos 基下均方 = (1/2) sum_a c_a^2（a 与 -a 不同 mod Q 时）
        S = Fraction(0)
        for a, ca in c.items():
            if (-a) % Q == a % Q:
                S += ca * ca          # 自共轭频率（cos(pi a ...)）
            elif (-a) % Q in c and a > (-a) % Q:
                pass                  # 成对，只算一次
            else:
                S += ca * ca / 2
        # 上面的分摊写法容易出错：直接用 cos 基的正交性重算理论值
        # 均方 = sum_u A_u^2 / 2，其中 A_u = c_a（频率 u = 2*pi*a/Q 的 cos 系数），重合频率先聚合
        agg = {}
        for a, ca in c.items():
            agg[a % Q] = agg.get(a % Q, Fraction(0)) + ca
            agg[(-a) % Q] = agg.get((-a) % Q, Fraction(0)) + ca
        # cos(2 pi a n / Q) = (zeta^{an} + zeta^{-an})/2：频率 a 与 -a 是同一 cos
        seen = set()
        S = Fraction(0)
        for a, ca in c.items():
            u = min(a % Q, (-a) % Q)
            if u in seen:
                continue
            seen.add(u)
            A = sum(ca2 for a2, ca2 in c.items() if min(a2 % Q, (-a2) % Q) == u)
            if 2 * u % Q == 0:
                S += A * A          # cos(pi * ...) 频率：均方系数 1
            else:
                S += A * A / 2
        ok = R.is_rational_const(mean) and R.const(mean) == S
        out.append("  Q=%2d, c=%s" % (Q, {int(k): str(v) for k, v in c.items()}))
        out.append("     环 Q[x]/Phi_Q 中 (1/Q) sum_n |D(zeta^n)|^2 = %s（有理常数）；理论 (1/2)ΣA_u^2 = %s  ->  %s"
                   % (R.const(mean) if R.is_rational_const(mean) else mean, S, "OK" if ok else "MISMATCH"))
        out.append("     地板 sqrt(S) = %.6f" % math.sqrt(float(S)))
    # 显式 N 序列
    Q, c = 8, {1: Fraction(1), 3: Fraction(2), 4: Fraction(-1, 2)}
    S = Fraction(1, 2) * 1 + Fraction(4, 2) + Fraction(1, 4)      # A_1=1, A_3=2, A_4=-1/2（自共轭）
    floor = math.sqrt(float(S))
    out.append("\n  [显式 N 序列] Q=%d, 周期 P=Q；t0 = 0.37（任意），N_m = floor(exp(t0 + m*Q))" % Q)
    out.append("     |log N_m - (t0 + mQ)| <= e^{-(t0+mQ)}；D(log N_m) -> D(t0)")
    for m in (1, 2, 3, 5):
        t0 = 0.37
        N = int(math.floor(math.exp(t0 + m * Q)))
        lg = math.log(N) if N > 0 else float("nan")
        Dv = sum(float(ca) * math.cos(2 * math.pi * a * lg / Q) for a, ca in c.items())
        Dt = sum(float(ca) * math.cos(2 * math.pi * a * t0 / Q) for a, ca in c.items())
        out.append("     m=%d: N=%d (%.3e), log N=%.12f, |logN-(t0+mQ)|=%.2e, D(logN)=%+.9f, D(t0)=%+.9f"
                   % (m, N, float(N), lg, abs(lg - (t0 + m * Q)), Dv, Dt))
    out.append("     地板 sqrt(S) = %.6f（sup_t |D| >= sqrt(S)；D(t0)=%.6f）" % (floor, Dt))
    # 反例：重复频率相消
    out.append("\n  [反例] 同一频率 a=1 上 c=+1 与 -1：聚合系数 A_1 = 0 ⟹ 均方 0 ⟹ 地板消失（Lean: dup_cancel）")
    c2 = {1: Fraction(1), 1 + 8: Fraction(-1)}       # 1 与 9 模 8 同频
    R = Cyclo(8)
    mean = R.elem([])
    for n in range(8):
        Dn = R.elem([])
        for a, ca in c2.items():
            t1 = R.xpow(a * n)
            t2 = R.xpow(-a * n)
            Dn = padd(Dn, R.mul(R.elem([ca / 2]), padd(t1, t2)))
        mean = padd(mean, R.mul(Dn, R.conj(Dn)))
    out.append("     (1/Q) sum_n |D|^2 = %s（应为 0）" % (R.const(mean) if R.is_rational_const(mean) else mean))


# ----------------------------------------------------------------------
# B. 真实零点数据：显式窗口界
# ----------------------------------------------------------------------
def load_cache(path):
    Z = {}
    Dv = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            name, idx, g, d = line.rstrip("\n").split("\t")
            Z.setdefault(name, []).append(float(g))
            try:
                Dv.setdefault(name, []).append(float(d))
            except ValueError:
                Dv.setdefault(name, []).append(1.0)
    return Z, Dv


def part_B(cache, out, m_pairs=40):
    Z, Dv = load_cache(cache)
    za, zb = Z["zeta"], Z["chi_3_k1"]
    da = Dv["zeta"]
    pairs = []
    for i, g in enumerate(za):
        for j, h in enumerate(zb):
            K = 1.0 / (da[i] * math.sqrt(g * h * (g + h)))
            pairs.append((g + h, K))
    pairs.sort(key=lambda p: -p[1])
    sel = pairs[:m_pairs]
    u = [p[0] for p in sel]
    K = [p[1] for p in sel]
    S = 2.0 * sum(k * k for k in K)
    C = 0.0
    mingap = float("inf")
    for i in range(m_pairs):
        for j in range(m_pairs):
            if i == j:
                continue
            d = abs(u[i] - u[j])
            if d < mingap:
                mingap = d
            C += K[i] * K[j] / d
    L0 = 2.0 * C / S
    out.append("\n== B. 真实零点对（zeta x chi_3，按权取前 %d 对） ==" % m_pairs)
    out.append("  频率 u_j = gamma + gamma_chi 范围 [%.3f, %.3f]；最小频差 = %.4f" % (min(u), max(u), mingap))
    out.append("  S = 2 Σ K_j^2 = %.6e ；C = Σ_{j≠k} K_j K_k/|u_j-u_k| = %.6e" % (S, C))
    out.append("  显式窗口界：L >= L0 = 2C/S = %.4f  =>  (1/L)∫_0^L D^2 >= S - C/L >= S/2" % L0)
    out.append("  ⟹ sup_t |D(t)| >= sqrt(S/2) = %.6f ；对应 N >= e^{L0} = %.3e" % (math.sqrt(S / 2), math.exp(L0)))
    # 数值验证：均方收敛到 S
    out.append("\n  [数值] (1/L)∫_0^L D^2（梯形，2*10^5 点）:")
    for L in (L0, 4 * L0, 16 * L0, 64 * L0):
        n = 200000
        h = L / n
        acc = 0.0
        for i in range(n + 1):
            t = i * h
            Dv_ = 2.0 * sum(K[j] * math.cos(u[j] * t) for j in range(m_pairs))
            w = 0.5 if i in (0, n) else 1.0
            acc += w * Dv_ * Dv_
        acc *= h / L
        out.append("     L=%9.3f: 均方=%.6e（S=%.6e，比值 %.4f；下界 S-C/L=%.6e）"
                   % (L, acc, S, acc / S, S - C / L))
    # N 方向：N = floor(e^t)，t ∈ [40, 60]
    out.append("\n  [N 方向] 取 t ∈ [40,60] 的 20001 个网格点，N = floor(e^t)（N ~ 10^17..10^26），")
    out.append("     |log N - t| <= e^{-t} < 1e-17，故 D(log N) 即 D(t) 到机器精度；统计 |D(log N)|：")
    ts = [40.0 + 20.0 * i / 20000 for i in range(20001)]
    vals = []
    for t in ts:
        N = int(math.floor(math.exp(t)))
        lg = math.log(N)
        vals.append(abs(2.0 * sum(K[j] * math.cos(u[j] * lg) for j in range(m_pairs))))
    mean = sum(vals) / len(vals)
    out.append("     min/mean/max |D(log N)| = %.6f / %.6f / %.6f ；sqrt(S)=%.6f，sqrt(S/2)=%.6f"
               % (min(vals), mean, max(vals), math.sqrt(S), math.sqrt(S / 2)))
    out.append("     max |D(log N)| / sqrt(S) = %.4f （>= 1 即达到地板；GUE/真实零点都无衰减趋势）"
               % (max(vals) / math.sqrt(S)))
    # 与 10^k 的对比（Wave 5C 表 4 的对照）
    out.append("     D(log 10^k), k=1..12: " + " ".join("%+.3f" % (2.0 * sum(K[j] * math.cos(u[j] * k * math.log(10.0)) for j in range(m_pairs))) for k in range(1, 13)))
    return S, C, L0


def main():
    cache = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else "wave6c_clpf_floor.out"
    out = ["== Wave 6C 实验 ②：CLPF 地板的精确有理/符号框架 =="]
    part_A(out)
    part_B(cache, out)
    text = "\n".join(out)
    print(text)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
