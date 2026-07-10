---
name: sci-review-search-runner
description: 执行多库检索、合并去重、导出 RIS/CSV/BibTeX 元数据与摘要、记录 PRISMA 计数。优先调用可选的 paper-lookup (K-Dense-AI) 做跨库统一检索,否则 fallback 到 E-Utils + Crossref + Semantic Scholar。Use when the user wants to run a literature search, deduplicate references, export from PubMed/WoS/Scopus, build a PRISMA identification count, or "look up papers on X", "find DOI", "who cites this paper".
---

# 03 SCI 文献检索导出器

## 目标
执行检索、合并去重、导出元数据，准备筛选。

## 前置输入
- 02 的检索式与目标数据库
- 检索日期、起止年份
- 是否纳入会议/预印本
- 导出格式（RIS/CSV/BibTeX/EndNote XML）
- 是否安装 paper-lookup（可选依赖，见下）

## 可选依赖：paper-lookup（K-Dense-AI）

`paper-lookup` 是 K-Dense-AI `scientific-agent-skills` 仓库中的纯文档 skill（MIT, v1.1+），封装 10 个学术 API 的端点与最佳实践：**PubMed / PMC / bioRxiv / medRxiv / arXiv / OpenAlex / Crossref / Semantic Scholar / CORE / Unpaywall**。**若用户机器已安装（`~/.codex/skills/.system/` 下能找到 paper-lookup 相关目录），优先用它做跨库检索；否则 fallback 到下面的传统路径**。

安装方式（用户操作，非本 skill 范围）：

```
# Option A：用 Codex 自带的 skill-installer
/skill-installer install K-Dense-AI/scientific-agent-skills

# Option B：git clone
git clone https://github.com/K-Dense-AI/scientific-agent-skills.git \
  ~/.codex/skills/.system/k-dense-scientific-agent-skills
```

启用路径 vs 传统路径对照：

| 环节 | 启用 paper-lookup | 未启用（fallback） |
|---|---|---|
| 跨库主题检索 | 把"主题 + 限定 + 数据库偏好"喂给 paper-lookup，由其选择 PubMed/OpenAlex/Semantic Scholar 组合 | 手工跑 PubMed E-Utils + OpenAlex + Crossref 三套 API |
| DOI / PMID / arXiv ID 解析 | 让 paper-lookup 路由到 Crossref / PMC ID Converter | 手工调对应数据库端点 |
| 全文链接 | 由 paper-lookup 调 Unpaywall / PMC / CORE | 调 Unpaywall + Europe PMC |
| 引用图（施引/被引） | Semantic Scholar 一次完成 | 手工拼 S2 API + 翻页 |
| 输出格式 | paper-lookup 的标准 provenance block | 本 skill 的 `search_log.md` 自行记录 |
| 风险 | 多一层间接 + 依赖外部 skill | API 调用细节自己维护 |

启用 paper-lookup 时的额外交付：`01_search/provenance.md`（每个 paper 至少含来源数据库、端点 URL、参数、检索时间、记录数）。

判定是否启用：先 `ls ~/.codex/skills/.system/ | grep -i "paper-lookup\|k-dense"`；命中则走启用路径，否则走 fallback。两条路径的"任务步骤 + 交付物 + 交付标准 + 异常处理"完全相同，只是执行体不同。

## 任务步骤
1. 在每个数据库中运行检索式
2. 用 Zotero 或 EndNote 合并去重，保留 DOI 优先
3. 导出字段：title/author/year/journal/volume/issue/pages/abstract/DOI/keywords/类型
4. 记录 PRISMA 计数
5. 备份检索日志

## 交付物
- 01_search/results_dedup.csv
- 01_search/results_dedup.ris 或 .nbib
- 01_search/prisma_counters.json
- 01_search/search_log.md

## 交付标准
- 每库独立记录命中数和检索式
- 去重后唯一记录数 = PRISMA screening 初值
- 导出可被 Zotero/EndNote 导入
- 摘要字段覆盖 ≥80%

## 异常处理
- 摘要缺失：调用 Crossref/Unpaywall/OpenAlex 补全
- 去重冲突：保留 DOI 完整者；仍冲突人工裁定
- 检索失败/超时：分页重试
- paper-lookup 未启用：按 fallback 路径继续；不要阻塞主流程
- paper-lookup 调用失败：记录到 `search_log.md`，回退到手工 API 调用 1 次