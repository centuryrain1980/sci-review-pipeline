---
name: sci-review-search-builder
description: 把研究问题转成 PubMed / Web of Science / Scopus / Embase / Cochrane 等数据库可复用的检索式，含概念块拆分、同义词/MeSH 补全、布尔组合与每库语法适配。Use when the user wants to build a literature search string, design a systematic search strategy, generate PubMed or WoS queries, or needs MeSH/Emtree terms.
---

# 02 SCI 检索式生成器

## 目标
把研究问题转成可在多数据库复用的检索式。

## 前置输入
- 01 的研究问题、PICOS、关键词
- 目标数据库清单
- 起始年份（默认近 10 年）
- 语言限制（如英文）

## 任务步骤
1. 概念拆解：2–4 个概念块
2. 收集每个概念块的同义词、缩写、单复数、MeSH/Emtree 词
3. 块内 OR 组合，整体 AND 组合
4. 按数据库语法转写（PubMed tiab/MeSH；WoS TS=+NEAR；Scopus TITLE-ABS-KEY；Embase /exp+:ab,ti）
5. 输出每库 1 套检索式，附预计命中数区间
6. 与用户确认是否补充灰色文献/手工检索

## 交付物
- 01_search/search_strings.md
- 01_search/search_log.md
- 01_search/concept_table.md

## 交付标准
- 每库检索式符合该库语法，可直接复制执行
- 总命中数预估 200–5000
- 已确认是否需要预印本、会议、灰色文献

## 异常处理
- 命中过少：放宽同义词/缩写/扩大年份
- 命中过多：加更严格 MeSH/研究类型过滤/NOT 排除
- 跨库语法差异：按字段标签逐库校对
