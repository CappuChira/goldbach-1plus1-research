import sys, re
from pypdf import PdfReader
p = r"D:\hajimi\research_hub\repos\The-global-1-plus-2-Goldbach-conjecture\Global_1_2.pdf"
r = PdfReader(p)
print("pages:", len(r.pages))
out = []
for i, pg in enumerate(r.pages):
    t = pg.extract_text() or ""
    out.append(f"\n\n========== PAGE {i+1} ==========\n{t}")
txt = "".join(out)
open(r"D:\hajimi\research_hub\sources\Global_1_2_extracted.txt","w",encoding="utf-8",newline="\n").write(txt)
print("chars:", len(txt))
# print first 6000 chars (title/abstract/intro)
print(txt[:6000])
