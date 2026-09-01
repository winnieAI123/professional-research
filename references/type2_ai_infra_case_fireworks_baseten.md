# 真实案例参照：Fireworks AI × Baseten（海外推理云双雄，2026-05/06）

> 用途：Type 2 公司研究（Tech 子类型）中，研究对象为 AI 初创 / 推理云 / 模型平台 / 算力服务等未上市高融资公司时，先通读本案例，再按 `templates/company_research_tech.md` 写作。本案例展示 ARR 轨迹、轮次表、隐含 ARR 乘数、投资人阵营、客户分层、技术路线判断等章节应该怎么写、写到什么密度。
> 数据时点：2026 年 5 月 27 日前后（文末含 2026-06-23 Baseten F 轮动态更新）。文中估值多为谈判中目标值，引用时务必标注时点与状态。

---

Fireworks AI 和 Baseten: 海外推理云爆发

2026 年 5 月 27 日，海外两家推理服务商 Fireworks AI 和 Baseten 几乎在同一天传出启动新一轮融资的消息，且目标估值均超百亿美金。其中，Fireworks 目标估值 150 亿美元，7 个月内 x3.75 倍；Baseten 目标估值 110 亿美元，4 个月内 x2.2 倍。这反映了海外基于开源模型的推理市场正在加速发展的事实。由于中国模型已经成为开源模型里的全球领导者，"中国开源模型 + 中国推理云 + 海外 GPU 云（合规部署和客户信任）+ 海外企业客户"是否可以走出一条全新的中国 AI 出海之路？Fireworks AI 和 Baseten AI 的发展表明，这可能是一个 3-5年，价值百亿美金的问题。

带着这个问题，本文简要剖析下这两家指日可待的超级独角兽：Fireworks AI 和 Baseten。

## Fireworks AI

Fireworks AI 是一家由 PyTorch 核心团队创建的 AI 推理软件栈公司。它不拥有 GPU 数据中心，而是通过自研推理引擎在租用算力上叠加 2-10 倍的吞吐改进，按 token 计费转售给应用层。公司当前日处理约 15 万亿 tokens (26年初)，ARR 约 8 亿美元（2026 年 5 月 CEO 公开数据），正在以约 150 亿美元估值进行新一轮融资谈判。

### 一、创始团队与公司基因

Fireworks 成立于 2022 年，创始团队几乎全部来自 Meta PyTorch 核心团队。CEO Lin Qiao 曾任 Meta PyTorch 负责人，在 Meta 管理超过 300 名工程师，领导重建了支撑每日 5 万亿次以上推理的全栈训练-推理系统。其他联合创始人包括多名 PyTorch 编译器、推荐系统和 ML 基础设施的核心维护者，以及一位 Google Vertex AI 前负责人。

这个班底决定了公司的产品路径：把 Meta 内部的推理性能优化、分布式调度和服务可靠性能力"产品化"为独立平台。这不是一家模型公司，而是一家推理系统工程公司。PyTorch 团队对 attention kernel、KV cache 管理、调度器和 batch policy 的深度理解，是这家公司最难复制的资产。

### 二、产品形态与技术架构

Fireworks 的产品形态是"AI 推理云 + 模型后训练平台"，包括三层结构：

- Serverless Inference：覆盖文本、图像、音频、多模态的开源模型托管推理 API，按 token 计费。平台承载 DeepSeek、Qwen、Kimi、GLM、MiniMax 等所有主流中国开源模型。
- On-demand Deployments：以底层算力批发转零售的方式，为企业客户提供专用 GPU 部署。
- Fine-tuning + RFT + Training API：从 SFT/DPO 监督微调到 Reinforcement Fine-Tuning (RFT)，再到 Tinker 兼容的 custom Python training loop，使企业可以将注意力放在"定义目标"而非"搭建 RL infra"上。Cursor 基于 Kimi K2.5 做自家 Composer 模型的后训练管线即运行在此基础设施之上。

其技术栈的核心是：FireAttention 系列自研 CUDA 内核 + FireOptimizer 自适应推理优化框架。

