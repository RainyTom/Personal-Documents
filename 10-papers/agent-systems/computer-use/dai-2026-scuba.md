---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "SCUBA: Salesforce Computer Use Benchmark ｜ SCUBA：Salesforce 计算机使用基准"
authors: ["Yutong Dai","Krithika Ramakrishnan","Jing Gu","Matthew Fernandez","Yanqi Luo","Viraj Prabhu","Zhenyu Hu","silvio savarese","Caiming Xiong","Zeyuan Chen","Ran Xu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=bkjKnO9s7T
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# SCUBA: Salesforce Computer Use Benchmark

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008586) · [OpenReview](https://openreview.net/forum?id=bkjKnO9s7T) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scuba_salesforce_computer_use_benchmark/)

**证据范围：** 全文

## 论文定位

**一句话：** 在 Salesforce 沙箱里，按工作流与里程碑测电脑代理。**学术价值：** 用可检查的业务状态补足单一成功标签。**工业价值：** 可区分代理找不到入口和执行到一半失败。**类比：** 不是问申请表交没交，还检查所填字段与流程节点。

## 知识地图

实务角色 → 任务模板 → 独立沙箱实例 → 状态与里程碑评估。

## 论文精读

### Why — 研究动机

企业软件操作既有信息查询也有数据写入，页面上看似成功不代表后端状态正确；通用桌面榜单不足以诊断这种错误。

### What — 核心方法

以访谈形成任务，覆盖管理员、销售和服务人员；评估浏览器代理与基于屏幕的电脑代理，并对比是否提供演示。

### How — 实现机制

定义模板和初始状态，实例化后放进可并行执行的 Salesforce 沙箱；执行后按配置检查业务条件，将完整成功与阶段性分开统计（PDF p. 5，图 2；p. 6，表 2）。

### So What — 实验与证据

SCUBA 有 300 个任务实例（PDF p. 1）。表 3 给出的按实例平均结果中，GPT-5 浏览器代理的对应行是里程碑分 0.73、任务完成率 51.33%；不能将浏览器与截图代理之间的差异只归因于模型，因为输入与动作接口不同（PDF pp. 6–7，表 2–3）。演示对成功率和开销的配对表现见 PDF p. 9，图 4。

### Now What — 对项目的启发

**我的判断：** 搭建企业流程验收时，把最终业务条件和过程里程碑分开，并用沙箱保存初始状态与执行后的状态。

## 术语词典

- **里程碑分：** 按任务定义的子条件度量部分进展。
- **DOM：** 可供浏览器代理读取的网页结构。

## 批判性评估

**我的判断：** 模板与沙箱代表的是受控配置；未测试的组织定制可能破坏演示迁移。建议按组织配置留出测试集，并统计数据是否被写到了错误记录或字段。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/29c8c615b3187ee995029284702d3f43-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
