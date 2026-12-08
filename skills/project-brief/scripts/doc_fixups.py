#!/usr/bin/env python3
"""Build the one update_doc call that finishes a brief after it's uploaded.

Google Docs drops a few things when it imports HTML. This reads the doc
(the JSON that read_doc returns, saved to a file) and prints the requests that
put them back:
  - the title in the style's heavy weight (e.g. Fraunces Black)
  - no table row splits across a page (so the summary box stays whole)
  - table header rows repeat when a table runs onto the next page

Usage:  python3 doc_fixups.py read_doc.json [--style default] > requests.json
Then pass the printed list as `requests` to update_doc.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STYLES_DIR = os.path.join(os.path.dirname(HERE), "styles")


def utf16_len(s):
    return len(s.encode("utf-16-le")) // 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("doc_json")
    ap.add_argument("--style", default="default")
    args = ap.parse_args()

    path = args.style if args.style.endswith(".json") else os.path.join(STYLES_DIR, args.style + ".json")
    st = json.load(open(path, encoding="utf-8"))
    raw = json.load(open(args.doc_json, encoding="utf-8"))
    doc = raw.get("content", raw)
    tab = doc["tabs"][0]["documentTab"] if "tabs" in doc else doc
    body = tab["body"]["content"]

    reqs = []
    for el in body:
        p = el.get("paragraph")
        if p and p.get("paragraphStyle", {}).get("namedStyleType") == "HEADING_1":
            text = "".join(e.get("textRun", {}).get("content", "") for e in p["elements"]).rstrip("\n")
            weight = st.get("title_weight", 700)
            if text and weight != 700:
                reqs.append({"updateTextStyle": {
                    "range": {"startIndex": el["startIndex"], "endIndex": el["startIndex"] + utf16_len(text)},
                    "textStyle": {"weightedFontFamily": {"fontFamily": st["head_font"], "weight": weight}},
                    "fields": "weightedFontFamily"}})
            break

    for n, el in enumerate(body):
        t = el.get("table")
        if not t:
            continue
        loc = {"index": el["startIndex"]}
        # Keep the heading and any intro line right above a table on the same page as it.
        k = n - 1
        while k >= 0 and "paragraph" in body[k] and k >= n - 3:
            reqs.append({"updateParagraphStyle": {
                "range": {"startIndex": body[k]["startIndex"], "endIndex": body[k]["endIndex"]},
                "paragraphStyle": {"keepWithNext": True},
                "fields": "keepWithNext"}})
            if body[k]["paragraph"].get("paragraphStyle", {}).get("namedStyleType", "").startswith("HEADING"):
                break
            k -= 1
        reqs.append({"updateTableRowStyle": {
            "tableStartLocation": loc,
            "rowIndices": list(range(t["rows"])),
            "tableRowStyle": {"preventOverflow": True},
            "fields": "preventOverflow"}})
        # A table with a real header row (shaded first row, more than one row) repeats it on the next page.
        first = t["tableRows"][0]["tableCells"][0].get("tableCellStyle", {})
        rgb = first.get("backgroundColor", {}).get("color", {}).get("rgbColor", {})
        hexed = "#%02x%02x%02x" % tuple(round(rgb.get(k, 0) * 255) for k in ("red", "green", "blue")) if rgb else ""
        if t["rows"] > 1 and hexed.lower() == st["table_header"].lower():
            reqs.append({"pinTableHeaderRows": {"tableStartLocation": loc, "pinnedHeaderRowsCount": 1}})

    print(json.dumps(reqs, indent=1))


if __name__ == "__main__":
    main()
