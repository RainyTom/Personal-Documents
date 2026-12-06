---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Zanzibar: Google’s Consistent, Global Authorization System ｜ Zanzibar：谷歌的一致全球授权系统"
authors: ["Ruoming Pang","Ramón Cáceres","Mike Burrows","Zhifeng Chen","Pratik Dave","Nathan Germer","Alexander Golynski","Kevin Graney","Nina Kang","Lea Kissner","Jeffrey L. Korn","Abhishek Parmar","Christina D. Richards","Mengzhi Wang"]
year: 2019
venue: "2019 USENIX Annual Technical Conference (USENIX ATC 19), 33–46"
arxiv: ""
doi: ""
url: "https://www.usenix.org/conference/atc19/presentation/pang"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/access-control/pang-2019-zanzibar.pdf"
code: ""
rating: 4
key_claim: "设计、实现并部署用于存储和评估 ACL 的全球系统；授权判定尊重用户操作因果顺序，以处理 ACL 与内容变化。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# Zanzibar: Google’s Consistent, Global Authorization System

**阅读范围：** Abstract、§1、§2.1–2.4.5、§3.1–3.2.2。重点关系继承、new enemy、zookie、Read/Check/Expand 区分；未读取性能表。。

## 论文定位

- **一句话：** Zanzibar 用关系元组和一致快照，为多个产品提供共享授权服务（§1–2）。
- **学术价值：** 将 Check 的关系推导和内容版本的因果约束放进同一个系统问题。
- **工业价值：** §4 的生产数据说明集中授权服务能被多产品共同使用；其负载并非向量检索工作负载。
- **直觉类比：** 档案更新后，窗口验看的门禁记录不能比这份档案允许使用的版本还旧。

## claim

> Its authorization decisions respect causal ordering of user actions and thus provide external consistency amid changes to access control lists and object contents.

引文出处：[原文](https://www.usenix.org/conference/atc19/presentation/pang)，Abstract。

设计、实现并部署用于存储和评估 ACL 的全球系统；授权判定尊重用户操作因果顺序，以处理 ACL 与内容变化。

出处：[原文](https://www.usenix.org/conference/atc19/presentation/pang)，Abstract。

## method

relation tuple 可引用 userset；computed userset 和 tuple-to-userset rewrite 支持同对象权限包含及父目录继承，并能组合 union/intersection/exclusion。检查在单个一致快照执行；客户端将 content-change check 获得的 zookie 与内容版本原子保存，并在后续 Check 中传入以限定最旧快照。

出处：[原文](https://www.usenix.org/system/files/atc19-pang.pdf)，§2.1–2.3.1，Table 1、Figure 1；§2.2 协议两步，§2.4.4。

## evidence

§2.2 Example A/B 展示 ACL 更新顺序和旧 ACL 配新内容导致的 new enemy 问题，并逐例解释外部一致性与 zookie 如何阻止它；§2.4.1 的 Read 不反映 rewrite，§2.4.5 的 Expand 返回 effective userset tree，可供客户端建立访问控制搜索索引。此处不抄摘要性能数字。

出处：[原文](https://www.usenix.org/system/files/atc19-pang.pdf)，§2.2 Examples A/B；§2.4.1、§2.4.4、§2.4.5，正文 pp.35–37。

## limits

**我的判断：** 一致性协议依赖客户端协作保存并传递 zookie。没有 zookie 时服务选择 reasonably recent/default-staleness 快照；不可将其表述成所有任意调用都立即看见最新撤销。Expand 是某对象关系的有效用户集合表达树，不等同给定用户的全部可见对象枚举。（依据：[原文](https://www.usenix.org/system/files/atc19-pang.pdf)，§2.2、§2.4.1、§2.4.5、§3.2.1）

**我的判断：** 向量过滤实验除静态 ACL 还应为 content version/policy version 指定一致性切点，按 Example A/B 构造撤销与新内容交错；父目录授权是重写规则，不宜只靠路径前缀判定。 这是授权与一致性架构来源，不是 ANN 算法。Expand/Watch 可支持外部检索索引，但并不证明 ANN recall、排名完整性、索引更新传播延迟或访问模式隐私。exclusion 也不能不经建模直接当成 Cedar 全局 forbid-overrides。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://www.usenix.org/conference/atc19/presentation/pang)。

## 术语词典

| 术语 | 含义 |
|---|---|
| Relation tuple | 对象、关系与用户或用户集合之间的事实 |
| Userset rewrite | 从现有关系推导有效用户集合 |
| Zookie | 携带快照约束的 opaque token |
| External consistency | 使授权判定尊重外部可观察的更新顺序 |

## 批判性评估

**我的判断：** 版本承诺依赖客户端正确存取 token；不能把未传 token 的读解释为立即可见所有撤销。生产统计不覆盖自建向量索引的刷新结果。Expand 的方向是给定对象求有效 userset，不等于给定用户枚举全部对象。后续应在客户端和索引之间检查版本传播与拒绝错误，而不是只测授权 RPC。

## 参考资料

- [USENIX 论文 PDF](https://www.usenix.org/system/files/atc19-pang.pdf)：§2.1–2.4、§3.2、§4。
