#!/usr/bin/env python3
"""Converts the 4 Markdown course books into modern HTML -> PDF using
open-source fonts (Inter OFL-1.1 + DejaVu Sans Mono) and 2-pass TOC page numbers.
"""

import html
import pathlib
import re
import subprocess
import sys
import pdfplumber
from pypdf import PdfReader

MID_DIR = pathlib.Path("artifacts/file_generation/ttl=63d/intermediate")
OUT_DIR = pathlib.Path("artifacts/file_generation/ttl=63d/output")
COMPILE_SCRIPT = "skills/pdf-processing/scripts/compile_and_render.py"

CSS = """
:root {
  --primary: #111827;
  --accent: #0f766e;
  --surface: #ffffff;
  --border: #d1d5db;
  --text: #1f2937;
  --muted: #6b7280;
  --bg: #fcfbf7;
}

@page {
  size: A4;
  margin: 18mm 17mm 20mm;
  background: var(--bg);
  @top-left {
    content: string(doc-header);
    font-family: 'Inter', sans-serif;
    font-size: 8.5pt;
    color: var(--muted);
  }
  @bottom-right {
    content: "Стр. " counter(page) " из " counter(pages);
    font-family: 'Inter', sans-serif;
    font-size: 8.5pt;
    color: var(--muted);
  }
}
@page :first {
  @top-left { content: none; }
  @bottom-right { content: none; }
}

*, *::before, *::after { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: transparent; }
body {
  font-family: 'Inter', sans-serif;
  font-size: 10.5pt;
  line-height: 1.55;
  color: var(--text);
}

.doc-header-str { string-set: doc-header attr(data-header); display: none; }

.cover-page {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: 14px;
  padding: 26mm 0 12mm 22px;
  border-left: 4px solid var(--accent);
  color: var(--primary);
  break-after: page;
}
.cover-badge {
  color: var(--accent);
  font-size: 9.5pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 2px;
}
.cover-page h1 {
  font-family: 'Caladea', 'DejaVu Serif', serif;
  font-size: 31pt;
  font-weight: 700;
  line-height: 1.14;
  margin: 0 0 6px 0;
  color: #111827;
}
.cover-subtitle {
  font-size: 12.5pt;
  line-height: 1.55;
  color: #4b5563;
  margin: 0 0 14px 0;
  max-width: 90%;
}
.cover-meta {
  border-top: 1.5px solid #d1d5db;
  padding-top: 12px;
  font-size: 9.5pt;
  color: #6b7280;
  max-width: 90%;
}

.toc-section { break-after: page; }
.toc-title {
  font-family: 'Caladea', 'DejaVu Serif', serif;
  font-size: 19pt;
  font-weight: 700;
  color: var(--primary);
  margin: 0 0 8px 0;
  padding-bottom: 4px;
  border-bottom: 2px solid var(--accent);
}
.toc-list { list-style: none; margin: 0; padding: 0; }
.toc-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  padding: 1px 0;
  border-bottom: 1px dotted #d1d5db;
  font-size: 8.4pt;
  line-height: 1.35;
}
.toc-item.lvl1 { font-weight: 700; color: var(--primary); margin-top: 1.5px; }
.toc-item.lvl2 { padding-left: 16px; color: #374151; }
.toc-item a { color: inherit; text-decoration: none; }
.toc-item a:hover { color: var(--accent); }
.toc-pg { font-variant-numeric: tabular-nums; color: var(--accent); font-weight: 600; flex-shrink: 0; }

.page-break { break-before: page; }

.stage-banner {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-left: 5px solid var(--accent);
  border-radius: 6px;
  padding: 13px 18px;
  margin: 24px 0 14px 0;
  break-after: avoid;
}
.stage-banner h1 {
  font-family: 'Caladea', 'DejaVu Serif', serif;
  font-size: 18pt;
  font-weight: 700;
  margin: 0;
  color: #111827;
}

h2 {
  font-family: 'Caladea', 'DejaVu Serif', serif;
  font-size: 14pt;
  font-weight: 700;
  color: #0f766e;
  margin: 18px 0 8px 0;
  padding-bottom: 4px;
  border-bottom: 1.5px solid #d1d5db;
  break-after: avoid;
}
h3 {
  font-family: 'Caladea', 'DejaVu Serif', serif;
  font-size: 11.8pt;
  font-weight: 700;
  color: #111827;
  margin: 14px 0 6px 0;
  break-after: avoid;
}

p { margin: 0 0 9px 0; }
ul, ol { margin: 0 0 10px 0; padding-left: 20px; }
li { margin-bottom: 3.5px; }

code {
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8.8pt;
  background: #f3f4f6;
  color: #111827;
  padding: 1px 4px;
  border-radius: 3px;
  border: 1px solid #e5e7eb;
}

a { color: #0f766e; text-decoration: underline; }

.callout {
  background: #f0fdfa;
  border-left: 3.5px solid #0f766e;
  border-radius: 0 6px 6px 0;
  padding: 10px 14px;
  margin: 10px 0;
  break-inside: avoid;
}
.callout.warn {
  background: #fef2f2;
  border-left-color: #dc2626;
}

.code-wrap {
  border: 1px solid #d1d5db;
  border-radius: 6px;
  overflow: hidden;
  margin: 10px 0;
  background: #ffffff;
  break-inside: avoid;
}
.code-head {
  background: #f3f4f6;
  color: #374151;
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8pt;
  padding: 4px 12px;
  border-bottom: 1px solid #d1d5db;
  display: flex;
  justify-content: space-between;
}
.code-body {
  background: #ffffff;
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8.6pt;
  line-height: 1.44;
  padding: 9px 12px;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  color: #111827;
}
.code-body.dark {
  background: #111827;
  color: #e5e7eb;
}
.code-head.out-head { background: #ecfdf5; color: #065f46; border-bottom: 1px solid #a7f3d0; }
.code-head.inp-head { background: #f0fdfa; color: #115e59; border-bottom: 1px solid #99f6e4; }
.code-head.err-head { background: #fef2f2; color: #991b1b; border-bottom: 1px solid #fecaca; }
.code-body.out {
  background: #f9fafb;
  border-left: 3.5px solid #059669;
  color: #065f46;
}
.code-body.inp {
  background: #f0fdfa;
  border-left: 3.5px solid #0f766e;
  color: #115e59;
}
.code-body.err {
  background: #fef2f2;
  border-left: 3.5px solid #dc2626;
  color: #7f1d1d;
}

.kw { color: #0f766e; font-weight: 700; }
.cmt { color: #6b7280; font-style: italic; }

table {
  width: 100%;
  border-collapse: collapse;
  margin: 10px 0;
  font-size: 9.2pt;
  break-inside: auto;
}
tr { break-inside: avoid; }
th {
  background: #f3f4f6;
  border-bottom: 2px solid #0f766e;
  color: #111827;
  text-align: left;
  padding: 6px 8px;
  font-weight: 700;
}
td {
  padding: 6px 8px;
  border-bottom: 1px solid #e5e7eb;
  vertical-align: top;
  overflow-wrap: anywhere;
}
tbody tr:nth-child(even) { background: #f9fafb; }

.card-box {
  border: 1px solid #e5e7eb;
  border-radius: 6px;
  background: #ffffff;
  padding: 10px 14px;
  margin: 11px 0;
  break-inside: avoid;
  page-break-inside: avoid;
}
.card-box ul, .card-box li { break-inside: avoid; page-break-inside: avoid; }
.card-box h3 { margin: 0 0 5px 0; font-family: 'Caladea', 'DejaVu Serif', serif; font-size: 11.5pt; }
.card-box.task {
  border-top: 3px solid #b45309;
}
.card-box.task h3 { color: #b45309; }
.card-box.practice {
  border-top: 3px solid #059669;
}
.card-box.practice h3 { color: #065f46; }
.card-box.check {
  border-top: 3px solid #0f766e;
}
.card-box.check h3 { color: #0f766e; }
"""


