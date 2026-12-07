---
name: preso
description: "Check and build the structure of a research or design readout: Context, Overview, Detailed Findings, Results, Next Steps. Audit mode finds missing sections, misplaced content, thin parts and hypotheses that never get an answer. Build mode turns raw findings (like a research-distiller report) into paste-ready slides. Use whenever Garret shares a deck, outline, research readout or design review and wants structural feedback, or pastes findings and wants a deck, even if he just says \"review my deck\", \"does this flow\", \"is anything missing\", \"tighten this design review\" or \"turn this into slides\". For interview decks about his own case studies, use interview-deck-builder instead."
---

# Preso

A good readout tells a closed story: what we believed and why, how we checked, what we found, whether each belief held, and what to do now. This skill checks that story is complete (**audit**) or builds it from raw findings (**build**). The author knows the content. Your value is structure.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## Pick the mode

- **Build:** he pastes raw findings (a research-distiller report, notes, data summaries) and wants slides.
- **Audit:** he shares an existing outline or deck and wants feedback.
- Unclear: ask in one line, or audit first and offer to build after.

## Voice

Plain words, short sentences, no jargon, no em dashes (plain-tone-writer). Slide text is short: a title that states the point, then at most 3 bullets.

## The framework

**1. Context:** why this work exists.
- **Problem:** the issue or gap.
- **Hypotheses:** what we believed going in. Numbered (H1, H2...) so results can point back.
- **Goals:** what we wanted to learn or achieve.
- **Target user:** who it's about.
- **Current status:** where things stand today: live data, running experiments, recent changes.
- **Recap:** what was already known or done.

**2. Overview:** how we investigated. Method, who took part and how many, when, and any limits.

**3. Detailed findings:** the evidence. One finding per slide, each with its numbers (with N) or quotes.

**4. Results:** close the loop. For each hypothesis: **held**, **failed** or **inconclusive**, with the evidence.

**5. Next steps and opportunities:**
- **Recommendations:** concrete, owned, in priority order.
- **Opportunities:** follow-up bets the findings surfaced.
- **Open questions:** what's still unanswered or out of scope.

Not every readout needs every part. The aim is that anything missing was left out on purpose, not forgotten. When something is missing, ask which it was.

## Audit mode

Run these passes in order, then report.

1. **Coverage.** Map each slide or section to a framework part. List parts that are missing or empty.
2. **Order.** Flag content in the wrong place: method inside findings, results before the findings that support them, recommendations in the context.
3. **Depth.** Flag thin parts: a finding with no evidence, a number with no base (N), a quote with no source, a target user that's just "users".
4. **Hypothesis loop.** List every hypothesis and find its result. Flag any hypothesis with no result, and any result with no hypothesis. This is the most common gap, so always do it.
5. **Current status check.** Is it really current (dated, live), or is it background that belongs in the recap?
6. **Next steps trace.** Every recommendation and opportunity should trace back to a finding or result. Flag any that appear from nowhere: the conclusion is running ahead of the evidence.

### Audit output

```
## Structure check: <deck name>

Overall: <one line: how complete the story is>

### Missing
- <part>: <missing on purpose, or forgotten? one-line suggestion>

### In the wrong place
- <slide/section> → <where it belongs, and why>

### Too thin
- <slide/section>: <what's missing, e.g. "no N for the 62%">

### Hypothesis loop
| Hypothesis | Result | Status |
|---|---|---|
| H1 ... | slide 9 | held |
| H2 ... | none | [GAP] |

### Next steps without evidence
- <recommendation>: <no finding supports it yet>

### Top 3 fixes
1.
```

Keep it to what matters. Don't rewrite the deck unless asked.

## Build mode

### Reading a research-distiller report

| Report section | Goes to |
|---|---|
| Study name, research questions | Context: problem, goals |
| Assumptions checked / hypotheses | Context: hypotheses, and Results |
| Method and limits | Overview |
| Summary | Opening summary slide |
| Nuggets: fact + evidence | Detailed findings (one nugget per slide, top relevance first) |
| Nuggets: insight | The slide title, written as the point |
| Comparison by country or group | Detailed findings (one table slide) |
| Opportunities from users / suggested | Next steps and opportunities (keep the two apart) |

For other input, infer the mapping from its structure and say what you assumed in the build notes.

### Steps

1. **Map** the input onto the framework.
2. **Run the hypothesis loop first** (audit pass 4). Any hypothesis without a result gets `[GAP: no result for H2. Held, failed or inconclusive?]` on its results slide.
3. **Mark missing data** as `[DATA NEEDED: what]` instead of dropping the slide.
4. **Write the slides** in framework order with the template below.
5. **Finish with build notes:** what's a placeholder, what's missing, what to check before presenting.

Never invent numbers, quotes, findings or conclusions. Every number keeps its base (N).

### Slide template

Use this for every slide, so it pastes cleanly into Slides, Keynote, Figma or a Claude deck:

```
---
### Slide <n> · <Framework part>
**Title:** <the point of the slide, as a full short sentence>
- <bullet, max 3>
- <bullet>
**Visual:** <chart, quote card, screenshot or none, and what it shows>
**Notes:** <what to say, 2 to 3 lines; the evidence and sources>
---
```

Typical length: 1 title slide, 1 summary slide, 2 to 4 context slides, 1 overview slide, 3 to 8 finding slides, 1 results slide, 1 to 2 next-step slides.

### Handing it over

Default to the slide text in chat or a markdown file. If he wants a real deck, offer a Claude Slides deck, or Figma Slides with the figma-use skills, or PowerPoint with the pptx skill.
