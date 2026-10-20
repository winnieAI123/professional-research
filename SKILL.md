---
name: professional-research
description: 11 类结构化行业研究报告（产品/公司/行业/趋势/政策/论文/KOL/财报/榜单/热点/横向），模板驱动出机构级报告。当用户要求行业分析、竞品分析、公司深研、趋势研判、客户案例研究等时使用；各类型模板在正文，用时读对应类型。
---

# Professional Research Skill

A template-driven, multi-source research framework that produces institutional-grade reports across 11 research types.

## 🛑 Global Execution Rules (MUST FOLLOW)

> **Rule 1: NEVER pause mid-research to ask the user if they want to continue.**
> Once the user initiates a research request, execute ALL phases (data collection → ALL chapters → Word output) **autonomously from start to finish**. Do NOT stop after any chapter to ask "要继续吗？" or "篇幅较长，是否继续？". The user expects a COMPLETE report, not partial output.

> **Rule 2: ALWAYS generate Word (.docx) output automatically.**
> After assembling the full Markdown report, you MUST call `save_report()` or `md_to_word.py` to produce the Word document. This is NOT optional. Do NOT ask the user whether they want a Word version — they always do.

> **Rule 3: No confirmation needed between phases.**
> Phase 1 (data collection) → Phase 2 (chapter writing) → Phase 3 (Word output) should flow continuously without any user interaction. If you encounter errors, retry, change source, or use an authorized fallback and keep going. **Do not turn a collection failure into a report placeholder.**

> **Rule 3A: Verification is the work; placeholders are not a result.**
> For any field the template or user asks the researcher to examine, bare labels such as “未核实”“不适用”“未找到”“未取得”“未公开”“未披露”“无法核实”“N/A” are forbidden in the final report. A missing script field means **continue the investigation**, not stop:
> 1. Return to the official filing / press release / transcript and search the full text manually.
> 2. Search the adjacent period, investor relations materials, regulator filings, consensus aggregators, and authoritative secondary sources; recompute derivable values.
> 3. If the requested metric is economically meaningless (for example P/E for a loss-making company), replace it with a decision-useful metric such as P/S, EV/S, cash runway, or FCF yield. Never write “不适用” and move on.
> 4. If the issuer truly does not disclose the requested dimension, do not leave a placeholder cell. Either omit the irrelevant row or write a concrete finding that states **which primary materials were checked, what nearby disclosed metric can substitute, and what analytical limitation remains**. Example: “The filing and earnings call provide no geographic revenue split; the filing only reports long-lived assets by location, so these figures cannot be used as regional revenue.”
> 5. Before delivery, scan the complete Markdown for the forbidden bare labels above. Every hit must be resolved by more research, a useful substitute metric, or a concrete disclosure-boundary sentence; only normal prose with a different meaning may remain.

> **Rule 3B: Search-First, Write-Second（搜索先于写作，事实禁止凭记忆生成）。**
> 1. 每个章节在 Write 之前必须完成该章搜索 → 2-3 条最相关结果全文提取 → 数据点提取（含来源 URL 与数据日期）。禁止"先写再补搜"或"边写边编"。
> 2. 报告中的每个核心事实（数字、日期、人名、产品参数、客户名、融资额、估值、市场份额）必须能在正文的就地来源标注、或同目录底稿 `{报告名}_sources.md` 里找到对应出处。禁止用模型内部知识直接生成事实性内容；模型知识只允许用于分析框架、结构组织、行业背景常识（且需标注为判断而非事实）。
> 3. 写不出处的事实 = 删除；关键字段搜不到走 Rule 3A（替代指标或披露边界句），禁止用"据我了解""众所周知""通常来说"等无据措辞兜底。
> 4. 实时性：所有关键数据必须标注数据时点（YYYY年M月）；与研究报告日期差距过大（一般超过 6 个月）且涉及时效性强的数据（价格、估值、融资、业绩、份额）时必须补搜最新，或明确标注"该数据为 YYYY年M月口径"。
> 5. 违规后果：Precheck 发现无来源事实 / 无据断言 / 数据时点缺失 → 返回 Phase 2 补搜，禁止直接转 Word。

> **Rule 4: Report content goes to FILES, not chat.**
> Do NOT print the full report text in the chat window. Write each chapter's output to a file (or accumulate in memory), then assemble into a final `.md` file and convert to `.docx`. The user should receive **files**, not walls of Markdown text in the conversation.

> **Rule 5: Use `md_to_word.py` for Word conversion — no DIY.**
> You MUST use one of these two methods for Word conversion:
>
> **Method A (CLI — preferred):**
> ```bash
> python scripts/md_to_word.py report.md --output report.docx
> ```
> **Method B (Python import):**
> ```python
> from md_to_word import convert_md_to_word
> convert_md_to_word("report.md", "report.docx")
> ```
> **Or use `save_report()` which renders tables with the same style presets:**
> ```python
> from generate_report import save_report
> save_report(md_content=report_text, topic="Topic_Name")                       # 研究报告（默认 report 样式）
> save_report(md_content=report_text, topic="Topic_Name", table_style="user-research")
> ```
>
> ⛔ Do NOT write your own python-docx code. Do NOT use subprocess to call md_to_word.py. Just call the script directly or import the function.
> The script includes automatic table repair (`repair_markdown_tables`) that fixes common LLM output issues (missing `|`, mismatched columns, orphaned rows, unclosed `**`).
>
> **If `md_to_word.py` still fails**: Do NOT fall back to writing your own python-docx code. Instead:
> 1. Read the error message to identify which table/line is malformed
> 2. Fix the Markdown source file (repair the broken table syntax)
> 3. Re-run `md_to_word.py`
> 4. Only if all retries fail: use `save_report()` from `generate_report.py` as final fallback

> **Rule 6: 行文风格统一走 `references/writing_rules.md`（唯一真源）。**
> 全部非财报类型共享同一套行文铁律。**每一章 Write 之前必读该文件，写完一章回头逐条自查。** 此处不再重复条文，只留三条最容易违反的：
> - **首句即判断**：每章第一段第一句就是可直接抄进汇报的完整判断。**不写 `> 关键发现：…` 引用块**。
> - **加粗节制**：每节最多 3 处，只给核心判断与关键数字。禁止整行加粗。
> - **编号与子标题**：结论/核心判断章不编号，正文用「一、二、三」；章节用 `##`（`md_to_word.py` 依赖此解析），子标题用 `###`/`####`，且标题直接写结论。
> 各 type reference 里的风格描述属于**加码条款**，与本文件冲突时以本文件为准。

> **Rule 7: Agent 用自身能力撰写报告内容，不调用 LLM API 脚本生成文本。**
> Type 1-4（产品 / 公司 / 行业 / 趋势）的报告内容生成方式：
> - Agent 读取该章节的模板片段 + 该章收集的数据 → 直接用 Write 工具撰写该章 Markdown
> - **1 章 1 次写入**，每章独立成文件（`chapter_01.md`、`chapter_02.md`…），最后拼接
> - ⛔ 严禁调用 `scripts/llm_client.py`、`run_report_gen.py`、`gen_all_chapters.py` 等脚本去生成报告文本
> - ⛔ 严禁临时写 Python 脚本调 Gemini/OpenAI/DeepSeek API 来"写报告"
>
> **例外**：Type 5（政策）、Type 6（学术简报）、Type 9（榜单）、Type 10（热点）的**端到端脚本**仍可使用（脚本内部会调 LLM 做精筛/摘要）。这些脚本需要 `GEMINI_API_KEY`。如果未配置，走降级路径——Agent 按 Phase 工作流手动撰写（详见各 Type 章节）。
>
> **为什么这样设计**：Agent 自身的模型能力已经足够撰写高质量叙述性分析。脚本化调 LLM 的历史价值在于"自动化批量生成"，但代价是灵活性差、调试困难、依赖外部 API 稳定性。让 Agent 直接写，可以根据数据质量动态调整每章深度，遇到好数据多展开、遇到数据稀疏坦诚标注。

> **Rule 8: Do NOT create custom generation scripts — 用 Write 工具逐章撰写。**
> 你不能自己写 `generate_xxx_chapters.py` 之类的自定义脚本来生成报告。必须按 Phase 1→2→2.5→3→4 工作流**逐步执行**：
> - Phase 2: 每章逐个搜索 + 收集数据（用 collect_*.py 或 web search 都可以）
> - Phase 3: 每章**单独用一次 Write 工具**写入 `chapter_XX.md`（不要把多章合并到一个 Write 调用）
> - **绝对不要**把多章打包到一个脚本/一次写入中（如把 1-2 章或 3-6 章合并）
>
> 原因：多章合并 = 共享 token 预算 = 每章内容被压缩 = 报告质量下降。1 章 1 次 Write 是硬性要求。

> **Rule 9: 客户/采用类研究的加码纪律（状态标签、按场景归类、来源就近）。**
> 适用于所有涉及客户案例、采用证据、厂商对比的报告（Type 2 客户案例子类型、Type 11 横向洞见，以及任何引用客户案例的章节）。通用证据纪律见 `references/writing_rules.md` 的 D5/D6；本类型额外要求：
> 1. **状态标签**：每个客户/案例必须带短状态标签（快速上升/持续扩大/稳步上升/初期扩张/已上线/已迁入/新签待部署/测试中/分期上线/迁移中），证据不足不硬判。
> 2. **按真实使用场景归类**：客户按他们在做什么归类，每类用一句话说明具体在做什么，不能只罗列公司名。核心客户表的"工作流与规模"固定写两条：第一条写具体场景、动作和效果；第二条写用户数、调用量、部署量或订单规模。
> 3. **来源就近标注**：一手来源（财报/逐字稿/官网/博客/X/Podcast）写在相关句子旁。**不设"资料短注"节、不在每章末尾重复来源小节**，完整 URL 清单进同目录底稿 `{报告名}_sources.md`。

> **Rule 10: 篇幅与表格纪律已并入 `references/writing_rules.md`。**
> 原五条（否定性发现压缩、适合表格的用表格、结论自包含自陈不留痕、英文原话转中文叙述、不做外部参照系）现为该文件的 B3 / E1 / C2 / G1 / B10 条，**以该文件为准**。此处只补一条此前没有的硬要求：
> **来源不单开一节。** 交付稿不设文末「数据来源／资料来源」章节，也不在每章末尾重复来源小节；来源就近标注（"据摩根士丹利 3Q26 CIO 调研""据公司 2025 年 11 月科技日披露"），完整 URL 清单写进同目录底稿 `{报告名}_sources.md`。

> **Rule 11: 交付前必跑风格自检，规则不配门禁等于没有规则。**
> ```bash
> python3 scripts/precheck_style.py report.md
> ```
> FAIL 项必须修完才能转 Word；WARN 项人工确认。覆盖破折号、emoji、禁用句式、套话、过程话、裸占位、元信息头、文末来源章节、章节开头引用块、超长段落、加粗密度、整句英文引语。
> **为什么必须机械检查**：文档里的规则不会自己生效。2026-09-18 表格样式事故就是只改了 SKILL.md 文字说明、没改渲染器，输出照旧。规则必须有可执行的交付门禁。
> 财报报告不跑本脚本（来源集中在文末、术语密度高会大量误报），改用 `~/.claude/skills/earnings-precheck/check_report.py`。

## Core Mechanism

**Templates drive everything.** Each research type has a dedicated MD template in `templates/`. Every run:
1. Read the template fresh (user can modify templates anytime)
2. Parse placeholder fields to determine what data to search
3. Collect data from type-specific sources
4. **Agent 读取模板 + 收集的数据 → 用 Write 工具逐章撰写 Markdown**（不再调 Gemini API 脚本）
5. Output MD report → convert to Word

This means users only need to edit template MD files to change report format/structure — no code changes needed.

**Search Priority Chain（通用搜索优先级）：**

> Agent 在执行搜索时，按以下优先级选择搜索工具：
>
> 1. **Tavily MCP** ← 首选（搜索质量高 + 支持 `tavily_extract` 全文提取）
> 2. **Google Search MCP** ← Tavily 不可用时 fallback
> 3. **原生 web search** ← 以上 MCP 都不可用时的兜底
>
> **专用数据源（与上述并行，不是 fallback）：**
> - Twitter 数据 → 必须用 `collect_twitter.py` 脚本（无 MCP 替代）
> - Substack 数据 → 必须用 `collect_substack.py` 脚本（无 MCP 替代）
> - arXiv 论文 → 必须用 `collect_arxiv.py` 脚本
> - 上市公司财务 → 必须用 `collect_financials.py` 脚本
> - 财报 Transcript → 必须用 `collect_earnings.py` 脚本（Seeking Alpha API）

## Prerequisites

### API Keys (via Environment Variables — NEVER hardcode)

| Variable | Required For | How to Get |
|----------|-------------|------------|
| `GEMINI_API_KEY` | **可选** — 仅 Type 5/6/9/10 端到端脚本需要；Type 1-4 的报告撰写已改由 Agent 自身能力完成 | Google AI Studio |
| `TAVILY_API_KEY` | All types（搜索 + 全文提取） | tavily.com |
| `TWITTER_API_KEY` | Type 4 (Trend), Type 7 (KOL Digest) | twitterapi.io |

### Python Dependencies

```bash
python -m pip install tavily-python arxiv PyMuPDF feedparser python-docx requests
```

> **注**：`google-genai` 已不再被 Type 1-4 的报告生成流程依赖。如果你使用 Type 5/6/9/10 的端到端脚本（run_paper_briefing.py / run_leaderboard.py / run_policy_domestic.py / collect_hot_take.py），仍需安装 `google-genai`：
> ```bash
> python -m pip install google-genai  # 仅端到端脚本需要
> ```

## Pre-flight Check (执行前检查) — 🚨 MANDATORY FIRST STEP

> **核心原则：让用户始终觉得可控。任何功能降级必须用户知情并确认，禁止静默降级。**

