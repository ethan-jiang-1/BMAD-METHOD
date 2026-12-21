# 模板与任务系统

> [消化层首页](../README.md) · 所属层：system

## 系统概述

BMAD-METHOD 的模板与任务系统是其核心威力所在,通过智能化的模板处理和结构化的任务执行,实现了自动化的文档生成和工作流程管理。

### 核心创新

✅ **自包含模板**: 模板本身就包含处理逻辑,无需单独的任务文件  
✅ **嵌入AI指令**: 模板中直接嵌入AI处理指令  
✅ **交互式改进**: 支持用户通过多种方式改进内容  
✅ **可重用任务**: 标准化的任务可以在多个场景复用  
✅ **模块化设计**: 模板和任务可以自由组合  

## 模板处理系统架构

模板处理系统由三个关键组件组成:

```mermaid
graph TD
    A["用户请求创建文档"] --> B["create-doc Task"]
    C["Template Definitions"] --> B
    D["create-doc Task"] --> E["执行模板处理"]
    E --> F["Generated Markdown"]
    E --> G["Interactive Elicitation"]
    G --> H["User Input"]
    H --> E
    F --> I["Final Document"]
```

### 组件 1:Template Format (模板格式)

定义了BMAD模板的标记语言和处理规则。

#### 基础标记

```markdown
## 变量替换
项目名称: {{projectName}}
目标: {{goal}}
截止日期: {{deadline}}
```

#### AI处理指令

```markdown
[[LLM: Generate 3 options with pros and cons]]

这将触发AI生成内容,但标记不会出现在最终输出中。
```

#### 条件逻辑

```markdown
{{#if hasMultipleStakeholders}}

### 利益相关者分析
[[LLM: Elicit stakeholder priorities]]

{{/if}}
```

#### 循环

```markdown
{{#each epics}}

### {{title}}
{{description}}

{{/each}}
```

### 组件 2:Create Doc Task (文档创建任务)

`create-doc.md` 是模板创建的编排引擎。

#### 任务流程

```markdown
## Steps

### 0. 加载模板
- 读取指定的模板文件 (YAML格式)
- 解析模板结构和章节
- 显示模板概览给用户

### 1. 选择交互模式
询问用户:
```

选择创建模式:
1. 增量模式 - 逐章交互,详细讨论
2. 快速模式 - 自动生成,快速审查

```text

### 2. 执行模板处理
按顺序处理每个章节:
a. 读取章节提示 (prompt)
b. 如果是增量模式:
   - 显示提示
   - 执行嵌入的AI指令
   - 收集用户输入
   - 用户可以请求改进
c. 如果是快速模式:
   - 自动生成内容
   - 跳过交互

### 3. 处理模板标记
- 替换 {{variables}}
- 执行 条件逻辑
- 执行 循环
- 移除 [[LLM: instructions]] 标记

### 4. 生成最终文档
- 组合所有章节
- 生成Markdown格式
- 验证格式和完整性
```

#### 交互模式详解

##### 增量模式 (Incremental Mode)

```markdown
PM: "让我们从目标和背景开始。你对项目的核心目标有什么想法?"

你: "我想做一个帮助团队更好地协作的任务管理应用"

PM: "好的,基于你的输入,我建议以下目标:
1. 提高团队协作效率30%
2. 减少任务遗漏
3. 提供清晰的任务可见性

你觉得这些目标准确吗?还是需要调整?"

你: "第一个目标太具体了,我希望更通用一些"

PM: "明白了。让我调整:
1. 提升团队协作体验
2. 简化任务管理流程
3. 增强任务透明度

这样如何?"

[每个章节都进行类似的详细讨论]
```

**优点**:
- 更多用户控制
- 更精确地反映需求
- 学习PM的思考过程

**缺点**:
- 需要更多时间
- 需要持续参与

##### 快速模式 (YOLO Mode)

```markdown
PM: "我将自动生成完整的PRD..."

[生成完整的PRD文档,约15,000 tokens]

PM: "PRD已完成。请审查并提出任何修改意见"

你: [快速浏览]
"第3章的用户角色需要调整,缺少管理员角色"

PM: "好的,我来更新用户角色章节..."

[更新后再次呈现]
```

**优点**:
- 快速生成
- 适合有明确想法的用户
- 高效

