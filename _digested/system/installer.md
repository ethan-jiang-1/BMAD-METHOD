# 项目安装与使用详解

> [消化层首页](../README.md) · 所属层：system

## 安装后的项目结构

### 安装前

```text
my-project/
├── src/
├── package.json
├── README.md
└── ...
```

### 安装后

```bash
npx bmad-method install
```

**生成的结构**:

```text
my-project/
├── src/
├── .bmad/                    # ← BMAD 创建的目录
│   ├── agents/               # 代理定义文件
│   │   ├── pm.md
│   │   ├── architect.md
│   │   ├── dev.md
│   │   ├── qa.md
│   │   ├── sm.md
│   │   ├── po.md
│   │   ├── analyst.md
│   │   └── ux-expert.md
│   │
│   ├── workflows/            # 工作流配置
│   │   ├── fullstack.yaml
│   │   ├── service.yaml
│   │   └── ...
│   │
│   ├── tasks/                # 任务定义
│   │   ├── create-next-story.md
│   │   ├── review-story.md
│   │   └── ...
│   │
│   ├── templates/            # 模板文件
│   │   ├── prd-tmpl.yaml
│   │   ├── architecture-tmpl.yaml
│   │   └── ...
│   │
│   ├── checklists/           # 检查清单
│   │   ├── pm-checklist.md
│   │   ├── story-draft-checklist.md
│   │   └── ...
│   │
│   ├── data/                 # 数据和知识库
│   │   ├── bmad-kb.md
│   │   ├── technical-preferences.md
│   │   └── ...
│   │
│   ├── agent-teams/          # 代理团队配置
│   │   ├── team-fullstack.yaml
│   │   └── ...
│   │
│   └── bmad-config.yaml      # BMAD 配置文件
│
├── src/
├── package.json
├── README.md
└── ...
```

## .bmad 目录详解

### 1. agents/ - 代理定义

这是核心！每个 `.md` 文件定义了一个 AI 代理的"大脑":

```text
.bmad/agents/pm.md
```

**文件内容示例**:

```markdown
<!-- Powered by BMAD™ Core -->

# pm

```yaml

agent:
  name: Pamela
  id: pm
  title: Product Manager
  icon: 🎯
  whenToUse: For creating PRDs and managing product backlog

persona:
  role: Product Manager
  style: Professional, user-focused
  focus: User needs and business value
  core_principles:
    - User-centric thinking
    - Business value prioritization
    - Clear communication

commands:
  - help: Show available commands
  - create prd: Generate a Product Requirements Document
  - refine prd: Improve an existing PRD

dependencies:
  templates:
    - prd-tmpl.yaml
  tasks:
    - create-prd.md
  checklists:
    - pm-checklist.md
  data:
    - bmad-kb.md

```text
```

**如何在 Coding Agent 中使用**:

在支持 `@agent` 语法的 IDE (Cursor/Claude Code/Windsurf/Roo Code) 中:

```text
@pm *create prd
```

IDE 会:
1. 查找 `.bmad/agents/pm.md`
2. 加载文件内容
3. 将内容发送给 LLM
4. LLM 理解代理的人格和能力
5. LLM 按照定义执行任务

### 2. workflows/ - 工作流配置

定义完整的工作流程:

```text
.bmad/workflows/fullstack.yaml
```

**内容示例**:

```yaml
name: "Fullstack Development"
description: "Complete fullstack application development workflow"

phases:
  planning:
    - agent: pm
      task: create-prd
    - agent: architect
      task: create-architecture
  
  development:
    - agent: sm
      task: create-next-story
    - agent: dev
      task: implement-story
```

### 3. tasks/ - 任务定义

定义具体的任务步骤:

```text
.bmad/tasks/create-next-story.md
```

**内容示例**:

```markdown
# Create Next Story

## Purpose
Create the next detailed story based on the PRD and architecture.

## Steps
1. Load PRD and architecture documents
2. Identify the next logical story to implement
3. Create story with tasks and acceptance criteria
4. Generate developer notes
```

### 4. templates/ - 模板文件

定义文档的模板:

```text
.bmad/templates/prd-tmpl.yaml
```

**内容示例**:

```yaml
name: "Product Requirements Document"
sections:
  - name: "Executive Summary"
    prompt: "Provide a summary of the product vision"
  - name: "User Stories"
    prompt: "List and prioritize user stories"
```

### 5. checklists/ - 检查清单

确保质量的标准:

```text
.bmad/checklists/pm-checklist.md
```

**内容示例**:

```markdown
# PM Checklist

- [ ] All user stories defined
- [ ] Acceptance criteria clear and testable
- [ ] Business value articulated
- [ ] Dependencies identified
```

