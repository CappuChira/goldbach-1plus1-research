import json, os, re, html
S = r"D:\hajimi\research_hub\sources"

vi = json.load(open(os.path.join(S,"goldbach_tech_verified_imports.txt"), encoding="utf-8"))
print("=== verified-imports.json ===")
print("type:", type(vi).__name__)
if isinstance(vi, dict):
    print("keys:", list(vi.keys())[:20])
    for k,v in list(vi.items())[:6]:
        print(f"  {k}: {type(v).__name__} len={len(v) if hasattr(v,'__len__') else '-'}")
    mods = vi.get("modules") or vi.get("imports") or vi.get("verified") or []
    if isinstance(mods, list):
        print("modules:", len(mods)); print("  sample:", mods[:8])
    elif isinstance(mods, dict):
        print("modules dict:", len(mods)); print("  sample:", list(mods.items())[:5])
elif isinstance(vi, list):
    print("len:", len(vi)); print("sample:", json.dumps(vi[:3], ensure_ascii=False)[:600])

print()
for n in ["zenodo_18075598_api","zenodo_24364735_api","zenodo_22049141_api"]:
    d = json.load(open(os.path.join(S,n+".txt"), encoding="utf-8"))
    m = d.get("metadata", {})
    print("="*70); print(n)
    print("  title      :", m.get("title"))
    print("  doi        :", d.get("doi"), "| date:", m.get("publication_date"))
    print("  creators   :", [c.get("name") for c in m.get("creators",[])][:6])
    print("  type       :", (m.get("resource_type") or {}).get("title"))
    print("  access     :", m.get("access_right"), "| license:", (m.get("license") or {}).get("id"))
    print("  stats      :", d.get("stats"))
    print("  version    :", (m.get("relations") or {}).get("version"))
    desc = re.sub(r"<[^>]+>"," ", m.get("description","") or "")
    desc = re.sub(r"\s+"," ", html.unescape(desc)).strip()
    print("  description:", desc[:1400])
    print("  files      :", [(f.get("key"), f.get("size")) for f in d.get("files",[])][:6])
