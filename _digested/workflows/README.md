# workflows — 六条预置流水线

workflow 是挂在 `bmad-core/workflows/` 下的六份 YAML 编排脚本：定义哪个代理在什么条件下产出什么文档、可选步骤在哪、怎样交接。它们**不由代码执行**——人和代理一起读它、照着走（[web-builder](../system/runtime.md) 打包团队时会带上对应资源，但序列本身靠对话推进）。

## 六条流水线

| id | 项目形态 | 规划产物差异 | |
| --- | --- | --- | --- |
| `greenfield-fullstack` | 全栈 Web 应用/SaaS/MVP | PRD → 前端规格 → 全栈架构 | 最长序列，含 v0/Lovable 可选支线 |
| `greenfield-service` | 纯后端服务 | PRD → 架构（无前端环节） | |
| `greenfield-ui` | 纯前端应用 | PRD → 前端规格 → 前端架构 | |
| `brownfield-fullstack` | 存量全栈项目 | Brownfield PRD + 现状记录 → 增强架构 | |
| `brownfield-service` | 存量后端服务 | 同上，无前端 | |
| `brownfield-ui` | 存量前端项目 | 同上，前端向 | |

选哪条由"有没有 UI"和"是不是存量项目"两个二分决定。机制层面的两条接入策略（PRD-First vs Direct Enhancement）见 [Brownfield 开发模式](../patterns/brownfield.md)。

## 怎么用

- Web UI：团队 bundle 里已含所需资源，跟着 [BMad Orchestrator](../agents/bmad-orchestrator.md) 的引导走。
- IDE：workflow YAML 主要作为**人的检查清单**——每步"哪个代理、产什么文件、存到哪"都在 `sequence` 里。

## 深入

六条共享同一副骨架（规划 → 验证 → 分片 → Story 循环 → 收尾），逐段解剖见 [workflow 骨架解剖](./anatomy.md)。
