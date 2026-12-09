---
name: ux-research-plan
description: Turn rough notes, sticky notes, Miro or FigJam boards, Figma screenshots, workshop output or a short brief into a shareable UX research plan, with method, target users, recruitment plan, outreach copy, research questions and expected outcomes. Use whenever someone wants to plan a user study, survey, interviews or usability test, write a research plan or brief, figure out who to recruit and how to reach them, or tidy messy research notes into a doc for stakeholders, even if they don't say "research plan".
---

# UX Research Plan

Turn messy input into a research plan people can read, sign off on and act on. The plan answers five things: why we're doing this, what we want to learn, who we'll talk to, how we'll reach them, and what we'll hand over at the end.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## 1. Gather the input

Input can be anything. Read all of it before writing.

- **Rough notes or a brief** in chat: use as is.
- **Screenshots** (Figma, Miro, FigJam, sticky notes, whiteboard photos): read them as images. Group sticky notes by colour or cluster, since colour usually means a category (problems, ideas, questions).
- **Links**: use whatever connector is available (Figma, Miro, Google Drive, Notion, Confluence). If none is connected, ask for a screenshot or paste.
- **An existing template** (theirs or their company's): follow its sections and order instead of the default one. Their format wins.

## 2. Ask only what you can't infer

Fill what you can from the input. Then ask, in one go (use AskUserQuestion if available), only for gaps that change the plan:

- **Output format** if not stated: Google Doc, Notion, Confluence, Word, a Claude doc, or Markdown. Default to a Claude doc if they don't answer.
- **Method** if unclear: survey, interviews, usability test, card sort, diary study, or a mix.
- **Who the users are** and whether they're internal or external.
- **How they can be reached**: Slack channel, email list, in-product banner, customer success team, panel (User Interviews, Respondent, Prolific), social.
- Deadline, and whether there's an incentive.

If something is still missing, write the plan anyway and mark the gap with `[TBD: ...]` so the reader can see what's open. Don't stall the whole plan on one blank.

## 3. Pick the method

Match method to the question, and say why in one line in the plan.

| If they want to know... | Use |
|---|---|
| How many, how often, how satisfied (baseline) | Survey (add CSAT or SUS for a number to track) |
| Why, how people think, what the workflow really is | Interviews, 5-8 per user group |
| Can people complete a task in the design | Usability test, 5 per round |
| How people group or name things | Card sort / tree test |
| Behaviour over time | Diary study |

A survey that ends with "Open to a 30 min follow-up chat?" is a strong combo: it gives numbers now and an interview list for later. Suggest it when a survey is the method.

Read `references/methods.md` for sample sizes, survey structure, screeners and interview guide tips.

## 4. Write the plan

Use the user's template if they gave one. Otherwise use the default in `references/template.md`. Its core sections:

1. Header table (initiative, team, leads, dates, deadlines)
2. Quick summary (2-3 lines)
3. Problem statement (business / users / design)
4. Hypothesis (what we expect to find, and what would prove it wrong)
5. Research goals and research questions
6. Method and why
7. Target users (who, how many, why them, who's out of scope)
8. Recruitment plan (channel, timeline, reminders, incentive, screener)
9. Outreach copy (ready to paste)
10. Study materials (survey questions or interview guide, at least a first draft)
11. Competitors to review (direct and indirect), if relevant
12. Outcomes and deliverables
13. Dependencies (RACI table)
14. Risks and bias (e.g. self-selected sample skews toward engaged users)

Skip sections that truly don't apply rather than filling them with filler. The hypothesis is never skipped.

**Hypothesis**: every plan has one, because it keeps the study focused and makes the results easy to judge. Write it as: "We believe [this is true] for [these users]. We'll know we're right if [result]. We'll know we're wrong if [result]."

- **Given in the input:** use it, tidied into the format above. Keep their meaning.
- **Not given:** propose one based on the problem and goals, and mark it clearly: `[Proposed hypothesis, needs confirmation]`. If there are a few likely ones, propose up to 3 and ask which to keep.
- **Too vague to test** (e.g. "users want a better dashboard"): suggest a sharper version and mark it as needing confirmation too.
- Make sure the research questions and the method can actually prove or disprove it.

**Research goals vs research questions**: goals are what the team wants to come away with ("get a baseline CSAT"). Research questions are what the study must answer ("Where do users go first when they're stuck?"). They are not the questions asked to participants. Keep the three levels separate.

## 5. Write the outreach

This is the section people skip and then rush later, so always include it. For each channel in the recruitment plan, write a ready-to-paste message:

- Slack or Teams post, plus a shorter reminder for midway through
- Email (with subject line)
- Follow-up invite for people who opted in to an interview
- Screener intro, if there is one

Good outreach: says who you are and why in one line, says how long it takes, says what's in it for them (incentive, or "it'll shape the tool you use every day"), has one clear link, and says when it closes. Keep it short. See `references/outreach.md` for examples.

**Voice**: if a writing-style or tone skill is available (for example one made with `voice-finder`), use it for the outreach copy and the summary so it sounds like the person sending it. Otherwise write plain and friendly, no jargon or corporate filler.

## 6. Deliver

- **Google Doc / Notion / Confluence**: if that connector is connected, create it there. If not, make a Claude doc (or .docx for Google Docs import) and say in one line which connection would let you put it there directly.
- **Claude doc**: default when no format is named.
- **Markdown / Word**: when asked.

After delivering, give a 2-3 line summary: the method, who you're recruiting and how, and any `[TBD]` gaps they need to fill. If you proposed the hypothesis, say so and ask them to confirm or change it before the study starts. Offer one next step (e.g. "Want me to build the survey in Google Forms?" or "Want an interview guide?").

## Writing style for the plan

- Plain words. Write for a product manager or engineer who hasn't done research.
- Bullets for lists, short paragraphs otherwise.
- Specific over vague: "5 KAMs who used Billing in the last month" beats "some users".
- Numbers where they help: sample size, dates, minutes per session.