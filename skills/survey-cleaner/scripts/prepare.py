#!/usr/bin/env python3
"""
prepare.py - Stage 1 of survey-cleaner.

Reads raw survey export(s) from Google Forms, Useberry, Typeform, SurveyMonkey,
Microsoft Forms or any CSV/XLSX with one row per person, cleans them, and writes
what the translate + apply stages need.

Three merge shapes (auto-detected, override with --merge-mode):
  UNION  - several files = the SAME survey run in different markets, languages or
           waves. Rows are STACKED; columns are aligned BY POSITION (headers differ
           by language); each row is tagged with `source` + `wave`.
  JOIN   - one file with several sheets = different blocks of ONE study. Sheets
           are merged on the participant key into one row per person.
  SINGLE - one flat file. Cleaned as-is.

Personal details (emails, names, phone numbers) are removed by default so the
cleaned file is safe to hand to AI. Use --keep-pii to keep them.

Outputs (into --outdir):
  intermediate.csv     cleaned, ORIGINAL languages, the merged table
  to_translate.json    deduplicated candidate strings (cells + headers)
  prepare_report.json  machine-readable record of what happened
"""

import argparse
import glob
import json
import os
import re

import pandas as pd

# Metadata columns: never translated, kept at the front.
META_PATTERNS = re.compile(
    r"(particip|tester|respond|session|\buser\b|agent|\bid\b|"
    r"timestamp|start|complet|submit|finish|date|time|duration|device|os\b|browser|"
    r"screen|resolut|country|locale|language|status|source|segment|group ?& ?random|"
    r"url|link|recording|screenshot|\bwave\b|test[_ ]?version|\bscore\b)",
    re.IGNORECASE,
)
# Personal details: dropped unless --keep-pii.
PII_COLUMN = re.compile(
    r"(e-?mail|phone|telefon|mobile number|full name|first name|last name|surname|"
    r"vorname|nachname|^name$|your name|\bnom\b|prénom|nombre|street|address|adresse|"
    r"^ip$)",
    re.IGNORECASE,
)
EMAIL_IN_TEXT = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_IN_TEXT = re.compile(r"(?<![\d/:.])(?:\+\d[\d ()-]{7,}\d|0\d[\d ()-]{7,}\d)(?![\d/:])")
KEY_PATTERNS = re.compile(r"(session|particip|tester|respond|\buser\b|\bid\b)", re.IGNORECASE)
MISSING_TOKENS = {"", "n/a", "na", "-", "--", "null", "none", "nan", "undefined"}
LIST_CELL = re.compile(r"^\s*[\[\{].*[\]\}]\s*$", re.DOTALL)
PINNED = ("source", "wave", "participant")


def read_any(path, delimiter=None):
    """Return {sheet_name: DataFrame}. CSV -> single entry keyed 'data'."""
    ext = os.path.splitext(path)[1].lower()
    if ext in (".xlsx", ".xlsm", ".xls"):
        return {k: v.fillna("") for k, v in pd.read_excel(path, sheet_name=None, dtype=str).items()}
    if ext not in (".csv", ".tsv", ".txt"):
        raise SystemExit(f"ERROR: {os.path.basename(path)} is not a CSV or spreadsheet. "
                         "This skill only cleans tabular exports; send documents and "
                         "transcripts to research-distiller instead.")
    if delimiter is None:
        with open(path, "r", encoding="utf-8-sig", errors="replace") as fh:
            head = fh.readline()
        counts = {d: head.count(d) for d in (",", ";", "\t")}
        delimiter = max(counts, key=counts.get)
    df = pd.read_csv(path, dtype=str, sep=delimiter, encoding="utf-8-sig",
                     keep_default_na=False)
    return {"data": df}


def clean_header(h):
    h = str(h).replace("﻿", "").strip()
    h = re.sub(r"\s+", " ", h)
    # Useberry-style block ids: "Question - blk_3a9f".
    h = re.sub(r"\s*[-–]\s*(?:blk|block)[ _-]?[0-9a-z]+\s*$", "", h, flags=re.I)
    # Trailing hex ids like "(5f2a9c1e)". Must contain a digit, so grid labels such
    # as Google Forms' "Question [Facade]" are left alone.
    h = re.sub(r"\s*[-–]?\s*[\[\(]?(?=[0-9a-f]*\d)[0-9a-f]{6,}[\]\)]?\s*$", "", h, flags=re.I)
    return h.strip(" -–_")


