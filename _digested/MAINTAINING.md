# 维护约定

这份约定管的是本仓库的**消化层**：`_digested/` 与 `_faq_on_digested/`。它不描述 BMAD-METHOD 本身的行为，只描述这些解释材料怎样与上游同步、怎样保持不自相矛盾。

## 一句话

源码说当前行为，digest 说结构与理由，FAQ 说操作者的判断与动作，change log 说历史。四者不能互相冒充。

## 四层边界

| 位置 | 回答什么 | 事实来源 | 允许写时间性内容 |
| --- | --- | --- | --- |
| `bmad-core/**`、`common/**`、`expansion-packs/**`、`tools/**`、`docs/**` | 今天实际会怎样 | 它们自己 | 只在自身的 CHANGELOG 里 |
| [`_digested/`](./README.md) | 系统怎样组织、为什么这样拆 | 以上源码 | 否，只写当前态 |
| [`_faq_on_digested/`](../_faq_on_digested/README.md) | 操作者该怎么想、怎么做 | 判断对齐源码 | 否，只写当前态 |
| [`_change_log/`](./_change_log/README.md) | 上游从什么变成什么、为什么 | 上游 diff 与版本号 | 是，历史只在这里 |

一条硬规则：**digest 与源码冲突时，改 digest，不改源码。** 如果源码本身可疑，在 FAQ 里记为观察，不要把它写成"设计意图"。

## 事实基线（check 脚本会核对）

解读页里出现的计数必须与源码一致，改源码后同步改这里：

- agents：10（`bmad-core/agents/`：analyst, architect, bmad-master, bmad-orchestrator, dev, pm, po, qa, sm, ux-expert）
- agent-teams：4（`team-all` / `team-fullstack` / `team-ide-minimal` / `team-no-ui`）
- workflows：6（greenfield × fullstack / service / ui + brownfield × 同三型）
- templates：13；tasks（bmad-core）：21；checklists：6；data：6
- common 回退资源：tasks 2（create-doc / execute-checklist）+ utils 2
- expansion-packs：5（2d-phaser / 2d-unity / creative-writing / godot / infrastructure-devops）

不要把计数写成"永远如此"——写"截至当前基线"，变化走 change log。

## 写作规则

1. **同一张表只在一处维护。** `system/` 与 `patterns/` 之间不重复机制表，另一处只留链接。
2. **当前解读页不依赖历史背景。** "以前是 X 现在是 Y"只属于 `_change_log/`。
3. **引用源码用仓库相对路径**（`bmad-core/tasks/create-next-story.md`），并保证链接可解析。
4. **不写不可核查的永恒事实。** 模型名、默认值、目录数都带基线。
5. agent 单页（`agents/<id>.md`）的命令表、依赖表从对应源文件的 YAML 提炼，不凭记忆写。

## 每次上游同步的流程

1. 更新同步线：

   ```bash
   git fetch origin
   git log --oneline -1 origin/main          # 记下旧位置先
   git diff --stat <上次同步的短 SHA>..origin/main -- bmad-core common expansion-packs tools docs

```text

2. 合入：

   ```bash
   git merge origin/main                     # 在 ethan 分支上
   ```

3. 读 diff，按 [`_change_log/_TEMPLATE.md`](./_change_log/_TEMPLATE.md) 写新记录，编号取下一个同步序号。上游没变就不写、不编号。

4. 按影响矩阵更新 `_digested/` 与 `_faq_on_digested/`：先改索引与路由页，再改单页。每个 🔴/🟡 写明"需要改什么"。

5. 一致性检查：

   ```bash
   python3 _digested/tools/check_docs.py
   ```

   退出码 0 才能提交。它检查链接可解析、孤儿页、agent/workflow 计数与源码一致、索引行覆盖单页、FAQ 编号连续。

6. 提交。提交信息用 `docs:` 前缀。

## 本地修订

对消化层本身的修订（改措辞、补图、修链接）**不进 change log**，只留在 git 提交里。change log 只记上游变化。
