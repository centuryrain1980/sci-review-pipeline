---
name: sci-review-rebuttal
description: 应对大修/小修/拒稿转投的审稿意见，逐点回复、生成修订稿与改动定位表，保留 track changes。Use when the user wants to respond to reviewer comments, write a rebuttal letter, prepare a revised manuscript, or handle a major/minor revision.
---

# 20 SCI 审稿人意见回复器

## 目标
应对大修/小修/拒稿转投三类审稿意见，逐点回复并产出修订稿。

## 前置输入
- 审稿意见原文（PDF/截图/文字）
- 稿件当前版本
- 审稿轮次、回复截止时间
- 编辑信（如有）

## 任务步骤
1. 解析审稿意见：按审稿人 #1/#2/#3 分组，编号每条
2. 写 response_table.csv
3. 写 rebuttal_letter.md：致谢 / 总体回复 / 逐点回复 / 附修订说明页
4. 写 point_by_point_response.md
5. 写 revised_manuscript_v2.md（带高亮 + 修订说明页）
6. 重大新增分析（敏感性、亚组）单独小节
7. 不同意审稿人时给文献/数据证据
8. 校对所有回复 → 用户审阅 → 投稿系统提交

## 交付物
- 12_rebuttal/rebuttal_letter.md
- 12_rebuttal/point_by_point_response.md
- 12_rebuttal/response_table.csv
- 12_rebuttal/revised_manuscript_v2.md
- 12_rebuttal/change_log.md
- 12_rebuttal/rebuttal_submission_log.md

## 交付标准
- 逐点回复不遗漏、不合并异议
- 不同意时给文献/数据证据，态度礼貌
- 改动与回复一一对应（页码/行号）
- 修订稿保留 track changes
- 重大新增分析有专门小节
- 截止时间前 24h 提交

## 异常处理
- 多名审稿人意见冲突：分别回复并指明取舍
- 审稿人要求补实验：评估可行性；不可行时给数据/文献替代证据
- 拒稿转投：进入 14 重新选刊
- 超时未回：申请延期（多数期刊允许 1–2 次）
