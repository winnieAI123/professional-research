# Type 2: Company Research Pipeline

Detailed guide for conducting company research. Covers Tech companies (Part 1) and Finance companies (Part 2).

## Sub-Type Classification

| Sub-Type | Trigger Keywords | Template |
|----------|-----------------|----------|
| **Tech Company** | AI, SaaS, 互联网, 硬件, 软件, 芯片, cloud（AI 初创/推理基础设施：触发可选第五章「融资与估值信号」和 AI 基础设施专项块） | `company_research_tech.md` |
| **Finance Company** | 银行, 保险, 支付, 牌照, 合规, 信贷, 资管 | `company_research_finance.md` |
| **Customer Case Study** | 客户案例研究, XX 的客户, 客户采用, 谁在用, 客户怎么用 | `customer_case_study.md` |

---

## 写作纪律（Type 2 加码条款）

> **通用行文铁律见 `references/writing_rules.md`——每一章 Write 之前必读，写完逐条自查。** 该文件覆盖：结论先行、禁用句式、套话清单、段落粒度、来源就近标注、表格用法、加粗节制、英文原话转中文、过程话与自陈不进正文。
> **本文件只列 Type 2 自己的加码条款。与通用铁律冲突时，以通用铁律为准。**

### 证据密度（本类型最高优先级）

1. **篇幅服从证据量，没有任何字数下限。** 判断一段话是否合格的唯一标准：它要么给出读者不知道的事实（带来源），要么给出读者可以反对的判断（带推理）。两者都没有的段落删除。
2. **每章至少 5 条带来源的独立硬事实**（数字、日期、人名、产品参数、客户名单等可验证信息）；重点章节（产品技术、竞争分析）至少 8-10 条。硬事实不足时把该章写短并如实写"公开信息有限"，不用推测和行业通识填篇幅。披露有限的早期/未上市公司，诚实的全文可能只有 6000-10000 字，这是合格的；靠注水凑到 20000 字才是不合格的。
3. **每个分析要点展开证据链，不只给结论**：
   - ❌ "核心技术壁垒：自研 ABI 架构，与 Transformer 不同"（一句话标注）
   - ✅ 用 2-3 段说明：架构设计思路、为什么构成壁垒、壁垒持久性、竞争对手复制难度
4. **管理层/专家原话优先引用**（比二手总结有说服力），按 `writing_rules.md` G1 转成中文叙述。

### 核心技术深挖框架（产品技术章的关键技术分析）

5. 对公司最核心的 2-3 项技术，按 4 层展开：① 定位与目标（解决什么问题、在整体架构中的位置）② 方案与实现（技术路线选择、关键设计决策，聚焦"为什么这么选"，不写工程实现细节）③ 性能表现与商业影响（量化成果）④ 工程挑战与风险（规模化的主要障碍）。

### 防推测、防身份错配

6. **禁止推测式机制推演**："这可能涉及…""可能采用了类似…的思路""或包括…"式的教科书通识推演一律不写。公司未披露实现细节时写"具体实现未披露"，转到可验证的外部信号（benchmark 数字、获奖记录、客户验证案例、专利/论文）。确有必要的推测显式标注"（推测）"，全文不超过 3 处。
7. **信源类型必须与公司身份匹配**：未上市公司没有"财报电话会议"、没有"季报披露"。人物的性别代词、职务、归属与搜集到的原始资料核对，不确定就用姓名不用代词。

### 可选条件块的数据纪律

8. 模板里的可选条件块按公司属性触发，不是每家公司都写。**数据不足就放弃该块**：不乱填、不凭印象估、不用行业通识凑。一个块跳过不影响其他块，也不算报告缺陷；用行业通识硬凑才算缺陷。判断标准是该块要求的核心数字能不能查到——供需块要同时有需求与供给两个 CAGR，制裁块三情景各自落到产能或收入数字，客户结构块要有集中度数字，融资章要有各轮金额/估值，AI 专项要有路线/供给/收入结构证据。谈判中的轮次标"谈判中/未关闭"，未公开的金额写"未公开"，不编造。

### 语气

9. 写出来应该像资深分析师向基金经理做口头汇报：专业但不学术化，有洞察但不武断，用证据说话但不堆砌数据。技术细节聚焦 "so what"——这个技术选择对商业前景意味着什么，不写公式推导和热力学参数。

---

## Pipeline: Tech Company

> **真实案例参照**：`references/type2_ai_infra_case_fireworks_baseten.md`（Fireworks AI × Baseten，2026-05/06）——研究对象为 AI 初创/推理云/模型平台/算力服务等未上市高融资公司时，先通读本案例，再进入章节写作。

### 章节与搜索策略（8 章 + 核心判断，第五章仅未上市触发）

