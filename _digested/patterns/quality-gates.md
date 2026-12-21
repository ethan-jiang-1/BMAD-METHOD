# 质量门：确定性收口

> [消化层首页](../README.md) · 所属层：patterns ｜ 源码：`skills/method/bmad-code-review/`、`bmad-qa-generate-e2e-tests/`、`tools/quality.py`、`spec_lint.py`

## 一句话

v7 的质量观：**规格必须可判真假（lint + trace），代码必须过独立评审（可调档），测试可自动生成（e2e），仓库自身有总闸（quality.py）**——门都在，但深度按风险自适应。

## 四道门

### 1. 代码评审：`bmad-code-review`

独立于实现者（Amelia）的评审门，两档深度：`quick` / `thorough`（调用时选）。两个特殊模式：

- `no-code`（`workflow.fixes=handoff`）：评审发现问题但不动手，产出**交接清单**——适合实现权和评审权分离的团队
- 非交互环境（CI、bot、别的 workflow 调用）自动 `workflow.interactive=false`；拿不准就不降级

与 v4 的差别：评审不再挂在 QA 人格名下（v4 Quinn 的 review 命令），是独立 skill——**实现、评审、验证三权分离**由 skill 边界保证。

### 2. e2e 测试生成：`bmad-qa-generate-e2e-tests`

QA 职能在 v7 收敛成一件事：从验收规格生成端到端测试。v4 的风险画像/测试设计/NFR 评估四件套没有照搬——因为规格层已经用 EARS 句式可判真假（见下），风险评估内化进切片与 build 的计划段。

### 3. 规格与追溯：`spec_lint.py` + `tickets.py trace`

v7.2 的确定性质量核心：

- 技术规格统一 **EARS 句式**（"When <trigger>, the system shall <response>"）+ 务实 **ASD-STE100** 受控词表——规格可被机器 lint
- `tickets.py trace`：需求 ID 从 PRD 穿过 spec、实现、回顾的**逐字 ID 链路**核对——没有任何一条需求能"消失"在中间层
- 叙事文档保持自然文风，不进 lint——**可判真假的部分才需要确定性**

### 4. 仓库总闸：`tools/quality.py`

这是上游仓库自己的质量闸（给贡献者，不是给使用者的）：pre-commit linter、严格校验器、pytest、help 新鲜度、docs-site 检查一把梭。AGENTS.md 的规矩：改完代码或 skill、报告完成/提交/开 PR **之前**必须跑它并清零。快速迭代用 `validate_skills.py --strict` + pytest。

## 门与车道的对应

| 车道 | 评审 | e2e | 规格纪律 |
| --- | --- | --- | --- |
| Fast Lane（build 内） | review 路由 none/quick/thorough | 小改动通常无 | story ticket 内嵌 EARS 条款 |
| Full Depth | 独立 `bmad-code-review` 门 | `bmad-qa-generate-e2e-tests` | 全链 `spec_lint` + `trace` |

"none" 是合法档位——门可以调低但不可以假装存在；调低的代价由 `trace` 兜底（需求链路仍可核对）。

## 与 v4 的对照

| v4 | v7 |
| --- | --- |
| Quinn 人格 + 四条评审命令 + story 文件 QA Results 区块权限 | 无 QA 人格；评审/e2e 是两个独立 skill |
| `pm-checklist` / `po-master-checklist` 手跑 | `spec_lint.py` / `trace` 确定性跑 |
| 质量门靠人格自觉 | 门由 skill 边界与渲染协议保证（`--require-version`、HALT） |

## 深入

- 规格长在哪、ID 怎么穿透 → [ticket-tree](../system/ticket-tree.md)
- 评审两档在交付循环里的位置 → [delivery-loop](./delivery-loop.md)