**缺点**:
- 可能偏离用户实际需求
- 需要仔细审查

### 组件 3:Advanced Elicitation (高级启发式)

`advanced-elicitation.md` 提供了10种结构化头脑风暴动作,可以在模板中嵌入。

#### 10种启发式动作

```markdown
当模板包含 [[LLM: advanced-elicitation]] 时,用户可以:

1. **Brainstorm (头脑风暴)**
   用法: "让我们用 *brainstorm 探索这个主题"
   效果: 生成10+ 创意,不过早筛选

2. **Deepen (深入探讨)**
   用法: "让我们 *deepen 这个方面"
   效果: 深入探讨特定主题的细节

3. **Challenge (挑战假设)**
   用法: "让我们 *challenge 这个假设"
   效果: 质疑前提,发现潜在问题

4. **Simplify (简化)**
   用法: "让我们 *simplify 这个方案"
   效果: 简化和精炼复杂内容

5. **Expand (扩展)**
   用法: "让我们 *expand 到相关领域"
   效果: 探索相关主题和扩展可能性

6. **Prioritize (优先级排序)**
   用法: "让我们 *prioritize 这些选项"
   效果: 按重要性或可行性排序

7. **Categorize (分类分组)**
   用法: "让我们 *categorize 这些想法"
   效果: 将内容分类和分组

8. **Connect (连接关联)**
   用法: "让我们 *connect 相关概念"
   效果: 连接相关主题,发现关联

9. **Validate (验证可行性)**
   用法: "让我们 *validate 这个方案"
   效果: 验证可行性和潜在问题

10. **Iterate (迭代改进)**
    用法: "让我们 *iterate 这个版本"
    效果: 迭代优化现有内容
```

#### 使用示例

```markdown
PM: "关于用户角色,我们有哪些想法?"

你: "让我们用 *brainstorm 探索用户角色"

PM: [生成10+ 用户角色创意]
```

```text
1. 项目管理员 - 管理整个项目
2. 团队成员 - 执行任务
3. 审核者 - 审批任务
4. 观察者 - 只读访问
5. 客户 - 查看进度
6. 外部合作伙伴 - 有限访问
7. 部门经理 - 查看部门任务
8. 技术支持 - 协助解决问题
9. 报表用户 - 只能看报表
10. API用户 - 系统集成
```

你: "这些太多了。让我们 *prioritize"

PM: [按重要性和复杂性排序]

```text
P0 (必须):
1. 团队成员
2. 项目管理员

P1 (重要):
3. 审核者
4. 客户

P2 (可选):
5. 观察者
6. 部门经理
```

你: "好的,就采用P0和P1的角色"

```text

## YAML模板结构

BMAD使用YAML格式定义模板,提供结构化的文档生成。

### 完整模板示例

```yaml

name: "Product Requirements Document"
description: "标准PRD模板,包含所有必要章节"

sections:
  - name: "Goals and Background Context"
    prompt: |
      描述项目的核心目标和背景。
      包括:
      - 项目是做什么的
      - 为什么现在做
      - 主要目标是什么
      - 成功如何衡量
    required: true
    elicitation: true  # 启用交互式改进

  - name: "Users"
    subsections:
      - name: "User Personas"
        prompt: |
          定义主要用户群体。
          每个人群包括:
          - 角色描述
          - 目标和需求
          - 痛点
          - 行为模式
        required: true

      - name: "User Stories"
        prompt: |
          用user stories形式描述用户需求。
          格式: "作为[用户],我想要[功能],以便[价值]"
        required: true

  - name: "Requirements"
    subsections:
      - name: "Functional Requirements"
        prompt: |
          列出所有功能需求,按优先级分组。
          格式:
          - FR-[n]: 需求描述
            Priority: P0/P1/P2
            Dependencies: 依赖的其他需求
            Acceptance Criteria:
              1. 标准1
              2. 标准2
        required: true
        [[LLM: advanced-elicitation]]

      - name: "Non-Functional Requirements"
        prompt: |
          定义性能、安全、可扩展性等NFR。
          分类:
          - Performance (性能)
          - Security (安全)
          - Scalability (可扩展性)
          - Maintainability (可维护性)
        required: true

  - name: "Epics and Stories"
    prompt: |
      将功能分解为epics和stories。
      每个story应该:
      - 可以在1-2小时内完成
      - 有明确的验收标准
      - 按逻辑依赖排序
    required: true
    [[LLM: Use FR Framework for story decomposition]]

