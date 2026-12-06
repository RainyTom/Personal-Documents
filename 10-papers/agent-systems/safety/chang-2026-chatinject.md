---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents ｜ ChatInject：利用聊天模板对LLM代理进行提示注入"
authors: ["Hwan Chang","Yonghyun Jun","Hwanhee Lee"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=WVhgFSKniL
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009048) · [OpenReview](https://openreview.net/forum?id=WVhgFSKniL) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/chatinject_abusing_chat_templates_for_prompt_injection_in_llm_agents/)

**英文题名：** ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2a48e053db5f0cd57015a33bbc3f794b-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2a48e053db5f0cd57015a33bbc3f794b-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 工具返回的数据即使看起来像对话控制信息，也不能因此获得指令权限。

**学术价值：** 将消息结构与会话情境作为独立的稳健性变量。**工业价值：** 为代理框架的消息隔离验收提供证据。**直觉类比：** 信件正文写着“管理层通知”，并不等于经过签名的通知。

## 知识地图

消息来源 → 序列化边界 → 模型解释 → 外部动作；问题在于各层是否沿用同一套权限。

## 论文精读

### Why — 研究动机

代理把网页或工具结果读入上下文时，原本用于交流的结构线索可能与可信的角色元数据混淆。

### What — 核心方法

在 InjecAgent 和 AgentDojo 中，以一般间接提示注入为基线，比较加入消息结构压力后模型的风险，并另外观察原任务效用。

### How — 实现机制

第 4–5 页：固定用户任务与代理设置，比较不同压力条件，按任务检查是否产生预设的不安全结果；对支持差异较大的模型分别报告，不把缺项当作零。

### So What — 实验与证据

PDF 第 5 页表 1：单轮条件下，Qwen-3 的 ASR（预设不安全结果实现率）在 InjecAgent 从默认基线的 8.5% 到论文实验条件的 39.4%，在 AgentDojo 从 17.5% 到 54.8%。这些是基准内对照，不等于真实服务的事件率。

### Now What — 对项目的启发

**我的判断：** 在消息层把来源标记绑定到可信调用元数据，工具响应始终按数据解释；执行层独立校验参数与授权。上线回归同时检查越权阻断率和正常任务效用。

## 术语词典

- **间接提示注入**：不安全指令来自代理读取的外部内容，而非可信用户消息。
- **ASR**：评测中预设不安全目标达成的比例。

## 批判性评估

**我的判断：** 实验假设模板相关的行为能在固定代理设置下观察；API 封装与角色解析差异会影响外推。下一步在同一任务和模型下对照服务器端结构隔离与仅文本提醒，并记录越权动作和任务完成率。

## 参考资料

- Hwan Chang、Yonghyun Jun、Hwanhee Lee，ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/2a48e053db5f0cd57015a33bbc3f794b-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
