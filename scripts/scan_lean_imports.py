import os, re, collections
GW = r"D:\hajimi\goldbach-work\lean"
imports = collections.Counter()
files = 0
for root, _, fs in os.walk(GW):
    if ".lake" in root: continue
    for f in fs:
        if not f.endswith(".lean"): continue
        files += 1
        try:
            with open(os.path.join(root,f), encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    m = re.match(r"^import\s+(\S+)", line)
                    if m: imports[m.group(1)] += 1
        except Exception: pass
print("lean files scanned:", files, "| distinct imports:", len(imports))
top = collections.Counter()
for k,v in imports.items():
    top[".".join(k.split(".")[:2])] += v
print("\n--- import volume by 2-level prefix (top 30) ---")
for k,v in top.most_common(30): print(f"   {k:36} {v}")
print("\n--- Mathlib subtrees used (top 30 by distinct module count) ---")
sub = collections.Counter()
for k in imports:
    if k.startswith("Mathlib."):
        sub[".".join(k.split(".")[:3])] += 1
for k,v in sub.most_common(30): print(f"   {k:46} {v}")
print("\n--- non-Mathlib, non-Conjectures imports ---")
other = [k for k in imports if not k.startswith(("Mathlib.","Conjectures.","PEqualNP."))]
for k in sorted(other)[:40]: print("   ", k)
