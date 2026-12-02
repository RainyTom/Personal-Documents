---
type: writing
status: draft
created: 2026-12-02
updated: 2026-12-02
target: DAGScope 最终研究方案：目录约束下的单图向量检索
deadline: "2026-12-02"
project: vector-index-frontier
tags: [writing, ann/filtered, use/agent-memory]
---

# DAGScope 最终方案：在单图上保留合法绕路，换入反向捷径

`witness_only` 在建图时换边，不在查询时扩大 beam。在 SIFT10M 的 1%–2% 合法范围组，修补后的图用 `B=128` 达到 **90.7% Recall@100、6,809 QPS、平均 1,883.9 次算距**；未修补的同一底图用 `B=256` 为 **88.0%、3,417 QPS、3,477.5 次**。[同轮结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv)

项目：[[vector-index-frontier]]。淘汰路线、消融、停跑记录和旧版汇报原文见 [[draft-dag-scope-ann-failures]]。

## 1. 查询契约：一个文件、一份向量、一行出边

输入为查询向量 $q$、目录 $u$、递归标志和 $k$。非递归查询只允许直绑 $u$ 的文件，记作 $L_u$；递归查询允许 $S_u=L_u\cup\bigcup_{c\in\mathrm{children}(u)}S_c$ 中的文件。`children` 含规范子目录及目录链接；同一文件从多条路径或多个绑定进入集合时，只保留一个 ID。检索按（平方 L2，文件 ID）排序，近似返回允许集合内的前 $k$ 项，空集返回空结果。

目录 DAG 和文件导航图承担不同职责。Catalog 保存成员关系、位图和入口种子；向量索引只保留一张有向 CSR。代码中的 `view` 是“目录 × 递归标志”的元数据键，不对应另一张向量图。

## 2. 建图：先合并直属邻接，再交换有绕路的边

1. **建直属图。** 逆拓扑计算各目录的精确成员集合。在每个非空 $L_u$ 中临时建 HNSW，取底层邻接，按平方 L2 和 α-RNG 剪枝。目录同时含规范成员和链接成员时，分别构建临时索引并跨组查近邻，补入直属候选。
2. **提名向下跳边。** 对 $L_u$ 中的每个源文件，从本目录及各非空直接子目录的直属图，以 `efConstruction` 搜索候选。优先取各子目录的近邻代表，再填其余候选。直接子目录没有直属文件时，不经它提名文件级跳边；递归查询仍能从其后代取得入口。
3. **合并成一张底图。** 每个源文件只汇集其各直属绑定产生的组内行和跳转行。若有 $h$ 个非空提议行，按作用域从小到大，每行先取至多 $\max(1,\lfloor M/h\rfloor)$ 个未选端点；余位将候选按 ID 去重，再按距离竞争。仅当对这条边的每个提议作用域都有已选邻居满足几何遮挡条件时，才因遮挡剪去候选；物理槽满时截断。此步只产生底图，临时 HNSW 层不参与查询。
4. **提名新端点。** 顺扫底图：若有 $z\to x$ 而没有 $x\to z$，则 $z$ 可以成为 $x$ 的反向捷径。每个目的点设 16 个哈希桶，各保留一个最小哈希的入边源；每行最多取 16 个反向候选和 16 个向前两跳候选，去掉自身、已有端点和重复提名。这个临时入边表不参与查询。
5. **用永久见证换边。** 将每行从 0 编号，冻结偶数槽，只替换奇数槽。要把 $x\to y$ 换成 $x\to z$，必须找到冻结边组成的 $x\to p\to y$，两段的平方距离都不大于 $D(x,y)$。凡同时含 $x,y$ 的直属或递归作用域，都必须含 $p$；**新端点 $z$ 不必属于全部这些作用域**。源点所属作用域超过掩码容量 64 时保留原行，不截断其成员资格。

候选还须满足 $2D(x,z)\leq3D(x,y)$。合格交换按 $(D(x,y)-D(x,z)+0.25\min(v,D(x,z)))/(1+D(x,y))$ 从高到低选择。对由中继提名的 $z$，$v$ 为中继到 $z$ 的平方距离；反向提名取 $\lfloor D(x,z)/2\rfloor$。平分按新端点 ID、旧槽号打破。每行最多交换 3 次，行长不变。候选与评分只读原图、向量和 Catalog，不读评测查询或真值。[底图构建](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/graph.hpp) · [反向提名](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v4.hpp) · [最终换边规则，mode 2](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v5.hpp)

