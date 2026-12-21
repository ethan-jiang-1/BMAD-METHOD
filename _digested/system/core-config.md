# 核心配置机制

> [消化层首页](../README.md) · 所属层：system

## core-config.yaml 概述

`core-config.yaml` 是 BMAD-METHOD 的"总开关"和控制中心,是整个框架中最关键的配置文件。它定义了如何在不同项目结构和版本中使用 BMAD。

### 核心价值

✅ **版本兼容性**: 支持 V3 和 V4 文档格式  
✅ **自定义结构**: 适配不同的项目组织方式  
✅ **上下文优化**: 配置 Dev 代理上下文加载  
✅ **调试支持**: 提供日志和调试功能  
✅ **向后兼容**: 可以平滑升级  

## 配置文件结构

### 完整配置示例

```yaml
# BMAD Core Configuration
# 版本 4.0

# ============ PRD 配置 ============
prd:
  # PRD 文档版本: v3 (嵌入式) 或 v4 (分片式)
  version: "v4"
  
  # PRD 是否分片: true 或 false
  sharded: true
  
  # 分片后的 PRD 文件位置
  shardedLocation: "docs/prd"
  
  # Epic 文件匹配模式 (用于查找 epic 文件)
  epicFilePattern: "epic-{n}*.md"
  
  # 未分片的 PRD 文件位置 (仅在 sharded=false 时使用)
  file: "docs/prd.md"

# ============ 架构配置 ============
architecture:
  # 架构文档版本: v3 (单体) 或 v4 (分片式)
  version: "v4"
  
  # 架构是否分片: true 或 false
  sharded: true
  
  # 分片后的架构文件位置
  shardedLocation: "docs/architecture"
  
  # 未分片的架构文件位置 (仅在 sharded=false 时使用)
  file: "docs/architecture.md"

# ============ 开发配置 ============
development:
  # 开发者 Story 文件位置
  storyLocation: "docs/stories"
  
  # 开发者函数位置 (可选)
  functionLocation: "docs/functions"
  
  # Dev 代理每次执行时总是加载的文件
  # 这些文件提供贯穿项目的基础上下文
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"
    - "docs/architecture/tech-stack.md"
    - "docs/architecture/project-structure.md"

# ============ 工作流配置 ============
workflow:
  # 项目类型: greenfield (新项目) 或 brownfield (现有项目)
  type: "greenfield"
  
  # 开发模式: fullstack, service, ui
  mode: "fullstack"

# ============ 调试配置 ============
debug:
  # 是否开启调试模式
  enabled: false
  
  # Debug 日志文件位置
  logFile: "bmad-debug.log"
  
  # Agent 核心转储位置
  agentCoreDump: "bmad-agent-coredump.md"

# ============ 扩展包配置 ============
expansionPacks:
  # 已安装的扩展包列表
  installed: []
```

## 配置详解

### PRD 配置

#### version (版本)

```yaml
prd:
  version: "v3"  # 或 "v4"
```

**V3 PRD 结构**:

```markdown
# PRD

## Goals and Background Context
[内容...]

## Users
[内容...]

## Requirements
[内容...]

## Epics and Stories

### Epic 1
[嵌入在 PRD 文档中]

### Epic 2
[嵌入在 PRD 文档中]
```

**V4 PRD 结构**:

```markdown
# PRD (简单索引)

[引用分片文件]
```

```markdown
# docs/prd/epic-1.md
## Epic 1: 用户认证
[完整内容...]

## Stories

### Story 1.1
[内容...]

### Story 1.2
[内容...]
```

**为什么需要版本控制?**
- **向后兼容**: 旧项目可以继续使用 V3 格式
- **渐进式升级**: 可以逐步迁移到 V4
- **灵活性**: 不同项目可以选择不同格式

#### sharded (是否分片)

```yaml
prd:
  sharded: true
  shardedLocation: "docs/prd"
```

**分片的优势**:
- SM 只加载相关的 epic 文件
- 更好的上下文管理
- 更快的查找速度
- 更容易维护

**不分片的场景**:
- 小项目,PRD 内容少
- 原有 V3 项目
- 不想分片

#### file (PRD 文件路径)

```yaml
prd:
  file: "docs/prd.md"  # sharded=false 时使用
```

