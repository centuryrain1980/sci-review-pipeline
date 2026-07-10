---
name: sci-review-figures
description: 制作综述所需图（PRISMA、概念图、时间线、证据汇总表、机制图），输出矢量+位图双版本并管理图注与授权状态。Use when the user wants to make PRISMA flow diagram, draw a conceptual figure, build an evidence summary table, or design figures for a review.
---

# 10 SCI 综述图片排版与图表引用器

## 目标
制作综述所需的所有图，管理引用授权。

## 前置输入
- 09 的 figure_plan.md
- 08 的 evidence_table.csv
- 06 的 PRISMA 计数
- 目标期刊的图规范

## 任务步骤
1. 制定 风格指南（字体、配色、字号、线宽）
2. 制作图：Fig1 PRISMA / Fig2 概念图 / Fig3 主题时间线 / Fig4 证据汇总表 / ...
3. 输出矢量 + 位图（≥300 dpi）双版本
4. 命名 Fig<n>_<keyword>.<ext>
5. 写 figure_captions.md：题 + 说明 + 数据来源 + 引用授权状态
6. 引用授权状态字段必填：CC BY / CC0 / 出版社允许 / 需申请 / 自制

## 交付物
- 07_figures/figures/
- 07_figures/figure_captions.md
- 07_figures/style_guide.md

## 交付标准
- 每张图 ≥300 dpi 或矢量
- 编号与正文出现顺序一致
- 图注信息齐全
- 引用授权状态 100% 填写

## 异常处理
- 缺乏作图工具：用 Python matplotlib/seaborn/plotly/Graphviz 兜底
- 需重绘受版权图：进入 17 申请授权，无授权则自制同义图
- 颜色无障碍：补一个色盲安全版本
