---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Open Data Synthesis for Deep Research ｜ 深度研究用开放数据合成"
authors: ["Ziyi Xia","Kun Luo","Hongjin Qian","Siqi Bao","Zheng Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=2c9TjRbAib
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Open Data Synthesis for Deep Research

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011720) · [OpenReview](https://openreview.net/forum?id=2c9TjRbAib) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/open_data_synthesis_for_deep_research/)

英文标题：Open Data Synthesis for Deep Research  
作者：Ziyi Xia、Kun Luo、Hongjin Qian、Siqi Bao、Zheng Liu  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6818dcc65fdf3cbd4b05770fb957803e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** InfoSeek 把深度检索问题写成分层约束满足问题，从网页自动合成有依赖结构的问答数据。
- **学术价值：** 可区分需要解决的子问题数量与题目表面的长短，并检查约束有没有真正增加难度。
- **工业价值：** **我的判断：** 可借其构题方式为特定领域生成题库，而不是高成本地逐道人工编写。
- **直觉类比：** 先画出侦探推理的证据树，再把树的入口改写成谜题，但不把谜底或捷径直接写在题干里。

## 知识地图

种子网页 → 扩散得到探索树 → 采样子树、逆向重建约束 → 筛掉有歧义或有捷径的问题 → 训练搜索 Agent。

## 论文精读

### Why — 研究动机

堆叠多个问题不一定等于深度研究：如果子问题互不依赖，或一条特征就能唯一命中，模型无需学会有层次地搜索（PDF 第 3–6 页）。

### What — 核心方法

HCSP 把根节点答案定义为需要同时满足的条件，其中部分条件本身必须解子问题才能落地。Diffusion–Retrospection 把生成结构和把结构写成问题分开（PDF 第 3–5 页 §2.1–2.3）。

### How — 实现机制

1. 从网页种子向外探索，通过新增相关实体或模糊父节点的线索，构成带关系的搜索树。
2. 采样一棵子树并反向组织题目：叶边直接贡献条件，内部子节点先写成子问题，再递归嵌入根问题。
3. 排查约束不足（多个答案都可能）和约束冗余（单个条件泄露答案），然后将合成数据用于监督微调或强化学习等模型优化（PDF 第 5–7 页）。

### So What — 实验与证据

PDF 第 6 页表 2 记录了 52,138 个问答对。第 8 页表 4 的 BrowseComp-Plus 使用 BM25：InfoSeeker-3B 的准确率为 15.3%、平均调用 8.24 次；WebSailor-3B 行为 4.3%、5.41 次。两者是同基准、同检索器的系统比较，调用预算和训练方式并未因此对齐；准确率不能解释为每次调用效率。

### Now What — 对项目的启发

**我的判断：** 将约束树、支持来源和自然语言题目一起保存；做抽样质检时，测试删掉一条关键分支后是否真的改变可解性。

## 术语词典

- **HCSP：** 分层约束满足问题；某些约束要先解子问题才能实例化。
- **BM25：** 依据查询词与文本匹配程度排序的检索方法；并不代表实际网页浏览环境。

## 批判性评估

**我的判断：** 树结构假定依赖可以分解；现实问题还会遇到循环核实、证据冲突和不断变化的来源。表 4 的对照也未单独识别层次设计带来的贡献。可用同规模、同来源、同基座的数据，对比平铺条件与分层条件，并加入资源缺失和互相矛盾的来源切片。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6818dcc65fdf3cbd4b05770fb957803e-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
