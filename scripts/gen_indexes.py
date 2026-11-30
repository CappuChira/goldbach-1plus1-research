import json, os, collections, datetime
root = r"D:\hajimi"
out  = r"D:\hajimi\research_hub\assets"
os.makedirs(out, exist_ok=True)

g = json.load(open(os.path.join(root,"unproved_gaps.json"), encoding="utf-8"))
TRACK_ZH = {"theta-reflection":"θ-反射（theta-reflection）",
            "odd-character-interference":"奇特征干扰（odd-character-interference）",
            "arc-budget":"主弧预算（arc-budget）",
            "minor-truncation":"劣弧截断（minor-truncation）"}
ROLE_ZH = {"endpoint":"终点（endpoint）","target":"目标（target）","conditional":"条件（conditional）","lemma":"引理（lemma）"}

L = []
L.append("# 开放缺口全表（164 条）\n")
L.append("> 自动生成自 `D:/hajimi/unproved_gaps.json`（2026-11-25 15:35:44 快照）")
L.append("> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1")
L.append("> **本表是 goldbach-proofs 研究台当前待证引理的全量清单**，是主目标「攻克 1+1」的**可执行工作面**。\n")
L.append("## 统计\n")
L.append("| 维度 | 分布 |")
L.append("|---|---|")
for f,label in [("program","program"),("track","track"),("role","role"),("parallel","parallel"),("assigned","assigned")]:
    c = collections.Counter(str(x.get(f)) for x in g)
    s = " · ".join(f"`{k}`={v}" for k,v in c.most_common())
    L.append(f"| {label} | {s} |")
L.append(f"| source | " + " · ".join(f"`{k}`={v}" for k,v in collections.Counter(x.get('source') for x in g).most_common()) + " |")
L.append("")
L.append("> ⚠️ **注意**：`program` 字段 164 条**全部**为 `correlation`；`parallel` **全部**为 true；")
L.append("> 158 条未认领、6 条已认领。`track` 只有两个大簇（θ-反射 82 / 奇特征干扰 78）加 4 条杂项。")
L.append("> 这说明当前路线是**单一 program 下的两条并行赛道**，而非多条独立战线。\n")

L.append("## ⭐ 终点缺口（role=endpoint）\n")
for x in g:
    if x.get("role") == "endpoint":
        L.append(f"### `{x['id']}`\n")
        L.append(f"- **中文**：{x.get('zh','')}")
        L.append(f"- **English**：{x.get('en','')}")
        L.append(f"- **brief**：{x.get('brief_en','')}")
        L.append(f"- **brief（中文）**：{x.get('brief_zh','')}")
        L.append(f"- **track**：`{x.get('track')}` · **assigned**：`{x.get('assigned')}` · **source**：{x.get('source')}")
        L.append(f"- **Lean 命题**：\n\n```lean\n{x.get('statement','')}\n```\n")
L.append("> 🎯 **这是整个研究台的主目标终点**：证明「仅取素数对数权的二元加法卷积在每个偶数 n≥4 处严格为正」，")
L.append("> 页面自述**等价于强哥德巴赫猜想**。其余 163 条都是通向它的引理。\n")

L.append("## 目标与条件缺口（role=target / conditional）\n")
L.append("| id | role | track | 中文 | source |")
L.append("|---|---|---|---|---|")
for x in g:
    if x.get("role") in ("target","conditional"):
        L.append(f"| `{x['id']}` | {x.get('role')} | `{x.get('track')}` | {x.get('zh','')[:80]} | {x.get('source')} |")
L.append("")

byt = collections.defaultdict(list)
for x in g:
    byt[x.get("track") or "(无 track)"].append(x)
order = ["(无 track)","arc-budget","minor-truncation","theta-reflection","odd-character-interference"]
order += [k for k in byt if k not in order]
for t in order:
    if t not in byt: continue
    items = byt[t]
    L.append(f"## track = `{t}`（{len(items)} 条）\n")
    L.append(f"{TRACK_ZH.get(t,'')}\n")
    L.append("| # | id | role | assigned | 中文命题 |")
    L.append("|---:|---|---|---|---|")
    for i,x in enumerate(items,1):
        L.append(f"| {i} | `{x['id']}` | {ROLE_ZH.get(x.get('role'),str(x.get('role')))} | {'是' if x.get('assigned') else '否'} | {x.get('zh','')[:100]} |")
    L.append("")

