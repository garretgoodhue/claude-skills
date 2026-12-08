---
name: portfolio-showcase-writer
description: Write the portfolio teaser for a UX/product design project: a skimmable showcase whose job is to land the interview. Use this whenever the user wants to write up a project for their portfolio, draft a case study, build a showcase page, or turn a finished project into content recruiters and hiring managers can skim quickly. Trigger even if they don't say "case study" - e.g. "help me write up my emotion app for my portfolio", "turn this project into a showcase", "draft the case study for X". Also use if they ask about hero sections, before/after comparisons, results/metrics sections, or how to structure a project page for a portfolio site.
---

# Portfolio Showcase Writer

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## Which portfolio skill to use

- **case-study-outline:** the plan. Turns rough notes into the 7-part outline the other skills read from. Start here.
- **portfolio-showcase-writer (this one):** the teaser. A skimmable write-up that gets recruiters and hiring managers to ask for an interview.
- **new-portfolio-page:** the page. Builds the case study page on the site, ready to build and publish.
- **case-study-presentation:** the full story. One case study as slides for the interview, tailored to the job.
- **interview-deck-builder:** the whole interview deck. About me, experience, 1 to 3 case studies, why me. It uses case-study-presentation for each case study in it.

## What a showcase needs to do

This is the teaser. Its job is to get the interview, so it shows enough to make them want more. The full detail is for the interview itself (case-study-presentation).

Recruiters and hiring managers skim. They decide whether to keep reading in about 20 seconds. So the doc has to:
- Lead with the strongest visual and a one-line hook, not a slow wind-up
- Be scannable - short sections, bullets, a stats table, not walls of paragraphs
- Prove impact fast (results), then back it up with the story (how it was solved)

Keep that in mind at every step below - if a draft feels slow to get to the point, tighten it.

## Step 1: Gather the project info