![两个重叠目录中，同一次边交换的不同结果](../attachments/fig-dagscope-v5-witness.svg)

**保证的是原有可达性。** 图中 $x,p,y$ 同属 A、B，$z$ 只属 A。换边后 A 多了一条到 $z$ 的捷径；B 虽少一个直接出口，仍能经 $p$ 到 $y$。一般地，把任一旧合法路径上被删的边替换为它的两条冻结见证边，就得到同一作用域中的一条有向游走。其他行同时换边也不会破坏它。这个证明针对静态 Catalog，不保证中继更靠近查询，也不保证窄束一定会展开中继；目录绑定改变后须重新核验证书。

## 3. 查询：合法入口共用一个导航束，结果单独保留

先选 $L_u$ 或 $S_u$ 的精确位图。Catalog 在每个目录内先为规范成员、再为链接成员选择代表：每组至多保留接近样本均值的文件和一个较远文件。非递归查询使用本目录种子；递归查询按步长 $\max(1,\lfloor n_{\rm dir}/48\rfloor)$ 在可达目录序列上取样，每个被取到的目录读种子表前两项。对合法种子去重、打分，取最近的至多 $E=16$ 个进入初始束；没有种子时尝试使用作用域入口。[Catalog 与种子选择](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/catalog.hpp)

导航束容纳至多 $B$ 个点，已展开的槽也占宽度。每次展开最近的未展开点，扫描其 CSR 行。**遇到非法端点只跳过这一项，继续检查后面的邻居。** 合法且首次遇到的端点才算完整距离，再分别尝试进入导航束和结果堆。结果堆保留所有已打分合法点的 Top-$k$，含入口打分；离开导航束的点即使留在结果堆，也不能回流展开。没有未展开槽时停止。因此即使 `B=16`，也能从所有已打分点中返回最多 100 项。[最终评测驱动](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp) · [共用搜索内核](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v3.cpp)

![有目录链接、共享后代和多归属文件的建图与导航实例](../attachments/fig-dagscope-route-a-worked-example.svg)

图中 A 与 B 共享子目录 C，C 又含 D；文件 `x` 同时绑定 A 和 X。查 A 时，`x` 的唯一邻接行既可能有通往 C 的 `x→c`，也可能有来自 X 的 `x→z`。`z` 不合法，但同一行的 `c` 仍应展开，之后可经 `c→d` 到达更近的文件。图中 `k=B=2` 的距离与入口快照用于手算；正式评测固定 `k=100`。

## 4. SIFT10M：按作用域选择束宽

原始 SIFT10M、128 维 `uint8`、平方 L2；选择率为去重合法文件数除以 10,000,000。五组各 10 条递归查询，每条在自己的合法集合内穷举核验 Top-100。下表对每种图分别选择六档中**平均 Recall@100 ≥80% 时 QPS 最高的实测点**；同一门槛不代表实际召回相等。“距离/query”包括路由打分，不计成员位测试。合法文件数等于精确 PreFilter 每条查询需要打分的向量数。[分层清单](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/strata.json) · [逐查询记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5-detail.csv)

| 合法向量占比 | 平均合法文件数 | 底图 B / Recall@100 | 底图 QPS / 距离每 query | 最终方案 B / Recall@100 | 最终方案 QPS / 距离每 query |
|---|---:|---|---:|---|---:|
| 0.25%–0.5% | 31,889.9 | 64 / 90.0% | 16,069 / 802.2 | 64 / 90.0% | 17,759 / 794.4 |
| 0.5%–1% | 70,099.9 | 128 / 91.0% | 8,822 / 1,367.7 | 32 / 80.3% | 24,634 / 503.6 |
| 1%–2% | 162,284.1 | 256 / 88.0% | 3,417 / 3,477.5 | 64 / 84.1% | 12,489 / 1,144.0 |
| 2%–5% | 333,278.7 | 256 / 80.8% | 3,029 / 4,014.5 | 256 / 87.2% | 3,217 / 3,989.3 |
| ≥5% | 1,214,292.4 | 512 / 89.0% | 1,433 / 8,036.3 | 512 / 90.9% | 1,497 / 7,965.3 |

