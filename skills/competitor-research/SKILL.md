---
name: competitor-research
description: "Runs flexible competitor research on apps, products, tools and portfolios, then delivers a feature matrix, key takeaways, recommendations and an optional visual board. Use whenever the user asks to research, compare or benchmark competitors, apps, tools or portfolios, or asks \"what else is out there\"."
---

# Competitor Research

Help the user research competitors from their own goals and questions, then hand back a comparison matrix, takeaways and clear recommendations they can use right away.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## Writing style (applies to everything this skill produces)
- Plain, simple words. No jargon or corporate filler.
- No em dashes. Use commas, periods, or colons.
- Short bullets for anything with more than one point.
- Takeaways first, detail after.

## Step 1: Gather the brief

Look at the conversation first. Only ask for what's missing. Ask in one short message (or use the tappable question tool), never a long form.

The brief has four parts. Only **Goal** is required. Fill gaps with sensible defaults and say what you assumed.

1. **Goal (required):** what the research is for. Example: "find gaps for an ADHD mood app" or "see how designers show AI tools on their portfolio".
2. **Questions (optional, flexible):** what they want answered. If none are given, use the default questions in `references/brief-template.md`.
3. **Success criteria for picking competitors (optional):**
   - How many (default: 5 to 7)
   - Which categories (direct rivals, adjacent, big platforms, different regions)
   - Must-haves (example: available in Europe, has a free tier, rating above 4)
   - Named ones to include or leave out
4. **Optional criteria (only check these if asked or clearly useful):**
   - Platforms: iOS, Android, web, desktop, and whether data syncs between them
   - Pricing model
   - Privacy and GDPR
   - Accessibility
   - Research or expert backing
   - Tone of voice

Also confirm:
- **Which tools to use** (see Step 3) if it's not obvious.
- **Whether they want a visual board** of the screens, and in which tool: Paper, Figma or Wonder (see Step 7).
- **What the result feeds into** (example: the About section of their portfolio). The recommendations are written for that.

Before researching, play the brief back in 3 to 5 bullets and confirm the list. If they already gave a full brief, skip the check and go.

## Step 2: Pick the competitors

- Start with any they named.
- Fill the rest to match the criteria. Mix direct rivals with 1 or 2 adjacent ones, since gaps often show up there. When comparing people (portfolios), mix seniority levels and include some from their own market.
- For each, note in one line why it made the list.
- If a candidate fails a must-have, drop it and say why in one line.
- Pick sites that load without a login, so they can see the same things.

## Step 3: Research with the tools available

Use what's connected, in this order, and say which ones you used:

| Tool | Good for | Watch out for |
|---|---|---|
| Web search | Features, pricing, privacy policies, news, market and hiring context | Cite the source and date for each finding |
| Mobbin or Refero connector | Real in-app screens and flows | Mobbin needs a paid plan. If it errors, say so once and move on |
| Built-in browser or Claude in Chrome | Live sites, App Store pages, desktop and phone views | See the browser notes below |
| Your own knowledge | Filling gaps | Mark it as "from memory, may be out of date" |
| The user's screenshots | Missed-day screens, paywalls, settings | Ask them to paste them. Don't push for this |

**Approvals (keep interruptions low):**
- Once the list is set, tell the user the full site list and ask for access to all of them in one go, at the start.
- If prompts keep stopping the work, suggest they pick "Automatically approve" in the permission dropdown. They have to switch it on themselves.
- Visit each site once. Capture the text and the screen in the same visit, at desktop width (about 1280 x 800).

