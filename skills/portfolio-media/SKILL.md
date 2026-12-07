---
name: "portfolio-media"
description: "Make screenshots, before/afters and screen videos for Garret's portfolio case studies and slides in the site's tray style. Use for any portfolio image, video, scroll recording or slide visual."
---

# Portfolio media

Every visual for a case study (site or slides) is a real screen sitting in a flat tray of that case study's colour. The rules live in `site/DESIGN.md` under **Portfolio Media**. Read that section first; it wins over anything here.

Repo: `~/Desktop/New Portfolio/garret-portfolio` (on the device bridge it's mounted as `$HOME/mnt/garret-portfolio`). The renderer is `site/scripts/media/tray.py`. Needs python3, Pillow and ffmpeg.

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## The rules in one glance
- Colour: one tray colour per case study, the theme's 500 fill. The script reads `theme:` from `site/src/content/work/<case>/index.mdx`.
- Corners: 10px on screenshots and video frames, 8px on chips.
- Shadow: one soft shadow on screenshots and on standalone components (thumbnails, chips, quote cards) to give them a bit of emphasis. Same shadow every time, never stacked.
- Labels: Inter 500 in sentence case (no caps) on a white chip, e.g. Before, After, Final design. Never small uppercase text anywhere (no tiny all-caps labels, tags or captions).
- Before/after: the standard is the swipe video (`tray.py wipe`): old screen first, a slanted Site Black line sweeps to reveal the new one, 1.3s eased, then sweeps back so it loops. 2112 x 1188, 60fps, plain Fraunces label. Same settings every time. Side-by-side stills are for slides only.
- Thumbnail: tilted, overlapping screens (desktop plus phone where both exist), the look of the Contorion and Contextual Help covers. Made with `tilt.py`. 2112 x 1584.
- Export: 2112px wide. `.webp` for the site, `.png` for slides. Video is `.mp4` + `.jpg` poster.
- Video: smooth eased scroll, rests at top and bottom, loops cleanly. No flip, spin or 3D animations.
- Tray colour always comes from the case study being asked about. If it's unclear which case study, ask before rendering.
- Keep visual noise low: one idea per image, lots of space, nothing extra on the tray.

## Image types
When Garret asks for media, work out which type it is. If he doesn't say, ask or pick the closest one and say which. Ratios below are the proposed defaults (width is always 2112px). Ask Garret to confirm or change them.

| Type | What it shows | Ratio | Size at 2112 wide |
|---|---|---|---|
| Thumbnail | Two or three screens, slightly rotated and overlapping (phone over the desktop's lower right corner), top of the page cropped so the headline and main action read at card size. One soft shadow, no labels. `tilt.py` | 4:3 | 2112 x 1584 |
| Hero | The product at its best, sets the tone for the case study | 16:9 | 2112 x 1188 |
| Before/after | Old screen on the left, new on the right, same crop and height | 16:9 | 2112 x 1188 |
| Detail close-up | One part of a screen, zoomed in, big and readable | 4:3 | 2112 x 1584 |
| User flow | Several screens in a row or overlapping, shows the steps | 21:9 | 2112 x 905 |
| Process | Sketches, research notes or whiteboards, shown plainly on the tray | 16:9 | 2112 x 1188 |
| Outcome (still) | A component with a quote on it, or a key result | 1:1 or 4:3 | 2112 x 2112 or 2112 x 1584 |
| Outcome (motion clip) | Final design in use, shows how the overall function works | 16:9 | 2112 x 1188 |

Notes:
- Motion clips show the final design and how it works end to end. Not a before/after, not a process.
- Quote cards: Inter, sentence case, short quote, name and role underneath in regular weight.
- Process images keep the original sketch or note as is. Don't redraw or clean it up.
- If tray.py has no ratio option, crop to the ratio before rendering and tell Garret it was done by hand.

## Inspiration: how to tell the story
Garret's mood board (Zuzz, Kyson, Glide, LJT GDPR case studies) shows what a good case study image does. Before rendering, pick which of these the image should be, and crop or pick screens to match:
- **Focus on one element.** Crop in on the part that matters (one panel, one card, one menu) instead of showing the whole screen. Big and readable beats complete.
- **Show specific elements.** For components (chips, buttons, map pins, badges), lay a few out side by side on the tray like a small parts sheet, with lots of space around them.
- **Many screens sum up the idea.** For a whole flow or big project, a tidy grid or collage of many screens at small size gives the scope at a glance. Nobody needs to read them.
- **Overlap to show a flow.** A few screens or cards can overlap slightly, fanned out, to show steps or related parts.
- **No border.** Screens sit straight on the tray with no outline or stroke around them.
- **Simple.** One idea per image. If it needs explaining, split it into two images.

If `site/scripts/media/references/` exists, look at the images there before picking a layout. These are ideas for what to show, not new style rules: tray colour, corners, shadow, labels and the Don't list still apply.

## Steps
1. **Find the case study.** Match what Garret names to a folder in `site/src/content/work/` (bundle-pdp, contextual-help, mfa, adaptive-answers, supplier-dashboard, mini-deloitte, atolls-surveys). If it's not there, ask. Use `--theme mint` only for non-case-study pages.
2. **Get raw screens.** Use the plain screenshot or recording, never a file that already has a tray. If he only has a URL, ask for a screenshot or recording rather than guessing.
3. **Pick the command:**
   - One screen: `python3 site/scripts/media/tray.py image --case <case> --name <name> <screen.png> [--label "Final design"]`
   - Add `--ratio` to `image` and `before-after` to set the shape: a preset (`thumbnail`, `hero`, `before-after`, `closeup`, `flow`, `process`, `outcome`, `square`) or any ratio like `16:9`, `4:3`, `1:1`, `21:9`. The screen is fitted inside the padding and centred. For `image`, `--fit cover` fills the frame and crops instead (`--anchor top` or `center` says which part stays). Without `--ratio` the canvas grows to fit the screen. Videos are always 16:9.
   - Before/after (the standard, always a video on a case study): `python3 site/scripts/media/tray.py wipe --case <case> --name <name>-before-after-wipe --label-style plain <old.png> <new.png>`. Keep the defaults (1.3s sweep, 60fps, 3px line). Both screens need the same crop and size; if one is missing, ask. Hook up with `<Video src="/media/<case>/<name>" label="Before and after. Before: ... After: ..." />`.
   - Before/after still (slides only): `python3 site/scripts/media/tray.py before-after --case <case> --name <name> <old.png> <new.png>` (old first, it goes on the left). Add `--max-height 700` for wide desktop pairs.
   - Thumbnail (the home card, the standard tilted look): `python3 site/scripts/media/tilt.py --case <case> --name thumbnail <desktop.png> <phone.png> [--desktop-crop x0,y0,x1,y1] [--phone-crop x0,y0,x1,y1]`, then set `card.image: ./thumbnail.webp` in the case study. `hero` stays separate. If there's only one device, ask for the other rather than inventing it.
   - Long page as video: `python3 site/scripts/media/tray.py scroll --case <case> --name <name> <full-page.png>`. Tweak `--speed` (CSS px/s, default 420), `--hold`, or `--no-return`.
   - Existing recording: `python3 site/scripts/media/tray.py wrap --case <case> --name <name> <recording.mov> [--seconds 20]`
   - Pixel art (Mini Deloitte): add `--pixel`. Final cut: add `--best` for a slower, cleaner encode.
4. **Where files land** (default):
   - Images: `site/src/content/work/<case>/<name>.webp` and `assets/slides/<case>/<name>.png`
   - Videos: `site/public/media/<case>/<name>.mp4` + `.jpg`
   Use `--site-out` / `--slides-out` for a test folder like `Claude outputs/media-tests`.
5. **Look at the result.** Open the png or a mid-video frame (`ffmpeg -ss 4 -i x.mp4 -frames:v 1 x.jpg`) and check: right tray colour, no tray inside a tray, labels readable, nothing cropped that matters, before is on the left, and the image makes one clear point (see Inspiration).
6. **Hook it up** if asked. Image: `<Figure src="<case>/<name>.webp" alt="..." />`. Video: `<Video src="/media/<case>/<name>" label="..." />`. Alt text and labels say what the screen shows, in plain words.

## Quick check before handing over
Look at every file and go through this. Fix and re-render anything that fails, then say what you fixed.
- Right tray colour for this case study, and one colour only.
- Right ratio for the image type, and the file is 2112px wide.
- Before/after is the wipe video with the standard settings, not a still. Thumbnail is the tilted overlap at 2112 x 1584 with the top of each page readable.
- Corners are rounded. No tray inside a tray, no outline around screens.
- Shadow is soft, the same on everything, and only on screens and components.
- No small uppercase text. Labels are Inter, sentence case.
- Before is on the left. Both sides have the same crop and height.
- Text on the screen is still readable at thumbnail size.
- One idea per image, with plenty of space and nothing extra on the tray.
- Video: eased scroll, rests at the top and bottom, loops cleanly, no flip or spin.
- Alt text and labels say what the screen shows, in plain words.

## Don't
- Don't add gradients, extra shadows, device frames, emoji or any font other than Inter on the media.
- Don't mix two theme colours in one file.
- Don't rebuild a slide image by hand. Slides use the same render as the site.
- Don't invent screens or numbers. If something's missing, say so.
- Don't use small uppercase text, flip animations, or anything that adds visual noise (patterns, extra icons, decorative shapes).
- Don't use square corners on frames or screenshots. Rounded corners always.

## If a rule changes
Update `site/DESIGN.md` (Portfolio Media) and the constants at the top of `tray.py` together, then re-render.