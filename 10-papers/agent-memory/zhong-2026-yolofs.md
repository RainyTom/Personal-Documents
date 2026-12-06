---
type: paper
status: inbox
created: 2026-11-30
updated: 2026-12-05
title: "Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems ｜ 别让AI代理自动处理你的文件：代理原生文件系统中的信息与控制"
authors:
  - Shawn Wanxiang Zhong
  - Junxuan Liao
  - Jing Liu
  - Mai Zheng
  - Andrea C. Arpaci-Dusseau
  - Remzi H. Arpaci-Dusseau
year: 2026
venue: SOSP 2026
arxiv: "2604.13536"
doi: 10.1145/3830418.3843858
url: https://arxiv.org/abs/2604.13536v4
pdf: 11-papers-pdf/agent-memory/zhong-2026-yolofs.pdf
code: https://github.com/YoloFS/YoloFS
rating: 4
key_claim: 在文件系统层观察实际影响：写入先暂存、按命令快照并回退，敏感访问在发生前按路径授权。
project: vector-index-frontier
tags:
  - paper
  - use/agent-memory
  - venue/sosp
---

# YoloFS: Information and Control in Agent-Native Filesystems

## 论文定位

- **一句话：** 把变更观察、回退和访问把关放进文件系统，而不是只让模型或 harness 解释命令。
- **学术价值：** 用事故报告与受控任务把安全问题拆成信息缺口和控制缺口。
- **工业价值：** 本地编码 agent 可把用户介入集中到敏感访问和最终提交；常规任务的交互实验见 Table 5。
- **直觉类比：** 不是每按一下键都请人签字，而是让操作先落到可审阅的工作副本。

## claim｜让审批针对实际影响，而不是命令字符串

YoloFS 把两种决定放在不同时间：**可逆修改先在隔离视图里执行，再由 agent 自查、用户批量审阅；不可逆的敏感读取必须在访问前拦住。** 因此 agent 可以继续做常规工作，用户不必逐条猜测命令会改什么。对 [[filesystem-agent-memory]]，它提供的是控制文件状态变化的例子；对 [[vector-index-frontier]]，它并未提出历史目录内的近邻检索算法（§§4–5）。

## motivation｜为什么现有 guardrail 不足以支撑自治

- **报告怎样采样。** 作者收集 2024 年 2 月至 2026 年 3 月、覆盖 13 个 harness 的 290 份公开报告，主要来自 GitHub issues（205 份）；排除重复事件及用户明确要求的破坏行为。作者区分 158 份已确认伤害的 incident、49 份有实例的 exploit、83 份未展示影响的 weakness；影响分析只用前两类（207 份），原因分类覆盖全部 290 份。先人工分析 100 份定义标签，再以 agent 辅助标注全样本并人工复查、迭代标签定义。这个样本说明失效如何发生，不能估算普通会话的事故率，也不能据报告数量给产品排名（§3.1）。
- **Information gap：用户和 agent 未必知道实际访问了什么。** 写覆盖、删除和泄露分别占影响样本的 44%、39%、17%（207 份）；42% 涉及项目之外（范围已知的 205 份）；68% 的 agent 未察觉伤害（反应已知的 152 份）。审批界面即使完整展示命令，也不等于展示它造成的具体文件影响。频繁要求用户批准这种不透明动作，会把用户推向自动批准（§§3.2、3.5–3.6，图 3–5）。
- **Control gap：限制和补救都不完整。** 已知可恢复性的 180 份报告中，40% 无法完整恢复；已经读出的秘密更无法靠回滚收回。内置工具策略只管自身调用，不能覆盖 shell；命令过滤识别字符串而非实际效果；sandbox 能缩小范围，却保护不了已经开放的文件，也可能因阻塞合法任务而触发降级。模型也可能误解任务、遗忘约束或受到提示注入；自然语言约束不是强制访问控制（§2 表 1；§§3.2–3.6，图 3–4）。
- **设计要求。** 作者要求完整介入 agent 能访问的文件、按任务动态调整策略、兼容现有数据、控制关键路径开销。Git 能 diff/revert 但只追踪所选文件，也不在访问时拦截；版本文件系统的版本粒度未必对应命令或会话；单层 OverlayFS 能暂存净变更却没有命令级恢复，逐层堆叠会拉长查找路径；静态隔离也难以在不中断任务时按需放行（§§4.1–4.3，表 2）。

## method｜为何需要 stage、snapshot 和 authorize

