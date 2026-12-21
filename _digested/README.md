# BMAD-METHOD 体系解读

这是对 [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) 的结构化解读。它不逐句翻译 `bmad-core/` 里的 agent 与 YAML，而是回答几个更大的问题：这套系统怎样组织工作、为什么把规划做成文档资产、上下文为什么是核心资源、每个机制在源码里的位置。单设一层 [FAQ](../_faq_on_digested/README.md) 按操作者的问题组织判断与动作。

> **一句话理解：** BMAD 是一套把"敏捷团队"翻译成 AI 代理人格的协议集。规划代理（分析师/PM/架构师/PO）把想法做成可分片的文档资产，SM 把文档资产压成超详细 Story，开发代理在干净上下文里一次只吃一个 Story，QA 用风险与追溯收口质量。

## 五分钟心智模型

大多数工作沿一条主线前进：

```text
一句话想法
  → 分析师（可选）：头脑风暴 / 市场研究 / 项目简报
  → PM：PRD（目标、用户、功能与非功能需求、Epic 列表）
  → 架构师：架构文档（技术栈、数据模型、项目结构、API 契约）
  → PO：验证文档一致性，然后分片（Shard）——大文档拆成小而自足的单元
  → SM：从分片文档提取素材，生成超详细 Story 文件（含 Dev Notes 与任务清单）
  → Dev：开一个全新对话，只加载 Story 文件，逐任务实现并自检
  → QA（可选）：风险画像 / 测试设计 / 需求追溯 / NFR 评审
  → 下一个 Story：回到 SM
```

规划在 Web UI 里跑（大上下文、按角色分对话），实现在 IDE 里跑（直接改代码）。两个环境靠文件交接，不靠对话记忆。

支撑这套主线的四条原则：

| 原则 | 解决什么问题 | 去哪里深入 |
| --- | --- | --- |
| **代理化规划** | 为什么先规划后编码，为什么规划交给"人设化"的代理 | [核心设计哲学](./patterns/philosophy.md) |
| **上下文工程化** | Story 文件为什么长那样，代理的世界里该有什么 | [上下文管理策略](./patterns/context-engineering.md) |
| **流程与门** | 一个 Story 怎样从 SM 流到 Dev 再收口，质量门在哪里 | [开发循环深度解析](./patterns/dev-loop.md) |
| **双环境架构** | Web 规划与 IDE 实现各买什么，IDE 集成怎样落地 | [IDE 集成机制](./system/ide-integration.md) |

完整部件图见 [系统架构总览](./system/repo-layout.md)。

## 选择阅读深度

### 只用五分钟

读 [核心设计哲学](./patterns/philosophy.md)。它把两条创新（代理化规划、上下文工程化）和"Vibe CEO"工作模式放在同一页里。

### 用二十分钟建立结构

1. [系统架构总览](./system/repo-layout.md)：先知道仓库里每个目录负责什么。
2. [代理系统设计](./system/agent-anatomy.md)：agent 文件怎样用一段 YAML 定义一个人格。
3. [技能索引](./agents/README.md)：按手头情境找到该出场的代理。

### 深入机制

`system/` 回答"系统由哪些部分组成、每部分的范围和代价是什么"，`patterns/` 回答"这个机制为什么这样设计、具体怎样运作"。

先看部件：

1. [仓库目录地图](./system/repo-layout.md)：bmad-core 八类资源与 common 回退。
2. [代理文件解剖](./system/agent-anatomy.md)：YAML 块、命令表、依赖声明。
3. [模板与任务系统](./system/templates-tasks.md)：`create-doc` 怎样把 YAML 模板变成文档。
4. [核心配置机制](./system/core-config.md)：`core-config.yaml` 如何决定文档分片与输出位置。
5. [运行时架构](./system/runtime.md)：CLI、构建器、依赖解析器、安装器四件套。
6. [项目安装与使用](./system/installer.md)：装进你的项目之后长什么样。
7. [实际使用走通一遍](./system/usage-walkthrough.md)：从安装到 QA 评审的完整七步演示。
8. [IDE 集成机制](./system/ide-integration.md)：`@pm`、`/pm`、agent rule 各自的真实原理。

再看机制：

- [规划阶段详解](./patterns/planning-phase.md)：分析 → PRD → 架构 → PO 验证与分片。
- [开发循环深度解析](./patterns/dev-loop.md)：SM 备料 → Dev 实现 → QA 收口。
- [上下文管理策略](./patterns/context-engineering.md)：新对话纪律、提取工程化、文档分片。
- [测试架构师角色](./patterns/test-architect.md)：QA 为什么是顾问而不是守门员。
- [Brownfield 开发模式](./patterns/brownfield.md)：存量项目怎样接进这条流水线。
- [扩展包生态系统](./patterns/expansion-packs.md)：覆盖级联与领域扩展。

## 按问题找入口

| 你想理解什么 | 先读 | 再读 |
| --- | --- | --- |
| 这套系统整体怎样运转？ | [系统架构总览](./system/repo-layout.md) | [核心设计哲学](./patterns/philosophy.md) |
| 一个 agent 文件里都有什么？ | [代理文件解剖](./system/agent-anatomy.md) | [代理系统设计](./system/agent-anatomy.md) |
| 该让哪个代理出场？ | [代理索引](./agents/README.md) | 对应的 [agent 单页](./agents/README.md) |
| Story 文件为什么是系统的中心？ | [上下文管理策略](./patterns/context-engineering.md) | [开发循环深度解析](./patterns/dev-loop.md) |
| 规划产物之间什么关系？ | [规划阶段详解](./patterns/planning-phase.md) | [模板与任务系统](./system/templates-tasks.md) |
| 装到我的项目里之后怎样工作？ | [项目安装与使用](./system/installer.md) | [IDE 集成机制](./system/ide-integration.md) |
| 存量项目能用吗？ | [Brownfield 开发模式](./patterns/brownfield.md) | [扩展包生态系统](./patterns/expansion-packs.md) |
| 怎样用才不会踩坑？ | [FAQ](../_faq_on_digested/README.md) | 各 pattern 页的收尾一节 |
| 上游最近变了什么？ | [Change Log](./_change_log/README.md) | 影响矩阵指向的页面 |

## 边界

- 本目录只描述**当前行为与当前结构**。版本对比与历史写进 [_change_log](./_change_log/README.md)。
- 源码说当前行为，digest 说结构与理由，FAQ 说操作者的判断与动作。三者不互相冒充，维护规则见 [MAINTAINING](./MAINTAINING.md)。
- 引用源码时用仓库相对路径（如 `bmad-core/agents/sm.md`），方便直接跳转核对。
