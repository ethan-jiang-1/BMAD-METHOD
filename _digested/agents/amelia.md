# Amelia — Developer

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-dev/SKILL.md`、`skills/method/bmad-build/SKILL.md`

## 一句话定位

开发职能的双层结构：**Amelia 是顾问人格**（选 build/review 深度、给卡住的运行解障、无人值守循环的引导），**实际端到端编码在 `bmad-build` skill**（计划 → 写码 → 评审 → 验证一次跑完）。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `implement` |
| when | 选择 build/review 深度、给运行解障、无人值守循环引导 |
| not_when | 单个 story 的直接编码执行（找 bmad-build） |
| after | `bmad-build`、`bmad-code-review`、`bmad-retrospective` |

## bmad-build 的四条路由

调用时可选，渲染器据此固化工作流：

| 路由 | 取值 | 语义 |
| --- | --- | --- |
| `route` | `oneshot` / `full` | 快速一次过 / 完整流程 |
| `review` | `none` / `quick` / `thorough` | 评审深度（"跳过评审" = none） |

明确不接的活（SKILL.md 原话）：小 ignore 文件、纯 typo、纯格式化、配置卫生类的无风险机械维护；只记录已有工作的版本控制操作。

## James → Amelia 的变化（对照 v4）

| v4 James | v7 Amelia |
| --- | --- |
| 新对话 + 手贴 Story 文件 + `*develop-story` | 裸 ticket id 即可开工（`sources:` 已蒸馏） |
| 只更新 Story 的 Dev Agent Record 区块 | ticket 内回写状态；`bmad-code-review` 独立评审 |
| `*explain` / `*run-tests` 命令 | build 工作流内含验证段；深度按 route/review 档位 |
| "extremely concise" 人设约束 | 渲染式工作流（`render_skill.py --require-version`），版本闸保新鲜 |

## 无人值守

`bmad-build-auto` 是自动版：配合无人值守循环（Amelia 的 `when` 提到 "unattended loop guidance"），适合批量消化 backlog。CI / bot 调用时评审门自动降级 `interactive=false`。

## 深入

- Fast Lane 全流程 → [delivery-loop](../patterns/delivery-loop.md)
- 评审门与档位语义 → [quality-gates](../patterns/quality-gates.md)
