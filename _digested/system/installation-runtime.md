# 安装与运行时

> [消化层首页](../README.md) · 所属层：system ｜ 源码：`skills/core-tools/bmad/`（setup.md / scripts/setup.py）

## 分发模型：仓库树即安装物

v7 没有安装包。`npx skills add bmad-code-org/BMAD-METHOD`（或插件市场）把 `skills/` 树复制进宿主的 skills 目录；本仓库自己的 `.agents/`、`.claude/`、`_bmad/` 是**dogfood 安装**——作者用它每天吃自己的狗粮，由 `tools/dogfood.py` 刷新，AGENTS.md 明令禁止手改。

安装分两层作用域：`-p`（project）与 `-g`（global）。`setup.py --status` 的 JSON 会明确报告 `scope_warning`（项目级与全局级混装会造成部分更新与遮蔽）——这是 v7 安装里最常见的坑。

## 装完之后：`_bmad/` 运行时

`{project-root}` 定义为最近一个含 `_bmad/` 的目录（向上走）。`_bmad/` 不是安装包的拷贝，是**项目运行时**：

| 路径 | 角色 |
| --- | --- |
| `_bmad/scripts/knowledge.py` | 跨模块知识路由：`--digest` 给出紧凑汇总（模块、Slots、Topics），各 skill 靠它回答"装了什么、该找谁" |
| `_bmad/scripts/resolve_customization.py` | 激活时解析定制覆盖（见[定制体系](./customization.md)） |
| `_bmad/scripts/resolve_config.py` | 读 `core.output_folder`、`core.active_initiative` 等 config |
| `_bmad/scripts/list_templates.py` | 列模板库（按 facilitate 的库过滤） |
| `_bmad/method/scripts/tickets.py` | ticket tree 的 status / trace / 容器管理 |
| `_bmad/memory/`、`_bmad/render/` | 运行期写入的活动文件 |

## setup / status / update / repair：一条流

`bmad` 首席幕僚把安装维护做成"检查 → 报告 → 修用户想修的"单一流（`references/setup.md`）。硬规则：`uv` 是先决条件（缺失就停，**绝不换一种方式写 `_bmad`**）；`npx skills` 命令由代理自己执行并带 `-y`；删除与迁移必须先问。

检查 JSON 的关键信号（原文枚举，值得记）：

- `current: true` 才叫"安装是新的"
- `absent_skills` / `unmet_recommendations` 是用户选择或缺省建议，**不是故障**
- `pinned`：钉在某个 tag，`npx skills update` 升不动
- `plugin-managed`：插件管的模块，更新走插件
- `custom_gitignore: unprotected`：个人配置答案可能被提交（`.gitignore` 只有用户自己改——与本仓库消化层的 `.gitignore` 冻结约定无关，但精神一致）

**v7.2.1 的重要修复**：`setup.py` 更新现存 `_bmad/` 时只动 setup 拥有的脚本树与 config 文件，原子写入，保住 `_bmad/memory/` 等并发写入——所以"更新时开着会话"不再是事故。

## 四平台 hooks

Claude Code / Antigravity / Codex / Cursor 四平台的 agent hooks 共享同一套脚本（`tools/hooks/`），由 `sync_hooks.py --write` 同步。AGENTS.md 要求：任何新 hook 必须四平台全支持——**平台差异在上游内部消化，不外溢给 skill 作者**。

## 分支与升级通道

- 功能 PR → `dev`；`main` 仅发版（`tools/release.md`）
- 跨版本迁移走 `bmad migrate`（`references/migrate.md`）：v6 项目用 `migrate_v6.py`（含 `--fold-specs` 折叠旧 spec 目录，v7.2.1 修了同名伴生文件的大小写陷阱）
- v4/npm 时代：`V6.12` 分支，冻结维护

## 深入

- 更新不改坏的定制写法 → [定制体系](./customization.md)
- `_bmad/` 的 config 键（output_folder、active_initiative）如何决定文档去向 → [ticket tree](./ticket-tree.md)
