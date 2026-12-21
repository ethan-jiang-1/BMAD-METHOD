# 模块生态：从 expansion pack 到开放生态

> [消化层首页](../README.md) · 所属层：patterns ｜ 源码：`skills/method/bmod-method/bmod.toml`、`skills/core-tools/bmad/references/setup.md`

## 一句话

v4 的 expansion pack 是"核心 + 外挂"；v7 的模块是**平等的一等公民**——`bmod.toml` 清单 + 模块目录 + 插件市场，`bmad` 首席幕僚跨模块路由，官方自己的 method 也只是其中一个模块。

## 模块的解剖：bmod.toml

模块 = 一组 skill + 一份清单。以官方 method 模块为例：

```toml
[bmod]
code = "method"
version = "7.2.1"
update_source = "github:bmad-code-org/BMAD-METHOD/skills/method"
skills = [ …13 个 skill… ]
required_skills = [{ skill = "bmad", version = "7.0.0", source = "…/core-tools" }]
scripts = ["scripts/tickets.py", "scripts/spec_lint.py", "scripts/frontmatter.py"]
pre_install_message / post_install_message = """…"""   # 安装前后逐字转述给用户
```

要点：

- **依赖带版本**（method 需要 `bmad >= 7.0.0`）——模块间是显式契约，不是目录约定
- **模块自带脚本**（tickets / spec_lint / frontmatter）随模块安装进 `_bmad/<module>/scripts/`
- **安装消息逐字转述**：setup 协议规定引述 pre/post 消息"全量、原样、不总结"——模块作者与安装者的唯一沟通通道

## 当前基线的五模块

| 模块 | code | 定位 |
| --- | --- | --- |
| `core-tools` | core | 公共底座，**100% 模块无关**（AGENTS.md 硬规则：不得引用 method 的 ticket/PRD 概念） |
| `method` | method | 敏捷交付方法论（六专家 + 交付 skill） |
| `toolsmith` | — | skill 锻造：造新 skill、评估、把第三方 skill 可定制化 |
| `creative` | — | 创意写作领域 |
| `founder` | — | 创业领域 |

core-tools 的无关性是生态的地基：method 换掉、creative 换掉，公共能力照常服务任何新模块。

## 分发通道

1. **`npx skills add`**：仓库树直接装（GitHub source）
2. **插件市场**：模块目录的 `source` 可以是 `plugin:`——setup 时提供从活跃市场安装并跑模块 setup（v7.2.1 修复了这条链路）
3. **模块目录**：`modules.py catalog` 列出可用官方模块，bmad setup 流程内呈现

## 自定义模块

两条路：

1. **改现有**：`bmad-customize` 的定制层（`_bmad/custom/`）+ 模板扩展——不改模块源码
2. **造新的**：`bmad-toolsmith` 锻造新 skill / 新模块，包括把**第三方 skill** 评估、优化、改造成可定制的——README 的 "Truly open, not a funnel" 落在这

外部追踪器（Linear / Jira / GitHub Issues）不走模块——官方 post_install 消息指路：定制 PO agent 或让 bmad 帮你配。

## 与 v4 的对照

| v4 expansion pack | v7 module |
| --- | --- |
| 覆盖级联 pack → bmad-core → common | 平等模块 + 显式依赖（required_skills + 版本） |
| 覆盖同名文件实现定制 | `_bmad/custom/` 覆盖层（升级安全） |
| 目录约定（`expansion-packs/<name>/`） | `bmod.toml` 清单 + source + 安装消息 |
| 只服务软件开发 | creative / founder / 你的领域模块，同一机制 |

## 深入

- skill 三件套与 required/recommended 语义 → [skill-anatomy](../system/skill-anatomy.md)
- 定制层的四类落点 → [定制体系](../system/customization.md)
- 安装与更新流 → [installation-runtime](../system/installation-runtime.md)
