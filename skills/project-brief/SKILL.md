---
name: project-brief
description: "Write a one-page project brief at the start of a new app, site, feature or design project: the problem, who it's for, goals, how to measure success, scope, constraints, look and feel, competitors and open questions. The brief then feeds competitor-research, mood-board, the Claude Code build and later new-case-study. Use whenever Garret starts or plans something new (\"I want to build...\", \"new project\", \"app idea\", \"help me scope this\", \"outline the goals\", \"kick off\", \"where do I start\"), even if he never says \"brief\". Also use to update a brief when the scope, goals or a key decision changes."
---

# Project brief

A brief is the one page every later step reads, so Garret only explains the project once. Competitor research takes its goal from it, the mood board takes the feel words, Claude Code takes the goals and scope, and at the end new-case-study turns it into a case study. A good brief is short, specific and honest about what isn't known yet.

## Voice

Follow the plain-tone-writer skill for every line: plain words, short sentences, bullets, no jargon, no em dashes. A brief is a working doc, not a pitch, so no selling and no filler.

## Step 1: Gather, then ask once

Start with what's already there: the conversation, any files or links he shared, and an existing `brief.md` if this is an update. Only then ask for what's missing, in **one short message** (use the question tool if it's there). Offer a sensible default for each question so he can just say "go".

Must have before writing (ask if missing):
- **What it is:** a name (a working name is fine) and one line on what it does
- **Who it's for:** one main user and their situation
- **The goal:** what should be true when this works

Nice to have (default or mark as a gap if he doesn't know):
- Why now, and what people do today instead
- How to tell it worked
- Must-have features for a first version, and what can wait
- Platform (phone, web, both) and any tech already chosen
- Deadline, budget, team, and whether it's a client, work or personal project
- 3 to 5 feel words, plus looks to avoid
- Competitors or apps he likes
- Whether it might become a portfolio case study

Don't run a long interview. If he gave a lot already, skip the questions and write.

## Step 2: Push back where it's vague

A brief is only useful if the next step can act on it. Before writing, fix these common problems with him, in the same message as your questions or as a short note in the brief:

- **A solution posing as a problem.** "Users need a dashboard" is a solution. Ask what they can't do today.
- **A goal you can't check.** "Make it easy" or "engaging" can't be checked. Turn it into something you could see or count: "log a workout in under 30 seconds", "5 friends use it weekly for a month".
- **Everyone as the user.** Pick one main user. Others can be listed as secondary.
- **Too much for version 1.** If the must-have list is long, suggest what to cut to "Not now" and say why.

Never invent facts, numbers, users or research. Anything unknown goes in `[square brackets]` with a short prompt, e.g. `[How many people use the current spreadsheet?]`. Guesses he agrees to go under **Assumptions to test**, not under facts.

## Step 3: Write the brief

Use this exact structure. Keep part 1 to about one page. Part 2 uses the same headings as the portfolio's `selected-work/_brief-template.md`, so new-case-study can read this file later without changes. Leave part 2 mostly empty: it fills in as the project goes.

```markdown
# <Name>: project brief

<One line: what it is and who it's for.>
Started <Month Year> · Last updated <YYYY-MM-DD> · Status: <idea / designing / building / shipped>

# Part 1: The plan

## Basics
- Company: <client, employer, or "Personal project">
- Dates (Month Year to Month Year): <start> to [end]
- My role:
- Team (who else, and what they owned):
- Platform: <phone / web / both, plus any tech already chosen>
- Theme color (mint, lavendar, lime, aquaman, coral, naranja, yellow): <only if it's a portfolio project, else leave blank>

## The problem
- What was broken: <what people can't do today, or what goes wrong>
- Who it hurt: <the main user and their situation>
- How we knew (data, tickets, interviews): <evidence, or [gap]>
- Any numbers:

## Who it's for
- Main user: <one person, in a sentence>
- What they do today instead:
- Secondary users (if any):

## Goals
- For the user: <what gets easier, faster or possible>
- For me or the business: <learning, revenue, portfolio, a client win>

## How we'll know it worked
- <2 to 4 things you could see or count, each with a rough target>

## Scope
- In version 1: <the few must-haves>
- Not now: <good ideas that wait>

## Constraints
- <time, budget, tech, content, accessibility, language, legal>

## Look and feel
- Feel words: <3 to 5>
- Avoid: <looks or tones he doesn't want>
- References he likes: <apps or sites, one line each on what to borrow>

## Competitors
- <name: one line on what they do and where they fall short>

## Assumptions to test
- <things we believe but haven't checked, riskiest first>

## Open questions
- <what needs an answer, and who can answer it>

## Next steps
- <which skill to run next and what it should use from this brief>

# Part 2: Case study notes (fill in as you go)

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

## Changes
- <YYYY-MM-DD>: Brief created.
```

Sections he has nothing for keep their heading with a `[gap]` prompt, so the next step knows it's unknown and not forgotten. Leave "Competitors" with what he named; competitor-research fills the rest.

## Step 4: Save it where the next steps will find it

- **Portfolio project** (he said it could become a case study, or it's client or work design): save as `selected-work/<slug>-brief.md` in the portfolio repo (`~/Desktop/New Portfolio/garret-portfolio`; on the Claude app's device bridge it's `$HOME/mnt/garret-portfolio`). That's where new-case-study looks. If the app also has its own code folder, add one line to that folder's `CLAUDE.md` pointing to the brief, so there's only ever one copy.
- **Code project** (personal app, not a case study yet): save as `brief.md` in the project's root folder, and add a line to its `CLAUDE.md` (create one if missing): `Read brief.md before planning or building anything.`
- **No folder** (claude.ai chat or project): make it a Doc if the docs tool is there, otherwise a markdown file he can download.

The slug is lowercase with dashes, e.g. `ptbuddy-workout-log`. If a brief with that name exists, update it instead of making a second one.

## Step 5: Hand off

Reply short:
- Where the brief is saved
- The 2 or 3 biggest gaps or riskiest assumptions
- The next step, as a ready-to-use line, picked from:
  - Not sure who else is out there: "Run competitor-research using the goal, user and competitors in brief.md"
  - Look not decided: "Run mood-board using the feel words, avoid words and references in brief.md"
  - Ready to build: "In Claude Code, read brief.md and propose a phased build plan for version 1"

## Updating the brief later

When something changes (scope, a goal, a cut feature, a key decision), update the brief in place instead of starting over:
- Edit the section that changed and bump "Last updated".
- Add one line under **Changes** with the date and what changed.
- If it's a design decision with a real reason ("Dropped social login, testers didn't trust it"), also add it under **Key decisions** with the why and what was ruled out. These become the case study's Key Decisions later, so capture them while they're fresh.
- Move answered open questions out of **Open questions** into the section they belong to.