- FireAttention V3 即引入 AMD GPU 支持，在 2024-25 H100 供给紧张期提供了硬件多样化的实际选项。
- 独立第三方 benchmark（Aditya Kamat, 2026-01）在 Kimi K2.5 长输出场景下测得 Fireworks 165.7 tok/s vs Together AI 83.3 tok/s vs OpenRouter 49.2 tok/s，即：长序列下有约 2 倍优势。
- 公司对外宣传可实现"40x 更快 / 8x 更便宜"，可能指特定 workload 的优化上界。

2026 年 3 月收购全球容器编排平台 Hathora (14 区域 / 多裸金属 / 4 云)，标志着从"单平台高性能推理"向"全球分布式推理编排"的架构延伸。Hathora 的毫秒级路由和跨云调度能力正在被整合进 Fireworks 的推理基础设施层。

### 三、商业模式与营收增长

Fireworks 的收入来自四个方面：

- Serverless API（基础盘）
- On-demand GPU 部署（高价值客户）
- Fine-tuning/RFT/ Post-Training（更高 ARPU 和粘性）
- Enterprise/BYOC（大企业合同，客户自带基础设施）

但计价和交付的形态主要是 Token。

ARR 增长轨迹：

| 时间 | ARR | 备注 |
|------|-----|------|
| 2024 年 5 月 | 约 $6.5M | 一级市场研究与数据分析机构 Sacra 披露；3 月份刚完成 A 轮融资 |
| 2025 年 7 月 | 约 $200M | 行业分析和投资者披露 |
| 2025 年 10 月 | 约 $280M | C 轮融资官方披露，当时官方预计 26 年 ARR 达到 4.5 亿美元 |
| 2026 年 5 月 | 约 $800M | CEO Lin Qiao 在 X 公开宣布，26Q1 营收增长 x4 (除去 Cursor) |

增长驱动因素：

- token 用量扩张：日 token 调用量从 Series B (24年7月) 时的 1400 亿，Series C (25年10月) 时的 10 万亿，一路涨到 2026 年初的 15 万亿。Token 量与 ARR 几乎同步增长，说明价格-成本曲线已较稳定，进一步增长将依赖用量扩张和向上游（agent/post-training）延伸 ARPU。
- 毛利率：约 50%，公司向投资人表示目标提升至 60% (The Information 报道)。低于典型 SaaS 的 70%+，反映了 GPU 租用成本嵌入 COGS 的现实：Fireworks 的商业模式本质是"用软件优化赚取 GPU 租用与 token 销售之间的价差"。公司需保留约 50% 的 GPU 闲置容量以满足 SLA 和突发需求，这在 Blackwell 大规模铺开、AMD MI300X 形成第二供给的窗口期有望改善。毛利率的长期走势是评估这家公司商业质量的关键指标。

### 四、客户结构与需求场景

客户群分三层且收入高度集中：

- AI 原生应用公司（Cursor, Perplexity, Notion, Vercel, Sourcegraph）
- 大型互联网平台（Uber, DoorDash, Shopify, Upwork）
- 传统大型企业（Samsung, Verizon）

公开标杆客户超过 20 家，覆盖编程助手、生产力工具、出行零售和对话中心。Cursor 的 Fast Apply 和 Notion 的 AI 功能（延迟从 2 秒降至 350 毫秒）是其最高频引用的标杆案例。

客户结构的三个特征：

- 开发者优先 + PLG 获客；
- 10,000+ 企业中收入高度集中于少数大规模生产部署客户；
- 与 Baseten 在 Cursor/Notion/Sourcegraph 等客户上重合。说明 AI 原生头部公司普遍采用 multi-vendor 策略，对供应商既是需求真实的验证也是独占性的限制。

### 五、融资信号与市场预期

| 轮次 | 时间 | 金额 | 估值 | 投资机构 |
|------|------|------|------|---------|
| 天使 | 2023 | 未公开 | -- | Sheryl Sandberg（前 Meta COO）、Alexandr Wang（Scale AI CEO）、Frank Slootman（前 Snowflake CEO）等个人天使 |
| A 轮 | 2024 年初 | $25M | 未公开 | Benchmark、Sequoia 等 |
| B 轮 | 2024-07 | $52M | 5.52 亿美元 | Sequoia 领投；战略方 NVIDIA、AMD、Databricks Ventures、MongoDB Ventures 参投 |
| C 轮 | 2025-10 | $250M | 40 亿美元 | Lightspeed、Index Ventures、Evantic Capital 共同领投；Sequoia 跟投 |
| 新一轮 | 2026-05 | 谈判中 | 150 亿美元（目标） | Index Ventures 拟共同领投（Bloomberg 2026-05-27） |

