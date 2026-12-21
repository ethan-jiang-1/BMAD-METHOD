# 为什么老要开新对话，省 token 不行吗？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：上下文

## 直接回答

复用上下文省的是 token，赔的是质量：窗口越满，注意力越散，输出越差。BMAD 把记忆外置到文件里，新对话本来就不需要旧对话。

## 机制

同一个对话跑完 SM → Dev → 下一个 SM，上下文里堆了：上一个 Story 全文、实现细节、报错、来回讨论。典型规模 50k+ tokens（基线：原 `_docs/12` 陷阱 1 的量级）。后果：

- 模型注意力被旧内容稀释，新 Story 的指令遵循变差
- 旧 Story 的实现细节"渗入"新 Story，产生不该有的耦合
- 响应变慢、成本变高，而质量更低——三头都亏

## BMAD 的设计本来就是为空上下文准备的

这是关键：**你不需要旧对话**。规划阶段的知识已经被 PO 分片进 `docs/prd/` 与 `docs/architecture/`；SM 从分片文档提取，写出自足的 Story 文件（含 Dev Notes：前课、数据模型、API、文件位置、测试要求）。Dev 拿到的是"不问人就能开工"的完整世界——这正是[上下文工程化](../../_digested/patterns/context-engineering.md)的全部目的。

所以正确的心智模型是：**对话是用完即弃的执行器，文件才是记忆。** 每个代理一轮新对话（workflow notes 里反复写的 "(New Chat)"）不是浪费，是设计。

## 例外与实操边界

1. **同一代理、同一任务的连续追问**（比如 PO 正在逐节确认 PRD）不必开新对话——任务没完成，状态在交互里。
2. **Roo Code 等 IDE 的特殊模式**可以在单对话内模拟多代理切换（基线：`_docs/04` 记载的 Roo Code 变体），代价是上下文纪律要自己守。
3. ** SM 的 Yolo 模式**跳过的是逐节确认，不是新对话纪律——两回事。

## 一句话

上下文不是资产是负债：BMAD 花那么大力气把知识写进文件，就是为了让你能随手扔掉对话。

## 继续阅读

- [Story 怎样才算能直接开工](../03_what-makes-story-ready/answer.md)：文件记忆的具体标准
- 机制详解：[`../_digested/patterns/context-engineering.md`](../../_digested/patterns/context-engineering.md)
