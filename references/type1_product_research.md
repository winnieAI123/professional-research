# Type 1: Product Research Pipeline

Detailed guide for conducting product research across three sub-types: Hardware, Software, and Service.

## Sub-Type Classification

After SKILL.md routes to this reference, determine the product sub-type:

| Sub-Type | Trigger Keywords | Template |
|----------|-----------------|----------|
| **Hardware** | 机器人, 设备, 终端, 硬件, 穿戴, IoT, sensor | `product_research_hardware.md` |
| **Software** | App, 平台, SaaS, 工具, 软件, 小程序 | `product_research_software.md` |
| **Service** | 保险, 贷款, 金融服务, 咨询, 订阅服务 | `product_research_service.md` |

## Pipeline: Hardware Product Research

### 🚨 Agent-Driven 逐章写作（MANDATORY）

硬件产品研究**禁止**用脚本一次性生成（也不允许一次 Write 调用写完）。必须逐章搜索 → 逐章用 Write 工具写作（每章独立成 `chapter_XX.md`） → 最终拼接。

### 执行流程

```
Phase 1: 模板解析
  ├── 读取 templates/product_research_hardware.md
  ├── 确定研究功能/特性 → 确定分析维度（3-6个）
  └── 初步搜索 → 识别品类分组

Phase 2: 逐章搜索+写作（8个章节）
  ├── 一、研究概述 ← 极少搜索，定范围
  ├── 二、品类与场景价值 ← 按品类搜索
  ├── 三、功能特征分析 ← 按维度搜索
  ├── 四、技术方案对比 ← 按品类+技术路线搜索
  ├── 五、产品详细扫描表 ← 逐品类逐产品搜索（最重）
  ├── 六、用户体验反馈 ← 搜用户评价
  ├── 七、商业化数据 ← 搜融资/定价/销量
  └── 八、Key Takeaways ← 不搜索，综合前7章（最后写，报告中放最前面，无编号）

Phase 3: 拼接 + Word 输出
  └── 报告顺序：Key Takeaways → 一 → 二 → 三 → 四 → 五 → 六 → 七 → 附录
```

### 各章节搜索关键词模板

#### 一、研究概述
- `"[品类名] market overview categories 2025"`
- `"[品类名] product landscape survey"`

#### 二、产品分类与场景价值
- `"[品类] [研究功能] application scenario use case"`
- `"[品类] [研究功能] value proposition benefit"`
- `"[品类] robot types categories overview"`

#### 三、功能特征分析

**维度确定方法**：Agent 根据研究功能自主确定维度。参考：
| 研究功能 | 推荐维度 |
|----------|---------|
| 跟随功能 | 跟随方向、速度范围、交互方式、适用环境、稳定性保障 |
| 睡眠管理 | 睡前功能、睡中监测、睡中干预、睡后分析 |
| 投影功能 | 投影技术、亮度/分辨率/画幅、交互方式、投影面适配 |
| 陪伴功能 | 情感表达、对话能力、记忆系统、主动交互 |

- `"[品类] [维度名] specifications comparison"`
- `"[产品名] [维度名] performance specs"`

#### 四、技术方案对比
- `"[品类] [功能] technology solution architecture"`
- `"[品类] sensor lidar camera UWB technical approach"`
- `"[产品名] technology patent technical specifications"`

#### 五、产品详细扫描表（最重章节）
- 按品类搜索：`"[品类] products list comparison 2025 2026"`
- 逐产品搜索：`"[产品名] [公司名] specifications features price"`
- 功能细节：`"[产品名] [研究功能] capabilities technology"`
- **每品类至少 3-5 个产品，重点品类 10+**

#### 六、用户体验反馈
- `"[产品名] user review experience rating"`
- `"[产品名] 用户评价 体验 口碑"`
- `"[品类] user feedback complaints issues"`

#### 七、商业化数据
- `"[公司名] funding valuation revenue 2025"`
- `"[产品名] price sales volume units shipped"`
- `"[公司名] 融资 估值 营收"`

#### 八、Key Takeaways
- **不搜索**。综合前 7 章写洞察总结。

#### 附录
- `"[品类] CES 2026 new products"`
- `"[品类] emerging startups innovations"`

### Data Sources
- `collect_search.py`: Tavily search with domains like techcrunch.com, theverge.com, cnet.com, 36kr.com
- `collect_search.py`: Tavily extract for product specification pages and full reviews

---

## Pipeline: Software Product Research

### Analysis Framework（核心要点速览 + 关键事件时间线 + 八章 + 可选模块）

Generate search queries targeting each dimension:

#### 前置（无编号）
- **核心要点速览**: 最后写，综合全文提炼 3-6 条一句话判断，每条含关键数据点
- **关键事件时间线**: `"[app name]" launch update timeline history`；`"[产品名]" 上线 改版 调价 时间线`

