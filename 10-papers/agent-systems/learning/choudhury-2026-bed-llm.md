---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design ｜ BED-LLM：结合LLM与贝叶斯实验设计的智能信息收集方法"
authors: ["Deepro Choudhury","Sinead Williamson","Adam Golinski","Ning Miao","Freddie Bickford Smith","Michael Kirchhof","Yizhe Zhang","Tom Rainforth"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=qyylZMLYT8
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007193) · [OpenReview](https://openreview.net/forum?id=qyylZMLYT8) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/bed-llm_intelligent_information_gathering_with_llms_and_bayesian_experimental_de/)

**英文题名：** BED-LLM: Intelligent Information Gathering with LLMs and Bayesian Experimental Design  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/87eb265e8898a7e245d61f01cea4d906-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：让语言模型提出问题，再用贝叶斯实验设计挑出预期最能缩小不确定性的一道。学术价值是分离语言生成和问询决策。**我的判断：** 它像客服表单背后的分流器，问的是能区分几类真实需求的问题，不是措辞最机灵的问题。

## 知识地图

对话历史 → 相容假设集 → 候选问题及每个假设下的回答分布 → 预期信息增益排序 → 用真实回答更新历史（第 4–5 页图 1）。

## 论文精读

### Why — 研究动机

模型能吐出自然的追问，却常忘了前面排除了哪些可能；更容易忽略另一件事：如果知道真实目标也预测不准答案，这个问题纵然回答多样，也没多少辨识价值。

### What — 核心方法

BED-LLM 显式组合目标信念和响应似然，用回答的边缘熵减掉已知目标时的期望回答熵。两项相减能过滤那些「看着答案很多，其实由噪声造成」的问题。

### How — 实现机制

1. 从 LLM 推测目标假设；以现有问答过滤不相容样本并归一化，不直接把裸 ICL 分布当后验。
2. 根据历史与候选假设，生成有明确选项的备选问题。对各问题估计每个假设下的回答分布，再近似计算 EIG。
3. 把分数最高的问题交给真实答复方，将问答并入历史后进入下一轮（第 4–6 页 §3–4）。

### So What — 实验与证据

第 9 页表 1 的 20 Questions 终局猜中率（±为均值标准误）：

|GPT-4o 题类|只提示|确定性划分 Split|BED-LLM|
|---|---:|---:|---:|
|Animals|45±5.0%|83±3.8%|93±2.6%|
|Celebrities|45±5.0%|63±4.9%|86±3.5%|

第 10 页图 3 则用每位用户的电影推荐平均评分观察偏好引出效果，不把该分数与猜谜准确率相混。

### Now What — 对项目的启发

**我的判断：** 用于需求澄清时，先写明想减小哪种不确定性，例如用户更看重预算还是速度；与业务决策无关的高信息问题不必问。比较时给纯提示与 EIG 打分同样的提问上限，并报告额外推理成本。

## 术语词典

- **假设**：对待推断目标可能取值的表示。
- **似然**：在一个目标假设下，给定问题得到各类回答的概率。
- **EIG**：观察回答前，预计该回答会减少多少目标不确定性。

## 批判性评估

**我的判断：** 机制假设候选假设和回答似然至少覆盖真实目标及其答法。固定答案游戏上的终局成绩不能代表用户表达偏好模糊、回答自相矛盾时的表现。可以逐步注入冲突反馈，并单独统计真目标留存率、每轮额外调用数和最终选择质量。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/87eb265e8898a7e245d61f01cea4d906-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/87eb265e8898a7e245d61f01cea4d906-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
