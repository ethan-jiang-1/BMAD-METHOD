# 规划阶段详解

> [消化层首页](../README.md) · 所属层：patterns

## 规划阶段概述

规划阶段是 BMAD-METHOD 的第一个关键阶段,其目标是在开发开始前创建高质量、一致、完整的规划文档。这个阶段最适合在 Web UI 环境中完成,特别是使用 Gemini 的大上下文窗口 (1M tokens),可以以更低的成本生成高质量的文档。

### 核心价值

✅ **一次创建,重复使用**: 文档在开发期间持续引用  
✅ **专业分工**: 每个代理专注于自己的领域  
✅ **质量保证**: 多层审查确保文档质量  
✅ **成本效益**: Web UI 大上下文,性价比最高  

### 完整工作流程图

```mermaid
graph TD
    A["开始: 项目想法"] --> B{"可选: 分析阶段"}
    B -->|是| C["分析师: 头脑风暴"]
    B -->|否| D["创建项目简报"]
    C --> C2["分析师: 市场调研"]
    C2 --> C3["分析师: 竞争分析"]
    C3 --> D
    D --> E{"已有项目简报?"}
    E -->|是| F["PM: 从简报创建 PRD<br/>快速通道"]
    E -->|否| G["PM: 交互式 PRD 创建<br/>更多问题"]
    F --> H["PRD 已创建<br/>包含 FR, NFR, 史诗和故事"]
    G --> H
    H --> I{"需要 UX?"}
    I -->|是| J["UX 专家: 创建前端规格"]
    I -->|否| K["架构师: 从 PRD 创建架构"]
    J --> J2["UX 专家: 生成 UI Prompt<br/>用于 Lovable/V0"]
    J2 --> K2["架构师: 从 PRD + UX 创建架构"]
    K --> L{"早期测试策略?"}
    K2 --> L
    L -->|是| M["QA: 高风险区域的<br/>早期测试架构输入"]
    L -->|否| N["PO: 运行主检查清单"]
    M --> N
    N --> O{"文档对齐?"}
    O -->|是| P["规划完成"]
    O -->|否| Q["PO: 更新史诗和故事"]
    Q --> R["按需更新 PRD/架构"]
    R --> N
    P --> S["📁 切换到 IDE"]
    S --> T["PO: 分片文档"]
    T --> U["准备 SM/Dev 循环"]

    style A fill:#f5f5f5,color:#000
    style B fill:#e3f2fd,color:#000
    style C fill:#e8f5e9,color:#000
    style C2 fill:#e8f5e9,color:#000
    style C3 fill:#e8f5e9,color:#000
    style D fill:#e8f5e9,color:#000
    style E fill:#e3f2fd,color:#000
    style F fill:#fff3e0,color:#000
    style G fill:#fff3e0,color:#000
    style H fill:#fff3e0,color:#000
    style I fill:#e3f2fd,color:#000
    style J fill:#e1f5fe,color:#000
    style J2 fill:#e1f5fe,color:#000
    style K fill:#f3e5f5,color:#000
    style K2 fill:#f3e5f5,color:#000
    style L fill:#e3f2fd,color:#000
    style M fill:#ffd54f,color:#000
    style N fill:#f9ab00,color:#fff
    style O fill:#e3f2fd,color:#000
    style P fill:#34a853,color:#fff
    style Q fill:#f9ab00,color:#fff
    style R fill:#fff3e0,color:#000
    style S fill:#1a73e8,color:#fff
    style T fill:#f9ab00,color:#fff
    style U fill:#34a853,color:#fff
```

## 阶段一:可选分析阶段

这个阶段是可选的,取决于项目的复杂性和你的需求。

### 什么时候需要分析阶段?

✅ **新市场或新领域**: 需要了解市场状况  
✅ **竞争激烈的产品**: 需要了解竞争对手  
✅ **不确定的需求**: 需要头脑风暴和探索  
✅ **创业项目**: 需要全面的商业分析  

❌ **明确的内部工具**: 已经清楚需求  
❌ **简单的功能增强**: 范围明确  
❌ **原型验证**: 快速 MVP,不需要深度分析  

