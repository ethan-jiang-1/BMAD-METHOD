# 🧙 BMad Master（bmad-master）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/bmad-master.md`

## 一句话定位

万能任务执行器：不带独立人格，直接执行任何 BMad 资源——任务、模板、检查单、分片。需要"一次性动作"而不想切换人格时用它。

## 什么时候找它

- 想用一个代理干很多杂事（它的 `whenToUse` 原话：comprehensive expertise across all domains）
- 跑一次性任务，不需要人格扮演
- 想开 KB 模式查 BMad 方法论本身（`*kb` 加载 `data/bmad-kb.md` 问答）
- 分片文档、执行检查单、出文档——它全都能做，只是没有领域人格加持

## 命令表（提炼自 YAML）

| 命令 | 做什么 |
| --- | --- |
| `*create-doc {template}` | 用指定模板出文档（不带模板名则列出可用模板） |
| `*execute-checklist {checklist}` | 跑检查单（不带名则列出可用项） |
| `*shard-doc {document} {destination}` | 分片文档 |
| `*task {task}` | 直接执行任意任务 |
| `*document-project` | 记录现有项目 |
| `*kb` | 切换 KB 模式（加载 `bmad-kb.md` 问答） |
| `*doc-out` / `*yolo` / `*exit` | 输出 / 跳过确认 / 退出 |

## 依赖（YAML `dependencies`）

checklists / data / tasks / templates / **workflows** 五类——覆盖面最大的代理（连 workflow 都挂在他名下）。

## 与 bmad-orchestrator 的分工

两者都"什么都能干"，区别在[编排层](./bmad-orchestrator.md)：orchestrator 是 Web UI 里的**入口壳**（按需变身为专家人格），master 是**裸执行器**（不变身，直接干活）。团队打包里两者总是隐式在场，见[运行时架构](../system/runtime.md)。
