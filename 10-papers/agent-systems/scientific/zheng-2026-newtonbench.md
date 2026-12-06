---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents ｜ NewtonBench：大语言模型智能体中可泛化科学定律的基准测试"
authors: ["Tianshi Zheng","Kelvin Kiu Wai Tam","Newt Nguyen Kim Hue Nam","Baixuan Xu","Zhaowei Wang","Cheng Jiayang","Hong Ting Tsang","Weiqi Wang","Jiaxin Bai","Tianqing Fang","Yangqiu Song","Ginny Wong","Simon See"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Gk6umqW74m
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010465) · [OpenReview](https://openreview.net/forum?id=Gk6umqW74m) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/newtonbench_benchmarking_generalizable_scientific_law_discovery_in_llm_agents/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0e1c2c40fc245b5fe7251ea33fbb045-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 系统修改已知物理定律，在可查询的仿真系统中要求智能体找出隐藏关系。**学术价值：** 把背记公式、拟合固定数据和主动设计观测区分开。**工业价值：** 可作为研究智能体实验规划的回归测试。**直觉类比：** 不考背公式，改写实验台的规则后让学生自己取数据。

## 知识地图

定律筛选 → 反事实移位 → 仿真环境与观测 → 提交方程 → 符号等价和预测误差双重验收（PDF 第 4 页图 1、第 5–6 页）。

## 论文精读

### Why — 研究动机

经典题有记忆泄漏风险；完全任意的合成式又难以保留科学结构；固定表格则不要求智能体决定如何收集数据。

### What — 核心方法

作者用系统化的定律变化保持问题与已知科学结构的连接，再把目标定律嵌入带辅助规律的动态环境中。题目难度与系统复杂度分别控制。

### How — 实现机制

1. 从经典规律出发构造反事实公式与参数配置（第 4 页 §3.1）。
2. 在虚拟装置中允许代理改变实验输入并观察结果；复杂系统含更多相互关联的规律（第 5 页 §3.2）。
3. 对提交式分别检查结构等价与预测拟合（第 5–6 页 §3.3）。

### So What — 实验与证据

| NewtonBench 配置 | GPT-5 符号准确率 | Gemini-2.5-pro 符号准确率 |
|---|---:|---:|
| 汇总 | 75.9% | 65.4% |
| 最难配置 | 40.3% | 16.7% |

出处：PDF 第 6 页表 2、第 7 页 §4.1；符号准确率是忽略常数数值的结构等价比例。第 7 页图 2 单列观测噪声的影响；第 8–9 页 §4.5 比较代码辅助预算，作者认为部分强模型的下降与过早利用有关，不能直接外推到其他工具。

### Now What — 对项目的启发

**我的判断：** 评估实验助手时可留出会反驳当前首选公式的观测条件，并从日志追踪模型是尝试区分假说，还是只反复拟合已有样本。

## 术语词典

- **反事实规律移位：** 从经典规律系统修改得到的隐藏目标。
- **RMSLE：** 均方根对数误差，用来衡量预测与数据的吻合。

## 批判性评估

**我的判断：** 反事实修改降低直接背记答案的优势，但仍假设所选变换和仿真结构代表科学探索。工具影响也可能混合了预算或交互组织差异。可用未见的变换族、等交互预算和预注册的探索指标做复测。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0e1c2c40fc245b5fe7251ea33fbb045-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