在执行任何研究类型之前，Agent **必须**先完成以下检查流程：

### Step 1: 检查 API Key 配置

读取 `.env` 文件（位于 skill 根目录），检查以下 key 是否已配置：

| Key | 影响范围 | 缺失后果 |
|-----|---------|---------|
| `GEMINI_API_KEY` | **可选** — 仅 Type 5/6/9/10 端到端脚本需要 | Type 1-4 不受影响（Agent 自己写报告）；Type 5/6/9/10 改走 Agent 手动流程（按 Phase 工作流，用 collect_*.py 抓数据 + Write 工具撰写） |
| `TAVILY_API_KEY` | 搜索 + 全文提取 | 降级为 Agent 原生搜索工具，效果接近但部分全文提取受限 |
| `ECALLS_API_KEY` | Type 8B Earnings Call Transcript（首选源 earningscalls.dev） | 无法获取完整文稿，降级到 SA |
| `RAPIDAPI_KEY` | Type 8B Seeking Alpha 兜底源 | 无法获取 Seeking Alpha 文稿 |
| `TWITTER_API_KEY` | Type 4, Type 7 KOL 数据 | 无法采集 Twitter/X 推文 |

### Step 2: 缺失时的用户交互流程

如果检测到任何 **关键 key 缺失**，Agent 必须按以下模板向用户说明：

```
我检查了研究技能的 API 配置，发现以下 key 未配置：

ℹ️ GEMINI_API_KEY — 可选（仅 Type 5/6/9/10 端到端脚本需要）
   → Type 1-4（产品/公司/行业/趋势）不需要此 key，Agent 自己写报告
   → 如果你要跑 Type 5/6/9/10，申请地址：https://aistudio.google.com/apikey（免费）

❌ TAVILY_API_KEY — 用于高质量搜索和全文提取（推荐配置）
   → 申请地址：https://tavily.com（有免费额度）

如果您愿意配置，我可以指导您完成设置（只需在 .env 文件中添加一行）。
如果暂时不配置，我将使用替代方案继续工作，但以下功能会受限：
- [具体说明受影响的功能]

请问您希望？
1. 现在配置（我来指导）
2. 暂时跳过，使用替代方案继续
```

### Step 3: 用户选择后的行为

| 用户选择 | Agent 行为 |
|---------|-----------|
| **愿意配置** | 指导用户打开申请页面、获取 key → 编辑 `.env` 文件 → 重新检查确认 → 正常执行 |
| **拒绝配置** | 明确说明降级策略（如 "将使用内置搜索替代 Tavily"），然后继续执行 |
| **部分配置** | 仅对已配置的 key 走正常流程，未配置的走降级路径 |

### 各 Key 的降级策略

| 缺失 Key | 降级方案 | 质量影响 |
|----------|---------|---------|
| `GEMINI_API_KEY` | ✅ **Type 1-4 标准模式** — Agent 用 Write 工具逐章撰写报告（这是当前默认流程，不是降级）；⚠️ **Type 5/6/9/10 降级** — 端到端脚本不可用，改走 Agent 手动流程（collect_*.py 抓数据 + Write 撰写） | Type 1-4 无影响；Type 5/6/9/10 损失脚本化精筛/摘要的效率优势，但内容质量由 Agent 能力保障 |
| `TAVILY_API_KEY` | 使用 Agent 原生 `search_web` + `read_url_content` 替代 | 质量接近，可接受 |
| `ECALLS_API_KEY` | 降级到 SA RapidAPI（常 500/截断），再降级网页搜索摘要 | 第五章质量下降，需标注 |
| `RAPIDAPI_KEY` | 改用网页搜索获取 Earnings Call 摘要（非完整文稿） | 第五章质量下降，需标注 |
| `TWITTER_API_KEY` | 使用网页搜索 `site:x.com` 替代，覆盖面有限 | KOL 覆盖率下降约 50% |

> **⚠️ 禁止行为**：
> - ❌ 禁止在没有告知用户的情况下跳过或替代任何数据源
> - ❌ 禁止在关键数据源 key 缺失时直接开始写报告而不先沟通
> - ❌ 禁止用 Agent 自身的搜索能力替代脚本而不说明差异

## Intent Classification

When user submits a research request, classify into one of 7 types using this decision tree:

### Type 1: Product Research (产品研究)
**Triggers**: User mentions a specific product name, product category, "竞品", "产品分析", "product analysis"
**Sub-types**:
- **Hardware**: Robot, device, terminal, wearable, IoT → read `references/type1_product_research.md`, use template `templates/product_research_hardware.md`
- **Software**: App, platform, SaaS, tool → use template `templates/product_research_software.md`
- **Service**: Insurance, lending, financial service, consulting → use template `templates/product_research_service.md`
**Data sources**: Web search, Tavily

**🚨 MANDATORY: Hardware Sub-type — Agent-Driven 逐章写作工作流**

> **NEVER** batch all chapters into one script call or one Write. Hardware research **MUST** use the per-chapter workflow below (same pattern as Type 2 Company Research) — Agent 用 Write 工具逐章撰写，每章独立成文件。

**Phase 1: 模板解析与维度确定**

1. 读取 `templates/product_research_hardware.md` 模板
2. 根据用户指定的研究功能/特性，确定 3-6 个分析维度
3. 通过初步搜索识别产品品类分组

**Phase 2: 逐章数据采集 + 写作**

对模板中的 8 个章节（一→七），逐章执行：
1. **搜索**: 按模板中每章的"Agent 搜索策略"提示，生成 2-3 个针对性 query
2. **全文提取**: 对最相关的 2-3 个结果，调用 `tavily_extract()` 获取全文
3. **写作**: 该章节单独一次 LLM 调用，传入章节模板片段 + 所有数据（无截断）
4. **Key Takeaways 最后写**：综合前 7 章内容，不额外搜索，在报告中放最前面（无编号）

> **Key**: 第五章"产品详细扫描表"是最重的，需要按品类分组、逐产品搜索。
> Agent 应灵活适应：消费级产品搜用户评价，工业级搜技术规格，概念产品搜发布信息。

**Phase 3: 拼接 + Word 输出**

按最终报告顺序（Key Takeaways → 一 → 二 → 三 → 四 → 五 → 六 → 七 → 附录）合并所有章节 →
调用 `save_report()` 输出 MD + Word。

**🚨 MANDATORY: Software Sub-type — Agent-Driven 逐章写作工作流**

> **NEVER** batch all chapters into one Write call or one script call for Software product research.
> 所有章节共享 token 预算 = 每章内容被压缩 = 扁平 bullet list 泛滥。Software research **MUST** use the per-chapter Write workflow below.

**Phase 1: 模板解析与产品定位**

1. 读取 `templates/product_research_software.md` — 分析型模板（核心要点速览 + 关键事件时间线 + 八章正文 + 可选模块）
2. 读取 `references/type1_product_research.md` — 获取搜索关键词模板
3. 识别产品类型（社交 / AI / 工具 / 内容 / 游戏）→ 决定是否触发可选模块（消费级流量产品必填 Hook/增长/留存；AI Agent / 生产力工具 / 企业级软件跳过，其内容已融入正文一至三章）

**Phase 2: 逐章数据采集**

按以下搜索策略表，对每章生成针对性 query 并收集数据：

| 章节 | 搜索重点 | 示例 query | 搜索深度 |
|------|---------|-----------|----------|
| 关键事件时间线 | 上线/改版/调价/融资/出海/政策 | `"[product]" launch update timeline history`, `"[产品]" 上线 改版 时间线` | 轻（1-2组） |
| 一、产品定位与使用方式 | 产品简介、核心用户、场景、产品循环 | `"[product]" "what is" core users scenario`, `"[产品]" 定位 用户 场景` | 轻（1-2组） |
| **二、产品设计亮点** | 设计哲学、差异化设计、更新日志 | `"[product]" design philosophy unique features changelog`, `"[产品]" 设计 差异化 亮点` | **重（3-5组）** |
| 三、动态数据 | MAU/DAU/留存/使用深度/榜单 | `"[product]" MAU DAU retention growth 2025`, `site:questmobile.com.cn "[产品]"` | 中-重（2-3组） |
| 四、商业模式与定价 | 收入来源、定价策略、涨价反应 | `"[product]" revenue business model pricing subscription`, `"[产品]" 盈利 商业模式 定价 涨价` | 中-重（2-3组） |
| 五、营销投放 | 营销案例、CAC、渠道 | `"[product]" marketing campaign strategy CAC`, `"[产品]" 营销 投放 获客成本` | 中-重（3-4组） |
| **六、用户洞察** | 用户评论、口碑、留存驱动 | `"[product]" user reviews feedback "app store review"`, `"[产品]" 用户评价 口碑 吐槽` | **中-重（2-3组）** |
| 七、护城河与竞争格局 | 竞争壁垒、竞品动态、融资 | `"[product]" competitive advantage moat network effect`, `"[产品]" 竞争壁垒 竞品` | 中（2-3组） |
| 八、最终判断 | 最后写，无需搜索 | — | 无 |
| 可选A/B/C（仅消费级流量产品触发） | Hook: 用户粘性；增长: 获客裂变；留存: 社区留存 | Hook: `"[product]" engagement retention habit hook`；增长: `"[product]" user growth download`；留存: `"[product]" retention churn community` | 轻-中（1-2组） |

每章数据收集规则：
1. **Search**: 英文 + 中文各 1-2 条 query
2. **Read full text**: 对 2-3 条最相关结果调用 `tavily_extract()` 获取全文
3. **Extract**: 自己阅读全文，提取具体数字/事实 + 来源 URL
4. **Move on**: 有数据 OR 确认不可得后才移下一章

> **第二章（产品设计亮点）通常是最重的**，需要搜产品更新日志、媒体评测、竞品对比。**第六章（用户洞察）** 需要搜 App Store 评论和社交媒体反馈。两个无编号前置（核心要点速览、关键事件时间线）最后写，综合各章提炼。

**Phase 2.5: Gap Analysis & Supplementary Search**

> 全部章节数据收集完成后，检查完整性：
>
> 1. **对照模板**：检查每章关键字段（MAU/DAU、留存率、使用深度、定价体系、竞品列表、CAC 等）是否已有数据
> 2. **判断缺失严重性**：
>    - 缺失 ≥3 个关键字段 → 做 1-2 轮补充搜索
>    - 缺失 <3 个 → 直接进 Phase 3
> 3. **补充搜索最多 2 轮**，不要无限重试

**Phase 3: Per-Chapter Report Generation（每章一次独立 Write）**

For EACH chapter, **Agent 用 Write 工具单独撰写该章并写入 `chapter_XX.md`**（不要用 LLM 脚本生成）。每次撰写必须遵守以下写作风格指令：

> **软件产品加码条款（每章撰写必须遵守）：**
>
> **通用行文铁律见 `references/writing_rules.md`，每章 Write 前必读，此处不重复。** 本类型额外要求：
>
> 1. **叙述分析为主，表格为辅**：模板中的表格是数据组织参考，不是必须填的空白表。每章先用 2-3 段分析性文字阐述核心洞察，再用表格呈现结构化数据。
> 2. **商业模式要算账**：付费率 × ARPU × MAU = 营收估算，不要只列定价。
> 3. **竞品对比要有洞察**：不要做功能对比表就完事，分析差异化定位和护城河。
> 4. **可选框架模块按产品类型触发**：消费级流量产品（社交/游戏/内容/工具 App）用 Hook 模型（触发→行动→奖励→投入）或 AARRR 等框架组织分析；AI Agent / 生产力工具 / 企业级软件跳过框架模块，相关判断融入正文（粘性在动态数据、留存驱动在用户洞察、获客在营销投放），避免框架套话。
> 5. **用户原话转中文叙述**：App Store/社媒评论的用户原话要引，但不整句照抄英文。处理方式见 `references/writing_rules.md` G1。
> 6. **企业 IT 支出与企业软件需求，先查 `references/cio_surveys/README.md`**：摩根士丹利季度 CIO 调研的资料库，含当期 IT 预算、软件增速、AI 采购与 token 经济、厂商份额意向的速查表与使用边界。引用按该文件规定的写法带上 Exhibit 编号。

> **每章 1 次 Write，绝不合并。核心要点速览与最终判断最后写**，综合其余章节提炼。可选模块按产品类型触发（消费级流量产品必填，AI Agent / 生产力工具 / 企业级软件跳过）。

**Phase 4: Assembly & Word Output (MANDATORY)**

按模板顺序（核心要点速览 → 关键事件时间线 → 一 → 二 → 三 → 四 → 五 → 六 → 七 → 八 → 可选模块(如触发) → 附录）合并所有章节。来源就地标注，URL 清单写进 `{报告名}_sources.md` 底稿（不进交付稿）。
调用 `save_report()` 输出 MD + Word。

> 🛑 **This phase is NOT optional.** MUST produce both `.md` and `.docx`.

### Type 2: Company Research (公司研究)
**Triggers**: User mentions a specific company name + "研究"/"分析"/"deep dive"

> **排除条件 — 不要把 Type 8A 的需求错分到 Type 2！**
> 如果用户的需求符合以下任一，应分到 **Type 8A**（不是 Type 2）：
> - 同时提到 **多家公司** + **财务数据/数字对比**（如"蚂蚁和微众过去5年收入利润"）
> - 强调 **"过去N年"、"分产品余额"、"年报数据"、"财务数据对比"**
> - 用户只要 **数据表格 + 简要分析**，不需要完整的公司深度研究
>
> Type 2 = **单家公司全方位深度研究**（7-12 章叙述性报告）
> Type 8A = **一家或多家公司的精确财务数字提取**（数据表格 + 趋势分析）
**Sub-types**:
- **Tech company**: AI, SaaS, hardware, internet company → read `references/type2_company_research.md`, use template `templates/company_research_tech.md`（AI 初创/推理基础设施等未上市高融资公司：额外触发模板可选第五章「融资与估值信号」和第三、四、六章里的 AI 基础设施专项块；写作前先通读 `references/type2_ai_infra_case_fireworks_baseten.md` 真实案例）
- **Finance company**: Has keywords like 牌照/合规/支付/保险/银行/lending → use template `templates/company_research_finance.md`
- **Customer case study**: 用户要求研究某公司的客户采用情况（"客户案例研究"、"XX 的客户怎么用/谁在用"）→ use template `templates/customer_case_study.md`（结论/客户主表/按成熟度分组/收入贡献，遵循 Rule 9 证据边界纪律）
**Data sources**: Web search, Tavily, **`collect_financials.py`** (MUST for listed companies)

