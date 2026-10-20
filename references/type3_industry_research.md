# Type 3: Industry Research Pipeline

> **行文风格**：通用铁律见 `references/writing_rules.md`——每一章写之前必读，写完逐条自查；交付前跑 `python3 scripts/precheck_style.py report.md`（FAIL 项清零）。
> 来源就地标注，完整 URL 清单写进同目录底稿 `{报告名}_sources.md`，交付稿不设文末来源章节。

Two-part industry research: Commercial (always) + Technical (when user mentions technical routes/architecture/papers).

## Determining Scope

| Scope | When | Templates |
|-------|------|-----------|
| **Commercial Only** | Consumer/traditional industries (smart glasses, fintech, retail) | `industry_research_commercial.md` |
| **Commercial + Technical** | User mentions: 技术路线, 架构, 论文, algorithm, technical comparison | Both `industry_research_commercial.md` AND `industry_research_technical.md` |
| **Retail / Channel Format (渠道业态)** | 用户研究零售/消费渠道业态（量贩零食、新鲜零食、硬折扣、仓储会员店、社区团购等），核心是"业态升级/多业态对比/UE 模型/存量分流" | `industry_research_retail.md` |

## Part 1: Commercial Research Pipeline

### Search Keyword Generation (4 Major Sections)

**Section 1 — Market Opportunity:**
- `"[industry]" market size 2024 2025 forecast billion`
- `"[industry]" CAGR growth rate market forecast [target year]`
- `"[industry]" growth drivers demand supply trend`
- `"[industry]" value chain supply chain BOM cost breakdown`
- `"[industry]" barriers to entry capital technology patent`

**Section 2 — Competitive Landscape:**
- `"[industry]" market share top companies players leading`
- `"[company1]" vs "[company2]" comparison revenue product`
- `"[industry]" new entrants startup funding 2024 2025`
- `"[industry]" substitute products alternatives threat`
- `"[industry]" success factors competitive advantage`

**Section 3 — Development Trends:**
- `"[industry]" future trends forecast prediction [year]`
- `"[industry]" technology roadmap evolution direction`
- `"[industry]" beneficiary companies opportunities`

**Section 4 — Risk Factors:**
- `"[industry]" risks challenges regulatory policy threat`

### BOM Cost Analysis (Special)
The template includes a BOM cost waterfall comparison for two products. Search queries:
- `"[product name]" teardown BOM cost component breakdown`
- `"[product name]" bill of materials cost analysis iFixit`
- `"[industry]" manufacturing cost margin analysis supply chain`

### Data Sources
- `collect_search.py`: Tavily search with advanced depth
- `collect_search.py`: Tavily extract for detailed report pages

---

## Part 2: Technical Research Pipeline

### Step 1: arXiv Paper Search

Generate English search queries with boolean operators:
```
"[tech area]" AND ("[approach 1]" OR "[approach 2]" OR "[approach 3]")
```

Example:
```
"embodied intelligence" AND ("policy learning" OR "VLA" OR "world model" OR "modular")
```

### Step 2: Download & Extract

Use `collect_arxiv.py`:
```python
from collect_arxiv import fetch_and_analyze_papers
papers = fetch_and_analyze_papers(
    query='"embodied AI" AND ("VLA" OR "world model")',
    output_dir="./papers",
    max_results=5,
    sort_by="relevance"
)
```

### Step 3: Agent Deep Analysis

For each paper with full text, **Agent 自己读全文做结构化分析**（不要调 `llm_client.analyze_paper()`）。提取要点：
- Core problem & motivation
- Proposed method/architecture
- Key innovations
- Experiment results vs baselines
- Limitations
- Industry implications

### Step 4: Technology Route Comparison

After analyzing 5 papers, synthesize into a technology route comparison table:

| Dimension | Route 1 | Route 2 | Route 3 |
|-----------|---------|---------|---------|
| Core idea | | | |
| Architecture | | | |
| Data requirements | | | |
| Advantages | | | |
| Disadvantages | | | |
| Key players | | | |
| Representative paper | | | |

### Step 5: Trend Conclusions

Synthesize technical trends from papers and web search:
- What's been solved
- What's being worked on
- What's still unsolved
- Short/mid/long-term route predictions

### Important: PDF Reading
arXiv PDF 文本提取由 `run_arxiv_pipeline.py` 完成（仅下载+抽文本，无 LLM 调用）。提取后的全文由 **Agent 自己阅读做结构化分析**，不再依赖 Gemini。

---

## Report Generation — Agent-Driven Per-Chapter

> **Important**: Do NOT use `run_report_gen.py` / `llm_client.py` / 临时 Python 脚本调 LLM API 来生成行业研究报告。
> Use the per-chapter Write workflow defined in `skill.md` Type 3 section.

The Agent should:
1. Read the template and split by `## 一、` / `## 二、` etc. to isolate each chapter's template section
2. For EACH chapter: 读取该章的模板 + 该章收集的数据 → **Agent 用 Write 工具撰写该章并写入 `chapter_XX.md`**
3. After ALL chapters: concatenate in order → `save_report()` for MD + Word

**Why per-chapter**: 一次 Write 写完整报告（含模板 ~270 行 + 全部数据）会导致内容被压缩、关键数据丢失。逐章撰写确保每章获得完整的上下文。

**If Commercial + Technical**:
1. Generate all 4 commercial chapters first
2. Then generate all 4 technical chapters
3. Merge with `---` separator between the two parts
4. Save as one combined report

