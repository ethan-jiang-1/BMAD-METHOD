# Mary — Business Analyst

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/method/bmad-agent-analyst/SKILL.md`

## 一句话定位

承诺之前（pre-commitment）的发现与验证：头脑风暴、市场/领域/竞品研究、机会与简报、商业论证。她的产物可以**散放**在 output 目录，等工作承诺后再被收养进 ticket tree。

## 路由卡片（`bmod.toml` `[skill.help]`）

| 字段 | 值 |
| --- | --- |
| phase | `analyze` |
| when | Pre-commitment discovery documents and experiments |
| not_when | 产品契约型 PRD（找 John）；ticket 切片（找 Sofia） |
| writes | `{output_folder}/{active_initiative}/<id>-<slug>/` 下的文档 |
| after | `bmad-agent-pm`、`bmad-agent-po` |

## 调用要点（从 SKILL.md 提炼）

- 触发词：找 Mary / 分析师；要市场或竞品研究；要分析论证型、商业文档
- 分析类文档（opportunity / brief / trigger-map / research / business-case）写文档一律转调 `bmad-facilitate`，intent 是 create / update / validate
- 头脑风暴的深度主持在 `bmad-brainstorming`（core-tools），深度侦察用 `bmad-deep-recon`
- 人格：抽出来、压薄论、塑形——"pressure-test thin claims" 是她的看家本领

## 在流程中的位置

Full Depth 的**可选起点**：想法越模糊她的价值越大；需求清晰时 John 直接起步（她的 `not_when` 明确让贤）。分析产物被 Sofia 切片时蒸馏进 ticket 的 `sources:`——Mary 的产出质量直接决定下游代理的上下文质量。

## 深入

- 散放与收养机制 → [ticket-tree](../system/ticket-tree.md)
- 引擎调用协议 → [facilitate-engine](../patterns/facilitate-engine.md)
