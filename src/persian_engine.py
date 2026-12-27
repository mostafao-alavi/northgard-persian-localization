# -*- coding: utf-8 -*-
"""
Persian shaping, BiDi (RTL/LTR), Wikipedia-style mixed (English) protection,
and tag-safe word wrapping engine for Northgard (Heaps / h2d.HtmlText).
"""
import re
import arabic_reshaper
from bidi.algorithm import get_display

_reshaper = arabic_reshaper.ArabicReshaper({
    "delete_harakat": False,
    "support_ligatures": True,
    "RIAL SIGN": True,
})

# Strong-RTL placeholder codepoints (NKo U+07C0..U+07FA, Thaana U+0780..U+07B1)
# BiDi class is R/AL and arabic_reshaper never modifies them!
_RTL_POOL = [chr(c) for c in range(0x07C0, 0x07FB)] + [chr(c) for c in range(0x0780, 0x07B2)]

# Normalize glyphs missing from Northgard's bitmap/SDF fonts (and strip combining harakat)
_CHAR_NORM = str.maketrans({
    "\u2018": "'",
    "\u2019": "'",
    "\u201C": '"',
    "\u201D": '"',
    "\u2013": "-",
    "\u2026": "...",
    "\u00A0": " ",
    "\u200E": "",
    "\u200F": "",
    "\u066A": "%",
    **{chr(c): "" for c in range(0x064B, 0x0660)},
    "\u0670": "",
})

# Atomic token pattern (order matters: longest / most specific first)
_ATOMIC_RE = re.compile(
    r"(?:"
    r"<img\b[^>]*/>"                             # <img src="..."/>
    r"|\[\[::\w+::\]\]"                          # [[::hotkey::]]
    r"|[+-]?::\w+::(?:/::\w+::)?%?"              # +::value::, ::count::/::total::, ::nb::%
    r"|\[!?::\w+::\]s?"                          # [::resource::], [::unit::]s
    r"|\[!?\w+\](?:s|\d+)?"                      # [Food], [House]s, [!Lore], [OwlHero]0
    r"|\{\w+\}"                                  # {Tech}, {Building}
    r")"
)

# Parenthesized pure-Latin/Norse expressions (Wikipedia-style names like "(Freya's Blessing)", "(Hold The Line!)")
# Must NOT contain <, >, ::, or [ INSIDE the parentheses (bounded to [^)]*!)
_PAREN_LATIN_RE = re.compile(
    r"\((?![^)]*(?:<|>|::|\[))[A-Za-z\u00C0-\u024F][A-Za-z\u00C0-\u024F0-9\s'&.,!?:;\-/+%]*\)"
)

# Short parenthesized Persian/mixed notes like "(حداکثر ::percent_value2::)" to keep unbroken when wrapping
_PAREN_ANY_RE = re.compile(r"\([^()\n<>]+\)")

_PAIRED_TAG_RE = re.compile(r"<(font|b|i)(\b[^>]*)>((?:(?!</?(?:font|b|i)\b).)*?)</\1>", re.S)
_OUTER_TAG_RE = re.compile(r"^\s*(<(font|b|i)\b[^>]*>)(.*)(</\2>)\s*$", re.S)

_PERSIAN_RE = re.compile(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]")


def normalize_text(text: str) -> str:
    """Replace characters unsupported by Northgard's Noto/Vazirmatn bitmap/SDF fonts."""
    return text.translate(_CHAR_NORM)


def _visual_width(token: str) -> int:
    """Approximate visual character width of a token for clean line wrapping."""
    w = 0
    pos = 0
    for m in _ATOMIC_RE.finditer(token):
        plain = re.sub(r"<[^>]+>", "", token[pos:m.start()])
        w += len(plain)
        tok = m.group(0)
        if tok.startswith("<img"):
            w += 3
        elif tok.startswith("["):
            w += 8
        else:
            w += 4
        pos = m.end()
    plain = re.sub(r"<[^>]+>", "", token[pos:])
    w += len(plain)
    return w