两年间估值从 B 轮 $552M 到 D 轮谈判 $15B，x 27 倍；最近 7 个月从 C 轮 $4B 到 D 轮 $15B，x 3.75 倍。投资人阵营同时覆盖顶级财务 VC 和上游芯片/数据生态的战略锚定：NVIDIA 和 AMD 同时出现在 B/C 轮中。

新一轮估值，按 $800M ARR 计算，隐含约 19 倍 ARR 乘数，在 AI 基础设施估值仍处高位但已分化的当下属于偏高区间。如果 150 亿美元估值 D 轮融资顺利完成，Fireworks 将是 AI 推理层估值最高的独立公司。这个信号意味着：极致推理性能 + 后训练闭环足以独立支撑超级独角兽 (百亿美金估值) 量级的平台。

## Baseten

Baseten 是一家企业关键任务级 AI 推理平台。它不做自研推理内核，而是在 TensorRT-LLM、SGLang、vLLM 三个开源框架上做 workload 级的最佳框架选型与上层优化，帮助 AI 产品公司将自有和开源模型跑在生产环境。公司 ARR 在 2026 年 Q1 从约 2 亿美元飙升至约 6 亿美元，正在以约 110 亿美元估值谈判 10 亿美元新融资。

### 一、创始团队与公司基因

Baseten 于 2019 年在旧金山创立。创始团队有明显的「数据平台 + ML infra」混合背景：在 Pinterest、Google、Twitter 等公司负责推荐系统、数据平台和 ML 生产化工作。在创立 Baseten 之前，Tuhin (CEO)、Amir (CTO)、Philip (Chief Scientist) 有在一家做创作者市场的创业公司共事，在反欺诈、内容审核等场景中反复压力测试 ML 在小团队的实际可用性。其团队组合的实战禀赋是：在小团队并不富有的条件下把 ML 真正投产。这与 Fireworks 创始团队在 Meta 做大规模推理的背景形成对照：Fireworks / Meta 系是从极大规模往下做工具；Baseten 系是从小团队往上做基础设施，目标用户画像与产品哲学有根本上的不同。

CEO Tuhin 多次强调他们看到的结构性问题：数据科学团队缺乏对云 infra 的掌控，而 infra 团队又不懂模型和在线推理，导致 ML 产品迭代极慢。企业客户需要一个「让 ML 团队直接掌控推理栈」的中间层。"Baseten 要解决的不是"让推理更快 2 倍"，而是"让 ML 团队无需自建推理栈就能把模型跑在生产环境"。

Baseten 经历了从"任何 ML workload"到"推理为中心"再到"生成式 AI + Agent 工作负载"的三次战略收缩。CTO Amir 在内部回顾中表明，每一次收缩都是基于"聚焦推理栈能形成更强的护城河"这一判断。

### 二、产品形态与技术架构

Baseten 的产品结构是"推理平台 + 开发工具 + 企业部署"，可分为三层：

- Inference Platform：模型 APIs (OpenAI 兼容端点，面向生产的托管推理) + 专用部署 (单租户/区域锁定/合规的专用推理实例)，核心是多框架推理编排器和企业级生产平台。DeepSeek、Qwen、GLM、Kimi、MiniMax 等中国模型均有公开上架。
- Developer Tooling：Truss (开源模型打包框架，统一描述依赖/资源/前后处理) 和 Chains SDK (多模型 pipeline 与 agent 工作流编排)，面向有 ML 工程团队的客户。
- Enterprise/Hybrid 部署：Baseten Cloud / Self-hosted (客户 VPC 内运行) / Hybrid (核心自托管 + 突发溢出到 Baseten Cloud)，强调企业解决方案和合规部署。多云架构覆盖 10+ 云提供商和多个区域。

技术路线的选择与 Fireworks 有根本差异：Baseten 不做自研内核；在 TensorRT-LLM (低并发单请求最强)、SGLang (中高并发结构化输出最强)、vLLM (通用高并发最强) 三个开源框架上做系统性 benchmark 和 workload 级选型，叠加自研 custom kernels (如为 DeepSeek V3 blockwise FP8 实现的 Triton 内核)、投机解码 (Medusa/Eagle)、kernel fusion 和内存层级优化。

