# facilitate 引擎：文档的统一协议

> [消化层首页](../README.md) · 所属层：patterns ｜ 源码：`skills/core-tools/bmad-facilitate/SKILL.md`

## 一句话

写、改、验任何结构化交付物都走同一个 `bmad-facilitate` 引擎——它把"模板选择、教练式提问、渐进收敛、评审收尾"做成一条协议，调用方（六专家或你）只传意图与素材。

## 引擎的定位

SKILL.md 开头一句话就是产品定义："Adaptive coaching engine…You coach the user through thinking, decisions, visuals, or deliverables **for a reader who will act on the output without this conversation**."——产出物的读者是没有这场对话的人，所以引擎的职责是：把领域知识（在用户脑子里）抽出来、压测薄弱论断、塑形成可独立阅读的文档。

## 调用契约

专家 agent 调引擎时传一整套参数（原协议）：persona（保持自己人设）、template libraries（先搜自己的库）、开场白、**intent**（create / update / validate）、inputs、detail 级别、候选模板、输出路径、`mode`、`view`、`style`、`visuals`、`voice_guide`。单独调用则传 topic / template / rubric / stakes。`workflow.*` 级的定制可以让位于单次调用的显式参数。

**为什么不直接让每个专家自己写文档**：协议统一后，"文档长什么样、哪个模板合适、章节收敛没有"的判断只实现一次；专家人格只负责领域判断。这就是 v4 的 `create-doc` 任务 + 十三个模板的收敛形态。

## 模板从哪来

`list_templates.py --libraries-of "{skill-root}" <caller libraries> … --brief` 列出候选：调用方库优先、模块库殿后，支持自定义路径、GitHub 源（`gh` 读取）、URL。模板按 `description` + `not_for` 匹配（**不看裸 ID 对话**），选不中就现场提结构。选定后 `--template <id> --merge` 把模板与定制合并进临时 scratch（`{tempdir}/bmad-facilitate-<hash>`），workspace 里永远只有干净产物。

## 文档即状态：`<!-- open -->` 标记

引擎的持久状态只有文档本身：

- 每个 `##` 章节开头带 `<!-- open -->`，**定稿即移除**
- 讨论后被砍掉的章节写 `<!-- settled out: <reason> -->`（留裁决痕迹）
- 读过的输入记入 frontmatter `sources`
- `progress.py` 追踪进度，`next_phase: "finalize"` 才加载收尾协议——**按需加载**，起草期连评审规则都不进上下文

这套标记让任何代理（或人）接手半成品文档时能精确知道"哪些定了、哪些悬着、为什么砍"——与 ticket 的 `sources:` 同一个哲学：**状态活在文件里，不活在对话里**。

## 三种意图的路由

| intent | 路径 |
| --- | --- |
| Create | 主协议（选模板 → 合并 → 逐节教练） |
| Update / Validate / 无模板文档 | `references/update-validate.md` |
| Headless / autonomous | `references/headless.md`（无人值守模式） |
| Review / Finalize / Close | `references/finalize.md`，仅在 progress 放行时加载 |

## 与 v4 的对照

| v4 | v7 |
| --- | --- |
| `create-doc` 任务 + 13 个 YAML 模板 | `bmad-facilitate` 引擎 + 模板库（可来自任何模块/URL） |
| `advanced-elicitation` 独立任务 | 引擎内建的压测与启发（`bmad-advanced-elicitation` 仍是独立 skill，可单独调） |
| 交互模式靠 `elicit: true` 标记 | 教练式提问是协议默认；headless 显式降级 |

## 深入

- 模板怎么被定制覆盖 → [定制体系](../system/customization.md)
- 引擎产物落进哪个容器 → [ticket-tree](../system/ticket-tree.md)
