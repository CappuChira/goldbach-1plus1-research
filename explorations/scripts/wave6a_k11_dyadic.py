#!/usr/bin/env python3
"""
Wave 6A -- Dyadic-peak stripping vs. all-range explicit Linnik-Goldbach K = 11.

INDEPENDENT pure-standard-library experiment (decimal / fractions / int only, zero floats,
zero numpy).  The upstream certifier is loaded READ-ONLY as a module for its certified
analytic engine (Weil-Cosine K_chi, Selberg sieve, S_ex tables, major-arc and dyadic-arc
L^2 errors); NOTHING in the upstream file or repository is modified.

What is new here (vs. the upstream script and vs. Wave 5B's textual variant):

  N1  F2-safe polygon routine.  Every 28-direction polygon is EXPLICITLY asserted to lie in
      the closed unit disc and in D(1/5, 4/5) (exact rational vertex test + convexity) BEFORE
      any |z|^2 <= 1 / |(z-1/5)/(4/5)|^2 <= 1 truncation is used.  A violation raises
      F2Violation instead of being silently absorbed by `min(1, .)` (Wave 5B finding F2).
  N2  Dyadic-hole transfer automaton with FREE (K0, M): the MGF is taken over the complement
      of the dyadic arcs  A(K0, M) = { |alpha - a/2^k| <= 2^{-k-M} : k <= K0 }.  K0 = 0 means
      "nothing excluded" (reproduces the pure MGF exactly), K0 >= L means "strip every
      dyadic peak".  The arcs' L^2 cost is charged through the upstream dyadic-arc routine.
  N3  Forward-density Collatz-Wielandt bound for the dyadic-excluded MGF, valid for ALL
      L >= L_tail with a FIXED hole (K0, M):   J_excl(L) <= max(rho/pi) * lam^{L-L_tail} * avg(pi).
  N4  Full K = 11 budget ledger: per-slab margins for every L in [L_start, L_tail-1] plus the
      uniform tail, with the (K0, M) sweep at the worst slab.

Modes:
  baseline   K = 11, all finite slabs + tail, upstream automaton configuration, F2 assertions on
  sweep      (K0, M) grid at one slab L (default 70), full rigorous slab verification per config
  tailhole   uniform tail with the dyadic-excluded CW bound for several (K0, M)
  dyadmono   monotonicity audit of the dyadic-arc L^2 error in N (why a fixed hole cannot be
             used for the uniform tail)

Usage:
  python -I wave6a_k11_dyadic.py --src <certify_linnik_r.py> --mode baseline --out out.txt
"""
import argparse
import importlib.util
import sys
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction


def load_upstream(src):
    spec = importlib.util.spec_from_file_location("cl", src)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class F2Violation(AssertionError):
    pass


F2_STATS = {"calls": 0, "max_r2": Fraction(0), "max_ra": Fraction(0), "violations": 0}


# --------------------------------------------------------------------------------------
# N1: F2-safe polygon routines
# --------------------------------------------------------------------------------------

def polygon_f2_assert(verts, tag):
    """EXACT rational test that the convex polygon (given by its vertices) lies in the closed
    unit disc AND in D(1/5, 4/5).  Both |z|^2 and |(z-1/5)/(4/5)|^2 are convex on R^2, so their
    maxima over a convex polygon are attained at vertices: the vertex test is necessary and
    sufficient.  This is the precondition under which the truncations |z|^2 <= 1 and
    |(z-1/5)/(4/5)|^2 <= 1 used downstream are valid."""
    mx_r2 = Fraction(0)
    mx_ra = Fraction(0)
    a_f = Fraction(1, 5)
    inv_1ma_sq = Fraction(25, 16)
    for x, y in verts:
        r2 = x * x + y * y
        ra = ((x - a_f) * (x - a_f) + y * y) * inv_1ma_sq
        if r2 > mx_r2:
            mx_r2 = r2
        if ra > mx_ra:
            mx_ra = ra
    F2_STATS["calls"] += 1
    if mx_r2 > F2_STATS["max_r2"]:
        F2_STATS["max_r2"] = mx_r2
    if mx_ra > F2_STATS["max_ra"]:
        F2_STATS["max_ra"] = mx_ra
    if mx_r2 > 1 or mx_ra > 1:
        F2_STATS["violations"] += 1
        raise F2Violation(
            f"[F2] polygon escapes the closed unit disc / D(1/5,4/5) ({tag}): "
            f"max|z|^2 = {float(mx_r2):.10f}, max|(z-1/5)/(4/5)|^2 = {float(mx_ra):.10f}; "
            f"the min(1,.) truncations are INVALID here"
        )
    return mx_r2, mx_ra


def polygon_max_Q_and_R2_F2safe(cl, verts_frac, K_cert, d_sh, n_sub=24, tag=""):
    """Same rigorous convex-subsegment upper bound as the upstream routine, but (i) the
    polygon containment is ASSERTED first and (ii) no silent truncation is applied: the raw
    convex maxima are used (they are valid upper bounds regardless; under the assertion they
    are <= 1 automatically)."""
    polygon_f2_assert(verts_frac, tag)
    a_f = Fraction(1, 5)
    inv_1ma_sq = Fraction(25, 16)
    p_exp = K_cert - 2 - d_sh
    assert p_exp >= 0 and d_sh >= 0
    max_Q2 = Fraction(0)
    max_R2 = Fraction(0)
    n = len(verts_frac)
    for i in range(n):
        x1, y1 = verts_frac[i]
        x2, y2 = verts_frac[(i + 1) % n]
        dx = x2 - x1
        dy = y2 - y1
        r2_v = x1 * x1 + y1 * y1
        if r2_v > max_R2:
            max_R2 = r2_v
        prev_r0_sq = x1 * x1 + y1 * y1
        prev_ra_sq = ((x1 - a_f) * (x1 - a_f) + y1 * y1) * inv_1ma_sq
        for s in range(1, n_sub + 1):
            u = Fraction(s, n_sub)
            xs = x1 + u * dx
            ys = y1 + u * dy
            cur_r0_sq = xs * xs + ys * ys
            cur_ra_sq = ((xs - a_f) * (xs - a_f) + ys * ys) * inv_1ma_sq
            seg_r0_sq = prev_r0_sq if prev_r0_sq >= cur_r0_sq else cur_r0_sq
            seg_ra_sq = prev_ra_sq if prev_ra_sq >= cur_ra_sq else cur_ra_sq
            # F2 guard: under polygon_f2_assert these are <= 1; if they ever are not, fail loudly.
            assert seg_r0_sq <= 1 and seg_ra_sq <= 1, "[F2] subsegment maximum exceeds 1"
            q2 = (seg_r0_sq ** p_exp) * (seg_ra_sq ** d_sh)
            if q2 > max_Q2:
                max_Q2 = q2
            prev_r0_sq = cur_r0_sq
            prev_ra_sq = cur_ra_sq
    assert max_R2 <= 1, "[F2] max_R2 > 1"
    return cl.ceil_sqrt(cl.frac_ceil(max_Q2)), cl.frac_ceil(max_R2)


# --------------------------------------------------------------------------------------
# N2: dyadic-hole automaton (rigorous scaled-int).  Returns {L: {key: [(t, ln_J)]}}.
# --------------------------------------------------------------------------------------

