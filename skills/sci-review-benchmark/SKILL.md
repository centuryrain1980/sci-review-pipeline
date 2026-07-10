---
name: sci-review-benchmark
description: 找 3–8 篇 标杆综述（同主题/同方法/顶刊），解构其结构、检索策略、章节、图表与写作风格，提炼借鉴清单。可选用 paper-lookup (K-Dense-AI) 做被引/施引网络分析，定位高质量标杆。Use when the user wants to learn from top reviews in a field, benchmark a review against top journals, study high-impact review article structure, or "find highly-cited reviews on X".
---

# 05 SCI 建立综述对标库并深度学习

## 目标
对标 3–8 篇同主题顶刊综述，提炼可借鉴与应避开的要点。

## 前置输入
- 04 确定的最终选题
- 目标期刊范围（可选）
- 已有 seed papers（如有）
- 是否安装 paper-lookup（可选依赖，见下）

## 任务步骤
1. 检索 同主题 + review + 近 3 年 + 顶刊 的综述 5–10 篇
2. 每篇解构卡：研究问题与范围 / 检索策略 / PRISMA 流程 / 章节结构 / 图表清单 / 写作风格 / 亮点与不足
3. 横向对比表 + 借鉴清单
4. 总结 ≥5 条 该怎么做 / 不该怎么做

## 可选扩展：paper-lookup（K-Dense-AI）

若 `~/.codex/skills/.system/` 下能找到 paper-lookup，可解锁 3 个进阶能力；不安装不影响主流程。

**能力 1：用 Semantic Scholar 做被引网络定位"真正标杆"**
- 输入：seed paper 1–3 篇 + "领域 + review"
- 操作：让 paper-lookup 调 Semantic Scholar 拿 seed paper 的"被引列表"，按 venue/citation count 排序 → 筛 top 综述
- 输出：`02_library/benchmark_citation_graph.md`（节点 + 边）

**能力 2：用 OpenAlex 跨库补全"同主题但不同刊"的标杆**
- 输入：seed 综述的标题/主题
- 操作：让 paper-lookup 调 OpenAlex 的 `similar_works` 端点
- 输出：候选标杆清单（避开了单一数据库偏差）

**能力 3：用 Crossref 反查"哪些综述在我之后发表 → 借鉴其更新角度"**
- 输入：本选题关键词 + 起始年
- 操作：让 paper-lookup 调 Crossref 的 `filter=from-pub-date:YYYY` 按时间序
- 输出：`02_library/recent_updates.md`（告诉我这个赛道还在演进的最新 5–10 篇）

启用与否只影响"标杆筛选的精度"，不影响主任务步骤 1-4 的产出。不安装时按"读 seed papers + Google Scholar 手动排序"也能完成。

## 交付物
- 02_library/benchmark_reviews/<name>.md
- 02_library/benchmark_summary.md
- 02_library/benchmark_citation_graph.md（启用 paper-lookup 时可选）

## 交付标准
- 每篇标杆综述完成 6 维解构
- 借鉴清单 ≥5 条，每条具体可执行
- 至少 1 篇为顶刊

## 异常处理
- 同主题综述稀缺：扩展到方法学相似综述
- 顶刊门槛过严：取 Q1 中 IF 最高 3 本
- 标杆综述已包含本选题：调整为更新型综述
- paper-lookup 未启用：忽略所有"可选扩展"段，主任务步骤照常完成
- paper-lookup 调用失败：记录到 `02_library/paper_lookup_errors.md`，不影响主交付