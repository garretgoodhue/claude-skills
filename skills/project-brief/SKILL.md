---
name: project-brief
description: "Write a short, scannable design brief at the start of a new app, site, feature or design initiative: background, user and business problems, target users, success metrics, proposed UX activities, timeline, deliverables, stakeholders and open questions. Delivers it as a Google Doc, a Claude Doc or a markdown file, and the brief then feeds competitor-research, mood-board, the Claude Code build and later new-case-study. Use whenever Garret starts or plans something new (\"I want to build...\", \"new project\", \"new initiative\", \"app idea\", \"design brief\", \"help me scope this\", \"outline the goals\", \"plan the UX work\", \"kick off\"), even if he never says \"brief\". Also use to update a brief when scope, timeline, goals or a key decision changes."
---

# Project brief

The brief is the one page every later step reads, so Garret explains the project once. It's also what he shares with a PM, lead or client, so it has to be quick to scan and honest about what isn't known yet.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## How it reads

The brief gets skimmed, not read. Keep every part short:

- **Bullets and tables only.** No paragraphs. The quick summary is the one exception: one or two sentences.
- **One idea per bullet, about 12 words or fewer.**
- **Max 3 bullets** for problems, findings and goals. Pick the 3 that matter most.
- **Clear and honest.** Say what's known, what's a guess and what's missing. Direct wording, no softening.
- **No exaggerated words:** seamless, robust, powerful, revolutionary, game-changing, delightful, best-in-class, world-class, crucial, significantly, leverage, unlock, empower, cutting-edge, intuitive (unless tested).
- Follow the plain-tone-writer skill too: plain words, short sentences, no jargon, no em dashes.

## Step 1: Gather, then ask once

