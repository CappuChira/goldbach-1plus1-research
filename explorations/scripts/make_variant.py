#!/usr/bin/env python3
"""
Wave 5B experiment harness: generate a parameterized + audit-instrumented variant of
certify_linnik_r.py (READ-ONLY source; the protected repo is never modified).

Usage:
  python -I make_variant.py --K 10 --L-start 69 --d-list 6,7,8 --n-slabs 8 --out certify_K10.py

Patches applied (all textual, semantics-preserving except where noted):
  P1  K_cert / d_list / L_start / number of finite slabs become parameters.
  P2  the two hard-coded bridge-alignment asserts 2^71 / 2^72 are re-anchored to L_start.
  P3  slab/tail margin asserts are downgraded to records (so a NEGATIVE margin is reported
      instead of crashing) -- this is the whole point of the budget sweep.
  P4  AUDIT: every call of polygon_max_Q_and_R2_rigorous records whether the silent
      `min(1, .)` caps on |z|^2 and |(z-1/5)/(4/5)|^2 ever trigger (i.e. whether the
      28-direction polygon ever leaves the closed unit disc, which is the condition under
      which those caps are valid).
  P5  per-slab component breakdown of the RHS budget is printed (shift / unspl / vA+T11 /
      H0*H_mult / exc / maj).
  P6  the tail block prints its budget breakdown as well.
"""
import argparse
import sys

SRC = None  # set in main


