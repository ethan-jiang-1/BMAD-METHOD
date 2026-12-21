# @agent 语法的真实工作原理

> [消化层首页](../README.md) · 所属层：system

## 核心结论

**BMAD 安装器是一个翻译层**。它将 `.bmad-core/agents/` 中的通用 Agent 定义，转译为每个 IDE 原生配置格式的文件。各 IDE 通过自己的规则/命令系统加载这些文件，从而实现代理激活。

```text
源文件:  .bmad-core/agents/pm.md  (通用 Markdown + YAML 定义)
              ↓
         安装器 (npx bmad-method install)
              ↓
翻译产物: .cursor/rules/bmad/pm.mdc     (Cursor Rules 格式)
         .claude/commands/BMad/agents/pm.md  (Claude 斜杠命令)
         .windsurf/workflows/pm.md      (Windsurf Workflow)
         .clinerules/pm.md             (Cline Rules)
         .roomodes                     (Roo Code JSON 模式)
         ...
```

---

## Cursor 中 `@pm` 的完整工作原理

### 安装阶段

安装器 `setupCursor()` 的源码 (`ide-setup.js` L905-924)：

```javascript
async setupCursor(installDir, selectedAgent) {
  const cursorRulesDir = path.join(installDir, '.cursor', 'rules', 'bmad');
  const agents = selectedAgent ? [selectedAgent] : await this.getAllAgentIds(installDir);
  await fileManager.ensureDirectory(cursorRulesDir);

  for (const agentId of agents) {
    const agentPath = await this.findAgentPath(agentId, installDir);
    if (agentPath) {
      const mdcContent = await this.createAgentRuleContent(agentId, agentPath, installDir, 'mdc');
      const mdcPath = path.join(cursorRulesDir, `${agentId}.mdc`);
      await fileManager.writeFile(mdcPath, mdcContent);
    }
  }
}
```

**做了什么**：
1. 查找 Agent 源文件（优先 `.bmad-core/agents/`，其次 `bmad-core/agents/`）
2. 提取 YAML 定义
3. 生成 `.mdc` 文件（Cursor 专有的规则格式），写到 `.cursor/rules/bmad/`

### 生成的 .mdc 文件内容

`createAgentRuleContent()` 源码 (`ide-base-setup.js` L182-217) 生成的结构：

```markdown
---
description: 
globs: []
alwaysApply: false
---

# PM Agent Rule

This rule is triggered when the user types `@pm` and activates the
Product Manager agent persona.

## Agent Activation

CRITICAL: Read the full YAML, start activation to alter your state
of being, follow startup section instructions, stay in this being
until told to exit this mode:

```yaml

agent:
  name: Pamela
  id: pm
  title: Product Manager
  ...
（从源文件提取的完整 YAML）

```text

## File Reference

The complete agent definition is available in
[.bmad-core/agents/pm.md](mdc:.bmad-core/agents/pm.md).

## Usage

When the user types `@pm`, activate this Product Manager persona
and follow all instructions defined in the YAML configuration above.
```

### 运行时

```text
用户输入: @pm 创建 PRD
    ↓
Cursor Rules 系统匹配 .cursor/rules/bmad/pm.mdc
    ↓
Cursor 将 .mdc 中的 Agent 定义注入上下文
    ↓
连同用户请求一起发送给后端 LLM
    ↓
LLM 采纳 PM 的人格和指令
    ↓
以 PM 身份执行任务
```

**关键点**：Cursor **不会**去搜索 `.bmad-core/agents/pm.md`。它只读取 `.cursor/rules/bmad/pm.mdc`，这个文件已经包含了 Agent 的全部定义。

---

## Claude Code 中 `/pm` 的完整工作原理

### 安装阶段

`setupClaudeCodeForPackage()` 源码 (`ide-setup.js` L1002-1097)：

```javascript
const commandsBaseDir = path.join(installDir, '.claude', 'commands', slashPrefix);
const agentsDir = path.join(commandsBaseDir, 'agents');

for (const agentId of agentIds) {
  const agentPath = await this.findAgentPath(agentId, installDir);
  const commandPath = path.join(agentsDir, `${agentId}.md`);

  if (agentPath) {
    let agentContent = await fileManager.readFile(agentPath);
    let commandContent = `# /${agentId} Command\n\n`;
    commandContent += `When this command is used, adopt the following agent persona:\n\n`;
    commandContent += agentContent;
    await fileManager.writeFile(commandPath, commandContent);
  }
}
```

**重要区别**：Claude Code 使用 **`/pm` 斜杠命令**，不是 `@pm`。

---

## Windsurf 中 `/pm` 的完整工作原理

`setupWindsurf()` 源码 (`ide-setup.js` L1315-1344)：

```javascript
const windsurfWorkflowDir = path.join(installDir, '.windsurf', 'workflows');

