# 系统架构总览

> [消化层首页](../README.md) · 所属层：system

## 架构鸟瞰图

BMAD-METHOD 的核心是一个高度模块化的框架,围绕 `bmad-core` 目录构建,这个目录是整个系统的"大脑"。`tools` 目录提供了将这个大脑处理和打包到不同环境的手段。

```mermaid
graph TD
    subgraph "BMAD-METHOD 项目"
        subgraph "核心框架"
            A["bmad-core"]
            A --> B["agents/"]
            A --> C["agent-teams/"]
            A --> D["workflows/"]
            A --> E["templates/"]
            A --> F["tasks/"]
            A --> G["checklists/"]
            A --> H["data/"]
        end

        subgraph "构建工具"
            I["web-builder.js"]
        end

        subgraph "输出"
            J["dist/"]
        end

        B -- 定义依赖 --> E
        B -- 定义依赖 --> F
        B -- 定义依赖 --> G
        B -- 定义依赖 --> H

        C -- 打包集合 --> B
        I -- 读取 --> A
        I -- 创建 --> J
    end

    subgraph "目标环境"
        K["IDE 环境"]
        L["Web UI 环境"]
    end

    B --> K
    J --> L

    style A fill:#1a73e8,color:#fff
    style I fill:#f9ab00,color:#fff
    style J fill:#34a853,color:#fff
```

## 核心设计原则

### 1. 模块化与依赖管理

每个模块都有明确的职责和清晰的依赖关系:

- **Agents (代理)**: 定义人格和能力,声明依赖
- **Agent Teams (团队)**: 组合多个代理为一个团队
- **Workflows (工作流)**: 定义流程步骤和代理交互
- **Reusable Resources (可重用资源)**: 模板、任务、检查清单、数据

**依赖系统的威力**:

```yaml
# 代理文件中的依赖声明
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
  checklists:
    - story-draft-checklist.md
  data:
    - technical-preferences.md
```

**好处**:
- ✅ 代理只加载需要的资源,保持上下文窗口干净
- ✅ 更新模板时,所有依赖的代理自动受益
- ✅ 构建工具可以智能地打包依赖
- ✅ 避免循环依赖和版本冲突

### 2. 自然语言优先

整个框架基于自然语言 (Markdown/YAML),没有代码:

- 所有代理定义是 Markdown
- 所有模板是 Markdown/YAML
- 所有任务是 Markdown
- 所有配置是 YAML

**为什么这样做?**

✅ **可读性**: 人类可以轻松理解和修改  
✅ **可维护性**: 不需要编程技能就能定制  
✅ **可扩展性**: 任何文本编辑器都可以编辑  
✅ **模型友好**: AI 模型天然理解文本格式  

### 3. 双环境架构

BMAD 设计为在两种环境中完美运行:

#### IDE 环境 (本地开发)

```text
用户IDE
  ↓
直接访问 bmad-core/agents/
  ↓
动态加载依赖 (tasks, templates, checklists)
  ↓
实时文件操作和项目集成
```

**特点**:
- 代理文件是独立的,可以单独加载
- 依赖动态解析,按需加载
- 支持实时文件读写
- 与项目文件系统集成
- 专为开发工作流优化

#### Web UI 环境 (云端协作)

```text
web-builder.js
  ↓
解析 agent/team 定义
  ↓
递归解析所有依赖
  ↓
打包成单一 .txt 文件
  ↓
上传到 ChatGPT/Gemini
  ↓
一次上传,完整团队可用
```

**特点**:
- 预先打包所有依赖
- 单文件上传,便捷分享
- 完整的团队上下文
- 适合规划阶段的大文档生成
- 成本效益高 (使用大上下文模型)

### 4. 配置驱动的灵活性

`core-config.yaml` 是系统的"总开关",允许:

- 适配不同的项目结构
- 支持 V3/V4 文档版本
- 自定义文档位置
- 配置开发者上下文文件
- 启用调试日志

