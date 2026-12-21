# 开发循环深度解析

> [消化层首页](../README.md) · 所属层：patterns

## 开发循环概述

开发循环是 BMAD-METHOD 的执行阶段,将规划阶段创建的文档转化为可工作的代码。这个循环在 IDE 环境中执行,通过 SM、Dev 和 QA 三个代理的协作,逐步实现每个 Story。

### 核心价值

✅ **上下文工程化**: SM 提取完整上下文,Dev 无需搜索  
✅ **清晰交接**: 每个代理专注于自己的工作  
✅ **质量保证**: QA 提供评审和重构  
✅ **可追踪**: 每个状态变更都有明确原因  

### 完整开发循环图

```mermaid
graph TD
    A["开始: 文档分片完成"] --> B["SM: 检查前一个 Story 的开发笔记"]
    B --> B2["SM: 从分片 Epic 和架构起草下一个 Story"]
    B2 --> S{"高风险 Story?"}
    S -->|是| T["QA: 对起草 Story 的 *risk 和 *design"]
    S -->|否| B3
    T --> U["创建测试策略和风险分析"]
    U --> B3{"PO: 验证 Story 草案?"}
    B3 -->|请求验证| B4["PO: 根据文档验证 Story"]
    B3 -->|跳过验证| C{"用户批准"}
    B4 --> C
    C -->|批准| D["Dev: 顺序执行任务"]
    C -->|需要修改| B2
    D --> E["Dev: 实现任务 + 测试"]
    E --> V{"中途 QA 检查?"}
    V -->|是| W["QA: *trace 或 *nfr 进行早期验证"]
    V -->|否| F
    W --> X["Dev: 解决覆盖率和 NFR 缺失"]
    X --> F["Dev: 运行所有验证"]
    F --> G["Dev: 标记为等待审查 + 添加笔记"]
    G --> H{"用户验证"}
    H -->|请求 QA 审查| I["QA: 架构评审 + 质量门控"]
    H -->|不通过 QA|M["重要: 验证所有回归测试和 Lint 都通过"]
    I --> J["QA: 架构分析 + 主动重构"]
    J --> L{"QA 决定"}
    L -->|需要 Dev 工作| D
    L -->|批准| M
    H -->|需要修复| D
    M --> N["重要: 在继续前提交你的更改!"]
    N --> Y{"需要更新门控?"}
    Y -->|是| Z["QA: *gate 更新状态"]
    Y -->|否| K
    Z --> K["标记 Story 为完成"]
    K --> B

    style A fill:#f5f5f5,color:#000
    style B fill:#e8f5e9,color:#000
    style B2 fill:#e8f5e9,color:#000
    style S fill:#e3f2fd,color:#000
    style T fill:#ffd54f,color:#000
    style U fill:#ffd54f,color:#000
    style B3 fill:#e3f2fd,color:#000
    style B4 fill:#fce4ec,color:#000
    style C fill:#e3f2fd,color:#000
    style D fill:#e3f2fd,color:#000
    style E fill:#e3f2fd,color:#000
    style V fill:#e3f2fd,color:#000
    style W fill:#ffd54f,color:#000
    style X fill:#e3f2fd,color:#000
    style F fill:#e3f2fd,color:#000
    style G fill:#e3f2fd,color:#000
    style H fill:#e3f2fd,color:#000
    style I fill:#f9ab00,color:#fff
    style J fill:#ffd54f,color:#000
    style K fill:#34a853,color:#fff
    style L fill:#e3f2fd,color:#000
    style M fill:#ff5722,color:#fff
    style N fill:#d32f2f,color:#fff
    style Y fill:#e3f2fd,color:#000
    style Z fill:#ffd54f,color:#000
```

## 步骤 1:SM 创建 Story (Story Creation)

### SM 的角色

SM (Scrum Master) 是上下文提取工程师,负责:

- 从分片的 PRD 和架构中提取完整上下文
- 创建详细的、可执行的 Story 文件
- 确保所有技术信息都有源引用
- 生成明确的任务和子任务列表

### SM 工作流程

#### 1.1 检查前一个 Story 的开发笔记

```markdown
SM: "检查上一个 Story 的完成状态..."

[加载 docs/stories/1.1.complete.story.md]

SM: "从前一个 Story 学到的教训:
1. User 模型的 createdAt 字段需要在创建时自动设置
2. 密码哈希使用 bcrypt,rounds = 10
3. 需要在注册表单中添加密码确认字段

这些教训将应用到当前 Story 中。"
```

