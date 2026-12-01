---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "ORDPATHs: Insert-Friendly XML Node Labels ｜ ORDPATHs：插入友好XML节点标签"
authors: ["Patrick O'Neil","Elizabeth O'Neil","Shankar Pal","Istvan Cseri","Gideon Schaller","Nigel Westbury"]
year: 2004
venue: "Proceedings of the 2004 ACM SIGMOD International Conference on Management of Data (SIGMOD 2004)"
arxiv: ""
doi: "10.1145/1007568.1007686"
url: "https://doi.org/10.1145/1007568.1007686"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/oneil-2004-ordpath.pdf"
code: ""
rating: 4
key_claim: "摘要声明ORDPATH以压缩二进制标签支持文档序和祖先关系，并允许在XML树任意位置插入新节点而不重标任何旧节点。摘要还声明该方案实现于即将发布的Microsoft SQL Server版本；这是2004年论文的时点陈述。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","ann/dynamic","venue/sigmod"]
---

# ORDPATHs: Insert-Friendly XML Node Labels

**阅读范围：** 摘要、§2–3.5（PDF pp.1–5）、§4–7（PDF pp.5–6）；重点是插入、祖先查询、标签长度与边界，不复算实验数字。。

## claim

> A compressed binary representation of ORDPATH provides document order by simple byte-by-byte comparison and ancestry relationship equally simply.

引文出处：[原文入口](https://www.cs.umb.edu/~poneil/ordpath.pdf)；摘要、§2–3.5（PDF pp.1–5）、§4–7（PDF pp.5–6）；重点是插入、祖先查询、标签长度与边界，不复算实验数字。。

摘要声明ORDPATH以压缩二进制标签支持文档序和祖先关系，并允许在XML树任意位置插入新节点而不重标任何旧节点。摘要还声明该方案实现于即将发布的Microsoft SQL Server版本；这是2004年论文的时点陈述。

出处：[原文入口](https://www.cs.umb.edu/~poneil/ordpath.pdf)；摘要、§2–3.5（PDF pp.1–5）、§4–7（PDF pp.5–6）；重点是插入、祖先查询、标签长度与边界，不复算实验数字。。

## method

标签沿根到节点的路径扩展。初始使用正奇数分量；中间插入以偶数careting分量在兄弟间腾出有序位置。偶数carets不增加结构深度。PARENT移除末尾奇数分量和随后的末尾偶数carets；GRDESC构造所有后代的上界，支持子树范围访问。

出处：[原文入口](https://www.cs.umb.edu/~poneil/ordpath.pdf)；摘要、§2–3.5（PDF pp.1–5）、§4–7（PDF pp.5–6）；重点是插入、祖先查询、标签长度与边界，不复算实验数字。。

## evidence

§3.5展示按TAG/VALUE二级索引、后代范围扫描、merge join和向上查父的XPath执行方案。§5报告XMark和XMach-1上的原型标签长度测量；本次不转抄无表号的长度数字，也不把该长度实验说成ANN吞吐实验。

出处：[原文入口](https://www.cs.umb.edu/~poneil/ordpath.pdf)；摘要、§2–3.5（PDF pp.1–5）、§4–7（PDF pp.5–6）；重点是插入、祖先查询、标签长度与边界，不复算实验数字。。

## limits

**我的判断：** 原件研究XML树的路径标签；§4–7把深度、fan-out和careting造成的标签长度作为问题讨论。§6的global numbering变体将文档序标识与祖先信息分开，不能混作同一标签保证。插入不重标的结论不能直接读成子树move/重挂接也无重写成本。

**我的判断：** 



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/1007568.1007686)。
