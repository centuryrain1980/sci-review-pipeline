# SCI Review Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Codex Skills](https://img.shields.io/badge/Codex-22%20skills-blue.svg)](skills/)
[![paper-lookup](https://img.shields.io/badge/paper--lookup-v1.1%20optional-green.svg)](https://github.com/K-Dense-AI/scientific-agent-skills)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](scripts/)

> **A complete 21-step SCI review pipeline for Codex, from topic selection to rebuttal.**

## What is this?

This repository provides **22 Codex skills** that work together as a guided, interactive workflow for writing a systematic / narrative review paper:

- **`00-sci-review-expert`** — orchestrator that runs the whole pipeline step by step
- **`01–20`** — 20 specialized sub-skills covering search strategy, screening, Zotero/PDF retrieval, framework, writing, figure layout, journal selection, polishing, cover letter, submission, and rebuttal
- **`paper-lookup`** — bundled optional K-Dense-AI skill for cross-database literature lookup (PubMed / PMC / OpenAlex / Crossref / Semantic Scholar / Unpaywall / etc.)

The pipeline is **interactive**: each step asks for your input, presents a deliverable, and only proceeds after your confirmation. You can start from scratch, or skip ahead if you already have a manuscript.

## Quick start

### 1. Install the skills into Codex

Close the Codex desktop app, then run in PowerShell:

```powershell
# Deploy 22 skills to your Codex user skills directory
.\deploy-sci-review-skills.ps1
```

Restart Codex. The skills become available via `$sci-review-expert` etc.

### 2. (Optional) Install `paper-lookup`

`paper-lookup` is already bundled in `skills/paper-lookup/`. The deploy script installs it as well. If you skipped it, install separately:

```powershell
.\install-paper-lookup.ps1
```

### 3. Run the pipeline

In any Codex conversation:

```
$sci-review-expert
```

The expert skill will ask for your research direction, intended use, timeline, and walk you through 01→20 step by step.

### Already have a manuscript?

Skip 01–08 (initialization, search, screening, full-text) and start from `09-sci-review-framework` (chapter structure), `11-sci-review-ch1` (Introduction), or `16-sci-review-polish` (academic English polishing).

### Ready to submit?

Run `14` → `15` → `17` → `18` → `19` for journal selection → format rules → image licenses → cover letter → submission check.

### Received reviewer comments?

Run `20-sci-review-rebuttal` for point-by-point response, change tracking, and revised manuscript.

## Repository layout

```
.
├── 00-SCI综述专家/        ← Human-readable copy of skill 00
├── 01-SCI项目初始化/       ← ...
...
├── 20-SCI审稿人意见回复器/  ← ...
├── skills/                ← Codex-loadable skills (22 total)
│   ├── sci-review-expert/ SKILL.md
│   ├── sci-review-init/   SKILL.md
│   ├── ...
│   └── paper-lookup/      SKILL.md + references/ (K-Dense-AI, optional)
├── scripts/               ← Standalone Python utilities
│   ├── prisma_flow.py     ← PRISMA flow diagram generator (PNG + DOCX)
│   └── submission_check.py← Submission package self-checker (md + json + exit code)
├── outputs_demo/          ← Sample output of both scripts
├── .codex-plugin/
│   └── plugin.json        ← Codex plugin manifest
├── README.md
├── LICENSE                ← MIT
└── .gitignore
```

## The 22 skills at a glance

| # | Skill | Function |
|---|-------|----------|
| 00 | sci-review-expert | Orchestrator + state machine + gate enforcement |
| 01 | sci-review-init | Project skeleton, PICOS, timeline, risk register |
| 02 | sci-review-search-builder | Build database-specific search strings (PubMed/WoS/Scopus/Embase) |
| 03 | sci-review-search-runner | Run searches, dedupe, export RIS/CSV/BibTeX, PRISMA counts |
| 04 | sci-review-topic-gap | Topic refinement + research gap identification |
| 05 | sci-review-benchmark | 3–8 top-cited reviews, structural deconstruction |
| 06 | sci-review-screening | Title/abstract screening + full-text screening (PRISMA) |
| 07 | sci-review-zotero-pdf | Import to Zotero, batch PDF download, OA fallbacks |
| 08 | sci-review-fulltext | Full-text deep reading → extraction cards |
| 09 | sci-review-framework | Chapter outline, sub-arguments, figure plan |
| 10 | sci-review-figures | Figure layout, captions, license tracking |
| 11 | sci-review-ch1 | Introduction writer |
| 12 | sci-review-ch2 | Methods writer (PRISMA flow) |
| 13 | sci-review-ch-rest | Results / Discussion / Conclusion writer |
| 14 | sci-review-journal-pick | Target journal shortlist (4-dim scoring) |
| 15 | sci-review-journal-rules | Target journal deep-dive (format + word + style) |
| 16 | sci-review-polish | Academic English polishing + plagiarism pre-check |
| 17 | sci-review-figure-license | Image reprint permission workflow |
| 18 | sci-review-cover-letter | Cover letter + highlights + graphical abstract + reviewers |
| 19 | sci-review-submit | Submission checklist + risk report + package |
| 20 | sci-review-rebuttal | Reviewer response (major/minor/transfer) |
| +  | paper-lookup (optional) | Cross-DB literature lookup (K-Dense-AI, MIT) |

## Standalone scripts

### `scripts/prisma_flow.py`

Generate a publication-quality PRISMA flow diagram (PNG + DOCX) from screening numbers.

```bash
python prisma_flow.py --identified 1240 --screened 980 \
    --excluded-dup 120 --excluded-other 140 \
    --fulltext 720 --fulltext-excluded 95 --included 42 \
    --out-prefix prisma
```

### `scripts/submission_check.py`

Self-check a submission package directory for required files + metadata keywords.

```bash
python submission_check.py --package-dir ./my_submission
```

Exits 0 if `ready_to_submit` is true, 1 otherwise. Outputs `submission_report.md` + `.json`.

## Citation

If this pipeline helps your review, a mention is appreciated:

```bibtex
@software{centuryrain1980_sci_review_pipeline,
  author = {centuryrain1980},
  title  = {SCI Review Pipeline: 22 Codex Skills for Systematic Reviews},
  year   = {2026},
  url    = {https://github.com/centuryrain1980/sci-review-pipeline}
}
```

## License

MIT — see [LICENSE](LICENSE).

This project bundles `paper-lookup` v1.1 (K-Dense Inc., MIT) as an optional dependency. See [skills/paper-lookup/SKILL.md](skills/paper-lookup/SKILL.md) for upstream attribution.

---
# SCI Review Pipeline

SCI 综述从选题到投稿的全流程 21 个子 skill 集合，可作为 Codex plugin 加载。

## 目录结构

`
sci-review-pipeline/
├── .codex-plugin/
│   └── plugin.json
├── README.md
├── skills/
│   ├── sci-review-expert/           # 00 总控
│   ├── sci-review-init/             # 01 立项
│   ├── sci-review-search-builder/   # 02 检索式
│   ├── sci-review-search-runner/    # 03 检索导出
│   ├── sci-review-topic-gap/        # 04 选题与空白
│   ├── sci-review-benchmark/        # 05 对标库
│   ├── sci-review-screening/        # 06 筛选
│   ├── sci-review-zotero-pdf/       # 07 Zotero+PDF
│   ├── sci-review-fulltext/         # 08 精读
│   ├── sci-review-framework/        # 09 框架
│   ├── sci-review-figures/          # 10 配图
│   ├── sci-review-ch1/              # 11 Introduction
│   ├── sci-review-ch2/              # 12 Methods
│   ├── sci-review-ch-rest/          # 13 Results/Discussion/Conclusion
│   ├── sci-review-journal-pick/     # 14 选刊
│   ├── sci-review-journal-rules/    # 15 期刊规范
│   ├── sci-review-polish/           # 16 润色
│   ├── sci-review-figure-license/   # 17 图片授权
│   ├── sci-review-cover-letter/     # 18 投稿信
│   ├── sci-review-submit/           # 19 投稿自检
│   └── sci-review-rebuttal/         # 20 审稿回复
└── （中文章节可选）00-SCI综述专家 ... 20-SCI审稿人意见回复器
`

## 加载方法

### 方法 1：作为 Codex plugin 加载

将整个 sci-review-pipeline/ 目录复制到 Codex plugin 目录：

- 桌面版：%USERPROFILE%\.codex\plugins\marketplaces\openai-api-curated\
- 个人插件：%USERPROFILE%\.codex\plugins\personal\

复制后重启 Codex。在对话中输入 启动综述流程 或 @sci-review-expert 即可触发 00 总控，由它编排其余 20 个子 skill。

### 方法 2：作为 system skill 加载

把 sci-review-pipeline/ 复制到 ~/.codex/skills/.system/，重启后 Codex 会自动发现 21 个子 skill。

### 方法 3：单 skill 调用

指定某一份 SKILL.md 路径作为 prompt 上下文：

`
请按 outputs/sci-review-pipeline/skills/sci-review-search-builder/SKILL.md 的规范，
为研究问题 在 PubMed / Web of Science / Scopus 上生成检索式。
`

## 触发关键词（中英）

| skill | 中文触发 | 英文触发 |
|---|---|---|
| sci-review-expert | 启动综述流程 / 帮我做综述 | run review pipeline / SCI review workflow |
| sci-review-init | 开始综述 / 立项 | kick off a review / set up project meta |
| sci-review-search-builder | 生成检索式 / 检索策略 | build search string / MeSH / WoS query |
| sci-review-search-runner | 跑检索 / 去重 / 导出 | run literature search / deduplicate / PRISMA |
| sci-review-topic-gap | 找研究空白 / 选题 | identify research gaps / pick topic |
| sci-review-benchmark | 对标综述 / 拆解顶刊 | benchmark reviews / study top journals |
| sci-review-screening | 初筛 / 复筛 / PRISMA 流程 | screen references / PRISMA flow |
| sci-review-zotero-pdf | 导入 Zotero / 下载 PDF | import to Zotero / batch download PDF |
| sci-review-fulltext | 精读 / 提取数据 | full-text reading / evidence table |
| sci-review-framework | 搭框架 / 大纲 | review framework / outline |
| sci-review-figures | 画图 / PRISMA 图 | PRISMA figure / conceptual diagram |
| sci-review-ch1 | 写引言 | write introduction |
| sci-review-ch2 | 写方法 | write methods |
| sci-review-ch-rest | 写结果讨论结论 | results / discussion / conclusion |
| sci-review-journal-pick | 选期刊 | pick target journal |
| sci-review-journal-rules | 期刊规范 | journal submission guidelines |
| sci-review-polish | 润色 / 查重 | polish / iThenticate |
| sci-review-figure-license | 图片授权申请 | figure permission / copyright |
| sci-review-cover-letter | 投稿信 / Highlights | cover letter / highlights |
| sci-review-submit | 投稿自检 / 投稿包 | submission checklist / risk report |
| sci-review-rebuttal | 回复审稿人 / 改稿 | rebuttal / major revision |

## 工作流

`
00 总控开项目
   │
   ├─ 01 立项
   ├─ 02 检索式
   ├─ 03 检索导出
   ├─ 04 选题与空白
   ├─ 05 对标
   ├─ 06 筛选
   ├─ 07 Zotero + PDF
   ├─ 08 精读
   ├─ 09 框架
   ├─ 10 配图
   ├─ 11 第一章
   ├─ 12 第二章
   ├─ 13 后续章节
   ├─ 14 选刊
   ├─ 15 期刊规范
   ├─ 16 润色
   ├─ 17 图片授权
   ├─ 18 投稿信
   ├─ 19 投稿自检
   │     │
   │     ▼
   │   审稿意见返回？
   │     │
   │     ▼
   └─ 20 审稿回复 ← 循环（拒稿转投回到 14）
`

## 门禁（每阶段必查）

- 01：PICOS 与时间线经用户书面确认
- 02：每库检索式符合该库语法
- 03：去重后记录数与 PRISMA 计数一致
- 04：每个空白 ≥2 篇文献证据
- 05：每篇对标完成 6 维解构
- 06：每条筛选记录都有理由
- 07：全文获取率 ≥85%
- 08：每篇笔记 8 要素齐全
- 09：每节 ≥3 论点、每论点 ≥2 引用
- 10：每张图 ≥300 dpi 或矢量
- 11–13：每节首尾有过渡句、引用真实
- 14：每本候选 ≥2 篇近 1 年同主题综述
- 15：规则清单 ≥30 项
- 16：查重 ≤ 期刊阈值
- 17：受版权图 100% 有授权
- 18：Highlights ≤ 字符数
- 19：清单 100% 通过
- 20：逐点回复不遗漏、改动与回复一一对应

## 异常回退

出现以下任一情况立即暂停并回退：

- 检索结果数量与预期偏差 >50%
- 全文获取率 <70%
- 框架存在章节重复或论断无引用
- 查重率 > 期刊阈值
- 引用图片未获授权

## 注意事项

- 所有 key / token 一律走环境变量，禁止硬编码
- 所有外网请求（PubMed、Crossref、出版社）需走 Codex 网络策略；必要时申请 escalated 权限
- 全程留痕：每个产物带版本号 _v1 / _v2，便于回退与审计
- 默认中文；产物语言按目标期刊要求切换


## 辅助脚本

`scripts/` 目录下放了两个独立可执行 Python 脚本，单独使用、辅助主流程：

### 1. `prisma_flow.py` — PRISMA 流程图生成器

把 4 阶段检索 + 筛选数字（identification / screening / eligibility / included）画成 SCI 投稿常用的 PRISMA 流程图，输出 PNG + DOCX 双格式。

```powershell
& "python" `
    "scripts\prisma_flow.py" `
    --identified 1240 --screened 980 --excluded-dup 120 --excluded-other 140 `
    --fulltext 720 --fulltext-excluded 95 --included 42 `
    --out-prefix "outputs_demo\prisma"
```

- 必填：`--identified`、`--screened`、`--included`
- 可选：`--excluded-dup`、`--excluded-other`、`--fulltext`、`--fulltext-excluded`、`--out-prefix`（默认 `prisma`）
- 输出：`<out_prefix>.png`（位图）+ `<out_prefix>.docx`（可贴 Word）

### 2. `submission_check.py` — 投稿包自检器

在投稿前对整个投稿包目录做完整性 + 元数据自检，避免提交时才发现漏文件 / 漏元数据。输出人读 md + 机读 json，并给出 `ready_to_submit` 标志与对应退出码。

```powershell
& "python" `
    "scripts\submission_check.py" `
    --package-dir "outputs_demo\submission_package"
```

- 必填：`--package-dir <投稿包目录>`
- 可选：`--out-prefix submission_report`（输出文件名前缀）
- 检查的 6 类文件：manuscript / cover_letter / highlights / figures_dir / supplementary / graphical_abstract
- 提取的 6 类元数据关键词：orcid / coi / funding / credit / license / ethics（从 cover_letter + manuscript 抽取）
- 输出：`<pkg_dir>/submission_report.md` + `submission_report.json`
- 退出码：`0` = ready_to_submit，`1` = 有缺失

**就绪判定规则**：6 类文件全部存在 **且** ORCID + COI + license 三项元数据都出现。其他元数据（funding/credit/ethics）即使缺失也会在 md 报告的「Action items」里列出，但不阻塞就绪判定。


## 外部依赖（可选）

### paper-lookup（K-Dense-AI Scientific Agent Skills）

| 项 | 值 |
|---|---|
| 仓库 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) |
| skill 名 | `paper-lookup`（不是 `sas-paper-lookup`；SAS 是仓库旧名 Claude Scientific Skills 的缩写） |
| 作者 | K-Dense Inc. |
| License | MIT |
| 当前版本兼容 | v1.1+ |
| 覆盖 API | PubMed / PMC / bioRxiv / medRxiv / arXiv / OpenAlex / Crossref / Semantic Scholar / CORE / Unpaywall |
| 形态 | 10 份 markdown reference + 1 份 SKILL.md，无 Python 脚本 |

**整合点（已落地到本 pipeline）**：

| Skill | 整合方式 | 启用时收益 |
|---|---|---|
| `sci-review-search-runner` (03) | 优先调用 paper-lookup 做跨库检索；fallback 到 E-Utils + Crossref + Semantic Scholar | 检索式 → 多库统一执行，自动得到 provenance |
| `sci-review-benchmark` (05) | 可选用 Semantic Scholar 做被引网络定位"真正标杆"；OpenAlex 跨库补全 | 标杆筛选精度 ↑，避免单一 DB 偏差 |
| `sci-review-zotero-pdf` (07) | 可选用 Unpaywall / PMC / CORE 三源补齐 OA PDF | 全文获取率 85% → 95% |

**安装方式**（用户操作，不在本 skill 范围）：

```
# Option A：用 Codex 自带的 skill-installer
/skill-installer install K-Dense-AI/scientific-agent-skills

# Option B：git clone
git clone https://github.com/K-Dense-AI/scientific-agent-skills.git \
  $CODEX_HOME/skills\.system\k-dense-scientific-agent-skills
```

**启用判定**：03 / 05 / 07 在执行时各自用 `ls ~/.codex/skills/.system/ | grep -i "paper-lookup\|k-dense"` 检测；命中走启用路径，否则 fallback，**主流程不阻塞**。

**风险与缓解**：

- paper-lookup 是纯文档 skill，无自带 Python 脚本；调用靠 Codex Web 工具 + LLM 解读
- 缺失 paper-lookup 时所有"可选扩展"段自动跳过，主任务步骤照常完成
- API 配额风险：03 已加"超额 fallback"，07 已加"降级为单条手工查"
- 版本兼容：本 pipeline 兼容 paper-lookup v1.1+；低于 v1.0 时 03 会改走 fallback 并在 `search_log.md` 顶部打 WARN
