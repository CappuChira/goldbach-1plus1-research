import re, html, os
S = r"D:\hajimi\research_hub\sources"
t = open(os.path.join(S,"goldbach_tech_roadmap.txt"), encoding="utf-8", errors="replace").read()
print("len", len(t))
print("--- title ---"); m=re.search(r"<title>(.*?)</title>", t, re.S); print(m.group(1).strip() if m else None)
txt = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S)
txt = html.unescape(re.sub(r"<[^>]+>", "\n", txt))
lines = [l.strip() for l in txt.split("\n") if l.strip()]
print("--- visible text lines:", len(lines))
for l in lines[:220]: print("  |", l[:200])