其背后的战略考量：押注开源推理框架将持续进步且生态多样化是长期趋势，因此，"持续选择最佳框架 + 操作卓越性"比"长期垄断单一自研内核"更可持续。代价是单点峰值性能不如 Fireworks。

Baseten 2025 年 12 月收购强化学习公司 Parsed（三位牛津博士创始人，含两位 Rhodes 学者），将服务延伸至持续学习/后训练闭环，但截至 2026 年 5 月尚无公开的产品整合或客户案例，推测仍处于早期阶段。

### 三、商业模式与营收增长

Model APIs 是获客漏斗，专有部署和 Self-hosted/Hybrid 才是价值核心：后者让 Baseten 可以通过软件/运维价值收费，而客户使用自己的云承诺承担 GPU 成本。这也符合 Baseten 团队跨多云做 ML Ops 起家的特点。

ARR 增长轨迹：

| 时间 | ARR | 备注 |
|------|-----|------|
| 2025 年 3 月 | 约 $30M | -- |
| 2025 年 9 月 | -- | CEO 称"过去 12 个月营收增长超 10 倍" |
| 2026 年 Q1 初 | 约 $200M | 20 倍的同比增速（Mar 2025 → Q1 end 2026） |
| 2026 年 Q1 末 | 约 $600M | The Information 2026-05-26 引述知情人士 |

增长驱动因素：Baseten 的收入更多来自企业合同（Dedicated/Self-hosted/Hybrid）而非纯 token API 用量。医疗行业贡献了显著份额（见客户部分），推测其收入集中度可能较高，但客户粘性也更强：一家医院系统的推理基础设施迁移成本远高于切换一个 API 端点。

### 四、客户结构与需求场景

Baseten 最核心的客户群是：有 ML 工程团队、追求控制权和成本效率的 AI 产品公司。包括：

- 医疗行业客户 (OpenEvidence、Abridge、Ambience、Picnic Health、Sully.ai)
- AI 原生工具应用 (Cursor、Sourcegraph、Lovable、OpenCode、Patreon)
- AI 企业级应用 (Clay 销售自动化、Decagon AI 客服、Mercor AI 招聘、Hex 数据分析、Retool 内部工具搭建、Writer AI 文案)

在其公开可查的客户清单有两点值得注意：

- 医疗 vertical 集中度高：OpenEvidence（服务美国 40%+ 医生与 10,000+ 医疗机构，每周数十亿次 fine-tuned LLM 调用）、Abridge（医疗记录，CEO Shiv Rao 公开引述 Baseten）、Ambience、Picnic Health、Sully.ai 等。这些客户对合规 (HIPAA)、SLA (99.99% uptime) 和 VPC/self-hosted 部署有硬性需求。这也是为什么 Baseten 在部署灵活性上的投入远超典型的 API 平台。
- AI 企业级应用客户很多：这可能跟 Baseten 帮助小团队在并不富有的条件下把 ML 真正投产的理念和定位有关，也跟其注重面向企业级客户做合规部署有关。

Baseten 与 Fireworks 有共同的客户，如 Cursor 和 Notion，但医疗 vertical 是 Baseten 独有的差异化堡垒。

### 五、融资信号与市场预期

| 轮次 | 时间 | 金额 | 估值 | 投资机构 |
|------|------|------|------|---------|
| 早期 | 2019-2024 | 未公开 | -- | 未公开 |
| C | 2025-02 | 7500 万美元 | 8.25 亿美元 | 未公开 |
| D | 2025-09 | 1.5 亿美元 | 21.5 亿美元 | BOND 领投 |
| E | 2026-01-23 | 3 亿美元 | 50 亿美元 | IVP、CapitalG 共同领投；NVIDIA 1.5亿美元参投 |
| 新一轮 | 2026-05 谈判中 | 未确定 | 目标 110 亿美元 | 未公开 |

15 个月内估值从 $825M 上升到 $11B，x13 倍；最近 4 个月从 $5B 上升到 $11B，x2.2 倍。

