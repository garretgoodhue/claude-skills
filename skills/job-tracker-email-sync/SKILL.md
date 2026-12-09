---
name: job-tracker-email-sync
description: Read the user's inbox for job application confirmations, interview invites and rejections, and update their job application tracker (a spreadsheet, Notion, Airtable, a Claude artifact or a plain file). Use for any request to update the job tracker, check for rejections, log new applications from email, or set up a tracker for a job search, even if they don't say "sync".
---

# Job tracker email sync

Keeps a job application tracker in step with the user's inbox. Rejections get marked as rejected, interview invites move to interviewing, and applications seen in email but missing from the tracker get a new row. It only reads mail. It never sends, replies, archives or deletes.

It works well as a scheduled task (for example every morning), so the tracker stays current without anyone thinking about it.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## First run: set up

Skip this section if a setup note already exists (see "Where to keep the setup note" below).

Ask, in one message, only what you can't find yourself:

1. **Where the tracker lives.** A Google Sheet, Excel file, Notion database, Airtable base, a Claude artifact with a database, or a CSV or Markdown file in a folder. If they have none, offer to make one (a spreadsheet is the safe default) with the columns below.
2. **Which inbox.** Gmail, Outlook or another. Check which connectors are available before asking.
3. **Languages** their job mail comes in, so the search covers words like "Bewerbung" or "candidature" too.
4. **How far back** to look on this first run. Default: the last 30 days.

Columns to use or map to (match the user's existing names, don't rename their columns):

| Field | What goes in it |
|---|---|
| company | Company name |
| role | Job title as written in the listing or email |
| status | Lead, Applied, Interviewing, Offer, Hired, Rejected, Closed, Withdrawn |
| date applied | YYYY-MM-DD |
| method | Job board, company site, referral, direct email, recruiter |
| listing link | URL of the job ad, if known |
| notes | Short dated notes, newest last |

If their tracker uses other status words, use theirs.

### Where to keep the setup note

Save a short note with: tracker location and how to reach it, inbox, languages, column mapping and the **last synced date**. Put it in Claude's memory if memory is on, or else in a `tracker-sync.md` file next to the tracker, or in a "Sync" tab or note inside the tracker itself. Every later run reads it first.

## Each run

1. **Read the tracker first.** Load every row so you know what's already logged. If the tool needs a version or row id to write, note it.
2. **Work out the search window.** From the last synced date minus 2 days (a small overlap catches late mail). If there is no date, use the window from setup.
3. **Search the inbox.** Use the email connector if it can read mail. If it can't (some connectors only draft or delete), open the webmail in a browser the user is signed in to. Search for:
   - Subject words for confirmations, invites and rejections, in every language from setup. English to start with: `application`, `applying`, `received`, `interview`, `unfortunately`, `next steps`, `position`.
   - Every company in the tracker still marked Applied or Interviewing, by name.
4. **Check the Sent folder.** People often apply by emailing a company directly and get no confirmation back. Look for sent mail that reads like an application (a role title, a portfolio or CV link, a note to a recruiter or jobs address). Log it as Applied with method "Direct email" and the sent date. Skip replies to clients, friends and newsletters.
5. **Open each relevant email and read it.** Subject lines and snippets are not enough. Confirm the company, the role and what the email actually is. "Position filled", "we decided to go with other candidates" and "we won't be moving forward" are rejections, as are the same phrases in the user's other languages.
6. **Skip mail that isn't about an application:** job alerts, newsletters, course ads, "join our talent community" mail.
7. **Update the tracker,** in one batch where the tool allows it:
   - **Interview invite or recruiter call** for a row: status Interviewing, add a note like `Recruiter call 2026-03-12`. If the company isn't in the tracker yet, add it as Interviewing.
   - **Rejection** of a row: status Rejected, add `Rejected 2026-03-14` to the notes. Keep the old notes.
   - **New application** not in the tracker: add a row with status Applied (or Rejected if the first email you see is already a no), the date from the confirmation email, the method, and a note like `Confirmation email 2026-03-10`.
   - **Wrong job title:** fix it if the email shows the real one.
   - Never delete rows, and never touch rows that didn't change.
8. **Save the new last synced date** in the setup note, only if the run finished. If it failed partway, leave the old date so the next run covers the gap.
9. **Reply briefly:** what moved to Interviewing or Rejected, what was added, anything skipped and why, and how far back you searched.

## Proof for a benefits office (optional)

Some people must show proof of their job search, for example to an unemployment office. If the user mentions this, or asked for it during setup, ask once at the end of a run: "Do you want screenshots of the listings and rejection emails as proof?" Offer: listings and rejections, rejection emails only, or not now.

- Never take screenshots or pick a save folder unasked.
- If they say yes, ask where to save them first. Screenshot each rejection email while it's open, and each listing that still loads from the tracker's link. Name files `Company - Role - rejection YYYY-MM-DD.png` or `Company - Role - listing.png`.
- Tell them which listings no longer load or have no link.

On a scheduled run with nobody there, put the question as the last line of the reply instead of waiting.

## Rules

- Read only. Never send, reply to, archive, label or delete email.
- If an email is unclear (a call with no company or role named), leave the tracker alone and flag it in the reply.
- If you can't reach the inbox or the tracker (signed out, connector missing, app offline), say so and stop. Don't guess from memory.
- Write notes in plain words. Use the user's date format if the tracker already has one.

## Ideas for later

Offer these only if the user asks how to get more from the tracker:

- Run it on a schedule, every morning or every few days.
- A weekly summary: applications sent, response rate, how long companies take to reply.
- Flag rows marked Applied with no reply after 3 weeks, so the user can follow up or close them.
- Pair it with `job-application-page`: each tailored page can add its own Applied row with the listing link.
