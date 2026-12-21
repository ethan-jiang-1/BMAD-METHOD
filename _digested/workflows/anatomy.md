# workflow 骨架解剖

六条 [workflow](./README.md) 共享同一副骨架。以最长的 `greenfield-fullstack.yaml` 为参照逐段拆解；其余五条是它的裁剪版（去前端环节、换模板名）。

> [消化层首页](../README.md) · 所属层：workflows ｜ 源文件：`bmad-core/workflows/*.yaml`

## 骨架总览

```text
── 规划段（Web UI 里跑） ──────────────────────────
analyst      → project-brief.md        （可选整段）
pm           → prd.md                  （requires: brief）
ux-expert    → front-end-spec.md       （可选整段；fullstack/ui 才有）
ux-expert    → v0_prompt               （条件步骤：user_wants_ai_generation）
architect    → *-architecture.md       （requires: prd [+ front-end-spec]）
pm           → 更新 prd.md             （条件步骤：架构建议改需求）
── 验证段 ────────────────────────────────────────
po           → 跑 po-master-checklist 验证全部产物
various      → 有问题回到对应代理修
── 分片段（进入 IDE 的闸门） ──────────────────────
po           → shard_documents → docs/prd/ 与 docs/architecture/
── 开发段（IDE 里跑，每 Story 一轮新对话） ─────────
sm           → create_story → story.md（Draft）
analyst/pm   → 评审草稿               （可选）
dev          → implement_story（新对话）→ 状态 Review
qa           → review_implementation  （可选）→ Done / 留清单
dev          → 处理 QA 清单           （条件步骤）
── 收尾段 ────────────────────────────────────────
repeat       → SM → Dev → QA 循环直到 Epic 完成
po           → epic_retrospective     （可选）
```

## YAML 字段语义

| 字段 | 含义 |
| --- | --- |
| `sequence[].agent` | 这一步由谁执行；`various` 表示"视问题而定" |
| `creates` / `updates` / `validates` | 这一步对什么文档做什么 |
| `requires` | 上游依赖：缺了就不该开工 |
| `optional_steps` / `optional: true` | 可跳过 |
| `condition` | 进入该步骤的触发条件（人判断） |
| `notes` | 给人的操作提示，含"存到哪"（SAVE OUTPUT 惯例：拷到项目 `docs/`） |
| `handoff_prompts` | 阶段交接时可直接粘贴的提示词 |
| `flow_diagram` | mermaid 全景图 |

## 值得注意的设计

1. **文档是接口。** 每步的 `requires`/`creates` 都是文件名，不是对话状态——这让 Web/IDE 两个环境能靠 `docs/` 目录交接。
2. **条件步骤都由人判定。** `condition:` 字段（如 `architecture_suggests_prd_changes`）没有执行器，是人读 notes 后决定走不走——workflow 是协议，不是程序。
3. **分片是独立的、显式的一步。** 它不属于规划也不属于开发，是环境切换的闸门（机制见[上下文管理策略](../patterns/context-engineering.md)）。
4. **Story 循环强制新对话。** notes 里反复写 "(New Chat)"——见 [FAQ：为什么必须开新对话](../../_faq_on_digested/README.md)。

## 差异速查

| | fullstack | service | ui |
| --- | --- | --- | --- |
| 前端规格（ux-expert） | ✓ | ✗ | ✓ |
| 架构模板 | `fullstack-architecture-tmpl` | `architecture-tmpl` | `front-end-architecture-tmpl` |
| v0/Lovable 支线 | ✓ | ✗ | ✓ |
| brownfield 变体额外要求 | 先 `document-project` 记录现状，用 `brownfield-*` 模板族 | 同左 | 同左 |
