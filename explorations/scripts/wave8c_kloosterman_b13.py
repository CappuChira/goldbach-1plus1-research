#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wave8c_kloosterman_b13.py -- Wave 8C / experiment B.

Can either of the two escape routes from the Wave 7A "index saturation" |vartheta| A ~ M N of the
B13 far-product hard core open any of its 3,066 cells, or lower the unconditional exceptional-set
exponent?

  route A  average over the Goldbach shift n  (large sieve in n: rigorous for |coeff|)
  route B  Type-I^2 large sieve decoupling the modulus h = b q (q <= n^{1/16})
           -- B (hypothetical Kloosterman-fraction large sieve over the modulus),
              C (q-peel with Cauchy-Schwarz over q), E (completion mod h + Weil; needs a Type-I level)

All bounds are evaluated as exact rational exponents by research_hub/tools/kloosterman_fraction_budget.py
(Wave 8C extension).  Pure standard library.

  python -I wave8c_kloosterman_b13.py [--svg out.svg] > wave8c_kloosterman_b13.out
"""
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
for cand in (os.path.join(HERE, "..", "..", "tools"), os.path.join(HERE, "..", "..", "..", "tools")):
    if os.path.isdir(cand):
        sys.path.insert(0, os.path.abspath(cand))
        break
import kloosterman_fraction_budget as K  # noqa: E402

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


def fl(x, p=4, w=0):
    return f"{'-':>{w}s}" if x is None else f"{float(x):{w}.{p}f}"


def save_cache(path, far, hc, cnt, hcw):
    import json
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"far": far, "hc": hc,
                   "cnt": {s: [c[0], c[1], c[2], c[3], None if c[4] is None else str(c[4])]
                           for s, c in cnt.items()},
                   "hcw": {s: [str(x) for x in v] for s, v in hcw.items()}}, fh)


def load_cache(path):
    import json
    with open(path, encoding="utf-8") as fh:
        d = json.load(fh)
    cnt = {s: [c[0], c[1], c[2], c[3], None if c[4] is None else Fr(c[4])] for s, c in d["cnt"].items()}
    hcw = {s: [Fr(x) for x in v] for s, v in d["hcw"].items()}
    return d["far"], d["hc"], cnt, hcw


def main():
    emit("=" * 112)
    emit("Wave 8C / B : shift-average and Type-I^2 modulus decoupling vs the B13 far-product hard core")
    emit("=" * 112)
    emit()
    emit("[0] regression against Wave 7A (96 x 64 grid, kappa grid + the crossover kappa_0)")
    cache = os.path.join(HERE, "..", "..", "experiments", "wave8c_kloosterman_b13_scan.json")
    if "--cache" in sys.argv and os.path.isfile(cache):
        far, hc, cnt, hcw = load_cache(cache)
        emit("    (scan loaded from cache %s)" % os.path.normpath(cache))
    else:
        far, hc, cnt, hcw = K.b13_scan()
        save_cache(cache, far, hc, cnt, hcw)
    emit(f"    far-region cells {far} (Wave 7A: 4151), hard-core cells {hc} (Wave 7A: 3066)")
    emit(f"    hybrid row+DFI+2026 opens {cnt['hybrid'][0]} cells, hard core {cnt['hybrid'][2]} "
         f"(Wave 7A: 1085 / 0)")
    emit(f"    DFI conjecture opens {cnt['conj'][0]} cells, hard core {cnt['conj'][2]} (Wave 7A: 4151 / 3066)")
    ok = (far, hc, cnt["hybrid"][0], cnt["hybrid"][2], cnt["conj"][2]) == (4151, 3066, 1085, 0, 3066)
    emit(f"    regression: {'OK' if ok else 'MISMATCH'}")
    emit()
    emit("[1] full scan: cells where every frequency block is o(n) (pointwise target b < 1) and")
    emit("    cells where the mean square over the shift is o(n^2) (L2 target b < 1/2)")
    emit(f"    {'scheme':30s} {'far<1':>7s} {'far<1/2':>8s} {'hc<1':>6s} {'hc<1/2':>7s} "
         f"{'best hc b':>10s} {'median hc b':>12s} {'worst hc b':>11s}")
    names = {"trivial": "trivial (l2)", "row": "repo Weil row bound", "row+2026": "row + 2026",
             "hybrid": "row + DFI + 2026 (baseline)", "conj": "+ DFI conjecture",
             "A": "A shift-average LS (rigorous)", "B": "B modulus LS (hypothetical)",
             "C": "C q-peel, Cauchy-Schwarz", "D": "D Titchmarsh conj (index-robust)",
             "E": "E completion+Weil (Type-I level)", "rowpeel": "counterfactual: row with mu -> mu-1/16"}
    for s, c in cnt.items():
        w = sorted(hcw[s])
        med = w[len(w) // 2] if w else None
        emit(f"    {names[s]:30s} {c[0]:7d} {c[1]:8d} {c[2]:6d} {c[3]:7d} {fl(c[4]):>10s} "
             f"{fl(med):>12s} {fl(w[-1] if w else None):>11s}")
    emit()
    emit("    => A, B, C open 0 hard-core cells.  A is rigorous but is an L2 bound: at the crossover it gives")
    emit("       exactly n^{mu + 1/2} (mu <= 1/2) resp. worse (mu > 1/2), and its L2 target b < 1/2 is never met.")
    emit("       D (a conjecture) opens every cell: the Titchmarsh-type power saving IS the missing input.")
    emit("       The counterfactual row-peel shows what a Type-I level of distribution for the left-step weight")
    emit("       would buy (see [5]).")
    emit()
    emit("[2] block ledger at three hard-core points (block exponent, must be < 1 pointwise / < 1/2 in L2)")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        k0 = lam + mu - 1
        emit(f"    --- lam = {float(lam):.4f}, mu = {float(mu):.4f}  (kappa_0 = {float(k0):.4f}; "
             f"index |th|A/MN = n^{float(1 + k0 - lam - mu):+.4f})")
        emit("        kappa  trivial     row  hybrid | " + " ".join(f"{nm[:11]:>12s}" for nm, _, _ in K.VIRTUAL)
             + f" {'conj':>8s}")
        for kappa in (Fr(0), k0 / 4, k0 / 2, 3 * k0 / 4, k0, k0 + Fr(1, 20), Fr(2, 5), mu):
            res = K.b13_cell(lam, mu, [kappa])
            row = [res.get(k, (None,))[0] for k in ("trivial", "row", "hybrid")]
            vir = []
            for nm, _, f in K.VIRTUAL:
                t = f(Fr(1), kappa, lam, mu)
                vir.append(None if t is None else K.block_bound(lam, mu, kappa, t))
            emit(f"        {float(kappa):.4f} " + " ".join(fl(x, 4, 8) for x in row) + " | "
                 + " ".join(fl(x, 4, 12) for x in vir) + " " + fl(res["conj"][0], 4, 8))
    emit()
    emit("[3] why both routes fail: the index is invariant")
    emit("    A (shift average).  sum_{n in [X,2X]} |S(n)|^2 = sum_{xi,xi'} c_xi conj(c_xi') T(xi - xi'),")
    emit("      T(eta) = sum_n e(n eta) << min(X, ||eta||^{-1}).  The frequencies xi = k g^{-1}/h have")
    emit("      denominators <= H, so the large sieve constant is X + H^2 = n + n^{2mu}: t = max(1/2, mu).")
    emit("      The diagonal n = n' contributes X * sum |c|^2, i.e. the l2 pointwise bound: averaging over n")
    emit("      can never beat the l2 bound at a single n, and exploiting the signs of mu(b), Lambda(q) in the")
    emit("      off-diagonal is the same bilinear Kloosterman-fraction problem with index (n - n') k.")
    for lam, mu in ((Fr(3, 5), Fr(1, 2)), (Fr(11, 20), Fr(11, 20)), (Fr(1, 2), Fr(37, 64))):
        k0 = lam + mu - 1
        emit(f"      lam={float(lam):.3f} mu={float(mu):.3f}: crossover block of A = n^{float(mu + Fr(1, 2)):.4f}"
             f" (target n^1 pointwise, n^{{1/2}} in L2); H^2/X = n^{float(2 * mu - 1):+.4f}")
    emit("    B/C (modulus decoupling).  h = b q with q <= n^{1/16} = U.  The left-step weight is")
    emit("      w_g = (mu_{>U} * 1)(g) with g = d m, d in (U, n^{1/4}].  Two facts:")
    emit("      (i) the q-part can be completed (G = n^lam >> q) and is BV-accessible (q <= n^{1/16} <= G^{1/2}),")
    emit("          but the CRT phase e(a g_b^{-1} B_q / b) carries q through B_q = b^{-1} mod q, i.e. through")
    emit("          s_0(q) = (q q_b^{-1} - 1)/b: the peeled q-sum is itself a Kloosterman-fraction sum with")
    emit("          modulus b and index a g_b^{-1} s_0(q) -- the index is unchanged (|index| >= n^{1+kappa});")
    emit("      (ii) the remaining cofactor b ~ n^{mu - t} exceeds the Type-I range G^{1/2} = n^{lam/2} in the")
    emit("          whole hard core: mu - 1/16 >= 0.4336 > 0.3327 >= lam/2.  So neither completion mod b nor")
    emit("          Bombieri-Vinogradov for w_g in progressions mod b is available; Cauchy-Schwarz over q")
    emit("          (scheme C) costs n^{tq} and makes the index-to-length ratio |th|A/(M B) = n^{tq} > 1 at kappa_0.")
    emit("      Even the strongest conceivable large sieve over the modulus (scheme B) leaves the crossover")
    emit("      block at n^{1/2 + (mu + max(lam,mu))/2} > n.")
    emit()
    emit("[4] exceptional-set reading.  If the B13 block bound for the shift n is n^{b(kappa)}, then")
    emit("    #{n <= X : |S_kappa(n)| > n} <= X^{2 b - 1}.  Best and worst hard-core exponents:")
    for s in ("A", "B", "C", "D", "conj", "hybrid"):
        w = sorted(hcw[s])
        if not w:
            continue
        emit(f"      {names[s]:30s} exception exponent 2b - 1 in [{float(2 * w[0] - 1):+.4f}, "
             f"{float(2 * w[-1] - 1):+.4f}]  (trivial bound: 1)")
    emit("    => no unconditional improvement of the exceptional-set exponent follows from A, B or C; the best")
    emit("       conceivable (DFI conjecture) still gives only 2b - 1 >= 0.53 > 1/2, i.e. L2-B13 alone cannot")
    emit("       beat the X^{1/2} circle-method barrier either.")
    emit()
    emit("[5] counterfactual: what a Type-I level of distribution for the left-step weight would buy")
    peel = K.S2_BOUND + 3 * K.T_QCAP
    lam_grid = [K.LAM_LO + (K.LAM_HI - K.LAM_LO) * Fr(i, 96) for i in range(1, 97)]
    mu_grid = [K.MU_LO + (K.MU_HI - K.MU_LO) * Fr(j, 64) for j in range(1, 65)]
    nfar = nh = 0
    lev = []
    for lam in lam_grid:
        for mu in mu_grid:
            if not K.in_far_region(lam, mu) or 2 * lam + 3 * mu >= peel:
                continue
            nfar += 1
            if K.in_hard_core(lam, mu):
                nh += 1
                lev.append((mu - K.T_QCAP) / lam)
    lev.sort()
    emit(f"    region 2 lam + 3 mu < 1361/512 + 3/16 = {float(peel):.6f}: {nfar} far cells (scan: "
         f"{cnt['rowpeel'][0]}), {nh} hard-core cells (scan: {cnt['rowpeel'][2]})")
    emit(f"    Type-I level needed, theta_I = (mu - 1/16)/lam: min {float(lev[0]):.4f}, median "
         f"{float(lev[len(lev) // 2]):.4f}, max {float(lev[-1]):.4f}; cells with theta_I > 1 (cofactor b > G, "
         f"peel not even formulable): {sum(1 for x in lev if x > 1)}")
    emit(f"    => a Type-I level of distribution >= {float(lev[0]):.4f} for w_g = mu_{{>U}} * 1 (instead of 1/2)")
    emit(f"       would open {nh} of {hc} hard-core cells ({100.0 * nh / hc:.1f}%).  This is a concrete,")
    emit("       checkable target for a 'Type-I^2 large sieve' -- and it is not a Kloosterman-fraction bound.")
    return far, hc, cnt, hcw


def svg(path, cnt=None):
    W, H = 1180, 560
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
         'font-family="Cambria, Georgia, serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#11161B"/>' % (W, H),
         '<text x="24" y="34" fill="#F4F1EA" font-size="19">Wave 8C: shift-average and Type-I² modulus '
         'decoupling vs the B13 hard core</text>',
         '<text x="24" y="56" fill="#9AA7B2" font-size="13">left: (lambda, mu) phase diagram; right: block '
         'bound vs Fourier frequency kappa at P1 = (0.6, 0.5)</text>']
    x0, y0, w, h = 70, 90, 470, 400
    lam0, lam1 = float(K.LAM_LO), float(K.LAM_HI)
    mu0, mu1 = float(K.MU_LO), float(K.MU_HI)

    def px(lam):
        return x0 + (float(lam) - lam0) / (lam1 - lam0) * w

    def py(mu):
        return y0 + h - (float(mu) - mu0) / (mu1 - mu0) * h

    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#0C1116" stroke="#3A4650"/>' % (x0, y0, w, h))
    peel = K.S2_BOUND + 3 * K.T_QCAP
    step = 2
    for i in range(0, 97, step):
        for j in range(0, 65, step):
            lam = K.LAM_LO + (K.LAM_HI - K.LAM_LO) * Fr(min(i + step // 2, 96), 96)
            mu = K.MU_LO + (K.MU_HI - K.MU_LO) * Fr(min(j + step // 2, 64), 64)
            if not K.in_far_region(lam, mu):
                continue
            if not K.in_hard_core(lam, mu):
                col = "#3FB950"
            elif 2 * lam + 3 * mu < peel:
                col = "#E5A93C"
            else:
                col = "#D94E4E"
            cx, cy = px(lam), py(mu)
            o.append('<rect x="%.1f" y="%.1f" width="3.4" height="3.4" fill="%s" fill-opacity="0.9"/>'
                     % (cx - 1.7, cy - 1.7, col))
    for bound, col, dash in ((K.S2_BOUND, "#F4F1EA", ""), (peel, "#E5A93C", ' stroke-dasharray="5,4"')):
        pts = []
        for k in range(0, 41):
            mu = K.MU_LO + (K.MU_HI - K.MU_LO) * Fr(k, 40)
            lam = (bound - 3 * mu) / 2
            if K.LAM_LO < lam <= K.LAM_HI:
                pts.append("%.1f,%.1f" % (px(lam), py(mu)))
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"%s/>'
                 % (" ".join(pts), col, dash))
    o.append('<rect x="%d" y="%d" width="11" height="11" fill="#3FB950"/>' % (x0 + 12, y0 + 12))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">S2: 2lam+3mu &lt; 1361/512 (baseline hybrid)'
             '</text>' % (x0 + 28, y0 + 22))
    o.append('<rect x="%d" y="%d" width="11" height="11" fill="#E5A93C"/>' % (x0 + 12, y0 + 30))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">hard core opened by the counterfactual Type-I '
             'peel</text>' % (x0 + 28, y0 + 40))
    o.append('<rect x="%d" y="%d" width="11" height="11" fill="#D94E4E"/>' % (x0 + 12, y0 + 48))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">hard core: A, B, C open 0 cells; only the '
             'conjecture D</text>' % (x0 + 28, y0 + 58))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="13" text-anchor="middle">lambda = log g / log n</text>'
             % (x0 + w / 2, y0 + h + 26))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="13" text-anchor="middle" '
             'transform="rotate(-90 %d %d)">mu = log h / log n</text>' % (x0 - 44, y0 + h / 2, x0 - 44, y0 + h / 2))
    x1, y1, w1, h1 = 640, 90, 500, 400
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#0C1116" stroke="#3A4650"/>' % (x1, y1, w1, h1))
    lam, mu = Fr(3, 5), Fr(1, 2)
    k0 = lam + mu - 1
    ks = [mu * Fr(i, 160) for i in range(161)] + [k0]
    ks = sorted(set(ks))
    ymin, ymax = 0.6, 1.45
    cols = {"trivial": "#9AA7B2", "hybrid": "#F4F1EA", "A": "#3FB950", "B": "#5B8DEF", "C": "#B5651D",
            "D": "#E5A93C", "conj": "#D94E4E"}

    def qx(k):
        return x1 + float(k) / float(mu) * w1

    def qy(v):
        return y1 + h1 - (min(max(v, ymin), ymax) - ymin) / (ymax - ymin) * h1

    for nm in cols:
        pts = []
        for k in ks:
            res = K.b13_cell(lam, mu, [k])
            if nm in res:
                v = float(res[nm][0])
            else:
                t = None
                for vn, _, f in K.VIRTUAL:
                    if vn.startswith(nm):
                        t = f(Fr(1), k, lam, mu)
                v = ymax if t is None else float(K.block_bound(lam, mu, k, t))
            pts.append("%.1f,%.1f" % (qx(k), qy(v)))
        dash = ' stroke-dasharray="6,4"' if nm in ("trivial", "conj") else ""
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"%s/>'
                 % (" ".join(pts), cols[nm], dash))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#F4F1EA" stroke-width="1" '
             'stroke-dasharray="3,3"/>' % (x1, qy(1.0), x1 + w1, qy(1.0)))
    o.append('<text x="%d" y="%.1f" fill="#F4F1EA" font-size="11" text-anchor="end">block bound = n^1</text>'
             % (x1 + w1 - 6, qy(1.0) - 6))
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#5B8DEF" stroke-width="1" '
             'stroke-dasharray="2,4"/>' % (qx(k0), y1, qx(k0), y1 + h1))
    o.append('<text x="%.1f" y="%d" fill="#5B8DEF" font-size="11">kappa_0 = lam+mu-1 = %.3f (index = MN)</text>'
             % (qx(k0) + 5, y1 + 16, float(k0)))
    lx = x1 + 14
    for i, nm in enumerate(cols):
        yy = y1 + 40 + 18 * i
        o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4"/>'
                 % (lx, yy - 4, lx + 22, yy - 4, cols[nm]))
        o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="12">%s</text>' % (lx + 30, yy, nm))
    o.append('<text x="%d" y="%d" fill="#F4F1EA" font-size="13" text-anchor="middle">Fourier frequency '
             'exponent kappa</text>' % (x1 + w1 / 2, y1 + h1 + 26))
    o.append('<text x="%d" y="%d" fill="#9AA7B2" font-size="11">A (shift average) peaks exactly at kappa_0 '
             'with n^{mu+1/2}; B and C stay above n^1 there</text>' % (x1 + 14, y1 + h1 - 14))
    o.append('</svg>')
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(o))
    return len(o)


if __name__ == "__main__":
    main()
    if "--svg" in sys.argv:
        p = sys.argv[sys.argv.index("--svg") + 1]
        n = svg(p)
        print("SVG written to %s (%d elements)" % (p, n))
