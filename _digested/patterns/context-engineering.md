# 上下文管理策略

> [消化层首页](../README.md) · 所属层：patterns

## 上下文管理的重要性

在 LLM 世界中,上下文窗口是最宝贵的资源。BMAD-METHOD 的成功很大程度上归功于其智能的上下文管理策略,确保 AI 代理始终在最佳性能下工作。

### 核心挑战

❌ **上下文窗口有限**: 10K-200K tokens,用完性能下降  
❌ **信息衰减**: 对话越长,模型"注意力"越分散  
❌ **成本上升**:更多 tokens = 更多费用  
❌ **质量下降**: 上下文污染导致输出质量降低  

### BMAD 的解决方案

✅ **提取工程化**: 只加载需要的信息  
✅ **新对话策略**: 每次任务开始新对话  
✅ **文档分片**: 大文档拆分为小文件  
✅ **代理专业化**: 每个代理有精简的依赖  
✅ **引用系统**: 压缩上下文,保留来源  

## 策略一:新对话,新开始

### 为什么这是强制性的?

#### 问题场景:长对话

```text
对话 1 (开始)
User: 创建一个任务管理应用
PM: [生成 5,000 tokens 的 PRD]
Architect: [生成 4,000 tokens 的架构]
Dev: [实现代码,添加 10,000 tokens]
QA: [评审,添加 5,000 tokens]
User: 让我们继续下一个功能
PM: [现在上下文已经 24,000 tokens]
...
```

**随着对话进行**:
- 上下文窗口填满
- AI 模型的"注意力"被早期信息分散
- 生成质量逐渐下降
- Token 成本不断增加
- 响应时间变长

#### BMAD 的方法

```text
对话 1: SM 创建 Story 1.1
- 上下文: Story 草案 (3,000 tokens)
- 状态: 完成
[关闭对话]

对话 2: Dev 实现 Story 1.1
- 上下文: Story 文件 (4,000 tokens)
- 状态: 完成
[关闭对话]

对话 3: QA 评审 Story 1.1
- 上下文: Story + Dev Notes (5,000 tokens)
- 状态: 完成
[关闭对话]

对话 4: SM 创建 Story 1.2
- 上下文: 新 Story 草案 (3,000 tokens)
- 状态: 完成
[关闭对话]
```

**效果**:
- 每个对话都是"干净"的上下文窗口
- AI 模型专注于当前任务
- 持续的高质量输出
- 更高效的 token 使用
- 更快的响应时间

### 什么时候开始新对话?

#### 必须新对话的场景

1. **切换代理**:

```text
@sm 创建 Story → 完成
[新对话]
@dev 实现 → 完成
[新对话]
@qa 评审 → 完成
```

2. **开始新的 Story**:

```text
@dev 完成 Story 1.1
[新对话]
@dev 开始 Story 1.2
```

3. **遇到奇怪行为**:

```text
Dev: "模型输出开始变差,出现重复或偏离"
[新对话]
Dev: "重新开始,使用强模型"
```

#### 不需要新对话的场景

1. **同一代理的连续工作**:

```text
Dev: "实现 Task 1"
[继续]
Dev: "实现 Task 2"
[继续]
Dev: "实现 Task 3"
```

2. **同一 Story 的迭代**:

```text
Dev: "完成 Task 1"
User: "需要修改 Task 1"
Dev: "修改 Task 1"
```

### Roo Code 的特殊情况

Roo Code 允许在同一对话中切换模式:

```javascript
// Roo Code 模式切换
mode: "bmad-master"
mode: "bmad-dev"
mode: "bmad-qa"
```

**建议**:
- ✅ 简单任务可以在同一对话切换
- ❌ 复杂任务建议仍然使用新对话
- 🎯 原则: 如果你注意到质量下降,开新对话

## 策略二:上下文提取工程化

### SM 的关键角色

SM 不是"编写任务描述",而是"上下文提取工程师"。

#### 提取原则

```yaml
Extraction Rules:
  - DO: 只提取相关信息
  - DO: 每个细节都引用来源
  - DO: 按类别组织
  - DON'T: 不添加架构中没有的信息
  - DON'T: 不假设 Dev "应该知道"什么
  - DON'T: 不编造技术细节
```

