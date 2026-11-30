import json, os, collections
root = r"D:\hajimi"
g = json.load(open(os.path.join(root,"unproved_gaps.json"), encoding="utf-8"))
print("OPEN GAPS:", len(g))
for field in ["program","track","role","parallel","assigned"]:
    c = collections.Counter(str(x.get(field)) for x in g)
    print(f"\n-- by {field} --")
    for k,v in c.most_common(): print(f"   {k!s:24} {v}")
src = collections.Counter(x.get("source") for x in g)
print("\n-- by source --")
for k,v in src.most_common(): print(f"   {k}  -> {v}")
print("\n-- role=endpoint entries (the crux) --")
for x in g:
    if x.get("role") == "endpoint":
        print(f"   {x['id']}  program={x.get('program')} track={x.get('track')} assigned={x.get('assigned')}")
print("\n-- ids by program --")
byp = collections.defaultdict(list)
for x in g: byp[x.get("program")].append(x["id"])
for p, ids in sorted(byp.items(), key=lambda kv: -len(kv[1])):
    print(f"\n### {p} ({len(ids)})")
    for i in ids: print("   ", i)

s = json.load(open(os.path.join(root,"status_snapshot.json"), encoding="utf-8"))
print("\n\n=== STATUS SNAPSHOT ===")
print("counts:", s["counts"])
gaps = s["gaps"]
print("gaps:", len(gaps))
vc = collections.Counter((x.get("latest") or {}).get("verdict") for x in gaps)
print("verdicts:", dict(vc))
pc = collections.Counter(x.get("program") for x in gaps)
print("by program:", dict(pc))
print("desk keys:", list(s["desk"].keys()))
print("desk.active:", s["desk"]["active"], "sessions:", s["desk"]["sessions"])
print("assignments:", json.dumps(s["desk"]["assignments"], ensure_ascii=False))
print("rankings.contributors:", s["desk"]["rankings"]["contributors"], "proofs:", s["desk"]["rankings"]["proofs"])
print("\nresults (12):")
for r in s["results"]:
    print("   ", r["lemma_id"], r["verdict"], "run", r["run_id"])
print("\nleaderboard top10:", [(l["handle"], l["accepted"]) for l in s["desk"]["leaderboard"][:10]])
import datetime
print("\nlatest_accepted_at:", datetime.datetime.utcfromtimestamp(s["desk"]["rankings"]["latest_accepted_at"]).isoformat()+"Z")
