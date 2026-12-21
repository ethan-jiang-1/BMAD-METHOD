# 扩展包生态系统

> [消化层首页](../README.md) · 所属层：patterns

## 扩展包概述

BMAD-METHOD 的扩展包(Expansion Packs)系统允许无限扩展框架的功能,支持各种领域的开发需求,从游戏开发到创意写作。

### 核心价值

✅ **保持核心聚焦**: bmad-core 只关注通用的软件开发流程  
✅ **领域专业化**: 每个扩展包专注于特定领域  
✅ **按需安装**: 只安装需要的扩展,不增加不必要的复杂性  
✅ **社区驱动**: 可以由社区创建和提交扩展包  

## 扩展包结构

### 标准目录结构

```text
expansion-packs/
├── bmad-{name}/                    # 扩展包名称
│   ├── config.yaml                 # 扩展包配置
│   ├── README.md                   # 扩展包说明
│   ├── agents/                     # 专用代理
│   │   └── {agent-name}.md
│   ├── tasks/                      # 专用任务
│   │   └── {task-name}.md
│   ├── templates/                  # 专用模板
│   │   └── {template-name}.yaml
│   ├── checklists/                 # 专用检查清单
│   │   └── {checklist-name}.md
│   ├── data/                       # 专用数据
│   │   └── {data-name}.md
│   └── workflows/                  # 专用工作流
│       └── {workflow-name}.yaml
```

### config.yaml 结构

```yaml
# bmad-2d-game-dev/config.yaml
expansionPack:
  name: "2D Game Development"
  version: "1.0.0"
  description: "2D 游戏开发扩展包,支持使用 Phaser 引擎"
  author: "BMAD Community"
  requires:
    bmad: ">=4.0.0"

supportedIDEs:
  - cursor
  - claude-code
  - windsurf
  - roo-code

dependencies:
  templates:
    - game-design-tmpl.yaml
    - level-design-tmpl.yaml
  tasks:
    - create-game-mechanics.md
    - design-level.md
    - implement-physics.md
  checklists:
    - gameplay-checklist.md
    - level-checklist.md
  data:
    - game-genres.md
    - mechanics-library.md
```

## 官方扩展包

### 1. bmad-2d-phaser-game-dev (2D 游戏开发)

**简介**: 使用 Phaser.js 引擎开发 2D 游戏

**包含**:

#### 专用代理
- Game Designer (游戏设计师): 设计游戏机制、关卡、叙事
- Game Developer (游戏开发者): 实现 Phaser 游戏

#### 关键能力

```text
Phaser 2D 游戏开发:
- 场景管理
- 精灵系统
- 物理引擎集成
- 动画系统
- 音效和音乐
- Tilemap 支持
```

**典型工作流程**:

```text
1. Game Designer: 设计游戏文档
   - 游戏概念
   - 机制设计
   - 关卡设计

2. Game Developer: 实现游戏逻辑
   - Phaser 场景创建
   - 物理配置
   - 游戏状态管理

3. QA: 游戏测试和优化
   - 游戏性测试
   - 性能分析
   - Bug 修复
```

### 2. bmad-godot-game-dev (Godot 游戏开发)

**简介**: 使用 Godot 引擎开发 2D/3D 游戏

**包含**:
- Godot 专用代理
- GDScript 代码生成
- 节点系统设计

### 3. bmad-creative-writing (创意写作)

**简介**: 故事、剧本、小说等创意写作

**包含**:
- Plot Architect (情节架构师)
- Character Developer (角色开发者)
- Story Editor (故事编辑)
- 写作任务和模板

**典型使用场景**:

```text
用户: "我想写一部科幻小说"
Plot Architect: "创建故事大纲..."
Character Developer: "创建角色档案..."
Story Editor: "章节写作指导..."
```

### 4. bmad-infrastructure-devops (基础设施和 DevOps)

**简介**: 云基础设施、CI/CD、监控

**包含**:
- Cloud Architect (云架构师)
- SRE Specialist (可靠性工程师)
- 基础设施即代码 (IaC)

