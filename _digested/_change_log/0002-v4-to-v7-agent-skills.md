# Sync 0002: v4 → v7（Agent Skills 架构迁移）

**日期**: 2026-12-21

**同步窗口**: `e65bd65b`（2026-02-28）→ `466d3822`（2026-12-13；合入 tip 实为 12-21 push）

**同步规模**: 2,522 个提交 / 175 个 merge / 1,484 个文件变更 / +168,611 −246,046 行

**本地合入**: `git merge origin/main --allow-unrelated-histories`（上游在窗口期内重写过历史，无共同祖先）；add/add 冲突 6 个根文件全部取上游语义；上游已删除的 v4 目录（bmad-core / common / dist / expansion-packs / 旧 tools 等）手工清除以镜像上游树。`.gitignore` 保持本地版本不动。

## 核心主题

这不是一次增量更新，而是**架构换血**：BMAD-METHOD 从 v4 的"自研打包体系"（`bmad-core/` YAML 块 agent + `tools/` Node 构建链 + `npx` 安装器）整体迁移到 v7 的 **Agent Skills 开放格式**——`skills/` 五模块 32 个 skill、单一 `bmad` 首席幕僚入口、`_bmad/` 项目内运行时（Python 脚本）、ticket tree 工作分解结构。v4 的整个构建/安装/打包体系退役（npm 安装线单独保留在 `V6.12` 分支维护）。消化层面临的问题与 pstack Sync 0002 相同：**停止解释一套已经不存在的结构**。

## 基线时的形状（v4，已全部退役）

10 agents（YAML 块内嵌人格）/ 4 teams / 6 workflow YAML / 13 templates / 21 tasks / 6 checklists / 6 data / Node 工具链（cli + DependencyResolver + WebBuilder + installer）。完整快照见本仓库 git `0f467875` 与 [0001](./0001-baseline.md)。

## 当前形状（v7.2.1，2026-12-07 release）

### skills/ — 5 模块 32 个 skill

| 模块 | skills | 内容 |
| --- | --- | --- |
| `core-tools`（12） | `bmad`、`bmad-facilitate`、`bmad-brainstorming`、`bmad-advanced-elicitation`、`bmad-shard-pro`、`bmad-customize`、`bmad-party-mode`、`bmad-review`、`bmad-ingest`、`bmad-deep-recon`、`bmad-forge-idea` 等 | 模块无关的公共能力（100% 不得引用 method 概念，AGENTS.md 硬规则） |
| `method`（14） | `bmad-agent-analyst/architect/dev/pm/po/ux-designer`（6 专家）、`bmad-build`、`bmad-build-auto`、`bmad-code-review`、`bmad-qa-generate-e2e-tests`、`bmad-retrospective`、`bmad-walkthrough`、`bmad-project-context`、`bmod-method` | 敏捷交付方法论本体 |
| `toolsmith`（4） | `bmad-toolsmith` 等 | skill 的构建/评估/可定制化工具 |
| `creative` / `founder`（各 1） | `bmod-creative` / `bmod-founder` | 领域模块（取代 v4 expansion-packs 概念） |

### 角色重划

| v4 | v7 | 变化 |
| --- | --- | --- |
| Mary 📊 analyst | Mary（`bmad-agent-analyst`） | 存活，改 SKILL.md 格式 |
| John 📋 pm | John（`bmad-agent-pm`） | 存活 |
| Winston 🏗️ architect | Winston（`bmad-agent-architect`） | 存活 |
| Sally 🎨 ux-expert | Sally（`bmad-agent-ux-designer`） | 存活，职能扩到品牌/触发图 |
| Sarah 📝 po | **Sofia**（`bmad-agent-po`） | 存活换名；ticket 切片专职 |
| James 💻 dev | **Amelia**（`bmad-agent-dev`） | 存活换名；`bmad-build` 端到端交付（计划→码→评审→验证） |
| Bob 🏃 sm | **无** | 职能并入 Sofia 切片与 `bmad-build` 计划段 |
| Quinn 🧪 qa | **无** | 评审独立为 `bmad-code-review`；QA 缩为 `bmad-qa-generate-e2e-tests` |
| bmad-master / bmad-orchestrator | `bmad`（core-tools） | 合并为单一首席幕僚：顾问、路由、安装管理 |

### 新运行时

