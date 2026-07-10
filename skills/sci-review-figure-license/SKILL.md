---
name: sci-review-figure-license
description: 对非自创且非开放许可的图发起授权申请，写邮件模板、跟踪回复、维护 license_status.csv。Use when the user wants to request figure permission, write a copyright permission email, or track image licenses for a manuscript.
---

# 17 SCI 图片引用权限申请器

## 目标
对受版权保护图发起授权申请，跟踪进度。

## 前置输入
- 10 的 figure_captions.md 中标为 需授权 的图
- 原图来源信息
- 出版社授权政策页
- 申请人姓名、机构邮箱、稿件标题

## 任务步骤
1. 列出需授权图清单 license_requests/<FigID>_info.md
2. 写授权申请邮件模板（英文/中文）
3. 通过邮箱发送（用户授权后用本地邮件客户端，或生成 .eml 文件）
4. 归档对方回复
5. 维护 license_status.csv
6. 对授权未获 / 超时未回的图：通知 10 重做

## 交付物
- 07_figures/license_requests/
- 07_figures/license_status.csv
- 07_figures/license_summary.md

## 交付标准
- 每张受版权保护图都有书面授权或可引用证据
- 无法获得的图改为自制/重绘/删除并通知 10
- 授权状态 100% 可追溯
- 邮件有礼貌、专业、含完整使用信息

## 异常处理
- 出版社无回复：≥2 次邮件 + RightsLink 平台
- 收费过高：评估自制成本与收益
- 期刊允许 CC BY 但要求注明：补规范引用文字
