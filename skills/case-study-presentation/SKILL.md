---
name: "case-study-presentation"
description: "Turn one of the user's case studies into a presentation that tells the full story in an interview, tailored to the job description, in Figma Slides by default. Adapts an existing presentation if they have one, or builds a new one fast if not. Use when they want to present a case study in an interview, walk a panel through a project, or tailor a case study deck to a role."
---

# Case Study Presentation

Takes one case study and turns it into slides the user can walk an interviewer through, tailored to the job. This is the full story: the details, decisions and trade-offs behind the project, the part of the interview where the interviewers want to know how the user really works.

The goal is speed: a presentation that fits the job, ready to rehearse, in one run.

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
- **case-study-presentation (this one):** the full story. One case study as slides for the interview, tailored to the job.
- **interview-deck-builder:** the whole interview deck. About me, experience, 1 to 3 case studies, why me. It uses this skill for each case study in it.

Use this skill when the interview asks for one project walkthrough, when they want a single case study ready for a role, or when they already have a deck and only need one case study added or refreshed. If they need the full presentation with About me and Why me, use interview-deck-builder.

## Step 1: Ask what you need (one short message)

Ask only for what is missing:
- **The job:** company, role, and the job description or a link.
- **The case study:** which project. If they don't know, suggest the 1 or 2 that best match the job and say why in one line each.
- **Time:** how many minutes for the walkthrough (default 15 to 20).
- **An existing presentation?** A Figma link, a deck file, or none.
- **Build in:** Figma Slides unless they say otherwise (it's the easiest to edit). Claude Slides or PowerPoint if they ask.

If web search is available, look up the company briefly: what they make and who for. Only use facts you found.

## Step 2: Read the sources

Find these in the user's files or project (ask them to attach or paste them if you can't):
- The outline (from case-study-outline). If it's missing, build the outline first by following case-study-outline, without stopping for review.
- The case study page or write-up, and its images.
- Any interview notes. This is where the detailed material lives: problems hit, pushback, who owned what, what didn't improve.

Then pull the 4 to 6 things the job asks for most from the listing, as `R1`, `R2`… Every slide choice below serves these.

## Step 3: Existing presentation or new one

**They have one.** Read it first (Figma: metadata and screenshots of every slide). Work on a copy, never the original. Then tailor it:
- Reorder so the parts that prove `R1`, `R2`… come first and get the most time.
- Cut or move to an appendix what doesn't help this role.
- Update facts that changed since (check against the case study and notes, and flag any conflict).
- Add what's missing from the structure below, matched to the deck's existing look.
- List every change you made at the end.

**They have none.** Build it new with the structure below, in the look of the user's portfolio (its fonts and colours), so the deck feels like the same person.

## Step 4: Structure

About 1 slide per 1 to 2 minutes. Cut slides to fit the time, never cram.

1. **Title:** project name, company, their role, timeline.
2. **Why this project for this role:** one line linking it to the job (`R` items).
3. **Background and business problem:** up to 3 points.
4. **Goals:** up to 3, with real numbers if there are any.
5. **Discovery:** how the problem was found (research, data, who they talked to).
6. **Pain points and opportunities:** up to 3 each.
7. **Key decisions:** 2 to 4 slides, one per decision. Each shows the choice, why (data or insight), and what was ruled out. This is the heart of the full story.
8. **Design:** before, explorations, flows, prototype. Real visuals only.
9. **Testing:** who, how many, what we wanted to learn, what we found.
10. **Final design.**
11. **Problems I hit and pushback:** up to 3 points, each with how they handled it. From the interview notes only.
12. **Results:** at most 3. NDA numbers stay off.
13. **Learnings:** up to 3, written as rules they use now.
14. **Questions:** a closing slide.

## Rules

- **Tailor, don't pad.** The job description decides what gets the most time. Say in the notes which `R` item each slide proves.
- **Max 3 points per slide.** Move the rest to the speaker notes.
- **Max 2 quotes and 3 results** per case study, same as the portfolio.
- **Results and learnings read as wins,** using only real facts. Follow the "Sell the work" section in portfolio-showcase-writer.
- **Speaker notes on every slide:** the 2 or 3 things to say, and one likely follow-up question with a short answer.
- **What others owned and what didn't improve** go in the speaker notes only, ready if asked.
- **Gaps:** where a fact, number, quote or visual is missing, put a shaded `[gap: what is missing]` on the slide where it would go, and repeat it in the notes. Never fill a gap with a guess.
- **Voice:** plain words, no jargon, no em dashes. Follow the user's tone-of-voice skill if they have one (for example one made with voice-finder).

## Step 5: Build it

- **Figma Slides (default):** load the figma-use and figma-use-slides skills first, then build. Use the case study's real images.
- **Claude Slides:** an editable deck that downloads as .pptx or PDF.
- **PowerPoint:** use the pptx skill.

## Step 6: Hand it over

Reply with:
- The link or file.
- One line on how it's tailored (which `R` items it leads with).
- Every gap, by slide number.
- If they had an existing deck: the list of changes.
- The 3 follow-up questions they're most likely to get on this project, with a short answer each from the notes.