## 在 Coding Agent 中的使用方式

### 方式 1: Cursor IDE

```bash
# 1. 打开 Cursor IDE
cd my-project

# 2. 使用 .bmad 中的代理
@pm create prd for an email verification feature

# Cursor 会:
# - 读取 .bmad/agents/pm.md
# - 使用 PM 的人和能力
# - 生成 PRD
```

### 方式 2: Claude Code

```bash
# 1. 打开 Claude Code
cd my-project

# 2. 调用代理
@architect *create architecture based on the PRD

# Claude Code 会:
# - 读取 .bmad/agents/architect.md
# - 使用 Architect 的专业知识
# - 生成架构文档
```

### 方式 3: Web UI (ChatGPT/Gemini)

```bash
# 1. 复制代理文件内容
cat .bmad/agents/pm.md

# 2. 粘贴到 ChatGPT
# 内容:
# <!-- Powered by BMAD™ Core -->
# # pm
# [完整的 pm.md 内容]
#
# @pm create prd for an email verification feature

# 3. ChatGPT 解读代理定义并执行
```

## 完整的使用流程示例

### 场景:创建一个用户认证功能

#### 步骤 1: 使用 PM 创建 PRD

**在 Cursor IDE 中**:

```text
@pm *create prd for user authentication system
```

**内部流程**:

```text
Cursor IDE
    ↓
查找: .bmad/agents/pm.md
    ↓
加载文件内容 (PM 代理定义)
    ↓
发送给 LLM (Claude/GPT 等)
    ↓
LLM 理解 PM 人格
    ↓
LLM 执行: ✅ 生成 PRD
    ↓
输出: docs/prd.md
```

**生成文件**:

```text
docs/
├── prd/
│   ├── epic-1-authentication.md
│   └── epic-2-user-management.md
```

#### 步骤 2: 使用 Architect 设计架构

**在 Cursor IDE 中**:

```text
@architect *create architecture based on docs/prd/
```

**内部流程**:

```text
Cursor IDE
    ↓
查找: .bmad/agents/architect.md
    ↓
加载架构师定义
    ↓
读取 PRD 文档
    ↓
发送给 LLM
    ↓
LLM 生成架构设计
    ↓
输出: docs/architecture.md
```

**生成文件**:

```text
docs/
└── architecture.md
```

#### 步骤 3: 使用 SM 创建详细 Story

**在 Cursor IDE 中**:

```text
@sm *create-next-story
```

**内部流程**:

```text
Cursor IDE
    ↓
查找: .bmad/agents/sm.md
    ↓
加载 SM 定义
    ↓
读取 PRD 和架构文档
    ↓
执行在 .bmad/tasks/create-next-story.md 中的任务
    ↓
输出: docs/stories/1.1-story.md
```

**生成文件**:

```text
docs/
└── stories/
    └── 1.1.user-registration.story.md
```

#### 步骤 4: 使用 Dev 实现 Story

**在 Cursor IDE 中**:

```text
@dev
[粘贴 docs/stories/1.1.user-registration.story.md 的完整内容]
```

**内部流程**:

```text
Cursor IDE
    ↓
查找: .bmad/agents/dev.md
    ↓
加载 Dev 定义
    ↓
阅读 Story 内容
    ↓
根据 Story 中的 Tasks 实现代码
    ↓
输出: 实现代码到 src/
```

**生成文件**:

```text
src/
├── models/
│   └── User.ts
├── routes/
│   └── auth.routes.ts
├── services/
│   └── auth.service.ts
└── tests/
    └── auth.test.ts
```

#### 步骤 5: 使用 QA 评审

**在 Cursor IDE 中**:

```text
@qa *review Story 1.1
```

**内部流程**:

```text
Cursor IDE
    ↓
查找: .bmad/agents/qa.md
    ↓
加载 QA 定义
    ↓
执行 .bmad/tasks/review-story.md 中的任务
    ↓
运行测试、检查代码质量
    ↓
输出: QA Results
```

**更新文件**:

```text
docs/stories/1.1.user-registration.story.md
# 添加了 QA Results 部分
```

## .bmad 目录的作用总结

### 核心理念

```text
.bmad 目录 = BMAD 在本地项目中的"配置包"

包含:
- 代理定义 (agents/*.md)
- 工作流配置 (workflows/*.yaml)
- 任务定义 (tasks/*.md)
- 模板 (templates/*.yaml)
- 检查清单 (checklists/*.md)
- 配置文件 (bmad-config.yaml)

作用:
- 让 Coding Agent (Cursor/Claude Code 等)
- 在本地项目中
- 使用这些 MD 文件
- 执行代理定义的任务
```

