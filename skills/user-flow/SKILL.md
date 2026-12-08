---
name: "user-flow"
description: "Map a screen-by-screen user flow for one task, with entry points, decisions, branches, errors and empty states, from a journey map or a list of screens, ready for wireframes. Use whenever the user wants a user flow, task flow or screen flow. Runs after user-journey-map or scope-and-roadmap and feeds prototype-builder."
---

# User Flow

Zooms in from the journey map to the screens. Shows every screen a user moves through for one task, the choices they make, what the system does, and where it can go wrong. The result feeds straight into prototype-builder for wireframes.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

On the board, keep assumptions out of the flow itself and list them in the chat reply.

## Voice

- Plain, simple words. No jargon, no em dashes.
- Name screens the same way the journey map and notes doc do.
- In chat, short plain sentences. Bullets only for a real list.

## 1. Take in the inputs

Usually the journey map and the notes doc's "Screens to build" list (from user-journey-map and scope-and-roadmap). Also accept a rough list of screens, sketches, Figma links or screenshots of how another product does it. Read them all first.

## 2. Ask once, then build

In a single question card, only for what's missing:

- Which task or tasks to map (for example "sign up" or "save an item"). Default: the main path through the screens to build.
- Where it should live: a new page on the journey's Whiteboard (default), FigJam, Paper or Miro.

Then build. If the user says "do your best", skip the card.

## 3. Work out the flow

For each task:

1. **Entry points**: where the user starts (a button, a menu item, a notification, a link)
2. **Main path**: each screen in order, and the action that moves them on
3. **Decisions**: points where the user or system picks a path ("already saved?", "signed in?")
4. **Branches**: errors, empty states, first-time use, cancel and back
5. **Exit**: where the task ends and where the user lands

Only include screens and branches for the scope the user chose. Put anything later in a small "Later" note.

## 4. Build the flow

Use the same app tools as user-journey-map (Whiteboard type via the Artifact tool, FigJam via the Figma skills, Paper via its guide, Miro if connected). If the journey map is a Whiteboard, put the flow on a new page of the same board.

Layout:

- Title ("[Product] user flow: [task]") and one sentence on what it covers.
- Main path left to right in one row. Wrap long flows onto a second row starting at the left.
- **Screens**: rounded rectangles with the screen name, all the same colour.
- **Decisions**: diamonds with a short yes/no question.
- **System actions** (saving, sending): small pills in a second, lighter colour.
- **Start and end**: small circles or pills.
- Arrows between everything, labelled with the user's action where it isn't obvious ("taps Save").
- Branches drop below the step they leave, with short arrows. Error and empty state screens get a soft warning colour.
- At most four colours, with a small key.

Keep every element editable. No long notes on the board.

## 5. Check and finish

Check: every screen in scope appears, every decision has all its exits, no dead ends, names match the journey map and notes doc, no jargon, no em dashes.

Reply in a few short sentences: where the flow lives, how many screens and decisions, any screen or branch that came up which wasn't on the list, and the assumptions you made. Then offer: "Want me to turn this into wireframes with prototype-builder?" If yes, pass the screens in order, the decisions and branches, the device and the user to prototype-builder.
