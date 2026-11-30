#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Track A 数值验证 ④：平衡型 Type-II（双线性）和的误差指数账（纯标准库）

对象
----
对固定偶数 N 与 M = N^mu，考察哥德巴赫序列的双线性（Type-II）和

    T(M) = sum_{m ~ M} sum_{n ~ N/M} alpha_m beta_n * Lambda(N - m n)        (|alpha|,|beta| <= 1)

主项约为 N（Lambda 权）。任何"把 1+2 推到 1+1"的筛法/圆法路线都必须在这个【平衡带】
M ~ N^{1/2} 上给出 T(M) 的渐近（即"奇偶性破缺"的解析形式）。

三种【已证】工具给出的误差指数（N -> inf，忽略 log 因子）：

 (1) GRH，逐模绝对值：固定 m 时内层是模 m 的算术级数，GRH 误差 O(m^{1/2} N^{1/2})，
     对 m ~ M 求和得  M^{3/2} N^{1/2} = N^{3mu/2 + 1/2}。
     要求 < N  <=>  mu < 1/3。
 (2) Bombieri-Vinogradov（把内层换成对 n 求和的"大筛式"平均）：
     sum_{n <= N/M} |err_n| << N^{1/2} * (N/M) = N^{3/2 - mu}，要求 < N  <=>  mu > 1/2。
     （对称地，用 m 作模则覆盖 mu < 1/2 —— 但两种用法都恰好避开 mu = 1/2。）
 (3) 大筛 + Cauchy-Schwarz：M^{1/2} (M^2 + N)^{1/2} N^{1/2}，mu <= 1/2 时为 N^{1 + mu/2} > N。

结论（先验文献一致）：GRH + BV 覆盖 mu in (0, 1/3) ∪ (1/2, 1)（及对称区间），
【平衡带 mu in [1/3, 1/2] 无工具覆盖】——这正是 goldbach-work 中
`frontier-type2-dyadic-matrix` (3,3) 格点自述的"筛法奇偶性障碍本源"。

运行： python3 track_a_typeII_barrier.py
"""
import math
import sys


def main():
    print("=" * 80)
    print("Track A 数值验证 ④  平衡型 Type-II 和的误差指数账（GRH / BV / 大筛）")
    print("=" * 80)
    print("    主项 ~ N；误差指数 e 满足 误差 ~ N^e（忽略 log 因子），需要 e < 1")
    print()
    print("    %-8s %-16s %-16s %-16s %-10s" %
          ("mu", "GRH 绝对值", "BV 平均", "大筛+C-S", "可用?"))
    for mu in [0.10, 0.20, 0.30, 1.0 / 3.0 - 0.01, 1.0 / 3.0 + 0.01, 0.40, 0.45,
               0.50, 0.55, 0.60, 2.0 / 3.0 - 0.01, 2.0 / 3.0 + 0.01, 0.80]:
        e_grh = 1.5 * mu + 0.5
        e_bv = 1.5 - mu
        e_ls = (mu / 2.0) + (max(2.0 * mu, 1.0) / 2.0) + 0.5
        ok = (e_grh < 1.0) or (e_bv < 1.0)
        tag = "GRH" if e_grh < 1.0 else ("BV" if e_bv < 1.0 else "——（空缺）")
        print("    %-8.4f %-16.4f %-16.4f %-16.4f %-10s"
              % (mu, e_grh, e_bv, e_ls, tag))
        _ = ok
    print()
    print("    GRH 覆盖 : mu < 1/3           （误差指数 3mu/2 + 1/2 < 1）")
    print("    BV  覆盖 : mu > 1/2           （误差指数 3/2 - mu   < 1）")
    print("    对称性   : 交换 m <-> n 得 mu <-> 1 - mu，故并集为 (0,1/3) ∪ (1/2,1)")
    print("    空缺带   : mu in [1/3, 1/2]   —— 平衡型 M ~ N^{1/2} 正在其中")
    print()
    print("    平衡点 mu = 1/2 的三种指数：")
    print("      GRH 绝对值 : 3/4 + 1/2 = 5/4 > 1   （误差 N^{5/4} >> 主项 N）")
    print("      BV 平均     : 3/2 - 1/2 = 1.0       （恰好等于主项，无余量）")
    print("      大筛 + C-S  : 1/4 + 1/2 + 1/2 = 5/4 > 1")
    print("    ⟹ 在 GRH（乃至 GRH + Bombieri-Vinogradov）下，平衡型 Type-II 和")
    print("      没有【任何】已知工具能给出 o(N) 的误差——这是 1+1 的解析卡点。")
    print()
    print("    与 Track A ① 的关系：")
    print("      ① 的临界系数 c* 记的是【筛法主项】的账（组合权重 1/2 vs 1）；")
    print("      ④ 的空缺带记的是【双线性误差】的账（Type-II 信息）。")
    print("      Ford-Maynard (arXiv:2407.14368) 证明：仅靠 Type-I/II 信息的筛")
    print("      无法保证素数，除非 Type-II 范围足够宽 —— 两笔账是同一堵墙的两面。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
