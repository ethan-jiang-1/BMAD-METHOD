# 存量项目从哪一步接入？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：存量

## 直接回答

v7 有专门的存量通道：**`bmad-ingest` 吃进现有代码库，`bmad-deep-recon` 侦察陌生仓库，v6 项目走 `bmad migrate`**。接入点不再是 v4 的"先 document-project 再写 brownfield PRD"，而是让代理先建立项目上下文，再按改动大小选路线。

## 三条接入路径

### 路径 A：v6 项目 → `bmad migrate`

项目里有 v6 时代的 `_bmad/` 或 spec 目录？`bmad migrate`（`references/migrate.md`）+ `migrate_v6.py --fold-specs` 把旧工件折进 v7 的 ticket tree。v7.2.1 修了同名伴生文件的大小写陷阱——旧 spec 不会丢。v4（npm 安装）项目：先升 v6（`V6.12` 分支维护的安装线）再 migrate。

### 路径 B：陌生代码库 → 侦察后走常规路线

1. `bmad-deep-recon` 深度侦察：架构、接缝、模式摸清
2. `bmad-project-context` 固化项目上下文
3. 之后改动走 [选型判断](../01_can-i-skip-planning/answer.md)：有界走 Fast Lane，需要架构变更找 Winston

### 路径 C：已理解的熟库 → 直接 Fast Lane

熟模块的小改动不需要任何仪式：裸 ticket id 或一句描述喂 `bmad-build`。回归风险由 review 档位兜底（动数据/认证的至少 `quick`）。

## 存量特有的纪律

1. **侦察产物进上下文，不进会话**——recon 的结论经 `bmad-project-context` 固化，后续任何会话可取用，别让一次性的侦察对话变成唯一记忆
2. **架构变更必须有 spine**——Winston 的 `when`（technical seams / ADR / security）在存量项目里比 greenfield 更常触发
3. **trace 是回归安全网**——需求 ID 链路核对（`tickets.py trace`）在"改动碰了旧需求"场景里价值最高

## 一句话

存量项目的核心问题从来不是"怎么规划新功能"，是"旧系统的知识怎么进入代理世界"——v7 把这件事做成了三个具名 skill。

## 继续阅读

- [什么项目该用 BMAD](../01_can-i-skip-planning/answer.md)：上游选型
- 模块与定制 → [modules-ecosystem](../../_digested/patterns/modules-ecosystem.md)
- 源码：[`skills/core-tools/bmad/references/migrate.md`](../../skills/core-tools/bmad/references/migrate.md)
