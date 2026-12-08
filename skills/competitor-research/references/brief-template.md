# Brief template

Use this to fill gaps in the user's brief, or as the base for a Claude Code prompt.

## Default questions (use when none are given)
1. Who are the main competitors, and what type of product is each?
2. How does each app handle its core task? How many taps does it take, and how much thinking?
3. What tone do they use? How do they handle missed days or failure?
4. How do they keep people coming back (streaks, reminders, rewards)? Could this backfire?
5. How trustworthy are they (research, experts, privacy, GDPR)?
6. Where do they fall short for our target user?
7. What could we do differently?

## Effort scoring (use when comparing flows)
- **Tap count:** taps from opening the app to finishing the main task.
- **Effort score, 1 to 5:**
  - 1 = one tap, no thinking
  - 3 = a few choices, some reading
  - 5 = lots of choices, typing, or long reading

## Key screens checklist (use when screens are in scope)
- First-time onboarding
- Main task screen (for example, check-in)
- Missed day or "welcome back" screen
- Reminder settings
- History, insights, or charts
- Privacy, export, or delete data
- Paywall

Write "Not found" instead of guessing.

## Claude Code prompt skeleton
```
# Role
You are a UX researcher. [One line on the domain.]

# Before you start
- Check if you have web search or browsing. If not, say so and mark unchecked findings as [Not checked].
- Add a source link and date for every finding.

# Goal
[Goal]

# Who we're designing for
[Target user and market]

# Apps to review
[Numbered list, with one-line reason each]

# Questions
[Numbered list]

# Optional checks
[Platforms and sync, pricing, privacy, and so on]

# Output
Save to research/[topic]-competitor-analysis.md with:
1. Key takeaways (3 to 5 bullets)
2. Gaps and chances
3. Overview table
4. Features matrix (key: ✓ yes, ~ partly, ✗ no, ? not sure)
5. One short section per app with sources
6. Worth a closer look

Plain words, short bullets, no em dashes.
```
