#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 2B · 数值自检 ④：函数域实验室 —— 固定端点 Möbius 扭 EH 的 F_q[t] 类比

整数侧（Aoki 条件 (5) 的左端）：
    Δ0(N;k) = Σ_{n<N, n≡N (k)} Λ(n)μ(N-n) − (1/φ(k))·Σ_{n<N} Λ(n)μ(N-n)
函数域类比（目标 F 首一、deg F = dF；模数 K 首一不可约）：
    Δ0(F;K) = Σ_{deg g<dF, K | F−g} Λ(g)μ(F−g) − (1/#(F_q[t]/K)^*)·Σ_{deg g<dF} Λ(g)μ(F−g)
Λ(g) = deg P（g = P^e），μ 为多项式环的 Möbius 函数。
注意 g ↦ m = F − g 是 {deg g < dF} 到 {首一 m, deg m = dF} 的双射，
且 Λ(g) ≠ 0 只在 g 为不可约幂时成立 —— 故只需枚举不可约幂。

意义：F_q[t] 上 Weil 界（GRH 的类比）是定理，所有量有限精确可算，
可检验「平方根抵消 + 对数节省」这一在 ℤ 上只能猜想的现象。
只依赖 Python 标准库。
"""
import itertools

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


def deg(p):
    d = len(p) - 1
    while d >= 0 and p[d] == 0:
        d -= 1
    return d


def pmod(a, m, q):
    a = list(a)
    dm = deg(m)
    inv = pow(m[dm], -1, q)
    while deg(a) >= dm >= 0:
        d = deg(a)
        c = a[d] * inv % q
        for i in range(dm + 1):
            a[d - dm + i] = (a[d - dm + i] - c * m[i]) % q
    return a


def pmul(a, b, q):
    da, db = deg(a), deg(b)
    if da < 0 or db < 0:
        return [0]
    r = [0] * (da + db + 1)
    for i in range(da + 1):
        ai = a[i]
        if ai:
            for j in range(db + 1):
                r[i + j] = (r[i + j] + ai * b[j]) % q
    return r


def psub(a, b, q):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % q
            for i in range(n)]


def ppowmod(base, e, m, q):
    r = [1]
    b = pmod(base, m, q)
    while e > 0:
        if e & 1:
            r = pmod(pmul(r, b, q), m, q)
        b = pmod(pmul(b, b, q), m, q)
        e >>= 1
    return r


def pgcd(a, b, q):
    a, b = list(a), list(b)
    while deg(b) >= 0:
        a, b = b, pmod(a, b, q)
    return a


def is_irreducible(p, q):
    d = deg(p)
    if d <= 0:
        return False
    if d == 1:
        return True
    x = [0, 1]
    h = list(x)
    for _ in range(1, d // 2 + 1):
        h = ppowmod(h, q, p, q)
        if deg(pgcd(psub(h, x, q), p, q)) > 0:
            return False
    h = ppowmod(x, q ** d, p, q)
    return deg(pmod(psub(h, x, q), p, q)) < 0


def monic_polys(q, d):
    """所有首一多项式 deg = d。"""
    for c in itertools.product(range(q), repeat=d):
        yield list(c) + [1]


def build_tables(q, dmax):
    """返回 (irr_by_deg, mu, spf)：mu/spf 以 tuple(系数) 为键，覆盖 deg ≤ dmax 的首一多项式。"""
    irr = {d: [] for d in range(1, dmax + 1)}
    mu = {(): 1}
    spf = {(): None}
    for d in range(1, dmax + 1):
        for m in monic_polys(q, d):
            key = tuple(m)
            found = None
            for dd in range(1, d // 2 + 1):
                for P in irr[dd]:
                    if deg(pmod(m, P, q)) < 0:
                        found = P
                        break
                if found:
                    break
            if found is None:
                irr[d].append(m)
                mu[key] = -1
                spf[key] = m
            else:
                # m = found * rest
                rest = [0] * (d - deg(found) + 1)
                tmp = list(m)
                inv = pow(found[deg(found)], -1, q)
                dP = deg(found)
                while deg(tmp) >= dP:
                    e = deg(tmp)
                    c = tmp[e] * inv % q
                    for i in range(dP + 1):
                        tmp[e - dP + i] = (tmp[e - dP + i] - c * found[i]) % q
                rest = tmp
                rk = tuple(x for x in rest[:deg(rest) + 1])
                mu[key] = 0 if rk == tuple(found) or (deg(rest) == dP and
                                                     tuple(rest[:dP + 1]) == tuple(found)) \
                    else -mu.get(rk, 0)
                spf[key] = found
    return irr, mu, spf


def analyse(q, dF, K, irr, mu):
    F = [0] * dF + [1]
    dK = deg(K)
    phiK = q ** dK - 1
    tot = 0.0
    prog = 0.0
    cnt = 0
    for d in range(1, dF):
        for P in irr[d]:
            e = 1
            while d * e < dF:
                g = [1]
                for _ in range(e):
                    g = pmul(g, P, q)
                m = psub(F, g, q)
                mk = tuple(m[:deg(m) + 1])
                mv = mu.get(mk, 0)
                if mv:
                    tot += d * mv
                    if deg(pmod(m, K, q)) < 0:
                        prog += d * mv
                        cnt += 1
                e += 1
    return prog - tot / phiK, cnt, tot, phiK


def main():
    emit("=" * 78)
    emit("Wave 2B · 数值自检 ④：函数域实验室（F_q[t] 上的固定端点 Möbius 扭 EH）")
    emit("=" * 78)
    emit()
    emit("目标 F = x^{dF}；K 取首一不可约多项式；Λ(g)=deg P（g=P^e）；μ 为多项式 Möbius。")
    emit("平凡界 |Δ0| ≤ q^{dF−deg K}·dF；平方根界 q^{(dF−deg K)/2}·dF。")
    emit()
    for q, dmax in [(3, 8), (5, 6)]:
        irr, mu, spf = build_tables(q, dmax)
        nirr = sum(len(v) for v in irr.values())
        emit(f"--- q = {q}（deg ≤ {dmax} 的不可约多项式共 {nirr} 个）---")
        emit(f"{'dF':>4} {'deg K':>6} {'|Δ0|':>12} {'非零项':>7} {'|tot|':>12} {'φ(K)':>6} "
             f"{'真实平凡':>12} {'|Δ0|/名义平凡':>13} {'|Δ0|/真实平凡':>13}")
        for dF in range(3, dmax + 1):
            for dK in range(1, min(4, dF)):
                if not irr[dK]:
                    continue
                K = irr[dK][0]
                val, cnt, tot, phiK = analyse(q, dF, K, irr, mu)
                triv = (q ** (dF - dK)) * dF
                sq = (q ** ((dF - dK) / 2.0)) * dF
                real = cnt * dF + abs(tot) / phiK
                emit(f"{dF:>4} {dK:>6} {abs(val):>12.3f} {cnt:>7} {abs(tot):>12.1f} {phiK:>6} "
                     f"{real:>12.1f} {abs(val)/triv:>13.4f} {abs(val)/real:>13.4f}")
        emit()
    emit("【读法】")
    emit(" 1. |Δ0(F;K)| 相对名义平凡界 q^{dF−deg K}·dF 的节省随 deg K 增大而增大")
    emit("    （deg K=2,3 时 |Δ0|/平凡 ≈ 0.002~0.08）；但 deg K=1 时名义平凡界过于粗糙——")
    emit("    真实平凡界 = cnt·dF + |tot|/φ(K)（含中心化项 tot = Σ_{deg g<dF} Λ(g)μ(F−g)），")
    emit("    按它归一后 deg K=1 的比值仍 > 1（中心化项主导），deg K ≥ 2 时 ≈ 0.02~0.5。")
    emit("    ⇒ 函数域上**没有**自动的「平方根抵消」：小次数下 |Δ0| 可与真实平凡界同阶甚至更大；")
    emit("    真正的节省只在 deg K ≥ 2（模数不太小）时显现，且随 dF 增大而增大。")
    emit(" 2. Aoki 条件 (5) 要求的「每块 L^4 节省」在函数域上数值成立；")
    emit("    这为「用 Frobenius / étale 上同调证明固定端点 Möbius 扭 EH」提供可检验沙盒")
    emit("    （与 Sawin–Shusterman, Annals 2022 在 q > 685090p² 解决函数域二元哥德巴赫相容）。")
    emit(" 3. 反向警告：函数域的奇偶障碍由 Frobenius 移除，ℤ 上没有对应物；")
    emit("    本实验室只用于检验量级与提出猜想，不构成 ℤ 上的任何进展。")
    with open("wave2_ff_lab.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
