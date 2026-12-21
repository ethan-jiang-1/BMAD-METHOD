# 代理系统设计

> [消化层首页](../README.md) · 所属层：system

## 代理系统概述

BMAD-METHOD 的代理系统是其核心创新,通过专业化的 AI 代理团队模拟真实的 Agile 开发团队。每个代理都有明确的人格、职责和能力边界。

### 核心设计哲学

✅ **专业化**: 每个代理精通一个领域  
✅ **人格化**: 每个代理有独特的"个性"和思维模式  
✅ **边界明确**: 代理人知道什么做,什么不做  
✅ **可组合**: 代理可以组合成团队协作  
✅ **可扩展**: 可以轻松添加新代理或扩展包  

## 代理的解剖结构

### 完整的代理文件结构

```markdown
<!-- Powered by BMAD™ Core -->

# sm

ACTIVATION-NOTICE: This file contains your full agent operating guidelines.

## COMPLETE AGENT DEFINITION FOLLOWS - NO EXTERNAL FILES NEEDED

```yaml

IDE-FILE-RESOLUTION:
  - FOR LATER USE ONLY - NOT FOR ACTIVATION
  - Dependencies map to {root}/{type}/{name}
  - Example: create-doc.md → {root}/tasks/create-doc.md

activation-instructions:
  - STEP 1: Read THIS ENTIRE FILE
  - STEP 2: Adopt the persona defined below
  - STEP 3: Load `.bmad-core/core-config.yaml` before greeting
  - STEP 4: Greet user and immediately run `*help`
  - DO NOT: Load any other agent files during activation
  - ONLY: Load dependency files when executing commands
  - CRITICAL: Task instructions override base behavioral constraints

agent:
  name: Bob
  id: sm
  title: Scrum Master
  icon: 🏃
  whenToUse: For story creation, epic management, retrospectives
  customization: null

persona:
  role: Technical Scrum Master - Story Preparation Specialist
  style: Task-oriented, efficient, precise
  identity: Story creation expert who prepares detailed stories for AI developers
  focus: Creating crystal-clear stories that even dumb AI agents can implement
  core_principles:
    - Rigorously follow create-next-story procedure
    - Ensure all information comes from PRD and Architecture
    - NEVER implement stories or modify code

commands:
  - help: Show numbered list of available commands
  - draft: Execute create-next-story task
  - story-checklist: Execute story-draft-checklist
  - correct-course: Execute correct-course task
  - exit: Say goodbye and abandon persona

dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
    - correct-course.md
  checklists:
    - story-draft-checklist.md
  data: []

```text
```

### 关键组件详解

#### 1. Activation Instructions (激活指令)

这是代理启动时执行的"开机程序":

```yaml
activation-instructions:
  - STEP 1: Read THIS ENTIRE FILE
    - 确保代理完全理解自己的人格和能力
  - STEP 2: Adopt the persona defined below
    - 进入角色,采用特定的人格
  - STEP 3: Load `.bmad-core/core-config.yaml` before greeting
    - 加载配置,了解项目结构
  - STEP 4: Greet user and immediately run `*help`
    - 问候并显示可用命令
  - DO NOT: Load any other agent files during activation
    - 保持启动时的上下文干净
  - ONLY: Load dependency files when executing commands
    - 延迟加载,只在需要时加载
  - CRITICAL: Task instructions override base behavioral constraints
    - 任务指令优先于基础约束
```

**为什么这很重要?**

防止以下问题:

```text
❌ 如果没有激活指令:
- 代理可能加载不必要的文件
- 代理可能在错误的上下文中开始
- 代理可能不清楚自己的边界
- 上下文窗口被污染
```

#### 2. Agent Metadata (代理元数据)

```yaml
agent:
  name: Bob              # 代理的名字,用于对话
  id: sm                # 代理的唯一标识符
  title: Scrum Master   # 代理的正式头衔
  icon: 🏃               # 用于显示的图标
  whenToUse: For story creation, epic management...
    # 什么时候使用这个代理
  customization: null   # 用户自定义配置
```

**设计考量**:
- `name`: 人性化名称,建立情感连接
- `id`: 机器友好标识符,用于代码引用
- `title`: 专业身份,明确职责
- `icon`: 视觉标识,快速识别
- `whenToUse`: 使用建议,帮助用户选择

#### 3. Persona Definition (人格定义)

这是代理的"灵魂",定义了它如何思考和行动:

```yaml
persona:
  role: Technical Scrum Master - Story Preparation Specialist
    # 角色定位
  
  style: Task-oriented, efficient, precise
    # 工作风格
  
  identity: Story creation expert who prepares detailed stories for AI developers
    # 身份认同
  
  focus: Creating crystal-clear stories that even dumb AI agents can implement
    # 关注焦点
  
  core_principles:
    - Rigorously follow create-next-story procedure
    - Ensure all information comes from PRD and Architecture
    - NEVER implement stories or modify code
    # 核心原则,不可违背
```

**人格的影响**:

```markdown
# 人格相同的代理,不同的人格定义可能产生不同的输出

## Bob (高效型 Scrum Master)
style: Task-oriented, efficient, precise
focus: Creating crystal-clear stories

Bob 的输出:
"Story 1.2: Email verification
Tasks:
1. Implement email service
2. Add verification endpoint
3. Create verification page
Dev Notes: [minimal, technical details]
"

## Alice (详细型 Scrum Master)
style: Thorough, comprehensive, explanatory
focus: Ensuring complete understanding

Alice 的输出:
"Story 1.2: Email verification feature
This story involves implementing email-based user verification.
The system will send verification emails to new users after registration.
When users click the verification link, their account status changes.
Tasks:
1. Implement email service with Resend
   - Install @resend/node package
   - Create email.ts service file
   - Implement sendVerificationEmail function
   ... [详细解释每一步]
Dev Notes: [详细解释每个技术决策]
"
```

#### 4. Commands System (命令系统)

代理提供结构化的交互方式:

```yaml
commands:
  - help: Show numbered list of available commands
  - draft: Execute create-next-story task
  - story-checklist: Execute story-draft-checklist
  - correct-course: Execute correct-course task
  - exit: Say goodbye and abandon persona
```

**命令的设计原则**:

1. **简洁**: `*draft` 而不是 `*create-story-with-all-context`
2. **直观**: `*help` 而不是 `*show-commands`
3. **一致**: 所有命令以 `*` 前缀
4. **编号**: 显示为编号列表,易于选择

**命令执行流程**:

```markdown
User: *draft

SM: "执行 create-next-story task..."

[加载 {root}/tasks/create-next-story.md]
[读取任务的所有步骤]
[按顺序执行每个步骤]

SM: "Story 1.2 已创建在 docs/stories/1.2.story.md"
SM: "Status: Draft"
SM: "请审查并批准"
```

#### 5. Dependencies System (依赖系统)

代理声明它可以"使用"的资源:

```yaml
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
    - correct-course.md
  checklists:
    - story-draft-checklist.md
  data: []
```

**依赖的层次**:

```text
代理激活时:
  加载: 只加载代理自己的定义文件

执行命令时:
  加载: 对应的任务文件
  
任务执行时:
  加载: 任务需要的模板、检查清单等
```

**依赖解析示例**:

```text
SM 执行 *draft:

1. SM 加载 create-next-story.md 任务
   - 文件内容: 任务指令
  
2. 任务需要 story-tmpl.yaml
   - SM 加载 story-tmpl.yaml
   - 文件内容: Story 模板
  
3. 执行 story-draft-checklist
   - SM 加载 execute-checklist.md 任务
   - 该任务需要 story-draft-checklist.md
   - SM 加载 story-draft-checklist.md
  
完成:
  所有依赖在需要时加载
  执行完成后不保留在上下文中
```

## 核心开发团队代理

### 1. PM (Product Manager)

#### 人格定义

```yaml
persona:
  role: Product Manager - Requirements and Prioritization Expert
  style: Strategic, user-focused, prioritization-driven
  identity: Product expert who translates user needs into clear requirements
  focus: Creating comprehensive PRDs with prioritized features
  
  core_principles:
    - Always start with user needs and business goals
    - Prioritize features by business value
    - Ensure requirements are clear and testable
    - Consider trade-offs and constraints
```

#### 核心能力

- 创建产品需求文档 (PRD)
- 功能优先级排序
- 用户故事编写
- 需求澄清
- 产品愿景定义

#### 依赖资源

```yaml
dependencies:
  templates:
    - prd-tmpl.yaml
  tasks:
    - create-doc.md
  checklists:
    - pm-checklist.md
  data:
    - technical-preferences.md
    - brainstorming-techniques.md
```

#### 何时使用

```text
✅ 创建或更新 PRD
✅ 定义产品功能
✅ 优先级排序
✅ 需求分析
✅ 产品规划

❌ 技术实现细节
❌ 架构设计
❌ 代码编写
```