**为什么重要?**
- 避免重复错误
- 保持一致性
- 学习项目特定模式

#### 1.2 识别下一个故事

SM 检查:

```yaml
# 从 core-config.yaml
devStoryLocation: docs/stories/
prdSharded: true
prdShardedLocation: docs/prd/
epicFilePattern: "epic-{n}*.md"

# 检查现有故事
docs/stories/1.1.story.md - Status: Done ✅
docs/stories/1.2.story.md - 不存在

# 确定下一个故事: 1.2
```

**决策逻辑**:
- 如果最高序号的故事状态是 Done → 创建下一个序号
- 如果状态是 InProgress 或 Review → 提示用户
- 如果 Epic 完成 → 询问用户是否进入下一个 Epic

#### 1.3 加载 Epic 和需求

```markdown
SM: "加载 Epic 1: 用户认证..."

[加载 docs/prd/epic-1.md]

Epic 1: 用户认证和授权
描述: 实现用户注册、登录、密码重置等功能

#### Story 1.2: 邮件验证功能
**Statement**: 作为新用户,我想要通过点击邮件中的验证链接来激活我的账户,以便确保提供的电子邮件地址有效。

**Acceptance Criteria**:
1. 用户注册后,系统发送包含验证链接的电子邮件
2. 验证链接在 24 小时内有效
3. 用户点击验证链接后,账户状态从 'pending' 变为 'active'
4. 验证链接只能使用一次
5. 如果链接过期,用户可以请求新的验证邮件

**Priority**: P0
```

#### 1.4 加载相关架构文档

SM 根据 Story 类型决定加载哪些架构文档:

```yaml
# 对于前后端 Story
architectureReadOrder:
  always:
    - tech-stack.md
    - unified-project-structure.md
    - coding-standards.md
    - testing-strategy.md
  backend:
    - data-models.md
    - database-schema.md
    - backend-architecture.md
    - rest-api-spec.md
  frontend:
    - frontend-architecture.md
    - components.md
    - core-workflows.md
```

**对于邮件验证 Story (Full Stack)**:
- 加载 all 项目
- 加载 backend 项目 (API 端点)
- 加载 frontend 项目 (验证页面)

#### 1.5 提取技术上下文

SM 从架构文档中提取**仅相关的**信息:

```markdown
## Dev Notes

### 前一个 Story 的教训
[来自 1.1.complete.story.md]
- User 模型自动设置 createdAt/updatedAt
- 使用 bcrypt 进行密码哈希,rounds = 10

### 数据模型
[Source: docs/architecture/data-models.md#User]

User 模型包含:
```typescript

interface User {
  id: string;          // UUID
  email: string;       // unique, required
  password: string;    // hashed
  name: string;        // required
  status: 'pending' | 'active';  // 需要用于验证状态
  verificationToken?: string;   // 验证令牌
  verificationExpiresAt?: Date; // 过期时间
  createdAt: Date;
  updatedAt: Date;
}

```text

注意: 注意架构中已经有 verificationToken 和 verificationExpiresAt 字段
```

```markdown
### API 规格
[Source: docs/architecture/rest-api-spec.md#Authentication]

#### POST /api/auth/verify-email
验证电子邮件

**Request Query Params**:
- `token`: 验证令牌 (UUID)

**Request Body**: (空)

**Response**: 200 OK
```json

{
  "message": "Email verified successfully",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "status": "active"
  }
}

```text

**Error Responses**:
- 400 Bad Request: Invalid token
- 404 Not Found: User not found
- 410 Gone: Token expired

[Source: docs/architecture/rest-api-spec.md#Authentication]

#### POST /api/auth/resend-verification
重新发送验证邮件

**Request Body**:
```json

{
  "email": "user@example.com"
}

```text

**Response**: 200 OK
```json

{
  "message": "Verification email resent"
}

```text
```

```markdown
### 组件规格
[Source: docs/architecture/components.md#Auth]

#### VerificationPage
用户访问的验证页面

**Props**:
```typescript

interface VerificationPageProps {
  token?: string;  // URL 中的验证令牌
}

```text

**State**:
```typescript

interface VerificationPageState {
  status: 'loading' | 'success' | 'error';
  message: string;
}

```text

**Behavior**:
- 自动调用 /api/auth/verify-email API
- 根据 token 参数显示成功/错误消息
- 提供重新发送邮件的链接
```

