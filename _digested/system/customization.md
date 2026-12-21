# 定制体系

> [消化层首页](../README.md) · 所属层：system ｜ 源码：`skills/core-tools/bmad-customize/SKILL.md`、各 skill 的 `customize.toml`

## 设计问题：升级 vs 个性化

每个 skill 都可能被你想改：Mary 的菜单、Winston 的原则、PRD 模板的章节。但 skill 文件夹会被 `npx skills update` 覆盖——v7 的答案是**把"出厂"与"定制"拆成两层**：

```text
skills/method/bmad-agent-analyst/customize.toml   ← 出厂默认（更新时被覆盖，禁手改）
_bmad/custom/<skill>.toml                          ← 你的覆盖（升级不动）
```

`resolve_customization.py` 在每次 skill 激活时把两层合并。解析失败时 skill 退回出厂的 `customize.toml` 并**明说**覆盖没生效——不静默。

## `_bmad/custom/` 的四类面

`bmad-customize` 把定制请求路由到四种文件（`SKILL.md` Step 1 的分类，值得背）：

| 你想改 | 落点 | 提交策略 |
| --- | --- | --- |
| 单个 skill 的行为 | `_bmad/custom/<skill>.toml` | 团队：`*.toml`（入库）；个人：`*.user.toml`（gitignore） |
| 跨 skill 的规则 | `_bmad/custom/rules.toml`（或 `.user.toml`） | 同上 |
| 中央/模块设置（`[core]`、`[modules.<code>]`） | `_bmad/custom/config.toml`（或 `.user.toml`） | 同上 |
| 文档模板（PRD/简报/deck 的章节、提示词、rubric） | `_bmad/custom/facilitate-templates/` | 同上 |

两条红线（原话精神）：**永不改已安装的 skill 目录**；**永不改 setup 拥有的 `_bmad/config.toml`**——中央配置的定制只写进 custom 层的 config.toml。当出厂 `customize.toml` 没暴露你要的字段，bmad-customize 会明说"没这个可改的"，而不是发明字段。

## 合并语义（背下来）

`customize.toml` 注释里定义的三条结构规则：

| 类型 | 合并行为 | 例子 |
| --- | --- | --- |
| 标量 | 覆盖胜 | `icon = "📊"` 换图标 |
| 数组 | 追加 | `persistent_facts` 加组织规则 |
| 带 `code`/`id` 的表数组 | 同 id 替换、新 id 追加 | 改 `{agent.menu}` 某一项 |

## 个人 vs 团队

`.user.toml` 后缀的文件进 `.gitignore`——个人偏好（你的沟通语言、你的 persistent_facts）；无后缀的入库——团队规范（组织的架构原则、PRD 模板的合规章节）。`setup.py --status` 会检查 `custom_gitignore: unprotected` 并警告个人答案可能泄漏进仓库。

## 和 v4 的对照

v4 想改人格要直接编辑 `.bmad-core/agents/pm.md`（更新即丢）；v7 把"身份"（name/title，不可改）与"行为"（role/menu/principles，可覆盖）分开——**换人格去造新 skill，改行为走 custom 层**。这就是 README 里 "Customizable without forking" 的实现。

## 深入

- 出厂层有什么可改 → [SKILL.md 解剖](./skill-anatomy.md) 的 customize.toml 一节
- 定制模板怎样影响 facilitate 产出 → [facilitate-engine](../patterns/facilitate-engine.md)