def mask_text(s):
    s = EMAIL_IN_TEXT.sub("[email]", s)
    return PHONE_IN_TEXT.sub(lambda m: "[phone]" if sum(ch.isdigit() for ch in m.group()) >= 9
                             else m.group(), s)


def clean_cell(v, keep_pii=False):
    if v is None:
        return ""
    s = str(v).replace("﻿", "").strip()
    if s.lower() in MISSING_TOKENS:
        return ""
    if LIST_CELL.match(s):
        try:
            parsed = json.loads(s)
            if isinstance(parsed, list):
                s = "; ".join(str(x).strip() for x in parsed if str(x).strip())
            elif isinstance(parsed, dict):
                s = "; ".join(f"{k}: {v}" for k, v in parsed.items())
        except Exception:
            pass
    s = re.sub(r"\s+", " ", s)
    return s if keep_pii else mask_text(s)


def is_meta(col):
    return str(col) in PINNED or bool(META_PATTERNS.search(str(col)))


def find_key(df):
    best, best_score = None, -1.0
    n = max(len(df), 1)
    for c in df.columns:
        if not KEY_PATTERNS.search(str(c)):
            continue
        uniq = df[c].replace("", pd.NA).nunique(dropna=True) / n
        if uniq > best_score:
            best, best_score = c, uniq
    return best if best_score >= 0.5 else None


def source_from_filename(path):
    stem = os.path.splitext(os.path.basename(path))[0].lstrip("_")
    return stem or os.path.basename(path)


def wave_from_filename(path):
    # Matches T1 / W2 / wave3 in names like '___T1-abc.csv' or 'survey_wave2.csv'.
    m = re.search(r"(?<![A-Za-z0-9])(?:T|W|wave[ _-]?)(\d+)(?![0-9])",
                  os.path.basename(path), flags=re.I)
    return f"W{m.group(1)}" if m else ""


def block_prefix(col):
    c = str(col)
    return c.split(":")[0].strip() if ":" in c else ""


def merge_sheets_join(sheets, report):
    """JOIN multiple sheets of ONE study on the participant key (one row/person)."""
    if len(sheets) == 1:
        _, df = next(iter(sheets.items()))
        return df, find_key(df)
    keys = {name: find_key(df) for name, df in sheets.items()}
    shared = [k for k in keys.values() if k]
    if shared:
        key_name = max(set(shared), key=shared.count)
        merged = None
        for name, df in sheets.items():
            df = df.copy()
            k = keys[name]
            if k and k != key_name:
                df = df.rename(columns={k: key_name})
            df = df.rename(columns={c: (c if c == key_name else f"{name} — {c}")
                                    for c in df.columns})
            merged = df if merged is None else merged.merge(df, on=key_name, how="outer")
        report["merge_strategy"] = f"JOIN: outer-merged sheets on '{key_name}'"
        return merged.fillna(""), key_name
    report["merge_strategy"] = "JOIN fallback: sheets placed side by side (no shared key)"
    report["notes"].append("No shared participant key between sheets; rows were matched by order. Check this.")
    frames = [df.rename(columns={c: f"{name} — {c}" for c in df.columns})
              for name, df in sheets.items()]
    return pd.concat(frames, axis=1).fillna(""), None


