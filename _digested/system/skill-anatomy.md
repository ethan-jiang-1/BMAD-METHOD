# SKILL.md 解剖

> [消化层首页](../README.md) · 所属层：system ｜ 源码样例：`skills/method/bmad-agent-analyst/`

v7 的 skill 是一个**自足文件夹**——agent 定义、依赖声明、出厂人格、可写脚本全部在目录内，不再有 v4 式的"YAML 块 + 外部任务文件"拆分。以 `bmad-agent-analyst`（Mary）为样例，一个 skill 文件夹最多包含四类东西：

```text
bmad-agent-analyst/
├── SKILL.md          # 提示词本体（宿主按 name+description 决定何时加载）
├── bmod.toml         # 模块成员资格 + 帮助元数据
├── customize.toml    # 出厂人格与可定制面（每次更新被覆盖，禁手改）
├── customize.toml 之外: references/   # 大文档按需加载（setup/tutorial/migrate/help…）
└── scripts/          # PEP 723 独立脚本，uv run 直接执行
```

## SKILL.md：提示词本体

frontmatter 只有两个字段，但对宿主是路由信号：

```yaml
---
name: bmad-agent-analyst
description: 'Mary, the Business Analyst. Use when the user asks for Mary, …'
---
```

`description` 不是简介，是**触发器**——它枚举"用户说什么话该加载我"。正文则是完整操作协议，Mary 的结构值得背下来，因为六专家共用同一副骨架：

1. **Conventions**：`{project-root}`（最近含 `_bmad/` 的目录）与 `{skill-root}` 的定义。
2. **On activation**：九步——解析定制 → 前置步骤 → 入戏（role/identity/style/principles）→ 加载 persistent_facts → 读 config → 问候（headless 跳过）→ 后置步骤 → dispatch（按 `{agent.menu}` 分发）。
3. **The ticket tree**：本角色关心哪些容器层级，loose 文档何时被收养。
4. **Calling the engine**：写/改/验文档一律转调 `bmad-facilitate` 并传意图。

两个值得注意的设计：**headless 与 interactive 分叉**（无人时跳问候、不反问）；**menu 只报 label 不报裸 ID**（避免把实现细节漏进对话）。

## bmod.toml：成员资格与帮助元数据

```toml
[skill]
bmod = "bmod-method"                # 属于哪个模块
source = "github:…/skills/method"   # 安装来源
required_skills = ["bmad-facilitate"]      # 缺了不能干活的依赖
recommended_skills = [...]                 # 建议但可选

[skill.help]                        # 给 bmad 首席幕僚的路由卡片
persona = "Mary, BA"
phase = "analyze"                   # 交付循环的哪个阶段
when = "Pre-commitment discovery…"
not_when = "PRDs (John); slicing (Sofia)"  # 明确让给谁
writes = "{output_folder}/…md"
after = ["bmad-agent-pm", "bmad-agent-po"]
```

`[skill.help]` 就是 v4 "team/workflow 编排"的 v7 替身：首席幕僚靠这张卡片（经 `knowledge.py --digest` 汇总）回答"现在该找谁、谁别找"。

## customize.toml：出厂人格 + 可定制面

文件头明写 `DO NOT EDIT -- overwritten on every update`——它是**出厂默认**，不是用户配置。真正的人口定制写在 `_bmad/custom/<skill>.toml`（见[定制体系](./customization.md)），两层的合并规则写在注释里：

| 类型 | 合并语义 |
| --- | --- |
| 标量（`icon`、`role`…） | 覆盖胜 |
| 数组（`persistent_facts`、`principles`、`activation_steps_*`） | 追加 |
| 带 `code`/`id` 的表数组（menu 项） | 同 id 替换，新 id 追加 |

`[agent]` 段的 `name`/`title` 不可配置（注释原话：要新人格就去造自定义 agent）——这保住了"叫 Mary 就是 Mary"的稳定性。

## scripts/：确定性代码

skill 自带的 Python 脚本用 PEP 723 内联依赖（`requires-python = ">=3.11"`），`uv run` 直接跑、失败非零退出。分工铁律（AGENTS.md）：**确定性的事写脚本**（frontmatter 解析、状态查询、lint、trace），**判断的事留给模型**。YAML 解析禁止手写——统一走 `frontmatter.py`（toolsmith 提供模板，逐字节 vendored）。

## 深入

- 装进项目后这套文件发生什么 → [安装与运行时](./installation-runtime.md)
- 用户想改人格/菜单/规则 → [定制体系](./customization.md)
- `[skill.help]` 的卡片怎样被汇总成全局路由 → [philosophy](../patterns/philosophy.md)
