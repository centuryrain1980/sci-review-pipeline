---
name: sci-review-screening
description: 按 PRISMA 2020 流程做文献初筛（标题/摘要）与复筛（全文），双人筛选并算 kappa，输出 PRISMA 流程图与最终纳入清单。Use when the user wants to screen references by inclusion/exclusion criteria, build a PRISMA flow diagram, or do dual-reviewer screening.
---

# 06 SCI 文献筛选分类器

## 目标
按纳入/排除标准做标题摘要初筛 + 全文复筛。

## 前置输入
- 03 的去重结果
- 01 的研究问题
- 显式 纳入/排除 标准

## 任务步骤
1. 准备筛选表 screening_decisions.csv
2. 标题/摘要初筛：双人独立筛选 → 讨论冲突 → 记录 kappa
3. 全文复筛：双人独立筛选 → 记录排除原因
4. 绘制 PRISMA 2020 流程图
5. 汇总 included_studies.csv
6. 记录方法学质量备注

## 交付物
- 03_screening/screening_decisions.csv
- 03_screening/prisma_flow.png / .docx
- 03_screening/included_studies.csv
- 03_screening/screening_notes.md

## 交付标准
- 初筛每条都有决策与理由
- 复筛 2 人独立；无第二人时附敏感性分析
- PRISMA 数字闭环
- 排除原因分布图 ≥5 类

## 异常处理
- kappa<0.4：回到 01 修订纳入/排除标准
- 全文获取困难：先 07 再筛
- 文献量过大（>5000）：分批筛选并按 PRISMA-S 记录