```markdown
### 文件位置
[Source: docs/architecture/unified-project-structure.md]

Backend:
- `backend/src/routes/auth.ts` - 添加验证相关的路由
- `backend/src/services/email.ts` - 邮件发送服务
- `backend/src/controllers/auth.ts` - 添加验证控制器方法

Frontend:
- `frontend/src/pages/VerificationPage.tsx` - 验证页面
- `frontend/src/components/ResendVerificationForm.tsx` - 重新发送表单

### 测试要求
[Source: docs/architecture/testing-strategy.md#UnitTests]

Unit tests needed:
- Email service: token generation, expiration validation
- Token validation logic
- User status update logic

[Source: docs/architecture/testing-strategy.md#IntegrationTests]

Integration tests needed:
- POST /api/auth/verify-email (valid token)
- POST /api/auth/verify-email (invalid token)
- POST /api/auth/verify-email (expired token)
- POST /api/auth/resend-verification

### 技术约束
[Source: docs/architecture/tech-stack.md]

邮件服务: 使用 Resend (来自 technical-preferences.md)
Token 格式: UUID v4
Token 有效期: 24 小时
```

**关键原则**:
- ✅ 只提取,不发明
- ✅ 每个细节都引用源文档
- ✅ 按类别组织
- ❌ 不添加架构中没有的信息

#### 1.6 生成任务列表

SM 根据验收标准生成详细任务:

```markdown
## Tasks / Subtasks

### Task 1: 实现邮件服务 (AC: 1)
- [ ] 1.1 安装 Resend SDK
- [ ] 1.2 创建 email service 文件
- [ ] 1.3 实现 sendVerificationEmail 函数
- [ ] 1.4 创建验证邮件模板
- [ ] 1.5 为 email service 编写单元测试

### Task 2: 更新用户注册逻辑 (AC: 1)
- [ ] 2.1 修改注册 endpoint 生成 verificationToken
- [ ] 2.2 设置 verificationExpiresAt 为当前时间 + 24h
- [ ] 2.3 调用 email service 发送验证邮件
- [ ] 2.4 编写集成测试验证邮件发送

### Task 3: 实现验证端点 (AC: 2, 3, 4)
- [ ] 3.1 创建 POST /api/auth/verify-email 路由
- [ ] 3.2 实现 token 验证逻辑
- [ ] 3.3 检查 token 过期 (AC: 2)
- [ ] 3.4 更新用户状态为 'active' (AC: 3)
- [ ] 3.5 使 token 无效 (AC: 4)
- [ ] 3.6 处理错误情况 (invalid/expired token)
- [ ] 3.7 编写集成测试

### Task 4: 实现重新发送端点 (AC: 5)
- [ ] 4.1 创建 POST /api/auth/resend-verification 路由
- [ ] 4.2 查找用户并验证状态
- [ ] 4.3 生成新 token
- [ ] 4.4 发送新验证邮件
- [ ] 4.5 编写集成测试

### Task 5: 创建前端验证页面 (AC: 3)
- [ ] 5.1 创建 VerificationPage 组件
- [ ] 5.2 实现自动调用验证 API
- [ ] 5.3 显示成功/错误消息
- [ ] 5.4 添加重新发送邮件链接
- [ ] 5.5 编写组件测试
```

**每个任务都**:
- 链接到验收标准
- 明确且可执行
- 包含测试作为子任务
- 引用相关架构文档

#### 1.7 执行 Story 草案检查清单

```markdown
SM: "执行 story-draft-checklist..."

[运行 execute-checklist task]

检查清单结果:
✅ Story 陈述清晰明确
✅ 验收标准完整且可测试
✅ Dev Notes 包含所有相关架构上下文
✅ 每个 Dev Notes 项目都引用源文档
✅ Tasks/Subtasks 详细且明确
✅ 每个任务链接到验收标准
✅ 包含测试要求
✅ 文件位置符合项目结构
✅ 无编造的技术细节
✅ 前一个故事的教训已考虑

所有检查通过! ✅
```

#### 1.8 保存 Story 文件

```markdown
[创建文件: docs/stories/1.2.story.md]

Status: Draft
Epic: 1.2
Title: 邮件验证功能
[完整内容...]

SM: "Story 草案已创建在 docs/stories/1.2.story.md"
SM: "Status: Draft"
SM: "请审查并批准以开始开发"
```

### 可选步骤:高风险 Story 的 QA 分析

对于高风险的 Story,建议在开发前进行 QA 分析:

