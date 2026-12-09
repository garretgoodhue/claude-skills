---
name: job-application-page
description: Pick the best projects for one job application and make a tailored, unlisted portfolio page for it, with a "why it fits" line for each project. Use when the user shares a job listing (URL or pasted text) and asks for a portfolio, shortlist, or "page for this company", or asks which projects fit a role.
---

# Job application page

Takes one job listing and the user's case studies, ranks which projects fit the role best, and makes a short,
tailored page for that application: a greeting to the company, 2 to 4 projects with one "why it fits" line each,
and contact details.

The ranking is the main value. The page itself can live on the user's own portfolio site or be a single HTML file.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## 1. Find the material

You need two things:

- **The listing.** Fetch the URL or use the pasted text. Note: product area, main responsibilities, must-have
  skills, tools named, location, languages.
- **The case studies.** Look in the project for a folder of case studies (for example `content/work/`,
  `src/content/`, `projects/`), or ask the user to paste or attach them. A resume helps too, if there is one.

If you can't find any case studies, ask for them. Don't rank from memory.

## 2. Rank the projects

Show the user an overview they can scan, in this order:

1. **The role in short:** 2 to 3 sentences on what the job is, then the 4 to 6 things the listing asks for most,
   as a numbered list (`R1`, `R2`…). The project notes refer to these.
2. **Fit table**, ranked best first: one row per project with the columns Project · Fit (Strong / Some / Weak) ·
   Matches (the `R` numbers) · Suggested (yes or blank).
3. **One short block per project**, in the same order:
   - **What it is:** one sentence (company, what changed, for whom).
   - **Why it fits:** which `R` items it shows and the evidence from the case study (a method, decision or
     result). Name the listing's words next to the proof, so the link is plain.
   - **Weak spot:** what a hiring manager for this role might find off (B2B vs consumer, old, NDA numbers, far
     from the product area, unfinished notes or missing images). Write "None" if there is none.
4. **Suggested 2 to 4** and in one line why this mix (what it covers together, which `R` items still go uncovered).
   If one of the top 2 `R` items is left uncovered, offer **one swap** that covers it, and say what it gains and
   what it costs.
5. **Gaps:** things the role asks for that no case study shows.
6. **Drafts worth finishing:** unfinished case studies that would fit, and what is left before they can go live.

If a case study has open to-do notes (missing images, facts not yet confirmed), say how many in its block and
which ones matter for this role. Never base a "why it fits" line on a fact a note says is unconfirmed.

Facts only from the case studies. **Wait for the user to choose** before making the page.

## 3. Make the page

Ask where it should live, unless it's already clear:

- **On their own site.** Look at how the site is built and follow its patterns. If it has data files for pages
  (YAML, JSON, Markdown front matter), add one small data file per application and reuse the existing
  components, so every application page shares one design. **Never copy page code per company.** If the site has
  no way to do this yet, propose the smallest change that adds one, and wait for a yes.
- **As one HTML file** they can host anywhere: a single page with the greeting, the chosen projects (title, one
  line, "why it fits", link to the full case study) and contact details.

What the page holds:

- A greeting to the company and the role, for example "Hi <Company>! I'm <name>, a <role>."
- 2 to 4 project rows, each with one "why it fits" line.
- Contact details and, if they want, a link to the resume.

Keep the page unlisted: a hard-to-guess URL (for example `<company>-<4 random letters/digits>`), `noindex`, and
nothing on the public site linking to it. Once the link is sent, the URL never changes.

## 4. Fact-check, check and publish

**Fact-check every "why it fits" line before showing the page.** Break each line into its claims and put each next
to the line in the case study that backs it, quoted:

| Project | Claim | Case study says |
|---|---|---|
| checkout-redesign | tested with 12 users | "We ran 12 moderated sessions over two weeks" |

A claim with no matching line gets cut or rewritten, even if it sounds right. Watch for small add-ons that change
who did what ("led", "with the product manager", "the team") or make a result bigger than the source. Show the user
the table with the preview.

Then check the page itself:

- Every page loads, including any case study pages it links to.
- Every page is marked `noindex`.
- No site link leads off the application page to the rest of the site, unless the user wants that. Links to other
  sites, email and images are fine.

If the site has a dev server, a short script that fetches each page and checks these three things saves time on
every future application. Fix anything that fails before showing the user, then look at the page yourself.

**Publish only on an explicit yes.** Follow the user's own deploy steps. Once it's live, note the date it was sent
next to the page (for example a comment in its data file, or a line in a job tracker), so the set of pages doubles
as a record of where the user applied.

## Writing rules

- Facts only from the case studies and resume. Never invent numbers, tools or outcomes. Results under NDA stay hidden.
- Plain words, short sentences, no jargon. One sentence per "why". Follow the user's tone-of-voice skill if they
  have one (for example one made with voice-finder).
- Past job titles stay as they were held. Only the greeting uses the listing's role title.
