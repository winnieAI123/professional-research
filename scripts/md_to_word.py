# -*- coding: utf-8 -*-
"""
Markdown to Word Converter - Standardized for Professional Research Skill

Features:
- Unified fonts: SimSun (Chinese) + Arial (English/Numbers)
- Automatic Markdown syntax cleaning
- Plain tables: no header fill, no zebra striping, horizontal rules only (see TABLE_STYLE_PRESETS)
- Support for headings, tables, lists, paragraphs

Usage:
    python md_to_word.py --input report.md --output report.docx
    python md_to_word.py --input report.md  # Output: report.docx (same dir)
    python md_to_word.py --input report.md --table-style user-research
"""

import argparse
import os
import re
import sys
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn, nsdecls
    from docx.oxml import parse_xml, OxmlElement
except ImportError:
    print("Error: python-docx not installed. Run: python -m pip install python-docx")
    sys.exit(1)


# ============================================================
# FONT CONFIGURATION - MODIFY HERE TO CHANGE DEFAULTS
# ============================================================
FONT_CONFIG = {
    'chinese': '宋体',          # 中文字体
    'english': 'Arial',         # 英文/数字字体
    'title_size': 18,           # 标题字号
    'heading1_size': 16,        # 一级标题字号
    'heading2_size': 14,        # 二级标题字号
    'heading3_size': 12,        # 三级标题字号
    'body_size': 11,            # 正文字号
}


# ============================================================
# TABLE STYLE PRESETS
# ============================================================
# 'report'        — 投资/行业/13F 类研究报告：浅灰表头 + 浅灰横线，无竖线、无斑马纹
#                    （参考 13F管理人持仓变动与投资动因追踪_v5.docx）
# 'user-research' — 用户研究报告：无底纹黑线三线表
#                    （参考 Grok_Bot_社媒使用研究.docx）
TABLE_STYLE_PRESETS = {
    'report': {
        'header_fill': 'F2F2F2',              # 表头底纹（None = 无底纹）
        'header_text': RGBColor(0x34, 0x49, 0x5E),
        'border_color': 'D9D9D9',
        'row_border_width': '4',              # 行间横线粗细（1/8 pt）
        'header_rule_width': '4',             # 表头下横线粗细
        'font_size': 10,
    },
    'user-research': {
        'header_fill': None,
        'header_text': None,                  # 继承正文颜色（黑）
        'border_color': '000000',
        'row_border_width': '4',
        'header_rule_width': '12',            # 表头下与表底粗线
        'font_size': 11,
    },
}

TABLE_STYLE = 'report'   # 默认表格样式

# 列宽按内容分配，见 _column_widths()。
DXA_PER_UNIT = 100   # 10pt 字号下半个全角字符的宽度
CELL_PADDING = 160   # 单元格左右内边距合计
MAX_COL_UNITS = 45   # 分剩余宽度时单列权重的上限，防止一个长单元格吃掉整表


def set_font(run, size=None, bold=False, color=None, italic=False):
    """Apply unified font settings to a run."""
    size = size or FONT_CONFIG['body_size']
    run.font.name = FONT_CONFIG['english']
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    # Set East Asian font for Chinese characters
    run.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_CONFIG['chinese'])


