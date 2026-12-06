---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Scaling Agents via Continual Pre-training ｜ 持续预训练中的缩放代理"
authors: ["Liangcai Su","Zhen Zhang","Guangyu Li","Zhuo Chen","Chenxi Wang","Maojia Song","Xinyu Wang","Kuan Li","Jialong Wu","Xuanzhong Chen","Zile Qiao","Zhongwang Zhang","Huifeng Yin","Shihao Cai","Runnan Fang","Zhengwei Tao","Wenbiao Yin","Rui Ye","Yong Jiang","Ningyu Zhang","Pengjun Xie","Fei Huang","Kai Ye","Kewei Tu","Chenxiong Qian","Jingren Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Dru5mm9anE
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Scaling Agents via Continual Pre-training

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010741) · [OpenReview](https://openreview.net/forum?id=Dru5mm9anE) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scaling_agents_via_continual_pre-training/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/26c806d4064fe68e3fb688bb838672fb-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10010741)  

**证据范围：** 全文

## 论文定位

- **一句话：** AgentFounder 先用大规模代理数据做继续预训练，再针对深度检索任务做后训练。
- **学术价值：** 用相同 SFT 数据替换基座，检验代理继续预训练的收益能否跨数据配方保留。
- **工业价值：** **我的判断：** 对有大量检索日志的团队，低成本的局部行动数据可能比先造完整专家轨迹更值得尝试。
- **直觉类比：** 先学如何找资料、读证据和决定下一步，最后才学某家研究部门的成稿规范。

## 知识地图

网页／检索日志／离线知识库 → 问题与局部行动合成 → 从短行动到长上下文的课程 → 代理基座 → 深度检索后训练。

## 论文精读

### Why — 研究动机

完整检索轨迹同时要求规划、多轮搜索、网页读取和证据整合。若主要在后训练才接触这些行为，监督样本既要教基本技能，又要对齐专家的操作方式；按每个问题跑通整条轨迹也有外部调用成本。

### What — 核心方法

论文的 Agentic CPT 把规划行动、基于观察的推理行动以及需要较长资料上下文的训练样本提前纳入语言模型训练。对规划数据，模型生成分析和首步行动即可，无须对所有候选真的调用搜索接口。

### How — 实现机制

1. 从可追溯资料构造问题，并合成分析和首步行动；以造题时已有的知识为参照，筛除不太可能找到所需信息的行动（PDF 第 4 页）。
2. 先建立规划与推理能力，再提高长上下文样本占比；原文报告两阶段总计约 300B tokens，并混入通用数据（PDF 第 6 页）。
3. 将 AgentFounder 基座和原 Qwen 基座分别放入相同后训练数据配方，检验改进是否随 SFT 数据改变而消失（PDF 第 8 页）。

### So What — 实验与证据

同样用 SFT-B（PDF 第 8 页表 3）：

| 基座 | BrowseComp-en | BrowseComp-zh | GAIA | HLE Pass@1 |
|---|---:|---:|---:|---:|
| Qwen3-30B-A3B-Base | 28.6% | 35.6% | 71.8% | 27.0% |
| AgentFounder-30B-Base | 39.9% | 43.3% | 72.8% | 31.5% |

同表中 SFT-A、SFT-C 也给出逐列配对结果。该对照比跨产品榜单更贴近“更换预训练基座后会怎样”。

### Now What — 对项目的启发

**我的判断：** 先把检索首步、工具返回后的推断和最终证据汇总拆开评测。若首步选错就耗尽工具预算，单纯加终稿监督不太可能解决这个具体问题。

## 术语词典

- **CPT：** 从已有模型出发，在新语料上继续做预训练。
- **SFT-B：** 论文用于比较两套基座的后训练数据配方之一。
- **Pass@1：** 只看单次生成是否通过，而不是多次尝试挑最好结果。

## 批判性评估

**我的判断：** 首步行动与已有知识对齐，被用作完整轨迹效用的代理；合理的首步不保证后续检索不会偏航。等量通用 CPT 与等量代理 CPT 的对照更能区分领域数据与额外训练算力的贡献，并可用首步成功率和最终证据覆盖率分别衡量。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/26c806d4064fe68e3fb688bb838672fb-Paper-Conference.pdf)：第 4、6 页看合成与课程；第 7–8 页表 1–3 看检索结果与基座配对。

项目：[[iclr-2026-agent-reading]]。