```markdown
你: "这个 Story 是高风险,包含邮件验证逻辑"
QA: "执行风险分析..."

[risk-profile task]

风险分析结果:
1. **安全风险**: 高 (9/15)
   - Token 枚举攻击
   - 邮件链接劫持
   - 建议: 使用 HMAC 签名 token

2. **数据完整性风险**: 中 (6/15)
   - 重复验证可能更新状态错误
   - 建议: 添加事务保护

3. **运营风险**: 低 (3/15)
   - 邮件服务可能失败
   - 建议: 添加重试机制和降级处理

QA: "建议在开发前:
1. 修改 token 策略,使用 HMAC
2. 添加数据库事务
3. 实现邮件服务降级"
```

### 可选步骤:PO 验证

如果需要,可以让 PO 验证 Story 草案:

```markdown
PO: "运行 validate-next-story task..."

[validate-next-story task]

验证结果:
✅ 所有验收标准可追溯到 PRD FR
✅ 架构上下文完整且准确
✅ 任务划分合理
✅ 无遗漏的需求

Story 草案验证通过 ✅
```

## 步骤 2:用户批准

```markdown
SM: "Story 1.2 已准备就绪"
SM: "请审查以下内容:
1. Story 陈述和验收标准
2. Dev Notes 中的技术上下文
3. Tasks/Subtasks 列表
4. 检查清单结果"

你: [审查 Story 内容]

你: "看起来不错,但我注意到验收标准 2 说'24小时内',但架构文档没有明确说明时间长度。"

SM: "好问题。dev-notes 中的'技术约束'部分引用了'24小时',这来自'架构文档'。让我确认源文档..."

SM: "实际上,这个需求来自 PRD 的 NFR 部分而非架构文档。架构文档应该添加这个约束。"

选项:
1. 现在更新架构文档
2. 在 Dev Notes 中明确说明这是 PRD NFR

你: "选项 2,保持当前状态,在 Dev Notes 中标明来源"

SM: "已更新 Dev Notes,添加来源引用到 PRD NFR"

你: "批准 Story,开始开发"
```

**状态更新**: Draft → Approved

## 步骤 3:Dev 实现 (Implementation)

### Dev 的角色

Dev (Developer) 是代码实现专家,负责:

- 顺序执行任务和子任务
- 编写实现代码和测试
- 维护文件变更列表
- 标记任务完成

### Dev 工作流程

#### 3.1 开始新对话 (关键!)

```text
[打开新对话]
[选择强大的模型,如 Claude Sonnet 4]
@dev
```

**为什么新对话?**
- 干净的上下文窗口
- 专注于当前任务
- 避免质量衰减

#### 3.2 加载 Story 文件

```markdown
你: "实现 Story 1.2: 邮件验证功能"
[粘贴 Story 文件内容]

Dev: "收到。我将按照任务列表顺序实现:
1. 实现邮件服务
2. 更新用户注册逻辑
3. 实现验证端点
4. 实现重新发送端点
5. 创建前端验证页面"
```

**为什么粘贴 Story 文件?**
- 节省 Dev 查找时间
- 确保 Dev 使用正确的版本
- 更高的上下文利用率

#### 3.3 顺序执行任务

Dev 按照任务列表逐个执行:

```markdown
### Task 1: 实现邮件服务

Dev: "开始 Task 1.1: 安装 Resend SDK"

[执行: npm install @resend/node]

Dev: "创 task 1.2: 创建 email service 文件"

[创建: backend/src/services/email.ts]
```typescript

import { Resend } from '@resend/node';

const resend = new Resend(process.env.RESEND_API_KEY);

export interface EmailOptions {
  to: string;
  subject: string;
  html: string;
}

