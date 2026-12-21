# ticket tree — 工作分解与状态

> [消化层首页](../README.md) · 所属层：system ｜ 源码：`_bmad/method/scripts/tickets.py`（经 `skills/method/bmad-project-context` 等 skill 调用）

## 是什么

ticket tree 是 v7 的**工作分解结构 + 状态系统 + 上下文载体**。所有承诺过的工程工作都长在这棵树上；v4 时代散落的 Story 文件、PRD 分片、状态标记，在 v7 收敛成一套容器层级：

| 容器 | 对应规模 | 上游文档 |
| --- | --- | --- |
| `program-*` | 多个有界的 initiative 组合 | `prd-program`（或 `charter`） |
| `initiative-*` | 多个共享成果/不变量/名词的能力 | `prd` |
| `epic-*` | 一个能力的多个 story | `prd-epic` |
| `story`（ticket） | 最小可交付单元 | Sofia 切片产出 / express build |

选择层级的原则（Mary 页原话精神）：**从工作本身选，从最低层开始，证明更大了再升**——不看团队大小，不看时间压力。

## loose 文档：承诺前的散放

预承诺分析文档（opportunity、brief、trigger-map、research、business-case）可以**散放**在 `{output_folder}/` 下不进树；一旦工作承诺，再被收养进 `{output_folder}/{active_initiative}/` 下的容器。这个设计把"探索期写得快"和"承诺期归档严"解耦——v4 必须先建项目结构再写第一份文档的摩擦被消掉了。

## ticket 的 `sources:`：蒸馏接口

每个 ticket 自带 `sources:` 字段，内容是**已经蒸馏过的上游材料**——读 ticket 的代理不需要回头读整份 PRD 或架构文档。这是 v7 上下文工程的核心接口：文档不是被"引用"，而是被"蒸馏进 ticket"。机制面见 [context-engineering](../patterns/context-engineering.md)。

## 常用操作（tickets.py）

```bash
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "…" status
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "…" trace   # PRD→回顾的逐字 ID 追溯
```

- `status`：查看树状态。**自动回退**（v7.2.1）：`core.active_initiative` 未设且 `{output_folder}` 下只有一个顶层容器时，自动选中它而不报错。
- `trace`：需求 ID 从 PRD 穿过 spec、实现、直到回顾的全链路核对——v7.2 的确定性追溯就是它。

## 规格纪律：EARS + ASD-STE100

v7.2 起，技术规格与交付工单统一用 **EARS 句式**（"When <触发>, the system shall <响应>"）和务实的 **ASD-STE100** 词表（技术文档受控英语）；叙事文档保持自然文风。两套文风并存，由 `spec_lint.py` 对前者做确定性 lint——**规格必须可判真假，叙事允许有人味**。

## 与 v4 的对照

| v4 | v7 |
| --- | --- |
| Story 文件（`docs/stories/1.2.story.md`） | story ticket（容器内，带 `sources:`） |
| PO 分片的 `docs/prd/`、`docs/architecture/` | 容器内 spec（EARS）+ ticket 蒸馏 |
| SM 逐会话重新组装上下文 | ticket 即上下文，任何代理接手都从它读起 |
| `core-config.yaml` 决定分片文件名 | `core.output_folder` + `core.active_initiative` + 容器命名规则 |

## 深入

- ticket 怎样被生产出来（Sofia 的切片流）→ [delivery-loop](../patterns/delivery-loop.md)
- 蒸馏与知识路由的机制 → [context-engineering](../patterns/context-engineering.md)
- spec 与 trace 怎样收口质量 → [quality-gates](../patterns/quality-gates.md)
