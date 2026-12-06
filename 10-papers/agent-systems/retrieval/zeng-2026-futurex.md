---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "FutureX: An Advanced Live Benchmark for LLM Agents in Future Prediction ｜ FutureX：用于未来预测的先进实时基准测试"
authors: ["Zhiyuan Zeng","Jiashuo Liu","Siyuan Chen","Tianci He","Yali Liao","Yixiao Tian","wangjinpeng.levi","Zaiyuan Wang","YangYang","Lingyue Yin","Mingren Yin","Zhu Zhenwei","Tianle Cai","Xinjie Chen","Zehui Chen","Jiecao Chen","Yantao Du","Xiang Gao","Jiacheng Guo","LIANG HU","Jianpeng Jiao","Xiangsheng Li","Jingkai Liu","nishuang","Zhoufutu Wen","Ge Zhang","Kaiyuan Zhang","周欣","Jose Blanchet","Xipeng Qiu","Mengdi Wang","Wenhao Huang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=z28PLIEj6l
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# FutureX: An Advanced Live Benchmark for LLM Agents in Future Prediction

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006496) · [OpenReview](https://openreview.net/forum?id=z28PLIEj6l) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/futurex_an_advanced_live_benchmark_for_llm_agents_in_future_prediction/)

英文标题：FutureX: An Advanced Live Benchmark for LLM Agents in Future Prediction  
作者：Zhiyuan Zeng、Jiashuo Liu、Siyuan Chen、Tianci He、Yali Liao、Yixiao Tian、Jinpeng Wang、Zaiyuan Wang、Yang Yang、Lingyue Yin、Mingren Yin、Zhenwei Zhu、Tianle Cai、Zehui Chen、Jiecao Chen、Yantao Du、Xiang Gao、Jiacheng Guo、Liang Hu、Jianpeng Jiao、Xiangsheng Li、Jingkai Liu、Shuang Ni、Zhoufutu Wen、Ge Zhang、Kaiyuan Zhang、Xin Zhou、Wenhao Huang、Jose Blanchet、Xipeng Qiu、Mengdi Wang  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/21315abf210cef71317e887e9cda78b3-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** FutureX 按日收集待发生事件、保存事前预测、事后抓取结果，将答案产生时间纳入基准设计。
- **学术价值：** 用时间先后来降低静态答案被记忆的问题，考察 Agent 怎样处理信息更新与不确定性。
- **工业价值：** **我的判断：** 更像持续回测平台，可用于比较公开信息监测系统；分数并非投资或决策收益。
- **直觉类比：** 不是考“昨天谁赢了”，而是在开赛前交卷，赛后才拆封评分。

## 知识地图

待发生事件与结算时间 → 预测前冻结输出 → 事件兑现 → 抓取实况与判分 → 按难度切片、汇总。

## 论文精读

### Why — 研究动机

静态网页问答容易混淆“查到已发生事实”和“在信息不充分时预测”。预测时真实答案尚不存在，发布日期和答案抓取时间因此属于评测协议的一部分（PDF 第 3–6 页）。

### What — 核心方法

FutureX 把事件分为少选项、广度搜索、多步开放预测、高波动开放预测等层级，难度同时涉及选项范围、搜索复杂度和事件波动（PDF 第 7 页表 2–3）。

### How — 实现机制

1. 从多个公开领域建立事件来源库，按日挑出尚未结算、结果可以核对的事件。
2. 在指定时点运行并保存各 Agent 预测；论文协议采用一周的预测窗口。
3. 待结算后自动爬取结果并评分。先预测后揭晓可减少直接取回答案，不等于排除来源偏差或任何形式的信息泄漏（PDF 第 4–6 页 §3.2–3.4）。

### So What — 实验与证据

论文主窗口评估 25 个模型或系统，覆盖无工具 LLM、搜索增强系统及深度研究框架（PDF 第 7 页 §4）。PDF 第 8 页图 4 按四档难度的得分分别以 10%、20%、30%、40% 加权；在该时间窗和口径下 Grok-4 位居其首。图 5 按难度展开，多数系统的得分随难度提升而走低；这是不同任务分层的观测，不是单独操纵搜索能力所得的因果结论。

### Now What — 对项目的启发

**我的判断：** 给每条预测记录提交截止、结算来源和修改历史；如果关心概率是否可靠，就另外收集并评估置信概率，不能从答案得分推出校准好坏。

## 术语词典

- **结算时间：** 可以根据指定来源确认事件结果的时点。
- **动态基准：** 持续采集和结算新任务的评测，而非反复使用同一批已知答案。

## 批判性评估

**我的判断：** 自动结算依赖公开来源能准时给出明确结果；事件延期或来源冲突会改变可评分样本。主图只代表该时间窗，且工具供应商与模型经常成组变化。可以固定搜索接口并跨不重叠的时间窗重复试验，纳入时间一致的简单基率基线，并公布延期和无法判分的记录。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/21315abf210cef71317e887e9cda78b3-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