按 $600M ARR 计算，隐含约 18 倍 ARR 乘数，与 Fireworks 的 ~19 倍几乎一致，说明市场对两条不同路径给出了相近的估值倍数。

NVIDIA 同时投资 Fireworks 和 Baseten，本质是对推理基础设施层的赛道押注，对冲"自研内核"和"多框架编排"两条路线的风险。单纯从金额看，英伟达在 26 年 1 月对 Baseten 的单笔投资达 $150M，下注更重。

Baseten 手握 "AWS 战略合作 (co-sell) + GCP Marketplace 上架与 AI Hypercomputer 联合方案 + NVIDIA 战略投资"的三角生态，与超大规模云同时处于合作、分销和竞争三重关系中。由于 Baseten 主打企业生产级、安全合规部署，它与 Bedrock / Vertex AI 在价值主张上正面重叠更大。虽然 Fireworks AI 跟超大规模云也是竞合关系，但其主打的极致推理速度却是云厂商一时难以做到的。

如新一轮融资顺利，Baseten 也将踏入估值超百亿美金的"超级独角兽"行列，验证了"企业生产部署"可以作为独立市场而存在，而非被云厂商吸收为一项功能。

## 对比总结

### 维度A：公司基因与战略定位

| 维度 | Fireworks AI | Baseten | 备注和评论 |
|------|-------------|---------|-----------|
| 公司本质 | 推理软件栈公司。通过自研内核从 GPU 租用中榨出更多吞吐，按 token 转售 | 企业生产推理平台。在多云 GPU 上编排开源框架，卖的是生产级可靠性和操作卓越性 | Fireworks 赚的是软件优化溢价；Baseten 赚的是运维和合规溢价 |
| 核心赌注 | 自研推理内核的优化曲线将持续领先开源框架的追赶速度 | 开源推理框架将持续进步且生态多元化，"知道何时用哪个"是长期高价值能力 | 这是两家公司最根本的分歧点 |
| 团队基因 | Meta PyTorch 核心团队，从每日 5T+ 次推理的超大规模系统往下建工具 | Gumroad 小团队 ML 投产，从"被 infra 折磨的人"的需求出发往上建平台 | 两家在"性能极致性"和"部署灵活性"上的所有优先级差异 |
| 使命叙事 | "Compound AI Systems"，企业不应被单个大模型锁死，应通过 fine-tune + 推理优化的组合构建自己的 AI | "Rented → Owned Intelligence"，企业从租用封闭 API 走向拥有和持续优化自有模型，推理栈是底座 | 前者强调性能和迭代速度；后者强调控制权和长期学习循环 |
| 战略 pivot 链 | 2022 成立即聚焦 open model inference → 2024+ 向上延伸至 fine-tuning/RFT → 2026 收购 Hathora 向全球编排延伸 | 2019 ML Ops 平台 → 收缩至推理 → 再收缩至生成式 AI + agentic workload → 2025 收购 Parsed 向上延伸至持续学习 | Baseten 的 pivot 次数更多，每次都在收缩聚焦范围；Fireworks 从第一天就锚定推理，方向更稳定但也在扩展边界 |

### 维度B：产品形态与技术路线