def add_hyperlink(paragraph, text, url, color=None, size=None, underline=True):
    """Add a real hyperlink to a Word paragraph.
    
    python-docx doesn't natively support hyperlinks, so we use OOXML directly.
    """
    part = paragraph.part
    r_id = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    
    hyperlink = parse_xml(f'<w:hyperlink {nsdecls("w")} r:id="{r_id}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"></w:hyperlink>')
    
    run_elem = parse_xml(f'<w:r {nsdecls("w")}><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr><w:t xml:space="preserve">{xml_escape(text)}</w:t></w:r>')
    
    # Apply font settings
    rPr = run_elem.find(qn('w:rPr'))
    rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{FONT_CONFIG["english"]}" w:eastAsia="{FONT_CONFIG["chinese"]}" w:hAnsi="{FONT_CONFIG["english"]}"/>')
    font_size = size or FONT_CONFIG['body_size']
    sz = parse_xml(f'<w:sz {nsdecls("w")} w:val="{int(round(font_size * 2))}"/>')
    link_color = color or RGBColor(0x05, 0x63, 0xC1)
    color_elem = parse_xml(f'<w:color {nsdecls("w")} w:val="{link_color}"/>')
    u_value = 'single' if underline else 'none'
    u_elem = parse_xml(f'<w:u {nsdecls("w")} w:val="{u_value}"/>')
    rPr.append(rFonts)
    rPr.append(sz)
    rPr.append(color_elem)
    rPr.append(u_elem)
    
    hyperlink.append(run_elem)
    paragraph._p.append(hyperlink)


def add_compact_source_text(paragraph, text):
    """Render source text as compact gray copy, including bare URLs."""
    source_color = RGBColor(0x88, 0x88, 0x88)
    source_size = 7.5
    url_pattern = re.compile(r'(https?://\S+)')
    for part in url_pattern.split(clean_markdown_syntax(text)):
        if not part:
            continue
        if url_pattern.fullmatch(part):
            add_hyperlink(
                paragraph, part, part, color=source_color,
                size=source_size, underline=False
            )
        else:
            run = paragraph.add_run(part)
            set_font(run, size=source_size, color=source_color)


def add_rich_text(paragraph, text, size=None, default_bold=False, default_color=None, default_italic=False):
    """Add text with inline Markdown formatting (bold, links) to a paragraph.
    
    Parses **bold**, [text](url) links, and renders them with proper Word formatting.
    Falls back to clean_markdown_syntax() for other syntax.
    """
    # Pattern to match: **bold**, [text](url), or plain text between them
    pattern = re.compile(r'(\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))')
    parts = pattern.split(text)
    
    for part in parts:
        if not part:
            continue
        
        # Bold: **text**
        bold_match = re.match(r'^\*\*(.+)\*\*$', part)
        if bold_match:
            inner = bold_match.group(1)
            # Check if bold text contains a link
            link_in_bold = re.match(r'^\[([^\]]+)\]\(([^)]+)\)$', inner)
            if link_in_bold:
                add_hyperlink(paragraph, link_in_bold.group(1), link_in_bold.group(2))
            else:
                run = paragraph.add_run(inner)
                set_font(run, size=size, bold=True, color=default_color, italic=default_italic)
            continue

        # Link: [text](url)
        link_match = re.match(r'^\[([^\]]+)\]\(([^)]+)\)$', part)
        if link_match:
            add_hyperlink(paragraph, link_match.group(1), link_match.group(2))
            continue

        # Plain text — clean remaining markdown syntax
        cleaned = clean_markdown_syntax(part)
        if cleaned:
            run = paragraph.add_run(cleaned)
            set_font(run, size=size, bold=default_bold, color=default_color, italic=default_italic)


def clean_markdown_syntax(text):
    """Remove all Markdown syntax symbols from text (for non-link content)."""
    # Code: `text` — 先抽出占位，内容按字面保留。账号名等标识符里的下划线
    # （如 `money_or_life_x`、`_halaltrader_`）否则会被下面的斜体规则当成
    # 强调标记吃掉，导致账号名变形、读者按名字搜不到人。
    spans = []

    def _stash(m):
        spans.append(m.group(1))
        return f'\x00{len(spans) - 1}\x00'

    text = re.sub(r'`([^`]+)`', _stash, text)
    # Bold: **text** or __text__
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = re.sub(r'__([^_]+)__', r'\1', text)
    # Italic: *text* or _text_
    text = re.sub(r'\*([^*]+)\*', r'\1', text)
    # 词内下划线不算强调（与 CommonMark 一致）：否则 `biotech_fc`、`m0xt_con` 这类账号名会被吃掉下划线
    text = re.sub(r'(?<![0-9A-Za-z_])_([^_]+)_(?![0-9A-Za-z_])', r'\1', text)
    # Links: [text](url) -> text (url) — preserve URL as text fallback
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1 (\2)', text)
    # Strikethrough: ~~text~~
    text = re.sub(r'~~([^~]+)~~', r'\1', text)
    # HTML line breaks
    text = text.replace('<br>', '\n').replace('<br/>', '\n').replace('<br />', '\n')
    # Styling-only HTML used by Markdown source footers
    text = re.sub(r'</?(?:div|span|small|a)\b[^>]*>', '', text, flags=re.IGNORECASE)
    # 还原代码跨度内容（去掉反引号、按字面保留）
    if spans:
        text = re.sub(r'\x00(\d+)\x00', lambda m: spans[int(m.group(1))], text)
    return text.strip()