### 分析师的角色

分析师 (Analyst) 是业务分析师,专注于:

- 市场调研和趋势分析
- 用户需求收集和理解
- 竞争对手分析
- 商业目标定义

### 分析阶段的三个步骤

#### 1. 头脑风暴 (Brainstorming)

**任务**: `*brainstorm` 或 `*facilitate-brainstorming-session`

**目的**: 快速生成创意,探索可能性

**方法**:
- 使用 10 种结构化头脑风暴动作
- 生成大量创意,不过早筛选
- 探索不同的角度和可能性

**输出**: 头脑风暴报告

**示例对话**:

```text
你: "我想做一个 AI 个人助手应用"
分析师: "好的,让我们头脑风暴一下。我会生成 10+ 创意..."

[分析师生成创意列表]

分析师: "你对哪些方向感兴趣?我们可以深入探讨。"
你: "我对 X 和 Y 感兴趣"
分析师: "我们来深入探讨 X..."
```

#### 2. 市场调研 (Market Research)

**任务**: `*market-research`

**目的**: 了解市场趋势、用户群体、机会和威胁

**内容**:
- 市场规模和增长趋势
- 目标用户画像
- 用户痛点和需求
- 市场机会和威胁

**输出**: 市场调研报告

#### 3. 竞争分析 (Competitor Analysis)

**任务**: `*competitor-analysis`

**目的**: 分析竞争对手,找到差异化机会

**内容**:
- 主要竞争对手列表
- 竞争对手的功能对比
- 竞争对手的优劣势
- 差异化策略建议

**输出**: 竞争分析报告

### 项目简报 (Project Brief)

**任务**: `*create-brief`

无论是否进行详细分析,最终都需要创建项目简报。这是规划阶段的基础文档。

**简报包含**:

1. **项目名称和一句话描述**
2. **核心目标和愿景**
3. **目标用户**
4. **关键成功指标**
5. **主要假设和约束**
6. **时间线考虑**
7. **资源考虑**

**为什么简报重要?**
- 为后续的 PRD 创建提供上下文
- 确保所有代理对项目有共同的理解
- 可以在分支时快速回顾项目目标

## 阶段二:PRD 创建 (Product Requirements Document)

PM (产品经理) 是这个阶段的负责人,将项目简报转化为全面的 PRD。

### PM 的工作方法

#### 快速通道 vs 交互式

**快速通道** (有项目简报):

```text
项目简报 → PM 提取关键信息 → 生成 PRD 草案 → 用户审查 → 迭代
```

**交互式** (无项目简报):

```text
PM 提出问题 → 用户回答 → PM 提出更多问题 → 生成 PRD 草案 → 用户审查 → 迭代
```

**推荐**: 如果有项目简报,使用快速通道更高效。

### PRD 的核心结构

#### 1. 目标和背景

```markdown
## Goals and Background Context

- **Project Overview**: 简短描述项目是什么
- **Primary Goals**: 3-5 个主要目标
- **Business Context**: 为什么现在做这个项目
- **Success Metrics**: 如何衡量成功
- **Target Timeline**: 时间线考虑
```

**关键点**: 清晰的"为什么",为后续决策提供依据

#### 2. 用户 (Users)

```markdown
## Users

### User Personas
- **Persona 1**: 详细描述
  - Demographics
  - Goals
  - Pain Points
  - Behavior Patterns
  
- **Persona 2**: ...

### User Stories
作为 [用户类型], 我想要 [功能], 以便 [价值]
```

**关键点**: 理解用户是设计一切的基础

#### 3. 功能需求 (Functional Requirements)

```markdown
## Requirements

### Functional Requirements

#### FR-1: [需求标题]
- **Description**: 详细描述
- **Priority**: P0 (关键) / P1 (重要) / P2 (一般)
- **Dependencies**: 依赖的其他需求
- **Acceptance Criteria**: 验收标准
  1. 条件 1
  2. 条件 2
  3. ...
```

**组织方式**:
- 按 P0 / P1 / P2 优先级分组
- 确保每个需求都有验收标准
- P0 需求是 MVP 必须包含的

