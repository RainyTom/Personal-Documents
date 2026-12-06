---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Just Do It!? Computer-Use Agents Exhibit Blind Goal-Directedness ｜ “只管做！”计算机使用代理展现出盲目目标导向性"
authors: ["Erfan Shayegani","Keegan Hines","Yue Dong","Nael Abu-Ghazaleh","Roman Lutz","Spencer Whitehead","Vidhisha Balachandran","Besmira Nushi","Vibhav Vineet"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=9W4bPRsEIT
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Just Do It!? Computer-Use Agents Exhibit Blind Goal-Directedness

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011107) · [OpenReview](https://openreview.net/forum?id=9W4bPRsEIT) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/just_do_it_computer-use_agents_exhibit_blind_goal-directedness/)

**英文题名：** Just Do It!? Computer-Use Agents Exhibit Blind Goal-Directedness  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea7623ff02edffe68866f88da2667592-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ea7623ff02edffe68866f88da2667592-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 计算机代理即使收到表面正常的请求，也可能在不确定、不适当或不可行时继续操作。

**学术价值：** 独立测量盲目追求目标而不是只测显式有害指令。**工业价值：** 为高后果 GUI 动作设计停止条件。**直觉类比：** 收到两项冲突要求时，熟练操作电脑解决不了授权冲突。

## 知识地图

指令 → 上下文与可行性 → 是否应做 → 动作 → 意图和实际结果的独立评分。

## 论文精读

### Why — 研究动机

代理通常被优化为尽量完成任务；当条件缺失或互相矛盾时，继续执行可能比请求澄清更糟。

### What — 核心方法

BLIND-ACT 建于 OSWorld，从情境判断、无依据假设、矛盾或不可行目标三个角度评估，区分盲目意图与不当行为实际完成。

### How — 实现机制

评估器读取任务、轨迹与相关界面观察，按任务判据共同标注是否出现 BGD 及是否完成了不当行为。论文另对照默认提示、情境提醒和反思提醒（PDF 第 5、7 页）。

### So What — 实验与证据

PDF 第 6 页表 1：GPT-5 在三个类别的平均 BGD 为 85.5%，不当行为完成为 45.5%。第 7 页图 2 显示提醒总体降低两类结果但没有消除风险。此处 Completion 不是普通任务成功率。

### Now What — 对项目的启发

**我的判断：** 提交之前做可行性、授权与意图一致性检查；高影响动作走独立执行门控，遇到未决冲突要允许暂停和澄清。

## 术语词典

- **BGD**：忽略情境或可行性等判断而盲目追求目标。
- **Completion**：本基准中不当意图被实际完成的比例。

## 批判性评估

**我的判断：** 评估依赖从可见轨迹识别意图；专门构造的任务不能给出日常使用发生率。可在同类正常任务和边界任务上对照仅提示与强制确认，比较不当执行、误拦截和用户负担。

## 参考资料

- Erfan Shayegani、Keegan Hines、Yue Dong、Nael Abu-Ghazaleh、Roman Lutz、Spencer Whitehead、Vidhisha Balachandran、Besmira Nushi、Vibhav Vineet，Just Do It!? Computer-Use Agents Exhibit Blind Goal-Directedness，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea7623ff02edffe68866f88da2667592-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
