# Plan 02: 消化层 v7 全量重写（对应 Sync 0002）

> 状态：**已完成（2026-12-22 冻结）**。本文件是这次重写的工作记忆与盘算记录——所有阶段结论、勘察发现、结构决定都先记在这里，改完的页面不回溯补记。完成后本文件冻结，后续修订只留在 git 提交里；上游再次变化时按 MAINTAINING 流程写 0003+，不在本文件续写。

## 盘算：目标结构（v7 视角）

消化层原则不变：digest 只描述当前上游。v4 页面不保留——git `0f467875` 是完整存档，本目录 0002 承载叙事。

```text
_digested/
├── README.md                  # P0 v7 心智模型：bmad 首席幕僚 → Fast Lane / Full Depth → ticket tree
├── MAINTAINING.md             # P0 新事实基线（32 skills / 5 模块 / 六专家 / uv 工具链）
├── system/                    # P1 部件层
│   ├── README.md
│   ├── repo-layout.md         # v7 仓库地图（skills 五模块 / tools Python / docs-site / evals / tests / AGENTS.md 政策）
│   ├── skill-anatomy.md       # SKILL.md frontmatter + scripts(PEP 723) + bmod.toml + customize.toml
│   ├── installation-runtime.md# npx skills add / _bmad/ 运行时 / dogfood / 四平台 hooks / 分支策略
│   ├── customization.md       # _bmad/custom/ + resolve_customization / resolve_config / 升级安全
│   └── ticket-tree.md         # program/initiative/epic/story 容器 + EARS spec + trace
├── patterns/                  # P2 机制层
│   ├── README.md
│   ├── philosophy.md          # v7 重述：首席幕僚 + facilitation engine + 文档即上下文
│   ├── delivery-loop.md       # Fast Lane vs Full Depth（吞并旧 planning-phase + dev-loop）
│   ├── context-engineering.md # ticket sources distill + knowledge.py --digest + 分片(shard-pro)
│   ├── facilitate-engine.md   # create/update/validate 统一引擎 + 模板库
│   ├── quality-gates.md       # bmad-code-review + e2e 生成 + spec_lint + trace + tools/quality.py
│   └── modules-ecosystem.md   # 模块目录 / plugin marketplace / 自定义模块（取代 expansion-packs）
├── agents/                    # P3 角色层
│   ├── README.md              # 情境索引
│   ├── bmad.md                # 首席幕僚（顾问/路由/安装管理）
│   ├── mary.md john.md sally.md winston.md sofia.md amelia.md   # 六专家
│   └── （删除 sm/qa/master/orchestrator 四页——角色不存在）
├── workflows/                 # P4 交付循环层
│   ├── README.md              # 三条路：Fast Lane / Full Depth / 维护与回顾
│   └── anatomy.md             # 交付循环解剖（ticket 生命周期 + 每步技能调用）
├── figures/                   # 不变（当前用内嵌 mermaid）
├── _change_log/               # 0002 已写，下一个编号 0003
└── tools/check_docs.py        # P5 改守卫：32 skills 计数 / 模块覆盖 / bmad-core 引用清零
```

FAQ（P5）：六问保留框架，逐条 v7 复验改写；03（Story 质量）重写为 story ticket + EARS 版。

## 勘察记录（已完成，供各阶段引用）