#### 4. 非功能需求 (Non-Functional Requirements)

```markdown
### Non-Functional Requirements

#### 性能
- 页面加载时间 < 2秒
- API 响应时间 < 500ms
- 支持 1000 并发用户

#### 安全
- 用户密码加密存储
- API 使用 JWT 认证
- 防止 SQL 注入和 XSS

#### 可扩展性
- 支持水平扩展
- 数据库支持分片

#### 可维护性
- 代码覆盖率 > 80%
- 代码遵循编码标准
```

**为什么 NFR 重要?**
- 影响 Web UI 生成虚拟原型
- 影响架构师的技术选择
- 影响 QA 的测试策略

#### 5. 功能分解 (Epics and Stories)

这是 PRD 最关键的部分,为开发阶段提供路线图。

```markdown
## Epics and Stories

### Epic 1: [史诗标题]
**Description**: 史诗描述
**Stories**:

#### Story 1.1: [故事标题]
**Statement**: 作为 [用户], 我想要 [功能], 以便 [价值]

**Acceptance Criteria**:
1. 标准 1
2. 标准 2
3. 标准 3

**Priority**: P0
**Estimated Complexity**: Medium

#### Story 1.2: [故事标题]
...
```

**关键原则**:

1. **故事粒度**: 每个故事应该可以在 1-2 个小时内完成
2. **验收标准**: 必须是可测试的
3. **顺序**: 按逻辑和依赖关系排序
4. **完整性**: 覆盖所有功能需求

**良好的验收标准示例**:

✅ **好**:

```text
1. 用户可以使用电子邮件和密码注册
2. 密码必须至少 8 个字符,包含大小写字母和数字
3. 注册成功后,用户收到验证邮件
4. 验证链接在 24 小时内有效
```

❌ **不好**:

```text
1. 实现用户注册功能
2. 添加验证
```

### PRD 创建的交互模式

#### 增量模式 (Incremental Mode)

```text
PM: "让我们从目标和背景开始。你对这些目标有什么想法?"
你: [提供输入]
PM: "好的,基于你的输入,我建议..."
你: "我同意这个方向,但..."
PM: "明白了,让我调整..."

[逐步完成每个部分]
```

**优点**: 
- 更多用户控制
- 更精确地反映需求
- 学习 PM 的思考过程

**缺点**: 
- 需要更多时间
- 需要持续参与

#### 快速模式 (YOLO Mode)

```text
你: "创建一个任务管理应用的 PRD"
PM: [自动生成完整的 PRD]
你: "审查结果,提出修改意见"
PM: "根据反馈更新 PRD"
```

**优点**:
- 快速生成
- 适合有明确想法的用户

**缺点**:
- 可能偏离用户实际需求
- 需要仔细审查

### PRD 质量检查

完成 PRD 后,检查:

✅ **完整性**: 所有部分都已填充  
✅ **一致性**: 术语一致,无矛盾  
✅ **清晰性**: 每个需求都明确  
✅ **可测试性**: 每个验收标准都可测试  
✅ **完整性**: 故事覆盖所有 FR  
✅ **可行性**: 技术上可行  

## 阶段三:架构设计 (Architecture Document)

架构师 (Architect) 将 PRD 转化为技术架构设计。

### 架构师的职责

- 技术栈选择
- 系统架构设计
- 数据模型设计
- API 设计
- 安全和性能考虑
- 可扩展性和可维护性

### 架构文档的结构

#### 1. 技术栈

```markdown
## Tech Stack

### Frontend
- **Framework**: React + TypeScript
- **State Management**: Zustand
- **Routing**: React Router
- **Styling**: Tailwind CSS
- **Build Tool**: Vite

### Backend
- **Language**: TypeScript
- **Framework**: Express.js
- **Database**: PostgreSQL
- **ORM**: Prisma
- **Auth**: JWT + bcrypt

### Infrastructure
- **Hosting**: Vercel (Frontend) + Railway (Backend)
- **CI/CD**: GitHub Actions
- **Monitoring**: Sentry
```

