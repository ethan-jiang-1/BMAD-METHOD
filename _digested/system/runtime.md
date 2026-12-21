# 运行时架构解析

> [消化层首页](../README.md) · 所属层：system

## 概述

BMAD 不是一个纯粹的"代理定义框架",而是一个**完整的 npm 包**,包含:
1. **代理定义和工作流配置** (Markdown/YAML)
2. **命令行工具** (Node.js 代码)
3. **构建和安装系统** (实际的运行时程序)

## 架构层次

```text
┌─────────────────────────────────────────────────────────┐
│                    BMAD npm 包 (v4.44.0)                 │
├─────────────────────────────────────────────────────────┤
│  第一层: 代理定义 (Markdown)                              │
│  - bmad-core/agents/*.md                                  │
│  - bmad-core/workflows/*.yaml                            │
│  - bmad-core/tasks/*.md                                  │
│  - bmad-core/templates/*.yaml                            │
├─────────────────────────────────────────────────────────┤
│  第二层: 运行时工具 (Node.js)                           │
│  - tools/cli.js (主 CLI)                                 │
│  - tools/bmad-npx-wrapper.js (npx 入口)                  │
│  - tools/flattener/main.js (文件扁平化)                  │
│  - tools/installer/ (安装系统)                           │
│  - tools/builders/ (构建器)                              │
├─────────────────────────────────────────────────────────┤
│  第三层: 用户项目                                          │
│  - 已安装的代理文件                                       │
│  - 用户自己的代码                                         │
│  - npm scripts (测试、lint 等)                           │
└─────────────────────────────────────────────────────────┘
```

## 核心组件详解

### 1. package.json 配置

```json
{
  "name": "bmad-method",
  "version": "4.44.0",
  "description": "Breakthrough Method of Agile AI-driven Development",
  "main": "tools/cli.js",
  "bin": {
    "bmad": "tools/bmad-npx-wrapper.js",
    "bmad-method": "tools/bmad-npx-wrapper.js"
  }
}
```

**关键点**:
- `main`: 主入口文件
- `bin`: 命令行工具,可以通过 `npx bmad` 或 `npx bmad-method` 使用
- 这表明 BMAD 是一个**可执行的 npm 包**

### 2. 主要 Scripts 命令

#### 构建命令

```bash
# 构建所有内容(代理、团队)
npm run build

# 只构建代理
npm run build:agents

# 只构建团队
npm run build:teams
```

**这些命令的实际作用**:
- 读取 `bmad-core/` 目录下的配置
- 处理代理文件、工作流文件
- 生成可用的代理定义
- 验证配置的正确性

#### 验证命令

```bash
# 验证配置
npm run validate
```

**实际作用**:
- 检查代理定义格式
- 验证工作流配置
- 检查模板和任务
- 确保配置完整性

#### 扁平化命令

```bash
# 扁平化文件
npm run flatten
```

**实际作用**:
- 将分散的文件整合成单个文件
- 优化上下文窗口使用
- 为 LLM 创建优化过的文件

#### 安装命令

```bash
# 安装 BMAD 到用户项目
npx bmad-method install
# 或
npm run install:bmad
```

**实际作用**:
- 安装 BMAD 到用户机器
- 配置用户的 IDE 环境
- 复制代理文件到用户项目
- 设置必要的配置

### 3. Tools 目录结构

```text
tools/
├── cli.js                      # 主 CLI 程序
├── bmad-npx-wrapper.js         # npx 入口包装器
├── bump-all-versions.js         # 版本管理工具
├── bump-expansion-version.js    # 扩展包版本管理
├── version-bump.js             # 版本升级工具
├── yaml-format.js              # YAML 格式化工具
├── setup-hooks.sh              # Git hooks 设置脚本
├── preview-release-notes.js    # 发布说明预览
├── implement-fork-friendly-ci.sh # CI 脚本
│
├── builders/                   # 构建器
│   └── web-builder.js
│
├── flattener/                  # 文件扁平化工具
│   ├── main.js                 # 主程序
│   ├── aggregate.js            # 聚合功能
│   ├── files.js                # 文件处理
│   └── ...
│
├── installer/                  # 安装系统
│   ├── bin/bmad.js             # 安装主程序
│   ├── config/                 # 配置文件
│   ├── lib/                    # 安装库
│   └── package.json            # 安装包配置
│
├── lib/                        # 共享库
│   ├── dependency-resolver.js  # 依赖解析
│   └── yaml-utils.js           # YAML 工具
│
├── shared/                     # 共享工具
│   └── bannerArt.js
│
└── upgraders/                  # 版本升级工具
    └── v3-to-v4-upgrader.js
```

### 4. 核心工具详解

#### tools/cli.js - 主 CLI 程序

