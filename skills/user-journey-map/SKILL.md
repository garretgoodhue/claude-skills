---
name: "user-journey-map"
description: "Map a user journey for any app or feature from user research or notes, as an editable board in a classic journey map layout: stage columns, actions, screens, thoughts, an emotion curve, pain points and ideas. Use whenever the user wants a user journey, journey map or experience map, even from a rough idea. Feeds scope-and-roadmap and user-flow."
---

# User Journey Map

Turns user research and whatever else the user has into one clear journey map on a board they can edit. This skill maps the experience only. It doesn't decide scope, versions or a roadmap, and it doesn't write a notes doc: that's scope-and-roadmap. The screen-by-screen flow comes after, with user-flow.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

On the board itself, mark guesses by leaving them untagged and tag the rest (see step 1), so the board stays readable.

## Voice

- Plain, simple words. No jargon, no em dashes.
- Write user thoughts in first person, like a real person would say them ("Wait, what does this word mean?").
- Keep each board note short: one idea, under 12 words.
- No numbers or bullets on single notes.
- In chat, short plain sentences. Bullets only for a real list.

## 1. Take in the inputs

Research makes the map strong: interview notes, survey results, usability tests, a research summary or personas, support tickets, reviews or analytics. Other inputs: an idea, a brief, Figma links, screenshots of the product or of competitors.

Read everything first, including any project notes about the product. Pull files from connected apps (Google Drive, Notion, Figma) when the user points there. If the research is raw, run research-distiller first, or pull out the themes yourself: who the users are, the problem moments, what they do today, quotes, pains and feelings.

Tag what you use: "(research)" for research-backed points, "(stated)" for things the user said, no tag for guesses. When the user shares screenshots of how another product does a step, follow that pattern for the step.

## 2. Ask once, then build

Ask everything in a single question card, only for what the inputs don't already cover:

- Is there research to use? (if none was shared)
- Who is the user, what problem starts the journey and how does it feel, and what does success look like?
- Where should the map live: Claude Whiteboard (default), Figma (FigJam), Paper, Miro or another app? They can pick more than one.

Then build straight away. Don't stop again to agree the steps: the board is easy to edit. If the user says "do your best" or isn't around, skip the card, use the Whiteboard and mark guesses.

## 3. Cover the whole experience

Start before the product and end after first use. Use these stages, dropping or renaming any that don't fit, and let the research set the real steps:

1. 🔍 **Discover**: the problem shows up in real life, they look for a fix (Google, an AI chat, friends), compare options, land on the product
2. 🛠️ **Set up**: install, sign up, first choices
3. ✍️ **Use**: the core action, step by step
4. 📚 **Review**: where they see what they've done
5. 💬 **Get value**: the payoff moment
6. 🔁 **Repeat**: what brings them back. Add a dashed loop arrow if the journey repeats
7. ✅ **Master**: how they know they've succeeded

Aim for 10 to 12 steps. Past 12, merge steps or split the map across two pages so it stays readable.

## 4. Build the map

- **Claude Whiteboard:** have the Artifact tool list the types and create from the Whiteboard type. Follow the instructions it returns.
- **Figma (FigJam):** load the Figma skills for FigJam first, create a FigJam file, and build the layout with sections, text and connectors.
- **Paper:** read Paper's guide first, then build the layout as artboards and text layers. If Paper can't be reached, say its desktop app must be open and use the Whiteboard.
- **Miro:** use connected Miro tools if there are any; if not, search the connector registry and suggest it.
- **Another app:** use its connected tools, or suggest its connector, or build it in the browser, or as a last resort give a CSV or image to import.

If an app isn't connected, say so in one line, build on the Whiteboard and offer to copy it over later.

### Layout

**Top:** title ("[Product] user journey map"), a 2 to 3 sentence summary (what it covers, what it's based on: "based on 8 interviews" or "a first guess, not yet backed by research", the lowest point), and next to it **Scenario** and **Expectations** as two short text columns with a thin divider. No persona unless asked or the research has one.

**Stage columns:** one tall rounded column per stage in its own soft, muted colour (for example sand #EDE6DA, fog blue #DCE6EE, lavender #E7DFF0, sage #DDEBE1, clay #F3E3D6, olive cream #ECE9D0, mint grey #DDEDEA), with a header cell in the same colour: emoji plus stage name in caps ("🔍 DISCOVER").

**Lanes**, labelled in bold on the left:

1. **Action**: what the user does
2. **Screen**: where it happens ("(outside our app)" when it is)
3. **Thinking**: a first-person quote, from research where possible
4. **Emotions**: an emoji and one feeling word per step, placed high (good), middle (ok) or low (bad), joined by one smooth line
5. **Pain points**: what breaks, confuses, frustrates or embarrasses
6. **Ideas**: ways to fix that step

**No boxes:** text sits straight on the column colour. On a whiteboard, keep each note an editable shape filled with its column's colour. Mark the single biggest risk with a bold "**Biggest risk:**" label.

The board holds the map only: no screens lists, gaps, roadmap or long notes.

## 5. Spot the gaps

Walk the journey and note what is missing or doesn't connect: does the product solve the Discover problem, missing steps (sign-in, permissions, editing), places where the user leaves and nothing comes back, data a later step needs that nothing creates, dead ends, no way to measure success, and stages with no research behind them.

Don't put these on the board. Give the top 3 to 5 in the chat reply, and pass the full list to scope-and-roadmap if the user runs it.

## 6. Check and finish

Check: every step has something in every lane, every "(research)" point has a real source, the flow runs from the real-life problem to mastery, no step numbers, no jargon, no em dashes, no boxes inside the columns.

Reply in a few short sentences: where the map lives, what it's based on, the biggest pain point, the top gaps. Then offer the next step: "Want me to write the notes, scope and roadmap with scope-and-roadmap, or map the user flow?"

When the user asks for changes, edit the map in place, keep their own edits, and answer comment threads in the thread itself.
