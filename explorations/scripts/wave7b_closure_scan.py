#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lean 4 import-closure + forbidden-construct scanner (read-only, stdlib only).

Usage:
    python -I wave7b_closure_scan.py <repo_root> <out.json> <root_module> [<root_module> ...]

Module names are dotted paths relative to <repo_root>/lean (the single srcDir of
goldbach-proofs).  External imports (Mathlib, Batteries, ...) are reported separately.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

PATTERNS = {
    "sorry": re.compile(r"\bsorry\b"),
    "admit": re.compile(r"\badmit\b"),
    "axiom_decl": re.compile(r"^\s*axiom\s", re.M),
    "axiom_word": re.compile(r"\baxiom\b"),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "unsafe_decl": re.compile(r"^\s*unsafe\s", re.M),
    "opaque_decl": re.compile(r"^\s*opaque\s", re.M),
    "extern": re.compile(r"^\s*extern\s", re.M),
    "implemented_by": re.compile(r"implemented_by"),
    "ofReduceBool": re.compile(r"ofReduceBool"),
    "skipKernelTC": re.compile(r"skipKernelTC"),
    "partial_decl": re.compile(r"^\s*partial\s", re.M),
    "sorryAx": re.compile(r"sorryAx"),
    "hypothesis_word": re.compile(r"\bhypothesis\b"),
    "assumption_word": re.compile(r"\bassumption\b"),
    "conjecture_word": re.compile(r"\bconjecture\b", re.I),
    "trustCompiler": re.compile(r"trustCompiler"),
    "csimp": re.compile(r"\bcsimp\b"),
    "theorem_word": re.compile(r"^\s*(?:private\s+)?(?:noncomputable\s+)?theorem\s", re.M),
    "lemma_word": re.compile(r"^\s*(?:private\s+)?(?:noncomputable\s+)?lemma\s", re.M),
    "def_word": re.compile(r"^\s*(?:private\s+)?(?:noncomputable\s+)?def\s", re.M),
}
HIT_KEYS = ("sorry", "admit", "axiom_decl", "native_decide", "unsafe_decl", "opaque_decl",
            "extern", "implemented_by", "ofReduceBool", "skipKernelTC", "partial_decl",
            "sorryAx", "trustCompiler", "csimp")

# module-name substrings that flag a conditional / unverified dependency
SUSPECT_SUBSTR = ("FrontierNoSiegelZero", "Siegel", "GRH", "Grh", "Riemann", "rh", "LFunction",
                  "openai", "Conjecture", "Hypothesis", "Assumption", "Axiom")


def strip_comments_and_strings(src: str) -> str:
    out = []
    i = 0
    n = len(src)
    depth = 0
    while i < n:
        if depth == 0 and src.startswith("/-", i):
            depth = 1
            i += 2
            continue
        if depth > 0:
            if src.startswith("/-", i):
                depth += 1
                i += 2
                continue
            if src.startswith("-/", i):
                depth -= 1
                i += 2
                continue
            i += 1
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            if j < 0:
                break
            i = j
            continue
        if src[i] == '"':
            i += 1
            while i < n:
                if src[i] == "\\":
                    i += 2
                    continue
                if src[i] == '"':
                    i += 1
                    break
                i += 1
            out.append('""')
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def main():
    repo = sys.argv[1]
    out_json = sys.argv[2]
    roots = sys.argv[3:]
    srcdir = os.path.join(repo, "lean")
    mod2path = {}
    for dp, dn, fn in os.walk(srcdir):
        parts = dp.split(os.sep)
        if ".git" in parts or ".lake" in parts:
            continue
        for f in fn:
            if f.endswith(".lean"):
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, srcdir)[:-5].replace(os.sep, ".")
                mod2path[rel] = p
    imports = {}
    code_cache = {}
    for m, p in mod2path.items():
        with open(p, "r", encoding="utf-8", errors="replace") as fh:
            code = strip_comments_and_strings(fh.read())
        code_cache[m] = code
        imports[m] = [g.group(1) for g in
                      re.finditer(r"^\s*import\s+([A-Za-z0-9_.À-￿]+)", code, re.M)]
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
    ext = set()
    for m in closure:
        for i in imports[m]:
            if i not in mod2path:
                ext.add(i)
    counts = Counter()
    hits = defaultdict(list)
    per_mod = {}
    for m in closure:
        code = code_cache[m]
        lines = code.count("\n") + 1
        mc = {}
        for name, rx in PATTERNS.items():
            k = len(rx.findall(code))
            if k:
                counts[name] += k
                mc[name] = k
                if name in HIT_KEYS:
                    hits[name].append((m, k))
        per_mod[m] = {"lines": lines, "imports": imports[m], "counts": mc}
    # direct import graph edges inside the closure
    edges = {m: [i for i in imports[m] if i in closure] for m in closure}
    # which closure modules match suspect substrings
    suspect = sorted(m for m in closure
                     if any(s in m for s in SUSPECT_SUBSTR))
    # which modules import a suspect module (direct importers)
    importers = defaultdict(list)
    for m, imps in edges.items():
        for i in imps:
            if i in suspect:
                importers[i].append(m)
    res = {
        "roots": roots,
        "n_modules_repo": len(mod2path),
        "closure_size": len(closure),
        "closure_lines": sum(v["lines"] for v in per_mod.values()),
        "closure_modules": sorted(closure),
        "counts": dict(counts),
        "hits": {k: sorted(v) for k, v in hits.items()},
        "missing_imports": sorted(missing),
        "external_imports": sorted(ext),
        "suspect_modules": suspect,
        "suspect_importers": {k: sorted(v) for k, v in importers.items()},
        "edges": edges,
        "per_mod": per_mod,
    }
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: res[k] for k in ("n_modules_repo", "closure_size", "closure_lines",
                                          "counts", "missing_imports")},
                     indent=1, ensure_ascii=False))
    for k, v in res["hits"].items():
        print("HIT", k, v[:40], "..." if len(v) > 40 else "")
    print("external imports:", sorted(ext)[:20], "total", len(ext))
    print("suspect modules in closure:", suspect)


if __name__ == "__main__":
    main()