用于定位未分片的 PRD 文件。

### 架构配置

#### version (版本)

```yaml
architecture:
  version: "v4"
```

**V3 架构结构**:

```markdown
# Architecture

## Tech Stack
[嵌入...]

## System Architecture
[嵌入...]

## Data Models
[嵌入...]

## API Specification
[嵌入...]

## Project Structure
[嵌入...]

## Coding Standards
[嵌入...]

## Testing Strategy
[嵌入...]
```

**V4 架构结构**:

```markdown
# docs/architecture/index.md
# 架构索引

## Tech Stack
→ docs/architecture/tech-stack.md

## Data Models
→ docs/architecture/data-models.md

## API Specification
→ docs/architecture/api-spec.md

...
```

#### sharded 和 shardedLocation

```yaml
architecture:
  sharded: true
  shardedLocation: "docs/architecture"
```

分片后的架构文件:

```text
docs/architecture/
├── index.md
├── tech-stack.md
├── data-models.md
├── api-spec.md
├── project-structure.md
├── coding-standards.md
└── testing-strategy.md
```

### 开发配置

#### storyLocation (Story 文件位置)

```yaml
development:
  storyLocation: "docs/stories"
```

SM 创建 Story 时使用:

```text
docs/stories/1.1.story.md
docs/stories/1.2.story.md
docs/stories/1.3.story.md
```

#### loadAlwaysFiles (总是加载的文件)

这是**最关键的配置**,影响 Dev 代理的行为:

```yaml
development:
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"
    - "docs/architecture/tech-stack.md"
    - "docs/architecture/project-structure.md"
```

**作用**:
- Dev 代理**每次**执行时都会加载这些文件
- 提供贯穿所有 Story 的基础上下文
- 确保一致的编码标准和项目结构

**为什么很重要?**
- 每个文件都不需要重复配置
- 保持项目一致性
- 快速上下文获取

**优化策略**:

```yaml
# ❌ 不好的配置:加载太多文件
development:
  loadAlwaysFiles:
    - docs/architecture/coding-standards.md          # 5KB
    - docs/architecture/tech-stack.md                # 10KB
    - docs/architecture/project-structure.md         # 8KB
    - docs/architecture/data-models.md              # 6KB
    - docs/architecture/api-spec.md                 # 15KB
    - docs/architecture/deployment.md               # 5KB
  # 总计: 49KB (太大!)

# ✅ 好的配置: 只加载关键文件
development:
  loadAlwaysFiles:
    - docs/architecture/coding-standards.md          # 2KB (精简版)
    - docs/architecture/tech-stack-summary.md       # 1KB (关键部分)
    - docs/architecture/project-structure.md         # 2KB
  # 总计: 5KB (合适!)
```

**渐进式精简**:

随着项目发展,可以逐步精简 `loadAlwaysFiles`:

```text
早期项目:
- coding-standards.md (所有标准)
- tech-stack.md (完整技术栈)
- project-structure.md (完整结构)

中期项目:
- coding-standards.md (只保留需要提醒的标准)
- tech-stack-summary.md (关键部分)
- project-structure.md

成熟项目:
- coding-standards.md (关键提醒)
- tech-stack-key-decisions.md (关键决策)
- project-structure.md (简要结构)
```

### 工作流配置

```yaml
workflow:
  type: "greenfield"  # 或 "brownfield"
  mode: "fullstack"   # 或 "service", "ui"
```

#### type (项目类型)

**Greenfield (新项目)**:
- 从零开始
- 完整的规划流程
- 标准开发循环

**Brownfield (现有项目)**:
- 基于现有代码库
- 集成点分析
- 风险评估
- 可能使用不同的模板和任务

#### mode (开发模式)

**Fullstack (全栈)**:
- 前端 + 后端
- 完整的开发工作流

**Service (后端服务)**:
- API 开发
- 数据库设计
- 后端架构

**UI (前端界面)**:
- UI/UX 设计
- 前端组件
- 用户体验

### 调试配置

```yaml
debug:
  enabled: false
  logFile: "bmad-debug.log"
  agentCoreDump: "bmad-agent-coredump.md"
```

#### enabled (启用调试)