Start with what's already there: the conversation, shared files or links, an existing brief if this is an update, and any research he mentions. Then ask for what's missing in **one short message** (use the question tool if it's there). Give a default for each so he can just say "go".

Always ask (unless he already said):
- **Output:** Google Doc (default), Claude Doc, or a markdown file in the project
- **Is it a portfolio piece?** Decides whether the case study notes get added

Must have before writing:
- **What it is:** name (a working name is fine) and one line on what it does
- **Who it's for:** one main user and their situation
- **The problem:** what users can't do today, and why the business cares

Nice to have (default it, or mark it as a gap):
- Team and leads (business, product, engineering, UX)
- Start date, deadline and any fixed dates (launch, review, sign-off)
- Viewports (desktop, mobile web, iOS, Android)
- Metrics with a current baseline
- Past research or data
- Competitors, references, feel words (for new UI)
- What's in version 1 and what waits

Don't run a long interview. If he gave a lot, skip the questions and write.

## Step 2: Push back where it's vague

A brief only helps if the next step can act on it. Fix these with him before writing, or flag them in the brief:

- **A solution posing as a problem.** "Users need a dashboard" is a solution. Ask what they can't do today.
- **A goal you can't measure.** "Make it easy" becomes "Log a workout in under 30 seconds".
- **Everyone as the user.** Pick one primary user. Others go under secondary.
- **Too much for version 1.** Suggest what moves to "Not now", and why.
- **A timeline that doesn't fit the work.** Say so plainly, and offer what to cut or what date is realistic.

Never invent facts, numbers, names, baselines or research. Watch the business problems and metrics most: a plausible claim like "users who skip logging churn more" is still made up unless he said it or data shows it. Unknowns go in `[square brackets]` with a short prompt, e.g. `[Current conversion rate?]`. Guesses he agrees to go under **Assumptions to test**.

## Step 3: Propose UX activities and a timeline

Pick activities from what's **unknown and risky**, not a fixed list. Each one must answer a real question. 4 to 7 activities is typical. Common picks:

| If this is unknown or risky | Propose | Skill that helps |
|---|---|---|
| How the current tool works and where it breaks | Audit of existing tool, heuristic review | ux-heuristics-review |
| What others do | Competitive analysis | competitor-research |
| Why users struggle | User interviews or data review | ux-research-methods |
| What the look should be | Mood board, 2 directions | mood-board |
| The steps users take | User flow map, journey map | journey-mapping |
| Whether the design works | Usability test on a prototype | ux-research-methods |
| What engineering needs | Design specs and handoff | design:design-handoff |

Then build the timeline:
- Group activities into phases: **Discover, Define, Design, Test, Handoff**. Skip phases that don't apply.
- Use dates if the start date is known, otherwise week numbers (Week 1 to 2).
- Size it with these rough defaults, then adjust to the deadline: audit or competitive analysis 3 to 5 days, interviews 1 to 2 weeks, flows and wireframes 1 to 2 weeks, mock ups 1 to 2 weeks, usability test 1 week, specs 3 to 5 days.
- Add review or sign-off points as milestones.
- Mark the whole thing as **proposed**. Never fake precision: if the scope is unclear, say the timeline will firm up after Discover.

## Step 4: Write the brief

Use this structure. Drop a section only if it truly doesn't apply. A section with no info keeps its heading and a `[gap]` line, so readers see it's unknown, not forgotten.

```markdown
# <Name>: Design Brief

<One line: what it is and who it's for.>
Status: <idea / discovery / design / build / shipped> · Last updated: <YYYY-MM-DD>

## Background
| | |
|---|---|
| Initiative | |
| Team | |
| Business lead | |
| Product lead | |
| Engineering lead | |
| UX lead | |
| Brief date | |
| Estimated completion | |
| Key deadlines | |

## Quick summary
<1 to 2 sentences.>

**User problems**
- <max 3>

**Business problems**
- <max 3>

**Viewports:** <desktop / mobile web / iOS / Android>
**Primary user:** <one line>

## Target users
**Primary:** <who, their situation, what they do today instead>
**Secondary:** <if any>

## Success metrics
| Metric | What it measures | Baseline | Target |
|---|---|---|---|
| | | [current?] | <increase or decrease, by how much> |

## Scope
- **In version 1:** <the few must-haves>
- **Not now:** <what waits>

## Proposed UX activities
| Activity | Why (the question it answers) | Output |
|---|---|---|

## Timeline (proposed)
| Phase | Activities | When | Milestone |
|---|---|---|---|
| Discover | | Week 1 to 2 | |

## Deliverables
Items marked * are required.
| Deliverable | Needed |
|---|---|
| Audit of existing tool | |
| Competitive analysis | |
| UX research plan | |
| User journey map | |
| User flow map* | Yes |
| Wireframes | |
| Mock ups* (static) | Yes |
| Prototype* (clickable) | Yes |
| Design specs* (for dev) | Yes |

## Stakeholders
| Role | Who |
|---|---|
| Responsible (does the work) | |
| Approver (signs off) | |
| Support (provides resources) | |
| Consulted (gives input) | |
| Informed (kept in the loop) | |
| Dependent (can't move without) | |

## Previous research
**<Study name, date>**
- <max 3 key findings, with a link>

## Look and feel
<Only for new UI. Otherwise remove.>
- **Feel words:** <3 to 5>
- **Avoid:** <looks or tones to skip>
- **References:** <app: what to borrow>

## Risks and open questions
- **Assumptions to test:** <riskiest first>
- **Open questions:** <question, and who can answer it>
- **Risks:** <what could slip or fail, and the plan if it does>

## Resources
| Link | |
|---|---|
| Product brief | |
| Figma | |

## Next steps
- <the next 1 to 3 actions, each with an owner>

## Changes
- <YYYY-MM-DD>: Brief created.
```

**Portfolio piece?** Add this at the end so new-case-study can read the same file later. Leave it mostly empty, it fills in as the project goes:

```markdown
# Case study notes (fill in as you go)

## Basics
- Company:
- Dates (Month Year to Month Year):
- My role:
- Team (who else, and what they owned):
- Theme color (mint, lavendar, lime, aquaman, coral, naranja, yellow):

## The problem
- What was broken:
- Who it hurt:
- How we knew (data, tickets, interviews):
- Any numbers:

## What I did
- Main steps (research, flows, testing, design, handoff):

## Key decisions (2 to 4)
For each: the choice, why, and what I ruled out.
1.

## Results (up to 3 on the page)
-
- Can the numbers be shown? (yes / NDA):

## Quotes (up to 2, with who said them)
-

## Learnings (3 short ones)
-

## Tools and where AI helped
- Tools:
- Where AI helped:

## Figma links
-

## Interview only (never on the page)
- Problems I hit and pushback:
- What others owned:
- What didn't improve:
```

Fill Basics and The problem from Part 1, so he doesn't repeat himself.

## Step 5: Deliver it

**Google Doc (default).** The look comes from a style file in `styles/`, so every brief matches. Don't hand-write the HTML; the script does the styling.
- `garret` (default): Fraunces headings (title in Fraunces Black), Inter body, Site Black and grey only, tables with a shaded header row and no borders, Quick summary in a shaded box.
- `classic-serif`: an example of another look (Lora throughout, light borders).
- Someone else's style: copy `styles/garret.json` to `styles/<name>.json` and change the fonts, colors, sizes and borders. Fonts must be ones Google Docs offers. If the person isn't Garret, or he asks for a different look, ask which style to use (or offer to make one) before writing.
1. Write the brief as markdown first (the structure above), to a file. Keep the format the script expects: the status line starts with `Status:`, label/value tables start with an empty header row `| | |`, and the summary sits under `## Quick summary`.
2. Convert it: `python3 <this skill's folder>/scripts/brief_to_html.py brief.md --style garret > brief.html` (in Claude Code the folder is `~/.claude/skills/project-brief/`).
3. Upload with the Google Drive connector's `create_file`: `title` "<Name> Design Brief", `contentMimeType` "text/html", and the HTML as the content (a file reference if the tool offers one, otherwise `textContent`). Drive turns it into a real Google Doc.
4. Finish the doc. Docs drops a few things on import: the heavy title weight, rows that shouldn't split across pages, header rows that repeat, and headings that should stay with their table. Read the doc once (`read_doc`), save the JSON it returns to a file, then run `python3 <this skill's folder>/scripts/doc_fixups.py read_doc.json --style garret > requests.json` and pass that list as `requests` in one `update_doc` call.
5. Check it: read the doc back and confirm the headings, tables and summary box came through. If you can export a PDF, look at the pages for a table or heading left alone at the bottom of a page.
- If Drive isn't connected, say so in one line and offer a Claude Doc or markdown file instead.
- In claude.ai without a shell, write the HTML by hand using the values in the style file and the CSS in the script's `load_style()`.

**Claude Doc.** Use the docs skill.

**Markdown file.** Save it where the next steps look:
- Portfolio piece: `selected-work/<slug>-brief.md` in the portfolio repo (`~/Desktop/New Portfolio/garret-portfolio`; on the Claude app's device bridge it's `$HOME/mnt/garret-portfolio`). new-case-study reads it from there.
- Code project: `brief.md` in the project root, plus a line in its `CLAUDE.md` (create one if missing): `Read brief.md before planning or building anything.`

**Google Doc for a portfolio piece or code project:** also save the markdown file above, so the other skills can read it, and put the Google Doc link under Resources. The Google Doc is the one he shares. When something changes, update both.

The slug is lowercase with dashes, e.g. `rep-log`. If a brief already exists, update it instead of making a second one.

## Step 6: Hand off

Reply in 3 to 5 bullets:
- The link or file path
- The 2 or 3 biggest gaps or riskiest assumptions
- The first activity from the timeline, as a ready-to-use line, e.g. "Run competitor-research using the goal, primary user and competitors in the brief"

## Updating the brief later

When scope, timeline, a goal or a key decision changes, edit in place instead of starting over:
- Change the section and bump "Last updated".
- Add one line under **Changes**: date and what changed.
- Timeline slips: update the dates and say why in the Changes line.
- A design decision with a real reason ("Dropped social login, testers didn't trust it") also goes under **Key decisions** in the case study notes, with what was ruled out. It becomes the case study later.
- Move answered open questions into the section they belong to.
