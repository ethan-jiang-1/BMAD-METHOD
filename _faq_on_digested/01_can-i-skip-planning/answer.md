# 什么项目该用 BMAD，什么项目别用？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：选型

## 直接回答

v7 的答案比 v4 宽松得多：**先走 Fast Lane**——`bmad-build` 吃一个 bug 修复、一个 feature、一个裸 ticket id，端到端交付。只有当工作复杂到需要契约（PRD、架构 spine、切片）时才升级 Full Depth。选型问题从"用不用 BMAD"变成了"**这活要不要过规划**"。

## 判断标准：改动需要几层承诺？

| 情形 | 路线 | 理由 |
| --- | --- | --- |
| 有界改动（bug / 小 feature / 套既有模式的 story） | Fast Lane（`bmad-build`） | ticket 级规格足够，规划是浪费 |
| 一个能力、多个 story | Sofia 切 `epic-*`（跳过 John/Winston） | Minimal Altitude：最低够用的层级 |
| 多能力共享成果 | initiative / program + John 的 PRD + Winston 的 spine | 契约值得签 |
| 想法本身还没想清 | Mary 的发现流程 | 或者诚实点：先别开工 |

v7 的"sizes itself to the work"不是口号：层级选错的代价被**切片时的升级路径**兜住了（epic 证明比想象大 → 升 initiative，树已就位）。v4 时代"要么全套要么别用"的尴尬消失了。

## 仍然别用 BMAD 的信号

- 一次性脚本、明天就扔的探索代码——Fast Lane 也嫌重，直接让宿主裸写
- 说不出"做完"长什么样——先找 Mary 压一压，或自己想清楚
- 不想装 `uv` / Python 工具链——v7 运行时是硬依赖（`uv` 缺失即 HALT，协议明说绝不换方式写 `_bmad`）

## 中间态速查

| 信号 | 走法 |
| --- | --- |
| 只有一个 epic 的小项目 | John 直出 epic 级 PRD → Sofia 切片 → 循环 |
| 有 UI 但想要极简 | Sally 只出 DESIGN/EXPERIENCE.md，不铺开 |
| 团队想要最小安装 | 只装 `core-tools` + `method`（`required_skills` 链最小） |

## 一句话

规划是保险，v7 把保额做成了连续可调的（route / 层级 / 模块），先小额投保，证明风险再追加。

## 继续阅读

- [两条车道怎么走](../../_digested/patterns/delivery-loop.md)
- [层级怎么选](../../_digested/system/ticket-tree.md)
- 源码：[`skills/method/bmad-build/SKILL.md`](../../skills/method/bmad-build/SKILL.md)