#### 提取示例

**原始架构文档 (10,000 tokens)**:

```markdown
## Data Models

### User
```typescript

interface User {
  id: string;
  email: string;
  password: string;
  name: string;
  createdAt: Date;
  updatedAt: Date;
}

```text

### Task
```typescript

interface Task {
  id: string;
  title: string;
  description: string;
  status: 'todo' | 'in-progress' | 'done';
  userId: string;
  createdAt: Date;
  updatedAt: Date;
}

```text

[继续 8,000 tokens...]
```

**SM 提取后 (只 500 tokens)**:

```markdown
### 数据模型
[Source: docs/architecture/data-models.md#User]

User 模型包含:
- id: string (UUID)
- email: string (unique, required)
- password: string (hashed)
- name: string (required)
- createdAt: Date (auto)
- updatedAt: Date (auto)
```

**压缩比**: 20x (10,000 → 500 tokens)

### 为什么引用至关重要?

```markdown
### 数据模型
User 模型包含:
- id: UUID
- email: string, unique

[没有来源引用]
```

**问题**:
- Dev 不知道信息来自哪里
- 如果架构更新,无法追溯影响
- 无法验证信息的准确性

```markdown
### 数据模型
[Source: docs/architecture/data-models.md#User]

User 模型包含:
- id: UUID
- email: string, unique

[有来源引用]
```

**好处**:
- 信任机制: Dev 知道信息来源
- 可追溯性: 冲突时可以追溯
- 未来更新: 架构更新时定位影响

### 提取的智能层次

#### 层次 1:按 Story 类型

```yaml
Full Stack Story:
  - tech-stack.md
  - project-structure.md
  - coding-standards.md
  - data-models.md
  - api-spec.md
  - components.md
  - testing-strategy.md

Backend Story:
  - tech-stack.md (backend only)
  - project-structure.md (backend)
  - coding-standards.md (backend)
  - data-models.md
  - api-spec.md
  - testing-strategy.md (backend)

Frontend Story:
  - tech-stack.md (frontend only)
  - project-structure.md (frontend)
  - coding-standards.md (frontend)
  - components.md
  - testing-strategy.md (frontend)
```

#### 层次 2:按功能相关性

```text
Story: 邮件验证功能

相关数据模型:
- User (verificationToken, verificationExpiresAt)
  ✅ 提取

相关 API:
- POST /api/auth/verify-email
- POST /api/auth/resend-verification
  ✅ 提取

不相关数据模型:
- Task (不涉及任务)
  ❌ 跳过

不相关 API:
- GET /api/tasks
- POST /api/tasks
  ❌ 跳过
```

#### 层次 3:按字段级别

```typescript
User 模型:
- id: UUID
- email: string
- password: string
- name: string
- status: 'pending' | 'active'
- verificationToken?: string    // ← Story 需要这个
- verificationExpiresAt?: Date   // ← Story 需要这个
- createdAt: Date
- updatedAt: Date
```

**SM 只提取 Story 需要的字段**:
- ✅ 提取: verificationToken, verificationExpiresAt
- ❌ 跳过: id, email, password, name (假设前面 Story 已处理)

## 策略三:文档分片

### 为什么要分片?

```text
原始 PRD.md (50,000 tokens)
  ↓
问题:
- SM 难以在有限上下文中使用
- Dev 无法加载完整的 PRD
- 搜索效率低
- 上下文利用率低

分片后:
docs/prd/
  ├── epic-1.md (5,000 tokens)
  ├── epic-2.md (8,000 tokens)
  └── epic-3.md (6,000 tokens)

好处:
- SM 只加载相关的 epic
- Dev 只需要引用 Story 的 epic 部分
- 上下文窗口干净
- 上下文利用率高
```

### 分片策略

#### 策略 1:按二级标题 (##)

```markdown
# PRD

## Goals and Background          ← 分片点
{目标内容...}

## Users                      ← 分片点
{用户内容...}

## Requirements               ← 分片点
{需求内容...}

## Epics and Stories          ← 分片点
### Epic 1                    ← 分片点
#### Story 1.1
{Story 内容...}
#### Story 1.2
{Story 内容...}
### Epic 2                    ← 分片点
{Story 内容...}
```

