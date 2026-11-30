---
type: project
status: active
created: 2026-11-29
updated: 2026-11-29
goal: "为属性、继承、范围与分级权限过滤建立跨领域文献证据图谱，区分谓词语义、候选表示、更新与受限排名"
deadline: ""
tags: [project, ann/filtered, ann/access-control]
---

# 跨领域过滤搜索文献地图

本轮新增 18 篇去重论文笔记，其中 16 篇来自非向量领域、2 篇来自 filtered ANN；下载 17 篇 PDF。统一为 skimmed，逐篇标注摘要或局部正文范围，没有把下载当作精读，也没有迁移原论文的性能数字作为本项目结果。

本页连接 [[vector-index-frontier]] 与 [[rbac-vector-search]]；实验上下文见 [[exp-20261128-dsq-triehi]]。先读 [[predicate-semantics-and-inheritance]] 对齐语义，再决定文献中的表示或维护方法是否适用。

## 候选文献矩阵

同一论文只存一条笔记；表中分类为主要研究入口，不表示只能用于该轴。非 ANN 论文仍归入现有 filtered 问题域，原作领域在表中单列；未新建顶层目录或问题域。

| 入口 | 笔记 | 原作领域 | 本轮记录重点 |
|---|---|---|---|
| 属性过滤 | [[wu-2006-wah]] | 关系数据库 | 压缩 bitmap 上的逻辑运算 |
| 属性过滤 | [[chambi-2016-roaring]] | 整数集合数据结构 | 稀疏/稠密容器与集合运算 |
| 属性过滤 | [[wang-2024-cubit]] | 关系数据库 | 更新 delta、快照与并发合并 |
| 属性过滤 | [[patel-2024-acorn]] | 向量 ANN | predicate subgraph traversal；仅摘要 |
| 属性过滤 | [[li-2025-attribute-filtering-study]] | 向量 ANN | 过滤策略与实验设计；仅封面/摘要 |
| 范围过滤 | [[chan-1998-bitmap-index-design]] | 关系数据库 | equality/range encoding 与设计空间 |
| 范围过滤 | [[navarro-2012-wavelet-trees-for-all]] | 紧凑索引/计算几何 | rank/select、二维范围 counting/reporting |
| 范围过滤 | [[chan-2017-dynamic-orthogonal-range]] | 计算几何 | 动态正交范围报告与维护模型 |
| 结构与继承 | [[zhang-2001-containment]] | XML/关系数据库 | 位置区间编码与结构包含查询 |
| 结构与继承 | [[oneil-2004-ordpath]] | XML/数据库 | 插入友好的路径标签及适用边界 |
| 结构与继承 | [[bulteau-2025-incremental-reachability]] | 图索引 | append-only DAG 可达性 |
| 结构与继承 | [[agrawal-1989-transitive-relationships]] | 数据库/知识库 | 区间压缩传递闭包；仅摘要 |
| 权限与分级 | [[sandhu-1996-rbac96]] | 授权模型 | 角色偏序、会话与权限继承 |
| 权限与分级 | [[pang-2019-zanzibar]] | 分布式授权系统 | 关系重写、资源继承与因果一致性 |
| 权限与分级 | [[cutler-2024-cedar]] | 策略语言/程序语言 | 实体层级、permit/forbid 与 sound slicing |
| 权限与分级 | [[denning-1976-lattice]] | 信息流安全 | security-class lattice；仅摘要 |
| 权限与分级 | [[damiani-2002-xml-access-control]] | XML 安全 | 结构/内容细粒度授权；仅摘要，PDF 未获取 |
| 权限与分级 | [[fundulaki-2004-xpath-access-control]] | XML 安全/查询语义 | local/recursive 与允许/拒绝冲突解析 |

笔记与 PDF 分别归在 `10-papers/vector-search/filtered-search/` 和 `11-papers-pdf/vector-search/filtered-search/`，两边同层；`foundations/` 放支持向量过滤设计的非 ANN 文献。Damiani 2002 官方 PDF 返回 HTTP 403，保留原文入口，`pdf` 字段为空。Agrawal 1989 与 Denning 1976 已归档扫描原件，目前只记摘要。

