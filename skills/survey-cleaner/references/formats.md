# Survey export formats

How common tools lay out their exports, so columns get classified right instead of guessed. All of them are one row per participant with the question text as the header, unless noted.

## Google Forms

Export from the Responses tab (Download responses, or link to Sheets and download CSV).

- **`Timestamp`:** first column, like `2026/03/12 10:15:22 pm GMT+1`. Metadata, kept as is.
- **`Email Address`:** only present when the form collects emails. Personal, dropped by default.
- **`Score`:** only on quiz forms. Metadata.
- **Short and long answer questions:** free text, one column each.
- **Multiple choice and dropdown:** one option per cell. An "Other" answer shows the person's own text directly, with no `Other:` prefix, so it looks like a new option. Expect a long tail of one-off values.
- **Checkboxes (multi-select):** all chosen options in one cell joined with `, `. The codebook counts each option separately.
- **Linear scale:** numbers, usually 1 to 5 or 0 to 10.
- **Grids** (multiple choice grid, checkbox grid): one column per row of the grid, named `Question [Row label]`. The script keeps the bracketed label.
- **Name, phone or address questions:** detected by their header and dropped as personal details.

## Useberry

Unmoderated testing exports, often one CSV per market and wave.

- File names look like `___T1-<code>.csv`, where `T1`/`T2` is the wave. The script reads it into `wave`.
- **Metadata:** `SessionID` (the participant key), `Session Name`, `Country` (where the participant is, which can differ from the market), `Device`, `User Agent`, `Browser`, `Date`, `Time (MILLISECONDS)`, `Status` (`SUCCESS` or `DROP_OFF`), `Group & Randomize` (usually empty, dropped).
- **Answer headers** are `Block name: question text`. The block name is English; the question text is in the market's language, often with the brand name in it.
- **Single choice with Other:** shows as `Other: <their text>`. Keep the marker, translate the text.
- **Multi-select:** comma-separated labels in one cell.
- **Likert:** numbers 1 to 5, never translated.
- Files of the same study have the same questions in the same order, so they stack by position.

## Typeform, SurveyMonkey, Microsoft Forms, Qualtrics

- **Typeform:** one column per question, plus `#` (response id), `Start Date (UTC)`, `Submit Date (UTC)` and `Network ID`. Multi-select can be spread over one column per option.
- **SurveyMonkey:** two header rows. The first row is the question, the second is the option or "Response". Before cleaning, combine them into one header row (for example "Question - Option"), or export the "condensed" format.
- **Microsoft Forms:** `ID`, `Start time`, `Completion time`, `Email`, `Name`, then questions. Multi-select is joined with `;`.
- **Qualtrics:** row 2 holds the question text and row 3 holds import ids. Delete those extra rows or export with "Use choice text" and a single header row.

## Safe to drop (always logged)

- Fully empty columns.
- Unnamed index columns (`Unnamed: 0`).
- Columns with the same value in every row (flagged in the report, in case it mattered).
- Personal details: emails, names, phone numbers, addresses (unless `--keep-pii`).

When unsure, keep the column and flag it.