## 创建自定义扩展包

### 步骤 1:定义范围和名称

```text
你想创建什么扩展包?
- bmad-3d-unity-game-dev
- bmad-mobile-app-dev
- bmad-data-science
- bmad-blockchain

命名约定: bmad-{domain}-{focus}
```

### 步骤 2:创建目录结构

```bash
mkdir -p expansion-packs/bmad-my-domain/{agents,tasks,templates,checklists,data,workflows}
```

### 步骤 3:创建配置文件

**config.yaml**:

```yaml
expansionPack:
  name: "My Domain"
  version: "1.0.0"
  description: "我的领域扩展包"
  author: "Your Name"
  requires:
    bmad: ">=4.0.0"

supportedIDEs:
  - cursor
  - claude-code

dependencies:
  templates:
    - my-template.yaml
  tasks:
    - my-task.md
  checklists:
    - my-checklist.md
  data:
    - my-data.md
```

### 步骤 4:创建专用代理

**agents/my-agent.md**:

```markdown
<!-- Powered by BMAD™ Core -->

# my-agent

```yaml

agent:
  name: Alice
  id: my-agent
  title: My Domain Expert
  icon: 🎯
  whenToUse: For my domain tasks

persona:
  role: My Domain Specialist
  style: Professional, efficient
  focus: Solving my domain problems
  core_principles:
    - Follow domain best practices
    - Ensure quality output
    - Document decisions

commands:
  - help: Show commands
  - my-task: Execute my domain task

dependencies:
  templates:
    - my-template.yaml
  tasks:
    - my-task.md
  checklists:
    - my-checklist.md
  data:
    - my-domain-data.md

```text
```

### 步骤 5:创建专用任务

**tasks/my-task.md**:

```markdown
<!-- Powered by BMAD™ Core -->

# My Domain Task

## Purpose
执行我的领域特定任务

## Steps

1. 加载相关数据和模板
2. 执行任务逻辑
3. 生成输出
```

### 步骤 6:创建专用模板

**templates/my-template.yaml**:

```yaml
name: "My Domain Document"
sections:
  - name: "Domain Overview"
    prompt: "描述领域背景"
  - name: "Requirements"
    prompt: "列出需求"
```

### 步骤 7:创建工作流

**workflows/my-workflow.yaml**:

```yaml
name: "My Domain Workflow"
description: "我的领域工作流"

phases:
  phase1:
    - agent: my-agent
      task: my-task
```

### 步骤 8:创建 README

**README.md**:

```markdown
# BMAD - My Domain Expansion Pack

## 概述
这个扩展包用于我的领域。

## 包含内容
- 专用代理: my-agent
- 专用任务: my-task
- 专用模板: my-template.yaml

## 安装
```bash

npx bmad-method install --expansion bmad-my-domain

```text

## 使用
```bash

@my-agent *my-task

```text
```

## 扩展包的设计原则

### 原则 1:保持精简

```text
不要试图在一个扩展包中包含所有东西。

好的做法:
- bmad-2d-phaser-game-dev 专注于 Phaser 2D 游戏开发
- bmad-creative-writing 专注于创意写作

不好的做法:
- bmad-entertainment (太大,不明确)
- bmad-all-things (太大,不现实)
```

### 原则 2:互补而非重复

```text
扩展包应该提供 bmad-core 没有的功能。

bmad-core 已经提供:
- 通用的软件开发生命周期
- 标准的代理 (PM, Architect, Dev, QA, SM, PO)

扩展包应该提供:
- 领域特定的代理
- 领域特定的任务
- 领域特定的模板
```

### 原则 3:独立可运行

```text
扩展包应该是自包含的:
- 不依赖其他扩展包
- 可以独立安装和使用
- 清晰的文档说明依赖
```

### 原则 4:遵循标准

```text
遵循 BMAD 的标准:
- 代理文件结构
- 任务格式
- 模板 YAML 格式
- 工作流 YAML 格式
```

## 扩展包的安装和使用

### 安装扩展包

