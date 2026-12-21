# system — 系统由什么组成

这一层回答"系统由哪些部分组成、每部分的范围和代价是什么"。机制为什么这样设计，见 [patterns](../patterns/README.md)。

| 页面 | 回答什么 | 对应源码 |
| --- | --- | --- |
| [仓库目录地图](./repo-layout.md) | v7 仓库鸟瞰：五模块、Python 工具链、dogfood 安装 | `skills/`、`tools/`、`AGENTS.md` |
| [SKILL.md 解剖](./skill-anatomy.md) | skill 三件套：SKILL.md / bmod.toml / customize.toml | `skills/**/SKILL.md` 等 |
| [安装与运行时](./installation-runtime.md) | 装到项目里之后长什么样：`_bmad/`、四平台、更新流 | `skills/core-tools/bmad/` |
| [定制体系](./customization.md) | `_bmad/custom/` 覆盖链：团队/个人两层 | `skills/core-tools/bmad-customize/` |
| [ticket tree](./ticket-tree.md) | 工作分解容器与状态：program → story | `tickets.py`、`spec_lint.py` |

## 维护规则

- 计数类事实（32 skills / 5 模块 / 六专家）写"截至当前基线"，与源码不一致时以源码为准并走 change log。基线明细见 [MAINTAINING](../MAINTAINING.md)。
- 机制解释（为什么统一引擎、为什么 EARS）不写在这层，去 [patterns](../patterns/README.md)。
