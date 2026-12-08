---
name: skill-reviewer
description: "Review Garret's own skills for gaps, broken links and weak triggers, check them against skill best practices, and explain when and how to use each one and how they chain together. Then offer ready-to-save fixes. Use whenever he asks to review, audit, check, tidy or health-check his skills, asks which skill to use for something, how his skills fit together, what skills he's missing, or why a skill didn't kick in, even if he only names one skill."
---

# Skill Reviewer

Garret has built a set of his own skills (case studies, interviews, portfolio, workouts and more). This skill checks them like a careful editor: what's missing, what's broken, what clashes, and how to get the most out of them. The review goes in the chat. Fixes are offered after, never made without his OK.

Keep every line plain and short: no jargon, no em dashes, no corporate filler. Explain any skill term the first time it comes up (for example, "description: the one line Claude reads to decide when to use a skill").

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## 1. Find the skills

Look for skill folders (each has a `SKILL.md`). Common places:
- Claude app: `~/.claude/skills/synced/<id>/`
- Claude Code: `~/.claude/skills/` and `.claude/skills/` in the project

If you can't find them, ask Garret to attach the skill or paste it.

**Scope:** by default, review only Garret's own skills. Built-in ones (docx, pdf, xlsx, pptx, docs, browser and computer-use skills, deep-research, skill-creator and similar) are skipped, since he can't change them. If he names one skill, review just that one. If he asks for everything, include built-ins but only use them for the "how they chain" and "overlaps" parts.

## 2. Run the quick scan

```bash
python <this-skill>/scripts/scan_skills.py <skills-folder>            # his own skills
python <this-skill>/scripts/scan_skills.py <skills-folder> --only name # one skill
```

It prints, for each skill: size, description, bundled files, which skills it links to and is linked from, and mechanical issues (missing "when to use", hard-coded paths, missing files, em dashes, too many all-caps rules). Treat these as leads, not verdicts. Some flags are fine on a closer look (for example, a script path that lives in his portfolio repo, not in the skill). Check each one before you report it.

## 3. Read each skill properly

Read every `SKILL.md` in full, plus any reference files it points to. Judge it against `references/checklist.md`, which explains each best practice and why it matters. Read the checklist before your first review in a session.

While reading, note for each skill:
- **When it kicks in:** 2 or 3 real phrases Garret might say that should trigger it.
- **What it needs:** inputs, connectors, folders.
- **What comes next:** the skill that naturally follows it, if any.

## 4. Write the review in chat

Use this shape. Keep it skimmable; full sentences only where a "why" needs explaining.

**Summary** (3 to 5 bullets)
- How many skills checked, how many Good / Needs work / Broken
- The 3 fixes that matter most, in order

**Skill by skill**
A short table first: skill, rating, one-line reason. Then, only for skills rated Needs work or Broken:
- **Gaps:** top 2 or 3, each with why it matters in one line
- **Fix:** what to change, specific enough to act on

Skills rated Good get no detail section. Don't pad.

**How to use them**
- **When each one kicks in:** one line per skill with an example phrase, e.g. *case-study-outline: "here are my notes for the Atolls project, outline it"*.
- **How they chain:** the real flows, written as arrows, e.g. case-study-outline → portfolio-showcase-writer → portfolio-media. Base these on what the skills say about each other (the scan's link lists) plus what's sensible. Say which links are written into the skills and which ones he has to remember himself.

**Overlaps and missing skills**
- Pairs that could both fire on the same request, and how to give each a clear edge
- Jobs or chain steps with no skill yet, only if you can point to real evidence (a step skills assume but none does, or something his skills refer to that doesn't exist)

End with one line offering fixes, e.g. "Want me to fix the top 3? I'll show each change before it's saved."

## 5. Fixes (only after he says yes)

- Change as little as needed. Keep the skill's name, voice and structure.
- Copy the skill folder to a working folder first; the installed copy is read-only.
- **Only SKILL.md changed:** use the `propose_skills` tool with `kind: "improvement"` and `edits` (old text → new text), up to 3 skills per call. If that tool isn't there, show the edits in chat.
- **Any other file added or changed:** package the whole skill folder as a `.skill` file and send it.
- Say the fix is delivered, not saved. Garret saves it from the card.
- After fixing, run the scan again on that skill and confirm the flags are gone.

## Things to avoid

- Don't rewrite a skill's content or personality when the ask is a review. Point out gaps; offer fixes.
- Don't invent problems to fill the report. "This one's in good shape" is a valid answer.
- Don't guess about tools or folders you can't see. Say "couldn't check" instead.
