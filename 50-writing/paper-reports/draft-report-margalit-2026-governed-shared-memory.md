---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: vector-index-frontier
---

# 共享记忆治理论文精读 | MemClaw：搜不到不等于读不到

**原题：** Governed Shared Memory for Multi-Agent LLM Systems  
**作者：** Yanki Margalit、Nurit Cohen-Inger、Erni Avram、Ran Taig、Oded Margalit  
**发表：** arXiv v1，2026  
**来源：** [论文页面](https://arxiv.org/abs/2606.24535v1)  
笔记：[[margalit-2026-governed-shared-memory]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 把跨 agent 记忆看作受策略控制的分布式状态，并在生产接口上检验。
- **学术价值：** 把发现、访问、传播、替代与来源还原拆成可独立测量的性质。
- **工业价值：** 实测暴露了接口间策略不一致及写入流水线的次序问题（§§8–9）。
- **直觉类比：** 档案室不在目录里展示文件，并不代表所有借阅窗口都执行同样的规则。

## 知识地图

记忆对象（内容、作用域、作者、版本） → 写入与传播策略 → 作用域访问及版本解析 → 来源回溯 → 通过 ArgusFleet 分项测量。

## 论文精读

### Why — 研究动机

团队 agent 对同一条记忆可能有不同可见权限；更新后的事实还可能通过异步路径传播。仅靠语义相似度无法判断读取资格、有效性和出处（§4）。

### What — 核心方法

论文提出 scoped retrieval、temporal supersession、provenance graph 和 policy-governed propagation，并在 MemClaw 上用 ArgusFleet 检测接口行为（§§5–7）。

### How — 实现机制

记忆对象保留写入者、派生关系和替代信息；不同探针分别测搜索中的发现性和直接读取中的授权结果。传播实验另用紧密逐条观测区分真实写入可见窗口和批量探针调度间隔（§§7–8）。

### So What — 实验与证据

最清晰的正结果是深度为四的链路 50/50 重建成功且写入者正确，逐跳时间低于一秒（摘要、Fig. 4）。Table 3 及 §9.1 记录了子租户直接读取的策略不对称与修复后的复测结果；不能把租户级凭据的可达性直接算作子租户越界。摘要与 §8 还报告，冲突写入获准后可以替代旧事实，但同步近重复过滤可能让新事实在异步冲突识别前被丢弃。

### Now What — 对项目的启发

**我的判断：** [推断] 给作用域过滤写统一的可见性契约并覆盖每类读取入口；将“新值改变旧事实”与“字面近似”作为独立写入判定，用更正、迟到消息和跨角色读取构造回归样例。

## 术语词典

- **Scope：** 由身份、所属群组及策略确定的可见范围。
- **Supersession：** 保留旧事实踪迹，同时标明其已被替代。
- **Write-to-visible：** 从写入到合规读者能够观察到事实的时间。

## 批判性评估

**我的判断：**

- **假设：** [推断] 面向下游的记忆事实需要稳定的来源身份和可声明的传播边界。
- **实验：** 这是一项单服务测量，不是与其他系统的横向基准；不同探针不能互代。
- **边界：** 未观察到传播越界只描述测试条件，不能证明所有部署和读写模式安全。
- **后续工作：** [推断] 对同一组更正前后状态同时验证版本可见性、授权一致性和索引及时性。

## 参考资料

- [论文页面](https://arxiv.org/abs/2606.24535v1) · [原文 PDF](../../11-papers-pdf/agent-memory/margalit-2026-governed-shared-memory.pdf) · [[margalit-2026-governed-shared-memory|原始笔记]]
- §§4–9；Tables 2–3、Figs. 4、6；[ArgusFleet](https://github.com/caura-ai/argusfleet)。
