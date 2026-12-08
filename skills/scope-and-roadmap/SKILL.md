---
name: "scope-and-roadmap"
description: "Turn a user journey map into a short notes doc: gaps, open questions, product and marketing opportunities, research to do, scope options for the first release and a roadmap. Lays out options and trade-offs and lets the user decide. Use whenever the user wants to scope a release, plan versions, find gaps in a journey or write up journey findings. Runs after user-journey-map and feeds user-flow."
---

# Scope and Roadmap

Takes a journey map (usually from user-journey-map) and writes the notes that go with it: what's missing, what's open, where the opportunities are, and how the work could be split into releases. The user makes the scope calls. This skill lays out options and trade-offs; it doesn't decide for them.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

In the doc, guesses live in the Open questions table as "current guess", so they're easy to spot and overwrite.

## Voice

- Plain, simple words. No jargon, no em dashes.
- In chat, short plain sentences. Bullets only for a real list.

## 1. Take in the inputs

Read the journey map (board link or file), any research behind it, project notes about the product, and any constraints the user gives (time, budget, who it's for first). If there's no journey map yet, offer to run user-journey-map first.

## 2. Find gaps and opportunities

**Gaps** (something missing): does the product solve the problem it starts from, missing steps, broken hand-offs to other apps, data later steps need that nothing creates, dead ends, no way to measure success, stages with no research behind them.

**Open questions** (a decision the user needs to make), each with a current guess.

**Opportunities: product**: ways to close the gaps and grow the product.

**Opportunities: marketing**: who the next audience is, what makes it different from competitors (run competitor-research if they want this checked), where people look for a fix, store or search listings, building in public, the name, and how it makes money.

Keep the 4 to 8 that matter most in each.

## 3. Lay out scope options, let the user choose

Suggest two or three ways to cut the first release, for example "smallest thing to test on yourself", "first public version" and "full journey". For each: what's in, what waits, and the trade-off, in a few lines. Ask which to go with, or let them mix and match. Don't label anything in or out until they decide.

Once they decide, offer to mark the journey map: "*not in [release]*" under a stage header for a whole stage, or in a step's Screen note with what the release does instead.

## 4. Write the notes doc

Create a Claude Doc (or the doc format the user asks for), titled "[Product] journey notes". Link it to the journey map, and put a link to the doc on the map under its summary. Keep it easy to digest: short sections, one idea per line, tables for comparisons, no long paragraphs, nothing that repeats the map. Sections, in order (drop any that don't apply):

1. **In one line**: what the product does and who it's for
2. **Research behind the map**: table of source, what it is, which stages it backs; or "a first guess, not yet backed by research"
3. **Scope**: the release the user chose, then **Screens to build** (numbered) and **Waits for later** (short list)
4. **Open questions**: table of question and current guess
5. **Gaps to fill**: bold short name, then one or two sentences on why it matters
6. **Opportunities: product**
7. **Opportunities: marketing**
8. **Research to do next**: the biggest guesses and the quickest way to check each (a few short interviews, a survey, using it yourself for a week). Run bias-checker on any questions before they go out.
9. **Roadmap**: table of release, goal and what's in it
10. **Parked ideas**

When the user adds findings later, add them to the doc, not the board, unless they change a journey step.

## 5. Finish

Reply in a few short sentences: the doc link, the biggest gap, the scope they chose, and the offer: "Want me to map the user flow for these screens with user-flow?"