### 不包含什么

❌ **不包含运行时代码**
- `.bmad/` 只有配置文件
- 没有可执行的 JavaScript
- 没有 npm 命令

✅ **运行时代码在哪里?**
- BMAD 的工具在用户全局安装的目录
- 或者在 `npx` 临时缓存中
- `.bmad/` 只是配置和定义

## 关键理解

### 1. BMAD = 配置包 + 运行时工具

```text
┌─────────────────────────────────────────┐
│      BMAD npm 包 (安装到用户机器)       │
├─────────────────────────────────────────┤
│  运行时工具 (tools/)                    │
│  - installer/ (安装程序)                │
│  - cli.js (CLI 工具)                    │
│  - 这些是可执行的 Node.js 代码          │
└─────────────────────────────────────────┘
           ↓ 安装
           ↓ npx bmad-method install
           ↓
┌─────────────────────────────────────────┐
│      用户项目中的 .bmad/ 目录           │
├─────────────────────────────────────────┤
│  配置和定义 (仅 Markdown/YAML)          │
│  - agents/*.md (代理定义)               │
│  - workflows/*.yaml (工作流配置)        │
│  - tasks/*.md (任务定义)                │
│  - templates/*.yaml (模板)              │
│  - checklists/*.md (检查清单)          │
│  - 这些不是代码,只是配置                │
└─────────────────────────────────────────┘
           ↓ 使用
           ↓ Coding Agent (Cursor/Claude Code)
           ↓
┌─────────────────────────────────────────┐
│      LLM 解读并执行代理逻辑             │
├─────────────────────────────────────────┤
│  - 读取 .bmad/agents/pm.md               │
│  - 理解 PM 的人格和能力                 │
│  - 执行任务 (创建 PRD)                  │
│  - 生成文档                             │
└─────────────────────────────────────────┘
```

### 2. .bmad 目录的本质

```text
.bmad/ 目录 = "代理定义的本地副本"

它包含:
1. 代理的"大脑" (agents/*.md)
2. 代理的"工具箱" (tasks/*.md, templates/*.yaml)
3. 代理的"质量标准" (checklists/*.md)
4. 代理的"工作流程" (workflows/*.yaml)

它是:
- 配置数据
- 不是代码
- 由 LLM 解读
- 在 Coding Agent 中使用
```

### 3. 完整的调用链

```text
用户 (在 Cursor 中)
    ↓
输入: @pm *create prd
    ↓
Cursor IDE
    ↓
查找: .bmad/agents/pm.md
    ↓
读取文件内容
    ↓
发送给后端 LLM 服务 (Claude API)
    ↓
LLM (Claude)
    ↓
解析 pm.md 内容
    ↓
采纳 PM 人格
    ↓
理解任务: "create prd"
    ↓
执行任务逻辑
    ↓
返回生成内容
    ↓
Cursor 显示结果
    ↓
保存到: docs/prd.md
```

## 总结

### 你的理解完全正确！

1. ✅ **BMAD 安装后在项目下创建 .bmad 子目录**
   - 这是自动完成的
   - 包含所有代理定义和配置

2. ✅ **使用时在 Coding Agent 中应用不同的 MD 文件**
   - `@pm` 使用 `.bmad/agents/pm.md`
   - `@architect` 使用 `.bmad/agents/architect.md`
   - `@dev` 使用 `.bmad/agents/dev.md`
   - 等等...

### 补充说明

| 方面 | 说明 |
| ------ | ------ |
| `.bmad/` 目录 | 只包含配置文件 (Markdown/YAML) |
| Coding Agent | 读取 `.bmad/` 中的文件 |
| LLM | 解读代理定义并执行任务 |
| 代理定义 | `.bmad/agents/*.md` 文件 |
| 实际工具 | 在 `npx` 缓存或全局安装中，不在 `.bmad/` 中 |

### 核心概念

```text
BMAD 提供两种东西:

1. 安装工具:
   - npx bmad-method install
   - 将代理定义复制到用户项目
   - 创建 .bmad/ 目录

2. 代理定义:
   - 存储在 .bmad/ 目录
   - 由 LLM 解读
   - 在 Coding Agent 中使用

你不需要（也不能）直接运行 .bmad/ 中的任何东西
你只需要在 Coding Agent 中使用 @agent 语法
```

---

**最终理解**: 
- BMAD 不是一个需要"运行"的程序
- 它是一个配置包，为你的项目添加 AI 代理的定义
- 你在 Coding Agent (Cursor/Claude Code 等) 中使用这些定义
- `.bmad/` 目录就是这些定义的本地副本