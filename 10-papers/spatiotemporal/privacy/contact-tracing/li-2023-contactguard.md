---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "Accurate and Efficient Trajectory-based Contact Tracing with Secure Computation and Geo-Indistinguishability ｜ 安全计算与地理不可区分性下的精确高效轨迹接触追踪"
authors: [Maocheng Li, Yuxiang Zeng, Libin Zheng, Lei Chen, Qing Li]
year: 2023
venue: "DASFAA 2023, LNCS 13943, 300–316"
arxiv: "2303.02838"
doi: ""
url: https://arxiv.org/abs/2303.02838
pdf: 11-papers-pdf/spatiotemporal/privacy/contact-tracing/li-2023-contactguard.pdf
code: ""
rating: 4
key_claim: "ContactGuard 以 Geo-I 扰动位置筛选候选，再用 MPC 判定接触，减少参与安全计算的位置数量。"
project: jmf-trajectory-matching
tags: [paper, spatiotemporal/privacy/contact-tracing, method/geo-indistinguishability, method/mpc]
---

# ContactGuard：扰动候选筛选后做 MPC

所属项目：[[jmf-trajectory-matching]]。关联：[[lu-2025-epcqp]]、[[jiang-2026-ibftm]]。

## claim

作者用 Geo-Indistinguishability 辅助位置子集选择，减少 MPC 的输入规模，并在部分设置中保持与全量 MPC 相同的接触判定效果（§I、§4）。

## method

用户扰动自己的访问位置并提交给服务器；服务器依据与患者位置的接近程度反馈风险位置候选，随后对选中子集进行安全比较（§I）。接触语义是存在满足空间阈值与时间差阈值的访问点对（Definition 5、Eq. (1)），并不要求整段轨迹在每个时刻都接近。

双方采用 semi-honest 模型：用户与服务器遵循协议，但尝试获取另一方的私人信息（§2.2）。

## evidence

| 设置 | 作者报告与出处 |
|---|---|
| 数据与基线 | Gowalla、随机合成数据；MPC 和 Geo-I 基线（§4.1） |
| Gowalla，用户数 200，ε=4.0 | CG 的 recall、precision、accuracy 均为 100%；正文称对 MPC 约快 2.5×（Fig. 3 及其分析，§4.2） |
| 较低隐私预算 | ε=2.0、3.0 时 CG recall 分别为 85.2%、88.9%（§4.2，Varying ε；具体用户规模需连同 Fig. 5 再核） |
| 摘要与正文倍率 | 摘要和贡献段写 up to 2.6×，§4.2 开头写 up to 2.85×；保留两处差异，不合并为一个已确认最大值 |

## limits

本次阅读摘要、问题定义、框架概述与部分实验正文，未精读完整协议和证明，未运行代码。筛选会随隐私预算改变 recall，不能把某设置的 100% 推广到所有参数。出版信息据 IBFTM v8 参考文献 [10]；arXiv ID 据提供的目录名，未在线核实。DOI 与代码地址留空。

**我的判断：** 它适合作为混合隐私筛选方案的比较对象；迁移到逐时刻轨迹匹配前，必须重建统一的真值与时间条件。

## 来源

- 归档 PDF：见 frontmatter 的 pdf。
- MinerU 文本：[full.md](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/202611-jmf-experiments/paper/mineru/ContactGuard-2303.02838/full.md)，§2、§4；证据位于行 243–306。