def union_files(per_file, labels, report):
    """UNION: stack files that are the same survey in different languages or waves.

    Columns are aligned BY POSITION using the first file as the template, because
    headers are localized and won't match by name."""
    _, template_df = per_file[0]
    template_cols = list(template_df.columns)
    template_prefixes = [block_prefix(c) for c in template_cols]
    ncols = len(template_cols)

    stacked = []
    for idx, (path, df) in enumerate(per_file):
        src = labels[idx] if labels and idx < len(labels) else source_from_filename(path)
        cols = list(df.columns)
        if len(cols) != ncols or [block_prefix(c) for c in cols] != template_prefixes:
            report["notes"].append(
                f"'{os.path.basename(path)}' has a different structure from the first file "
                f"({len(cols)} vs {ncols} columns); aligned on the shared leading columns. "
                f"If it's a different survey, clean it on its own.")
            m = min(len(cols), ncols)
            df = df.iloc[:, :m].copy()
            df.columns = template_cols[:m]
        else:
            df = df.copy()
            df.columns = template_cols
        df.insert(0, "wave", wave_from_filename(path))
        df.insert(0, "source", src)
        stacked.append(df)

    combined = pd.concat(stacked, axis=0, ignore_index=True).fillna("")
    report["merge_strategy"] = (f"UNION: stacked {len(per_file)} files "
                                f"({len(combined)} rows) aligned by position")
    report["sources"] = [labels[i] if labels and i < len(labels) else source_from_filename(p)
                         for i, (p, _) in enumerate(per_file)]
    return combined, find_key(combined)


def drop_pii(df, report):
    keep = []
    for c in df.columns:
        if PII_COLUMN.search(str(c)) and c not in PINNED:
            report["dropped"].append({"column": c, "reason": "personal details (use --keep-pii to keep)"})
            continue
        keep.append(c)
    return df[keep]


def drop_junk(df, report):
    keep = []
    for c in df.columns:
        col = df[c]
        non_empty = col[col != ""]
        if len(non_empty) == 0:
            report["dropped"].append({"column": c, "reason": "fully empty"})
            continue
        if str(c).strip().lower().startswith("unnamed") and non_empty.nunique() <= 1:
            report["dropped"].append({"column": c, "reason": "unnamed index column"})
            continue
        if non_empty.nunique() == 1 and not is_meta(c) and len(df) > 1:
            report["dropped"].append(
                {"column": c, "reason": f"same value '{non_empty.iloc[0]}' in every row (flagged)"})
            continue
        keep.append(c)
    return df[keep]


def order_columns(df, key):
    pinned = [c for c in PINNED if c in df.columns]
    meta = [c for c in df.columns if c not in pinned and "—" not in str(c) and is_meta(c)]
    if key and key in meta:
        meta = [key] + [c for c in meta if c != key]
    ans = [c for c in df.columns if c not in pinned and c not in meta]
    return df[pinned + meta + ans], meta, ans