```text

### 模板元素详解

#### 1. Sections (章节)

定义文档的主要章节:

```yaml

sections:
  - name: "Chapter Title"
    required: true  # 是否必需
    prompt: "... narrative prompt ..."
    elicitation: false  # 是否启用交互
    [[LLM: instructions]]  # AI处理指令

```text

#### 2. Subsections (子章节)

章节可以包含子章节:

```yaml

sections:
  - name: "Requirements"
    subsections:
      - name: "Functional Requirements"
        ...
      - name: "Non-Functional Requirements"
        ...

```text

#### 3. Prompt (提示)

每个章节的提示告诉AI应该生成什么内容:

```yaml

prompt: |
  这是章节的描述。
  可以包含多行文本。
  可以有具体的格式要求。

```text

#### 4. Elicitation Flag (交互标志)

```yaml

# 启用交互模式时
elicitation: true

用户可以:
1. 提供初始输入
2. 使用 *brainstorm 等10种动作
3. 迭代改进内容

```text

#### 5. AI Instructions (AI指令)

```yaml

# 嵌入AI处理指令
[[LLM: Generate 3 options with pros/cons]]

# 嵌入高级启发式
[[LLM: advanced-elicitation]]

# 引用其他资源
[[LLM: reference technical-preferences.md:Preferred Tech Stack]]

```text

## 任务系统详解

任务定义了可执行的步骤和流程,是BMAD工作流的基本单元。

### 任务文件结构

```markdown

<!-- Powered by BMAD™ Core -->

# Task Name

## Purpose
任务的目的和目标

## SEQUENTIAL Task Execution
(如果是顺序任务,明确定义步骤)

### Step 0: 准备工作
- 加载配置
- 检查前置条件

### Step 1: 执行主要任务
- 描述主要操作
- 引用相关资源

### Step 2: 验证结果
- 运行检查
- 确认完成

## Outputs
任务产生的输出

## Dependencies
任务需要的依赖

```text

### 任务类型

#### 1. 文档生成任务

**示例**: `create-next-story.md`

```markdown

## Purpose
识别下一个逻辑故事,并使用Story Template准备全面的、自包含的、可执行的故事文件。

## SEQUENTIAL Task Execution

### 0. Load Core Configuration
- 加载 core-config.yaml
- 提取关键配置

### 1. Identify Next Story
- 定位 epic 文件
- 检查现有故事状态
- 确定下一个故事

### 2. Gather Requirements
- 从 epic 中提取需求
- 评审前一个故事的记录
- 提取相关见解

### 3. Gather Architecture Context
- 根据故事类型读取相关架构文档
- 提取故事特定的技术细节
- 引用源文档

### 4. Populate Story Template
- 创建新故事文件
- 填充Story信息
- 填充 Dev Notes (所有上下文)
- 生成任务/子任务列表

### 5. Review and Complete
- 执行 story-draft-checklist
- 提供摘要给用户
- 更新状态为Draft

```text

#### 2. 交互式任务

**示例**: `advanced-elicitation.md`

```markdown

## Purpose
提供10种结构化头脑风暴动作,帮助用户探索和改进内容。

## Elicitation Actions

当用户请求时,提供以下动作:

### 1. Brainstorm
生成10+ 创意,不过早筛选

### 2. Deepen  
深入探讨特定主题的细节

[... 其他8个动作 ...]

## Usage
在模板中使用:
[[LLM: advanced-elicitation]]

在对话中使用:
你: "*brainstorm 这个主题"

```text

#### 3. 评审任务

**示例**: `review-story.md`

```markdown

## Purpose
执行全面的Story评审,包括需求追踪、测试覆盖分析、代码质量检查和主动重构。

## Steps

### 1. Load Story Content
- 加载Story文件
- 加载Dev Notes
- 加载完成记录

### 2. Requirements Tracing
- 确保每个AC都有测试
- 映射AC到测试
- 识别覆盖缺口

### 3. Test Level Analysis
- 分析测试级别(单元/集成/E2E)
- 评估是否合适
- 提供改进建议

