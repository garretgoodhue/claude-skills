---
name: client-performance-review
description: Review a client's training data (Hevy or other app exports, Excel sheets, screenshots, injury notes) and write a performance summary with estimated maxes, next loads, exercise ideas, AI assumptions and questions for the client. Use when the user shares client workout data and wants a review or assessment.
---

# Client performance review

Turns a client's raw training data into a short, plain review the user can use before a session or a new block. The review covers how the client is doing, their estimated maxes, what loads to use next, which exercises to look at, and what the user still needs to ask the client.

This skill does the **assessment**. If the user then wants a 4 to 6 week plan, hand the findings to the `workout-programmer` skill.

## Assumptions

Work only from what the user gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask them one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling.

## Voice

- Plain words, short sentences, no jargon. Explain a term the first time (for example "e1RM, the estimated one rep max").
- No em dashes. Bullets for lists.
- Write for the user, not the client, unless they ask for a client-facing version.

## Step 1: Gather what's there

Take whatever the user gives you. Any mix works.

| Input | How to handle it |
|---|---|
| Hevy CSV export | Run the script (Step 2). |
| Excel or other CSV | Run the script. It renames common columns (date, exercise, weight, reps). If columns don't map, read the sheet and rename them first. |
| Hevy account | If the Hevy connector is available and the data belongs to the connected account, pull workouts with it, save them to a CSV with the Hevy column names, then run the script. |
| Screenshots of app data | Read them, type the sets into a CSV with the same columns, show the user what you read, then run the script. Say clearly that numbers came from screenshots. |
| Injury notes, intake form, chat | Read them and keep them for Step 3. |

If the client's goal, age range, training age, bodyweight or injuries are missing, **don't stop**. Do the review and list the missing items under "Ask the client".

## Step 2: Run the numbers in code

Never estimate the numbers in your head. Run:

```bash
python3 scripts/analyze_workouts.py <file> --weeks 8 --out analysis.json
```

`--weeks` sets the "recent" window that gets compared with the window before it. Use 4 for a short history and 8 by default.

The script gives you:
- **Consistency**: training days, sessions per week (recent vs previous), breaks of 2 weeks or more
- **Volume by movement group**: hinge, squat and single leg, push, pull, core, and so on, as sets per week
- **Push vs pull balance**
- **Per exercise**: heaviest set, e1RM (best recent, best previous, % change) and a load table at 60 to 90%
- **Notes that may be health flags**: injury, pain, rehab, physio, doctor, sleep and similar words found in titles and notes
- **Data quality**: whether RPE was logged, and sets that look like typos

See `references/metrics.md` for how each number is worked out and when to trust it.

## Step 3: Check before you trust

Go through these every time. Anything you can't confirm goes into "AI assumptions".

1. **Possible typos.** For example 70 kg x 60 reps on a deadlift is almost surely 6. The script leaves them out of the maths but lists them. Mention the ones that matter.
2. **Dumbbell weight.** Is it per hand or the total? Hevy users mix these up. Look for notes like "2 x 12.5". This can swing a 1RM by 2x.
3. **Same lift, different names.** For example "Bulgarian Split Squat" and "Bulgarischer Squat", or "Klimmzug" and "Chin Up". Treat them as one lift where it's clear, and say so.
4. **Bodyweight and added load.** For weighted chin-ups and dips the logged weight is extra load. You can't give a 1RM without bodyweight.
5. **No RPE.** If RPE (how hard a set felt, 1 to 10) is empty, you don't know if sets were close to failure. e1RMs may be underestimates. Say so.
6. **Machines and cables** differ between gyms. Only compare them within the same gym.
7. **Recent drops.** Before calling a drop a weakness, check the notes and titles around it. An injury, a deload, travel or a different focus may explain it.

## Step 4: Write the review

Use these sections in this order. Keep the whole thing scannable.

1. **Snapshot**: 3 to 5 bullets on the big picture (consistency, overall direction, biggest win, biggest concern).
2. **Key numbers**: a table of the main lifts with heaviest set, e1RM recent vs previous and the trend. Only lifts with 3 or more sessions. Label every e1RM as an estimate.
3. **Next loads**: for the 3 to 6 main lifts, the % table from the script plus a suggested next session, for example "3 x 5 at 75% = 80 kg". Default progression, unless the user says otherwise:
   - All target reps done with good form on every set: add 2.5 kg for upper body or 5 kg for lower body, or add 1 rep per set
   - Missed reps or form broke down: repeat the same load
   - Missed reps two sessions in a row, or pain: drop 5 to 10%
4. **What's going well**
5. **What to work on**: gaps in balance (for example low pull volume, no single leg work, no carries), stalled lifts, consistency.
6. **Exercises to think about**: 3 to 6 ideas, each with one line on why, tied to a finding. Give a safer swap for anything near an injured area.
7. **Injuries and health flags**: what the data or notes suggest, written as observations, not a diagnosis.
8. **AI assumptions**: every guess you made, for example "assumed dumbbell weights are per hand" or "assumed 70 x 60 on 18 Jul was 70 x 6".
9. **Ask the client**: specific questions to dig into, for example:
   - "Your neck sessions stopped after October. Is the neck fully better?"
   - "What was your bodyweight when you did weighted chin-ups?"
   - Pain on a 0 to 10 scale, when it shows up, sleep, stress, goals, upcoming events
10. **Data notes**: date range, number of sessions, typos found, what was missing (RPE, bodyweight, and so on).

### Red flags: say "check with a doctor or physio first"

Pain that is sharp, gets worse, wakes them up, or lasts more than 2 weeks; numbness, tingling or weakness; any "doctor" or "rehab" note with no clear sign-off; chest pain or dizziness during cardio. Don't give exercise ideas for that area beyond pain-free basics until it's cleared.

## Step 5: Deliver

- Default: a doc the user can keep and share (use the Docs artifact type when it's available). Use the client's first name or initials in the title, never more personal info than needed.
- Give a 2 to 3 line headline in the chat as well.
- Offer one next step, usually "Want me to turn this into a 4 week block?" (`workout-programmer`).

## Privacy

Injury and health details are sensitive health data under GDPR. Only use what the client agreed to share. Don't store client data beyond the task, and don't put health details in file names.
