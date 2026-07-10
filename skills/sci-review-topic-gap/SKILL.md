---
name: sci-review-topic-gap
description: 从检索结果中识别主题聚类、热度时间线、研究空白与候选选题。Use when the user wants to identify research gaps, find hot topics, cluster references, or pick a review topic with novelty scoring.
---

# 04 SCI 选题与研究空白识别

## 目标
识别研究热点、争议、方法学空白与缺口，输出可执行选题。

## 前置输入
- 03 的去重结果
- 01 的研究问题
- 可选 5–20 篇 seed papers

## 任务步骤
1. 主题聚类（k=5–10）
2. 时间线：按发表年份统计主题热度
3. 共现分析：高频关键词、作者、机构
4. 空白识别：≥3 个空白，每条带 证据来源 + 重要性 + 可综述角度
5. ≥3 个候选选题，按 新颖度 + 范围可行性 + 目标期刊匹配度 评分
6. 与用户讨论并圈定最终选题

## 交付物
- 02_library/topic_landscape.md
- 02_library/research_gaps.md
- 02_library/candidate_topics.md

## 交付标准
- 每个研究空白 ≥2 篇文献证据，至少 1 篇近 3 年
- 候选选题覆盖近 1 年尚未被综述充分覆盖的方向
- 评分表含三维分数与加权总分
- 用户已圈定最终选题

## 异常处理
- 结果数量不足以聚类：扩检索或定性归纳
- 主题太分散：收敛到 3–5 个一级主题
- 选题与目标期刊不匹配：调换期刊或重做选题