DARK_CSS = """
:root {
  --primary: #f8fafc;
  --accent: #38bdf8;
  --surface: #1e293b;
  --border: #334155;
  --text: #e2e8f0;
  --muted: #94a3b8;
  --bg: #0f172a;
}

@page {
  size: A4;
  margin: 18mm 17mm 20mm;
  background: var(--bg);
  @top-left {
    content: string(doc-header);
    font-family: 'Inter', sans-serif;
    font-size: 8.5pt;
    color: var(--muted);
  }
  @bottom-right {
    content: "Стр. " counter(page) " из " counter(pages);
    font-family: 'Inter', sans-serif;
    font-size: 8.5pt;
    color: var(--muted);
  }
}
@page :first {
  @top-left { content: none; }
  @bottom-right { content: none; }
}

*, *::before, *::after { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: transparent; }
body {
  font-family: 'Inter', sans-serif;
  font-size: 10.5pt;
  line-height: 1.55;
  color: var(--text);
}

.doc-header-str { string-set: doc-header attr(data-header); display: none; }

.cover-page {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: 14px;
  padding: 26mm 0 12mm 22px;
  border-left: 4px solid var(--accent);
  color: var(--primary);
  break-after: page;
}
.cover-badge {
  color: var(--accent);
  font-size: 9.5pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 2px;
}
.cover-page h1 {
  font-family: 'Inter Display', 'Inter', sans-serif;
  font-size: 31pt;
  font-weight: 800;
  line-height: 1.14;
  margin: 0 0 6px 0;
  color: #f8fafc;
}
.cover-subtitle {
  font-size: 12.5pt;
  line-height: 1.55;
  color: #94a3b8;
  margin: 0 0 14px 0;
  max-width: 90%;
}
.cover-meta {
  border-top: 1.5px solid #334155;
  padding-top: 12px;
  font-size: 9.5pt;
  color: #94a3b8;
  max-width: 90%;
}

.toc-section { break-after: page; }
.toc-title {
  font-family: 'Inter Display', 'Inter', sans-serif;
  font-size: 19pt;
  font-weight: 800;
  color: var(--primary);
  margin: 0 0 8px 0;
  padding-bottom: 4px;
  border-bottom: 2px solid var(--accent);
}
.toc-list { list-style: none; margin: 0; padding: 0; }
.toc-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  padding: 1px 0;
  border-bottom: 1px dotted #334155;
  font-size: 8.4pt;
  line-height: 1.35;
}
.toc-item.lvl1 { font-weight: 700; color: #f8fafc; margin-top: 1.5px; }
.toc-item.lvl2 { padding-left: 16px; color: #cbd5e1; }
.toc-item a { color: inherit; text-decoration: none; }
.toc-item a:hover { color: var(--accent); }
.toc-pg { font-variant-numeric: tabular-nums; color: var(--accent); font-weight: 600; flex-shrink: 0; }

.page-break { break-before: page; }

.stage-banner {
  background: #1e293b;
  border: 1px solid #334155;
  border-left: 5px solid var(--accent);
  border-radius: 8px;
  padding: 13px 18px;
  margin: 24px 0 14px 0;
  break-after: avoid;
}
.stage-banner h1 {
  font-family: 'Inter Display', 'Inter', sans-serif;
  font-size: 18pt;
  font-weight: 800;
  margin: 0;
  color: #f8fafc;
}

h2 {
  font-family: 'Inter Display', 'Inter', sans-serif;
  font-size: 14pt;
  font-weight: 700;
  color: #38bdf8;
  margin: 18px 0 8px 0;
  padding-bottom: 4px;
  border-bottom: 1.5px solid #334155;
  break-after: avoid;
}
h3 {
  font-family: 'Inter Display', 'Inter', sans-serif;
  font-size: 11.8pt;
  font-weight: 700;
  color: #f8fafc;
  margin: 14px 0 6px 0;
  break-after: avoid;
}

p { margin: 0 0 9px 0; }
ul, ol { margin: 0 0 10px 0; padding-left: 20px; }
li { margin-bottom: 3.5px; }

code {
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8.8pt;
  background: #1e293b;
  color: #7dd3fc;
  padding: 1px 4px;
  border-radius: 4px;
  border: 1px solid #334155;
}

a { color: #38bdf8; text-decoration: underline; }

.callout {
  background: #1e293b;
  border-left: 4px solid #38bdf8;
  border-radius: 0 8px 8px 0;
  padding: 10px 14px;
  margin: 10px 0;
  break-inside: avoid;
}
.callout.warn {
  background: #2b161b;
  border-left-color: #f87171;
}

.code-wrap {
  border: 1px solid #334155;
  border-radius: 8px;
  overflow: hidden;
  margin: 10px 0;
  background: #020617;
  break-inside: avoid;
}
.code-head {
  background: #1e293b;
  color: #94a3b8;
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8pt;
  padding: 4px 12px;
  border-bottom: 1px solid #334155;
  display: flex;
  justify-content: space-between;
}
.code-body {
  background: #020617;
  font-family: 'DejaVu Sans Mono', monospace;
  font-size: 8.6pt;
  line-height: 1.44;
  padding: 9px 12px;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  color: #e2e8f0;
}
.code-body.dark {
  background: #020617;
  color: #e2e8f0;
}
.code-head.out-head { background: #064e3b; color: #a7f3d0; border-bottom: 1px solid #065f46; }
.code-head.inp-head { background: #0c2d48; color: #7dd3fc; border-bottom: 1px solid #1e3a8a; }
.code-head.err-head { background: #450a0a; color: #fca5a5; border-bottom: 1px solid #7f1d1d; }
.code-body.out {
  background: #062c1e;
  border-left: 4px solid #34d399;
  color: #6ee7b7;
}
.code-body.inp {
  background: #0c233a;
  border-left: 4px solid #38bdf8;
  color: #7dd3fc;
}
.code-body.err {
  background: #2b161b;
  border-left: 4px solid #f87171;
  color: #fca5a5;
}

.kw { color: #38bdf8; font-weight: 700; }
.cmt { color: #64748b; font-style: italic; }

table {
  width: 100%;
  border-collapse: collapse;
  margin: 10px 0;
  font-size: 9.2pt;
  break-inside: auto;
}
tr { break-inside: avoid; }
th {
  background: #1e293b;
  border-bottom: 2px solid #38bdf8;
  color: #f8fafc;
  text-align: left;
  padding: 6px 8px;
  font-weight: 700;
}
td {
  padding: 6px 8px;
  border-bottom: 1px solid #334155;
  vertical-align: top;
  overflow-wrap: anywhere;
}
tbody tr:nth-child(even) { background: #131c31; }

.card-box {
  border: 1px solid #334155;
  border-radius: 8px;
  background: #1e293b;
  padding: 10px 14px;
  margin: 11px 0;
  break-inside: avoid;
  page-break-inside: avoid;
}
.card-box ul, .card-box li { break-inside: avoid; page-break-inside: avoid; }
.card-box h3 { margin: 0 0 5px 0; font-family: 'Inter Display', 'Inter', sans-serif; font-size: 11.5pt; }
.card-box.task {
  border-left: 4px solid #fbbf24;
}
.card-box.task h3 { color: #fbbf24; }
.card-box.practice {
  border-left: 4px solid #34d399;
}
.card-box.practice h3 { color: #34d399; }
.card-box.check {
  border-left: 4px solid #38bdf8;
}
.card-box.check h3 { color: #38bdf8; }
"""

