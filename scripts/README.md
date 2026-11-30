# research_hub/scripts —— 索引生成脚本

> 全部脚本**只读**本地仓库与已抓取的原始件，**只写** `research_hub/assets/` 与 `research_hub/sources/`。
> 全部以 `python -I`（隔离模式）运行，避免从当前目录加载被污染的模块。
> 建立时间：2026-11-29 · 建立者：job_hub_collect_index_att_1

## 脚本清单

| 脚本 | 输入 | 输出 | 用途 |
|---|---|---|---|
| `gen_indexes.py` | `D:/hajimi/unproved_gaps.json`、`D:/hajimi/status_snapshot.json` | `assets/open_gaps_index.md`、`assets/lemma_status_index.md` | **历史快照**（2026-11-25）的两份全表 |
| `gen_current_indexes.py` | `D:/hajimi/goldbach-work/research/gaps.json` + `sources/goldbach_tech_verified_imports.txt` | `assets/open_gaps_current.md`、`assets/tracks_index.md`、`assets/_open_gaps_fresh.json` | ⭐ **当前**开放缺口（146 条）与 54 条 track |
| `crossref_gaps.py` | 同上 | `assets/_open_gaps_fresh.json` + 控制台统计 | 交叉引用判定"已证/开放"并做一致性校验 |
| `gen_barrier_crossref.py` | 同上 + 障碍分类表 | `assets/barrier_crossref.md` | ⭐ 开放目标 × 三道障碍 对照表 |
| `scan_assets.py` | 根目录两个 JSON | 控制台 | 快速查看 JSON 结构 |
| `scan_gaps.py` | 根目录两个 JSON | 控制台 | 按 program/track/role/source 统计 |
| `scan_web_meta.py` | `sources/arxiv_*`、`sources/gh_repo_meta_*` | 控制台 | 解析 arXiv 摘要页与 GitHub API 元数据 |
| `scan_goldbach_tech.py` | `sources/goldbach_tech_roadmap.txt` | 控制台 | 提取 goldbach.tech 可见文本 |
| `scan_zenodo.py` | `sources/zenodo_*_api.txt` | 控制台 | 解析 Zenodo 记录元数据 |
| `scan_imports.py` | `sources/goldbach_tech_verified_imports.txt`、`sources/zenodo_18075598_api.txt` | 控制台 | 受信模块分布 + 撤回声明全文 |
| `extract_pdf.py` | `repos/.../Global_1_2.pdf` | `sources/Global_1_2_extracted.txt` | ⭐ 论文正文提取（**需 `uv run --with pypdf`**） |

## 运行方式

```powershell
# 常规脚本（标准库即可）
python -I D:\hajimi\research_hub\scripts\gen_current_indexes.py
python -I D:\hajimi\research_hub\scripts\gen_barrier_crossref.py

# 需要第三方库的脚本（本机 venv 无 pip，用 uv 临时注入）
uv run --quiet --with pypdf python -I D:\hajimi\research_hub\scripts\extract_pdf.py
```

## ⚠️ 重建索引的正确顺序

`goldbach-work` 的 `research/gaps.json` 会随上游提交变化；`unproved_gaps.json` /
`status_snapshot.json` 是**固定日期的快照**，不会自动更新。

```powershell
# 1. 先同步仓库（见 REPO_SYNC.md 的安全流程）
git -C D:\hajimi\goldbach-work fetch --all --prune

# 2. 重新抓取受信模块索引
curl.exe -sSL -o D:\hajimi\research_hub\sources\goldbach_tech_verified_imports.txt `
  https://www.goldbach.tech/verified-imports.json

# 3. 重新生成当前索引
python -I D:\hajimi\research_hub\scripts\gen_current_indexes.py
python -I D:\hajimi\research_hub\scripts\gen_barrier_crossref.py
```

## 一致性校验（**每次重建后必须检查**）

`gen_current_indexes.py` 会打印：

```
PROVED (module in verified-imports): 1015
OPEN   (module NOT verified)       : 146
```

**校验规则**：`verified-imports.json` 中 `Conjectures.Goldbach.*` 的条目数
**必须等于** PROVED 数。2026-11-29 时两者均为 **1,015**，完美吻合。
若不吻合，说明：
- `gaps.json` 与 `verified-imports.json` 抓取时间不一致（正常，会随时间增长）；或
- 存在模块改名 / 迁移（用 `tools/migrations/catalogue-crosswalk.py` 对照）。

## 红线

- 这些脚本**不得**写入 `D:/hajimi/buchstab-switching`、`D:/hajimi/goldbach-work`
  或任何 `inputs/*` 只读目录。
- 不得执行 `lake build` / `lake update`（属重任务且会改变依赖锁定）。
- 抓取脚本的 UA 与超时见 `REPO_SYNC.md`；`our-proof.com` 对裸 curl 返回 403，
  需 WebFetch 或浏览器环境。
