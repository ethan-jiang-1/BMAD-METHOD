# 核心设计哲学

> [消化层首页](../README.md) · 所属层：patterns

## 一句话

BMAD v7 的哲学：**把流程判断从人脑搬进一个首席幕僚，把上下文从对话搬进 ticket tree，把"怎么做事"从提示词硬编码搬进可安装、可定制、可锻造的 skill 生态。**

## 三个根本转变（相对 v4，细节见 change log 0002）

1. **单一入口取代人记流程。** v4 靠你记住"@pm 写 PRD → @po 分片 → 新对话 @sm"；v7 你只说 "hey bmad"——`bmad` 首席幕僚经 `knowledge.py --digest` 掌握全部已装模块的路由卡片（`[skill.help]`），回答"现在该谁、下一步是什么"总是有依据的，它的 help 纪律是"**从不凭记忆或猜 skill 名回答**"。
2. **文档引擎化。** v4 每种文档一条 `create-doc` + 模板流水线；v7 收敛成 `bmad-facilitate` 一个引擎：create / update / validate 同一条协议，模板可来自任何 skill 的库甚至 URL，调用方传 persona 和意图（见 [facilitate-engine](./facilitate-engine.md)）。
3. **规格驱动每层都有。** 官方自述 "Spec-Driven Development at every altitude"——Fast Lane 的一次小改动和 Full Depth 的 program 级工程，用同一套 EARS 规格纪律，只是深度自适应。

## 为什么收敛成"skill"这个单元

v7 全面押注开放 Agent Skills 格式，代价与收益都来自这个决定：

- **宿主通用**：Claude Code / Antigravity / Codex / Cursor 四平台都吃 `skills/` 树，平台差异由 `tools/hooks/` 在上游内部消化
- **确定性下沉**：能写成脚本的绝不写进提示词——frontmatter 解析、status、trace、lint 全是 `uv run` 的 Python（PEP 723），提示词只留判断
- **生态开放**：第三方 skill 可以并存（README 原话 "plays well with any skill"），toolsmith 甚至能帮你把第三方 skill 改造成可定制的

## 长度纪律（AGENTS.md 的写作宪法）

"Skills, workflows, tasks, and agent definitions are prompt text an agent reads in full **on every run**."——每一行都在每次运行付费。推论：不为罕见情形写指令（模型从上下文能处理）、宁删不 hedge、运行期选择用 prose 不用模板条件式。这是 v7 所有 skill 短小锋利的直接原因。

## Fast Lane 与 Full Depth：深度自适应而非流程双轨

小改动直达 `bmad-build`（Amelia 端到端），复杂工程走六专家流水线——但**不是两套系统**：同一批角色、同一个 ticket tree、同一套规格纪律，只是跳过的层数不同。判断权在 bmad 首席幕僚和你手里，流程"sizes itself to the work"（README 原话）。

## 深入

- 两条车道怎么走 → [delivery-loop](./delivery-loop.md)
- 文档引擎的调用协议 → [facilitate-engine](./facilitate-engine.md)
- v4 → v7 的完整对照 → [_change_log 0002](../_change_log/0002-v4-to-v7-agent-skills.md)
