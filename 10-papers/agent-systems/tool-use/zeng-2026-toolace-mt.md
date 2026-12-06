---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ToolACE-MT: Non-Autoregressive Generation for Agentic Multi-Turn Interaction ｜ ToolACE-MT：用于智能多轮交互的非自回归生成方法"
authors: ["Xingshan Zeng","Weiwen Liu","Lingzhi Wang","Liangyou Li","Fei Mi","Yasheng Wang","Lifeng Shang","Xin Jiang","Qun Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KznJt9Fhjc
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ToolACE-MT: Non-Autoregressive Generation for Agentic Multi-Turn Interaction

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010073) · [OpenReview](https://openreview.net/forum?id=KznJt9Fhjc) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/toolace-mt_non-autoregressive_generation_for_agentic_multi-turn_interaction/)

**证据范围：** 全文

## 论文定位

**一句话：** ToolACE-MT 先生成完整工具对话骨架，再用局部改写注入复杂性，最后离线核验（PDF §3）。**学术价值：** 把数据生成从逐轮模拟改成对完整轨迹做迭代编辑。**工业价值：** 为工具调用训练数据提供可对账的生成成本和核验通过率。**直觉类比：** 先写完整剧本，再补转折、逐场校对。

## 知识地图

工具池 → 任务与对话骨架 → 局部遮盖、扩写或填充 → 离线核验 → 下游工具模型微调。

## 论文精读

### Why — 研究动机

多轮是用户和助理反复交换信息，多步是一个任务需执行有依赖的动作。多代理模拟逐轮接力生成，长对话反复携带前缀，且轨迹长度与复杂性不易直接控制（PDF 第 1 页）。

### What — 核心方法

非自回归指的是**对话轨迹**不必严格按时间从头生成到尾，而不是底层语言模型改为非自回归解码。完整草稿允许后续阶段看到拟修改位置前后的动作（PDF §3.2–3.4）。

### How — 实现机制

1. 从预定义工具池采样或指定候选工具，生成任务，再直接生成包含用户、助理与工具交互的粗粒度轨迹。
2. 对局部遮盖后扩写或填回，先引入更真实的交互复杂性，再修复上下文与工具使用的合理性。
3. 通过规则及模型检查做离线核验，过滤不满足要求的生成轨迹（PDF 第 4–5 页，图 3）。

### So What — 实验与证据

| 对照 | 同口径结果 | 原文 |
|---|---|---|
| Llama3.1-8B-Inst 基座、MAS 合成数据与 ToolACE-MT 合成数据 | BFCL-v3 多轮准确率分别为 9.25%、31.38%、40.25% | PDF 第 7 页，表 2 |
| GPT-4o 生成 8,000 个样本 | MAS 与 ToolACE-MT 的离线核验通过率为 61.1%、72.3%，对应定价为 1,737、1,380 美元；后者输出 token 反而更多 | PDF 第 8 页，表 5 |

### Now What — 对项目的启发

**我的判断：** 先统一“合格轨迹”的判据，再比较数据流水线；逐轮合成和整段编辑应按每条合格样本的成本比较，不能只看单条生成请求的长度。

## 术语词典

- **MAS：** 由模拟用户、助理与工具接力生成对话的多代理模拟基线。
- **Mask-and-fill：** 遮去已有轨迹的一部分，让生成模型依据其余内容填回。

## 批判性评估

**我的判断：** 方法假设局部重写后，跨轮状态仍能由核验准确判断。离线通过率不是线上工具执行成功率；论文在 τ-Bench 的 airline 设置还观察到已知评分异常（PDF 第 8 页，表 4）。可将两套合成管线的同等合格样本量接入同一个能重置状态的沙盒，分别统计依赖断裂、参数失配与最终验收。

## 参考资料

- [ICLR 2026 Proceedings：ToolACE-MT: Non-Autoregressive Generation for Agentic Multi-Turn Interaction](https://proceedings.iclr.cc/paper_files/paper/2026/hash/065cb28127caf25d9f186f5460d7bb9c-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/065cb28127caf25d9f186f5460d7bb9c-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
