# 为什么老要开新对话，省 token 不行吗？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：上下文

## 直接回答

v4 的"每任务强制新对话"纪律在 v7 **退役了**——会话模型交还给宿主管理。但底层判断更硬了：**对话从来不是记忆的存放地**。v7 把这条推到极致：ticket 的 `sources:` 已蒸馏、`knowledge.py --digest` 是全局路由表、`persistent_facts` 是静态事实——任何新会话都能无缝接手。

## v4 的教训去哪了

v4 时代最大的坑是上下文稀释：一个对话连跑 SM→Dev→SM，50k+ tokens 的旧内容把新任务的指令遵循拖垮。v7 用三件套把这个坑**结构性填掉**：

| 机制 | 取代的 v4 手工动作 |
| --- | --- |
| ticket `sources:`（Sofia 切片时蒸馏） | 手贴 Story 文件 + PRD 相关章节 |
| `knowledge.py --digest` 路由表 | "该找谁"靠人记 |
| `persistent_facts`（custom 层） | 每次自我介绍项目约束 |
| 渲染式工作流（`render_skill.py`） | 人肉执行 workflow YAML 步骤 |

## 那什么时候还是该开新会话？

判断标准从"纪律"变成"**污染**"：

1. **换了判断主体**——从产品判断（John）切到架构判断（Winston），旧对话里的产品讨论对架构师是稀释物
2. **修长任务的中间态**——Amelia 跑完一个 ticket 后，对话里堆满了那个 ticket 的实现细节；下一个 ticket 换新会话，反正 ticket 会把上下文带过来
3. **探索结束**——Mary 的头脑风暴发散很长，收敛产物（简报）落地后，后续工作读产物即可

反过来，同一意图的连续追问（facilitate 引擎逐节教练 PRD）**不要**换会话——引擎的 `<!-- open -->` 标记就是为这场对话设计的。

## 无人值守的极端形态

`bmad-build-auto` + headless 模式（协议里 headless 明确跳过问候、不反问）把"会话"的概念推到极限：批量消化 backlog 时每个 ticket 一个干净运行单元——这正是"记忆在文件里"哲学的完全体。

## 一句话

省 token 的正确姿势不是省对话，是让上下文的结构化程度高到**换会话零成本**——v7 的 ticket tree 就是为这个造的。

## 继续阅读

- 蒸馏与路由的机制 → [context-engineering](../../_digested/patterns/context-engineering.md)
- [Story/ticket 怎样才算能开工](../03_what-makes-story-ready/answer.md)