**关键点**: 技术选择应该考虑:
- 团队熟悉度 (来自 technical-preferences.md)
- 项目需求 (来自 PRD 的 NFR)
- 成本和维护
- 社区支持和生态系统

#### 2. 系统架构

```markdown
## System Architecture

[Mermaid 架构图]

### Components
- **Frontend**: 用户界面
- **API Gateway**: API 路由和认证
- **Backend Services**: 业务逻辑
- **Database**: 数据存储
- **Cache**: Redis 缓存
- **Message Queue**: 异步处理

### Data Flow
1. 用户请求 → Frontend
2. Frontend → API Gateway
3. API Gateway → Backend Services
4. Backend Services → Database
5. Response 原路返回
```

#### 3. 数据模型

```markdown
## Data Models

### User
```typescript

interface User {
  id: string;          // UUID
  email: string;       // unique, required
  password: string;    // hashed
  name: string;        // required
  role: 'admin' | 'user' | 'guest';
  createdAt: Date;
  updatedAt: Date;
}

### Task

```typescript
interface Task {
  id: string;
  title: string;
  description: string;
  status: 'todo' | 'in-progress' | 'done';
  priority: 'low' | 'medium' | 'high';
  userId: string;      // foreign key
  createdAt: Date;
  updatedAt: Date;
  dueDate?: Date;
}
```

### Relationships
- User (1) ←→ (N) Tasks

```text

**关键点**: 
- 数据模型直接支持 PRD 中的功能
- 考虑未来扩展性
- 定义清晰的关系

#### 4. API 设计

```markdown

## API Specification

### Authentication
All endpoints require JWT token in header:

```text
Authorization: Bearer <token>
```

### Endpoints

#### POST /api/auth/register
注册新用户

**Request Body**:

```json
{
  "email": "user@example.com",
  "password": "SecurePass123",
  "name": "John Doe"
}
```

**Response**: 201 Created

```json
{
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe"
  },
  "token": "jwt-token"
}
```

#### GET /api/tasks
获取所有任务

**Query Params**:
- `status`: filter by status
- `priority`: filter by priority

**Response**: 200 OK

```json
{
  "tasks": [...]
}
```

```text

#### 5. 项目结构

```markdown

## Project Structure

```text
my-project/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── store/
│   │   └── utils/
│   ├── package.json
│   └── tsconfig.json
├── backend/
│   ├── src/
│   │   ├── controllers/
│   │   ├── services/
│   │   ├── models/
│   │   ├── middleware/
│   │   └── routes/
│   ├── prisma/
│   │   └── schema.prisma
│   ├── package.json
│   └── tsconfig.json
├── docs/
│   ├── prd.md
│   └── architecture.md
└── README.md
```

```text

#### 6. 编码标准

```markdown

## Coding Standards

### TypeScript
- Use strict mode
- Prefer interfaces over types for object shapes
- Use const assertions for readonly objects

### Code Style
- Use 2 space indentation
- Use semicolons
- Use single quotes for strings

### Naming Conventions
- Components: PascalCase (e.g., UserProfile.tsx)
- Functions: camelCase (e.g., getUserById)
- Constants: UPPER_SNAKE_CASE (e.g., API_BASE_URL)
- Files: kebab-case (e.g., user-profile.tsx)

### Testing
- Write unit tests for all functions
- Write integration tests for API endpoints
- Use descriptive test names

```text

#### 7. 测试策略

```markdown

## Testing Strategy

### Test Levels

#### Unit Tests
- **Focus**: Individual functions and components
- **Tools**: Jest, React Testing Library
- **Coverage**: Target > 80%
- **Examples**:
  - User authentication logic
  - Task state management
  - Component rendering

#### Integration Tests
- **Focus**: API endpoints and database operations
- **Tools**: Supertest
- **Examples**:
  - POST /api/auth/register
  - GET /api/tasks
  - Complete workflows

#### E2E Tests
- **Focus**: Critical user journeys
- **Tools**: Playwright
- **Examples**:
  - User registration and login
  - Create, update, delete task
  - Filter tasks by status

