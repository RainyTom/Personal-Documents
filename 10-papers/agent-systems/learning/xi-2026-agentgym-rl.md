---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "AgentGym-RL: An Open-Source Framework to Train LLM Agents for Long-Horizon Decision Making via Multi-Turn RL ｜ AgentGym-RL：通过多回合强化学习训练大语言模型代理进行长期决策的开源框架"
authors: ["Zhiheng Xi","Jixuan Huang","Chenyang Liao","Baodai Huang","Jiaqi Liu","Honglin Guo","yajie yang","Rui Zheng","Junjie Ye","Jiazheng Zhang","Wenxiang Chen","Wei He","Yiwen Ding","Guanyu Li","Zehui Chen","Zhengyin Du","Xuesong Yao","Yufei Xu","Jiecao Chen","Tao Gui","Zuxuan Wu","Qi Zhang","Xuanjing Huang","Yu-Gang Jiang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ZgCCDwcGwn
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# AgentGym-RL: An Open-Source Framework to Train LLM Agents for Long-Horizon Decision Making via Multi-Turn RL

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008785) · [OpenReview](https://openreview.net/forum?id=ZgCCDwcGwn) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/agentgym-rl_an_open-source_framework_to_train_llm_agents_for_long-horizon_decisi/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1571ce1ff735be4551db50887043726e-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10008785)  

**证据范围：** 全文

## 论文定位

- **一句话：** AgentGym-RL 把环境、代理与 RL 训练解耦，ScalingInter-RL 则从短交互开始，分阶段扩大回合预算。
- **学术价值：** 将外部交互回合数作为可以单独调节的训练轴，而不是与内部推理长度混用。
- **工业价值：** **我的判断：** 可为已有仿真器建立共用的训练和对照评测接口，先验证短程操作，再投入长任务采样。
- **直觉类比：** 先在小场地里练会观察和掉头，再到复杂路线学习什么时候值得绕远。

## 知识地图

环境服务与客户端 → 代理观察／动作循环 → 多轮轨迹 → RL 更新 → 分阶段增加交互预算。

## 论文精读

### Why — 研究动机

允许模型多想不代表它能获得更多外部信息；但从一开始就允许长交互，弱策略也可能反复执行不会推进任务的动作，使采样更贵、奖励更难归因。

### What — 核心方法

框架提供可替换的环境与策略训练组件。ScalingInter-RL 在训练时调度最大互动范围，让早期策略先在短轨迹得到基本行为反馈，后续再练习探索、纠错和多步推进。

### How — 实现机制

1. 环境以客户端—服务器接口暴露观察、可用动作、执行和重置；代理在这些接口上封装推理—行动循环（PDF 第 4 页）。
2. 在短交互上限内采样轨迹，按选定 RL 算法用任务奖励更新代理。
3. 将已有策略用于后续学习阶段，提高可交互回合上限，继续采样，而不是把“长轨迹”机械地替换为更多内部 token。

### So What — 实验与证据

PDF 第 9 页表 4 比较相同算法和 7B 设置下的评估分数：

| RL 算法 | TextCraft：固定框架 → ScalingInter | SciWorld：固定框架 → ScalingInter |
|---|---:|---:|
| PPO | 68.00 → 71.00 | 10.83 → 25.69 |
| REINFORCE++ | 73.00 → 77.00 | 13.63 → 26.14 |

第 9 页图 8 另外对比了固定回合与阶段方案的训练奖励、累计交互和训练时间。任务分数不能读成所有领域都获得相同增益。

### Now What — 对项目的启发

**我的判断：** 对新仿真环境先做短程动作验收和错误归类；等短程行为稳定，再提高回合预算，观察新增交互是在探索还是在原地打转。

## 术语词典

- **Rollout：** 代理在环境中的一轮完整交互记录。
- **交互跨度：** 一次任务允许的外部动作回合数，不等于文本推理长度。
- **GRPO：** 通过一组策略采样轨迹的相对表现构造优势信号的优化方法。

## 批判性评估

**我的判断：** 课程假设短阶段所学技能能迁移到长任务；如果关键奖励只有很晚才出现，短阶段可能练出错误的停止习惯。建议在只有终局奖励和有中间反馈的任务上分别做对照，固定总 rollouts 与环境动作数，检查阶段调度是否仍改善长程成功。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1571ce1ff735be4551db50887043726e-Paper-Conference.pdf)：第 4–6 页看模块与课程；第 8 页表 2、第 9 页图 8 与表 4 看算法与开销。

项目：[[iclr-2026-agent-reading]]。