| 维度 | Fireworks AI | Baseten | 备注和评论 |
|------|-------------|---------|-----------|
| 推理引擎策略 | 自研 FireAttention CUDA 内核 + FireOptimizer 自适应优化 → 押注单一栈的极致性能 | 系统性评估后再选用 TensorRT-LLM / SGLang / vLLM 中最佳框架 + 自研 custom kernels 补充 → 押注编排能力 | 核心是对开源框架进步速度的相反判断。如果开源框架持续追赶，Fireworks 的核心优势被侵蚀；如果开源框架碎片化加剧，Baseten 的编排层价值上升 |
| 性能定义 | 单一极值优先：token/s、长序列吞吐、延迟 | 多维系统优先：GPU 利用率 × 99.99% uptime × 跨云弹性 × 合规 | 对客户而言：需要纯速度选 Fireworks；需要稳定性+合规选 Baseten |
| 后训练能力 | SFT/DPO/RFT/Reward-Kit 完整平台化，与推理栈高度耦合 | 通过收购 Parsed 进入持续学习领域，但目前仍处于整合早期（无 2026 年公开产品/案例） | Fireworks 在后训练的产品化上领先约 12-18 个月 |
| 部署形态重心 | Serverless API（基础盘）+ On-demand GPU（扩展）+ BYOC（企业） | Model APIs（漏斗）+ Dedicated（核心）+ Self-hosted/Hybrid（高价值） | Baseten 在 VPC/self-hosted/hybrid 上的投入远超 Fireworks，可能是医疗客户硬需求驱动 |
| 多云/分布式 | 单平台高性能为主，Hathora 收购后才开始向全球编排延伸 | MCM (Multi-cloud Capacity Management) 是核心叙事，跨 10+ 云/区域调度是己方优势 | Baseten 现在的多云能力 ≈ Fireworks 的 Hathora 收购想要达到的目标 |
| 模型策略 | 开放模型优先，DeepSeek 独立页面且作为 300B+ fine-tuning tier 示例。中国模型是 first-class citizen | 你带什么模型我帮你跑：Truss 打包任意模型 + 600+ 模型库。中国模型在 Model API 和 library 中有广泛覆盖，但不是叙事中心 | Fireworks 主动 merchandising 中国模型，Baseten 将其作为 catalog 的一部分。对模型厂商而言前者的渠道价值更大 |

### 维度C：商业模式与营收增长

