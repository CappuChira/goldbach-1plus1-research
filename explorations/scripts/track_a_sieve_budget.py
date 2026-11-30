#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Track A 数值验证 ①：线性筛预算与 "1/2 -> 1" 临界系数（纯标准库，无第三方依赖）

背景
----
Visio-Vanitas `buchstab-switching` k2 的陈氏切换认证不等式（论文 §Chen Switching Balance）：

    A_N(z) - (1/2) U_N(z,y) - (1/2) B_N(z,y) - S_sq(N,z,y) > 0

    A_N(z)   : W-加权平移素数 N-p 中被 P_N(z) 筛剩者（线性筛【下界】，s_A = log D_A / log z）
    U_N(z,y) : sum_{z<=q<y} A_{N,q}(z)        （"中素数"上界和，线性筛【上界】，s_q=(log D_U-log q)/log z）
    B_N(z,y) : 切换后的三重素数和（z <= p1 < y <= p2 <= p3）

在"理想线性筛"模型下（量纲 1；水平 D = N^{1/2}，即 GRH/Bombieri-Vinogradov 上限）：

    main(A) = f(s_A) * X * V(z),           s_A = (1/2)/alpha,   alpha = log z / log N
    main(U) = X * V(z) * int_alpha^{1/3} F((1/2-u)/alpha) du/u

要认证 1+1，组合权重必须从 1/2 提到 1（每个 Omega>=2 的幸存元必须被惩罚 >= 1 次）。
临界系数  c*(alpha) = main(A) / main(U)。

线性筛函数（F, f）采用仓库 `BuchstabSwitching/Sieve/BuchstabFunctions/DelayEquation.lean`
中 `buchstabPairAux` 的【耦合】递推（c = 2 e^gamma 为规范常数）：

    F(s) = c/s,  f(s) = 0                                   (0 < s <= 2)
    s*F(s) = k*F(k) + int_k^s f(t-1) dt                    (s in (k, k+1], k >= 2)
    s*f(s) = k*f(k) + int_k^s F(t-1) dt

（等价于经典形式：F(s)=2e^g/s 于 [1,3]，sF(s)=2e^g+int_3^s f(t-1)dt；
  f(s)=2e^g log(s-1)/s 于 [2,4]，sf(s)=2e^g log3+int_4^s F(t-1)dt。）

自检：f(3)=2e^g log2/3, f(4)=2e^g log3/4, F(3)=2e^g/3, F(2)=e^g；F(s)>1>f(s), F,f -> 1。