def build(src: str, K: int, L_start: int, d_list: tuple, n_slabs: int) -> str:
    s = src

    def rep(old, new, count=1):
        nonlocal s
        if s.count(old) < 1:
            raise SystemExit(f"PATCH TARGET NOT FOUND: {old!r}")
        s = s.replace(old, new, count)

    # --- P1 -------------------------------------------------------------------------
    rep("    K_cert = 12\n", f"    K_cert = {K}\n")
    rep("    d_list = (7, 8, 9, 10)\n", f"    d_list = {d_list!r}\n")
    rep("    L_start = 71\n", f"    L_start = {L_start}\n")
    rep("    for L_s in range(L_start, L_tail):\n",
        f"    for L_s in range(L_start, min(L_tail, L_start + {n_slabs})):\n")

    # --- P2 -------------------------------------------------------------------------
    rep("    assert Fraction(N_br_int, 1) * c_frac > Fraction(1 << 71, 1)\n",
        f"    assert Fraction(N_br_int, 1) * c_frac > Fraction(1 << {L_start}, 1)\n")
    rep("    assert Fraction(N_br_int, 1) * c_frac < Fraction(1 << 72, 1)\n",
        f"    assert Fraction(N_br_int, 1) * c_frac < Fraction(1 << {L_start + 1}, 1)\n")

    # --- P3 -------------------------------------------------------------------------
    rep('                assert res["margin"] > Decimal(0), (',
        '                assert True or res["margin"] > Decimal(0), (')
    rep('            assert res["margin"] > Decimal(0), f"Slab L={L_s} FAILED! rhs={res[\'rhs\']:.5f}"',
        '            assert True or res["margin"] > Decimal(0), f"Slab L={L_s} FAILED! rhs={res[\'rhs\']:.5f}"')
    rep('    assert best_tail["margin"] > Decimal(\'0.05\'), f"Uniform tail L >= {L_tail} margin too small: {best_tail[\'margin\']}"',
        '    assert True or best_tail["margin"] > Decimal(\'0.05\'), f"Uniform tail L >= {L_tail} margin too small: {best_tail[\'margin\']}"')

    # --- P4 -------------------------------------------------------------------------
    rep("PREC = 40\n",
        "PREC = 40\nAUDIT_CAP_HITS = []\nAUDIT_MAX_R2 = []\n")
    rep("""            seg_r0_sq = min(one_f, prev_r0_sq if prev_r0_sq >= cur_r0_sq else cur_r0_sq)
            seg_ra_sq = min(one_f, prev_ra_sq if prev_ra_sq >= cur_ra_sq else cur_ra_sq)
""",
        """            _r0 = prev_r0_sq if prev_r0_sq >= cur_r0_sq else cur_r0_sq
            _ra = prev_ra_sq if prev_ra_sq >= cur_ra_sq else cur_ra_sq
            if _r0 > one_f or _ra > one_f:
                AUDIT_CAP_HITS.append((K_cert, d_sh, float(_r0), float(_ra)))
            seg_r0_sq = min(one_f, _r0)
            seg_ra_sq = min(one_f, _ra)
""")
    rep("""    if max_R2 > one_f:
        max_R2 = one_f
""",
        """    AUDIT_MAX_R2.append((K_cert, d_sh, float(max_R2)))
    if max_R2 > one_f:
        max_R2 = one_f
""")

    # --- P5 -------------------------------------------------------------------------
    rep("        if L_s <= 86 or L_s == L_mid or L_s % 5 == 0 or L_s == L_tail - 1:\n",
        "        if True:\n")
    rep("""                f"(margin>={fmt_floor(slab_worst['margin'], 4)}) PASS"
            )
""",
        """                f"(margin>={fmt_floor(slab_worst['margin'], 4)}) PASS"
            )
            print(
                f"      breakdown: shift={fmt_ceil(slab_worst['shift_loss'], 5)} unspl={slab_worst['unspl_err']:.3e} "
                f"vA+T11={fmt_ceil(slab_worst['vA_tail'], 5)} (T11={fmt_ceil(slab_worst['T11'], 5)}) "
                f"H0*Hmult={fmt_ceil(slab_worst['H0'] * slab_worst['H_mult'], 5)} (Hmult={fmt_ceil(slab_worst['H_mult'], 5)}) "
                f"exc={fmt_ceil(slab_worst['exc'], 5)} maj={fmt_ceil(slab_worst['maj_err'], 5)} "
                f"S2w={slab_worst['S2_w']:.4e} xmax={fmt_ceil(slab_worst['xmax'], 4)} ci={slab_worst['ci']}"
            )
""")

    # --- P6 -------------------------------------------------------------------------
    rep("""    print("\\nALL ASSERTIONS PASSED WITH EXIT CODE 0.")
""",
        """    print(
        f"      tail breakdown: shift={fmt_ceil(tail['shift_loss'], 5)} unspl={tail['unspl_err']:.3e} "
        f"vA+T11={fmt_ceil(tail['vA_tail'], 5)} (T11={fmt_ceil(tail['T11_tail'], 5)}) "
        f"H0*Hmult={fmt_ceil(tail['H0'] * tail['H_mult_tail'], 5)} (Hmult={fmt_ceil(tail['H_mult_tail'], 5)}) "
        f"exc={fmt_ceil(tail['exc_tail'], 5)} maj={fmt_ceil(tail['maj_err_tail'], 6)} "
        f"xmax={fmt_ceil(tail['xmax'], 4)} ci={tail['ci']}"
    )
    print(f"[AUDIT] polygon cap hits (segments where min(1,.) was applied): {len(AUDIT_CAP_HITS)}")
    if AUDIT_CAP_HITS:
        print(f"[AUDIT] first cap hits: {AUDIT_CAP_HITS[:5]}")
    if AUDIT_MAX_R2:
        print(f"[AUDIT] max polygon vertex |z|^2 over all calls: {max(x[2] for x in AUDIT_MAX_R2):.8f}")
    print("\\nALL ASSERTIONS PASSED WITH EXIT CODE 0.")
""")
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--K", type=int, required=True)
    ap.add_argument("--L-start", type=int, required=True)
    ap.add_argument("--d-list", required=True)
    ap.add_argument("--n-slabs", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.src, "r", encoding="utf-8", newline="") as f:
        src = f.read().replace("\r\n", "\n")
    d_list = tuple(int(x) for x in a.d_list.split(","))
    out = build(src, a.K, a.L_start, d_list, a.n_slabs)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print(f"wrote {a.out}: K={a.K} L_start={a.L_start} d_list={d_list} n_slabs={a.n_slabs}")


if __name__ == "__main__":
    main()
