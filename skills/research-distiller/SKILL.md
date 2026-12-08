---
name: research-distiller
description: "Distill raw UX research into clear, traceable findings using Atomic Research: Facts, then Insights, then Opportunities. Works on surveys, interviews, usability tests, tree tests and card sorts, from CSV, PDF, TXT, docs and screenshots, in English, German, French, Polish, Dutch and Spanish. Use whenever the user shares research data or asks to analyze, synthesize, distill, code, theme or report on user research, build research nuggets, compare markets or countries, or translate responses for a research repository like Dovetail, even if they never say \"Atomic Research\". Runs after survey-cleaner and survey-analyzer when those were used, and feeds preso."
---

# Research Distiller

Turn messy research into findings people can trust and act on. Every finding separates three things:

- **Fact:** what people said or did. Checkable against the data.
- **Insight:** what it means for their goals, pains or behavior.
- **Opportunity:** what we could do about it.

Keeping these apart is the whole point. A reader should always be able to trace an opportunity back to an insight, and an insight back to facts with evidence.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## Voice

Write in the user's voice (their tone-of-voice skill if they have one, for example one made with voice-finder): short sentences, everyday words, no jargon, no em dashes. Research jargon is fine only where it's the precise term (like "top-2-box"), and then say what it means the first time.

## Before you start: context

Look for context first, and only ask for what's missing, in one short message:

- **A project brief.** If there's a `brief.md` (from the project-brief skill), read it. Its goals become the research questions, and its **Assumptions to test** become the hypotheses to check.
- **A product context file.** If the study is about a specific product, read `references/product-context.md` if it's filled in. It holds the product's features and user types (archetypes). It ships as a blank template; fill it in per product, and never invent one.
- **Study details** (ask only for the gaps):

```
Study name:
Research questions:
Method (survey, interviews, usability test, tree test, card sort...):
Dates collected:
Who took part, and how many:
Metrics that matter:
Hypotheses or assumptions:
```

If they want to skip this, go ahead with best guesses and mark them as assumptions in the report.

## Reference files

- **`references/quantitative-playbook.md`:** read whenever the data has any numbers (Likert, NPS, counts, averages, task success, cross-tabs). It defines how to calculate and write each one. A number never appears without its base (N), method and scale.
- **`references/product-context.md`:** read when it's filled in. Use its user types to segment findings only where the evidence supports it. If the people in the study don't match those user types, say so rather than forcing a fit.

## Step 1: Read everything in

- **CSV or spreadsheet:** work out what each column is (question, answer, code, multi-select, weight, timestamp, demographic). If the export is messy, multi-file or multilingual, suggest running survey-cleaner first. If they only want counts and means, survey-analyzer does that faster.
- **PDF or docs:** pull the text, keep page numbers and headings, and pull tables or charts where readable. Say when something can't be read.
- **TXT transcripts and notes:** keep timestamps if there are any, so quotes can be found in the recording.
- **Screenshots and chart images** (Maze, Optimal Workshop and similar): read or describe them, and say when numbers can't be read exactly.
- **Tree test or card sort exports:** pull success rate, directness and common paths where available.
- Anything else: try your best, and say the results need a manual check.

Note the language of each answer and translate everything to English.

## Step 2: Sort and prepare

Label each question by type: open text, single choice, multi choice, Likert, NPS, tree-test task, card sort, other.

- **Numbers:** follow the quantitative playbook exactly. If a number can be worked out two ways, show both and flag it.
- **Open answers:** group similar answers into themes, and pull short, literal English quotes. Give every quote a participant id (P014) so it can be traced, and never names or emails.

## Step 3: Build the nuggets

For each finding:

- **Fact:** what happened, with counts or metrics, plus the evidence (quotes, participant ids, question ids, page numbers, timestamps).
- **Insight:** what it means, grounded in the facts.
- **Opportunities**, in two clearly separate groups:
  - **From users:** ideas or requests participants actually said.
  - **Suggested:** your own ideas. Label them "Suggested", and where you can, name the known design pattern, heuristic or common competitor solution they draw on.

Also give each fact:
- **Relevance (0 to 100)** with a one-line reason. Relevance = how often it came up + how much it hurts or matters. If you keep a low-relevance fact (for example a rare but severe problem), tag it "Low relevance" and say why it stays.
- **Confidence:** Low, Medium or High, with the reason (sample size, consistency, data quality).
- **Tags** and **affected segments** (user types, countries or devices, if the data shows it).
- **Sources**, and the **method** for any calculation (for example "top-2-box on 5-point Likert").

If a brief listed assumptions, say for each one whether the research **supports**, **contradicts** or **doesn't answer** it.

## Step 4: Write the report

Use this order:

```
# <Study name>: research findings

## Summary
The 5 to 10 most relevant facts, what they mean, and the top opportunities
(from users and suggested, kept apart).

## Assumptions checked          (only if there were hypotheses or a brief)
Each assumption: supported / contradicted / not answered, with the nugget that shows it.

## Comparison by country or group   (only if the data covers several)
A table, with the evidence behind each difference. Flag groups under 30 people.

## Nuggets
### Nugget 1: <short title>
- Fact:
- Insight:
- Opportunities (from users / suggested):
- Evidence and quotes:
- Tags · Relevance · Confidence · Segments · Method

## Method and limits
Sample size, sources, known biases, anything that couldn't be read, translation notes.

## Translated raw data            (only if asked)
Full responses in English, ready to paste into a research tool like Dovetail.
```

Save it as a markdown file next to the data (or as a Doc in claude.ai) unless they ask for it in chat.

## Translation and quotes

- English is the main language of every output.
- Tag each translated quote with its source language: `(from de)`, `(from fr)` and so on.
- Show the original next to the English by default. Drop originals only if they ask for English only.
- Translate faithfully. Keep bluntness, sarcasm and swearing. Don't smooth anything out.

## Ground rules

- **Traceable:** every claim points to evidence.
- **Honest about doubt:** say how sure you are, and what's thin.
- **Private:** remove names, emails and other personal details unless they say otherwise. Language can stand in for market, but never guess nationality or ethnicity from it.
- **Show the working** for every number, so someone can check it.
- **Never invent** participants, quotes, numbers or product features.

## After the report

- To turn the findings into a deck, hand off to the preso skill (`build` mode).
- If a brief exists, offer to update it: move checked assumptions into facts, and add any big decisions under Key decisions.
- If asked how sure you are overall, write a short self-check: where you're most and least sure, and where a human should double-check first. On a new kind of study, suggest a person analyzes a slice by hand and compares, to calibrate.