export async function sendEmail({ to, subject, html }: EmailOptions): Promise<void> {
  try {
    // Implementation continues...

```text

Dev: "Task 1.2 完成 ✅"
Dev: "创 task 1.3: 实现 sendVerificationEmail 函数"

[实现 sendVerificationEmail 函数]

Dev: "Task 1.3 完成 ✅"
Dev: "创 task 1.4: 创建验证邮件模板"

[创建 email template]
```

#### 3.4 编写测试

每个功能都有对应的测试:

```markdown
Dev: "创 task 1.5: 为 email service 编写单元测试"

[创建: backend/src/services/__tests__/email.test.ts]
```typescript

import { sendVerificationEmail } from '../email';
import { v4 as uuidv4 } from 'uuid';

describe('Email Service', () => {
  it('should send verification email with correct token', async () => {
    const token = uuidv4();
    const email = 'user@example.com';
    
    await sendVerificationEmail(email, token);
    
    // Mock verify the email was sent correctly
    expect(resend.emails.send).toHaveBeenCalledWith({
      to: email,
      subject: 'Verify your email',
      html: expect.stringContaining(token),
    });
  });
});

```text

Dev: "Task 1.5 完成 ✅"
Dev: "Task 1 完成 ✅"
```

#### 3.5 维护文件变更列表

Dev 跟踪所有文件变更:

```markdown
### File List

**Created:**
- backend/src/services/email.ts
- backend/src/services/__tests__/email.test.ts
- backend/src/services/email-templates/verification.html

**Modified:**
- backend/package.json (added dependency)
- backend/src/controllers/auth.ts (will modify in Task 2)

**Next:**
- backend/src/routes/auth.ts (will modify in Task 3)
- frontend/src/pages/VerificationPage.tsx (will create in Task 5)
```

#### 3.6 完成所有任务

Dev 按顺序完成所有任务,标记每项:

```markdown
### Task 1: ✅ 完成
### Task 2: ✅ 完成
### Task 3: ✅ 完成
### Task 4: ✅ 完成
### Task 5: ✅ 完成

**所有任务完成!**
```

#### 3.7 运行验证

```markdown
Dev: "运行所有测试..."

npm test
```

```text
PASS  backend/src/services/__tests__/email.test.ts
PASS  backend/src/controllers/__tests__/auth.test.ts
PASS  backend/src/routes/__tests__/auth.test.ts

Test Suites: 3 passed, 3 total
Tests:       24 passed, 24 total
```

```markdown
Dev: "运行 linting..."

npm run lint
```

```text
✅ No linting errors
```

```markdown
Dev: "运行 type checking..."

npm run type-check
```

```text
✅ No type errors
```

#### 3.8 标记为等待审查

Dev 添加完成笔记到 Story 文件:

```markdown
## Dev Agent Record

### Completion Notes
- 所有任务已按顺序完成
- 所有测试通过 (24/24)
- Linting 和类型检查通过
- 使用了 Resend 发送邮件
- 实现了 token 过期检查

### Files Changed
- Created: backend/src/services/email.ts
- Created: backend/src/services/__tests__/email.test.ts
- Created: backend/src/services/email-templates/verification.html
- Modified: backend/src/controllers/auth.ts
- Modified: backend/src/routes/auth.ts
- Created: backend/src/routes/__tests__/auth.test.ts
- Created: frontend/src/pages/VerificationPage.tsx
- Created: frontend/src/pages/__tests__/VerificationPage.test.ts

### Technical Decisions
- 使用 UUID v4 作为 token 格式
- Token 有效期设置为 24 小时
- 使用 Resend 作为邮件服务
- 邮件模板使用简单的 HTML
- 前端页面使用 URL 参数传递 token

### Challenges Encountered
1. **Challenge**: Resend API 配置问题
   - **Solution**: 确保 RESEND_API_KEY 在 .env 文件中设置
   
2. **Challenge**: Token URL 编码问题
   - **Solution**: 使用 encodeURIComponent() 处理 token

### Lessons Learned
- 需要为邮件服务添加 mock 用于测试
- Token 过期时间应该可配置
- 考虑添加邮件发送失败的重试逻辑

**Status**: Review ✅
```

**状态更新**: Approved → InProgress → Review

## 步骤 4:用户验证

```markdown
你: [查看 Dev 的完成记录]

你: "看起来不错,但我想确认一个细节: token 是真的 24 小时吗?"

Dev: "让我检查代码..."

[查看 implementation]

Dev: "是的,代码中使用了:
```typescript

const expirationHours = 24;
const expiresAt = new Date(Date.now() + expirationHours * 60 * 60 * 1000);

```text

这确保 token 在正好 24 小时后过期。"

你: "很好,请求 QA 审查"
```

**或者,对于简单的 Story**:

```markdown
你: [查看测试结果和代码]
你: "看起来一切正常,批准通过,跳过 QA 审查"
```

**跳过 QA 的条件**:
- ✅ 所有测试通过
- ✅ Linting 和类型检查通过
- ✅ 代码实现符合设计
- ✅ Story 复杂度低
- ✅ 没有安全或性能考虑

## 步骤 5:QA 评审 (可选但推荐)

### QA 的角色

QA (Quality Assurance) 是测试架构师,提供:

- 代码质量评审
- 主动重构和改进
- 架构分析和建议
- 质量门控决策

### QA 工作流程

#### 5.1 开始新对话 (关键!)

```text
[打开新对话]
[选择强大的模型]
@qa
```

#### 5.2 执行 review-story 任务

```markdown
你: "Review Story 1.2: 邮件验证功能"
[粘贴 Story 文件内容,包括 Dev Notes 和完成记录]

QA: "开始 review-story 任务..."
QA: "我将:
1. 分析架构对齐
2. 审查测试覆盖
3. 检查代码质量
4. 执行主动重构
5. 提供质量门控决策"
```

#### 5.3 需求追踪

QA 确保每个验收标准都有对应的测试:

```markdown
QA: "分析需求追踪..."

AC 1: "用户注册后,系统发送包含验证链接的电子邮件"
  → ✅ Test: POST /api/auth/register 发送邮件
  → ✅ Test: 邮件内容包含正确的 token
  → ✅ Test: 邮件发送失败的处理

AC 2: "验证链接在 24 小时内有效"
  → ✅ Test: token 过期验证
  → ✅ Test: 过期 token 返回 410 Gone

AC 3: "用户点击验证链接后,账户状态从 'pending' 变为 'active'"
  → ✅ Test: 验证成功后状态更新
  → ✅ Test: 用户数据包含正确的 status

AC 4: "验证链接只能使用一次"
  → ✅ Test: 重复使用 token 返回错误
  → ✅ Test: token 使用后被清除

AC 5: "如果链接过期,用户可以请求新的验证邮件"
  → ✅ Test: POST /api/auth/resend-verification
  → ✅ Test: 重新发送后生成新 token

**需求追踪结果**: 5/5 ACs 有测试覆盖 ✅
```

#### 5.4 测试级别分析

QA 分析测试级别是否合适:

```markdown
QA: "分析测试级别..."

Unit Tests (15 测试):
- email service functions: ✅ 适当的单元测试
- token validation logic: ✅ 适当的单元测试
- user status update: ✅ 适当的单元测试

Integration Tests (9 测试):
- POST /api/auth/register: ✅ 适当的集成测试
- POST /api/auth/verify-email: ✅ 适当的集成测试
- POST /api/auth/resend-verification: ✅ 适当的集成测试

E2E Tests (0 测试):
- 需要吗? ❌ 这是一个后端功能,不需要 E2E

**测试级别评估**: 合适 ✅
```

#### 5.5 覆盖率评估

```markdown
QA: "检查测试覆盖率..."

npm run test:coverage
```

```text
File                        | % Stmts | % Branch | % Funcs | % Lines |
----------------------------|---------|----------|---------|---------|
All files                   |   94.23 |    89.58 |   93.75 |   95.12 |
 backend/src/controllers/   |   93.75 |    90.00 |  100.00 |   95.00 |
  auth.ts                   |   93.75 |    90.00 |  100.00 |   95.00 |
 backend/src/services/      |   95.00 |    88.88 |   93.75 |   96.15 |
  email.ts                  |   95.00 |    88.88 |   93.75 |   96.15 |
```

**覆盖率评估**: 94% 覆盖率,超过 80% 目标 ✅

#### 5.6 主动重构

QA 的独特能力:可以直接重构代码:

```markdown
QA: "发现可以改进的地方..."

1. **Email Service 添加重试逻辑**
   - 当前: 邮件发送失败直接抛出错误
   - 改进: 添加 3 次重试,使用指数退避

[重构 backend/src/services/email.ts]
```typescript

export async function sendEmailWithRetry(
  options: EmailOptions,
  maxRetries = 3
): Promise<void> {
  let lastError: Error;
  
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      await sendEmail(options);
      return;
    } catch (error) {
      lastError = error as Error;
      if (attempt < maxRetries - 1) {
        // Exponential backoff
        const delay = Math.pow(2, attempt) * 1000;
        await new Promise(resolve => setTimeout(resolve, delay));
      }
    }
  }
  
  throw lastError!;
}

