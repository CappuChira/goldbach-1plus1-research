#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wave 8B 审计记分卡预览图（纯 Pillow）。

Usage: python -I wave8b_scorecard.py <out.png>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "wave8b_scorecard.png"
W, H = 1760, 1290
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
F_H = font(23, True)
F_B = font(18)
F_S = font(15)
F_M = font(16)

d.text((40, 26), "Wave 8B 审计记分卡 · 2026-11-30 · MiniMax-M78 max", font=F_T, fill=FG)
d.text((40, 74), "① frontier 29/225 typeI2Grid + 双槽有符号标记除数筛   ② 481 release-lib   ③ K=6 R2   ④ #6704 检查器",
       font=F_H, fill=GOLD)

# ---------------- left: frontier
x0, y0 = 40, 116
d.rectangle([x0, y0, x0 + 850, y0 + 770], outline=(60, 68, 78), width=2)
d.text((x0 + 16, y0 + 10), "① goldbach-frontier@5d25f215 · 29/225", font=F_H, fill=BLUE)
y = y0 + 48
rows = [
    ("非循环", "PASS", GREEN, "证书纯有限；typeI2Grid 证明体不含 29/225；GRH 只经素数特征和"),
    ("隐藏公理", "0", GREEN, "依赖锥 0 sorry/axiom/native_decide（Wave 6C）；本轮复核消费链"),
    ("约定陷阱", "0", GREEN, "gridMean 分母=P、level 1/2 转移、弧高度、wide cell 逐条核过"),
    ("预算复算", "≤ 7·X^{1-r}", GREEN, "四块分解逐项重算；δ = r/2, r = min(a,σ,ρ,1)/2000"),
    ("L2 构建", "未执行", GREY, "Wave 6C 遗留：677 模块 + Mathlib 0df444a；heavy 29 GB"),
    ("文献先例", "无", RED, "GRH 下例外集至今 X^{1/2}；29/225 全网 0 命中"),
]
for k, v, c, note in rows:
    d.text((x0 + 16, y), k, font=F_B, fill=FG)
    d.text((x0 + 190, y), v, font=F_B, fill=c)
    d.text((x0 + 16, y + 24), note, font=F_S, fill=GREY)
    y += 52

d.text((x0 + 16, y + 2), "typeI2Grid 四块分解（我方复算）", font=F_H, fill=BLUE)
y += 38
pieces = [
    ("主项", "X(1/R + 1/|A|) + √X·short", "精确 Ramanujan 对角 + 三角不等式（无 β 相消）", GREEN),
    ("lower/discarded", "X^{1-r}", "#q ≤ X^{1/2-r} × Farey 弧 Parseval √X", GREEN),
    ("top", "X^{1+90r}/√|A| · (1+short²/X^{1/4})", "Poisson 对偶 + 初等短分数四阶矩 + 谱测度 C-S", GREEN),
    ("大侧", "X^{1+a-2r}/|A| + X(1/R+1/|A|)", "几何 majorant 块引理（逐点）", GREEN),
]
for k, v, note, c in pieces:
    d.text((x0 + 16, y), k, font=F_M, fill=GOLD)
    d.text((x0 + 170, y), v, font=F_S, fill=FG)
    d.text((x0 + 170, y + 20), note, font=F_S, fill=GREY)
    y += 44

d.text((x0 + 16, y + 2), "compact225 证书独立逐点复核（wave8b_cert_pointwise.py）", font=F_H, fill=BLUE)
y += 38
checks = [
    ("(T) terminal: max state.left = 2.0 ≤ peak = 6（6,605 开类型）", "PASS", GREEN),
    ("(S) 非(素,素) 型对 tensor ≤ 0（2,417 对）", "0 违例", GREEN),
    ("(S2) 墙邻域型对（109 对）", "0 违例", GREEN),
    ("tensor(prime, prime)", "1.0", GREEN),
    ("margin / allowance", "1.15975e-5 / 1e-12", GOLD),
    ("均值 margin ≤ net 独立重算", "未做（需 NetBounds 求积）", ORANGE),
]
for k, v, c in checks:
    d.text((x0 + 16, y), "+", font=F_M, fill=c)
    d.text((x0 + 38, y), k, font=F_S, fill=FG)
    d.text((x0 + 600, y), v, font=F_S, fill=c)
    y += 26

