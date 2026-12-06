---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Zephyrus: An Agentic Framework for Weather Science ｜ Zephyrus：一个用于气象科学的智能框架"
authors: ["Sumanth Varambally","Marshall Fisher","Jas Thakker","Yiwei Chen","Zhirui Xia","Yasaman Jafari","Ruijia Niu","Manas Jain","Veeramakali Vignesh Manivannan","Zachary Novack","Luyu Han","Srikar Eranky","Salva Rühling Cachay","Taylor Berg-Kirkpatrick","Duncan Watson-Parris","Yian Ma","Rose Yu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=aVeaNahsID
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Zephyrus: An Agentic Framework for Weather Science

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008692) · [OpenReview](https://openreview.net/forum?id=aVeaNahsID) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/zephyrus_an_agentic_framework_for_weather_science/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fdb68188032a5c58376029549000f5fc-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** Zephyrus 给语言代理提供可执行的气象数据和模型工具，并按不同答案类型检验科学正确性。 **学术价值：** 同底座对比纯文本、一次成稿和执行反馈三种方式。 **工业价值：** 可借鉴于可追溯的气象探索，不等于可独立发布预警。 **直觉类比：** 把口试换成可查观测档案和运行计算的实操考核。

## 知识地图

气象问题 → Python 工具环境（数据索引、地理编码、预报与气候统计）→ 计算或迭代修正 → 按答案类型验证（§3–4）。

## 论文精读

### Why — 研究动机

气象模型能处理数值场，却不直接理解自然语言工作指令；纯文本 LLM 能解读问题，却没有足够数值依据去回答特定时空的气象查询。

### What — 核心方法

ZephyrusWorld 提供结构化工具；ZephyrusBench 将历史查询、预报、极端事件及描述性任务放进同一工作流，但分答案类型打分。任务有专家模板，也有从天气报告提取主张、用 ERA5 验证的半合成样本（PDF 第 5–7 页）。

### How — 实现机制

1. 根据工具文档、单位和坐标系生成 Python。
2. Direct 生成完整解答程序，允许修复运行错误；Reflective 每轮运行代码块，读取中间结果后决定继续查询还是修正。
3. 评估先抽取结构化答案，再按数值、时间、地点等类型使用各自判据（§3.2、§4.2）。

### So What — 实验与证据

ZephyrusBench 有 49 类任务、2,230 个样本（PDF 第 6 页，表 1）。在整个基准上，GPT-5-Mini 纯文本、Direct、Reflective 的正确率为 17%、58.5%、61.2%，分别按各题判据判断是否正确（PDF 第 9–10 页，图 4、§5）。Qwen3-30B 和 Gemini 2.5 Flash 的 Direct 则高于 Reflective（同节）。因此获得数据工具与增加反思轮次是两个不同的设计选择。

### Now What — 对项目的启发

**我的判断：** 为天气查询保存变量、单位、空间范围、预报起报时刻与数据版本；默认优先返回可核验的量，再允许代理撰写解释。

## 术语词典

- **ERA5 再分析：** 将观测与物理模型结合得到的历史气象数据产品。
- **Direct / Reflective：** 前者交付整体程序，后者把运行结果作为后续推理的观测。

## 批判性评估

**我的判断：** 模板题的参考口径假设同一个时空尺度足以回答问题；汇总正确率不能说明业务预报在数据延迟、异常天气及新地区的可靠性。可按年份和地区留出事件、禁止使用起报时刻之后的输入、按提前量报告误差和校准。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fdb68188032a5c58376029549000f5fc-Paper-Conference.pdf)：§3–5、表 1、图 4。

项目：[[iclr-2026-agent-reading]]。