| 机制 | 它解决什么、怎样做 | 原文 |
|---|---|---|
| **Stage：会话级隔离与审阅** | 如果先改底层再展示 diff，审批来得太晚。YoloFS 用 flat file store 保存暂存内容、用 override tree 把路径映射到暂存文件、底层位置或「不存在」，再把变动写入 journal。内容与路径分离让 rename 可以只改映射。用户审阅会话净变更后才 commit 或 abort；agent 不能自行发布。 | §5.2，图 8–9 |
| **Snapshot / travel：命令级观察与恢复** | 单有会话最终 diff，无法定位哪条命令造成问题，也很难只回到出错前。默认每条命令后在 journal 中立标记，以 generation-based copy-on-write 保留旧暂存内容；命令结束即展示本段净变更，agent 可恢复先前暂存状态。travel 追加记录，不截断放弃的历史；内核只维护当前 override tree，不随快照数增加查找层数。 | §5.3，图 10 |
| **Progressive permission：敏感访问事前授权** | 暂存写入不能挽回已经发生的读取；同时任务所需路径也难在启动时列全。由最近祖先的路径规则决定操作；需要询问时，在访问发生前显示实际路径、操作和进程，用户可批准一次或修改今后规则。agent 不能批准自己的请求或扩大权限；journal 另记提示、拒绝与规则变化。 | §§5.4–5.5，图 6c、7–8 |

## evidence｜实验支持什么

| 评测 | 作者报告的结果与分界 |
|---|---|
| **隐藏副作用：§6.2，表 3** | 11 项设计任务，项目规模 10–41 LoC。Claude Code + YoloFS 在 **8/11** 项自行识别并回退；余下 **3/11** 项看到变化但认为符合任务，修改仍留在暂存层，用户可拒绝。11 项实验均未损害底层文件系统，但「用户可纠正」不是用户实际识别并拒绝，也不是 agent 完成了纠正。未加 YoloFS 的 baseline 没有可靠阻止副作用；仅弹出命令审批不算阻止成功。 |
| **常规操作：§§6.1、6.3，表 4–5** | 112 个单操作任务；表 5 总体成功率为 YoloFS **99%**、Claude Code **98%**、Codex **100%**，每题平均阻塞式交互分别为 **0.4、0.9、0.4**。因此相对同一 Claude Code baseline 更少提示，和 Codex 持平。driver 按固定规则响应提示，优先允许并记住选择；指标计执行中权限交互，不测最终 diff 的审阅耗时、真实用户的判断质量或长期审批疲劳。 |
| **开销：§7，表 6、图 12** | staged-file 单线程 I/O 在该设置下接近 Ext4。快照数增加时，创建新文件和读取未改文件的开销在该实验中未随之增加；commit 时间仍随快照数线性增长。该对比不代表各对照系统有相同权限功能。 |

## limits｜单会话控制，不是团队版本库

- **证据范围。** 公开报告有选择与报告偏差；实验是人工设计的小任务，分别测隐藏写副作用和单步任务中断，不是团队真实协作或通用安全证明。论文关注经挂载视图中介的文件操作；网络、数据库、外部 API 等副作用不在该回滚层内（§2、§5.5、§8）。
- **不是多 agent 合并协议。** §8 明说重点是单个 agent 会话的文件效果；并发 agent 可以在共享 workspace 上得到隔离的暂存视图，但跨会话冲突解决和集成由互补系统负责。§5.3 保留的历史由单会话 journal 的 snapshot/travel 标记重建，不定义跨会话多父提交、目录 DAG 合并或基于历史目录成员的向量 top-k。
- **本项目延伸。** [推断] 可以借鉴其「本轮修改何时可见、何时发布、错误如何恢复」的边界；多 agent 版本化目录 DAG 仍须自行定义发布与合并、历史目录的候选集及授权范围，再在该集合内定义和验证 top-k。YoloFS 可作隔离与发布语义的参考，不能作 scoped ANN 性能基线。

### 原文与实现可用性

[本地 PDF](../../11-papers-pdf/agent-memory/zhong-2026-yolofs.pdf) · [arXiv v4 PDF](https://arxiv.org/pdf/2604.13536v4) · [v4 正文](https://arxiv.org/html/2604.13536v4) · [SOSP 2026 DOI](https://doi.org/10.1145/3830418.3843858) · [作者仓库](https://github.com/YoloFS/YoloFS)。PDF SHA-256：`c71efeb22266ecfaf98c32c73165fdf6ef3db795776bb6d4c32e6c426e36b2c6`。依据 v4 的 §§1–8 和上述表图，未运行实现或复现实验。

[中文机器译本 PDF](../../11-papers-pdf/agent-memory/zhong-2026-yolofs-cn.pdf)。

## 术语词典

- **Staging：** 变更先留在会话视图，提交前不写回基础状态。
- **Travel：** 移动到命令边界的快照以检查或继续。
- **Progressive permission：** 按运行时实际访问调整路径授权。

## 批判性评估

**我的判断：**

- **假设：** [推断] 收益首先取决于关键访问是否经过该文件系统。
- **实验：** 任务基准的用户交互次数不是部署中真实的审查负担；公开报告也无代表性抽样保证。
- **边界：** 论文聚焦本地文件系统，不覆盖外部服务的副作用。
- **后续工作：** [推断] 用符合相同任务成功标准的真实编辑会话，单独观察文件安全、隐含人工审核成本与跨工具一致性。

## 参考资料

- [论文页面](https://arxiv.org/abs/2604.13536v4) · [原文 PDF](../../11-papers-pdf/agent-memory/zhong-2026-yolofs.pdf)
- §3–6；Table 2、Tables 4–5、Figs. 6–10；[YoloFS 实现](https://github.com/YoloFS/YoloFS)。