运行： python3 track_a_sieve_budget.py
"""
import math
import sys

C = 2.0 * math.exp(0.5772156649015328606)   # 2 e^gamma

H = 1.0e-4
S_MAX = 14.0
_N = int(round(S_MAX / H))
LAG = int(round(1.0 / H))


def _build_sieve_tables():
    """耦合延迟微分方程的累积梯形求解，返回网格 s_k = k*H 上的 (F, f)。"""
    F = [0.0] * (_N + 1)
    f = [0.0] * (_N + 1)
    for i in range(_N + 1):
        s = i * H
        if s <= 2.0:
            F[i] = C / s if s > 0 else 0.0
            f[i] = 0.0
    k = 2
    i0 = int(round(2.0 / H))
    accF = 0.0   # int_k^s f(t-1) dt
    accf = 0.0   # int_k^s F(t-1) dt
    for i in range(i0 + 1, _N + 1):
        s = i * H
        if s > k + 1.0:
            k += 1
            accF = 0.0
            accf = 0.0
        a_f0 = f[i - 1 - LAG] if (i - 1 - LAG) >= 0 else 0.0
        a_f1 = f[i - LAG] if (i - LAG) >= 0 else 0.0
        a_F0 = F[i - 1 - LAG] if (i - 1 - LAG) >= 0 else 0.0
        a_F1 = F[i - LAG] if (i - LAG) >= 0 else 0.0
        accF += 0.5 * (a_f0 + a_f1) * H
        accf += 0.5 * (a_F0 + a_F1) * H
        ik = int(round(k / H))
        F[i] = (k * F[ik] + accF) / s
        f[i] = (k * f[ik] + accf) / s
    return F, f


def _interp(tab, s):
    if s <= 0.0:
        return 0.0
    x = s / H
    i = int(x)
    if i >= _N:
        return tab[_N]
    w = x - i
    return tab[i] * (1.0 - w) + tab[i + 1] * w


def integrate_mainU(F, alpha, u_hi=1.0 / 3.0, steps=4000, mode="linear"):
    """int_alpha^{u_hi} F((1/2-u)/alpha) du/u。mode='linear' 用真实 F；'perfect' 用 F==1。
    若某处 s_q <= 1（真实线性筛给不出上界）返回 (None, u_break)。"""
    if alpha >= u_hi:
        return 0.0, None
    lo, hi = alpha, u_hi
    u_break = None
    if mode == "linear" and (0.5 - hi) / alpha <= 1.0:
        u_break = 0.5 - alpha
        hi = min(hi, u_break)
    if hi <= lo:
        return None, u_break
    h = (hi - lo) / steps
    tot = 0.0
    for i in range(steps + 1):
        u = lo + i * h
        s = (0.5 - u) / alpha
        if mode == "linear":
            if s <= 1.0:
                return None, u
            val = _interp(F, s) / u
        else:
            val = 1.0 / u
        w = 1.0 if i in (0, steps) else (4.0 if i % 2 else 2.0)
        tot += w * val
    return tot * h / 3.0, u_break


def east_track_budget():
    f_sA = 0.9986
    panel_main = 0.8006
    err_L = 0.00376
    err_U = 0.00640
    coef_log = 0.65
    eps = 1.0e-7
    main_AU = f_sA - panel_main - err_L - coef_log * err_U - eps
    b_num = 0.5595
    vj = 3.665 * 0.4141
    b_ub_half = 0.5 * (b_num / vj + 0.0001)
    c_star = (f_sA - err_L - coef_log * err_U - eps) / (2.0 * panel_main)
    return dict(main_AU=main_AU, b_ub_half=b_ub_half, gap=main_AU - b_ub_half,
                main_U=2.0 * panel_main, c_star=c_star)


def main():
    print("=" * 80)
    print("Track A 数值验证 ①  线性筛预算 / 1+2 -> 1+1 临界系数")
    print("=" * 80)
    F, f = _build_sieve_tables()
    print("[0] 线性筛函数自检（耦合 Buchstab 对，c = 2e^gamma = %.6f）" % C)
    print("    解析值：F(2)=e^g=%.6f  F(3)=2e^g/3=%.6f  f(3)=2e^g log2/3=%.6f  f(4)=2e^g log3/4=%.6f"
          % (C / 2, C / 3, C * math.log(2) / 3, C * math.log(3) / 4))
    print("    %-7s %-12s %-12s" % ("s", "F(s)", "f(s)"))
    for s in (1.5, 2.0, 3.0, 4.0, 5.0, 5.3, 6.0, 8.0, 10.0, 13.0):
        print("    %-7.2f %-12.6f %-12.6f" % (s, _interp(F, s), _interp(f, s)))
    print("    （论文标称 f(s_A) >= 0.9986 @ s_A >= 5.30；本脚本 f(5.30) = %.4f）"
          % _interp(f, 5.30))

    print()
    print("[1] k2 East Track 认证预算复算（论文 §One-Line East Track Closure）")
    b = east_track_budget()
    print("    main(A - 1/2 U)  = 0.9986 - 0.8006 - 0.00376 - 0.65*0.00640 - 1e-7")
    print("                    = %.6f N V(z)        （论文标称 >= 0.1900）" % b["main_AU"])
    print("    main(1/2 B_ub)   = 0.5*(0.5595/(3.665*0.4141) + 0.0001)")
    print("                    = %.6f N V(z)        （论文标称 < 0.185）" % b["b_ub_half"])
    print("    认证余量 gap     = %.6f N V(z)  -> %s"
          % (b["gap"], "为正 ✔" if b["gap"] > 0 else "为负 ✘"))
    print("    main(U) = 2*0.8006 = %.4f N V(z)" % b["main_U"])
    print("    >>> 临界系数 c* = main(A)/main(U) = %.6f" % b["c_star"])
    print("        1+2 用权重 1/2 < c*；1+1 需权重 1 > c*。")
    print("        把 1/2 提到 1 后 A - U 的主项 = %.4f N V(z) < 0。"
          % (b["main_AU"] - 0.5 * b["main_U"]))

    print()
    print("[2] 全参数扫描  alpha = log z / log N（水平 D = N^{1/2}：GRH / Bombieri-Vinogradov 上限）")
    print("    约束：f(s_A)>0 需 s_A = 1/(2 alpha) > 2        (alpha < 1/4)")
    print("          U 区间被上界筛覆盖需 s_q > 1 (u<=1/3)    (alpha <= 1/6)")
    print("    c*        : 真实线性筛（f 与 F 均为 Selberg 最优）")
    print("    c*_perfU  : 【假想】上界筛打破奇偶性（F == 1），下界仍用真实 f")
    print("    c*_perfUF : 【假想】上界与下界均完美（F == f == 1）")
    print("    %-8s %-7s %-9s %-9s %-8s %-10s %-10s" %
          ("alpha", "s_A", "main(A)", "main(U)", "c*", "c*_perfU", "c*_perfUF"))
    rows = []
    for a in [1.0 / 40, 1.0 / 24, 1.0 / 16, 1.0 / 12, 1.0 / 11, 1.0 / 10, 1.0 / 9,
              1.0 / 8, 1.0 / 7, 1.0 / 6.5, 1.0 / 6]:
        sA = 0.5 / a
        mA = _interp(f, sA)
        mU, ubrk = integrate_mainU(F, a, mode="linear")
        mU_p, _ = integrate_mainU(F, a, mode="perfect")
        c = (mA / mU) if mU else float("nan")
        c_pU = (mA / mU_p) if mU_p else float("nan")
        c_pUF = (1.0 / mU_p) if mU_p else float("nan")
        note = "" if ubrk is None else "  [s_q<=1 @ u=%.4f：筛法无上界]" % ubrk
        print("    %-8.5f %-7.3f %-9.6f %-9.6f %-8.4f %-10.4f %-10.4f%s"
              % (a, sA, mA, (mU if mU else float("nan")), c, c_pU, c_pUF, note))
        if mU:
            rows.append((c, a, c_pU, c_pUF))
    best = max(rows)
    best_pU = max(r[2] for r in rows)
    best_pUF = max(r[3] for r in rows)
    print()
    print("    c*_max       = %.4f  (alpha = 1/%.2f)" % (best[0], 1.0 / best[1]))
    print("    c*_perfU_max = %.4f" % best_pU)
    print("    c*_perfUF_max= %.4f" % best_pUF)

    print()
    print("[3] No-Go 判定与奇偶性破缺的精确位置")
    print("    (a) 真实线性筛下 max_alpha c* = %.4f < 1  ⟹  在『线性筛主项 + D<=N^{1/2}』"
          % best[0])
    print("        的筛法锥内，单纯调参【不可能】把陈氏切换的 1/2 权重提到 1。")
    print("    (b) 若上界筛能突破奇偶性（F == 1），则 c*_perfU_max = %.4f %s 1，"
          % (best_pU, ">=" if best_pU >= 1.0 else "<"))
    print("        即：1+1 所需的【唯一】缺失输入，就是对切换序列 A_q 的")
    print("        『打破奇偶性的上界筛』——这正是 Selberg 奇偶性障碍的落点。")
    print("    (c) 模型与论文的一致性（alpha = 1/11, z = N^{1/11}）：")
    mU11, _ = integrate_mainU(F, 1.0 / 11.0)
    print("        模型 main(U) = %.4f   论文认证 main(U) = 1.6012  （相对差 %+.2f%%）"
          % (mU11, 100.0 * (mU11 - 1.6012) / 1.6012))
    print("        模型 main(A) = f(5.5) = %.4f   论文认证 f(s_A) >= 0.9986"
          % _interp(f, 5.5))
    return 0


if __name__ == "__main__":
    sys.exit(main())
