import json, os, collections
GW = r"D:\hajimi\goldbach-work"
S  = r"D:\hajimi\research_hub\sources"
OUT= r"D:\hajimi\research_hub\assets"

g = json.load(open(os.path.join(GW,"research","gaps.json"), encoding="utf-8"))
gaps, tracks = g["gaps"], g.get("tracks")
vi = json.load(open(os.path.join(S,"goldbach_tech_verified_imports.txt"), encoding="utf-8"))
print("gaps:", len(gaps), "| verified modules:", len(vi))
print("tracks type:", type(tracks).__name__, (len(tracks) if hasattr(tracks,'__len__') else ''))
if isinstance(tracks, dict):
    print("track keys:", list(tracks.keys()))
elif isinstance(tracks, list):
    print("track sample:", json.dumps(tracks[:2], ensure_ascii=False)[:500])

verified = set(vi)
proved, open_ = [], []
for x in gaps:
    (proved if x.get("module") in verified else open_).append(x)
print(f"\nPROVED (module in verified-imports): {len(proved)}")
print(f"OPEN   (module NOT verified)       : {len(open_)}")

for name, coll in [("OPEN", open_), ("PROVED", proved)]:
    print(f"\n--- {name} by program ---")
    for k,v in collections.Counter(x.get("program") for x in coll).most_common(): print(f"   {k:16} {v}")
    print(f"--- {name} by track ---")
    for k,v in collections.Counter(str(x.get("track")) for x in coll).most_common(): print(f"   {k:28} {v}")
    print(f"--- {name} by role ---")
    for k,v in collections.Counter(str(x.get("role")) for x in coll).most_common(): print(f"   {k:14} {v}")

print("\n=== OPEN endpoints ===")
for x in open_:
    if x.get("role") == "endpoint":
        print(" ", x["id"], "| track", x.get("track"), "| src", x.get("source"))
print("\n=== OPEN targets/conditionals (first 25) ===")
n=0
for x in open_:
    if x.get("role") in ("target","conditional"):
        zh = (x.get("plain_statement") or {})
        zh = zh.get("zh") if isinstance(zh, dict) else None
        print(" ", x["id"], "|", x.get("role"), "|", x.get("track"), "|", (zh or "")[:70])
        n+=1
        if n>=25: break
print("\n=== source distribution (OPEN) ===")
for k,v in collections.Counter(x.get("source") for x in open_).most_common(12): print(f"   {v:5}  {k}")

json.dump(open_, open(os.path.join(OUT,"_open_gaps_fresh.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\nwrote _open_gaps_fresh.json", len(open_))
