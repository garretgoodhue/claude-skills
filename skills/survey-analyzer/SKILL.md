---
name: survey-analyzer
description: 'Tabulate and export raw quantitative survey data (CSV exports from Google Forms, SurveyMonkey, Qualtrics, etc.). For one survey it produces a combined CSV, a Lovable-ready survey_data.json, and optionally a five-tab Google Sheet. For several files (waves or markets, possibly different languages) it combines them into one multi-tab Excel workbook with brand flags and English labels via a glossary. Computes response counts and percentages per answer, means and standard deviations for 1–5 Likert questions (numeric or text scales), cross-country/cross-brand comparisons, and a confidence rating from sample size and validity. Use whenever a user wants to summarize or tabulate survey results, get per-question counts or means, a "cross-country", "by region", or multi-wave breakdown, combine or translate survey files, push results to Google Sheets, or format data for a Lovable/React dashboard, even if they say "analyze this survey". Purely quantitative; no significance tests, narrative, charts, or qualitative coding.'
---

# Survey Analyzer

A repeatable, math-only pipeline for survey waves. Every run produces the same
structure, so wave-over-wave results stay comparable. The work is done by one
bundled script — your job is to point it at the right CSV, sanity-check how it
classified the columns, and help the user wire up the Google Sheets credentials.

**Before you run it:** the script expects one person per row and one question per
column. If the export is messy, has personal details, comes in several files or
languages, or has multi-select answers in one cell, run the survey-cleaner skill
first and point this one at its `master_clean.csv`. For themes and findings from
open-text answers, use research-distiller. This skill only does the numbers.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## What it produces (all in one run)

1. **One combined CSV** — `survey_results.csv`, written first so it's the
   reliable fallback even if the Sheets push fails. All five tables live in this
   single file, each under a `=== TITLE ===` marker row (Summary, Likert Means,
   Country Comparison, Response Totals, Result Confidence), with a blank line
   between them. It opens cleanly in Excel/Sheets.
2. **`survey_data.json`** — all datasets combined for a Lovable dashboard,
   including the confidence block. Schema and a ready-to-paste Lovable prompt are
   in `references/lovable_json_schema.md`.
3. **A Google Sheet** with five tabs (📊 Summary, 📈 Likert Means,
   🌍 Country Comparison, 📋 Response Totals, 🔎 Result Confidence) — only when
   credentials are supplied. A spreadsheet can hold many sheets, so the Sheet
   keeps one tab per table even though the local export is a single CSV.
   Re-running clears and rewrites the tabs, so it's idempotent.

The combined CSV and JSON are produced unconditionally. The Sheets push is the only step
that can be skipped, and the script degrades gracefully if it is.

## The four calculations

- **Response totals** — count and percentage for every answer option of every
  question. Percentage is of *non-blank* answers, i.e. "of people who answered,
  X% chose Y."
- **Likert means** — mean, sample standard deviation, and N for each 1–5
  question. Text scales (Strongly Disagree → Strongly Agree) are mapped to 1–5
  first.
- **Country comparison** — each Likert question's mean broken down by country,
  side by side, plus an Overall column.
- **Summary** — top-level KPIs: totals, question counts, overall mean,
  highest/lowest-rated question, and responses per country.

## Result confidence

Every run scores how much to trust each result and prints an overall rating. Be
clear with the user about what this means: **the arithmetic is exact** — counts
and means are not approximations. The rating instead flags how *reliable* each
number is, from two things that genuinely vary between surveys:

- **Sample size** — how many people actually answered. A mean over n=150 pins
  the value down; over n=40 it carries a visible margin of error; under ~25 it's
  directional at best. Branching and drop-off shrink the effective n per
  question, so this matters a lot on real surveys.
- **Value validity** — the share of non-blank answers that could be read as a
  valid value for the question's type (a 1–5 number for Likert, a recognised
  option for categorical). If a Likert column has many unparseable answers, that
  usually means it was misclassified or the scale is unusual — worth a look.

The score is `100 × validity × sample_factor`, banded as High (≥80),
Medium (60–79), Low (40–59), Very low (<40). the RESULT CONFIDENCE section of survey_results.csv gives a per-question
breakdown with a plain-language `why`; the JSON's `confidence` block adds an
overall sample-weighted score and `flags`.

