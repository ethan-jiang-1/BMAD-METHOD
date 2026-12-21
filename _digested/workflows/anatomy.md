# 交付循环解剖

> [消化层首页](../README.md) · 所属层：workflows ｜ 源码：`skills/method/bmad-build/SKILL.md`、`bmad-retrospective/`、`bmad-walkthrough/`

## 全景图

```text
                ┌─────────── bmad 首席幕僚（判断 + 路由）───────────┐
                │                                                  │
        小改动 ▼                                   复杂工程 ▼
   ┌──────────────┐                    ┌──────────────────────────────┐
   │  Fast Lane   │                    │          Full Depth          │
   │ bmad-build   │                    │ Mary → John → Sally(可选)     │
   │ route:       │                    │   → Winston → Sofia          │
   │  oneshot/full│                    │   （每步 facilitate 引擎产出， │
   │ review:      │                    │    文档进树、蒸馏进 ticket）    │
   │  none/quick/ │                    │        │                     │
   │  thorough    │                    │        ▼                     │
   └──────┬───────┘                    │  story tickets（Sofia 切片）  │
          │                            └────────┬─────────────────────┘
          ▼                                     ▼
   ┌──────────────────────────────────────────────────┐
   │  逐 ticket：bmad-build（计划→码→验证）            │
   │  → bmad-code-review（quick/thorough，或 handoff） │
   │  → bmad-qa-generate-e2e-tests                    │
   ├──────────────────────────────────────────────────┤
   │  Epic 完成 → bmad-retrospective（经验写回）        │
   └──────────────────────────────────────────────────┘
```

## 一次 bmad-build 的内部节拍

`bmad-build` SKILL.md 本体只做一件事：跑一次 `render_skill.py --require-version 2`，把渲染出的工作流照走。内部节拍（由 route/review 参数塑形）：

1. **读 ticket**：全文 + `sources:`（已蒸馏），不回读上游文档
2. **计划**：确认改动面、列出实现步骤（full 档更细）
3. **实现**：写码 + 自测
4. **验证**：按 review 档位跑评审（none 跳过 / quick / thorough）
5. **回写**：ticket 状态、交接说明

HALT 协议贯穿始终：`_bmad/` 缺失或版本不符 → 停下，让 bmad 修装——**永不带病运行**。

## Epic 收尾：retrospective

`bmad-retrospective` 在一个 Epic 完成后跑：哪些估计偏了、哪些蒸馏缺料、哪些门该升档。经验**写回项目**（memory / 定制层），这是官方 "compound engineering that learns and evolves with your project" 的学习回路。

## 项目级走查

`bmad-walkthrough`：给新人（或新代理会话）讲这个项目现在长什么样——树的状态、活跃 initiative、近期交付。`bmad-project-context` 是它的素材提供者。

## 与 v4 的对照

| v4 | v7 |
| --- | --- |
| 六条 workflow YAML（greenfield/brownfield × fullstack/service/ui） | 两条路线 + 调参，项目形态由 altitude 自适应 |
| 每步存文档到 `docs/`，人肉拷贝 | facilitate 引擎直写容器，ticket 蒸馏 |
| 新对话纪律靠人守 | 渲染协议 + ticket `sources:` 使任意会话可接手 |
| epic retrospective "coming soon"（v4 YAML 里的占位） | `bmad-retrospective` 实装 |

## 深入

- ticket 怎么被切片出来 → [sofia](../agents/sofia.md) 与 [ticket-tree](../system/ticket-tree.md)
- 每道门的机制 → [quality-gates](../patterns/quality-gates.md)
