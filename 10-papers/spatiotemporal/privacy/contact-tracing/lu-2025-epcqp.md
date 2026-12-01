---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "Privacy-Preserving Contact Query Processing Over Trajectory Data in Mobile Cloud Computing ｜ 移动云计算中轨迹数据上的隐私保护查询处理"
authors: [Qu Lu, Hua Dai, Pengyue Li, Shuyan Wan, Geng Yang, Yang Xiang, Fu Xiao]
year: 2025
venue: "IEEE Transactions on Mobile Computing 24(3), 1818–1832"
arxiv: ""
doi: ""
url: ""
pdf: 11-papers-pdf/spatiotemporal/privacy/contact-tracing/lu-2025-epcqp.pdf
code: ""
rating: 4
key_claim: "投影安全编码支持密态接触判定，EPCQP 用放大因子、HTG-index 和过滤表改进 PCQP 的准确率与查询时间。"
project: jmf-trajectory-matching
tags: [paper, spatiotemporal/privacy/contact-tracing, method/secure-encoding]
---

# EPCQP：投影编码与密态接触查询

所属项目：[[jmf-trajectory-matching]]。关联：[[li-2023-contactguard]]、[[jiang-2026-ibftm]]。

## claim

作者提出对云端轨迹进行隐私保护接触查询：先用投影编码支持位置接近判定，再判断持续接触事件（§I、§V–VI）。

## method

- PCQP：把轨迹位置转成安全编码，通过编码匹配完成接触判定。
- EPCQP：增加放大因子以调整投影几何近似；用 HashTree Group index 加速编码匹配，用 filter table 加速接触事件判定（§VI）。
- 放大因子的选取依赖轨迹分布，正文建议抽样评估后设定（§VI-B）。

## evidence

| 项目 | 原文证据 |
|---|---|
| 数据 | Taxi 与 T-Drive；作者报告分别含 4315、4142 条轨迹，GPS 记录数分别为 1440、2017（§VIII 开头，记录数口径沿用原文） |
| 环境 | Python、Windows 11、i7-12700H、16 GB RAM（§VIII） |
| 默认参数 | d=12、τ=5、m=5、n=1000、μ=1.4（Table I） |
| 准确率 | Fig. 9–10；Eq. (14) 以真实结果集为分母，扣除漏判与误判结果，不能直接视作 ContactGuard 的分类 accuracy |
| 查询时间 | Fig. 11–12；比较 PCQP、EPCQP 与 CG，不从曲线估读精确倍率 |
| 安全 | §VII-B 给出模拟游戏式安全论证；本次未逐步检查证明 |

## limits

本次阅读摘要、引言、优化说明及实验设置/部分分析，状态为 skimmed，未复现。DOI、官方入口和代码地址未核实，字段留空。出版年份与卷页据 IBFTM v8 参考文献 [8]，未另核出版社记录。

**我的判断：** 这里的接触条件、几何近似与评价分母需要先和 IBFTM 对齐；已有图不能直接作为跨论文统一基准的性能证据。

## 来源

- 归档 PDF：见 frontmatter 的 pdf。
- MinerU 文本：[full.md](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/202611-jmf-experiments/paper/mineru/EPCQP/full.md)，§I、§VI–VIII；实验设置见行 576–603。
