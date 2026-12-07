---
name: survey-cleaner
description: "Clean raw survey exports into one tidy, English, AI-ready file set: one row per person, readable headers, junk and personal details removed, non-English answers translated, plus a question codebook and all open answers grouped for theming. Works with Google Forms, Useberry, Typeform, SurveyMonkey, Microsoft Forms or any CSV/XLSX, and stacks several files of the same survey (markets, languages, waves) into one. Use whenever Garret has messy survey data to tidy, merge, translate or prepare before analysis, or says things like \"clean this survey\", \"merge these exports\", \"get this ready for AI\" or \"translate the answers\". This is the prep step before survey-analyzer (numbers) and research-distiller (findings); it does not analyze."
---

# Survey cleaner

Raw survey exports are hard to read and worse for AI: long or cryptic headers, empty columns, emails and names, list-like cells, and answers in several languages. This skill turns them into a small set of clean files that a person can scan and that AI can analyze without guessing.

It only prepares data. No stats, no themes, no findings. Doing less, cleanly and with a clear record of every change, is the point. Afterwards, survey-analyzer does the numbers and research-distiller does the findings.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## What you get

| File | What it's for |
|---|---|
| `master_clean.csv` | One row per participant, English, tidy. Open it in Sheets or Excel. |
| `codebook.md` | Every question with an id (Q01...), its type and a quick summary. The map for AI. |
| `open_answers.md` | Every free-text answer grouped by question, each tagged with a participant id. The file to hand to research-distiller. |
| `responses_long.csv` | One answer per row (participant, question id, question, answer). Easiest for AI and pivot tables. |
| `cleaning_report.md` | What changed and why: rows, dropped columns, personal details removed, translations. |
| `translations.json` | Original → English for every string, to check any translation. |

Every participant gets a short id (P001, P002...), so findings can quote "P014" instead of a name or a long session code.

## Where exports come from

Read `references/formats.md` before cleaning if the export is from a tool you haven't seen in this session. It covers how Google Forms, Useberry and other tools lay out their files.

Three shapes, detected automatically (override with `--merge-mode`):

- **One file:** cleaned as is. The usual Google Forms case.
- **Several files of the same survey** (different markets, languages or waves): rows are stacked into one table. Columns line up **by position**, because translated headers don't match by name. Each row gets a `source` (from `--labels` or the file name) and a `wave` (from names like `T1`, `W2` or `wave3`).
- **One workbook with several sheets** that are different parts of one study: joined on the participant id into one row per person.

## Steps

The scripts need Python with pandas (`pip install pandas openpyxl`). Run them from this skill's folder.

### 1. Look first

```bash
python scripts/prepare.py --inspect "path/to/export.csv"
```

This lists every column with a few sample values and marks each as `answer`, `meta` or `PII (dropped)`. Read it. If a real question is marked meta, or a personal column isn't caught, say so and adjust before going on.

### 2. Prepare

```bash
# One export (Google Forms and most tools):
python scripts/prepare.py "path/to/export.csv" --outdir path/to/clean

# Several files of the same survey, labelled in file order:
python scripts/prepare.py "path/to/exports/*.csv" --outdir path/to/clean \
  --labels "Germany" "France" "Spain"
```

Globs are sorted alphabetically, and the inspect step prints the order. Check it matches the labels, then check the "rows per source" line after this step. A swapped label is the easiest way to ruin a stacked file.

Other options: `--participant-key <column>`, `--delimiter ";"`, `--merge-mode union|join`, and `--keep-pii` to keep emails, names and phone numbers (only if Garret asks; they're removed by default so the files are safe to give to AI).

### 3. Translate (you do this, or skip it)

If every answer is already in English, skip to step 4 with `--no-translate`.

Otherwise open `to_translate.json` (a list of `{"id", "text"}`, already deduplicated, so 800 rows often become a few hundred strings) and write `translations.json` in the same folder, mapping each id to English:

```json
{"t0001": "I found the navigation confusing", "t0002": "Very clear, loved it"}
```

Translate it yourself rather than calling a translation service. Rules:

- **English stays exactly as written.** Don't tidy up participants' words.
- **Codes, numbers, URLs and `[email]` / `[phone]` markers stay unchanged.**
- **Same option, same English.** "Weniger Werbung", "Menos anuncios" and "Moins de publicités" all become one English string, so answers line up across markets.
- **Keep the `Other:` marker** and translate the text after it.
- **Neutralise brand names in headers** when stacking markets ("How do you like Site A?" becomes "How do you like [the site]?"), since `source` already says which market. Leave brand names inside answers as written.
- **Keep the tone.** Blunt, sarcastic or angry answers stay that way in English.
- **Every id needs an entry.** The apply step stops if one is missing, on purpose.
- For large files, translate in batches and merge into one `translations.json`.

### 4. Apply

```bash
python scripts/apply.py --outdir path/to/clean
# or, when everything was already English:
python scripts/apply.py --outdir path/to/clean --no-translate
```

## Hand back

Give a 3 to 4 line summary: how many participants and questions, what was dropped (including personal details), which languages were translated, and anything flagged. Link `master_clean.csv` and `cleaning_report.md`, and suggest the next step:

- Numbers, means and charts: survey-analyzer on `master_clean.csv`.
- Themes and findings: research-distiller with `codebook.md` and `open_answers.md`.

Don't start analysing unless he asks. That's a separate job.

## When the data fights back

- **Files don't share a structure** (different number of columns): the script aligns the shared leading columns and flags it. If it's really a different survey, clean it on its own.
- **No participant id column:** fine. Rows still stack, and each still gets a P-id.
- **Multi-select answers in one cell** (Google Forms joins them with commas): left as one cell and summarised per option in the codebook. If an option itself contains a comma, say so in the summary.
- **Not sure if a column is junk:** keep it and flag it. An extra column is a small annoyance; a silently dropped answer is a real error.
- **PDFs, docs, transcripts or screenshots:** not tabular, so this skill can't clean them. Send them straight to research-distiller.
