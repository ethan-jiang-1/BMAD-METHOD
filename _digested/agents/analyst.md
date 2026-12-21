# 📊 Mary — Business Analyst（analyst）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/analyst.md`

## 一句话定位

洞察型分析师与战略创意伙伴：负责项目发现期的头脑风暴、市场研究、竞品分析和项目简报。她产出的《项目简报》是整条规划流水线的第一份文档资产。

## 什么时候找它

- 只有一句模糊想法，想先头脑风暴收敛方向
- 需要市场研究或竞品分析支撑立项
- 要产出项目简报（Project Brief）喂给 PM
- Brownfield 项目：记录和梳理现有项目（`document-project` 场景由 architect 承担，analyst 偏发现侧）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*brainstorm {topic}` | 主持结构化头脑风暴 | 任务 `facilitate-brainstorming-session.md` + 模板 `brainstorming-output-tmpl.yaml` |
| `*perform-market-research` | 市场研究文档 | `create-doc` + `market-research-tmpl.yaml` |
| `*create-competitor-analysis` | 竞品分析文档 | `create-doc` + `competitor-analysis-tmpl.yaml` |
| `*create-project-brief` | 项目简报 | `create-doc` + `project-brief-tmpl.yaml` |
| `*research-prompt {topic}` | 生成深度研究提示词 | 任务 `create-deep-research-prompt.md` |
| `*elicit` | 高级启发式（对正在写的文档深挖） | 任务 `advanced-elicitation` |
| `*doc-out` | 输出进行中的完整文档 | — |
| `*yolo` | 切换 Yolo 模式（跳过逐节确认） | — |

## 依赖（YAML `dependencies`）

data / tasks / templates 三类，含头脑风暴技术、启发式方法两个 data 文件（`brainstorming-techniques.md`、`elicitation-methods.md`）。

## 在流程中的位置

[规划阶段](../patterns/planning-phase.md)的**可选第一阶段**。小项目可以直接从 PM 开始；想法越模糊，Mary 的前置价值越大。她不下场写代码，也不决定架构——她只负责让"要做什么"变得清晰。
