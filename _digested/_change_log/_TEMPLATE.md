# Sync NNNN: {from_short} → {to_short}

> 只在上游 `BMAD-METHOD` 有变化时使用本模板。编号 = 第几次上游同步；本地修订不进这个序列，也不写进 change log。

**日期**: YYYY-MM-DD

**同步窗口**: `{from_short}` → `{to_short}`（共 N 个提交；关注路径 `bmad-core/ common/ expansion-packs/ tools/ docs/`）

**本地合入**: `ethan` 分支 `git merge origin/main`

## 核心主题

{一段话概括这一批上游变更的性质。}

## 按文件域拆解

### agents/ — 代理变更

| Agent | 变更 | 影响 | 意义 |
| --- | --- | --- | --- |
| `<id>.md` | 新增 / 删除 / 改写 / YAML 字段变化 | {行为上有什么不同} | {为什么对解读重要} |

### workflows / templates / tasks / checklists / data

| 维度 | 变更 | 意义 |
| --- | --- | --- |
| `workflows/` | {序列、条件步骤变化} | {开发路径会怎样不同} |
| `templates/` | {新增/删除/改写模板} | {哪些文档产物变形} |
| `tasks/` | {任务变化} | {哪个代理的命令行为变} |
| `checklists/` `data/` | {变化} | {验证与知识基础} |

### core-config / 工具链 / docs

| 维度 | 变更 | 意义 |
| --- | --- | --- |
| `core-config.yaml` | {字段变化} | {文档分片与输出位置} |
| `tools/`（CLI / resolver / builder / installer） | {变化} | {构建安装行为} |
| `docs/` `README` | {变化} | {官方说法与 digest 是否分叉} |
| `expansion-packs/` | {变化} | {覆盖级联} |

## 对 `_digested/` 的影响

| 位置 | 影响程度 | 需要改什么 |
| --- | --- | --- |
| `system/{file}.md` | 🟢 / 🟡 / 🔴 | {具体改什么；🟢 也写"核对过哪里"} |
| `patterns/{file}.md` | 🟢 / 🟡 / 🔴 | {…} |
| `agents/{id}.md` + `agents/README.md` | 🟢 / 🟡 / 🔴 | {命令表/依赖表是否要重提炼} |
| `workflows/*` | 🟢 / 🟡 / 🔴 | {…} |
| `MAINTAINING.md` 事实基线 | 🟢 / 🟡 / 🔴 | {计数是否变} |

## 对 `_faq_on_digested/` 的影响

| FAQ 条目 | 影响程度 | 需要复查什么 |
| --- | --- | --- |
| `{NN}-{slug}/` | 🟢 / 🟡 / 🔴 | {结论是否失效} |

## 优先级建议

1. **第一优先**: {先改哪些索引或路由页，为什么}
2. **第二优先**: {其次}
3. **可选**: {不紧急的}

## 核对记录

- [ ] 相对链接全部可解析
- [ ] agent / workflow / template / task 计数与源码一致（对照 `MAINTAINING.md` 事实基线）
- [ ] 上游 commit 跨度已记录
- [ ] 新增或删除的资源已在索引、单页、本记录三处同步
- [ ] `python3 _digested/tools/check_docs.py` 退出码 0
