#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""多 srcDir Lean 仓库的 import 闭包 + 禁用构造扫描（goldbach-frontier 专用，只读）。

用法: python closure_scan.py <repo_root> <release_lib_dir> <out.json> <root_module>...
模块名 = 相对各 srcDir 的路径（点分）。srcDir 列表：
  lean/                               -> Goldbach.*, Statements, ...
  lean/vendor/grh-compact/src/        -> Statements, Main, Lib.*, New.*
  lean/vendor/release-lib/            -> Development.*, Formalism.*, Lemmata.*, ReciprocityTheory.*
  lean/vendor/bridge/                 -> GoldbachBridge.*, Mellin*, ...
  lean/vendor/pnt/                    -> PrimeNumberTheoremAnd.*
  lean/heavy/                         -> Goldbach.Unconditional.Milestones
release_lib_dir 为空表示仓库内无 release-lib（未下载）。
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lean_scan import strip_comments_and_strings  # noqa: E402

PATTERNS = {
    "sorry": re.compile(r"\bsorry\b"),
    "admit": re.compile(r"\badmit\b"),
    "axiom": re.compile(r"^\s*axiom\s", re.M),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "unsafe": re.compile(r"^\s*unsafe\s", re.M),
    "opaque": re.compile(r"^\s*opaque\s", re.M),
    "extern": re.compile(r"^\s*extern\s", re.M),
    "implemented_by": re.compile(r"implemented_by"),
    "ofReduceBool": re.compile(r"ofReduceBool"),
    "skipKernelTC": re.compile(r"skipKernelTC"),
    "partial": re.compile(r"^\s*partial\s", re.M),
    "sorryAx": re.compile(r"sorryAx"),
    "axiom_word": re.compile(r"\baxiom\b"),
    "opaque_word": re.compile(r"\bopaque\b"),
    "hypothesis_word": re.compile(r"\bhypothesis\b"),
    "assumption_word": re.compile(r"\bassumption\b"),
}
HIT_KEYS = ("sorry", "admit", "axiom", "native_decide", "unsafe", "opaque", "extern",
            "implemented_by", "ofReduceBool", "skipKernelTC", "partial", "sorryAx")


def main():
    repo = sys.argv[1]
    release = sys.argv[2]
    out_json = sys.argv[3]
    roots = sys.argv[4:]
    srcdirs = [
        ("lean", os.path.join(repo, "lean")),
        ("grh-compact", os.path.join(repo, "lean", "vendor", "grh-compact", "src")),
        ("release-lib", release if release else os.path.join(repo, "lean", "vendor", "release-lib")),
        ("bridge", os.path.join(repo, "lean", "vendor", "bridge")),
        ("pnt", os.path.join(repo, "lean", "vendor", "pnt")),
        ("heavy", os.path.join(repo, "lean", "heavy")),
    ]
    mod2path = {}
    mod2area = {}
    for area, d in srcdirs:
        if not os.path.isdir(d):
            continue
        for dp, dn, fn in os.walk(d):
            if ".git" in dp.split(os.sep) or ".lake" in dp.split(os.sep):
                continue
            for f in fn:
                if f.endswith(".lean"):
                    p = os.path.join(dp, f)
                    rel = os.path.relpath(p, d)[:-5].replace(os.sep, ".")
                    if rel in mod2path:
                        mod2path[rel + "@" + area] = p
                        continue
                    mod2path[rel] = p
                    mod2area[rel] = area
    imports = {}
    code_cache = {}
    for m, p in mod2path.items():
        with open(p, "r", encoding="utf-8", errors="replace") as fh:
            code = strip_comments_and_strings(fh.read())
        code_cache[m] = code
        imports[m] = [g.group(1) for g in re.finditer(r"^\s*import\s+([A-Za-z0-9_.À-￿]+)", code, re.M)]
    closure = set()
    missing = set()
    stack = list(roots)
    while stack:
        m = stack.pop()
        if m in closure:
            continue
        if m not in imports:
            missing.add(m)
            continue
        closure.add(m)
        for i in imports[m]:
            if i not in closure:
                stack.append(i)
    # 未解析的 import（Mathlib 等外部依赖）不计入
    ext = set()
    for m in closure:
        for i in imports[m]:
            if i not in mod2path:
                ext.add(i)
    counts = Counter()
    hits = defaultdict(list)
    area_stats = defaultdict(lambda: [0, 0])
    for m in closure:
        code = code_cache[m]
        a = mod2area[m]
        area_stats[a][0] += 1
        area_stats[a][1] += code.count("\n") + 1
        for name, rx in PATTERNS.items():
            k = len(rx.findall(code))
            if k:
                counts[name] += k
                if name in HIT_KEYS:
                    hits[name].append((m, k))
    res = {
        "roots": roots,
        "n_modules_total": len(mod2path),
        "closure_size": len(closure),
        "closure_lines": sum(v[1] for v in area_stats.values()),
        "area_stats": {k: {"modules": v[0], "lines": v[1]} for k, v in area_stats.items()},
        "counts": dict(counts),
        "hits": {k: sorted(v) for k, v in hits.items()},
        "missing_imports": sorted(missing),
        "external_imports": sorted(ext),
    }
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: res[k] for k in ("closure_size", "closure_lines", "area_stats", "counts")},
                     indent=1, ensure_ascii=False))
    for k, v in res["hits"].items():
        print("HIT", k, v[:20], "..." if len(v) > 20 else "")
    print("external imports (top 15):", sorted(ext)[:15], "… total", len(ext))
    print("missing:", sorted(missing)[:10])


if __name__ == "__main__":
    main()