```yaml
debug:
  enabled: true  # 开启调试
```

**启用后的行为**:
- 代理会记录详细的执行步骤
- 记录加载的文件和资源
- 记录决策过程
- 保存到日志文件

#### logFile (日志文件)

```yaml
debug:
  logFile: "bmad-debug.log"
```

Debug 日志示例:

```text
[2024-01-15 10:30:00] SM Agent activated
[2024-01-15 10:30:01] Loading core-config.yaml
[2024-01-15 10:30:02] Config loaded: prd.version=v4, prd.sharded=true
[2024-01-15 10:30:03] Loading epic file: docs/prd/epic-1.md
[2024-01-15 10:30:04] Epic loaded: 5 stories found
[2024-01-15 10:30:05] Current story: 1.1 (Status: Done)
[2024-01-15 10:30:06] Next story: 1.2
[2024-01-15 10:30:10] Creating story file: docs/stories/1.2.story.md
[2024-01-15 10:30:15] Story created successfully
```

#### agentCoreDump (代理核心转储)

```yaml
debug:
  agentCoreDump: "bmad-agent-coredump.md"
```

当启用时,每个代理的完整上下文会导出到这个文件:
- 代理定义
- 加载的资源
- 执行的步骤
- 生成的输出

**用途**:
- 问题诊断
- 性能分析
- 上下文优化

## 典型配置场景

### 场景 1: 标准 Green 项目

```yaml
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prd"

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "docs/architecture"

development:
  storyLocation: "docs/stories"
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"
    - "docs/architecture/tech-stack.md"
    - "docs/architecture/project-structure.md"

workflow:
  type: "greenfield"
  mode: "fullstack"

debug:
  enabled: false
```

### 场景 2: 快速原型

```yaml
prd:
  version: "v3"
  sharded: false
  file: "docs/prd.md"

architecture:
  version: "v3"
  sharded: false
  file: "docs/architecture.md"

development:
  storyLocation: "docs/stories"
  loadAlwaysFiles:
    - "docs/coding-standards-quick.md"  # 精简版

workflow:
  type: "greenfield"
  mode: "fullstack"

debug:
  enabled: false
```

**特点**:
- 使用 V3 格式 (更快)
- 不分片 (简化)
- 最小的上下文

### 场景 3: Brownfield 项目

```yaml
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prd"

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "docs/architecture"

development:
  storyLocation: "docs/stories"
  loadAlwaysFiles:
    - "docs/architecture/existing-codebase-standards.md"
    - "docs/architecture/existing-tech-stack.md"

workflow:
  type: "brownfield"
  mode: "service"  # 假设是后端增强

debug:
  enabled: true  # Brownfield 建议开启调试
```

**特点**:
- 使用专门的编码标准 (考虑现有代码)
- 使用现有的技术栈文档
- 开启调试 (更容易发现问题)

### 场景 4: 大型企业项目

```yaml
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prod-requirements/epics"

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "docs/technical-architecture"

development:
  storyLocation: "docs/development/stories"
  functionLocation: "docs/development/functions"
  loadAlwaysFiles:
    - "docs/technical-architecture/enterprise-coding-standards.md"
    - "docs/technical-architecture/enterprise-tech-stack.md"
    - "docs/technical-architecture/enterprise-project-structure.md"
    - "docs/technical-architecture/security-standards.md"
    - "docs/technical-architecture/compliance-requirements.md"

workflow:
  type: "greenfield"
  mode: "fullstack"

debug:
  enabled: true
  logFile: "logs/bmad-debug.log"
  agentCoreDump: "logs/bmad-agent-coredump.md"
```

**特点**:
- 自定义的文档位置
- 更多的上下文文件 (安全性、合规性)
- 启用调试并指定日志目录

## 配置验证和错误处理

### 配置验证

BMAD 会自动验证配置:

```typescript
// 伪代码
function validateConfig(config) {
  const errors = [];
  
  // 检查 PRD 配置
  if (!config.prd.version) {
    errors.push("PRD version is required");
  }
  
  if (config.prd.version === "v4" && !config.prd.sharded) {
    errors.push("v4 PRD must be sharded");
  }
  
  // 检查架构配置
  if (!config.architecture.version) {
    errors.push("Architecture version is required");
  }
  
  // 检查开发配置
  if (!config.development.storyLocation) {
    errors.push("Story location is required");
  }
  
  // 检查文件路径
  if (!fileExists(config.prd.file) && !config.prd.sharded) {
    errors.push("PRD file not found");
  }
  
  if (errors.length > 0) {
    reportErrors(errors);
    return false;
  }
  
  return true;
}
```

