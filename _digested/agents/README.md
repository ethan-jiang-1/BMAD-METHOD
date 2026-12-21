# agents — 按情境找角色

v7 的角色分两组：**首席幕僚**（入口与路由）和**六专家**（交付流水线的六个席位）。每个角色的完整解读见单页；路由机制的原理见 [philosophy](../patterns/philosophy.md)。

## 首席幕僚

| 角色 | 干什么 | 单页 |
| --- | --- | --- |
| **BMad Agent** | 顾问 / 路由 / 安装管理；`hey bmad` / `/bmad` 常驻入口 | [bmad](./bmad.md) |

## 六专家

| 角色 | 人设 | phase | 找它做什么 | 单页 |
| --- | --- | --- | --- | --- |
| 📊 Mary | Business Analyst | analyze | 承诺前发现：头脑风暴、研究、简报、商业论证 | [mary](./mary.md) |
| 📋 John | Product Manager | plan | 产品契约：PRD（program/initiative/epic）、pitch | [john](./john.md) |
| 🎨 Sally | UX Designer | plan | 触发图、品牌、DESIGN/EXPERIENCE.md、Stitch/Figma | [sally](./sally.md) |
| 🏗️ Winston | System Architect | plan | 架构 spine、技术接缝、API、ADR、安全 | [winston](./winston.md) |
| 📝 Sofia | Product Owner | plan | 切片：program→initiative→epic→story、看板、REPLAN | [sofia](./sofia.md) |
| 💻 Amelia | Developer | implement | build/review 深度决策；端到端实现在 [bmad-build](../patterns/delivery-loop.md) | [amelia](./amelia.md) |

## 按你手头的事找

| 你正要做 | 找谁 |
| --- | --- |
| 不确定任何事 | [bmad](./bmad.md)（"hey bmad，这活多大？"） |
| 修个 bug、加个小功能 | [bmad-build](../patterns/delivery-loop.md)（Fast Lane） |
| 从一句想法开始 | [Mary](./mary.md)（可选）→ [John](./john.md) |
| 定体验与品牌 | [Sally](./sally.md) |
| 定技术骨架 | [Winston](./winston.md) |
| 把文档变成可执行的树 | [Sofia](./sofia.md) |
| 交付 story | [bmad-build](../patterns/delivery-loop.md)（Amelia 执行） |
| 评审与 e2e | `bmad-code-review` / `bmad-qa-generate-e2e-tests`（见 [quality-gates](../patterns/quality-gates.md)） |
| 复盘 | `bmad-retrospective` |

## v4 时代的角色去向

sm、qa、bmad-master、bmad-orchestrator 四个人格在 v7 不存在——职能去向见 [_change_log 0002](../_change_log/0002-v4-to-v7-agent-skills.md) 的角色重划表。

## 维护规则

单页的定位与调用要点必须从对应 `skills/method/bmad-agent-*/SKILL.md` 与 `bmod.toml` 提炼，不凭记忆写；改源后同步改单页（见 [MAINTAINING](../MAINTAINING.md)）。