| 子目录 | 主分类口径 | 代表笔记 |
| --- | --- | --- |
| `range` | 有序数值上的单区间或多区间 | [[xu-2024-irangegraph]]、[[zou-2026-rnsg]] |
| `attribute` | 属性值及复合元数据谓词 | [[li-2025-attribute-filtering-study]] |
| `set` | 查询先确定允许的 ID 集合，再在集合内排序；包含目录 scope | [[wang-2026-directory-aware]] |
| `predicate-agnostic` | 向量索引不为指定谓词预建专用结构，查询时接收资格谓词 | [[patel-2024-acorn]]、[[kim-2026-racorn]] |
| `foundations` | 范围数据结构、属性索引、集合位图与结构/权限语义；不计作 ANN | [[chan-2017-dynamic-orthogonal-range]]、[[chambi-2016-roaring]]、[[pang-2019-zanzibar]] |

前三类按候选约束归档；`predicate-agnostic` 按执行机制归档，能接收前三类谓词。每篇按主要贡献放一处。

## 先精读三篇

1. [[zhang-2001-containment]]：核对目录子树区间化究竟利用了哪些树与文档顺序假设，再看多父关系在哪一步失效。
2. [[fundulaki-2004-xpath-access-control]]：先规定本地/递归、允许/拒绝和冲突解析；这是继承过滤 ground truth 的语义入口。
3. [[wang-2024-cubit]]：区分候选 bitmap、更新 delta 与查询快照；阅读并发构建/维护时，不把其 bitmap 吞吐直接当作 ANN 加速。

rating 是本轮阅读优先级判断，不是原论文质量分或可比较的实验指标。需要具体范围表示时接着读 [[chan-1998-bitmap-index-design]] 与 [[navarro-2012-wavelet-trees-for-all]]；需要角色/资源多父或撤销时接着读 [[cutler-2024-cedar]]、[[pang-2019-zanzibar]] 与 [[bulteau-2025-incremental-reachability]]。

## 证据如何回到实验

**我的判断：** 后续增加场景时，分别记录下面四项，不把文献里的复杂度或性能倍率直接拼入当前三臂结果。细化定义见 [[predicate-semantics-and-inheritance]]。

| 接口 | 要先固定的内容 | 可借鉴的文献入口 |
|---|---|---|
| 谓词 | 本地属性、继承合并、角色/资源层级、allow/deny 与默认策略 | Fundulaki–Marx、RBAC96、Cedar |
| 候选集合 | bitmap / row-ID / 区间的语义等价；构造和物化计时是否包含在查询内 | Chan–Ioannidis、WAH、Roaring、wavelet tree |
| 更新 | 插入、MOVE、删边、属性更新、撤销分别允许什么；查询观察哪个版本 | ORDPATH、增量 DAG 索引、CUBIT、Zanzibar |
| 受限排名 | 同一允许集合、距离函数与 exact ground truth；授权错误与 recall 分开 | ACORN 与过滤 ANN 实验研究作为待精读桥梁 |

本轮不启动实验、不改算法实现或当前服务器参数，也不声称上述扩展场景已实现。

## 检索记录与版本校正

检索日期：2026-11-29。使用 paper-search 的 OpenAlex/Crossref/arXiv、arXiv MCP、出版社/作者原文与只读 Zotero 题名检索；先对 vault 已有论文去重。近期查询含 2023–2026 年范围，经典工作不加此时间限制。本轮是定向文献扫描，不是穷尽检索或 PRISMA 系统综述。