# ---------------- right top: release-lib
x1 = 920
d.rectangle([x1, y0, x1 + 800, y0 + 330], outline=(60, 68, 78), width=2)
d.text((x1 + 16, y0 + 10), "② 481 个 release-lib 模块（riemann-hypothesis@40e56bab）", font=F_H, fill=BLUE)
y = y0 + 48
rl = [
    ("sha256", "481 / 481 匹配 · 0 不匹配 · 0 缺失", GREEN),
    ("镜像总量", "175,187 个 .lean（17.4M 行，1.03 GB）→ 481 = 0.274%", FG),
    ("frontier import", "9 条（全 Development.*）；并闭包 = manifest（481 模块 / 82,948 行）", GREEN),
    ("禁用构造", "0（去注释后与原始文本皆 0）· 0 条 axiom", GREEN),
    ("「不用其 GRH 证明」", "对 vendored 子集成立（Statements/Main/Supplements 0 命中）", GREEN),
    ("但", "grh-compact 自述是 Alpöge 证明的改写 → 同一谱系，不独立", ORANGE),
    ("消费陈述", "全部无条件；psiAP_relative 是死 import", GREEN),
    ("溯源", "(ii) 未评审公开发布（remark.pdf 4 页；original 分支顶端）", ORANGE),
]
for k, v, c in rl:
    d.text((x1 + 16, y), k, font=F_M, fill=GREY)
    d.text((x1 + 200, y), v, font=F_S, fill=c)
    y += 32

# ---------------- right mid: K=6 R2
y2 = y0 + 350
d.rectangle([x1, y2, x1 + 800, y2 + 250], outline=(60, 68, 78), width=2)
d.text((x1 + 16, y2 + 10), "③ K=6（LinnikSixUnconditional）风险 R2", font=F_H, fill=BLUE)
d.text((x1 + 16, y2 + 46), "YES —— R2 关闭", font=F_T, fill=GREEN)
y = y2 + 96
k6 = [
    "从不假设 R 小 / 无 Siegel 零点 / GRH；fixedZeroTerm 由 fixed_dyadic_model 无条件控制（0<d≤1/8）",
    "Task20c84 只消费 Task683c:1127 mangoldt_masked_contour_energy_le",
    "例外零点 → 二进稀疏（导子奇部 > (log n)^B），不是带扭奇异级数地板",
    "Wave 7B 点名的 4 条 Task683c 引理 + deep_iff… 均不在链上；GRH 定理是死代码",
    "残余未读：full_grid_bad_card_third（二进稀疏核心）、selected_count_capped、aiF.awr",
]
for ln in k6:
    d.text((x1 + 16, y), "·", font=F_S, fill=GREEN)
    d.text((x1 + 34, y), ln, font=F_S, fill=FG)
    y += 27

# ---------------- right bottom: #6704
y3 = y2 + 270
d.rectangle([x1, y3, x1 + 800, y3 + 100], outline=(60, 68, 78), width=2)
d.text((x1 + 16, y3 + 10), "④ #6704（f122e0d）检查器变更", font=F_H, fill=BLUE)
d.text((x1 + 16, y3 + 44), "MINOR WEAKENING（有界）", font=F_H, fill=ORANGE)
d.text((x1 + 16, y3 + 74), "接受路径零削弱（Stage 2 未动）· sameTheorem 用内核级 Expr == · 重复者被丢弃",
       font=F_S, fill=FG)
d.text((x1 + 16, y3 + 94), "封禁路径过宽降级：redeclares 整类移出 tamper ban（含 Lean 侧未放宽的两处）",
       font=F_S, fill=ORANGE)

# ---------------- bottom band
yb = y0 + 790
d.rectangle([40, yb, W - 40, yb + 340], outline=(60, 68, 78), width=2)
d.text((56, yb + 12), "一句话", font=F_H, fill=GOLD)
lines = [
    "frontier 的 29/225 在源码层面非循环、无隐藏公理、无约定陷阱：承重解析输入 typeI2Grid 是四块经典工具的组合",
    "（主弧主项的高度和 + 低模 Parseval + 高模 Poisson/短分数四阶矩 + 谱测度 Cauchy–Schwarz），预算我方逐项复算一致；",
    "481 个 release-lib 模块 sha256 481/481、并闭包恰等于 manifest、0 禁用构造 / 0 公理、消费陈述全部无条件；",
    "证书是手写小表（margin 1.16e-5），逐点部分被我方独立复核通过（0 违例）。",
    "",
    "但先验检索确认：GRH 下例外集 X^{1/2} 至今无人突破，29/225 在文献中 0 命中 —— 该断言仍只能定级为",
    "「数学上自洽的未评审断言」，在 L2 构建 + 人工评审前不得作为事实引用。",
    "",
    "同期：K=6 的 R2 正式关闭（无条件、无弱化）；#6704 定级 MINOR WEAKENING（接受路径零削弱，封禁路径过宽降级）。",
]
y = yb + 48
for i, ln in enumerate(lines):
    col = FG if (i >= 5 and i <= 6) or i == 8 else GREY
    d.text((56, y), ln, font=F_S, fill=col)
    y += 28

img.save(OUT)
print("saved", OUT, img.size)
