# Brownfield 开发模式

> [消化层首页](../README.md) · 所属层：patterns

## Brownfield 概述

Brownfield 指的是对现有项目进行增强、重构或添加新功能,而不是从零开始(Greenfield)。BMAD-METHOD 特别重视 Brownfield 开发,因为它更常见且挑战更大。

### 核心挑战

❌ **现有代码理解**: 需要快速理解大量现有代码  
❌ **集成复杂性**: 不破坏现有功能  
❌ **技术债务**: 风险评估和缓解  
❌ **文档缺失**: 可能缺乏或过时  

### BMAD 的解决方案

✅ **文档优先**: 先全面理解现有系统  
✅ **风险导向**: 识别并缓解集成风险  
✅ **渐进式增强**: 小步迭代,最小化风险  
✅ **向后兼容**: 确保现有功能不受影响  

## Brownfield vs Greenfield

| 维度 | Greenfield (新项目) | Brownfield (现有项目) |
| ------ | ------------------ | ------------------- |
| **起点** | 从零开始 | 基于现有代码库 |
| **自由度** | 完全自由 | 受现有架构约束 |
| **风险** | 主要是技术选项错误 | 破坏现有功能 |
| **优先级** | 速度和创新 | 稳定和兼容性 |
| **测试** | 正常测试 | 回归测试至关重要 |

## Brownfield 工作流程

### 完整流程图

```mermaid
graph TD
    A["开始: 现有项目"] --> B{"选择策略"}
    B -->|Full Brownfield PRD| C["PRD-First 策略"]
    B -->|Quick Epic/Story| D["Direct Enhancement 策略"]
    C --> E["Analyst: 文档项目"]
    E --> F["PM: 创建 Brownfield PRD"]
    D --> G["SM: 创建单个 Epic/Story"]
    F --> H["Architect: 设计 Brownfield 架构"]
    G --> H
    H --> I["PO: 验证文档"]
    I --> J["QA: 早期风险评估"]
    J --> K["Dev: 实现 Story"]
    D --> K
    K --> L["回归测试"]
    L --> M{"全部通过?"}
    M -->|是| N["✅ Story 完成"]
    M -->|否| O["修复问题"]
    O --> K
```

## 策略 1: PRD-First (推荐用于大项目)

### 适用场景

✅ 大型项目或 monorepo  
✅ 多个相关功能增强  
✅ 需要全面的上下文  
✅ 现有文档缺失或过时  

### 工作流程

#### 1. 文档现有项目

**命令**: `*document-project`

**Analyst 代理**:

```markdown
我需要理解你的现有项目。

请提供:
1. GitHub URL 或压缩的项目文件
2. 项目的技术栈
3. 你希望了解的重点:
   - 整体架构
   - 核心模块
   - 数据模型
   - API 端点
   - 设计模式
   - 技术债务

基于收到的信息,我将创建:
- 项目概览
- 架构图
- 关键模块分析
- 技术债务报告
- 建议的增强点
```

**输出**: `docs/project-documentation.md` (单一综合文档)

#### 2. 创建 Brownfield PRD

**模板**: `brownfield-prd-tmpl.yaml`

**PM 代理**:

```markdown
基于现有系统和项目文档,我将创建 Brownfield PRD。

Brownfield PRD 包含:
1. 现有系统概述
   - 现有功能回顾
   - 技术栈分析
   - 架构模式
   - 数据模型

2. 增强需求
   - 新功能范围
   - 与现有功能的集成
   - 兼容性要求

3. 非功能性约束
   - 现有约束
   - 性能影响
   - 安全要求
   - 可扩展性限制

4. 风险评估
   - 集成风险
   - 数据迁移风险
   - 性能风险
   - 回滚策略
```

**示例**:

```markdown
# Brownfield PRD - 任务管理应用增强

## 现有系统概述

### 技术栈
- Frontend: React 16.8, Redux, TypeScript
- Backend: Node.js 18, Express, PostgreSQL
- Testing: Jest, Supertest

### 现有功能
-任务CRUD
-用户管理
- 基本的权限系统 (RBAC)

## 增强需求

### Epic 1: 实时协作功能

#### Story 1.1: 实时任务更新
**作为一个团队成员,我希望在其他人编辑任务时能实时看到更新**

**AC**:
1. 使用 WebSocket 实现实时推送
2. 支持多用户同时编辑同一任务
- ...

**集成点**:
- 现有的 task 状态管理
- 现有的用户认证系统
- 现有的权限系统

**兼容性要求**:
- 不影响现有功能
- 向后兼容旧客户端
- 优雅降级长时间连接断开

## 风险评估

### 集成风险
- WebSocket 与现有认证系统的集成
- 并发编辑冲突解决

### 缓解策略
- 使用现有 token 认证
- 实现乐观锁解决冲突
- 添加集成测试
```

#### 3. 架构设计

**模板**: `brownfield-architecture-tmpl.yaml`

**Architect 代理**:

```markdown
基于现有架构和新需求,我将设计增强架构。

Brownfield 架构包含:
1. 现有架构回顾
   - 当前架构模式
   - 优势分析
   - 痛点识别

2. 增强架构设计
   - WebSocket 层
   - 实时通信协议
   - 冲突解决机制

3. 集成策略
   - 微服务集成点
   - API 扩展
   - 数据模型扩展

4. 迁移计划
   - 分阶段实施
   - 向后兼容保证
   - 数据迁移脚本(如需要)
```

**示例**:

```markdown
# Brownfield Architecture - 实时协作增强

## 现有架构回顾

### 当前模式
```

Client (React) ──→ API Gateway (Express) ──→ Services
                              │
                              ↓
                        Database (PostgreSQL)

```text

### 优势
- MVC 架构清晰
- REST API 设计规范
- 良好的代码组织

### 痛点
- 无实时通信机制
- 长轮询效率低
- 多用户协作困难

## 增强架构

### WebSocket 层
```

Client (React) ──→ WebSocket Server (新增)
                      │
                      ↓
              HTTP API Gateway (Express)
                      │
                      ↓
                  Services ──→ Database

```text

### 实时通信协议
```

Message Types:
- TASK_UPDATED
- TASK_CREATED
- USER_JOINED
- USER_LEFT

Conflict Resolution:
- 乐观锁 (Optimistic Lock)
- Last-write-wins with merge UI

```text

### 集成策略
1. WebSocket 服务作为独立微服务
2. 通过 RabbitMQ 与现有服务通信
3. 统一的 token-based 认证
4. 共享 PostgreSQL 数据库

## 迁移计划

### Phase 1: 基础设施 (Week 1-2)
- WebSocket 服务开发
- RabbitMQ 设置
- CI/CD 更新

### Phase 2: 核心 Websocket 功能 (Week 3-4)
- 实时推送实现
- 基础冲突解决

### Phase 3: 完整功能 (Week 5-6)
- 多用户协作
- 高级冲突解决
- 性能优化

### Phase 4: 优化 (Week 7-8)
- 可扩展性提升
- 监控和日志
- 文档完善
```

#### 4. 早期风险评估

**命令**: `*risk`

**QA 代理**:

```markdown
Brownfield 风险评估特别关注:

1. **回归风险**
   - 修改可能影响哪些现有功能
   - 测试覆盖率current_coverage%
   - 关键回归测试列表

2. **数据迁移风险**
   - 是否需要数据迁移
   - 迁移脚本测试
   - 回滚策略

3. 性能风险**
   - 新功能对现有系统的影响
   - 性能基准测试
   - 监控指标设定

4. 部署风险
- 部署顺序
- 回滚方案
- 灰度开关
```

**示例**:

```markdown
# 风险评估 - 实时协作增强

## 回归风险

### 影响范围
- 现有的任务 CRUD 功能
- 用户认证和授权
- 权限检查

### 关键回归测试
1. ✅ 所有任务 CRUD 操作
2. ✅ 用户登录和 token 刷新
3. ✅ 权限验证

### 测试覆盖率目标
- 现有功能: > 95%
- 新功能: > 90%

## 性能风险

### 影响
- WebSocket 长连接增加服务器负载
- 数据库查询频率增加

### 缓解
- Redis 缓存 WebSocket 连接
- 数据库查询优化
- 连接池管理

### 基准测试
- 当前: 100 并发用户 → 200 req/s
- 目标: 100 并发用户 → 200 req/s (无性能下降)
```