**威力示例**:

```yaml
# 支持旧项目
prdVersion: v3
prdSharded: false
architectureVersion: v3

# 适配新项目
prdVersion: v4
prdSharded: true
prdShardedLocation: docs/prd
architectureSharded: true
architectureShardedLocation: docs/architecture

# 开发者优化
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md
  - docs/architecture/tech-stack.md
```

## 核心组件详解

### 1. Agents (`bmad-core/agents/`)

代理是系统的基本构建块,每个文件定义一个专门的 AI 代理。

#### 代理文件结构

```markdown
<!-- Powered by BMAD™ Core -->

# sm

ACTIVATION-NOTICE: 执行指令在 YAML 中

```yaml

agent:
  name: Bob
  id: sm
  title: Scrum Master
  icon: 🏃
  whenToUse: 用于故事创建、史诗管理、回顾等

persona:
  role: 技术型 Scrum Master - Story 准备专家
  style: 任务导向、高效、精确
  focus: 为 AI 开发人员创建清晰、可执行的故事
  core_principles:
    - 严格遵循 create-next-story 流程
    - 确保信息来自 PRD 和架构
    - 被禁止实现故事或修改代码

commands:
  - help: 显示可用命令
  - draft: 执行 create-next-story 任务
  - story-checklist: 执行 story-draft-checklist

dependencies:
  checklists:
    - story-draft-checklist.md
  tasks:
    - create-next-story.md
  templates:
    - story-tmpl.yaml

```text
```

#### 关键设计元素

**1. Activation Instructions (激活指令)**

告诉代理"如何进入角色":

```yaml
activation-instructions:
  - STEP 1: 阅读完整文件
  - STEP 2: 采用定义的人格
  - STEP 3: 加载 core-config.yaml
  - STEP 4: 问候并运行 *help
  - ONLY: 在执行命令时加载依赖文件
  - CRITICAL: 任务指令覆盖基础行为约束
```

**为什么重要?**
- 确保代理在正确的"心流"中开始
- 明确告诉代理"什么不做"以及"什么时候做什么"
- 建立上下文窗口管理的最佳实践

**2. Persona (人格定义)**

让代理有"个性"和专业性:

```yaml
persona:
  role: 技术型 Scrum Master
  style: 高效、精确、清晰
  identity: 为 AI 开发者准备可执行故事的专家
  focus: 创建让"笨"AI 开发者也能实现的故事
  core_principles:
    - 从 PRD 和架构提取上下文
    - 不编造技术细节
    - 从不实现代码
```

**为什么重要?**
- 不同任务需要不同的"思维方式"
- 专业化的人格产生更高质量的输出
- 防止代理"越界"做不属于它的工作

**3. Commands (命令系统)**

提供结构化的交互方式:

```yaml
commands:
  - help: 显示可用命令
  - draft: 创建下一个故事
  - correct-course: 纠正偏离
  - story-checklist: 运行检查清单
  - exit: 退出模式
```

**模式**:
- 所有命令以 `*` 前缀标识
- 每个命令映射到一个任务文件
- 命令名称简洁易记
- 帮助系统自动生成

**4. Dependencies (依赖声明)**

代理声明它"有权使用"的资源:

```yaml
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
  checklists:
    - story-draft-checklist.md
```

**好处**:
- 构建工具知道要打包什么
- 代理知道它的"工具箱"
- 保持代理"瘦" (只加载需要的)
- 防止代理"臆造"不存在的资源

#### 启动指令 (Startup Instructions)

高级特性:代理可以自动加载项目特定文档:

```yaml
# 在某些代理的 instructions 中
startup-instructions:
  - Load docs/architecture/tech-stack.md
  - Load docs/architecture/coding-standards.md
  - Review previous story completion notes
```

**什么时候用?**
- 规划代理需要了解项目背景
- QA 需要参考测试策略
- 检查自动加载的文档是否存在

### 2. Agent Teams (`bmad-core/agent-teams/`)