JAVA_KW = r"\b(public|class|static|void|int|double|float|long|boolean|char|byte|short|if|else|switch|case|default|yield|for|while|do|break|continue|return|new|import|package|try|catch|finally|throw|throws|extends|implements|interface|enum|abstract|final|this|super|instanceof|record|sealed|permits|var)\b"
PY_KW = r"\b(def|class|return|if|elif|else|for|while|break|continue|in|not|and|or|is|None|True|False|import|from|as|try|except|finally|raise|with|yield|lambda|async|await|pass)\b"


def highlight_code(code: str, lang: str) -> str:
    lines_out = []
    for raw_line in code.splitlines():
        esc = html.escape(raw_line)
        if lang == "java":
            # Split comment if any (outside quotes roughly)
            idx = esc.find("//")
            if idx != -1 and "http" not in esc[max(0, idx - 6):idx + 2]:
                head, tail = esc[:idx], esc[idx:]
                head = re.sub(JAVA_KW, r'<span class="kw">\1</span>', head)
                esc = f'{head}<span class="cmt">{tail}</span>'
            else:
                esc = re.sub(JAVA_KW, r'<span class="kw">\1</span>', esc)
        elif lang == "python":
            idx = esc.find("#")
            if idx != -1:
                head, tail = esc[:idx], esc[idx:]
                head = re.sub(PY_KW, r'<span class="kw">\1</span>', head)
                esc = f'{head}<span class="cmt">{tail}</span>'
            else:
                esc = re.sub(PY_KW, r'<span class="kw">\1</span>', esc)
        lines_out.append(esc)
    return "\n".join(lines_out)



