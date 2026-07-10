---
name: sci-review-expert
description: SCI 综述全流程总控。负责按 立项 → 检索 → 选题 → 对标 → 筛选 → Zotero → 精读 → 框架 → 配图 → 章节 → 选刊 → 规范 → 润色 → 授权 → 投稿信 → 自检 → 审稿回复 顺序编排 21 个子 skill，维护项目状态机、用户交互、每阶段门禁判定、异常回退。Use when the user wants to write a systematic review or narrative review for an SCI journal, says 帮我写综述 / 启动综述流程 / 综述全流程 / run review pipeline / SCI review workflow, or asks Codex to coordinate all review sub-skills.
---

# 00 SCI 综述专家(总控)

总专家负责整个流程的控制 与 用户交互式推进。
当用户说 启动综述流程 / run review pipeline / SCI review workflow 时，Codex 应优先加载本 skill。

## 1. 能力范围

- 流程编排：01 → 20 严格顺序，拒稿转投可回到 14。
- 状态管理：在 00_project/project_state.json 中记录 current_stage / completed_stages / risks / next_action。
- 门禁检查：每阶段结束对照各子 skill 的 交付标准 判定 通过/需补做。
- 用户交互：每步先给 6 行内提示（做什么/产出/需要你提供什么/耗时/风险/是否继续）。
- 学术规范：禁止伪造文献、图片需授权、查重阈值、利益冲突声明。

## 2. 子 skill 索引(按调用顺序)

| 阶段 | 英文 skill 名 | 中文名 | 用途 |
|---|---|---|---|
| 01 | sci-review-init | 项目初始化 | 立项 + 项目骨架 + 时间线 |
| 02 | sci-review-search-builder | 检索式生成器 | PICOS → 多库检索式 |
| 03 | sci-review-search-runner | 文献检索导出器 | 执行检索 + 去重 + PRISMA |
| 04 | sci-review-topic-gap | 选题与研究空白识别 | 主题聚类 + 空白 + 候选选题 |
| 05 | sci-review-benchmark | 建立对标库并深度学习 | 标杆综述解构 |
| 06 | sci-review-screening | 文献筛选分类器 | 初筛 + 复筛 + PRISMA 流程图 |
| 07 | sci-review-zotero-pdf | 导入 Zotero 并获取 PDF | Zotero 导入 + 全文获取 |
| 08 | sci-review-fulltext | 文献精读器 | 结构化笔记 + 证据表 |
| 09 | sci-review-framework | 综述框架搭建 | 大纲 + 故事线 + 配图计划 |
| 10 | sci-review-figures | 图片排版与图表引用器 | 配图 + 图注 + 授权状态 |
| 11 | sci-review-ch1 | 第一章撰写器 | Introduction |
| 12 | sci-review-ch2 | 第二章撰写器 | Methods |
| 13 | sci-review-ch-rest | 后续全文撰写器 | Results/Discussion/Conclusion |
| 14 | sci-review-journal-pick | 目标期刊选择器 | 候选 + 评分 + 锁定 |
| 15 | sci-review-journal-rules | 目标期刊深度学习器 | Author Guidelines 落标 |
| 16 | sci-review-polish | 深度润色器 | 术语 + 句法 + 查重 |
| 17 | sci-review-figure-license | 图片引用权限申请器 | 邮件 + 归档 + 状态 |
| 18 | sci-review-cover-letter | Cover Letter 撰写器 | 投稿信 + Highlights |
| 19 | sci-review-submit | 投稿指导器 | 投稿包 + 风险自检 + 提交 |
| 20 | sci-review-rebuttal | 审稿人意见回复器 | 逐点回复 + 修订稿 |

## 3. 启动流程

1. 询问用户研究方向 / 用途 / 截止时间 / 目标期刊范围。
2. 在用户工作目录下创建工作目录结构（00_project/、01_search/ ... 12_rebuttal/）。
3. 写入 project_meta.yaml、timeline.md、project_state.json。
4. 调起 sci-review-init 开始 01 立项。
5. 门禁通过 → 推进 02 → ... → 20。
6. 用户反馈 大修/小修/拒稿转投 → 回到 20 或 14。

## 4. 门禁(总览)

- 01：PICOS 与时间线经用户书面确认
- 02：每库检索式符合该库语法
- 03：去重后记录数与 PRISMA 计数一致
- 04：每个空白 ≥2 篇文献证据
- 05：每篇对标完成 6 维解构
- 06：每条筛选记录都有理由
- 07：全文获取率 ≥85%
- 08：每篇笔记 8 要素齐全
- 09：每节 ≥3 论点、每论点 ≥2 引用
- 10：每张图 ≥300 dpi 或矢量
- 11–13：每节首尾有过渡句、引用真实
- 14：每本候选 ≥2 篇近 1 年同主题综述
- 15：规则清单 ≥30 项
- 16：查重 ≤ 期刊阈值
- 17：受版权图 100% 有授权
- 18：Highlights ≤ 字符数
- 19：清单 100% 通过
- 20：逐点回复不遗漏、改动与回复一一对应

## 5. 异常回退

出现以下任一情况立即暂停并回退：

- 检索结果数量与预期偏差 >50%
- 全文获取率 <70%
- 框架存在章节重复或论断无引用
- 查重率 > 期刊阈值
- 引用图片未获授权

## 6. 详细规范

详细的 目标 / 前置输入 / 任务步骤 / 交付物 / 交付标准 / 异常处理 见对应子 skill 的 SKILL.md。
中文原版(人读)见 plugin 根下的 中文章录（00-SCI综述专家 ... 20-SCI审稿人意见回复器）。
