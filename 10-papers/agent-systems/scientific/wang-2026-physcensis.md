---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "PhyScensis: Physics-Augmented LLM Agents for Complex Physical Scene Arrangement ｜ PhyScensis：用于复杂物理场景布置的物理增强大语言模型智能体"
authors: ["Yian Wang","Han Yang","Minghao Guo","Xiaowen Qiu","Tsun-Hsuan Wang","Wojciech Matusik","Joshua B. Tenenbaum","Chuang Gan"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=aCVfhY4Qen
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# PhyScensis: Physics-Augmented LLM Agents for Complex Physical Scene Arrangement

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008728) · [OpenReview](https://openreview.net/forum?id=aCVfhY4Qen) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/physcensis_physics-augmented_llm_agents_for_complex_physical_scene_arrangement/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/8797d13e5998acfab387d4bf0a5b9b00-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 把自然语言场景要求变成空间和物理谓词，由仿真求出摆放并反馈。**学术价值：** 把图像看起来合理与物体真的能获得支撑分开检验。**工业价值：** 可作为机器人仿真训练场景的生成候选。**直觉类比：** 场景设计师写摆放要求，物理引擎接手试摆。

## 知识地图

用户描述 → 资产与谓词 → 仿真求解 → 反馈修订 → 更密集的场景（PDF 第 5 页图 2）。

## 论文精读

### Why — 研究动机

桌面和柜架的密集布局需要处理接触、遮挡、包含与堆叠。仅靠图像像素点或估计深度，无法验证物体在重力下能否保持位置。

### What — 核心方法

语言模型主导语义和资产选择，求解器负责将谓词落成坐标并验证稳定性。框架以概率编程处理稳定性，同时有兼顾空间关系的启发式策略。

### How — 实现机制

1. 根据描述提出资产与关系（第 5 页图 2）。
2. 求解器结合碰撞与物理仿真寻找摆放；堆叠流程用占用网格启发式生成候选（第 6 页图 3–4）。
3. 求解结果反馈给智能体，由它修订关系或继续增加场景内容。

### So What — 实验与证据

| 方法（共享资产库） | 仿真后平均位移，越低越稳 | 到达成功 | 放置成功 |
|---|---:|---:|---:|
| Architect | 0.405 ± 0.471 | 3/10 | 0/10 |
| 3D-Generalist | 0.033 ± 0.048 | 4/10 | 1/10 |
| PhyScensis | 0.003 ± 0.008 | 9/10 | 3/10 |

出处：PDF 第 8 页表 1；位移在固定仿真时长后计算。到达与放置是论文所列操作结果，不是现实机器人部署成功率。

### Now What — 对项目的启发

**我的判断：** 仿真数据管线应分别验收文本对齐、物理稳定和实际可操作性。表 1 中较高到达成功和较低放置成功同时出现，正说明指标不可互替。

## 术语词典

- **谓词：** 对资产之间应满足何种空间或物理关系的描述。
- **Settle Distance：** 仿真一段时间后资产相对初始位置的平均位移。

## 批判性评估

**我的判断：** 物理可行性以资产碰撞几何和仿真参数为前提；表 1 中操作试验的分母很小，静置稳定也不保证抓取后仍稳定。可留出未见资产、改变摩擦与质量条件，再比较不同控制器下的操作成功和失败类型。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/8797d13e5998acfab387d4bf0a5b9b00-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