```text

2. **Token 生成使用环境变量**
   - 当前: 硬编码 24 小时
   - 改进: 使用环境变量 VERIFY_EMAIL_EXPIRATION_HOURS

[重构代码使用 process.env.VERIFY_EMAIL_EXPIRATION_HOURS]

3. **添加 JSDoc 注释**
   - 为关键函数添加文档注释
```

**为什么主动重构?**
- 提高 code quality
- 传递最佳实践
- 保持代码一致性

#### 5.7 质量门控决策

QA 提供正式的质量门控:

```markdown
## QA Results

### Architecture Analysis
- ✅ 数据模型对齐
- ✅ API 规格对齐
- ✅ 编码标准对齐

### Test Coverage
- ✅ 所有 ACs 有测试
- ✅ 测试级别适当
- ✅ 覆盖率: 94%

### Code Quality
- ✅ Linting 通过
- ✅ 类型检查通过
- ✅ 主动重构完成

### Security Considerations
- ⚠️ Token 使用 UUID,建议考虑 HMAC 签名
- ⚠️ 验证链接用 HTTP,生产环境应该用 HTTPS

### Performance Considerations
- ✅ 无性能问题
- ✅ 数据库查询已优化

### Quality Gate Decision: PASS ✅

所有 P0 准则已满足:
- ✅ 功能完整 (所有 ACs 实现)
- ✅ 测试覆盖 (94%,超过 80% 目标)
- ✅ 无阻塞问题

### Recommendations
1. 未来考虑使用 JWT 或 HMAC 签名 token 提高安全性
2. 添加日志记录便于调试
3. 考虑实现邮件模板系统便于管理

### Files Refactored by QA
- backend/src/services/email.ts (添加重试逻辑)
- backend/src/services/__tests__/email.test.ts (添加重试测试)
- backend/.env.example (添加 VERIFY_EMAIL_EXPIRATION_HOURS)
```

