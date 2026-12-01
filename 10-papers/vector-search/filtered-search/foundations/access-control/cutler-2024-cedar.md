---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization ｜ Cedar：一种用于表达性、快速、安全且可分析授权的新语言"
authors: ["Joseph W. Cutler","Craig Disselkoen","Aaron Eline","Shaobo He","Kyle Headley","Michael Hicks","Kesha Hietala","Eleftherios Ioannidis","John Kastner","Anwar Mamat","Darin McAdams","Matt McCutchen","Neha Rungta","Emina Torlak","Andrew M. Wells"]
year: 2024
venue: "Proceedings of the ACM on Programming Languages, 8(OOPSLA1), Article 118"
arxiv: "2403.04651"
doi: "10.1145/3649835"
url: "https://doi.org/10.1145/3649835"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/access-control/cutler-2024-cedar.pdf"
code: "https://github.com/cedar-policy/cedar"
rating: 4
key_claim: "将授权逻辑外置为策略，由 Cedar evaluation engine 决定访问；支持 RBAC、ABAC、ReBAC，并以类型验证与形式化分析辅助策略安全性。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization

**阅读范围：** Abstract；先看 arXiv LaTeX 目录，再读 §2.2、§2.4、§3.3、§3.5；正式发表 PDF 前两页核验元数据。。

## claim

> Cedar is a new authorization policy language designed to be ergonomic, fast, safe, and analyzable.

引文出处：[原文](https://arxiv.org/abs/2403.04651)，Abstract 首句。

将授权逻辑外置为策略，由 Cedar evaluation engine 决定访问；支持 RBAC、ABAC、ReBAC，并以类型验证与形式化分析辅助策略安全性。

出处：[原文](https://arxiv.org/abs/2403.04651)，Abstract。

## method

entity store 把 principal/resource/action 表示为带属性和父实体的实体，父关系为 DAG。决策规则为至少一个 permit 为真且没有 forbid 为真；否则 deny。按 principal/resource 及其祖先构造策略索引键，对相关策略 slicing 后求值；应用需提供所需实体数据。

出处：[原文](https://arxiv.org/abs/2403.04651)，LaTeX §2.2、§2.4、§3.3；。

## evidence

§3.5 列出 Lean 形式化证明的 Forbid trumps permit、Default deny、Explicit allow、Sound slicing 与 Validation soundness。§3.3 明确 sound slicing 是不遗漏能满足该请求的策略，而不是候选对象搜索召回率。未读取或引用性能表数值。

出处：[原文](https://arxiv.org/abs/2403.04651)，LaTeX §3.3、§3.5；。

## limits

**我的判断：** §2.2 指出应用提供并映射数据库数据为 Cedar entities；§3.3 的 slicing 适合策略库大但请求 principal/resource 祖先较少的情形。确定性保证的前提是给定相同 request、hierarchy 和 policies；本次读取未建立这些输入在分布式更新中的新鲜度保证。（依据：[原文](https://arxiv.org/abs/2403.04651)，LaTeX §2.2 末段、§2.4 末段、§3.3 末段）

**我的判断：** 可作为 deny-overrides 的精确语义 oracle，构造 allow 与继承 forbid 冲突、多个父实体、default deny 的过滤基准；还可借鉴 sound slicing，把优化正确性定义为与完整策略求值等价。 sound policy slicing 不等于 sound ANN candidate pruning；Lean 的策略性质不自动成为资源枚举完整性、分布式撤销一致性或侧信道安全性质。动态策略/实体快照应另由系统层约束。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/3649835)。