open(os.path.join(out,"open_gaps_index.md"),"w",encoding="utf-8",newline="\n").write("\n".join(L))
print("wrote open_gaps_index.md", os.path.getsize(os.path.join(out,"open_gaps_index.md")), "bytes,", len(L), "lines")

# ---- lemma status index from status_snapshot.json ----
s = json.load(open(os.path.join(root,"status_snapshot.json"), encoding="utf-8"))
gaps = s["gaps"]
M = []
M.append("# 已发布引理全表（535 条）\n")
M.append("> 自动生成自 `D:/hajimi/status_snapshot.json`（2026-11-25 15:33:53 快照，4.3 MB）")
M.append("> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1\n")
M.append("## 计数\n")
M.append("| 项 | 值 |")
M.append("|---|---|")
for k,v in s["counts"].items(): M.append(f"| {k} | **{v}** |")
vc = collections.Counter((x.get("latest") or {}).get("verdict") for x in gaps)
for k,v in vc.most_common(): M.append(f"| verdict = `{k}` | {v} |")
for k,v in collections.Counter(x.get("program") for x in gaps).most_common(): M.append(f"| program = `{k}` | {v} |")
M.append(f"| desk.active（在线会话） | {s['desk']['active']} |")
M.append(f"| desk.sessions（累计会话） | {s['desk']['sessions']} |")
M.append(f"| rankings.contributors | {s['desk']['rankings']['contributors']} |")
M.append(f"| rankings.proofs | {s['desk']['rankings']['proofs']} |")
M.append(f"| rankings.latest_accepted_at | {datetime.datetime.utcfromtimestamp(s['desk']['rankings']['latest_accepted_at']).isoformat()}Z |")
M.append("")
M.append("## 研究台当前在研分配（desk.assignments）\n")
M.append("| 引理 | 状态 |")
M.append("|---|---|")
for k,v in s["desk"]["assignments"].items(): M.append(f"| `{k}` | **{v}** |")
M.append("")
M.append("## 贡献榜 Top 20\n")
M.append("| # | handle | accepted |")
M.append("|---:|---|---:|")
for i,l in enumerate(s["desk"]["leaderboard"][:20],1): M.append(f"| {i} | `{l['handle']}` | {l['accepted']} |")
M.append("")
M.append("## 最近 12 条核验结果（desk.results）\n")
M.append("| lemma_id | verdict | run_id |")
M.append("|---|---|---:|")
for r in s["results"]: M.append(f"| `{r['lemma_id']}` | {r['verdict']} | {r['run_id']} |")
M.append("")
M.append("## 按 program 分组的已通过引理\n")
byp = collections.defaultdict(list)
for x in gaps:
    if (x.get("latest") or {}).get("verdict") == "ACCEPTED":
        byp[x.get("program")].append(x)
for p, items in sorted(byp.items(), key=lambda kv:-len(kv[1])):
    M.append(f"### program = `{p}`（{len(items)} 条已通过）\n")
    M.append("| id | module | 中文 |")
    M.append("|---|---|---|")
    for x in sorted(items, key=lambda z:z["id"]):
        zh = (x.get("plain_statement") or {}).get("zh","")
        M.append(f"| `{x['id']}` | `{x.get('module','')}` | {zh[:90]} |")
    M.append("")
M.append("## 被拒绝的引理（verdict = REJECTED）\n")
M.append("| id | program | module |")
M.append("|---|---|---|")
for x in gaps:
    if (x.get("latest") or {}).get("verdict") == "REJECTED":
        M.append(f"| `{x['id']}` | `{x.get('program')}` | `{x.get('module','')}` |")
M.append("")
open(os.path.join(out,"lemma_status_index.md"),"w",encoding="utf-8",newline="\n").write("\n".join(M))
print("wrote lemma_status_index.md", os.path.getsize(os.path.join(out,"lemma_status_index.md")), "bytes,", len(M), "lines")