这是 BMAD 的核心命令行工具,提供以下功能:

```bash
# 列出所有可用的代理
npx bmad list:agents

# 构建项目
npx bmad build

# 验证配置
npx bmad validate
```

**实际功能**:

```javascript
// 伪代码示例
async function listAgents() {
  // 读取 bmad-core/agents/
  const agents = await loadAgents('bmad-core/agents');
  // 显示代理列表
  console.log('Available Agents:', agents);
}

async function build() {
  // 构建代理文件
  await buildAgents();
  // 构建团队配置
  await buildTeams();
  // 验证配置
  await validate();
}
```

#### tools/flattener/main.js - 文件扁平化工具

这是一个重要的工具,用于优化 LLM 的上下文使用:

**功能**:
1. **聚合文件**: 将多个小文件合并成一个
2. **减少 token 使用**: 压缩文件内容
3. **创建上下文优化版本**: 为 LLM 生成优化过的文件

**示例**:

```javascript
// 原始:
bmad-core/agents/pm.md (2KB)
bmad-core/agents/architect.md (2KB)
bmad-core/agents/dev.md (2KB)

// 扁平化后:
agents-compressed.md (4KB,更精简)
```

**为什么重要**:
- LLM 的上下文窗口有限
- 分散的文件增加 token 消耗
- 扁平化后提高效率

#### tools/installer/ - 安装系统

这是用户安装 BMAD 的实际程序:

```bash
npx bmad-method install
```

**安装过程**:

```javascript
// 伪代码
async function install() {
  1. 检查用户环境
  2. 询问安装选项
     - 安装哪些扩展包?
     - 目标目录?
     - 配置选项?
  3. 复制文件到用户项目
  4. 配置 IDE 集成
  5. 设置 Git hooks (可选)
  6. 生成配置文件
  7. 完成
}
```

**生成的文件**:

```text
用户项目/
└── .bmad/
    ├── agents/           # 复制的代理文件
    ├── workflows/        # 工作流文件
    ├── bmad-config.yaml  # 配置文件
    └── ...
```

#### tools/bump-*.js - 版本管理工具

这些工具管理 BMAD 和扩展包的版本:

```bash
# 升级所有版本
npm run version:all:major

# 升级扩展包版本
npm run version:expansion:patch

# 同步版本
npm run version:major
```

**实际功能**:

```javascript
// 读取 package.json
// 更新版本号
// 更新依赖
// 同步所有扩展包版本
// 生成 CHANGELOG
```

## 完整的使用流程

### 场景 1: 用户首次安装 BMAD

```bash
# 步骤 1: 安装 BMAD
npx bmad-method install

# Installer 运行:
1. [ ] 检查 Node 版本 (>= 20.10.0)
2. [ ] 选择安装的扩展包
3. [ ] 选择目标目录
4. [ ] 复制文件到 .bmad/
5. [ ] 配置 IDE (Cursor/Claude Code/Windsurf)
6. [ ] 创建 bmad-config.yaml
7. [ ] 设置 Git hooks (可选)
8. ✅ 安装完成

# 步骤 2: 用户开始使用
cd 用户项目
# 在 IDE 中使用 @agent 调用代理
```

### 场景 2: OSS 框架维护者维护 BMAD

```bash
# 步骤 1: 开发新功能
# 修改 bmad-core/agents/*.md
# 修改 tools/cli.js

# 步骤 2: 验证配置
npm run validate

# 步骤 3: 构建项目
npm run build

# 步骤 4: 格式化代码
npm run format

# 步骤 5: 运行测试
npm test

# 步骤 6: 发布新版本
npm run version:patch
npm publish
```

### 场景 3: 用户使用 BMAD 开发项目

```bash
# 步骤 1: 规划 (使用 PM)
# 在 IDE 中:
@pm *create prd
# PM 代理从 .bmad/agents/pm.md 加载定义
# PM 生成 PRD

# 步骤 2: 创建 Story (使用 SM)
@sm *create-next-story
# SM 代理从 .bmad/agents/sm.md 加载定义
# SM 生成 Story

# 步骤 3: 实现 (使用 Dev)
@dev [粘贴 Story 内容]
# Dev 代理从 .bmad/agents/dev.md 加载定义
# Dev 实现代码

# 步骤 4: 测试 (使用用户自己的工具)
npm test  # 这是用户项目的工具,不是 BMAD 的工具
npm run lint
```

## 关键区分

### BMAD 的工具 vs 用户项目的工具

```text
BMAD 的 npm 包提供的工具:
✅ npm run build          # BMAD 构建命令
✅ npm run validate       # BMAD 验证命令
✅ npm run flatten        # BMAD 扁平化命令
✅ npx bmad list:agents   # BMAD CLI 命令
✅ npx bmad-method install # BMAD 安装命令

用户项目的工具 (由用户自己定义):
❌ npm test              # 用户的测试命令
❌ npm run lint          # 用户的 lint 命令
❌ npm run build         # 用户的构建命令
```

