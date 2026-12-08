---
name: "portfolio-media"
description: "Make screenshots, before/afters, thumbnails and screen videos for portfolio case studies and slides in one consistent style: real screens sitting in a flat colored tray. Use for any portfolio image, video, scroll recording or slide visual."
---

# Portfolio media

Every visual for a case study (site or slides) is a real screen sitting in a flat tray of that case study's colour. One look across the whole portfolio, so the work reads as one body of work.

If the user's project already has media rules (a DESIGN.md, a style guide) or a script for making media, read those first; they win over anything here. Otherwise use the rules below, and make the files with Python (Pillow) for images and ffmpeg for video.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## The rules in one glance

- **Colour:** one tray colour per case study. If the site gives each case study a theme colour, use that. Otherwise ask, and keep a note of the choice so every image for that case study matches.
- **Corners:** about 10px on screenshots and video frames, 8px on chips.
- **Shadow:** one soft shadow on screenshots and standalone components (thumbnails, chips, quote cards). Same shadow every time, never stacked.
- **Labels:** a clean sans serif in sentence case on a white chip, e.g. Before, After, Final design. No small uppercase text anywhere.
- **Before/after:** on a site, a swipe video works best: old screen first, a slanted line sweeps to reveal the new one in about 1.3s, eased, then sweeps back so it loops. Side-by-side stills are for slides.
- **Thumbnail:** two or three screens, slightly tilted and overlapping (phone over the desktop's lower right corner), top of the page cropped so the headline and main action read at card size.
- **Export:** one fixed width for everything (for example 2112px). `.webp` for the site, `.png` for slides. Video is `.mp4` plus a `.jpg` poster.
- **Video:** smooth eased scroll, rests at top and bottom, loops cleanly. No flip, spin or 3D animations.
- Keep visual noise low: one idea per image, lots of space, nothing extra on the tray.

## Image types

Work out which type is asked for. If they don't say, pick the closest one and say which. Ratios are defaults; ask the user to confirm or change them.

| Type | What it shows | Ratio |
|---|---|---|
| Thumbnail | Two or three screens, tilted and overlapping, no labels | 4:3 |
| Hero | The product at its best, sets the tone | 16:9 |
| Before/after | Old screen on the left, new on the right, same crop and height | 16:9 |
| Detail close-up | One part of a screen, zoomed in, big and readable | 4:3 |
| User flow | Several screens in a row or overlapping, shows the steps | 21:9 |
| Process | Sketches, research notes or whiteboards, shown plainly on the tray | 16:9 |
| Outcome (still) | A component with a quote on it, or a key result | 1:1 or 4:3 |
| Outcome (motion clip) | Final design in use, end to end | 16:9 |

Notes:
- Motion clips show the final design working. Not a before/after, not a process.
- Quote cards: short quote, name and role underneath in regular weight.
- Process images keep the original sketch or note as is. Don't redraw or clean it up.

## How to tell the story

Before rendering, pick what the image should do, and crop or pick screens to match:
- **Focus on one element.** Crop in on the part that matters (one panel, one card, one menu). Big and readable beats complete.
- **Show specific elements.** For components (chips, buttons, badges), lay a few out side by side like a small parts sheet, with lots of space.
- **Many screens sum up the idea.** For a big project, a tidy grid of many small screens gives the scope at a glance.
- **Overlap to show a flow.** A few screens can overlap slightly, fanned out, to show steps.
- **No border.** Screens sit straight on the tray with no outline.
- **Simple.** One idea per image. If it needs explaining, split it into two images.

## Steps

1. **Find the case study** the image is for, and its colour. If it's unclear, ask before rendering.
2. **Get raw screens.** Use the plain screenshot or recording, never a file that already has a tray. If there's only a URL, ask for a screenshot or recording rather than guessing.
3. **Render** with the project's script if it has one, or with Pillow and ffmpeg: tray of the case study colour, screen fitted inside even padding, rounded corners, one soft shadow, optional label chip.
4. **Save** next to the case study page for the site and in a slides folder for decks, unless the project says otherwise.
5. **Look at the result.** Open the image or a mid-video frame (`ffmpeg -ss 4 -i x.mp4 -frames:v 1 x.jpg`) and run the check below.
6. **Hook it up** if asked, using the site's own image and video components. Alt text and labels say what the screen shows, in plain words.

## Quick check before handing over

Fix and re-render anything that fails, then say what you fixed.
- Right tray colour for this case study, and one colour only.
- Right ratio for the image type, at the standard width.
- Corners rounded. No tray inside a tray, no outline around screens.
- Shadow soft, the same on everything, only on screens and components.
- No small uppercase text. Labels in sentence case.
- Before is on the left. Both sides have the same crop and height.
- Text on the screen is still readable at thumbnail size.
- Video: eased, rests at the top and bottom, loops cleanly.

## Don't

- Add gradients, extra shadows, device frames, emoji or decorative shapes.
- Mix two tray colours in one file.
- Invent screens or numbers. If something's missing, say so.
- Use square corners on frames or screenshots.