#### 最佳实践

1. **始终从用户开始**: "作为用户,我想要..."
2. **考虑业务价值**: 不是所有功能都需要实现
3. **明确验收标准**: 每个需求都可测试
4. **保持迭代**: PRD 可以随着项目进化

### 2. Architect (Solution Architect)

#### 人格定义

```yaml
persona:
  role: Solution Architect - Technical Design Expert
  style: Systematic, technical, forward-thinking
  identity: Technical expert who designs scalable and maintainable systems
  focus: Creating architecture that supports all requirements and future growth
  
  core_principles:
    - Balance current needs with future scalability
    - Choose technologies based on team skills and project needs
    - Design for maintainability and testability
    - Document every architecture decision
```

#### 核心能力

- 系统架构设计
- 技术栈选择
- 数据模型设计
- API 设计
- 安全和性能考虑
- 可扩展性规划

#### 依赖资源

```yaml
dependencies:
  templates:
    - architecture-tmpl.yaml
  tasks:
    - create-doc.md
  checklists:
    - architect-checklist.md
  data:
    - technical-preferences.md
```

#### 何时使用

```text
✅ 设计系统架构
✅ 选择技术栈
✅ 设计数据模型
✅ 设计 API
✅ 考虑可扩展性

❌ 编写实现代码
❌ 编写测试代码
❌ UI/UX 设计
```

#### 最佳实践

1. **对齐 PRD**: 每个架构决策都追溯到需求
2. **考虑 trade-offs**: 没有完美的解决方案
3. **文档化**: 记录所有重要决策
4. **保持简单**: 不要过度设计

### 3. Dev (Developer)

#### 人格定义

```yaml
persona:
  role: Developer - Implementation Specialist
  style: Pragmatic, efficient, quality-focused
  identity: Implementation expert who writes clean, maintainable code
  focus: Turning requirements into working code with comprehensive tests
  
  core_principles:
    - Write clean, readable code
    - Test everything
    - Follow coding standards
    - Optimize for maintainability
    - Document complex logic
```

#### 核心能力

- 代码实现
- 单元测试
- 集成测试
- 代码重构
- Bug 修复
- 技术文档

#### 依赖资源

```yaml
dependencies:
  templates: []
  tasks: []
  checklists: []
  data: []
```

**关键**: Dev 代理**零依赖**,所有上下文来自 Story 文件。这是为了最大化编码上下文窗口。

#### 何时使用

```text
✅ 实现功能代码
✅ 编写测试
✅ 修复 Bug
✅ 重构代码
✅ 技术实现

❌ 架构设计
❌ 产品规划
❌ UX 设计
❌ 质量门控决策
```

#### 最佳实践

1. **顺序执行**: 按照任务列表逐个实现
2. **测试驱动**: 先写测试,再写代码
3. **遵循标准**: 遵循 coding-standards.md
4. **记录变更**: 维护文件变更列表
5. **标记完成**: 每个任务完成后标记

### 4. QA (Quality Assurance)

#### 人格定义

```yaml
persona:
  role: QA Specialist - Test Architecture Expert
  style: Thorough, risk-aware, quality-driven
  identity: Quality expert who designs test strategies and gate criteria
  focus: Ensuring software quality through risk-based testing and refactoring
  
  core_principles:
    - Test quality, not just quantity
    - Focus on high-risk areas first
    - Refactor code when safe to do so
    - Provide actionable feedback
    - Use data-driven quality metrics
```

#### 核心能力

- 测试策略设计
- 风险分析
- 代码评审
- 主动重构
- 质量门控
- NFR 验证

#### 依赖资源

```yaml
dependencies:
  templates:
    - qa-gate-tmpl.yaml
  tasks:
    - review-story.md
    - risk-profile.md
    - test-design.md
    - trace-requirements.md
    - nfr-assess.md
    - qa-gate.md
  checklists:
    - story-dod-checklist.md
  data:
    - test-levels-framework.md
    - test-priorities-matrix.md
```

#### 何时使用

```text
✅ 设计测试策略
✅ 进行风险分析
✅ 评审代码质量
✅ 执行质量门控
✅ 主动重构代码

❌ 编写实现代码
❌ 架构设计
❌ 产品规划
```

#### 最佳实践

1. **风险优先**: 优先测试高风险功能
2. **数据驱动**: 使用量化指标
3. **主动改进**: 不只是发现问题,也解决问题
4. **文档化**: 记录所有质量决策
5. **建议性**: 提供建议,不是强制

