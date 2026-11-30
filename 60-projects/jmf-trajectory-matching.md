---
type: project
status: active
created: 2026-11-30
updated: 2026-11-30
goal: "整理 IBFTM v8 与 EPCQP、ContactGuard 的轨迹查询语义、安全假设和实验证据，为统一口径比较准备来源。"
deadline: ""
tags: [project, spatiotemporal/privacy]
---

# 轨迹隐私查询与 IBFTM

已录入用户指定 MinerU 目录中的三篇论文及原始 PDF，均为 skimmed。

| 研究问题 | 笔记 | 方法次轴 | 版本 |
|---|---|---|---|
| 时空数据 → 隐私查询 → 接触追踪 | [[lu-2025-epcqp]] | 投影安全编码、HTG-index、过滤表 | TMC 2025，出版信息据 IBFTM 参考文献 |
| 时空数据 → 隐私查询 → 接触追踪 | [[li-2023-contactguard]] | Geo-I + MPC | DASFAA 2023；提供材料目录标注 arXiv 2303.02838 |
| 时空数据 → 隐私查询 → 轨迹匹配 | [[jiang-2026-ibftm]] | 网格向量化、格密码、身份基加密 | 本地 v8，发表年份未验证 |

## 录入范围

来源目录：`C:/Users/24809/PersonalWorkspace/ScholarWorkspace/202611-jmf-experiments/paper/mineru/`。读取现有 MinerU Markdown，不重复转换。笔记按 `10-papers/spatiotemporal/privacy/{contact-tracing,trajectory-matching}/` 分类；PDF 在 `11-papers-pdf/` 镜像相同层级。主分类回答论文研究什么问题，方法只作次轴；不因存在候选过滤就归入 filtered ANN。

**我的判断：** 比较前先对齐接触是否要求持续、是否逐时刻匹配、输出用户还是轨迹、安全模型及准确率分母。ContactGuard 原文摘要与实验段的最大倍率表述不同，已在笔记保留出处。此处没有开展实验或认定三方案同口径。

## 大规模数据集候选（2026-11-30）

分档按轨迹条数，不按 GPS 点数；按车辆汇聚的长轨迹单列口径。以下规模都是来源所报告，尚未下载清洗，不能当作本项目可用规模。当前 `sync_window_v1` 要求真实同步时间，不能把每条行程的起点归零后当作同一时刻。

| 档位 | 数据与版本 | 来源规模与单位 | 近期论文支撑 | 获取与适配条件 |
|---|---|---|---|---|
| 1万–10万 | Geolife | Microsoft 当前下载说明报告 17,621 条轨迹、182 用户；ConvTraj 清洗后使用 13,386 条 | ConvTraj，PVLDB 18(4)，2025，§6.1 Table 2 [S2] | 官方 ZIP 入口 [S1]；逐点带时间，跨多年且对象少，同窗非自身正例数待盘点 |
| 1万–10万，按对象汇聚 | T-Drive 公开 sample | 10,357 辆 taxi 的一周轨迹；不是 10,357 个已分段行程 | 官方数据说明 [S3]；本轮未核到近期论文同一公开版本的完整字段保留情况 | 比当前 4,142 对象子集更大；不能把原研究更大私有库称为公开完整版 |
| 10万–100万 | Chengdu，TrajMamba 处理版 | 140,000 条轨迹，2018-09-30—10-10 | TrajMamba，NeurIPS 2025，Appendix C Table 7 [S4] | 作者仓库仅提供 small samples，完整数据可获取性未验证；不照搬其压缩/去点策略到持续接触真值 |
| 10万–100万 | Xian，TrajMamba 处理版 | 210,000 条轨迹，2018-09-29—10-15 | 同上 [S4] | 同上；与 2016 年 GAIA 版本分开记录 |
| 10万–100万 | Chengdu / Xian，JGRM 扩展版 | README 声明补充 200k 版本；各文件实际行数未验证 | JGRM，WWW 2024；作者 README 的 2025 年扩展发布 [S5] | 有 Google Drive 链接，未下载验证；loader 使用 tm_list/lng_list/lat_list，必须保留原表，不能用已覆盖时间维的模型 tensor |
| 10万–100万，分段口径 | SF Cabspotting | 2024 论文报告 537 辆车、11,220,491 个 GPS 点，按 Dt=90s 分割得 521,135 条轨迹 | Path-based traffic flow prediction，EDBT/ICDT Workshops 2024，§5 [S6] | 官方 DataPort 有匿名车辆、经纬度和 UNIX time [S7]；需账号，未登录下载。分段数不代表并发对象数；论文层级是 workshop |
| 百万以上 | Porto 原始行程库 | 1,710,671 条行程，442 辆 taxi；ConvTraj 清洗后 1,601,579 条 | ConvTraj，PVLDB 18(4)，2025，§6.1 Table 2 [S2] | UCI 有公开 ZIP、CC BY 4.0 [S8]；TIMESTAMP + 15s POLYLINE 可恢复标称绝对采样时间，缺测行须另处理；同窗并发对象仍只有数百 |
| 百万以上 | Chengdu，GIST 使用版 | 6,000,000 条轨迹，论文称 2016 年 10 月 | Efficient and Private Federated Trajectory Matching，TKDE 2024；所读预印本 §V-A Table II [S9] | 场景最贴近 FTM，但原始数据入口当前未成功访问；未取得该版本，不能承诺可下载 |
| 百万以上 | Xi’an，GIST 使用版 | 3,200,000 条轨迹，论文称 2016 年 10 月 | 同上 [S9] | 同上；不能与 2018 年 TrajMamba / TSMini 版本混用 |

