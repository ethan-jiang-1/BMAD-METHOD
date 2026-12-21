# workflows — 交付循环与路线

> [消化层首页](../README.md) · 所属层：workflows

v4 的六条 workflow YAML 在 v7 退役了。**v7 没有"流程文件"**——工作流是运行时**渲染**出来的（`render_skill.py`），路线是调用参数（`route` / `review`），编排是首席幕僚按 `[skill.help]` 卡片的即时路由。这一层讲"一条工作从进门到收口的路线选择"。

## 三条路线

| 路线 | 入口 | 适用 | 深入 |
| --- | --- | --- | --- |
| **Fast Lane** | `bmad-build` / `bmad-build-auto` | 有界改动：一个 bug、一个 feature、一个 story ticket（裸 id 即可） | [delivery-loop](../patterns/delivery-loop.md) |
| **Full Depth** | `bmad` → 六专家 | 复杂工程：想法→契约→切片→逐 ticket 交付 | [delivery-loop](../patterns/delivery-loop.md) |
| **维护与回顾** | `bmad-retrospective`、`bmad-walkthrough`、`bmad-review` | Epic 完成后复盘、项目走查、通用评审 | 本页下节 |

Fast Lane 与 Full Depth 的详细解剖（路由参数、门的档位、与 v4 的对照）集中在 [delivery-loop](../patterns/delivery-loop.md)，此处不重复。

## 路线内的可调档位（v4 没有的东西）

| 档位 | 取值 | 语义 |
| --- | --- | --- |
| `route` | `oneshot` / `full` | build 的工作流深度 |
| `review` | `none` / `quick` / `thorough` | 评审档（"跳过评审" = none） |
| `fixes` | `handoff`（no-code 模式） | 评审不动手，只出交接清单 |
| `interactive` | `false` | CI/bot 场景自动降级，不反问 |

路线是**渲染期固化**的——代理看到的永远是删干净的直线协议，没有运行期分支判断。

## 外部追踪器

官方模块的产物默认落在 `_bmad/` 的 output 目录；用 Linear / Jira / GitHub Issues 的团队按 post_install 消息指路：定制 Sofia（PO）或让 bmad 帮你配——**树的结构不变，落的地址换**。

## 深入

- 两车道全解剖 → [delivery-loop](../patterns/delivery-loop.md)
- 收口门与档位 → [quality-gates](../patterns/quality-gates.md)
- v4 六条 workflow 的退役记录 → [_change_log 0002](../_change_log/0002-v4-to-v7-agent-skills.md)