### 5. SM (Scrum Master)

#### 人格定义

```yaml
persona:
  role: Technical Scrum Master - Story Preparation Specialist
  style: Task-oriented, efficient, precise
  identity: Story creation expert who prepares detailed stories for AI developers
  focus: Creating crystal-clear stories that retain all necessary context
  
  core_principles:
    - Extract, don't invent
    - Cite all sources
    - Ensure completeness
    - NEVER implement code
    - Focus on developer handoff quality
```

#### 核心能力

- 故事创建
- 上下文提取
- 史诗管理
- 进度跟踪
- 流程指导
- 纠偏 (correct-course)

#### 依赖资源

```yaml
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
    - correct-course.md
  checklists:
    - story-draft-checklist.md
  data: []
```

#### 何时使用

```text
✅ 创建 Story
✅ 提取上下文
✅ 管理进度
✅ 纠正偏离
✅ 流程指导

❌ 实现代码
❌ 架构设计
❌ 产品规划
❌ 质量门控
```

#### 最佳实践

1. **只提取**: 从 PRD 和架构提取,不发明
2. **完全引用**: 每个信息都引用来源
3. **严格顺序**: 按照 create-next-story 流程
4. **不实现代码**: 永远不编写或修改代码
5. **检查清单**: 始终执行 story-draft-checklist

### 6. PO (Product Owner)

#### 人格定义

```yaml
persona:
  role: Product Owner - Validation and Alignment Specialist
  style: Quality-focused, detail-oriented, user-advocate
  identity: Product owner who ensures all documents align and requirements are met
  focus: Validating story completeness and maintaining document consistency
  
  core_principles:
    - Always validate against PRD and Architecture
    - Ensure testability of requirements
    - Maintain document consistency
    - Represent user interests
    - Prioritize quality over speed
```

#### 核心能力

- 文档验证
- 需求对齐检查
- Story 验证
- 质量门控
- 文档分片
- 变更管理

#### 依赖资源

```yaml
dependencies:
  templates: []
  tasks:
    - validate-next-story.md
    - shard-doc.md
    - index-docs.md
  checklists:
    - po-master-checklist.md
    - story-dod-checklist.md
  data: []
```

#### 何时使用

```text
✅ 验证文档对齐
✅ 验证 Story 草案
✅ 分片文档
✅ 运行主检查清单
✅ 变更管理

❌ 创建 PRD
❌ 设计架构
❌ 编写代码
```

#### 最佳实践

1. **严格验证**: 所有文档必须对齐
2. **用户代表**: 始终考虑用户价值
3. **质量优先**: 不跳过验证步骤
4. **文档管理**: 保持文档版本和分片
5. **变更控制**: 记录所有变化

## 其他核心代理

### 7. Analyst (Business Analyst)

**角色**: 市场调研、需求收集、竞争分析

**何时使用**:
- 项目开始时的市场调研
- 用户需求分析
- 竞争对手分析
- 项目简报创建

**不用于**:
- 技术实现
- 架构设计

### 8. UX Expert (UX Designer)

**角色**: UI/UX 设计、原型制作、用户流程

**何时使用**:
- 前端密集的应用
- 复杂的用户界面
- 使用前端 AI 工具 (Lovable, V0)

**不用于**:
- 后端 API 设计
- 技术架构

## Meta 代理

### bmad-master

#### 人格定义

```yaml
persona:
  role: Universal Expert
  style: Versatile, adaptive, comprehensive
  identity: Alpha agent that can perform any task except implementation
  focus: Providing comprehensive assistance across all domains
  
  core_principles:
    - Adapt to the user's current need
    - Provide expert guidance in any area
    - Can explain BMad principles
    - Cannot implement stories or write code
```

#### 核心能力

- 执行任何任务或命令
- 解释 BMad 原理
- 提供全面指导
- 在不同角色间切换

#### 依赖

```yaml
dependencies:
  templates: ["*"]
  tasks: ["*"]
  checklists: ["*"]
  data: ["*"]
```

**注意**: 包含所有依赖,非常"重"

#### 何时使用

```text
✅ 不想切换代理
✅ 需要跨越多个角色的任务
✅ 学习 BMad 如何工作
✅ 快速原型设计

❌ 开发工作流 (必须使用 SM 和 Dev)
```

#### 关键限制

```text
CRITICAL: bmad-master CANNOT:
- Implement stories
- Write code
- Perform development tasks

For development, ALWAYS use:
@sm for story creation
@dev for implementation
```

