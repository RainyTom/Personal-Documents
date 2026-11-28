---
type: writing
status: draft
created: 2026-11-28
updated: 2026-11-28
target: TrieHI 作者（wmzssy@hdu.edu.cn）
deadline: ""
project: vector-index-frontier
tags: [writing, email]
---

# 邮件草稿：向 TrieHI 作者询问底层 ANN 索引

**收件人：** wmzssy@hdu.edu.cn
**主题：** TrieHI（arXiv:2606.16903）复现咨询：DSQ 实验中 PG/IVF 执行器的实现与参数

---

王老师您好：

我们正在基于你们发布的 WIKI-Dir / ARXIV-Dir 数据集与 OpenViking 代码快照，复现 TrieHI（arXiv:2606.16903）的 DSQ 实验（输入向量 + 目标目录的递归/非递归 top-k）。元数据层的对比（PE-ONLINE / PE-OFFLINE / TRIEHI，同口径精确打分）已经跑通，结果方向与论文一致。进入端到端实验时遇到几个实现层面的问题，想请教：

**1. PG / IVF 执行器的实现与参数。** 我们在 OpenViking 快照里只找到 `BruteForceIndex`（`bruteforce.h`）与可选的 cuVS CAGRA 路径，没有找到 HNSW/IVF 的实现。请问：

- Table IV / V 里的 PG 是 Viking 内部的什么图索引（算法、出度、ef 等参数）？IVF 的 nlist / nprobe 是多少？
- 目录层产出的候选集合（Roaring 位图）如何进入执行器：图遍历 / 倒排扫描中的位图预过滤，还是检索后过滤？

**2. 复现入口。** 数据集仓库（KurtPatrickHere/dir-vector-dataset）README 目前为空；OpenViking 快照中未见 PG/IVF 源码。能否提供实验所用引擎的版本/commit 与构建配置，或复现脚本？我们也愿意把复现代码、结果与数据核验报告反馈给你们。

**3. 数据集两个问题：**

- WIKI-Dir 发布的 query 向量，与我们用 bge-m3 对 query 文本的嵌入余弦接近 0（与语料向量空间不一致）。是否 query 向量使用了别的模型或预处理？
- 发布的 ground truth（dbpedia groundtruth.tsv / arxiv ground truth）与发布向量下的 top-100 重合度很低。GT 是相关性标注（如何构造？）还是暴力 top-k？

另外，Table IV 的解析延迟实验的硬件与软件版本（48 核 Xeon 4310 / 125 GB、Viking 具体版本号）也方便的话请告知，方便我们对齐口径。

我们计划将 DSQ 复现结果在后续论文中引用并致谢。期待回复，谢谢！

（姓名 / 单位 / 邮箱）

---

**发送前自查**：自我介绍一句（读者是谁、为什么是我们）；问题编号、每问一个焦点；主动提出反馈复现代码（降低对方成本）；硬件/版本问题放在最后，答不答都不阻塞前三个问题。
