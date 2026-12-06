---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "From Single to Multi-Granularity: Toward Long-Term Memory Association and Selection of Conversational Agents ｜ 从单一粒度到多粒度：迈向对话代理的长期记忆关联与选择"
authors: ["Derong Xu","Yi Wen","Pengyue Jia","Yingyi Zhang","Wenlin Zhang","Yichao Wang","Huifeng Guo","Ruiming Tang","Xiangyu Zhao","Enhong Chen","Tong Xu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=i2yIvZARnG
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# From Single to Multi-Granularity: Toward Long-Term Memory Association and Selection of Conversational Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008001) · [OpenReview](https://openreview.net/forum?id=i2yIvZARnG) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/from_single_to_multi-granularity_toward_long-term_memory_association_and_selecti/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/93e444b4a1a64815631c3c74977ee200-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：在多种记忆粒度之间调度检索，而不是事先只选一种切法。
- 学术价值：把历史关联和查询粒度选择放进同一流程。
- **我的判断：** 可以作为对话检索中固定 chunk 方案的对照。
- 类比：问某个原话时翻条目，问完整经历时翻相关章节。

## 知识地图

多粒度记忆单元 → GMM 关联 → 查询相关性分布 → 熵路由 → LLM 筛选答问。

## 论文精读

### Why — 研究动机

切得细容易只找到线索的一角，切得粗又把无关对话一起送进模型；哪种粒度更好取决于查询。

### What — 核心方法

MemGAS 以 Gaussian Mixture Model 聚类并建立新旧记忆关联，用相关性分布的熵选择粒度，随后再做语言模型过滤。

### How — 实现机制

构建多种尺度的记忆表示；按聚类联系把新旧内容归并到相关结构；查询时比较各粒度下的相关性分布并路由，检索后用 LLM 去掉无关内容（PDF 方法节）。

### So What — 实验与证据

LongMemEval-m，GPT-4o 判分（4o-J）：Contriever 为 42.80，MemGAS 为 45.40；对应平均上下文用量为 8,467 与 8,852 token（PDF 第 7 页表 1，GPT-4o-mini 为答案生成器）。第 8 页表 2 单列 Recall@k 和 NDCG@k，便于区分找得到与答得好。

### Now What — 对项目的启发

**我的判断：** 粒度路由不应只优化判分；把输入 token、证据覆盖和端到端延迟一起纳入选择。

## 术语词典

- GMM：用多个高斯分布建模语义簇。
- 熵路由：利用相关性分布的集中或分散程度选择检索尺度。

## 批判性评估

**我的判断：** 熵能描述分布形状但不保证相关性校准。可构造相关性都很低却很集中的查询，在相同检索预算下比较固定粒度、熵路由与有标注的粒度上界。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/93e444b4a1a64815631c3c74977ee200-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10008001)

项目：[[iclr-2026-agent-reading]]。