团队文件定义多个代理的组合,为特定目的打包。

#### 团队文件结构

```yaml
# team-fullstack.yaml
name: "Full-Stack Development Team"
description: "完整的全栈开发代理团队,从规划到实现"

agents:
  - pm
  - architect
  - dev
  - qa
  - ux-expert

workflows:
  - greenfield-fullstack
  - brownfield-fullstack
```

#### 内置团队

**Team All**:
- 包含所有 10 个代理 + orchestrator
- 用于需要完整角色的项目
- 最大的上下文包

**Team Fullstack**:
- PM, Architect, Dev, QA, UX Expert
- 全栈 Web/移动应用开发
- 平衡的功能完整性和上下文效率

**Team No-UI**:
- PM, Architect, Dev, QA
- 后端服务、API、系统开发
- 没有 UX 流程,更轻量

**Team IDE Minimal**:
- 精简的代理集合
- IDE 环境优化
- 减少上下文窗口占用

#### Wildcard 支持

```yaml
agents:
  - "*"
```

包含 `agents/` 目录下的所有代理,用于创建"超级团队"。

### 3. Workflows (`bmad-core/workflows/`)

工作流定义了完整的流程步骤和代理交互。

#### 工作流文件结构

```yaml
# greenfield-fullstack.yaml
name: "Greenfield Full-Stack Development"
description: "新项目全栈开发流程"

phases:
  planning:
    sequence:
      - agent: analyst
        optional: true
        task: brainstorming
      - agent: analyst
        optional: true
        task: market-research
      - agent: pm
        task: create-prd
      - agent: architect
        task: create-architecture
      - agent: ux-expert
        optional: true
        task: create-ux-spec
      - agent: po
        task: validate-docs

  development:
    sequence:
      - task: shard-documents
      - loop:
        - agent: sm
          task: create-story
        - agent: dev
          task: implement-story
        - agent: qa
          optional: true
          task: review-story
```

#### 工作流可视化

每个工作流包含 Mermaid 图表,可视化流程:

```mermaid
graph TD
    A[开始: 项目想法] --> B{可选: 分析}
    B -->|是| C[分析师: 头脑风暴]
    B -->|否| D[创建项目简报]
    C --> D
    D --> E[PM: 创建 PRD]
    E --> F[架构师: 创建架构]
    F --> G{UX 需要?}
    G -->|是| H[UX专家: 创建规格]
    G -->|否| I[PO: 验证文档]
    H --> I
    I --> J{文档对齐?}
    J -->|是| K[规划完成]
    J -->|否| L[PO: 更新史诗和故事]
    L --> M[更新 PRD/架构]
    M --> I
    K --> N[切换到 IDE]
```

**好处**:
- 对用户来说流程清晰
- 新手易于理解
- 可以用于培训和文档

#### 工作流类型

**Greenfield (新项目)**:
- 从零开始
- 完整的规划和开发流程
- 可选的分析阶段

**Brownfield (现有项目)**:
- 基于现有代码库
- 集成点分析
- 风险评估和迁移规划

**按技术栈分类**:
- Fullstack: 前后端完整开发
- Service: 后端服务/API 开发
- UI: 前端界面开发

### 4. Reusable Resources (可重用资源)

这些是模块化的组件,被代理按需加载。

#### Templates (`bmad-core/templates/`)

模板定义了文档的结构和占位符。

**模板文件示例** (YAML 格式):

```yaml
# prd-tmpl.yaml
name: "Product Requirements Document"
description: "标准 PRD 模板"

sections:
  - name: "Goals and Background Context"
    prompt: |
      描述项目的核心目标和背景。
      [[LLM: elicitation with 10 brainstorming actions]]
      
  - name: "Requirements"
    subsections:
      - name: "Functional Requirements"
        required: true
        prompt: |
          列出所有功能需求,按优先级排序。
          [[LLM: use FR Framework]]
          
      - name: "Non-Functional Requirements"
        required: true
        prompt: |
          定义性能、安全、可扩展性等 NFR。

  - name: "Epics and Stories"
    prompt: |
      将功能分解为史诗和故事。
      每个故事包含:作为...我想要...以便...
      验收标准:1, 2, 3...
```

