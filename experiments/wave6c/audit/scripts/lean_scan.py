#!/usr/bin/env python3
"""Forbidden-construct scanner for Lean 4 repositories (read-only).

Usage: python lean_scan.py <repo_root> <out.json>

Strips Lean comments (nested /- -/) and string literals, then counts occurrences of
kernel-bypassing / trust-extending constructs.  Also computes the import closure of
a list of root modules (given as fully-qualified module names) and reports the
construct counts restricted to that closure.

Pure standard library.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

TOKENS = [
    "sorry", "admit", "axiom", "native_decide", "unsafe", "opaque", "extern",
    "implemented_by", "ofReduceBool", "debug.skipKernelTC", "sorryAx",
    "Lean.ofReduceBool", "trustCompiler", "csimp", "partial", "implemented_by",
    "Classical.choice", "Quot.sound", "propext",
]
# tokens that are only interesting as *declarations* / attributes
DECL_RE = {
    "axiom": re.compile(r"^\s*axiom\s", re.M),
    "sorry": re.compile(r"\bsorry\b"),
    "admit": re.compile(r"\badmit\b"),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "unsafe": re.compile(r"^\s*unsafe\s", re.M),
    "opaque": re.compile(r"^\s*opaque\s", re.M),
    "extern": re.compile(r"^\s*extern\s", re.M),
    "implemented_by": re.compile(r"implemented_by"),
    "ofReduceBool": re.compile(r"ofReduceBool"),
    "skipKernelTC": re.compile(r"skipKernelTC"),
    "partial": re.compile(r"^\s*partial\s", re.M),
    "opaque_decl": re.compile(r"^\s*opaque\s", re.M),
    "sorryAx": re.compile(r"sorryAx"),
    "axiom_word": re.compile(r"\baxiom\b"),
    "hypothesis_word": re.compile(r"\bhypothesis\b"),
}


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


def module_name(root: str, path: str) -> str:
    rel = os.path.relpath(path, root)
    rel = rel[:-5] if rel.endswith(".lean") else rel
    return rel.replace(os.sep, ".")


def main():
    repo = sys.argv[1]
    out_json = sys.argv[2]
    roots = sys.argv[3:]
    lean_files = []
    for dirpath, dirnames, filenames in os.walk(repo):
        if ".git" in dirpath.split(os.sep):
            continue
        if ".lake" in dirpath.split(os.sep):
            continue
        for f in filenames:
            if f.endswith(".lean"):
                lean_files.append(os.path.join(dirpath, f))
    lean_files.sort()
    per_file = {}
    imports = {}
    counts = Counter()
    decl_hits = defaultdict(list)
    total_lines = 0
    for p in lean_files:
        with open(p, "r", encoding="utf-8", errors="replace") as fh:
            src = fh.read()
        total_lines += src.count("\n") + 1
        code = strip_comments_and_strings(src)
        mod = module_name(repo, p)
        per_file[mod] = {"lines": src.count("\n") + 1, "path": os.path.relpath(p, repo)}
        imps = []
        for line in code.split("\n"):
            m = re.match(r"\s*import\s+([A-Za-z0-9_.À-￿]+)", line)
            if m:
                imps.append(m.group(1))
        imports[mod] = imps
        for name, rx in DECL_RE.items():
            k = len(rx.findall(code))
            if k:
                counts[name] += k
                if name in ("axiom", "sorry", "admit", "native_decide", "unsafe", "opaque",
                            "extern", "implemented_by", "ofReduceBool", "skipKernelTC",
                            "partial", "sorryAx"):
                    decl_hits[name].append((mod, k))

    # import closure
    closure = set()
    if roots:
        stack = list(roots)
        while stack:
            m = stack.pop()
            if m in closure or m not in imports:
                continue
            closure.add(m)
            stack.extend(imports[m])

    result = {
        "repo": repo,
        "n_lean_files": len(lean_files),
        "total_lines": total_lines,
        "counts": dict(counts),
        "hits": {k: sorted(v) for k, v in decl_hits.items()},
        "roots": roots,
        "closure_size": len(closure),
        "closure_counts": {},
        "closure_hits": {},
    }
    if roots:
        cc = Counter()
        ch = defaultdict(list)
        for m in closure:
            with open(os.path.join(repo, per_file[m]["path"]), "r", encoding="utf-8",
                      errors="replace") as fh:
                code = strip_comments_and_strings(fh.read())
            for name, rx in DECL_RE.items():
                k = len(rx.findall(code))
                if k:
                    cc[name] += k
                    if name in ("axiom", "sorry", "admit", "native_decide", "unsafe", "opaque",
                                "extern", "implemented_by", "ofReduceBool", "skipKernelTC",
                                "partial", "sorryAx"):
                        ch[name].append((m, k))
        result["closure_counts"] = dict(cc)
        result["closure_hits"] = {k: sorted(v) for k, v in ch.items()}
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: result[k] for k in ("n_lean_files", "total_lines", "counts",
                                             "closure_size", "closure_counts")},
                     indent=1, ensure_ascii=False))
    for k, v in result["hits"].items():
        print("HIT", k, v[:40], "..." if len(v) > 40 else "")


if __name__ == "__main__":
    main()
