---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "FeatureBench: Benchmarking Agentic Coding for Complex Feature Development ｜ FeatureBench：用于复杂特征开发的智能编码基准测试"
authors: ["Qixing Zhou","JiaCheng Zhang","Haiyang Wang","Rui Hao","Jiahe Wang","Minghao Han","Yuxue Yang","Shuzhe Wu","Feiyang Pan","Lue Fan","Dandan Tu","Zhaoxiang Zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=41xrZ3uGuI
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# FeatureBench: Benchmarking Agentic Coding for Complex Feature Development

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011585) · [OpenReview](https://openreview.net/forum?id=41xrZ3uGuI) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/membership_privacy_risks_of_sharpness_aware_minimization/)

**英文标题：** FeatureBench: Benchmarking Agentic Coding for Complex Feature Development



**证据范围：** 全文

## 论文定位

FeatureBench 测代理能否在现有 Python 仓库中实现指定接口及功能，同时通过回归测试。学术贡献是用现有测试反向构造可执行的功能开发任务；工程用途是检验从理解接口到交付的能力。像从成品机器拿掉一个部件交给代理重做，其他部件依旧要正常工作。

## 知识地图

已有仓库与测试 → 运行时依赖图 → 移除目标功能、保留配套依赖 → 测试确认切分有效 → 代理重新实现 → 验收目标与回归。这里测的是给定需求，并非自己发现市场需求或设计完整架构。

## 论文精读

### Why — 研究动机

按单个修复 PR 构造的任务未必覆盖跨文件、跨提交补齐完整功能时的工作；只看生成代码文本也不能验证功能能实际调用。

### What — 核心方法

从测试出发识别待实现的功能对象。F2P 用来证明目标功能从缺失变为可用；P2P 用来检查选入基准的原有功能仍可工作。两组全部通过才算解决，部分通过只进入测试通过率。

### How — 实现机制

1. 在 Docker 中初始化仓库，选择能执行的目标测试和回归测试。
2. 对测试执行做动态追踪，构建对象依赖图，沿图抽出目标功能及对应参考补丁。
3. 检查移除功能后 F2P 全失败、P2P 全通过且必要工具函数仍可访问；重新应用补丁后全部测试须通过。
4. 以功能说明、接口签名和起始仓库交给代理，不要求复刻参考实现，只按执行验收（PDF pp.4–6，图 2、§3）。

### So What — 实验与证据

| 测量 | 结果 | 定位 |
|---|---|---|
| 基准规模 | 24 个 Python 仓库，3,825 个可执行环境，筛出 200 个 Full 实例 | PDF pp.4、6，图 2、§3.3 |
| Full 全测试通过 | Claude Code（routing）+ Opus 4.5 为 11.0%；Codex + GPT-5.1-Codex（medium）为 12.5% | PDF pp.6–7，表 2、§4.1.1 |

论文也给出 SWE-bench 数字，但不同任务和测试不能直接解释为同一能力下降了多少。

### Now What — 对项目的启发

**我的判断：** 功能交付应把新能力验收与原能力守恒分开记录。在任务构建阶段也运行“移除后失败、复原后通过”的检查，避免测试其实没覆盖宣称的功能。

## 术语词典

- **F2P / P2P：** 预期由失败转通过的测试／预期改动前后都通过的测试。
- **动态追踪：** 记录实际执行时被测试触发的对象及其依赖。

## 批判性评估

**我的判断：** 自动切分假定选中的测试覆盖必要边界。满足目标接口不代表长尾输入、性能和未抽取的其他功能都能保持；现成接口也省略需求澄清。可以在固定仓库与代理预算下，把维护者新增的盲测、较广的回归和原 benchmark 分开统计，检验分数差有多少来自验收覆盖。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/25203d1cc8c58381eab578f4fcf9c4f8-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