**我的判断：** 可直接获取的百万行程库优先 Porto；城市同步匹配主实验优先核实 Chengdu/Xian 原始数据授权与逐点时间。Geolife 适合万级补充场景。三个档位也可用同一原始大库的不放回子集做规模曲线，但须明确是派生子集，不能写成三个独立数据集。

### 接入前固定的口径

- 输入保留 `trajectory_id, latitude, longitude, timestamp`；对象 ID 与行程 ID 的对应关系另外保存，不把一辆车的多个行程当成多个并发实体。
- 同一城市、同一实际日期窗口使用相同采样日程；采样不齐时先固定重采样/插值与最大缺口规则。观测点与插值点分开标记。
- 记录全库轨迹数、独立对象数、GPS 点数、窗口内活跃对象数及非自身正例分布。仅有百万条历史行程，不足以说明百万对象同步匹配。
- 保留现有连续槽位语义；不得删除缺点后重新编号来制造连续命中。必须重算共享欧氏真值，不沿用现有 Taxi/TDrive 标签。
- 比较数据集时固定窗口的物理时长；不同采样间隔下只固定点数会改变任务。

### 来源

- [S1 Geolife 官方下载说明](https://www.microsoft.com/en-us/download/details.aspx?id=52367)。页面的版本信息与轨迹统计混杂历史版本，本次按实际页面报告 17,621，不推断为解压后文件计数。
- [S2 ConvTraj 原文](https://www.vldb.org/pvldb/vol18/p1013-chang.pdf)；已读 [HTML §6.1 Table 2](https://arxiv.org/html/2405.19761v2#S6.SS1)。其任务为轨迹相似性学习，不是本项目同步接触查询。
- [S3 T-Drive 官方 sample](https://www.microsoft.com/en-us/research/publication/t-drive-trajectory-data-sample)。
- [S4 TrajMamba 原文 Appendix C](https://arxiv.org/html/2510.17545v2#A3)；[NeurIPS 2025 正式条目](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1f5c5cd01b864d53cc5fa0a3472e152e-Abstract-Conference.html)；[作者仓库](https://github.com/yichenliuzong/TrajMamba)。
- [S5 JGRM 作者仓库与数据链接](https://github.com/mamazi0131/JGRM)；[正式 DOI](https://doi.org/10.1145/3589334.3645644)；[原始表字段与 tensor 处理](https://github.com/mamazi0131/JGRM/blob/main/dataloader.py)。
- [S6 Path-based traffic flow prediction，§5](https://ceur-ws.org/Vol-3651/BMDA-1.pdf)。
- [S7 Cabspotting 官方说明](https://ieee-dataport.org/open-access/crawdad-epflmobility)。官方平均间隔描述与 S6 不同，实际采样分布须从取得的版本统计。
- [S8 Porto 官方字段、规模与下载](https://archive.ics.uci.edu/dataset/339/taxi+service+trajectory+prediction+challenge+ecml+pkdd+2015)。`POLYLINE` 顺序是 longitude、latitude；有 MISSING_DATA 标志。
- [S9 GIST 预印本，§V-A Table II](https://arxiv.org/html/2312.12012v1#S5.SS1)。其匹配定义允许线性插值得到同时间位置，不等于当前缺失槽位一律不命中的 `sync_window_v1`。
