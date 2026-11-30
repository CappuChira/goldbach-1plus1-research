import json, os, collections
GW = r"D:\hajimi\goldbach-work"
S  = r"D:\hajimi\research_hub\sources"
OUT= r"D:\hajimi\research_hub\assets"
g = json.load(open(os.path.join(GW,"research","gaps.json"), encoding="utf-8"))
gaps, tracks = g["gaps"], {t["id"]: t for t in g["tracks"]}
vi = json.load(open(os.path.join(S,"goldbach_tech_verified_imports.txt"), encoding="utf-8"))
verified = set(vi)
op = [x for x in gaps if x.get("module") not in verified]
def zh(x):
    p = x.get("plain_statement"); return (p.get("zh") or p.get("en") or "") if isinstance(p, dict) else (p or "")

# map each open target to which barrier it confronts
BARRIER = {
 "frontier-type2-dyadic-matrix": ("② 筛法奇偶性障碍", "正面硬碰：Type-II 矩阵格点，(3,3) 即奇偶性障碍本源"),
 "vaughan-bilinear":             ("② 筛法奇偶性障碍", "Vaughan 双线性归约 —— 缺失输入的候选实现"),
 "rough-fifth-parity":           ("② 筛法奇偶性障碍", "粗数第五因子奇偶性"),
 "odd-character-interference":   ("②/③", "奇特征交叉项：导子/高度截断后的一致单侧余量"),
 "theta-reflection":             ("② 筛法奇偶性障碍", "Theta 反射：需同一归一化下的算术匹配与严格谱隙"),
 "liouville-dilation":           ("② 筛法奇偶性障碍", "Liouville 膨胀绕行"),
 "minor-truncation":             ("① 圆法 L² 障碍", "劣弧截断：需带符号抵消而非取绝对值"),
 "wide-arc-signed-remainder":    ("① 圆法 L² 障碍", "宽弧带符号余项 —— 正是 L² 障碍指出的出路"),
 "arc-budget":                   ("① 圆法 L² 障碍", "主弧/次弧预算"),
 "fourier":                      ("① 圆法 L² 障碍", "傅里叶能量分配"),
 "exceptions":                   ("①/③", "例外集：允许无穷稀疏例外，不能替代逐点"),
 "exceptional-set-four-sevenths":("①/③", "无条件 E(X) ≪ X^(4/7+ε)"),
 "representations":              ("③ 密度/转换障碍", "表示问题：密度方法与全称命题不兼容"),
 "farey-inverse-sieve":          ("② 筛法奇偶性障碍", "Farey 逆元筛：保持目标分母线与逆元标签"),
 "modulus-certificates":         ("—", "有限模数证书（工程性）"),
 "explicit-sieve-analytic-inputs":("② 筛法奇偶性障碍", "显式筛的解析输入"),
 "frontier-moment-antispike":    ("① 圆法 L² 障碍", "深次弧四阶矩 / 3/4 幂节省 / 反尖峰"),
 "frontier-grh-and-zero-chains": ("① 圆法 L² 障碍", "BV 水平 3/5、√n 模数带 —— 需相位信息"),
 "frontier-medium-arc-scales":   ("① 圆法 L² 障碍", "中模宽弧裙边"),
 "frontier-spatial-sinc-conjectures":("① 圆法 L² 障碍","对角主项与高模 Ramanujan-sinc 差额"),
 "linnik-all-range":             ("—", "Linnik 二幂偏移表示（绕开 1+1 的替代目标）"),
 "dyadic-reflection":            ("② 筛法奇偶性障碍", "二幂反射"),
 "large-sieve-dispersion":       ("② 筛法奇偶性障碍", "大筛色散"),
 "rh-euler-loss":                ("—", "RH 欧拉因子损失"),
 "rh-grh-windows":               ("—", "RH/GRH 窗口"),
 "finite-rfc-third":             ("—", "有限范围 RFC（数值证书）"),
 "series":                       ("—", "级数"),
 "integrals":                    ("① 圆法 L² 障碍", "积分"),
 "progressions":                 ("—", "算术级数"),
}
L = []
L.append("# 开放目标 × 已知障碍 对照表\n")
L.append("> 生成时间：2026-11-29 · 生成者：job_hub_collect_index_att_1")
L.append("> 数据：`goldbach-work/research/gaps.json`（146 条开放缺口）× `Kuberwastaken/goldbach` 三道障碍分析")
L.append("> **用途**：新提案立项前先查此表——若某 track 未指明它如何绕开对应障碍，应先补上这一环。\n")
L.append("## 三道障碍速查\n")
L.append("| # | 障碍 | 一句话 | 缺失的输入 |")
L.append("|---|---|---|---|")
L.append("| ① | **圆法 L² 障碍** | Parseval 把总质量钉在 ~N log N；二元缺三元那个 Hölder 上确界因子；**即使劣弧逐点平方根抵消仍高于主项**；GRH 只给大小不给相位 | 带符号积分 $\\int_{\\mathfrak m}S(\\alpha)^2e(-N\\alpha)\\,d\\alpha$ 中的抵消 —— 但它**本质上就是素数对相关本身（循环）** |")
L.append("| ② | **筛法奇偶性障碍** | Selberg 的 $1\\pm\\lambda(n)$ 有相同 Type-I 信息但素数含量迥异；分布水平 1 下 $k=1$ 只能夹在 0 与 2×期望值之间；**即使完全 EH 也不给 1+1**；Tao 2014：关于 n 线性的论证在 Liouville 重加权下不变 | $\\sum_{m\\sim M,k\\sim K}\\alpha_m\\beta_k\\Lambda(N-mk)$ 的**双线性 / Type-II 估计** |")
L.append("| ③ | **密度 / 转换障碍** | Alsetri–Shao 2024：相对密度 $1-\\varepsilon$ 的素数子集，和集仍可漏掉正比例偶数 | 任何密度/遍历/转换假设都与失败相容，**不能证全称命题** |\n")
L.append("> ⚠️ 这些「不可能性」针对**特定方法类**，不是「哥德巴赫不可证」。\n")
L.append("## 对照表\n")
L.append("| track | 开放数 | 对应障碍 | 说明 |")
L.append("|---|---:|---|---|")
byt = collections.Counter(x.get("track") for x in op)
for t, n in byt.most_common():
    if t is None:
        L.append(f"| `(无 track)` | {n} | — | 终点缺口 `L-goldbach-binary-pointwise-positivity` 所在 |")
        continue
    b, note = BARRIER.get(t, ("—", "未分类"))
    L.append(f"| `{t}` | {n} | {b} | {note} |")
