import json, os, collections
root = r"D:\hajimi"
for fn in ["status_snapshot.json", "unproved_gaps.json"]:
    p = os.path.join(root, fn)
    print("="*70); print(fn, os.path.getsize(p), "bytes")
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    def describe(o, path="", depth=0, maxdepth=3):
        ind = "  "*depth
        if depth > maxdepth:
            print(ind + path + " ...")
            return
        if isinstance(o, dict):
            print(f"{ind}{path or '<root>'}: dict[{len(o)}] keys={list(o.keys())[:14]}")
            for k, v in list(o.items())[:14]:
                if isinstance(v, (dict, list)):
                    describe(v, k, depth+1, maxdepth)
                else:
                    s = repr(v)
                    print(f"{ind}  {k}: {s[:160]}")
        elif isinstance(o, list):
            print(f"{ind}{path}: list[{len(o)}]")
            if o:
                describe(o[0], path+"[0]", depth+1, maxdepth)
    describe(d)
