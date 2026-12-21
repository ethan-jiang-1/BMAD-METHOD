# 交付循环：Fast Lane 与 Full Depth

> [消化层首页](../README.md) · 所属层：patterns ｜ 源码：`skills/method/bmad-build/SKILL.md`、`bmod.toml` 的 `[skill.help]` 卡片

## 一句话

改动大小决定走哪条车道：Fast Lane 一次会话端到端；Full Depth 把想法层层蒸馏成 ticket tree 再逐个交付。两条车道共享角色、规格纪律和收口门。

## Fast Lane：一步到位

入口是 `bmad-build`（或 `bmad-build-auto` 的自动版）：给一个变更描述、story、feature、bug 修复——**裸 ticket id 也算**——Amelia 端到端跑完计划、写码、评审、验证。

```text
你：bmad，把这个 bug 修了（或直接 @bmad-build）
  → route: oneshot（快速） / full（完整）
  → review: none / quick / thorough     ← 调用时可选
  → Amelia：计划 → 实现 → 评审 → 验证 → 交付
```

`bmad-build` 的 SKILL.md 本身只有一页——它是个**启动器**：运行 `render_skill.py --require-version 2` 渲染出真实工作流再照着走。版本不符即 HALT，宁可停也不跑错版本的工作流。明确不接的活（原话）：无风险机械维护（typo、格式化、ignore 文件）、只记录已有工作的版本控制操作。

## Full Depth：六专家流水线

复杂工程走蒸馏链，每个角色的 `[skill.help]` 卡片写明 `when` / `not_when`，路由由 bmad 首席幕僚按卡片仲裁：

```text
Mary    （analyze 阶段）机会、简报、商业论证 —— 可散放，承诺后收养进树
John    （plan 阶段）  PRD：initiative / program 级契约
Sally   （design 阶段）UX 先行：触发图 / 品牌 / 规格（可选）
Winston （design 阶段）架构 spine
Sofia   （slice 阶段） program → initiative → epic → story 切片
Amelia  （build 阶段） 逐 story ticket 交付（bmad-build）
```

流水线的**阶段**在角色卡上，但角色可以连跳：只要一个 story 时，Sofia 直接给 story ticket 或走 express build；不需要 UX 就没有 Sally 站。这与 v4 固定的六条 workflow YAML 形成对照——v7 的编排是**卡片路由**而非序列表。

## 收口与复利

| 门 | 干什么 | 机制 |
| --- | --- | --- |
| `bmad-code-review` | 代码评审 | quick / thorough 两档；`no-code` 模式把修复变成交接清单（`fixes=handoff`）；非交互环境自动降级 `interactive=false` |
| `bmad-qa-generate-e2e-tests` | 端到端测试生成 | QA 职能收敛于此（v4 的 Quinn 守门员制退役） |
| `spec_lint.py` + `tickets.py trace` | 规格与追溯 | EARS lint + PRD→回顾逐字 ID 链路 |
| `bmad-retrospective` | 回顾 | 经验写回项目（compound engineering 的"学习"侧） |

## 与 v4 交付循环的对照

| v4 | v7 |
| --- | --- |
| SM 起草 Story → 人批准 → Dev 新对话实现 → QA 评审 | Sofia 切片（可 `validate`）→ bmad-build 端到端（计划内含实现自检）→ code-review 独立门 |
| 每步强制新对话 | 会话模型交给宿主；ticket 的 `sources:` 保证任何会话可接手 |
| 六条 workflow YAML 人肉执行 | `[skill.help]` 卡片 + 首席幕僚路由 |

## 深入

- ticket 怎么切片、层级怎么选 → [ticket-tree](../system/ticket-tree.md)
- 规格纪律为什么是 EARS → [quality-gates](./quality-gates.md)
- 回顾与记忆的复利 → [context-engineering](./context-engineering.md)
