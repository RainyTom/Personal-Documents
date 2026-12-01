---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "Quantum-Resistant Identity-Based Federated Trajectory Matching in Cloud ｜ 云环境中的量子抗性身份基联邦轨迹匹配"
authors: [Mingfeng Jiang, Hua Dai, Rui Gao, Huaqun Wang, Zhengkai Zhang, Yi Dou, Geng Yang]
year: null
venue: "本地稿件 v8；发表信息未验证"
arxiv: ""
doi: ""
url: ""
pdf: 11-papers-pdf/spatiotemporal/privacy/trajectory-matching/jiang-2026-ibftm.pdf
code: ""
rating: 5
key_claim: "IBFTM 将网格轨迹匹配转为加密向量内积，并以格上身份基加密构造抗量子轨迹匹配方案。"
project: jmf-trajectory-matching
tags: [paper, spatiotemporal/privacy/trajectory-matching, method/lattice-cryptography, method/identity-based-encryption]
---

# IBFTM v8：格上身份基轨迹匹配

所属项目：[[jmf-trajectory-matching]]。比较对象：[[lu-2025-epcqp]]、[[li-2023-contactguard]]。

版本：用户提供的本地 v8 稿件；文件名中的 2026 是录入年，不代表发表年，year 留空。

## claim

作者提出 IBFTM：用网格轨迹向量化把位置距离比较转换为加密向量内积，结合身份基加密保护候选轨迹与查询，并主张 IND-ID-CPA 安全（§I）。

## method

- 对候选轨迹与查询轨迹建立网格几何表示，以向量内积执行密态匹配（§I、§III–V）。
- 以用户身份参与轨迹向量加密、密钥和查询 token 的构造（§I、§V）。
- 云服务器设为 honest-but-curious，遵循算法并尝试推断轨迹、查询及用户身份（§IV）。
- 实验分析将查询开销与查询区间内的时间点数关联，并说明逐时刻对齐要求（§VII-C）。

## evidence

| 证据 | 位置与阅读结论 |
|---|---|
| 功能比较 | Table III 按轨迹搜索、隐私保护、抗量子三项比较；这是作者分类，未独立核验各基线的安全结论 |
| 存储 | Table II 比较密钥、密文与 token 的符号开销；未转换成实测内存数字 |
| 时间 | Fig. 4–7 分别改变时间点数、距离阈值、轨迹数和查询区间长度；§VII-C 描述随轨迹数和区间长度增加的查询开销 |
| 与基线的代价 | §VII-C 末段明确写 IBFTM 比 CG、EPCQP 查询更慢，换取作者所主张的安全性质；不记录为加速结果 |
| 原件版本 | source-manifest.json 记录原始 PDF SHA-256：`e94632ad7d4f7082e077a947a72b7f3ed4c74c65d4a66f00a715b0c0f13ae4d5`，并注明为修订稿的新上传；本次归档的是该目录的 origin.pdf |

## limits

本次仅阅读摘要、引言、安全模型片段与性能分析，未逐式检查格密码参数、正确性和安全归约，未复现实验。身份隐私与抗量子保证目前按作者主张记录，不外推到完整系统或所有基线。稿件未提供可核实的发表年份、venue、DOI 或公开代码入口。

**我的判断：** 后续应先统一三方案的接触/匹配定义、时间对齐与输出对象，再讨论同口径性能；不能直接把三个原文中的查询时间放到一张排名表。

## 来源

- 归档 PDF：见 frontmatter 的 pdf。
- MinerU 文本：[full.md](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/202611-jmf-experiments/paper/mineru/ibftm-v8/蒋明峰_Quantum_Resistant_Identity_Based_Federated_Trajectory_Matching_in_Cloud_8/full.md)，§I、§IV、§VII，性能与比较见行 548–598。
- 同目录 `source-manifest.json` 保存转换来源、源文件哈希与版本说明。
