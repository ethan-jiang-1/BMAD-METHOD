# 怎么让这套流程更省？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：成本

## 直接回答

三刀：环境分治（Web 规划 + IDE 开发）、可选步骤大胆跳（分析师段、QA 段、v0 支线）、团队最小化（`team-ide-minimal`）。

## 第一刀：环境分治

规划放 Web UI（大上下文、按角色天然分对话），开发放 IDE（直接改代码、实时验证）。这不是偏好是成本结构：规划代理要吞整份 PRD + 架构，大窗口单位成本更低；而 IDE 会话短、任务小，只为实现付费。双环境机制见 [IDE 集成](../../_digested/system/ide-integration.md)。

## 第二刀：workflow 的可选步骤

六条 workflow 里大量步骤标着 `optional` / `condition`，全是合法的省钱开关：

| 可跳过 | 省什么 | 失去什么 |
| --- | --- | --- |
| analyst 整段（brief 之前） | 一到两轮大会话 | 想法收敛度；需求清晰时无损失 |
| UX 规格 + v0 支线 | 两轮会话 | 前端质量起点（service 项目本来就没有） |
| Story 草稿评审 | 一轮会话 | 一道质量闸（有 PO 验证兜底） |
| QA 评审 | 每 Story 一轮 | 顾问式质量门；你的测试还在 |
| Epic 回顾 | 一轮会话 | 经验沉淀 |

**不建议跳**：PO 验证与分片（上下文工程的地基）、每 Story 新对话（纪律，见[问 02](../02_why-new-chat/answer.md)）。

## 第三刀：团队与模型分层

1. 安装时选 `team-ide-minimal`（po + sm + dev），QA/UX 按需单叫。
2. 模型按阶段分：规划可以用性价比档位，实现与评审用强档位——不同任务买不同确定性。
3. `*yolo` 模式跳过逐节确认，规划文档的会话轮数显著下降；代价是你放弃了逐节把关，文档完成后要自己读一遍。

## 一句话

省钱的正确姿势是砍"判断冗余"（重复确认、用不上的角色），不是砍"上下文基建"（分片、新对话）。

## 继续阅读

- [什么项目该用 BMAD](../01_can-i-skip-planning/answer.md)：最激进的省钱是别用
- workflow 可选步骤全表：[`../_digested/workflows/anatomy.md`](../../_digested/workflows/anatomy.md)
