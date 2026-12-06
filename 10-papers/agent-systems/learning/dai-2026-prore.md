---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ProRe: A Proactive Reward System for GUI Agents via Reasoner–Actor Collaboration ｜ ProRe：基于推理-执行者协作的GUI代理主动奖励系统"
authors: ["Gaole Dai","Shiqi Jiang","Ting Cao","Yuqing Yang","Yuanchun Li","Rui Tan","Mo Li","Lili Qiu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xtysskccFc
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ProRe: A Proactive Reward System for GUI Agents via Reasoner–Actor Collaboration

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006613) · [OpenReview](https://openreview.net/forum?id=xtysskccFc) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/prore_a_proactive_reward_system_for_gui_agents_via_reasoneractor_collaboration/)

**英文题名：** ProRe: A Proactive Reward System for GUI Agents via Reasoner–Actor Collaboration  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/74bb6042258daa72bedc9616b1b93eda-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：让通用推理器出核查题，把查界面的工作交给专门的评估智能体。学术价值是改变了奖励的证据来源：不再局限于策略留下的轨迹。**我的判断：** 这像报销核对，录屏没截到审批状态时应去查状态页，而不是盯着录屏猜。

## 知识地图

用户要求、执行轨迹 → reasoner 拆解验收条件 → actor 获取缺失状态 → 证据断言汇总 → 终局奖励，必要时追加核查（第 4 页图 2–3）。

## 论文精读

### Why — 研究动机

GUI 任务缺少可直接编程访问的真值。一段执行轨迹可能包含错误操作，也可能确实做完却没展示最终状态；这两类在静态 LLM 裁判眼里容易混淆。

### What — 核心方法

ProRe 将「成功应看到什么」和「去哪里看」分别交给通用推理器与领域评估 actor。后者与被评估策略角色分离，目的是补证而非重新完成任务。

### How — 实现机制

1. 推理器从用户指令生成期望与验收子任务。
2. 评估 actor 在策略执行后采集关键界面状态；跨页的验收条件拆成多项核查。
3. 将执行和补证轨迹提炼成可关联子任务的 chain-of-claims，推理器据此分配结果奖励；证据不足时可迭代核查（第 5–6 页 §3.3–3.5）。

### So What — 实验与证据

|对照|结果|出处|
|---|---|---|
|三种移动策略智能体的平均结果：ProRe 对 Step-Critic（完整轨迹）|奖励判定准确率 93.7% 对 88.4%，F1 83.0% 对 63.6%|第 7 页表 2|
|PC 任务 OSWorld：ProRe 对 DigiRL / DistRL|奖励判定准确率 92.0% 对 88.0% / 88.0%|第 8 页表 3|

这里的准确率和 F1 衡量奖励分类，不是策略本身的任务成功率；策略在推理时重复试验使用奖励选择的结果另见第 8 页图 6。第 10 页 §5 将完整在线 RL 验证留作后续。

### Now What — 对项目的启发

**我的判断：** 实际流水线可将核查 actor 限到只读权限，并输出「验收条件—观察—判定」。如果关键信息拿不到，保留未知状态，不要让裁判以置信语气替代证据。

## 术语词典

- **主动探查**：评估端主动收集原执行轨迹没有展示的界面证据。
- **Chain-of-claims**：把相关子轨迹转换为供推理器汇总的证据断言。

## 批判性评估

**我的判断：** 核心假设是事后能观察到关键状态，且观察不会改变被评估结果。隐藏、延迟生效和不可回放任务的实验缺口会影响生产使用。后续将环境快照作为真值，从同一状态启动静态判分和只读主动核查，再单列「不可核验」率和误判类型。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/74bb6042258daa72bedc9616b1b93eda-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/74bb6042258daa72bedc9616b1b93eda-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
