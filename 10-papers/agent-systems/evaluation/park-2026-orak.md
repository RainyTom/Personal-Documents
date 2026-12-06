---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Orak: A Foundational Benchmark for Training and Evaluating LLM Agents on Diverse Video Games ｜ Orak：用于训练和评估多类型视频游戏中的LLM代理的基础基准"
authors: ["Dongmin Park","Minkyu Kim","Beongjun Choi","Junhyuck Kim","Keon Lee","Jonghyun Lee","Inkyu Park","Byeong-Uk Lee","Jaeyoung Hwang","Jaewoo Ahn","Ameya Sunil Mahabaleshwarkar","Bilal Kartal","Pritam Biswas","Yoshi Suhara","Kangwook Lee","Jaewoong Cho"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=H1ncX6O6Yh
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Orak: A Foundational Benchmark for Training and Evaluating LLM Agents on Diverse Video Games

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010438) · [OpenReview](https://openreview.net/forum?id=H1ncX6O6Yh) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/orak_a_foundational_benchmark_for_training_and_evaluating_llm_agents_on_diverse_/)

**英文标题：** Orak: A Foundational Benchmark for Training and Evaluating LLM Agents on Diverse Video Games



**证据范围：** 全文

## 论文定位

Orak 在多个游戏中复用代理接口，测模型和代理模块的游戏决策能力。学术上适合做模块、模态及微调消融；工程上可检验将游戏状态暴露给代理后的可玩性与延迟。好比棋手拿到规则化棋谱而非屏幕录像，得分主要反映它怎么走，不完全反映它会不会看盘。

## 知识地图

每款游戏提供状态、合法动作和目标；MCP 接上观察与执行；外层可以换零样本、反思、规划或技能管理；环境按本游戏规则结算，竞技场另做对局评估。

## 论文精读

### Why — 研究动机

单一游戏无法区分擅长某类机制与普遍能力。模块设计也会改变结果，需要可固定接口、替换外层策略的实验平台。

### What — 核心方法

统一的是接口和评估管线，不是任务含义。例如 2048 衡量达到目标数块的归一化进度，Baba Is You 未过关时可按子目标给部分分（PDF p.6，§3.1）。游戏分数按该游戏最大值归一化，不能直接看作通关概率。

### How — 实现机制

1. 用各自 MCP 服务读取结构化状态或给定图像输入，并执行动作。
2. 各游戏以 GPT-4o 验证中最表现好的策略作为默认外层；例如 2048 默认直接推断动作，Minecraft 加技能管理和检索（PDF p.7，§5.1）。
3. 按游戏聚合多次试验的归一化得分，再单独对比图像输入、代理模块、微调或对战成绩。

### So What — 实验与证据

| 条件 | 结果 | 定位 |
|---|---|---|
| 默认代理策略 | Gemini 2.5 Pro 在 12 款游戏中 5 款排名第一，平均名次 3.5；每款游戏汇总 3–20 次试验 | PDF p.7，表 3、§5.1–5.2 |
| 实时延迟实验 | 原难度从暂停推理改为实时运行后，参与该对照的模型均得 0 分；不是全部游戏的总体结果 | PDF p.10，表 8(b) |

### Now What — 对项目的启发

**我的判断：** 对游戏 Agent 至少拆开测信息理解、动作选择和响应时限；需要常驻实时角色时，应以真实时钟而不是暂停后的得分做验收。

## 术语词典

- **MCP：** 将游戏状态和动作包装成统一调用接口的协议。
- **专家轨迹：** 从高表现的模型游玩中采集的微调序列，不等同于人类专家操作。

## 批判性评估

**我的判断：** 结构化状态假定接口保留所有任务相关线索，默认策略又由单一模型挑选。论文说明未覆盖完整、未清洗的游戏状态（PDF p.10，Limitations）。可固定游戏和代理策略，对照结构化文本、完整状态和原始画面，并统一实时预算，定位分差来自信息预处理还是决策。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/63506d49e90266a51f21ba8edbd49f46-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
