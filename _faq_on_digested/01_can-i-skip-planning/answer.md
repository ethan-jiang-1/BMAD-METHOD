# 什么项目该用 BMAD，什么项目别用？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：选型

## 直接回答

错了兜不住、要长期维护、多人参与的项目用 BMAD；一次性脚本、纯探索原型、明天就扔的代码别用。

## 判断标准

上游 workflow 里的 `decision_guidance` 写了六个"何时使用"信号（`bmad-core/workflows/greenfield-fullstack.yaml`）：生产级应用、多人参与、需求复杂、需要完整文档、长期维护、企业/面向客户。反过来，全部相反时就不值得。

实用简化成一个变量：**这个项目错了能不能兜住？**

| 兜得住 | 兜不住 |
| --- | --- |
| 原型验证一个想法 | 要上生产 |
| 单人玩具项目 | 多人协作 |
| 下周就重写 | 要维护半年以上 |
| 需求一句能说清 | Epic 要拆十几个 Story |

左列：跳过规划代理，直接让 IDE 代理写，甚至跳过 BMAD。右列：走完整流水线。

## 中间态怎么选

1. **只有一个 epic 的小项目**：跳过分析师，PM 直出 PRD → 架构 → PO 分片，开发循环照常。
2. **有 UI 但团队极小**：`team-ide-minimal`（po + sm + dev），QA 和 UX 按需单叫。
3. **纯后端 / 纯前端**：选对应 workflow（`greenfield-service` / `greenfield-ui`），别扛 fullstack 的完整序列。

## 别用 BMAD 的典型信号

- 你说不出"做完"长什么样——先自己想清楚，或找[分析师](../../_digested/agents/analyst.md)头脑风暴，而不是上全套流程。
- 项目生命周期小于一周。
- 唯一产出是探索性代码，答案拿到就扔。

## 一句话

规划成本是一种保险，保费与项目失败代价成正比时才值得买。

## 继续阅读

- [为什么老要开新对话](../02_why-new-chat/answer.md)：决定用之后的第一条纪律
- workflow 选型表：[`../_digested/workflows/README.md`](../../_digested/workflows/README.md)
- 源码：[`bmad-core/workflows/greenfield-fullstack.yaml`](../../bmad-core/workflows/greenfield-fullstack.yaml)（`decision_guidance` 段）