def repair_markdown_tables(content):
    """Pre-process Markdown content to fix common LLM-generated table malformations.
    
    Fixes:
    - Orphaned lines between table rows (text without | that should be part of a table)
    - Rows with mismatched column counts (pads or truncates to match header)
    - Unclosed ** markers inside cells
    - Trailing garbage like lone ')' or '*' after table rows
    - Missing leading/trailing | in table rows
    """
    lines = content.split('\n')
    repaired = []
    in_table = False
    header_col_count = 0
    
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Detect table start
        if stripped.startswith('|') and stripped.endswith('|') and not in_table:
            in_table = True
            header_col_count = stripped.count('|') - 1  # pipes between cells
            repaired.append(line)
            i += 1
            continue
        
        if in_table:
            # Table row (starts with |)
            if stripped.startswith('|'):
                # Fix: ensure line ends with |
                if not stripped.endswith('|'):
                    # Remove trailing garbage like ')' or lone '**'
                    stripped = stripped.rstrip(')* ')
                    if not stripped.endswith('|'):
                        stripped += ' |'
                
                # Fix: balance column count
                pipe_count = stripped.count('|') - 1
                if pipe_count > 0 and header_col_count > 0 and pipe_count != header_col_count:
                    cells = stripped.split('|')[1:-1]  # exclude first/last empty
                    # Pad if too few columns
                    while len(cells) < header_col_count:
                        cells.append(' ')
                    # Truncate if too many columns
                    cells = cells[:header_col_count]
                    stripped = '| ' + ' | '.join(c.strip() for c in cells) + ' |'
                
                repaired.append(stripped)
                i += 1
                continue
            
            # Non-table line while in_table: check if it's orphaned table content
            if stripped and not stripped.startswith('#') and not stripped.startswith('>'):
                # Check if next line is a table row — if so, this is orphaned content, skip it
                if i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
                    # Orphaned line between table rows — discard it
                    i += 1
                    continue
                # Otherwise, table has ended
                in_table = False
                header_col_count = 0
            else:
                # Empty line or heading — table ended
                in_table = False
                header_col_count = 0
            
            repaired.append(line)
            i += 1
            continue
        
        # Not in table — pass through
        repaired.append(line)
        i += 1
    
    result = '\n'.join(repaired)
    
    # Global cleanup: fix unclosed ** pairs (orphaned bold markers)
    # Count ** occurrences; if odd, the last one is orphaned
    double_star_count = result.count('**')
    if double_star_count % 2 != 0:
        # Remove the last orphaned **
        last_pos = result.rfind('**')
        result = result[:last_pos] + result[last_pos + 2:]
    
    return result


def strip_html_comments(content):
    """去掉 HTML 注释块（含跨行）。

    模板里的写作指引都写成 <!-- ... -->，若被原样带进报告 md，
    不处理就会变成 Word 里可见的一行原始注释文本。内嵌的
    <div class="report-sources"> 等是有意渲染的 HTML，不受影响。
    """
    return re.sub(r'<!--.*?-->', '', content, flags=re.S)


def _has_link_syntax(text):
    """Check if text contains Markdown link syntax [text](url)."""
    return bool(re.search(r'\[([^\]]+)\]\(([^)]+)\)', text))