**🚨 MANDATORY: Agent-Driven Chapter-by-Chapter Workflow**

> **NEVER** batch all chapters into one Write call or one script call. This causes catastrophic data loss：
> 一次 Write 写完全部章节 = 共享 token 预算 = 大部分搜索数据被压缩丢弃 → report full of "未找到数据"。
> Company research **MUST** use the per-chapter workflow below.

**Phase 1: Template Parsing & Scope Decision**

1. Read the appropriate template:
   - Tech: `templates/company_research_tech.md` — 8 chapters（第五章「融资与估值」仅未上市触发）+ 核心判断
   - Finance: `templates/company_research_finance.md` — 12 chapters
   - Customer case study: `templates/customer_case_study.md` — 结论 + 客户主表 + 成熟度分组 + 收入贡献
2. Read `references/type2_company_research.md` — 获取写作风格总则（Phase 3 每次 LLM 调用必须附带）
3. 判断公司是否上市 → 如果是，Phase 2 中的第四章必须调用 `collect_financials.py`，并在「核心判断」之前生成「关键数据速览」块（仅上市触发，含点睛标题 + 财务速览表，不含评级/目标价/估值倍数）
4. 判断公司类型，决定触发哪些可选条件块（模板里标注"可选"的块；未触发的块跳过，不写入报告）：
   - **供需平衡量化测算**：公司属周期/硬件/制造/半导体/存储/面板/大宗商品型 → 第五章触发。Phase 2 第五章搜索需补"行业 demand CAGR""产能 supply CAGR""供需缺口"类 query
   - **制裁与供应链中断情景化**：公司属硬科技/半导体/被制裁主体/关键进口依赖 → 第六章触发。Phase 2 第六章搜索需补"国产化率""实体清单""设备/材料国产替代"类 query
   - **客户结构**：公司属 B2B 且有客户披露 → 第四章触发。Phase 2 第四章搜索需补"主要客户""客户集中度""分销渠道占比"类 query
   - **融资与估值信号**：公司未上市且一级市场融资活跃（AI 初创、高融资 SaaS/硬件）→ 第五章触发。Phase 2 第五章搜索需补"融资轮次/估值/ARR 乘数/投资人阵营"类 query；已上市公司整章删除
   - **AI 基础设施专项**：公司属推理云/模型平台/算力服务/agent 基础设施 → 第三、四、六章触发专项块（技术路线判断、GPU 供给策略、收入结构质量、客户分层与 multi-vendor、云厂商竞合）
   关键数字查不到时（供需的两个 CAGR、制裁的产能占比、客户的集中度），该块整体跳过，不乱填不硬凑。

**Phase 2: Per-Chapter Data Collection**

For EACH chapter, generate targeted queries and collect data.参考下表确定每章的搜索策略和搜索深度：

> **Tech 公司搜索策略（8 章，第五章仅未上市触发）：**

| 章节 | 搜索重点 | 示例 query | 搜索深度 |
|------|---------|-----------|----------|
| 一、公司概况与发展脉络 | 创立故事、融资轮次、战略变更、关键转折 | `"[company]" founded history milestones`, `"[公司]" 发展历程 创立 融资` | 中（2-3组query） |
| 二、核心团队与组织能力 | 核心人物背景、团队变动、组织架构 | `"[company]" CEO founder CTO management`, `"[CEO名]" 背景 经历` | 轻-中（2组query） |
| 三、产品与技术分析 | 产品矩阵、技术架构、供应链、技术壁垒 | `"[company]" products technology architecture`, `"[公司]" 产品 技术路线`, `site:arxiv.org "[company]"` | **重（4-6组query）** |
| 四、商业模式与财务表现 | 收入结构、定价、盈利、现金流 | `"[company]" revenue business model pricing`, `"[公司]" 营收 盈利`; **上市公司另加** `collect_financials.py` | 中-重（2-3组query + 财务脚本） |
| 五、融资与估值信号 | 轮次、估值轨迹、隐含 ARR 乘数、投资人阵营、融资密度 | `"[company]" funding valuation ARR`, `site:crunchbase.com "[company]"`, `"[company]" revenue ARR growth`, `"[company]" gross margin investors` | 中-重（3-4组query；未上市触发） |
| 六、行业格局与竞争分析 | 市场规模、竞品对比、行业趋势、云厂商竞合 | `"[industry]" market size competitors`, `site:crunchbase.com "[competitor]"` | **重（3-4组query + 逐竞品搜索）** |
| 七、风险与挑战 | 经营/竞争/监管/执行风险 | `"[company]" risks challenges regulatory`, `"[公司]" 风险 挑战` | 轻-中（1-2组query） |
| 八、前瞻与展望 | 战略规划、里程碑、管理层指引 | `"[company]" outlook strategy roadmap 2025 2026`, `"[公司]" 规划 展望` | 轻（1-2组query） |

> **Finance 公司搜索策略（12 章）：**

| 章节 | 搜索重点 | 示例 query | 搜索深度 |
|------|---------|-----------|----------|
| 1. 成功要素一句话 | 公司定位、核心叙事 | 最后写，无需单独搜索 | 无 |
| 2. 公司基本信息 | 成立时间、总部、规模 | `"[company]" fintech founded headquarters`, `"[公司]" 成立 总部` | 轻（1-2组） |
| 3. 融资历史 | 轮次、估值、投资者 | `site:crunchbase.com "[company]"`, `"[company]" funding series valuation` | 中（2-3组） |
| 4. 创始团队 | 核心人物、背景 | `"[company]" CEO founder background`, `"[CEO名]" 经历` | 轻-中（2组） |
| 5. 用户与市场 | MAU、覆盖地区、画像 | `"[company]" users MAU markets`, `"[公司]" 用户量 覆盖` | 中（2-3组） |
| **6. 合规与牌照** | **监管牌照、KYC/AML** | `site:fca.org.uk "[company]"`, `site:finma.ch "[company]"`, `"[company]" license compliance` | **重（3-5组，逐监管机构验证）** |
| 7. 产品矩阵 | C端/B端产品功能 | `"[company]" products features app`, `"[公司]" 产品 服务` | 中-重（2-4组） |
| **8. 合作伙伴生态** | **卡组织、BIN Sponsor、托管** | `"[company]" partner Visa Mastercard issuer`, `"[company]" BIN sponsor custody` | **中-重（2-3组）** |
| **9. 定价策略** | **费率、手续费、会员** | `"[company]" pricing fees charges`, `"[company]" fee schedule` | 中（2-3组） |
| 10. 增长策略 | 获客、推荐、社群 | `"[company]" growth referral program`, `"[公司]" 增长 获客` | 轻-中（1-2组） |
| 11. 商业模式 | TPV、营收、成本 | `"[company]" revenue business model TPV`, `"[公司]" 营收 模式` | 中-重（2-3组） |
| 12. 风险评估 | 合规/业务/市场风险 | `"[company]" risks regulatory challenges`, `"[公司]" 风险` | 中（2-3组） |

> **Finance 特殊搜索要求**：
> - **第 6 章（合规与牌照）是最关键的章节** — 必须逐个监管机构做 `site:` 验证（FCA, BaFin, FINMA, MAS, SEC, CSRC 等），不能靠公司自述
> - **第 8 章（合作伙伴）** — 卡组织合作关系直接决定业务可行性，必须验证真实性
> - **第 1 章（成功要素）最后写** — 类似 Tech 的"核心判断"，等全部章节完成后综合提炼

每章数据收集规则：
1. **Search**: 英文 + 中文各 1-2 条 query。Call `tavily_search()` from `collect_search.py`
2. **Read full text**: 对 2-3 条最相关结果，call `tavily_extract()` 获取全文
3. **Extract data points**: 自己阅读全文，提取具体数字/事实 + 来源 URL
4. **Adapt**: 搜不到有用结果？换关键词、加 `site:` 限定（如 `site:crunchbase.com`、`site:pitchbook.com`）、或换语言重试
5. **Move on**: 有了数据 OR 确认数据不可得后，才移到下一章

> **Key principle**: You are the orchestrator. You decide what to search, how many results to read, and when to try alternative queries. This flexibility is WHY we don't use a pipeline script for company research.

> **第三章（产品与技术）通常是最重的章节**，可能需要 4-6 组 query，覆盖产品线、技术架构、供应链等多个子话题。**第五章（竞争分析）** 需要额外搜索 2-3 家主要竞品的各自信息。Agent 应按章节重要性灵活分配搜索深度。

**特殊搜索策略**（根据公司类型追加）：
- **上市公司**：第四章必须调用 `collect_financials.py` 获取结构化财务数据
  ```bash
  python scripts/collect_financials.py --ticker 300418 --output data/fin.json
  # Or: python scripts/collect_financials.py --company "昆仑万维" --output data/fin.json
  ```
  Web 搜索无法替代这个脚本的精度。**DO NOT skip this for listed companies.**
- **未上市 AI/基础设施公司**：ARR/融资/估值类数据多用一级市场披露渠道（公司官方公告、CEO 公开表态、TechCrunch/Bloomberg/The Information 等媒体引述、Sacra/Crunchbase/PitchBook），搜索 `"[company]" ARR`、`"[company]" funding round valuation`、`"[company]" revenue growth`；媒体报道引述必须记录时点，估值乘数计算必须注明所用 ARR 的时点与来源
- **有 Crunchbase/PitchBook 条目**：`site:crunchbase.com "[company]"` 获取融资历史
- **有学术论文的技术公司**：搜索 `site:arxiv.org "[company]"` 或 Google Scholar
- **中国公司**：优先使用中文 query，补充英文获取国际视角

**Phase 2.5: Gap Analysis & Supplementary Search**

> 所有章节的 Phase 2 数据收集完成后，在进入 Phase 3 之前，做一次数据完整性检查：
>
> 1. **对照模板**：读取模板中每个章节的关键字段（如“营收”“用户量”“融资历史”“产品线”“竞品”等），检查哪些已有数据、哪些缺失
> 2. **判断缺失严重性**：
>    - 缺失 ≥3 个关键字段 → 做 1-2 轮补充搜索（用 web search MCP 或 tavily）
>    - 缺失 <3 个关键字段 → 仍对每个缺口执行 Rule 3A，不因数量少而跳过验证
> 3. **补充搜索策略**：针对缺失字段生成定向 query（如缺融资数据 → `site:crunchbase.com “[company]”`，缺用户量 → `“[company]” MAU users 2025`）
> 4. **结束条件**：找到可引用事实、算出可推导值、找到有决策价值的替代指标，或形成 Rule 3A 所定义的具体披露边界；未达到其一不得进入写作

**Phase 3: Per-Chapter Report Generation（写作风格是关键！）**

For EACH chapter, **Agent 用 Write 工具单独撰写该章并写入 `chapter_XX.md`**（不要调 LLM 脚本）。每次撰写必须综合以下要素：
- **写作风格指令（MUST 遵守！）**:
  - **Tech 公司**：参照 `references/type2_company_research.md` 的"写作风格总则"
  - **Finance 公司**：使用下方的"金融公司写作风格指令"
- The specific chapter's template section (including the `<!-- 写作指引 -->` comments)
- ALL data points you collected for that chapter（直接读，不需要打包给 LLM）
- 反编造规则：缺数据时执行 Rule 3A；最终写具体调查结论、替代指标或披露边界，不用裸占位词，也不编造
- 关键数据就地标注来源（如"据管理层在2025科技日披露"）。**不写文末"数据来源"章节，也不在每章末尾写"### 数据来源"小节**；完整 URL 清单写进同目录底稿 `{报告名}_sources.md`

> **金融公司加码条款（每章撰写必须遵守）：**
>
> **通用行文铁律见 `references/writing_rules.md`，每章 Write 前必读，此处不重复。** 本类型额外要求：
>
> 1. **像分析师写报告，不是填表**：模板中的表格是数据组织的参考结构，输出以叙述性分析为主、表格为辅。每章先用 2-3 段分析性文字阐述关键发现和判断，再用表格呈现结构化数据。纯表格堆砌＝不合格。
> 2. **合规与牌照要有深度**：不简单罗列牌照清单。分析牌照布局的战略意图（为什么选这些地区），合规成本对商业模式的影响，监管风险的具体传导路径。
> 3. **商业模式要算账**：TPV → Take Rate → Revenue → 成本结构 → 盈利路径，形成完整的经济模型叙事，不只列数字。
> 4. **竞品对比要有洞察**：不做功能对比表就完事，要分析差异化定位、目标客群区隔、护城河来源。
> 5. **风险分析要具体**：每个风险要有触发条件 → 影响路径 → 量化影响估计 → 缓解措施的完整逻辑链。

> **NEVER generate the entire report in one Write call.** Tech = 8 章（第五章「融资与估值信号」仅未上市公司触发，已上市不写），Finance = 12 章，每章一次 Write。

> **核心判断 / 成功要素一句话 — 最后写**：所有章节完成后综合提炼。Tech 放报告最前面（核心判断），Finance 放第 1 章（成功要素一句话）。不另外搜索数据。

**Phase 3.5: Precheck（转 Word 前必跑，不可省略）**

