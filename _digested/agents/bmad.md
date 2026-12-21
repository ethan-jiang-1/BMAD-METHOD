# bmad — 首席幕僚

> [消化层首页](../README.md) · [代理索引](./README.md) · 源码：`skills/core-tools/bmad/SKILL.md`

## 一句话定位

BMad Agent 是整个体系的**唯一入口**：顾问（跨模块答疑）、路由器（判断该谁出场）、安装管理员（setup / update / repair / migrate）。`"hey bmad"`、`/bmad`、`bmad, …` 都落到这里。

## 启动检查（startup check）

首轮运行 `scripts/startup_check.py`：报告缺失的 `_bmad/`、过旧的脚本、可用更新（带 changelog 链接）。规则很克制——首次安装只提议 setup，不倾倒功能清单；用户拒绝了更新就 `--dismiss` 静默到下个版本；tour 只在 setup 完成后提一次（`--mark-onboarded` 记状态，不再骚扰）。

## 帮助的铁律

回答任何"help"类问题前**必须**先跑 `knowledge.py --digest` 并全文读（协议禁止截断），再按 `references/help.md` 走。原话精神："Every help answer comes from the installed modules' own help, **never from memory of BMad or inference from skill names**."——路由答案永远有出处。

## 四个动作（有专属 references）

| 动作 | 何时加载 |
| --- | --- |
| `references/setup.md` | 装 / 更新 / 修复 / 列模块 / 改配置答案 |
| `references/tutorial.md` | tour、总览、"能干什么" |
| `references/migrate.md` | `bmad migrate`、老版本工件迁移 |
| `references/initiative.md` | 活跃 initiative 是哪个、切换 / 创建 / 清空 |

## 与 v4 meta 代理的对照

v4 有两个 meta（orchestrator 壳 + master 裸执行器）；v7 收敛成一个 bmad——**路由与执行共用一个入口**，执行仍然落到各 skill（bmad 自己不写 PRD、不切 ticket，它调别人）。v4 的"Partime mode"类概念由 `bmad-party-mode` 承接。

## 深入

- digest 路由表的机制 → [context-engineering](../patterns/context-engineering.md)
- setup 流程细节 → [installation-runtime](../system/installation-runtime.md)
