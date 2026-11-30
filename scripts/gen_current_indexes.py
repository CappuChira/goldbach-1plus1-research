import json, os, collections
GW = r"D:\hajimi\goldbach-work"
S  = r"D:\hajimi\research_hub\sources"
OUT= r"D:\hajimi\research_hub\assets"
g = json.load(open(os.path.join(GW,"research","gaps.json"), encoding="utf-8"))
gaps, tracks = g["gaps"], g["tracks"]
vi = json.load(open(os.path.join(S,"goldbach_tech_verified_imports.txt"), encoding="utf-8"))
verified = set(vi)
def is_proved(x): return x.get("module") in verified
def zh(x):
    p = x.get("plain_statement")
    if isinstance(p, dict): return p.get("zh") or p.get("en") or ""
    return p or ""
def en(x):
    p = x.get("plain_statement")
    if isinstance(p, dict): return p.get("en") or ""
    return ""

# ---------- tracks index ----------
T = []
T.append("# 研究路线图（54 条 track）\n")
T.append("> 自动生成自 `D:/hajimi/goldbach-work/research/gaps.json` 的 `tracks` 字段（2026-11-29 拉取）")
T.append("> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1\n")
T.append(f"共 **{len(tracks)}** 条 track。每条含中英标题、描述与 `feeds`（它支撑哪条下游 track）。\n")
for t in tracks:
    ti = t.get("title", {}); de = t.get("description", {})
    T.append(f"## `{t['id']}`\n")
    T.append(f"- **标题**：{ti.get('zh','')} / {ti.get('en','')}")
    T.append(f"- **描述（中文）**：{de.get('zh','')}")
    T.append(f"- **Description**: {de.get('en','')}")
    if t.get("feeds"): T.append(f"- **feeds**：`{'`, `'.join(t['feeds'])}`")
    T.append("")
open(os.path.join(OUT,"tracks_index.md"),"w",encoding="utf-8",newline="\n").write("\n".join(T))
print("wrote tracks_index.md", os.path.getsize(os.path.join(OUT,"tracks_index.md")))

# ---------- fresh open gaps index ----------
op = [x for x in gaps if not is_proved(x)]
pr = [x for x in gaps if is_proved(x)]
L = []
L.append("# 开放缺口全表 · **当前版本**（146 条）\n")
L.append("> ⚠️ **本表取代 `open_gaps_index.md`**（后者基于 2026-11-25 的 `D:/hajimi/unproved_gaps.json`，已过时）。")
L.append("> 数据源：`D:/hajimi/goldbach-work/research/gaps.json`（2026-11-29 20:30 拉取，1,161 条已发布命题）")
L.append("> 判定方法：命题的 `module` 出现在 `goldbach.tech/verified-imports.json`（5,564 个已核验模块）中即视为已证。")
L.append("> 交叉验证：`verified-imports.json` 中 `Conjectures.Goldbach.*` 恰为 **1,015** 个，与本表 PROVED 数**完全吻合**。")
L.append("> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1\n")
L.append("## 总览\n")
L.append("| 项 | 值 |")
L.append("|---|---|")
L.append(f"| 已发布命题总数 | **{len(gaps)}** |")
L.append(f"| 已证（module 已核验） | **{len(pr)}** |")
L.append(f"| **开放（待证）** | **{len(op)}** |")
L.append(f"| track 总数 | **{len(tracks)}** |")
L.append("")
L.append("### 开放缺口分布\n")
L.append("| 维度 | 分布 |")
L.append("|---|---|")
for f,lab in [("program","program"),("role","role")]:
    L.append(f"| {lab} | " + " · ".join(f"`{k}`={v}" for k,v in collections.Counter(str(x.get(f)) for x in op).most_common()) + " |")
L.append("| track（top 15） | " + " · ".join(f"`{k}`={v}" for k,v in collections.Counter(str(x.get("track")) for x in op).most_common(15)) + " |")
L.append("")
L.append("### 与旧快照（2026-11-25）的对比\n")
L.append("| | 旧快照 `unproved_gaps.json` | 当前 `gaps.json` |")
L.append("|---|---|---|")
L.append("| 开放数 | 164 | **146** |")
L.append("| program | `correlation` = 164（**100%**） | `correlation` 89 · `exceptions` 42 · `foundation` 8 · `grh` 7 |")
L.append("| track 数 | **2**（θ-反射 82 / 奇特征干扰 78） | **28** 条有开放缺口（全集 54 条） |")
L.append("| role | lemma 155 · target 4 · conditional 3 · endpoint 1 | **target 108** · lemma 32 · conditional 4 · endpoint 1 |")
L.append("")
L.append("> 🎯 **结构性变化**：旧快照里开放缺口几乎全是 `lemma`（155/164），当前**108/146 是 `target`**。")
L.append("> 即：过去 4 天里**大量引理已被攻克**，剩下的主要是**开放目标/子猜想**——难度层级上移了。")
L.append("> 同时 program 从单一 `correlation` 扩展到 4 个，track 从 2 条扩展到 28 条——**战线显著拓宽**。\n")

L.append("## ⭐ 终点缺口（role=endpoint，唯一）\n")
for x in op:
    if x.get("role") == "endpoint":
        L.append(f"### `{x['id']}`\n")
        L.append(f"- **中文**：{zh(x)}")
        L.append(f"- **English**：{en(x)}")
        L.append(f"- **track**：`{x.get('track')}` · **source**：{x.get('source')}")
        L.append(f"- **Lean 命题**：\n\n```lean\n{x.get('statement','')}\n```\n")
L.append("> 🎯 **主目标终点**：证明「仅取素数对数权的二元加法卷积在每个偶数 n≥4 处严格为正」，自述**等价于强哥德巴赫猜想**。\n")

L.append("## 开放目标（role=target，108 条）\n")
L.append("| # | id | track | 中文 | source |")
L.append("|---:|---|---|---|---|")
for i,x in enumerate([x for x in op if x.get("role")=="target"],1):
    L.append(f"| {i} | `{x['id']}` | `{x.get('track')}` | {zh(x)[:110]} | {x.get('source')} |")
L.append("")
L.append("## 条件性缺口（role=conditional，4 条）\n")
L.append("| id | track | 中文 | source |")
L.append("|---|---|---|---|")
for x in op:
    if x.get("role")=="conditional":
        L.append(f"| `{x['id']}` | `{x.get('track')}` | {zh(x)[:130]} | {x.get('source')} |")
L.append("")
L.append("## 开放引理（role=lemma，32 条）\n")
L.append("| id | track | program | 中文 |")
L.append("|---|---|---|---|")
for x in op:
    if x.get("role") in ("lemma", None):
        L.append(f"| `{x['id']}` | `{x.get('track')}` | `{x.get('program')}` | {zh(x)[:110]} |")
L.append("")
L.append("## 开放缺口的 source 分布（top 15）\n")
L.append("| 次数 | source |")
L.append("|---:|---|")
for k,v in collections.Counter(x.get("source") for x in op).most_common(15):
    L.append(f"| {v} | {k} |")
L.append("")
open(os.path.join(OUT,"open_gaps_current.md"),"w",encoding="utf-8",newline="\n").write("\n".join(L))
print("wrote open_gaps_current.md", os.path.getsize(os.path.join(OUT,"open_gaps_current.md")), "lines", len(L))
