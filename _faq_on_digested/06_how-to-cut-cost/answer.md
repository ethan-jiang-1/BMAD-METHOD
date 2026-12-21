# 怎么让这套流程更省？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：成本

## 直接回答

v7 的省钱杠杆是**档位制**：`route`（oneshot/full）、`review`（none/quick/thorough）、层级（story→epic→initiative→program）、模块（最小安装集）——每一档都是显式选择，成本随档位线性走。

## 杠杆一：路线与档位

| 场景 | 省法 | 代价 |
| --- | --- | --- |
| 机械小修 | 别用 build，宿主裸写 | 无（build 的 `not_when` 明说这类活别来） |
| 有界改动 | `route oneshot` | 计划段薄，靠 review 兜底 |
| 评审 | `quick` 替代 `thorough` | 深水区改动慎用 |
| 批量 backlog | `bmad-build-auto` + headless | 无人值守需要你信任门（见下） |

**不建议省**：`spec_lint` 与 `trace`（确定性检查，成本极低）；定制层（写一次永久生效）。

## 杠杆二：层级即成本

ticket 树的 altitude 就是规划预算的刻度：story 级契约（几段）→ epic 级 PRD（一页）→ initiative 级（十页）→ program 级（带 charter）。**从最低层开始，证明更大再升**（Mary 卡片原话精神）——v4 一上来就写全栈 PRD 的冲动在 v7 没有结构性支持。

## 杠杆三：模块最小集

安装是有成本的（setup、config questions、更新）。最小集 = `core-tools` + `method`（method 的 `required_skills` 只有 bmad 一个）。creative / founder / toolsmith 按需装——每个模块的 `[skill.help]` 卡片都会进 `knowledge.py --digest` 的路由表，装得越多路由上下文越肥。

## 杠杆四：headless 与无人值守

无人值守循环（`bmad-build-auto`、headless 模式）省的不是单次成本，是**你的注意力**：问候跳过、反问跳过、批量消化。前提是门档配置你信得过——headless 下评审自动 `interactive=false`。

## 一句话

v4 省钱靠跳步骤（危险），v7 省钱靠**选档位**（安全）——每一档都是官方显式支持的，跳过的只有判断冗余。

## 继续阅读

- [什么项目该用 BMAD](../01_can-i-skip-planning/answer.md)：最激进的省钱是别用
- 门与档位语义 → [quality-gates](../../_digested/patterns/quality-gates.md)
- 层级选择 → [ticket-tree](../../_digested/system/ticket-tree.md)
