# Change Log / 上游同步记录

这个目录**只记录上游同步**：每次把上游 [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) 的新版本拉进本仓库，就在这里记下变了什么、为什么需要改解读。上游没有变化，就没有记录，也不占编号。

> 本地对 `_digested/`、`_faq_on_digested/` 的修订**不属于这里**——它们只留在 git 提交里（见 [MAINTAINING](../MAINTAINING.md) 的"本地修订"一节）。

## 与当前解读的边界

`_change_log/` 回答"上游从什么变成什么、为什么需要改解读"；[`system/`](../system/README.md)、[`patterns/`](../patterns/README.md)、[`agents/`](../agents/README.md) 只描述当前行为与当前结构。版本对比、旧行为、同步批次等时间性解释写在这里。同步完成后，当前解读页要改写成不依赖历史背景也能成立的说明。

## 编号就是同步次数

| 编号 | 含义 |
| --- | --- |
| `0001` | 消化层建立时的上游基线：`e65bd65b`（2026-02-28） |
| `0002`… | 下一次上游变化起依此递增 |

批次、review、改错别字都不占号。

## 为什么需要这个

BMAD-METHOD 以 PR 与版本号持续演进：改 agent YAML、加模板、调 `core-config.yaml` 字段、动依赖解析器。这些变更会让 `_digested` 的解释过时，也会让 FAQ 的结论失效。没有一份同步记录，就不知道哪些页面需要复查。

## 每条记录包含

- 同步窗口（日期 + 上游 commit 跨度）
- 核心主题
- 按文件域拆解（agents / workflows / templates / tasks / checklists / data / config / 工具链 / docs）
- 对 `_digested/` 的影响评估（🟢🟡🔴）
- 对 `_faq_on_digested/` 的影响评估
- 优先级建议
- 核对记录

## 命名约定

```text
NNNN-{descriptor}.md
```

- `NNNN`：同步序号，4 位补零。第一次是基线 `0001`，此后每次上游变化递增。
- `descriptor`：简短、kebab-case，描述这次同步的主题或版本范围。

## 已有记录

| 编号 | 内容 |
| --- | --- |
| [0001](./0001-baseline.md) | 消化层建立时的上游基线（`e65bd65b`，2026-02-28） |
| [0002](./0002-v4-to-v7-agent-skills.md) | v4 → v7 Agent Skills 架构换血（`e65bd65b` → `466d3822`，2,522 commits）；执行计划见 [`_plan-02`](./_plan-02-v7-digest-rewrite.md) |

## 每次同步的流程

1. 看清上游变了什么：

   ```bash
   git fetch origin
   git log --oneline -1 origin/main
   git diff --stat <上次同步的短 SHA>..origin/main -- bmad-core common expansion-packs tools docs
   ```

2. 合入 `ethan` 分支：`git merge origin/main`。

3. 读 diff，按 [`_TEMPLATE.md`](./_TEMPLATE.md) 写新记录，编号取下一个同步序号。

4. 按影响矩阵更新 `_digested/` 与 `_faq_on_digested/`。先改索引与路由页，再改单页。每个 🔴/🟡 都要写"需要改什么"。

5. 一致性检查，退出码 0 才能提交：

   ```bash
   python3 _digested/tools/check_docs.py
   ```

6. 提交，信息用 `docs:` 前缀。

## 写作要求

- 变更记录可以引用 commit、版本号；当前解读页不要依赖这些。
- 不涉及也要写"核对过哪里"，避免下次重复判断。
- 删除或改名的 agent / template / task，在影响矩阵里单独列一行，并检查所有指向它的链接。
- 上游没变就不写、不编号。
