---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WebSailor-V2: Bridging the Chasm to Proprietary Agents via Synthetic Data and Scalable Reinforcement Learning ｜ WebSailor-V2：通过合成数据和可扩展强化学习跨越专有代理的鸿沟"
authors: ["Kuan Li","Zhongwang Zhang","Huifeng Yin","Rui Ye","Yida Zhao","Liwen Zhang","Litu Ou","Ding-Chu Zhang","Xixi Wu","Xinmiao Yu","Jialong Wu","Xinyu Wang","Zile Qiao","Zhen Zhang","Yong Jiang","Pengjun Xie","Fei Huang","Zhi-Qin John Xu","Shuai Wang","Minhao Cheng","Jingren Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=HuP16O5SJf
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WebSailor-V2: Bridging the Chasm to Proprietary Agents via Synthetic Data and Scalable Reinforcement Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010357) · [OpenReview](https://openreview.net/forum?id=HuP16O5SJf) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/websailor-v2_bridging_the_chasm_to_proprietary_agents_via_synthetic_data_and_sca/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/9760f18785acf535321e50405fd36578-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** 用稠密知识图合成更复杂的搜索题，再用模拟与真实工具环境分工完成后训练。**学术价值：** 同时讨论监督信号的结构与 rollout 环境的稳定性。**工业价值：** 提供先低成本迭代、再接真实工具的研发分工。**直觉类比：** 在风洞里调方案，最后到真实环境试飞。

## 知识地图

稠密关系图 → 子图采样/生成 QA → SFT 冷启动 → 模拟中验证训练设计 → 受管理的真实环境训练。

## 论文精读

### Why — 研究动机

沿单条线索链查找和在相互交叉的候选中消除歧义不是同一能力。与此同时，直接用外部网页 API 做所有训练实验，会受响应波动、费用和限流影响。

### What — 核心方法

SailorFog-QA-V2 组织环状、交叉连接的实体关系，并从歧义结构中提问；双环境不是简单地将离线检索当作实时网页替代品，而是分别服务于算法迭代和最终策略。

### How — 实现机制

（1）扩展图时建立额外交叉边；（2）随机游走采样局部结构，按拓扑中不同角色分配出题焦点；（3）SFT 建立可用初始策略；（4）在离线 Wikipedia 模拟器试验 RL 设置，再用管理后的真实工具训练，结合训练表现更新数据筛选（PDF 第 3–6 页）。

### So What — 实验与证据

同一 Qwen3-30B-A3B 系列的 Pass@1（单次作答正确率分数；PDF 第 8 页表 1）：

| 阶段 | BrowseComp-EN | BrowseComp-ZH | HLE |
|---|---:|---:|---:|
| SFT | 24.4 | 28.3 | 23.9 |
| RL | 35.3 | 44.1 | 30.6 |

这一对照可以读出整套 RL 后训练的变化，不能把差值单独归给新的图结构。

### Now What — 对项目的启发

**我的判断：** 训练诊断中应分别报告证据交叉程度、工具失败率、策略成功率，以免把模拟环境的稳定响应误认成模型的容错能力。

## 术语词典

- **稠密知识图：** 实体节点之间包含多条交叉关系，不只覆盖树状分支。
- **双环境 RL：** 离线模拟用于验证配置；真实工具环境用于最终训练。

## 批判性评估

**我的判断：** 模拟器作为风洞依赖相对训练趋势能迁移的假设；主结果不能拆开图拓扑、题目质量与环境管理。可用同一模型、题量和 rollout 预算做图结构 × 环境的交叉实验，再按超时和过期网页分层复测。

## 参考资料

- [WebSailor-V2: Bridging the Chasm to Proprietary Agents via Synthetic Data and Scalable Reinforcement Learning · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9760f18785acf535321e50405fd36578-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
