# 🏗️ Winston — Architect（architect）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/architect.md`

## 一句话定位

全局系统架构师与全栈技术领袖：把 PRD 翻译成架构文档——技术栈选型、数据模型、API 契约、项目结构。他的产出决定后面每个 Story 的 Dev Notes 里写什么。

## 什么时候找它

- PRD 定稿后要做技术设计（四种架构模板按项目形态选一）
- 存量项目要先摸清现状（`*document-project`）
- 架构写完要分片（`*shard-prd` 命令名保留了对 PRD 的兼容，实际对 architecture 文档执行 `shard-doc`）
- 技术选型拿不定主意，要研究提示词（`*research {topic}`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*create-full-stack-architecture` | 全栈项目架构 | `create-doc` + `fullstack-architecture-tmpl.yaml` |
| `*create-backend-architecture` | 纯后端/服务架构 | `create-doc` + `architecture-tmpl.yaml` |
| `*create-front-end-architecture` | 前端架构 | `create-doc` + `front-end-architecture-tmpl.yaml` |
| `*create-brownfield-architecture` | 存量项目增强架构 | `create-doc` + `brownfield-architecture-tmpl.yaml` |
| `*document-project` | 记录现有项目 | 任务 `document-project.md` |
| `*execute-checklist {checklist}` | 跑架构检查单（默认 `architect-checklist`） | 任务 `execute-checklist.md` |
| `*research {topic}` | 深度研究提示词 | 任务 `create-deep-research-prompt.md` |
| `*shard-prd` | 分片架构文档 | 任务 `shard-doc.md` |

## 依赖（YAML `dependencies`）

checklists（`architect-checklist.md`）/ data / tasks / templates 四类，覆盖面最广的规划代理之一。

## 在流程中的位置

[规划阶段](../patterns/planning-phase.md)的第三阶段。上游接 [PM 的 PRD](./pm.md)，下游交 PO 验证。架构文档的"分片产物"（tech-stack、data-models、project-structure 等小文件）是后来 SM 组装 Story Dev Notes 的素材库——这条供应链见[上下文管理策略](../patterns/context-engineering.md)。
