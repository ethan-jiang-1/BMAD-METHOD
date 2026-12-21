# 上下文工程：蒸馏、路由与渲染

> [消化层首页](../README.md) · 所属层：patterns ｜ 源码：`_bmad/scripts/knowledge.py`、`render_skill.py`、ticket `sources:`

## 一句话

v7 的上下文策略是三件套：**知识路由**（knowledge.py 的 digest）、**蒸馏接口**（ticket 的 `sources:`）、**渲染即版本**（render_skill.py）——对话永远不是记忆的存放地。

## 1. 知识路由：`--digest`

`bmad` 首席幕僚回答任何"help"类问题前，必须先跑 `knowledge.py --digest` 并**全文阅读**（协议原话：不许 head/grep 截断——截断会丢模块、跨模块 Slots 和末尾的 Topics）。digest 是把所有已装模块的路由信息（各 skill 的 `[skill.help]` 卡片）压成一份紧凑 Markdown：每模块一个 routing block，含 phase / when / not_when / writes / after。

设计取舍：**路由判断基于卡片，不基于内容全文**。上下文里进的是几百行的路由表，不是几 MB 的 skill 全文；真要看某个 skill，按卡片指路再加载。

## 2. 蒸馏接口：ticket 的 `sources:`

文档之间的引用在 v7 不叫"参考"，叫**蒸馏**：Sofia 切片时把 PRD / 架构 / 研究材料中与本 ticket 相关的结论**直接写进** ticket 的 `sources:`，交接时接手的代理读 ticket 就够了（bmad-build 的入口协议明说：读 ticket 全文、从它开工，"its sources are already distilled into it"）。

这条接口消掉了 v4 最大的上下文陷阱：Dev 每次都要"PRD 相关章节 + 架构相关章节 + 前一个 Story 教训"手动组装。v7 里组装是一次性的（切片时），消费是零思考的（读 ticket）。

## 3. 渲染即版本：`render_skill.py`

`bmad-build` / `bmad-code-review` 等"工作流型" skill 的 SKILL.md 只是个启动器，真实工作流由 `render_skill.py --require-version 2` **在运行时渲染**后输出给代理照走。三个收益：

- **版本闸**：渲染器带 `--require-version`，`_bmad/` 过旧即 HALT——宁可停下让 bmad 修装，也不跑半旧的工作流
- **条件渲染**：route（oneshot/full）、review（none/quick/thorough）在渲染期固化，代理看到的永远是删干净的直线协议
- **防绕行**：协议原话 "Do not run any workflow source directly"——工作流只能经渲染器获得

## 4. 辅助通道

| 机制 | 作用 |
| --- | --- |
| `persistent_facts`（customize 层） | 激活时加载的静态事实（组织规则、领域常量、`file:` 引用） |
| `{scratch}` 临时区 | facilitate 的模板合并、评审稿放 tempdir，workspace 保持干净 |
| `_bmad/memory/` | 运行期记忆（setup 更新时不触碰） |
| `bmad-shard-pro` | 大文档分片（v4 `shard-doc` 的强化版） |
| `bmad-project-context` | 项目上下文的专项 skill |
| `bmad-deep-recon` | 深度侦察（读陌生代码库） |

## 与 v4 的对照

| v4 | v7 |
| --- | --- |
| 每代理新对话 + 手贴 Story 文件 | 宿主管会话；ticket `sources:` 保证接手即开工 |
| `core-config.yaml` 的分片配置 | `core.output_folder` / `active_initiative` + 容器规则 |
| `shard-doc` 任务 | `bmad-shard-pro` + ticket 蒸馏 |
| （无） | `knowledge.py --digest` 全局路由表 |

## 深入

- ticket 树与容器层级 → [ticket-tree](../system/ticket-tree.md)
- 引擎的文档状态标记 → [facilitate-engine](./facilitate-engine.md)
- FAQ：[为什么老要开新对话](../../_faq_on_digested/02_why-new-chat/answer.md)
