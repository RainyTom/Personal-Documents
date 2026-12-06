---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Modeling Others' Minds as Code ｜ 将他人思维建模为代码"
authors: ["Kunal Jha","Aydan Yuenan Huang","Eric Ye","Natasha Jaques","Max Kleiman-Weiner"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=vHXo7xIer6
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Modeling Others' Minds as Code

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006823) · [OpenReview](https://openreview.net/forum?id=vHXo7xIer6) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/modeling_others_minds_as_code/)

**英文标题：** Modeling Others' Minds as Code  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6edd46d69ef91f4555d67f7b321d6902-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6edd46d69ef91f4555d67f7b321d6902-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 将观察到的行为解释为一组候选程序，并随新动作更新其权重。

**学术价值：** 在直接行为克隆和认知逆规划之外引入程序假设。**工业价值：** 可用于模拟环境中协作行为预测。**直觉类比：** 边观察边给不同剧本加减权，而非给演员贴固定标签。

## 知识地图

观察轨迹 → LLM 合成程序 → 回放匹配动作 → 贝叶斯更新 → 预测。

## 论文精读

### Why — 研究动机

行为克隆依赖覆盖状态空间的样本；以隐含奖励和信念逆推行动又可能需要昂贵的在线推理。例行行为有时只需要少量带状态的规则。

### What — 核心方法

ROTE 把人的行为常规表示为可执行程序。模型对多种解释保留不确定性，不把最先生成的程序当作真相。

### How — 实现机制

将历史送入 LLM，生成候选 Python 程序；通过观测与候选程序预测的动作更新其似然和权重；用加权候选预测后续动作（PDF 第 4 页图 2）。

### So What — 实验与证据

Construction 网格世界中，未向 ROTE 提供手工生成行为程序，其单步和多步准确率均超过文中的算法基线（PDF 第 7 页图 3a）。在部分可观测的 Partnr，ROTE 的下一高层工具预测准确率也高于行为克隆、AutoToM 与 NLLM（第 7–8 页图 5）；这不是低层动作预测。

### Now What — 对项目的启发

在协作模拟里引入多个可审查的例行任务脚本，以错误检测和不确定性提示辅助协作，不把预测当成用户授权。

## 术语词典

- **行为程序：** 根据观测和内部状态产生动作的可执行假设。
- **贝叶斯权重：** 候选假设经过证据更新后的相对可信度。

## 批判性评估

**我的判断：** 必须有候选程序覆盖行为的关键结构。当前证据来自网格轨迹与模拟家务，尚不能说明突变偏好下的可靠性。可人为切换任务目标，看模型多久修正后验，并报告弃权与错误的关系。

## 参考资料

- [ICLR 2026 Proceedings：Modeling Others' Minds as Code](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6edd46d69ef91f4555d67f7b321d6902-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6edd46d69ef91f4555d67f7b321d6902-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
