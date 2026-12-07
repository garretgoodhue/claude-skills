#!/usr/bin/env python3
"""Turn a project brief written in markdown into styled HTML for Google Docs.

Usage:  python3 brief_to_html.py brief.md > brief.html

Upload the HTML with the Drive connector's create_file (contentMimeType
"text/html") and Drive converts it into a Google Doc that keeps the styling:
Fraunces headings, Inter body, black and grey only, tables with a shaded
header and no borders, and the Quick summary in a shaded box.

Handles: # / ## / ### headings, paragraphs, "- " bullets, **bold**,
[links](url), `code`, and pipe tables. Standard library only.
"""
import html
import re
import sys

# Brand: garret-portfolio/site/DESIGN.md
HEAD_FONT = "Fraunces"
BODY_FONT = "Inter"
SITE_BLACK = "#212121"   # headings
INK = "#171717"          # body text
MUTED = "#525252"        # status line, secondary text
SHADE = "#f2f2f2"        # table header rows
BOX = "#f7f7f7"          # summary box
WHITE = "#ffffff"

BODY = f"font-family:'{BODY_FONT}';font-size:11pt;line-height:1.4;color:{INK};"
P = BODY + "margin:0 0 6pt 0;"
H1 = f"font-family:'{HEAD_FONT}';font-weight:900;font-size:26pt;color:{SITE_BLACK};margin:0 0 4pt 0;"
H2 = f"font-family:'{HEAD_FONT}';font-weight:700;font-size:15pt;color:{SITE_BLACK};margin:20pt 0 6pt 0;"
H3 = f"font-family:'{HEAD_FONT}';font-weight:700;font-size:12pt;color:{SITE_BLACK};margin:12pt 0 4pt 0;"
STATUS = f"font-family:'{BODY_FONT}';font-size:9pt;color:{MUTED};margin:0 0 12pt 0;"
# Borders are set to white so Docs doesn't fall back to its default black grid.
NOLINE = f"border:1pt solid {WHITE};"
TABLE = f"border-collapse:collapse;width:100%;{NOLINE}"
TD = BODY + "font-size:10pt;" + NOLINE + "padding:5pt 8pt;vertical-align:top;"
TH = TD + f"background-color:{SHADE};font-weight:700;"
BOX_TD = BODY + "font-size:10pt;" + NOLINE + f"background-color:{BOX};padding:12pt 14pt;"
UL = "margin:0 0 6pt 0;padding-left:18pt;"
LI = BODY + "margin:0 0 2pt 0;"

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
    out = [f'<table style="{TABLE}">']
    # A header like "| | |" means a label/value table: no header row, bold labels.
    keyvalue = all(c == "" for c in cells[0])
    for i, row in enumerate(cells):
        if keyvalue and i == 0:
            continue
        out.append("<tr>")
        for j, c in enumerate(row):
            if not keyvalue and i == 0:
                out.append(f'<td style="{TH}">{inline(c)}</td>')
            elif keyvalue and j == 0:
                out.append(f'<td style="{TD}width:32%;"><b>{inline(c)}</b></td>')
            else:
                out.append(f'<td style="{TD}">{inline(c)}</td>')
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
            out.append(f'<ul style="{UL}">')
            while i < len(lines) and re.match(r"^\s*[-*] ", lines[i]):
                item = re.sub(r"^\s*[-*] ", "", lines[i])
                out.append(f'<li style="{LI}">{inline(item)}</li>')
                i += 1
            out.append("</ul>")
            continue
        if s.startswith("### "):
            out.append(f'<h3 style="{H3}">{inline(s[4:])}</h3>')
        else:
            out.append(f'<p style="{P}">{inline(s)}</p>')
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
            body.append(f'<h1 style="{H1}">{inline(s[2:])}</h1>')
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            # The short lines under the title: the one-liner, then the status line.
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith("#"):
                t = lines[i].strip()
                style = STATUS if t.lower().startswith("status") else P + "font-size:12pt;"
                body.append(f'<p style="{style}">{inline(t)}</p>')
                i += 1
            continue
        if s.startswith("## "):
            title = s[3:].strip()
            body.append(f'<h2 style="{H2}">{inline(title)}</h2>')
            i += 1
            section = []
            while i < len(lines) and not re.match(r"^#{1,2} ", lines[i].strip()):
                section.append(lines[i])
                i += 1
            blocks = render_blocks(section)
            if title.lower() in SUMMARY_HEADINGS and blocks:
                body.append(f'<table style="{TABLE}"><tr><td style="{BOX_TD}">')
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
        f'<body style="{BODY}">\n' + "\n".join(body) + "\n</body></html>\n"
    )


if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    sys.stdout.write(convert(src))