On every run the script also prints a **plain-language confidence report** to the
console for whoever is running it: an overall rating and verdict, a count of
questions in each tier, an "areas to investigate" section (low-confidence
questions, possible misclassifications, and the columns that were excluded so a
real question can't be silently dropped), and a per-question table sorted by
confidence. Read it back to the user and point them at the flagged areas — it's
the fastest way for a researcher to see where to look closer.

When presenting results, lead with the headline numbers but surface the
confidence honestly — e.g. "these are solid (High), except the support question,
which only got 18 answers (Low), so read it as a hint, not a finding." Don't
inflate a modest sample into certainty, and don't bury a real result under
caveats either. If the score is dragged down by validity rather than sample
size, check the column classification before trusting the table.

## How to run it

```bash
# Local outputs only (combined CSV + JSON) — no Google account needed:
python scripts/analyze_survey.py path/to/survey.csv --output output

# Plus push to Google Sheets:
python scripts/analyze_survey.py path/to/survey.csv --output output \
  --creds path/to/service_account.json --sheet-name "Survey Wave Q2" \
  --share-with <your-email>
```

Dependencies: `pandas` and `numpy` are required; `gspread` and `google-auth` are
needed only for the Sheets push, and `openpyxl` only for the combine mode below.
Install with:
`pip install pandas numpy gspread google-auth openpyxl --break-system-packages`.

The script prints its column classification first thing. **Always read that
classification back to the user before moving on** — it's the single most likely
place for a survey to be misread, and catching it early saves a wasted run.

## Combining multiple surveys (waves or markets)

When the same questionnaire was run across several files — different waves, or
the same survey translated for different markets — `scripts/combine_surveys.py`
merges them into one multi-tab workbook (`survey_results_combined.xlsx`) plus a
`combined_data.json`. Per-file math reuses `analyze_survey.py`, so each number
matches a single-file run exactly. Tabs: 📊 Overview, 📈 Likert Means (heatmap),
📋 Response Distribution, one 🗂 tab per titled categorical question, and
🔎 Confidence (per brand).

```bash
python scripts/combine_surveys.py file1.csv file2.csv file3.csv \
  --glossary glossary.json --align position \
  --title "Ad Survey — Combined" --output output
```

Two things make this work well:

- **Alignment.** `--align position` (default) lines up the i-th question across
  files — use it for the *same survey in different languages*, where column names
  differ but order is identical. `--align name` matches by identical column name —
  use it for the *same-language survey repeated across waves*.
- **Glossary** (`--glossary`, optional). A JSON file that supplies English labels
  and brand/flag info, so the combined workbook is readable regardless of the
  source languages. All keys are optional:
  - `brands`: ordered list of `{name, country, flag}` — **must match the order
    the CSVs are passed on the command line**. The `flag` (a 🇩🇪-style emoji)
    appears on every brand label and header.
  - `likert_labels`: English label per Likert question, by position.
  - `option_labels`: maps each original answer (any language) to English; applied
    to all categorical answers.
  - `categorical_titles`: `{ "0": "Improvement Priorities", … }` — which
    categorical positions to include as tabs and what to call them. If omitted,
    every categorical question is included with its original label.

  Without a glossary the tool still combines, just untranslated and with file
  names as brands. A worked example for a 3-market survey ships in
  `assets/example_glossary.json` — copy it and edit the labels to match
  your wording, or hand it to the user as the format to fill in.

A caveat on flags: emoji flags render on Mac, web, mobile, and Google Sheets, but
Windows desktop Excel often shows the country code instead (it ships no flag
glyphs) — which is why each flag sits next to the country code, degrading
gracefully.

## Column classification (and how to fix it)

Columns are auto-detected and the choices are intentionally simple so a wrong
guess is obvious:

- **Country**: the first column whose name looks like one (country, region,
  market, …).
- **Likert**: mostly numeric within 1–5, *or* mostly matching the agreement
  scale text. Both become 1–5 for the means.
- **Categorical**: a small set of distinct text labels (≤ 15).
- **Ignored**: metadata (timestamps, IDs, emails), open-ended free text
  (comment/feedback columns, or anything with long sentence-like answers), and
  numeric columns that aren't a 1–5 scale (e.g. age).

Auto-detection handles clean exports well, but real surveys are messy. When the
classification is wrong, don't fight the heuristics — override explicitly. Every
decision has a flag:

| Flag | Use when |
|------|----------|
| `--country-col "Region"` | the country column wasn't found or guessed wrong |
| `--likert-cols "Q1,Q7"` | a rating question was missed (e.g. an unusual scale) |
| `--categorical-cols "Plan"` | a question was wrongly ignored |
| `--ignore-cols "Notes,Q9"` | something is being tabulated that shouldn't be |

If no questions are detected at all, the script stops and asks for these flags
rather than producing an empty sheet.

A note on text scales: the built-in map covers the common 5-point agreement
wording and its variants. If a survey uses a different vocabulary (e.g.
"Never → Always" frequency scales), the words won't map to numbers — tell the
user, and either treat those columns as categorical or ask how they'd like the
labels mapped to 1–5.

## Google Sheets setup (the parts that trip people up)

The push uses a **service account**, which is its own Google identity:

- The user needs a service-account JSON key from a Google Cloud project with the
  Google Sheets API and Drive API enabled.
- **A new sheet created by the service account isn't visible in the user's own
  Drive UI** until it's shared with them — that's what `--share-with <email>`
  does. Recommend it whenever creating a fresh sheet.
- To write into an *existing* sheet instead, share that sheet with the service
  account's email (the `client_email` in the JSON) as an Editor, then pass
  `--sheet-id <the-id-from-the-sheet-url>`.

If the push fails (bad key, missing share, network, quota), the script reports
the error and keeps survey_results.csv and the JSON intact. Point the user to those as the
fallback and help diagnose the credentials separately — never re-run from
scratch just to retry the push; the local outputs are already correct.

## Entering credentials

Setting up the service account and its key is something the user does in their
own Google Cloud console — walk them through it, but don't ask them to paste the
private key into the chat. The script reads the key from the file path they pass
to `--creds`.