Before writing, make sure you have (ask concise follow-up questions for anything missing - don't demand it all in one go):

- **Project name + one-line summary** of what was built or solved
- **Hero visual**: the single strongest visual (a shot, a GIF, a key screen) - describe it even if it hasn't been produced yet
- **Problem/opportunity**: 1-3 sentences on the challenge or market gap
- **Role**: what they owned, scope of responsibility
- **Results**: hard numbers (%, time saved, tickets reduced, etc.) AND softer wins (user or team sentiment, strategic value)
- **Before/after**: what changed, in sequence or comparison
- **Artifacts**: what exists - static screens, motion/GIFs, a prototype link

Optional, don't block on these:
- Timeline
- A closing reflection (what they'd do differently, or what's next) - most showcases end on one of these, but skip it if the user has nothing to say here

## Step 2: Write the doc

Use this template. Every visual slot gets a **visual brief** instead of an actual image - describe what should go there and why, in this format: `[VISUAL: type - what it shows - why it matters here]`. This skill writes the content, not the image itself.

```markdown
# [Project Name]

> [1-2 sentence hook - the pinnacle of what was built or solved]

[VISUAL: Hero - the highest-impact shot, GIF, or key screen - why: this is what earns the next 20 seconds]

## The Challenge

[2-4 sentences: the problem or opportunity]

**My role:** [scope, responsibilities]

## Results

| Metric | Result |
|---|---|
| [metric] | [number] |
| [metric] | [number] |

**Also worth noting:**
- [qualitative win - sentiment, efficiency, strategic value]

## The Work

[VISUAL: Before/after - sequence or side-by-side showing the evolution]

### Artifacts
- [VISUAL: Static screens - high-res shots of key states]
- [VISUAL: Motion - a GIF of the key interaction]
- [VISUAL: Prototype link - what it lets a viewer click through]

## What I'd take forward *(optional - include only if there's a real answer)*

[1-3 sentences: a lesson, or what's next for the project]
```

## Limits: 2 quotes, 3 results

- **Quotes: 2 max per case study.** Pick the two that prove the point best, ideally one that shows the problem and one that shows the outcome. If the source has more, leave the rest out and say which ones you cut, so the user can swap them.
- **Results: 3 max on the actual portfolio page.** Stats, result points and findings count together. Pick the three that matter most to a recruiter and say which you cut. The working doc can keep the full results table. The page and any MDX built from it cannot.

These apply to the doc, the page copy and any MDX built from it.

## Sell the work: every result and learning reads as a win

The page is a pitch. A recruiter reads the bold titles alone, so each one has to say what the user gained, proved or unlocked. Never a title that reads like a shrug or a fail.

- **Name the gain in the title.** What did it prove, unlock, de-risk, save or decide? "Two placements that work." not "No clear winner."
- **Neutral or mixed result? Find what it gave the team.** Freedom to choose, a safe option, a risk ruled out, a first baseline, a clear next step.
- **Comparisons lead with the winner.** Say what won and why, not that something lost.
- **Learnings are rules they now use, not struggles.** "Wording beats placement." not "Placement mattered less than expected." "Good questions are the real craft." not "Surveys are harder than they look."
- **Avoid shrug words in titles:** no clear, didn't, not much, less than expected, harder than, struggled, only, just, failed.
- **Quotes:** one quote can show the problem. If there is a second, it should show the outcome or a user who got it.

Positive, never made up:
- Only use facts from the source. Reframe the angle, not the facts. No new numbers, no "drove" or "transformed" unless the source backs it.
- What didn't work or didn't move goes to the interview notes, not the page.

Quick rewrites:

| Weak | Strong |
|---|---|
| No clear winner. Both placements were understood. | Two placements that work. Both were understood, giving the team two safe options. |
| Better header. | A header that pulls people in. |
| Search comes later. | Search is the fast lane. |
| Pick one design early. | Commit early to get clear answers. |

**Final check:** read every bold title on its own. If a recruiter could read it as a weakness, rewrite it.

## Keep these off the portfolio page: interview notes only

Two things belong in the interview, not on the page:

- **Problems I hit**, including the pushback I got. These are stories to tell out loud, with the full context.
- **What others owned.** Useful for explaining scope when asked, but it takes space away from what the user did.

Do not put them in the portfolio page or MDX. Write them into a short separate **interview notes** file for each project, with:
- Problems I hit, each with how I handled it
- Pushback I got, and how I won people over
- What others owned, and who I worked with
- What didn't work or didn't move, and what it taught me
- Gaps or facts to double-check before saying them out loud

If the source doc has these sections, move them across as they are. Do not rewrite them into case study copy, and do not invent anything to fill them.

## Step 3: Match the voice

Write every line of copy plain (and follow the user's tone-of-voice skill if they have one, for example one made with voice-finder): plain, down-to-earth, no jargon, no em dashes, short sentences, bullets over paragraphs. That skill is the single source of truth for the user's voice - if it changes later, this showcase should follow it rather than keeping a separate copy of the same rules.

One place to bend it: the Hero hook and the Results table can run leaner than a normal sentence (a stat standing alone, a punchy one-liner) since a showcase gets scanned, not read line by line. Never pad a real number out just to make it sound more "written."

## Step 4: Save it

Write the finished case study as one markdown file per project, named after the project (e.g. `emotion-motion-app-showcase.md`). Save the interview notes next to it as a second file (e.g. `emotion-motion-app-interview-notes.md`). Save both to the outputs folder and present it so it's easy to paste into the portfolio site later.

## Step 5: Image placeholders on the actual site

When the case study goes onto the site, every visual slot becomes a visible placeholder on the page, so the user can see where each image goes before they have it.

- **Every `[VISUAL: ...]` brief becomes a `<Todo>` box** in the same spot on the page (or the site's own placeholder component). Write it as one plain line: what the image is and what it should show. Example: `<Todo>Image: old homepage, mostly announcements, nothing to act on.</Todo>`
- **Start each box with the type:** `Image:`, `Video:`, `Before/after:`, `Sequence:` or `Prototype link:`.
- **Must-have vs. nice-to-have.** Visuals the story needs start with the type. Extra visuals that could help but aren't needed start with `Optional:`, e.g. `<Todo>Optional: Image: competitor dashboards from help centers.</Todo>`. Add 1 or 2 optional slots where a section is text only and a visual would help.
- **One box per visual.** Don't group several images in one box.
- **Hero:** if there's no hero image yet, use a plain placeholder `cover.png` in the theme colour, and put the hero brief in `heroTodo` in the front matter.
- **Put each box right under the text it supports**, not all at the end.
- **When the real image arrives**, swap the `<Todo>` for a `<Figure>`, `<ImagePair>` or `<Video>`, using the line from the box as the alt text or label.
- If the site has a "todo" component, use it; otherwise use a plain placeholder the user can find. Remind them to remove or hide every placeholder before sharing.