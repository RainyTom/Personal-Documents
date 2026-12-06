---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Presenting a Paper is an Art: Self-Improvement Aesthetic Agents for Academic Presentations ｜ 论文呈现是一门艺术：学术演讲的自我提升美学工具"
authors: ["Chengzhi Liu","Yuzhe YANG","Kaiwen Zhou","Zhen Zhang","Yue Fan","Yanan Xie","Peng Qi","Xin Eric Wang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=8NXCwNjFNR
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Presenting a Paper is an Art: Self-Improvement Aesthetic Agents for Academic Presentations

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011206) · [OpenReview](https://openreview.net/forum?id=8NXCwNjFNR) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/presenting_a_paper_is_an_art_self-improvement_aesthetic_agents_for_academic_pres/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d848cb2c84f0bba7f1f73cf232734c40-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：从论文生成叙事、幻灯片和视频，并用专门的审美模型闭环修订。学术价值是把生成质量与反馈能力分开测；制作团队可借鉴内容审查和视觉审查分工。类比：先写讲稿，再请排版编辑指出哪处层级乱，而不是让讲者自行猜测。

## 知识地图

论文 → Storyline 与 Scholar → Design 渲染 → Checker 反馈/修订 → 交付幻灯片与视频；PresAesth 提供审美判断（PDF pp. 2–3，图 1–2）。

## 论文精读

### Why — 研究动机

自动排版能让每页看起来像幻灯片，却未必建立跨页叙事。只让生成器反思也不保证能区分有效修改与表面变化。

### What — 核心方法

EvoPresent 组织从论文到演示的代理流水线；PresAesth 同时学习给分、判断缺陷调整和比较候选版本。基准分别提供论文演示素材与具有审美标签的样本对（PDF pp. 4–6）。

### How — 实现机制

1. Storyline 抽取关键内容组织讲稿；2. Scholar 补充背景或视觉素材；3. Design 渲染幻灯片及视频画面；4. Checker 审核，利用 PresAesth 的反馈修订。PresAesth 使用多任务 GRPO，奖励由输出格式和任务相关正确性组成（PDF pp. 3–5）。

### So What — 实验与证据

PDF p. 7 表 3：在 400 对审美测试样本上，预训练 Qwen2.5-VL-7B 与 PresAesth 的评分 MAE 分别为 1.45、1.33，修订比较准确率分别为 0.542、0.878。MAE 对照参考审美分；比较准确率检查是否选中较佳修订。表 2 另将演示内容和设计分列，不能用审美任务分代替受众理解。

### Now What — 对项目的启发

**我的判断：** 对项目先做两条独立验收线：事实核对对照原论文及图表，视觉核对对照版式规范。两者都通过再纳入视频制作。

## 术语词典

- **GRPO**：利用同一输入的一组候选的相对奖励进行策略优化。
- **修订比较任务**：给定原页和两个修改版本，选择更好的改动。

## 批判性评估

**我的判断：** 主要假设是测试对中的审美偏好可迁移到完整、跨领域的学术叙事；合成缺陷和样本排序未必代表真实听众的认知负荷。下一步可随机安排听众观看等时长版本，盲测要点回忆、事实误解和内容取舍。

## 参考资料

- [Presenting a Paper is an Art: Self-Improvement Aesthetic Agents for Academic Presentations：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/d848cb2c84f0bba7f1f73cf232734c40-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
