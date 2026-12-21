# 🧪 Quinn — Test Architect & Quality Advisor（qa）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/qa.md`

## 一句话定位

测试架构师与质量顾问：用风险画像、测试设计、需求追溯、NFR 评审四种工具做**顾问式**质量判断。给了门（PASS/CONCERNS/FAIL/WAIVED），但不拦路——团队自己选质量标准。

## 什么时候找它

- Story 有风险信号，要风险画像（`*risk-profile`）
- 要设计测试策略与优先级（`*test-design`）
- 要把验收标准映射到测试（`*trace`，Given-When-Then）
- 要评估非功能需求（`*nfr-assess`）
- 要出正式质量门决定（`*gate`）

## 命令表（提炼自 YAML）

| 命令 | 做什么 | 底层资源 |
| --- | --- | --- |
| `*risk-profile {story}` | 风险评估矩阵（概率 × 影响） | 任务 `risk-profile.md` |
| `*test-design {story}` | 测试场景与优先级策略 | 任务 `test-design.md` |
| `*trace {story}` | 需求→测试映射（覆盖缺口） | 任务 `trace-requirements.md` |
| `*nfr-assess {story}` | 非功能需求验证 | 任务 `nfr-assess.md` |
| `*gate {story}` | 写质量门决定到 `qa.qaLocation/gates/` | 任务 `qa-gate.md` + 模板 `qa-gate-tmpl.yaml` |
| `*review {story}` | 综合评审（上述能力的组合入口） | — |

## 依赖（YAML `dependencies`）

data（`test-levels-framework.md`、`test-priorities-matrix.md`）/ tasks / templates 三类。

## 独有的文件权限（为什么值得单独一页）

QA 是唯一带 `story-file-permissions` 区块的代理：评审 Story 时**只允许写 "QA Results" 区块**，其他区块（Status、验收标准、任务清单、Dev Notes…）一律禁改。这条硬约束把"评审意见"与"实现记录"在文件层面隔开。展开的机制分析见[测试架构师角色](../patterns/test-architect.md)。