**Browser notes (learned the hard way):**
- Call `navigate` on its own (not inside a batch) the first time you visit a new site, so the user gets the permission prompt.
- If a site comes back "permission denied", stop. Don't keep retrying. Tell them in one line and move on with other sources.
- Pages with heavy animation need a few seconds to load before a screenshot. Wait, then capture.
- Decline optional cookies.
- App Store search pages (`apps.apple.com/us/iphone/search?term=...`) show 3 screenshots per app with no login. Scroll down and back up, then wait a few seconds so the images load before capturing. Clicking into a single listing can show an error page.
- Keep batches small (one site per batch). Big batches with many screenshots fail for being too large.
- Search results and "top 15" lists are leads, not proof. Open the real page before you write what a site does.
- Reset any window size you changed and close tabs you opened when done.
- Only take screenshots if the user wants them. If they say to skip them, skip them for the rest of the task.

**Honesty rules:**
- Never guess a feature. If you can't confirm it, mark it `?`.
- If something came from a third party and not the page itself, say so.
- Marketing screenshots show the best screens only. Say so when you rely on them.
- If a tool is blocked or fails, say so plainly and keep going with what works.
- Say how much you checked (for example "home and About pages only"), so a ✗ means "not seen there", not "doesn't exist".

## Step 4: Build the matrix

Follow the format in `references/matrix-format.md`. In short:
- One **overview table** (type, target user, pricing or role, platforms).
- One **features table** with a row per feature and a column per competitor.
- Add a column for **The user's own product or site** so the gaps are obvious. Only mark what you actually checked.
- Use this key in every matrix: ✓ yes · ~ partly · ✗ no · ? not sure
- Put short notes in cells only when they add meaning (example: "✓ 5 faces").
- Add rows for any optional criteria they asked for, like platform sync or GDPR.
- If there are more than 7, split into two tables rather than squeezing.

## Step 5: Write the takeaways and recommendations

This is the part they'll grab first, so make it sharp.
- **Key takeaways:** 3 to 5 bullets. Each one is a pattern across competitors, not a fact about one.
- **Gaps and chances:** 2 to 4 bullets on what nobody does well, tied to their goal.
- **Recommendations:** a numbered list, smallest effort first. Each is a clear action they can do, written for where the research feeds in (for example a page on their site). Include draft copy when the research is about wording, in their plain tone.
- **What the market says:** 1 to 3 facts from real sources (hiring reports, job posts, industry data) that back up the recommendations. Link each one.
- **Worth a closer look:** things to check next, and any `?` cells to confirm.

## Step 6: Deliver

Order of the final answer:
1. Key takeaways
2. Gaps and chances
3. Overview table
4. Features table (with their own column)
5. What the market says
6. Recommendations (with draft copy if relevant)
7. Worth a closer look
8. Sources and notes (tools used, what was from memory or a third party, what was blocked, how much was checked)

Where to put it:
- Short result: in the chat.
- Longer result, or if they want to keep or share it: a saved document (a Doc or artifact if available, otherwise a Markdown file). The saved report always includes every section above, not only the chat summary.
- If they ask for a Claude Code prompt instead, write the brief as a ready-to-paste prompt using `references/brief-template.md`, with a save path like `research/<topic>-competitor-analysis.md`.

In chat, give the one main takeaway, the link to the report and the board, and one next step. Don't repeat the report.

## Step 7: Visual board (when they want to see the screens)

Pick the tool they named. If they didn't, use Paper. Check it's connected first. If it isn't, say so in one line and offer another.

- **Paper:** save screenshots into a connected folder on their computer, create a new file, and place them with `paper-asset://` image paths.
- **Figma:** load the Figma skills first, create a design file, and add screenshots with the asset upload tool.
- **Wonder:** needs the Wonder connector (it has a Claude connector). Suggest connecting it if it's missing.

Board layout:
- Title with the date and the one main pattern.
- One card per competitor: screenshot, name, one line on what to borrow or avoid.
- A last card with the main recommendation.
- Match their brand fonts when the research is for their portfolio.

Check the board with a screenshot before saying it's done. If the connection drops, say what is unchecked. Link the board in the report, and the report on the board.

End by offering one next step, for example filling in the `?` cells once they paste screenshots, or turning the recommendations into the real page.