**状态更新**: Review → Done

## 步骤 6:提交更改 (关键!)

在开始下一个 Story 之前,**必须**提交更改:

```bash
git add .
git commit -m "feat(1.2): implement email verification

- Add email service with Resend
- Implement verification endpoint
- Add frontend verification page
- Add comprehensive tests (94% coverage)
- Add retry logic for email sending

Resolves: Story 1.2"
git push
```

**为什么必须提交?**
- 保持 Git 历史清晰
- 方便回滚
- 支持持续集成
- 避免下一个 Story 的上下文污染

## 步骤 7:重复循环

完成一个 Story 后,循环继续:

```markdown
[新对话]
@sm

SM: "准备下一个 Story..."

[检查 1.2 状态: Done ✅]
[确定下一个 Story: 1.3]

SM: "创建 Story 1.3: 用户密码重置功能..."
```

循环继续,直到当前 Epic 的所有 Story 完成。

## 可选:中途 QA 检查

对于复杂的 Story,可以在开发过程中进行 QA 检查:

```markdown
Dev: "已完成 Task 3,Progress: 60%"

你: "让我请求 QA 检查..."

[新对话]
@qa
@qa *trace docs/stories/1.3.story.md

QA: "执行需求追踪..."

QA: "发现测试覆盖缺口:
- 缺少密码历史检查的测试
- 缺少重置链接只能使用一次的测试

建议:
1. 添加这些测试
2. 继续开发"
```

**何时使用中途检查?**
- Story 很复杂 (8+ tasks)
- 有高风险功能
- 不确定测试覆盖

## 可选:中途 NFR 检查

```markdown
你: "检查性能和安全性..."

[新对话]
@qa
@qa *nfr docs/stories/1.3.story.md

QA: "执行 NFR 评估..."

NFR 结果:
✅ Security: 密码使用 bcrypt,rounds = 10 ✅
✅ Performance: 无性能问题 ✅
⚠️ Reliability: 建议添加限流防止暴力破解

建议:
- 实现 rate limiting
- 添加账户锁定机制
```

## 常见问题和解决方案

### Q1: Story 太大怎么办?

```text
你: "Story 1.5 太大,有15个任务,预计需要4小时"
SM: "建议拆分为:
- Story 1.5.1: 核心功能 (8 tasks,2小时)
- Story 1.5.2: 高级功能 (7 tasks,2小时)

这样可以保持每次迭代的时间合理。"

你: "好的,拆分"
SM: "更新 Epic 和 Story 结构..."
```

### Q2: 发现之前 Story 有问题怎么办?

```text
你: "发现 Story 1.1 的密码哈希 rounds 应该是 12 不是 10"
Dev: "我可以修复,但..."

选项:
1. 立即修复 1.1,再继续当前 Story
2. 在 Dev Notes 中记录,后续修复
3. 创建一个新的修复 Story

推荐: 选项 3,创建 Story 1.1-fix,在合适的时机修复
```

### Q3: QA 发现阻塞问题怎么办?

