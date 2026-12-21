# system — 系统由什么组成

这一层回答"系统由哪些部分组成、每部分的范围和代价是什么"。机制为什么这样设计，见 [patterns](../patterns/README.md)。

| 页面 | 回答什么 | 对应源码 |
| --- | --- | --- |
| [系统架构总览](./repo-layout.md) | 仓库鸟瞰：八类资源、构建管线、双环境 | `bmad-core/`、`tools/` |
| [代理系统设计](./agent-anatomy.md) | agent 文件解剖：YAML 块、人格、命令、依赖 | `bmad-core/agents/*.md` |
| [模板与任务系统](./templates-tasks.md) | YAML 模板 + create-doc 任务如何产出文档 | `bmad-core/templates/`、`common/tasks/create-doc.md` |
| [核心配置机制](./core-config.md) | `core-config.yaml` 每个字段影响什么 | `bmad-core/core-config.yaml` |
| [运行时架构解析](./runtime.md) | CLI、依赖解析器、Web 构建器、扁平化器 | `tools/cli.js`、`tools/lib/`、`tools/builders/` |
| [项目安装与使用详解](./installer.md) | 安装后的 `.bmad-core/` 结构与使用方式 | `tools/installer/` |
| [实际使用走通一遍](./usage-walkthrough.md) | 从安装到 QA 评审的完整七步演示 | — |
| [@agent 语法的真实工作原理](./ide-integration.md) | 各 IDE 怎样激活 agent，基于源码验证 | `tools/installer/` 模板 |

## 维护规则

- 计数类事实（10 agents / 4 teams / 6 workflows / 13 templates / 21 tasks / 6 checklists）写"截至当前基线"，与源码不一致时以源码为准并走 change log。见 [MAINTAINING](../MAINTAINING.md)。
- 机制解释（为什么分片、为什么 Story 是中心）不写在这层，去 [patterns](../patterns/README.md)。
