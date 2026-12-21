# Sofia — Product Owner

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-po/SKILL.md`

## 一句话定位

**切片者（slicer）**：把任何输入（想法、简报、PRD、会议记录）切成 program → initiative → epic → story 的 ticket 树，维护 Minimal Altitude SOT（单一事实源）、Epic Inception、看板与 REPLAN。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `plan` |
| when | Minimal Altitude SOT、slicing、Epic Inception、board、REPLAN |
| not_when | 开放式产品/UX 探索（新会话里找 John 或 Sally） |
| writes | `<type>-<slug>.md`、`tickets/tickets.toml`、`story-<slug>.md`、`backlog/` |
| after | `bmad-build` |

## 调用要点

- 触发词：找 Sofia / PO；要切片、建树、看板、重规划
- 她是 v7 交付链的**枢纽**：上游一切文档经她蒸馏成可执行的 ticket（`sources:` 由她填）；下游 `after` 直接是 `bmad-build`——她切完，Amelia 就能开工
- `tickets/tickets.toml` 是树的结构化状态文件；`backlog/` 是未排期层
- REPLAN：计划赶不上变化时的重切片入口

## Sarah → Sofia 的变化（对照 v4）

| v4 Sarah | v7 Sofia |
| --- | --- |
| 验证文档一致性（po-master-checklist）+ 分片 | 蒸馏切片 + 树管理（checklist 职能并入 facilitate 的 validate 意图） |
| 产物：分片目录 | 产物：ticket 容器 + `tickets.toml` |
| 编外角色（有 PRD 才有戏） | 交付链必经枢纽（v4 SM 的大部分职能并入） |

## 深入

- 树的层级与收养规则 → [ticket-tree](../system/ticket-tree.md)
- 蒸馏接口 → [context-engineering](../patterns/context-engineering.md)
