# 存量项目从哪一步接入？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：存量

## 直接回答

大增强走 PRD-First（先记录现状再规划），小增强直接造 Story。判断标准是"这次改动会不会碰到你理解外的模块"。

## 两条路径

### 路径 A：PRD-First（大项目 / 深水区改动）

```text
architect *document-project   →  现状文档（基线记录）
pm *create-brownfield-prd     →  含"现有系统概述+风险评估"的 PRD
architect *create-brownfield-architecture → 增强架构 + 迁移计划
po 验证与分片                 →  之后照常进开发循环
```

关键差异在模板族：`brownfield-prd-tmpl` / `brownfield-architecture-tmpl` 强制写**回归风险**与**迁移计划**——greenfield 模板没有这两节，因为新项目没有"会碰坏的东西"。

### 路径 B：Direct Enhancement（小增强 / 熟区改动）

跳过规划段：`pm` 或 `po` 的 `*create-story` / `*create-epic`（任务 `brownfield-create-story.md` / `brownfield-create-epic.md`）直接产出增量 Story，进开发循环。适合：加一个端点、改一个页面、你完全理解的那块代码的小改。

## 怎么选

| 信号 | 走哪条 |
| --- | --- |
| 要动你读不懂的模块 | A（先让 document-project 替你读懂） |
| 涉及数据迁移 / 架构变更 | A（回归风险必须成文） |
| 单点功能增强，边界清晰 | B |
| 团队还没装 BMAD，先试水 | B（成本最小的一条入口） |

## 存量特有的纪律

1. **现状文档是资产不是作业**：`document-project` 的产出会变成后续所有 Story 的 Dev Notes 素材，值得花一轮好会话。
2. **回归风险优先于功能风险**：QA 的[风险画像](../../_digested/patterns/test-architect.md)在这里最值钱。
3. **每 Story 一提交**（坑 4）在存量项目里从"建议"升级为"生存必需"——回滚粒度决定你敢不敢跑。

## 一句话

存量项目的核心问题不是"怎么规划新功能"，是"怎么把旧系统的知识搬进代理的世界"——两条路径都服务于这件事。

## 继续阅读

- [什么项目该用 BMAD](../01_can-i-skip-planning/answer.md)：上游选型
- 机制详解：[`../_digested/patterns/brownfield.md`](../../_digested/patterns/brownfield.md)
- 源码：[`bmad-core/workflows/brownfield-fullstack.yaml`](../../bmad-core/workflows/brownfield-fullstack.yaml)
