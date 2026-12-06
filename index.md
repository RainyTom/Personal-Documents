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

![[reading.base#毛玻璃阅读台]]

清单自动收录 `10-papers/` 的论文并按目录分组。默认显示**中文名、英文名、会议 / 期刊、CCF 评级、年份、状态**；点击题名打开笔记，点击滑块切换「未读／已读」。

会议 / 期刊和年份来自论文笔记。评级参考 [CCF 第七版推荐目录](https://www.ccf.org.cn/Academic_Evaluation/By_category/)，按已核对的会场名称匹配；预印本、Workshop 和未匹配项显示 `—`，不代表该论文质量，也不等同于会场未收录。

如果无法加载毛玻璃视图，可打开 [[reading.base|原生论文清单]]。原生表格同样显示「未读／已读」；没有滑块时，在论文属性里把 `status` 改为 `inbox` 或 `read`。已有的 `skimmed` 归为未读，`processed` 归为已读。
- **写评论**：点击论文标题，在该篇笔记正文添加或更新 `## 阅读备注`。评论和论文放在一起，不占用作者主张字段。
- **读精读报告**：精读已并入 `10-papers/` 每篇论文笔记（论文定位 → 精读 → 术语 → 批判 → 参考），按研究问题查表用 [[reading.base|论文清单]]。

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