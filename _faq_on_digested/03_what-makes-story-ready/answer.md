# Story/ticket 怎样才算"能直接开工"？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：质量

## 直接回答

v7 的验收线只有一条：**接手的代理不回读上游文档就能开工**——`sources:` 蒸馏完整、验收条款是 EARS 句式、体量是 bmad-build 一次运行吃得下的。

## 三条验收线

### 1. `sources:` 蒸馏完整

ticket 的 `sources:` 是切片时写死的"这个 ticket 需要知道的一切"。抽查方法：假装自己是 Amelia，只读 ticket 全文开工——凡是发现"还得去翻 PRD 某节"的瞬间，就是 `sources:` 的缺口，打回 Sofia 补蒸馏。v4 时代"Dev 不贴 Story 全文就瞎做"的坑，在 v7 变成"蒸馏缺料"——同一条病根，新位置。

### 2. 验收条款是 EARS 且可追溯

story ticket 的验收条款用 EARS 句式（`When <trigger>, the system shall <response>`）——`spec_lint.py` 能确定性验证格式；每条带需求 ID，`tickets.py trace` 能核对它从 PRD 一路到实现、回顾的链路。判定标准：**这条款能不能被 lint + trace 无歧义处理**。"优化用户体验"式的条款在 v7 活不过 spec_lint。

### 3. 体量 = 一次 build 运行

一个 story ticket 对应 `bmad-build` 一次端到端运行。超大 ticket 拆分是 Sofia 的职责（`not_when` 里写着她管切片）；如果你发现自己在给 build 会话"续命"，是切片错了，不是 build 不行。

## 工具链

- Sofia 侧：`validate` 意图过 facilitate 引擎
- 你的侧：读 ticket → 假装开工 → 断点即缺口
- 机器侧：`spec_lint.py`（格式）+ `tickets.py trace`（链路）

## 一句话

v4 问"Story 文件信息全不全"，v7 问"**蒸馏到位没、条款可判真假没**"——标准更严了，但检查是机器辅助的。

## 继续阅读

- 蒸馏接口的机制 → [context-engineering](../../_digested/patterns/context-engineering.md)
- EARS 与 trace → [quality-gates](../../_digested/patterns/quality-gates.md)
- 源码：[`_bmad` 的 spec_lint/tickets 脚本](../../skills/method/bmod-method/bmod.toml)
