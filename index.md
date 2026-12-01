---
type: concept
status: solid
created: 2026-11-19
updated: 2026-12-01
tags:
  - meta
---

# 科研主页

## 论文阅读清单

![[reading.base]]

清单自动收录 `10-papers/` 下的论文笔记（含子目录），按实际研究目录分组。论文列显示英文原题和中文译名；点击题名可进入笔记。新增或移动笔记后，无需手动更新主页。

启用「科研阅读台」后，从清单左上的视图菜单切换到「毛玻璃阅读台」，即可用每篇右侧的开关标记已读或未读。原生表格仍可使用。

- **标记阅读状态**：在表格的「阅读状态」列修改 `status`。`inbox` / `skimmed` 显示为未读，`read` / `processed` 显示为已读。日常用 `inbox` 和 `read` 切换即可；已有细分状态不必迁移。
- **写评论**：点击论文标题，在该篇笔记正文添加或更新 `## 阅读备注`。评论和论文放在一起，不占用作者主张字段。

## 活跃项目

- [[vector-index-frontier]] — 向量索引前沿（6 轴地图 + 阅读清单 + 词表）
- [[rbac-vector-search]] — RBAC 下的向量检索（策略/分区/撤销/泄漏 + 4 个可证伪问题）
- [[filtered-search-cross-domain]] — 属性、继承、范围与权限过滤的跨领域文献地图
- [[jmf-trajectory-matching]] — IBFTM v8、EPCQP 与 ContactGuard 的轨迹隐私查询文献

## 会议阅读清单

- [[iclr-2026-agent-reading]] — ICLR 2026 LLM Agent 主题论文，按研究问题分类

## 生产线

1. 捕获 → `00-inbox/`
2. 读论文 → `10-papers/`，抽概念 → `20-concepts/`
3. 想法 → `30-ideas/`（带可伪证阈值）
4. 验证 → `40-experiments/`（命令 + 种子 + 口径统一）
5. 成文 → `50-writing/`

## 想法与实验

![[ideas.base]]
![[experiments.base]]

## 最近改动

见 `log.md`。