> 章节拼接完成后、调用 `save_report()` 之前，先跑机器检查、再过人工清单：
>
> ```bash
> python3 scripts/precheck_style.py report.md    # FAIL 项必须清零
> ```
>
> 然后按 `references/type2_company_research.md` 末尾的"交付前 Precheck"人工清单逐条过：文末来源章节与每章末尾来源小节（均应不存在）、占位符引用（"待查证"）、推测式推演（"这可能涉及"）、身份错配引用（未上市公司出现"财报电话会"）、关键数字跨章重复次数、融资轮次时序自洽、人物代词与职务核对。任一项不过 → 先修 .md 再进 Phase 4。

**Phase 4: Assembly & Word Output (MANDATORY — DO NOT SKIP)**

按最终报告顺序合并所有章节：
- Tech: [关键数据速览，仅上市] → 核心判断 → 一 → 二 → 三 → 四 → 五（融资与估值，仅未上市触发）→ 六 → 七 → 八
- Finance: 一 → 二 → … → 十二
- 两者均**不设文末来源章节**；来源就地标注，URL 清单进 `{报告名}_sources.md` 底稿

Call `save_report()` from `generate_report.py` for MD + Word.

> 🛑 **This phase is NOT optional.** You MUST produce both `.md` and `.docx` files. Do NOT stop after generating Markdown and ask the user if they want Word — just generate it.



### Type 3: Industry Panorama (行业全景研究)
**Triggers**: "行业", "赛道", "市场", "industry", "market overview", macro-level perspective
**Sub-types**:
- **Commercial only**: Consumer/traditional industries (smart glasses, fintech, etc.) → use template `templates/industry_research_commercial.md`
- **Commercial + Technical**: User mentions technical routes/architecture/papers → ALSO use template `templates/industry_research_technical.md` and search arXiv
- **Retail / Channel Format (渠道业态)**: 用户研究零售/消费渠道业态（量贩零食、新鲜零食、硬折扣、仓储会员店、社区团购等），核心诉求是"业态升级逻辑 / 多业态对比 / UE 模型 / 存量分流" → 使用模板 `templates/industry_research_retail.md`（5 章：业态全景定位 / 竞争格局 / 替代与分流 / 模式对比与格局预判 / 风险因素）
**Data sources**: Web search, Tavily, arXiv (for technical part)
**Read**: `references/type3_industry_research.md`

**🚨 MANDATORY: Agent-Driven Chapter-by-Chapter Workflow**

> **NEVER** batch all chapters into one Write call or one script call.
> 一次 Write 写完全部章节 = 共享 token 预算 = 大部分搜索数据被压缩丢弃 → report filled with generic statements。
> Industry research **MUST** use the per-chapter workflow below.

**Phase 1: Template Parsing & Scope Decision**

1. Read `templates/industry_research_commercial.md` — identify 4 chapters (市场机会 / 竞争格局 / 发展趋势 / 风险因素)
2. Decide if Technical part is needed (user mentions 技术路线/架构/论文/algorithm)
   - If yes: also read `templates/industry_research_technical.md` — 4 additional chapters (技术路线概览 / 核心论文分析 / 技术趋势洞察 / 技术壁垒与投资启示)
3. Total chapters: 4 (commercial only) or 8 (commercial + technical)

**Phase 2: Per-Chapter Data Collection**

For EACH chapter, generate 2-4 targeted queries (English + Chinese) and collect data:

> **商业篇搜索策略（参考 `references/type3_industry_research.md` 获取完整 query 模板）：**

| 章节 | 搜索重点 | 示例 query | 搜索深度 |
|------|---------|-----------|----------|
| 一、市场机会 | 市场规模、CAGR、增长驱动力、价值链、BOM成本 | `"[industry] market size 2025 2026 forecast billion"`, `"[行业] 市场规模 增长率"` | 重（3-4组query） |
| 二、竞争格局 | 行业玩家、份额、融资、新进入者、替代品 | `"[industry] market share top companies"`, `site:crunchbase.com "[company]"` | 重（3-4组query + 逐竞品搜索） |
| 三、发展趋势 | 短中长期趋势、受益企业 | `"[industry] future trends forecast 2026"` | 中（2-3组query） |
| 四、风险因素 | 技术/政策/竞争/市场风险 | `"[industry] risks challenges regulatory"` | 轻（1-2组query） |

> **技术篇数据收集（如需要）：**

| 章节 | 数据来源 | 方法 |
|------|---------|------|
| 一、技术路线概览 | Tavily + arXiv | 先 Web 搜各技术路线概况，再调用 `run_arxiv_pipeline.py` 获取论文 |
| 二、核心论文深度分析 | arXiv 全文 | 用 Phase 2 获取的论文全文，逐篇提取方法/结果/启示 |
| 三、技术趋势洞察 | 综合分析 | 无需额外搜索，基于前两章数据综合判断 |
| 四、技术壁垒与投资启示 | Tavily | 搜索 `"[industry] technology barriers moat investment"` |

每章数据收集规则：
1. **Search**: 英文 + 中文各 1-2 条 query。Call `tavily_search()` from `collect_search.py`
2. **Read full text**: 对 2-3 条最相关结果，call `tavily_extract()` 获取全文
3. **Extract data points**: 自己阅读全文，提取具体数字/事实 + 来源 URL
4. **Adapt**: 搜不到有用结果？换关键词、加 `site:` 限定、或换语言重试
5. **Move on**: 有了数据 OR 确认数据不可得后，才移到下一章

> **第二章（竞争格局）通常是最重的章节**，需要搜索 3-5 家主要玩家的各自信息。Agent 应按章节重要性灵活分配搜索深度。

**Phase 2.5: Gap Analysis & Supplementary Search**

> Phase 2 全部章节数据收集完成后，检查数据完整性：
>
> 1. **对照模板**：检查每章的关键字段（市场规模、竞品名单、价值链数据、政策文件、技术路线等）是否已有数据
> 2. **判断缺失严重性**：
>    - 缺失 ≥3 个关键字段 → 做 1-2 轮补充搜索（web search MCP 或 tavily）
>    - 缺失 <3 个 → 仍对每个缺口执行 Rule 3A，不因数量少而跳过验证
> 3. **补充搜索策略**：针对缺失字段生成定向 query，并优先回到官方/原始材料、相邻期间和权威行业源
> 4. **结束条件**：找到事实、可推导值、替代指标或具体披露边界后才进入写作

**Phase 3: Per-Chapter Report Generation**

For EACH chapter, **Agent 用 Write 工具单独撰写该章并写入 `chapter_XX.md`**（不要调 LLM 脚本）。每次撰写综合以下要素：
- 该章的模板 section（包含表格结构和占位符）
- 该章收集到的所有数据（直接读，不需要打包给 LLM）
- 反编造规则：缺数据时执行 Rule 3A；最终写具体调查结论、替代指标或披露边界，不用裸占位词，也不编造
- 关键数据就地标注来源（如"据 Grand View Research 预测"），URL 清单进 `{报告名}_sources.md` 底稿

> **NEVER generate the entire report in one Write call.** One Write per chapter ensures each chapter gets full context.

> **写作风格**：通用行文铁律见 `references/writing_rules.md`（每章 Write 前必读）。本类型额外要求：表格内数据格式统一（如"$12.5B"、"23.4%"）；加粗只用于核心判断与关键数字，不在表格单元格里加粗修饰。

**Phase 4: Assembly & Word Output (MANDATORY — DO NOT SKIP)**

1. 如果只有商业篇：按顺序（一 → 二 → 三 → 四）合并，不设文末来源章节
2. 如果有商业 + 技术：先合并商业篇，用 `---` 分隔，再合并技术篇
3. Call `save_report()` from `generate_report.py` for MD + Word

> 🛑 **This phase is NOT optional.** You MUST produce both `.md` and `.docx` files.


### Type 4: Trend Analysis (趋势研判与机会发现)
**Triggers**: "趋势", "预判", "机会", "trend", "forecast", "大佬观点", "KOL opinions"
**Data sources**: Web search, Tavily, Twitter/X, Substack, arXiv (optional)
**Read**: `references/type4_trend_analysis.md`
**Template**: `templates/trend_analysis.md`
**Special**: Load `config/kols.json` for KOL list

**🚨 MANDATORY: Agent-Driven Workflow (Multi-Source → Per-Chapter Generation)**

> **NEVER** batch all data into one Write call or one script call.
> Trend analysis has data from 4 sources (Twitter + Substack + Web + arXiv). A one-shot generation truncates most of it.
> Trend analysis **MUST** use the workflow below — Agent 用 Write 工具逐章撰写，每章独立成文件。

> **Core Principle**: Every trend conclusion must be supported by at least 2 of the 3 primary sources (Twitter, Substack, Web). No single-source conclusions.

**Phase 1: Template Parsing & Data Source Preparation**

1. Read `templates/trend_analysis.md` — identify 8 chapters (研究背景 / KOL观点图谱 / 核心分歧 / 时间线预判 / 竞争格局 / 机会窗口 / 信号监测 / 学术论文)
2. Read `references/type4_trend_analysis.md` — 获取数据采集管线详细说明和标准化格式
3. Load `config/kols.json` — 获取 KOL 用户名列表
4. 判断是否需要 arXiv（用户话题涉及技术范式变化时才需要）

**Phase 2: Multi-Source Data Collection（先按数据源收集，不按章节）**

> **与 Type 2/3 的关键区别**：趋势分析的数据源是异构的（推文 / 长文 / 搜索 / 论文），先收集所有源的数据，Phase 3 再按章节分配。

> ⛔ **Twitter 和 Substack 没有 MCP 工具替代品！** 你不能用 `tavily-search` 或 `google-search` MCP 替代。必须运行以下 Python 脚本。Web 搜索可以用 MCP 工具或脚本，但 Twitter 和 Substack 只能用脚本。

所有脚本调用的工作目录：`<SKILL_DIR>`

**Source 1: Twitter/X KOL 观点** ← 最重要的数据源，不可跳过
```bash
cd "<SKILL_DIR>" && python -c "
import sys, json
sys.path.insert(0, 'scripts')
from collect_twitter import search_kol_tweets, search_topic_tweets
from utils import read_config

kols = read_config('kols.json')
kol_usernames = [k['username'] for k in kols['kols']]

# 如果话题涉及具身智能/机器人，追加 robotics KOL 列表
# 触发词：robot, humanoid, embodied, 具身, 人形, 机器人
if any(w in '[TOPIC]'.lower() for w in ['robot', 'humanoid', 'embodied', '具身', '人形', '机器人']):
    kol_usernames += [k['username'] for k in kols.get('robotics', [])]
    print(f'Robotics topic detected, added {len(kols.get(\"robotics\", []))} robotics KOLs')

# KOL 定向搜索
kol_tweets = search_kol_tweets(kol_usernames, '[TOPIC_ENGLISH]', tweets_per_kol=10)
print(f'KOL tweets: {len(kol_tweets)}')

# 话题广播搜索
topic_tweets = search_topic_tweets('[TOPIC_ENGLISH] trend prediction', total_count=30)
print(f'Topic tweets: {len(topic_tweets)}')

# 保存结果
all_tweets = kol_tweets + topic_tweets
with open('data/twitter_data.json', 'w', encoding='utf-8') as f:
    json.dump(all_tweets, f, ensure_ascii=False, indent=2)
print(f'Saved {len(all_tweets)} tweets to data/twitter_data.json')
"
```

**Source 2: Substack 深度文章** ← 不可跳过
```bash
cd "<SKILL_DIR>" && python -c "
import sys, json
sys.path.insert(0, 'scripts')
from collect_substack import search_substack, get_full_articles

posts = search_substack('[TOPIC_ENGLISH] analysis', max_pages=3)
posts = get_full_articles(posts, max_articles=10)  # Tavily 全文提取
print(f'Substack articles: {len(posts)}, with full text: {sum(1 for p in posts if p.get(\"full_content\"))}')

with open('data/substack_data.json', 'w', encoding='utf-8') as f:
    json.dump(posts, f, ensure_ascii=False, indent=2)
print(f'Saved to data/substack_data.json')
"
```
> ⚠️ `search_substack()` 只返回 500 字预览，必须调用 `get_full_articles()` 获取全文。只有读了全文的文章才能出现在报告中。

**Source 3: Web 搜索**
可以用 Tavily MCP 工具，也可以用脚本：
```bash
cd "<SKILL_DIR>" && python -c "
import sys, json
sys.path.insert(0, 'scripts')
from collect_search import multi_query_search, tavily_extract

results = multi_query_search(
    queries=[
        '[TOPIC] trend forecast analysis 2025 2026',
        '[TOPIC] market prediction future opportunity',
        '[TOPIC] 趋势 预测 行业分析',
    ],
    max_results_per_query=5,
)
# 全文提取 top 5
urls = [r['url'] for r in results[:5]]
full_content = tavily_extract(urls)

with open('data/web_data.json', 'w', encoding='utf-8') as f:
    json.dump({'search': results, 'full_text': full_content}, f, ensure_ascii=False, indent=2)
print(f'Saved {len(results)} results + {len(full_content)} full texts')
"
```

**Source 4: arXiv（可选，仅当话题涉及技术范式变化时）**
```bash
cd "<SKILL_DIR>" && python -c "
import sys, json
sys.path.insert(0, 'scripts')
from collect_arxiv import fetch_and_analyze_papers
papers = fetch_and_analyze_papers(query='\"[TOPIC]\" AND (\"trend\" OR \"benchmark\")', max_results=5)
with open('data/arxiv_data.json', 'w', encoding='utf-8') as f:
    json.dump(papers, f, ensure_ascii=False, indent=2)
print(f'Saved {len(papers)} papers')
"
```

**🚨 Phase 2.5: Data Source Validation + Gap Analysis (MANDATORY CHECKPOINT)**

