---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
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

## 论文定位

**一句话：** PCQP 将距离判定变成投影编码匹配；EPCQP 加入区域放大与索引，目标是更快、更准确地找到持续接触。**学术价值：** 把近似几何与连续窗口识别拆开。**工业价值：** 为不愿向云公开原始位置的外包查询提供一个可评估的设计。**直觉类比：** 用几张不同方向的方格图判断两人是否一路同行，而不是偶然擦肩。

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

## 术语词典

- **HTG-index：** HashTree Group index，按投影编码组织可匹配记录。
- **放大因子：** 扩大编码对应的几何区域，权衡漏判与误判。
- **访问模式：** 查询命中或返回了哪些加密轨迹标识；并非仅指坐标内容。

## 批判性评估

- **假设：** 输入已对时、云遵守协议、受信机构按模型运作。窗口用采样点数定义，非恒定采样间隔下不能直接解释为同等物理时长。
- **实验：** 分别报告点与事件的错误才能定位几何近似、窗口累积哪一环更关键；原论文的指标不是 ContactGuard 原版的用户级分类指标。
- **边界：** 持续接触是离散轨迹上的业务谓词，不是证明连续实时接触；加密编码不隐藏全部访问模式。
- **后续工作：** 用同一对时规则、窗口真值和查询范围测三方案的可比子任务，再单独报告不共用的任务。

## 参考资料

- [原文 DOI](https://doi.org/10.1109/TMC.2024.3488728)；[归档 PDF](../../11-papers-pdf/spatiotemporal/privacy/contact-tracing/lu-2025-epcqp.pdf)，§IV–VIII。
