# Type 8: Financial Data Extraction (财务数据提取) — Reference Guide

## Overview

Type 8 is designed for users who want **precise financial numbers** (revenue, profit, balance by product, multi-year trends) for **one or more companies**, rather than a full narrative company report (Type 2).

**设计原则**: 快速获取数据、清晰呈现数字。报告只有数据表格，零 LLM 叙事分析。

## When to Use Type 8 (vs Type 2)

| Signal | Type 2 (Company Research) | Type 8 (Financial Data) |
|--------|--------------------------|------------------------|
| User intent | "研究一下MongoDB" | "蚂蚁和微众过去5年收入利润" |
| Keywords | "研究", "分析", "deep dive" | "过去N年", "分产品", "收入利润", "余额" |
| Output | 9-chapter narrative report | **Data tables only** |
| Companies | Single | **Multiple** supported |
| Depth | Wide (qualitative + quantitative) | **Deep** (numbers only) |

## Dynamic Data Source Routing

```
For each company name in user query:
  1. Try US ticker resolution (yfinance + LLM)
     → If US-listed → SEC EDGAR (20-F or 10-K)
  
  2. Try CN ticker resolution (EastMoney search API)
     → If CN-listed → EastMoney F10 + akshare + Sina
  
  3. Ask LLM: is this a bank/institution with public annual reports?
     → If yes → Tavily PDF search → download → LLM extract
  
  4. Fallback → Web search → LLM summarize
```

**No hardcoded company config** — works for any company the user names.

## HK-listed: Euroland IR 直连（港股公告 PDF 直取）

许多港股公司官网 IR 页由 Euroland 建站，"公告及通函"区块实为 iframe，背后是统一 API + CDN，可用 `scripts/fetch_euroland_ir.py` 直取业绩公告 PDF（无需浏览器/登录）：

```bash
# 最新业绩公告（中期/年度），隔天即可拉到（发布当晚入 API）
python3 scripts/fetch_euroland_ir.py --company hk-2513 --results          # 下载最新业绩公告PDF
python3 scripts/fetch_euroland_ir.py --company hk-2513 --results --list   # 只看业绩类公告列表
python3 scripts/fetch_euroland_ir.py --company hk-2513 --list             # 最近全部公告
```

- **适用判断**：公司官网 IR 页 View Source 搜 `euroland`，iframe URL 里 `companycode=HK-XXXX` 即 `--company` 参数（如智谱 hk-2513）
- **--results 过滤**：按标题 `INTERIM RESULTS / ANNUAL RESULTS / FINAL RESULTS` 精准命中业绩公告，跳过月报表、翌日披露等噪音
- 已知坑（脚本已内置处理）：API 的 `lang` 必须 `en`；日期 `DD/MM/YYYY`；该域名掐 Python urllib TLS 指纹，必须走 curl 子进程；同一公告可能多附件（繁/简体）且 atID 相邻，API 只关联第一个
- 业绩会**逐字稿**不在 IR 站（Euroland 无 transcript 模块）：港股业绩会通常走 Zoom + 进门财经直播，逐字稿来源依次为 IR 会后邮件（注册参会者）、进门财经 App 回放、富途牛牛个股页业绩会栏目、媒体速记稿
- HKEXnews 披露易仍是公告的权威兜底源（见 `reference_hkexnews_pr_fetch` 通道），Euroland 通道的优势是官方 IR 结构化列表 + 直链附件，过滤业绩公告更方便

## Data Coverage

### Annual Data
- SEC: 20-F/10-K → HTML table parsing → LLM extraction
- CN-listed: EastMoney F10 (income statement, indicators)
- PDF: Annual reports → pdfplumber → LLM extraction
- Web: Tavily multi-query → LLM summarization

### Quarterly Data (SEC companies only)
- Automatically collects **last 5 quarters** (10-Q or 6-K)
- Critical for timeliness: annual reports lag 3-6 months

### Latest Year Fallback
- If annual report not yet published, auto-supplements with web search
- Tagged with `web_supplemented_years` in metadata

## Output Format

```
Word Report (pure data tables, zero narrative):
  一、年度数据
    A. Company1（SEC）
      - Group1 table (指标 × 年份)
      - Group2 table
    B. Company2（PDF年报）
      - Group1 table
  
  二、最近季度数据（if available）
    Company1
      - Quarterly table (指标 × YYYY-QN)
  
  三、数据来源
    Per-company: source type, unit, reliability
```

## Anti-Fabrication Rules

1. LLM extraction: "找不到的年份不要编造"
2. Web search: reliability tagged as high/medium/low
3. Report: **no narrative analysis, no editorial opinions, just data tables**
