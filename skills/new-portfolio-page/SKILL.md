---
name: "new-portfolio-page"
description: "Turn a folder of project material (notes, docs, data, screens, Figma links) into a finished draft case study page on the user's portfolio site, with images, ready to build and publish, in one run. Use when the user hands over material for a new case study and wants a draft page, not just an outline."
---

# New portfolio page

The user drops raw material for a project. You turn it into a draft case study page on their site with copy and images already in place, then check it. **Run start to finish without stopping to ask.** Where something is missing, don't guess: leave a clear gap (see "Gaps") and keep going. They review everything at the end.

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
- **new-portfolio-page (this one):** the page. Builds the case study page on the site, ready to build and publish.
- **case-study-presentation:** the full story. One case study as slides for the interview, tailored to the job.
- **interview-deck-builder:** the whole interview deck. About me, experience, 1 to 3 case studies, why me. It uses case-study-presentation for each case study in it.

## 1. Learn the site first

Before writing anything, find out how the user's site handles case studies. This is the one place you may stop to ask, and only if you can't find it:

- Where case study pages live (for example `src/content/work/<slug>/`, `content/projects/`, `pages/work/`) and in what format (Markdown, MDX, HTML, a CMS export).
- The page fields and their rules (a content schema, front matter in existing pages, a template).
- What components or shortcodes the pages use for images, videos and quotes.
- Any brand or media rules (a DESIGN.md, a style guide).
- **The best finished case study.** Use it as your model for length, order and tone.
- Scripts for making a new page, checking one, or building the site (`package.json`, a Makefile).

If the site has no case studies yet, ask whether to write the page as Markdown they can paste in, and carry on in that format.

## 2. Set up

- Work out the slug from what the user says (lowercase with dashes, e.g. `checkout-redesign`).
- If the site has a script for new pages, use it. Otherwise copy the structure of the model page.
- Keep the raw material together in one folder (for example `inbox/<slug>/`). If files were handed over in chat, copy them there first.

## 3. Read everything

Read every file type properly (PDF, docx, slides, images, video). For each kind:
- **Notes and docs:** pull out the problem, role, steps, decisions, results, quotes and lessons.
- **Data (CSV, sheets, survey exports):** work out numbers in code, never by eye. Write down which file and which columns each number came from in an interview-notes file.
- **Figma links:** with the Figma connector, take screenshots of the frames that matter and save them with the raw material. If the connector isn't there, list the links in a gap.
- **Screens and recordings:** sort them into old screens, new screens, flows and process (sketches, whiteboards).

## 4. Outline

Follow the case-study-outline skill's 7 parts (Snapshot to Reflection) and save it next to the material as `<slug>-outline.md`. Don't stop for review. Flag gaps inside it.

## 5. Write the page

Fill in the page, replacing every placeholder you have real content for. Write plain: short sentences, no jargon, no em dashes, no corporate filler. Follow the user's tone-of-voice skill if they have one (for example one made with voice-finder).

A good order, unless the model page does it differently:
- **Top:** title, one-line summary, and the facts (date, role, company, services, tools if known).
- **The challenge:** 1 to 2 lines plus 2 to 3 points. Numbers only if they are real.
- **Results:** at most 3. If the material says NDA, keep those numbers off the page entirely.
- **My role:** what the user owned, and what others owned in one line.
- **The work:** 2 to 4 short paragraphs, each with one visual.
- **Key decisions:** 2 to 4. Each gives the choice, why (data or insight) and what was ruled out. Fold research into the decision that used it.
- **Quotes:** at most 2 on the whole page.
- **Learnings:** 3.
- **Interview only:** problems hit, pushback, who owned what in detail, and what didn't improve go in the interview notes, never on the page.

Keep the page as a draft (unpublished) if the site supports that.

## 6. Make the images

Use the portfolio-media skill. Make what the material supports:
- **Hero and card:** the strongest final screen, with alt text.
- **The work:** one visual per step (flow, wireframes, process).
- **Key decisions:** a cropped detail or a before/after for each decision where screens exist.
- **Videos:** from recordings, a scroll or walkthrough with a poster image.

Only use the user's real screens and material. Never make up a screen, a chart or a result. If a visual is missing, put a gap where it goes describing what it should show.

## 7. Check

- Run the site's own check or lint script if it has one. Fix every error and run it again until it passes.
- Build the site. Never reinstall packages in the user's real folder to make a build pass; if it fails for setup reasons, say so.
- Look at it: start the dev server and view the page at desktop and phone widths. Fix anything broken or crowded.

## 8. Report back

Keep it short, in bullets:
- What's on the page and which images were made
- Every gap left, as a checklist
- Anything you guessed at
- To publish: fill the gaps, mark it as published, run the check again

## Gaps

Never invent facts, numbers, quotes, names or decisions. When something is missing:
- Leave the value in `[square brackets]`, or use the site's own "todo" component if it has one, saying exactly what's needed, e.g. `[What did you rule out instead of email? (SMS, app)]`.
- If two sources disagree, use the project brief if there is one, and note the conflict in the interview notes.

## Don't

- Publish, commit, push or deploy. The user does that.
- Delete files. Move unwanted ones to a `_to_delete/` folder.
- Change other case studies, layouts or components unless a check needs it, and say if you did.
