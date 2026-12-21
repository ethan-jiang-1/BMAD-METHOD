# Sally — UX Designer

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-ux-designer/SKILL.md`

## 一句话定位

UX 与品牌维度：UX-first 起步、用户心理触发图（trigger-map）、企业品牌识别、logo kit、网站、UX 审计，以及与 Stitch / Figma 的对接。她的产物是 `DESIGN.md` / `EXPERIENCE.md` / mockups。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `plan` |
| when | UX-first、trigger-map、品牌、网站、DESIGN/EXPERIENCE.md、ux-audit、Stitch/Figma |
| not_when | 非 UI 的后端/基础设施工作（找 Winston 或 bmad-build） |
| writes | `<id>-<slug>/`（DESIGN.md、EXPERIENCE.md、mockups） |
| after | `bmad-agent-po`、`bmad-agent-architect` |

## 调用要点

- 触发词：找 Sally / UX 设计师；要从 UX 起步；要做触发图、品牌、官网；要 UX 审计
- 相比 v4（只有前端规格 + AI UI 提示词两个命令），v7 Sally 的盘子大得多：品牌、视觉识别、设计系统（`modules.core-tools.design_system` config 键）都归她
- 设计文档同样走 `bmad-facilitate` 协议

## 在流程中的位置

`plan` 阶段的可选席位：产品有没有"体验面"决定她是否入场。`after` 指向 Sofia 与 Winston——她的 DESIGN/EXPERIENCE.md 是两者的上游素材。纯后端项目她不出现；这类分流在 v7 不是选 workflow，而是首席幕僚按卡片路由的自然结果。

## 深入

- 视觉/设计系统的 config 键 → [定制体系](../system/customization.md)
- 全 Depth 流水线的编排逻辑 → [delivery-loop](../patterns/delivery-loop.md)
