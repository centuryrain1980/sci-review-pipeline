---
name: sci-review-journal-rules
description: 把锁定期刊的 Author Guidelines 逐条落到稿件上，输出 ≥30 项可勾选规则清单与差异处置。Use when the user wants to check journal submission guidelines, align a manuscript to a target journal, or build a compliance gap list.
---

# 15 SCI 目标期刊深度学习器

## 目标
把锁定期刊的 作者指南 逐条落到我们稿件上。

## 前置输入
- 14 锁定的目标期刊
- 期刊官网 Author Guidelines PDF/网页
- 近期 5 期同类型综述 2–3 篇

## 任务步骤
1. 抓取 Author Guidelines：摘要类型/字数、正文结构、关键词数、参考文献格式、图分辨率、表格规范、补充材料、伦理声明、利益冲突、CRediT、字数限制
2. 与近期发表综述对比，验证实际执行差异
3. 输出 target_journal_rules.md（结构化清单 ≥30 项）
4. 输出 compliance_gap.md：差异清单（改/不改/申请豁免）

## 交付物
- 09_target_journal/target_journal_rules.md
- 09_target_journal/compliance_gap.md
- 09_target_journal/sample_compare.md

## 交付标准
- 清单条目 ≥30 项、可勾选
- 差异项 100% 有处置建议
- 至少 1 篇近期发表综述作为对照

## 异常处理
- 期刊指南更新：核对最近 3 个月版本
- 规则冲突（指南 vs 实际操作）：以近期发表文章为准并标注
- 补充材料规则特殊：单独建 sup_materials_plan.md
