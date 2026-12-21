# 🎨 Sally — UX Expert（ux-expert）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/ux-expert.md`

## 一句话定位

用户体验设计师与 UI 专家：负责前端规格说明（Front-end Spec）、线框与原型思路，并能生成面向 AI 的前端 UI 提示词。

## 什么时候找它

- 项目有 UI，需要在架构设计之前（或并行）定义前端体验
- 要产出前端规格说明喂给架构师的前端架构模板
- 想让 AI 生成初始 UI（`*generate-ui-prompt`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*create-front-end-spec` | 创建前端规格说明 | `create-doc` + `front-end-spec-tmpl.yaml` |
| `*generate-ui-prompt` | 生成 AI 前端提示词（如喂给 v0/Lovable） | 任务 `generate-ai-frontend-prompt.md` |

这是命令最少的规划代理——职责边界清晰：体验与规格，不碰代码。

## 依赖（YAML `dependencies`）

data / tasks / templates 三类。

## 在流程中的位置

[规划阶段](../patterns/planning-phase.md)中可选的一环，介于[分析师](./analyst.md)与[架构师](./architect.md)之间。有没有 UI 决定选哪条 workflow：`greenfield-fullstack` / `greenfield-service` / `greenfield-ui`（见 [workflows 层](../workflows/README.md)）。团队配置里不要 UI 时（`team-no-ui`、`team-ide-minimal`）她不进场。