核心判断不需要单独搜索，在所有章节写完后综合提炼。

| 章节 | 搜索 Query 策略 | 搜索重点 |
|------|----------------|---------|
| **一、公司概况与发展脉络** | `"[company]" founded history timeline milestones` / `"[公司]" 发展历程 创立 融资` | 创立故事、关键转折、融资轮次、战略变更 |
| **二、核心团队与组织能力** | `"[company]" CEO founder CTO management team background` / `"[CEO名字]" 背景 经历` | 核心人物背景、团队变动、组织架构 |
| **三、产品与技术分析** | `"[company]" products technology architecture` / `"[公司]" 产品 技术路线 核心技术` | 产品矩阵、技术架构、供应链、技术壁垒 |
| **四、商业模式与财务表现** | `"[company]" revenue business model pricing` / `"[公司]" 营收 商业模式 盈利` | 收入结构、定价、盈利能力、现金流 |
| **五、融资与估值信号** | `"[company]" funding valuation ARR` / `"[company]" revenue ARR growth` / `site:crunchbase.com "[company]"` | 轮次表、估值轨迹、隐含 ARR 乘数、投资人阵营、融资密度（未上市触发） |
| **六、行业格局与竞争分析** | `"[industry]" market size landscape competitors` / `"[行业]" 市场规模 竞争格局 竞品` | 市场规模、竞品对比、竞争壁垒、行业趋势、云厂商竞合 |
| **七、风险与挑战** | `"[company]" risks challenges regulatory` / `"[公司]" 风险 挑战 监管` | 经营风险、竞争威胁、监管环境 |
| **八、前瞻与展望** | `"[company]" outlook strategy roadmap 2025 2026` / `"[公司]" 规划 展望 下一步` | 战略规划、里程碑事件、管理层指引 |

### 每章搜索深度指南

- 每章至少 2-3 组 query（中英文各一组 + 按需追加）
- 每组 query 取最相关的 2-3 条结果做全文提取
- **第三章（产品与技术）通常是最重的章节**：可能需要 4-6 组 query，覆盖产品线、技术架构、供应链等多个子话题
- **第六章（竞争分析）**：需要额外搜索 2-3 家主要竞品的信息

### 特殊搜索策略

- **上市公司**：必须调用 `collect_financials.py` 获取结构化财务数据，用于第四章
- **未上市 AI/基础设施公司**：ARR/融资/估值类数据用一级市场披露渠道（公司官方公告、CEO 公开表态、TechCrunch/Bloomberg/The Information 等媒体引述、Sacra/Crunchbase/PitchBook），记录每条的时点；估值乘数注明 ARR 时点与来源
- **有 Crunchbase/PitchBook 条目的公司**：`site:crunchbase.com "[company]"` 获取融资历史
- **有学术论文的技术公司**：搜索 arXiv/Google Scholar 获取技术论文
- **中国公司**：优先使用中文 query 搜索，补充英文 query 获取国际视角

### Key Data Fields（搜索时关注，但不强制全部找到）

- 创立时间、总部、员工规模、融资历史、估值
- 核心管理层背景和关键变动
- 产品线、技术路线、供应链关键节点
- 收入规模、增长率、毛利率、盈利状态
- ARR/收入轨迹（时间点 + 金额 + 披露来源）、增长驱动（用量 vs 客户迁移）、token/调用量
- 融资轮次表、估值轨迹与隐含 ARR 乘数、投资人阵营（财务 VC vs 战略）
- 客户名单、客户分层、vertical 集中度、multi-vendor 客户重叠
- 市场规模、主要竞品、市场份额
- 商业化进展、量产计划、合作伙伴

---

## Pipeline: Finance Company

### Search Keyword Generation (12 Chapters)

| Chapter | Search Queries |
|---------|---------------|
| 1. Success Factors | `"[company]" success competitive advantage why growth` |
| 2. Basic Info | `"[company]" founded headquarters employees team structure` |
| 3. Funding | `"[company]" funding rounds investors valuation IPO` |
| 4. Founders | `"[CEO name]" background career experience previous company` |
| 5. Users & Market | `"[company]" users market region country user growth demographics` |
| 6. Compliance | `"[company]" license compliance regulation authorized KYC AML` |
| 7. Products | `"[company]" products services card payment wallet lending` |
| 8. Partners | `"[company]" partners Visa Mastercard bank custody KYC provider` |
| 9. Pricing | `"[company]" fees pricing commission subscription charges` |
| 10. Growth | `"[company]" user acquisition growth referral KOL marketing` |
| 11. Business Model | `"[company]" revenue business model TPV transaction volume` |
| 12. Risks | `"[company]" risks regulatory compliance market competition` |

