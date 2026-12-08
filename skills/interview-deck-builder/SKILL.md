---
name: "interview-deck-builder"
description: "Build the whole interview presentation for a specific company: about me, experience, 1 to 3 case studies and why me, with talking notes. Use when the user is preparing for an interview and needs the full deck. For a single case study walkthrough, use case-study-presentation."
---

# Interview Deck Builder

Builds a slide deck for one interview with one company. It reuses the content from the user's case studies and interview notes. If they have an outline deck or template, follow its structure; otherwise use the structure below.

Trigger: The user says they are planning, preparing or presenting for an interview with a company, or asks for a deck for a role.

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
- **portfolio-showcase-writer:** the teaser. A skimmable write-up that gets recruiters and hiring managers to ask for an interview.
- **new-portfolio-page:** the page. Builds the case study page on the site, ready to build and publish.
- **case-study-presentation:** the full story. One case study as slides for the interview, tailored to the job.
- **interview-deck-builder (this one):** the whole interview deck. About me, experience, 1 to 3 case studies, why me. It uses case-study-presentation for each case study in it.

## Step 1: Ask what you need (one short message)

Ask only for what is missing:
- Company name and the role
- The job description, or a link
- How long the slot is, and how much is for presenting
- Which case studies they want to show. If they do not know, suggest 2 that match the job description and say why.
- Whether they have an existing deck to start from (a Figma link or file). If so, work on a copy and tailor it, as case-study-presentation describes.

If web search is available, look up the company briefly: what they make, who their users are, any recent news. Only use facts you found. Never invent anything about the company.

## Step 2: Pull the source content

Use the case study pages and the interview notes for each chosen project. Do not make up results, quotes or details. Where something is missing, mark it as a visible `[gap: what is missing]` right on the slide, in the spot where the fact would go, and shade it so it stands out. Also repeat it in that slide's speaker notes. Gaps include missing numbers, dates, quotes, visuals, and anything in the sources that conflicts (for example, two different dates for the same project). Never fill a gap with a guess.

## Step 3: Deck structure

Follow the Figma outline. Keep it short enough for the slot (about 1 slide per 2 minutes).

**Opening**
1. Cover: name, title, company and role it is for
2. Agenda: About me, then the case studies by name
3. About me: who I am, where I work, a couple of interests
4. Experience: companies, titles, dates, 2 to 3 lines each
5. My design principles: the 4 principles, ordered so the ones that fit this company come first
6. Why this company (optional): 2 or 3 plain points based on real research

**For each case study** (2 is the default)

Build each case study section by following case-study-presentation: its sources, its rules and its Key decisions slides. Inside this deck, shorten it to fit the slot, in this order:
1. Divider with the project name
2. Overview: one line on the project, plus company, role, timeline, contributions
3. Background and business problem (up to 3 points)
4. Goals or OKRs (up to 3 stats)
5. Discovery: how I found the problem
6. Pain points and opportunities (up to 3 each)
7. Solution and how we aligned
8. Design: before, explorations, wireframes and flows, prototype (use real visuals)
9. Testing: who, how many, what we wanted to learn, what we found
10. Final design
11. Problems I hit and pushback: up to 3 points in total, each with how I handled it. Take them from the case study docs or interview notes. Do not invent any.
12. Results (max 3)
13. Learnings (up to 3)

**Closing**
1. Other projects, in one slide, if time allows
2. Why me: 3 short points that match the job description
3. What colleagues say: only real quotes
4. Thank you and contact

## Rules

- **Results and learnings read as wins.** Each title names what they gained, proved or unlocked, using only real facts. Neutral results say what they gave the team. No shrug words like "no clear winner" or "less than expected". Follow the "Sell the work" section in portfolio-showcase-writer.
- **Max 3 points per slide.** Every slide gets at most 3 bullets, stats or ideas. If there is more, pick the 3 that matter most and move the rest to the speaker notes.
- **Max 2 quotes per case study. Max 3 results per case study.** Same limits as the portfolio.
- **Problems I hit and pushback belong on the slides.** They get their own slide in each case study (max 3 points), and the full story goes in the speaker notes. **What others owned and what did not improve stay in the speaker notes only.**
- Put these in the speaker notes for every slide: the 2 or 3 things to say, and a likely question with a short answer.
- Tailor, do not pad. Reorder and pick what matches the job description. Cut anything that does not help.
- Use the visuals that exist. Where one is missing, leave a clear placeholder and say what it should show.
- Write every line in the user's tone: plain, simple words, short sentences, no jargon, no corporate filler, no em dashes. Load the user's tone-of-voice skill first, if they have one, and follow it for slides and speaker notes. Read each slide back and swap any word a friend outside design would not use.
- Match the look of the portfolio site (colors and fonts from the brand system) so the deck feels like the same person.

## Step 4: Build it

- Default: Figma Slides, since it's the easiest to edit. Load the figma-use and figma-use-slides skills first.
- If they ask for Claude Slides: an editable deck that downloads as .pptx or PDF.
- If they name PowerPoint, use the pptx skill.

Finish with the deck link, a list of every gap by slide number (so they can fill them before the interview), and the 3 questions they are most likely to get.