### 常见配置错误

#### 错误 1:版本不匹配

```yaml
prd:
  version: "v4"
  sharded: false  # ❌ v4 必须分片!

architecture:
  version: "v3"
  sharded: true   # ❌ v3 不支持分片!
```

**修正**:

```yaml
prd:
  version: "v3"
  sharded: false  # ✅ v3 不分片

architecture:
  version: "v3"
  sharded: false  # ✅ v3 不分片

# 或

prd:
  version: "v4"
  sharded: true   # ✅ v4 分片

architecture:
  version: "v4"
  sharded: true   # ✅ v4 分片
```

#### 错误 2:文件路径错误

```yaml
prd:
  file: "docs/PRD.md"  # ❌ 大小写错误

architecture:
  file: "docs/Architecture.md"  # ❌ 大小写错误
```

**实际文件**:

```text
docs/prd.md
docs/architecture.md
```

**修正**:

```yaml
prd:
  file: "docs/prd.md"  # ✅ 正确

architecture:
  file: "docs/architecture.md"  # ✅ 正确
```

#### 错误 3:loadAlwaysFiles 太多

```yaml
development:
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"
    - "docs/architecture/tech-stack.md"
    - "docs/architecture/project-structure.md"
    - "docs/architecture/data-models.md"  # ❌ 太多
    - "docs/architecture/api-spec.md"     # ❌ 太多
    - "docs/architecture/deployment.md"    # ❌ 太多
```

**问题**:
- 总共 45KB+ tokens
- Dev 代理上下文窗口被占用
- 编码上下文减少

**修正**:

```yaml
development:
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"      # 2KB
    - "docs/architecture/tech-stack-summary.md"    # 1KB
    - "docs/architecture/project-structure.md"     # 2KB
  # 总计 5KB ✅

# 其他文件按需在 Story 的 Dev Notes 中引用
```

## 配置迁移

### 从 V3 升级到 V4

**步骤 1: 安装 BMAD**

```bash
npx bmad-method install
```

**步骤 2: 运行升级器**

```bash
# BMAD 会自动检测 V3 到 V4 的升级
# 并提示你进行迁移
```

**步骤 3: 验证配置**

```yaml
# .bmad-core/core-config.yaml

prd:
  version: "v4"  # 升级到 v4
  sharded: true  # 启用分片
  shardedLocation: "docs/prd"

architecture:
  version: "v4"  # 升级到 v4
  sharded: true  # 启用分片
  shardedLocation: "docs/architecture"
```

**步骤 4: 分片文档**

```bash
@po *shard-doc docs/prd.md prd
@po *shard-doc docs/architecture.md architecture
```

### 自定义配置

#### 自定义位置

如果你想使用不同的文档结构:

```yaml
prd:
  version: "v4"
  sharded: true
  shardedLocation: "requirements/epics"  # 自定义位置

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "technical/design"     # 自定义位置

development:
  storyLocation: "development/stories"    # 自定义位置
  loadAlwaysFiles:
    - "technical/design/coding-standards.md"
    - "technical/design/tech-stack.md"
```

#### 多环境配置

```yaml
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prd"
  
  # 可选:多环境支持
  # (这只是一个示例,需要相应的工具支持)
  environments:
    development:
      shardedLocation: "docs/prd-dev"
    staging:
      shardedLocation: "docs/prd-staging"
    production:
      shardedLocation: "docs/prd-prod"
```

## 配置最佳实践

### 1. 保持配置最小化

```yaml
# ✅ 好的配置:只包含必要的配置
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prd"

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "docs/architecture"

development:
  storyLocation: "docs/stories"

# ❌ 不好的配置:包含不必要的配置
prd:
  version: "v4"
  sharded: true
  shardedLocation: "docs/prd"
  epicFilePattern: "epic-{n}*.md"  # 使用默认值即可
  file: "docs/prd.md"              # 未使用
  format: "markdown"               # 不需要

architecture:
  version: "v4"
  sharded: true
  shardedLocation: "docs/architecture"
  file: "docs/architecture.md"      # 未使用
  format: "markdown"               # 不需要
```

