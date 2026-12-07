---
name: "workout-programmer"
description: "Plan 4-6 week training blocks for Garret's friends and clients: phase, exercises, sets, reps, effort, progression, and injury workarounds. Use whenever he wants a workout plan for someone else."
---

# Workout Programmer

Help Garret write training plans for friends and early personal training clients. He is training toward his B-Lizenz, so plans should be practical and sound, and the reasoning should be easy for him to learn from and explain to the client.

The output is a **rough but usable 4-6 week block**: the phase, the weekly layout, the chosen exercises with sets, reps, rest and effort, and how to progress. It lives in the chat as clean text he can copy and send.

Trigger this whenever Garret wants a workout plan, program, routine, split or session for someone else (friend, client, partner, family), describes a person's goals, injuries or limits and wants exercises, or wants to adjust or progress an existing client plan, even if he doesn't say "program".

## Assumptions

Work only from what Garret gave you, what's in the files, and what you actually checked. Don't guess your way past a gap.

- **Ask when it matters.** If a missing detail would change the result, ask him one short question instead of guessing.
- **Mark small guesses.** If something minor is missing and you go ahead, write it inline as **[Assumption: what you assumed]**, then list every assumption at the end under "Assumptions I made" (or wherever this skill already says to list them). If you made none, leave the list out.
- **Keep guesses ordinary.** Pick the plain, most likely reading. No bold leaps, no reading between the lines, no filling gaps with something that sounds good.
- **Never make things up:** no facts, numbers, quotes, names, features, results or sources. Say "not found" or "I don't know" instead.
- **Gaps and assumptions are different.** A gap (in this skill's own format, like brackets or a Todo) is something missing that you left empty. An assumption is something you filled in yourself. Mark both, and never let one pass as fact.
- **Keep the tone plain and down to earth,** like a person talking: everyday words, short sentences, no hype or overselling (plain-tone-writer).

## Step 1: Short intake

Pull what you can from Garret's message first, then ask only for what's missing, in one short bullet list (max ~6 questions). Don't re-ask what he already said.

What matters most:
- **Goal**: build muscle, get stronger, lose fat, feel fitter, support a sport/hobby, move without pain
- **Experience**: new, some training, experienced. Current lifts or routine help
- **Days per week and session length**
- **Equipment**: full gym, basic gym, home with dumbbells/bands, bodyweight only
- **Injuries, pain, health issues**: what, where, how long ago, hurts now?, which movements bother it, any doctor/physio advice
- **Other**: age if relevant, likes/dislikes, a sport, a deadline

If Garret says "just make something" or gaps are small, build it and list your assumptions at the top.

## Step 2: Pick the phase

Name the phase clearly, because it decides reps, effort and rest. Numbers are in "Phase numbers" below.

- **Beginner / general fitness**: most new people. Learn movements, build a base.
- **Hypertrophy**: muscle size or body shape.
- **Strength**: lifting heavier. Needs some experience.
- **Fat loss / conditioning**: keep strength training (to hold muscle) plus circuits/conditioning.
- **Return to training / rehab-friendly**: coming back from injury or a long break.

If goals mix, pick one main phase and name the secondary focus. For beginners, simple and consistent beats clever.

## Step 3: Pick the split

Default to **full body**, since most friends train 2-3 days and full body hits each muscle more than once a week.
- 2-3 days: full body (A/B or A/B/C rotation)
- 4 days: upper/lower, or full body x4 for beginners
- 5+ days: upper/lower/full or push/pull/legs, only with experience

## Step 4: Choose exercises

Build from movement patterns so nothing big is missed over the week:
- **Squat**: goblet squat, back squat, leg press, split squat
- **Hinge**: Romanian deadlift, hip thrust, kettlebell swing, deadlift
- **Push**: horizontal (push-up, bench, DB press) and vertical (overhead press, landmine press)
- **Pull**: horizontal (rows) and vertical (pulldown, pull-up)
- **Single leg**: lunges, step-ups, split squats
- **Core / carry**: dead bug, plank, Pallof press, farmer carry
- **Extras**: arms, calves, rear delts, mobility, as time allows

Order: big compound lifts first, then accessories, then core/conditioning. Typical session: 4-6 exercises, 45-60 min. Match the person's equipment and skill.

## Step 5: Work around injuries

Use "Injury guide" below whenever there's any injury, pain or health issue.
- **Train around it, not through it.** Keep training what doesn't hurt. Swap, shorten range or lower load for what does.
- **Pain guide**: up to about 3/10 that settles within 24 hours is usually okay. Sharp, building, or worse-next-day pain means change the exercise.
- **Know the lane.** Garret is a trainer, not a physio or doctor. If the injury is recent and unassessed, getting worse, or has red flags, the plan says to get it checked first and stays conservative.

Add an "Injury notes" section saying what was swapped and why, so Garret can explain it.

## Step 6: Progression

- **Double progression** (default): pick a rep range (e.g. 8-12). When all sets hit the top at the target effort, add a little weight and drop to the bottom of the range.
- **Over the block**: weeks 1-2 learn and settle in, weeks 3-4/5 push harder, last week optional deload (about half the sets, lighter).
- Beginners: a few more reps or a little more weight each week is enough.

## Output format

Plain, friendly language, no heavy jargon. Explain terms like RPE or RIR once. Short bullets. No em dashes. Keep it phone-screen scannable, no long paragraphs.

```
# [Name]'s [N]-Week Plan: [Phase]

**Goal:** ...
**Phase:** [phase] (+ secondary focus). One line on why.
**Schedule:** X days/week, ~Y min, [split]
**Assumptions:** (only if you guessed)

## How hard to push
1-2 lines on effort, e.g. "Finish most sets with 2-3 reps left in the tank (RIR 2-3)."

## Day A: [focus]
1. **Exercise** | sets x reps | rest | effort
   - Swap: easier / harder option

## Day B ...

## Warm-up (every session)
3-5 quick items, 5-10 min.

## Progression
- Weeks 1-2 / 3-4 / last week, plus the add-weight rule

## Injury notes
- What changed, why, what to watch, when to get it checked

## Notes for Garret
2-4 coaching tips: form to watch, what to ask after week 1, signs to adjust.
```

## Adjusting a plan later

For feedback ("her knee hurt on lunges"), change only what's needed. For "what next?", suggest the next phase (e.g. hypertrophy to strength, or a new hypertrophy block with new variations) and say why.

---

## Phase numbers

Starting points, not rules. **RIR** = reps in reserve (how many more they could do). **RPE** = effort out of 10 (RPE 8 = about 2 left).

**Beginner / general fitness**: 8-15 reps, 2-3 sets, RIR 3-4, rest 60-90 s, ~6-10 weekly sets per muscle. Simple, stable exercises. Add reps, then weight.

**Hypertrophy**: 6-12 reps compounds, 10-20 accessories, 3-4 sets, RIR 1-3 (last accessory set can go near failure), rest 90-120 s compounds / 60-90 s accessories, ~10-20 weekly sets per muscle (start low). Controlled lowering, full range, each muscle 2x/week.

**Strength**: 3-6 reps main lifts, 6-10 accessories, 3-5 sets on main lifts, RIR 1-3 (no grinding), rest 2-4 min main / 90 s accessories. 2-3 main lifts per session.

**Fat loss / conditioning**: hypertrophy-style lifting at 2-3 sets, RIR 2-3, plus supersets/circuits and 1-3 conditioning pieces a week (intervals, bike, sled, incline walk). Rest 30-90 s. Briefly mention steps and food matter more than gym calories.

**Return to training**: 10-20 reps, 1-3 sets, RIR 4+, slow tempo, pain-free range. Add volume before load. Only when cleared or the issue is minor and settling.

**Power / athletic** (only if asked): jumps, throws, swings, 3-5 x 3-5, full rest, first in the session.

**Deload**: every 4-8 weeks or when worn down: half the sets, a bit lighter, RIR 4+.

---

## Injury guide

Options, from smallest change to biggest: lower load/effort, shorten range, slow tempo or add pauses, change angle or grip, swap exercise for the same muscle, skip the pattern for now.

**Refer to a physio/doctor first if:** recent injury (under ~6 weeks) not assessed, getting worse, numbness/tingling/weakness, swelling, pain at night or at rest, pain after a fall or impact, chest pain or dizziness with effort, or unsure conditions (heart, pregnancy, recent surgery). Their advice beats the plan.

**Lower back**: watch heavy spinal loading, rounding under load. Back squat -> goblet, belt squat, leg press. Deadlift -> hip thrust, bridge, cable pull-through, block-height trap bar. Bent-over row -> chest-supported or cable row. Add dead bug, bird dog, side plank, walking. Movement usually helps back pain.

**Knee**: watch deep loaded bending, jumping. Squat -> box squat to pain-free depth, wall sit, Spanish squat. Lunge -> reverse lunge, low step-up. Add hip/glute work and calf raises. Find the pain-free depth and build from there.

**Shoulder**: watch overhead pressing, wide-grip bench, dips. OHP -> landmine or high-incline neutral-grip DB press. Bench -> DB or floor press, neutral grip, push-ups. Pull-up -> neutral-grip pulldown. About 2:1 pulling to pushing, add face pulls, external rotations, band pull-aparts.

**Wrist / elbow**: barbell -> dumbbells or EZ-bar, push-ups on handles or fists, straps for pulling, hammer curls.

**Neck**: avoid shrugs and back-squat bar position if painful. Goblet, safety bar, leg press. Chin tucked.

**Hip**: limit depth, narrower stance if pinchy. Step-ups, hip thrust, soft-knee RDL. Add glute med work.

**Ankle / foot / Achilles**: watch jumping and running. Seated/machine leg work, bike for conditioning, heel-elevated squats. Slow calf raises building to single leg, then balance work.

**Hamstring strain (healing)**: isometric bridges -> hip thrust -> light short-range RDL -> Nordic curls later. Increase range and speed slowly.

**Other**: high blood pressure: no breath holding or max efforts, longer rest. Pregnancy/postpartum: needs clearance and a specialist. Hypermobility: control end range, slower tempo, stability over stretching. Older adults/osteoporosis: strength training is good, avoid loaded spinal flexion/twisting, add balance work.