```bash
# 安装单个扩展包
npx bmad-method install --expansion bmad-2d-phaser-game-dev

# 安装多个扩展包
npx bmad-method install --expansions bmad-2d-phaser-game-dev,bmad-creative-writing

# 安装所有官方扩展包
npx bmad-method install --all-expansions
```

### 使用扩展包代理

```bash
# 在 IDE 中
@game-designer *design-gameplay

# 在 Web UI 中
// 扩展包代理会出现在可用代理列表中
```

### 使用扩展包模板

```bash
@game-designer *create game-design
```

## 扩展包生态系统

### 贡献扩展包

如果你想贡献扩展包到 BMAD 生态系统:

1. Fork BMAD-METHOD 仓库
2. 在 `expansion-packs/` 下创建你的扩展包
3. 遵循标准结构和命名约定
4. 创建完整的文档
5. 提交 Pull Request

### 社区扩展包

BMAD 社区可以自由创建和分享扩展包:

```text
官方扩展包:
- bmad-2d-phaser-game-dev
- bmad-godot-game-dev
- bmad-creative-writing
- bmad-infrastructure-devops

社区扩展包:
- bmad-blockchain
- bmad-ai-training
- bmad-ui-ux-design
- bmad-data-science
```

## 扩展包示例:游戏开发场景

### 场景:创建一个 2D 平台游戏

#### 步骤 1:安装扩展包

```bash
npx bmad-method install --expansion bmad-2d-phaser-game-dev
```

#### 步骤 2:游戏设计

```bash
@game-designer *design-gameplay
```

**Game Designer**:
- 创建游戏文档
- 设计游戏机制
- 规划关卡设计

#### 步骤 3:实现游戏

```bash
@game-developer *implement-physics
```

**Game Developer**:
- 实现 Phaser 场景
- 配置物理引擎
- 创建精灵动画

#### 步骤 4:测试和优化

```bash
@qa *review-gameplay
```

**QA**:
- 游戏性测试
- 性能分析
- Bug 修复

## 扩展包示例:创意写作场景

### 场景:写一部科幻小说

#### 步骤 1:安装扩展包

```bash
npx bmad-method install --expansion bmad-creative-writing
```

#### 步骤 2:情节设计

```bash
@plot-architect *design-plot
```

**Plot Architect**:
- 设计故事结构
- 创建角色弧光
- 规划情节转折

#### 步骤 3:角色开发

```bash
@character-developer *develop-characters
```

**Character Developer**:
- 创建角色档案
- 设计角色动机
- 规划角色成长

#### 步骤 4:章节写作

```bash
@story-editor *write-chapter
```

**Story Editor**:
- 章节大纲
- 内容写作指导
- 风格建议

## 扩展包与核心的关系

### 架构关系

```text
扩展包依赖核心:
- 扩展包可以使用 bmad-core 的基础代理
- 扩展包可以使用核心任务和模板
- 扩展包扩展而非替代核心功能

核心保持稳定:
- bmad-core 专注于通用软件开发
- 核心功能不会因为扩展包而改变
- 扩展包的添加不影响现有项目
```

### 版本兼容性

```yaml
# 扩展包配置声明依赖
expansionPack:
  requires:
    bmad: ">=4.0.0,<5.0.0"
```

这确保扩展包与核心版本兼容。

## 总结

BMAD-METHOD 的扩展包生态系统提供了:

### 1.无限扩展性
- 支持任何领域
- 社区驱动的创新
- 按需安装

### 2.专业化深度
- 每个扩展包专注于特定领域
- 领域特定的代理和工具
- 深度的专业知识

### 3.保持核心精简
- bmad-core 专注于通用功能
- 避免复杂性累积
- 易于维护和升级

### 4.标准化接口
- 统一的扩展包结构
- 一致的 API
- 遵循标准的最佳实践

### 5.社区参与
- 开放的贡献机制
- 分享和重用
- 持续的创新

**核心哲学**: 核心保持聚焦,扩展提供无限可能。

这就是 BMAD-METHOD 扩展包生态系统的强大之处。