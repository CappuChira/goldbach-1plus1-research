#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""下载 goldbach-frontier 所需的 481 个原始 GRH release 模块并逐个核对 sha256（只读审计用）。

用法: python fetch_grh_release.py <MANIFEST.sha256> <dest_dir> [base_url]
注意：Windows git autocrlf 会把 MANIFEST.sha256 变成 CRLF，原仓库的
scripts/fetch_original_library.sh 用 `read -r sum path` 会把 \r 带进 URL 而失败
（curl: URL rejected: Malformed input to a URL function）；本脚本统一 strip。
"""
import hashlib
import os
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

DEFAULT_BASE = ("https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/"
                "40e56bab026552e089d7afcfeff08d2defb9c005/src")


def fetch(args):
    base, dest, sum_, path = args
    full = os.path.join(dest, path)
    if not os.path.isfile(full):
        os.makedirs(os.path.dirname(full), exist_ok=True)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(base + "/" + urllib.parse.quote(path), timeout=60) as r:
                    data = r.read()
                break
            except Exception as e:  # noqa
                err = e
        else:
            return ("MISS", path, str(err))
        with open(full, "wb") as fh:
            fh.write(data)
    with open(full, "rb") as fh:
        h = hashlib.sha256(fh.read()).hexdigest()
    return ("OK" if h == sum_ else "BAD", path, h)


def main():
    manifest, dest = sys.argv[1], sys.argv[2]
    base = sys.argv[3] if len(sys.argv) > 3 else DEFAULT_BASE
    rows = []
    with open(manifest, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            sum_, path = line.split(None, 1)
            rows.append((base, dest, sum_, path.strip()))
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(fetch, rows))
    ok = sum(1 for r in res if r[0] == "OK")
    bad = [r for r in res if r[0] == "BAD"]
    miss = [r for r in res if r[0] == "MISS"]
    print("total=%d ok=%d bad=%d miss=%d" % (len(rows), ok, len(bad), len(miss)))
    for r in bad[:10]:
        print("BAD", r[1], r[2])
    for r in miss[:10]:
        print("MISS", r[1], r[2])


if __name__ == "__main__":
    main()