def split_table_row(line: str) -> list[str]:
    s = line.strip().strip("|")
    cells = []
    cur = []
    in_code = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
            cur.append(ch)
        elif ch == "|" and not in_code:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells

def fmt_inline(text: str, lang: str = 'ru') -> str:
    # Extract code spans first so bold/italic don't touch inside them
    code_spans = []
    def _save_code(m):
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(code_spans)-1}\x00"

    s = re.sub(r"`([^`]+)`", _save_code, text)
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

    # Wire hint links & self-check key links
    m_hint = re.search(r"(?:Подсказки:\s*см\.\s*Приложение А,\s*Задание|Hints:\s*see\s*Appendix A,\s*Task)\s*(\d{3})\.?", s)
    if m_hint:
        num = m_hint.group(1)
        s = f'<a href="#hint-{num}">{s}</a>'

    m_key = re.search(r"(?:Ключи к ответам:\s*см\.\s*Приложение [ДЕ],\s*|Answer keys:\s*see\s*Appendix [DEF],\s*)((?:Этап[ы]?|Stages?)\s+[\d–-]+)", s)
    if m_key:
        k_id = re.sub(r"[^0-9]+", "-", m_key.group(1)).strip("-")
        s = f'<a href="#key-{k_id}">{s}</a>'

    for idx, chtml in enumerate(code_spans):
        s = s.replace(f"\x00CODE{idx}\x00", chtml)
    return s


