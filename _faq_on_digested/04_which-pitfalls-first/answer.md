# 新手最容易踩的坑是什么？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：陷阱

## 直接回答

v7 的坑集中在三类：**装态误判**（scope 混装、版本钉死）、**门档错配**（评审档位与风险不匹配）、**越界手改**（dogfood 目录与 setup 拥有的文件）。

## 第一类：装态误判（先防）

| 坑 | 表现 | 解法 |
| --- | --- | --- |
| 项目级 + 全局级混装 | 更新只更一半、skill 被另一个副本遮蔽 | 认真对待 `setup --status` 的 `scope_warning`，二选一 |
| 版本钉死不自知 | `npx skills update` 升不动，行为和文档对不上 | 认出 `pinned` 信号，需要新版就显式换 |
| 忽视 HALT | 版本不符时手改 `_bmad` 绕过 | HALT 是设计：停下让 bmad 修装，协议明说永不绕行 |

## 第二类：门档错配（次防）

| 坑 | 表现 | 解法 |
| --- | --- | --- |
| Fast Lane 全用 `review none` | 省一轮会话，攒一堆没评审的改动 | 有界改动也分风险；动数据/认证的至少 `quick` |
| 小活跑 `route full` | 完整工作流做 typo 修复，成本倒挂 | 机械小修交给宿主裸写，别劳动 build |
| trace 从不跑 | 需求改了没人知道哪些 ticket 失效 | Epic 收尾必跑 `tickets.py trace` |

## 第三类：越界手改（常规防）

| 坑 | 表现 | 解法 |
| --- | --- | --- |
| 手改 dogfood 目录 | 改 `.agents/`、`.claude/`、`_bmad/` 里的安装物，下次 dogfood 全丢 | 改 `skills/` 源，或走 `_bmad/custom/` 覆盖层 |
| 手改 setup 拥有的 config | 直接编辑 `_bmad/config.toml`，被 update 覆盖 | 中央配置的定制写 `custom/config.toml` |
| 定制写错层 | 团队规则写进 `.user.toml`（gitignore），队友看不到 | 分清团队层（入库）与个人层（gitignore） |

## 为什么这个顺序

装态是一切的地基：混装/钉死 → 行为与文档不符 → 你以为的门没生效 → 质量问题被误诊成"方法不行"。从下游修坑是治标。

## 一句话

v4 的坑是"纪律不守"，v7 的坑是"**结构不懂**"——把 [installation-runtime](../../_digested/system/installation-runtime.md) 和 [quality-gates](../../_digested/patterns/quality-gates.md) 读一遍，三类坑全在明处。

## 继续阅读

- [会话模型的变化](../02_why-new-chat/answer.md)：v4 头号坑为何消失
- [门与档位](../06_how-to-cut-cost/answer.md)：档位选择的成本面
