#!/usr/bin/env python3
"""研究报告交付前风格自检（除财报外的全部类型）。

用法: python3 precheck_style.py <报告.md> [<报告2.md> ...]

判定依据: references/writing_rules.md
硬失败(FAIL)项存在时退出码 1，必须先修 .md 再转 Word；WARN 项人工确认。

⚠️ 财报报告不要用本脚本 —— 财报的来源集中在文末、术语密度高，本脚本会大量误报。
   财报请用 ~/.claude/skills/earnings-precheck/check_report.py。
"""
import os
import re
import sys

# 裸占位词：整格只有这些词 = 未按 Rule 3A 处理
# 注意：单个「—」是留空约定（缺某专题时用横杠留空），不算占位，故不列入
BARE_PLACEHOLDERS = {
    "未披露", "未公开", "未见披露", "未找到", "未取得", "未核实", "未查到",
    "无法核实", "不适用", "N/A", "n/a", "NA", "待查证", "待核实",
}

# 元信息头（报告顶部禁止）
META_HEADER = re.compile(
    r"^\s*\**\s*(研究日期|报告完成日期|研究范围|分析师|覆盖数据源|研究主题)\s*[:：]"
)

# 禁用的 AI 腔 / 套话 / 空洞形容词
CLICHES = [
    "综上所述", "值得注意的是", "需要强调的是", "需要指出的是", "不可忽视",
    "毋庸置疑", "众所周知", "令人瞩目", "堪称", "在……的大背景下", "这背后反映的是",
    "前景广阔", "潜力巨大", "具有较大发展潜力", "未来可期", "本报告将", "本章将",
    "下面我们来看", "让我们一起",
]

# 禁用句式（零容忍）
BANNED_PATTERNS = [
    (re.compile(r"不是[^。；\n]{0,30}而是"), "「不是X而是Y」句式"),
    (re.compile(r"这不是[^。；\n]{0,25}(这是|这就是)"), "「这不是…这是…」句式"),
    (re.compile(r"并非[^。；\n]{0,30}而是"), "「并非…而是…」句式"),
    (re.compile(r"与其说[^。；\n]{0,25}不如说"), "「与其说…不如说…」句式"),
    (re.compile(r"(真正的答案|真正的关键|真正的问题)(是|在于)"), "卖关子句式"),
    (re.compile(r"(反证|反转|反差)(是|在于|最)"), "把反差当过场词"),
]

# 研究过程话（不进正文）
PROCESS_PATTERNS = [
    (re.compile(r"本轮(?!融资|投资|募资|轮次|估值|资金)"), "「本轮」"),
    (re.compile(r"复核后"), "「复核后」"),
    (re.compile(r"调取[^。\n]{0,8}后发现"), "「调取原文后发现」"),
    (re.compile(r"经过[^。\n]{0,10}交叉验证"), "「经过交叉验证」"),
    (re.compile(r"补查"), "「补查」"),
    (re.compile(r"本次检索|检索词|搜索关键词为"), "检索过程"),
    (re.compile(r"据我了解|据我所知"), "无据措辞"),
    (re.compile(r"写作风格总则第|按写作指引|遵循模板要求"), "自述写作过程"),
]

# 无据兜底措辞
UNSOURCED = ["通常来说", "一般认为", "据了解", "有分析认为", "业内普遍认为"]

# 箭头（U+2190-21FF）是排版符号不是 emoji，不列入
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF"
    "\U00002B00-\U00002BFF️]"
)

CJK = re.compile(r"[一-鿿]")


def cjk_len(text):
    return len(CJK.findall(text))


def iter_table_cells(line):
    s = line.strip()
    if not s.startswith("|"):
        return []
    return [c.strip() for c in s.strip("|").split("|")]