def parse_frontmatter(text: str):
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"')
            return meta, text[end + 5:]
    return meta, text


def md_to_html(md_text: str, toc_pages: dict[str, int] | None = None, theme: str = 'light', ui_lang: str = 'ru'):
    meta, body = parse_frontmatter(md_text)
    lines = body.splitlines()
    html_parts = []
    toc_entries = []  # (level, id, plain_title)

    # Cover page
    title = html.escape(meta.get("title", "Курс программирования"))
    subtitle = html.escape(meta.get("subtitle", ""))
    author = html.escape(meta.get("author", ""))
    date = html.escape(meta.get("date", "2026"))
    header = html.escape(meta.get("header", title))

    html_parts.append(f'<div class="doc-header-str" data-header="{header}"></div>')
    html_parts.append(f"""
    <div class="cover-page">
      <div class="cover-badge">{author} · {date}</div>
      <h1>{title}</h1>
      <p class="cover-subtitle">{subtitle}</p>
      <div class="cover-meta">{'Practical "Course" from Zero to Junior+' if ui_lang == "en" else "Практический «курс» с нуля до Junior+"}</div>
    </div>
    """)

    # Placeholder for TOC
    toc_placeholder_idx = len(html_parts)
    html_parts.append("<!--TOC_HERE-->")

    sec_counter = 0
    in_app_a = False
    in_keys = False
    i = 0
    active_card = None  # None, 'task', 'practice', 'check'

    def close_card():
        nonlocal active_card
        if active_card:
            html_parts.append("</div>")
            active_card = None

    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if s == "<!-- pagebreak -->":
            close_card()
            pass  # natural flow
            i += 1
            continue

        if s.startswith("```"):
            lang = s[3:].strip().lower() or "text"
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            code_str = "\n".join(code_lines)
            if lang in ("java", "python", "sql", "file"):
                lbl = "Java 17" if lang == "java" else ("Python 3" if lang == "python" else lang.upper())
                fname = "Main.java" if lang == "java" else ("main.py" if lang == "python" else "Файл")
                hl = highlight_code(code_str, lang)
                html_parts.append(f'<div class="code-wrap"><div class="code-head"><span>{fname}</span><span>{lbl}</span></div><div class="code-body">{hl}</div></div>')
            elif lang == "terminal":
                t_lbl = "Terminal" if ui_lang == "en" else "Терминал"
                html_parts.append(f'<div class="code-wrap"><div class="code-head"><span>{t_lbl}</span><span>CLI</span></div><div class="code-body dark">{html.escape(code_str)}</div></div>')
            elif lang == "output":
                html_parts.append(f'<div class="code-wrap"><div class="code-head out-head"><span>{"Expected Output" if ui_lang == "en" else "Пример вывода"}</span><span>Output</span></div><div class="code-body out">{html.escape(code_str)}</div></div>')
            elif lang == "input":
                html_parts.append(f'<div class="code-wrap"><div class="code-head inp-head"><span>{"Sample Input" if ui_lang == "en" else "Пример ввода (с клавиатуры)"}</span><span>Input</span></div><div class="code-body inp">{html.escape(code_str)}</div></div>')
            elif lang == "error":
                html_parts.append(f'<div class="code-wrap"><div class="code-head err-head"><span>{"Error Example" if ui_lang == "en" else "Пример ошибки"}</span><span>Error</span></div><div class="code-body err">{html.escape(code_str)}</div></div>')
            else:
                html_parts.append(f'<div class="code-wrap"><div class="code-head"><span>{"Text" if ui_lang == "en" else "Текст"}</span><span>TXT</span></div><div class="code-body">{html.escape(code_str)}</div></div>')
            continue

        if s.startswith("# ") and not s.startswith("## "):
            close_card()
            sec_counter += 1
            sec_id = f"sec-{sec_counter}"
            raw_h = s[2:].strip()
            if raw_h.startswith(("Приложение А", "Appendix A")): in_app_a = True; in_keys = False
            elif raw_h.startswith(("Приложение Б", "Appendix B")): in_app_a = False
            elif ("Ключи к «Проверь себя»" in raw_h) or ("Answer Keys" in raw_h): in_keys = True; in_app_a = False
            elif raw_h.startswith(("Приложение Ж", "Приложение З", "Appendix F", "Appendix G", "Appendix H")) or ("Путь знаний" in raw_h) or ("Словарь частых ошибок" in raw_h) or ("Knowledge Path" in raw_h) or ("Error Dictionary" in raw_h): in_keys = False
            toc_entries.append((1, sec_id, re.sub(r"\*\*(.+?)\*\*", r"\1", re.sub(r"`([^`]+)`", r"\1", raw_h))))
            html_parts.append(f'<div class="stage-banner" id="{sec_id}"><h1>{fmt_inline(raw_h)}</h1></div>')
            i += 1
            continue

        if s.startswith("## "):
            close_card()
            sec_counter += 1
            sec_id = f"sec-{sec_counter}"
            raw_h = s[3:].strip()
            toc_entries.append((2, sec_id, re.sub(r"\*\*(.+?)\*\*", r"\1", re.sub(r"`([^`]+)`", r"\1", raw_h))))
            html_parts.append(f'<h2 id="{sec_id}">{fmt_inline(raw_h)}</h2>')
            i += 1
            continue

        if s.startswith("### "):
            close_card()
            raw_h = s[4:].strip()
            if raw_h.startswith(("Задание ", "Task ")):
                active_card = "task"
                html_parts.append(f'<div class="card-box task"><h3>{fmt_inline(raw_h)}</h3>')
            elif raw_h.startswith(("Мини-практика", "Mini-Practice")):
                active_card = "practice"
                html_parts.append(f'<div class="card-box practice"><h3>{fmt_inline(raw_h)}</h3>')
            elif raw_h.startswith(("Проверь себя", "Check Yourself")):
                active_card = "check"
                html_parts.append(f'<div class="card-box check"><h3>{fmt_inline(raw_h)}</h3>')
            else:
                html_parts.append(f'<h3>{fmt_inline(raw_h)}</h3>')
            i += 1
            continue

        if s.startswith("> "):
            close_card()
            bq_lines = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                bq_lines.append(lines[i].strip()[2:])
                i += 1
            bq_text = " ".join(bq_lines)
            cls = "callout warn" if ("Внимание" in bq_text[:30] or "Warning" in bq_text[:30]) else "callout"
            html_parts.append(f'<div class="{cls}">{fmt_inline(bq_text)}</div>')
            continue

        if s.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|") and "---" in lines[i + 1]:
            close_card()
            headers = split_table_row(s)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i]))
                i += 1
            ths = "".join(f"<th>{fmt_inline(h)}</th>" for h in headers)
            trs = ""
            for r in rows:
                tds = "".join(f"<td>{fmt_inline(c)}</td>" for c in r)
                trs += f"<tr>{tds}</tr>"
            html_parts.append(f"<table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>")
            continue

        if s.startswith("- "):
            items = []
            while i < len(lines) and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("  - ")):
                cur = lines[i].strip()
                item_txt = cur[2:] if cur.startswith("- ") else cur[4:]
                anchor_attr = ""
                if in_app_a:
                    m_t = re.match(r"^\*\*(?:Задание|Task)\s+(\d{3})\b", item_txt)
                    if m_t:
                        anchor_attr = f' id="hint-{m_t.group(1)}"'
                elif in_keys:
                    m_k = re.match(r"^\*\*((?:Этап[ы]?|Stages?)\s+[\d–-]+):", item_txt)
                    if m_k:
                        k_id = re.sub(r"[^0-9]+", "-", m_k.group(1)).strip("-")
                        anchor_attr = f' id="key-{k_id}"'
                items.append(f"<li{anchor_attr}>{fmt_inline(item_txt)}</li>")
                i += 1
            html_parts.append(f"<ul>{''.join(items)}</ul>")
            continue

        if re.match(r"^\d+\.\s+", s):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_txt = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{fmt_inline(item_txt)}</li>")
                i += 1
            html_parts.append(f"<ol>{''.join(items)}</ol>")
            continue

        if s == "":
            i += 1
            continue

        # Normal paragraph
        p_lines = [s]
        i += 1
        while i < len(lines):
            ns = lines[i].strip()
            if not ns or ns.startswith(("#", "```", "> ", "- ", "|", "<!--")) or re.match(r"^\d+\.\s+", ns):
                break
            p_lines.append(ns)
            i += 1
        html_parts.append(f"<p>{fmt_inline(' '.join(p_lines))}</p>")

    close_card()

    # Render TOC
    toc_items_html = []
    for lvl, sec_id, sec_title in toc_entries:
        pg = str(toc_pages.get(sec_title, "?")) if toc_pages else "?"
        toc_items_html.append(
            f'<li class="toc-item lvl{lvl}"><a href="#{sec_id}">{html.escape(sec_title)}</a><span class="toc-pg">{pg}</span></li>'
        )
    toc_html = f'<div class="toc-section"><div class="toc-title">{"Table of Contents" if ui_lang == "en" else "Содержание"}</div><ul class="toc-list">{"".join(toc_items_html)}</ul></div>'
    html_parts[toc_placeholder_idx] = toc_html

    full_html = f"""<!DOCTYPE html>
<html lang="ru">
<head><meta charset="utf-8"><style>{(DARK_CSS if theme == 'dark' else CSS).replace('"Стр. " counter(page) " из " counter(pages)', '"Page " counter(page) " of " counter(pages)') if ui_lang == 'en' else (DARK_CSS if theme == 'dark' else CSS)}</style></head>
<body>{''.join(html_parts)}</body>
</html>"""
    return full_html, toc_entries


