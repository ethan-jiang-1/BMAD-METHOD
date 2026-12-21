# patterns — 机制为什么这样设计

这一层回答"这个机制为什么这样设计、具体怎样运作"。部件清单见 [system](../system/README.md)。同一张表只在一处维护，这里不重复 system 的结构表。

| 页面 | 回答什么 | 关联 system 页 |
| --- | --- | --- |
| [核心设计哲学](./philosophy.md) | 两条创新（代理化规划、上下文工程化）与 Vibe CEO 模式 | [架构总览](../system/repo-layout.md) |
| [规划阶段详解](./planning-phase.md) | 分析 → PRD → 架构 → PO 验证与分片的完整流程 | [模板与任务系统](../system/templates-tasks.md) |
| [开发循环深度解析](./dev-loop.md) | SM 备料 → Dev 实现 → QA 收口的循环，Story 文件 anatomy | [代理系统设计](../system/agent-anatomy.md) |
| [上下文管理策略](./context-engineering.md) | 新对话纪律、上下文提取工程化、文档分片 | [核心配置机制](../system/core-config.md) |
| [测试架构师角色](./test-architect.md) | QA 的风险画像 / 测试设计 / 追溯 / NFR / 质量门 | [代理索引](../agents/README.md) |
| [Brownfield 开发模式](./brownfield.md) | 存量项目的两条接入策略与回归风险控制 | [架构总览](../system/repo-layout.md) |
| [扩展包生态系统](./expansion-packs.md) | 覆盖级联（pack → core → common）与领域扩展 | [运行时架构](../system/runtime.md) |

## 维护规则

- 操作者的判断与动作（"我该不该开新对话""Story 多大算太大"）不在这一层写，去 [FAQ](../../_faq_on_digested/README.md)。
- 时间性内容（某版本改了什么）不在这一层写，去 [_change_log](../_change_log/README.md)。