> **步骤 A: 数据源校验**
> 1. ✅ Twitter data exists (`data/twitter_data.json` OR you have tweet data in memory)
> 2. ✅ Substack data exists (`data/substack_data.json` OR you have article data in memory)
> 3. ✅ Web search data exists
>
> **如果 Twitter 或 Substack 数据缺失 → 停下！回到 Phase 2 执行对应的 Python 脚本。**
> **用 Tavily/Google MCP 搜到的结果不能算作 Twitter 或 Substack 数据。**
>
> **步骤 B: 字段完整性检查**
> 对照模板 8 章的关键字段（关键玩家、KOL 观点分布、争议焦点、时间线预判、竞争格局等），检查哪些已有数据、哪些薄弱：
> - 缺失 ≥3 个关键字段 → 用 web search MCP 或 tavily 做 1-2 轮补充搜索
> - 缺失 <3 个 → 仍对每个缺口执行 Rule 3A，不因数量少而跳过验证
> - 只有找到事实、替代指标或形成具体的样本/披露边界后，才进入 Phase 3

**Phase 3: Per-Chapter Report Generation**

每章**单独用 Write 工具撰写一次**（写入 `chapter_XX.md`），综合该章所需的数据子集：

| 章节 | 主要数据来源 | 撰写任务 |
|------|------------|---------|
| 一、研究背景 | Web 搜索结果 | 定义主题 + 关键玩家梳理 |
| 二、KOL 与行业观点图谱 | **Twitter + Substack 全文** | 按 看好/看衰/中立 分类，提取原文引用。**必须标注每条观点的来源URL和作者** |
| 三、核心分歧点 | Twitter + Substack + Web | 交叉对比正反方论据，识别根本分歧 |
| 四、时间线预判 | 综合所有来源 | 短/中/长期预判 + 置信度 + 支撑来源 |
| 五、竞争格局分析 | Web 搜索 + Twitter | 各公司/团队布局、进度、优势 |
| 六、机会窗口 | 综合所有来源 | 时间窗口 + 所需能力 + 竞争烈度 + 风险 |
| 七、信号监测清单 | 综合分析（无需额外数据） | 可验证的正/负面信号 |
| 八、相关学术论文 | arXiv 数据（如有） | 论文标题 + 中文摘要 + 链接 |

每章撰写规则：
- 读取该章的模板 section + 对应数据子集（Agent 自己读，不需要打包给 LLM）
- 反编造规则：没有看衰派数据就写"本次数据中未发现明确看衰观点"，不要编造
- **第二章（KOL 观点图谱）是最核心的章节**：每条观点必须有 `original_quote`（原文引用）、`source_url`、`author`。Agent 未读全文的文章，其观点不得出现在报告中
- 写作风格：通用行文铁律见 `references/writing_rules.md`；本类型额外要求每篇论文首句给出结论式判断（接受了什么、推翻了什么），不写"本文提出了一种方法"这类摘要式开头

> **NEVER generate the entire 8-chapter report in one Write call.** One Write per chapter.

**Phase 4: Assembly & Word Output (MANDATORY — DO NOT SKIP)**

按顺序合并（一 → 二 → 三 → 四 → 五 → 六 → 七 → 八 → DATA SOURCES），call `save_report()` from `generate_report.py` for MD + Word.

> 🛑 **This phase is NOT optional.** You MUST produce both `.md` and `.docx` files.


### Type 5: Policy Research (政策研究)
**Triggers**: "政策", "监管", "法规", "牌照", "regulation", "policy", "compliance"
**Sub-types**:
- **Domestic**: Chinese ministry/local government policies → use template `templates/policy_research_domestic.md`, load `config/policy_sources.json`
- **Overseas**: Foreign regulators (FCA, BaFin, etc.) → use template `templates/policy_research_overseas.md`
**Data sources**: Web search, Tavily (with site: restriction to official domains)
**Read**: `references/type5_policy_research.md`

> **⚠️ API Key 降级路径**：本 Type 的端到端脚本 `run_policy_domestic.py` 内部会调 Gemini 做精筛/摘要，需要 `GEMINI_API_KEY`。
> 如果未配置 key 或脚本失败，改走 Agent 手动流程：用 `collect_search.py` 抓数据 + Tavily `site:` 限定搜索官方源 → Agent 用 Write 工具按模板逐章撰写。

### Type 6: Academic Briefing (学术简报)
**Triggers**: "论文", "paper", "arXiv", "学术", "前沿技术", "academic", "research papers", "学术日报"
**Read**: `references/type6_paper_briefing.md`

**🛑 执行方式：只需跑一条命令（需要 GEMINI_API_KEY）**
```bash
cd "<SKILL_DIR>" && python scripts/run_paper_briefing.py --output "[输出目录]"
```
脚本自动完成：RSS收集 → 关键词匹配 → flash精筛 → pro摘要 → JSON → Word (.docx)
- ❌ **禁止写 inline Python**（筛选/摘要/组装都在脚本里）
- ✅ Agent 只需：运行命令 → 等待 → 报告结果

> **⚠️ API Key 降级路径**：本脚本依赖 `GEMINI_API_KEY`（flash 精筛 + pro 摘要）。
> 如果未配置 key 或脚本失败，改走 Agent 手动流程：
> 1. 用 `collect_rss.py` 或 `collect_arxiv.py` 抓取 RSS/arXiv 论文列表
> 2. Agent 读标题/摘要做关键词匹配和精筛（自己判断价值）
> 3. Agent 用 Write 工具为每篇高价值论文生成 200-400 字中文摘要
> 4. 调 `generate_paper_briefing.py`（纯 Word 生成器，无 LLM）输出 docx

### Type 7: KOL Weekly Digest (KOL科技领袖周报)
**Triggers**: "KOL周报", "大佬推文", "科技领袖观点", "最近大佬说了什么", "tech leader tweets"
**Data sources**: Twitter/X only
**Read**: `references/type7_kol_digest.md`
**Template**: `templates/kol_weekly_digest.md`
**Special**: Load `config/kols.json` for full KOL list, fixed 7-day window

### Type 8: Financial Data & Earnings Analysis (财务数据与业绩分析)

**Sub-type A: Financial Data Extraction (财务数据提取)**

**Triggers**（优先级高于 Type 2 — 有以下任一信号就走 8A，不走 Type 2）：
- "过去N年" / "近N年" / "五年" / "三年" + 财务指标
- "分产品" + "余额" / "收入" / "利润"
- "财务数据" / "财务对比" / "年报数据" / "营收趋势"
- **多家公司名** + 财务指标（如"蚂蚁和微众的收入利润"）
- "SEC" / "10-K" / "20-F" / "年度报告数据"
- 用户只要数据/数字，不要全面研究报告

> **快速判断表**：
> | 用户说 | 分到 |
> |--------|------|
> | "研究一下蚂蚁、微众和360金融过去五年分产品余额" | **Type 8A** |
> | "帮我提取 QFIN 过去三年的分产品收入" | **Type 8A** |
> | "微众银行的年报数据整理一下" | **Type 8A** |
> | "深度研究一下 Circle 这家公司" | Type 2 |
> | "分析一下美团的最新财报" | Type 8B |

**数据源路由**（脚本自动识别，无需硬编码配置）：
- US-listed -> SEC EDGAR (20-F/10-K) -> LLM two-round extraction
- CN-listed -> EastMoney F10 (reuses `collect_financials.py`)
- Non-listed with annual reports (banks) -> Tavily PDF search -> download -> LLM extract
- No public filings -> Web search -> LLM summarize
**Data sources**: SEC EDGAR, EastMoney, PDF search, Web search (auto-routed)
**Read**: `references/type8_financial_data.md`
**Template**: `templates/financial_data_report.md`
**Script**: `scripts/collect_financial_deep.py` (MUST use this script)

**🛑 MANDATORY: Type 8A Execution Workflow**

> 设计原则：**快速获取数据、清晰呈现数字**。报告只有数据表格，零 LLM 叙事分析。

**Step 1: 运行脚本**

从用户输入提取：公司名列表、查询内容、时间范围。然后运行：

```bash
cd "<SKILL_DIR>" && python scripts/collect_financial_deep.py --companies "公司1,公司2" --query "用户的查询内容" --years N --output "[OUTPUT_DIR]/claudeMMDD/"
```

> 脚本自动完成全部流程：公司识别 → 数据源路由（SEC/PDF/Web/东财） → 年报数据提取 → SEC 公司自动追加最近 5 个季度（10-Q/6-K） → 最新年份缺失自动 Web 补充 → JSON 保存 → **纯数据表格 Word 报告生成**（零 LLM 二次加工）。

**Step 2: 检查输出**

1. 确认 `.docx` 和 `extracted_data.json` 已生成
2. 向用户报告：每家公司的数据源类型、覆盖年份范围
3. 如果某家公司完全没有数据，说明原因

**Step 3: 交付**

直接交付文件。不需要在 chat 中重复报告内容。

> ❌ **FORBIDDEN**: 禁止自己手动搜索财务数据再拼报告。
> ❌ **FORBIDDEN**: 禁止在报告中追加 LLM 生成的分析段落。
> ✅ 报告输出 = **数据表格 + 数据来源**，仅此而已。

**Sub-type B: Quarterly Earnings Analysis (季度业绩分析)**
**Triggers**: User asks about **a single company's latest quarterly results**. Key phrases:
- "财报分析", "季度业绩", "earnings", "Q1/Q2/Q3/Q4 results"
- "[公司名] 最新财报", "earnings update", "post-earnings", "业绩会"
- Company name + any quarter/fiscal year reference
**Template**: `templates/earnings_quarterly.md`

**🛑 Type 8B 结构优先级（高于通用股票分析规则）**

季度财报报告的结构按以下优先级执行，低优先级规则不得向高优先级结果擅自增章：

1. 用户在当前任务中的明确要求
2. `templates/earnings_quarterly.md` 的季度财报结构与条件小节
3. 本 Skill 的 Type 8B 工作流
4. 项目或其他 Skill 中的通用股票分析规范

除非用户明确要求，Type 8B **不得自动继承**通用股票分析中的八维度评分、综合评分、买入/持有/卖出建议、12个月目标价或合理价格区间、技术位置、均线分析等内容。市场共识与 Beat/Miss 直接放在“核心 KPI”表内，不另起“市场共识口径核对”；指标定义只在相关指标附近用必要的一两句说明，不另起“口径说明”章节。不得为了显得完整而创造模板没有要求的章节。

**分地区收入是条件小节，不是固定小节。** 只有公司在本季度财报、监管文件或业绩会中明确披露可归属于收入的地区数据时才写。若没有明确披露，整节省略，不写空表、不写“未披露”，也不得用长期资产所在地、数据中心所在地、客户所在地或管理层活动地区代替或推断分地区收入。

**🛑 财报聊天交付的一句话长度硬规则**

- 完成财报后，聊天中的“一句话总结”以 **200 个字符以内（按 Python `len()` 计，含标点和空格）** 为硬上限；这是聊天交付摘要的限制，不影响报告正文。
- 信息保留顺序：核心业绩与增速 → 市场预期差 → 关键业务驱动 → ARR/backlog 等运营指标 → 全年指引与 CapEx 等约束 → 股价反应及原因链。
- 超长时优先删除套话、重复主语、次要口径与可从上下文推出的连接词；不要先删掉解释股价反应的关键数字。
- 交付前必须实际计算字符数，不凭目测。当前校准样例的目标长度为 200 个字符。

**🛑 Executive Summary 与封面硬规则（用户最新裁决）**

1. 封面元信息只保留一行：`**报告期**: FYXXXX QX ｜ YYYY年M月至M月`。禁止再放“数据来源”“报告生成日期”“分析师”等信息；详细来源统一放报告末尾。
2. `财务关键指标` 使用200-300字流畅段落，数字前置、直接给判断，不铺垫行业背景。Markdown 必须直接写 `**▌ 财务关键指标**` 与 `**▌ Transcript 核心叙事**`，Word 原样转换，保证 MD 与 DOCX 可见结构一致。禁止由转换器暗中补 `▌`，也禁止用 `<w:pBdr>`、形状或绘图对象模拟竖线。
3. `Transcript 核心叙事` 保持一个连贯段落，但必须使用 `（1）**信号标签**：具体解读；（2）...；（3）...。` 在段内分出三条主线；禁止写成 bullet list。
4. 三条主线应覆盖管理层最想传达的战略叙事、量化或原话锚点，并在第（3）点纳入值得跟踪的风险或约束；不要重复财务关键指标。
5. **正文零来源行**：正文（含每张表格下方、每条 Takeaway 下、每个列表后）一律不写 `> 来源：`、`> 数据来源：`、`> 注：`，全部集中到文末「数据来源与口径说明」一节，按「逐节来源 / 口径与限定说明 / 主要出处」三块写。口径、限定条件、测算说明同样放文末，不在每节重复。为什么重要：来源与口径块散在每个部分会把正文切成碎片，读者读不到连续的判断，也让同一份材料被反复罗列。
6. 报告末尾「主要出处」必须在 Markdown 中使用 `<div class="report-sources" style="font-size:0.78em; line-height:1.35; color:#888888;">...</div>`，禁止用 `>` blockquote；URL 使用灰色 HTML `<a>`。Word 统一渲染为 7.5pt 灰色小字、单倍行距、段后 0pt，禁止左边框、引用卡片和大字号蓝色 URL。若目标 Markdown 平台会剥离 inline HTML/CSS，必须明确说明平台限制，不能声称纯 Markdown 可以控制颜色和字号。
7. Markdown 的 `---` 只作为结构标记，转 Word 时不得生成形状、横线对象或带边框段落，以避免 Mac Word 出现异常放大的灰色图形。

**🛑🛑🛑 核心原则：脚本先行，三阶段工作流 🛑🛑🛑**

