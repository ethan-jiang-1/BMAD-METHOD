# agents — 按情境找代理

十个代理分三组：**规划侧**（想法变文档）、**执行侧**（文档变代码）、**meta**（入口与万能执行器）。每个代理的完整解剖见对应单页；机制层面的"为什么这样分工"见 [代理系统设计](../system/agent-anatomy.md)。

## 规划侧

| 代理 | 人设 | 找它做什么 | 单页 |
| --- | --- | --- | --- |
| 📊 Mary | Business Analyst | 头脑风暴、市场/竞品研究、项目简报 | [analyst](./analyst.md) |
| 📋 John | Product Manager | PRD、需求纠偏、Brownfield Epic/Story | [pm](./pm.md) |
| 🏗️ Winston | Architect | 架构文档、技术选型、记录存量项目 | [architect](./architect.md) |
| 🎨 Sally | UX Expert | 前端规格、AI UI 提示词 | [ux-expert](./ux-expert.md) |
| 📝 Sarah | Product Owner | 文档一致性验证、分片、Story 验证 | [po](./po.md) |

PO 位于规划与开发的交界：验证并分片之后，开发循环才开工。

## 执行侧

| 代理 | 人设 | 找它做什么 | 单页 |
| --- | --- | --- | --- |
| 🏃 Bob | Scrum Master | 从分片文档组装超详细 Story | [sm](./sm.md) |
| 💻 James | Full Stack Developer | 按 Story 实现代码、跑测试 | [dev](./dev.md) |
| 🧪 Quinn | Test Architect | 风险画像、测试设计、追溯、质量门 | [qa](./qa.md) |

## Meta

| 代理 | 人设 | 找它做什么 | 单页 |
| --- | --- | --- | --- |
| 🎭 BMad Orchestrator | 总入口 | Web UI 入口、按需变身专家、工作流协调 | [bmad-orchestrator](./bmad-orchestrator.md) |
| 🧙 BMad Master | 任务执行器 | 无人格跑任意任务/模板/检查单/分片 | [bmad-master](./bmad-master.md) |

## 按你手头的事找

| 你正要做 | 找谁 |
| --- | --- |
| 只有一句想法，想先收敛 | [Mary](./analyst.md)（或直接跳过找 John） |
| 写 PRD / 改需求 | [John](./pm.md) |
| 定技术栈与项目结构 | [Winston](./architect.md) |
| 定前端体验 | [Sally](./ux-expert.md) |
| 检查文档互洽、分片 | [Sarah](./po.md) |
| 准备下一个 Story | [Bob](./sm.md) |
| 实现 Story | [James](./dev.md)（新对话！） |
| 质量评审 | [Quinn](./qa.md) |
| 在 Web UI 里不知道找谁 | [BMad Orchestrator](./bmad-orchestrator.md) |
| 跑一次性杂务 | [BMad Master](./bmad-master.md) |

## 维护规则

单页的命令表、依赖表必须从 `bmad-core/agents/<id>.md` 的 YAML 提炼，不凭记忆写；改代理源文件后同步改单页（见 [MAINTAINING](../MAINTAINING.md)）。
