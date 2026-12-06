---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents ｜ MMSearch-Plus：多模态浏览代理的溯源感知搜索基准测试"
authors: ["Xijia Tao","Teng Yihua","Xinxing Su","Xinyu Fu","Jihao Wu","Chaofan Tao","Ziru Liu","Haoli Bai","Rui Liu","Lingpeng Kong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=VGYgG2GH0d
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009159) · [OpenReview](https://openreview.net/forum?id=VGYgG2GH0d) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mmsearch-plus_benchmarking_provenance-aware_search_for_multimodal_browsing_agent/)

英文标题：MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents  
作者：Xijia Tao、Yihua Teng、Xinxing Su、Xinyu Fu、Jihao Wu、Chaofan Tao、Ziru Liu、Haoli Bai、Rui Liu、Lingpeng Kong  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7291251c42879a93141d1340a96c6a22-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 把图像中的局部线索当成检索起点，要求浏览 Agent 找到并核验图片之外的事实。
- **学术价值：** 区分“识别了什么”与“能否用识别结果追到正确出处”，并在同一基准比较不同工具配置。
- **工业价值：** **我的判断：** 可用作图片查证、媒体素材档案检索的验收原型。
- **直觉类比：** 拿一帧比赛录像去查比分，先圈出记分牌和选手标志，再到对应赛程核对，不能见到相似场地就下结论。

## 知识地图

局部线索 → 空间／时间外推 → 图片或文本检索 → 相似候选交叉核验 → 图外答案。SoM 为局部线索提供坐标，不替代核验。

## 论文精读

### Why — 研究动机

给检索题配图不说明图有用：模型可能凭题干和文本搜索作答。论文把设计重点放在图像细节是否参与搜证过程，而不只看输入模态（PDF 第 1、3 页）。

### What — 核心方法

MMSearch-Plus 包含 311 个配图任务（PDF 第 4 页 §2.3）。空间外推要求由画面可见物关联画外空间信息；时间外推则定位事件或时间片，再查在该帧之外的信息。两类都使简单图像描述不足以直接作答（PDF 第 3 页图 2）。

### How — 实现机制

1. 从公开视频或学术资源选图，构造要借助图像定位出处才能求解的题目（PDF 第 3–4 页）。
2. 在统一浏览框架中交替调用文本和反向图片搜索；开启 SoM 后，可以按标记裁剪局部、放大细节，或用该区域发起新查询（PDF 第 5–6 页）。
3. 以可接受答案集合让模型评审判定对错，汇总端到端准确率；答案判定不是对证据链每一步的独立审计（PDF 第 5 页 §2.4）。

### So What — 实验与证据

| 基座模型 | Full Rollout | Full Rollout + SoM |
|---|---:|---:|
| o3 | 36.0% | 37.6% |
| Gemini-2.5-Pro | 23.8% | 27.7% |
| Qwen-2.5-VL-72B | 6.1% | 7.1% |

数据为 PDF 第 6 页表 1。o3 的仅文本检索配置已达 37.0%；这不等于不看输入图像，而是不给图像搜索工具。第 9 页图 6 的错误分析针对 Gemini 完整检索轨迹，指出页面定位和区分视觉相似事件是具体失误来源。

### Now What — 对项目的启发

**我的判断：** 让查证记录保存区域坐标、查询方式、最终支持网页和被排除的相似候选，用户才有机会审核相似图误认。

## 术语词典

- **SoM（Set-of-Mark）：** 通过视觉标记引用图片中的区域，便于定位、放大和发起检索。
- **图外事实：** 由图像导向、却不能从像素直接读出的答案，例如一帧比赛画面对应赛事的最终比分。

## 批判性评估

**我的判断：** 设计依赖公开网页留下可追索记录；受搜索排序和索引更新影响，单次实验不能区分视觉推理瓶颈与找不到页面。建议固定检索快照，再以同一基座做原图、局部遮挡和纯题干对照，同时独立审查答案和引文归属。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7291251c42879a93141d1340a96c6a22-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