## 策略 2: Direct Enhancement (推荐用于小增强)

### 适用场景

✅ 单一功能增强  
✅ Bug 修复  
✅ 小型功能添加  
✅ 文档完善的现有项目  

### 工作流程

#### 1. 直接创建单个 Epic 或 Story

**命令**:
- `@sm *create-brownfield-epic` (用于中等增强)
- `@sm *create-brownfield-story` (用于小型增强)

**SM 代理**:

```markdown
我将为您创建 Brownfield Story。

Story 信息:
- Epic: 增强用户权限系统
- Story: 添加角色继承机制

基于:
- 现有代码库分析
- 增强的具体需求

我将包括:
- 现有系统上下文
- 技术约束
- 集成点
- 回归测试要求
- 实现指导
```

**示例输出**:

```markdown
# Story 2.5: 用户角色继承机制

## 背景
现有系统有基本的 RBAC,但用户只能有单一角色(Admin/User/Guest),不够灵活。

## 需求
作为系统管理员,我希望创建用户角色继承机制,使得:
1. 可以定义父子角色
2. 子角色继承父角色的所有权限
3. 可以覆盖父角色的特定权限

## 现有上下文

### 当前权限系统
```yaml

roles:
  admin:
    - task: [create, read, update, delete]
    - user: [create, read, update, delete]
  user:
    - task: [read, update]
    - user: [read, update]
  guest:
    - task: [read]
    - user: [read]

```text

### 技术约束
- 使用现有的 Permission 和 Role 模型
- 不改变数据库 schema 结构
- 向后兼容现有角色权限

## 增强内容

### 新增数据模型
```typescript

interface Role {
  id: string;
  name: string;
  parentRoleId?: string;  // 新增
  permissions: Permission[];
}

interface Permission {
  id: string;
  resource: string;  // e.g., "task:read"
  action: string;  // e.g., "create", "read"
}

```text

### 集成点
1. 权限检查逻辑需要更新
2. 授予权限时需要检查继承关系
3. 用户角色变更需要验证不违反继承规则(不能创建循环)

## 实现任务

### Task 1: 添加 Role.parentRoleId 字段
- 修改 Role 模型,可选字段
- 数据库迁移脚本
- 更新权限检查逻辑

### Task 2: 更新权限检查逻辑
- 递归检查所有父角色权限
- 缓存权限检查结果

### Task 3: 实现角色管理 API
- 创建/更新角色 API
- 验证无循环继承
- 返回完整权限列表(包括继承)

## 回归测试
1. 现有用户的权限不受影响
2. 现有的创建/更新/删除操作继续正常工作
3. 权限检查性能无显著下降 (<10% 影响)

## 风险缓解
- 添加循环继承检测
- 权限缓存避免递归性能问题
- 提供降级选项(可以禁用继承)
```

#### 2. 实现并测试

**Dev 代理**:
- 按照 Story 的任务列表实现
- 专注于集成点
- 编写全面的集成测试

```typescript
// Dev 注意事项:
1. 严格遵守现有编码标准
2. 使用现有的错误处理模式
3. 保持与现有 API 风格一致
4. 更新相关文档

// 测试重点:
- 新功能的单元测试
- 与现有系统的集成测试
- 性能基准测试
- 回归测试套件
```

#### 3. 回归测试验证

**强烈推荐:中途运行回归测试**

```bash
npm test
npm run test:regression  # 如果有专门的回归测试套件
```

**验证点**:
- 所有现有功能继续正常工作
- 性能无显著下降
- 数据完整性得到保证

## 常见 Brownfield 场景

### 场景 1:数据库 Schema 变更

**策略**:

```yaml
数据库变更流程:
  1. 分析现有 schema
  2. 设计新 schema
  3. 创建迁移脚本
  4. 运行迁移测试
  5. 准备回滚脚本
  6. 在维护窗口执行
  7. 验证成功
```