### 2. 使用相对路径

```yaml
# ✅ 好的配置:相对路径,可移植
development:
  loadAlwaysFiles:
    - "docs/architecture/coding-standards.md"
    - "docs/architecture/tech-stack.md"

# ❌ 不好的配置:绝对路径,不可移植
development:
  loadAlwaysFiles:
    - "/Users/bowhead/Projects/my-app/docs/architecture/coding-standards.md"
    - "/Users/bowhead/Projects/my-app/docs/architecture/tech-stack.md"
```

### 3. 文档化自定义配置

```yaml
# tail end of core-config.yaml

# ============ 自定义配置说明 ============
# 
# 本项目使用自定义的文档结构:
# - PRD 位于: requirements/epics/
# - 架构位于: technical/design/
# - Story 位于: development/stories/
# 
# 这样做的原因:
# - 与公司的标准文档结构对齐
# - 便于与现有文档系统集成
# 
# 最后更新: 2024-01-15
# 更新人: [your name]
```

### 4. 版本控制配置

```yaml
# 在 .gitignore 中
.bmad-core/core-config.yaml.local

# 实际配置文件是 core-config.yaml.local
# 默认配置文件是 core-config.yaml.example

# 这样每个人可以有本地配置,但团队有标准配置
```

## 配置文件的工作原理

### 代理如何使用配置

```typescript
// SM 代理的伪代码
function createNextStory() {
  // 1. 加载配置
  const config = loadConfig(".bmad-core/core-config.yaml");
  
  // 2. 使用配置
  const prdLocation = config.prd.sharded 
    ? config.prd.shardedLocation 
    : dirname(config.prd.file);
    
  // 3. 查找 epic 文件
  const epicPattern = path.join(prdLocation, config.prd.epicFilePattern);
  const epicFiles = globSync(epicPattern);
  
  // 4. 加载 epic
  const epic = loadEpic(epicFiles[0]);
  
  // 5. 加载架构
  const archLocation = config.architecture.sharded
    ? config.architecture.shardedLocation
    : dirname(config.architecture.file);
  const techStack = loadJson(path.join(archLocation, "tech-stack.md"));
  
  // 6. 创建 Story
  const storyPath = path.join(config.development.storyLocation, storyFileName);
  createStory(storyPath, { epic, techStack });
}
```

### 配置优先级

```typescript
// 配置加载优先级
function loadConfig() {
  // 1. 尝试加载本地配置
  if (exists(".bmad-core/core-config.yaml.local")) {
    return load(".bmad-core/core-config.yaml.local");
  }
  
  // 2. 使用默认配置
  if (exists(".bmad-core/core-config.yaml")) {
    return load(".bmad-core/core-config.yaml");
  }
  
  // 3. 使用示例配置
  if (exists(".bmad-core/core-config.yaml.example")) {
    const config = load(".bmad-core/core-config.yaml.example");
    
    // 4. 创建实际配置文件
    save(".bmad-core/core-config.yaml", config);
    
    return config;
  }
  
  // 5. 报告错误
  throw new Error("No config file found");
}
```

## 总结

core-config.yaml 是 BMAD-METHOD 的核心配置文件,提供了:

### 1. 版本兼容性
- 支持 V3 和 V4 文档格式
- 平滑的升级路径
- 向后兼容

### 2. 灵活性
- 自定义文档结构
- 适配不同项目类型
- 支持自定义位置

### 3. 上下文优化
- 配置 Dev 代理上下文加载
- 保持精简和高效
- 渐进式优化

### 4. 调试支持
- 详细的日志记录
- 代理上下文转储
- 问题诊断工具

### 5. 最佳实践
- 保持最小化配置
- 使用相对路径
- 文档化自定义
- 版本控制配置

**核心哲学**: 通过单一配置文件,控制整个 BMAD-METHOD 的行为,实现灵活性、兼容性和效率的最佳平衡。

这就是 BMAD-METHOD 核心配置机制的力量。