for (const agentId of agents) {
  const agentPath = await this.findAgentPath(agentId, installDir);
  if (agentPath) {
    const agentContent = await fileManager.readFile(agentPath);
    let mdContent = `---\n`;
    mdContent += `description: ${agentId}\n`;
    mdContent += `auto_execution_mode: 3\n`;
    mdContent += `---\n\n`;
    mdContent += agentContent;
    await fileManager.writeFile(mdPath, mdContent);
  }
}
```

Windsurf 使用自己的 Workflows 机制加载 `.windsurf/workflows/pm.md`。

---

## Agent 源文件的查找逻辑

安装器查找 Agent 源文件时的优先级（`findAgentPath()` 源码 `ide-base-setup.js` L71-100）：

```javascript
const possiblePaths = [
  path.join(installDir, '.bmad-core', 'agents', `${agentId}.md`),  // 优先
  path.join(installDir, 'bmad-core', 'agents', `${agentId}.md`),   // 其次
  path.join(installDir, 'common', 'agents', `${agentId}.md`),      // 最后
];
```

**注意**：这是**安装器**在安装时查找源文件的逻辑，不是 IDE 运行时的搜索逻辑。IDE 只读取安装器已经生成好的目标文件。

对于扩展包的 Agent，安装器先在扩展包目录查找，找不到则回退到 core。

---

## 与 Web UI 的区别

IDE 集成 和 Web UI 使用是**完全不同的两条路径**：

| 维度 | IDE 方式 | Web UI 方式 |
| ------ | --------- | ----------- |
| **触发** | `@pm` / `/pm`（IDE 原生） | `*agent pm`（BMad Orchestrator 命令） |
| **文件来源** | 安装器生成的 IDE 配置 | 预构建的 `.txt` 捆绑包 |
| **构建工具** | `tools/installer/` | `tools/builders/web-builder.js` |
| **输出位置** | `.cursor/rules/` 等 | `dist/teams/team-fullstack.txt` 等 |
| **代理切换** | 每个 Agent 是独立文件，一次引用一个 | Orchestrator 在单个文件内动态切换 |

---

## 总结

### 之前文档的主要错误

| 错误 | 事实 |
| ------ | ------ |
| Cursor 搜索 `.bmad/agents/pm.md` | 安装器生成 `.cursor/rules/bmad/pm.mdc`，Cursor 读取这个 |
| 所有 IDE 都用 `@` 语法 | 每个 IDE 有不同语法：`@`、`/`、模式选择器等 |
| `.bmad/` 是安装目录 | 正确名称是 `.bmad-core/`（核心内容目录） |
| IDE "自动搜索" Agent 文件 | 安装器预先为 IDE 生成了原生配置文件 |
| Agent 搜索优先级 | 不存在运行时搜索，安装时已完成翻译 |

### 正确的心智模型

```text
              安装时（一次性）              运行时（每次使用）
                  
.bmad-core/agents/pm.md ──→ 安装器翻译 ──→ .cursor/rules/bmad/pm.mdc
                                              ↓
                                        Cursor Rules 系统
                                              ↓
                                    用户输入 @pm → 激活 Agent
```

**安装器是翻译层，不是运行时组件。IDE 使用的是翻译产物，不是源文件。**

---

## 源码参考

| 文件 | 功能 |
| ------ | ------ |
| `tools/installer/config/install.config.yaml` | 所有 IDE 的安装路径和格式配置 |
| `tools/installer/lib/ide-base-setup.js` | Agent 查找 (`findAgentPath`)、`.mdc` 内容生成 (`createAgentRuleContent`) |
| `tools/installer/lib/ide-setup.js` L905-924 | `setupCursor()` — Cursor 安装逻辑 |
| `tools/installer/lib/ide-setup.js` L964-1097 | `setupClaudeCode()` — Claude Code 安装逻辑 |
| `tools/installer/lib/ide-setup.js` L1315-1344 | `setupWindsurf()` — Windsurf 安装逻辑 |
| `tools/installer/lib/installer.js` | 安装流程主函数 |