#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Provenance check: compare every '-- Upstream module OAI.NumberTheory.EgyptianFractions.X'
section of lean/Conjectures/Goldbach/UnconditionalMinorFiveSixths.lean against the upstream
file openai/math @3344da59991ed94f9ba711217b29c1d760badfa6 (whitespace-insensitive, imports and
module-level doc comments ignored).

Usage: python -I wave7b_oai_provenance.py <gp_module.lean> <cache_dir>
"""
import os
import re
import subprocess
import sys

gp_path = sys.argv[1]
cache = sys.argv[2]
os.makedirs(cache, exist_ok=True)
src = open(gp_path, encoding="utf-8").read().split("\n")
REV = "3344da59991ed94f9ba711217b29c1d760badfa6"
BASE = ("https://raw.githubusercontent.com/openai/math/" + REV +
        "/lean/OAI/NumberTheory/EgyptianFractions/")

# locate sections
marks = []
for i, line in enumerate(src):
    m = re.match(r"^-- Upstream module OAI\.NumberTheory\.EgyptianFractions\.(\w+)\s*$", line)
    if m:
        marks.append((i, m.group(1)))
sections = []
for k, (i, name) in enumerate(marks):
    j = marks[k + 1][0] if k + 1 < len(marks) else len(src)
    # section body: from the line after the mark to the last 'end OAI' before j
    body = src[i + 1:j]
    end = None
    for t in range(len(body) - 1, -1, -1):
        if body[t].strip() == "end OAI":
            end = t
            break
    if end is None:
        end = len(body) - 1
    sections.append((name, body[:end + 1]))


def norm(lines):
    out = []
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith("import "):
            continue
        out.append(re.sub(r"\s+", " ", s))
    return out


def strip_doc(lines):
    """drop leading /-! ... -/ module docstring lines and '--' comments"""
    out = []
    in_doc = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("/-!"):
            in_doc = True
            continue
        if in_doc:
            if "-/" in s:
                in_doc = False
            continue
        if s.startswith("--"):
            continue
        out.append(ln)
    return out


tot_same = tot_diff = 0
rows = []
for name, body in sections:
    path = os.path.join(cache, name + ".lean")
    if not os.path.exists(path):
        r = subprocess.run(["curl", "-s", "-m", "60", "-L", BASE + name + ".lean", "-o", path],
                           capture_output=True)
    try:
        up = open(path, encoding="utf-8").read().split("\n")
    except OSError:
        rows.append((name, "MISSING-UPSTREAM", 0, 0))
        continue
    a = norm(strip_doc(up))
    b = norm(strip_doc(body))
    same = a == b
    # first differing line
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    rows.append((name, "IDENTICAL" if same else "DIFFERS", len(a), len(b), k))
    tot_same += same
    tot_diff += (not same)
print(f"sections: {len(sections)}  identical: {tot_same}  differing: {tot_diff}")
for r in rows:
    if r[1] == "IDENTICAL":
        print(f"  IDENTICAL  {r[0]:<34} upstream_lines={r[2]:>5} gp_lines={r[3]:>5}")
for r in rows:
    if r[1] != "IDENTICAL":
        print(f"  {r[1]:<10} {r[0]:<34} upstream_lines={r[2]:>5} gp_lines={r[3]:>5}"
              f"  first_diff_at_norm_line={r[4] if len(r) > 4 else '-'}")
