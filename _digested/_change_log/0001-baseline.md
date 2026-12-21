# Sync 0001: baseline

**日期**: 2026-02-28（上游 tip 日期）/ 消化层建立日：本目录创建日

**上游版本**: `e65bd65b`（`origin/main` tip，"update"）

**同步窗口**: 基线，无跨度

**本地合入**: 无——这是消化层建立时的快照，不是一次上游变更。

## 核心主题

这是消化层的基线，不是一次上游变更。它固定三件事：BMAD-METHOD 在 `e65bd65b` 的形状、消化层的第一版结构、以及后续同步要对照的起点。

基线时的形状（事实基线，与 [MAINTAINING](../MAINTAINING.md) 保持同步）：

- 10 个 agent：analyst, architect, bmad-master, bmad-orchestrator, dev, pm, po, qa, sm, ux-expert
- 4 个 agent-teams：`team-all` / `team-fullstack` / `team-ide-minimal` / `team-no-ui`
- 6 个 workflow：greenfield × fullstack / service / ui + brownfield × 同三型
- 13 个模板、21 个任务、6 个检查单、6 个 data 文件
- common 回退：2 个任务（create-doc / execute-checklist）+ 2 个 utils
- 5 个官方扩展包：2d-phaser / 2d-unity / creative-writing / godot / infrastructure-devops
- 构建链：`tools/cli.js` → `DependencyResolver`（级联查找 pack → bmad-core → common）→ `WebBuilder`（dist 打包）；`tools/installer/` 面向 15+ IDE

## 按文件域拆解

### agents / workflows / templates / tasks

| 维度 | 变更 | 意义 |
| --- | --- | --- |
| 全部 | 基线，未改动 | 后续同步以此为对照 |

## 对 `_digested/` 的影响

| 位置 | 影响程度 | 说明 |
| --- | --- | --- |
| `system/`（8 页 + 索引） | 🟢 | 本批创建：repo-layout / agent-anatomy / templates-tasks / core-config / runtime / installer / usage-walkthrough / ide-integration |
| `patterns/`（7 页 + 索引） | 🟢 | 本批创建：philosophy / planning-phase / dev-loop / context-engineering / test-architect / brownfield / expansion-packs |
| `agents/`（10 页 + 索引） | 🟢 | 本批创建，命令表与依赖表提炼自各 agent YAML |
| `workflows/`（索引 + anatomy） | 🟢 | 本批创建，骨架以 `greenfield-fullstack.yaml` 为参照 |
| `_change_log/` | 🟢 | 本批创建（本文件即基线记录） |

## 对 `_faq_on_digested/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
| --- | --- | --- |
| 全部条目 | 🟢 | 首批条目与基线同时建立，素材来自原 `_docs/11-最佳实践总结` 与 `12-常见陷阱与解决方案` |

## 优先级建议

1. **第一优先**: 无——基线本身。
2. **第二优先**: 下游同步到来时，先核对 [MAINTAINING](../MAINTAINING.md) 事实基线的计数是否漂移。

## 核对记录

- [x] 计数与源码一致（10/4/6/13/21/6/6）
- [x] 相对链接全部可解析（`tools/check_docs.py` 建立后由它持续保证）
- [x] 上游 tip 已记录（`e65bd65b`）
