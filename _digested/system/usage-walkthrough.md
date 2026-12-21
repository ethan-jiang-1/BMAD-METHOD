# 实际使用走通一遍

> [消化层首页](../README.md) · 所属层：system

## 核心机制：BMAD 安装器是「翻译层」

BMAD 的安装器 (`npx bmad-method install`) 做的事情是：

1. **读取** `.bmad-core/agents/` 中的通用 Agent 定义（Markdown + YAML）
2. **转译** 成目标 IDE 的原生配置格式
3. **写入** 到该 IDE 期望的配置路径

```text
.bmad-core/agents/pm.md  (通用源文件)
        ↓ 安装器转译
┌──────────────────────────────────────────────┐
│ Cursor  → .cursor/rules/bmad/pm.mdc          │
│ Claude Code → .claude/commands/BMad/agents/pm.md  │
│ Windsurf → .windsurf/workflows/pm.md         │
│ Cline → .clinerules/pm.md                    │
│ Roo Code → .roomodes (JSON)                  │
│ Gemini CLI → .gemini/commands/BMad/agents/pm.toml │
└──────────────────────────────────────────────┘
```

**关键理解**：IDE 不会直接读取 `.bmad-core/agents/pm.md`。IDE 读取的是安装器为它生成的原生格式文件。

---

## 各 IDE 的真实集成方式

### Cursor IDE

**触发语法：`@pm`（Cursor Rules 机制）**

安装器执行的操作：
1. 读取 `.bmad-core/agents/pm.md` 的 YAML 定义
2. 生成 `.cursor/rules/bmad/pm.mdc` 文件（Cursor 专有格式）
3. `.mdc` 文件包含 frontmatter + Agent YAML + 激活指令

生成的 `.mdc` 文件结构：

```markdown
---
description: 
globs: []
alwaysApply: false
---

# PM Agent Rule

This rule is triggered when the user types `@pm` and activates the Product Manager agent persona.

## Agent Activation

CRITICAL: Read the full YAML, start activation...

```yaml

agent:
  name: Pamela
  id: pm
  title: Product Manager
  ...
（完整的 YAML 定义）

```text

## File Reference

The complete agent definition is available in [.bmad-core/agents/pm.md](...).
```

**原理**：Cursor 有自己的 Rules 系统，`.mdc` 文件注册在 `.cursor/rules/` 下。当你输入 `@pm` 时，Cursor 匹配到这个规则，将其内容加载到发送给 LLM 的上下文中。

### Claude Code

**触发语法：`/pm`（斜杠命令，不是 @）**

安装器执行的操作：
1. 读取 `.bmad-core/agents/pm.md`
2. 生成 `.claude/commands/BMad/agents/pm.md`
3. 文件内容 = 命令头 + 完整的 Agent 定义

生成的文件结构：

```markdown
# /pm Command

When this command is used, adopt the following agent persona:

<!-- Powered by BMAD™ Core -->
# pm
（完整的 Agent 定义内容）
```

**注意**：Claude Code 使用 `/` 斜杠命令，不是 `@`。

### Windsurf

**触发语法：`/pm`（Workflows 机制）**

安装器执行的操作：
1. 读取 `.bmad-core/agents/pm.md`
2. 生成 `.windsurf/workflows/pm.md`
3. 添加 Windsurf 专有的 frontmatter

生成的文件结构：

```markdown
---
description: pm
auto_execution_mode: 3
---

<!-- Powered by BMAD™ Core -->
# pm
（完整的 Agent 文件内容）
```

### Roo Code / Kilo Code

**触发方式：模式选择器（UI 操作）**

安装器生成 `.roomodes` 或 `.kilocodemodes` 文件（JSON），定义自定义模式。用户通过状态栏的模式选择器切换到 `bmad-dev`、`bmad-pm` 等模式。

### Gemini CLI / Qwen Code

**触发语法：`/BMad:agents:pm`**

安装器生成 `.gemini/commands/BMad/agents/pm.toml`。

### Cline

**触发语法：`@pm`**

安装器生成 `.clinerules/pm.md`。

### Trae

**触发语法：`@pm`**

安装器生成 `.trae/rules/pm.md`。

---

## 完整的实际使用演示

### 步骤一：安装 BMAD

```bash
mkdir my-app && cd my-app
npm init -y

# 交互式安装 — 选择你的 IDE
npx bmad-method install
```

安装完成后，项目结构（以 Cursor 为例）：

```text
my-app/
├── .bmad-core/              ← BMAD 核心内容（通用源文件）
│   ├── agents/
│   │   ├── pm.md
│   │   ├── architect.md
│   │   ├── dev.md
│   │   └── ...
│   ├── tasks/
│   ├── templates/
│   ├── checklists/
│   ├── data/
│   ├── workflows/
│   └── core-config.yaml
├── .cursor/                  ← Cursor 原生配置
│   └── rules/
│       └── bmad/
│           ├── pm.mdc        ← 安装器从 pm.md 生成
│           ├── architect.mdc
│           ├── dev.mdc
│           └── ...
└── ...
```

### 步骤二：使用代理