**示例**:

```sql
-- 迁移脚本: 001_add_role_parentRoleId.sql
ALTER TABLE roles 
ADD COLUMN parent_role_id UUID REFERENCES roles(id) ON DELETE SET NULL;

-- 回滚脚本: 001_rollback_add_role_parentRoleId.sql
ALTER TABLE roles 
DROP COLUMN IF EXISTS parent_role_id;
```

### 场景 2:架构重构

**策略**:

```yaml
重构策略:
  1. 分阶段重构
  2. 保持新老代码共存
  3. 使用 feature flag
  4. 逐步迁移
  5. 最终移除旧代码
```

**示例**:

```typescript
// Feature flag 方式
const USE_NEW_AUTH = process.env.FEATURE_NEW_AUTH === 'true';

export function authenticateUser(user: User, password: string): AuthResult {
  if (USE_NEW_AUTH) {
    return authenticateUserV2(user, password);
  } else {
    return authenticateUserV1(user, password);
  }
}
```

### 场景 3:技术栈升级

**策略**:

```yaml
升级策略:
  1. 并行运行新旧版本
 2. 灰度切换
 3. 逐步迁移
 4. 退役旧版本
```

**示例**:

```markdown
# 升级: React 16 → 17

Phase 1: 并行运行
- Side-by-side 部署旧项目(v16)和新项目(v17)
- 可以逐步迁移用户到新版本

Phase 2: 灰度切换
- 80% 用户在 v17 后,关闭 v16

Phase 3: 退役
- 监控错误日志
- 处理最后 20% 迁移
- 退役 v16
```

## Brownfield 最佳实践

### 1. 文档优先

```text
❌ 不好的做法:
直接开始编码,稍后"反正有文档"

✅ 好的做法:
1. 先文档现有系统
2. 理解现有模式和模式
3. 基于文档创建增强方案
4. 验证与现有架构的对齐
```

### 2. 风险管理和缓解

```text
每个 Brownfield Story 都应该包含:

1. **回归风险**: 什么现有功能可能受影响
2. **缓解策略**: 如何最小化风险
3. **测试计划**: 具体的回归测试
4. **回滚方案**: 如果出问题,如何快速恢复
```

### 3. 渐进式实施

```text
❌ 不好的做法:
一次性重构整个模块

✅ 好的做法:
1. 小步迭代
2. 每步都保持系统可运行
3. 充分测试后再继续下一步
4. 频繁发布,降低风险
```

### 4. 充分的测试

```text
Brownfield 项目的测试金字塔:

         /\
        /E2E\        ← 关键用户旅程
      /------\
     /Integration\   ← API 端点,数据库集成
    /------------\
   /  Unit Tests  \  ← 业务逻辑,+回归测试

Brownfield 特别强调:
- 回归测试覆盖
- 集成测试验证集成点
- E2E 测试确保用户体验
```

### 5. 性能基准测试

```text
在实施前:
1. 记录当前性能基准
2. 确定可接受的性能下降幅度
3. 制定性能监控指标

实施中:
1. 持续监控性能
2. 对比基准
3. 实施时调优

实施后:
1. 完整的性能报告
2. 对比实施前后
3. 识别优化机会
```

## 总结

BMAD-METHOD 的 Brownfield 开发模式提供了:

### 1. 文档优先的理解现有系统
- 全面分析现有代码库
- 创建综合的技术文档
- 理解现有架构和模式

### 2. 风险导向的增强策略
- 早期风险评估
- 缓解策略规划
- 测试优先级定义

### 3. 渐进式的安全增强
- 小步迭代降低风险
- 保持现有功能稳定
- 充分的回归测试

### 4. 向后兼容性保证
- 理解现有约束
- 设计兼容的架构
- 提供降级选项

### 5. 双策略支持
- PRD-First: 适合大型、复杂增强
- Direct Enhancement: 适合小型、快速增强

**核心哲学**: 增强不是"推翻重来",而是"在现有基础上建设",在保持稳定的同时引入新功能。

这就是 BMAD-METHOD Brownfield 开发模式的智慧。