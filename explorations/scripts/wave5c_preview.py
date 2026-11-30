#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wave 5C 预览图生成（纯标准库 PNG）：概周期地板与 l1/l2 分类。"""
import cmath
import math
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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
}


class Canvas:
    def __init__(self, w, h, bg=(17, 22, 27)):
        self.w, self.h = w, h
        self.buf = bytearray(bg * (w * h))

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
        for ch in s.upper():
            g = FONT.get(ch, FONT[' '])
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


def axes(cv, x0, y0, x1, y1, xt, yt, xlabel, ylabel, title):
    cv.rect(x0, y0, x1, y1, (24, 30, 37))
    for i in range(6):
        x = x0 + (x1 - x0) * i // 5
        cv.line(x, y0, x, y1, (40, 48, 57))
        cv.text(x - 10, y1 + 8, xt[i], (160, 170, 180), 2)
    for i in range(5):
        y = y1 - (y1 - y0) * i // 4
        cv.line(x0, y, x1, y, (40, 48, 57))
        cv.text(x0 - 46, y - 5, yt[i], (160, 170, 180), 2)
    cv.line(x0, y0, x0, y1, (200, 200, 200))
    cv.line(x0, y1, x1, y1, (200, 200, 200))
    cv.text(x0, y0 - 26, title, (229, 169, 60), 3)
    cv.text((x0 + x1) // 2 - 40, y1 + 34, xlabel, (200, 200, 200), 2)
    cv.text(x0 - 60, y0 - 26, ylabel, (200, 200, 200), 2)


def plot(cv, xs, ys, x0, y0, x1, y1, xmin, xmax, ymin, ymax, c, th=2):
    pts = []
    for x, y in zip(xs, ys):
        if xmax == xmin or ymax == ymin:
            continue
        px = x0 + (x1 - x0) * (x - xmin) / (xmax - xmin)
        py = y1 - (y1 - y0) * (y - ymin) / (ymax - ymin)
        pts.append((px, py))
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], c, th)
    for p in pts:
        cv.rect(p[0] - 2, p[1] - 2, p[0] + 3, p[1] + 3, c)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    cache = sys.argv[2] if len(sys.argv) > 2 else "wave5c_zeros_cache.txt"
    sys.argv = [sys.argv[0], cache]          # wave5c_zero_pair_real 在导入时读 argv[1]
    import wave5c_zero_pair_real as R
    pk = R.pairs(R.ZETA, R.CHI3, 200.0, R.K_arith)
    ks = list(range(1, 61))
    vals = [abs(R.D_of_L(pk, k * math.log(10.0))) for k in ks]
    rms = math.sqrt(R.mean_square_formula(pk))

    # ---------- 图 1：概周期地板 ----------
    cv = Canvas(1200, 640)
    axes(cv, 90, 70, 1160, 540,
         ["1", "13", "25", "37", "49", "60"], ["0.00", "0.10", "0.20", "0.30", "0.40"],
         "K = LOG10 N", "|D|", "WAVE 5C  ALMOST-PERIODIC FLOOR  (ZETA X CHI3, T=200)")
    for i in range(1, 4):
        y = 540 - (540 - 70) * (rms * i) / 0.42
        cv.line(90, y, 1160, y, (63, 185, 80) if i == 1 else (40, 70, 50))
    cv.text(940, 78, "RMS = 0.123", (63, 185, 80), 2)
    plot(cv, ks, vals, 90, 70, 1160, 540, 1, 60, 0.0, 0.42, (217, 78, 78), 3)
    cv.text(100, 590, "REAL ZEROS: |D(LOG N)| VS N = 10^K  -  NO DECAY  =>  C(N,CHI) = OMEGA(N)", (244, 241, 234), 2)
    cv.save(os.path.join(out, "wave5c_floor_real.png"))

    # ---------- 图 2：l1 发散 vs l2 收敛 ----------
    Ts = [25.0, 50.0, 100.0, 150.0, 200.0]
    s1, s2 = [], []
    for T in Ts:
        p = R.pairs(R.ZETA, R.CHI3, T, R.K_arith)
        a, b = R.stats(p)
        s1.append(a)
        s2.append(b)
    cv = Canvas(1200, 640)
    axes(cv, 90, 70, 1160, 540, ["25", "62", "100", "137", "175", "200"],
         ["-3.0", "-2.0", "-1.0", "0.0", "1.0"], "T (TRUNCATION HEIGHT)", "",
         "L1 DIVERGES (T^0.5 LOG^3 T)  VS  L2 CONVERGES")
    plot(cv, Ts, [math.log10(v) for v in s1], 90, 70, 1160, 540, 25, 200, -3.0, 1.0, (217, 78, 78), 3)
    plot(cv, Ts, [math.log10(v) for v in s2], 90, 70, 1160, 540, 25, 200, -3.0, 1.0, (56, 189, 248), 3)
    cv.text(640, 96, "LOG10 S1 (L1 NORM)", (217, 78, 78), 3)
    cv.text(640, 400, "LOG10 S2^2 (L2 NORM)", (56, 189, 248), 3)
    cv.text(100, 590, "RED: S1 GROWS LIKE T^0.5 LOG^3 T (4.2 AT T=200)    BLUE: S2^2 FLATTENS AT 0.0075",
            (244, 241, 234), 2)
    cv.save(os.path.join(out, "wave5c_l1_l2.png"))
    print("previews written to", out)


if __name__ == "__main__":
    main()
