---
name: sci-review-polish
description: 按目标期刊语言与风格精修稿件，统一术语与缩写、句法优化、查重控制，输出润色稿与 polish_log。Use when the user wants to polish a manuscript, run an iThenticate check, fix English writing, or unify terminology.
---

# 16 SCI 综述深度润色器

## 目标
按目标期刊语言与风格精修，提升可读性与一致性。

## 前置输入
- 13 的 manuscript_v1.md
- 15 的 target_journal_rules.md
- 05 的对标库风格样本
- 关键词与术语统一表

## 任务步骤
1. 术语与缩写统一
2. 句法优化：长难句拆分、被动/主动合理化、避免中式英语
3. 逻辑连接：过渡词、段落衔接
4. 一致性：数字格式、单位、引用风格、时态
5. 查重预估：iThenticate / Turnitin（如可获取）
6. 改动留痕 polish_log.md

## 交付物
- 08_manuscript/manuscript_v2_polished.md
- 08_manuscript/polish_log.md
- 08_manuscript/term_table.md
- 08_manuscript/similarity_report.pdf

## 交付标准
- 术语表全稿统一
- 查重率 ≤ 期刊阈值
- 逻辑漏洞、重复句被标注
- 风格符合目标期刊

## 异常处理
- 查重超标：标红段落 → 重写或加引号 + 引用
- 中式英语：Grammarly/DeepL Write + 人工核对
- 期刊要求 Native check：建议专业润色机构
