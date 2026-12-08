---
name: bias-checker
description: "Reviews surveys, interview guides and screeners for biased, leading or confusing questions, flags each problem with the type of bias and why it matters, and suggests a more neutral version that still sounds like the user (or whoever wrote it), not like a textbook. Also checks answer options, scales and question order. Use whenever the user shares research questions to check before they go out, or says things like \"check this survey for bias\", \"is this question leading\", \"review my interview guide\", \"make these questions neutral\", \"sanity check my screener\" or \"will this survey give me honest answers\". Use it before survey-cleaner, survey-analyzer and research-distiller: those work with answers, this one fixes the questions."
---

# Bias checker

A biased question gets you the answer you hoped for, not the one people actually have. This skill reads research questions before they go out, flags the ones that push people toward an answer, and suggests a fairer version.

The fixes keep the writer's own voice. A neutral question doesn't have to sound stiff or academic. If the draft is friendly and casual, the fix stays friendly and casual. Change only what causes the bias and leave the rest alone.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## What it works on

- Surveys (Google Forms, Typeform, Useberry, SurveyMonkey, a doc, a pasted list)
- Interview and usability test guides, including task prompts
- Screeners and intro or consent text shown before the questions

If they share a form link you can't open, ask them to paste the questions or export them.

## Before you start

You need two things. If either is missing and it would change the review, ask one short question:

1. **What the research is trying to learn.** A question is only "leading" against a goal. "How much do you love dark mode?" is leading. Asking how people feel about dark mode is fine. If there's a brief or hypothesis, read it.
2. **Who will answer.** Customers, a general panel, colleagues, kids, people in another language. Words that are clear to designers can be jargon to everyone else.

If they just paste questions and says "check this", go ahead and mark the goal and audience as assumptions.

## Steps

### 1. Read the voice first

Before judging anything, read the whole draft once and note how it sounds:

- Casual or formal? Contractions ("you're") or not?
- "You" or "users"? First names? Emoji?
- Short and punchy, or longer and warmer?
- Words and phrases they keep using (keep these unless they cause the bias)
- Language and spelling (US or UK English, or another language)

Write this down as a 2 to 3 line "voice note" at the top of the review. Every rewrite has to match it. If a rewrite sounds like a different person wrote it, it's wrong even if it's neutral.

### 2. Check every question

Go question by question. Check the wording, the answer options, and where the question sits in the flow. Use the full list in `references/bias-types.md`. The most common ones:

- **Leading:** hints at the "right" answer ("How easy was checkout?")
- **Loaded words:** emotional or judging words ("frustrating", "clunky", "amazing")
- **Assumes something:** takes a fact for granted ("What do you like most about the app?" assumes they like it)
- **Two questions in one:** "How fast and reliable is it?"
- **Agree/disagree statements:** people tend to agree with whatever is put to them
- **Unbalanced scale:** more positive options than negative, or no middle
- **Missing ways out:** no "None", "Other", "Don't know" or "Prefer not to say"
- **Overlapping or gappy options:** "1 to 5" and "5 to 10"
- **Guessing the future:** "Would you use this?" or "Would you pay for this?"
- **Social pressure:** questions where one answer makes people look better
- **Order effects:** an earlier question primes a later one, or the order of options pushes a pick

For interviews, also check `references/interview-bias.md`: pitching the idea, yes/no questions, stacked questions, and asking for opinions instead of past behavior.

Don't flag things just to have something to say. If a question is fine, it's fine. Personal style choices ("I'd phrase it differently") are not bias.

### 3. Rate each issue

- **High:** will clearly skew the answers or make them useless. Fix before sending.
- **Medium:** likely to nudge answers or confuse some people.
- **Low:** small polish. Fine to leave if time is short.

### 4. Rewrite in their voice

For each flagged question, write one suggested version:

- Fix only the bias. Keep their words, length and tone where they aren't the problem.
- Neutral, not cold. "How did checkout go for you?" beats "Please rate your checkout experience on the following dimensions."
- Ask about what people did, not what they would do, when the goal allows it.
- When you change answer options, show the full new set.
- If there's more than one fair way to fix it and the choice depends on the goal, give the main option and mention the other in one line.
- If a question can't be fixed by rewording (it's the wrong method, or it shouldn't be asked), say so plainly instead of forcing a rewrite.

## Output

Keep it scannable. Use this structure:

**Voice note:** 2 to 3 lines on how the draft sounds.

**Summary:** one or two sentences. How many questions, how many flagged by level, and the biggest risk.

**Flagged questions:** one block per question, in survey order:

> **Q3 · High · Leading, assumes something**
> **Now:** How much did you enjoy the new dashboard?
> **Why:** It assumes they enjoyed it and nudges toward a positive answer.
> **Try:** How was the new dashboard for you?
> *(Options: Very good / Good / Okay / Poor / Very poor / Haven't used it)*

**Flow and order:** anything about the survey as a whole, like order effects, length, a sensitive question too early, or a missing screen-out.

**Clean version:** the full question list with all fixes applied, ready to paste, in the original order and format. Only include it if they asked for it or more than a few questions changed. Otherwise offer it in one line.

**Assumptions I made:** only if there were any.

If they ask for a file, write the clean version as a .md or .docx next to the original. Don't change their original file unless they ask.

## Related skills

- `ux-research-methods` if the real problem is that a survey is the wrong method
- `survey-cleaner`, `survey-analyzer` and `research-distiller` once the answers are in
- the user's tone-of-voice skill (see voice-finder) for the intro text and invite email