**Cursor IDE**：

在 Chat 窗口输入：

```text
@pm 为一个 Todo App 创建 PRD
```

实际发生的事情：

```text
你输入: @pm 为一个 Todo App 创建 PRD
    ↓
Cursor 的 Rules 系统匹配到 .cursor/rules/bmad/pm.mdc
    ↓
Cursor 读取 .mdc 文件中的完整 Agent 定义（YAML）
    ↓
将 Agent 定义 + 你的请求 一起发送给后端 LLM
    ↓
LLM 理解 PM 代理的人格、任务、模板
    ↓
LLM 以 PM 的身份执行任务
    ↓
返回 PRD 文档
```

**Claude Code**：

```text
/pm 为一个 Todo App 创建 PRD
```

（注意是 `/` 斜杠，不是 `@`）

### 步骤三：完整开发流程

```bash
# 1. PM 创建 PRD（Cursor）
@pm *create prd for a todo app

# 2. Architect 创建架构设计
@architect *create architecture based on docs/prd.md

# 3. PO 验证文档一致性
@po *run master checklist

# 4. PO 分片文档
@po *shard docs/prd.md
@po *shard docs/architecture.md

# 5. SM 创建第一个 Story
@sm *create-next-story

# 6. Dev 实现 Story
@dev implement story docs/stories/1.1.xxx.md

# 7. QA 评审（可选）
@qa *review docs/stories/1.1.xxx.md
```

---

## 各 IDE 触发语法速查表

| IDE | 安装路径 | 触发语法 | 示例 |
| ----- | --------- | --------- | ------ |
| **Cursor** | `.cursor/rules/bmad/` | `@agentId` | `@pm create prd` |
| **Claude Code** | `.claude/commands/BMad/agents/` | `/agentId` | `/pm create prd` |
| **Windsurf** | `.windsurf/workflows/` | `/agentId` | `/pm create prd` |
| **Roo Code** | `.roomodes` | 模式选择器 UI | 选择 `bmad-pm` |
| **Kilo Code** | `.kilocodemodes` | 模式选择器 UI | 选择 `bmad-pm` |
| **Cline** | `.clinerules/` | `@agentId` | `@pm create prd` |
| **Trae** | `.trae/rules/` | `@agentId` | `@pm create prd` |
| **Gemini CLI** | `.gemini/commands/BMad/` | `/BMad:agents:agentId` | `/BMad:agents:pm` |
| **Qwen Code** | `.qwen/commands/BMad/` | `/BMad:agents:agentId` | `/BMad:agents:pm` |
| **GitHub Copilot** | `.github/chatmodes/` | Agent 模式选择 | 选择 Agent |
| **Auggie CLI** | `.augment/commands/bmad/` | `/bmad:agentId` | `/bmad:pm` |
| **OpenCode** | `opencode.jsonc` | 自然语言引用 | "As pm, create..." |
| **Codex** | `AGENTS.md` | 自然语言引用 | "As pm, create..." |

---

## 常见问题

### Q: 为什么不同 IDE 的触发方式不同？

因为每个 IDE 有自己的「代理/规则/命令」系统。BMAD 安装器的作用就是把统一的 Agent 定义翻译成每个 IDE 能理解的格式。这是 BMAD 支持 15+ IDE 的关键设计。

### Q: `.bmad-core/` 和 `.cursor/rules/bmad/` 的关系是什么？

- `.bmad-core/` = **通用源文件**，包含 Agent 定义、任务、模板等
- `.cursor/rules/bmad/` = **Cursor 专用的翻译产物**，由安装器自动生成

修改 `.bmad-core/` 后需要重新运行安装器才能同步更新到 IDE 配置。

### Q: 可以改 Agent 名字吗？比如 `@product-manager` 代替 `@pm`？

可以，但需要：
1. 重命名 `.bmad-core/agents/pm.md` → `product-manager.md`
2. 更新文件内 YAML 的 `id` 字段
3. 重新运行 `npx bmad-method install`

安装器会自动生成对应的 `.cursor/rules/bmad/product-manager.mdc`。

### Q: Web UI（ChatGPT/Gemini）怎么用？

Web UI 不涉及 IDE 集成，而是使用预构建的团队捆绑包：
1. 到 `dist/teams/` 找到 `team-fullstack.txt`
2. 上传到 ChatGPT/Gemini 的自定义 Agent
3. 使用 `*agent pm`、`*agent architect` 等命令切换代理

---

## 源码参考

本文所有结论均基于以下源码的静态分析：

- 安装配置：`tools/installer/config/install.config.yaml`
- IDE 安装逻辑：`tools/installer/lib/ide-setup.js`
- 基础安装逻辑：`tools/installer/lib/ide-base-setup.js`
- Agent 路径查找：`tools/installer/lib/ide-base-setup.js` → `findAgentPath()`
- Cursor 安装：`ide-setup.js` → `setupCursor()` (L905-924)
- Claude Code 安装：`ide-setup.js` → `setupClaudeCodeForPackage()` (L1002-1097)
- Windsurf 安装：`ide-setup.js` → `setupWindsurf()` (L1315-1344)