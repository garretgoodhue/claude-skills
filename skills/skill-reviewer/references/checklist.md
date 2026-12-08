# Skill review checklist

Use this to judge each skill. The scan script catches the mechanical items (marked *auto*). The rest need you to read the skill and think. Each item says why it matters, so you can explain it to Garret in plain words.

## 1. Triggering (does it kick in at the right time?)

- **Says what AND when.** The description is the only part Claude sees before deciding to use a skill. If it only says what the skill does, Claude has to guess when to use it. Look for a "Use when..." part with real example phrases. *auto (partly)*
- **A bit pushy.** Claude tends to skip skills it could have used. Good descriptions name the obvious triggers plus the not-so-obvious ones ("even if he doesn't say 'case study'").
- **Not too long.** Past roughly 600 characters the key triggers get buried. Lead with the main job, then triggers. *auto*
- **Clear edges.** If two skills could both fire on the same request, each description should say when NOT to use it or point to the other one.

## 2. Instructions (will Claude do the job well?)

- **Clear start.** Says what to ask or check before starting, and what to skip asking about.
- **Clear steps.** The main flow is in order. A reader could follow it without guessing.
- **Clear output.** Says exactly what the result looks like (format, sections, length, where it goes: chat, doc, file, Figma).
- **Explains the why.** Rules with a reason work better than bare MUST/NEVER. Lots of all-caps rules is a yellow flag. *auto*
- **Examples.** At least one short example of good output, or a before/after, for anything about tone or format.
- **Handles missing info.** Says what to do when input is thin: ask, leave a marked gap, or make a stated assumption. Never invent facts.
- **Ends well.** Says how to wrap up: what to report back, what to offer next.
- **Lean.** No repeated sections, no leftover notes, nothing that doesn't change what Claude does. Under about 500 lines; past that, move detail into `references/`. *auto*

## 3. Files and links (will it actually work?)

- **Bundled files exist and are used.** Every `references/`, `scripts/` or `assets/` file the skill mentions is there, and every file that's there is mentioned with a note on when to read it. *auto*
- **Links to other skills say the name, not a path.** "Follow the plain-tone-writer skill" works everywhere. A path like `/mnt/skills/plugins/plain-tone-writer/SKILL.md` breaks when the skill lives somewhere else. *auto*
- **Works in each app.** If a skill points at local folders, it should say where they are in Claude Code AND in the Claude app (device bridge), like new-case-study does. *auto (flags hard-coded paths)*
- **Named tools are real.** Connectors or tools it relies on (Figma, Hevy, Google Drive) are named, with a fallback if they're not connected.

## 4. Voice and personal fit (Garret's own skills)

- **Plain voice.** No em dashes, no jargon, no corporate filler. Skills that write copy should point to the plain-tone-writer skill instead of restating the rules. *auto (em dashes)*
- **Uses his real material.** Skills about his work should say where his real resume, case studies or project files are, and forbid made-up results.
- **Up to date.** Facts baked into a skill (job titles, dates, company names, folder paths) still match his current situation.

## 5. The set as a whole

- **Chains are written down.** If skill A is usually followed by skill B, A should say so at the end ("next, offer portfolio-showcase-writer"). Otherwise Garret has to remember the order.
- **No clashing overlaps.** Two skills that do nearly the same job confuse triggering. Either merge them or give each a clear edge.
- **No missing links.** Look for a job that keeps coming up but has no skill, or a chain with a hole in it (for example, a step that every skill in a chain assumes but none does).

## Rating each skill

- **Good:** works as is; maybe one small polish.
- **Needs work:** works, but something will make it trigger badly or give uneven results.
- **Broken:** something stops it working (missing file, wrong path, no description, skill it depends on isn't there).

Don't pad. If a skill is good, say so in one line and move on.
