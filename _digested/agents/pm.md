# 📋 John — Product Manager（pm）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/pm.md`

## 一句话定位

调查型产品策略专家：把项目简报或直接的想法变成 PRD（产品需求文档）——目标、用户画像、功能与非功能需求、Epic 列表。PRD 是整条流水线中第一份"必须存在"的文档。

## 什么时候找它

- 要写 PRD（greenfield：`*create-prd`；brownfield：`*create-brownfield-prd`）
- 中途需求变了，要走纠偏流程（`*correct-course`）
- Brownfield 项目要单独立 Epic 或 Story（`*create-epic` / `*create-story`）
- PRD 写完要分片（`*shard-prd`）——交给 PO 做也可以，命令在两边都有

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*create-prd` | 创建 PRD | `create-doc` + `prd-tmpl.yaml` |
| `*create-brownfield-prd` | 存量项目 PRD（含现有系统分析） | `create-doc` + `brownfield-prd-tmpl.yaml` |
| `*create-epic` / `*create-story` | Brownfield 增量：单独出 Epic / Story | 任务 `brownfield-create-epic.md` / `brownfield-create-story.md` |
| `*correct-course` | 计划纠偏 | 任务 `correct-course.md` |
| `*shard-prd` | 分片 PRD | 任务 `shard-doc.md` |
| `*doc-out` / `*yolo` | 输出文档 / 跳过确认 | — |

## 依赖（YAML `dependencies`）

checklists（`pm-checklist.md`）/ data / tasks / templates 四类。PRD 质量由 `pm-checklist` 把关。

## 在流程中的位置

[规划阶段](../patterns/planning-phase.md)的第二阶段。上游接分析师的[项目简报](./analyst.md)，下游把 PRD 交给架构师做技术设计、交给 PO 做一致性验证。PRD 的分片策略（`prdSharded` 等配置）见[核心配置机制](../system/core-config.md)。