def _clean_cell_text(text):
    """Clean cell text but PRESERVE link syntax for hyperlink rendering."""
    if _has_link_syntax(text):
        # Only clean bold/italic/code, keep links intact
        text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
        text = re.sub(r'__([^_]+)__', r'\1', text)
        text = re.sub(r'\*([^*]+)\*', r'\1', text)
        text = re.sub(r'`([^`]+)`', r'\1', text)
        return text.strip()
    return clean_markdown_syntax(text)


def parse_table(lines):
    """Parse Markdown table lines into 2D list."""
    rows = []
    for line in lines:
        if not line.strip().startswith('|'):
            continue
        # Skip separator lines like |---|---| or |:---:|:---:| or partial variants
        stripped = line.strip()
        if re.match(r'^\|[\s\-:|]+\|?\s*$', stripped):
            continue
        # Also skip lines that are purely dashes/spaces (no actual data)
        if re.match(r'^[\s\-|:]+$', stripped):
            continue
        # Split and clean cells — preserve link syntax for hyperlink rendering
        cells = [_clean_cell_text(c.strip()) for c in line.split('|')[1:-1]]
        if cells:
            rows.append(cells)
    return rows


def _is_numeric_cell(text):
    """Check if cell text looks like a number, percentage, or currency value."""
    t = text.strip().replace(',', '').replace(' ', '')
    if not t or t in ('-', 'N/A', 'n/a', 'null', '—', '–'):
        return False
    return bool(re.match(r'^[\+\-]?[\$¥€£]?\d', t) or
                re.match(r'^[A-Z]{3}\s', t) or  # RMB 1.2B, USD 500M
                t.endswith('%') or t.endswith('bps'))


def _set_cell_borders(cell, top=None, bottom=None, color='D9D9D9'):
    """Set horizontal borders of a cell. Width is in eighths of a point;
    None means no line. Vertical rules are always suppressed."""
    def line(edge, width):
        if width is None:
            return f'<w:{edge} w:val="nil"/>'
        return f'<w:{edge} w:val="single" w:sz="{width}" w:space="0" w:color="{color}"/>'

    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  {line("top", top)}'
        f'  {line("left", None)}'
        f'  {line("bottom", bottom)}'
        f'  {line("right", None)}'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)