| 方向 | 已执行的检索核心词 |
|---|---|
| 属性 | bitmap index、WAH、Roaring、CUBIT、predicate filtering、ACORN、attribute filtering experimental study |
| 结构与继承 | XML containment queries region encoding；ORDPATH XML dynamic labeling；incremental reachability index DAG；transitive relationships |
| 范围 | orthogonal range reporting dynamic；Wavelet Trees for All；bitmap indexes range queries encoding |
| 权限 | role based access control hierarchy lattice；Zanzibar consistent global authorization；Cedar authorization；A lattice model of secure information flow |
| 规则传播 | A fine-grained access control system for XML documents；Specifying access control policies for XML documents with XPath |

- WAH 笔记按正式期刊年份 2006 命名；所读作者预印本标注 2005，不混写版本。
- Wavelet Trees for All 采用实际读到的 CPM 2012 作者稿及 DOI，不把这些章节页码归到 2014 期刊版。
- Attribute Filtering 的正式条目是 PACMMOD 2025；作者 PDF 文件名中的 SIGMOD26 不替代正式出版年份。
- CUBIT 在属性与范围两路命中，只建一条笔记。
- 搜索结果中同名 ACORN/CEDAR 的非相关主题不收录；Zotero 局部题名匹配不算已完成附件全文查重。
- 部分 arXiv/Crossref 调用返回 HTTP 429，记为访问缺口，不记为“没有相关文献”；转用可访问的官方 HTML/PDF。扫描 PDF 未做 OCR。

尚待读摘要/原文的近期检索入口：[arXiv 2603.09875](https://arxiv.org/abs/2603.09875)、[arXiv 2609.21284](https://arxiv.org/html/2609.21284)、[Google Research 入口](https://research.google/pubs/entitlement-is-not-authorization/)。本轮只保留入口，未写其方法结论，也未算入 18 篇。

## 实验期间的续查约定

已于 2026-11-29 在 arXiv MCP 保存四条 topic watch（每条 max_results=10）：

| 主题 | 保存的精确查询 | categories |
|---|---|---|
| 属性 | `(ti:filtered OR ti:filtering OR ti:predicate OR ti:bitmap) AND (abs:index OR abs:query)` | cs.DB, cs.IR |
| 继承 | `(ti:hierarchical OR ti:inheritance OR ti:reachability OR ti:XPath) AND (abs:query OR abs:index OR abs:authorization)` | cs.DB, cs.DS, cs.CR |
| 范围 | `(ti:range OR ti:orthogonal) AND (ti:search OR ti:query OR ti:index OR ti:reporting)` | cs.DB, cs.DS, cs.IR |
| 权限 | `(ti:"access control" OR ti:authorization OR ti:"role-based" OR ti:"attribute-based") AND (abs:search OR abs:query OR abs:hierarchy OR abs:inheritance)` | cs.CR, cs.DB, cs.DC |

这些 watch 是持久查询，不是后台定时器，也不会自动写入 vault。实验阶段结束或组会前调用 check_alerts，核对新结果后再收录；首批历史回溯已由本轮检索承担。title/category 查询可能漏掉仅摘要提及术语或分到其他类目的论文，需用上表核心词补查出版社与跨库来源。

续查交接提示词：

> 围绕 [[filtered-search-cross-domain]] 继续检索四条线。先查 vault 的标题、DOI 和 slug，再刷新已存的 arXiv watches，并补查跨库/作者来源。不限向量搜索，优先能明确解释谓词语义、继承冲突、范围表示和动态授权维护的原始工作。每条笔记保留正式元数据、PDF、实际阅读范围与 claim→method→evidence→limits；数字必须有原表/图/页码。跨领域迁移写在“我的判断”，不把结构包含当作授权，不把范围 reporting 当作 ANN top-k。更新本页入链和 log，运行 vault 校验；不启动实验或改代码。

Qdrant 本轮因 fastmcp.Context 导入错误不可用，未写入长期记忆；文献、证据与关系均已按文件系统接口保存在 vault。

## 关联

- 项目：[[vector-index-frontier]]、[[rbac-vector-search]]
- 概念：[[predicate-semantics-and-inheritance]]、[[filtered-vector-search]]、[[directory-scope-filtering]]、[[access-controlled-vector-search]]
- 当前实验：[[exp-20261128-dsq-triehi]]
