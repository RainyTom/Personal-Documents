---
type: concept
status: solid
created: 2026-11-19
updated: 2026-11-19
aliases:
  - vault schema
tags:
  - meta
---

# 字段契约

本页是 frontmatter 的**唯一事实源**，`AGENTS.md` 里的表是它的摘要。改字段先改这里，再改模板与 `bases/`。

## 通用字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `type` | text | `paper` `concept` `idea` `experiment` `writing` `project` `daily` |
| `status` | text | 取值见下表；**枚举外不写** |
| `created` / `updated` | date | `YYYY-MM-DD`；每次实质修改更新 `updated` |
| `tags` | list | 起分类作用的短标签；层级标签用 `/` |
| `project` | text | 所属项目 slug（不加 `[[]]`，Bases 里按文本分组） |

## 状态枚举

| type | status |
|---|---|
| paper | `inbox` → `skimmed` → `read` → `processed` |
| concept | `stub` → `solid` |
| idea | `raw` → `testing` → `supported` / `refuted` / `parked` |
| experiment | `planned` → `running` → `done` / `failed` / `abandoned` |
| writing | `outline` → `draft` → `review` → `final` |
| project | `active` → `paused` → `done` |

`result`（experiment 专属）独立于 `status`：`supported` / `refuted` / `inconclusive`。

## 各类型示例

### paper

```yaml
---
type: paper
status: read
created: 2026-11-19
updated: 2026-11-19
title: "Efficient and robust approximate nearest neighbor search using HNSW graphs"
authors: [Malkov, Yashunin]
year: 2018
venue: TPAMI
arxiv: "1603.09320"
doi: ""
url: https://arxiv.org/abs/1603.09320
pdf: attachments/malkov-2018-hnsw.pdf
code: https://github.com/nmslib/hnswlib
rating: 5
key_claim: "分层可导航小世界图在亿级规模下取得优于 IVF 的召回-延迟折中"
project: ann-benchmark
tags: [paper, ann]
---
```

`key_claim` 一句话、可被证伪、不写"效果很好"。`pdf` 是仓库相对路径，文件缺失不要编造。

### concept

```yaml
---
type: concept
status: solid
created: 2026-11-19
updated: 2026-11-19
aliases: [HNSW, Hierarchical Navigable Small World]
sources: ["[[malkov-2018-hnsw]]"]
tags: [concept, ann]
---
```

概念页只讲"是什么/为什么/怎么用/边界"，不复述论文实验。

### idea

```yaml
---
type: idea
status: testing
created: 2026-11-19
updated: 2026-11-19
hypothesis: "在 SIFT1M 上，按查询分布自适应调整 ef_search 可将 P99 延迟降低 30% 而 recall@10 损失 <1%"
next_action: "先跑固定 ef 的基线，记录 P99 与 recall"
evidence: ["[[exp-20261119-adaptive-ef-baseline]]"]
project: adaptive-ef
tags: [idea]
---
```

`hypothesis` 必须含：数据集、指标、阈值方向。没有阈值就不是假设，是愿望。

### experiment

```yaml
---
type: experiment
status: done
created: 2026-11-19
updated: 2026-11-19
date: 2026-11-19
seed: 0
config: configs/adaptive_ef.yaml
commit: "a1b2c3d"
metrics:
  recall@10: 0.962
  p99_ms: 4.1
result: supported
project: adaptive-ef
tags: [experiment]
---
```

`metrics` 的键用统一口径（`recall@10`、`p99_ms`、`qps`），跨实验才能比。不同口径的对比直接拒绝。

### writing / project

```yaml
---
type: writing
status: draft
created: 2026-11-19
updated: 2026-11-19
target: NeurIPS 2027
deadline: 2027-05-20
project: adaptive-ef
tags: [writing]
---
```

```yaml
---
type: project
status: active
created: 2026-11-19
updated: 2026-11-19
goal: "自适应 ef 在 P99 延迟上拿到 30% 收益且 recall 不降"
deadline: 2027-05-20
tags: [project]
---
```

## 自检

```bash
python 90-meta/validate.py          # 必需字段、枚举、命名、孤立笔记
```

## 不写什么

- 不写 `date:`（用 `created`），不写 `title:` 于非 paper 类型（文件名即标题）。
- 不写 `[[链接]]` 到 `project` 字段（那是文本分组键）；链接放正文。
- 不写未核实的数字。不确定就写 `[未验证]`，不要用"大约/通常"包装。