def collect_candidates(df, answer_cols):
    seen, out = set(), []

    def add(text):
        t = str(text).strip()
        if not t or t in seen:
            return
        if re.fullmatch(r"[\d\W_]+", t):
            return
        if re.match(r"^https?://", t) or t in ("[email]", "[phone]"):
            return
        seen.add(t)
        out.append(t)

    for c in answer_cols:
        add(c)
        for v in df[c].unique():
            add(v)
    return [{"id": f"t{i:04d}", "text": t} for i, t in enumerate(out)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+", help="raw export path(s); globs ok")
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--inspect", action="store_true", help="only print what's in the files")
    ap.add_argument("--merge-mode", default="auto", choices=["auto", "union", "join"])
    ap.add_argument("--labels", nargs="*", default=None,
                    help="friendly source label per input file (union mode), in file order")
    ap.add_argument("--participant-key", default=None)
    ap.add_argument("--delimiter", default=None)
    ap.add_argument("--keep-pii", action="store_true",
                    help="keep emails, names and phone numbers (removed by default)")
    args = ap.parse_args()

    paths = []
    for p in args.inputs:
        paths.extend(sorted(glob.glob(p)) if any(ch in p for ch in "*?[") else [p])
    if not paths:
        raise SystemExit("ERROR: no input files found.")

    if args.inspect:
        for i, path in enumerate(paths):
            for name, df in read_any(path, args.delimiter).items():
                tag = os.path.basename(path) + (f":{name}" if name != "data" else "")
                print(f"\n=== [{i}] {tag} === {df.shape[0]} rows x {df.shape[1]} cols")
                print(f"detected key: {find_key(df)} | source: {source_from_filename(path)}"
                      f" | wave: {wave_from_filename(path) or '-'}")
                for c in df.columns:
                    samples = [s for s in df[c].head(30).tolist() if str(s).strip()][:3]
                    role = ("PII (dropped)" if PII_COLUMN.search(str(c))
                            else "meta" if is_meta(c) else "answer")
                    print(f"  [{role}] {c!r}  e.g. {samples}")
        return

    report = {"inputs": paths, "dropped": [], "notes": [], "renamed_headers": [],
              "merge_strategy": None, "pii_removed": not args.keep_pii}

    mode = args.merge_mode
    if mode == "auto":
        mode = "union" if len(paths) > 1 else "join"

    if mode == "union":
        per_file = []
        for path in paths:
            sheets = read_any(path, args.delimiter)
            df, _ = merge_sheets_join(sheets, report) if len(sheets) > 1 \
                else (next(iter(sheets.values())), None)
            per_file.append((path, df))
        df, detected_key = union_files(per_file, args.labels, report)
    else:
        all_sheets = {}
        for path in paths:
            for name, sdf in read_any(path, args.delimiter).items():
                label = name if len(paths) == 1 else f"{os.path.basename(path)}:{name}"
                all_sheets[label] = sdf
        df, detected_key = merge_sheets_join(all_sheets, report)

    key = args.participant_key or detected_key
    rows_in, cols_in = df.shape

    new_cols = {}
    for c in df.columns:
        cleaned = clean_header(c)
        if cleaned != str(c):
            report["renamed_headers"].append({"from": str(c), "to": cleaned})
        new_cols[c] = cleaned
    df = df.rename(columns=new_cols)
    if df.columns.duplicated().any():
        seen, fixed = {}, []
        for c in df.columns:
            if c in seen:
                seen[c] += 1
                fixed.append(f"{c} ({seen[c]})")
            else:
                seen[c] = 0
                fixed.append(c)
        df.columns = fixed

    if not args.keep_pii:
        df = drop_pii(df, report)
    # Mask emails and phone numbers in answers only; metadata like timestamps stays as is.
    for c in df.columns:
        df[c] = df[c].map(lambda v, m=is_meta(c): clean_cell(v, args.keep_pii or m))
    df = drop_junk(df, report)

    key_clean = clean_header(key) if key else None
    if key_clean and key_clean in df.columns:
        subset = [c for c in ("source", key_clean) if c in df.columns]
        before = len(df)
        df = df[(df[key_clean] == "") | ~df.duplicated(subset=subset, keep="first")]
        if len(df) != before:
            report["notes"].append(f"dropped {before - len(df)} duplicate rows (same participant key)")

    # Short, stable participant ids so findings can cite P014 instead of a name or UUID.
    df = df.reset_index(drop=True)
    width = max(3, len(str(len(df))))
    df.insert(0, "participant", [f"P{i + 1:0{width}d}" for i in range(len(df))])

    df, meta_cols, answer_cols = order_columns(df, key_clean)
    df = df.reset_index(drop=True)

    os.makedirs(args.outdir, exist_ok=True)
    df.to_csv(os.path.join(args.outdir, "intermediate.csv"), index=False, encoding="utf-8")
    candidates = collect_candidates(df, answer_cols)
    with open(os.path.join(args.outdir, "to_translate.json"), "w", encoding="utf-8") as fh:
        json.dump(candidates, fh, ensure_ascii=False, indent=2)
    report.update({"mode": mode, "rows_in": rows_in, "cols_in": cols_in,
                   "rows_out": df.shape[0], "cols_out": df.shape[1],
                   "participant_key": key_clean, "meta_columns": meta_cols,
                   "translation_candidates": len(candidates)})
    with open(os.path.join(args.outdir, "prepare_report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)

    print(f"mode                : {mode}")
    print(f"intermediate.csv    : {df.shape[0]} rows x {df.shape[1]} cols")
    print(f"merge strategy      : {report['merge_strategy']}")
    print(f"participant key     : {key_clean}")
    print(f"dropped columns     : {len(report['dropped'])}")
    for d in report["dropped"]:
        print(f"   - {d['column']}: {d['reason']}")
    if report.get("sources"):
        counts = df["source"].value_counts().to_dict()
        print("rows per source     : " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    print(f"translate candidates: {len(candidates)} unique strings -> to_translate.json")
    print("Next: translate to_translate.json -> translations.json, then run apply.py "
          "(or apply.py --no-translate if everything is already English)")


if __name__ == "__main__":
    main()