#### 策略 2:按 Epic (V4 推荐)

```text
docs/prd/
  ├── epic-1.md
  │   ├── Epic 1 描述
  │   └── Story 1.1, 1.2, ...
  ├── epic-2.md
  │   ├── Epic 2 描述
  │   └── Story 2.1, 2.2, ...
  └── epic-3.md
      └── ...
```

#### 策略 3:混合策略

```text
docs/prd/
  ├── goals-and-background.md
  ├── users.md
  ├── requirements.md
  ├── epic-1.md
  ├── epic-2.md
  └── epic-3.md
```

### 架构文档的分片

```text
docs/architecture.md (40,000 tokens)
  ↓

docs/architecture/
  ├── index.md (导航索引)
  ├── tech-stack.md (3,000 tokens)
  ├── data-models.md (5,000 tokens)
  ├── api-spec.md (8,000 tokens)
  ├── project-structure.md (2,000 tokens)
  ├── coding-standards.md (2,000 tokens)
  ├── testing-strategy.md (4,000 tokens)
  └── deployment.md (3,000 tokens)
```

### 分片工具

#### 使用 PO 分片任务 (推荐)

```bash
@po *shard-doc docs/prd.md prd
@po *shard-doc docs/architecture.md architecture
```

**工作流程**:
1. PO 加载文档
2. 识别二级标题
3. 创建对应文件
4. 生成索引文件

#### 使用外部工具

```bash
# 使用 @kayvan/markdown-tree-parser
npx markdown-tree-parser docs/prd.md
```

#### 手动分片 (不推荐)

```text
手动创建文件,复制内容
风险:
- 容易丢失内容
- 容易格式错误
- 耗时
```

### 分片的最佳实践

#### 1. 保持逻辑完整性

✅ **好的分片**:

```markdown
# epic-1.md

## Epic 1: User Authentication
[完整 epic 描述...]

#### Story 1.1: User Registration
[完整 story...]

#### Story 1.2: Email Verification
[完整 story...]
```

❌ **不好的分片**:

```markdown
# epic-1-part1.md
[只有 epic 描述...]

# epic-1-part2.md
[只有 Story 1.1...]

# epic-1-part3.md
[只有 Story 1.2...]
```

#### 2. 跨分片引用

SM 需要引用多个分片:

```markdown
## Dev Notes

[Source: docs/prd/epic-1.md#Story-1.2]
Story 需求...

[Source: docs/architecture/data-models.md#User]
User 模型...

[Source: docs/architecture/api-spec.md#Authentication]
API 规格...
```

#### 3. 索引文件

每个分片目录应该有索引:

```markdown
# PRD Index

This directory contains the sharded PRD document.

## Files

- **goals-and-background.md**: Project goals and context
- **users.md**: User personas and stories
- **requirements.md**: Functional and non-functional requirements
- **epic-1.md**: User Authentication Epic
- **epic-2.md**: Task Management Core Features Epic
- **epic-3.md**: Task Collaboration Epic

## Usage

- For creating stories: Reference the relevant epic file
- For context: Load goals-and-background.md for project context
- For validation: Cross-reference with requirements.md
```

## 策略四:代理依赖管理

### 依赖系统的威力

```yaml
# Dev 代理 - 最瘦轻设计
dependencies:
  templates: []
  tasks: []
  checklists: []
  data: []  # 完全没有依赖!

# SM 代理 - 中等依赖
dependencies:
  templates:
    - story-tmpl.yaml
  tasks:
    - create-next-story.md
    - execute-checklist.md
  checklists:
    - story-draft-checklist.md
  data: []  # 不需要知识库

# PM 代理 - 丰富依赖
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

# bmad-master - 重量级
dependencies:
  templates: ["*"]
  tasks: ["*"]
  checklists: ["*"]
  data: ["*"]
```

### 为什么 Dev 代理必须"瘦"?

```text
Dev 代理的用途:
- 编写代码 (占用上下文最多)
- 需要最大的上下文窗口用于代码

如果 Dev 代理有大量依赖:
- 加载依赖 = 消耗上下文
- 可用上下文减少 = 代码质量下降
- Token 成本上升

因此:
- Dev 代理 = 零依赖
- Story 文件提供所有上下文
- 最大化代码编写能力
```

