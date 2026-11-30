import json, os, re, html, collections
S = r"D:\hajimi\research_hub\sources"
d = json.load(open(os.path.join(S,"zenodo_18075598_api.txt"), encoding="utf-8"))
desc = re.sub(r"<[^>]+>"," ", d["metadata"].get("description","") or "")
desc = re.sub(r"\s+"," ", html.unescape(desc)).strip()
print("=== FULL RETRACTION NOTICE (zenodo 18075598 / doi 10.5281/zenodo.20259171) ===")
print(desc)
print()
vi = json.load(open(os.path.join(S,"goldbach_tech_verified_imports.txt"), encoding="utf-8"))
print("=== verified-imports.json ===")
print("total modules:", len(vi))
top = collections.Counter(".".join(k.split(".")[:2]) for k in vi)
for k,v in top.most_common(20): print(f"   {k:34} {v}")
top3 = collections.Counter(".".join(k.split(".")[:3]) for k in vi)
print("--- by 3-level prefix (top 25) ---")
for k,v in top3.most_common(25): print(f"   {k:48} {v}")
# non-Cuts modules
other = [k for k in vi if not k.startswith("Conjectures.Cuts.")]
print("--- non-Conjectures.Cuts modules:", len(other))
for k in sorted(other)[:60]: print("   ", k)
