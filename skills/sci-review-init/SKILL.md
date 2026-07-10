---
name: sci-review-init
description: 综述项目初始化。收集研究方向、用途、截止时间、目标期刊范围，建立工作目录结构与 project_meta.yaml / timeline.md / risk_register.md / project_state.json。Use when the user wants to start a SCI review, kick off a systematic review, or set up project meta and timeline.
---

# 01 SCI 项目初始化

## 目标
建立项目骨架、收集基本信息、形成可执行的阶段计划。

## 前置输入
- 研究方向/兴趣关键词
- 综述用途（投稿/课程/基金/毕业/会议）
- 期望时间线（开始日期/截止日期）
- 目标期刊范围（如有）
- 语言、字数上限、是否 OA 偏好

## 任务步骤
1. 与用户对话确认 PICOS 或综述范围
2. 创建工作目录结构 00_project/、01_search/、02_library/、03_screening/、04_zotero/、05_fulltext/、06_framework/、07_figures/、08_manuscript/、09_target_journal/、10_polish/、11_submit/、12_rebuttal/
3. 生成 project_meta.yaml（标题候选 3 个、研究问题、范围、约束、关键词、目标读者）
4. 生成 timeline.md（按 01–20 阶段估时）
5. 生成 risk_register.md
6. 写入 project_state.json 初始状态

## 交付物
- 00_project/project_meta.yaml
- 00_project/timeline.md
- 00_project/risk_register.md
- 00_project/project_state.json
- 工作目录结构

## 交付标准
- PICOS/范围陈述不少于 3 句且无歧义
- 时间线包含所有 21 个阶段
- 风险清单至少 5 条
- 用户已书面确认 PICOS 与时间线

## 异常处理
- 用户无法明确 PICOS：退化为 主题词 + 范围限定词 + 综述类型
- 时间过紧（<4 周）：拆分为预检索+正式检索两轮
- 目标期刊不明：先按大类暂存，进入 14 时再细化
