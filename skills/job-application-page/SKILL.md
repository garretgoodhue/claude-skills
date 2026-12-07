---
name: job-application-page
description: Make a tailored, unlisted portfolio page for one job application on garretgoodhue.com (/for/<company>-<code>), with its own About and resume. Use when Garret shares a job listing (URL or pasted text) and asks for a portfolio, shortlist, or "page for this company", or asks which projects fit a role.
---

# Job application page

One application = one small data file. The pages are shared code, so every application gets the same design and
any design change reaches all of them. **Never copy page code per company.** If something should look different,
change the shared component (see "Where things live") and check Home too.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## What the visitor gets

All under `/for/<id>/`, unlisted (`noindex`, nothing on the public site links here):

- `/for/<id>/`: the Home greeting saying "Howdy, <Company>! I'm Garret Goodhue, a <role in lower case> in Berlin…"
  (with the "hue" colour switch; acronyms like UI/UX keep their case), then "Selected Work"
  with the line "These are curated for you, for the <role> role.", then 2 to 4 project rows with one "why it fits"
  line each, then contact.
- `/for/<id>/about/`: the About page; its intro says the role applied for ("a <role> in Berlin").
  Past job titles stay as they were held.
- `/for/<id>/resume/`: the chosen resume version (`ux` or `product`). "See work" and the Website link lead back to
  `/for/<id>/`.
- `/for/<id>/work/<slug>/`: the case studies; menu, wordmark and pager stay inside the shortlist.

## Steps

1. **Read the listing.** Fetch the URL (web-fetch agent) or use the pasted text. Note: product area, main
   responsibilities, must-have skills, tools named, location, languages.
2. **Rank the projects.** Read the case studies in `site/src/content/work/*/index.mdx` (only ones with
   `draft: false`, or no `draft` field; a project without a home card still works). Show Garret an overview he can
   scan, in this order:

   1. **The role in short:** 2 to 3 sentences on what the job is, then the 4 to 6 things the listing asks for most,
      as a numbered list (`R1`, `R2`…). The project notes refer to these.
   2. **Fit table**, ranked best first: one row per project with the columns Project · Fit (Strong / Some / Weak) ·
      Matches (the `R` numbers) · Suggested (yes or blank).
   3. **One short block per project**, in the same order:
      - **What it is:** one sentence (company, what changed, for whom).
      - **Why it fits:** which `R` items it shows and the evidence from the case study (a method, decision or
        result). Name the listing's words next to the proof, so the link is plain.
      - **Weak spot:** what a hiring manager for this role might find off (B2B vs consumer, old, NDA numbers, far
        from the product area). Write "None" if there is none.
   4. **Suggested 4** and in one line why this mix (what it covers together, which `R` items still go uncovered).
   5. **Gaps:** things the role asks for that no case study shows.
   6. **Drafts worth finishing:** case studies with `draft: true` that would fit, and what is left before they can
      go live (open `<Todo>` notes, missing media, sign-off).

   Facts only from the case studies. **Wait for Garret to choose** before writing the file.
3. **Write the file** `site/src/content/for/<company>-<4 random lowercase letters/digits>.yaml`:

   ```yaml
   # Draft. Dev server only (draft: true), so it has no live URL yet.
   # Role: <listing URL>
   draft: true
   company: <Company>
   role: <Exact role title from the listing>
   shortRole: <Optional. Only when the full title reads badly in "a <role> in Berlin", e.g. "Senior Product Designer" for "Senior Product Designer Fan & Commerce". Used by the greeting and About intro; the "curated for you" line keeps role.>
   resume: ux        # ux for UX/UI/research roles, product for product designer roles
   projects:
     - slug: <case study folder name>
       why: "<one sentence, facts only>"
   ```

   The id (file name) becomes the URL and never changes once sent, even if the file is edited.
4. **Preview** on the dev server (`preview_start` name `site`, port 4321): check `/for/<id>/`, `/about/`,
   `/resume/` and one case study. Confirm links stay inside `/for/<id>/`.
5. **Publish only on an explicit yes.** Set `draft: false`, then ship following the deploy notes (build on
   `origin/main`, never push the local branch as is). The resume's Website link and `/for/<id>/` only work live
   after this.

## Writing rules

- Facts only from the case studies and `site/src/data/resume.ts`. Never invent numbers, tools or outcomes.
  Results under NDA stay hidden.
- Garret's voice: plain words, short sentences, no jargon, no em dashes. One sentence per "why".
- Title on the site is Senior Product Designer, 9 years; only the application's About intro uses the listing's role.

## Design rules

- No divider lines, hairlines or bordered rows anywhere. Separate with space.
- No skill tags on project rows, no intro paragraph, no resume button on the shortlist page.

## Where things live (site/)

| What | File |
|---|---|
| Application data | `src/content/for/<id>.yaml` (schema: `shortlists` in `src/content.config.ts`) |
| Shortlist page | `src/pages/for/[list]/index.astro` |
| Greeting + hue switch (shared with Home) | `src/components/Greeting.astro` |
| Project rows (shared with Home) | `src/components/ProjectSlat.astro` (`href`, `description` props) |
| About (shared with /about) | `src/components/AboutPage.astro` |
| Resume (shared with /resume) | `src/components/ResumePage.astro`, copy in `src/data/resume.ts` |
| Shortlist helpers | `src/lib/shortlist.ts` |