> ❌ **FORBIDDEN**: 禁止不跑脚本直接用搜索数据写报告。脚本是获取官方原文（Transcript + Press Release）的唯一可靠途径。
> ❌ **FORBIDDEN**: 禁止自行判断"最新季度"是什么——脚本内部 `discover_latest_quarter()` 会自动通过 SA API 确定。
> ❌ **FORBIDDEN**: 禁止在脚本运行前开始写报告正文。
> ❌ **FORBIDDEN**: 禁止直接把脚本自动生成的报告（`_Earnings_Update.md/docx`）交付用户——脚本报告因 yfinance TLS 错误、Tavily 报错等原因经常有大量 N/A 和 LLM 提取错误，质量不达标。
> ✅ **FIRST ACTION**: 收到请求后，**立即运行脚本（后台）**，同时并行用搜索收集分析师观点和市场反应。

**🔑 脚本的核心价值 = 下载的原文文件，不是它自动生成的报告**

> 脚本最重要的产出是 `_transcript.txt`（完整电话会原文）和 `_press_release.txt`（IR官网 Press Release）。
> 脚本自动生成的 `_Earnings_Update.md` 仅作参考，不直接交付。Agent 必须自己读原文、结合搜索数据，撰写完整报告。

**📋 三阶段工作流（MANDATORY）**

> **阶段1：脚本获取官方原文（必须先做）**
> - 立即运行 `collect_earnings.py --ticker [TICKER]`（后台）
> - 等待脚本完成，确认 `_transcript.txt` 和 `_press_release.txt` 已生成
>
> **阶段2：并行搜索补充材料（脚本运行期间）**
> - 用 Tavily/搜索工具收集：市场预期（Beat/Miss）、分析师评级/目标价、股价反应、竞品对比、深度分析文章
> - 这些信息脚本拿不到，是报告不可或缺的组成部分
>
> **阶段3：自己读原文 + 撰写完整报告（脚本完成后）**
> - 读 `_press_release.txt` → 自己提取分业务收入、费用明细、KPI 精确数字
> - 读 `_transcript.txt` → 自己提取管理层原话、Q&A 关键问答
> - 结合阶段2的搜索数据
> - 自己撰写完整 8 章报告，**确保所有表格字段填满，不留 N/A**
> - 用 `md_to_word.py` 转换 Word
>
> **案例教训（2026-03-30）**：快手财报分析时跳过脚本直接用搜索写报告，被用户指出不够可信。而脚本自动生成的报告因 yfinance 挂掉有29个 N/A 字段。最终确认最优方案 = 脚本拿原文 + 搜索补充 + 自己写报告。

**🔢 阶段3.5：数字审核 checklist（MANDATORY，写完报告后、交付前）**

> 🛑 **写完报告 ≠ 可以交付。** 在转 Word 并发给用户之前，必须执行下面这套数字核对流程。任何一项 ✗ 必须先修复再交付。

**执行步骤：**

1. **提取所有数字** — 用 grep 把 .md 报告里所有以下模式的数字打印出来：
   ```bash
   grep -oE '(RMB|¥|US\$|\$|USD)[ ]?[0-9][0-9,.]*[ ]?(亿|万亿|千亿|million|billion|M|B)?' {TICKER}_report.md
   grep -oE '[+\-]?[0-9]+(\.[0-9]+)?%' {TICKER}_report.md
   ```
   外加：所有 EPS、毛利率/经营利润率/净利率、市场份额、用户/订单/GMV 等 KPI。

2. **逐项核对来源** — 对每个数字打 ✓/✗，源头按优先级：
   - 财务数字（收入/利润/EPS/现金流/CapEx等） → `_press_release.txt` 第一，`_transcript.txt` 第二
   - 管理层口径数据（指引/分业务增长口径） → `_transcript.txt`
   - 分析师预期/Beat-Miss/目标价 → 阶段2的搜索结果（标注来源URL）
   - 行业/竞品数据 → 阶段2.5补搜结果

3. **重点核对的高风险陷阱**（每次都要扫一遍）：
   - **单位换算**：
     - `million ↔ 亿`：除以100（如 RMB 2,350M = RMB 23.5亿，不是 2,350亿）
     - `billion ↔ 亿`：乘以10（如 RMB 380 billion = RMB 3,800亿，**不是 380亿**）
     - `billion ↔ 千亿`：除以10（如 RMB 380 billion = 3,800亿 = 3.8千亿）
   - **口径混淆**：
     - `consolidated net income` vs `net income attributable to ordinary shareholders` — 这是两个不同数字，别串用
     - `GAAP` vs `Non-GAAP / Adjusted` — adjusted EBITDA 跟 GAAP operating income 不是一回事
     - `reported` vs `like-for-like / ex-divestiture` — 剥离Sun Art/Intime后的 LFL 增速跟报表数不同
     - `YoY` vs `QoQ` — 季度环比和同比的口径要分清
   - **币种**：RMB 与 USD 数字混排时必须显式标注，禁止裸数字
   - **财季归属**：日历Q vs 财年Q（BABA财年3月底结束，FY26 Q4 = 2026年1-3月日历Q1）

4. **输出审核表** — 在内部 scratch 里生成一张表格（不需要给用户看），格式：

   | # | 报告原文 | 期望值 | 来源 | ✓/✗ | 备注 |
   |---|---------|-------|------|----|------|
   | 1 | 总收入 RMB 2,434亿 | RMB 243.4 billion ÷ 10 = 2,434亿 | PR | ✓ | - |
   | 2 | CapEx RMB 380亿 | CFO transcript: RMB 380 billion = 3,800亿 | Transcript | ✗ | **少一个零** |

5. **任何 ✗ 必须修复**，修复后重新生成 .docx，再次执行第1-4步直到全 ✓。
6. **审核完成后**，才能告诉用户"报告已交付"。

**禁止事项：**
- ❌ 不做审核直接交付（即便看上去都对）
- ❌ 只抽样核对部分数字（必须全量）
- ❌ "凭印象觉得对" 当作 ✓ — 必须明确指向原文行/搜索URL

**案例教训（2026-05-14 BABA Q4 FY26）**：报告写"CapEx超出RMB 380亿原计划"，实际 transcript 原文是 "RMB 380 billion" = RMB 3,800亿（3.8 trillion），少写一个零，差 10 倍。如果有此 checklist，grep 出 "RMB 380亿" → 对照 transcript "RMB 380 billion" → 单位换算检查 → 立刻发现。

---

**🎙️ 阶段3.6：发言人归属审核 checklist（MANDATORY，多人业绩会场景）**

> 🛑 **数字对了 ≠ 报告可交付。** 业绩会通常有 CEO/President + CFO 两人，写"管理层核心发言""核心 Q&A""战略进展引用"等章节时，每一条引用都必须按 transcript 实际段号核归属。这一步与 3.5 数字审核并列，缺一不可。

**核心原则（地盘划分）：**
- **定量财务数据 → CFO**：总营收、毛利率、分部收入、CapEx、研发费用、回购金额、季度交付的具体辆数/单数、预算金额、token 占比
- **定性战略叙事 → CEO/President**：多年战略、技术路线、产品对标逻辑、海外潜力定性指引、用户画像分析
- **Q&A 环节"Unknown Executive"出现时**：按上面"定量归 CFO、定性归 CEO"判断，**不要默认全归 CEO/President**

**执行步骤：**

1. **每条引用必须能指回 transcript 段号** — 写报告时每条 "**XXX（职位）**：" 引用，立刻在 transcript 里 grep 一段关键短语验证段号；不能验证的删掉或改成"管理层在业绩会上"的模糊语态

2. **转 Word 前的强制 grep 自检**：
   ```bash
   # 检查 "CFO+人名" 是否对得上（防止"CFO 卢伟冰""CFO 王兴"这类常识错）
   grep -nE "CFO [一-龥]+" {TICKER}_report.md
   # 检查每条 "（CEO/CFO/总裁）" 引用的人名+职位组合
   grep -nE "（(CFO|CEO|总裁|创始人|合伙人)" {TICKER}_report.md
   # 抽查 3 条引用 → 去 transcript 里 grep 关键短语 → 段号必须能对上
   ```

3. **特别核校点**：
   - **PR 文档里跨段数据不要错配**：press release 一个段落里的数据（如 EV 销售中心 X 家覆盖 Y 城），不要搬到另一个业务段（如 AIoT 海外）
   - **"管理层在业绩会上表示"vs 具体人名**：不确定归属时用模糊语态，不要硬安人头
   - **transcript 里 "Unknown Executive" / 含糊 speaker 字段**：必须按"地盘划分"判断，不能默认全归 CEO

**红线：**
- ❌ "听起来像 CEO 会说的"就归 CEO — 必须看 transcript 段号
- ❌ 把 CFO 头衔挂到非 CFO 身上（如把"集团总裁"标成"CFO"）
- ❌ 引用 "第 X 段" 写错段号 — 写完每条立刻 grep 验证
- ✅ 归属错 = 报告作废，比格式错严重得多 — **慢一点没关系，但不能编**

**案例教训（2026-05-27 小米 Q1 2026）**：报告里把 Alain Lam（CFO 林世伟）讲的 11 处发言（财务回顾、EV 亏损拆解、AI 预算、回购计划、Q&A 多个回答）全部错挂在卢伟冰名下；4 处直接写"CFO 卢伟冰"（卢伟冰是合伙人/总裁，不是 CFO）；还把 SimplyWall.st PR 里 EV 销售网络"490 centers / 143 cities"错配到 AIoT 海外段。两轮指正才修完。如果有此 checklist，第一轮 grep "CFO 卢伟冰" 就会跳出 4 条红线，避免错误流出。

详见 memory：`reference_xiaomi_lu_weibing_title.md`、`feedback_earnings_report_speaker_attribution.md`

---

**🎙️ 阶段3.7：Q&A完整性审核 checklist（MANDATORY，有完整Transcript时）**

> 🛑 **“核心Q&A”默认指完整覆盖，不是精选3问。** 只要取得完整Transcript，报告必须覆盖Q&A环节中每一段分析师提问与追问；不得因为篇幅、模板示例数量或主观判断而合并、删减。只有用户当次明确要求“精选问答”“只保留最重要问题”时才允许精简。

**覆盖口径：**
- 按Transcript实际顺序逐段编号 `##### Q1` 至 `##### QN`。同一机构或分析师连续提出两个独立问题时，分别编号；不得合并成一个宽泛问题。
- 每个Q至少保留：分析师机构、问题摘要、实际回答人、回答要点、信号解读。可以压缩措辞，但不能遗漏问题、追问、关键限定或管理层拒答。
- Operator提示、致谢和无实质内容的串场不计入Q；分析师的澄清、确认时间表、确认倍数等短追问仍计入Q。
- 若Transcript不完整或缺少Q&A，必须明确说明来源边界，禁止声称“问答很少”或“已完整覆盖”。

**交付前强制核对：**
1. 先从Transcript列出全部分析师发言段落，记录机构、分析师、段号及问题数，得到 `N_transcript`。
2. 统计报告中的Q标题：`grep -cE '^##### Q[0-9]+[：:]' {TICKER}_report.md`，得到 `N_report`。
3. 必须满足 `N_report = N_transcript`，并逐项核对顺序、机构、回答人和数字。数量不等或存在合并遗漏时，报告不得转Word、不得交付。

**红线：**
- ❌ 模板只示例3问，就只写3问。
- ❌ 把同一机构的多个独立问题合并成一问。
- ❌ 以“篇幅控制”“核心问题”为理由擅自删除追问。
- ❌ 原文有完整Q&A，却告诉用户“业绩会问答本来就少”。

**案例教训（2026-08-13 Cerebras FY26Q2）**：完整Transcript有6家机构、13段分析师提问与追问，初稿却只保留3组精选问答，造成“原会问答很少”的错误印象。修复后按原顺序恢复13组。为什么重要：Q&A是分析师现场检验指引、合同、产能和竞争假设的主要证据，擅自精简会系统性丢失风险信号。

---

**完整工作流（3 步，按顺序执行）**

**Step 1: 运行脚本（MANDATORY FIRST ACTION）**

```bash
cd "<SKILL_DIR>" && python scripts/collect_earnings.py --ticker [TICKER] --output "[OUTPUT_DIR]/claudeMMDD/"
```

> ⚠️ `claudeMMDD` 替换为当天日期（如 `claude0319`）。

脚本内部会自动完成：
- **Step 0**: Quarter Discovery — 通过 SA API 自动判断最新季度（如 Q4 2025）
- **Step 1**: 获取 SA Transcript — 仅匹配最新季度，不会拿旧季度凑数
- **Step 2**: LLM 分析 Transcript
- **Step 3**: 下载 IR 官网 PDF + yfinance 数据
- **Step 4**: 生成完整 .md + .docx 报告

**预计耗时**: 5-7 分钟。**必须等脚本完成**。

**Step 2: 检查脚本输出 — Transcript 是否获取成功？**

脚本运行完检查日志，重点看这一行：
- ✅ `✓ Found transcript matching target Q4 2025` → Transcript 获取成功，直接进 Step 3
- ⚠️ `⚠ No transcript for Q4 2025 on SA yet` → Transcript 尚未上线，执行以下流程：

**当 Transcript 缺失时的处理流程**：
1. **先问用户**：「SA 上 [Q4 2025] 的 Transcript 尚未上线。您手头有业绩会纪要文件吗？如有请提供文件路径，我将用 `--transcript-file` 参数重新运行脚本。」
2. **如果用户提供了文件**：重新运行脚本：
```bash
python scripts/collect_earnings.py --ticker [TICKER] --transcript-file "用户提供的文件路径" --output "[OUTPUT_DIR]/claudeMMDD/"
```
3. **如果用户没有文件或不想提供**：脚本内置的 Tavily fallback 已自动搜索过。报告会基于 IR 官网 PDF 数据生成，第五章（管理层讨论）标注「Transcript 暂未公开，本章内容基于 IR 新闻稿」。

