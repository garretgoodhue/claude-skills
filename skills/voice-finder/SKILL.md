---
name: voice-finder
description: "Helps anyone define their own writing voice for AI. Collects 3 to 5 real samples of their writing (emails, Slack or Teams messages) and a few short answers, pulls out their patterns (openers, closers, sentence length, how they ask for things, words they use and avoid), checks the result with them, then writes a personal tone skill they can install so Claude drafts in their voice. Use whenever someone says things like \"make Claude write like me\", \"find my voice\", \"define my tone\", \"my AI emails don't sound like me\", \"build a writing style skill for me\", \"capture how I write\" or \"make a tone of voice guide from my emails\"."
---

# Voice Finder

Most AI drafts sound like nobody in particular. This skill fixes that for one person. It studies how they really write, then turns it into a small skill file Claude can follow every time they ask for an email or message.

The goal is to **capture** their voice, not improve it. If they write short and blunt, the skill says short and blunt. If they use exclamation marks, it keeps them.

Write everything you say to the person in plain words and short sentences. No jargon, no hype.

## Assumptions

Work only from what the person gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## 1. Ask for samples

Ask for 3 to 5 real things they wrote and sent. Say why: the patterns come from real writing, not from how they think they write.

Good samples:

- A mix of people: a coworker, a boss or client, someone outside work if they like.
- A mix of jobs: asking for something, giving an update, saying no or delivering bad news, saying thanks.
- Written by them alone. Not drafts from AI, not text a teammate edited, not templates.
- Recent, so they still sound like them today.

Tell them to remove or swap anything private first: names, email addresses, phone numbers, company secrets. Something like "[coworker]" or "[client]" is fine.

If they share fewer than 3, you can still go on, but say the result will be rougher and mark it as **[Assumption: based on only N samples]**. If they share more than 5, use them all.

## 2. Ask a few questions

Ask these in one short message. Keep it to what you can't see in the samples.

1. Who do you write to most? (Team, clients, your boss, the public, friends.)
2. Do you write differently to different people? How?
3. On a scale from 1 (very casual) to 5 (very formal), where do you usually sit?
4. Any words or phrases you hate seeing in your own writing? (For example "circle back", "hope this finds you well", "leverage".)
5. Any habits you want to keep, even if they break a rule? (Lowercase, emoji, starting with "So", no sign-off.)
6. Which languages do you write in?
7. What should the skill be called? Suggest `<their-first-name>-voice` or `my-voice` if they have no idea.

If an answer clashes with the samples (they say "formal" but the samples are relaxed), don't pick one yourself. Point it out and ask which one the skill should follow.

## 3. Pull out the patterns

Read every sample closely. Look for things that show up in **at least two samples**. One-offs are not patterns. Count where you can instead of guessing.

| What to look at | What to note |
|---|---|
| Openers | How they start: "Hi Sam,", "Hey", straight into the point, a greeting plus a line of small talk |
| Closers and sign-off | "Thanks!", "Cheers", "Let me know", their name, nothing at all |
| Sentence length | Rough average words per sentence. Do they mix short and long, or stay short? |
| Message length | Number of lines or paragraphs. Do they use bullets? |
| Asking for things | Direct ("Can you send X by Friday?"), soft ("Would you mind..."), or with a reason first |
| Saying no or bad news | Do they say it first, or lead up to it? Do they offer a fix? |
| Thanks and praise | How often, how big ("Thanks" or "This is amazing, thank you!!") |
| Punctuation | Exclamation marks, dashes, ellipses, emoji, all lowercase, missing full stops |
| Words they reach for | Repeated words and phrases that sound like them |
| Words they never use | Formal or corporate words that are missing from every sample |
| Warmth and humor | Jokes, personal notes, how much small talk |
| Changes by audience | What shifts when they write to a client vs a teammate |

Keep a short quote (a few words) from their samples as proof for each pattern. You'll show these in the next step.

## 4. Check it with them

Before writing any file, show them a short profile in chat:

- 5 to 8 plain rules that describe their voice, each with a short quote from their samples as proof.
- Their words to use and words to avoid.
- One new test message in their voice, on a made-up everyday topic (like moving a meeting). Say clearly that it is a test, not a real message.

Then ask: "Does this sound like you? What's off?" Fix what they point out. Repeat until they say it's right, or they ask you to go ahead.

## 5. Write their tone skill

Write a `SKILL.md` they can install. Use the name from step 2. Fill it only with what came from their samples and answers. Use this outline:

```markdown
---
name: <their-skill-name>
description: Drafts and rewrites emails, Slack messages and other outgoing text in <name>'s own voice. Use whenever <name> asks to write, draft, reply to, rewrite or clean up a message, even if they don't mention tone.
---

# <Name>'s voice

## Purpose
One or two lines: what this skill is for and who it writes as.

## The voice
5 to 8 short rules from the profile. Each one concrete ("Most sentences are under 15 words"), not vague ("Be concise").

## How I start and end
Typical openers and sign-offs, with the usual one first.

## How I ask for things, say no and say thanks
One or two lines each, with a short example.

## Words I use / words I never use
Two short lists.

## By audience
What changes for clients, the team, a boss, friends. Leave out any audience they don't write to.

## Examples
2 or 3 short real samples, cleaned of private details, only if they agreed to include them.
1 or 2 before/after pairs: a generic AI-style draft, then the same message in their voice.

## How to use this
1. Draft the message.
2. Check it against the rules and word lists above.
3. Keep their habits, even ones that break grammar rules.
4. If unsure about the audience, ask.
```

Rules for writing the file:

- **Ask before putting their real samples in the file.** Some people want only the rules, not their messages. If they say no, write the before/after pairs from scratch on made-up topics and say so.
- **Strip private details** from anything that goes in: names, emails, numbers, client names. Check twice.
- **Don't add rules they didn't show.** No "always be polite" or "avoid jargon" unless their samples or answers back it up.
- **Keep it short.** Under about 150 lines. A long tone guide gets ignored.
- Mark anything you filled in yourself as **[Assumption: ...]** in the file so they can check it later.

Save it as `<their-skill-name>/SKILL.md` and give them the file.

## 6. Help them install and test it

Tell them how to install it. Only give the steps for the tool they use, and if you're not sure the steps match their version, say so.

- **Claude Code:** put the folder in `~/.claude/skills/` (just for them) or in a project's `.claude/skills/` (for that project).
- **Claude apps:** zip the folder and upload it where the app lets you add skills (look in Settings). Menus change, so if they can't find it, ask them what they see.

Then suggest one quick test: ask Claude to write a real message they need to send this week, and compare it with how they would have written it. If something feels off, come back and adjust the rules. One round of tweaks is normal.

## Things to avoid

- **Don't polish them.** Don't fix their grammar, drop their emoji or make them sound more "professional" unless they ask.
- **Don't invent patterns.** If the samples don't show something, leave it out or ask.
- **Don't keep private data.** Nothing from their samples should end up in the file without their OK, and never names or contact details.
- **Don't write the generic version.** If a rule could fit anyone ("clear and friendly"), make it specific to them or cut it.
- **Don't skip the check in step 4.** The profile is a guess until they confirm it.

## Assumptions I made

List any assumptions here at the end of your reply. If you made none, leave this out.
