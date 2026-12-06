---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "LongHorizonUI: A Unified Framework for Robust long-horizon Task Automation of GUI Agent ｜ LongHorizonUI：GUI代理的稳健长期任务自动化统一框架"
authors: ["Bin Kang","Shaoguo Wen","Yifei Bi","Shunlong Wu","Xinbin Yuan","Rui Shao","Junle Wang","Zhuotao Tian"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=BK7Mk5d4WE
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# LongHorizonUI: A Unified Framework for Robust long-horizon Task Automation of GUI Agent

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010959) · [OpenReview](https://openreview.net/forum?id=BK7Mk5d4WE) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/longhorizonui_a_unified_framework_for_robust_long-horizon_task_automation_of_gui/)

**证据范围：** 全文

## 论文定位

**一句话：** 让长任务中的每次点击都有检查和补救逻辑。**学术价值：** 把长程感知、决策与纠偏的职责具体分开。**工业价值：** 为流程回放加入失败识别和回退提供设计参考。**类比：** 不是照路书一直开，而是每个路口核对路标再决定是否掉头。

## 知识地图

LongGUIBench 的高层目标与低层指令 → 带编号的界面表示 → 执行前后验证 → 补偿或回退。

## 论文精读

### Why — 研究动机

动态界面把一次定位或操作错误传给后续步骤；短轨迹上不易观察到这种误差累积。

### What — 核心方法

LongHorizonUI 将多模态感知、深度反思决策、补偿式动作执行连成反馈回路；LongGUIBench 用超过 15 步的通用软件和游戏任务测长程行为（PDF pp. 1、3）。

### How — 实现机制

先用 OCR 和控件检测给截图元素编号；决策模块核查上步结果并判断下步可行性；落点异常时尝试其他定位表示，监测进展并在需要时回退（PDF pp. 4–6，图 3–4）。

### So What — 实验与证据

LongGUIBench 通用应用中，逐步成功率（SR）在低层指令下为 85.3% 对 79.2%，高层指令下为 52.3% 对 21.8%（LongHorizonUI 对 UI-TARS-1.5；PDF p. 7，表 1）。这衡量单步，不代表同等的整条任务成功率。

### Now What — 对项目的启发

**我的判断：** 长流程应将关键状态设置为检查点，并明确哪些步骤可回退、哪些应暂停交给人。

## 术语词典

- **低层指令：** 原子操作描述。
- **高层指令：** 目标描述，需代理自行分解。
- **补偿执行：** 发现偏差后通过替代定位或状态恢复继续。

## 批判性评估

**我的判断：** 回退依赖错误可识别且动作可逆；逐步成功率不足以证明修订后能达成终态。可区分可逆与不可逆操作，统计全任务成功、恢复步数与误回退。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/002a6bef26174b590e4eab95b63feb1b-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