- **安装**：仓库树即分发物（`npx skills add bmad-code-org/BMAD-METHOD`、插件市场）；`_bmad/` 项目内运行时由 `setup.py` 增量更新（保 `_bmad/memory/`、`_bmad/render/` 等活动文件）
- **定制**：`_bmad/custom/` + `resolve_customization.py`（persona/config/menu 全可覆盖，升级不清）
- **ticket tree**：`program-* / initiative-* / epic-* / story` 容器层级（`tickets.py`），spec 用 EARS + ASD-STE100 确定性 lint（`spec_lint.py`）与 PRD→回顾的逐字 ID 追溯（`tickets.py trace`）
- **知识路由**：`knowledge.py --digest` 跨模块检索
- **平台**：Claude Code / Antigravity / Codex / Cursor 四平台 hooks（`tools/hooks/`）
- **质量**：`uv run tools/quality.py`（pre-commit + 校验器 + pytest + help 新鲜度 + docs-site 检查）；Python PEP 723 内联依赖，`uv run` 直接执行
- **文档**：Astro `docs-site/`（docs.bmad-method.org）
- **分支**：PR 走 `dev`；`main` 仅按 `tools/release.md` 发版；v4 遗产在 `V6.12` 分支

## 对 `_digested/` 的影响

| 位置 | 影响程度 | 需要改什么 |
| --- | --- | --- |
| `README.md` | 🔴 已重写 | 心智模型换为 bmad 首席幕僚 + Fast Lane/Full Depth + ticket tree |
| `MAINTAINING.md` | 🔴 已重写 | 事实基线 32 skills 新计数；同步流程改 quality.py |
| `system/` 全部 8 页 | 🔴 全部重写 | repo-layout / skill-anatomy / 安装运行时 / 定制 / ticket-tree 取代旧七页 |
| `patterns/` 全部 7 页 | 🔴 全部重写 | philosophy 部分存活但须 v7 重述；planning/dev-loop 合并为 delivery-loop；test-architect→quality-gates；expansion-packs→modules-ecosystem |
| `agents/` 全部 11 页 | 🔴 全部重写 | 六专家新页（2 人换名）+ bmad 首席幕僚；sm/qa/master/orchestrator 四页删除 |
| `workflows/` 2 页 | 🔴 全部重写 | 6 条 YAML workflow 退役；改讲 Fast Lane / Full Depth 交付循环 |
| `tools/check_docs.py` | 🔴 已重写 | 覆盖检查改 32 skills 计数与模块结构 |
| `_change_log/0001` | 🟢 | 不改——历史记录 |

## 对 `_faq_on_digested/` 的影响

| FAQ 条目 | 影响程度 | 需要复查什么 |
| --- | --- | --- |
| 01 选型 | 🟡 已改 | Fast Lane 改变了"要不要全套"的成本结构 |
| 02 新对话 | 🟡 已改 | 结论存活但机制改述（ticket tree sources distill） |
| 03 Story 质量 | 🔴 已重写 | Story→story ticket；AC→EARS；质量线全部重对 v7 |
| 04 陷阱 | 🟡 已改 | v4 十七坑中的结构类坑消失；纪律类坑重验 |
| 05 存量接入 | 🟡 已改 | v7 有 `bmad-ingest` / `migrate_v6.py` 专门通道 |
| 06 成本 | 🟡 已改 | Fast Lane 即省；yolo 语义变化 |

## 优先级建议

1. **第一优先**: 路由层（README / MAINTAINING / 各层索引）——一切页面的入口
2. **第二优先**: system/ 五页（新结构的部件清单）
3. **第三优先**: agents/ 七页 + patterns/ 六页
4. **可选**: FAQ 六问逐条 v7 复验

## 核对记录

- [x] 上游 commit 跨度已记录（e65bd65b → 466d3822，2,522 commits）
- [x] 六个 add/add 冲突全部取上游语义（README/CHANGELOG/CONTRIBUTING/LICENSE/FUNDING.yaml/discord.yaml）
- [x] 上游已删目录已清除（bmad-core/common/dist/expansion-packs/旧 tools/旧配置），工作树顶层与 origin/main 一致（外加消化层）
- [x] `.gitignore` 未动（用户要求，本地版本保留）
- [x] 32 skills / 5 模块 / 六专家角色名已核对源文件 frontmatter
- [x] 消化层重写执行计划：[`_plan-02-v7-digest-rewrite.md`](./_plan-02-v7-digest-rewrite.md)