### 延迟加载机制

```yaml
activation-instructions:
  - STEP 1: 阅读完整文件
  - STEP 2: 采用定义的人格
  - STEP 3: 加载 core-config.yaml
  - STEP 4: 问候并运行 *help
  - DO NOT: 加载任何其他代理文件
  - ONLY: 在执行命令时加载依赖文件
```

**工作流程**:
1. 代理激活,只加载自己的定义
2. 执行命令时,加载任务文件
3. 任务文件可能引用其他文件
4. 完成后,上下文保持干净

### 依赖解析示例

```text
SM 执行 *draft 命令:

1. SM 加载 create-next-story.md 任务
2. 任务需要 story-tmpl.yaml
3. 任务需要 story-draft-checklist.md
4. 任务需要 core-config.yaml

[加载顺序完成,开始执行]

完成后:
- 下次执行 *draft 时,重新加载
- 不保留依赖的"记忆"
```

## 策略五:开发者上下文文件

### core-config.yaml 的关键配置

```yaml
# 开发者上下文文件
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md
  - docs/architecture/tech-stack.md
  - docs/architecture/project-structure.md
```

### 这些文件的作用

Dev 代理在**每次**执行时都会加载这些文件:

```markdown
Dev: "激活"

[自动加载]
- coding-standards.md (2,000 tokens)
- tech-stack.md (3,000 tokens)
- project-structure.md (2,000 tokens)

Dev: "收到。我将遵循:
- 2 空格缩进
- TypeScript strict mode
- 使用 Prisma ORM
- 项目结构: backend/src/..."
```

### 为什么这些文件是"Always"?

```diff
- coding-standards.md: 每个文件都需要遵循
- tech-stack.md: 每个组件都需要使用正确的技术
- project-structure.md: 每个文件都需要放在正确的位置
```

**不放在 "Always" 的文件**:
- `data-models.md`: 只在特定 Story 需要
- `api-spec.md`: 只在 API Story 需要
- `testing-strategy.md`: 只在测试时需要

### 优化开发者上下文文件

#### 原则 1:保持精简

```text
❌ 不好的做法:
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md          # 5,000 tokens
  - docs/architecture/tech-stack.md                # 10,000 tokens
  - docs/architecture/project-structure.md         # 8,000 tokens
  - docs/architecture/data-models.md              # 6,000 tokens
  - docs/architecture/api-spec.md                 # 15,000 tokens

总计: 44,000 tokens (太大!)

✅ 好的做法:
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md          # 2,000 tokens (精简版)
  - docs/architecture/tech-stack-summary.md       # 1,000 tokens (关键部分)
  - docs/architecture/project-structure.md         # 2,000 tokens

总计: 5,000 tokens (合适!)
```

#### 原则 2:只包含关键信息

```text
❌ 不好的 coding-standards.md:
# Coding Standards

## TypeScript
[20 行 TypeScript 最佳实践...]

## React
[30 行 React 最佳实践...]

## Testing
[25 行测试最佳实践...]

## Git
[15 行 Git 最佳实践...]

总计: 200 行

✅ 好的 coding-standards.md:
# Coding Standards

## TypeScript
- Use strict mode
- Prefer interfaces over types
- Use const assertions for readonly objects

## React
- Functional components only
- Hooks for state management
- TypeScript for props

## Testing
- Write tests for all functions
- Use descriptive test names

## Git
- Conventional commits
- One logical change per commit

总计: 20 行 (精简!)
```

#### 原则 3:渐进式精简

```text
随着项目发展:
- 编码标准逐渐一致
- 从 standards.md 移除已固化的标准
- 只保留需要持续提醒的标准

Example:

早期项目:
- coding-standards.md 包含所有标准
- 10,000 tokens

中期项目:
- 移除已固化的标准 (如命名约定)
- 保留风格不一致的地方
- 5,000 tokens

成熟项目:
- 只保留关键提醒
- 2,000 tokens
```

## 策略六:Token 优化实践

### 优化 1:压缩提示词