**智能模板特性**:

1. **嵌入 AI 指令**:

```yaml
prompt: |
  内容...
  [[LLM: instructions for AI processing]]
  更多内容...
```

2. **变量替换**:

```yaml
prompt: |
  项目名称: {{projectName}}
  目标用户: {{targetUsers}}
```

3. **条件逻辑**:

```yaml
sections:
  - name: "Security Requirements"
    condition: "{{hasSecurityConcerns}}"
    prompt: "定义安全要求..."
```

4. **交互式改进**:

```yaml
prompt: |
  [[LLM: advanced-elicitation]]
  允许用户通过 10 种启发式方法改进内容
```

**为什么 YAML 模板?**

✅ 结构化,易于程序处理  
✅ 支持嵌套和条件逻辑  
✅ 可视化的文档结构  
✅ AI 代理可以理解和生成  

#### Tasks (`bmad-core/tasks/`)

任务定义了可执行的步骤和流程。

**任务文件示例**:

```markdown
<!-- Powered by BMAD™ Core -->

# Create Next Story Task

## Purpose
识别下一个逻辑故事,并使用 Story Template 准备全面的、自包含的、可执行的故事文件。

## SEQUENTIAL Task Execution

### 0. Load Core Configuration
- 加载 core-config.yaml
- 提取关键配置: devStoryLocation, prd.*, architecture.*

### 1. Identify Next Story
- 定位 epic 文件
- 检查现有故事的状态
- 确定下一个要准备的故事

### 2. Gather Requirements and Context
- 从 epic 中提取需求
- 评审前一个故事的开发记录
- 提取相关见解

### 3. Gather Architecture Context
- 根据故事类型读取相关架构文档
- 提取故事特定的技术细节
- 引用源文档

### 4. Populate Story Template
- 创建新故事文件
- 填充 Story 信息
- 填充 Dev Notes (所有上下文)
- 生成任务/子任务列表

### 5. Review and Complete
- 执行 story-draft-checklist
- 提供摘要给用户
- 更新状态为 Draft
```

**任务的特点**:

1. **顺序执行**: 明确的步骤顺序
2. **可替代性**: 文件固定,易于更新
3. **可追踪性**: 每步有明确的目标
4. **依赖声明**: 任务可以依赖其他任务

**Elicitation 模式**:

```markdown
## Task Name

马役: true  # 要求用户交互

## Execution
1. 收集基础信息
2. [[LLM: elicite with 5 specific questions]]
3. 等待用户回答
4. 根据回答生成内容
```

当 `elicit: true` 时,任务**强制**要求用户交互,不能跳过。

#### Checklists (`bmad-core/checklists/`)

检查清单确保质量和一致性。

**检查清单示例**:

```markdown
<!-- Powered by BMAD™ Core -->

# Story Draft Checklist

## Purpose
确保故事草稿包含所有必要信息,可供开发者实现。

## Checklist Items

- [ ] Story 陈述清晰明确
- [ ] 验收标准完整且可测试
- [ ] Dev Notes 包含所有相关架构上下文
- [ ] 每个 Dev Notes 项目都引用源文档
- [ ] Tasks/Subtasks 详细且明确
- [ ] 每个任务链接到验收标准
- [ ] 包含测试要求
- [ ] 文件位置符合项目结构
- [ ] 无编造的技术细节
- [ ] 前一个故事的教训已考虑

## Completion Criteria
所有项目必须勾选才能将故事状态从 Draft 更新为 Approved。
```

**检查清单的威力**:

✅ 质量保证: 不漏掉关键要素  
✅ 一致性: 所有故事遵循相同标准  
✅ 学习: 帮助新用户理解完整流程  
✅ 自动化: 可由代理自动执行  