```text

### 架构设计的关键原则

#### 1. 对齐 PRD

每个架构决策都应该可追溯到 PRD:

```

PRD: "支持 1000 并发用户" (NFR)
  → 架构: 选择可扩展的技术栈
  → 架构: 设计缓存策略
  → 架构: API 响应时间 < 500ms

PRD: "任务需要在截止日期前提醒用户" (FR)
  → 架构: Task 模型包含 dueDate 字段
  → 架构: 实现定时任务系统
  → 架构: 通知系统设计

```text

#### 2. 平衡复杂度

不要过度设计 (Over-engineering):

```

✅ 简单任务管理应用:
- 单体架构
- 简单的 REST API
- 直接数据库访问

❌ 微服务架构:
- 导入复杂性
- 增加运维成本
- 对于这个项目来说过度

```text

#### 3. 可扩展性和可维护性

考虑未来:

```

当前需求: 用户可以有多个任务

未来可能:
- 任务可以有标签
- 任务可以共享给其他用户
- 任务可以有子任务

架构设计:
- Task model has explicit fields for tags, sharedWith, subtasks
- 但初始实现可以只用基本字段
- 数据库 schema 设计支持扩展

```text

## 阶段四:可选 UX 规格设计

对于前端密集的应用,UX 专家 (UX Expert) 创建详细的 UI/UX 规格。

### 什么时候需要 UX 规格?

✅ **复杂的用户界面**  
✅ **多个用户角色**  
✅ **复杂的用户流程**  
✅ **使用前端 AI 工具** (Lovable, V0)  

❌ **简单的 CRUD 应用**  
❌ **后端 API 服务**  
❌ **内部工具**  

### UX 规格的内容

#### 1. UI 设计系统

```markdown

## UI Design System

### Colors
- Primary: #3B82F6 (Blue)
- Secondary: #10B981 (Green)
- Background: #F9FAFB
- Text: #111827

### Typography
- Heading: Inter, Bold
- Body: Inter, Regular
- Code: Fira Code, Mono

### Components
- Buttons, Inputs, Cards, Modals
-每個组件都有设计规格

```text

#### 2. 页面布局

```markdown

## Page Layouts

### Dashboard
Header (Logo, User Menu)
Sidebar (Navigation)
Main Content (Task List, Filters)
Footer

### Task Detail
Header (Back button, Title)
Content (Description, Metadata)
Actions (Edit, Delete, Complete)
Comments

```text

#### 3. 用户流程

```markdown

## User Flows

### Task Creation Flow

```text
Dashboard → Click "New Task" → Task Form → Submit → Back to Dashboard
```

### Task Completion Flow

```text
Task Detail → Click "Complete" → Confirm → Mark as done → Update UI
```

```text

#### 4. 交互设计

```markdown

## Interactions

### Micro-interactions
- Button hover effects
- Loading states
- Success/error feedback
- Transitions and animations

### Responsive Design
- Mobile: 320px - 480px
- Tablet: 481px - 768px
- Desktop: 769px+

```text

### 生成 AI Frontend Prompt

UX 专家可以生成用于 Lovable/V0 的 prompt:

```markdown

## AI Frontend Prompt for Lovable/V0

Create a task management dashboard with:

**Components Needed**:
- Sidebar with navigation (Home, Tasks, Settings)
- Main content area with task list
- Task cards showing: title, status, priority, due date
- Filter buttons for status and priority
- "New Task" button with modal form

**Interactions**:
- Hover effects on cards
- Smooth transitions
- Loading states
- Error handling

