import json, re, os, html
S = r"D:\hajimi\research_hub\sources"

# --- GitHub repo metadata ---
for n in ["gh_repo_meta_buchstab","gh_repo_meta_goldbach_proofs","gh_repo_meta_global12"]:
    d = json.load(open(os.path.join(S,n+".txt"), encoding="utf-8"))
    print("="*70)
    print(n)
    for k in ["full_name","description","homepage","default_branch","stargazers_count","forks_count","open_issues_count","size","language","license","created_at","updated_at","pushed_at","topics","archived","visibility"]:
        v = d.get(k)
        if isinstance(v, dict): v = v.get("spdx_id") or v.get("name")
        print(f"  {k}: {v}")
print("="*70)
print("org Our-Proof repos:")
d = json.load(open(os.path.join(S,"gh_org_Our-Proof.txt"), encoding="utf-8"))
print("  ", json.dumps(d)[:400])

# --- arXiv abs page ---
t = open(os.path.join(S,"arxiv_2607.27282_abs.txt"), encoding="utf-8", errors="replace").read()
def grab(pat):
    m = re.search(pat, t, re.S)
    return re.sub(r"\s+"," ", html.unescape(re.sub(r"<[^>]+>"," ",m.group(1)))).strip() if m else None
print("="*70); print("arXiv 2607.27282")
print("  title:", grab(r'<meta name="citation_title" content="([^"]*)"'))
print("  authors:", grab(r'<meta name="citation_authors" content="([^"]*)"'))
print("  date:", grab(r'<meta name="citation_date" content="([^"]*)"'))
print("  subjects:", grab(r'<td class="tablecell subjects">(.*?)</td>'))
print("  abstract:", (grab(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>') or "")[:2500])
print("  versions:", re.findall(r'\[v\d+\][^<]*', t)[:6])
print("  comments:", grab(r'<td class="tablecell comments[^"]*">(.*?)</td>'))
