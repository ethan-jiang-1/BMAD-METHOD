# 仓库目录地图

> [消化层首页](../README.md) · 所属层：system ｜ 基线：v7.2.1

## 鸟瞰

v7 的仓库树**本身就是分发物**——没有构建产物目录，`npx skills add bmad-code-org/BMAD-METHOD` 和各插件市场安装的就是这棵树。根目录的 [AGENTS.md](../../AGENTS.md) 是给"在仓库里干活的代理"的宪法，头一条就写明：skill 源码只在 `skills/` 改，装出来的 `.agents/`、`.claude/`、`_bmad/` 是 dogfood 安装（由 `tools/dogfood.py` 刷新），**永不手改**。

| 目录 | 是什么 | 要点 |
| --- | --- | --- |
| `skills/` | 全部 32 个 skill，五个模块 | 见下表 |
| `tools/` | 仓库与 skill 的 Python 工具链 | `quality.py` 总闸、`validate_skills.py`、`dogfood.py`、`hooks/`（四平台同步） |
| `tests/` | skill 脚本的确定性测试 | 路径镜像 `skills/`；只测确定性代码，**不测提示词**（AGENTS.md 明文） |
| `evals/` | skill 的行为评估 | 同样镜像 `skills/` 路径 |
| `docs/` | 面向使用者的文档（含 `_STYLE_GUIDE.md`） | 章节按 phase 组织：start / plan / build / clarify / customize… |
| `docs-site/` | Astro 站点（docs.bmad-method.org） | `quality.py` 会检查它 |
| `CHANGELOG.md` | 发版叙事 | v7.2.1 起每条带 PR 号 |

## skills/ 五模块（32 skills）

| 模块 | 数量 | 职责 | 硬约束 |
| --- | --- | --- | --- |
| `core-tools` | 12 | 模块无关公共能力：`bmad` 入口、`bmad-facilitate` 引擎、头脑风暴、启发、分片、定制、party-mode、评审等 | **100% 模块无关**——不得引用 method 的 ticket tree / PRD 概念（AGENTS.md 明文） |
| `method` | 14 | 敏捷交付方法论：六专家 agent skill + build / code-review / e2e 生成 / 回顾 / 走查 / 项目上下文 | 依赖 core-tools（`bmod.toml` 声明 required） |
| `toolsmith` | 4 | skill 锻造：创建、评估、可定制化第三方 skill | |
| `creative` | 1 | 创意写作模块 | 领域模块样例 |
| `founder` | 1 | 创业模块 | 领域模块样例 |

每个 skill 是一个文件夹（`SKILL.md` + `bmod.toml` + `customize.toml` + 可选 `scripts/`、`references/`），解剖见 [SKILL.md 解剖](./skill-anatomy.md)。

## 分支与发布

- PR 一律从 `dev` 分支出发、目标 `dev`；`main` 只按 `tools/release.md` 发版。
- v4/npm 时代的遗产单独在 `V6.12` 分支维护——主线上已经没有 `bmad-core/`。
- 提交遵循 Conventional Commits；任何地方不写工具/模型署名。

## 与 v4 时代的差别（一句话版）

v4 是"仓库构建出安装包"（Node 工具链把 `bmad-core/` 打成 dist / `.bmad-core/`）；v7 是"仓库即 skill 集"（宿主直接吃 `skills/` 树，运行时脚本按需 `uv run`）。历史细节见 [_change_log 0002](../_change_log/0002-v4-to-v7-agent-skills.md)。

## 深入

- 每个 skill 长什么样 → [SKILL.md 解剖](./skill-anatomy.md)
- 装进项目后发生什么 → [安装与运行时](./installation-runtime.md)
