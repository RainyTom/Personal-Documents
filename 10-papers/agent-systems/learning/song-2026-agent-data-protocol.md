---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Agent Data Protocol: Unifying Datasets for Diverse, Effective Fine-tuning of LLM Agents ｜ Agent数据协议：统一数据集以实现LLM代理的多样化有效微调"
authors: ["Yueqi Song","Ketan Ramaneti","Zaid Sheikh","Ziru Chen","Boyu Gou","Tianbao Xie","Yiheng Xu","Danyang Zhang","Apurva Gandhi","Fan Yang","Joseph Liu","Tianyue Ou","Zhihao Yuan","Frank F. Xu","Shuyan Zhou","Xingyao Wang","Xiang Yue","Tao Yu","Huan Sun","Yu Su","Graham Neubig"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=tG6301ORHd
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Agent Data Protocol: Unifying Datasets for Diverse, Effective Fine-tuning of LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006993) · [OpenReview](https://openreview.net/forum?id=tG6301ORHd) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/agent_data_protocol_unifying_datasets_for_diverse_effective_fine-tuning_of_llm_a/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e79c09f39aca8507f527daad3601b3aa-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10006993)  

**证据范围：** 全文

## 论文定位

- **一句话：** Agent Data Protocol（ADP）在各异的数据源与训练框架之间加一层动作—观察中间表示。
- **学术价值：** 将跨任务监督迁移从“每份数据单独接入”变成可集中比较的问题。
- **工业价值：** **我的判断：** 多团队可维护各自的采集器，却用同一套质量统计和转换入口。
- **直觉类比：** 不要求每家仓库用同一软件，只约定运单上的物品、数量和收件信息怎么填。

## 知识地图

异构日志 → ADP 解析 → 按领域混合轨迹 → 按目标框架转写 → 监督微调与下游评估。

## 论文精读

### Why — 研究动机

网页点击、命令输出与对话虽然都能写成文本，但动作、观测和角色边界不同。把原始对话直接拼在一起，模型可能学到的是源框架的调用语法，而非目标框架中可用的行为。

### What — 核心方法

ADP 用 APIAction、CodeAction、MessageAction 区分调用、代码执行和自然语言；环境反馈则用对应的 observation 保存。它统一的是数据表达，不规定部署时只能用一套工具。

### How — 实现机制

1. 将源轨迹解析成有序的任务、动作与返回；网页工具调用和页面反馈映射到 APIAction 与 WebObservation。
2. 按数据源组织混合，对较大集合下采样，以免少数来源占据多数训练样本。
3. 用框架适配器导出 OpenHands、SWE-Agent 或 AgentLab 所需的训练序列，再用统一 SFT 管线训练（PDF 第 4–7 页）。

### So What — 实验与证据

PDF 第 8 页表 3（同框架、同基座；列为论文 Accuracy）：

| 环境／框架 | 无微调 | ADP 数据 SFT |
|---|---:|---:|
| SWE-bench Verified／SWE-Agent | 0.4% | 20.2% |
| SWE-bench Verified／OpenHands | 2.8% | 20.4% |
| WebArena／AgentLab | 4.5% | 21.0% |
| GAIA／OpenHands | 7.3% | 9.1% |

ADP 训练的收益并不均匀。表中两套 SWE-bench 框架用相同标称基座，但不应用它们的分数替框架本身排名。

### Now What — 对项目的启发

**我的判断：** 先定义能追踪动作、环境返回和来源版本的 schema，再为不同运行框架做独立导出；不要让每个数据集直接绑定训练器。

## 术语词典

- **动作空间：** 框架实际允许调用的操作集合。
- **轨迹适配器：** 在统一表示和指定运行框架的训练序列之间做转换。
- **SFT：** 以已有目标动作或回答作监督的微调。

## 批判性评估

**我的判断：** 可移植性依赖适配器保住工具调用及反馈的语义。表 3 中微调前后也改变了数据量，不能单独识别标准化的贡献。后续应固定训练样本与预算，对比原格式拼接与 ADP 转写，再抽查跨框架转写后动作是否仍可执行。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e79c09f39aca8507f527daad3601b3aa-Paper-Conference.pdf)：第 4–7 页看表示与适配；第 8 页表 3–4 看同基座和既有工作对照。

项目：[[iclr-2026-agent-reading]]。
