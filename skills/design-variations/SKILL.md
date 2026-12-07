---
name: design-variations
description: "Generates 1 to 3 truly different design variations of a screen, page, component or visual, and steers away from generic AI-looking output (purple gradients, glow, card grids, fake stats, filler copy). Each variation gets its own named direction, real content, and an honest trade-off, then a pick. Use whenever Garret asks Claude to design, mock up, explore, or generate options for a UI, landing page, dashboard, app screen, component, poster or slide, in code, HTML, an artifact, Paper or Figma. Trigger on phrases like \"give me a few options\", \"design variations\", \"explore some directions\", \"mock this up\", \"design this screen\", \"make 3 versions\", \"try a different look\", or \"this looks too AI\". Use it even when he asks for one design: it then makes one, with the same anti-slop rules."
---

# Design variations

Goal: give Garret 1 to 3 design options that are actually different from each other, and that don't look like every other AI-made screen. Each option has a clear idea behind it, uses real content, and says what it gives up. Then pick one and say why.

AI design tends to drift to the average: the same layout, the same fonts, the same purple, the same three feature cards. This skill exists to stop that drift. The rules below are not taste for its own sake. They force a decision at each point where AI would normally take the default.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## How many variations

- He names a number: make that many (1 to 3). If he asks for more than 3, make 3 and say why: more options means thinner ideas.
- He names none: make 3 for a new page, screen or visual. Make 1 for a small fix or a single component inside an existing design, and offer more.
- "Make it less AI" on an existing design: 1 fixed version first, then offer 2 more directions.

## Step 1: Get the brief straight

Before drawing anything, know these. Take them from his message, the files, the project or the existing site.

1. **What it is** (landing page, settings screen, empty state, poster).
2. **Who uses it, and the one job it has to do.** Not three jobs. One. If the screen has to sell, inform and onboard, ask which comes first.
3. **Real content.** Headlines, labels, data, product name. If there's a codebase, site or doc, pull the words from there.
4. **Fixed constraints.** Brand colors, fonts, design system, platform (web, iOS, Android), size, dark or light.
5. **Medium.** Where the output goes: code in the project, an HTML file, a Claude artifact, Paper, Figma. If he didn't say, use what the session already uses. **[Assumption]** if you pick.

If the one job or the content is missing and you can't find it, ask one short question. Don't invent product facts to fill the gap. Use a clearly fake placeholder like `[Product name]` or `[Price]` instead, and list it.

**Inside an existing design system or site:** keep its brand, fonts and colors. The variations then differ in layout, hierarchy, density and interaction, not in brand. Say so up front.

## Step 2: Pick directions that really differ

Write a short direction for each variation before making any of them. Show these to Garret in the final answer.

Each direction has:

- **Name:** two or three plain words ("Train timetable", "Quiet ledger", "Loud poster").
- **Reference from outside software:** a real-world thing it borrows from. A printed timetable, a museum wall label, a seed packet, a field guide, a newspaper front page, a lab report, a record sleeve, a car dashboard. This is the single best way to escape the AI average, because it pulls in choices no SaaS template has.
- **The one big idea:** one sentence on what drives the layout.
- **Type:** the actual typefaces and why. Not "a modern sans". See references/anti-slop.md for what to avoid as an unthinking default.
- **Color:** a small palette with hex values and what each color is for. Usually one or two neutrals and one accent, used on purpose.
- **Layout:** the grid or structure in one line (asymmetric two column, single long column, dense table, full-bleed image with a caption band).
- **What it gives up:** every direction costs something. Say what.

**Make them differ on at least two of these axes:** layout structure, type voice, color stance (quiet, loud, monochrome), density (airy vs packed), and how the content is ordered. Three versions of the same card grid in different colors is one idea, not three. If two directions feel close, replace one.

A good set often looks like: one safe but sharp option that fits the brief closely, one that pushes a single idea hard, and one that reorders the content in a way he might not expect. See references/directions.md for more ways to split directions.

## Step 3: Make them

- Build each variation as its own clearly labeled piece (separate files, artboards, frames, or sections with the direction name on top).
- Use the real content from Step 1. No lorem ipsum. No made-up testimonials, logos, user counts, ratings or percentages. If a number is needed and unknown, use a placeholder in brackets.
- Write copy that says what the thing does in normal words. See the copy list in references/anti-slop.md.
- Size things with a scale (type, spacing), not one-off values. Pick the scale per direction.
- Design the states that matter for the job: empty, loading, error, long text, a real-length name. Show at least one where it's relevant.
- Keep it accessible: text contrast at least 4.5:1 for body text, tap targets at least 44px, focus states visible.
- Follow the tool's own rules when working in Paper, Figma or an artifact (load their guides first).

## Step 4: Slop check, then fix

Go through references/anti-slop.md for every variation. Then run these four tests. If one fails, fix it before showing anything.

1. **Logo swap test.** Swap in a different company name. If the design still fits any startup, it has no point of view yet. Find the one choice that ties it to this product and make it stronger.
2. **Squint test.** Blur your eyes (or look at a small screenshot). Can you tell what matters most? If everything has the same weight, it fails.
3. **Default test.** Point to each of these and name the decision behind it: the font, the accent color, the corner radius, the shadow, the layout. "It's the default" is not a decision.
4. **Sameness test.** Put the variations side by side. Would someone describe them as clearly different ideas? If not, go back to Step 2.

If you can take screenshots (browser, Paper, Figma), look at the result. Don't judge from the code alone.

## Step 5: Show the options

For each variation, in this order, short:

- **Name and reference** ("Train timetable, after Swiss rail posters")
- **The idea** in one sentence
- **Good at:** one or two lines
- **Gives up:** one line
- Where to see it (file path, link, artboard name)

Then **pick one** and say why in two or three sentences, tied to the one job from Step 1. Don't say they're all great. If two could be combined, say which parts.

End with the list of assumptions and placeholders, if there were any. Then one question about the next step (for example, which one to take further).

## References

- `references/anti-slop.md`: the list of AI defaults to avoid, for visuals and for copy, with what to do instead.
- `references/directions.md`: ways to split directions so the options really differ, plus outside-software reference ideas.