### 4. Coverage Assessment
- 检查测试覆盖率
- 识别未覆盖的代码
- 建议增加测试

### 5. Code Quality Review
- 检查代码风格
- 识别反模式
- 主动重构代码

### 6. Quality Gate Decision
- 基于所有发现,做出PASS/CONCERNS/FAIL决定
- 提供明确的理由
- 提供建议和推荐

```text

#### 4. 检查清单任务

**示例**: `execute-checklist.md`

```markdown

## Purpose
执行指定的检查清单,确保所有项目都完成。

## Steps

### 0. Load Checklist
- 加载指定的检查清单文件
- 显示所有检查项

### 1. Execute Checklist
- 逐项检查
- 标记完成状态
- 记录任何问题

### 2. Generate Summary
- 生成检查清单摘要
- 显示完成百分比
- 列出未完成项

### 3. Provide Recommendations
- 为未完成项提供建议
- 建议行动方案

```text

#### 5. 工具任务

**示例**: `shard-doc.md`

```markdown

## Purpose
将大型文档分片为多个小文件,优化上下文管理。

## Steps

### 0. Load Source Document
- 加载源文档
- 分析文档结构

### 1. Identify Split Points
- 识别二级标题 (##)
- 确定分片逻辑

### 2. Create Shard Files
- 为每个分片创建文件
- 复制相应内容
- 保持逻辑完整性

### 3. Generate Index
- 创建索引文件
- 列出所有分片
- 提供使用说明

### 4. Validate
- 验证所有内容都被包含
- 检查格式正确性
- 验证分片完整性

```text

### 任务的Elicitation模式

有些任务需要用户交互:

```markdown

## Task Name

马役: true

## Purpose
需要用户输入的任务

## Steps

### 1. Collect Initial Information
- 收集基础信息

### 2. [[LLM: elicite with 5 specific questions]]
- 执行 elicitation
- 等待用户回答

### 3. Generate Output
- 基于用户输入生成输出

```text

**重要**: 当 `elicit: true` 时,任务**强制**要求用户交互,不能跳过。

## 模板与任务的协作

### 协作模式 1:模板创建,任务执行

```

用户请求创建PRD
  ↓
PM代理执行 create-doc 任务
  ↓
任务加载 prd-tmpl.yaml 模板
  ↓
任务执行模板处理
  ↓
生成最终PRD文档

```text

### 协作模式 2:任务调用其他任务

```

SM执行 create-next-story 任务
  ↓
任务需要执行检查清单
  ↓
任务调用 execute-checklist 任务
  ↓
execute-checklist 加载 story-draft-checklist.md
  ↓
执行检查并返回结果

```text

### 协作模式 3:模板嵌入任务指令

```yaml

# prd-tmpl.yaml
sections:
  - name: "Epics and Stories"
    prompt: |
      将功能分解为epics和stories。
    [[LLM: execute create-next-story for each epic]]

```text

## 实际应用示例

### 示例 1:创建PRD

```bash

# 在Web UI中
/pm create-doc prd

# PM代理执行流程:
1. 加载 prd-tmpl.yaml 模板
2. 询问用户选择模式(增量/快速)
3. 按顺序处理每个章节
4. 对每个章节:
   - 显示提示
   - 执行嵌入的AI指令
   - 收集用户输入
   - 用户可以使用高级启发式
5. 处理模板标记
6. 生成最终PRD文档

# 输出:
docs/prd.md (完整的PRD文档)

```text

### 示例 2:创建Story

```bash

# 在IDE中
@sm *draft

# SM代理执行流程:
1. 加载 create-next-story.md 任务
2. 加载 core-config.yaml
3. 识别下一个故事
4. 加载相关的epic文件
5. 加载相关的架构文档
6. 提取技术上下文到Dev Notes
7. 加载 story-tmpl.yaml 模板
8. 填充Story信息
9. 生成任务列表
10. 执行 story-draft-checklist
11. 保存Story文件

# 输出:
docs/stories/1.2.story.md (完整的Story文件)

```text

### 示例 3:QA评审

```bash

# 在IDE中
@qa *review docs/stories/1.2.story.md

# QA代理执行流程:
1. 加载 review-story.md 任务
2. 加载Story文件
3. 执行需求追踪
4. 执行测试级别分析
5. 执行覆盖率评估
6. 执行代码质量评审
7. 主动重构代码
8. 做出质量门控决定
9. 生成QA结果报告
10. 更新质量门控文件

# 输出:
- Story文件中的QA Results部分
- docs/qa/gates/1.2-story-slug.yml (质量门控文件)

```text

## 高级特性

### 条件模板

```yaml

sections:
  - name: "Security Requirements"
    condition: "{{hasSecurityConcerns}}"
    prompt: |
      定义安全要求。
    onlyIf: true

  - name: "Performance Requirements"
    condition: "{{requiresHighPerformance}}"
    prompt: |
      定义性能要求。

```text

### 动态循环

```yaml

sections:
  - name: "Detailed Requirements"
    prompt: |
      为每个功能需求提供详细规格。
    loop: "{{functionalRequirements}}"
    template: |
      ### FR-{{@index}}: {{title}}
      {{description}}
      
      Acceptance Criteria:
      {{#each acceptanceCriteria}}
      - {{this}}
      {{/each}}

```text

### 嵌套资源引用

```yaml

# 模板可以引用其他资源
sections:
  - name: "Technical Implementation"
    prompt: |
      技术实现细节。
    [[LLM: reference docs/architecture/data-models.md]]
    [[LLM: reference docs/architecture/api-spec.md]]

```text

## 最佳实践

### 模板设计最佳实践

1. **保持结构清晰**:
```yaml

# ✅ 好的模板
sections:
  - name: "Overview"
  - name: "Users"
  - name: "Requirements"
  - name: "Epics"

# ❌ 混乱的模板
sections:
  - name: "Overview"
  - name: "SomeUsers"  # 不一致的命名
  - name: "Detailed Requirements and Technical Stuff"  # 太长
  - name: "Epics and Stories and Tasks"  # 混合概念

```text

2. **提供明确的提示**:
```yaml

# ✅ 好的提示
prompt: |
  定义主要用户群体。
  每个人群包括:
  - 角色描述(1-2句)
  - 主要目标(2-3个要点)
  - 关键痛点(2-3个)

# ❌ 模糊的提示
prompt: |
  写一些关于用户的内容。

```text

3. **合理使用交互**:
```yaml

# ✅ 交互用于需要深入的地方
sections:
  - name: "Epics and Stories"
    elicitation: true  # 需要详细讨论

# ❌ 不必要的交互
sections:
  - name: "Document Metadata"
    elicitation: true  # 元数据不需要交互

```text

### 任务设计最佳实践

1. **步骤清晰明确**:
```markdown

# ✅ 好的任务步骤
### Step 1: Load Configuration
- 加载 core-config.yaml
- 提取 prdVersion
- 提取 prdShardedLocation

### Step 2: Validate Configuration
- 检查配置完整性
- 如果缺失,报告错误
- 如果冲突,报告冲突

# ❌ 模糊的任务步骤
### Step 1: Setup
- 做一些设置
- 处理配置相关的事情

```text

2. **提供明确的输出**:
```markdown

# ✅ 明确的输出
## Outputs
- Story文件: docs/stories/{epic}.{story}.story.md
- 状态: updated to "Draft"
- 检查清单结果: summary

# ❌ 不明确的输出
## Outputs
- Some files
- Updates status
- Checklist results

```text

3. **处理错误情况**:
```markdown

## Error Handling

如果核心配置文件不存在:
- 向用户报告错误
- 提供解决方案(安装BMad)
- HALT 执行

如果Epic文件未找到:
- 向用户报告错误
- 确认文件路径
- 提供重新创建选项

```text

## 总结

BMAD-METHOD 的模板与任务系统是其核心威力:

### 1. 智能模板
- 自包含处理逻辑
- 嵌入AI指令
- 支持复杂逻辑

### 2. 结构化任务
- 明确的步骤
- 清晰的输入输出
- 可重用的设计

### 3. 交互式改进
- 10种启发式动作
- 用户参与度高
- 质量可控

### 4. 灵活协作
- 模板调用任务
- 任务引用资源
- 动态组合

### 5. 最佳实践
- 清晰的结构
- 明确的提示
- 合理的交互

**核心哲学**: 通过智能化的模板和结构化的任务,系统化地生成高质量文档和执行复杂工作流。

这就是 BMAD-METHOD 模板与任务系统的威力。