### Special: License Verification
For finance companies, license data is critical. Search strategy:
1. Search `site:[regulator_site] "[company name]"` to verify licenses
2. Cross-reference with `config/policy_sources.json` for regulator sites
3. Always include the regulator's public register URL as source

### Key Data Fields (Finance-specific)
- License types and jurisdictions
- User scale and geographic distribution
- Product matrix (C-end vs B-end)
- Partner ecosystem (issuing banks, KYC providers, custody)
- Fee structure (transaction fees, subscription, spreads)
- Growth strategy (referral tiers, incentive system)
- Revenue breakdown
- Compliance risks

---

## Report Generation — Agent-Driven Per-Chapter

> **Important**: Do NOT use `run_report_gen.py` / `llm_client.py` / 临时 Python 脚本调 LLM API 来生成公司研究报告。
> Use the per-chapter Write workflow defined in `skill.md` Type 2 section (Phase 1-4).

The Agent should:
1. Read the template and split by `## 一、` / `## 二、` etc. to isolate each chapter's template section
2. For EACH chapter: 遵守"写作风格总则" → 读取该章的模板 + 该章收集的数据 → **Agent 用 Write 工具撰写该章并写入 `chapter_XX.md`**
3. After ALL chapters, write 核心判断 (Key Takeaways) based on the full content
4. Concatenate in order → `save_report()` for MD + Word

**Tech company 特别注意**：每次用 Write 撰写章节时，必须严格遵守上述"写作风格总则"。这是确保报告读起来像分析师写的（而非机器填充的）的关键。

---

## 交付前 Precheck（转 Word 之前必跑，任一项不过 = 先修 .md 再转换）

**第一步：机器检查（Rule 11），FAIL 项清零才能继续**

```bash
python3 scripts/precheck_style.py report.md
```

它覆盖：破折号、emoji、禁用句式（不是X而是Y 等）、套话、过程话、裸占位词、元信息头、文末来源章节、章节开头引用块、超长段落、加粗密度、整句英文引语。

**第二步：Type 2 专有项（机器查不出来的，逐条人工过）**

```bash
# 1. 占位符引用 / 幻觉引用信号——应为空
grep -n "待查证\|待核实\|基于.*推断\|援引自内部" report.md

# 2. 推测式机制推演——"（推测）"之外的命中应为 0
grep -n "这可能涉及\|可能采用了\|可能包括\|或涉及" report.md

# 3. 未上市公司身份错配引用——研究对象未上市时应为空
grep -n "财报电话会\|业绩会\|季报披露\|10-K\|10-Q" report.md

# 4. 文末来源章节与每章来源小节——均应不存在（来源就近标注，URL 进底稿）
grep -nE "^#{2,4} ?(数据来源|资料来源)" report.md
```

手工核对清单：

- [ ] **重复检查**：取核心判断里出现的 3-5 个关键数字（融资额、营收、估值等），逐个 `grep -c` 统计出现次数，超过 3 次说明存在跨章复述，删到只保留最相关章节的展开
- [ ] **时序自洽**：融资轮次按时间排一遍，轮次顺序（种子→天使→A→A+→B→…）与日期不矛盾
- [ ] **人物核对**：每位核心人物的性别代词、职务、师承/前司与收集到的原始资料一致
- [ ] **核心判断已包含**：一句可证伪论点 + 量化基准情景 + 分歧点/翻转信号（见模板）
- [ ] **可选块数据纪律**：触发的可选块必须满足其核心数据要求（供需块同时有需求 CAGR 和供给 CAGR；制裁块三情景各自落到产能/收入数字；客户结构块有集中度数字）。查不到核心数字的块应已跳过，而非用"据推测""行业通盘"填充。出现凭印象估计 = 不合格
- [ ] **融资章纪律（若触发）**：谈判中轮次标注"谈判中/未关闭"；隐含 ARR 乘数注明所用 ARR 的时点与来源；未公开金额/估值写"未公开"而非编造；估值轨迹与第一章叙事不重复展开（`writing_rules.md` B9）
- [ ] **未上市替代指标**：第四章无裸"未披露"占位结束；每个数据缺口都有替代指标或具体披露边界句
- [ ] **AI 专项纪律（若触发）**：benchmark 数字区分第三方/厂商自测并注明 workload 适用边界；客户标杆效果数字有来源；multi-vendor 现象有具名客户支撑
- [ ] **速览块（若上市公司触发）**只放点睛标题+财务速览表，不给出我们的评级/目标价/隐含上行/估值倍数。引用行业其他方的评级/目标价作为信息除外，但必须标明是引用而非我们的判断
- [ ] **底稿已产出**：`{报告名}_sources.md` 在同目录，逐条含来源名称、URL、数据时点
