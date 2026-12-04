---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# 多源检索论文精读 | InfoMosaic-Bench：接上领域接口，不等于会查证

**原题：** InfoMosaic-Bench: Evaluating Multi-Source Information Seeking in Tool-Augmented Agents  
**作者：** Yaxin Du、Yuanshuo Zhang、Xiyuan Yang、Yifan Zhou、Cheng Wang、Gongyi Zou、Xianghe Pang、WenHao Wang、Menglan Chen、Shuo Tang、Siheng Chen  
**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/44f09d1973a88529b40029e6c3693ded-Paper-Conference.pdf)  
笔记：[[du-2026-infomosaic-bench]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

**一句话：** 用可回溯的跨源任务考察代理能否找到、调用并拼接不同来源的证据。**学术价值：** 把工具处理与最终正确性放在同一基准。**工业价值：** 可用来设计工具接入验收。**直觉类比：** 不只问能否打开地图和账本，而是问能否用地图定位、再用账本核实。

## 知识地图

真实工具返回值 → 约束与验证 → 去除捷径 → web-only / domain-tool 评测 → 失败归因。

## 论文精读

### Why — 研究动机

网页信息不一定覆盖问题需要的结构化事实；反过来，给模型更多接口也不自动解决路由和参数选择。旧评测若把 API 调用与知识问答分开，就看不到两者在同一任务中如何互相制约。

### What — 核心方法

InfoMosaic-Flow 以工具返回为事实锚点，让任务条件跨来源相互依赖，再剔除能被简单查询绕开的样本。数据含地图、医疗/生物、视频、网页、金融及综合域。

### How — 实现机制

（1）Organizer 拟定约束并验证任务；（2）Worker 执行连续工具调用以取得具体结果；（3）自动过滤平凡工具调用、证据与答案不一致及表达不连贯的样本，随后人工校订。见 PDF 第 5–6 页。

### So What — 实验与证据

基准含 621 题、77 个 MCP 工具（PDF 第 6 页表 1）。Accuracy 要求严格端到端成功；Pass Rate 给出比整题命中更细粒度的通过视角（第 6–7 页）。GPT-5 同一基准的 Accuracy：

| 范围 | 仅网页 | 领域工具 |
|---|---:|---:|
| 全体 | 38.18% | 38.61% |
| 地图 | 32.59% | 40.00% |
| 视频 | 36.00% | 46.00% |
| 金融 | 41.00% | 30.00% |

见 PDF 第 8 页表 3。单领域的领域工具设置只开放对应工具，不是向相同网页设置无条件加工具。

### Now What — 对项目的启发

**我的判断：** 将候选工具选择、参数执行、跨源连接与最终验真分开打点；否则整体分数会掩盖某个域上线后的退步。

## 术语词典

- **MCP：** 连接模型与外部工具的协议。
- **跨源依赖：** 一个来源的返回值是解释或使用另一个来源的前提。

## 批判性评估

**我的判断：** 构造过程假定跨源依赖不能被未发现的同义查询绕开；网页与领域工具的替换实验也无法识别互补性。后续应在同一题目同时比较仅网页、仅领域工具和混合工具，固定预算、记录源级可用性，并人工复核捷径。

## 参考资料

- [InfoMosaic-Bench: Evaluating Multi-Source Information Seeking in Tool-Augmented Agents · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/44f09d1973a88529b40029e6c3693ded-Abstract-Conference.html)。
