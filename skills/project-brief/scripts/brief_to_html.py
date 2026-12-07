#!/usr/bin/env python3
"""Turn a project brief written in markdown into styled HTML for Google Docs.

Usage:  python3 brief_to_html.py brief.md > brief.html

Usage:  python3 brief_to_html.py brief.md --style classic-serif > brief.html

The look comes from a style file in ../styles/ (fonts, colors, sizes, borders).
"garret" is the default. Copy one to make your own.

Upload the HTML with the Drive connector's create_file (contentMimeType
"text/html") and Drive converts it into a Google Doc that keeps the styling,
with the Quick summary in a shaded box.

Handles: # / ## / ### headings, paragraphs, "- " bullets, **bold**,
[links](url), `code`, and pipe tables. Standard library only.
"""
import argparse
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STYLES_DIR = os.path.join(os.path.dirname(HERE), "styles")
DEFAULT_STYLE = "garret"

# Filled by load_style(). Keys: BODY, P, H1, H2, H3, STATUS, TABLE, TD, TH, BOX_TD, UL, LI
S = {}


def load_style(name_or_path):
    """Read a style file: a name in styles/ (e.g. "garret") or a path to a .json file."""
    path = name_or_path if name_or_path.endswith(".json") else os.path.join(STYLES_DIR, name_or_path + ".json")
    st = json.load(open(path, encoding="utf-8"))
    body = f"font-family:'{st['body_font']}';font-size:{st['body_size']}pt;line-height:1.4;color:{st['text']};"
    # No borders = white borders, so Docs doesn't fall back to its default black grid.
    line = "border:1pt solid #d9d9d9;" if st.get("table_borders") else "border:1pt solid #ffffff;"
    td = body + f"font-size:{st['table_size']}pt;line-height:1.2;" + line + "padding:2pt 8pt;vertical-align:top;"
    head = f"font-family:'{st['head_font']}';font-weight:700;color:{st['heading']};"
    S.update({
        "STYLE": st,
        "BODY": body,
        "P": body + "margin:0 0 6pt 0;",
        "H1": head + "font-size:26pt;margin:0 0 4pt 0;",
        "H2": head + "font-size:15pt;margin:18pt 0 6pt 0;page-break-after:avoid;",
        "H3": head + "font-size:12pt;margin:12pt 0 4pt 0;page-break-after:avoid;",
        "STATUS": f"font-family:'{st['body_font']}';font-size:9pt;color:{st['muted']};margin:0 0 12pt 0;",
        "TABLE": "border-collapse:collapse;width:100%;page-break-inside:avoid;" + line,
        "TD": td,
        "TH": td + f"background-color:{st['table_header']};font-weight:700;",
        "BOX_TD": body + "border:1pt solid #ffffff;" + f"background-color:{st['summary_box']};padding:10pt 14pt;",
        "UL": "margin:0 0 6pt 0;padding-left:18pt;",
        "LI": body + "margin:0 0 2pt 0;",
    })
    return st


SUMMARY_HEADINGS = {"quick summary", "summary"}


def inline(text):
    """Escape, then apply **bold**, [links](url) and `code`."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return text


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render_table(rows):
    rows = [r for r in rows if not re.match(r"^\s*\|?\s*:?-{2,}", r)]  # drop |---| lines
    cells = [split_row(r) for r in rows]
    out = [f'<table style="{S["TABLE"]}">']
    # A header like "| | |" means a label/value table: no header row, bold labels.
    keyvalue = all(c == "" for c in cells[0])
    for i, row in enumerate(cells):
        if keyvalue and i == 0:
            continue
        out.append('<tr style="page-break-inside:avoid;">')
        for j, c in enumerate(row):
            if not keyvalue and i == 0:
                out.append(f'<td style="{S["TH"]}">{inline(c)}</td>')
            elif keyvalue and j == 0:
                out.append(f'<td style="{S["TD"]}width:32%;"><b>{inline(c)}</b></td>')
            else:
                out.append(f'<td style="{S["TD"]}">{inline(c)}</td>')
        out.append("</tr>")
    out.append("</table>")
    return "\n".join(out)


def render_blocks(lines):
    """Render a list of markdown lines (no headings at h1/h2 level handled here)."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            out.append(render_table(block))
            continue
        if re.match(r"^[-*] ", s):
            out.append(f'<ul style="{S["UL"]}">')
            while i < len(lines) and re.match(r"^\s*[-*] ", lines[i]):
                item = re.sub(r"^\s*[-*] ", "", lines[i])
                out.append(f'<li style="{S["LI"]}">{inline(item)}</li>')
                i += 1
            out.append("</ul>")
            continue
        if s.startswith("### "):
            out.append(f'<h3 style="{S["H3"]}">{inline(s[4:])}</h3>')
        else:
            out.append(f'<p style="{S["P"]}">{inline(s)}</p>')
        i += 1
    return out


def convert(md):
    lines = md.splitlines()
    # Skip fenced code markers if the brief was pasted with them.
    lines = [l for l in lines if not l.strip().startswith("```")]
    body = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("# "):
            body.append(f'<h1 style="{S["H1"]}">{inline(s[2:])}</h1>')
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            # The short lines under the title: the one-liner, then the status line.
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith("#"):
                t = lines[i].strip()
                style = S["STATUS"] if t.lower().startswith("status") else S["P"] + "font-size:12pt;"
                body.append(f'<p style="{style}">{inline(t)}</p>')
                i += 1
            continue
        if s.startswith("## "):
            title = s[3:].strip()
            body.append(f'<h2 style="{S["H2"]}">{inline(title)}</h2>')
            i += 1
            section = []
            while i < len(lines) and not re.match(r"^#{1,2} ", lines[i].strip()):
                section.append(lines[i])
                i += 1
            blocks = render_blocks(section)
            if title.lower() in SUMMARY_HEADINGS and blocks:
                body.append(f'<table style="{S["TABLE"]}"><tr><td style="{S["BOX_TD"]}">')
                body.extend(blocks)
                body.append("</td></tr></table>")
            else:
                body.extend(blocks)
            continue
        if s:
            body.extend(render_blocks([lines[i]]))
        i += 1
    return (
        '<html><head><meta charset="utf-8"></head>'
        f'<body style="{S["BODY"]}">\n' + "\n".join(body) + "\n</body></html>\n"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Markdown brief to styled HTML for Google Docs.")
    ap.add_argument("brief", nargs="?", help="markdown file (default: stdin)")
    ap.add_argument("--style", default=DEFAULT_STYLE,
                    help="style name in styles/ or a path to a .json style file (default: garret)")
    args = ap.parse_args()
    st = load_style(args.style)
    src = open(args.brief, encoding="utf-8").read() if args.brief else sys.stdin.read()
    sys.stdout.write(convert(src))
    # Docs can't take heavy weights from HTML; tell the caller what to set after upload.
    sys.stderr.write(f"title: {st['head_font']} weight {st.get('title_weight', 700)}\n")
