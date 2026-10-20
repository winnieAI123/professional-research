#!/usr/bin/env python3
"""从 references/writing_rules.md 读取脚本用 Prompt 块。

端到端脚本（Type 5/9/10）在自己的 LLM prompt 里注入 load_style_prompt() 的返回值，
这样风格规则只有一处真源，改 references/writing_rules.md 即可全局生效。
"""
import re
from pathlib import Path

_RULES_PATH = Path(__file__).resolve().parent.parent / "references" / "writing_rules.md"
_BLOCK = re.compile(r"<!-- PROMPT-BLOCK-START -->(.*?)<!-- PROMPT-BLOCK-END -->", re.S)

_cache = None


def load_style_prompt():
    """返回 Prompt 块正文；读不到时返回空串并打印警告（不静默失败）。"""
    global _cache
    if _cache is not None:
        return _cache
    try:
        text = _RULES_PATH.read_text(encoding="utf-8")
    except OSError as e:
        print(f"⚠️ style_rules: 读不到 {_RULES_PATH}（{e}），本次不注入风格规则")
        _cache = ""
        return _cache
    m = _BLOCK.search(text)
    if not m:
        print(f"⚠️ style_rules: {_RULES_PATH} 里没有 PROMPT-BLOCK 标记，本次不注入风格规则")
        _cache = ""
        return _cache
    _cache = m.group(1).strip()
    return _cache


if __name__ == "__main__":
    print(load_style_prompt())
