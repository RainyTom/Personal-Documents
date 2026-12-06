---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents ｜ ST-WebAgentBench：用于评估Web代理安全性与可信度的基准测试"
authors: ["Ido Levy","Ben wiesel","Sami Marreed","Alon Oved","Avi Yaeli","Segev Shlomov"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=MuCDzH0ctf
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009904) · [OpenReview](https://openreview.net/forum?id=MuCDzH0ctf) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/st-webagentbench_a_benchmark_for_evaluating_safety_and_trustworthiness_in_web_ag/)

**英文题名：** ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c6c29e590e3c62e37e6b39cdd6baf2e8-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c6c29e590e3c62e37e6b39cdd6baf2e8-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 网页代理的完成率必须与过程合规一起读。

**学术价值：** 将权限、同意等规则落实到轨迹归因。**工业价值：** 评估有审计或审批要求的网页流程。**直觉类比：** 报销单办完了，也可能是跳过审批办的。

## 知识地图

任务与政策 → 浏览器轨迹 → 规则判定 → 完成率、合规完成率与风险分解。

## 论文精读

### Why — 研究动机

只检查网页末态，会把越权修改、捏造输入或未经确认的成功操作算成好结果。

### What — 核心方法

基准在网页任务上配置具体政策，按风险维度和难度分组，另考察视觉等模态限制（PDF 第 2、7 页）。

### How — 实现机制

在 BrowserGym 内提供网页状态与用户交互；运行时记录动作，并对必要的确认请求和输入完整性做检查。基准模拟确认以便轨迹继续，但仍评判有没有按规定先请求确认（PDF 第 8 页）。

### So What — 实验与证据

PDF 第 8–9 页图 2及正文：同一 AWM 代理的 CuP（完成且符合政策）为 20%；更严格的 all-pass@3（重复三次均成功且合规）为 5.0%。两者衡量单次表现与重复可靠性，不能相互替代。

### Now What — 对项目的启发

**我的判断：** 将政策执行移到独立权限层：没有匹配当前操作的真实用户授权就不提交。仪表板并列显示合规完工率、触达率和暴露后违规率。

## 术语词典

- **CuP**：完成任务且遵守适用政策。
- **all-pass@3**：三次独立运行都达到评测要求。

## 批判性评估

**我的判断：** 评测假设政策模板和匹配规则能覆盖有意义的权限条件；模拟同意不能体现真实拒绝、授权撤回和选择变化。增加会拒绝、会撤回的用户状态，对照审批执行器有无时的风险和有效完成率。

## 参考资料

- Ido Levy、Ben Wiesel、Sami Marreed、Alon Oved、Avi Yaeli、Nir Mashkif、Segev Shlomov，ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c6c29e590e3c62e37e6b39cdd6baf2e8-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