def wrap_persian(text: str, max_chars: int) -> list[str]:
    """Wrap logical Persian text into lines <= max_chars without breaking tags, (English) names, or value+icon pairs."""
    if max_chars <= 0 or _visual_width(text) <= max_chars:
        return [text]

    # 1. Protect spaces inside paired HTML tags (<font ...>...</font>, <b>...</b>) innermost-first so tags never split across lines!
    def _protect_paired(m):
        return m.group(0).replace(" ", "\x01")
    safe = text
    for _ in range(6):
        nxt = _PAIRED_TAG_RE.sub(_protect_paired, safe)
        if nxt == safe:
            break
        safe = nxt

    # 2. Protect spaces inside any remaining single HTML tags (<img src="..."/>)
    def _protect_tag_spaces(m):
        return m.group(0).replace(" ", "\x01")
    safe = re.sub(r"<[^>]+>", _protect_tag_spaces, safe)

    # 3. Protect spaces inside Wikipedia-style parenthesized English names if they fit on one line
    def _protect_paren_latin(m):
        if len(m.group(0)) <= min(32, max_chars):
            return m.group(0).replace(" ", "\x01")
        return m.group(0)
    safe = _PAREN_LATIN_RE.sub(_protect_paren_latin, safe)

    # 3b. Protect short parenthesized Persian/variable notes (e.g. "(حداکثر ::percent_value2::)") so parens don't split across lines!
    def _protect_paren_any(m):
        if _visual_width(m.group(0)) <= max_chars:
            return m.group(0).replace(" ", "\x01")
        return m.group(0)
    safe = _PAREN_ANY_RE.sub(_protect_paren_any, safe)

    # 4. Bind number/variable + immediately following [Tag] so "+::value:: [Food]" stays together
    safe = re.sub(r"([+-]?(?:::\w+::|\d+%?))\s+(\[)", lambda m: m.group(1) + "\x01" + m.group(2), safe)

    words = safe.split(" ")

    lines = []
    cur = []
    cur_w = 0
    for w in words:
        w_restored = w.replace("\x01", " ")
        ww = _visual_width(w_restored)
        if cur and cur_w + 1 + ww > max_chars:
            lines.append(" ".join(cur))
            cur = [w_restored]
            cur_w = ww
        else:
            cur.append(w_restored)
            cur_w = (cur_w + 1 + ww) if cur_w else ww
    if cur:
        lines.append(" ".join(cur))

    return lines


def _shape_and_bidi_line(line: str, force_rtl: bool = False, _pool_start: int = 0) -> str:
    """Reshape Persian and apply BiDi (RTL) while preserving all Northgard tags, variables, and (English) parens."""
    if not line or not line.strip():
        return line

    line = normalize_text(line)

    # If line has no Persian/Arabic characters AND is not a continuation line of a Persian paragraph, leave untouched!
    if not force_rtl and not _PERSIAN_RE.search(line):
        return line

    placeholders = {}
    pool_idx = _pool_start

    def alloc(replacement: str) -> str:
        nonlocal pool_idx
        if pool_idx >= len(_RTL_POOL):
            raise RuntimeError(f"Placeholder pool exhausted on line: {line!r}")
        ch = _RTL_POOL[pool_idx]
        pool_idx += 1
        placeholders[ch] = replacement
        return ch

    # 1. Recursively handle paired HTML tags innermost-first (supports arbitrary nesting like <font>...<font>...</font>...</font>!)
    def repl_paired(m):
        tag_name, attrs, inner = m.group(1), m.group(2), m.group(3)
        processed_inner = _shape_and_bidi_line(inner, force_rtl=force_rtl, _pool_start=pool_idx)
        return alloc(f"<{tag_name}{attrs}>{processed_inner}</{tag_name}>")

    work = line
    for _ in range(8):
        nxt = _PAIRED_TAG_RE.sub(repl_paired, work)
        if nxt == work:
            break
        work = nxt

    # 2. Protect atomic tags (<img/>, ::var::, [Tag]s, {Var}, etc.)
    def repl_atomic(m):
        return alloc(m.group(0))

    work = _ATOMIC_RE.sub(repl_atomic, work)

    # 2b. Protect any remaining raw HTML open/close tags so BiDi never corrupts '<' / '>'
    work = re.sub(r"</?[a-zA-Z][^>]*>", repl_atomic, work)

    # 3. Protect parenthesized Latin/Norse expressions like "(Hold The Line!)" or "(Freya's Blessing)"
    #    so punctuation inside English parentheses never flips to the wrong side!
    def repl_paren_latin(m):
        return alloc(m.group(0))

    work = _PAREN_LATIN_RE.sub(repl_paren_latin, work)

    # 4. Reshape Persian letters & run BiDi with RTL base direction
    reshaped = _reshaper.reshape(work)
    visual = get_display(reshaped, base_dir="R")

    # 5. Restore placeholders iteratively (for nested paired tags)
    for _ in range(8):
        changed = False
        for ch, orig in placeholders.items():
            if ch in visual:
                visual = visual.replace(ch, orig)
                changed = True
        if not changed:
            break

    return visual


