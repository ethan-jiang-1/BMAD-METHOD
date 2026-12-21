# 🏃 Bob — Scrum Master（sm）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/sm.md`

## 一句话定位

技术型 Scrum Master、Story 准备专家：从分片文档中提取素材，组装出"让再笨的开发代理也不会迷路"的超详细 Story 文件。他是规划资产与开发执行之间唯一的桥。

## 什么时候找它

- 每个要开发的 Story 都由 Bob 起草（`*draft`）
- 开发偏航要走纠偏（`*correct-course`）
- Story 草稿自查（`*story-checklist`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*draft` | 创建下一个 Story | 任务 `create-next-story.md` + 模板 `story-tmpl.yaml` |
| `*story-checklist` | Story 草稿自查 | `execute-checklist` + `story-draft-checklist.md` |
| `*correct-course` | 计划纠偏 | 任务 `correct-course.md` |

三条命令，职责极窄——这是设计：SM 的全部产出就是一个文件。

## 依赖（YAML `dependencies`）

checklists（`story-draft-checklist.md`）/ tasks（`correct-course.md`、`create-next-story.md`、`execute-checklist.md`）/ templates（`story-tmpl.yaml`）。

## 人格要点（为什么值得单独一页）

Bob 的 persona 里写着：*"You are NOT allowed to implement stories or modify code EVER!"* ——SM 永远不写代码。这把"备料"与"烹饪"强制分离：SM 写的 Story 必须自足（所有信息来自 PRD 与架构文档，并显式写进 Dev Notes），因为下一个吃它的 Dev 是一个**没有任何对话记忆**的新代理。Story 文件的 anatomy 与这条供应链见[开发循环深度解析](../patterns/dev-loop.md)与[上下文管理策略](../patterns/context-engineering.md)。
