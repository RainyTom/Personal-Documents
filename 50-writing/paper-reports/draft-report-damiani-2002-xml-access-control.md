---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: rbac-vector-search
---

# XML 授权论文精读 | 让同一份 XML 文档产生不同授权视图

**原题：** A Fine-Grained Access Control System for XML Documents  
**作者：** Ernesto Damiani、Sabrina De Capitani di Vimercati、Stefano Paraboschi、Pierangela Samarati  
**出处：** ACM Transactions on Information and System Security，2002 · [原文入口](https://doi.org/10.1145/505586.505590)  
笔记：[[damiani-2002-xml-access-control]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** Damiani 等用 XML 结构和内容表达文档内授权，按请求者生成只含可见信息的文档视图（摘要、§1）。
- **学术价值：** 将 DTD 级规则与实例级例外、局部规则与递归传播放入同一个授权模型。
- **工业价值：** [推断] 组织可保留统一文档结构，再按读者裁剪共享内容，不必为每类读者复制一套原始文件。
- **直觉类比：** 总部规定一类表格哪些栏位可共享，某份表格还有局部例外；交付的是裁剪后的表格，而不是整份原件。

## 知识地图

请求身份与位置 → URI/XPath 定位文档节点 → DTD 及实例授权 → 传播和冲突处理 → 请求者视图。

## 论文精读

### Why — 研究动机

文件级许可只决定是否打开整份文件，无法表达“可看项目说明，不可看其中的敏感属性”。XML 把内容分成有语义的嵌套元素及属性，为文件内授权提供作用单位（§1–2）。

### What — 核心方法

模型支持用户和组、来源位置、XPath 定位的元素与属性，以及正负授权。DTD 级授权覆盖符合该模式的文档；实例级授权表达具体文件的例外。局部规则可影响当前元素的直接属性，递归规则可向子树传播（§3–5）。

### How — 实现机制

对请求计算适用授权，并对传播形成的冲突执行优先规则，再形成文档视图。§5.1 明确描述更具体对象上的显式冲突可终止传播；这不是无条件全局拒绝覆盖。文中 §1.2 将视图计算、写入支持与处理器实现分别定位到 §6–8。

### So What — 实验与证据

§2 的医院 DTD 与示例文档（图 1–2）说明同一模式可实例化出不同节点，§5.1 用组织与站点的授权层次说明规则落点，§1 描述 Java 服务端原型。未用这些例子推导部署性能。

### Now What — 对项目的启发

**我的判断：** 若向量由多个 XML 字段生成，先明确定义字段标签与向量可见性的关系，避免“文档可见”被误当成“所有派生内容可见”。策略差分测试应同时覆盖规则层级、节点具体性及实例例外，而不只检查最终文档 ID。

## 术语词典

| 术语 | 含义 |
|---|---|
| DTD | 定义一类 XML 文档结构的文档类型定义 |
| Instance authorization | 绑定某一具体文档的授权 |
| Authorization sheet | 表示一组授权的 XML 文档 |
| Document view | 对请求者实际可交付的文档表示 |

## 批判性评估

**我的判断：** 证据建立在 XML 树、受控请求者身份及服务端视图处理之上；医院例子用于阐述，不代表生产数据。裁剪语义不能直接外推为多父关系、ANN 召回或索引隐私。后续应对文本视图与衍生向量分别建立 oracle，并显式规定输出的结构约束。

## 参考资料

- [作者团队托管的原文 PDF](https://spdp.di.unimi.it/papers/xml-tissec.pdf)；[可读的同刊正文](https://www.academia.edu/2983173/A_fine_grained_access_control_system_for_XML_documents)：§1–5；期刊 pp. 169–202。