![最终方案在五个选择率组、六档导航束宽上的实测 Recall–QPS](../attachments/fig-dagscope-witness-only-frontier.svg)

每个面板只画最终方案，虚线标记 80% Recall@100；相邻符号连接实测束宽，不插值得分。如果只允许 `B=128/256/512`，这批查询达到 80% **组平均召回**的最小束宽：前三组取 **128**，2%–5% 取 **256**，≥5% 取 **512**。最大范围组在 `B=256` 为 **75.0%**，`B=512` 才达 **90.9%**；后一点的六轮 QPS 与底图重叠，不能据此宣称稳定提速。这些宽度不保证每条查询达标。

## 5. 构建成本、计时与复现

- **底图。** `M=32`、`efConstruction=100`、$\alpha=1.2$；16 线程建底图耗时 1,865.7 秒，285,193,503 条有向边，平均出度 28.52、最大 32。偏移与端点载荷为 1,220,774,020 字节，含 24 字节文件头的完整 CSR 为 1,220,774,044 字节；二者均不含向量与 Catalog。[底图构建记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-route-a-full-4PvB5q/our/build.json) · [文件大小与指纹](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/graph-origin.json)
- **修补成本。** §4 的内部消融顺扫全图，用 8.47 秒和 480 MB 临时空间建立反向提名表，各臂只物化共同的 26,726 行。[消融日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.log)。§6 的外部对照另行修补了所有 10,000,000 行，计时使用真实全图布局，不复用 §4 的紧凑行 QPS。
- **查询计时。** `seed=20261201`，单线程、batch=1；每格预热后交错计时六轮，QPS 为该格 60 次查询除以总秒数。包含路由、成员检查、算距、去重和结果维护，不含位图物化、离线换边或真值核验。数值是热缓存查询内核吞吐，不能直接外推到全量线上服务。50 条查询也参与了方案选择，尚无独立目录留出集或第二个建图种子的结果。
- **复现入口。** Windows / GCC 13.2.0；[驱动首四行的编译与运行命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp) · [原始结果表，筛选 `arm=witness_only`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv)。实验目录无 Git commit，换边头文件与驱动的 SHA-256 前 12 位分别为 `67d6ac0daaaf`、`ab0b34e92f7a`。

## 6. 外部基线：iRangeGraph 逐区间搜索与全局合并

