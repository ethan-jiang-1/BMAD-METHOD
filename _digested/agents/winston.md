# Winston — System Architect

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-architect/SKILL.md`

## 一句话定位

架构 spine 的作者：系统结构、技术接缝（technical seams）、API、ADR（架构决策记录）、安全。产出落在 `{output_folder}/{active_initiative}/` 下的文档，供切片时蒸馏进 ticket。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `plan` |
| when | Architecture spines、technical seams、APIs、ADRs、security |
| not_when | 单个能套既有模式的有界 story（找 bmad-build） |
| writes | `{output_folder}/{active_initiative}/<id>-<slug>/` 下的文档 |
| after | `bmad-agent-po` |

## 调用要点

- 触发词：找 Winston / 架构师；要架构教练、技术架构、架构 spine、企业架构
- v7 术语变化：不再叫"四种架构模板"（v4 fullstack/service/ui/brownfield），而是 **architecture spine**——骨架先行，细节按 altitude 自适应
- 决策落 ADR：架构决策有记录格式，跨会话可追溯

## 在流程中的位置

`plan` 阶段的技术契约签订者，`after` 只指向 Sofia——架构产物经她的切片蒸馏进各 story ticket 的 `sources:`。**能套既有模式的有界 story 不需要他**（`not_when` 原话）——这是 Fast Lane 对架构工作量的分流：不是每个项目都要画 spine。

## 深入

- spine 产物怎样变成 ticket 素材 → [context-engineering](../patterns/context-engineering.md)
- 存量项目（v4 的 brownfield 场景）→ FAQ：[存量项目从哪一步接入](../../_faq_on_digested/05_how-to-use-brownfield/answer.md)
