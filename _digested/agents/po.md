# 📝 Sarah — Product Owner（po）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/po.md`

## 一句话定位

技术产品负责人与流程管家：规划阶段的质检员 + 分片执行者。验证 PRD 与架构文档的一致性，跑 PO 主检查单，然后把大文档分片成供 SM 取材的小文档。

## 什么时候找它

- PRD 和架构都写完，要验证一致性（`*execute-checklist-po`）
- 验证通过后执行分片（`*shard-doc`）——这是进入开发循环的闸门
- Story 草稿要验证（`*validate-story-draft {story}`）
- 计划要纠偏（`*correct-course`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*execute-checklist-po` | 跑 PO 主检查单，验证文档一致性 | `execute-checklist` + `po-master-checklist` |
| `*shard-doc {document} {destination}` | 分片大文档 | 任务 `shard-doc.md` |
| `*validate-story-draft {story}` | 验证 SM 写的 Story 草稿 | 任务 `validate-next-story.md` |
| `*create-epic` / `*create-story` | Brownfield 增量 | 任务 `brownfield-create-epic.md` / `brownfield-create-story.md` |
| `*correct-course` | 计划纠偏 | 任务 `correct-course.md` |
| `*yolo` | 切换跳过逐节确认 | — |

## 依赖（YAML `dependencies`）

checklists（`po-master-checklist.md`）/ tasks / templates 三类。

## 在流程中的位置

[规划阶段的收口](../patterns/planning-phase.md)。PO 的两个关键动作——**验证**与**分片**——分别是"规划质量"和"上下文工程"的闸门：前者保证文档互洽，后者把大文档拆成 [SM 可提取](./sm.md)的片段。跳过 PO 直接开发是[常见陷阱](../../_faq_on_digested/README.md)之一。
