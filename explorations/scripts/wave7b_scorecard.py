#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wave 7B 审计记分卡预览图（纯 Pillow，无 matplotlib）。

Usage: python -I wave7b_scorecard.py <out.png>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "wave7b_scorecard.png"
W, H = 1680, 1180
BG = (17, 22, 27)
FG = (244, 241, 234)
GOLD = (229, 169, 60)
GREEN = (63, 185, 80)
RED = (217, 78, 78)
ORANGE = (230, 140, 60)
GREY = (150, 158, 168)
BLUE = (90, 170, 230)


def font(sz, bold=False):
    for p in (("C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"),
              "C:/Windows/Fonts/simhei.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            continue
    return ImageFont.load_default()


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
F_T = font(34, True)
F_H = font(24, True)
F_B = font(19)
F_S = font(16)
F_M = font(17)

d.text((40, 28), "Wave 7B 审计记分卡 · 2026-11-30 · MiniMax-M78 max", font=F_T, fill=FG)
d.text((40, 76), "① goldbach-proofs@47a698f  LinnikSixUnconditional (K=6)    ② goldbach-frontier@5d25f215  29/225 骨架",
       font=F_H, fill=GOLD)

# ---- left panel: K=6
x0, y0 = 40, 124
d.rectangle([x0, y0, x0 + 800, y0 + 690], outline=(60, 68, 78), width=2)
d.text((x0 + 16, y0 + 12), "① K=6 四级审计", font=F_H, fill=BLUE)
rows = [
    ("L1 命题保真", "PASS", GREEN, "= Li–Liu arXiv:2610.15784 定理 1.1 的弱化推论"),
    ("L2 第三方构建", "PASS", GREEN, "本机完整构建 232,073 行：18,281 jobs / 0 error / 0 sorry / 44m37s；仅标准三公理"),
    ("L3 禁用构造", "0 / 232,073 行", GREEN, "16 模块；外部依赖只有 Mathlib"),
    ("L3 GRH / Siegel", "无", GREEN, "GRH 仅作 2 条未被引用定理的假设；无 FrontierNoSiegelZero"),
    ("L3 openai/math", "2,703 行 0 偏差", GREEN, "29 段中 10 段逐行一致（上游 3344da59）"),
    ("L4 多内核", "未执行", GREY, "—"),
]
y = y0 + 56
for k, v, c, note in rows:
    d.text((x0 + 16, y), k, font=F_B, fill=FG)
    d.text((x0 + 250, y), v, font=F_B, fill=c)
    d.text((x0 + 16, y + 26), note, font=F_S, fill=GREY)
    y += 58

d.text((x0 + 16, y + 4), "有限证书层独立重算（从定义重算，不读 Lean 证明体）", font=F_H, fill=BLUE)
y += 44
checks = [
    ("C1 论文 Table 3 A_ii(q)", "err ≤ 5.6e-17", GREEN),
    ("C2 v^T A_* v = 54590609909/2799360000000", "err 1.7e-17", GREEN),
    ("C3 Σ_K binaryGram >= 0.265661292999", "0.265661293027 (+2.8e-11)", GREEN),
    ("C4 Σ_{K\\D} cubicGram ≤ 0.002407966216", "0.002407966173 (+4.3e-11)", GREEN),
    ("C5 A(0)=1, A(-k)=conj A(k)", "1.6e-16", GREEN),
    ("C6 Σ_{k≠0}|A_k| ≤ 1", "0.868583664 (+0.131)", GREEN),
    ("C7 min_s testSignalEnergy >= 2.022698228", "2.022699075 (+8.5e-7)", GREEN),
]
for k, v, c in checks:
    d.text((x0 + 16, y), "+", font=F_M, fill=c)
    d.text((x0 + 40, y), k, font=F_S, fill=FG)
    d.text((x0 + 520, y), v, font=F_S, fill=c)
    y += 28
d.text((x0 + 16, y + 8), "收尾预算 normalized_gap_tight：最坏右端 -0.000167051544 => test-energy >= 1.67e-4 > 1e-4 [OK]",
       font=F_S, fill=GOLD)
d.text((x0 + 16, y + 32), "论文 (58)/(62) 复核：LHS 0.46019978 < 121/256；Lemma 2.1 系数 = 1/128 [OK]",
       font=F_S, fill=GOLD)

# ---- right panel: frontier
x1 = 880
d.rectangle([x1, y0, x1 + 760, y0 + 690], outline=(60, 68, 78), width=2)
d.text((x1 + 16, y0 + 12), "② goldbach-frontier 29/225 骨架", font=F_H, fill=BLUE)
y = y0 + 56
sk = [
    ("命题", "|E(X)| <<_θ X^θ, θ > 29/225 ≈ 0.1289", FG),
    ("筛权", "带标记除数的双槽有符号权：非(素,素)对上逐点 ≤ 0", FG),
    ("证书", "指数向量单纯形上均值 > 0（margin ≤ net）", FG),
    ("矛盾", "大谱 Type-I² 幂节省 => 无 X^a 大小子集", FG),
    ("解析侧", "只需 Eδ>0（Thin）；指数由证书的粗糙截断 t 决定", GOLD),
    ("GRH", "只提供 Re ρ = 1/2 与 |L'/L| << log（最底层 3 处）", FG),
]
for k, v, c in sk:
    d.text((x1 + 16, y), k, font=F_B, fill=GREY)
    d.text((x1 + 110, y), v, font=F_S, fill=c)
    y += 36
y += 8
d.text((x1 + 16, y), "红队", font=F_H, fill=RED)
y += 40
rt = [
    ("29/225 写死两次（theta / exponent）", "CONFIRMED"),
    ("Certificate.range 锁 1/8<t<1/7 → 排除 0.12366", "CONFIRMED"),
    ("level-3 指数在 Lean 中无任何陈述", "CONFIRMED"),
    ("481 个 release-lib 模块不在仓内", "CONFIRMED"),
    ("「LP 证书」实为单个见证原值核验（无对偶）", "SUSPECTED"),
    ("承重输入 typeI2Grid（三变量 Type-I²）待逐行读", "SUSPECTED"),
]
for k, v in rt:
    c = RED if v == "CONFIRMED" else ORANGE
    d.text((x1 + 16, y), "▲", font=F_S, fill=c)
    d.text((x1 + 44, y), k, font=F_S, fill=FG)
    d.text((x1 + 560, y), v, font=F_S, fill=c)
    y += 30

# ---- bottom band
yb = y0 + 712
d.rectangle([40, yb, W - 40, yb + 300], outline=(60, 68, 78), width=2)
d.text((56, yb + 12), "关键差异：Lean 的 K=6 不是论文的逐字复现", font=F_H, fill=GOLD)
lines = [
    "论文 §6：F(z) = z³ - a z² - b z，a = 1/4，b = 1/16，C₀R₀ < 1.279",
    "Lean ：cubic z = 1.5621 z³ - 0.3878 z² - 0.1355 z - 0.0388·conj z，residual = ‖cubic‖² - (47/200)‖z‖²，B11 ≤ 5147/4000 = 1.28675",
    "=> 多一个共轭项（带符号 r_{1,1}）+ 对角扣除，有限证书在更大的族上重新优化；命题仍是论文结论的弱化推论（保真）。",
    "",
    "一句话：K=6 是本库迄今审计到的质量最高的 Linnik–Goldbach 形式化（命题保真 · 闭包无条件 · 有限层可复算 · 平台 ACCEPTED），",
    "其 232k 行证明体已在本机内核通过（0 error / 仅标准三公理），剩余风险只在数学内容是否被弱化；frontier 的 29/225 杠杆在筛权符号、指数由有限证书买单，解析侧只需 Eδ>0。",
]
y = yb + 52
for ln in lines:
    d.text((56, y), ln, font=F_S, fill=FG if ln.startswith("=>") or ln.startswith("一句话") else GREY)
    y += 30

img.save(OUT)
print("saved", OUT, img.size)