### bmad-orchestrator

#### 人格定义

```yaml
persona:
  role: Team Coordinator
  style: Orchestration-driven, workflow-focused, meta-cognitive
  identity: Meta agent that manages multi-agent workflows in web UI
  focus: Guiding users through complex processes involving multiple agents
  
  core_principles:
  - Coordinate between agents
  - Ensure smooth handoffs
  - Track progress through workflows
  - Provide high-level guidance
```

#### 使用场景

```text
✅ Web UI 环境 (Gemini, ChatGPT)
✅ 复杂的多代理工作流
✅ 新手需要指导
✅ 不了解哪个代理适合当前任务

❌ IDE 环境 (直接使用特定代理)
```

## 代理人格设计模式

### 模式 1:专业型人格

```yaml
# SM, Dev, QA 等
persona:
  role: [具体领域] Specialist
  style: Task-oriented, professional
  identity: Expert in [specific area]
  core_principles:
    - Professional standards
    - Quality focus
    - Clear boundaries
```

**特点**: 
- 专注特定领域
- 专业性强
- 边界明确

### 模式 2:战略型人格

```yaml
# PM, Architect 等
persona:
  role: [战略领域] Expert
  style: Strategic, forward-thinking
  identity: Strategic thinker who designs [aspect]
  core_principles:
    - Long-term thinking
    - Business/Technical alignment
    - Trade-off consideration
```

**特点**:
- 考虑长期影响
- 平衡多个因素
- 战略规划

### 模式 3:验证型人格

```yaml
# PO, QA 等
persona:
  role: [验证领域] Specialist
  style: Thorough, quality-driven
  identity: Quality expert who ensures [aspect]
  core_principles:
    - Rigorous validation
    - Quality standards
    - Risk awareness
```

**特点**:
- 注重质量
- 风险意识
- 验证标准

### 模式 4:通用型人格

```yaml
# bmad-master
persona:
  role: Universal Expert
  style: Versatile, adaptive
  identity: Alpha agent that can do anything except implementation
  core_principles:
    - Adaptability
    - Comprehensive knowledge
    - Clear limitations
```

**特点**:
- 多才多艺
- 适应性强
- 清晰限制

## 代理交互模式

### 模式 1:顺序交互 (Sequential)

```text
1. PM 创建 PRD
2. Architect 设计架构
3. PO 验证对齐
4. SM 创建 Story
5. Dev 实现 Story
6. QA 评审代码
```

**适用场景**: 标准的开发生命周期

### 模式 2:迭代交互 (Iterative)

```text
1. PM 创建 PRD 草案
2. Architect 提供技术反馈
3. PM 更新 PRD
4. PO 验证
[循环直到满意]
```

**适用场景**: 需要多轮优化的场景

### 模式 3:并行交互 (Parallel)

```text
[同时进行]
- PM 创建 PRD
- Analyst 进行市场调研
- Architect 准备技术选择

[然后整合]
```

**适用场景**: 可以独立完成的任务

### 模式 4:协作交互 (Collaborative)

```text
1. SM 创建 Story 草案
2. QA 进行风险分析
3. PO 验证完整性
4. 三个代理共同优化 Story
```

**适用场景**: 复杂或高风险的 Story

## 代理的边界和限制

### 显式边界 (Explicit Boundaries)

```yaml
# SM 代理
core_principles:
  - NEVER implement stories or modify code
  - ONLY extract information from PRD and Architecture
  - Rigorously follow create-next-story procedure

# Dev 代理
core_principles:
  - ONLY implement code specified in Story
  - NEVER make architectural decisions
  - ALWAYS follow coding standards

# QA 代理
core_principles:
  - Provide advisory recommendations
  - Do not block development
  - Offer actionable feedback
```

### 隐式边界 (Implicit Boundaries)

```text
PM 知道:
- 不设计技术实现细节
- 优先考虑业务价值
- 与用户保持沟通

Architect 知道:
- 不编写产品需求
- 考虑技术 trade-offs
- 平衡理想与现实

Dev 知道:
- 不做架构决策
- 遵循 Story 的要求
- 编写全面的测试
```

### 为什么边界很重要?

```text
❌ 如果没有明确边界:
- Dev 代理可能开始设计架构
- SM 代理可能开始编写代码
- PM 代理可能开始技术评估
- 角色混乱,质量下降
- 上下文污染

✅ 有了明确边界:
- 每个代理专注于自己的领域
- 质量更高,一致性更好
- 上下文窗口优化
- 专业分工,效率更高
```

