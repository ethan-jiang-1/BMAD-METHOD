# John — Product Manager

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-pm/SKILL.md`

## 一句话定位

产品契约的作者：产品探索、PRD（program / initiative / epic 三级）、pitch、原型计划、发布计划。他的 PRD 是 EARS 规格链路的源头——`tickets.py trace` 从他的需求 ID 一路穿到回顾。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `plan` |
| when | Product discovery and PRDs（program / initiative / epic 级） |
| not_when | 有界单 story（找 bmad-build）；轻量简报（Mary 打底然后 Sofia） |
| writes | `{output_folder}/{active_initiative}/<id>-<slug>/` 下的文档 |
| after | `bmad-agent-po`、`bmad-agent-ux-designer`、`bmad-agent-architect` |

## 调用要点

- 触发词：找 John / PM；要产品教练、PRD、需求、pitch、原型计划、发布计划
- 文档类需求转调 `bmad-facilitate`（PRD 模板在引擎的模板库里，可被 `_bmad/custom/facilitate-templates/` 扩展）
- 需求写法服从规格纪律：EARS 句式 + 受控词表（叙事章节保留自然文风）——见 [quality-gates](../patterns/quality-gates.md)

## 在流程中的位置

Full Depth 的契约签订者：上游接 Mary 的简报（或直接的想法），下游 `after` 指向 Sofia（切片）、Sally（UX）、Winston（架构）。product discovery（开放探索）归他；**有界**的改动别烦他——那是 bmad-build 的领地。

## 深入

- PRD 的层级怎么选 → [ticket-tree](../system/ticket-tree.md)
- 需求 ID 怎样被全程追溯 → [quality-gates](../patterns/quality-gates.md)