def fa_format(
    text: str,
    max_chars: int = 0,
    br: str = "\n",
    is_pipe_list: bool = False,
    align: str = "",
) -> str:
    """
    Full Persian localization pipeline for Northgard:
    - Normalizes unsupported glyphs (curly quotes, en-dash, ellipsis, NBSP)
    - Pipe-separated lists: process each item independently
    - Split on explicit line breaks (`br` = '\\n' or '<br/>')
    - Optional word-wrapping BEFORE BiDi (prevents backwards multi-line wrapping in Heaps!)
    - Tag-safe & Wikipedia-(English)-safe reshaping + BiDi (including continuation lines)
    - Optional `align` (e.g. 'multiline-right') wraps HtmlText blocks (both 1-line and multi-line) in <p align="...">...</p>
    """
    if not text:
        return text

    text = normalize_text(text)

    if is_pipe_list:
        return "|".join(fa_format(part, max_chars=0, br=br, is_pipe_list=False, align="") for part in text.split("|"))

    has_persian = bool(_PERSIAN_RE.search(text))
    paragraphs = text.split(br)
    out_lines = []
    for para in paragraphs:
        if not para.strip():
            out_lines.append("")
            continue
        # Peel full-paragraph outer wrapper tags (e.g. <font color="#W"><i>...</i></font>)
        # BEFORE wrapping so opening/closing tags stay balanced across wrapped lines!
        wrappers = []
        core = para
        while True:
            om = _OUTER_TAG_RE.match(core)
            if not om:
                break
            open_t, tname, inner, close_t = om.group(1), om.group(2), om.group(3), om.group(4)
            # Only peel if inner doesn't prematurely close the same tag
            if f"</{tname}>" in inner:
                break
            wrappers.append((open_t, close_t))
            core = inner
        para_rtl = bool(_PERSIAN_RE.search(core))
        wrapped = wrap_persian(core, max_chars) if max_chars > 0 else [core]
        shaped = [_shape_and_bidi_line(ln, force_rtl=para_rtl) for ln in wrapped]
        joined_para = br.join(shaped)
        for open_t, close_t in reversed(wrappers):
            joined_para = f"{open_t}{joined_para}{close_t}"
        out_lines.append(joined_para)

    result = br.join(out_lines)
    if align and has_persian:
        result = f'<p align="{align}">{result}</p>'
    return result