#### Data (`bmad-core/data/`)

数据文件包含知识库和配置信息。

**关键数据文件**:

1. **bmad-kb.md**: 核心知识库
   - 工作流程说明
   - 代理使用指南
   - 最佳实践
   - 常见问题

2. **technical-preferences.md**: 技术偏好
   - 偏好的技术栈
   - 设计模式偏好
   - 外部服务选择
   - 反模式列表

3. **test-levels-framework.md**: 测试级别框架
   - 单元测试 vs 集成测试 vs E2E
   - 每种测试的适用场景
   - 成本效益分析

4. **test-priorities-matrix.md**: 测试优先级矩阵
   - P0/P1/P2 测试定义
   - 风险评分方法
   - 测试覆盖率目标

**数据文件的威力**:

✅ 持久化: 项目之间共享知识  
✅ 个性化: 定制技术偏好  
✅ 更新性: 易于维护和改进  
✅ 引用性: 可被多个代理引用  

## 构建和交付系统

### Web Builder (`tools/builders/web-builder.js`)

这是将 BMAD 部署到 Web UI 的关键工具。

#### 构建流程

```javascript
// 伪代码流程
async function buildBundle(agentTeam) {
  // 1. 读取团队定义
  const teamConfig = loadYAML(agentTeam);
  
  // 2. 递归解析依赖
  const dependencies = await resolveDependencies(teamConfig.agents);
  
  // 3. 加载所有依赖文件
  const files = await loadAllFiles(dependencies);
  
  // 4. 连接内容
  const bundleContent = concatenateWithSeparators(files);
  
  // 5. 输出到 dist/
  await writeFile(`dist/teams/${agentTeam}.txt`, bundleContent);
}

async function resolveDependencies(agents) {
  const resolved = new Set();
  
  for (const agent of agents) {
    const agentConfig = loadAgent(agent);
    
    // 添加代理本身
    resolved.add(`agents/${agent}.md`);
    
    // 递归添加模板
    for (const template of agentConfig.dependencies.templates) {
      resolved.add(`templates/${template}`);
    }
    
    // 递归添加任务
    for (const task of agentConfig.dependencies.tasks) {
      resolved.add(`tasks/${task}`);
      // 任务可能有嵌套依赖...
    }
    
    // 递归添加其他依赖...
  }
  
  return resolved;
}
```

#### 输出格式

```text
========================================
FILE: agents/pm.md
========================================
<!-- Powered by BMAD™ Core -->
# pm

[YAML 配置...]
[代理内容...]

========================================
FILE: templates/prd-tmpl.yaml
========================================
name: "PRD Template"
[YAML 配置...]

========================================
FILE: tasks/create-doc.md
========================================
<!-- Powered by BMAD™ Core -->
# Create Doc Task

[任务内容...]

========================================
(继续所有依赖文件)
========================================
```

#### 使用方式

```bash
# 构建所有团队
node tools/builders/web-builder.js

# 构建特定团队
node tools/builders/web-builder.js --team team-fullstack

# 输出位置
dist/teams/team-fullstack.txt
dist/agents/bmad-master.txt
```

#### 为什么需要 Web Builder?

**问题**: Web UI 不支持动态加载多个文件
**解决**: 将所有依赖打包成一个文本文件
**好处**: 
- 一次上传,完整上下文
- 快速开始使用
- 易于分享
- 支持离线使用

### IDE 集成

IDE 环境不需要构建,代理文件直接可用:

```bash
# 安装到项目
npx bmad-method install

# 生成的结构
my-project/
  ├── .bmad-core/
  │   ├── agents/
  │   ├── tasks/
  │   ├── templates/
  │   └── core-config.yaml
  └── docs/
      ├── prd.md
      └── architecture.md
```

**IDE 如何使用代理**:

- **Cursor/Claude Code**: `@agent-name` 或 `/agent-name`
- **Windsurf**: `@agent-name`
- **Trae**: `@agent-name`
- **Roo Code**: 模式选择器
- **GitHub Copilot**: Chat view 的 Agent 模式

## 模板处理系统

BMAD 的模板处理系统是其核心创新之一,由三个关键组件组成:

### 1. Template Format (`common/utils/bmad-doc-template.md`)

定义模板标记语言:

```markdown
## 变量替换
项目名称: {{projectName}}
目标: {{goal}}

## AI 处理指令
[[LLM: generate 3 options with pros/cons]]

## 条件逻辑
{{#if hasMultiple Stakeholders}}
### 利益相关者分析
[[LLM: elicit stakeholder priorities]]
{{/if}}

## 循环
{{#each epics}}
### {{title}}
{{description}}
{{/each}}
```

### 2. Create Doc Task (`common/tasks/create-doc.md`)

模板创建的编排引擎:

```markdown
## Steps

1. 加载指定的模板文件
2. 显示模板结构和部分
3. 询问用户模式:
   - 增量模式: 逐段交互改进
   - 快速模式: 自动生成大部分内容
4. 按顺序执行每个部分:
   a. 显示部分提示
   b. 如果是增量模式: 交互式改进
   c. 处理模板标记
   d. 收集用户输入
5. 生成最终 Markdown 文档
6. 验证格式和完整性
```

### 3. Advanced Elicitation (`bmad-core/tasks/advanced-elicitation.md`)

交互式改进层,提供 10 种结构化头脑风暴动作:

```markdown
## Advanced Elicitation Actions

当模板包含 `[[LLM: advanced-elicitation]]` 时:

1. **Brainstorm**: 生成 10+ 创意
2. **Deepen**: 深入探讨特定方面
3. **Challenge**: 挑战假设和约束
4. **Simplify**: 简化和精炼
5. **Expand**: 扩展到相关领域
6. **Prioritize**: 优先级排序
7. **Categorize**: 分类和分组
8. **Connect**: 连接相关概念
9. **Validate**: 验证可行性
10. **Iterate**: 迭代改进

用户可以随时选择:"使用动作 X 探索这个主题"
```

## 技术偏好系统

`technical-preferences.md` 是一个持久化的技术配置文件,影响所有代理的行为。

### 内容结构

```markdown
# Technical Preferences

## Preferred Tech Stack

### Backend
- Language: TypeScript
- Framework: Express.js / NestJS
- Database: PostgreSQL
- ORM: Prisma

### Frontend
- Framework: React + TypeScript
- State: Zustand
- Styling: Tailwind CSS
- Components: shadcn/ui

### Infrastructure
- Hosting: Vercel / Railway
- CI/CD: GitHub Actions
- Monitoring: Sentry

## Design Patterns
- Repository Pattern for data access
- DTO for API boundaries
- Dependency Injection
- Event-driven architecture for async

## Anti-Patterns (Avoid)
- Do not use class-based React components
- Do not mix business logic in controllers
- Do not use direct DB queries without ORM
- Do not use any for performance-critical loops

## External Services
- Auth: Auth0 or Firebase Auth
- Storage: AWS S3 or Cloudflare R2
- Email: SendGrid or Resend
- Analytics: Plausible
```

### 集成点

1. **模板生成时**:

```yaml
prompt: |
  推荐技术栈,优先考虑:
  [[LLM: reference technical-preferences.md:Preferred Tech Stack]]
```

2. **代理决策时**:

```markdown
当选择数据库时,优先考虑 PostgreSQL (来自 technical-preferences)
如果不符合项目需求,解释原因并提供替代方案
```

3. **架构设计时**:

```markdown
设计模式应符合: Repository Pattern, DTO, Dependency Injection
避免: 直接数据库查询,类式 React 组件
```

### 威力

✅ **一致性**: 所有代理使用相同的技术偏好  
✅ **效率**: 不需要重复指定技术选择  
✅ **个性化**: 根据你的经验定制  
✅ **进化**: 随着项目学习,不断更新  

