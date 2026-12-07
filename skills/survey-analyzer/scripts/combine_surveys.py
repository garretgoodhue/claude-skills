#!/usr/bin/env python3
"""
combine_surveys.py — combine several survey CSVs into one workbook.

For a questionnaire run across multiple waves or markets (optionally in different
languages), this aligns the questions across files, applies an optional English
glossary, and writes ONE multi-tab .xlsx plus a combined JSON. All per-file math
reuses analyze_survey.py, so every number matches a single-file run exactly.

Alignment
  --align position  (default) the i-th question lines up across files. Use this
                    for the same survey translated into different languages, where
                    column names differ but order is identical.
  --align name      questions line up by identical column name. Use this for the
                    same-language survey repeated across waves.

Glossary (optional, --glossary file.json) — all keys optional:
  {
    "brands": [ {"name":"Site A","country":"DE","flag":"🇩🇪"}, ... ],  // in input-file order
    "likert_labels": [ "English label for Likert Q1", ... ],            // by position
    "option_labels": { "original answer (any language)": "English", ... },
    "categorical_titles": { "0": "Improvement Priorities", "1": "Awareness" }
  }
Without a glossary, original column text is used as-is and brands are named from
file names — so the tool still combines, just untranslated.

Run `python combine_surveys.py --help`.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_survey import (classify_columns, to_likert_numeric, _is_blank,
                            build_confidence, _norm, _is_junk_value)

SCALE = ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]


# --------------------------------------------------------------------------- #
# Aggregation
# --------------------------------------------------------------------------- #

def aggregate(files, glossary, align):
    """Return everything the workbook needs, aligned across files."""
    brands_cfg = glossary.get("brands")
    likert_labels = glossary.get("likert_labels", [])
    option_labels = {_norm(k): v for k, v in glossary.get("option_labels", {}).items()}
    titled = glossary.get("categorical_titles", {})

    def opt_en(v):
        return option_labels.get(_norm(v), str(v).strip())

    brands, per = [], []
    for idx, path in enumerate(files):
        df = pd.read_csv(path, dtype=str); df.columns = [c.strip() for c in df.columns]
        cl = classify_columns(df)
        if brands_cfg and idx < len(brands_cfg):
            b = brands_cfg[idx]
        else:
            b = {"name": Path(path).stem, "country": "", "flag": ""}
        brands.append(b)
        cdf, csum = build_confidence(df, cl)
        rec = {"likert": [], "dist": [], "categorical": [], "n_total": int(len(df)),
               "conf": csum, "conf_min_n": int(cdf["n"].min()) if not cdf.empty else 0,
               "conf_avg_n": int(round(cdf["n"].mean())) if not cdf.empty else 0,
               "likert_cols": cl["likert"], "categorical_cols": cl["categorical"]}
        for col in cl["likert"]:
            vals = to_likert_numeric(df[col]).dropna()
            n = int(len(vals))
            counts = vals.value_counts()
            rec["likert"].append((col, round(float(vals.mean()), 2) if n else None,
                                  round(float(vals.std(ddof=1)), 2) if n > 1 else 0.0, n))
            rec["dist"].append(([round(100*int(counts.get(k,0))/n,1) if n else 0.0
                                 for k in range(1,6)], n))
        for col in cl["categorical"]:
            nb = df[col][~_is_blank(df[col])].map(opt_en)
            # Filter out UUIDs and technical artifacts
            nb = nb[~nb.map(_is_junk_value)]
            # Group all "Other: ..." responses into a single "Other" category
            nb = nb.map(lambda v: "Other" if str(v).lower().startswith("other:") else v)
            vc = nb.value_counts(); tot = int(len(nb))
            rec["categorical"].append((col, {o: round(100*int(c)/tot,1) for o,c in vc.items()}, tot))
        per.append(rec)

    # Align by position or by name
    n_likert = max(len(p["likert"]) for p in per)
    likert_rows = []
    for i in range(n_likert):
        if align == "name":
            # match the i-th label of file 0 across files by name
            name = per[0]["likert"][i][0] if i < len(per[0]["likert"]) else None
            label = likert_labels[i] if i < len(likert_labels) else (name or f"Q{i+1}")
            row = {"label": label, "means": [], "dist": []}
            for p in per:
                hit = next((x for x in zip(p["likert"], p["dist"]) if x[0][0] == name), None)
                row["means"].append(hit[0][1] if hit else None)
                row["dist"].append(hit[1] if hit else ([0]*5, 0))
        else:  # position
            label = likert_labels[i] if i < len(likert_labels) else (
                per[0]["likert"][i][0] if i < len(per[0]["likert"]) else f"Q{i+1}")
            row = {"label": label, "means": [], "dist": []}
            for p in per:
                row["means"].append(p["likert"][i][1] if i < len(p["likert"]) else None)
                row["dist"].append(p["dist"][i] if i < len(p["dist"]) else ([0]*5, 0))
        likert_rows.append(row)

    # Categorical positions (by position alignment)
    n_cat = max(len(p["categorical"]) for p in per)
    cat_positions = []
    include = sorted((int(k) for k in titled), key=int) if titled else list(range(n_cat))
    for pos in include:
        if pos >= n_cat:
            continue
        title = titled.get(str(pos)) or (
            per[0]["categorical"][pos][0] if pos < len(per[0]["categorical"]) else f"Categorical Q{pos+1}")
        # union of options across brands, ordered by total frequency
        tally = {}
        per_brand = []
        for p in per:
            d = p["categorical"][pos][1] if pos < len(p["categorical"]) else {}
            nt = p["categorical"][pos][2] if pos < len(p["categorical"]) else 0
            per_brand.append((d, nt))
            for o, pct in d.items():
                tally[o] = tally.get(o, 0) + pct
        options = sorted(tally, key=lambda o: -tally[o])
        cat_positions.append({"title": title, "options": options, "per_brand": per_brand})

    return brands, per, likert_rows, cat_positions


# --------------------------------------------------------------------------- #
# Workbook
# --------------------------------------------------------------------------- #

def build_workbook(out_path, title, brands, per, likert_rows, cat_positions):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.formatting.rule import ColorScaleRule
    from openpyxl.utils import get_column_letter

    A = "Arial"
    HFILL = PatternFill("solid", fgColor="1F3864")
    HFONT = Font(name=A, bold=True, color="FFFFFF")
    TITLE = Font(name=A, bold=True, size=14, color="1F3864")
    SUB = Font(name=A, italic=True, size=9, color="808080")
    BOLD = Font(name=A, bold=True, size=10)
    BODY = Font(name=A, size=10)
    thin = Side(style="thin", color="D9D9D9")
    BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
    CTR = Alignment(horizontal="center", vertical="center")
    WRAP = Alignment(horizontal="left", vertical="center", wrap_text=True)
    LEFT = Alignment(horizontal="left", vertical="center")

    def bl(b):  # flagged brand label
        return f"{b['flag']} {b['name']}".strip()

    def header(ws, row, headers):
        for j, h in enumerate(headers):
            c = ws.cell(row=row, column=1+j, value=h)
            c.fill = HFILL; c.font = HFONT; c.alignment = CTR; c.border = BORDER

    wb = Workbook()
    names = [bl(b) for b in brands]

    # Overview
    ws = wb.active; ws.title = "📊 Overview"
    ws["A1"] = title; ws["A1"].font = TITLE
    ws["A2"] = "Combined quantitative results. Likert 1–5; means on valid responses only. Questions shown in English where a glossary was supplied."
    ws["A2"].font = SUB
    header(ws, 4, ["Brand", "Country", "Total responses", "Avg valid n", "Overall Likert mean"])
    for i, (b, p) in enumerate(zip(brands, per)):
        r = 5+i
        om = round(float(np.mean([m for _, m, _, _ in p["likert"] if m is not None])), 2) if p["likert"] else None
        for j, v in enumerate([bl(b), f"{b['flag']} {b['country']}".strip(), p["n_total"], p["conf_avg_n"], om]):
            c = ws.cell(row=r, column=1+j, value=v); c.border = BORDER
            c.font = BOLD if j == 0 else BODY; c.alignment = LEFT if j == 0 else CTR
    tot = 4 + len(brands)
    ws.cell(row=tot+1, column=1, value="All brands").font = BOLD
    ac = ws.cell(row=tot+1, column=5, value=f"=AVERAGE(E5:E{tot})"); ac.font = BOLD; ac.alignment = CTR
    for col, w in zip("ABCDE", [22, 12, 16, 14, 20]): ws.column_dimensions[col].width = w
    ws.freeze_panes = "A5"

    # Likert Means
    ws = wb.create_sheet("📈 Likert Means")
    ws["A1"] = "Likert Means by Brand"; ws["A1"].font = TITLE
    ws["A2"] = "Average rating (1–5). Red = lower, green = higher."; ws["A2"].font = SUB
    header(ws, 4, ["Question"] + names + ["Average"])
    for i, row in enumerate(likert_rows):
        r = 5+i
        qc = ws.cell(row=r, column=1, value=row["label"]); qc.font = BODY; qc.alignment = WRAP; qc.border = BORDER
        for j, m in enumerate(row["means"]):
            c = ws.cell(row=r, column=2+j, value=m); c.font = BODY; c.alignment = CTR; c.border = BORDER; c.number_format = "0.00"
        avg = ws.cell(row=r, column=2+len(brands), value=f"=AVERAGE(B{r}:{get_column_letter(1+len(brands))}{r})")
        avg.font = BOLD; avg.alignment = CTR; avg.border = BORDER; avg.number_format = "0.00"
    ws.conditional_formatting.add(f"B5:{get_column_letter(1+len(brands))}{4+len(likert_rows)}",
        ColorScaleRule(start_type="num", start_value=1, start_color="F8696B",
                       mid_type="num", mid_value=3, mid_color="FFEB84",
                       end_type="num", end_value=5, end_color="63BE7B"))
    ws.column_dimensions["A"].width = 52
    for j in range(len(brands)+1): ws.column_dimensions[get_column_letter(2+j)].width = 15
    ws.freeze_panes = "B5"

    # Likert Distribution
    ws = wb.create_sheet("📋 Response Distribution")
    ws["A1"] = "Likert Response Distribution (%)"; ws["A1"].font = TITLE
    ws["A2"] = "Share of valid responses at each scale point. Rows sum to ~100%."; ws["A2"].font = SUB
    header(ws, 4, ["Question", "Brand"] + SCALE + ["n"])
    r = 5
    for row in likert_rows:
        for bj, b in enumerate(brands):
            pcts, n = row["dist"][bj]
            ws.cell(row=r, column=1, value=row["label"] if bj == 0 else "").font = BODY
            ws.cell(row=r, column=1).alignment = WRAP; ws.cell(row=r, column=1).border = BORDER
            bc = ws.cell(row=r, column=2, value=bl(b)); bc.font = BODY; bc.alignment = LEFT; bc.border = BORDER
            for k, pct in enumerate(pcts):
                c = ws.cell(row=r, column=3+k, value=(pct or 0)/100); c.font = BODY; c.alignment = CTR; c.border = BORDER; c.number_format = "0.0%"
            nc = ws.cell(row=r, column=8, value=n); nc.font = BODY; nc.alignment = CTR; nc.border = BORDER
            r += 1
    ws.column_dimensions["A"].width = 46; ws.column_dimensions["B"].width = 20
    for col in "CDEFG": ws.column_dimensions[col].width = 15
    ws.column_dimensions["H"].width = 7
    ws.freeze_panes = "C5"

    # One tab per categorical position
    for cat in cat_positions:
        safe = re.sub(r"[^\w ]", "", cat["title"])[:28] or "Categorical"
        ws = wb.create_sheet(f"🗂 {safe}"[:31])
        ws["A1"] = cat["title"]; ws["A1"].font = TITLE
        ws["A2"] = "Share choosing each option, per brand."; ws["A2"].font = SUB
        header(ws, 4, ["Option"] + names)
        for i, opt in enumerate(cat["options"]):
            r = 5+i
            oc = ws.cell(row=r, column=1, value=opt); oc.font = BODY; oc.alignment = WRAP; oc.border = BORDER
            for j, (d, _) in enumerate(cat["per_brand"]):
                c = ws.cell(row=r, column=2+j, value=d.get(opt, 0)/100); c.font = BODY; c.alignment = CTR; c.border = BORDER; c.number_format = "0.0%"
        nrow = 5+len(cat["options"])
        ws.cell(row=nrow, column=1, value="n (respondents)").font = SUB
        for j, (_, nt) in enumerate(cat["per_brand"]):
            ws.cell(row=nrow, column=2+j, value=nt).font = SUB
        if cat["options"]:
            ws.conditional_formatting.add(f"B5:{get_column_letter(1+len(brands))}{4+len(cat['options'])}",
                ColorScaleRule(start_type="num", start_value=0, start_color="FFFFFF",
                               end_type="num", end_value=0.45, end_color="ED7D31"))
        ws.column_dimensions["A"].width = 38
        for j in range(len(brands)): ws.column_dimensions[get_column_letter(2+j)].width = 15
        ws.freeze_panes = "B5"

    # Confidence
    ws = wb.create_sheet("🔎 Confidence")
    ws["A1"] = "Result Confidence (reliability, not arithmetic)"; ws["A1"].font = TITLE
    ws["A2"] = "Rated from sample size and how cleanly answers read. High ≥80, Medium 60–79, Low 40–59."; ws["A2"].font = SUB
    header(ws, 4, ["Brand", "Rating", "Score /100", "Avg valid n", "Smallest n", "Main note"])
    band_fill = {"High": "C6EFCE", "Medium": "FFEB9C", "Low": "FFC7CE", "Very low": "FF9999"}
    band_font = {"High": "006100", "Medium": "9C6500", "Low": "9C0006", "Very low": "9C0006"}
    for i, (b, p) in enumerate(zip(brands, per)):
        r = 5+i; cs = p["conf"]; rating = cs["overall_rating"]
        note = next((fl for fl in cs["flags"] if fl != "no data-quality concerns detected"),
                    "No data-quality concerns detected")
        for j, v in enumerate([bl(b), rating, cs["overall_score"], p["conf_avg_n"], p["conf_min_n"], note]):
            c = ws.cell(row=r, column=1+j, value=v); c.border = BORDER
            c.font = BODY if j else BOLD
            c.alignment = WRAP if j == 5 else (CTR if 1 <= j <= 4 else LEFT)
            if j == 1:
                c.fill = PatternFill("solid", fgColor=band_fill.get(rating, "FFFFFF"))
                c.font = Font(name=A, bold=True, color=band_font.get(rating, "000000"))
    for col, w in zip("ABCDEF", [22, 12, 12, 14, 12, 60]): ws.column_dimensions[col].width = w
    ws.freeze_panes = "A5"

    wb.save(out_path)
    return wb.sheetnames


def build_combined_json(title, brands, per, likert_rows, cat_positions):
    return {
        "meta": {"title": title, "generated_at": datetime.now(timezone.utc).isoformat(),
                 "brands": [b["name"] for b in brands], "n_brands": len(brands)},
        "by_brand": [
            {"brand": b["name"], "country": b.get("country", ""),
             "total_responses": p["n_total"],
             "confidence": p["conf"]["overall_score"], "rating": p["conf"]["overall_rating"]}
            for b, p in zip(brands, per)
        ],
        "likert_means": [
            {"question": row["label"],
             "by_brand": {brands[j]["name"]: row["means"][j] for j in range(len(brands))}}
            for row in likert_rows
        ],
        "categorical": [
            {"title": cat["title"],
             "options": [{"label": o,
                          "by_brand": {brands[j]["name"]: cat["per_brand"][j][0].get(o, 0)
                                       for j in range(len(brands))}} for o in cat["options"]]}
            for cat in cat_positions
        ],
    }


def main():
    ap = argparse.ArgumentParser(description="Combine several survey CSVs into one translated, multi-tab workbook.")
    ap.add_argument("csvs", nargs="+", help="Survey CSV files, in the same order as glossary 'brands'.")
    ap.add_argument("--glossary", help="JSON glossary: brands, likert_labels, option_labels, categorical_titles.")
    ap.add_argument("--align", choices=["position", "name"], default="position",
                    help="How to line questions up across files (default: position).")
    ap.add_argument("--output", default="output", help="Output folder (default: output).")
    ap.add_argument("--title", default="Survey — Combined Results", help="Workbook title.")
    ap.add_argument("--workbook-name", default="survey_results_combined.xlsx", help="Output .xlsx filename.")
    args = ap.parse_args()

    for c in args.csvs:
        if not Path(c).exists():
            sys.exit(f"CSV not found: {c}")
    glossary = {}
    if args.glossary:
        if not Path(args.glossary).exists():
            sys.exit(f"Glossary not found: {args.glossary}")
        glossary = json.loads(Path(args.glossary).read_text())

    brands, per, likert_rows, cat_positions = aggregate(args.csvs, glossary, args.align)
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    xlsx = out / args.workbook_name
    tabs = build_workbook(xlsx, args.title, brands, per, likert_rows, cat_positions)
    combined = build_combined_json(args.title, brands, per, likert_rows, cat_positions)
    (out / "combined_data.json").write_text(json.dumps(combined, indent=2, ensure_ascii=False))

    print(f"Combined {len(args.csvs)} files → {xlsx}")
    print(f"  tabs: {tabs}")
    print(f"  wrote {out / 'combined_data.json'}")
    print("\nResult confidence by brand:")
    for b, p in zip(brands, per):
        cs = p["conf"]
        print(f"  {b['flag']} {b['name']:<18} {cs['overall_rating']:<7} {cs['overall_score']}/100")


if __name__ == "__main__":
    main()