```diff
❌ 冗长的提示词:
Dev: "作为一个专业的 TypeScript 开发人员,我需要你帮我实现以下功能。
请确保你的代码:
1. 遵循 TypeScript 最佳实践
2. 使用现代 JavaScript 特性
3. 编写清晰的注释
4. 确保类型安全
5. 处理所有边缘情况
6. 添加适当的错误处理
7. 编写单元测试
8. 测试覆盖率至少 80%
9. 使用有意义的变量名
10. 遵循 SOLID 原则

[接下来是具体任务...]"

(300 tokens 的提示词)

✅ 精简的提示词:
Dev: "实现功能,遵循 TypeScript 最佳实践,编写测试。"

(10 tokens 的提示词)

[引入的技术标准已经在 coding-standards.md 中]
```

### 优化 2:使用引用而非复制

```diff
❌ 复制内容:
```markdown

## Tech Stack

### Frontend
- Framework: React + TypeScript
- State: Zustand
- Styling: Tailwind CSS

### Backend
- Language: TypeScript
- Framework: Express.js
- Database: PostgreSQL
- ORM: Prisma

```text

[500 tokens]

✅ 引用来源:
```markdown

技术栈: [详见 docs/architecture/tech-stack.md]
[Source: docs/architecture/tech-stack.md]

将使用的技术:
- React + TypeScript (Frontend)
- Express.js + Prisma (Backend)

```text

[50 tokens + 动态加载]
```

### 优化 3:避免重复信息

```diff
❌ 重复信息:
Story 1 中:
- User 模型包含: id, email, password, name
- 使用 bcrypt 进行密码哈希
- rounds = 10

Story 2 中:
- User 模型包含: id, email, password, name (重复!)
- 使用 bcrypt 进行密码哈希 (重复!)
- rounds = 10 (重复!)

✅ 引用之前的 Story:
Story 2 Dev Notes:
```markdown

### 前一个 Story 的教训
[来自 Story 1.completion.md]
- User 模型自动设置 createdAt/updatedAt
- 使用 bcrypt 进行密码哈希,rounds = 10