def main():
    paths = sys.argv[1:]
    if not paths or paths[0] in ("-h", "--help"):
        print(__doc__)
        return 2

    missing = [p for p in paths if not os.path.isfile(p)]
    if missing:
        for p in missing:
            print(f"错误：找不到文件 {p}", file=sys.stderr)
        return 2

    total_fail = 0
    total_warn = 0

    for path in paths:
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()

        fails, warns = [], []

        def add(bucket, lineno, name, hint, text):
            bucket.append((lineno, name, hint, text.strip()[:80]))

        # 逐行检查
        for i, line in enumerate(lines, 1):
            if EMOJI.search(line):
                add(fails, i, "emoji", "删除 emoji", line)
            if "——" in line:
                add(fails, i, "破折号", "改用括号、逗号或分句", line)

            for word in CLICHES:
                if word in line:
                    add(fails, i, f"套话「{word}」", "直接写它是什么", line)
                    break

            for pat, name in BANNED_PATTERNS:
                if pat.search(line):
                    add(fails, i, f"禁用句式：{name}", "直接写它是什么，不先否定再肯定", line)
                    break

            for pat, name in PROCESS_PATTERNS:
                if pat.search(line):
                    add(fails, i, f"过程话：{name}", "研究过程留在底稿，不进交付稿", line)
                    break

            for word in UNSOURCED:
                if word in line:
                    add(fails, i, f"无据措辞「{word}」", "给来源或删掉该判断", line)
                    break

            if META_HEADER.match(line):
                add(fails, i, "元信息头", "报告顶部只保留标题，随后直接写结论", line)

            # 文末来源章节（交付稿禁止）
            if re.match(r"^#{1,4}\s*(数据来源|资料来源|DATA SOURCES|参考资料)", line) \
                    or re.match(r"^\**\s*(数据来源|资料来源)\s*[:：]\s*$", line):
                add(fails, i, "来源章节", "来源就近标注；URL 清单写进 {报告名}_sources.md 底稿", line)

            # 章节开头引用块
            if line.lstrip().startswith(">"):
                body = line.lstrip()[1:].strip()
                if re.match(r"^(关键发现|核心发现|本章要点|本章结论|要点速览|小结)[:：]", body):
                    add(fails, i, "章节开头引用块", "删除 `>` 引用块，首段第一句直接写判断", line)

            # 表格裸占位
            for cell in iter_table_cells(line):
                if cell in BARE_PLACEHOLDERS:
                    add(fails, i, f"裸占位「{cell}」", "按 Rule 3A 补查或改替代指标/披露边界句", line)
                    break

            # 超长段落
            s = line.strip()
            if s and not s.startswith(("|", "#", ">", "-", "*", "```", "<!--")) \
                    and not re.match(r"^\d+[.、]", s):
                n = cjk_len(s)
                if n > 220:
                    add(warns, i, f"超长段落（{n} 字）", "拆成两段，或删到 220 字以内", s)

            # 整句英文引语
            if re.search(r"[\"'“][A-Za-z][A-Za-z ,'’\-]{45,}[\"'”]", line):
                add(warns, i, "整句英文引语", "转成中文叙述，关键词在括号里保留英文原词", line)

            # 一段内连续英文单词过多
            if len(re.findall(r"\b[A-Za-z]{2,}\b", line)) > 18:
                add(warns, i, "大段英文", "中英混排只出现在括号里", line)

        # 分节检查加粗密度
        section, bold_count, section_line = None, 0, 0
        for i, line in enumerate(lines, 1):
            if re.match(r"^#{2,4}\s", line):
                if section and bold_count > 3:
                    add(warns, section_line, f"加粗过密：{section} 共 {bold_count} 处",
                        "每节最多 3 处，只给核心判断与关键数字", section)
                section, bold_count, section_line = line.strip("# ").strip(), 0, i
            elif not line.lstrip().startswith("|"):
                # 表格内的加粗是结构性的（首列标签），不计入每节加粗密度
                bold_count += len(re.findall(r"\*\*[^*]+\*\*", line))
        if section and bold_count > 3:
            add(warns, section_line, f"加粗过密：{section} 共 {bold_count} 处",
                "每节最多 3 处", section)

        # 输出
        print(f"\n=== {path} ===")
        if not fails and not warns:
            print("✅ 全部通过")
            continue
        for lineno, name, hint, text in fails:
            print(f"FAIL  L{lineno:<5} {name}  → {hint}\n           {text}")
        for lineno, name, hint, text in warns:
            print(f"WARN  L{lineno:<5} {name}  → {hint}\n           {text}")
        print(f"—— FAIL {len(fails)} 项 / WARN {len(warns)} 项")
        total_fail += len(fails)
        total_warn += len(warns)

    if len(paths) > 1:
        print(f"\n合计：FAIL {total_fail} 项 / WARN {total_warn} 项")
    return 1 if total_fail else 0


if __name__ == "__main__":
    sys.exit(main())
