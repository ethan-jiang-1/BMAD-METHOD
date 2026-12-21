# 维护约定

这份约定管的是本仓库的**消化层**：`_digested/` 与 `_faq_on_digested/`。它不描述 BMAD-METHOD 本身的行为，只描述这些解释材料怎样与上游同步、怎样保持不自相矛盾。

## 一句话

源码说当前行为，digest 说结构与理由，FAQ 说操作者的判断与动作，change log 说历史。四者不能互相冒充。

## 四层边界

| 位置 | 回答什么 | 事实来源 | 允许写时间性内容 |
| --- | --- | --- | --- |
| `skills/**`、`tools/**`、`docs/**`、`docs-site/**`、`tests/**`、`evals/**` | 今天实际会怎样 | 它们自己 | 只在自身 CHANGELOG 里 |
| [`_digested/`](./README.md) | 系统怎样组织、为什么这样拆 | 以上源码 | 否，只写当前态 |
| [`_faq_on_digested/`](../_faq_on_digested/README.md) | 操作者该怎么想、怎么做 | 判断对齐源码 | 否，只写当前态 |
| [`_change_log/`](./_change_log/README.md) | 上游从什么变成什么、为什么 | 上游 diff 与版本号 | 是，历史只在这里 |

两条硬规则：

1. **digest 与源码冲突时，改 digest，不改源码。** 源码可疑就记观察，别写成"设计意图"。
2. **上游文件一律取上游语义。** 合并冲突时 `--theirs`；`.gitignore` 是唯一例外（用户要求保持本地版本，永不改动）。

## 事实基线（check_docs.py 会核对，改源码后同步改这里）

基线：**v7.2.1**（2026-12，上游 commit `466d3822` 线）

- skills：**32**，五个模块——`core-tools` 12 / `method` 14 / `toolsmith` 4 / `creative` 1 / `founder` 1
- 入口：`bmad`（core-tools，首席幕僚：顾问 / 路由 / 安装管理）
- 六专家（`skills/method/bmad-agent-*`）：Mary·analyst / John·pm / Winston·architect / Sally·ux-designer / Sofia·po / Amelia·dev
- 交付：`bmad-build`（端到端）、`bmad-build-auto`、`bmad-code-review`、`bmad-qa-generate-e2e-tests`、`bmad-retrospective`、`bmad-walkthrough`
- 引擎与公共件：`bmad-facilitate`（文档 create/update/validate 统一引擎）、`bmad-shard-pro`、`bmad-brainstorming`、`bmad-advanced-elicitation`、`bmad-customize`、`bmad-party-mode`、`bmad-ingest` 等
- 运行时：`_bmad/`（scripts/knowledge.py、resolve_customization.py、resolve_config.py、list_templates.py、method/scripts/tickets.py）
- ticket 层级：`program-* / initiative-* / epic-* / story`；规格 EARS + ASD-STE100（`spec_lint.py`、`tickets.py trace`）
- 平台：Claude Code / Antigravity / Codex / Cursor（`tools/hooks/`）
- 工具链：Python（PEP 723 + `uv run`）；上游质量闸 `uv run tools/quality.py`
- 分支：PR → `dev`；`main` 仅按 `tools/release.md` 发版；`V6.12` 分支养 v4/npm 遗产
- 仓库内 dogfood 安装：`.agents/`、`.claude/`、`_bmad/`（`tools/dogfood.py` 刷新，**禁手改**）

## 写作规则

1. **同一张表只在一处维护。** `system/` 与 `patterns/` 之间不重复机制表，另一处只留链接。
2. **当前解读页不依赖历史背景。** "v4 是 X 现在是 Y"只属于 `_change_log/`。
3. **引用源码用仓库相对路径**（`skills/method/bmad-build/SKILL.md`），并保证链接可解析。
4. **不写不可核查的永恒事实。** skill 数、角色名、平台列表都带基线（本文件）。
5. agent 单页（`agents/<name>.md`）的定位与调用方式从对应 `SKILL.md` 的 frontmatter 与正文提炼，不凭记忆写。

## 每次上游同步的流程

1. 看清上游变了什么：

   ```bash
   git fetch origin
   git log --oneline -1 origin/main
   git diff --stat <上次同步的短 SHA>..origin/main -- skills tools docs docs-site
   ```

2. 合入 `ethan`：`git merge origin/main`（冲突取上游语义，`.gitignore` 除外）。上游重写过历史时加 `--allow-unrelated-histories` 并按 0002 先例清理死目录。

3. 读 diff，按 [`_change_log/_TEMPLATE.md`](./_change_log/_TEMPLATE.md) 写新记录（下一个编号见 change log README），大改先在 `_plan-NN` 里盘算再动手。上游没变就不写、不编号。

4. 按影响矩阵更新 `_digested/` 与 `_faq_on_digested/`：先改索引与路由页，再改单页。每个 🔴/🟡 写明"需要改什么"。

5. 一致性检查（退出码 0 才能提交）：

   ```bash
   python3 _digested/tools/check_docs.py
   ```

6. 提交，信息用 `docs:` 前缀。

## 本地修订

对消化层本身的修订（改措辞、补图、修链接）**不进 change log**，只留在 git 提交里。change log 只记上游变化；跨阶段的大盘算放 `_plan-NN` 文件并在完成后冻结。
