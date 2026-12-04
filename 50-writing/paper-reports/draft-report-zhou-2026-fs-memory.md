---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: vector-index-frontier
---

# 文件系统记忆论文精读 | 目录整理降低了搜索成本，但正确率没有同步上涨

**原题：** Filesystem-Based Memory for LLM Agents: Organization, Evolution, and Sustainability  
**作者：** Sizhe Zhou、Sheldon Yu、Hui Wei、Junda Wu、Siru Ouyang、Yizhu Jiao、Shijia Pan、Julian McAuley、Yu Zhang、Tong Yu、Jiawei Han  
**发表：** arXiv v1，2026  
**来源：** [论文页面](https://arxiv.org/abs/2607.26637)  
笔记：[[zhou-2026-fs-memory]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 分别测量谁负责组织、组织时保留什么，以及搜索者是否从目录结构获益。
- **学术价值：** 将记忆构建、在线查询和答题质量纳入同一实验矩阵。
- **工业价值：** 为 Markdown 记忆库提供成本拆账方式；是否继续整理，应看查询量及证据是否容易在整理中丢失。
- **直觉类比：** 图书馆的目录可能让找书更便宜，但把原文改写成摘要也可能删掉解题线索。

## 知识地图

源材料流 → 不整理、只重组或增量策展 → 探索文件与分块检索的对照 → 正确性、引文支持和 token 成本分账。

## 论文精读

### Why — 研究动机

文件树已是 agent 工作环境的一部分，但它不是天然高质量的索引。随着材料增长，维护者既要处理冲突和过时事实，又要避免把日后才有用的细节压缩掉。论文问的是组织本身能否带来可测收益（§§1–3）。

### What — 核心方法

在对话回忆与经验技能场景分别研究文件组织；对话侧包括原样文件、目录化、保留内容式重组、压缩式重组与增量互助策展等变体，另以 chunk retrieval 和 closed-book 作参照（§3）。

### How — 实现机制

管理 agent 用通用文件工具编辑结构，搜索 agent 再从存储中取证。对照把保留原内容的布局调整和带丢失风险的内容压缩分开；作者另报建库支出、搜索工具轮次、缓存与非缓存 token（Tables 2–3）。

### So What — 实验与证据

PersonaMem 128k 上，原样文件需 3.9 美分/题，保留内容式重组需 1.6，chunk retrieval 需 1.3（Table 2，论文部署定价）；对应正确率分别为 69.0%、59.5%、66.7%（Table 1）。因此 1.6 不是同等质量下的严格优势。Table 1 里目录化在同一列高于原样文件，说明也不能把总体结论理解成“每个变体都更差”。

### Now What — 对项目的启发

**我的判断：** [推断] 文件原样保留，语义索引作为可重建视图；在相同模型和查询集合上，分别比较目录遍历与 chunk 检索，并把构建成本摊到真实查询量，而不是只比较单次平均 token。

## 术语词典

- **Verbatim dump：** 原样存放源会话文件。
- **Reorg. (preserve)：** 移动和重组，不将原内容改写成摘要。
- **Attribution support：** 对答案引用证据支持程度的评价，与答案正确性不同。

## 批判性评估

**我的判断：**

- **假设：** [推断] 只在读者能从布局利用有效提示、且材料没有被误删时，整理可能换来质量收益。
- **实验：** PersonaMem 按选项精确匹配，LoCoMo 的评审复测显示小差距有评审波动（Table 1 注）。
- **边界：** 查询成本依赖模型、缓存价格、文件工具和任务，不可直接移作生产报价。
- **后续工作：** [推断] 用相同答案目标比较分层检索与纯向量检索，并单独追踪因策展被遗漏的证据。

## 参考资料

- [论文页面](https://arxiv.org/abs/2607.26637) · [原文 PDF](../../11-papers-pdf/agent-memory/zhou-2026-fs-memory.pdf) · [[zhou-2026-fs-memory|原始笔记]]
- §§3–4；Tables 1–3（正确性、在线搜索与建库）；Table 5（技能场景）。
