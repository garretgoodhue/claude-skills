---
name: "prototype-builder"
description: "Build a clickable prototype of a user flow for chosen devices at low, mid or high fidelity, in HTML, Figma or Paper. Use whenever Garret wants a prototype, clickable flow, wireframes or screens to test."
---

# Prototype Builder

Turns a flow idea into a clickable prototype. The point of a prototype is to test or show a flow, so every choice below serves that: the screens should click through in order, look as finished as the chosen fidelity says, and fit the devices picked.

Garret is a senior UX designer. Skip design basics, keep questions short, and use plain words with no em dashes.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## 1. Intake

Read the request first. Only ask about what is still unknown. If the request already says "iPhone, low-fi, sign-up flow", don't ask again.

**Round 1: one AskUserQuestion call** (skip any question already answered):

1. **Devices** (multi-select): iPhone, Android phone, iPad / tablet, Desktop web. (Mobile web and watch can be typed in.)
2. **Fidelity**: Low, Mid, High (see section 2 for what each means; put a one-line summary in each option).
3. **Build in**: Clickable HTML page, Figma, Paper.
4. **Style source**: Neutral / none, Garret's own brand system, A Figma library or file, Something else (link or file). Skip this one for low fidelity, since low-fi stays grayscale anyway.

**Round 2: plain-text questions**, sent together in one message:

- **Goal and user**: Who is this for, and what should the prototype prove or show? (For example: "new shoppers can find a size filter in under 30 seconds".) This decides which screens need the most care.
- **Flow steps**: List the steps in order. For each one, roughly what's on the screen and what the user taps to move on. Branches are fine ("3a. payment fails").

If the flow is vague ("a checkout flow"), propose a numbered step list yourself, based on the goal, and ask Garret to confirm or edit it before building. A wrong step list is the most costly mistake here, so this check is worth the extra message.

When the goal makes another screen clearly needed (an error state for a payment test, an empty state for a first-run test), suggest it in one line. Don't add screens without asking.

## 2. Fidelity levels

| Level | Looks like | Use for |
|---|---|---|
| **Low** | Grayscale boxes and lines, labels for content ("Product photo", "Price"), system font, no icons beyond simple shapes, X boxes for images. | Testing the order of steps and what goes on each screen. |
| **Mid** | Real layout and spacing, real or realistic copy, grayscale plus one accent color for actions, simple icons, real component shapes (tabs, cards, inputs). | Testing layout, labels and findability. |
| **High** | Full style: brand colors, type scale, real icons and imagery, states for buttons and inputs, simple transitions between screens. | Stakeholder demos, usability tests that need realism, portfolio. |

Whatever the level, the copy should match the goal. Lorem ipsum hides problems in a usability test, so use believable text from mid fidelity up.

## 3. Device frames

Design each screen at these sizes (points / CSS px):

- iPhone: 393 x 852 (safe areas: 59 top, 34 bottom)
- Android phone: 412 x 915 (24 top status bar, 48 bottom nav bar)
- iPad / tablet: 820 x 1180 portrait
- Desktop web: 1440 x 900
- Mobile web: 390 x 844

For more than one device, build the full flow for each device rather than stretching one layout. Adapt the pattern to the platform (bottom tabs on iPhone, top app bar and back gesture on Android, side nav on desktop) since that is what a real test would show.

Touch targets at least 44 x 44 on mobile. Keep text contrast readable even at low fidelity.

## 4. Build

Name screens with step number and name everywhere: `01 Home`, `02 Search`, `03a Payment failed`.

### Clickable HTML page

1. Check the artifact types (list_types). If a Design type is listed, build there and follow its instructions.
2. Otherwise write one self-contained HTML file and publish it as an artifact:
   - Each screen sits inside a device frame at the sizes above, centered on a neutral background.
   - Tappable areas move to the next screen. Other areas do nothing.
   - A small control bar outside the frame: device switcher (if more than one device), step list to jump to any screen, Restart, and a "Show hotspots" toggle that outlines what's clickable.
   - Basic transitions at high fidelity only (slide for forward/back, fade for modals).
   - Keep state in JS variables, not browser storage.

### Figma

1. Load the `figma:figma-use` skill before any `use_figma` call (and `figma:figma-generate-design` for full screens). Use `figma:figma-create-new-file` if a new file is needed.
2. One page per device. One frame per screen, laid out left to right in flow order, branches on a row below.
3. Use the chosen library's components and variables where they exist (search the design system first).
4. Add prototype links on the tap targets to the next frame, set the first screen as the flow starting point, and name the flow after the goal.
5. Share the file link and a screenshot of the full page.

### Paper

1. Read the Paper guide (`get_guide`) first and follow it.
2. One artboard per screen per device, in flow order, named as above.
3. Paper doesn't do click-through links, so after building, offer an HTML version if Garret wants to click through it.

## 5. Check before handing over

- Click through the whole flow once (or walk the links in Figma). Every step reached, no dead ends except the last screen.
- Each screen matches the chosen fidelity. Low-fi has no color creeping in; high-fi has no leftover placeholder boxes.
- Sizes match the device list.
- If you can view the result (artifact-emulator or Figma screenshot), look at it once.

## 6. Hand over

Keep it short:

- The link or file.
- One line per device: number of screens.
- Any guesses you made (copy, missing steps) as a short bullet list so Garret can correct them.
- One next step if there's a real one, for example "Want a test script for this flow?" when the goal was a usability test.