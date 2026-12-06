---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MedAgent-Pro: Towards Evidence-based Multi-modal Medical Diagnosis via Reasoning Agentic Workflow ｜ MedAgent-Pro：通过推理式代理工作流实现基于证据的多模态医学诊断"
authors: ["Ziyue Wang","Junde Wu","Linghan Cai","Chang Han Low","Xihong Yang","Qiaxuan Li","Yueming Jin"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ZOuU0udyA4
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MedAgent-Pro: Towards Evidence-based Multi-modal Medical Diagnosis via Reasoning Agentic Workflow

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008810) · [OpenReview](https://openreview.net/forum?id=ZOuU0udyA4) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/medagent-pro_towards_evidence-based_multi-modal_medical_diagnosis_via_reasoning_/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba1c5356d9164bb64c446a4b690226b0-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 先从指南生成疾病级计划，再按患者材料调用视觉和分析工具，依据中间证据决定是否继续。**学术价值：** 将诊断问题从直接生成答案改写为可分步检查的过程。**工业价值：** 可用作人机协作评测原型，不是临床部署证明。**直觉类比：** 检查清单告诉你该查什么，病例记录告诉你这次查到了什么。

## 知识地图

指南检索 → 疾病级计划 → 患者级工具操作 → 证据状态与记忆 → 汇总判断。图 2（PDF 第 3 页）区分计划层与病例层，图 3（第 4 页）展开两步检索。

## 论文精读

### Why — 研究动机

直接问视觉语言模型，容易把图像印象写成结论，却看不出关键证据是否真的存在。论文以定量工具产物补足这道缺口，而不是把更长的文字解释等同于更好的证据。

### What — 核心方法

计划从疾病指南提取检查顺序和相关信号；执行层根据具体病例选择分析工具。模型既组织证据又检查结果是否可信，最终才汇总可用指标。

### How — 实现机制

1. 检索指南并生成候选诊断步骤（第 4 页 §3.2）。
2. 根据输入选择适用工具，保存工具产物和衍生指标（第 4–5 页 §3.3）。
3. 把中间状态记录为 Continue、Terminate 或 Complete；不可靠的中间结果不进入该条后续推理，已完成的指标进入最终风险汇总（第 5–6 页）。

### So What — 实验与证据

| 任务 | MedAgent-Pro | MDAgent | 出处 |
|---|---:|---:|---|
| REFUGE2 青光眼，bAcc / F1 | 90.4 / 76.4 | 56.8 / 22.2 | PDF 第 6 页表 1 |
| MITEA 心脏病，bAcc / F1 | 77.8 / 72.3 | 57.2 / 30.3 | 同表 |

bAcc 是类别召回的平衡平均，F1 是精确率与召回率的调和平均；表中单位为百分比。MDAgent 在论文设置中同样采用 GPT-4o（第 7 页）。图 5（第 8 页）另以受扰动分割考察上游误差。

### Now What — 对项目的启发

**我的判断：** 做辅助审核时，可把指南版本、病例输入、工具产物和终止原因分别存档。把「证据不足」单列为需要复核的结果，而不是让流畅答复掩盖缺失。

## 术语词典

- **疾病级计划：** 从指南生成的、面向一类疾病的步骤。
- **证据反思：** 检查输入质量及中间产物合理性，并据此推进或停止。

## 批判性评估

**我的判断：** 前提是适用的专业工具存在，且工具输出与指南术语可对接；作者也指出工具覆盖和 VLM 幻觉的限制（第 10 页）。病例集上的准确率无法说明新医院或不同设备上拒答是否可靠。可在外部机构做盲评，按工具可用性和病例难度分层，同时报告错误接受、错误拒答和医生复核负担。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba1c5356d9164bb64c446a4b690226b0-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