L.append("")
L.append("## 按障碍汇总\n")
agg = collections.Counter()
for t, n in byt.items():
    b = BARRIER.get(t, ("—",""))[0] if t else "—"
    agg[b] += n
L.append("| 障碍 | 开放缺口数 | 占比 |")
L.append("|---|---:|---:|")
tot = sum(agg.values())
for k, v in agg.most_common():
    L.append(f"| {k} | {v} | {100*v/tot:.1f}% |")
L.append(f"| **合计** | **{tot}** | 100% |")
L.append("")
L.append("## 正面硬碰奇偶性障碍的开放目标（**最值得投入**）\n")
L.append("| id | track | 中文 |")
L.append("|---|---|---|")
hard = {"frontier-type2-dyadic-matrix","vaughan-bilinear","rough-fifth-parity","theta-reflection","liouville-dilation","dyadic-reflection","farey-inverse-sieve","large-sieve-dispersion","explicit-sieve-analytic-inputs"}
for x in op:
    if x.get("track") in hard and x.get("role") in ("target","conditional"):
        L.append(f"| `{x['id']}` | `{x.get('track')}` | {zh(x)[:120]} |")
L.append("")
L.append("## 绕开 1+1 的替代目标（**结论强度较低但可达**）\n")
L.append("| id | track | 中文 |")
L.append("|---|---|---|")
for x in op:
    if x.get("track") in ("linnik-all-range","modulus-certificates","finite-rfc-third","rh-euler-loss","rh-grh-windows","series","progressions"):
        L.append(f"| `{x['id']}` | `{x.get('track')}` | {zh(x)[:120]} |")
L.append("")
open(os.path.join(OUT,"barrier_crossref.md"),"w",encoding="utf-8",newline="\n").write("\n".join(L))
print("wrote barrier_crossref.md", os.path.getsize(os.path.join(OUT,"barrier_crossref.md")))
print("\n".join(L[:40]))