| 维度 | Fireworks AI | Baseten | 为什么重要 |
|------|-------------|---------|-----------|
| 收入结构 | Serverless API（基础盘）+ GPU 部署 + Fine-tuning/RFT + Enterprise。token API 是收入主力 (Token 计价和交付) | Model API（漏斗）+ Dedicated Deployments（核心）+ Self-hosted/Hybrid（高价值合同）。企业合同是收入主力 | 两家 ARR 量级相近，但收入质量和结构不同。Baseten 的企业合同收入理论上更抗价格战 |
| ARR 轨迹 | Jul'25 $200M → Oct'25 $280M → May'26 $800M | Mar'25 ~$30M → Q1 start $200M → Q1 end~$600M | Fireworks 绝对值更大且增长加速中，Baseten 增速更快 |
| 收入驱动因素 | Token 用量扩张(140B → 10T → 15T tokens/day) + 向 fine-tuning/RFT 上移 | 现有客户扩容 + 新客户涌入（尤其医疗）+ 企业合同扩张 | Fireworks 增长与 token 消耗几乎线性同步（价格稳定），Baseten 增长更多来自客户迁移带来的阶梯式跳跃 |
| 毛利率 | ~50%，目标 60%（The Information）。GPU 租用嵌入 COGS，需保留 ~50% GPU 闲置保 SLA | 未公开。但因 self-hosted/hybrid 使用客户自有算力，这部分业务的毛利理论上高于纯 token 转售 | 毛利率是推理基础设施公司最被低估的风险。Blackwell 铺开和 AMD MI300X 第二供给是两家的共同利好 |
| 估值轨迹 | C $4B (Oct'25) → $15B 谈判中 (May'26, 未关闭) | D $2.15B (Sep'25) → E $5B (Jan'26) → $11B 谈判中 (May'26, 未关闭) | 两者 2026 年估值跃迁的幅度和节奏高度相似 |
| 隐含 ARR 乘数 | ~19x ($800M → 谈判 $15B) | ~18x ($600M → 谈判 $11B) | 两个数字几乎相同，市场对两条完全不同的路径给出了高度一致的定价 |
| 融资密度（近 12 个月） | 2 轮（C + 当前谈判），$250M+ 已关闭 | 3 轮已关闭（C+D+E）+ 当前谈判 = 4 轮，$525M 已关闭 | Baseten 的资本密度更高：要么增长更需要资本；要么管理层+投资人更急迫地用融资锚定估值 |

### 维度D：市场生态与竞争卡位

| 维度 | Fireworks AI | Baseten | 为什么重要 |
|------|-------------|---------|-----------|
| 核心客户画像 | AI 原生应用层公司（Cursor, Notion 类）+ 大型互联网平台。对延迟/吞吐极度敏感 | 有 ML 工程团队、需要生产级 SLA/合规的企业。医疗、法律、金融科技等受监管行业 | 客户画像的差异决定了产品优先级和销售模型：Fireworks 偏 PLG，Baseten 偏 enterprise sales |
| 最强 vertical | 编程助手/开发者工具等 AI 原生的应用：Cursor 是标杆案例 | 医疗：OpenEvidence (40%+ 美国医生)、Abridge、Ambience | Baseten 的医疗集中度是其强差异化证据。两者都有客户集中度高的风险 |
| 与超大规模云的关系 | AWS / GCP marketplace 采购 + Microsoft Foundry 集成（2026-03 公测）。合作 > 竞争 | AWS 战略合作 + GCP AI Hypercomputer 联合 + NVIDIA 战略投资。同时与 Bedrock / Vertex 竞争 | 两家的云关系复杂度旗鼓相当，但 Baseten 的三重角色张力更显性 |
| GPU 供给策略 | 租用 Oracle/Voltage Park/IREN 等 GPU 提供方 + BYOC | 跨 10+ 云/区域的多云管理能力 + 客户自有云承诺（self-hosted/hybrid） | Fireworks 更依赖 GPU 租赁市场条件，Baseten 更依赖多云调度效率 |
| NVIDIA 关系 | B/C 轮参与（较小金额） | Series E $150M 单笔（占轮次一半），NVIDIA 在 AI 推理软件层的最大单笔下注之一 | NVIDIA 同时在两家中下注，是在对冲"自研内核"vs"多框架编排"两条技术路线 |
| 中国模型角色 | "Kimi + Fireworks AI + Cursor"，模式跑通，可能具备非常独特的桥梁价值 | 中国模型在 Model API + library 中有广泛覆盖，但非叙事中心，更像是 catalog 完整性的一部分 | Fireworks 在主动 merchandising 中国开源模型，是更强的海外渠道伙伴候选 |

## 战略解读

两家的选择是对同一个问题的相反回答。当开源推理框架的进步速度超过自研优化的边际收益时，"编排能力"比"专有内核"更可持续；反之 Fireworks 的路径更优。这个问题在 2026-2027 年将被市场部分验证：Hathora 收购说明 Fireworks 在向编排靠拢，Parsed 收购说明 Baseten 在向后训练靠拢。两者都在向对方的领地延伸，但出发点相反。最终可能殊途同归，但中间路径上的风险分布完全不同。

客户重叠揭示了推理市场的结构性特征。Cursor、Notion、Sourcegraph 同时使用两家，且 Baseten 独有医疗 vertical、Fireworks 独有出行/零售大客户（Uber/DoorDash）。AI 推理市场至少在中期不会 winner-take-all，不同 workload 的延迟/成本/合规要求天然需要多条供给。对客户而言，multi-vendor 策略是理性的风险管理；对供应商而言，这意味着极致性能或极致可靠性都不足以单独赢得独占，只有两者兼修才能提高客户的钱包份额。

对中国科技大厂的推理云出海战略参照。Fireworks 验证了自研推理引擎可以在 GPU 租用之上建立 $800M ARR 的独立平台；Baseten 验证了企业生产部署需求可以从云厂商原生化中分离。两个样本共同说明：海外推理基础设施市场正在经历从"GPU 套利"到"软件价值分层"的发展过程。中国的全栈 AI 能力的出海，推理云这一层，不是芯片或者模型的附属，其本身就是核心竞争力。

## 动态更新

2026年6月23日 https://x.com/tuhinone/status/2069089174494625907

Baseten 宣布完成 15 亿美元的 F 轮融资，由 Altimeter Capital、Conviction Partners 和 Spark Capital 领投，Sands Capital 和 Wellington Management 联合领投，还有 8-9 家其他 VC 参投。这是其 18 个月内的第四轮融资。过去一年，公司收入增长了 20 倍，推理量增长了 40 倍。这一增长反映了新的市场现实：推理是人工智能技术栈中关键的一层。

创始人在 X 上说，未来的机会从未如此明显：开放权重模型已经变得足够强大，企业现在可以将它们用作封闭 API 的重要替代品。Baseten 的工作是帮助企业充满信心地利用这一进步。我们的研究人员和工程师与客户合作，对专业模型进行后期训练和优化，并在生产规模上为这些模型提供卓越的延迟、可靠性、可观察性和成本。随着人工智能成为客户产品和业务的核心，这笔融资使我们能够积极投资于支持客户所需的计算、软件和人才。