> 🚨 **关键**：无论什么情况，**禁止自己用 Tavily/Google 手动搜索财报数据来写报告**。所有数据获取都通过脚本完成。脚本的 IR scraper 会从公司官网获取最新 PDF（一定是最新季度的），这是最权威的数据源。

**Step 3: 报告已由脚本自动生成 — 强制执行数据完整性检查**

脚本输出目录中已有 `{TICKER}_report.md` 和 `{TICKER}_report.docx`。

**读取报告后，必须检查以下字段是否仍为"未披露"并补充：**

| 检查字段 | 补充方式 |
|---------|---------|
| QoQ 变化（营收/利润/EPS） | 脚本已尝试获取上季数据；若仍缺失，搜索上季度财报手动计算 |
| 市场预期 / Beat/Miss | 脚本已注入 yfinance 共识；若仍缺失，运行 `yf.Ticker(ticker).earnings_history` |
| 下季度/下财年分析师预期 | 运行 `yf.Ticker(ticker).earnings_estimate` 补充 |
| 经营现金流 | 搜索 `"{TICKER} Q{N} operating cash flow"` |

> ⚠️ 区分两类"未披露"：
> - **公司选择性不披露**（如 PDD 的 DAU/MAU、ARPU）→ 标注 **"[公司名]长期不公开此指标"**，不需要搜索
> - **数据存在但脚本未采集到** → 必须补充搜索

补充完成后，读取 `.md` 报告呈现给用户。不要重写报告的财务数据部分——脚本已从官方源提取。

---

**Phase 2: 逐章判断数据 → 不够就搜 → 够了才写**

> 🛑 核心原则：**先判断，再搜索，最后写。没有数据就不要写！**

**Step 2.0: 读取脚本保存的数据文件（官方原文优先！）**

> 🛑 **核心原则**: `_press_release.txt` 和 `_transcript.txt` 是**最高质量的官方原文**。
> `_extracted_data.json` 可能提取不完整（LLM 提取会丢数据），所以 **CC 必须自己读原文找数据**。

**必须读的文件（按优先级）：**
1. 📄 `{TICKER}_press_release.txt` — **PR 原文（最重要！）** 分业务收入、费用、KPI 都在这里
2. 📄 `{TICKER}_transcript.txt` — **电话会原文（第二重要！）** 管理层原话和 Q&A
3. 📊 `{TICKER}_extracted_data.json` — LLM 自动提取的结构化数据（**仅作参考**，可能不完整）
4. 📊 `{TICKER}_data.json` — 合并后数据

**CC 工作流**: 读原文 → 自己从原文中提取每章需要的数据 → 数据不够再搜网上

**Step 2.1-2.8: 逐章判断 + 按需搜索 + 写作**

对每一章执行：
```
① 判断: 该章节需要哪些数据？已有数据够不够？
② 搜索: 不够 → 针对性搜索（见下表）
   够了 → 跳过搜索
③ 写作: 数据就绪 → 该章节单独一次 LLM 生成
```

| 章节 | 必要数据 | 判断标准（够=有数字） | 不够时搜什么 |
|------|---------|-------------------|------------|
| 一 KPI | 营收/利润/EPS | extracted_data 有 revenue + net_income | `"[Company] Q[X] earnings beat miss consensus"` |
| 二 Thesis | 综合判断 | 有至少 3 个核心指标 | 一般不需要额外搜 |
| 三 收入 | **分业务收入** | segments 数量 ≥ 2 | `"[Company] revenue by segment breakdown Q[X]"` |
| 四 盈利 | 利润率 + 费用 | margins 有 gross + expenses 非空 | `"[Company] operating expenses R&D SG&A Q[X]"` |
| **五 战略** | **Transcript** | transcript.txt 存在且 > 5000 chars | `"[Company] earnings call transcript Q[X]"` |
| 六 运营 | DAU/MAU/ARPU | kpis 数量 ≥ 2 | `"[Company] DAU MAU ARPU user metrics Q[X]"` |
| 七 前瞻 | Guidance | guidance 非空 | `"[Company] guidance outlook FY[YYYY]"` |
| 八 估值 | P/E P/S | yfinance 或 web 有估值 | `"[Company] valuation PE PS ratio peers"` |

> **每个章节单独一次 LLM 调用**。NEVER 把 8 个章节塞进一次 LLM 调用。
> **如果某章数据仍不足**：继续执行 Rule 3A 的定向验证；若发行人确实没有提供该维度，改写为有来源范围、有替代指标、有分析边界的具体发现，绝不使用“该数据未公开获取”之类占位句，也绝不伪造。

---

**Phase 3: Assembly & Word Output**

> ⚠️ `md_to_word.py` 在 bash 中可能超时。推荐以下备选方案：

**方案 A（推荐）：直接用 Python 代码转换**
```python
import subprocess
result = subprocess.run(
    ["python", "scripts/md_to_word.py", "--input", "report.md", "--output", "report.docx"],
    capture_output=True, text=True, timeout=300
)
```

**方案 B：手动使用 python-docx 生成**
如果 md_to_word.py 不可用，Agent 可以直接用 python-docx 代码生成 Word。参考本文件末尾的"Word 文档格式规范"。

**方案 C：只输出 MD**
如果 Word 转换反复失败，先交付 MD 报告，告知用户后续手动转换。

> **Key**: Agent flexibility means you can adapt search queries per company. Cloud companies need GPU/AI metrics; e-commerce needs GMV/take-rate; social media needs DAU/ARPU. The template's Section 5 (战略专项) is intentionally flexible for this.

### Type 9: LLM Leaderboard Analysis (大模型榜单分析)
**Triggers**: "排行榜", "榜单", "模型对比", "Arena", "Leaderboard", "AI模型排名", "哪个模型最强"
**Data sources**: LMArena (arena.ai), ArtificialAnalysis.ai, SuperCLUE (superclueai.com)
**Read**: `references/type9_leaderboard.md`
**Template**: `templates/leaderboard_analysis.md`
**Script**: `scripts/run_leaderboard.py` (MUST use this script)
**Special**: Multi-source cross-platform comparison with 8-dimension analysis framework

> **⚠️ API Key 降级路径**：本 Type 的 `run_leaderboard.py` 内部调 `analyze_leaderboard.py` 做 6 个文字段（宏观格局/核心洞察/赛道分析/技术壁垒/机会筛选/结论）的 Gemini narrative 生成，需要 `GEMINI_API_KEY`。
> 如果未配置 key 或脚本失败：
> 1. 数据采集和图表部分（`collect_leaderboard.py` + `charts_leaderboard.py`）仍可正常运行（不依赖 LLM）
> 2. 6 个文字段改由 Agent 用 Write 工具按 `templates/leaderboard_analysis.md` 模板撰写
> 3. 最后调 `report_leaderboard.py`（纯 Word 生成器）输出 docx

---

### NAS Knowledge Base Search (内部资料搜索)

> **独立工具** — 不属于任何 Type，用户明确要求时单独调用。

**Triggers**: "搜搜NAS", "内部资料", "NAS里有没有", "搜一下存储", "查查内部文档"
**Script**: `scripts/collect_nas.py`
**NAS Path**: 通过环境变量 `NAS_PATH` 指定（默认 `~/NAS/wechat_info_diary2`，QNAP NAS 挂载点）
**Index**: `~/nas_search_index/` (本地 whoosh 全文索引，秒级搜索)

**Agent 工作流：**

```
用户: "帮我搜搜NAS里有没有关于DeepSeek的资料"
  ↓
Step 1: python collect_nas.py --keyword "DeepSeek"
  → 返回匹配文件列表 + 预览片段
  ↓
Step 2: 告诉用户找到了什么，询问是否需要读取/下载/总结
  ↓
Step 3 (按需): python collect_nas.py --read "[文件路径]"
  → 读取完整内容 → LLM 总结
```

**索引管理：**
```bash
# 首次建索引（或新增大量文件后）
python collect_nas.py --build-index

# 强制全量重建
python collect_nas.py --force-rebuild

# 搜索自动用索引（瞬时），无索引则暴力扫描（慢）
python collect_nas.py --keyword "AI" --after 20260301
```

---

## Universal Execution Pipeline

After classifying intent, execute these 8 steps:

### Step 1: Route & Load
- Classify research type (above decision tree)
- Read the matching reference guide from `references/`
- Read the matching template from `templates/` (MUST read fresh every time)

### Step 2: Template-Driven Search Planning
- Parse the template to identify all `[placeholder]` fields
- For each placeholder that needs external data, generate targeted search queries
- Search queries should be in English for maximum coverage; report output in Chinese
- Example: If template has `[当前全球市场规模]`, generate query: `"[industry name] global market size 2025 2026 billion"`

### Step 3: Data Collection
You may use any combination of tools for web data (Tavily, web search, etc.).

**⚠️ For Type 2 (Company Research) with listed companies, you MUST call the financial data script:**
```bash
python scripts/collect_financials.py --ticker 300418 --output data/financial_data.json
# Or use company name (auto-resolves to ticker):
python scripts/collect_financials.py --company "昆仑万维" --output data/financial_data.json
```
This script guarantees: auto stock-type routing (A-stock/US/HK) → structured financial data (income statement, financial indicators, market data) in **seconds**.
- A-stock: akshare (company info) + Sina/Tencent (market data) + EastMoney F10 (financials)
- US/HK: yfinance (all-in-one)
- Every data source has independent try/except — **pipeline never crashes** even if individual APIs fail.
**DO NOT skip this step for listed companies** — web search alone cannot provide precise financial figures.

**⚠️ For arXiv/technical research, you MUST call the fixed pipeline script:**
```bash
python scripts/run_arxiv_pipeline.py --topic "[research topic]" --output data/arxiv_results.json
```
This script guarantees: LLM keyword generation → arXiv search → PDF download → full text extraction.
**DO NOT call `search_arxiv()` directly** — it skips PDF download and full text extraction.

Other data collection scripts:
- `collect_financial_deep.py` — Multi-company financial data extraction (Type 8, SEC/PDF/Web)
- `collect_financials.py` — Structured financial data for listed companies (Type 2)
- `collect_search.py` — Tavily search + web search (all types)
- `collect_twitter.py` — Twitter/X KOL collection (Type 4, 7)
- `collect_substack.py` — Substack article search (Type 4)
- `collect_rss.py` — Blog RSS feeds (Type 6)

**🔄 搜索工具 Fallback 策略（Tavily 不可用时）**

**场景 A：用户未配置 TAVILY_API_KEY**

> 如果 `.env` 中没有 `TAVILY_API_KEY`，Agent **不应报错或中断**，而应直接使用原生工具完成所有搜索和全文提取：
> - **搜索**: 使用 Agent 环境中的 `search_web` / `web_search` 等 MCP 搜索工具
> - **全文提取**: 使用 `read_url_content` 工具直接读取搜索结果的 URL
> - **数据质量几乎等效**，报告不应因此降质

**场景 B：Tavily 配额用完**

`collect_search.py` 支持多 API key 自动轮换（429/402/432 自动切换备用 key）。当所有 key 均耗尽时，脚本会抛出 `TavilyQuotaExhausted` 异常并明确提示。

**两种场景下 Agent 的行为完全一致——无缝切换到原生工具：**

1. **搜索替代**: 改用 Agent 环境中的 `search_web` / `web_search` 等 MCP 搜索工具
2. **全文提取替代**: 改用 `read_url_content` 工具直接读取已知 URL 的页面内容
3. **继续正常写作**: 用替代工具获取的数据质量与 Tavily 基本等效，报告不应因此降质

**⚠️ 替代搜索工具的质量保障规则（MUST FOLLOW）**

替代搜索工具（Google CSE 等）的语义理解能力远弱于 Tavily，容易返回大量不相关结果。Agent 必须执行以下质量保障措施：

1. **Query 拆分**: 长 query 在替代工具上效果极差，必须拆成多个短 query：
   - ❌ `"projector robot with projection capabilities consumer products 2024 2025"`
   - ✅ `"robot projector"` + `"投影机器人 产品"` + `"projection robot consumer 2025"`
2. **结果过滤**: 拿到搜索结果后，必须先扫一遍标题和 snippet，**丢弃明显不相关的结果**（如标题中不含任何目标关键词的学校报告、课程目录、无关 App 等）
3. **URL 优先策略**: 如果已知目标产品/公司的官网 URL，优先用 `read_url_content` 直接读取，而非搜索
4. **中英文双搜**: 中文产品用中文 query 搜效果通常更好，英文产品用英文 query

### Step 4: Full-Text Reading (Critical!)
For articles/papers found in Step 3:
- Use Tavily extract to get full text of web articles/Substack posts
- arXiv papers: `run_arxiv_pipeline.py` already handles PDF download + text extraction
- **Agent 自己读全文做结构化提取**（不再 feed 给 Gemini）
- **NEVER write report content based on search snippets alone**

### Step 5: Data Normalization
Standardize collected data into uniform fields per type (defined in each reference guide).

### Step 6: Quality Check
- Verify data sources are authoritative
- For numbers/statistics: do not use a fixed retry count as permission to stop. Follow Rule 3A until you find an authoritative fact, compute a derivable value, choose a decision-useful substitute, or establish a concrete disclosure boundary.
- For policy documents: MUST find original text or authoritative source before citing
- **ABSOLUTELY NO FABRICATION** of data, quotes, case studies, or sources
- **风格门禁（Rule 11）**：`python3 scripts/precheck_style.py report.md`，FAIL 项必须清零。财报报告不跑本脚本，改用 `earnings-precheck/check_report.py`

### Step 7: Report Generation

**⚠️ Type 1-4 报告由 Agent 用 Write 工具逐章生成（不再调脚本）：**

