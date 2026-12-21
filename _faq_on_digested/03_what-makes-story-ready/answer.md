# Story 怎样才算"能直接开工"？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：质量

## 直接回答

自足：Dev 不问任何人就能开工；验收标准可判定；体量一个会话吃得完。三者缺一就是坏 Story。

## 四条验收线

### 1. 信息来源全部可追溯

Story 里的每个技术决策都应指向 PRD / 架构文档的片段（"数据模型见 docs/architecture/data-models.md#user 表"），而不是 SM 自己编的。对应陷阱：**SM 编造信息**。抽查方法：随机挑一条 Dev Notes，去分片文档里找出处——找不到就打回。

### 2. 验收标准可判定

每条 AC 都能改写成一句"真/假"判据。"优化用户体验"不可判定；"登录错误时页面在 200ms 内显示中文错误提示"可判定。对应陷阱：**验收标准不明确 / 模糊 AC**——同一条坑的两个名字。

### 3. 任务映射完整

Tasks/Subtasks 每一项都标注它服务于哪条 AC（`(AC: 1, 2)`）。没有映射的任务要么是隐藏需求（该进 AC），要么是废物（该删）。

### 4. 体量合适

一个 Story = 一个新会话能吃完的实现单元。跨会话的 Story 会撞上[新对话纪律](../02_why-new-chat/answer.md)——写到一半扔掉上下文，等于宣布这份 Story 失败。超过四五个任务的 Story 通常该拆。

## 文件结构自查

对照模板 `bmad-core/templates/story-tmpl.yaml` 的区块：Status / Story / AC / Tasks / **Dev Notes** / QA Results。SM 只写前五个区块；QA Results 是 Quinn 的领地。草稿阶段 Dev Notes 空着 = 最高优先级打回理由。

## 工具

- SM 自查：`*story-checklist`（`story-draft-checklist.md`）
- 第三方验证：PO 的 `*validate-story-draft {story}`（任务 `validate-next-story.md`）
- 你人工过一遍上面四条线，五分钟够了

## 一句话

坏 Story 的成本不在 SM 那一轮，在 Dev 那个你已经没有上下文的会话里——所以标准要严在批准之前。

## 继续阅读

- [新手最容易踩的坑](../04_which-pitfalls-first/answer.md)：Story 质量坑只是三类之一
- Story 文件 anatomy：[`../_digested/patterns/dev-loop.md`](../../_digested/patterns/dev-loop.md)
- 源码：[`bmad-core/templates/story-tmpl.yaml`](../../bmad-core/templates/story-tmpl.yaml)
