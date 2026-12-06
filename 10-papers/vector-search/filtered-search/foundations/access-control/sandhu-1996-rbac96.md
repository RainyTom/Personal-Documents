---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Role-Based Access Control Models ｜ 基于角色的访问控制模型"
authors: ["Ravi S. Sandhu","Edward J. Coyne","Hal L. Feinstein","Charles E. Youman"]
year: 1996
venue: "Computer, 29(2), 38–47"
arxiv: ""
doi: "10.1109/2.485845"
url: "https://doi.org/10.1109/2.485845"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/access-control/sandhu-1996-rbac96.pdf"
code: ""
rating: 4
key_claim: "提出 RBAC 参考模型族；权限关联到角色、用户属于角色。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# Role-Based Access Control Models

**阅读范围：** 接受稿 Abstract、§2–4.4；重点 §4.1、§4.2、§4.3。未逐页精读全文。。

## 论文定位

- **一句话：** Sandhu 等将 RBAC 拆成基础模型、层级、约束及其组合，说明角色怎样把用户与权限连接起来（§4）。
- **学术价值：** 明确区分角色分配、会话激活和权限继承，给不同 RBAC 实现提供可比较的参考语义。
- **工业价值：** [推断] 人员调岗时可优先调整其角色关系，不必把每项操作权限逐个重设；仍需单独审计角色设计。
- **直觉类比：** 员工持有若干工作证，不代表办每件事都同时亮出所有证件；亮出的证件还可能包含基础岗位的权限。

## claim

> permissions are associated with roles, and users are made members of appropriate roles.

引文出处：[原文](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)，Abstract，首句中的连续片段。

提出 RBAC 参考模型族；权限关联到角色、用户属于角色。

出处：[原文](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)，Abstract。

## method

RBAC0 定义用户、角色、权限、session 及 UA/PA 关系；session 只激活用户部分角色。RBAC1 的角色层级是偏序，支持传递和多重权限继承；RBAC2 加入约束，RBAC3 合并两者。权限始终是正授权；拒绝在本框架里用约束建模，而非负权限。

出处：[原文](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)，§4、§4.1 Definition 1、§4.2 Definition 2、§4.3、§4.4；接受稿 pp.6–14。

## evidence

Definition 1/2 给出集合和关系语义，§4.2 的 physician 与 project supervisor 示例说明传递、多继承和 private roles。论文属于概念/形式模型来源；本次未提取任何性能数字。

出处：[原文](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)，§4.1–4.2，Figures 2–3 的文字解释。

## limits

**我的判断：** 作者明确说 RBAC 是 policy-neutral，不能保证管理员一定按 least privilege 等原则配置；对操作序列的直接控制不在 RBAC 范围。§3 特别区分 compartment 的单向格信息流政策与不预设此种政策的角色。（依据：[原文](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)，§2，接受稿 p.4；§3，p.5）

**我的判断：** 适合作为实验权限 ground truth 的语义基线：至少区分 assigned roles、active roles、继承闭包和资源权限；角色层级应允许 DAG/偏序，不宜直接等同目录树。可用 private-role 例子检验继承边界。 不把角色 seniority 等同 MLS security level，也不从本文推出通用 deny-overrides 规则、分布式撤销时效或向量索引性能。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://doi.org/10.1109/2.485845)。

## 术语词典

| 术语 | 含义 |
|---|---|
| UA / PA | 用户—角色关系 / 权限—角色关系 |
| Session | 用户选择激活角色的执行上下文 |
| Role hierarchy | 组织角色与权限继承的偏序，不必是一棵树 |
| Separation of duty | 约束敏感职责的组合，避免由同一主体独自完成 |

## 批判性评估

**我的判断：** 假设角色及层级由管理方正确建模；形式例证不验证角色分配符合最小权限。模型是 policy-neutral（§2），不是统一的拒绝优先规则，也不是分布式撤销协议。后续应在同一角色图上分别验证直接与继承权限，再用独立版本模型度量撤销后可见性。

## 参考资料

- [NIST 收录的作者稿](https://csrc.nist.gov/CSRC/media/Projects/Role-Based-Access-Control/documents/sandhu96.pdf)：§2–5，定义与角色层级图。
