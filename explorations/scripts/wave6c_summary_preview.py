#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wave 6C 汇总与预览图（纯标准库）
================================
读 wave6c_zaeh_real.out / wave6c_clpf_floor.out，输出：
  * wave6c_zaeh_summary.json / .md   —— 每个零点对的紧凑汇总表
  * wave6c_zaeh_preview.png           —— ZAEH：V_det（真实 vs GUE-CROSS/SAME/POIS）条形图
                                         + 细尺度 R(delta) 曲线 + 相干 l2 C(delta)
  * wave6c_clpf_preview.png           —— CLPF：|D(log N)| 沿 N 方向的曲线与地板线

用法: python wave6c_summary_preview.py <wave6c_dir>
"""
import json
import math
import os
import re
import struct
import sys
import zlib

# ----------------------------------------------------------------------------
# 迷你 5x7 点阵字体 + 画布（纯 stdlib PNG）
# ----------------------------------------------------------------------------
FONT = {
    '0': ["111", "101", "101", "101", "111"], '1': ["010", "110", "010", "010", "111"],
    '2': ["111", "001", "111", "100", "111"], '3': ["111", "001", "111", "001", "111"],
    '4': ["101", "101", "111", "001", "001"], '5': ["111", "100", "111", "001", "111"],
    '6': ["111", "100", "111", "101", "111"], '7': ["111", "001", "001", "010", "010"],
    '8': ["111", "101", "111", "101", "111"], '9': ["111", "101", "111", "001", "111"],
    'A': ["010", "101", "111", "101", "101"], 'B': ["110", "101", "110", "101", "110"],
    'C': ["011", "100", "100", "100", "011"], 'D': ["110", "101", "101", "101", "110"],
    'E': ["111", "100", "110", "100", "111"], 'F': ["111", "100", "110", "100", "100"],
    'G': ["011", "100", "101", "101", "011"], 'H': ["101", "101", "111", "101", "101"],
    'I': ["111", "010", "010", "010", "111"], 'J': ["001", "001", "001", "101", "010"],
    'K': ["101", "101", "110", "101", "101"], 'L': ["100", "100", "100", "100", "111"],
    'M': ["101", "111", "111", "101", "101"], 'N': ["110", "101", "101", "101", "101"],
    'O': ["010", "101", "101", "101", "010"], 'P': ["110", "101", "110", "100", "100"],
    'Q': ["010", "101", "101", "111", "011"], 'R': ["110", "101", "110", "101", "101"],
    'S': ["011", "100", "010", "001", "110"], 'T': ["111", "010", "010", "010", "010"],
    'U': ["101", "101", "101", "101", "111"], 'V': ["101", "101", "101", "101", "010"],
    'W': ["101", "101", "111", "111", "101"], 'X': ["101", "101", "010", "101", "101"],
    'Y': ["101", "101", "010", "010", "010"], 'Z': ["111", "001", "010", "100", "111"],
    ' ': ["000", "000", "000", "000", "000"], '.': ["000", "000", "000", "000", "010"],
    '-': ["000", "000", "111", "000", "000"], '=': ["000", "111", "000", "111", "000"],
    '/': ["001", "001", "010", "100", "100"], '(': ["001", "010", "010", "010", "001"],
    ')': ["100", "010", "010", "010", "100"], '^': ["010", "101", "000", "000", "000"],
    ':': ["000", "010", "000", "010", "000"], ',': ["000", "000", "000", "010", "100"],
    '|': ["010", "010", "010", "010", "010"], '+': ["000", "010", "111", "010", "000"],
    '*': ["000", "101", "010", "101", "000"], '%': ["101", "001", "010", "100", "101"],
    '<': ["001", "010", "100", "010", "001"], '>': ["100", "010", "001", "010", "100"],
    '_': ["000", "000", "000", "000", "111"], '[': ["011", "010", "010", "010", "011"],
    ']': ["110", "010", "010", "010", "110"], '#': ["101", "111", "101", "111", "101"],
    'x': ["000", "000", "101", "010", "101"], '~': ["000", "000", "111", "000", "000"],
}


class Canvas:
    def __init__(self, w, h, bg=(17, 22, 27)):
        self.w, self.h = w, h
        self.buf = bytearray(bytes(bg) * (w * h))

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i:i + 3] = bytes(c)

    def rect(self, x0, y0, x1, y1, c):
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        for y in range(max(0, y0), min(self.h, y1)):
            for x in range(max(0, x0), min(self.w, x1)):
                self.px(x, y, c)

    def line(self, x0, y0, x1, y1, c, th=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            t = i / n
            x = int(round(x0 + (x1 - x0) * t))
            y = int(round(y0 + (y1 - y0) * t))
            for dx in range(th):
                for dy in range(th):
                    self.px(x + dx, y + dy, c)

    def text(self, x, y, s, c=(244, 241, 234), sc=2):
        cx = x
        for ch in s:
            g = FONT.get(ch) or FONT.get(ch.upper()) or FONT[' ']
            for r in range(5):
                for q in range(3):
                    if g[r][q] == '1':
                        self.rect(cx + q * sc, y + r * sc, cx + (q + 1) * sc, y + (r + 1) * sc, c)
            cx += 4 * sc
        return cx

    def save(self, path):
        raw = b''.join(b'\x00' + bytes(self.buf[y * self.w * 3:(y + 1) * self.w * 3])
                       for y in range(self.h))

        def chunk(t, d):
            return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        png = (b'\x89PNG\r\n\x1a\n'
               + chunk(b'IHDR', struct.pack('>IIBBBBB', self.w, self.h, 8, 2, 0, 0, 0))
               + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
        with open(path, 'wb') as fh:
            fh.write(png)


def panel(cv, x0, y0, x1, y1, title, ylab=""):
    cv.rect(x0, y0, x1, y1, (24, 30, 37))
    for i in range(1, 6):
        x = x0 + (x1 - x0) * i // 6
        cv.line(x, y0, x, y1, (40, 48, 57))
    for i in range(1, 5):
        y = y0 + (y1 - y0) * i // 5
        cv.line(x0, y, x1, y, (40, 48, 57))
    cv.line(x0, y0, x0, y1, (200, 200, 200))
    cv.line(x0, y1, x1, y1, (200, 200, 200))
    cv.text(x0, y0 - 26, title, (229, 169, 60), 2)
    if ylab:
        cv.text(x0 - 8, y0 - 44, ylab, (150, 160, 170), 1)


def poly(cv, xs, ys, x0, y0, x1, y1, xmin, xmax, ymin, ymax, c, th=2, dots=True):
    pts = []
    for x, y in zip(xs, ys):
        px = x0 + (x1 - x0) * (x - xmin) / (xmax - xmin)
        py = y1 - (y1 - y0) * (y - ymin) / (ymax - ymin)
        pts.append((px, py))
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], c, th)
    if dots:
        for p in pts:
            cv.rect(p[0] - 2, p[1] - 2, p[0] + 3, p[1] + 3, c)


# ----------------------------------------------------------------------------
# 解析 wave6c_zaeh_real.out
# ----------------------------------------------------------------------------
HDR = re.compile(r"^=== (\S+) x (\S+)\s+\[(.+?)\]\s+n=(\d+) x (\d+)；和坐标范围 \[([\d.]+), ([\d.]+)\]")
SUM = re.compile(r"\[汇总 (S1s|S1h|S1s-bulk\(g>=100\)|S1h-bulk\(g>=100\))\] V_det 均值：真实 ([\d.]+) \| "
                 r"GUE-CROSS ([\d.]+) \| GUE-SAME ([\d.]+) \| POIS ([\d.]+)；真实/GUE-C = ([\d.]+)")
S2 = re.compile(r"delta=\s*([\d.]+): 真实\s+([\d.]+) \| GUE-C\s+([\d.]+)±([\d.]+) \| GUE-S\s+([\d.]+) \| "
                r"POIS\s+([\d.]+) \| 真实/GUE-C = ([\d.]+)")
S3 = re.compile(r"delta=([\d.]+): 真实\s+([\d.]+) \| GUE-C\s+([\d.]+)±([\d.]+) \| GUE-S\s+([\d.]+) \| "
                r"真实/GUE-C = ([\d.]+)")
S2B = re.compile(r"和坐标最小相邻间距 = ([\d.e+-]+)（s≈([\d.]+)）；间距 < 1e-6 的个数 = (\d+)；< 1e-3 的个数 = (\d+)")


def parse_zaeh(path):
    pairs = []
    cur = None
    sec = None
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            m = HDR.match(line)
            if m:
                cur = {"a": m.group(1), "b": m.group(2), "kind": m.group(3), "na": int(m.group(4)),
                       "nb": int(m.group(5)), "smin": float(m.group(6)), "smax": float(m.group(7)),
                       "S1s": {}, "S1h": {}, "S1s_bulk": {}, "S1h_bulk": {}, "S2": [], "S3": []}
                pairs.append(cur)
                sec = None
                continue
            if cur is None:
                continue
            if line.startswith("  [S1s-bulk"):
                sec = "S1s_bulk"
            elif line.startswith("  [S1h-bulk"):
                sec = "S1h_bulk"
            elif line.startswith("  [S1s]"):
                sec = "S1s"
            elif line.startswith("  [S1h]"):
                sec = "S1h"
            elif line.startswith("  [S2]"):
                sec = "S2"
            elif line.startswith("  [S3]"):
                sec = "S3"
            elif line.startswith("  [S2b]"):
                sec = "S2b"
            m = SUM.search(line)
            if m and sec in ("S1s", "S1h", "S1s_bulk", "S1h_bulk"):
                cur[sec] = {"real": float(m.group(2)), "gue_c": float(m.group(3)),
                            "gue_s": float(m.group(4)), "pois": float(m.group(5)),
                            "ratio": float(m.group(6))}
                continue
            m = S2.search(line)
            if m and sec == "S2":
                cur["S2"].append({"delta": float(m.group(1)), "real": float(m.group(2)),
                                  "gue_c": float(m.group(3)), "gue_c_sd": float(m.group(4)),
                                  "gue_s": float(m.group(5)), "pois": float(m.group(6)),
                                  "ratio": float(m.group(7))})
                continue
            m = S3.search(line)
            if m and sec == "S3":
                cur["S3"].append({"delta": float(m.group(1)), "real": float(m.group(2)),
                                  "gue_c": float(m.group(3)), "gue_c_sd": float(m.group(4)),
                                  "gue_s": float(m.group(5)), "ratio": float(m.group(6))})
                continue
            m = S2B.search(line)
            if m and sec == "S2b":
                cur["S2b"] = {"min_gap": float(m.group(1)), "at": float(m.group(2)),
                              "n_lt_1e6": int(m.group(3)), "n_lt_1e3": int(m.group(4))}
    return pairs


def fmt(x, n=3):
    return ("%." + str(n) + "f") % x


def write_summary(pairs, outdir):
    with open(os.path.join(outdir, "wave6c_zaeh_summary.json"), "w", encoding="utf-8") as fh:
        json.dump(pairs, fh, ensure_ascii=False, indent=1)
    L = ["# Wave 6C ZAEH 实测紧凑汇总（由 wave6c_summary_preview.py 自动生成）", "",
         "V_det = 二次去趋势方差/均值（1 = Poisson）；`真实/GUE-C` 为 V_det 比值。",
         "S1s = 光滑展开坐标（CLPF 频率坐标）；S1h = 高度坐标；bulk = 仅 γ ≥ 100 的零点。", "",
         "| # | 零点对 | 类型 | n | S1s 真实/GUE-C | S1h 真实/GUE-C | S1h 真实 | GUE-C | GUE-S | POIS | S1h-bulk 真实/GUE-C | R(δ=.005) 真实/GUE-C | R(δ=.02) | 最小间距 | <1e-6 |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, p in enumerate(pairs, 1):
        s1s = p["S1s"].get("ratio", float("nan"))
        s1h = p["S1h"]
        bulk = p["S1h_bulk"].get("ratio", float("nan"))
        r005 = next((r["ratio"] for r in p["S2"] if abs(r["delta"] - 0.005) < 1e-9), float("nan"))
        r02 = next((r["ratio"] for r in p["S2"] if abs(r["delta"] - 0.02) < 1e-9), float("nan"))
        g = p.get("S2b", {})
        L.append("| %d | %s × %s | %s | %d×%d | %.2f | %.2f | %.3f | %.3f | %.3f | %.3f | %.2f | %.3f | %.3f | %.2e | %d |"
                 % (i, p["a"], p["b"], p["kind"], p["na"], p["nb"], s1s, s1h.get("ratio", float("nan")),
                    s1h.get("real", float("nan")), s1h.get("gue_c", float("nan")), s1h.get("gue_s", float("nan")),
                    s1h.get("pois", float("nan")), bulk, r005, r02, g.get("min_gap", float("nan")),
                    g.get("n_lt_1e6", -1)))
    # 汇总统计
    cross = [p for p in pairs if p["kind"].startswith("CROSS")]
    same = [p for p in pairs if p["kind"].startswith("SAME")]
    def avg(ps, sec, key):
        v = [p[sec][key] for p in ps if p[sec]]
        return sum(v) / len(v) if v else float("nan")
    L += ["", "## 汇总（均值）", "",
          "| 组 | 对数 | S1s 真实/GUE-C | S1h 真实/GUE-C | S1h-bulk 真实/GUE-C | S1s-bulk 真实/GUE-C | R(.005) 真实/GUE-C | C(1.0) 真实/GUE-C |",
          "|---|---|---|---|---|---|---|---|"]
    for name, ps in (("CROSS", cross), ("SAME", same), ("全部", pairs)):
        c10 = [r["ratio"] for p in ps for r in p["S3"] if abs(r["delta"] - 1.0) < 1e-9]
        r005 = [r["ratio"] for p in ps for r in p["S2"] if abs(r["delta"] - 0.005) < 1e-9]
        L.append("| %s | %d | %.2f | %.2f | %.2f | %.2f | %.3f | %.3f |"
                 % (name, len(ps), avg(ps, "S1s", "ratio"), avg(ps, "S1h", "ratio"),
                    avg(ps, "S1h_bulk", "ratio"), avg(ps, "S1s_bulk", "ratio"),
                    sum(r005) / len(r005) if r005 else float("nan"),
                    sum(c10) / len(c10) if c10 else float("nan")))
    txt = "\n".join(L) + "\n"
    with open(os.path.join(outdir, "wave6c_zaeh_summary.md"), "w", encoding="utf-8") as fh:
        fh.write(txt)
    return txt


# ----------------------------------------------------------------------------
# 预览图
# ----------------------------------------------------------------------------
def zaeh_preview(pairs, path):
    W, H = 1400, 900
    cv = Canvas(W, H)
    cv.text(40, 22, "WAVE 6C  ZAEH: SUM-COORDINATE ADDITIVE ENERGY ON REAL ZEROS (T<=200, 34 L-FUNCS)",
            (244, 241, 234), 2)
    cv.text(40, 44, "COUNT ENERGY V_DET (1 = POISSON) AND FINE-SCALE COINCIDENCE ENERGY; GUE = DUMITRIU-EDELMAN BETA=2",
            (150, 160, 170), 1)

    # --- 面板 1：S1h V_det 条形图（真实 / GUE-C / GUE-S / POIS） ---
    x0, y0, x1, y1 = 70, 110, 1330, 420
    panel(cv, x0, y0, x1, y1, "S1H  HEIGHT-COORDINATE COUNT ENERGY  V_DET  PER PAIR  (YELLOW=REAL, CYAN=GUE-CROSS, MAGENTA=GUE-SAME, GREY=POISSON)")
    vmax = 2.6
    n = len(pairs)
    slot = (x1 - x0) / n
    for i, p in enumerate(pairs):
        bx = x0 + i * slot + slot * 0.12
        bw = slot * 0.76 / 4
        vals = [p["S1h"].get("real", 0), p["S1h"].get("gue_c", 0), p["S1h"].get("gue_s", 0), p["S1h"].get("pois", 0)]
        cols = [(229, 169, 60), (80, 200, 220), (210, 110, 200), (130, 140, 150)]
        for k, (v, c) in enumerate(zip(vals, cols)):
            h = (y1 - y0) * min(v, vmax) / vmax
            cv.rect(bx + k * bw, y1 - h, bx + (k + 1) * bw - 1, y1, c)
        cv.text(bx, y1 + 8, str(i + 1), (160, 170, 180), 1)
        lab = ("S" if p["kind"].startswith("SAME") else "C")
        cv.text(bx + slot * 0.25, y1 + 20, lab, (229, 169, 60) if lab == "S" else (80, 200, 220), 1)
    for v in (0.5, 1.0, 1.5, 2.0, 2.5):
        y = y1 - (y1 - y0) * v / vmax
        cv.line(x0, y, x1, y, (70, 80, 92))
        cv.text(x0 - 44, y - 5, "%.1f" % v, (160, 170, 180), 1)
    y = y1 - (y1 - y0) * 1.0 / vmax
    cv.line(x0, y, x1, y, (220, 220, 220))
    cv.text(x0 - 44, y - 5, "1.0", (244, 241, 234), 1)

    # --- 面板 2：细尺度 R(delta) ---
    x0, y0, x1, y1 = 70, 500, 680, 840
    panel(cv, x0, y0, x1, y1, "S2  R(DELTA)  LOG-LOG  (ZETA X CHI3)", "REAL=YELLOW GUE-C=CYAN GUE-S=MAGENTA POIS=GREY")
    ds = [r["delta"] for r in pairs[0]["S2"]]
    xs = [math.log10(d) for d in ds]
    for key, c in (("real", (229, 169, 60)), ("gue_c", (80, 200, 220)), ("gue_s", (210, 110, 200)), ("pois", (130, 140, 150))):
        ys = [math.log10(r[key]) for r in pairs[0]["S2"]]
        poly(cv, xs, ys, x0, y0, x1, y1, -2.4, 0.1, 0.0, 1.05, c, 2)
    for i, d in enumerate(ds):
        cv.text(x0 + (x1 - x0) * (xs[i] + 2.4) / 2.5 - 8, y1 + 8, "%g" % d, (160, 170, 180), 1)
    for v in (1, 2, 4, 8):
        y = y1 - (y1 - y0) * math.log10(v) / 1.05
        cv.text(x0 - 36, y - 5, "%d" % v, (160, 170, 180), 1)
        cv.line(x0, y, x1, y, (70, 80, 92))

    # --- 面板 3：真实/GUE-C 比值（全部对） ---
    x0, y0, x1, y1 = 760, 500, 1330, 840
    panel(cv, x0, y0, x1, y1, "REAL / GUE-CROSS RATIO: S1H (YELLOW), S1H-BULK (CYAN), R(.005) (MAGENTA)", "1 = GUE-CROSS")
    for i, p in enumerate(pairs):
        bx = x0 + (i + 0.5) * (x1 - x0) / n
        for k, (v, c) in enumerate(((p["S1h"].get("ratio", 0), (229, 169, 60)),
                                    (p["S1h_bulk"].get("ratio", 0), (80, 200, 220)),
                                    (next((r["ratio"] for r in p["S2"] if abs(r["delta"] - 0.005) < 1e-9), 0),
                                     (210, 110, 200)))):
            v = min(max(v, 0.0), 3.0)
            h = (y1 - y0) * v / 3.0
            cv.rect(bx - 9 + k * 6, y1 - h, bx - 4 + k * 6, y1, c)
        cv.text(bx - 4, y1 + 8, str(i + 1), (160, 170, 180), 1)
    for v in (1.0, 2.0, 3.0):
        y = y1 - (y1 - y0) * v / 3.0
        cv.line(x0, y, x1, y, (70, 80, 92))
        cv.text(x0 - 40, y - 5, "%.1f" % v, (160, 170, 180), 1)
    cv.save(path)


def clpf_preview(clpf_out, path):
    """从 wave6c_clpf_floor.out 读出地板参数，并用缓存重算 |D(log N)| 曲线。"""
    S = None
    L0 = None
    with open(clpf_out, "r", encoding="utf-8") as fh:
        for line in fh:
            m = re.search(r"S = 2 Σ K_j\^2 = ([\d.e+-]+)", line)
            if m:
                S = float(m.group(1))
            m = re.search(r"L >= L0 = 2C/S = ([\d.]+)", line)
            if m:
                L0 = float(m.group(1))
    if S is None or L0 is None:
        return False
    # 重建前 40 对（与 wave6c_clpf_floor.py 相同的选择规则）
    cache = os.path.join(os.path.dirname(clpf_out), "..", "wave5c", "wave5c_zeros_cache.txt")
    Z, Dv = {}, {}
    with open(cache, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            name, idx, g, d = line.rstrip("\n").split("\t")
            Z.setdefault(name, []).append(float(g))
            Dv.setdefault(name, []).append(float(d))
    za, zb, da = Z["zeta"], Z["chi_3_k1"], Dv["zeta"]
    pairs = []
    for i, g in enumerate(za):
        for j, h in enumerate(zb):
            pairs.append((g + h, 1.0 / (da[i] * math.sqrt(g * h * (g + h)))))
    pairs.sort(key=lambda p: -p[1])
    sel = pairs[:40]
    u = [p[0] for p in sel]
    K = [p[1] for p in sel]

    def D(t):
        return 2.0 * sum(K[j] * math.cos(u[j] * t) for j in range(len(sel)))

    W, H = 1400, 640
    cv = Canvas(W, H)
    cv.text(40, 22, "WAVE 6C  CLPF: BOHR FLOOR ON REAL ZEROS  (ZETA X CHI3, TOP-40 WEIGHTED PAIRS)",
            (244, 241, 234), 2)
    cv.text(40, 44, "S = 2 SUM K^2 = %.6e   L0 = 2C/S = %.3f   N0 = EXP(L0) = %.3e   FLOOR SQRT(S/2) = %.6f"
            % (S, L0, math.exp(L0), math.sqrt(S / 2)), (150, 160, 170), 1)
    x0, y0, x1, y1 = 80, 110, 1330, 520
    panel(cv, x0, y0, x1, y1, "|D(LOG N)|  VS  LOG N  (N = FLOOR(EXP(T)),  T IN [20, 60]);  GREEN = SQRT(S/2) FLOOR, GREY = SQRT(S)",
          "")
    ts = [20.0 + 40.0 * i / 4000 for i in range(4001)]
    vals = [abs(D(t)) for t in ts]
    vmax = max(max(vals), math.sqrt(S)) * 1.08
    poly(cv, ts, vals, x0, y0, x1, y1, 20.0, 60.0, 0.0, vmax, (229, 169, 60), 1, dots=False)
    for v, c in ((math.sqrt(S / 2), (90, 210, 120)), (math.sqrt(S), (150, 160, 170))):
        y = y1 - (y1 - y0) * v / vmax
        cv.line(x0, y, x1, y, c, 2)
        cv.text(x1 + 6, y - 5, "%.4f" % v, c, 1)
    for t in range(20, 61, 5):
        x = x0 + (x1 - x0) * (t - 20) / 40.0
        cv.text(x - 8, y1 + 8, "%d" % t, (160, 170, 180), 1)
    for v in (0.1, 0.2, 0.3):
        if v < vmax:
            y = y1 - (y1 - y0) * v / vmax
            cv.line(x0, y, x1, y, (70, 80, 92))
            cv.text(x0 - 44, y - 5, "%.1f" % v, (160, 170, 180), 1)
    # 均方窗口收敛（从 .out 文件读取数值行）
    ms = []
    with open(clpf_out, "r", encoding="utf-8") as fh:
        for line in fh:
            m = re.search(r"L=\s*([\d.]+): 均方=([\d.e+-]+)（S=([\d.e+-]+)，比值 ([\d.]+)", line)
            if m:
                ms.append((float(m.group(1)), float(m.group(4))))
    if ms:
        cv.text(80, 548, "MEAN-SQUARE OVER WINDOW L:  " + "   ".join("L=%.1f -> %.4f S" % (l, r) for l, r in ms)
                + "   (WINDOW L0 GIVES >= S/2)", (150, 160, 170), 1)
    cv.save(path)
    return True


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(os.path.join(outdir, "previews"), exist_ok=True)
    pairs = parse_zaeh(os.path.join(outdir, "wave6c_zaeh_real.out"))
    txt = write_summary(pairs, outdir)
    print(txt)
    zaeh_preview(pairs, os.path.join(outdir, "previews", "wave6c_zaeh_preview.png"))
    clpf_out = os.path.join(outdir, "wave6c_clpf_floor.out")
    if os.path.exists(clpf_out):
        ok = clpf_preview(clpf_out, os.path.join(outdir, "previews", "wave6c_clpf_preview.png"))
        print("clpf preview:", ok)


if __name__ == "__main__":
    main()
