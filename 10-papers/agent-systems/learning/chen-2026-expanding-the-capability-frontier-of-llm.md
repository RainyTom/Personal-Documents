---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Expanding the Capability Frontier of LLM Agents with ZPD-Guided Data Synthesis ｜ 利用ZPD引导数据合成扩展LLM代理的能力前沿"
authors: ["Xuanzhong Chen","Zile Qiao","Guoxin Chen","Liangcai Su","Zhen Zhang","Xinyu Wang","Pengjun Xie","Fei Huang","Jingren Zhou","Yong Jiang","Ting Chen"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=c5bf47nDx1
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Expanding the Capability Frontier of LLM Agents with ZPD-Guided Data Synthesis

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008542) · [OpenReview](https://openreview.net/forum?id=c5bf47nDx1) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/expanding_the_capability_frontier_of_llm_agents_with_zpd-guided_data_synthesis/)

**英文题名：** Expanding the Capability Frontier of LLM Agents with ZPD-Guided Data Synthesis  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba79fb5c4fe70050752f20c90c5f07ca-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用一个不会独立答题的模型和一个能借助工具解题的智能体，筛出值得训练的跨学科问题。学术价值在于把难度定义为相对于解题系统的能力差，而不是题面长短。**我的判断：** 工业上可将它用作训练题库的更新规则，类似给学员挑「查资料就能解、闭卷不会」的练习。

## 知识地图

文档证据 → 多来源种子 QA → 工具参与的迭代改题 → 双系统验题 → 预训练材料／后训练轨迹／待审核题。ZPD Exam 把相同的难度原则用于诊断评测（第 3–5 页，图 2、§3）。

## 论文精读

### Why — 研究动机

难题未必有训练价值：过易的题只能重复参数知识，工具也做不出的题则可能没有可靠轨迹。研究关心的是中间那条能力带。

### What — 核心方法

AgentFrontier Data Engine 把「最近发展区」操作化：无工具的 LKP 答不对，带工具的 MKO 能答对，才算对当前配对有价值的前沿题。

### How — 实现机制

1. 清洗文档并切块，以向量检索和重排组合主题相关的材料，合成需要融合信息的种子问答。
2. 用工具型智能体不断提高解题链复杂度，将上轮问答作为下一轮改编输入。
3. 自动裁判先验证 LKP；答对的题分给继续预训练。LKP 答错则让 MKO 独立尝试；至少一次正确的样本进入后训练，其余送专家排查过难或错误题，最后做语义去重（第 3–4 页，§2）。

### So What — 实验与证据

第 7 页表 2 在相同 Qwen3-8B backbone、开启工具的设置下，AgentFrontier 训练集在 HLE 文本题的准确率为 18.8±1.32，MiroVerse 为 15.0±1.28；在 ZPD Exam-v1 上则是 AgentFrontier 86.8±0.92、TaskCraft 87.5±0.85。表中 ± 为论文报告的置信区间。结果支持其在外部困难问答上的收益，不支持「同源测验也一定最高」。

### Now What — 对项目的启发

**我的判断：** 给训练题附上不带工具、带工具两套解题记录和裁判依据。升版时重跑难度筛选，把旧前沿题移到巩固集，而非让题库规模替代难度诊断。

## 术语词典

- **LKP / MKO**：分别充当独立解题参照和能力增强参照。
- **Best-of-N**：由多次独立解题是否至少一次成功来判定可解性。

## 批判性评估

**我的判断：** 难度假设依赖具体模型、工具和裁判的组合；表 4（第 8 页）显示换配对会改变样本产率及工具使用。单次判定和多次验证也不对称，因而难以区分工具效应与采样预算效应。后续可以固定 backbone 与采样次数，只切换工具权限，再请专家盲审分歧样本。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba79fb5c4fe70050752f20c90c5f07ca-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ba79fb5c4fe70050752f20c90c5f07ca-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