#### 正文八章
1. **产品定位与使用方式**: `"[app name]" "what is" OR "product" core users scenario`；`"[产品名]" 定位 用户 场景`
2. **产品设计亮点**: `"[app name]" design philosophy unique features changelog`；`"[产品名]" 设计 差异化 亮点`
3. **动态数据**: `"[app name]" MAU DAU retention growth 2025`；`site:questmobile.com.cn "[产品名]"`
4. **商业模式与定价**: `"[app name]" revenue business model pricing subscription`；`"[产品名]" 盈利 商业模式 定价 涨价`
5. **营销投放**: `"[app name]" marketing campaign strategy CAC "customer acquisition cost"`；`"[产品名]" 营销 投放 获客成本`
6. **用户洞察**: `"[app name]" user reviews complaints feedback "app store review"`；`"[产品名]" 用户评价 口碑 吐槽`
7. **护城河与竞争格局**: `"[app name]" competitive advantage moat network effect`；`"[产品名]" 竞争壁垒 竞品`
8. **最终判断**: 最后写，综合前七章，不额外搜索

#### 可选模块（仅消费级流量产品触发；AI Agent / 生产力工具 / 企业级软件跳过）
- **A. 上瘾机制（Hook）**: `"[app name]" engagement retention habit hook`；`"[产品名]" 用户粘性 打开频次`
- **B. 增长机制**: `"[app name]" user growth DAU MAU download "app store"`；`"[产品名]" 用户增长 获客 裂变`
- **C. 留存机制**: `"[app name]" retention churn "user engagement" community`；`"[产品名]" 留存率 用户流失`

### 执行顺序

> 🚨 **Software 产品研究必须使用 Agent-Driven 逐章工作流**（详见 `skill.md` 的 Type 1 Software 部分）。
> 禁止用脚本或一次 Write 一次性生成。每章独立 Write 写入 `chapter_XX.md`。

```
Phase 1: 模板解析
  ├── 读取 templates/product_research_software.md（分析型模板）
  ├── 读取本文件的搜索关键词模板
  └── 识别产品类型 → 决定是否触发可选模块（消费级流量产品触发 A/B/C）

Phase 2: 逐章数据采集（参照 skill.md 搜索策略表）
  ├── 前置：关键事件时间线
  ├── 正文八章：产品定位与使用方式 → 最终判断
  └── 可选模块 A/B/C（按产品类型）

Phase 2.5: Gap Analysis（检查数据完整性，必要时补充搜索）

Phase 3: 逐章报告生成（每章一次独立 Write + 写作风格指令）
  └── 核心要点速览与最终判断最后写，综合其余章节

Phase 4: 拼接 + Word 输出
  └── save_report() → MD + DOCX
```

**关键规则**：
- 每章 1 次独立 Write，绝不合并
- **每章 Write 前先读 `references/writing_rules.md`**（通用铁律唯一真源），软件产品子类型再叠加 SKILL.md 里的"软件产品加码条款"
- 消费级流量产品（社交/游戏/内容/工具 App）必填可选模块 A/B/C；AI Agent / 生产力工具 / 企业级软件跳过
- 禁止跳过任何章节。数据不可得按 Rule 3A 处理：回到官方原文与相邻期间搜索、计算可推导值、改用有决策价值的替代指标；发行人确实不披露时，写清已核查哪些材料、可用哪个邻近指标替代、分析局限是什么

### 推荐数据源

| 数据类型 | 推荐平台 |
|----------|----------|
| 用户数据 | QuestMobile、极光数据、Sensor Tower、七麦数据 |
| 财务数据 | 企查查、IT桔子、Crunchbase、上市公司财报 |
| 用户反馈 | App Store/Google Play 评论、微博、小红书 |
| 行业报告 | 36氪研究院、艾瑞咨询、QuestMobile报告 |
| 资本动态 | IT桔子、企名片、投资界、36氪融资快讯 |

---

## Pipeline: Service Product Research

### Search Keyword Generation Strategy

From the service type, generate queries covering:

1. **Market overview**: `"[service type]" market size regional distribution China`
2. **Product structure**: `"[service type]" product comparison terms features benefits`
3. **Marketing tactics**: `"[service type]" marketing strategy online offline distribution`
4. **Competitive dynamics**: `"[service type]" competitor market share company product`
5. **Customer profile**: `"[service type]" customer demographics persona user segment`
6. **Regulatory environment**: `"[service type]" regulation compliance policy requirements`

### Data Standardization Fields
```json
{
  "service_name": "",
  "market_size": "",
  "regional_distribution": {},
  "customer_persona": "",
  "competitor_products": [],
  "product_terms_comparison": [],
  "effective_marketing": {"online": [], "offline": []},
  "competitive_dynamics": "",
  "regulatory_requirements": [],
  "source_urls": []
}
```

---

## Report Generation

> **Hardware, Software, Service** 三个子类型全部使用 Agent-driven per-chapter workflow（详见 `skill.md`）。
> **Service** 子类型虽然结构较简单，也必须用 Write 工具逐章撰写，不要调脚本。

For Service reports:
```python
from utils import read_template
template = read_template("product_research_service.md")
```
Then **Agent 读模板 + 数据，用 Write 工具撰写该章**。不要调 `llm_client.generate_report_section()`。
