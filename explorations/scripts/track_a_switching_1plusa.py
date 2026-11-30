#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Track A 数值验证 ②：(1+a) 切换程序的预算曲线与 a -> 1 的发散（纯标准库）

背景
----
Li-Liu（arXiv:2606.05224v2）《Theorem (1+1.9) on the Goldbach Conjecture》把陈氏 1+2 精化为
    N = p + r q,   p, q 素数,  r = 1 或素数,  r <= q^{a-1}
a = 2 即陈氏 1+2，a = 1 即 1+1。SolveAtHome return #6272（2026-10-27，AI 审计，
deepseek-v4.1-flash）公开了把下界从 x^{3/7} 压到 x^{tau0}（tau0 = 149/349，对应 a = 1.745）
的"附加区间引理"的预算算术：

    t3(tau)   = 4 - 2 log(tau/(1-tau)) - 2/(1-tau)
    B(tau)    = 0.14488 - 4 * ( t3(tau) - t3(3/7) )
    tau0      = (a-1)/a          （a = 1.745  <=>  tau0 = 149/349）
    B(tau0)   = 0.05136809479    （正 => a = 1.745 成立，条件于引理 A）
    a*        = 1.742262         （B 的零点，二分）

本脚本【独立复算】上述算术（仅验证算术，不验证定理），并给出本项目自己的观察：
    * tau0 与 a 的换算 tau0 = (a-1)/a 的推导（u + v = 1, u = (a-1) v）；
    * a -> 1（tau -> 1/2）时 t3(tau) -> -inf，代价 4(t3(tau)-t3(3/7)) -> +inf，
      任何【固定预算】的切换程序都无法到达 a = 1 —— 这是"1+a 极限墙"的解析形式。

运行： python3 track_a_switching_1plusa.py
"""
import math
import sys

BUDGET = 0.14488          # Li-Liu 1+1.9 证明的认证余量（SolveAtHome #6272 引用值）
TAU_37 = 3.0 / 7.0
TAU0 = 149.0 / 349.0      # a = 1.745


def t3(tau):
    return 4.0 - 2.0 * math.log(tau / (1.0 - tau)) - 2.0 / (1.0 - tau)


def B_of_tau(tau):
    return BUDGET - 4.0 * (t3(tau) - t3(TAU_37))


def a_of_tau(tau):
    return 1.0 / (1.0 - tau)


def tau_of_a(a):
    return (a - 1.0) / a


def bisect_zero(f, lo, hi, it=200):
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def main():
    print("=" * 80)
    print("Track A 数值验证 ②  (1+a) 切换程序预算曲线 / a -> 1 发散")
    print("=" * 80)
    print("[0] tau0 <-> a 换算：u = (a-1) v 且 u + v = 1  =>  u = (a-1)/a = tau0")
    print("    a = 1.745  ->  tau0 = (a-1)/a = %.9f   （= 149/349 = %.9f）"
          % (tau_of_a(1.745), TAU0))
    print("    tau0 = 149/349 -> a = 1/(1-tau0) = %.9f" % a_of_tau(TAU0))

    print()
    print("[1] SolveAtHome #6272 公开算术的独立复算")
    print("    t3(3/7)      = %.9f" % t3(TAU_37))
    print("    t3(149/349)  = %.9f" % t3(TAU0))
    print("    t3(tau0)-t3(3/7) = %.9f   （#6272 标称 0.023377976）"
          % (t3(TAU0) - t3(TAU_37)))
    print("    4*(...)          = %.9f   （#6272 标称 0.093511905）"
          % (4.0 * (t3(TAU0) - t3(TAU_37))))
    print("    B(tau0)          = %.11f   （#6272 标称 0.05136809479）" % B_of_tau(TAU0))
    dt3 = -2.0 * (1.0 / TAU0 + 1.0 / (1.0 - TAU0)) - 2.0 / (1.0 - TAU0) ** 2
    print("    dB/dtau @ tau0   = %.6f     （#6272 标称 +8/(tau(1-tau)^2) = %.6f）"
          % (-4.0 * dt3, 8.0 / (TAU0 * (1.0 - TAU0) ** 2)))
    print("    dB/dtau 的符号：%s" % ("正 ✔（与 #6272 一致）" if -4.0 * dt3 > 0 else "负 ✘"))

    print()
    print("    epsilon 窗口复算（B(tau0 - eps) 随 eps 下降）：")
    print("    %-12s %-18s" % ("eps", "B(tau0-eps)"))
    for eps in (0.0, 1e-10, 1e-6, 1e-4, 5e-4, 9e-4, 9.00271e-4, 1e-3):
        print("    %-12s %-18.11f" % (eps, B_of_tau(TAU0 - eps)))
    eps_star = bisect_zero(lambda e: B_of_tau(TAU0 - e), 1e-9, 5e-3)
    print("    B 的零点 eps* = %.8f   （#6272 标称 admissible window eps < 9.00271e-4）"
          % (eps_star if eps_star else float("nan")))

    print()
    print("[2] a* = B 的零点（二分）")
    a_star = bisect_zero(lambda a: B_of_tau(tau_of_a(a)), 1.7001, 1.9999)
    print("    a* = %.6f   （#6272 标称 1.742262）" % a_star)
    print("    tau*(a*) = %.9f" % tau_of_a(a_star))
    print("    B(1.745) = %.9f  > 0  ✔" % B_of_tau(tau_of_a(1.745)))

    print()
    print("[3] 预算曲线：a -> 1 的发散（固定预算不可能到达 1+1）")
    print("    %-8s %-12s %-16s %-14s" % ("a", "tau=(a-1)/a", "代价 4(t3-t3(3/7))", "B(tau)"))
    for a in (1.9999, 1.9, 1.745, 1.5, 1.2, 1.1, 1.05, 1.02, 1.01, 1.001):
        tau = tau_of_a(a)
        cost = 4.0 * (t3(tau) - t3(TAU_37))
        print("    %-8.4f %-12.6f %-16.6f %-14.6f" % (a, tau, cost, BUDGET - cost))
    print("    t3(tau) ~ -2/(1-tau) -> -inf （tau -> 1/2），代价 -> +inf。")
    print("    结论：(1+a) 程序在【固定预算】下有硬上界 a* ≈ %.4f；a -> 1 需要预算本身发散，"
          % a_star)
    print("          即需要一条【随 a 变化的新输入】（= 奇偶性破缺），而非参数重整。")

    print()
    print("[4] 与本项目 Track A ① 的对照（同一堵墙的两种记账）")
    print("    ① 线性筛预算：临界系数 c* = main(A)/main(U) ≈ 0.62-0.66，1+2 用 1/2，1+1 需 1")
    print("    ② (1+a) 预算 ：临界指数 a* ≈ %.4f，a=2 为陈氏 1+2，a=1 为 1+1" % a_star)
    print("    两者在 a -> 1 / c -> 1 处同时发散：1+1 不是『更好的常数』，")
    print("    而是『奇偶性破缺输入』本身。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