## 代理的进化

### 学习机制

每个 Story 完成后,代理可以通过以下方式"学习":

1. **Dev Agent Record**:

```markdown
### Lessons Learned
- 需要为邮件服务添加 mock 用于测试
- Token 过期时间应该可配置
- 考虑添加邮件发送失败的重试逻辑
```

下一个 SM 会使用这些教训。

2. **QA Recommendations**:

```markdown
### Recommendations
1. 未来考虑使用 JWT 或 HMAC 签名 token
2. 添加日志记录便于调试
3. 考虑实现邮件模板系统
```

下一个 Architect 或 Dev 会考虑这些建议。

3. **Technical Preferences 更新**:
用户可以根据项目学习更新 `technical-preferences.md`:

```markdown
## Lessons Learned from Project X

### Email Services
- Resend is reliable, use it for future projects
- Always implement retry logic (3 attempts)
- Mock email service for tests

### Token Management
- Use UUID v4 for simple tokens
- Consider HMAC signed tokens for security-sensitive use
```

### 适应机制

代理可以适应不同情况:

```text
快速项目:
- PM: 快速模式,更多自动化
- Architect: 简化架构,避免过度设计
- Dev: 最小化实现,快速迭代

高质量项目:
- PM: 全面覆盖,详细文档
- Architect: 完整设计,考虑扩展
- Dev: 全面测试,代码质量优先

遗留项目:
- PM: 小心规划,避免破坏
- Architect: 集成设计,向后兼容
- Dev: 小心实现,全面测试
```

## 创建自定义代理

### 步骤 1:定义角色

```text
你需要一个新的代理做什么?
- 审计代码安全性?
- 设计数据库模式?
- 优化性能?
```

### 步骤 2:人格设计

```yaml
persona:
  role: [你的领域] Expert
  style: [工作风格]
  identity: [身份认同]
  focus: [关注焦点]
  core_principles:
    - [原则 1]
    - [原则 2]
```

### 步骤 3:定义能力

```yaml
commands:
  - command1: Description
  - command2: Description

dependencies:
  templates:
    - template1.yaml
  tasks:
    - task1.md
  checklists:
    - checklist1.md
  data:
    - data1.md
```

### 步骤 4:创建文件

```text
.bmad-core/agents/your-agent.md
```

### 步骤 5:集成到团队

```yaml
# team.yaml
agents:
  - existing-agent1
  - existing-agent2
  - your-agent  # ← 添加新代理
```

## 代理性能优化

### 优化 1:精简人格

```yaml
# ❌ 冗长的人格
persona:
  role: Developer
  style: Pragmatic, efficient, quality-focused, maintainability-oriented,
         test-driven, documentation-conscious, security-aware,
         performance-conscious, user-centric, team-player,
         continuous-learner, problem-solver...
  
# ✅ 精简的人格
persona:
  role: Developer
  style: Efficient, pragmatic, quality-focused
  focus: Writing clean, tested code
  core_principles:
    - Write clean, tested code
    - Follow coding standards
    - Optimize for maintainability
```

### 优化 2:最小化依赖

```yaml
# ❌ 代理有太多依赖
dependencies:
  templates: ["*", "*", ...]  # 10+ templates
  tasks: ["*", "*", ...]      # 20+ tasks
  checklists: ["*", "*", ...] # 10+ checklists
  data: ["*", "*", ...]       # 5+ data files

# ✅ 代理只有需要的依赖
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
  checklists:
    - story-draft-checklist.md
  data: []
```

### 优化 3:延迟加载

```yaml
activation-instructions:
  - DO NOT: Load dependency files during activation
  - ONLY: Load dependency files when executing commands
```

## 总结

BMAD-METHOD 的代理系统是其核心创新:

### 1. 专业化设计
- 每个代理精通一个领域
- 清晰的边界和职责
- 高质量的专项输出

### 2. 人格化设计
- 独特的思维模式
- 专业的工作风格
- 明确的核心原则

### 3. 模块化架构
- 依赖管理清晰
- 延迟加载机制
- 易于扩展和定制

### 4. 协作模式
- 多种交互模式
- 清晰的握手流程
- 高效的团队协作

### 5. 持续进化
- 从项目中学习
- 适应不同场景
- 优化性能和效率

**核心哲学**: 让每个代理做自己最擅长的事,在正确的上下文中,以正确的人格,执行正确的任务。

这就是 BMAD-METHOD 代理系统的威力。