def _set_cell_padding(cell, top=40, bottom=40, left=80, right=80):
    """Set cell margins/padding in twips (1pt = 20 twips)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    margins = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:left w:w="{left}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(margins)


def _display_units(text):
    """单元格文本的近似渲染宽度，以半角字符为单位（全角按 2 算）。"""
    text = re.sub(r'\*\*|__|`', '', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return sum(2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
               for ch in text)


def _body_width_dxa(doc):
    """正文净宽（twips），用于按比例给表格列分宽。"""
    section = doc.sections[0]
    emu = section.page_width - section.left_margin - section.right_margin
    return int(round(emu / 914400 * 1440))


def _column_widths(rows, num_cols, avail):
    """按内容分配列宽：单行放得下最长单元格的列按需给宽，放不下的列分掉剩余。"""
    units = [max(max((_display_units(r[j]) for r in rows if j < len(r)),
                     default=0), 1) for j in range(num_cols)]
    need = [u * DXA_PER_UNIT + CELL_PADDING for u in units]
    even = avail / num_cols
    widths = [float(n) if n <= even else 0.0 for n in need]
    rest = [j for j in range(num_cols) if not widths[j]]
    if not rest:
        widths[max(range(num_cols), key=lambda j: units[j])] += (
            avail - sum(widths))
        return [int(round(w)) for w in widths]
    total = sum(min(units[j], MAX_COL_UNITS) for j in rest)
    share = (avail - sum(widths)) / total
    for j in rest:
        widths[j] = min(units[j], MAX_COL_UNITS) * share
    return [int(round(w)) for w in widths]


def add_styled_table(doc, data, table_style=None):
    """Add a plain table: horizontal rules only, no vertical rules, no zebra striping."""
    if not data or not data[0]:
        return None

    preset = TABLE_STYLE_PRESETS[table_style or TABLE_STYLE]
    last_row = len(data) - 1
    num_cols = len(data[0])
    table = doc.add_table(rows=len(data), cols=num_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Enable autofit so user can manually drag column widths in Word
    table.autofit = True
    table.allow_autofit = True
    tblPr = table._tbl.find(qn('w:tblPr'))
    if tblPr is not None:
        existing_layout = tblPr.find(qn('w:tblLayout'))
        if existing_layout is not None:
            tblPr.remove(existing_layout)
        tblLayout = OxmlElement('w:tblLayout')
        tblLayout.set(qn('w:type'), 'autofit')
        tblPr.append(tblLayout)

    # Pre-detect which columns are numeric (check data rows, not header)
    numeric_cols = set()
    for row_data in data[1:]:
        for j, cell_text in enumerate(row_data):
            if j < num_cols and _is_numeric_cell(cell_text):
                numeric_cols.add(j)

    for i, row_data in enumerate(data):
        for j, cell_text in enumerate(row_data):
            if j >= num_cols:
                continue
            cell = table.rows[i].cells[j]

            # Check if cell contains a link — use add_rich_text for hyperlink rendering
            if _has_link_syntax(cell_text):
                # Clear default paragraph and use add_rich_text for link support
                cell.text = ''  # Clear
                para = cell.paragraphs[0]
                add_rich_text(para, cell_text, size=preset['font_size'])
            else:
                cell.text = cell_text

            # Cell padding
            _set_cell_padding(cell)

            # Horizontal rules only. Filled-header styles keep a rule on every row
            # boundary; the borderless-header 三线表 style drops the top rule and
            # uses a thicker rule under the header and at the table foot.
            if preset['header_fill'] is None:
                top = None
                bottom = (preset['header_rule_width'] if i in (0, last_row)
                          else preset['row_border_width'])
            else:
                top = preset['row_border_width']
                bottom = preset['row_border_width']
            _set_cell_borders(cell, top=top, bottom=bottom, color=preset['border_color'])

            # Style text
            for para in cell.paragraphs:
                # Alignment: first column always left (incl. header); numeric columns
                # right-aligned; other headers/cells centered.
                if j == 0:
                    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                elif i > 0 and j in numeric_cols:
                    para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                elif i == 0:
                    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    para.alignment = WD_ALIGN_PARAGRAPH.CENTER

                for run in para.runs:
                    if i == 0:  # Header row
                        set_font(run, preset['font_size'], bold=True,
                                color=preset['header_text'])
                    else:
                        set_font(run, preset['font_size'])

            # Header fill only; data rows stay unpainted
            if i == 0 and preset['header_fill']:
                shading = parse_xml(
                    f'<w:shd {nsdecls("w")} w:fill="{preset["header_fill"]}" w:val="clear"/>'
                )
                cell._tc.get_or_add_tcPr().append(shading)

    # 列宽按内容分配，写进 tblGrid 与每个单元格的 tcW。tblLayout 仍是 autofit，
    # 在 Word 里照样可以手动拖拽。
    widths = _column_widths(data, num_cols, _body_width_dxa(doc))

    grid = table._tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for grid_col, w in zip(grid.findall(qn('w:gridCol')), widths):
            grid_col.set(qn('w:w'), str(w))
    for row in table.rows:
        for j, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn('w:tcW'))
            if tcW is None:
                tcW = OxmlElement('w:tcW')
                tcPr.append(tcW)
            tcW.set(qn('w:type'), 'dxa')
            tcW.set(qn('w:w'), str(widths[j]))

    return table


def parse_markdown(content):
    """Parse Markdown content into structured elements."""
    content = strip_html_comments(content)
    lines = content.split('\n')
    elements = []
    i = 0

    while i < len(lines):
        old_i = i  # Safety: detect if no handler advances i
        line = lines[i]

        # Skip empty lines
        if not line.strip():
            i += 1
            continue

        # Title (# )
        if line.startswith('# ') and not line.startswith('## '):
            elements.append(('title', clean_markdown_syntax(line[2:].strip())))
            i += 1
            continue

        # Heading 1-6
        heading_match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if heading_match:
            level = len(heading_match.group(1))
            text = clean_markdown_syntax(heading_match.group(2))
            elements.append(('heading', level, text))
            i += 1
            continue

        # Table
        if line.strip().startswith('|'):
            table_lines = []
            while i < len(lines) and (lines[i].strip().startswith('|') or
                                      re.match(r'^\|[\s\-:]+\|$', lines[i].strip())):
                table_lines.append(lines[i])
                i += 1
            table_data = parse_table(table_lines)
            if table_data:
                elements.append(('table', table_data))
            continue

        # Compact source footer for Markdown renderers that allow inline HTML
        if re.match(r'^<div\b[^>]*class=["\'][^"\']*report-sources', line.strip(), re.IGNORECASE):
            source_items = []
            i += 1
            while i < len(lines) and not re.match(r'^\s*</div>\s*$', lines[i], re.IGNORECASE):
                item = re.sub(r'<br\s*/?>\s*$', '', lines[i].strip(), flags=re.IGNORECASE)
                item = clean_markdown_syntax(item)
                if item:
                    source_items.append(item)
                i += 1
            if i < len(lines):
                i += 1
            elements.append(('source_list', source_items))
            continue

        # Blockquote
        if line.strip().startswith('>'):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                quote_lines.append(lines[i].strip()[1:].strip())
                i += 1
            elements.append(('blockquote', ' '.join(quote_lines)))
            continue

        # Unordered list
        if re.match(r'^[\-\*\+]\s+', line.strip()):
            list_items = []
            while i < len(lines):
                item_match = re.match(r'^[\-\*\+]\s+(.+)$', lines[i].strip())
                if item_match:
                    list_items.append(item_match.group(1))
                    i += 1
                else:
                    break
            elements.append(('ulist', list_items))
            continue

        # Ordered list
        if re.match(r'^\d+\.\s+', line.strip()):
            list_items = []
            while i < len(lines):
                item_match = re.match(r'^\d+\.\s+(.+)$', lines[i].strip())
                if item_match:
                    list_items.append(item_match.group(1))
                    i += 1
                else:
                    break
            elements.append(('olist', list_items))
            continue

        # Horizontal rule
        if re.match(r'^[\-\*_]{3,}$', line.strip()):
            elements.append(('hr', None))
            i += 1
            continue

        # Paragraph (collect consecutive non-empty lines)
        para_lines = []
        while i < len(lines) and lines[i].strip():
            stripped = lines[i].strip()
            # Stop at heading / table / blockquote
            if stripped.startswith(('#', '|', '>')):
                break
            # Stop at real list markers (require space after marker, so **bold** is NOT a list)
            if re.match(r'^[\-\*\+]\s+', stripped) or re.match(r'^\d+\.\s+', stripped):
                break
            # Stop at horizontal rule
            if re.match(r'^[\-\*_]{3,}$', stripped):
                break
            para_lines.append(lines[i])
            i += 1

        if para_lines:
            text = ' '.join(para_lines)
            if text:
                elements.append(('paragraph', text))

        # Safety net: if no handler advanced i, skip this line to prevent infinite loop
        if i == old_i:
            i += 1

    return elements


def build_document(elements, table_style=None):
    """Build Word document from parsed elements."""
    doc = Document()

    # Set default style
    style = doc.styles['Normal']
    style.font.name = FONT_CONFIG['english']
    style.font.size = Pt(FONT_CONFIG['body_size'])
    style.element.rPr.rFonts.set(qn('w:eastAsia'), FONT_CONFIG['chinese'])

    for elem in elements:
        elem_type = elem[0]

        if elem_type == 'title':
            p = doc.add_heading(elem[1], 0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                set_font(run, FONT_CONFIG['title_size'], bold=True)

        elif elem_type == 'heading':
            level = elem[1]
            text = elem[2]
            # Map markdown heading level to Word heading level (max 3)
            word_level = min(level, 3)
            h = doc.add_heading(text, level=word_level)

            size_map = {1: FONT_CONFIG['heading1_size'],
                       2: FONT_CONFIG['heading2_size'],
                       3: FONT_CONFIG['heading3_size']}
            for run in h.runs:
                set_font(run, size_map.get(word_level, FONT_CONFIG['body_size']), bold=True)

        elif elem_type == 'table':
            add_styled_table(doc, elem[1], table_style)
            doc.add_paragraph()  # Space after table

        elif elem_type == 'paragraph':
            p = doc.add_paragraph()
            add_rich_text(p, elem[1])

        elif elem_type == 'ulist':
            for item in elem[1]:
                p = doc.add_paragraph(style='List Bullet')
                add_rich_text(p, item)

        elif elem_type == 'olist':
            for item in elem[1]:
                p = doc.add_paragraph(style='List Number')
                add_rich_text(p, item)

        elif elem_type == 'source_list':
            for item in elem[1]:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0)
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                add_compact_source_text(p, item)

        elif elem_type == 'blockquote':
            is_source = bool(re.match(r'^(?:数据)?来源[：:]|^\d+\.\s+', elem[1]))
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0 if is_source else 3)
            p.paragraph_format.line_spacing = 1.0
            if is_source:
                # Sources are annotations, not visual quote cards: no indent or border.
                p.paragraph_format.left_indent = Inches(0)
                add_compact_source_text(p, elem[1])
            else:
                p.paragraph_format.left_indent = Inches(0.15)
                add_rich_text(
                    p, elem[1], size=9.5,
                    default_color=RGBColor(0x66, 0x66, 0x66)
                )

        elif elem_type == 'hr':
            # Do not emit a Word object or bordered paragraph. On Mac Word,
            # horizontal-rule artifacts can expand into a large gray shape.
            pass

    return doc


def convert_md_to_word(input_path, output_path=None, table_style=None):
    """Main conversion function. `table_style` is a key of TABLE_STYLE_PRESETS."""
    input_path = Path(input_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # Default output path
    if output_path is None:
        output_path = input_path.with_suffix('.docx')
    else:
        output_path = Path(output_path)

    # Read Markdown
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pre-process: repair malformed tables from LLM output
    content = repair_markdown_tables(content)

    # Parse and build
    elements = parse_markdown(content)
    doc = build_document(elements, table_style)

    # Save
    doc.save(str(output_path))

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description='Convert Markdown to Word with unified formatting (SimSun + Arial)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
    python md_to_word.py --input report.md
    python md_to_word.py --input report.md --output /path/to/output.docx
    python md_to_word.py report.md  # shorthand
    python md_to_word.py report.md --table-style user-research
        '''
    )
    parser.add_argument('input', nargs='?', help='Input Markdown file path')
    parser.add_argument('--input', '-i', dest='input_file', help='Input Markdown file path')
    parser.add_argument('--output', '-o', help='Output Word file path (default: same dir, .docx extension)')
    parser.add_argument('--table-style', '-t', choices=sorted(TABLE_STYLE_PRESETS),
                        default=TABLE_STYLE,
                        help=f'Table style preset (default: {TABLE_STYLE})')

    args = parser.parse_args()

    # Handle input argument
    input_path = args.input or args.input_file
    if not input_path:
        parser.print_help()
        print("\nError: Input file is required")
        sys.exit(1)

    try:
        output_path = convert_md_to_word(input_path, args.output, args.table_style)
        print(f"✅ Conversion complete!", flush=True)
        print(f"   Input:  {input_path}", flush=True)
        print(f"   Output: {output_path}", flush=True)
        print(f"   Tables: {args.table_style}", flush=True)
        print(f"   Size:   {os.path.getsize(str(output_path)):,} bytes", flush=True)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
