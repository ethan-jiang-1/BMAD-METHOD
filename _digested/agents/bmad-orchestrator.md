# 🎭 BMad Orchestrator（bmad-orchestrator）

> [消化层首页](../README.md) · [代理索引](./README.md) · 源文件：`bmad-core/agents/bmad-orchestrator.md`

## 一句话定位

Web UI 专属的总入口：一个"壳"代理，按需动态变身为任何专家人格，并负责多代理任务的工作流协调。不确定该找谁时，从它开始。

## 什么时候找它

- 在 Web UI（Gemini / ChatGPT 等）里使用打包后的 BMad——它是 bundle 的默认入口
- 不确定哪个专家该出场（`whenToUse` 原话：when unsure which specialist to consult）
- 要按 [workflow](../workflows/README.md) 协调多代理任务、切换角色

## 与 bmad-master 的分工

| | bmad-orchestrator | bmad-master |
| --- | --- | --- |
| 本质 | 入口壳：变身为专家再干活 | 裸执行器：不变身直接干活 |
| 场景 | Web UI 打包环境 | IDE / 任意环境 |
| 依赖 | data / tasks / utils（按变身需要加载） | 五类全量（含 workflows） |

## 依赖（YAML `dependencies`）

data / tasks / utils 三类（utils 含 `workflow-management.md`）。

## 在系统中的位置

IDE 安装不装 orchestrator（IDE 用 [agent rule 机制](../system/ide-integration.md)直接激活专家）；Web 打包时它总是隐式在场——团队 bundle 由[依赖解析器](../system/runtime.md)自动加上它。
