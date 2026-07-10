---
name: sci-review-journal-pick
description: 用 LetPub / Elsevier Finder / Springer Suggester 找候选期刊，按 scope/IF/速度/费用/风险五维评分，推荐 3 主推 + 2 备选。Use when the user wants to pick a target journal for a review, compare IF and review speed, or shortlist journals in a field.
---

# 14 SCI 目标期刊选择器

## 目标
从候选期刊中筛出最匹配 3–5 本。

## 前置输入
- 综述主题、范围、目标读者
- 用户偏好：IF 区间、审稿周期、是否 OA、版面费上限
- 当前稿件状态

## 任务步骤
1. 用 LetPub / Web of Science Master Journal List / Elsevier Journal Finder / Springer Journal Suggester 搜候选 10–20 本
2. 过滤：scope 匹配 + IF/分区 + 审稿周期 + 费用 + 综述比例
3. 每本候选 期刊卡片（5 维）
4. 多维评分 fit_score.csv
5. 推荐 主推 3 + 备选 2，用户确认后锁定

## 交付物
- 09_target_journal/journal_shortlist.md
- 09_target_journal/fit_score.csv
- 09_target_journal/locked_journal.md

## 交付标准
- 每本候选期刊 ≥2 篇近 1 年同主题综述证据
- 评分含范围、IF、速度、费用、风险 五维
- 用户已确认最终主投期刊

## 异常处理
- 主题跨学科：拆分子主题分别匹配
- 候选太少：放宽 IF 区间
- 候选太多：先按 scope 筛掉 50%
