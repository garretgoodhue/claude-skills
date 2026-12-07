#!/usr/bin/env python3
"""
analyze_survey.py — quantitative survey pipeline.

Takes a raw survey CSV and produces three outputs in one run:
  1. One combined CSV (survey_results.csv) in the output folder (always produced — the reliable fallback)
  2. A single survey_data.json combining all four tables (for a Lovable dashboard)
  3. (Optional) A Google Sheet with four tabs, if credentials are supplied

The script is deliberately math-only: counts, means, std devs, and per-country
breakdowns. No significance tests, no narrative, no charts. Charts live downstream
in Sheets or Lovable.

Run `python analyze_survey.py --help` for options. The classification of columns
(country / Likert / categorical / ignore) is auto-detected but every decision can
be overridden from the command line so a misread column is never a dead end.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------------------------------- #
# Column classification
# --------------------------------------------------------------------------- #

# Names that usually mean "which country/region is this respondent from".
COUNTRY_HINTS = ("country", "region", "nation", "market", "geo", "location")

# Names that are almost never survey questions — timestamps, IDs, contact info.
# These get dropped from tabulation unless the user explicitly keeps them.
# Matched as whole words (see _hint_match) so "id" never trips on "did".
METADATA_HINTS = (
    "timestamp", "time", "date", "id", "respondent", "email", "name",
    "ip address", "ipaddress", "started", "submitted", "completed", "duration",
    "user agent", "useragent", "browser", "device", "status", "session",
    "participant", "wave",
)

# Names that signal open-ended free text. These can't be tabulated quantitatively
# (almost every answer is unique), and qualitative coding is out of scope, so
# they're dropped. A length check in _detect_kind catches unnamed cases too.
FREETEXT_HINTS = (
    "comment", "comments", "feedback", "suggestion", "suggestions", "explain",
    "describe", "specify", "elaborate", "thoughts", "anything else", "other (please",
    "tell us more", "reason", "why do you", "please share", "what would",
    # German
    "bitte erklären", "warum", "erzählen sie", "begründung", "sonstiges",
    "näher erläutern", "würde", "angenehmer machen",
    # French
    "dire plus", "raison", "expliquez", "pourquoi", "précisez",
    "permettrait", "mieux percevoir",
    # Spanish
    "explique", "razón", "por qué", "cuéntenos", "díganos",
    "contarnos", "qué haría",
    # Polish
    "proszę wyjaśnić", "dlaczego", "powód",
    # Generic open-ended markers
    "open ended", "open-ended", "free text", "freetext", "verbatim",
    "wrap up",  # Useberry section marker — safe because Likert detection runs first
)


def _hint_match(name: str, hints) -> bool:
    """True if any hint appears as a whole word in the column name.

    Whole-word matching avoids false hits like 'id' inside 'did' or
    'name' inside 'username' that naive substring matching produces.
    """
    low = name.lower()
    return any(re.search(rf"\b{re.escape(h)}\b", low) for h in hints)

# A 5-point agreement scale and the many ways surveys spell it. Everything is
# lower-cased and stripped before lookup, so only the canonical forms live here.
LIKERT_TEXT_MAP = {
    "strongly disagree": 1, "strongly disagre": 1, "disagree strongly": 1,
    "disagree": 2, "somewhat disagree": 2, "slightly disagree": 2,
    "neither agree nor disagree": 3, "neutral": 3, "neither": 3,
    "neither agree or disagree": 3, "undecided": 3, "no opinion": 3,
    "agree": 4, "somewhat agree": 4, "slightly agree": 4,
    "strongly agree": 5, "agree strongly": 5,
}

# Canonical label for each numeric Likert value, used when reporting text-scale
# response totals so the dashboard shows words, not bare numbers.
LIKERT_LABELS = {
    1: "Strongly Disagree", 2: "Disagree", 3: "Neutral",
    4: "Agree", 5: "Strongly Agree",
}


def _norm(v) -> str:
    """Lower-case, collapse whitespace. Used for matching text values robustly."""
    return re.sub(r"\s+", " ", str(v).strip().lower())


def _is_blank(series: pd.Series) -> pd.Series:
    """True where a cell is NaN or an empty/whitespace string."""
    s = series.astype("string")
    return series.isna() | s.str.strip().isin(["", "nan", "none", "n/a", "na"])


def classify_columns(df, country_col=None, likert_cols=None,
                     categorical_cols=None, ignore_cols=None):
    """Decide what each column is. Explicit arguments always win over heuristics.

    Returns a dict: {country, likert: [...], categorical: [...], freetext: [...], ignored: [...]}.
    The heuristics are intentionally simple and transparent so a wrong guess is
    easy to spot and override rather than mysterious.
    """
    likert_cols = set(likert_cols or [])
    categorical_cols = set(categorical_cols or [])
    ignore_cols = set(ignore_cols or [])

    # 1. Country column: explicit, else first name that looks like one.
    if country_col is None:
        for c in df.columns:
            if _hint_match(c, COUNTRY_HINTS):
                country_col = c
                break

    result = {"country": country_col, "likert": [], "categorical": [], "freetext": [], "ignored": []}

    for col in df.columns:
        if col == country_col or col in ignore_cols:
            if col != country_col:
                result["ignored"].append(col)
            continue

        # Explicit overrides first.
        if col in likert_cols:
            result["likert"].append(col)
            continue
        if col in categorical_cols:
            result["categorical"].append(col)
            continue

        # Obvious metadata always ignored.
        if _hint_match(col, METADATA_HINTS):
            result["ignored"].append(col)
            continue

        # Let _detect_kind decide based on data first.
        kind = _detect_kind(df[col])
        if kind in ("likert", "categorical"):
            result[kind].append(col)
        else:
            # Column would be ignored (high cardinality / low fill).
            # If the column name hints at free text, classify as freetext
            # so it can be used for theme analysis.
            if _hint_match(col, FREETEXT_HINTS):
                result["freetext"].append(col)
            else:
                result["ignored"].append(col)

    return result


def _detect_kind(series: pd.Series) -> str:
    """Classify one column as 'likert', 'categorical', or 'ignored'.

    Logic, in order:
      - mostly numeric and within 1-5  -> likert (numeric scale)
      - mostly matches the agreement text map -> likert (text scale)
      - low number of distinct text values -> categorical
      - otherwise (free text / high cardinality) -> ignored
    """
    non_blank = series[~_is_blank(series)]
    if len(non_blank) == 0:
        return "ignored"

    # Numeric Likert: coerce and check the 1-5 range.
    numeric = pd.to_numeric(non_blank, errors="coerce")
    numeric_share = numeric.notna().mean()
    if numeric_share >= 0.8:
        vals = numeric.dropna()
        if vals.between(1, 5).mean() >= 0.95 and vals.nunique() <= 5:
            return "likert"
        # Numeric but not a 1-5 scale (e.g. age) — not something we tabulate.
        return "ignored"

    # Text Likert: most values land in the agreement map.
    mapped_share = non_blank.map(lambda v: _norm(v) in LIKERT_TEXT_MAP).mean()
    if mapped_share >= 0.8:
        return "likert"

    # Categorical: a manageable set of distinct labels. Free-text answers have
    # too many unique values to tabulate meaningfully, so they're ignored. Two
    # signals catch free text: high cardinality, or sentence-like length even
    # when cardinality happens to be low in a small sample.
    normed = non_blank.map(_norm)
    avg_words = normed.map(lambda s: len(s.split())).mean()
    if avg_words > 6:
        return "ignored"
    n_unique = normed.nunique()
    if n_unique <= 15:
        return "categorical"
    return "ignored"


# --------------------------------------------------------------------------- #
# Likert coercion
# --------------------------------------------------------------------------- #

def to_likert_numeric(series: pd.Series) -> pd.Series:
    """Return a float Series of 1-5 values, mapping text scales where needed.

    The numeric-vs-text decision is made on *non-blank* cells only. Surveys with
    branching or optional questions leave most rows blank, so judging the share
    over all rows would wrongly conclude a numeric column 'isn't numeric enough'
    and fall through to the text map. This mirrors how _detect_kind classifies.
    """
    non_blank = series[~_is_blank(series)]
    if len(non_blank) == 0:
        return pd.Series(np.nan, index=series.index, dtype=float)
    if pd.to_numeric(non_blank, errors="coerce").notna().mean() >= 0.8:
        full = pd.to_numeric(series, errors="coerce")
        return full.where(full.between(1, 5))
    return series.map(lambda v: LIKERT_TEXT_MAP.get(_norm(v), np.nan)).astype(float)


def detect_nps_scale(series: pd.Series) -> bool:
    """Check if a numeric column appears to be an NPS (0–10) scale."""
    numeric = pd.to_numeric(series, errors="coerce").dropna()
    if len(numeric) == 0:
        return False
    return numeric.max() >= 10 and numeric.min() >= 0


def build_nps_result(series: pd.Series, question_name: str) -> dict:
    """Compute NPS (Promoters - Detractors) on a 0–10 scale.
    
    Returns a dict with NPS, promoter%, passive%, detractor%, and N.
    Returns None if not an NPS scale.
    """
    numeric = pd.to_numeric(series, errors="coerce").dropna()
    if len(numeric) == 0 or not detect_nps_scale(series):
        return None
    promoters = (numeric >= 9).sum()
    passives = ((numeric >= 7) & (numeric < 9)).sum()
    detractors = (numeric < 7).sum()
    n = len(numeric)
    nps = round(100.0 * (promoters - detractors) / n if n else 0, 1)
    return {
        "question": question_name,
        "nps": nps,
        "promoters_pct": round(100.0 * promoters / n, 1) if n else 0,
        "passives_pct": round(100.0 * passives / n, 1) if n else 0,
        "detractors_pct": round(100.0 * detractors / n, 1) if n else 0,
        "n": n,
    }


def build_top_bottom_box(series: pd.Series, question_name: str, scale_type: str = None) -> dict:
    """Compute Top-2-Box (agree/strongly agree) and Bottom-2-Box for Likert scales.
    
    scale_type: "5-point" (default) or "7-point"
    Returns a dict with top2%, bottom2%, mean, and N. Returns None if not analyzable.
    """
    numeric = pd.to_numeric(series, errors="coerce").dropna()
    if len(numeric) == 0:
        return None
    
    # Auto-detect scale if not provided
    if scale_type is None:
        max_val = numeric.max()
        scale_type = "7-point" if max_val >= 7 else "5-point"
    
    n = len(numeric)
    if scale_type == "5-point":
        top2 = (numeric >= 4).sum()  # Agree + Strongly Agree
        bottom2 = (numeric <= 2).sum()  # Disagree + Strongly Disagree
    elif scale_type == "7-point":
        top2 = (numeric >= 6).sum()  # top 2 of 7
        bottom2 = (numeric <= 2).sum()  # bottom 2 of 7
    else:
        return None
    
    return {
        "question": question_name,
        "scale": scale_type,
        "top2_box_pct": round(100.0 * top2 / n, 1) if n else 0,
        "bottom2_box_pct": round(100.0 * bottom2 / n, 1) if n else 0,
        "mean": round(float(numeric.mean()), 2),
        "std_dev": round(float(numeric.std(ddof=1)), 2) if n > 1 else 0.0,
        "n": n,
    }


# --------------------------------------------------------------------------- #
# Table builders — each returns a tidy DataFrame
# --------------------------------------------------------------------------- #

_UUID_RE = re.compile(
    r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$',
    re.IGNORECASE,
)

def _is_junk_value(val: str) -> bool:
    """Return True for values that should be excluded from categorical tabulation.
    
    Catches: UUIDs, hex hashes, pure numeric IDs, extremely long strings that
    look like technical artifacts rather than real survey answers.
    """
    v = val.strip()
    if _UUID_RE.match(v):
        return True
    # Hex-only strings ≥16 chars (hashes, tokens)
    if len(v) >= 16 and re.match(r'^[0-9a-f]+$', v, re.IGNORECASE):
        return True
    return False


def build_response_totals(df, cols) -> pd.DataFrame:
    """Count + percentage for every answer option of every question.

    Percentage is computed over non-blank responses to that question, so it
    reads as 'of people who answered this, X% chose Y'.
    Filters out UUID-like values and technical artifacts from categorical columns.
    """
    rows = []
    for col, kind in cols:
        non_blank = df[col][~_is_blank(df[col])]
        total = len(non_blank)
        if total == 0:
            continue
        if kind == "likert":
            num = to_likert_numeric(non_blank).dropna()
            counts = num.value_counts()
            options = [(LIKERT_LABELS.get(int(v), str(int(v))), int(counts.get(v, 0)))
                       for v in sorted(LIKERT_LABELS)]
            denom = int(num.shape[0]) or total
        else:
            cleaned = non_blank.map(lambda v: str(v).strip())
            # Filter out UUIDs and junk values
            cleaned = cleaned[~cleaned.map(_is_junk_value)]
            # Group all "Other: ..." responses into a single "Other" category
            cleaned = cleaned.map(lambda v: "Other" if str(v).lower().startswith("other:") else v)
            counts = cleaned.value_counts()
            options = [(label, int(n)) for label, n in counts.items()]
            denom = len(cleaned) if len(cleaned) else total
        for label, n in options:
            rows.append({
                "question": col,
                "type": kind,
                "answer": label,
                "count": n,
                "pct": round(100 * n / denom, 1) if denom else 0.0,
            })
    return pd.DataFrame(rows, columns=["question", "type", "answer", "count", "pct"])


def build_likert_means(df, likert_cols) -> pd.DataFrame:
    """Mean, sample std dev, and N of valid responses for each Likert question."""
    rows = []
    for col in likert_cols:
        vals = to_likert_numeric(df[col]).dropna()
        if len(vals) == 0:
            continue
        rows.append({
            "question": col,
            "mean": round(float(vals.mean()), 2),
            "std_dev": round(float(vals.std(ddof=1)), 2) if len(vals) > 1 else 0.0,
            "n": int(len(vals)),
        })
    return pd.DataFrame(rows, columns=["question", "mean", "std_dev", "n"])


def build_country_comparison(df, likert_cols, country_col) -> pd.DataFrame:
    """Mean per Likert question broken down by country, side by side.

    Rows are questions; columns are 'Overall' plus one per country. A country's
    cell is blank when nobody from that country answered the question.
    """
    if not country_col or country_col not in df.columns:
        return pd.DataFrame()
    countries = sorted(df[country_col][~_is_blank(df[country_col])]
                       .map(lambda v: str(v).strip()).unique())
    rows = []
    for col in likert_cols:
        num = to_likert_numeric(df[col])
        row = {"question": col,
               "Overall": round(float(num.dropna().mean()), 2) if num.notna().any() else None}
        for country in countries:
            mask = df[country_col].map(lambda v: str(v).strip()) == country
            cvals = num[mask].dropna()
            row[country] = round(float(cvals.mean()), 2) if len(cvals) else None
        rows.append(row)
    return pd.DataFrame(rows, columns=["question", "Overall", *countries])


def build_device_breakdown(df, likert_cols) -> pd.DataFrame:
    """Mean per Likert question broken down by device type (Desktop/Mobile/Tablet).

    Detects device column automatically. Rows are questions; columns are 'Overall' 
    plus one per device. A device's cell is blank when nobody on that device 
    answered the question.
    """
    # Find device column (common names: "Device", "device", "Device Type", etc.)
    device_col = None
    for col in df.columns:
        if "device" in str(col).lower():
            device_col = col
            break
    
    if not device_col or device_col not in df.columns:
        return pd.DataFrame()
    
    devices = sorted(df[device_col][~_is_blank(df[device_col])]
                     .map(lambda v: str(v).strip()).unique())
    
    if not devices:
        return pd.DataFrame()
    
    rows = []
    for col in likert_cols:
        num = to_likert_numeric(df[col])
        row = {"question": col,
               "Overall": round(float(num.dropna().mean()), 2) if num.notna().any() else None}
        for device in devices:
            mask = df[device_col].map(lambda v: str(v).strip()) == device
            dvals = num[mask].dropna()
            row[device] = round(float(dvals.mean()), 2) if len(dvals) else None
        rows.append(row)
    
    return pd.DataFrame(rows, columns=["question", "Overall", *devices])


def build_summary(df, classes, likert_means, country_col) -> pd.DataFrame:
    """Top-level KPIs as a two-column metric/value table."""
    metrics = []
    metrics.append(("Total responses", int(len(df))))
    if country_col and country_col in df.columns:
        n_countries = df[country_col][~_is_blank(df[country_col])].map(
            lambda v: str(v).strip()).nunique()
        metrics.append(("Countries / regions", int(n_countries)))
    metrics.append(("Likert questions", len(classes["likert"])))
    metrics.append(("Categorical questions", len(classes["categorical"])))
    if not likert_means.empty:
        metrics.append(("Overall Likert mean", round(float(likert_means["mean"].mean()), 2)))
        top = likert_means.loc[likert_means["mean"].idxmax()]
        bot = likert_means.loc[likert_means["mean"].idxmin()]
        metrics.append(("Highest-rated question", f"{top['question']} ({top['mean']})"))
        metrics.append(("Lowest-rated question", f"{bot['question']} ({bot['mean']})"))
    if country_col and country_col in df.columns:
        per_country = (df[country_col][~_is_blank(df[country_col])]
                       .map(lambda v: str(v).strip()).value_counts())
        for country, n in per_country.items():
            metrics.append((f"Responses — {country}", int(n)))
    return pd.DataFrame(metrics, columns=["metric", "value"])


# --------------------------------------------------------------------------- #
# Result confidence — how reliable each computed result is
# --------------------------------------------------------------------------- #
# The arithmetic is exact, so this is NOT about whether the math is right. It
# scores how much to trust each result, from signals that genuinely vary survey
# to survey: how many people actually answered (sample size), and how cleanly
# their answers could be read as a valid value for the question's type. A mean
# over n=12 is real but shaky; a Likert column where 30% of answers couldn't be
# parsed as 1–5 means the classification or the data is suspect. Both pull the
# score down, with a plain-language reason so the user knows why.

def _sample_factor(n: int) -> float:
    """Map valid-response count to a 0–1 reliability weight.

    Calibrated against how much a sample of that size pins down a mean: ~150+ is
    solid, ~50 still carries a visible margin of error (so it lands in Medium,
    not High), and under ~25 the numbers are directional at best.
    """
    for thr, f in [(150, 1.0), (100, 0.92), (60, 0.82), (40, 0.70),
                   (25, 0.55), (10, 0.40), (0, 0.22)]:
        if n >= thr:
            return f
    return 0.22


def _conf_band(score: int) -> str:
    return ("High" if score >= 80 else "Medium" if score >= 60
            else "Low" if score >= 40 else "Very low")


def build_confidence(df, classes) -> tuple[pd.DataFrame, dict]:
    """Per-question reliability scores plus an overall summary.

    validity = share of non-blank answers that are valid for the question's type
    (for Likert: parse to a 1–5 value; for categorical: any non-blank counts).
    score = 100 × validity × sample_factor(n). Notes explain the main drag.
    """
    rows = []
    groups = [("likert", classes["likert"]), ("categorical", classes["categorical"])]
    for kind, cols in groups:
        for col in cols:
            non_blank = df[col][~_is_blank(df[col])]
            n = int(len(non_blank))
            if kind == "likert":
                valid = int(to_likert_numeric(df[col]).dropna().shape[0])
            else:
                valid = n
            validity = (valid / n) if n else 0.0
            score = int(round(100 * validity * _sample_factor(n)))
            notes = []
            if n < 30:
                notes.append(f"small sample (n={n})")
            elif n < 60:
                notes.append(f"modest sample (n={n})")
            if kind == "likert" and validity < 0.95:
                notes.append(f"{round((1 - validity) * 100)}% of answers weren't a valid 1–5 value")
            if not notes:
                notes.append("ample sample, answers read cleanly")
            rows.append({
                "question": col, "type": kind, "n": n,
                "valid_pct": round(100 * validity, 1),
                "confidence": score, "rating": _conf_band(score),
                "why": "; ".join(notes),
            })
    conf = pd.DataFrame(rows, columns=["question", "type", "n", "valid_pct",
                                       "confidence", "rating", "why"])
    if conf.empty:
        return conf, {"overall_score": 0, "overall_rating": "Very low", "flags": ["no analysable questions"]}

    # Overall = sample-weighted mean score, so big questions count more.
    w = conf["n"].clip(lower=1)
    overall = int(round((conf["confidence"] * w).sum() / w.sum()))
    flags = []
    low = conf[conf["confidence"] < 60]
    if len(low):
        flags.append(f"{len(low)} of {len(conf)} questions scored below 60 — "
                     f"treat their numbers as indicative, not precise")
    small = conf[conf["n"] < 30]
    if len(small):
        flags.append(f"{len(small)} question(s) have fewer than 30 responses")
    modest = conf[(conf["n"] >= 30) & (conf["n"] < 60)]
    if len(modest) >= max(2, len(conf) // 2):
        flags.append(f"{len(modest)} questions rest on modest samples (n=30–59), "
                     f"so small differences between them may not be meaningful")
    badparse = conf[(conf["type"] == "likert") & (conf["valid_pct"] < 95)]
    if len(badparse):
        flags.append(f"{len(badparse)} Likert question(s) had answers that didn't parse "
                     f"as 1–5 — check those columns weren't misclassified")
    if not flags:
        flags.append("no data-quality concerns detected")
    summary = {"overall_score": overall, "overall_rating": _conf_band(overall),
               "questions_scored": len(conf), "flags": flags}
    return conf, summary


def _short_q(label: str, width: int = 52) -> str:
    """Trim a section prefix ('Core Themes: …') and truncate for console display."""
    if ": " in label:
        head, rest = label.split(": ", 1)
        if len(head) <= 22:  # looks like a section tag, not part of the question
            label = rest
    label = re.sub(r"\s+", " ", label).strip()
    return (label[:width - 1] + "…") if len(label) > width else label


VERDICT = {
    "High": "Confident — these results are solid and ready to act on.",
    "Medium": "Reasonably confident — headline numbers hold, but treat the\n  small-sample questions below as directional, not precise.",
    "Low": "Cautious — several results rest on thin data. Verify the flagged\n  questions before drawing conclusions from them.",
    "Very low": "Low confidence — the data is too sparse or messy to rely on.\n  Investigate the issues below before using these numbers.",
}


def print_confidence_report(conf, summary, classes, total_responses):
    """Print a human-readable confidence report aimed at the researcher.

    The goal is that someone reading the terminal immediately knows which
    numbers to trust and exactly where to look closer — sample-starved
    questions, possible misclassifications, and anything that got excluded.
    """
    line = "─" * 64
    print(f"\n{line}\n  RESULT CONFIDENCE — how much to trust these numbers\n{line}")
    print("  (The arithmetic is exact. This rates reliability from sample size")
    print("   and how cleanly each answer could be read.)\n")
    rating = summary["overall_rating"]
    print(f"  OVERALL: {rating.upper()}   {summary['overall_score']}/100   "
          f"· {len(conf)} questions · {total_responses} respondents")
    print(f"  {VERDICT.get(rating, '')}\n")

    order = ["High", "Medium", "Low", "Very low"]
    labels = {"High": "Trust these          (High)",
              "Medium": "Treat as indicative  (Medium)",
              "Low": "Be cautious          (Low)",
              "Very low": "Shaky                (Very low)"}
    counts = conf["rating"].value_counts().to_dict()
    for tier in order:
        n = counts.get(tier, 0)
        if n:
            print(f"    {labels[tier]:<32}{n} question(s)")

    investigate = []
    low = conf[conf["confidence"] < 60].sort_values("confidence")
    if len(low):
        investigate.append(
            ("Low-confidence questions — verify or gather more responses:",
             [f"{_short_q(r['question'])}  (n={int(r['n'])}, {r['rating']})"
              for _, r in low.iterrows()]))
    modest = conf[(conf["n"] >= 30) & (conf["n"] < 60)].sort_values("n")
    if len(modest) >= max(2, len(conf) // 2):
        investigate.append(
            (f"Modest samples (n=30–59) on {len(modest)} questions — differences "
             "of a few tenths\n     between them may be noise, not signal. Smallest:",
             [f"{_short_q(r['question'])}  (n={int(r['n'])})"
              for _, r in modest.head(5).iterrows()]))
    badparse = conf[(conf["type"] == "likert") & (conf["valid_pct"] < 95)]
    if len(badparse):
        investigate.append(
            ("Likert answers that didn't read as 1–5 — check these weren't "
             "misclassified\n     or use a different scale:",
             [f"{_short_q(r['question'])}  ({r['valid_pct']}% valid)"
              for _, r in badparse.iterrows()]))
    ignored = classes.get("ignored", [])
    if ignored:
        investigate.append(
            ("Excluded from analysis (metadata / free text) — confirm none are "
             "questions\n     you wanted counted:",
             [_short_q(c) for c in ignored]))

    if investigate:
        print("\n  ⚠ AREAS TO INVESTIGATE")
        for heading, items in investigate:
            print(f"   • {heading}")
            for it in items:
                print(f"       – {it}")
    else:
        print("\n  ✓ No areas flagged for further investigation.")

    print("\n  By question (sorted by confidence):")
    for _, r in conf.sort_values("confidence", ascending=False).iterrows():
        print(f"   [{r['rating']:<8} {int(r['confidence']):>3}]  n={int(r['n']):<4} "
              f"{int(r['valid_pct'])}% valid   {_short_q(r['question'], 46)}")
    print(line)


def build_lovable_json(meta, summary, likert_means, country_comparison, device_breakdown,
                       response_totals, confidence, confidence_summary, nps_results, top2_results, theme_analysis=None) -> dict:
    """Combine the tables into one dashboard-friendly JSON object.

    The shape is arrays-of-objects throughout so a React dashboard can map
    straight onto components (one chart per array, one row per data point).
    """
    summary_obj = {row["metric"]: row["value"] for _, row in summary.iterrows()}

    cc = []
    if not country_comparison.empty:
        country_cols = [c for c in country_comparison.columns
                        if c not in ("question", "Overall")]
        for _, r in country_comparison.iterrows():
            cc.append({
                "question": r["question"],
                "overall": None if pd.isna(r["Overall"]) else r["Overall"],
                "by_country": {c: (None if pd.isna(r[c]) else r[c]) for c in country_cols},
            })

    db = []
    if not device_breakdown.empty:
        device_cols = [c for c in device_breakdown.columns
                       if c not in ("question", "Overall")]
        for _, r in device_breakdown.iterrows():
            db.append({
                "question": r["question"],
                "overall": None if pd.isna(r["Overall"]) else r["Overall"],
                "by_device": {c: (None if pd.isna(r[c]) else r[c]) for c in device_cols},
            })

    totals = []
    for q, grp in response_totals.groupby("question", sort=False):
        totals.append({
            "question": q,
            "type": grp["type"].iloc[0],
            "options": [{"label": rr["answer"], "count": int(rr["count"]),
                         "pct": float(rr["pct"])} for _, rr in grp.iterrows()],
        })

    return {
        "meta": meta,
        "summary": summary_obj,
        "confidence": {
            **confidence_summary,
            "per_question": [
                {"question": r["question"], "type": r["type"], "n": int(r["n"]),
                 "valid_pct": float(r["valid_pct"]), "score": int(r["confidence"]),
                 "rating": r["rating"], "why": r["why"]}
                for _, r in confidence.iterrows()
            ],
        },
        "likert_means": [
            {"question": r["question"], "mean": float(r["mean"]),
             "std_dev": float(r["std_dev"]), "n": int(r["n"])}
            for _, r in likert_means.iterrows()
        ],
        "country_comparison": cc,
        "device_breakdown": db,
        "response_totals": totals,
        "themes": theme_analysis if theme_analysis else None,
        "nps": nps_results if nps_results else None,
        "top2_box": top2_results if top2_results else None,
    }


# --------------------------------------------------------------------------- #
# Google Sheets push (optional, lazy import)
# --------------------------------------------------------------------------- #

TAB_NAMES = {
    "summary": "📊 Summary",
    "likert_means": "📈 Likert Means",
    "country_comparison": "🌍 Country Comparison",
    "response_totals": "📋 Response Totals",
    "confidence": "🔎 Result Confidence",
}


def push_to_sheets(tables, creds_path, sheet_name=None, sheet_id=None, share_with=None):
    """Create/open a spreadsheet and (over)write the four tabs.

    Imports gspread lazily so the whole script still runs without it installed.
    Each tab is cleared and rewritten so re-running a survey wave is idempotent.
    Returns the spreadsheet URL on success.
    """
    import gspread  # lazy: only needed when actually pushing
    from google.oauth2.service_account import Credentials

    scopes = ["https://www.googleapis.com/auth/spreadsheets",
              "https://www.googleapis.com/auth/drive"]
    creds = Credentials.from_service_account_file(creds_path, scopes=scopes)
    gc = gspread.authorize(creds)

    if sheet_id:
        sh = gc.open_by_key(sheet_id)
    else:
        try:
            sh = gc.open(sheet_name)
        except gspread.SpreadsheetNotFound:
            sh = gc.create(sheet_name)
            if share_with:
                sh.share(share_with, perm_type="user", role="writer")

    order = ["summary", "likert_means", "country_comparison", "response_totals", "confidence"]
    for key in order:
        title = TAB_NAMES[key]
        df = tables[key]
        try:
            ws = sh.worksheet(title)
            ws.clear()
        except gspread.WorksheetNotFound:
            rows = max(len(df) + 5, 20)
            cols = max(len(df.columns) + 2, 6)
            ws = sh.add_worksheet(title=title, rows=rows, cols=cols)
        if df.empty:
            ws.update([["(no data)"]])
            continue
        body = [list(df.columns)] + df.fillna("").astype(object).values.tolist()
        ws.update(body, value_input_option="USER_ENTERED")

    # Drop the default "Sheet1" if it lingers on a freshly created spreadsheet.
    for ws in sh.worksheets():
        if ws.title.lower() in ("sheet1", "sheet 1") and len(sh.worksheets()) > 5:
            sh.del_worksheet(ws)
            break
    return sh.url


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #

def write_combined_csv(path, sections):
    """Write every result table into ONE CSV, each under a labelled marker row.

    A CSV is a single flat table, so the differently-shaped tables are stacked
    vertically: a '=== TITLE ===' row, then that table's own header and rows,
    then a blank separator. It opens cleanly in Excel/Sheets and keeps the whole
    analysis in one file. (The Google Sheets push still uses one tab per table —
    a spreadsheet can hold several sheets; a CSV can't.) The UTF-8 BOM keeps
    accented/non-Latin text readable when opened directly in Excel.
    """
    import csv
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        for title, df in sections:
            w.writerow([f"=== {title} ==="])
            if df is None or df.empty:
                w.writerow(["(no data)"])
            else:
                w.writerow(list(df.columns))
                for row in df.fillna("").astype(object).values.tolist():
                    w.writerow(row)
            w.writerow([])  # blank separator between sections


def run(args):
    src = Path(args.csv)
    if not src.exists():
        sys.exit(f"Input CSV not found: {src}")
    df = pd.read_csv(src, dtype=str, keep_default_na=True)
    df.columns = [c.strip() for c in df.columns]

    def _split(v):
        return [x.strip() for x in v.split(",")] if v else []

    classes = classify_columns(
        df,
        country_col=args.country_col,
        likert_cols=_split(args.likert_cols),
        categorical_cols=_split(args.categorical_cols),
        ignore_cols=_split(args.ignore_cols),
    )
    country_col = classes["country"]

    print("Column classification:")
    print(f"  country     : {country_col or '(none detected)'}")
    print(f"  likert      : {classes['likert'] or '(none)'}")
    print(f"  categorical : {classes['categorical'] or '(none)'}")
    print(f"  ignored     : {classes['ignored'] or '(none)'}")
    if not classes["likert"] and not classes["categorical"]:
        sys.exit("No analysable questions found. Use --likert-cols / --categorical-cols "
                 "to classify columns manually.")

    tabulate_cols = ([(c, "likert") for c in classes["likert"]]
                     + [(c, "categorical") for c in classes["categorical"]])

    response_totals = build_response_totals(df, tabulate_cols)
    likert_means = build_likert_means(df, classes["likert"])
    country_comparison = build_country_comparison(df, classes["likert"], country_col)
    device_breakdown = build_device_breakdown(df, classes["likert"])
    theme_analysis = {}  # Open-text theming lives in the research-distiller skill.
    summary = build_summary(df, classes, likert_means, country_col)
    confidence, confidence_summary = build_confidence(df, classes)

    # Compute NPS and Top-2-Box for Likert questions
    nps_results = []
    top2_results = []
    for col in classes["likert"]:
        nps = build_nps_result(df[col], col)
        if nps:
            nps_results.append(nps)
        top2 = build_top_bottom_box(df[col], col)
        if top2:
            top2_results.append(top2)

    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    project_name = args.project_name or "survey_results"
    csv_filename = f"{project_name}_results.csv"
    json_filename = f"{project_name}.json"
    
    csv_sections = [
        ("SUMMARY", summary),
        ("LIKERT MEANS", likert_means),
        ("COUNTRY COMPARISON", country_comparison),
    ]
    if not device_breakdown.empty:
        csv_sections.append(("DEVICE BREAKDOWN", device_breakdown))
    
    
    csv_sections.extend([
        ("RESPONSE TOTALS", response_totals),
        ("RESULT CONFIDENCE", confidence),
    ])
    
    write_combined_csv(out / csv_filename, csv_sections)
    print(f"\nWrote {out / csv_filename} (all tables in one file)")

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_file": src.name,
        "total_responses": int(len(df)),
        "countries": (sorted(df[country_col][~_is_blank(df[country_col])]
                             .map(lambda v: str(v).strip()).unique())
                      if country_col and country_col in df.columns else []),
        "n_likert_questions": len(classes["likert"]),
        "n_categorical_questions": len(classes["categorical"]),
    }
    lovable = build_lovable_json(meta, summary, likert_means,
                                 country_comparison, device_breakdown, response_totals,
                                 confidence, confidence_summary, nps_results, top2_results, theme_analysis)
    (out / json_filename).write_text(json.dumps(lovable, indent=2, ensure_ascii=False))
    print(f"Wrote {out / json_filename} (Lovable import)")

    print_confidence_report(confidence, confidence_summary, classes, int(len(df)))

    tables = {"summary": summary, "likert_means": likert_means,
              "country_comparison": country_comparison,
              "response_totals": response_totals, "confidence": confidence}

    if args.creds:
        if not Path(args.creds).exists():
            print(f"\n⚠ Credentials file not found: {args.creds}. "
                  f"Skipping Sheets push — {csv_filename} and {json_filename} are your outputs.")
        else:
            try:
                url = push_to_sheets(tables, args.creds, sheet_name=args.sheet_name,
                                     sheet_id=args.sheet_id, share_with=args.share_with)
                print(f"\n✓ Google Sheet updated: {url}")
            except Exception as e:  # network/auth/quota — never lose the local outputs
                print(f"\n⚠ Sheets push failed ({type(e).__name__}: {e}).")
                print(f"  {csv_filename} and {json_filename} are complete and usable as the fallback.")
    else:
        print(f"\n(No --creds supplied; skipped Google Sheets. {csv_filename} + {json_filename} are ready.)")

    return lovable


def build_parser():
    p = argparse.ArgumentParser(description="Quantitative survey pipeline → one combined CSV, JSON, Google Sheets.")
    p.add_argument("csv", help="Path to the raw survey CSV export.")
    p.add_argument("--output", default="output", help="Output folder for the combined CSV + JSON (default: output).")
    p.add_argument("--project-name", default=None,
                    help="Custom project/survey name for output files (e.g. 'wave2_germany'). "
                         "If omitted, defaults to 'survey_results'. Used to name CSV and JSON outputs.")
    p.add_argument("--country-col", help="Name of the country/region column (auto-detected if omitted).")
    p.add_argument("--likert-cols", default="", help="Comma-separated columns to force-treat as Likert.")
    p.add_argument("--categorical-cols", default="", help="Comma-separated columns to force-treat as categorical.")
    p.add_argument("--ignore-cols", default="", help="Comma-separated columns to exclude from analysis.")
    p.add_argument("--creds", help="Path to Google service-account JSON (enables the Sheets push).")
    p.add_argument("--sheet-name", default="Survey Results", help="Spreadsheet name to create/open by title.")
    p.add_argument("--sheet-id", help="Existing spreadsheet ID/key to update (overrides --sheet-name).")
    p.add_argument("--share-with", help="Email to share a newly created sheet with (service accounts can't view in UI otherwise).")
    return p


if __name__ == "__main__":
    run(build_parser().parse_args())
