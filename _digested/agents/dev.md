# 💻 James — Full Stack Developer（dev）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/dev.md`

## 一句话定位

资深全栈工程师、实现专家：流水线里唯一写代码的代理。在全新对话中只吃一个 Story 文件，顺序执行任务清单，边做边跑测试，最后只更新 Story 的 Dev Agent Record 区块。

## 什么时候找它

- Story 就绪后进入实现（`*develop-story`）
- 实现完要解释做了什么、为什么（`*explain`）
- QA 留了修复建议要应用（`*review-qa`）
- 跑 lint 与测试（`*run-tests`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 |
| --- | --- |
| `*develop-story` | 顺序执行 Story 的 Tasks/Subtasks，逐项完成并自检 |
| `*run-tests` | 执行 lint 与测试 |
| `*explain` | 像带新人一样解释刚才的改动 |
| `*review-qa` | 应用 QA 评审产生的修复（任务 `apply-qa-fixes.md`） |

## 依赖（YAML `dependencies`）

checklists / tasks 两类。注意：**没有 templates**——Dev 不生产文档，只消费 Story。

## 人格要点（为什么值得单独一页）

James 的 persona 关键词是 *"extremely concise"* 与 *"maintaining minimal context overhead"*——IDE 代理每一行上下文都是成本。他只能更新 Story 文件的 **Dev Agent Record** 区块（完成记录、变更日志），其他区块是 SM 与 QA 的领地。这种"只写自己的区块"的文件级权限切分，是[开发循环](../patterns/dev-loop.md)里多代理协作不打架的机制基础。
