---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ScaleCUA: Scaling Open-Source Computer Use Agents with Cross-Platform Data ｜ ScaleCUA：跨平台数据支持开源计算机使用代理的扩展"
authors: ["Zhaoyang Liu","JingJing Xie","Zichen Ding","Zehao Li","Bowen Yang","Zhenyu Wu","Xuehui Wang","Qiushi Sun","Shi Liu","Weiyun Wang","Shenglong Ye","Qingyun Li","Zeyue Tian","Gen Luo","Xiangyu Yue","Biqing Qi","Kai Chen","Bowen Zhou","Yu Qiao","Qifeng Chen","Wenhai Wang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yBFUqdJFZn
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ScaleCUA: Scaling Open-Source Computer Use Agents with Cross-Platform Data

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006583) · [OpenReview](https://openreview.net/forum?id=yBFUqdJFZn) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scalecua_scaling_open-source_computer_use_agents_with_cross-platform_data/)

**证据范围：** 全文

## 论文定位

**一句话：** 用人和代理共同采集跨系统轨迹，把结构、定位和任务行为做进同一模型体系。**学术价值：** 提供跨平台采集与多种推理模式的对照。**工业价值：** 可按需部署定位器或完整执行器。**类比：** 同一个学员有时认菜单，有时听指挥操作，有时自己规划。

## 知识地图

跨平台轨迹 → 界面理解、坐标定位与任务执行监督 → 纯定位 / 直接动作 / 带推理的动作。

## 论文精读

### Why — 研究动机

GUI 数据比图片和文字对更难采集，因为需要记录动作、画面和交互结果；当版本更新，旧动作也可能失效。

### What — 核心方法

ScaleCUA 将代理—环境交互和人机混合采集组成双循环，覆盖桌面、移动和 Web，并将不同数据形式统一用于 GUI 模型训练。

### How — 实现机制

自动代理和专家分别贡献轨迹，保存截图与结构化元数据；标注管线把轨迹衍生为界面问答、元素定位和操作数据；推理时按用途选择三种输出协议（PDF pp. 4–6，图 2–3）。

### So What — 实验与证据

原生 ScaleCUA-32B 在 WebArena-Lite-v2 的 15 步和 50 步任务成功率分别为 44.2% 和 47.4%（PDF pp. 7–8，表 3）；同为 50 步，正文报告相对原生 UI-TARS-72B-DPO 多 26.0 个百分点（PDF p. 7）。GPT-4o + ScaleCUA-7B 的 AndroidWorld 48.3% 是规划器/定位器组合结果（PDF p. 8，表 3）。

### Now What — 对项目的启发

**我的判断：** 数据格式可以统一，但验收要按平台分别测；不要拿 Web 上的任务成功率代替 Windows 或手机上的上线判断。

## 术语词典

- **定位模式：** 只给目标落点。
- **直接动作：** 生成可执行操作。
- **带推理的动作：** 生成理由，再给结构化操作。

## 批判性评估

**我的判断：** 混合数据方案依赖不同平台共享部分可迁移知识；跨平台覆盖不等于对未见平台的迁移。可逐个平台留出，固定总训练样本量，比较覆盖增加和数据量增加的独立贡献。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/666c1861d709bd84e20b6e0e02a2c223-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