### 数据模型
[Source: docs/architecture/data-models.md#User]
User 模型:
- id, email, password, name, status
- (参考 Story 1 了解密码哈希实现)

```text
```

### 优化 4:使用模式而非细节

```diff
❌ 详细的实现指南:
```markdown

实现认证中间件:

1. 创建文件: backend/src/middleware/auth.ts
2. 导入必要的模块:
   - import jwt from 'jsonwebtoken'
   - import { Request, Response, NextFunction } from 'express'
3. 实现中间件函数:
   - 提取 Authorization header
   - 验证 JWT token
   - 如果有效,添加 user 到 req
   - 如果无效,返回 401
4. 添加类型定义
5. 处理不同的错误情况

```text

[300 tokens]

✅ 模式描述:
```markdown

实现认证中间件:
模式: JWT token 验证
位置: backend/src/middleware/auth.ts
参考: docs/architecture/api-spec.md#Authentication

```text

[50 tokens]
```

## 上下文管理的生命周期

### 规划阶段 (Web UI)

```text
用户想法 → Analyst (5k tokens)
  → PM 创建 PRD (15k tokens, 但一次性)
  → Architect 设计架构 (20k tokens, 但一次性)
  → PO 验证 (5k tokens)

总上下文: 随时间传递,但每次都是新的对话
成本: 高一次性成本,但后续复用
```

### 开发阶段 (IDE)

```text

Story 1.1:
- SM: 5k tokens (创建 Story)
- Dev: 10k tokens (实施代码)
- QA: 8k tokens (评审重构)

Story 1.2:
- SM: 5k tokens (新对话,新 Story)
- Dev: 10k tokens (新对话,新代码)
- QA: 8k tokens (新对话,新评审)

总上下文: 每次都是干净的窗口
成本: 持续的小成本,但质量稳定
```

### 测试阶段

```text
测试前:
- QA: 5k tokens (风险分析)
- QA: 6k tokens (测试设计)

测试中:
- Dev: 3k tokens (中途检查*NFR)

测试后:
- QA: 8k tokens (完整评审)
```

## 常见上下文管理错误

### 错误 1:不愿意开新对话

```text
开发者: "我已经在这个对话中工作了很久,不想开新的"

问题:
- 上下文窗口已满 (50k+ tokens)
- 模型注意力分散
- 输出质量下降
- 响应时间变长

解决:
- 开新对话,重新粘贴相关上下文
- 或者在 Dev Notes 中总结关键信息
```

### 错误 2:加载太多文件

```text
Dev: "我需要所有架构文档来完成任务"

加载:
- data-models.md (5k)
- api-spec.md (8k)
- components.md (6k)
- project-structure.md (2k)
- coding-standards.md (3k)
- testing-strategy.md (4k)

总计: 28k tokens + 代码 = 超出上下文窗口

解决:
- SM 提取 Story 相关的部分到 Dev Notes
- Dev 只需要加载 Story 文件 + coding-standards.md
```

### 错误 3:重复加载相同信息

```text
SM 创建 Story:
- 提取数据模型 (1k tokens)
- 提取 API 规格 (2k tokens)
- 提取测试要求 (1k tokens)

Dev 实施:
- 重新读取架构文档 (5k tokens)
- 重新读取测试策略 (4k tokens)

问题: 重复上下文

解决:
- Dev 使用 SM 提取的信息 (在 Story 文件中)
- Dev 不需要重新加载架构文档
```

### 错误 4:忽略来源引用

```text
Dev Notes:
```markdown

数据模型:
User 模型包含 id, email 密码哈希使用 bcrypt

```text

[没有来源引用]

问题:
- 如果 User 模型更新,无法追溯影响
- 不知道哪个版本的架构文档
- 无法验证信息准确性

解决:
- 总是包含 [Source: filename.md#section]
```

## 上下文监控和调优

### 监控指标

#### 1. Token 使用量

```text
每次对话的 token 使用:
- SM: 目标 < 5k tokens
- Dev: 目标 < 10k tokens
- QA: 目标 < 8k tokens

如果超过:
- 检查是否加载了太多文件
- 检查是否有重复信息
- 考虑精简上下文
```

#### 2. 响应质量

```text
观察指标:
- 输出是否开始重复
- 是否偏离任务
- 是否出现幻觉
- 代码质量是否下降

如果质量下降:
- 立即开新对话
- 重新加载核心上下文
- 切换到更强的模型
```

#### 3. 响应时间

```text
响应时间:
- < 10s: 好
- 10-30s: 可接受
- > 30s: 考虑优化

如果响应时间长:
- 检查上下文大小
- 切换到更强的模型
- 简化任务
```

### 上下文优化检查清单

```text
每次开始新对话时:
- [ ] 是否真的需要新对话?
- [ ] 加载的文件都是必需的吗?
- [ ] Dev Notes 精简了吗?
- [ ] 有重复信息吗?
- [ ] 来源引用完整吗?
- [ ] 上下文大小合理 (< 15k tokens)?
```

### 上下文调优示例

#### 优化前

```text
Dev 对话:
- Story 文件: 5k tokens
- coding-standards.md: 5k tokens
- tech-stack.md: 10k tokens
- 项目代码: 20k tokens

总计: 40k tokens

问题:
- 响应慢 (30s+)
- 质量不佳
- 经常偏离
```

#### 优化后

```text
Dev 对话:
- Story 文件: 5k tokens (已优化 Dev Notes)
- coding-standards.md: 2k tokens (精简版)
- 项目代码: 5k tokens (只相关文件)

总计: 12k tokens

结果:
- 响应快 (10s)
- 质量高
- 专注
```

## 总结

BMAD-METHOD 的上下文管理策略是其成功的核心:

### 1. 新对话策略
- 每次任务开始新对话
- 保持上下文窗口干净
- 最大化模型性能

### 2. 上下文提取工程化
- SM 智能提取相关信息
- 只传递需要的上下文
- 20x+ 的压缩比

### 3. 文档分片
- 大文档拆分为小文件
- 按需加载
- 提高查找效率

### 4. 代理依赖管理
- Dev 代理零依赖
- 延迟加载机制
- 最大化编码上下文

### 5. 开发者上下文文件
- 核心文件自动加载
- 保持精简
- 只包含关键信息

### 6. Token 优化实践
- 压缩提示词
- 使用引用而非复制
- 避免重复信息
- 使用模式而非细节

**最终目标**: 在有限的上下文窗口中,传递最关键的信息,实现最高的质量和效率。

这就是 BMAD-METHOD 的上下文管理哲学。