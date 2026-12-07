#!/usr/bin/env python3
"""
apply.py - Stage 3 of survey-cleaner.

Reads intermediate.csv + translations.json and writes:
  master_clean.csv     one row per participant, English, the main deliverable
  responses_long.csv   one row per answer (participant, question_id, question, answer)
  codebook.md          every question with an id, its type and a quick summary
  open_answers.md      every open-text answer grouped by question, with participant ids
  cleaning_report.md   what was changed and why

The last three are shaped for AI: short ids to cite, no personal details, and the
open answers in one readable place so research-distiller can theme them.

Fails loudly if any string from to_translate.json lacks a translation, so a
half-finished translation can't silently corrupt the output. Use --no-translate
when everything is already in English.
"""

import argparse
import json
import os
import re
import sys

import pandas as pd

PINNED = ("source", "wave", "participant")
OPEN_HINT = re.compile(r"(why|what would|tell us|explain|describe|comment|anything else|"
                       r"other thoughts|feedback|warum|pourquoi|por qué|dlaczego|waarom)", re.I)


def load_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def split_options(v):
    return [p.strip() for p in re.split(r";\s|,\s", v) if p.strip()]


def question_type(values, header=""):
    """Rough type guess for the codebook. Good enough to point AI at the right tool."""
    vals = [v for v in values if v != ""]
    if not vals:
        return "empty"
    nums = pd.to_numeric(pd.Series(vals), errors="coerce")
    if nums.notna().mean() > 0.9:
        lo, hi = nums.min(), nums.max()
        if lo >= 0 and hi <= 10 and nums.dropna().nunique() <= 11:
            return f"scale {int(lo)}-{int(hi)}"
        return "number"
    distinct = len(set(vals))
    avg_len = sum(len(v) for v in vals) / len(vals)
    avg_words = sum(len(v.split()) for v in vals) / len(vals)
    if (distinct / len(vals) > 0.6 and avg_words >= 4) or (OPEN_HINT.search(header) and avg_words >= 2):
        return "open text"
    multi = sum(1 for v in vals if "; " in v or ", " in v) / len(vals)
    if distinct <= 15 or (avg_len < 30 and distinct <= max(15, len(vals) * 0.3)):
        return "multiple choice" if multi > 0.3 else "single choice"
    return "open text"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--no-translate", action="store_true",
                    help="everything is already English; skip translations.json")
    args = ap.parse_args()

    d = args.outdir
    inter_path = os.path.join(d, "intermediate.csv")
    cand_path = os.path.join(d, "to_translate.json")
    trans_path = os.path.join(d, "translations.json")
    needed = [inter_path, cand_path] + ([] if args.no_translate else [trans_path])
    for p in needed:
        if not os.path.exists(p):
            sys.exit(f"ERROR: missing required file {p}")

    df = pd.read_csv(inter_path, dtype=str, keep_default_na=False, encoding="utf-8")
    candidates = load_json(cand_path)
    id_to_src = {c["id"]: c["text"] for c in candidates}

    if args.no_translate:
        translations = {cid: src for cid, src in id_to_src.items()}
    else:
        translations = load_json(trans_path)
        missing = [cid for cid in id_to_src if cid not in translations]
        if missing:
            sys.exit(f"ERROR: {len(missing)} id(s) missing from translations.json "
                     f"(e.g. {missing[:5]}). Translate them and re-run.")

    text_map = {id_to_src[cid]: translations[cid] for cid in id_to_src}

    def tr(val):
        s = "" if val is None else str(val)
        return text_map.get(s.strip(), s)

    report = load_json(os.path.join(d, "prepare_report.json")) \
        if os.path.exists(os.path.join(d, "prepare_report.json")) else {}
    meta_cols = set(report.get("meta_columns", [])) | set(PINNED)

    n_cells_changed = 0
    answer_cols = [c for c in df.columns if c not in meta_cols]
    for c in answer_cols:
        new_col = df[c].map(tr)
        n_cells_changed += int((new_col != df[c]).sum())
        df[c] = new_col
    renames = {c: tr(c) for c in answer_cols}
    df = df.rename(columns=renames)
    answer_cols = [renames[c] for c in answer_cols]

    df.to_csv(os.path.join(d, "master_clean.csv"), index=False, encoding="utf-8")

    # ---- AI-ready files ----
    width = max(2, len(str(len(answer_cols))))
    qids = {c: f"Q{i + 1:0{width}d}" for i, c in enumerate(answer_cols)}
    types = {c: question_type(df[c].tolist(), c) for c in answer_cols}
    group_cols = [c for c in ("source", "wave") if c in df.columns and df[c].nunique() > 1]

    long_rows = []
    for _, row in df.iterrows():
        for c in answer_cols:
            if row[c] != "":
                long_rows.append({"participant": row["participant"],
                                  **{g: row[g] for g in group_cols},
                                  "question_id": qids[c], "question": c,
                                  "type": types[c], "answer": row[c]})
    pd.DataFrame(long_rows).to_csv(os.path.join(d, "responses_long.csv"),
                                   index=False, encoding="utf-8")

    cb = ["# Codebook", "",
          f"{len(df)} participants · {len(answer_cols)} questions"
          + (f" · groups: {', '.join(group_cols)}" if group_cols else ""), "",
          "| ID | Question | Type | Answered | Summary |", "|---|---|---|---|---|"]
    for c in answer_cols:
        vals = df[c][df[c] != ""]
        t = types[c]
        if t.startswith("scale") or t == "number":
            nums = pd.to_numeric(vals, errors="coerce").dropna()
            summary = f"mean {nums.mean():.2f}, median {nums.median():g}" if len(nums) else ""
        elif t == "multiple choice":
            top = pd.Series([o for v in vals for o in split_options(v)]).value_counts().head(3)
            summary = "; ".join(f"{k} ({v})" for k, v in top.items())
        elif "choice" in t:
            top = vals.value_counts().head(3)
            summary = "; ".join(f"{k} ({v})" for k, v in top.items())
        else:
            summary = "see open_answers.md"
        q = c.replace("|", "\\|")
        summary = summary.replace("|", "\\|")
        cb.append(f"| {qids[c]} | {q} | {t} | {len(vals)} of {len(df)} | {summary} |")
    with open(os.path.join(d, "codebook.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(cb) + "\n")

    oa = ["# Open answers", "",
          "Every free-text answer, grouped by question. Cite answers by participant id.", ""]
    open_cols = [c for c in answer_cols if types[c] == "open text"]
    for c in open_cols:
        vals = df[df[c] != ""]
        oa += [f"## {qids[c]}: {c}", "", f"{len(vals)} answers", ""]
        for _, row in vals.iterrows():
            tag = " · ".join([row["participant"]] + [row[g] for g in group_cols if row[g]])
            oa.append(f"- **{tag}:** {row[c]}")
        oa.append("")
    if not open_cols:
        oa.append("No open-text questions found.")
    with open(os.path.join(d, "open_answers.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(oa) + "\n")

    # ---- human report ----
    n_translated = sum(1 for cid, src in id_to_src.items()
                       if translations[cid].strip() != src.strip())
    lines = ["# Cleaning report", "", "## Summary", "",
             f"- Participants (rows): **{df.shape[0]}**",
             f"- Questions: **{len(answer_cols)}** "
             f"({sum(t == 'open text' for t in types.values())} open text)",
             f"- Columns in the clean file: **{df.shape[1]}**"]
    if report:
        lines += [f"- Merge mode: **{report.get('mode', '?')}** ({report.get('merge_strategy')})",
                  f"- Raw input: {report.get('rows_in', '?')} rows x {report.get('cols_in', '?')} columns",
                  f"- Participant key: `{report.get('participant_key')}`",
                  "- Personal details: " + ("removed (emails and phone numbers in answers masked)"
                                            if report.get("pii_removed") else "**kept**")]
        if report.get("sources"):
            lines.append(f"- Sources stacked: {', '.join(report['sources'])}")
    lines += [f"- Translation: " + ("skipped (marked as English)" if args.no_translate
                                    else f"{n_translated} of {len(id_to_src)} unique strings "
                                         f"translated to English"),
              f"- Cells and headers rewritten: **{n_cells_changed + sum(k != v for k, v in renames.items())}**", ""]
    if report.get("dropped"):
        lines += ["## Columns dropped", ""]
        lines += [f"- `{x['column']}`: {x['reason']}" for x in report["dropped"]]
        lines.append("")
    if report.get("renamed_headers"):
        lines += ["## Headers tidied", ""]
        lines += [f"- `{r['from']}` → `{r['to']}`" for r in report["renamed_headers"][:50]]
        if len(report["renamed_headers"]) > 50:
            lines.append(f"- and {len(report['renamed_headers']) - 50} more")
        lines.append("")
    if report.get("notes"):
        lines += ["## Notes and flags", ""] + [f"- {n}" for n in report["notes"]] + [""]
    lines += ["## Files", "",
              "- `master_clean.csv`: one row per participant, English. Open in Sheets or Excel.",
              "- `codebook.md`: every question with an id (Q01...), its type and a quick summary.",
              "- `open_answers.md`: all free-text answers by question. Hand this to research-distiller.",
              "- `responses_long.csv`: one answer per row, easiest for AI and pivot tables.",
              "- `translations.json`: original → English for every string, to check a translation.",
              "", "Spot-check a few rows against the raw export before trusting the file."]
    with open(os.path.join(d, "cleaning_report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"master_clean.csv   : {df.shape[0]} rows x {df.shape[1]} cols")
    print(f"questions          : {len(answer_cols)} ({len(open_cols)} open text)")
    print(f"translated strings : {n_translated} / {len(id_to_src)}")
    print("wrote              : codebook.md, open_answers.md, responses_long.csv, cleaning_report.md")


if __name__ == "__main__":
    main()