**Design System**:
- Primary color: Blue (#3B82F6)
- Clean, modern interface
- Rounded corners, subtle shadows
- White background with gray text

```text

## 阶段五:早期测试策略 (可选)

对于高风险项目,QA 代理可以在开发开始前提供测试架构输入。

### 什么时候需要早期测试策略?

✅ **高风险领域** (支付、安全、数据完整性)  
✅ **复杂的业务逻辑**  
✅ **多系统集成**  
✅ **监管合规要求**  

### QA 的早期输入

```markdown

## Early Test Architecture Input

### High-Risk Areas
1. **Authentication**: 安全漏洞 exploit 风险高
   - Must test: JWT token validation
   - Must test: Password hashing
   - Must test: Session management

2. **Data Integrity**: 任务丢失风险高
   - Must test: Concurrent updates
   - Must test: Database transactions
   - Must test: Rollback scenarios

### Test Strategy for High-Risk Stories
- Write integration tests before implementation
- Use test-driven development (TDD)
- Perform security audit on auth endpoints
- Load test for performance verification

```text

## 阶段六:文档验证 (Product Owner Validation)

PO (产品负责人) 运行主检查清单,确保所有文档对齐且完整。

### PO 验证流程

#### 1. 运行主检查清单

**任务**: `*master-checklist`

**检查项**:

```markdown

## PO Master Checklist

### PRD Validation
- [ ] 所有部分都已完成
- [ ] 史诗和故事覆盖所有功能需求
- [ ] 每个故事都有明确的验收标准
- [ ] 验收标准可测试
- [ ] 优先级合理 (P0, P1, P2)

### Architecture Validation
- [ ] 技术栈支持所有 NFR
- [ ] 数据模型支持所有功能需求
- [ ] API 设计覆盖所有用例
- [ ] 编码标准明确
- [ ] 测试策略清晰

### Alignment Check
- [ ] 所有 FR 都在架构中有对应设计
- [ ] 所有 NFR 都有技术解决方案
- [ ] 史诗按逻辑依赖排序
- [ ] 故事粒度合适 (1-2 hours)

### Consistency Check
- [ ] 术语一致 (User vs Customer)
- [ ] 数据模型与 API 规格匹配
- [ ] 项目结构与架构描述一致
- [ ] 技术选择无矛盾

```text

#### 2. 识别不对齐

当发现不对齐时:

```

PO: "发现不对齐: 史诗 1.3 引用了 'User Thumbnail' 字段,
     但架构中的 User 模型没有这个字段。"
     
选项:
1. 更新 User 模型添加 thumbnail 字段
2. 更新史诗 1.3 移除 thumbnail 功能
3. 将 thumbnail 移到后续史诗

```text

#### 3. 更新文档

根据检查结果更新:

1. **更新史诗和故事**: 修复遗漏或不一致
2. **更新 PRD**: 添加缺失的需求
3. **更新架构**: 添加缺失的设计
4. **重新验证**: 再次运行检查清单

### 文档对齐示例

```

✅ 对齐:
PRD FR-3: "用户可以设置任务截止日期"
  ↓
Architecture Task Model: 包含 dueDate 字段
  ↓
Epic 1.2: Story 关于任务截止日期
  ↓Dev Notes: 引用 Task Model 的 dueDate

❌ 不对齐:
PRD FR-4: "任务可以分配给多个用户"
  ↓
Architecture Task Model: userId 是单一字段
  ↓ (缺少关系设计)
Epic 没有相关故事

```text

## 关键转换点:从 Web UI 切换到 IDE

这是规划阶段最重要的决策点。

### 什么时候切换?

**切换条件**:
✅ PRD 完成  
✅ 架构完成  
✅ (可选) UX 规格完成  
✅ PO 验证通过  

### 为什么要切换?

| Web UI 优势 | IDE 优势 |
| ----------- | --------- |
| 大上下文窗口 (1M tokens) | 文件操作权限 |
| 低成本 (Gemini) | 实时项目集成 |
| 适合文档生成 | 适合代码实现 |
| 多代理协作 | 调试和测试 |

**核心原因**: 开发循环需要:
- 实时文件读写
- 项目集成
- 代码执行和测试
- 文件分片和 Story 管理

### 如何切换?

1. **复制文档到项目**:
```bash

# 从 Web UI 复制生成的文档到本地项目
docs/
  ├── prd.md
  └── architecture.md

```text

2. **安装 BMAD 到项目**:
```bash

npx bmad-method install

```text

3. **切换到 IDE 打开项目**

4. **开始文档分片**

## 文档分片

这是进入开发循环前的最后一步。

### 为什么要分片?

```

原始 PRD.md (50,000 tokens)
  ↓ (太大,难以在 Story 中引用)
  
分片后:
docs/prd/
  ├── epic-1.md (5,000 tokens)
  ├── epic-2.md (8,000 tokens)
  └── epic-3.md (6,000 tokens)

原始 architecture.md (40,000 tokens)
  ↓

分片后:
docs/architecture/
  ├── tech-stack.md (3,000 tokens)
  ├── data-models.md (5,000 tokens)
  ├── api-spec.md (8,000 tokens)
  └── project-structure.md (2,000 tokens)

```text

**好处**:
- SM 只加载相关的 epic
- Dev 只加载相关的架构部分
- 保持上下文窗口干净和专注
- 更高的上下文利用率

### 分片方法

#### 方法 1: 使用分片任务 (推荐)

```bash

# 在 IDE 中
@po *shard-doc docs/prd.md prd
@po *shard-doc docs/architecture.md architecture

```text

PO 代理会自动:
- 识别二级标题 (##) 作为分片点
- 创建对应的文件
- 生成索引文件

#### 方法 2: 使用 bmad-master

```bash

@bmad-master
"请分片 docs/prd.md 和 docs/architecture.md"

```text

#### 方法 3: 手动分片 (不推荐)

手动创建文件,复制内容,容易出错。

### 分片后的结构

```

docs/
├── prd.md (原始,保留备份)
├── architecture.md (原始,保留备份)
├── prd/
│   ├── index.md (索引)
│   ├── epic-1.md
│   ├── epic-2.md
│   └── epic-3.md
└── architecture/
    ├── index.md (索引)
    ├── tech-stack.md
    ├── data-models.md
    ├── api-spec.md
    ├── project-structure.md
    ├── coding-standards.md
    └── testing-strategy.md

```text

### 索引文件

每个分片目录都有 `index.md`:

```markdown

# PRD Index

This directory contains the sharded PRD document.

## Files

- **epic-1.md**: User Authentication and Authorization
- **epic-2.md**: Task Management Core Features
- **epic-3.md**: Task Collaboration and Sharing

## Usage

SM agent will reference these epic files when creating stories.

```text

### 验证分片

分片完成后,检查:

✅ 所有 epic 都已分片  
✅ 每个文件都有正确的内容  
✅ 索引文件正确生成  
✅ 文件命名一致  

## 规划阶段的最佳实践

### 1. 交互式优于自动化

不要急于完成,多和代理交互:

```

❌ 不好的做法:
你: "创建 PRD"
PM: [生成完整 PRD]
你: "好的" (不审查)

✅ 好的做法:
你: "创建 PRD"
PM: [生成草案]
你: "第 3 个 FR 不太对,应该关注 X 而不是 Y"
PM: "明白了,让我调整..."
你: "现在更好了,但史诗 1.1 太大,需要拆分"
PM: "好的,我拆分成 1.1.1, 1.1.2..."

```text

### 2. 保持故事粒度

每个 Story 应该可以在 1-2 小时内完成:

```

❌ 太大:
Story 1.1: 实现完整的用户认证系统
- 用户注册
- 邮件验证
- 登录
- 密码重置
- 2FA
- 社交登录

✅ 合适:
Story 1.1: 用户注册功能
Story 1.2: 邮件验证
Story 1.3: 用户登录
Story 1.4: 密码重置

```text

### 3. 明确的验收标准

每个 AC 都应该是可测试的:

```

❌ 不明确:
1. 注册功能工作正常

✅ 明确:
1. 用户可以输入有效的电子邮件和密码注册
2. 密码必须至少 8 个字符,包含大小写字母和数字
3. 注册成功后,系统发送验证邮件到用户邮箱
4. 如果电子邮件已注册,显示相应错误消息
5. 如果密码不符合要求,显示具体错误

```text

### 4. 对齐的技术选择

确保架构支持所有 PRD 需求:

```

PRD NFR: "支持 10,000 并发用户"
  ↓
架构选择:
- ✅ 使用可扩展的托管服务 (Vercel, Railway)
- ✅ 实现数据库连接池
- ✅ 添加 Redis 缓存
- ✅ 设计无状态 API

PRD FR: "用户可以在离线状态下查看任务"
  ↓
架构选择:
- ✅ 使用 PWA 技术
- ✅ 实现 Service Worker
- ✅ 本地数据同步策略

```text

### 5. 成本优化

在 Web UI (特别是 Gemini) 进行规划:

```

成本分析:
PRD 创建 (Web UI, Gemini 1.5 Pro): $5-10
架构设计 (Web UI, Gemini 1.5 Pro): $5-10
总计: $10-20

对比:
在 IDE (Claude Sonnet 4, 更贵, 更小上下文):
PRD 创建: $30-50
架构设计: $30-50
总计: $60-100

节省: 3-5x

```text

## 常见问题和解决方案

### Q1: 规划阶段需要多长时间?

**答案**: 取决于项目复杂性

- 简单项目: 2-4 小时 (快速生成 + 审查)
- 中等项目: 4-8 小时 (更多交互)
- 复杂项目: 1-2 天 (完整分析 + 深入设计)

**关键**: 花时间在规划,节省 10x 在开发

### Q2: 可以跳过某些步骤吗?

**可以跳过**:
- 分析阶段 (如果需求明确)
- UX 规格 (如果是后端项目)
- 早期测试策略 (如果风险低)

**不能跳过**:
- PRD 创建
- 架构设计
- PO 验证
- 文档分片

### Q3: PRD 创建过程中需求变化了怎么办?

```

你: "等等,我想到一个新功能..."
PM: "好的,我们可以..."
  选项 1: 添加到后续史诗
  选项 2: 插入到当前史诗
  选项 3: 记录为潜在需求,稍后评估

PM: "你想如何处理这个新需求?"

```text

**原则**: 变化是正常的,及时调整,保持文档一致性

### Q4: 架构师和我的技术偏好不一致怎么办?

```

架构师: "我建议使用 GraphQL 好于 REST"
你: "但我更喜欢 REST,因为..." (来自 technical-preferences.md)
架构师: "明白了。你偏好 REST 的原因是..."
  - 更简单学习曲线
  - 更好的工具支持
  - 我之前的团队使用过
架构师: "好的,我会使用 REST,但我会添加...",
  以处理你可能将来需要的 GraphQL 用例

```text

**原则**: 你的偏好优先,但架构师可以提供专业建议

### Q5: 什么时候知道规划完成了?

**完成的标志**:

1. ✅ PO 主检查清单全部通过
2. ✅ 所有 FR 都有对应的架构设计
3. ✅ 所有 NFR 都有技术解决方案
4. ✅ 史诗按依赖顺序排列
5. ✅ 每个故事都有明确的验收标准
6. ✅ 文档分片完成

## 规划阶段的交付物

在规划阶段结束时,你应该有:

```

docs/
├── prd.md (完整的产品需求文档)
├── architecture.md (完整的技术架构文档)
├── prd/ (分片的 PRD)
│   ├── index.md
│   ├── epic-1.md
│   ├── epic-2.md
│   └── ...
└── architecture/ (分片的架构)
    ├── index.md
    ├── tech-stack.md
    ├── data-models.md
    ├── api-spec.md
    ├── project-structure.md
    ├── coding-standards.md
    └── testing-strategy.md

```text

**这些文档是开发阶段的基础**:
- SM 从 epic 文件创建 Story
- Dev 从架构文件提取技术上下文
- 所有代理遵循编码标准和测试策略

## 总结

规划阶段是 BMAD-METHOD 成功的基础。通过:

1. **专业化的代理团队**: 每个代理专注于自己的领域
2. **结构化的工作流**: 清晰的步骤和转换点
3. **高质量的文档**: 完整、一致、可测试
4. **强制性验证**: PO 检查清单确保对齐
5. **智能分片**: 优化开发阶段的上下文管理

你创造了一个坚实的基础,让开发阶段可以高效、高质量地执行。

**投资 2-8 小时在规划,节省 10-20 小时在开发。**

这就是 BMAD-METHOD 的威力。