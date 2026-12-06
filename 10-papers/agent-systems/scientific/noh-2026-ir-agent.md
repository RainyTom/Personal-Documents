---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "IR-Agent: Expert-Inspired LLM Agents for Structure Elucidation from Infrared Spectra ｜ IR-Agent：结构解析方法"
authors: ["Heewoong Noh","Namkyeong Lee","Gyoung S. Na","Kibum Kim","Chanyoung Park"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=6bthH14pD8
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# IR-Agent: Expert-Inspired LLM Agents for Structure Elucidation from Infrared Spectra

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011365) · [OpenReview](https://openreview.net/forum?id=6bthH14pD8) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/ir-agent_expert-inspired_llm_agents_for_structure_elucidation_from_infrared_spec/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/180d4373aca26bd86bf45fc50d1a709f-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** IR-Agent 从实验红外谱提出分子结构候选，再用分工代理整合峰表与谱库证据。 **学术价值：** 在同一结构匹配任务下比较端到端预测、单代理和证据分工。 **工业价值：** 可作为常规材料分析的候选审阅工具设计参考，而不是自动鉴定凭证。 **直觉类比：** 一位分析员查峰表，一位查历史谱库，复核员整理两人的意见并改写候选清单。

## 知识地图

实验红外谱 → 结构翻译器提名；并行的峰表解释与相似谱检索分别提供局部、全局证据 → 最终专家综合并排序（图 1）。

## 论文精读

### Why — 研究动机

红外谱容易测量，但官能团线索并不能唯一确定整分子。传统分类器回答「有哪些局部结构」，而论文要回答「哪些完整结构最值得复核」，还希望容纳额外的化学信息（PDF 第 1–2 页）。

### What — 核心方法

保留训练好的 Transformer 作为红外谱至 SMILES 的翻译器；大模型代理负责使用外部证据补充、修订甚至重新生成候选，而非直接替代谱图到结构的模型（§3–4）。

### How — 实现机制

1. 翻译器以 beam search 产生初始结构清单。
2. TI Expert 根据谱峰和吸收参考表解释局部结构；Ret Expert 从训练谱库检索相似谱，归纳整体结构特征。
3. SE Expert 同时读取两份分析和原候选，输出结构排序。若有额外化学信息，可把简短描述追加到各代理提示中，无须因此改动代理架构（图 1，§4.4）。

### So What — 实验与证据

NIST 的 9,052 条实测 IR 谱按 80/10/10% 随机切分。Top-K 是转为 InChI 后，前 K 个候选包含正确结构的比例；下表为三次独立实验的平均值（PDF 第 7 页，表 1、§5.1）。

| 方法 | Top-1 | Top-10 |
|---|---:|---:|
| Transformer | 0.098 | 0.176 |
| o3-mini 单代理 | 0.087 | 0.197 |
| o3-mini 多代理 | 0.103 | 0.216 |

GPT-4o-mini 的多代理 Top-10 为 0.176，与 Transformer 持平（同表）：分工的结果仍取决于底座及指标。

### Now What — 对项目的启发

**我的判断：** 对普通材料鉴定辅助系统，应保存每条候选分别受哪类信号支持；证据相互冲突时，交还实验人员复核，而不是仅展示第一名。

## 术语词典

- **SMILES / InChI：** 分子结构的字符串表示；论文通过 InChI 归一后判断候选是否精确匹配。
- **峰表 / 谱库：** 前者给出局部振动的经验对应关系，后者保存带结构标签的既有测量谱。

## 批判性评估

**我的判断：** 随机切分的结论依赖训练谱库对测试样本有代表性，不能回答在未见骨架或仪器迁移条件下是否可靠。附录 D（PDF 第 24 页）也指出峰形、峰强和翻译器依赖。后续可在普通参考材料上按骨架和测量设备分组留出，固定推理预算，分别测翻译器召回、代理重排和拒答校准。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/180d4373aca26bd86bf45fc50d1a709f-Paper-Conference.pdf)：图 1、§4.4、§5、附录 D。

项目：[[iclr-2026-agent-reading]]。