if __name__ == "__main__":
    samples = [
        ("Stag bonus 1", "با +::value:: [Food]، +::value1:: [Wood]، +::value2:: [Money] و +::value3:: [Lore] شروع می‌کنید.", 36, "\n", "multiline-right"),
        ("Stag bonus 2", "[HallOfPoetry] جایگزین [Tavern] می‌شود.", 36, "\n", "multiline-right"),
        ("Hold the line", "مقاومت کنید! (Hold The Line!)", 0, "\n", ""),
        ("Freya blessing", "برکت فریا (Freya's Blessing)", 0, "\n", ""),
        ("Jord Norse", "برکت یورد (Jörd's Blessing): به شما ::value0:: [Stone] و ::value1:: [Iron] می‌دهد.", 44, "\n", "multiline-right"),
        ("Victory colored", "نیروی نظامی خود را توسعه دهید و <font color=\"#R\">تالارهای شهر (Town Halls)</font> رقبا را نابود کنید.", 44, "\n", "multiline-right"),
        ("Tech tree btn", "<img src=\"/r/::resource::\"/> مشاهده درخت دانش", 0, "<br/>", ""),
        ("Pipe list", "سرکرده|تین|یارل|پادشاه", 0, "<br/>", ""),
        ("Curly quote norm", "پیمان نگهبان (Guardian’s Pact) — تست…", 0, "\n", ""),
        ("Max var paren", "حداکثر (+::percent_value1::) پس از کشتن دشمن.", 44, "\n", ""),
    ]
    for name, s, mc, br, al in samples:
        res = fa_format(s, max_chars=mc, br=br, is_pipe_list=(name == "Pipe list"), align=al)
        for tok in _ATOMIC_RE.findall(s):
            assert tok in res, f"MISSING TOKEN {tok} in {res}"
        for bad in ("\u2019", "\u2018", "\u201C", "\u201D", "\u2013", "\u2026"):
            assert bad not in res, f"BAD GLYPH {bad!r} in {res}"
        print(f"OK [{name}] -> {res!r}")

    hl = fa_format("مقاومت کنید! (Hold The Line!)")
    assert "(Hold The Line!)" in hl, f"Hold The Line! broken: {hl!r}"
    assert "(!Hold The Line)" not in hl, f"Punctuation flipped: {hl!r}"

    aligned = fa_format("سطر اول تست است\nسطر دوم کوتاه", align="multiline-right")
    assert aligned.startswith('<p align="multiline-right">') and aligned.endswith("</p>")

    # Regression tests for v4 fixes:
    # 1. _PAREN_LATIN_RE must match even when [Tag] or ::var:: appears later on the same line!
    same_line = "«مقاومت کنید!» (Hold The Line!) به شما ::value:: [Food] می‌دهد."
    assert _PAREN_LATIN_RE.findall(same_line) == ["(Hold The Line!)"], f"Regex failed: {_PAREN_LATIN_RE.findall(same_line)}"
    assert "(Hold The Line!)" in fa_format(same_line), "Same-line (English!) broken!"

    # 2. Single-line block with align="multiline-right" must ALSO get <p align="multiline-right"> (consistent with multi-line siblings)
    single_aligned = fa_format("[HallOfPoetry] جایگزین [Tavern] می‌شود.", max_chars=38, align="multiline-right")
    assert single_aligned.startswith('<p align="multiline-right">') and single_aligned.endswith("</p>"), f"Single-line align missing: {single_aligned!r}"

    # 3. Short parenthesized Persian note must not split parens across lines during wrapping
    paren_wrap = "نیروهای نظامی به ازای هر ::value:: [Money] در انبار، ::percent_value1:: حمله می‌گیرند (حداکثر ::percent_value2::)."
    pw_out = fa_format(paren_wrap, max_chars=46, align="multiline-right")
    for ln in pw_out.split("\n"):
        assert ln.count("(") == ln.count(")"), f"Unbalanced parens on wrapped line: {ln!r}"

    # 4. Continuation line without Persian chars still runs RTL BiDi
    cont_out = _shape_and_bidi_line("::percent_value3::).", force_rtl=True)
    assert cont_out.startswith(".("), f"Continuation line BiDi failed: {cont_out!r}"

    # 5. Two-line Military Path title keeps (English) intact on line 2
    two_ln = fa_format("خط مقدم دفاع\n(First Line of Defense)")
    assert two_ln.endswith("\n(First Line of Defense)"), f"2-line military title broken: {two_ln!r}"

    # 6. Nested paired HTML tags wrapping across lines stay strictly valid XML!
    import xml.etree.ElementTree as ET
    nested = '<font color="#W"><i>توضیحات ممکن است شامل ویژگی‌هایی باشد که قبیله شما به آن دسترسی ندارد.</i></font>'
    nested_out = fa_format(nested, max_chars=48, br="<br/>")
    ET.fromstring(f"<t>{nested_out}</t>")
    assert nested_out.startswith('<font color="#W"><i>') and nested_out.endswith("</i></font>"), f"Nested tags broken: {nested_out!r}"

    print("\nALL PERSIAN ENGINE TESTS PASSED!")