def find_toc_pages(pdf_path: pathlib.Path, toc_entries: list[tuple[int, str, str]]) -> dict[str, int]:
    pages_map: dict[str, int] = {}
    reader = PdfReader(str(pdf_path))
    dests = reader.named_destinations
    for _, sec_id, title in toc_entries:
        key = f"/{sec_id}" if f"/{sec_id}" in dests else sec_id
        if key in dests:
            pages_map[title] = reader.get_destination_page_number(dests[key]) + 1
    return pages_map



def compile_with_retry(html_path: pathlib.Path, pdf_path: pathlib.Path, max_tries: int = 4):
    for attempt in range(1, max_tries + 1):
        res = subprocess.run(["timeout", "-k", "5s", "90s", "python3", COMPILE_SCRIPT, str(html_path), str(pdf_path)], check=False)
        if pdf_path.exists() and res.returncode == 0:
            return
        print(f"Retrying compile ({attempt}/{max_tries}) for {pdf_path.name}...")

def build_book(md_files: list[str], out_pdf_name: str, theme: str = 'light', ui_lang: str = 'ru'):
    combined = "\n".join((MID_DIR / f).read_text(encoding="utf-8") for f in md_files)
    html_path = MID_DIR / f"{pathlib.Path(out_pdf_name).stem}.html"
    pdf_path = OUT_DIR / out_pdf_name

    # Pass 1: compile with '?' TOC numbers
    h1, toc_entries = md_to_html(combined, toc_pages=None, theme=theme, ui_lang=ui_lang)
    html_path.write_text(h1, encoding="utf-8")
    compile_with_retry(html_path, pdf_path)

    # Extract real page numbers
    toc_pages = find_toc_pages(pdf_path, toc_entries)

    # Pass 2: compile final PDF with exact page numbers
    h2, _ = md_to_html(combined, toc_pages=toc_pages, theme=theme, ui_lang=ui_lang)
    html_path.write_text(h2, encoding="utf-8")
    compile_with_retry(html_path, pdf_path)

    r = PdfReader(str(pdf_path))
    annots = sum(len(p.get("/Annots") or []) for p in r.pages)
    print(f"BUILT {out_pdf_name}: pages={len(r.pages)}, toc_mapped={len(toc_pages)}/{len(toc_entries)}, pdf_links={annots}")


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    theme = sys.argv[2] if len(sys.argv) > 2 else "light"
    books = {
        "java1": ([f"stage_{x}.md" for x in ["00_01","02","03","04","05","06","07","08","09","10","11","12","apps"]], "Java_для_новичка_полный_курс.pdf"),
        "java2": (["adv_13_14.md","adv_15_16.md","adv_17_18.md","adv_19_20.md","adv_21_24.md","adv_25_30.md","adv_31_32.md","adv_apps.md"], "Java_продвинутый_курс_Часть_2.pdf"),
        "py1": (["py1_e0_1.md","py1_e2_3.md","py1_e4_6.md","py1_e7_9.md","py1_e10_12.md","py1_apps_full.md"], "Python_для_новичка_Часть_1.pdf"),
        "py2": (["py2_e13_16.md","py2_e17_20.md","py2_e21_24.md","py2_e25_32.md","py2_apps_full.md"], "Python_продвинутый_курс_и_ИИ_Часть_2.pdf"),
        "java1_en": ([f"en/stage_{x}.md" for x in ["00_01","02","03","04","05","06","07","08","09","10","11","12","apps"]], "Java_17_Beginners_Part_1_EN.pdf"),
        "java2_en": ([f"en/{x}" for x in ["adv_13_14.md","adv_15_16.md","adv_17_18.md","adv_19_20.md","adv_21_24.md","adv_25_30.md","adv_31_32.md","adv_apps.md"]], "Java_Advanced_JuniorPlus_Part_2_EN.pdf"),
        "py1_en": ([f"en/{x}" for x in ["py1_e0_1.md","py1_e2_3.md","py1_e4_6.md","py1_e7_9.md","py1_e10_12.md","py1_apps_full.md"]], "Python_3_Beginners_Part_1_EN.pdf"),
        "py2_en": ([f"en/{x}" for x in ["py2_e13_16.md","py2_e17_20.md","py2_e21_24.md","py2_e25_32.md","py2_apps_full.md"]], "Python_Advanced_AI_JuniorPlus_Part_2_EN.pdf"),
    }
    for k, (files, out_name) in books.items():
        if only in ("all", k) or (only == "en" and k.endswith("_en")) or (only == "ru" and not k.endswith("_en")):
            out_f = out_name.replace(".pdf", "_dark.pdf") if theme == "dark" else out_name
            lang_mode = "en" if k.endswith("_en") else "ru"
            build_book(files, out_f, theme=theme, ui_lang=lang_mode)
