---
name: "mood-board"
description: "Make a mood board for an app or product (competitors, imagery, colors, type, UI bits) as a Figma artboard, plus a reusable style guide. Use when starting a new app or brand and picking a look, style or visual direction, before prototyping, or to stand apart from competitors and generic AI looks."
---

# Mood board

Goal: help the user pick a look for an app fast. Output is one Figma artboard they can tweak, plus a short style guide file that later AI work can follow.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## When to use it

- **Starting a new app or brand:** the problem and user are clear, but the look isn't yet.
- **Picking a style direction:** they want a few looks side by side to choose from.
- **Standing apart:** the design needs to look different from competitors and from the generic AI-made look.
- **Before prototyping:** set colors, type and components first, so the prototype-builder skill has a look to follow.

Not for when the style is already set and they're building screens. Use the existing style guide there.

Keep all talk short and plain. No jargon.

## 1. Get a quick brief

Ask only what is missing, in one message. Offer smart defaults so they can just say "go".

- **What is it?** App name and one line on what it does.
- **Who is it for?** One line.
- **3 to 5 feel words.** e.g. bold, calm, playful, sporty.
- **Avoid words.** Looks they do not want.
- **Competitors or apps they like.** Names or links. If none, find 4 to 6 yourself.
- **Platform.** Phone, web, or both.
- **Starting point.** Any existing app, artifact, screenshot or Figma link to pull from.
- **How many directions.** Default: 2 directions side by side, so there is something to compare.

If they give an existing app or artifact, read it first and pull its current colors, fonts and shapes. Use those as direction A ("where you are now").

## 2. Gather references

- **Refero:** search styles (`refero_search_styles`, `refero_get_style`) with the feel words, and screens (`refero_search_screens`, `refero_get_screen_image`) for the key screens of this kind of app. Use `refero_search_apps` to look up named competitors.
- **Web:** if a competitor is not on Refero, search the web for its app store page or site.
- Pick 6 to 10 strong references. For each, note in one line what to steal (e.g. "big bold numbers", "warm soft cards").
- Imagery: prefer reference screenshots and Figma's `generate_image` for mood photos. Do not pull random stock photos. Mark anything that is someone else's work as reference only.

## 3. Decide each direction

For each direction, pick:

- **Name** and a one line idea (e.g. "Track meet: loud, sporty, results sheet").
- **Colors:** 1 main, 1 accent, 2 to 3 neutrals, 1 warning. Hex codes. Check text on background is easy to read (contrast 4.5:1 or more).
- **Type:** 1 heading font and 1 body font, free Google Fonts. Show sizes for title, heading, body, small label.
- **Shape:** corner roundness, border weight, shadow or not, spacing step (e.g. 4 or 8).
- **Icons and imagery:** style in a few words.
- **Voice:** 3 sample lines of app copy, in a plain tone.

## 4. Build the artboard in Figma

Always ask before making a new Figma file. If they give a file link, add a new page to it instead.

Load the `figma-use` skill before any `use_figma` call. Then `create_session`, and build one frame per direction, laid out left to right. Each frame has these sections in order:

1. **Title:** direction name and one line idea.
2. **References:** 6 to 10 images with a one line note under each.
3. **Mood images:** 3 to 4 images that set the feel.
4. **Colors:** swatches with name and hex. Also save them as Figma color variables.
5. **Type:** font names and a sample of each size. Save as text styles.
6. **UI bits:** a primary button, secondary button, input, card, list row, tag or chip, and one sample phone screen for this app using all of the above.
7. **Voice:** the 3 sample lines.

Name every layer clearly. Use auto layout so things are easy to move. Take a screenshot (`get_screenshot`) and check it looks right before sharing.

## 5. Save the style guide

Write `style-guide.md` next to the project files (in `/mnt/project-files/style-guides/<app-name>/` when in a project). It holds:

- Chosen direction (or all of them if none is picked yet), date, and the Figma link.
- Colors with hex and what each is for.
- Fonts and sizes.
- Shape and spacing rules.
- Do and don't list (from the feel and avoid words).
- Voice rules and sample lines.
- **A ready to paste prompt block:** 5 to 10 lines that tell an AI tool how to style a new screen in this look.

Also save a `tokens.json` with the colors, fonts, sizes, radius and spacing, so code can use them directly.

## 6. Update loop

When the user says they tweaked the board:

- Read the Figma file back (`get_variable_defs`, `get_screenshot`, `get_metadata`).
- Update `style-guide.md` and `tokens.json` to match. Bump the date and note what changed in one line at the bottom.
- If they pick a direction, mark it as chosen and move the others to an "Other ideas" section.

## 7. Wrap up

Reply with: the Figma link, the style guide file, and one line asking which direction they like or what to change. Once a direction is chosen, offer to build first screens with the prototype-builder skill. Nothing more.