```markdown
QA: "Quality Gate Decision: FAIL ❌"

阻塞问题:
- 安全漏洞: Token 使用 UUID 可猜测
- 缺少 P0 测试: 密码强度验证

选项:
1. Dev 修复这些问题
2. 创建修复 Story
3. 忽略不修复 (不推荐)

你: "选项 1,让 Dev 修复"

[返回 Dev 代理]
Dev: "修复 QA 发现的问题..."
[重新实现]
[重新测试]
```

### Q4: 架构文档不完整怎么办?

```markdown
SM: "从架构文档提取上下文时,找不到邮箱验证的实现细节"

选项:
1. 使用 Dev Notes 说明"架构文档缺失"
2. 假设标准实现方式
3. 更新架构文档

推荐: 选项 1 和 3
- 在 Dev Notes 中明确说明缺失
- 建议用户先更新架构文档

你: "好的,先更新架构文档[更新架构]"
SM: "现在可以从架构文档提取完整信息 ✅"
```

### Q5: 可以跳过 QA 审查吗?

```text
简单 Story (4e6 tasks,极简功能):
- ✅ 可以跳过 QA
- 条件: 所有测试通过,linting 通过

复杂 Story (8+ tasks,高风险功能):
- ❌ 不建议跳过
- 建议: 始终进行 QA 审查

标准: 如果你不确定-> 进行 QA 审查
```

## 开发循环的最佳实践

### 1. 新对话,新代理,新开始

```text
❌ 不好的做法:
对话 1: SM 创建 Story 1.1
对话 1 (继续): Dev 实现 Story 1.1
对话 1 (继续): QA 评审 Story 1.1
对话 1 (继续): SM 创建 Story 1.2

✅ 好的做法:
对话 1: SM 创建 Story 1.1 → 完成,关闭
对话 2: Dev 实现 Story 1.1 → 完成,关闭
对话 3: QA 评审 Story 1.1 → 完成,关闭
对话 4: SM 创建 Story 1.2 → 完成,关闭
```

### 2. 粘贴 Story 文件

```text
你: "实现这个 Story"
[不粘贴 Story]

Dev: "让我查找 Story 文件..."
[花费时间搜索]
[可能找到错误的文件]

✅ 好的做法:
你: "实现 Story 1.2"
[粘贴完整的 Story 文件内容]

Dev: "收到,开始实现..."
[立即开始]
```

### 3. 审查,不要盲目批准

```text
你: [快速浏览 Story]
你: "批准" ❌

✅ 好的做法:
你: [仔细审查每个部分]
你: "发现一个问题: 验收标准 2 不明确"
SM: "让我改进..."
你: [修订后重新审查]
you: "现在批准" ✅
```

### 4. 总是运行测试

```text
Dev: "代码写完了"
[不运行测试]
标记为完成 ❌

✅ 好的做法:
Dev: "代码写完了"
npm test → ✅ 通过
npm run lint → ✅ 通过
npm run type-check → ✅ 通过
标记为 Review ✅
```

### 5. 总是提交更改

```text
[完成 Story 1.1]
[不提交]
开始 Story 1.2 ❌

✅ 好的做法:
[完成 Story 1.1]
git add .
git commit -m "feat(1.1): ..."
开始 Story 1.2 ✅
```

## 开发循环的威力

通过这个结构化的循环,BMAD 实现:

### 1. 零上下文丢失

- SM 提取所有相关上下文到 Dev Notes
- Dev 不需要搜索,直接使用
- 所有信息都有引用来源

### 2. 一致的质量标准

- 每个 Story 都有检查清单
- 代码通过 linting 和类型检查
- QA 提供统一的质量门控

### 3. 可追踪的进度

- Story 状态清晰 (Draft → Approved → InProgress → Review → Done)
- 每个任务都有明确的完成标记
- Git commit 历史清晰

### 4. 持续学习

- Dev 从每个 Story 记录教训
- QA 提供重构和建议
- 知识在项目间积累

### 5. 高效的开发速度

- 一次一个 Story,专注
- 每个任务明确且可执行
- 减少上下文切换

## 总结

开发循环是 BMAD-METHOD 的核心执行引擎,通过:

1. **SM 上下文工程化**: 提取完整技术上下文
2. **Dev 专业实现**: 顺序执行,严格测试
3. **QA 质量保证**: 评审、重构、门控
4. **清晰的状态管理**: 跟踪每个 Story 的进度
5. **强制性提交**: 保持 Git 历史清晰

确保每个功能都以高质量,可追溯的方式实现。

**一个 Story,一个对话,一次提交。**