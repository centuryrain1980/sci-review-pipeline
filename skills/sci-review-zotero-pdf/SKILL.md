---
name: sci-review-zotero-pdf
description: 把纳入文献导入 Zotero，批量下载 PDF，定位难获取全文（馆际互借 / 联系作者）。可选用 paper-lookup (K-Dense-AI) 的 Unpaywall/PMC/CORE 三源补齐 OA PDF。Use when the user wants to import references into Zotero, batch-download PDFs, use ILL for fulltext, find open-access PDFs by DOI, or manage citation library for a review.
---

# 07 SCI 导入 Zotero 并获取文献 PDF

## 目标
把 06 纳入的文献导入 Zotero，批量下载 PDF 并定位难获取全文。

## 前置输入
- 06 的 included_studies.csv
- 目标 Zotero 用户库 ID 与集合名
- DOI/标题列表
- 是否安装 paper-lookup（可选依赖，见下）

## 任务步骤
1. 用 Zotero Connector 或 ZotFile/PDF Push 导入
2. 按主题/年份/方法在 Zotero 中建子集合
3. 批量触发 Zotero PDF 自动抓取
4. 导出 pdf_status.csv
5. 写获取策略清单（ILL 平台、预印本、ResearchGate、作者邮箱）
6. 评估无法获取的文献对结果影响

## 可选扩展：paper-lookup（K-Dense-AI）

若 `~/.codex/skills/.system/` 下能找到 paper-lookup，可用它**按 DOI 批量找 OA PDF**，覆盖 Zotero 内置抓不到的那 15%。

**能力 1：Unpaywall 单 DOI 查 OA**
- 输入：DOI 列表（failed_downloads.csv）
- 操作：让 paper-lookup 调 Unpaywall `api.unpaywall.org/v2/<doi>`
- 输出：`04_zotero/oa_unpaywall.csv`（DOI、best_oa_url、license、is_oa）

**能力 2：PMC 全文全文文本（生物医学领域）**
- 输入：DOI 列表（限生物医学）
- 操作：让 paper-lookup 走 PMC ID Converter 把 DOI → PMCID → 全文 XML
- 输出：`04_zotero/oa_pmc.csv`

**能力 3：CORE 跨学科兜底**
- 输入：DOI / 标题列表
- 操作：让 paper-lookup 调 CORE `api.core.ac.uk/v3/search`
- 输出：`04_zotero/oa_core.csv`

**合并策略**：先 Unpaywall（覆盖广），命中即停；未命中 → PMC（生物医学）；仍无 → CORE。命中率通常 85% → 92% → 95%（累计）。

启用与否只影响"全文获取率"，不影响主任务步骤 1-6 的产出。**全文获取率仍是交付标准，但 paper-lookup 是降低漏检率的最快路径**。

## 交付物
- Zotero 集合
- 04_zotero/pdf_status.csv
- 04_zotero/missing_fulltext.md
- 04_zotero/excluded_no_fulltext.md（如有）
- 04_zotero/oa_unpaywall.csv（启用 paper-lookup 时可选）
- 04_zotero/oa_pmc.csv（启用 paper-lookup 时可选）
- 04_zotero/oa_core.csv（启用 paper-lookup 时可选）

## 交付标准
- 全文获取率 ≥85%
- 剩余 15% 有明确获取路径与截止时间
- Zotero 字段齐全
- 缺全文文献对结论影响有敏感性分析

## 异常处理
- Zotero 进程异常：检查 23119 端口；必要时重启
- 出版社反爬：用机构 VPN 或馆际互 ILL
- 作者联系无回复：≥2 次邮件 + ResearchGate + 社交平台
- paper-lookup 未启用：按 Zotero 内置抓取 + 手工 Unpaywall 兜底
- paper-lookup 调用配额用尽：降级为单条 DOI 手工查