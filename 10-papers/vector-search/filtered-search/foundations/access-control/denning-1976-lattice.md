---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "A lattice model of secure information flow ｜ 安全信息流格模型"
authors: ["Dorothy E. Denning"]
year: 1976
venue: "Communications of the ACM, 19(5), 236–243"
arxiv: ""
doi: "10.1145/360051.360056"
url: "https://doi.org/10.1145/360051.360056"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/access-control/denning-1976-lattice.pdf"
code: ""
rating: 3
key_claim: "用源自 security classes 的 lattice 结构刻画安全信息流需求，并以 information-flow semantics 论证它。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# A lattice model of secure information flow

**阅读范围：** 仅看摘要；仅 CACM 官方摘要；PDF 正文未成功提取。。

## claim

> The central component of the model is a lattice structure derived from the security classes and justified by the semantics of information flow.

引文出处：[原文](https://cacm.acm.org/research/a-lattice-model-of-secure-information-flow/)，Abstract，第3句。

用源自 security classes 的 lattice 结构刻画安全信息流需求，并以 information-flow semantics 论证它。

出处：[原文](https://cacm.acm.org/research/a-lattice-model-of-secure-information-flow/)，Abstract，第1–3句。

## method

摘要只说明数学框架、格属性，以及自动程序认证以验证 secure flow；格的具体定义、公理、推导和执行算法未在本次可读摘要中展开。

出处：[原文](https://cacm.acm.org/research/a-lattice-model-of-secure-information-flow/)，Abstract，第2–4句及末句。

## evidence

官方摘要陈述格属性便于简洁表述安全要求和构建强制安全机制，并导向自动程序认证；本文证明、案例、威胁模型细节均未核读，不能把摘要陈述升级成已核验定理。

出处：[原文](https://cacm.acm.org/research/a-lattice-model-of-secure-information-flow/)，Abstract，第4句及末句。

## limits

**我的判断：** [未验证] 摘要未界定 timing/covert channels、declassification 或撤销一致性，本次无法从正文核对，故不声称覆盖这些性质。（依据：[原文](https://cacm.acm.org/research/a-lattice-model-of-secure-information-flow/)，Abstract；全文提取缺口）

**我的判断：** 用作分级权限实验的信息流语义背景：明确 security-class flow 与一般角色继承不是同一个问题。具体 dominance/label 测试规则应在获得可读全文或相应标准后再定，不凭记忆补入。 不从摘要推出数据库过滤执行器、授权资源枚举、ANN 算法，亦不把标签过滤通过等同已证明无侧信道泄漏。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/360051.360056)。