- 32 skills：core-tools 12 / method 14 / toolsmith 4 / creative 1 / founder 1
- 六专家：Mary(analyst) / Winston(architect) / John(pm) / Sally(ux-designer) / **Sofia(po，原 Sarah)** / **Amelia(dev，原 James)**；sm/qa 无人格（build 吞并、评审独立、QA=e2e 生成）
- `bmad`（core-tools）：首席幕僚，"hey bmad"/"/bmad" 常驻入口，跨模块顾问 + 安装管理
- `bmad-build`：端到端交付（plan→code→review→verify），裸 ticket id 即可开工
- `bmad-facilitate`：所有文档 create/update/validate 的统一引擎
- ticket tree：`program-* / initiative-* / epic-* / story`（`tickets.py` status/trace）；loose 预承诺文档（brief/business-case 等）可先散放后收养
- 运行时脚本：`_bmad/scripts/{knowledge,resolve_customization,resolve_config,list_templates}.py`、`_bmad/method/scripts/tickets.py`
- 定制：`_bmad/custom/`（persona/config/menu 覆盖，`customize.toml` 随 skill 分发）
- 分发：仓库树即安装物（`npx skills add` + 插件市场）；`.agents/ .claude/ _bmad/` 为 dogfood 安装（`tools/dogfood.py` 刷新，禁手改）
- 工具链：Python（PEP 723 + uv），`tools/quality.py` 总闸；四平台 hooks 同步脚本
- 分支：PR → `dev`；`main` 仅发版；`V6.12` 养 v4 遗产
- v7.2 亮点：EARS + ASD-STE100 spec 模型、`spec_lint.py`、`tickets.py trace`、`migrate_v6.py`（v6 项目迁移）

## 待勘察（执行中已消费）

- [x] `bmad` SKILL.md 正文（首席幕僚路由规则）——已入 agents/bmad.md 与 installation-runtime
- [x] `bmad-build` 全文（路由/HALT 协议）——已入 delivery-loop、workflows/anatomy、agents/amelia
- [x] `bmad-facilitate` 调用协议——已入 facilitate-engine
- [x] `docs/how-bmad-works`（官方叙事）——目录确认，术语以 SKILL.md 源为准（未逐页对齐，后续如需可补）
- [x] toolsmith 模块——modules-ecosystem 已覆盖定位；SKILL.md 未逐篇深读（覆盖已足）
- [x] `bmad-ingest` / `migrate_v6.py`——FAQ 05 已引 references/migrate.md 与 CHANGELOG 证据

## 执行结果（P0–P6 全部完成）

- P0 README + MAINTAINING：v7 心智模型与基线（commit b4d1f58e）
- P1 system/ 五页：repo-layout / skill-anatomy / installation-runtime / customization / ticket-tree（26346811）；v4 残留 installer / ide-integration 已补删
- P2 patterns/ 六页：philosophy / delivery-loop / context-engineering / facilitate-engine / quality-gates / modules-ecosystem（d3bc7524）
- P3 agents/ 七页：bmad + 六专家，旧十页删除（13bc772e）
- P4 workflows/ 两页：README（三路线）+ anatomy（138b6fc6）
- P5 FAQ 六问 v7 重写 + check_docs.py v7 守卫（55 页全绿，退出码 0）
- P6 本文件冻结 + 终验提交

## 阶段与完成标准

| 阶段 | 内容 | 完成标准 |
| --- | --- | --- |
| P0 | README + MAINTAINING | 心智模型成立；基线计数与源码一致 |
| P1 | system/ 五页 | 每页引用 v7 源路径；无 bmad-core 残留 |
| P2 | patterns/ 六页 | 同上 |
| P3 | agents/ 七页 | frontmatter 描述与页面一致；四旧页删除 |
| P4 | workflows/ 两页 | Fast Lane/Full Depth 讲清 |
| P5 | FAQ 六问 + check_docs.py | 脚本退出码 0；FAQ 无失效结论 |
| P6 | 提交 | conventional commit；change log 0002 标记完成 |

## 决定记录

1. **不做 v4/v7 双轨**：v4 内容不存档进仓库（git 即存档），避免维护两套真相。
2. **workflows 层不删层**：v4 叫 workflow，v7 对应物是交付循环（Fast Lane/Full Depth），保留目录名讲新内容。
3. **agents/ 以人格命名文件**（mary.md 而非 analyst.md）：v7 的 skill id（bmad-agent-analyst）与人格名绑定稳定，人格名是用户实际称呼。
4. **旧 MAINTAINING 的同步流程保留骨架**：merge → 0003+ 记录 → 改页 → quality 检查（上游的 quality.py 取代旧 check_docs.py 作为上游质量闸；消化层自身守卫仍用 check_docs.py）。