**重要理解**:
- `npm test` 等命令是**用户项目中定义的**,不是 BMAD 提供的
- BMAD 只告诉 Dev 代理"应该运行 `npm test`"
- `npm test` 的实际定义在用户项目的 `package.json` 中

### 示例:用户项目的 package.json

```json
{
  "name": "my-app",
  "scripts": {
    "test": "jest",
    "lint": "eslint src/",
    "build": "tsc"
  }
}
```

当 Dev 代理说"运行 `npm test`"时:
1. Dev 不实际执行这个命令
2. Dev 只是建议用户运行
3. 用户在自己的终端运行 `npm test`
4. 用户报告结果给 Dev

## BMAD 是否依赖 LLM?

这是一个关键问题,需要分层回答:

### 第一层:代理定义 (Markdown) - 需要 LLM

```markdown
<!-- bmad-core/agents/dev.md -->
# dev

You are a software developer...
```

- 这些文件由 LLM 解读
- LLM 理解代理的人格和能力
- LLM 按照代理定义行动

### 第二层:运行时工具 (Node.js) - 不依赖 LLM

```javascript
// tools/cli.js
const { program } = require('commander');

program
  .command('list:agents')
  .action(() => {
    const agents = fs.readdirSync('bmad-core/agents');
    console.log(agents);
  });
```

- 这些是纯 Node.js 代码
- 不需要 LLM
- 在命令行直接执行

### 第三层:集成 (LLM + Node.js) - 混合

**场景 A: 用户安装 BMAD**

```text
用户 → 运行 `npx bmad-method install`
       ↓
Node.js (tools/installer/bmad.js) 执行
       ↓
复制文件、配置环境
```

**不需要 LLM**

**场景 B: 用户使用 PM 代理**

```text
用户 → 在 IDE 中输入 @pm *create prd
       ↓
IDE (LLM) → 加载 bmad-core/agents/pm.md
       ↓
LLM 解读代理定义
       ↓
LLM 执行代理逻辑,生成 PRD
```

**需要 LLM**

## 总结

### BMAD 的本质

BMAD 是一个**混合系统**:

1. **配置层** (Markdown/YAML)
   - 代理定义
   - 工作流配置
   - 模板和任务
   - **需要 LLM 解读和执行**

2. **工具层** (Node.js)
   - CLI 工具
   - 安装程序
   - 构建系统
   - 版本管理
   - **不依赖 LLM,独立运行**

3. **集成层** (IDE + LLM)
   - Cursor/Claude Code/Windsurf
   - ChatGPT/Gemini Web UI
   - **LLM 作为运行时,执行代理逻辑**

### npm 命令的来源

```bash
BMAD 包的命令:
- npm run build
- npm run validate
- npm run flatten
- npx bmad list:agents

用户项目的命令:
- npm test
- npm run lint
- npm run build (可能同上)
```

**关键**: 文档中提到的 `npm test` 等命令是用户项目的工具,BMAD 只是建议使用它们。

### 是否独立运行?

**部分独立,部分依赖 LLM**:

✅ **独立运行的部分**:
- `npm run build`
- `npm run validate`
- `npm run flatten`
- `npx bmad-method install`

❌ **需要 LLM 的部分**:
- 使用代理 (@pm, @dev, @qa)
- 执行代理定义的任务
- 生成 PRD、架构、代码等

### 架构图

```text
┌─────────────────────────────────────────────────────────────┐
│                    BMAD npm 包                               │
├─────────────────────────────────────────────────────────────┤
│  Node.js 工具 (独立运行)                                    │
│  - tools/cli.js (CLI 命令)                                   │
│  - tools/installer/ (安装程序)                               │
│  - tools/flattener/ (扁平化工具)                             │
├─────────────────────────────────────────────────────────────┤
│  代理定义 (需要 LLM 解读)                                    │
│  - agents/*.md (代理人格和能力)                               │
│  - workflows/*.yaml (工作流配置)                             │
│  - tasks/*.md (任务定义)                                     │
└─────────────────────────────────────────────────────────────┘
                                │
                                ├─ 直接运行 (Node.js)
                                │
                                │
                          用户运行
                          npx bmad build
                          npx bmad validate
                                │
                                ├─ LLM 解读
                                │
                                ↓
                          IDE + LLM
                          @pm, @dev, @qa
                          执行代理逻辑
```

**核心理解**: BMAD 是一个 npm 包,提供了**工具**和**代理定义**。工具可以独立运行,代理定义需要 LLM 解读和执行。