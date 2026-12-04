---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读总目录
deadline: ""
---

# 全库论文精读报告

范围：`10-papers/` 下所有 `type: paper` 的现有笔记，一篇一份报告，沿用笔记的问题域分类。返回 [[index|科研主页]]。

报告结构取自 [ABase 公众号样稿](https://mp.weixin.qq.com/s/y2o7yEooUWBzsgBRAW4_6g)：原文信息 → 论文定位 → 知识地图 → Why / What / How / So What / Now What → 术语词典 → 批判性评估 → 参考资料。每篇会注明证据范围；所引结果是作者报告的数据，不代表本库独立复现。

## 跨论文阅读对照

| 想比较什么 | 从这些报告入手 | 先对齐的口径 |
|---|---|---|
| 范围、目录与任意谓词会怎样改变 ANN 遍历 | [[draft-report-xu-2024-irangegraph]]、[[draft-report-wang-2026-directory-aware]]、[[draft-report-patel-2024-acorn]] | 先写清合法候选集；固定语料、查询、$k$ 和受限真值，再按选择率与谓词–近邻相关性分层比较。 |
| 多向量检索的节省发生在哪一阶段 | [[draft-report-dhulipala-2024-muvera]]、[[draft-report-bian-2025-igp]]、[[draft-report-gowda-2026-mv-ivf]] | 先对齐相关性评分和每文档向量数；分开记录候选生成、重排代价与常驻空间。 |
| Agent 记忆该保留什么、何时读回 | [[draft-report-shu-2026-remem]]、[[draft-report-ye-2026-agentfold]]、[[draft-report-hu-2026-evaluating-memory-in-llm-agents-via]] | 固定底座模型和 token / 工具预算；把记忆检索命中与最终任务成功率分开。 |
| 检索 Agent 是证据找不全，还是找齐后答不对 | [[draft-report-paul-2026-a-benchmark-for-deep-information-synthesis]]、[[draft-report-du-2026-infomosaic-bench]] | 核对证据来源与答案判分，再比较预算、引用质量和多来源覆盖。 |
| 接触追踪与轨迹匹配能否放到同一实验 | [[draft-report-lu-2025-epcqp]]、[[draft-report-li-2023-contactguard]]、[[draft-report-jiang-2026-ibftm]] | 先看时空谓词、结果粒度、信任模型和真值；口径不同不横比倍率。 |

> 表中是阅读和实验设计入口，不是跨论文性能排名。报告目录与 [[vector-index-frontier]]、[[iclr-2026-agent-reading]]、[[rbac-vector-search]]、[[filtered-search-cross-domain]]、[[jmf-trajectory-matching]] 互补。

## Agent 记忆与上下文管理（26 篇）

- [[draft-report-du-2026-memory-t1|Memory-T1：多会话智能体中的时序推理强化学习]]
- [[draft-report-he-2026-an-information-theoretic-perspective-on-agentic|智能体系统设计的信息论视角]]
- [[draft-report-hu-2026-evaluating-memory-in-llm-agents-via|通过增量式多轮交互评估大语言模型代理的记忆能力]]
- [[draft-report-kim-2026-dual-scale-world-memory-for-llm|用于解决困难探索问题的LLM代理双尺度世界记忆]]
- [[draft-report-kim-2026-matm|多智能体交互记忆]]
- [[draft-report-li-2026-sculptor|Sculptor：通过主动上下文管理赋能大语言模型的认知能动性]]
- [[draft-report-liu-2026-exploratory-memory-augmented-llm-agent-via|基于同策略与异策略混合优化的探索式记忆增强大语言模型智能体]]
- [[draft-report-long-2026-seeing-listening-remembering-and-reasoning|观察、聆听、记忆与推理：具有长期记忆的跨模态智能体]]
- [[draft-report-margalit-2026-governed-shared-memory|面向多智能体大语言模型系统的受治理共享记忆]]
- [[draft-report-niksarli-2026-bitemporal-memory|用于对话式AI代理的图原生双时间记忆存储]]
- [[draft-report-pedada-2026-selective-persistent-memory|用于智能LLM系统的共享选择性持久内存]]
- [[draft-report-shi-2026-look-back-to-reason-forward|回顾以推演未来：可重访的记忆用于长上下文LLM智能体]]
- [[draft-report-shu-2026-remem|REMem：语言智能体中的情景记忆推理]]
- [[draft-report-wang-2026-map-graph|MAP-Graph：面向多智能体工作流的溯源感知共享记忆]]
- [[draft-report-wu-2026-collabmem|COLLABMEM：多智能体LLM系统中协作记忆操作的诊断基准]]
- [[draft-report-xiang-2026-flowsearcher|FlowSearcher：基于记忆的指导式智能工作流生成，用于网络信息搜索]]
- [[draft-report-xu-2026-from-single-to-multi-granularity|从单一粒度到多粒度：迈向对话代理的长期记忆关联与选择]]
- [[draft-report-ye-2026-agentfold|AgentFold：具有主动上下文折叠功能的长期网络智能体]]
- [[draft-report-yu-2026-polyskill|PolySkill：通过多态抽象学习可泛化技能以支持持续学习]]
- [[draft-report-zhang-2026-agentic-context-engineering|智能上下文工程：用于自我改进语言模型的动态上下文]]
- [[draft-report-zhang-2026-memgen|MemGen：为自我演化智能体编织生成式潜在记忆]]
- [[draft-report-zhang-2026-memorix|Memorix：AI智能体记忆选择管理]]
- [[draft-report-zhong-2026-yolofs|别让AI代理自动处理你的文件：代理原生文件系统中的信息与控制]]
- [[draft-report-zhou-2026-chronos|Chronos：跨数据存储的高效可附加分支，用于状态化智能应用]]
- [[draft-report-zhou-2026-fs-memory|基于文件系统的LLM代理内存：组织、演变与可持续性]]
- [[draft-report-zhou-2026-mem1|MEM1：学习整合记忆与推理以实现高效长期智能体]]

## 计算机使用与 GUI Agent（24 篇）

- [[draft-report-aggarwal-2026-programming-with-pixels|像素编程：计算机使用智能体能否进行软件工程？]]
- [[draft-report-chen-2026-ui-ins|UI-Ins：通过多视角指令提升GUI锚定能力作为推理]]
- [[draft-report-dai-2026-scuba|SCUBA：Salesforce 计算机使用基准]]
- [[draft-report-fan-2026-webfactory|WebFactory：将基础语言智能自动压缩为扎根网络智能体]]
- [[draft-report-feizi-2026-grounding-computer-use-agents-on-human|基于人类示范的计算机使用代理构建]]
- [[draft-report-gao-2026-gui-shift|GUI-Shift：通过自监督强化学习提升基于视觉语言模型的GUI智能体]]
- [[draft-report-he-2026-efficient-agent-training-for-computer-use|计算机使用高效智能体训练]]
- [[draft-report-huang-2026-mobileipl|MobileIPL：通过迭代偏好学习提升移动智能体思维过程]]
- [[draft-report-jia-2026-osworld-mcp|OSWorld-MCP：计算机使用代理中MCP工具调用的基准测试]]
- [[draft-report-kang-2026-longhorizonui|LongHorizonUI：GUI代理的稳健长期任务自动化统一框架]]
- [[draft-report-liu-2026-scalecua|ScaleCUA：跨平台数据支持开源计算机使用代理的扩展]]
- [[draft-report-lu-2026-videoagenttrek|VideoAgentTrek：来自无标签视频的计算机使用预训练]]
- [[draft-report-luo-2026-vimo|ViMo：用于应用代理的生成式视觉GUI世界模型]]
- [[draft-report-lv-2026-m-2-miner|M$^2$-Miner：用于移动GUI代理数据挖掘的多智能体增强MCTS]]
- [[draft-report-mei-2026-r-wom|R-WoM：用于计算机使用代理的检索增强世界模型]]
- [[draft-report-srivastava-2026-warc-bench|WARC-Bench：基于网络存档的GUI子任务执行基准]]
- [[draft-report-ullrich-2026-openapps|OpenApps：模拟环境变化以衡量UI代理可靠性]]
- [[draft-report-wu-2026-k2-agent|K²-Agent：用于分层移动设备控制的共演化知识-技能系统]]
- [[draft-report-xie-2026-agentsynth|AgentSynth：通用计算机使用代理的可扩展任务生成方法]]
- [[draft-report-xu-2026-mobilerl|MobileRL：移动GUI代理在线智能强化学习]]
- [[draft-report-xu-2026-sman-bench|SMAN-Bench：单路径、多路径、模糊和噪声任务下移动代理的跨系统基准测试]]
- [[draft-report-yang-2026-fingertip-20k|FingerTip 20K：主动与个性化移动LLM代理基准]]
- [[draft-report-yang-2026-gta1|GTA1：GUI测试时间缩放代理]]
- [[draft-report-yang-2026-omniactor|OmniActor：适用于2D和3D世界的通用GUI与具身智能体]]

## Agent 评测与基准（7 篇）

- [[draft-report-barkan-2026-do-large-language-models-know-what|大型语言模型是否了解自己的能力范围？]]
- [[draft-report-cherep-2026-a-framework-for-studying-ai-agent|研究AI智能体行为的方法框架：消费者选择实验证据]]
- [[draft-report-froger-2026-gaia2|Gaia2：在动态异步环境中对LLM代理进行基准测试]]
- [[draft-report-he-2026-vitabench|VitaBench：基于真实应用场景的多功能交互式任务评估大型语言模型智能体]]
- [[draft-report-merrill-2026-terminal-bench|Terminal-Bench：在命令行界面中针对复杂真实任务的智能体基准测试]]
- [[draft-report-park-2026-orak|Orak：用于训练和评估多类型视频游戏中的LLM代理的基础基准]]
- [[draft-report-zhou-2026-featurebench|FeatureBench：用于复杂特征开发的智能编码基准测试]]

## Agent 学习、自改进与规划（28 篇）

- [[draft-report-chen-2026-expanding-the-capability-frontier-of-llm|利用ZPD引导数据合成扩展LLM代理的能力前沿]]
- [[draft-report-chen-2026-scaling-agent-learning-via-experience-synthesis|通过经验合成缩放智能体学习]]
- [[draft-report-chen-2026-test-time-adaptation-for-llm-agents|通过环境交互实现大语言模型代理的测试时自适应]]
- [[draft-report-choudhury-2026-bed-llm|BED-LLM：结合LLM与贝叶斯实验设计的智能信息收集方法]]
- [[draft-report-dai-2026-prore|ProRe：基于推理-执行者协作的GUI代理主动奖励系统]]
- [[draft-report-gao-2026-solving-the-granularity-mismatch|解决粒度不匹配问题：用于长期LLM代理的层级偏好学习]]
- [[draft-report-grand-2026-shoot-first-ask-questions-later-building|先开枪，后提问？构建像人一样探索和行动的理性智能体]]
- [[draft-report-gupta-2026-fasta|FaSTA*：用于高效多轮图像编辑的带子程序挖掘的快慢工具路径智能体]]
- [[draft-report-hamidi-2026-dreamphase|DreamPhase：面向大型语言模型代理的离线想象与不确定性引导规划]]
- [[draft-report-he-2026-evotest|EvoTest：用于自我改进智能系统的进化式测试时学习方法]]
- [[draft-report-ji-2026-tree-search-for-llm-agent-reinforcement|用于大型语言模型智能体的树搜索强化学习]]
- [[draft-report-jiang-2026-meta-rl-induces-exploration-in-language|元强化学习为语言智能体引入探索]]
- [[draft-report-li-2026-c-evolve|C-Evolve：基于共识的提示词群演化]]
- [[draft-report-li-2026-spinning-straw-into-gold|将稻草纺成金：事后重命名LLM智能体轨迹以实现成功演示]]
- [[draft-report-liu-2026-natural-language-pddl-nl-pddl-for|用于具身AI开放世界目标导向常识回归规划的NL-PDDL自然语言PDDL]]
- [[draft-report-liu-2026-videomind|VideoMind：一种用于时间约束视频推理的链式LoRA智能体]]
- [[draft-report-ramrakhya-2026-scaling-synthetic-task-generation-for-agents|通过探索为智能体扩展合成任务生成规模]]
- [[draft-report-schmied-2026-llms-are-greedy-agents|大型语言模型是贪婪代理：强化学习微调对决策能力的影响]]
- [[draft-report-shi-2026-taskcraft|TaskCraft：自动生成自主任务]]
- [[draft-report-song-2026-agent-data-protocol|Agent数据协议：统一数据集以实现LLM代理的多样化有效微调]]
- [[draft-report-su-2026-scaling-agents-via-continual-pre-training|持续预训练中的缩放代理]]
- [[draft-report-tian-2026-code-driven-planning-with-domain-adaptive|基于代码的规划与领域自适应选择器]]
- [[draft-report-wang-2026-huxley-godel-machine|赫克勒-哥德尔机器：通过最优自我改进机近似法开发人类水平编码代理]]
- [[draft-report-wen-2026-real-time-reasoning-agents-in-evolving|动态环境中的实时推理代理]]
- [[draft-report-xi-2026-agentgym-rl|AgentGym-RL：通过多回合强化学习训练大语言模型代理进行长期决策的开源框架]]
- [[draft-report-yu-2026-dyna-mind|Dyna-Mind：通过经验学习模拟以构建更优AI智能体]]
- [[draft-report-zhang-2026-darwin-godel-machine|达尔文-哥德尔机器：自我改进代理的开放演化]]
- [[draft-report-zou-2026-reducing-belief-deviation-in-reinforcement-learning|强化学习中减少信念偏差以实现大语言模型代理的主动推理]]

## 多 Agent 协作与交互（13 篇）

- [[draft-report-bhattacharyya-2026-social-agents|社交智能：集体智能提升大语言模型预测效果]]
- [[draft-report-chen-2026-coda|CoDA：协作式数据可视化代理系统]]
- [[draft-report-dong-2026-stark|STARK：用于优化内核的策略性智能体团队]]
- [[draft-report-he-2026-dancing-in-chains|链式舞蹈：通过心智理论实现学术反驳中的策略性说服]]
- [[draft-report-jha-2026-modeling-others-minds-as-code|将他人思维建模为代码]]
- [[draft-report-li-2026-comind|CoMind：面向机器学习工程社区驱动智能体]]
- [[draft-report-li-2026-helmsman|Helmsman：通过协作式大语言模型智能体自主构建联邦学习系统]]
- [[draft-report-li-2026-in-the-flow-agentic-system-optimization|有效规划与工具使用的流式智能系统优化]]
- [[draft-report-segura-2026-opponent-shaping-in-llm-agents|大语言模型代理中的对手塑造]]
- [[draft-report-shao-2026-collaborative-gym|协作健身房：支持并评估人机协作的框架]]
- [[draft-report-yin-2026-towards-scalable-oversight-via-partitioned-human|通过分块人工监督实现可扩展的监督]]
- [[draft-report-yuan-2026-collmlight|CoLLMLight：用于网络级交通信号控制的协作式大型语言模型智能体]]
- [[draft-report-zhang-2026-agentracer|AgenTracer：谁在诱导LLM代理系统的失败？]]

## Agent 检索与信息综合（18 篇）

- [[draft-report-du-2026-infomosaic-bench|InfoMosaic-Bench：评估工具增强智能体中的多源信息检索]]
- [[draft-report-gandhi-2026-go-browse|Go-Browse：使用结构化探索训练网页智能体]]
- [[draft-report-gao-2026-unlocking-long-horizon-agentic-search-with|利用大规模端到端强化学习解锁长期自主搜索]]
- [[draft-report-he-2026-webseer|WebSeer：通过自我反思强化学习训练更深入的搜索智能体]]
- [[draft-report-li-2026-gps|GPS：大语言模型中的图引导主动信息检索]]
- [[draft-report-li-2026-websailor-v2|WebSailor-V2：通过合成数据和可扩展强化学习跨越专有代理的鸿沟]]
- [[draft-report-li-2026-webweaver|WebWeaver：通过动态大纲构建网络规模证据以支持开放式深度研究]]
- [[draft-report-lu-2026-search-self-play|搜索自我玩耍：在无监督情况下推动智能体能力前沿]]
- [[draft-report-ning-2026-mc-search|MC-Search：通过结构化长推理链评估与提升多模态智能搜索]]
- [[draft-report-paul-2026-a-benchmark-for-deep-information-synthesis|深度信息合成的基准测试]]
- [[draft-report-qin-2026-flash-searcher|Flash-Searcher：快速有效的网页代理系统]]
- [[draft-report-tao-2026-empowering-efficiency-and-efficacy-in-webagent|通过信息丰富搜索赋能WebAgent的效率与效能]]
- [[draft-report-tao-2026-mmsearch-plus|MMSearch-Plus：多模态浏览代理的溯源感知搜索基准测试]]
- [[draft-report-xia-2026-open-data-synthesis-for-deep-research|深度研究用开放数据合成]]
- [[draft-report-zeng-2026-futurex|FutureX：用于未来预测的先进实时基准测试]]
- [[draft-report-zeng-2026-pushing-test-time-scaling-limits-of|通过不对称验证提升深度搜索的测试时间扩展极限]]
- [[draft-report-zhang-2026-webarbiter|WebArbiter：用于网络代理的生成推理过程奖励模型]]
- [[draft-report-zhao-2026-repurposing-synthetic-data-for-fine-grained|用于精细搜索智能体监督的合成数据再利用]]

## Agent 安全与可靠性（12 篇）

- [[draft-report-chang-2026-chatinject|ChatInject：利用聊天模板对LLM代理进行提示注入]]
- [[draft-report-cuvin-2026-how-dark-patterns-manipulate-web-agents|暗模式如何操控网络代理]]
- [[draft-report-fu-2026-prism|PRISM：快速反应主动决策——面向主动代理的风险敏感与不确定性意识审议方法]]
- [[draft-report-jin-2026-reveal|ReVeal：通过可靠自我验证实现自我演进的代码代理]]
- [[draft-report-levy-2026-st-webagentbench|ST-WebAgentBench：用于评估Web代理安全性与可信度的基准测试]]
- [[draft-report-o-brien-2026-deep-ignorance|深度无知：通过筛选预训练数据为开放权重大语言模型构建可抵御篡改的安全保障]]
- [[draft-report-ren-2026-when-ai-agents-collude-online|在线AI智能体合谋：社交平台上协作式LLM智能体引发的金融欺诈风险]]
- [[draft-report-shao-2026-your-agent-may-misevolve|你的代理可能演化：自我演化LLM代理中的涌现风险]]
- [[draft-report-shayegani-2026-just-do-it-computer-use-agents|“只管做！”计算机使用代理展现出盲目目标导向性]]
- [[draft-report-vijayvargiya-2026-openagentsafety|OpenAgentSafety：用于评估真实世界AI代理安全性的综合框架]]
- [[draft-report-zhang-2026-mcp-security-bench-msb|MCP安全基准（MSB）：大语言模型代理中模型上下文协议攻击基准测试]]
- [[draft-report-zhuo-2026-cyber-zero|Cyber-Zero：无需运行时训练网络安全代理]]

## 科学与领域 Agent（28 篇）

- [[draft-report-bani-harouni-2026-language-agents-for-hypothesis-driven-clinical|强化学习驱动的假设式临床决策语言代理]]
- [[draft-report-chen-2026-perfguard|PerfGuard：一种性能感知式视觉内容生成代理]]
- [[draft-report-guo-2026-web-cogreasoner|Web-CogReasoner：面向Web代理的多模态知识诱导认知推理]]
- [[draft-report-kon-2026-exp-bench|EXP-Bench：AI能否进行AI研究实验？]]
- [[draft-report-lai-2026-kramabench|KRAMABENCH：数据湖上数据到洞察流程的AI系统基准测试]]
- [[draft-report-lin-2026-can-language-models-discover-scaling-laws|语言模型能否发现缩放定律？]]
- [[draft-report-liu-2026-mathmo|MATHMO：自适应搜索驱动的自动数学建模]]
- [[draft-report-liu-2026-presenting-a-paper-is-an-art|论文呈现是一门艺术：学术演讲的自我提升美学工具]]
- [[draft-report-liu-2026-towards-multimodal-data-driven-scientific-discovery|基于LLM代理的多模态数据驱动科学发现]]
- [[draft-report-noh-2026-ir-agent|IR-Agent：结构解析方法]]
- [[draft-report-seo-2026-simuhome|SimuHome：智能家居LLM代理的时间与环境感知基准]]
- [[draft-report-shao-2026-chinatravel|ChinaTravel：一种用于语言代理的开放式旅行规划基准，包含组合约束验证]]
- [[draft-report-song-2026-trade-in-minutes-rationality-driven-agentic|交易分钟！用于量化金融交易的理性驱动智能系统]]
- [[draft-report-sun-2026-scienceboard|ScienceBoard：评估多模态自主智能体在真实科学工作流中的表现]]
- [[draft-report-tang-2026-alphaagentevo|AlphaAgentEvo：通过自我演化智能强化学习实现的进化导向式Alpha采矿]]
- [[draft-report-turcan-2026-tusoai|TusoAI：科学方法代理优化]]
- [[draft-report-varambally-2026-zephyrus|Zephyrus：一个用于气象科学的智能框架]]
- [[draft-report-wang-2026-aria|Aria：基于依赖图的可检索与迭代自动形式化代理]]
- [[draft-report-wang-2026-medagent-pro|MedAgent-Pro：通过推理式代理工作流实现基于证据的多模态医学诊断]]
- [[draft-report-wang-2026-physcensis|PhyScensis：用于复杂物理场景布置的物理增强大语言模型智能体]]
- [[draft-report-weng-2026-deepscientist|DeepScientist：逐步推进前沿科学发现]]
- [[draft-report-wu-2026-innovatorbench|InnovatorBench：评估智能体进行创新AI研究的能力]]
- [[draft-report-xia-2026-sr-scientist|SR-Scientist：基于智能代理的科学方程发现]]
- [[draft-report-zhang-2026-scinav|SciNav：用于科学编码任务的通用智能体框架]]
- [[draft-report-zheng-2026-newtonbench|NewtonBench：大语言模型智能体中可泛化科学定律的基准测试]]
- [[draft-report-zhou-2026-mix-ecom|Mix-Ecom：面向复杂领域规则的混合类型电子商务对话]]
- [[draft-report-zhou-2026-netarena|NetArena：网络自动化中AI代理的动态基准测试]]
- [[draft-report-zhu-2026-autofigure|AutoFigure：生成与优化可出版科学插图]]

## 工具调用与编排（16 篇）

- [[draft-report-ahn-2026-orchestrationbench|OrchestrationBench：多领域场景中的LLM驱动式智能规划与工具使用]]
- [[draft-report-chen-2026-a-2-fm|A$^2$FM：一种工具感知混合推理自适应智能体基础模型]]
- [[draft-report-chen-2026-gtool|GTool：基于大型语言模型的图增强工具规划]]
- [[draft-report-fang-2026-toolweaver|ToolWeaver：为大型语言模型构建可扩展的工具使用协作语义]]
- [[draft-report-he-2026-traject-bench|TRAJECT-Bench：用于评估智能工具使用的轨迹感知基准]]
- [[draft-report-li-2026-the-tool-decathlon|工具十项全能：用于评估语言代理在多样化、现实化及长期任务执行方面的基准测试]]
- [[draft-report-lin-2026-type-compliant-adaptation-cascades|类型合规适应级联]]
- [[draft-report-liu-2026-roga|ROGA：通过工具生成实现通用智能体在办公生产力任务上的扩展]]
- [[draft-report-ma-2026-empowering-llm-tool-invocation-with-tool|使用工具调用奖励模型赋能LLM工具调用]]
- [[draft-report-prabhu-2026-walt|WALT：能学习工具的网页代理]]
- [[draft-report-wang-2026-mcp-bench|MCP-Bench：通过MCP服务器对使用LLM代理处理复杂现实任务进行基准测试的工具]]
- [[draft-report-wu-2026-mcpmark|MCPMark：用于压力测试真实且全面的MCP使用情况的基准]]
- [[draft-report-yang-2026-tooltree|ToolTree：通过双反馈蒙特卡洛树搜索与双向修剪实现高效LLM工具规划]]
- [[draft-report-yu-2026-benchmarking-llm-tool-use-in-the|真实世界中的大型语言模型工具使用基准测试]]
- [[draft-report-zeng-2026-toolace-mt|ToolACE-MT：用于智能多轮交互的非自回归生成方法]]
- [[draft-report-zhang-2026-nemotron-research-tool-n1|Nemotron-Research-Tool-N1：强化推理工具使用语言模型探索]]

## 多度量向量检索（1 篇）

- [[draft-report-ma-2026-sjg|SJG：多组件近似最近邻搜索的天际线联合图]]

## 多向量检索（4 篇）

- [[draft-report-bian-2025-igp|IGP：基于邻近图索引的高效多向量检索]]
- [[draft-report-dhulipala-2024-muvera|MUVERA：通过固定维度的编码实现多向量检索]]
- [[draft-report-gowda-2026-mv-ivf|MV-IVF：通过多向量聚类实现多向量检索]]
- [[draft-report-lu-2026-simq|SIMQ：一种用于多向量查询的单图索引]]

## 隐私保护接触追踪（2 篇）

- [[draft-report-li-2023-contactguard|安全计算与地理不可区分性下的精确高效轨迹接触追踪]]
- [[draft-report-lu-2025-epcqp|移动云计算中轨迹数据上的隐私保护查询处理]]

## 隐私保护轨迹匹配（1 篇）

- [[draft-report-jiang-2026-ibftm|云环境中的量子抗性身份基联邦轨迹匹配]]

## 属性过滤向量检索（1 篇）

- [[draft-report-li-2025-attribute-filtering-study|近似最近邻搜索中的属性筛选：深入实验研究]]

## 过滤检索基础 · 访问控制（6 篇）

- [[draft-report-cutler-2024-cedar|Cedar：一种用于表达性、快速、安全且可分析授权的新语言]]
- [[draft-report-damiani-2002-xml-access-control|XML文档细粒度访问控制系统]]
- [[draft-report-denning-1976-lattice|安全信息流格模型]]
- [[draft-report-fundulaki-2004-xpath-access-control|使用XPath 为 XML 文档指定访问控制策略]]
- [[draft-report-pang-2019-zanzibar|Zanzibar：谷歌的一致全球授权系统]]
- [[draft-report-sandhu-1996-rbac96|基于角色的访问控制模型]]

## 过滤检索基础 · 属性索引（1 篇）

- [[draft-report-chan-1998-bitmap-index-design|位图索引设计与评估]]

## 过滤检索基础 · 范围查询（2 篇）

- [[draft-report-chan-2017-dynamic-orthogonal-range|RAM 上的动态正交范围搜索，再研究]]
- [[draft-report-navarro-2012-wavelet-trees-for-all|适用于所有的小波树]]

## 过滤检索基础 · 集合与层级（7 篇）

- [[draft-report-agrawal-1989-transitive-relationships|大规模数据和知识库中传递关系的高效管理]]
- [[draft-report-bulteau-2025-incremental-reachability|增量可达性指数]]
- [[draft-report-chambi-2016-roaring|使用Roaring位图提升位图性能]]
- [[draft-report-oneil-2004-ordpath|ORDPATHs：插入友好XML节点标签]]
- [[draft-report-wang-2024-cubit|CUBIT：并发可更新位图索引]]
- [[draft-report-wu-2006-wah|通过高效压缩优化位图索引]]
- [[draft-report-zhang-2001-containment|关系型数据库管理系统中支持包含查询]]

## 通用谓词过滤向量检索（2 篇）

- [[draft-report-kim-2026-racorn|RACORN：极端选择率下的稳健谓词无关过滤向量搜索]]
- [[draft-report-patel-2024-acorn|ACORN：向量嵌入与结构化数据上的高性能、属性无关搜索]]

## 范围过滤向量检索（2 篇）

- [[draft-report-xu-2024-irangegraph|iRangeGraph：为范围过滤最近邻搜索改进专用范围图]]
- [[draft-report-zou-2026-rnsg|RNSG：一种用于高效范围过滤近似最近邻搜索的范围感知图索引]]

## 集合与目录过滤向量检索（1 篇）

- [[draft-report-wang-2026-directory-aware|向量数据库中的目录感知查询与维护]]
