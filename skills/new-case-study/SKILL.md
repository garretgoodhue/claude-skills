---
name: "new-case-study"
description: "Turn a folder of project material (notes, docs, data, screens, Figma links) into a finished draft case study page on garretgoodhue.com, with images, in one run."
---

# New case study

Garret drops raw material for a project. You turn it into a draft case study page on his site with copy and images already in place, then check it. **Run start to finish without stopping to ask.** Where something is missing, don't guess: leave a clear gap (see "Gaps") and keep going. He reviews everything at the end.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## Where things are

Repo: `~/Desktop/New Portfolio/garret-portfolio`. In Claude Code that's the working folder. In the Claude app it's on the device bridge at `$HOME/mnt/garret-portfolio` (use device_bash).

| What | Where |
|---|---|
| Raw material for the project | `selected-work/inbox/<slug>/` |
| Project brief | `selected-work/<slug>-brief.md` (template: `selected-work/_brief-template.md`) |
| Older notes, if any | `selected-work/<slug>-interview-notes.md`, `selected-work/*<slug>*.md` |
| The page | `site/src/content/work/<slug>/index.mdx` (images sit next to it) |
| Videos and posters | `site/public/media/<slug>/` |
| Field rules for the page | `site/src/content.config.ts` (the source of truth) |
| Brand and media rules | `site/DESIGN.md` |
| A good finished example | `site/src/content/work/mfa/index.mdx` |

## Steps

### 1. Set up
- Work out the slug from what Garret says (lowercase with dashes, e.g. `atolls-dashboard`).
- If `site/src/content/work/<slug>/` doesn't exist, run `npm run new -- <slug> --title "<Name>" --company "<Company>" --theme <theme>` in `site/`. Theme by company: Wayfair `lavendar`, Deloitte `lime`, Contorion `aquaman`, Atolls `naranja`. New company: pick an unused one from `mint, coral, yellow`, and say which.
- If files were handed over in chat, copy them into the inbox folder first.

### 2. Read everything
Go through the inbox, the brief and any older notes. Read every file type properly (PDF, docx, slides, images, video). For each kind:
- **Notes and docs:** pull out the problem, role, steps, decisions, results, quotes and lessons.
- **Data (CSV, sheets, survey exports):** work out numbers in code, never by eye. Write down which file and which columns each number came from in the interview notes.
- **Figma links:** with the Figma connector, take screenshots of the frames that matter and save them as raw screens in the inbox. If the connector isn't there, list the links in a gap.
- **Screens and recordings:** sort them into old screens, new screens, flows and process (sketches, whiteboards).

### 3. Outline
Follow the case-study-outline skill's 7 parts (Snapshot to Reflection) and save it as `selected-work/<slug>-outline.md`. Don't stop for review. Flag gaps inside it.

### 4. Write the page
Fill in `index.mdx`, replacing every `[placeholder]` you have real content for. Write every line in Garret's voice (plain-tone-writer skill): plain words, short sentences, no jargon, no em dashes, no corporate filler.

Page order and rules:
- **Front matter:** `title`, `menuTitle`, `lede` (one line), `meta` (date, role, company, services, plus `tools` if known), `challenge` (1 to 2 lines of text plus 2 to 3 points, and `stats` only if there are real numbers), `results`, `learnings` (3), `card`.
- **Results:** at most 3 on the page, as `stats` (numbers) or `points` (with an icon: arrow, users, user-check, layers, compass, ticket-minus, book-open). If the brief says NDA, set `locked: true`, and never put those numbers anywhere else on the page.
- **## My Role:** what Garret owned, and what others owned in one line.
- **## The Work:** 2 to 4 short bold-lead paragraphs, each with one visual.
- **## Key Decisions:** required on every page. 2 to 4 `###` decisions. Each one gives the choice, why (data or insight) and what was ruled out. Fold research into the decision that used it.
- **Quotes:** at most 2 on the whole page (`<Quote>` or `<QuotePair>`).
- **Where AI helped:** add `<AiHelped items={[...]} />` if the material shows AI use.
- **Interview only:** "Problems I hit", pushback, what others owned in detail, and what didn't improve go in `selected-work/<slug>-interview-notes.md`, never on the page.

Components: `<Figure src="<slug>/file.webp" alt="..." />` (options: `width="text"` or `"narrow"`, `caption`), `<Video src="/media/<slug>/<name>" label="..." />`, `<ImagePair images={[...]} />`, `<Principles items={[...]} />`, `<Todo>...</Todo>`. Leave `draft: true`.

### 5. Make the images
Use the portfolio-media skill (it reads the tray color from the page's theme). Make what the material supports:
- **Hero and card:** the strongest final screen. Save as `cover.webp` (or similar), point `hero` and `card.image` at it, write both alt texts, and remove `heroTodo`.
- **The Work:** one visual per step (flow, wireframes, process).
- **Key Decisions:** a cropped detail or a before/after for each decision where screens exist.
- **Videos:** from recordings, a scroll or walkthrough with a `.jpg` poster, into `site/public/media/<slug>/`.

Only use Garret's real screens and material. Never make up a screen, a chart or a result. If a visual is missing, put a `<Todo>` where it goes describing what it should show.

### 6. Check
- Run `npm run check:case -- <slug>` in `site/`. Fix every ✗ and run it again until it passes. Fix the ! warnings you can (jargon, dashes, image size).
- Build: on Garret's Mac run `npm run check:case -- <slug> --build`. In the Claude app's Linux shell the Mac packages won't load, so copy `site/` without `node_modules` and `dist` to a temp folder, run `npm ci`, then build there. Never reinstall packages in his real folder.
- Look at it: start `npm run dev` and view `/work/<slug>/` at desktop and phone widths (preview tool or browser). Drafts show on the dev server only. Fix anything broken or crowded.

### 7. Report back
Keep it short, in bullets:
- What's on the page and which images were made
- Every gap left, as a checklist (the Todos and [placeholders])
- Anything you guessed at, like the theme color or the order
- To publish: fill the gaps, set `draft: false`, run the check again

## Gaps
Never invent facts, numbers, quotes, names or decisions. When something is missing:
- In front matter, leave the value in `[square brackets]` (results show these as TODO).
- In the body, use `<Todo>` saying exactly what's needed, e.g. `<Todo>What did you rule out instead of email? (SMS, app)</Todo>`.
- If two sources disagree, use the brief, and note the conflict in the interview notes.

## Don't
- Publish (`draft: false`), commit, push or deploy. Garret does that.
- Delete files. Move unwanted ones to `_to_delete/` in the repo.
- Change other case studies, layouts or components unless a check needs it, and say if you did.