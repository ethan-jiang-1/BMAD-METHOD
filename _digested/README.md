# BMAD-METHOD 体系解读

这是对 [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)（v7，Agent Skills 架构）的结构化解读。它不逐句翻译 `skills/` 里的 SKILL.md，而是回答几个更大的问题：这套系统怎样组织工作、为什么收敛成一个首席幕僚加模块生态、ticket tree 为什么是上下文的载体、每个机制在源码里的位置。单设一层 [FAQ](../_faq_on_digested/README.md) 按操作者的问题组织判断与动作。

> **一句话理解：** BMAD v7 是一套把"敏捷交付"翻译成 Agent Skills 的协议集。一个 `bmad` 首席幕僚负责路由与安装，小改动走 Fast Lane 直达 Amelia 的端到端构建，复杂工程走 Full Depth 让六专家把想法变成带 EARS 规格与逐字追溯的 ticket tree。

## 五分钟心智模型

一切从 `bmad` 开始（"hey bmad" / `/bmad`）——它是顾问、路由器和安装管理员。之后按改动大小分两条路：

```text
你的一句话 / 变更请求
  → bmad 首席幕僚：判断这活多大
  │
  ├─ Fast Lane（小改动）
  │     → bmad-build：Amelia 端到端——计划、写码、评审、验证
  │
  └─ Full Depth（复杂工程）
        → Mary：机会 / 简报 / 商业论证（可先散放，承诺后收养）
        → John：PRD（initiative / program 级）
        → Sally：UX 先行（触发图 / 品牌 / 规格，可选）
        → Winston：架构 spine
        → Sofia：切片——program→initiative→epic→story ticket
        → Amelia × bmad-build：逐 ticket 实现
        → bmad-code-review + bmad-qa-generate-e2e-tests：收口
        → bmad-retrospective：回顾
```

所有产物落进 **ticket tree**（`program-* / initiative-* / epic-* / story` 容器），每个 ticket 的 `sources:` 已经把上游文档蒸馏过——代理的世界从"读整份 PRD"变成"读蒸馏后的 ticket"。技术规格用 EARS 句式 + ASD-STE100 词表，`spec_lint.py` 和 `tickets.py trace` 提供确定性校验与 PRD→回顾的逐字 ID 追溯。

支撑主线的四条原则：

| 原则 | 解决什么问题 | 去哪里深入 |
| --- | --- | --- |
| **单点入口** | 谁来判断活多大、该谁出场——不靠人记流程 | [philosophy](./patterns/philosophy.md) |
| **文档即上下文** | 代理的记忆放在哪——ticket tree 的 sources 蒸馏 | [context-engineering](./patterns/context-engineering.md) |
| **统一文档引擎** | 写 / 改 / 验文档为什么全走同一个 bmad-facilitate | [facilitate-engine](./patterns/facilitate-engine.md) |
| **确定性收口** | "做完了"凭什么信——lint、trace、评审、e2e 各买到什么 | [quality-gates](./patterns/quality-gates.md) |

## 选择阅读深度

### 只用五分钟

读 [核心设计哲学](./patterns/philosophy.md)。首席幕僚、两条车道、模块生态的理由都在那一页。

### 用二十分钟建立结构

1. [仓库目录地图](./system/repo-layout.md)：五模块、Python 工具链、dogfood 安装。
2. [SKILL.md 解剖](./system/skill-anatomy.md)：frontmatter、bmod.toml、customize.toml、脚本。
3. [代理索引](./agents/README.md)：按手头情境找到该出场的角色。

### 深入机制

`system/` 回答"系统由哪些部分组成、每部分的范围和代价"，`patterns/` 回答"机制为什么这样设计、具体怎样运作"。

部件：[安装与运行时](./system/installation-runtime.md)（`_bmad/`、四平台、分支策略）、[定制体系](./system/customization.md)（`_bmad/custom/` 覆盖链）、[ticket tree](./system/ticket-tree.md)（容器层级 + EARS + trace）。

机制：[交付循环](./patterns/delivery-loop.md)（两条车道怎么走、门在哪里）、[模块生态](./patterns/modules-ecosystem.md)（模块目录、marketplace、自定义模块）。

## 按问题找入口

| 你想理解什么 | 先读 | 再读 |
| --- | --- | --- |
| 这套系统整体怎样运转？ | [philosophy](./patterns/philosophy.md) | [delivery-loop](./patterns/delivery-loop.md) |
| 一个 skill 里都有什么？ | [skill-anatomy](./system/skill-anatomy.md) | [SKILL.md 样例](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-analyst/SKILL.md) |
| 该让谁出场？ | [代理索引](./agents/README.md) | 对应角色单页 |
| 工作怎么分解、状态放哪？ | [ticket-tree](./system/ticket-tree.md) | [delivery-loop](./patterns/delivery-loop.md) |
| 装到我的项目里之后怎样工作？ | [installation-runtime](./system/installation-runtime.md) | [customization](./system/customization.md) |
| 别人的领域能不能接进来？ | [modules-ecosystem](./patterns/modules-ecosystem.md) | [skill-anatomy](./system/skill-anatomy.md) |
| 怎样用才不会踩坑？ | [FAQ](../_faq_on_digested/README.md) | 各 pattern 页 |
| v4 → v7 发生了什么？ | [Change Log 0002](./_change_log/0002-v4-to-v7-agent-skills.md) | [`_plan-02`](./_change_log/_plan-02-v7-digest-rewrite.md) |

## 边界

- 本目录只描述**当前行为与当前结构**（基线：v7.2.1，2026-12）。版本对比与历史只在 [_change_log](./_change_log/README.md)。
- 源码说当前行为，digest 说结构与理由，FAQ 说操作者的判断与动作。三者不互相冒充，维护规则见 [MAINTAINING](./MAINTAINING.md)。
- 引用源码用仓库相对路径（如 `skills/method/bmad-build/SKILL.md`），方便直接跳转核对。