def hole_transfer_sweep(cl, const, B, L_min, L_max, K0_dyad, M_run_dyad):
    """Fejer-3 transfer DP for L in [L_min, L_max] with the dyadic arcs A(K0, M) removed.
    K0 = 0 removes nothing (pure MGF); K0 >= L removes every completed dyadic run.
    Identical integer conventions to the upstream DP (2^60 scale, outward rounding)."""
    N_st = 1 << B
    mask = N_st - 1
    S_BITS = 60
    SCALE = 1 << S_BITS
    MASK60 = SCALE - 1
    SCALE_D = Decimal(SCALE)
    R_run = M_run_dyad - B + 1
    assert R_run >= 2

    inv_2B = Decimal(1) / Decimal(N_st)
    t_grid = [Decimal('0.8'), Decimal('1.1'), Decimal('1.45'), Decimal('1.9'),
              Decimal('2.45'), Decimal('3.1'), Decimal('4.0'), Decimal('5.1'), Decimal('6.4')]
    w13_f = cl.frac_ceil(Fraction(1, 3))
    w23_f = cl.frac_ceil(Fraction(2, 3))
    J = {L: {k: [] for k in range(len(cl.PYTH_HALF))} for L in range(L_min, L_max + 1)}

    def int_tot_to_ln_hi(tot_int, shift_bits):
        ln_v = cl.ceil_ln(Decimal(tot_int))
        exp_bits = shift_bits - S_BITS
        if exp_bits >= 0:
            return cl.ceil_add(ln_v, cl.ceil_mul(Decimal(exp_bits), const.ln2_hi))
        return cl.ceil_add(ln_v, cl.ceil_mul(Decimal(exp_bits), const.ln2_lo))

    def renorm_if_big(arrs, shift_bits):
        mx = 0
        for a in arrs:
            am = max(a)
            if am > mx:
                mx = am
        bl = mx.bit_length()
        if bl > 72:
            sh = bl - 62
            add_m = (1 << sh) - 1
            for a in arrs:
                for idx in range(len(a)):
                    if a[idx]:
                        a[idx] = (a[idx] + add_m) >> sh
            shift_bits += sh
        return shift_bits

    def dyad_step_int(dp, dp0, dp1, wts, step_idx, dropped):
        ndp = [0] * N_st
        ndp0 = [0] * (R_run + 1)
        ndp1 = [0] * (R_run + 1)
        w0 = wts[0]
        w1 = wts[N_st - 1]
        for j in range(1, N_st - 1):
            dj = dp[j]
            if dj == 0:
                continue
            v = (dj * wts[j] + MASK60) >> S_BITS
            j1 = (j << 1) & mask
            j2 = j1 | 1
            if j1 == 0:
                ndp0[1] += v
            elif j1 == N_st - 1:
                ndp1[1] += v
            else:
                ndp[j1] += v
            if j2 == 0:
                ndp0[1] += v
            elif j2 == N_st - 1:
                ndp1[1] += v
            else:
                ndp[j2] += v
        for rr in range(1, R_run + 1):
            d0r = dp0[rr]
            if d0r:
                v = (d0r * w0 + MASK60) >> S_BITS
                ndp[1] += v
                if rr + 1 < R_run:
                    ndp0[rr + 1] += v
                elif rr == R_run:
                    ndp0[R_run] += v
                elif step_idx + 2 - R_run > K0_dyad:
                    ndp0[R_run] += v
                else:
                    dropped[0] += v
            d1r = dp1[rr]
            if d1r:
                v = (d1r * w1 + MASK60) >> S_BITS
                ndp[N_st - 2] += v
                if rr + 1 < R_run:
                    ndp1[rr + 1] += v
                elif rr == R_run:
                    ndp1[R_run] += v
                elif step_idx + 2 - R_run > K0_dyad:
                    ndp1[R_run] += v
                else:
                    dropped[0] += v
        return ndp, ndp0, ndp1

    for key, (p, q, r) in enumerate(cl.PYTH_HALF):
        phi_lo, phi_hi = cl.pyth_angle_enclosure(const, p, q, r)
        cos_up = []
        for j in range(N_st):
            ta = cl.floor_sub(cl.floor_mul(const.two_pi_lo, cl.floor_mul(Decimal(j), inv_2B)), phi_hi)
            tb = cl.ceil_sub(cl.ceil_mul(const.two_pi_hi, cl.ceil_mul(Decimal(j + 1), inv_2B)), phi_lo)
            _, c_hi = cl.enclose_cos_interval(ta, tb, const.pi_lo, const.pi_hi)
            cos_up.append(c_hi)

        for t in t_grid:
            with localcontext() as ctx:
                ctx.prec = 30
                ctx.rounding = ROUND_CEILING
                half = Decimal('0.5')
                w13_int = [int((half * (t * w13_f * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]
                w23_int = [int((half * (t * w23_f * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]
                w1_int = [int((half * (t * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]

            init_val = SCALE >> B
            dp = [init_val] * N_st
            dp[0] = 0
            dp[N_st - 1] = 0
            dp0 = [0] * (R_run + 1)
            dp1 = [0] * (R_run + 1)
            dp0[1] = init_val
            dp1[1] = init_val
            sh = 0
            dropped = [0]
            dp, dp0, dp1 = dyad_step_int(dp, dp0, dp1, w13_int, 1, dropped)
            dp, dp0, dp1 = dyad_step_int(dp, dp0, dp1, w23_int, 2, dropped)
            sh = renorm_if_big([dp, dp0, dp1], sh)
            for step_body in range(3, L_max - 1):
                dp, dp0, dp1 = dyad_step_int(dp, dp0, dp1, w1_int, step_body, dropped)
                sh = renorm_if_big([dp, dp0, dp1], sh)
                L_cur = step_body + 2
                if L_min <= L_cur <= L_max:
                    fdp, fdp0, fdp1 = dyad_step_int(dp, dp0, dp1, w23_int, L_cur - 1, dropped)
                    tot_fin = 0
                    for j in range(1, N_st - 1):
                        if fdp[j]:
                            tot_fin += (fdp[j] * w13_int[j] + MASK60) >> S_BITS
                    s0 = sum(fdp0[1:])
                    s1 = sum(fdp1[1:])
                    tot_fin += (s0 * w13_int[0] + MASK60) >> S_BITS
                    tot_fin += (s1 * w13_int[N_st - 1] + MASK60) >> S_BITS
                    tot_fin *= 2
                    J[L_cur][key].append((t, int_tot_to_ln_hi(tot_fin, sh)))
    return J


# --------------------------------------------------------------------------------------
# N3: forward-density Collatz-Wielandt for the dyadic-excluded MGF (all L >= L_tail)
# --------------------------------------------------------------------------------------

def cw_hole_tail(cl, const, B, L_tail, K0_dyad, M_run_dyad, n_iter=26, pure=False):
    """Rigorous bound  J_excl(L) <= C * lam^{L - L_tail} * avg(pi)  for ALL L >= L_tail, where
      rho = forward density of the dyadic-excluded MGF at time L_tail (hole in the first K0
            steps only, fixed (K0, M)),
      pi  = positive left eigenvector of the body transfer operator (power iteration),
      lam = max_j (L^* pi)[j] / pi[j]  (Collatz-Wielandt upper bound on the spectral radius),
      C   = max_j rho[j] / pi[j].
    Because the hole acts only on the first K0 <= L_tail steps, rho is the density at time
    L_tail for EVERY L >= L_tail, and the remaining steps all have weight w_m = 1."""
    N_st = 1 << B
    mask = N_st - 1
    S_BITS = 60
    SCALE = 1 << S_BITS
    MASK60 = SCALE - 1
    SCALE_D = Decimal(SCALE)
    R_run = M_run_dyad - B + 1
    assert R_run >= 2
    inv_2B = Decimal(1) / Decimal(N_st)
    t_grid = [Decimal('0.8'), Decimal('1.1'), Decimal('1.45'), Decimal('1.9'),
              Decimal('2.45'), Decimal('3.1'), Decimal('4.0'), Decimal('5.1'), Decimal('6.4')]
    w13_f = cl.frac_ceil(Fraction(1, 3))
    w23_f = cl.frac_ceil(Fraction(2, 3))
    CW = {k: [] for k in range(len(cl.PYTH_HALF))}

    def renorm_if_big(arrs, shift_bits):
        mx = 0
        for a in arrs:
            am = max(a)
            if am > mx:
                mx = am
        bl = mx.bit_length()
        if bl > 72:
            sh = bl - 62
            add_m = (1 << sh) - 1
            for a in arrs:
                for idx in range(len(a)):
                    if a[idx]:
                        a[idx] = (a[idx] + add_m) >> sh
            shift_bits += sh
        return shift_bits

    def fwd_step(dp, wts):
        ndp = [0] * N_st
        for j in range(N_st):
            dj = dp[j]
            if dj == 0:
                continue
            v = (dj * wts[j] + MASK60) >> S_BITS
            ndp[(j << 1) & mask] += v
            ndp[((j << 1) & mask) | 1] += v
        return ndp

    for key, (p, q, r) in enumerate(cl.PYTH_HALF):
        phi_lo, phi_hi = cl.pyth_angle_enclosure(const, p, q, r)
        cos_up = []
        for j in range(N_st):
            ta = cl.floor_sub(cl.floor_mul(const.two_pi_lo, cl.floor_mul(Decimal(j), inv_2B)), phi_hi)
            tb = cl.ceil_sub(cl.ceil_mul(const.two_pi_hi, cl.ceil_mul(Decimal(j + 1), inv_2B)), phi_lo)
            _, c_hi = cl.enclose_cos_interval(ta, tb, const.pi_lo, const.pi_hi)
            cos_up.append(c_hi)

        for t in t_grid:
            with localcontext() as ctx:
                ctx.prec = 30
                ctx.rounding = ROUND_CEILING
                half = Decimal('0.5')
                w13_int = [int((half * (t * w13_f * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]
                w23_int = [int((half * (t * w23_f * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]
                w1_int = [int((half * (t * ch).exp() * SCALE_D).to_integral_value(rounding=ROUND_CEILING)) for ch in cos_up]

            # ---- forward density with the dyadic hole in the first K0 steps ----
            dp = [SCALE] * N_st
            dp0 = [0] * (R_run + 1)
            dp1 = [0] * (R_run + 1)
            dp[0] = 0
            dp[N_st - 1] = 0
            dp0[1] = SCALE
            dp1[1] = SCALE
            sh = 0
            for s in range(1, L_tail + 1):
                if s == 1 or s == L_tail:
                    wts = w13_int
                elif s == 2 or s == L_tail - 1:
                    wts = w23_int
                else:
                    wts = w1_int
                # the hole must stay active while a run that started at step <= K0 can still
                # complete (run length R_run), i.e. for s <= K0 + R_run - 2; afterwards every
                # surviving run started after K0 and is merged back into the ordinary bins.
                if (not pure) and s <= K0_dyad + R_run - 2:
                    ndp = [0] * N_st
                    ndp0 = [0] * (R_run + 1)
                    ndp1 = [0] * (R_run + 1)
                    for j in range(1, N_st - 1):
                        dj = dp[j]
                        if dj == 0:
                            continue
                        v = (dj * wts[j] + MASK60) >> S_BITS
                        j1 = (j << 1) & mask
                        j2 = j1 | 1
                        for jj in (j1, j2):
                            if jj == 0:
                                ndp0[1] += v
                            elif jj == N_st - 1:
                                ndp1[1] += v
                            else:
                                ndp[jj] += v
                    for rr in range(1, R_run + 1):
                        d0r = dp0[rr]
                        if d0r:
                            v = (d0r * wts[0] + MASK60) >> S_BITS
                            ndp[1] += v
                            if rr + 1 < R_run:
                                ndp0[rr + 1] += v
                            elif rr == R_run or s + 2 - R_run > K0_dyad:
                                ndp0[R_run] += v
                        d1r = dp1[rr]
                        if d1r:
                            v = (d1r * wts[N_st - 1] + MASK60) >> S_BITS
                            ndp[N_st - 2] += v
                            if rr + 1 < R_run:
                                ndp1[rr + 1] += v
                            elif rr == R_run or s + 2 - R_run > K0_dyad:
                                ndp1[R_run] += v
                    dp, dp0, dp1 = ndp, ndp0, ndp1
                else:
                    ndp = fwd_step(dp, wts)
                    m0 = sum(dp0[1:])
                    m1 = sum(dp1[1:])
                    if m0:
                        v = (m0 * wts[0] + MASK60) >> S_BITS
                        ndp[0] += v
                        ndp[1] += v
                    if m1:
                        v = (m1 * wts[N_st - 1] + MASK60) >> S_BITS
                        ndp[N_st - 2] += v
                        ndp[N_st - 1] += v
                    dp, dp0, dp1 = ndp, [0] * (R_run + 1), [0] * (R_run + 1)
                sh = renorm_if_big([dp, dp0, dp1], sh)
            rho = list(dp)
            rho[0] += sum(dp0[1:])
            rho[N_st - 1] += sum(dp1[1:])

            # ---- positive left eigenvector of the body operator (forward power iteration) ----
            pi = [max(1, x) for x in rho]
            for _ in range(n_iter):
                pn = fwd_step(pi, w1_int)
                mx = max(pn)
                bl = mx.bit_length()
                if bl > 60:
                    s2 = bl - 60
                    pi = [max(1, x >> s2) for x in pn]
                else:
                    pi = [max(1, x) for x in pn]
            Mpi = fwd_step(pi, w1_int)
            lam_hi = Decimal(0)
            C_raw = Decimal(0)
            with localcontext() as ctx:
                ctx.prec = 32
                ctx.rounding = ROUND_CEILING
                for j in range(N_st):
                    pj = Decimal(pi[j])
                    r_lam = Decimal(Mpi[j]) / pj
                    if r_lam > lam_hi:
                        lam_hi = r_lam
                    r_c = Decimal(rho[j]) / pj
                    if r_c > C_raw:
                        C_raw = r_c
            avg_pi_hi = cl.ceil_div(Decimal(sum(pi)), Decimal(N_st))
            ln_Ccw_hi = cl.ceil_add(cl.ceil_ln(cl.ceil_mul(C_raw, avg_pi_hi)),
                                    cl.ceil_mul(Decimal(sh - S_BITS), const.ln2_hi if sh >= S_BITS else const.ln2_lo))
            CW[key].append((t, ln_Ccw_hi, lam_hi, cl.ceil_ln(lam_hi)))
    return CW


# --------------------------------------------------------------------------------------
# N4: F2-safe slab verification (same budget as upstream verify_slab_fejer3)
# --------------------------------------------------------------------------------------

def verify_slab_F2safe(cl, const, J_L, L_val, K_cert, d_list, bad_counts,
                       N_lo, N_hi, Q0_lo, S2_w, maj_all, maj_q1, dyad_base,
                       c_frac, C_Sel_val, vA_by_d, T11_hi, sing_trunc, fejer3_exc, tag=""):
    L_eff = L_val - 2
    L_eff_d = Decimal(L_eff)
    lnN_hi = cl.ceil_ln(N_hi)
    ln_S2_hi = cl.ceil_ln(S2_w)
    n_layers = 28
    step_ln = Decimal('0.35')
    ln_inv_eps_list = [cl.ceil_add(cl.ceil_sub(ln_S2_hi, Decimal('3.2')), cl.ceil_mul(Decimal(s), step_ln)) for s in range(n_layers)]
    eps_list = [cl.ceil_exp(cl.ceil_sub(Decimal(0), v)) for v in ln_inv_eps_list]

    polys = []
    layer_xmax = []
    layer_c0 = []
    prev_c = [Fraction(0)] * 28
    for s in range(n_layers):
        ln_inv_eps = ln_inv_eps_list[s]
        c_fracs = []
        for m in range(28):
            key = m if m <= 14 else 28 - m
            ln_inv_w = cl.ceil_ln(cl.frac_ceil(Fraction(1, 1) / cl.DIR_WEIGHTS_28[m]))
            rhs_ln = cl.ceil_add(ln_inv_eps, ln_inv_w)
            best_c = Decimal(1)
            for t, ln_J in J_L[key]:
                cand = cl.ceil_div(cl.ceil_add(ln_J, rhs_ln), cl.floor_mul(t, L_eff_d))
                if cand < best_c:
                    best_c = cand
            if best_c > Decimal(1):
                best_c = Decimal(1)
            num_c = int(cl.ceil_mul(best_c, Decimal(100000)).to_integral_value(rounding=ROUND_CEILING))
            if num_c > 100000:
                num_c = 100000
            cf = Fraction(num_c, 100000)
            if cf < prev_c[m]:
                cf = prev_c[m]
            c_fracs.append(cf)
        prev_c = c_fracs
        verts = cl.exact_rational_polygon_vertices_28(c_fracs)
        polys.append(verts)
        layer_xmax.append(cl.frac_ceil(c_fracs[0]))
        layer_c0.append(c_fracs[0])

    pnt_rel_err = cl.ceil_div(cl.ceil_mul(Decimal(2), cl.ceil_mul(lnN_hi, lnN_hi)), cl.floor_mul(const.pi_lo, cl.floor_sqrt(N_lo)))
    diag_excess = cl.ceil_div(
        cl.ceil_sub(cl.ceil_mul(lnN_hi, cl.ceil_add(Decimal(1), pnt_rel_err)), cl.floor_ln(cl.floor_add(Q0_lo, Decimal(1)))),
        cl.floor_mul(Decimal(2), L_eff_d),
    )
    H_mult = cl.ceil_add(
        cl.ceil_mul(cl.ceil_sub(C_Sel_val, Decimal(1)), cl.ceil_add(const.C0_R0_hi, fejer3_exc)),
        cl.ceil_add(diag_excess, cl.ceil_add(sing_trunc, cl.ceil_mul(const.odd_tot_ub, fejer3_exc))),
    )
    lnN_over_Leff_hi = cl.ceil_div(lnN_hi, L_eff_d)

    best_out = None
    for d_sh in d_list:
        shift_loss_tot = cl.fejer3_shift_loss_ub(const, K_cert, d_sh, L_eff, c_frac)
        unspl_err = cl.unsplittable_err_bound(K_cert, d_sh, L_eff, lnN_over_Leff_hi, bad_counts)
        vA_Sex = vA_by_d[d_sh]
        layer_H = []
        layer_R2 = []
        for li, verts in enumerate(polys):
            H_s, R2_s = polygon_max_Q_and_R2_F2safe(cl, verts, K_cert, d_sh, n_sub=24, tag=f"{tag} L={L_val} d={d_sh} layer={li}")
            layer_H.append(H_s)
            layer_R2.append(R2_s)
        for ci in range(0, 16):
            H0 = layer_H[ci]
            E_env = [Decimal(0)] * (n_layers + 1)
            for s in range(ci + 1, n_layers):
                diff_h = cl.ceil_sub(layer_H[s], H0)
                cand_e = cl.ceil_mul(layer_R2[s], diff_h) if diff_h > 0 else Decimal(0)
                E_env[s] = cand_e if cand_e >= E_env[s - 1] else E_env[s - 1]
            top_e = max(Decimal(0), cl.ceil_sub(Decimal(1), H0))
            E_env[n_layers] = top_e if top_e >= E_env[n_layers - 1] else E_env[n_layers - 1]
            exc_mass = cl.ceil_mul(E_env[ci + 1], eps_list[ci])
            for s in range(ci + 1, n_layers):
                dE = cl.ceil_sub(E_env[s + 1], E_env[s])
                if dE > 0:
                    exc_mass = cl.ceil_add(exc_mass, cl.ceil_mul(dE, eps_list[s]))
            exc_err = cl.ceil_mul(S2_w, exc_mass)
            total_vA_tail = cl.ceil_add(vA_Sex, T11_hi)
            maj_err = cl.ceil_add(cl.ceil_add(maj_all, cl.ceil_mul(H0, maj_q1)), dyad_base)
            rhs_tot = cl.ceil_add(
                cl.ceil_add(shift_loss_tot, unspl_err),
                cl.ceil_add(total_vA_tail, cl.ceil_add(cl.ceil_mul(H0, H_mult), cl.ceil_add(exc_err, maj_err))),
            )
            margin = cl.floor_sub(Decimal(1), rhs_tot)
            if best_out is None or margin > best_out["margin"]:
                best_out = {
                    "margin": margin, "lhs": Decimal(1), "rhs": rhs_tot,
                    "d_sh": d_sh, "ci": ci, "H0": H0, "exc": exc_err,
                    "vA_tail": total_vA_tail, "maj_err": maj_err,
                    "shift_loss": shift_loss_tot, "unspl_err": unspl_err,
                    "H_mult": H_mult, "T11": T11_hi, "xmax": layer_xmax[ci], "S2_w": S2_w,
                }
    return best_out


def fmt(cl, res, prefix=""):
    return (f"{prefix}shift={cl.fmt_ceil(res['shift_loss'], 5)} unspl={res['unspl_err']:.3e} "
            f"vA+T11={cl.fmt_ceil(res['vA_tail'], 5)} (T11={cl.fmt_ceil(res['T11'], 5)}) "
            f"H0*Hmult={cl.fmt_ceil(res['H0'] * res['H_mult'], 5)} (Hmult={cl.fmt_ceil(res['H_mult'], 5)}) "
            f"exc={cl.fmt_ceil(res['exc'], 5)} maj={cl.fmt_ceil(res['maj_err'], 5)} "
            f"S2w={res['S2_w']:.4e} xmax={cl.fmt_ceil(res['xmax'], 4)} ci={res['ci']} d*={res['d_sh']}")


# --------------------------------------------------------------------------------------
# Shared setup (identical to upstream main(), with K / L_start as parameters)
# --------------------------------------------------------------------------------------

class Setup:
    pass


def setup(cl, K_cert, L_start, d_list, c_frac=Fraction(101, 800), Q_ex_max=2000, D1=20000,
          L_dyad_hi=76, L_pure=86, L_mid=96, L_tail=140):
    S = Setup()
    S.K = K_cert
    S.L_start = L_start
    S.d_list = d_list
    S.c_frac = c_frac
    S.inv_c = Fraction(1, 1) / c_frac
    S.bad_counts = cl.compute_unsplittable_dp_counts(K_cert)
    S.const = cl.AnalyticConstants(c_bridge=c_frac)
    S.tbl = cl.build_S_ex_and_sing_tables(S.const, Q_ex_max=Q_ex_max, D1=D1)
    N_br_int = ((1 << (K_cert + 1)) - 2) * (1 << 61) + 4 * (10 ** 18)
    S.N_br = Decimal(N_br_int)
    assert Fraction(N_br_int, 1) * c_frac > Fraction(1 << L_start, 1)
    assert Fraction(N_br_int, 1) * c_frac < Fraction(1 << (L_start + 1), 1)
    S.L_dyad_hi = L_dyad_hi
    S.L_pure = L_pure
    S.L_mid = L_mid
    S.L_tail = L_tail
    S.K_chi, S.c_D, S.u_min = cl.certify_K_chi_weil(S.const, cl.floor_ln(cl.floor_div(S.N_br, S.const.a_lap)))
    N_mid_min = cl.frac_floor(S.inv_c * (1 << S.L_mid))
    S.N_mid_min = N_mid_min
    Q0_mid_min = cl.floor_sqrt(cl.floor_sqrt(N_mid_min)).to_integral_value(rounding=ROUND_FLOOR)
    D_arc_mid_min = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(cl.floor_ln(N_mid_min), Decimal(12))))
    S.K_S2_mid = cl.convolved_sup_Sw_Mglob(S.const, S.K_chi, S.c_D, S.u_min, N_mid_min, N_mid_min, Q0_mid_min, D_arc_mid_min, is_tail=True)
    S.C_head_mid_div = cl.bmor_ibp_div_lnY_tail(S.const, cl.floor_ln(cl.floor_div(N_mid_min, S.const.a_lap)), Decimal(3))
    return S


def slab_subcontexts(cl, S, L_s):
    """All config-independent per-sub-slab data (mirrors the upstream main loop)."""
    N_L_lo = max(S.N_br, cl.frac_floor(S.inv_c * (1 << L_s)))
    N_L_hi = cl.frac_ceil(S.inv_c * (1 << (L_s + 1)))
    if N_L_lo >= N_L_hi:
        return []
    Q_ex_cut = 2000 if L_s <= 75 else (500 if L_s < 96 else 255)
    subs = []
    if L_s < S.L_mid:
        Q0_val = cl.floor_mul(Decimal('0.35'), cl.floor_sqrt(cl.floor_sqrt(N_L_lo))).to_integral_value(rounding=ROUND_FLOOR)
        D_arc = Decimal(32) if L_s < S.L_dyad_hi else (Decimal(70) if L_s < S.L_pure else Decimal(200))
        U_q_hi = cl.ceil_div(cl.ceil_mul(S.const.two_pi_hi, D_arc), S.const.a_lap_lo)
        C_head_L = cl.exact_Czero_IBP_paired(S.const, Q0_val, Decimal(3))
        vA_by_d, T11_hi, sing_trunc, fejer3_exc = cl.precompute_L_Sex_bounds_fejer3(
            S.const, S.tbl, L_s, Q0_val, Q0_val, S.K, S.d_list, S.c_frac, Q_ex_cut=Q_ex_cut)
        n_sub = 6 if L_s == 71 else (4 if L_s <= 74 else (2 if L_s < S.L_mid else 1))
        q_ratio = cl.ceil_exp(cl.ceil_div(cl.ceil_ln(cl.ceil_div(N_L_hi, N_L_lo)), Decimal(n_sub)))
        sub_lo = N_L_lo
        for s_idx in range(n_sub):
            sub_hi = N_L_hi if s_idx + 1 == n_sub else min(N_L_hi, cl.ceil_mul(sub_lo, q_ratio))
            c_sub_num = int(cl.ceil_div(Decimal((1 << L_s) * 10000), sub_lo).to_integral_value(rounding=ROUND_CEILING))
            c_sub_frac = min(S.c_frac, Fraction(c_sub_num, 10000))
            C_Sel_sub, z_opt = cl.selberg_C_sin2_finite(S.const, sub_lo, sub_hi, c_sub_frac)
            S2_w = cl.convolved_sup_Sw_Mglob(S.const, S.K_chi, S.c_D, S.u_min, sub_lo, sub_hi, Q0_val, D_arc, is_tail=False)
            maj_all, maj_q1 = cl.major_arc_error_ratio_exact(S.const, sub_lo, Q0_val, U_q_hi, D_arc, C_head_L)
            subs.append(dict(sub_lo=sub_lo, sub_hi=sub_hi, c_frac=c_sub_frac, C_Sel=C_Sel_sub, z_opt=z_opt,
                             S2_w=S2_w, maj_all=maj_all, maj_q1=maj_q1, Q0=Q0_val, D_arc=D_arc,
                             vA_by_d=vA_by_d, T11=T11_hi, sing_trunc=sing_trunc, fejer3_exc=fejer3_exc))
            sub_lo = sub_hi
            if sub_lo >= N_L_hi:
                break
    else:
        C_Sel_slab, z_opt = cl.selberg_C_sin2_finite(S.const, N_L_lo, N_L_hi, S.c_frac)
        Q0_lo = cl.floor_sqrt(cl.floor_sqrt(N_L_lo)).to_integral_value(rounding=ROUND_FLOOR)
        Q0_hi = cl.ceil_sqrt(cl.ceil_sqrt(N_L_hi)).to_integral_value(rounding=ROUND_CEILING)
        lnN_lo_s = cl.floor_ln(N_L_lo)
        lnN_hi_s = cl.ceil_ln(N_L_hi)
        D_arc_lo = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(lnN_lo_s, Decimal(12))))
        D_arc_hi = cl.ceil_mul(Decimal(150), cl.ceil_exp(cl.ceil_div(lnN_hi_s, Decimal(12))))
        U_q_hi = cl.ceil_div(cl.ceil_mul(S.const.two_pi_hi, D_arc_hi), S.const.a_lap_lo)
        C_head_L = cl.ceil_mul(S.C_head_mid_div, lnN_hi_s)
        S2_w = cl.ceil_mul(S.K_S2_mid, cl.ceil_mul(cl.ceil_sqrt(N_L_hi), cl.ceil_mul(lnN_hi_s, lnN_hi_s)))
        maj_all, maj_q1 = cl.major_arc_error_ratio_exact(S.const, N_L_lo, Q0_hi, U_q_hi, D_arc_lo, C_head_L)
        vA_by_d, T11_hi, sing_trunc, fejer3_exc = cl.precompute_L_Sex_bounds_fejer3(
            S.const, S.tbl, L_s, Q0_lo, Q0_hi, S.K, S.d_list, S.c_frac, Q_ex_cut=Q_ex_cut)
        subs.append(dict(sub_lo=N_L_lo, sub_hi=N_L_hi, c_frac=S.c_frac, C_Sel=C_Sel_slab, z_opt=z_opt,
                         S2_w=S2_w, maj_all=maj_all, maj_q1=maj_q1, Q0=Q0_lo, D_arc=D_arc_lo,
                         vA_by_d=vA_by_d, T11=T11_hi, sing_trunc=sing_trunc, fejer3_exc=fejer3_exc))
    return subs


def eval_slab(cl, S, L_s, subs, J_L, dyad_base_fn, tag=""):
    worst = None
    for sc in subs:
        dyad_base = dyad_base_fn(sc) if dyad_base_fn is not None else Decimal(0)
        res = verify_slab_F2safe(
            cl, S.const, J_L, L_s, S.K, S.d_list, S.bad_counts,
            sc["sub_lo"], sc["sub_hi"], sc["Q0"], sc["S2_w"], sc["maj_all"], sc["maj_q1"], dyad_base,
            sc["c_frac"], sc["C_Sel"], sc["vA_by_d"], sc["T11"], sc["sing_trunc"], sc["fejer3_exc"], tag=tag)
        if worst is None or res["margin"] < worst["margin"]:
            worst = res
    return worst


# --------------------------------------------------------------------------------------
# Uniform tail (F2-safe, optional dyadic hole, optional dyadic-arc charge)
# --------------------------------------------------------------------------------------

def verify_tail_F2safe(cl, S, CW_tail, dyad_base, tag=""):
    const = S.const
    K_cert = S.K
    d_list = S.d_list
    c_frac = S.c_frac
    L_tail = S.L_tail
    bad_counts = S.bad_counts
    tbl = S.tbl
    inv_c = S.inv_c
    N_min = cl.frac_floor(inv_c * (1 << L_tail))
    N_top_first = cl.frac_ceil(inv_c * (1 << (L_tail + 1)))
    L_eff_tail = L_tail - 2
    L_eff_d = Decimal(L_eff_tail)
    c_d = cl.frac_ceil(c_frac)
    lnN_lo = cl.floor_ln(N_min)
    lnN_hi_first = cl.ceil_ln(N_top_first)

    C_Sel_tail = cl.selberg_C_sin2_tail(const, N_min, c_frac)
    Q0_min = cl.floor_sqrt(cl.floor_sqrt(N_min)).to_integral_value(rounding=ROUND_FLOOR)
    D_arc_min_lo = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(lnN_lo, Decimal(12))))
    D_arc_min_hi = cl.ceil_mul(Decimal(150), cl.ceil_exp(cl.ceil_div(cl.ceil_ln(N_min), Decimal(12))))
    K_S2_tail = cl.convolved_sup_Sw_Mglob(const, S.K_chi, S.c_D, S.u_min, N_min, N_min, Q0_min, D_arc_min_lo, is_tail=True)
    S2_at_Ltail = cl.ceil_mul(K_S2_tail, cl.ceil_mul(cl.ceil_sqrt(N_top_first), cl.ceil_mul(lnN_hi_first, lnN_hi_first)))
    ln_ratio_sq = cl.ceil_mul(cl.ceil_div(Decimal(L_tail + 4), Decimal(L_tail + 3)), cl.ceil_div(Decimal(L_tail + 4), Decimal(L_tail + 3)))
    s2_step_growth = cl.ceil_mul(const.sqrt2_hi, ln_ratio_sq)

    n_layers = 26
    step_ln = Decimal('0.38')
    ln_S2_tail = cl.ceil_ln(S2_at_Ltail)
    ln_inv_eps_list = [cl.ceil_add(cl.ceil_sub(ln_S2_tail, Decimal('3.5')), cl.ceil_mul(Decimal(s), step_ln)) for s in range(n_layers)]
    eps_list = [cl.ceil_exp(cl.ceil_sub(Decimal(0), v)) for v in ln_inv_eps_list]
    ln_step_cap = cl.ceil_sub(cl.ceil_ln(s2_step_growth), cl.floor_ln(Decimal('0.985')))
    max_growth_step = Decimal(0)

    polys = []
    layer_xmax = []
    prev_c = [Fraction(0)] * 28
    for s in range(n_layers):
        ln_inv_eps = ln_inv_eps_list[s]
        c_fracs = []
        for m in range(28):
            key = m if m <= 14 else 28 - m
            ln_inv_w = cl.ceil_ln(cl.frac_ceil(Fraction(1, 1) / cl.DIR_WEIGHTS_28[m]))
            rhs_ln = cl.ceil_add(ln_inv_eps, ln_inv_w)
            best_c = Decimal(1)
            best_growth = Decimal(1)
            for t, ln_Ccw, lam_hi, ln_lam in CW_tail[key]:
                c1 = cl.ceil_div(cl.ceil_add(ln_Ccw, rhs_ln), cl.floor_mul(t, L_eff_d))
                c2 = cl.ceil_div(cl.ceil_add(ln_lam, ln_step_cap), t)
                cand = c1 if c1 >= c2 else c2
                if cand < best_c:
                    best_c = cand
                    best_growth = cl.ceil_mul(s2_step_growth, cl.ceil_mul(lam_hi, cl.ceil_exp(cl.ceil_sub(Decimal(0), cl.floor_mul(t, cand)))))
            if best_c > Decimal(1):
                best_c = Decimal(1)
            if best_growth > max_growth_step:
                max_growth_step = best_growth
            num_c = int(cl.ceil_mul(best_c, Decimal(100000)).to_integral_value(rounding=ROUND_CEILING))
            if num_c > 100000:
                num_c = 100000
            cf = Fraction(num_c, 100000)
            if cf < prev_c[m]:
                cf = prev_c[m]
            c_fracs.append(cf)
        prev_c = c_fracs
        polys.append(cl.exact_rational_polygon_vertices_28(c_fracs))
        layer_xmax.append(cl.frac_ceil(c_fracs[0]))

    U_q_min_hi = cl.ceil_div(cl.ceil_mul(const.two_pi_hi, D_arc_min_hi), const.a_lap_lo)
    C_head_tail = cl.ceil_mul(cl.bmor_ibp_div_lnY_tail(const, cl.floor_ln(cl.floor_div(N_min, const.a_lap)), Decimal(3)), cl.ceil_ln(N_min))
    maj_all_tail, maj_q1_tail = cl.major_arc_error_ratio_exact(const, N_min, Q0_min, U_q_min_hi, D_arc_min_lo, C_head_tail)

    fejer3_exc_tail = cl.fejer3_corr_excess_ub(const, L_tail)
    shift_const_11 = cl.ceil_div(cl.ceil_mul(Decimal(7), cl.ceil_mul(const.pi2_hi, cl.ceil_mul(c_d, c_d))), Decimal(9))
    delta_1_tail = cl.ceil_div(cl.ceil_mul(Decimal(7), cl.ceil_mul(const.pi_hi, c_d)), cl.floor_mul(Decimal(3), L_eff_d))
    delta_2_tail = cl.ceil_mul(Decimal(2), delta_1_tail)
    delta_3_tail = cl.ceil_mul(Decimal(3), delta_1_tail)
    mass_u12 = cl.ceil_mul(
        Decimal('1.001'),
        cl.ceil_mul(
            cl.frac_ceil(Fraction(4, 3)),
            cl.ceil_sub(cl.frac_ceil(Fraction(2, 3)), cl.floor_mul(Decimal(2), cl.floor_ln(cl.frac_floor(Fraction(4, 3))))),
        ),
    )
    mass_u23 = cl.ceil_mul(Decimal('1.15'), cl.ceil_div(Decimal(2), cl.floor_mul(Decimal(135), const.pi2_lo)))
    tail_mass_u3 = cl.ceil_add(cl.ceil_mul(Decimal('1.15'), cl.ceil_div(Decimal(1), cl.floor_mul(Decimal(720), const.pi2_lo))), Decimal('1e-30'))

    sum_A11_tail_lo = Decimal(0)
    sum_shift_Sstar_tail = Decimal(0)
    vA_Sstar_by_d = {d_sh: Decimal(0) for d_sh in d_list}
    for q, ep, ph, c_list, per_pairs in tbl["S_star_per_data"]:
        a11_q_frac = Fraction(sum(c_list), ep * ph * ph)
        s_a11_lo = cl.floor_sqrt(cl.frac_floor(a11_q_frac))
        rem_q = cl.ceil_div(cl.ceil_mul(cl.frac_ceil(Fraction(8, 5)), Decimal(ep // 2)), L_eff_d)
        mink_loss = cl.ceil_div(rem_q, cl.floor_sqrt(Decimal(ph)))
        s_L_lo = max(Decimal(0), cl.floor_sub(s_a11_lo, mink_loss))
        a11_L_hneq0_lo = cl.floor_sub(cl.floor_mul(s_L_lo, s_L_lo), cl.ceil_div(Decimal(1), cl.floor_mul(Decimal(ph), L_eff_d)))
        sum_A11_tail_lo = cl.floor_add(sum_A11_tail_lo, a11_L_hneq0_lo)
        avg_abs_c = cl.ceil_mul(
            cl.ceil_div(Decimal(L_eff_tail + ep + 1), L_eff_d),
            cl.ceil_div(Decimal(sum(abs(x) for x in c_list)), Decimal(ep)),
        )
        sum_shift_Sstar_tail = cl.ceil_add(
            sum_shift_Sstar_tail,
            cl.ceil_div(cl.ceil_mul(shift_const_11, avg_abs_c), cl.floor_mul(L_eff_d, Decimal(ph * ph))),
        )
        inv_45 = cl.frac_ceil(Fraction(5, 4))
        for d_sh in d_list:
            p_exp = K_cert - d_sh
            s1 = s2 = s3 = Decimal(0)
            for z0_hi, za_hi in per_pairs:
                for dd, tagg in ((delta_1_tail, 1), (delta_2_tail, 2), (delta_3_tail, 3)):
                    tot_d = cl.ceil_add(rem_q, dd)
                    r0 = min(Decimal(1), cl.ceil_add(z0_hi, tot_d))
                    ra = min(Decimal(1), cl.ceil_mul(cl.ceil_add(za_hi, tot_d), inv_45))
                    with localcontext() as ctx:
                        ctx.prec = 32
                        ctx.rounding = ROUND_CEILING
                        pv = (r0 ** p_exp) * (ra ** d_sh)
                    if tagg == 1:
                        s1 = cl.ceil_add(s1, cl.ceil_mul(Decimal(2), pv))
                    elif tagg == 2:
                        s2 = cl.ceil_add(s2, cl.ceil_mul(Decimal(2), pv))
                    else:
                        s3 = cl.ceil_add(s3, cl.ceil_mul(Decimal(2), pv))
            q_tot = cl.ceil_add(s1, cl.ceil_add(cl.ceil_mul(mass_u12, s2), cl.ceil_add(cl.ceil_mul(mass_u23, s3), cl.ceil_mul(tail_mass_u3, Decimal(ph)))))
            vA_Sstar_by_d[d_sh] = cl.ceil_add(vA_Sstar_by_d[d_sh], cl.ceil_div(q_tot, Decimal(ph * ph)))

    lnN_over_Leff_tail = cl.ceil_mul(const.ln2_hi, cl.ceil_div(Decimal(L_tail + 4), L_eff_d))
    h0_tail_hi = cl.ceil_mul(
        const.C_odd_qphi_hi,
        cl.ceil_add(cl.ceil_div(lnN_over_Leff_tail, Decimal(8)), cl.ceil_div(Decimal(1), L_eff_d)),
    )
    sing_trunc_tail = tbl["sing_tail_D1"]
    for d, ep_d, ph_d in tbl["d_list_D1"]:
        sing_trunc_tail = cl.ceil_add(sing_trunc_tail, cl.ceil_div(const.odd_tail(cl.floor_div(Q0_min, Decimal(d))), Decimal(ep_d * ph_d)))
    shift_q1_tail = cl.ceil_div(shift_const_11, L_eff_d)
    corr_tot_tail = cl.ceil_add(fejer3_exc_tail, cl.ceil_mul(const.odd_tot_ub, fejer3_exc_tail))
    T11_tail_hi = cl.ceil_add(
        h0_tail_hi,
        cl.ceil_add(
            cl.ceil_sub(cl.ceil_sub(const.C0_R0_hi, Decimal(1)), sum_A11_tail_lo),
            cl.ceil_add(shift_q1_tail, cl.ceil_add(sum_shift_Sstar_tail, cl.ceil_add(sing_trunc_tail, corr_tot_tail))),
        ),
    )
    pnt_rel_tail = cl.ceil_div(cl.ceil_mul(Decimal(2), cl.ceil_mul(lnN_hi_first, lnN_hi_first)), cl.floor_mul(const.pi_lo, cl.floor_sqrt(N_min)))
    diag_excess_tail = cl.ceil_add(
        cl.ceil_mul(cl.frac_ceil(Fraction(3, 8)), lnN_over_Leff_tail),
        cl.ceil_mul(pnt_rel_tail, cl.ceil_div(lnN_over_Leff_tail, Decimal(2))),
    )
    H_mult_tail = cl.ceil_add(
        cl.ceil_mul(cl.ceil_sub(C_Sel_tail, Decimal(1)), cl.ceil_add(const.C0_R0_hi, fejer3_exc_tail)),
        cl.ceil_add(diag_excess_tail, cl.ceil_add(sing_trunc_tail, cl.ceil_mul(const.odd_tot_ub, fejer3_exc_tail))),
    )

    best_tail = None
    for d_sh in d_list:
        shift_loss_tail = cl.fejer3_shift_loss_ub(const, K_cert, d_sh, L_eff_tail, c_frac)
        unspl_tail = cl.unsplittable_err_bound(K_cert, d_sh, L_eff_tail, lnN_over_Leff_tail, bad_counts)
        vA_Sstar = vA_Sstar_by_d[d_sh]
        layer_H = []
        layer_R2 = []
        for li, verts in enumerate(polys):
            H_s, R2_s = polygon_max_Q_and_R2_F2safe(cl, verts, K_cert, d_sh, n_sub=24, tag=f"{tag} TAIL d={d_sh} layer={li}")
            layer_H.append(H_s)
            layer_R2.append(R2_s)
        for ci in range(0, 12):
            H0 = layer_H[ci]
            E_env = [Decimal(0)] * (n_layers + 1)
            for s in range(ci + 1, n_layers):
                diff_h = cl.ceil_sub(layer_H[s], H0)
                cand_e = cl.ceil_mul(layer_R2[s], diff_h) if diff_h > 0 else Decimal(0)
                E_env[s] = cand_e if cand_e >= E_env[s - 1] else E_env[s - 1]
            top_e = max(Decimal(0), cl.ceil_sub(Decimal(1), H0))
            E_env[n_layers] = top_e if top_e >= E_env[n_layers - 1] else E_env[n_layers - 1]
            exc_mass = cl.ceil_mul(E_env[ci + 1], eps_list[ci])
            for s in range(ci + 1, n_layers):
                dE = cl.ceil_sub(E_env[s + 1], E_env[s])
                if dE > 0:
                    exc_mass = cl.ceil_add(exc_mass, cl.ceil_mul(dE, eps_list[s]))
            exc_tail = cl.ceil_mul(S2_at_Ltail, exc_mass)
            total_vA_tail = cl.ceil_add(vA_Sstar, T11_tail_hi)
            maj_err_tail = cl.ceil_add(cl.ceil_add(maj_all_tail, cl.ceil_mul(H0, maj_q1_tail)), dyad_base)
            rhs_tail = cl.ceil_add(
                cl.ceil_add(shift_loss_tail, unspl_tail),
                cl.ceil_add(total_vA_tail, cl.ceil_add(cl.ceil_mul(H0, H_mult_tail), cl.ceil_add(exc_tail, maj_err_tail))),
            )
            margin_tail = cl.floor_sub(Decimal(1), rhs_tail)
            if best_tail is None or margin_tail > best_tail["margin"]:
                best_tail = {
                    "L_tail": L_tail, "d_sh": d_sh, "ci": ci,
                    "C_Sel_tail": C_Sel_tail, "K_S2_tail": K_S2_tail,
                    "growth_step": max_growth_step, "H0": H0, "xmax": layer_xmax[ci],
                    "exc_tail": exc_tail, "vA_tail": total_vA_tail, "T11_tail": T11_tail_hi,
                    "maj_err_tail": maj_err_tail, "shift_loss": shift_loss_tail,
                    "unspl_err": unspl_tail, "lhs": Decimal(1), "rhs": rhs_tail, "margin": margin_tail,
                    "H_mult": H_mult_tail, "dyad_base": dyad_base,
                }
    return best_tail


# --------------------------------------------------------------------------------------
# Modes
# --------------------------------------------------------------------------------------

def f2_report():
    print(f"[F2-AUDIT] polygon containment assertions: {F2_STATS['calls']} calls, "
          f"max vertex |z|^2 = {float(F2_STATS['max_r2']):.10f}, "
          f"max vertex |(z-1/5)/(4/5)|^2 = {float(F2_STATS['max_ra']):.10f}, "
          f"violations = {F2_STATS['violations']}")


def mode_baseline(cl, args):
    S = setup(cl, args.K, args.L_start, tuple(args.d_list), L_dyad_hi=args.L_dyad_hi, L_pure=args.L_pure,
              L_mid=args.L_mid, L_tail=args.L_tail)
    const = S.const
    print(f"=== Wave 6A baseline: K = {S.K}, L_start = {S.L_start}, d_list = {S.d_list}, F2 assertions ON ===")
    print(f"  N_br({S.K}) = {S.N_br:.6e}; K_chi <= {cl.fmt_ceil(S.K_chi, 4)}; K_S2_mid <= {cl.fmt_ceil(S.K_S2_mid, 3)}")
    J_dyad_lo, _, _ = cl.build_fejer3_transfer_sweep_int(const, B=12, L_min=S.L_start, L_pure=S.L_dyad_hi,
                                                         L_tail=S.L_dyad_hi + 2, K0_dyad=args.K0_lo, M_run_dyad=args.M_lo)
    J_dyad_hi, J_pure, CW_tail = cl.build_fejer3_transfer_sweep_int(
        const, B=12, L_min=S.L_dyad_hi, L_pure=S.L_pure, L_tail=S.L_tail, K0_dyad=args.K0_hi, M_run_dyad=args.M_hi)
    J_dyad = {**J_dyad_lo, **J_dyad_hi}
    print(f"  automaton: M_dyad({args.K0_lo},{args.M_lo}) on L in [{S.L_start},{S.L_dyad_hi - 1}], "
          f"M_dyad({args.K0_hi},{args.M_hi}) on L in [{S.L_dyad_hi},{S.L_pure - 1}], pure on [{S.L_pure},{S.L_tail - 1}], CW tail L >= {S.L_tail}")
    # cross-check: our hole DP must reproduce the upstream dyadic DP exactly
    J_chk = hole_transfer_sweep(cl, const, 12, S.L_start, S.L_start, args.K0_lo, args.M_lo)
    same = all(abs(float(a[1]) - float(b[1])) < 1e-9 for a, b in zip(J_chk[S.L_start][0], J_dyad_lo[S.L_start][0]))
    print(f"  [CHECK] hole_transfer_sweep == upstream dyadic DP at L={S.L_start} (key 0): {same}")
    J_chk0 = hole_transfer_sweep(cl, const, 12, S.L_start, S.L_start, 0, args.M_lo)
    print(f"  [CHECK] hole DP with K0=0 (nothing stripped) vs pure MGF at L={S.L_start}, key 0: "
          + " ".join(f"t={float(ta):.2f}:{float(a):.3f}/{float(b):.3f}"
                     for (ta, a), (_, b) in zip(J_chk0[S.L_start][0], J_pure[min(J_pure)][0])))

    worst_all = None
    rows = []
    L_range = range(S.L_start, S.L_tail) if not args.L_list else [int(x) for x in args.L_list.split(",")]
    for L_s in L_range:
        subs = slab_subcontexts(cl, S, L_s)
        if not subs:
            continue
        J_use = J_dyad[L_s] if L_s < S.L_pure else J_pure[L_s]
        K0_use, M_use = (args.K0_lo, args.M_lo) if L_s < S.L_dyad_hi else (args.K0_hi, args.M_hi)

        def dyad_fn(sc, L_s=L_s, K0_use=K0_use, M_use=M_use):
            return cl.dyad_arc_error_ratio_exact(const, sc["sub_lo"], sc["sub_hi"], K0_use, M_use, sc["D_arc"]) if L_s < S.L_pure else Decimal(0)

        res = eval_slab(cl, S, L_s, subs, J_use, dyad_fn, tag="base")
        rows.append((L_s, res))
        if worst_all is None or res["margin"] < worst_all[1]["margin"]:
            worst_all = (L_s, res)
        print(f"  L={L_s:3d}: C_Sel<={cl.fmt_ceil(subs[0]['C_Sel'], 3)} H0<={cl.fmt_ceil(res['H0'], 5)} "
              f"xmax<={cl.fmt_ceil(res['xmax'], 4)} rhs<={cl.fmt_ceil(res['rhs'], 4)} margin>={cl.fmt_floor(res['margin'], 4)}")
        print("      " + fmt(cl, res))
        sys.stdout.flush()
    print(f"  WORST finite slab: L={worst_all[0]}, margin >= {cl.fmt_floor(worst_all[1]['margin'], 4)}")
    tail = verify_tail_F2safe(cl, S, CW_tail, Decimal(0), tag="base")
    print(f"  TAIL L>={S.L_tail}: C_Sel<={cl.fmt_ceil(tail['C_Sel_tail'], 4)} K_S2<={cl.fmt_ceil(tail['K_S2_tail'], 3)} "
          f"xmax<={cl.fmt_ceil(tail['xmax'], 4)} H0<={cl.fmt_ceil(tail['H0'], 5)} rhs<={cl.fmt_ceil(tail['rhs'], 4)} "
          f"margin>={cl.fmt_floor(tail['margin'], 4)} growth<={cl.fmt_ceil(tail['growth_step'], 6)} d*={tail['d_sh']}")
    f2_report()
    return rows, tail


def mode_sweep(cl, args):
    S = setup(cl, args.K, args.L_start, tuple(args.d_list), L_dyad_hi=args.L_dyad_hi, L_pure=args.L_pure,
              L_mid=args.L_mid, L_tail=args.L_tail)
    const = S.const
    L_s = args.sweep_L
    print(f"=== Wave 6A (K0, M) sweep at L = {L_s}, K = {S.K} ===")
    subs = slab_subcontexts(cl, S, L_s)
    print(f"  {len(subs)} sub-slab(s); S2_w = {subs[0]['S2_w']:.4e}; D_arc = {subs[0]['D_arc']}")
    configs = []
    for K0 in args.sweep_K0:
        for M in args.sweep_M:
            configs.append((K0, M))
    results = []
    for K0, M in configs:
        try:
            J = hole_transfer_sweep(cl, const, 12, L_s, L_s, K0, M)
        except AssertionError as e:
            print(f"  K0={K0:3d} M={M:3d}: SKIPPED ({e})")
            continue

        def dyad_fn(sc, K0=K0, M=M):
            return cl.dyad_arc_error_ratio_exact(const, sc["sub_lo"], sc["sub_hi"], K0, M, sc["D_arc"])

        dy0 = dyad_fn(subs[0])
        res = eval_slab(cl, S, L_s, subs, J[L_s], dyad_fn, tag=f"K0={K0},M={M}")
        results.append((K0, M, dy0, res))
        print(f"  K0={K0:3d} M={M:3d}: lnJ(t=1.45,key0)={float(J[L_s][0][2][1]):8.3f} dyad_err={dy0:.4e} "
              f"xmax<={cl.fmt_ceil(res['xmax'], 4)} H0<={cl.fmt_ceil(res['H0'], 5)} rhs<={cl.fmt_ceil(res['rhs'], 4)} "
              f"margin>={cl.fmt_floor(res['margin'], 4)} d*={res['d_sh']} ci={res['ci']}")
        sys.stdout.flush()
    if results:
        best = max(results, key=lambda x: x[3]["margin"])
        print(f"  BEST: K0={best[0]} M={best[1]} margin >= {cl.fmt_floor(best[3]['margin'], 4)} (dyad_err={best[2]:.4e})")
    f2_report()
    return results


def mode_tailhole(cl, args):
    S = setup(cl, args.K, args.L_start, tuple(args.d_list), L_dyad_hi=args.L_dyad_hi, L_pure=args.L_pure,
              L_mid=args.L_mid, L_tail=args.L_tail)
    const = S.const
    print(f"=== Wave 6A dyadic-hole uniform tail (L >= {S.L_tail}), K = {S.K} ===")
    N_min = cl.frac_floor(S.inv_c * (1 << S.L_tail))
    D_arc_min_lo = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(cl.floor_ln(N_min), Decimal(12))))
    _, _, CW_up = cl.build_fejer3_transfer_sweep_int(const, B=12, L_min=S.L_tail, L_pure=S.L_tail, L_tail=S.L_tail,
                                                     K0_dyad=0, M_run_dyad=35)
    CW_mine = cw_hole_tail(cl, const, 12, S.L_tail, 0, 35, pure=True)
    print("  [CHECK] pure CW: upstream(backward) vs ours(forward), key 0:")
    for (t, a, la, _), (_, b, lb, _) in zip(CW_up[0], CW_mine[0]):
        print(f"     t={float(t):4.2f}: lnC_up={float(a):9.3f} lnC_fwd={float(b):9.3f} | lam_up={float(la):8.4f} lam_fwd={float(lb):8.4f}")
    tail0 = verify_tail_F2safe(cl, S, CW_up, Decimal(0), tag="up")
    print(f"  TAIL (upstream pure CW): xmax<={cl.fmt_ceil(tail0['xmax'], 4)} H0<={cl.fmt_ceil(tail0['H0'], 5)} "
          f"rhs<={cl.fmt_ceil(tail0['rhs'], 4)} margin>={cl.fmt_floor(tail0['margin'], 4)}")
    for K0, M in args.tail_configs:
        CW = cw_hole_tail(cl, const, 12, S.L_tail, K0, M)
        dy = cl.dyad_arc_error_ratio_exact(const, N_min, N_min, K0, M, D_arc_min_lo)
        tail = verify_tail_F2safe(cl, S, CW, dy, tag=f"hole K0={K0} M={M}")
        # the uniform tail needs the dyadic-arc charge for ALL N >= N_min: is it monotone in N?
        grow = []
        for k in (10, 20, 40):
            Nk = cl.frac_floor(S.inv_c * (1 << (S.L_tail + k)))
            Dk = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(cl.floor_ln(Nk), Decimal(12))))
            grow.append(float(cl.dyad_arc_error_ratio_exact(const, Nk, Nk, K0, M, Dk)))
        print(f"  HOLE K0={K0:3d} M={M:3d}: lnC(t=1.1)={float(CW[0][1][1]):8.3f} lam={float(CW[0][1][2]):8.4f} "
              f"dyad_err@N_min={dy:.4e} -> xmax<={cl.fmt_ceil(tail['xmax'], 4)} H0<={cl.fmt_ceil(tail['H0'], 5)} "
              f"rhs<={cl.fmt_ceil(tail['rhs'], 4)} margin>={cl.fmt_floor(tail['margin'], 4)}")
        print(f"      dyad_err growth with N (L={S.L_tail}, +10, +20, +40): " + " ".join(f"{g:.4e}" for g in grow)
              + ("   => NOT monotone decreasing: uniform tail INVALID" if grow[-1] > float(dy) else "   => monotone"))
        sys.stdout.flush()
    f2_report()


def mode_dyadmono(cl, args):
    S = setup(cl, args.K, args.L_start, tuple(args.d_list), L_dyad_hi=args.L_dyad_hi, L_pure=args.L_pure,
              L_mid=args.L_mid, L_tail=args.L_tail)
    const = S.const
    print("=== Dyadic-arc L^2 error ratio vs. N (monotonicity audit) ===")
    print("  L      N_lo            " + "  ".join(f"(K0={K0},M={M})" for K0, M in args.tail_configs))
    for L in args.mono_L:
        N_lo = cl.frac_floor(S.inv_c * (1 << L))
        D_arc = cl.floor_mul(Decimal(150), cl.floor_exp(cl.floor_div(cl.floor_ln(N_lo), Decimal(12))))
        vals = []
        for K0, M in args.tail_configs:
            vals.append(float(cl.dyad_arc_error_ratio_exact(const, N_lo, N_lo, K0, M, D_arc)))
        print(f"  {L:3d}  {N_lo:.3e}  " + "  ".join(f"{v:12.4e}" for v in vals))


def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--mode", required=True, choices=["baseline", "sweep", "tailhole", "dyadmono"])
    ap.add_argument("--K", type=int, default=11)
    ap.add_argument("--L-start", type=int, default=70)
    ap.add_argument("--d-list", default="5,6,7,8")
    ap.add_argument("--L-dyad-hi", type=int, default=76)
    ap.add_argument("--L-pure", type=int, default=86)
    ap.add_argument("--L-mid", type=int, default=96)
    ap.add_argument("--L-tail", type=int, default=140)
    ap.add_argument("--K0-lo", type=int, default=36)
    ap.add_argument("--M-lo", type=int, default=35)
    ap.add_argument("--K0-hi", type=int, default=35)
    ap.add_argument("--M-hi", type=int, default=40)
    ap.add_argument("--sweep-L", type=int, default=70)
    ap.add_argument("--sweep-K0", default="0,20,36,46,56,70")
    ap.add_argument("--sweep-M", default="35")
    ap.add_argument("--tail-configs", default="0,52;60,52;90,48")
    ap.add_argument("--mono-L", default="140,150,160,180,200")
    ap.add_argument("--L-list", default=None)
    ap.add_argument("--out", default=None)
    return ap.parse_args()


def main():
    args = parse_args()
    args.d_list = [int(x) for x in args.d_list.split(",")]
    args.sweep_K0 = [int(x) for x in args.sweep_K0.split(",")]
    args.sweep_M = [int(x) for x in args.sweep_M.split(",")]
    args.tail_configs = [tuple(int(v) for v in c.split(",")) for c in args.tail_configs.split(";") if c]
    args.mono_L = [int(x) for x in args.mono_L.split(",")]
    if args.out:
        sys.stdout = open(args.out, "w", encoding="utf-8", newline="\n")
    cl = load_upstream(args.src)
    try:
        if args.mode == "baseline":
            mode_baseline(cl, args)
        elif args.mode == "sweep":
            mode_sweep(cl, args)
        elif args.mode == "tailhole":
            mode_tailhole(cl, args)
        elif args.mode == "dyadmono":
            mode_dyadmono(cl, args)
    finally:
        if args.out:
            sys.stdout.flush()
            sys.stdout.close()


if __name__ == "__main__":
    main()
