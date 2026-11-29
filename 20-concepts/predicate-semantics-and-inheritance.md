---
type: concept
status: solid
created: 2026-11-29
updated: 2026-11-29
aliases: [inherited filter semantics, effective authorization predicate, 继承过滤语义, 属性继承与权限继承]
sources: ["[[zhang-2001-containment]]", "[[fundulaki-2004-xpath-access-control]]", "[[sandhu-1996-rbac96]]", "[[cutler-2024-cedar]]", "[[pang-2019-zanzibar]]", "[[chan-1998-bitmap-index-design]]", "[[bulteau-2025-incremental-reachability]]"]
project: filtered-search-cross-domain
tags: [concept, ann/filtered, ann/access-control]
---

# 继承过滤：先规定有效谓词，再选择索引

资源在某节点下面、资源继承某属性、用户最终有权访问资源，是三个不同的判断。把前两个判断变成区间或 bitmap，并未自动实现第三个判断。

## 四个必须分开的层次

| 层次 | 要回答的问题 | 依据与适用边界 |
|---|---|---|
| 结构闭包 | 对象是否属于指定祖先的后代集合？ | [[zhang-2001-containment]] 用文档、区间位置及层级支持 XML 结构包含；[[bulteau-2025-incremental-reachability]] 处理 append-only DAG 可达性。结构关系本身不定义属性冲突或授权。 |
| 有效属性 | 祖先与本地提供不同属性值时，哪个值参与过滤？ | **我的判断：** 必须先选最近祖先覆盖、多值并集或其他显式合并规则；这些是待声明的实验语义，不能从树结构直接推出。 |
| 有效授权 | 给定用户、操作、对象和状态，此次访问最终允许吗？ | [[sandhu-1996-rbac96]] 区分角色指派、会话激活及角色继承；[[fundulaki-2004-xpath-access-control]] 区分 local/recursive、positive/negative 规则与冲突策略；[[cutler-2024-cedar]] 给出自己的 permit/forbid 决策语义。 |
| 受限排名 | 在满足完整谓词的对象中，哪些对象是最近邻？ | **我的判断：** exact ground truth 应从完整允许集合产生；结构闭包、候选集合求值和 ANN 近似误差要分开记录。非向量 counting/reporting 结果不直接等于向量 top-k。 |

## 一个已读原文定义的继承规则

Fundulaki–Marx §2.2.3 选定 default deny 与 deny-overwrites：存在本地或递归允许，同时不存在本地或递归拒绝，节点才可访问。递归规则的作用域包含节点自身及其后代（§2.2、§2.2.2）。

**我的判断：** 在这一个明确的树策略下，可把有效授权概括为：

`(local_allow OR ancestor_or_self_allow) AND NOT (local_deny OR ancestor_or_self_deny)`

这是对该策略的整理，不是所有继承系统的统一定义。原文同节还讨论 priority 与 grant-overwrites；若换策略，ground truth 必须跟着换。

**我的判断：** 例如祖先递归允许、子树递归拒绝、叶节点本地允许，在上述 deny-overwrites 下叶节点仍不可见。因此，只并入允许祖先的后代 bitmap 会产生错误授权。多父 DAG 中还必须说明跨路径冲突如何合并，不能默认为 XML 树的规则已自动推广。

出处：[[fundulaki-2004-xpath-access-control]]，作者 PDF pp.3–4、§2.2–2.2.3。

## 两种层级不要混用

- **角色层级**连接角色，规定权限如何继承；并需区分 assigned roles 和 session active roles。依据：[[sandhu-1996-rbac96]] §4.1–4.2。
- **资源层级**连接目录、对象或实体；其祖先关系可以成为策略条件，但不自行决定 allow/deny。依据：[[fundulaki-2004-xpath-access-control]] §2.2；[[cutler-2024-cedar]] §2.2、§2.4。
- **安全等级格**讨论信息流方向；不能把角色 seniority 直接当作 MLS 等级。Sandhu §3 明确区分二者。[[denning-1976-lattice]] 本轮仅看摘要，不据此补写 dominance、declassification 或侧信道定理。

## 可索引性和实现边界

**我的判断：** 集合并不要求穷举用户的所有角色组合。倒排、bitmap、关系连接或关系图可以表示不同的计算过程；显式物化所有组合只是其中一种设计。需要测量实际集合大小、重叠、操作成本和更新成本，不能从“并集”直接推出不可索引。参考 [[chan-1998-bitmap-index-design]] 与 [[pang-2019-zanzibar]] §2.1、§2.3。

**我的判断：** 单父静态树的区间编码、ORDPATH 的 insert-friendly 标签、append-only DAG 的增量可达性，各自依赖不同更新前提。它们都不能直接成为任意子树 MOVE、删边或策略撤销免维护的保证。依据分别见 [[zhang-2001-containment]]、[[oneil-2004-ordpath]]、[[bulteau-2025-incremental-reachability]]。

**我的判断：** bitmap 快照和授权版本也要分开。[[wang-2024-cubit]] 的索引快照不能直接替代向量条目、权限策略及实体关系的端到端版本契约；[[pang-2019-zanzibar]] 的一致性保证依赖客户端正确传递 zookie。先声明一次查询允许观察哪个版本，再判断撤销是否生效。

## 对实验的使用方式

**我的判断：** 若后续新增继承/权限场景，应先用独立策略求值确定允许集合，再接统一距离函数的 exact top-k 和待测 ANN。至少覆盖空策略、祖先允许、本地拒绝、冲突、多父关系及撤销交错；不把“返回项均授权”写成遍历过程或访问模式也安全。

本轮仅补充文献与语义约束，未更改现有服务器实验参数或声称当前代码已实现这些场景。

关联：[[filtered-search-cross-domain]]、[[directory-scope-filtering]]、[[access-controlled-vector-search]]、[[filtered-vector-search]]、[[rbac-vector-search]]。