**比较的是同一次目录查询的两种执行方式。** Our Scheme 用目录位图约束一次文件图搜索；`iRangeGraph-MR` 是本项目在 [iRangeGraph 单区间算法](https://arxiv.org/abs/2409.02571) 上的多范围适配器。它把文件按规范目录 DFS 序排列，以文件 ID 去重，将允许集合编码成互不相邻的极大半开区间。长度为 1 的区间直接算一次 L2；其余区间各调用一次原生 `TopDown_nodeentries_search`，返回至多 100 项。适配器将行号映回文件 ID，用一个有界堆按（平方 L2，文件 ID）合并并排序。段内保留原生并列选择规则。这不是论文原生支持一次搜索区间并集，也不是对各目录分别建索引。[实际查询与合并代码](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/src/irg_main.cpp)

### 6.1 已完成的配对测量：SIFT1M 前 100,000 条

40 个冻结查询全部使用：20 个直属、20 个递归。两臂逐查询核对了完整合法文件 ID 集和查询向量，并在该集合里穷举核验 Top-100。Our Scheme 的 100,000 行在计时前全部物化；iRangeGraph 重载匹配同一 DFS 顺序的完整 `M=16, efConstruction=200` 索引。两臂均为单线程、batch=1，每个查询预热一次后重复 6 轮。计时包含路由或逐区间调用、打分及最终合并排序，不含事先生成位图或区间计划的时间。

| 平均 Recall@100 门槛 | Our Scheme：最快达标实测点 | iRangeGraph-MR：最快达标实测点 |
|---|---|---|
| ≥80% | B=32；87.825%；47,716 QPS；314.33 次 L2/query | ef=64；88.900%；2,937 QPS；1,491.93 次 |
| ≥99.8% | B=256；99.850%；8,206 QPS；960.15 次 | ef=128；99.825%；2,484 QPS；1,768.30 次 |
| 100% | 六档均未达到，最高 99.950% | ef=256；100%；1,890 QPS；2,120.08 次 |

在实际召回最接近的 99.8% 门槛，两臂只差 0.025 个百分点，Our Scheme 的实测 QPS 为对方的 **3.30 倍**。该倍数只属于这 40 个查询。Our Scheme 原生使用 `uint8`，iRangeGraph 原生使用无损转换后的 `float32` 及分层边布局，因此这一差异包含数据布局和适配器的开销，不能全部归功于换边。`B` 限制全局导航束，`ef` 作用于每个非单点区间，并非同一种预算。

![Our Scheme 与逐区间 iRangeGraph 的配对前沿；右侧为高召回区](../attachments/fig-dagscope-irangegraph-mr-paired-100k.svg)

图中圆与方形为各方法自己的实测非支配点；叉号是被同一方法另一实测点支配的配置。只在同一召回门槛内选点，不在连线上插值。[全部 12 个点、p95 与算距](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/paired.csv) · [逐计划核验与复现命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/report.txt)

### 6.2 SIFT10M：同一合法集合会拆成多少次区间搜索

沿原始 DAG 和绑定表重新展开全部 50 个目录，逐文件 ID 检查其极大连续段；全部与 iRangeGraph 的冻结计划一致。另已核对全部 10M 个 DFS 排序行对应的向量、原查询向量和真值资格。下表每格是每查询平均值，**不是基线的延迟或召回实测**。

| 合法向量占比 | iRangeGraph-MR 区间总数 | 其中直接算距的单点 | 其余原生图搜索次数 | Our Scheme 达到 80% 组平均召回时的实测 L2/query |
|---|---:|---:|---:|---:|
| 0.25%–0.5% | 6,886.3 | 6,880.7 | 5.6 | 794.4 |
| 0.5%–1% | 15,078.8 | 15,053.3 | 25.5 | 503.6 |
| 1%–2% | 34,659.9 | 34,530.0 | 129.9 | 1,144.0 |
| 2%–5% | 70,214.0 | 69,642.7 | 571.3 | 3,989.3 |
| ≥5% | 228,538.3 | 220,618.9 | 7,919.4 | 7,965.3 |

这个适配器必须对每个单点打分，且每个非单点的原生搜索至少为一个入口打分，故**区间总数是该实现的 L2 次数下界**。例如 ≥5% 组，即使不计图扩展，仅启动这些区间也至少需要平均 228,538.3 次 L2。此结论只针对逐段执行；若改为跨区间共享搜索状态，须作为另一种算法另测。距离次数不能换算成 QPS。[50 条逐查询区间计数](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-comparison/plans.csv) · [数据与作用域校验脚本](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-comparison/audit_plans.py)

**10M 的 Our Scheme 已用完整索引重测。** 不读取评测计划或真值，离线修补全部 10,000,000 行，仍为 285,193,503 条边。以独立进程加载落盘 CSR；50 条查询 × 6 档束宽的命中数、算距、路由与扩展计数全部与 §4 相符。对全部 50 条查询取均值，`B=128` 为 **82.24%、6,899 QPS、1,845.00 次 L2/query**；`B=256` 为 **91.18%、3,066 QPS、3,226.12 次**；`B=512` 为 **97.22%、1,466 QPS、5,519.16 次**。这些总体数包含各 10 条的五个组，不代表每组分别达标。[全图布局分层结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/strata.csv) · [全局六档](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/overall.csv) · [300 条配对核验](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/compare.json)

**10M 的 iRangeGraph-MR 对照已启动，尚无完整搜索结果。** 三份旧的 10M 边索引均为零字节，本轮不复用。构建保留全局段树（含根层跨区间边）、原生 `process_node` 与剪枝规则，按层落盘并保留恢复检查点；入口抽样由全局种子 `20261201` 与节点区间固定，不复现旧版时钟随机种子。其余参数固定为 `M=16, efConstruction=200, edgeLimit=16`。不均匀树夹具的完整构建、恢复和同种子原生构建产生了逐字节相同的索引；另一夹具通过原生读取及范围 Top-k 校验。全局边索引完整发布且通过结构校验后，原生执行器才依次对五个组运行 `ef=16/32/64/128/256/512`，每格单线程、预热 10 条、重复 6 轮。真实墙钟与内存压力分开记录；100k 的倍数不外推到 10M。[实时阶段](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/stages.csv) · [原生产物一致性](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/build_qualification.json) · [真实命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/commands.json)