每章独立一次 Write，写入 `chapter_XX.md`，最后拼接为完整报告。这种方式保证：
- 逐章生成（一章一次 Write，避免 token 预算共享导致内容被压缩）
- **每章 Write 前先读 `references/writing_rules.md`**（唯一真源，见 Rule 6），写完回头逐条自查
- Agent 严格遵守反编造规则（缺数据就执行 Rule 3A，写具体调查结论、替代指标或披露边界，绝不编造或留裸占位词）
- 每个数据点就地标注来源，URL 清单进 `{报告名}_sources.md` 底稿
- 缺失数据如实标注，不留 placeholder

⛔ **DO NOT generate reports by calling `run_report_gen.py` / `llm_client.py` / 临时 Python 脚本调 LLM API** —— Type 1-4 全部走 Agent 撰写。

**例外**：Type 5/6/9/10 仍可使用其专用端到端脚本（如 `run_paper_briefing.py`、`run_leaderboard.py` 等），脚本内部会调 LLM。如果未配置 GEMINI_API_KEY，走 Agent 手动流程。

### Step 8: MD → Word Conversion
拼接所有章节后，调用 `save_report()` 或 `md_to_word.py` 转换为 Word：

```bash
python scripts/md_to_word.py report.md --output report.docx
```
或：
```python
from generate_report import save_report
save_report(md_content=report_text, topic="Topic_Name")
```

## Type 10: 热点速评（Hot Take）

**Triggers**: User asks about opinions on a **breaking news event or hot topic**. Key phrases:
- "热点速评", "事件分析", "各方观点", "hot take", "舆论分析"
- "[事件名] 怎么看", "市场怎么看 [事件]", "各方反应"
**Template**: `templates/hot_take.md`

> **⚠️ API Key 降级路径**：本 Type 的 `collect_hot_take.py` 内部调 Gemini 做搜索关键词生成 + 观点提取 + 综合分析，需要 `GEMINI_API_KEY`。
> 如果未配置 key 或脚本失败，改走 Agent 手动流程：
> 1. Agent 自己生成中英文搜索关键词（5 组）
> 2. 用 web search 搜 Twitter/X 热门推文 + 新闻/博客
> 3. Agent 用 Write 工具按 `templates/hot_take.md` 模板撰写事件概要、各方观点、综合观察
> 4. 目标仍为 5 分钟内出结果

**🛑 核心原则：脚本驱动，短平快**

> ✅ **FIRST ACTION**: 收到请求后，立即运行 `collect_hot_take.py`，不做任何手动搜索。
> ⏱️ 目标 5 分钟内出结果。

**运行命令：**
```bash
cd "<SKILL_DIR>" && python scripts/collect_hot_take.py --topic "[事件关键词]" --output "[OUTPUT_DIR]/claudeMMDD/"
```

可选参数：
- `--max-tweets 20` — Twitter 条数上限（默认 20）
- `--max-web 15` — Web 结果上限（默认 15）

脚本自动完成：
1. LLM 生成中英文搜索关键词（5 组）
2. Twitter 关键词搜索 Top 推文（按互动量排序）
3. Tavily Web 搜索新闻/博客
4. LLM 提取观点 + 生成事件概要 + 综合观察
5. 输出 Markdown + Word

**脚本完成后**：读取 `.md` 报告呈现给用户。

### Type 11: Multi-Vendor Horizontal Insights (多主体横向洞见)
**Triggers**: "横向对比", "多主体", "几家公司的客户", "客户采用", "谁在买", "为什么选它", "multi-vendor", "cross-vendor", "客户案例对比"
**Template**: `templates/multi_vendor_insights.md`
**Read**: `references/type11_multi_vendor_insights.md`

> **与相邻类型的边界**：Type 3 行业研究研究行业本身（市场/竞争/趋势/风险）；Type 8A 只做财务数字提取；本类型以"客户采用证据"为原料，产出"谁在买、谁拍板、为什么选、价值如何"的横向洞见，适合研究 N 家厂商/平台及其具名客户的季度/年度对比。

**工作流（Agent 逐章撰写，每章一次 Write）：**

**Phase 1: 确定主体与期间**
1. 确定主体名单（N 家厂商/平台）与覆盖期间（如 FY2026 Q2）
2. 读取 `references/type11_multi_vendor_insights.md` 获取采集与写作规范

**Phase 2: 数据收集**
1. 每个主体：财报/新闻稿/客户案例页面/业绩会逐字稿
2. 汇总具名客户案例（客户名 + 工作流 + 规模 + 状态标签）
3. 决策者信息（谁拍板：创始人/CTO/业务负责人/一线）
4. 选择标准信息（比较过谁 / 排除谁 / 为什么选它）
5. 量化结果（逐条标口径：厂商案例/客户确认/合并口径/匿名）
6. 财务数据（收入/增速/RPO/集中度/毛利）

**Phase 3: 逐章撰写**
按模板顺序每章一次 Write（摘要最后写，综合各章）：
1. 摘要（3-6 条可独立验证洞见，每条 = 数据 + 判断 + 口径）
2. 为什么买、为什么选它（案例总表 / 决策者 / 选择标准三表）
3. 签约后创造了什么价值（已实现 vs 目标预测分离，遵循 Rule 9）
4. 收入贡献（财务对照 / 集中度 / 跨主体客户配置）

**Phase 4: 拼接 + Word 输出**
按模板顺序合并 → `save_report()` 输出 MD + Word。

---

## Quality Red Lines

1. **ZERO Fabrication (最高优先级)**: 绝对禁止编造任何数据、引用、公司名、案例、实验结果。商业数据和技术数据同等要求。
2. **Mandatory Source Citation**: 报告中每一个数据点、观点、引用都必须标注来源：
   - 商业数据：标注来源URL或机构名（如 "来源: Fortune Business Insights"）
   - 论文数据：标注论文标题和具体 Table/Figure（如 "来源: MetaWorld-X, Table 2"）
   - 推文观点：标注@用户名和推文链接
3. **No Placeholder Rule**: 对模板或用户要求考察的字段，搜索失败不是结论。必须按 Rule 3A 回到官方原文、补查相邻期间和权威来源、计算可推导值或改用有决策价值的替代指标。最终报告禁止用“未核实 / 不适用 / 未找到 / 未取得 / 未公开 / 未披露 / 无法核实 / N/A”作为裸占位；发行人确实没有提供时，写清已核查材料、相邻披露和分析边界，或删除不相关字段，绝不可推测填充。
4. **Full-Text Before Analysis**: arXiv论文必须下载PDF提取全文后再分析，禁止仅凭摘要推断实验结果
5. **Policy Originals**: Policy research MUST locate original government documents, not just news reports
6. **Overseas Data**: First identify the authoritative source (which regulator/agency), THEN search that source
7. **Full-Text Reading**: All opinions/quotes must come from LLM reading the full article, not snippets

## Per-Type Quick Reference

| Type | Reference Guide | Template(s) | Data Sources | Special Config |
|------|----------------|-------------|--------------|----------------|
| 1. Product | `references/type1_product_research.md` | `product_research_{hardware,software,service}.md` | Web, Tavily | — |
| 2. Company | `references/type2_company_research.md` | `company_research_{tech,finance}.md`, `customer_case_study.md` | Web, Tavily | — |
| 3. Industry | `references/type3_industry_research.md` | `industry_research_{commercial,technical,retail}.md` | Web, Tavily, arXiv | — |
| 4. Trend | `references/type4_trend_analysis.md` | `trend_analysis.md` | Web, Tavily, X, Substack | `config/kols.json` |
| 5. Policy | `references/type5_policy_research.md` | `policy_research_{domestic,overseas}.md` | Web, Tavily (site:) | `config/policy_sources.json` |
| 6. Academic | `references/type6_paper_briefing.md` | `paper_briefing.md` | arXiv RSS, Blog RSS | `config/blog_feeds.json` |
| 7. KOL Digest | `references/type7_kol_digest.md` | `kol_weekly_digest.md` | Twitter/X | `config/kols.json` |
| 8A. Financial Data | `references/type8_financial_data.md` | `financial_data_report.md` | SEC, EastMoney, PDF | `collect_financial_deep.py` |
| 8B. Earnings | `references/type8_financial_data.md` | `earnings_quarterly.md` | Transcript, Press, SEC | `collect_earnings.py` (data) |
| 9. Leaderboard | `references/type9_leaderboard.md` | `leaderboard_analysis.md` | LMArena, ArtificialAnalysis | `run_leaderboard.py` |
| 10. Hot Take | — | `hot_take.md` | Twitter/X, Tavily Web | `collect_hot_take.py` |
| 11. Multi-Vendor | `references/type11_multi_vendor_insights.md` | `multi_vendor_insights.md` | Web, Tavily, 财报/逐字稿 | — |

## Output

All reports are saved to user's workspace directory (`[OUTPUT_DIR]/claudeMMDD/`):
- `{topic}_report.md` — Markdown version
- `{topic}_report.docx` — Word version (auto-converted)

### 🚨 强制使用标准化转换脚本

生成 Word 文档时，**必须**使用标准化脚本：

```bash
python scripts/md_to_word.py --input {topic}_report.md --output {topic}_report.docx
```

**禁止**手动用 python-docx 生成 Word，必须调用 `md_to_word.py` 以确保：
- ✅ 字体统一：宋体 + Arial
- ✅ Markdown 符号自动清理
- ✅ 表格样式统一

### Word 文档格式规范（强制执行）

生成 Word 文档时 **必须严格遵循** 以下规范：

#### 字体规范
| 内容类型 | 中文字体 | 英文/数字字体 | 字号 |
|----------|----------|---------------|------|
| 正文 | 宋体 (SimSun) | Arial | 11pt |
| 标题1 | 宋体 (SimSun) | Arial | 16pt 加粗 |
| 标题2 | 宋体 (SimSun) | Arial | 14pt 加粗 |
| 标题3 | 宋体 (SimSun) | Arial | 12pt 加粗 |
| 表格表头 | 宋体 (SimSun) | Arial | `report` 10pt 加粗深灰字 / `user-research` 11pt 加粗黑字 |
| 表格内容 | 宋体 (SimSun) | Arial | `report` 10pt / `user-research` 11pt |

#### python-docx 字体设置代码
```python
from docx.oxml.ns import qn

# 正文默认字体
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'  # 英文字体
font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')  # 中文字体

# 每个Run都要设置
run.font.name = 'Arial'
run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
```

#### Markdown 符号清理
在转换 Word 前 **必须清理** 以下 Markdown 语法符号：
- `**粗体**` → 转为 Word 真正的粗体格式，删除 `**` 符号
- `*斜体*` → 转为 Word 斜体格式，删除 `*` 符号
- `` `代码` `` → 删除反引号，可保留为等宽字体
- `[链接文字](URL)` → 保留文字，可添加超链接
- `<br>` → 替换为换行符 `\n`

#### 表格样式
朴素线表，由 `md_to_word.py --table-style` 控制，两套预设（不传参 = `report`）：

- **`report`（默认，投资/行业/13F 研究报告）**：表头底纹 `#F2F2F2`、表头字 `#34495E` 加粗，表体无底色；横线 `#D9D9D9` 0.5pt，无竖线。参数取自 `13F管理人持仓变动与投资动因追踪_v5.docx` 实测。
- **`user-research`（用户研究报告）**：表头无底纹、黑字加粗；表头下与表底 1.5pt 黑线、行间 0.5pt 黑线，无顶线、无竖线。参数取自 `Grok_Bot_社媒使用研究.docx` 实测。

```bash
python3 scripts/md_to_word.py report.md --output report.docx                    # 研究报告（默认）
python3 scripts/md_to_word.py report.md --output report.docx -t user-research   # 用户研究报告
```

- ❌ 禁止深蓝表头（`#1B3A5C`）、白色表头文字、隔行底色（斑马纹）、四边全框
- ❌ 禁止自动给涨跌数字上红绿色
- 数字和短字段居中或右对齐，叙述字段左对齐，首列左对齐
- 表格列宽保持 autofit，方便在 Word 里手动拖拽
- 所有表格区块必须保持统一列顺序和表头对齐；能从其他表格引用的数字优先使用公式或保留来源字段，确保读者可以回溯。

#### 禁止事项
- ❌ 禁止在 Word 中保留任何 Markdown 语法符号（`**`、`*`、`` ` ``、`[]()`）
- ❌ 禁止使用 Microsoft YaHei（微软雅黑）作为正文字体
- ❌ 禁止表格单元格内出现 `<br>` 标签

## Python Dependencies

安装命令统一使用 `python -m pip install <package>`

| 包名 | 用途 | 使用脚本 | 必需性 |
|------|------|---------|---------|
| `python-docx` | Word 报告生成 | `generate_report.py`, `collect_earnings.py` | 必需 |
| `requests` | HTTP 请求 | 多个脚本 | 必需 |
| `beautifulsoup4` | HTML 解析 | `collect_earnings.py`, `collect_financial_deep.py` | 必需 |
| `pdfplumber` | PDF 文本提取 | `collect_financial_deep.py`, `collect_nas.py` | 必需 |
| `PyPDF2` | PDF 文本提取 (备选) | `collect_nas.py` (fallback) | 可选 |
| `akshare` | A股财务数据 | `collect_financials.py` | 必需（A股研究） |
| `yfinance` | 美股/港股数据 | `collect_financials.py`, `collect_earnings.py` | 必需（美股研究） |
| `whoosh` | NAS 全文搜索索引 | `collect_nas.py` | 可选（NAS 搜索） |
| `tavily-python` | Tavily 搜索/提取 API | `collect_search.py` | 必需（搜索） |
| `feedparser` | RSS 解析 | `run_arxiv_pipeline.py` | 必需（Type 6） |
| `google-genai` | Gemini LLM API | `llm_client.py`（Type 5/6/9/10 端到端脚本用） | **可选**（仅 Type 5/6/9/10 需要） |
| `matplotlib` | 图表生成 | 报告图表 | 可选 |
| `pandas` | 数据处理 | 财务数据分析 | 可选 |
