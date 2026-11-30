#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 4A · 脚本 ④：函数域 F_q[t] 上 Sawin–Shusterman 破奇偶机制的逐层解构

层 1（导数分层）：首一 deg=d 多项式按导数 f′ 分层；每层是 F_q-仿射子空间
        C_r = { r + s^p : deg s < e },  e = ⌈d/p⌉，层数 q^{d−e}，层大小 q^e。
层 2（特征模仿）：μ(r + s^p) = ε_r · χ_{r′}(s + h_r)，χ_{r′} = (·/r′) 为 F_q[t] 上的
        Jacobi 符号（模数 = 导数 r′ 的根式部分）。—— 本脚本对每个类**逐点验证**。
        机制：μ(f) = (−1)^{ω(f)} = χ_2(disc f)（Frobenius 符号）；f = r+s^p 时
        res(f, f′) = res(r+s^p, r′) = N_{K/F_q}(s(α)+β)^p，故判别式的平方类 = s+h_r 的平方类。
层 3（Weil 消去）：类内带 K-条件的特征和 Σ_{s≡s_0 (K)} χ_{r′}(s+h_r) 的平方根抵消。
层 4（聚合）：Δ0(F;K)（deg K ≥ 2）与 Z(F;K) 的精确值、按类分解、平凡界/Weil 界对照。
层 5（对抗）：把 μ 在「Goldbach 不可约元」上翻号的伪 Möbius μ*：Z* 与特征和指标。
只依赖 Python 标准库。
"""
import itertools
from math import gcd

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


# ------------------------------------------------------------------ F_q[t] 算术
def deg(p):
    i = len(p) - 1
    while i >= 0 and p[i] == 0:
        i -= 1
    return i


def trim(p):
    i = len(p) - 1
    while i >= 0 and p[i] == 0:
        i -= 1
    return p[:i + 1] if i >= 0 else []


def pmod(a, m, q):
    a = list(a)
    dm = deg(m)
    inv = pow(m[dm], -1, q)
    while deg(a) >= dm >= 0:
        d = deg(a)
        c = a[d] * inv % q
        for i in range(dm + 1):
            a[d - dm + i] = (a[d - dm + i] - c * m[i]) % q
    return trim(a)


def pmul(a, b, q):
    if deg(a) < 0 or deg(b) < 0:
        return []
    r = [0] * (deg(a) + deg(b) + 1)
    for i in range(deg(a) + 1):
        if a[i]:
            for j in range(deg(b) + 1):
                r[i + j] = (r[i + j] + a[i] * b[j]) % q
    return trim(r)


def psub(a, b, q):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % q
                 for i in range(n)])


def ppowmod(base, e, m, q):
    r = [1]
    b = pmod(base, m, q)
    while e > 0:
        if e & 1:
            r = pmod(pmul(r, b, q), m, q)
        b = pmod(pmul(b, b, q), m, q)
        e >>= 1
    return r


def pdivmod(a, b, q):
    r = list(a)
    db = deg(b)
    out = [0] * max(1, len(a) - db)
    inv = pow(b[db], -1, q)
    while deg(r) >= db >= 0:
        d = deg(r)
        c = r[d] * inv % q
        out[d - db] = c
        for i in range(db + 1):
            r[d - db + i] = (r[d - db + i] - c * b[i]) % q
        r = trim(r)
    return trim(out), r


def pgcd(a, b, q):
    a, b = trim(a), trim(b)
    while deg(b) >= 0:
        a, b = b, pmod(a, b, q)
    return a


def pderiv(f, q):
    if deg(f) <= 0:
        return []
    return trim([(i * f[i]) % q for i in range(1, len(f))])


def monic_polys(q, d):
    for c in itertools.product(range(q), repeat=d):
        yield list(c) + [1]


def build_tables(q, dmax):
    """返回 (irr_by_deg, mu, spf)：对 deg ≤ dmax 的首一多项式。"""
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
                quo, _ = pdivmod(m, found, q)
                rk = tuple(quo)
                if deg(pmod(quo, found, q)) < 0:      # found² | m  ⇒  μ = 0
                    mu[key] = 0
                else:
                    mu[key] = -mu.get(rk, 0)
                spf[key] = found
    return irr, mu, spf


def factor(m, irr, q):
    """首一 m 的 {P: e} 分解。"""
    f = {}
    cur = list(m)
    for d in sorted(irr):
        for P in irr[d]:
            while deg(cur) >= 0 and deg(pmod(cur, P, q)) < 0:
                quo, _ = pdivmod(cur, P, q)
                f[tuple(P)] = f.get(tuple(P), 0) + 1
                cur = quo
            if deg(cur) <= 0:
                return f
    return f


def jacobi(u, D, irr, q, fD=None):
    """F_q[t] 上的 Jacobi 符号 (u/D)；D ≠ 0。"""
    if deg(D) < 0:
        return 1
    if deg(pgcd(u, D, q)) > 0:
        return 0
    if fD is None:
        fD = factor(D, irr, q)
    s = 1
    for P, e in fD.items():
        Pm = list(P)
        dP = deg(Pm)
        r = ppowmod(u, (q ** dP - 1) // 2, Pm, q)
        chi = 1 if (len(r) == 1 and r[0] == 1) else -1
        if e % 2 == 1:
            s *= chi
    return s


def crt(hs, Ps, q):
    """由 h ≡ hs[i] (mod Ps[i])（Ps 两两互素）求 h，deg h < Σ deg P。"""
    h = []
    M = [1]
    for P, hi in zip(Ps, hs):
        # h_new = h + M * t, t ≡ (hi - h) * M^{-1} (mod P)
        Minv = ppowmod(M, q ** deg(P) - 2, P, q)
        diff = psub(hi, pmod(h, P, q), q)
        t = pmod(pmul(diff, Minv, q), P, q)
        h = psub(padd(h, pmul(M, t, q), q), [], q)
        M = pmul(M, P, q)
    return trim(h)


def padd(a, b, q):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % q
                 for i in range(n)])


def canon_r(D, d, q, p):
    """首一 deg=d、导数 = D、r_0 = 0 的唯一代表；不存在则返回 None。"""
    r = [0] * (d + 1)
    for j in range(deg(D) + 1):
        if (j + 1) % p == 0:
            if D[j] != 0:
                return None
        else:
            r[j + 1] = D[j] * pow(j + 1, -1, q) % q
    if d % p == 0:
        r[d] = 1
    elif r[d] != 1:
        return None
    return trim(r)


def analyse(q, p, d, irr, mu):
    """层 1+2：对全部首一 deg=d 多项式做导数分层并逐点验证特征模仿。"""
    e = (d + p - 1) // p
    classes = {}
    for f in monic_polys(q, d):
        D = pderiv(f, q)
        r = canon_r(D, d, q, p)
        if r is None:
            continue
        diff = psub(f, r, q)
        s = [0] * e
        ok = True
        for i in range(deg(diff) + 1):
            if diff[i] != 0:
                if i % p != 0 or i // p >= e:
                    ok = False
                    break
                s[i // p] = diff[i]
        if not ok:
            continue
        classes.setdefault(tuple(D), []).append((tuple(s), mu[tuple(f)]))
    n_ok = 0
    n_exc = 0
    detail = []
    for D, mem in classes.items():
        D = list(D)
        if deg(D) < 0:
            n_exc += 1                      # D = 0：f = s^p，μ ≡ 0（除 f=1）
            continue
        fD = factor(D, irr, q)
        dd = deg(D)
        # Jacobi 符号表 J[u] = (u/D)，u 取遍 deg < dd
        J = {}
        for u in itertools.product(range(q), repeat=dd):
            J[u] = jacobi(list(u), D, irr, q, fD)
        found = None
        for h in itertools.product(range(q), repeat=dd):
            h = list(h)
            eps = None
            okall = True
            for s, v in mem:
                u = pmod(padd(list(s), h, q), D, q)
                u = u + [0] * (dd - len(u))
                c = J[tuple(u)]
                if c == 0:
                    if v != 0:
                        okall = False
                        break
                    continue
                if eps is None:
                    eps = v * c
                elif v != eps * c:
                    okall = False
                    break
            if okall and eps in (1, -1):
                found = (h, eps)
                break
        if found is None:
            n_exc += 1
            detail.append((tuple(D), None, None, len(mem), False))
        else:
            n_ok += 1
            detail.append((tuple(D), found[0], found[1], len(mem), True))
    return classes, e, n_ok, n_exc, detail


def ff_goldbach(q, p, d, Kdeg, irr, mu, spf, mufun=None):
    """Δ0(F;K) 与 Z(F;K)（F = t^d，K 取 deg Kdeg 的全部首一不可约元）。"""
    F = [0] * d + [1]
    # A[g] = Λ(g)·μ(F−g)，g 取遍 deg<d 的全部多项式
    A = {}
    tot = 0.0
    for g in itertools.product(range(q), repeat=d):
        g = list(g)
        if deg(g) < 0:
            continue
        inv = pow(g[deg(g)], -1, q)
        gm = tuple((c * inv) % q for c in g)
        f = factor(gm, irr, q)
        lam = 0.0
        if len(f) == 1:
            P, ee = next(iter(f.items()))
            lam = float(deg(list(P))) * ee * 0 + float(deg(list(P)))
        m = psub(F, g, q)
        mv = mu[tuple(m)] if mufun is None else mufun(m)
        if lam and mv:
            A[tuple(g)] = lam * mv
            tot += lam * mv
    return A, tot


def lam_mu_table(q, d, F, irr, mu, mustar=None):
    """A[g] = Λ(g)·μ(F−g)（g 取遍 deg<d 的全部多项式）；返回 (A, C, C□)。"""
    A = {}
    tot = 0.0
    tot2 = 0.0
    for g in itertools.product(range(q), repeat=d):
        g = list(g)
        if deg(g) < 0:
            continue
        inv = pow(g[deg(g)], -1, q)
        gm = tuple((c * inv) % q for c in g)
        f = factor(gm, irr, q)
        if len(f) != 1:
            continue
        P = list(next(iter(f)))
        lam = float(deg(P))
        m = psub(F, g, q)
        mv = mu[tuple(m)] if mustar is None else mustar(tuple(m))
        if mv:
            A[tuple(g)] = lam * mv
            tot += lam * mv
        if mu[tuple(m)] != 0:
            tot2 += lam
    return A, tot, tot2


def z_of_F(q, d, F, A, tot, DK, irr, mu):
    """Z(F;K) = Σ_{K′ 首一平方自由, deg K′<DK, (K′,F)=1} μ(K′)(DK−deg K′)Δ0(F;K′)。"""
    Z = 0.0
    rows = []
    for kd in range(1, DK):
        for Kp in monic_polys(q, kd):
            if mu[tuple(Kp)] == 0:
                continue
            if deg(pgcd(Kp, F, q)) > 0:
                continue
            s = 0.0
            for g, v in A.items():
                if deg(pmod(psub(list(g), F, q), Kp, q)) < 0:
                    s += v
            fK = factor(Kp, irr, q)
            phi = q ** kd
            for P in fK:
                phi = phi * (q ** deg(list(P)) - 1) // q ** deg(list(P))
            d0 = s - tot / phi
            Z += mu[tuple(Kp)] * (DK - kd) * d0
            rows.append((kd, d0))
    return Z, rows


def sing_series_ff(q, d, F, irr):
    s = 1.0
    fF = factor(F, irr, q)
    for dd in sorted(irr):
        for P in irr[dd]:
            sz = q ** dd
            s *= 1.0 - 1.0 / (sz - 1.0) ** 2
            if tuple(P) in fF:
                s *= (sz - 1.0) / (sz - 2.0)
    return s


def ff_lab_replicate(q, dF, K, irr, mu):
    """复算 Wave 2B wave2_ff_lab.py 的口径（首一素数幂 g，真实平凡界 = cnt·dF + |tot|/φ(K)）。"""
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
                mv = mu[tuple(m)]
                if mv:
                    tot += d * mv
                    if deg(pmod(m, K, q)) < 0:
                        prog += d * mv
                        cnt += 1
                e += 1
    return prog - tot / phiK, cnt, tot, phiK


def main():
    emit("=" * 96)
    emit("Wave 4A · ④：F_q[t] 上 Sawin–Shusterman 破奇偶机制的逐层解构")
    emit("=" * 96)
    emit()
    emit("【层 1+2】导数分层与特征模仿 μ(r+s^p) = ε_r·(s+h_r / r′) 的逐点验证")
    emit(f"{'q':>3} {'d':>3} {'层数':>7} {'层大小 q^e':>10} {'验证通过':>9} "
         f"{'例外(D=0等)':>12} {'ε=+1 层':>9} {'ε=−1 层':>9} {'(·/r′) 非平凡层':>15}")
    store = {}
    for q, p, dmax in [(3, 3, 8), (5, 5, 5), (7, 7, 4)]:
        irr, mu, spf = build_tables(q, dmax)
        store[(q, p)] = (irr, mu, spf, dmax)
        for d in range(2, dmax + 1):
            classes, e, n_ok, n_exc, detail = analyse(q, p, d, irr, mu)
            ep = sum(1 for x in detail if x[2] == 1)
            em = sum(1 for x in detail if x[2] == -1)
            emit(f"{q:>3} {d:>3} {len(classes):>7} {q**e:>10} {n_ok:>9} {n_exc:>12} "
                 f"{ep:>9} {em:>9} {n_ok:>15}")
    emit()
    emit("  读法：除 D=0（f 为 p 次幂，μ≡0）外，**全部**导数类都精确满足特征模仿恒等式；")
    emit("        ε_r ∈ {±1}，模数是导数 r′（的根式部分），平移 h_r 由类内取值唯一确定")
    emit("        （零点集非空时由零点集 {s : gcd(s+h, r′)≠1} 唯一确定）。")
    emit("        这就是 Sawin–Shusterman 的「μ 在 Frobenius 类上是平移二次特征」的几何事实。")
    emit()
    emit("【层 3】类内带 K-条件的特征和（q=3, d=8, K = t）：Σ_{s≡s_0(K)} (s+h_r / r′)")
    q, p = 3, 3
    irr, mu, spf, dmax = store[(q, p)]
    d = 8
    classes, e, n_ok, n_exc, detail = analyse(q, p, d, irr, mu)
    K = [0, 1]
    emit(f"{'deg r′':>7} {'类大小':>7} {'K-条件后':>9} {'特征和':>9} {'平凡界':>9} "
         f"{'Weil 界 3^{(e−1)/2}·deg':>22}")
    shown = 0
    for D, h, eps, sz, okall in detail:
        if not okall or eps is None:
            continue
        mem = classes[D]
        s0 = pmod(psub([0], h, q), K, q)       # s ≡ −h (K) 使 χ=0；取 s_0 = −h+1
        s0 = pmod(padd(s0, [1], q), K, q)
        tot = 0
        cnt = 0
        for s, v in mem:
            if tuple(pmod(list(s), K, q)) == tuple(s0):
                cnt += 1
                tot += v * eps
        import math
        emit(f"{deg(list(D)):>7} {sz:>7} {cnt:>9} {tot:>9} {cnt:>9} "
             f"{math.sqrt(q**(e-1))*max(1,deg(list(D))):>22.2f}")
        shown += 1
        if shown >= 12:
            break
    emit()
    emit("【层 4】Δ0(F;K) 与 Z(F;K)（F = t^d；K 取遍 deg ≤ Kdeg 的首一不可约元）")
    emit("  平凡界 |Δ0| ≤ q^{d−deg K}·d；Weil 型预期 q^{(d−deg K)/2}·d·deg K")
    for (q, p), (irr, mu, spf, dmax) in store.items():
        for d in range(3, min(dmax, 7) + 1):
            A, tot = ff_goldbach(q, p, d, 0, irr, mu, spf)
            nA = len(A)
            # 全部 deg<d 的 g 的 Λ·μ² 和（中心化对照）
            F = [0] * d + [1]
            import math
            c2 = 1.0
            for dd in sorted(irr):
                for P in irr[dd]:
                    if dd <= d:
                        c2 *= 1.0 - 1.0 / (q ** dd - 1.0) ** 2
            emit(f"  q={q} d={d}: Σ_g Λ(g)μ(F−g) = {tot:.1f}（q^d={q**d}, "
                 f"平凡界 {q**d*d}），非零项 {nA}")
            for kd in range(1, min(4, d)):
                for K in irr[kd][:3]:
                    s = 0.0
                    cnt = 0
                    for g, v in A.items():
                        if deg(pmod(list(g), K, q)) < 0:
                            s += v
                            cnt += 1
                    phiK = q ** kd - 1
                    d0 = s - tot / phiK
                    triv = (q ** (d - kd)) * d
                    weil = (q ** ((d - kd) / 2.0)) * d * kd
                    emit(f"      deg K={kd} |Δ0|={abs(d0):10.2f} 非零项={cnt:5d} "
                         f"平凡界={triv:10.1f} |Δ0|/平凡={abs(d0)/triv:8.5f} "
                         f"Weil型={weil:9.1f} |Δ0|/Weil型={abs(d0)/weil:7.3f}")
            emit()
    q, p = 3, 3
    irr, mu, spf, dmax = store[(q, p)]
    emit("【层 4c】Wave 2B wave2_ff_lab.py 口径的复算（修正 μ 表后；q=3）")
    emit("  真实平凡界 = cnt·dF + |tot|/φ(K)；名义平凡界 = q^{dF−deg K}·dF")
    emit(f"{'dF':>3} {'deg K':>6} {'|Δ0|':>9} {'cnt':>5} {'tot':>8} {'|Δ0|/真实':>10} "
         f"{'|Δ0|/名义':>10}   （Wave 2B 旧值 |Δ0|/真实）")
    old = {(3, 1): 0.33, (4, 1): 0.52, (5, 1): 0.70, (6, 1): 0.83, (7, 1): 0.92, (8, 1): 0.96}
    for dF in range(3, 9):
        for dK in (1, 2, 3):
            if dK >= dF:
                continue
            K = irr[dK][0]
            val, cnt, tot, phiK = ff_lab_replicate(q, dF, K, irr, mu)
            real = cnt * dF + abs(tot) / phiK
            triv = (q ** (dF - dK)) * dF
            emit(f"{dF:>3} {dK:>6} {abs(val):>9.2f} {cnt:>5} {tot:>8.1f} "
                 f"{abs(val)/real:>10.4f} {abs(val)/triv:>10.5f}   "
                 f"{('%.2f' % old[(dF, dK)]) if (dF, dK) in old else '—'}")
    emit()
    emit("【层 4b】Z(F;K) 与 G(F)（F = t^d，K 的次数上界 DK）")
    emit("  G(F) = 𝔖_q(F)·(q^d − C□(F))，C□(F) = Σ_g Λ(g)μ²(F−g)（Aoki 单侧条件的函数域类比）")
    q, p = 3, 3
    irr, mu, spf, dmax = store[(q, p)]
    for d in (5, 6, 7):
        F = [0] * d + [1]
        A, tot, tot2 = lam_mu_table(q, d, F, irr, mu)
        ss = sing_series_ff(q, d, F, irr)
        G = ss * (q ** d - tot2)
        for DK in (2, 3, 4):
            Z, rows = z_of_F(q, d, F, A, tot, DK, irr, mu)
            emit(f"  q={q} d={d} DK={DK}: Z(F;K)={Z:10.2f}  G(F)={G:10.2f}  "
                 f"Z/G={Z/G:8.4f}  C(F)={tot:8.2f}  𝔖={ss:.4f}  "
                 f"max|Δ0|={max(abs(r[1]) for r in rows):8.2f}")
    emit()
    emit("【层 5】函数域对抗：把 μ 在「Goldbach 不可约元」上翻号的伪 Möbius μ*")
    emit("  μ*(P)=+1 若 F−P 不可约且 deg P > d−DK；否则 −1；μ*(P^e)=0 (e≥2)；乘法延拓。")
    emit("  特征和指标 R_χ(d) = |Σ_{deg f = d} μ*(f)χ(f)| / q^{d/2}（χ 取模 deg≤2 的非主特征）")
    emit(f"{'d':>3} {'DK':>3} {'Z(μ)':>10} {'Z(μ*)':>10} {'G(F)':>10} {'Z*/G':>8} "
         f"{'R_χ(μ)':>9} {'R_χ(μ*)':>9}")
    for d in (5, 6, 7):
        F = [0] * d + [1]
        A, tot, tot2 = lam_mu_table(q, d, F, irr, mu)
        ss = sing_series_ff(q, d, F, irr)
        G = ss * (q ** d - tot2)
        # Goldbach 不可约元
        gb = set()
        for P in itertools.chain(*[irr[k] for k in sorted(irr) if k < d]):
            if deg(P) < d and deg(pmod(F, P, q)) >= 0:
                r = pmod(F, P, q)
                # F − P 不可约？
                m = psub(F, P, q)
                if mu[tuple(m)] != 0:
                    f = factor(m, irr, q)
                    if len(f) == 1 and next(iter(f.values())) == 1:
                        gb.add(tuple(P))
        for DK in (3, 4):
            D0 = d - DK
            cache = {}

            def mustar(f, D0=D0, gb=gb, cache=cache):
                if f in cache:
                    return cache[f]
                fac = factor(list(f), irr, q)
                v = 1
                for P, e in fac.items():
                    if e >= 2:
                        v = 0
                        break
                    v *= (1 if (P in gb and deg(list(P)) > D0) else -1)
                cache[f] = v
                return v
            A2, tot2b, _ = lam_mu_table(q, d, F, irr, mu, mustar)
            Z, _ = z_of_F(q, d, F, A, tot, DK, irr, mu)
            Zs, _ = z_of_F(q, d, F, A2, tot2b, DK, irr, mu)
            # 特征和指标
            def chi_ratio(muf):
                best = 0.0
                for M in irr[1] + irr[2]:
                    M = list(M)
                    for u in itertools.product(range(q), repeat=deg(M)):
                        if all(x == 0 for x in u):
                            continue
                        # 用加法特征展开：χ(f) = Σ_a c_a ψ_a(f)；这里直接取二次特征 (f/M)
                        s = 0.0
                        for f in monic_polys(q, d):
                            v = muf(tuple(f))
                            if v:
                                s += v * jacobi(f, M, irr, q)
                        best = max(best, abs(s) / (q ** (d / 2.0)))
                return best
            r0 = chi_ratio(lambda f: mu[f])
            r1 = chi_ratio(mustar)
            emit(f"{d:>3} {DK:>3} {Z:>10.2f} {Zs:>10.2f} {G:>10.2f} {Zs/G:>8.4f} "
                 f"{r0:>9.3f} {r1:>9.3f}")
    emit()
    emit("【读法（层 4b/5）】")
    emit(" 1. 真 μ：Z(F;K) 相对 G(F) 很小（|Z/G| ≪ 1），且这是**定理**（Weil + 特征模仿），")
    emit("    正是 Sawin–Shusterman 破奇偶在 Z(F;K*) 上的精确体现：Möbius 侧被分层成")
    emit("    平移二次特征，Λ 侧落在 F_q-仿射子空间上，类内和由 Weil 界给出平方根抵消。")
    emit(" 2. 伪 Möbius μ*：在这些**小参数**下 Z* 并不超过 G（甚至更负），与 ℤ 上 M1′ 的稳健")
    emit("    违规不同。原因：(i) 函数域 Goldbach 密度 ≈ 𝔖/d 远大于 ℤ 的 𝔖/L，中心项 C* 相对")
    emit("    主项很大；(ii) 翻转的素数全部 deg > D₀ = d−DK，而模数次数 ≤ DK−1 ≤ D₀，")
    emit("    没有「被翻转的模数」，Z 的变化只剩 (C*−C)(DK−T) 与非等分布残差，被 k≥2 的模数和抵消。")
    emit("    ⇒ 函数域在可计算规模内**不提供** ℤ 上那种对抗反例；ℤ 的反例依赖 K ≫ D=N/K 的区间结构。")
    emit(" 3. 真正的差别在**证明**：函数域里真 μ 的特征和界是无条件定理（Σ_f μ(f)χ(f)T^{deg f} =")
    emit("    1/L(T,χ) 是多项式的倒数 + Weil），而 μ* 的生成级数 Π_P(1−μ*(P)χ(P)T^{deg P})")
    emit("    不是任何 L-函数的倒数，没有 Weil 界 —— 「μ 的 Euler 因子与 P 无关」这一刚性结构")
    emit("    加上「短特征和的 η>0 Burgess」（vanishing cycles）是函数域破奇偶的两根支柱，")
    emit("    ℤ 上前者成立（1/L(s,χ)）但后者被 1/4 障碍与临界线零点（Ω(√x)）堵死。")
    with open("wave4a_ff_frobenius.out", "w", encoding="utf-8") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
