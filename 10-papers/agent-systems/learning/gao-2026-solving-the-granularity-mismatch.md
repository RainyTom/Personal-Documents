---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Solving the Granularity Mismatch: Hierarchical Preference Learning for Long-Horizon LLM Agents ｜ 解决粒度不匹配问题：用于长期LLM代理的层级偏好学习"
authors: ["Heyang Gao","Zexu Sun","Erxue Min","Hengyi Cai","Shuaiqiang Wang","Dawei Yin","Xu Chen"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=s8usvGHYlk
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Solving the Granularity Mismatch: Hierarchical Preference Learning for Long-Horizon LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007086) · [OpenReview](https://openreview.net/forum?id=s8usvGHYlk) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/solving_the_granularity_mismatch_hierarchical_preference_learning_for_long-horiz/)

**英文题名：** Solving the Granularity Mismatch: Hierarchical Preference Learning for Long-Horizon LLM Agents  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6dcf277ea32ce3288914faf369fe6de0-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：在整条轨迹和单步决策之间加入动作组，用分阶段课程训练长程智能体。学术价值是把归因落到有语义的子任务。**我的判断：** 工业上适合试在已有验收奖励和专家示例的重复工作流，像批改解题过程，而非只看答案或逐字给分。

## 知识地图

专家行为克隆 → 轨迹／决策点／动作组的偏好对 → 双轴课程控制动作组样本 → 三层 DPO 与行为克隆联合优化（第 4 页图 2）。

## 论文精读

### Why — 研究动机

终局标签稳定，却难指出哪段操作值得保留；在每个决策点都依靠少量 rollout，又很难识别要连续几步才显现的效果。动作组试图补上两者之间的监督粒度。

### What — 核心方法

HPL 将专家轨迹分成子任务片段，构造相同上下文下的替代动作组，按后续模拟回报估计偏好。对比的是动作序列，不是人为补写的步骤评分。

### How — 实现机制

1. 专家示例做行为克隆得到参考策略；采样整条替代轨迹及共享前缀后的替代后缀，构造全局和决策点数据。
2. 对专家轨迹用定长、固定组数、不确定性或语义分段；参考策略产生对照片段，Monte Carlo 延续 rollout 估计组回报（第 5–6 页 §3.3）。
3. 用组长和估计回报差排课程：短且差异显著的样本先学，再扩展到更长、差异更细微的样本。最终联合优化行为克隆和三种 DPO 损失（第 6–7 页图 3、式 8–9）。

### So What — 实验与证据

第 8 页表 1：在 Qwen2.5-7B-Instruct 上，ALFWorld unseen 成功率，语义分段 HPL 为 84.08%，轨迹偏好 ETO 为 77.86%，决策点偏好 IPR 为 78.11%（论文以 3 个随机种子评估）。第 9 页表 2 的课程消融中，同 backbone 的 ALFWorld unseen 成功率为 HPL 86.57%、静态混合 82.84%，应在该表口径内比较，不能与表 1 混用。

### Now What — 对项目的启发

**我的判断：** 为长工作流保存自然子任务的起讫状态，构建「同一前缀、不同片段」的对照样本。先检查片段能否对应明确验收结果，再决定是否需要 LLM 分段。

## 术语词典

- **DPO**：相对于参考策略，提高优选轨迹或片段的相对似然。
- **双层课程**：按动作组长度与优劣回报差，逐阶段扩大训练样本覆盖。

## 批判性评估

**我的判断：** HPL 假设语义分段或长度能给出合理归因单元，而回报差能够刻画分辨难度。表 1 的不同分组在不同任务上各有表现；不能由汇总指标断定语义边界本身最重要。后续用相同 rollout 总预算、同片段长度分布，对比随机边界与人工子任务边界，并测每种边界的标签方差及长轨迹成功率。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6dcf277ea32ce3288914faf369fe6de0-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6dcf277ea32ce3288914faf369fe6de0-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