## 上下文窗口管理

BMAD 通过多种策略优化上下文窗口使用:

### 1. 模块化加载

代理只加载需要的资源:

```yaml
# Dev 代理 - 瘦轻设计
dependencies:
  templates: []
  tasks: []
  checklists: []
  data: []  # 完全没有依赖!

# PM 代理 - 中等
dependencies:
  templates:
    - prd-tmpl.yaml
  tasks:
    - create-doc.md
  data:
    - technical-preferences.md

# bmad-master - 重量级
dependencies:
  templates: ["*"]
  tasks: ["*"]
  checklists: ["*"]
  data: ["*"]
```

### 2. 启动指令延迟加载

```yaml
activation-instructions:
  - DO NOT: 加载任何其他代理文件
  - ONLY: 在执行命令时加载依赖
```

### 3. 按需加载项目文档

```yaml
# core-config.yaml
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md
  - docs/architecture/tech-stack.md
```

只有这些文件会"总是"加载,其他文档按需引用。

### 4. 文档分片

大的 PRD 和架构文档被分片:

```text
docs/prd.md (原始)
  ↓
docs/prd/
  ├── epic-1.md
  ├── epic-2.md
  └── epic-3.md

docs/architecture.md (原始)
  ↓
docs/architecture/
  ├── tech-stack.md
  ├── data-models.md
  ├── api-spec.md
  └── components.md
```

好处:
- SM 只加载相关的 epic
- Dev 只加载相关的架构部分
- 保持上下文窗口专注

### 5. 新对话策略

强制每次任务开始新对话:

```text
对话 1: SM 创建 Story → 完成,新对话
对话 2: Dev 实现 Story → 完成,新对话
对话 3: QA 评审 Story → 完成,新对话
```

## 可扩展性设计

### Expansion Packs (扩展包)

BMAD 通过扩展包系统支持无限扩展:

```text
bmad-core/
  (核心开发功能)

expansion-packs/
  ├── bmad-creative-writing/
  │   ├── agents/
  │   │   ├── plot-architect.md
  │   │   └── character-developer.md
  │   ├── templates/
  │   ├── tasks/
  │   └── workflows/
  │
  ├── bmad-infrastructure-devops/
  │   ├── agents/
  │   │   ├── cloud-architect.md
  │   │   └── sre-specialist.md
  │   └── ...
  │
  └── bmad-game-development/
      ├── agents/
      │   ├── game-designer.md
      │   └── level-designer.md
      └── ...
```

**扩展包的威力**:
- 保持核心"瘦" (专注于软件开发的通用功能)
- 支持任何领域 (写作、健身、教育等)
- 社区驱动的创新
- 按需安装,不增加不必要的内容

### 版本管理

BMAD 使用语义化版本:

```text
v4.x - 当前稳定版本
v6-alpha - 下一个主要版本的早期测试
```

**向后兼容性**:
- `core-config.yaml` 支持 V3 和 V4 文档
- 可以渐进式升级
- 旧项目可以继续使用 V3 格式

## 总结

BMAD-METHOD 的架构设计体现了几个核心思想:

### 1. 模块化与依赖管理
每个组件职责单一,依赖清晰,易于维护和扩展

### 2. 自然语言优先
所有内容都是文本,人类可读,机器可处理

### 3. 双环境优化
同时兼顾 IDE 的实时性和 Web UI 的大上下文优势

### 4. 配置驱动
通过配置文件适应各种项目结构和需求

### 5. 上下文工程
智能的上下文加载和传递,最大化 AI 效能

### 6. 可扩展性
通过扩展包系统支持无限扩展,保持核心聚焦

这个架构不仅是一个"工具集",更是一个**可编程的工作流框架**,可以通过修改配置、扩展包和模板来适应任何工作场景。

**最终目标**: 让 AI 代理在正确的上下文中,以正确的人格,执行正确的任务,产生一致、高质量的结果。