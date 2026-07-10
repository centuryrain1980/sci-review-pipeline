---
name: sci-review-fulltext
description: 对每篇纳入文献做结构化精读，提取 8 要素笔记与横向证据表，标注可入综述的论点。Use when the user wants to extract data from PDFs, build an evidence table for a review, do structured reading notes, or align papers to a review framework.
---

# 08 SCI 文献精读器

## 目标
对每篇纳入文献做结构化精读，提取可入综述的数据点。

## 前置输入
- 07 中已下载的 PDF
- 06 的纳入清单
- 综述所需变量清单

## 任务步骤
1. 每篇生成 reading_notes/<citekey>.md（目的/PICOS/方法/主要结果/局限性/启示）
2. 横向汇总 evidence_table.csv
3. 标记 需复查 PDF 第 X 页 的不确定项
4. 与 09 框架对齐：每篇标注其能支撑的框架小节

## 交付物
- 05_fulltext/reading_notes/<citekey>.md
- 05_fulltext/evidence_table.csv
- 05_fulltext/coverage_matrix.md

## 交付标准
- 每篇笔记 8 要素齐全
- 横向表覆盖综述变量，缺失率 ≤20%
- 不确定项带 PDF 页码引用
- 每篇标注 1–3 个可入综述的论点

## 异常处理
- PDF 扫描件/无文本：OCR（Adobe / ABBYY / tesseract）
- 数值缺失：联系作者或采用文中报告的近似值并标注
- 表格过大：拆分为多个子表
