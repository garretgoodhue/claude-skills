# Claude skills for product designers

29 skills that help Claude work the way a product designer does:
from the first brief, through research and design, to the case study and the interview.
Each one is a `SKILL.md` file of plain instructions, some with small scripts.

These are general versions of the skills I use every day. My own copies have my voice,
my site and my files built in. These ones are written for anyone.

## How they fit together

```
Start      project-brief
               │
Research   competitor-research     survey-cleaner → survey-analyzer
               │                          └──────→ research-distiller
Map        user-journey-map → scope-and-roadmap           │
               │              └──→ user-flow              │
Design     mood-board → prototype-builder                 │
               │                                          ▼
Build      Claude Code reads the brief            Present   preso
               │
Portfolio  case-study-outline → portfolio-showcase-writer → new-portfolio-page
                                                          + portfolio-media
Job hunt   job-application-page · case-study-presentation → interview-deck-builder · interview-practice-coach
```

None of them makes up numbers, quotes or results. Gaps get flagged instead.
Start with `voice-finder` if you want everything Claude writes to sound like you.

## The skills

### Start a project

| Skill | What it does |
|---|---|
| [project-brief](skills/project-brief/SKILL.md) | Writes a scannable design brief as a styled Google Doc: problems, users, metrics, UX activities and a timeline. |

### Research

| Skill | What it does |
|---|---|
| [ux-research-plan](skills/ux-research-plan/SKILL.md) | Turns rough notes, boards or a brief into a research plan people can sign off on, with outreach copy ready to paste. |
| [competitor-research](skills/competitor-research/SKILL.md) | Compares competitors in a feature matrix, with takeaways and recommendations. |
| [bias-checker](skills/bias-checker/SKILL.md) | Flags leading or biased survey and interview questions and suggests neutral versions. |
| [survey-cleaner](skills/survey-cleaner/SKILL.md) | Turns raw survey exports (Google Forms, Useberry and more) into clean, English, AI-ready files. |
| [survey-analyzer](skills/survey-analyzer/SKILL.md) | Does the survey math: counts, means, NPS, comparisons by country or wave, with a confidence rating. |
| [research-distiller](skills/research-distiller/SKILL.md) | Distills research into facts, insights and opportunities, with evidence for every claim. |

### Map and scope

| Skill | What it does |
|---|---|
| [user-journey-map](skills/user-journey-map/SKILL.md) | Maps a user journey from research or notes on an editable board: stages, actions, thoughts, an emotion curve, pain points and ideas. |
| [scope-and-roadmap](skills/scope-and-roadmap/SKILL.md) | Writes the notes for a journey map: gaps, open questions, opportunities, scope options for you to choose from, and a roadmap. |
| [user-flow](skills/user-flow/SKILL.md) | Maps one task screen by screen, with decisions, errors and empty states, ready for wireframes. |

### Design

| Skill | What it does |
|---|---|
| [inspiration-board](skills/inspiration-board/SKILL.md) | Puts real app icons and logos next to your own draft at the same sizes, with concrete moves to improve it. |
| [mood-board](skills/mood-board/SKILL.md) | Builds a mood board in Figma and a reusable style guide for AI-generated screens. |
| [design-variations](skills/design-variations/SKILL.md) | Makes 1 to 3 truly different design options, each with its own idea, and keeps them from looking AI-made. |
| [prototype-builder](skills/prototype-builder/SKILL.md) | Builds a clickable prototype of a flow for the devices you pick, at low, mid or high fidelity, in HTML, Figma or Paper. |

### Present

| Skill | What it does |
|---|---|
| [preso](skills/preso/SKILL.md) | Checks a research readout's structure, or builds one from findings, so every hypothesis gets an answer. |

### Portfolio and case studies

A portfolio project does two different jobs, so these skills are split in two.

- **The showcase is the teaser.** It's what a recruiter or hiring manager skims on your site.
  It shows the problem, the result and a few strong visuals, so they want to talk to you. Short is the point.
- **The case study is the full story.** It's what you walk through in the interview: how you found
  the problem, the decisions you made and why, what you ruled out, what went wrong and what you learned.

Both start from the same outline, so they tell the same story.

| Skill | What it does |
|---|---|
| [case-study-outline](skills/case-study-outline/SKILL.md) | Start here. Turns rough notes into a 7-part outline that the showcase and the case study both build on. |

#### The showcase: get the interview

| Skill | What it does |
|---|---|
| [portfolio-showcase-writer](skills/portfolio-showcase-writer/SKILL.md) | Writes the teaser: a short, skimmable write-up that leads with results. |
| [new-portfolio-page](skills/new-portfolio-page/SKILL.md) | Turns a folder of project material into a finished draft page on your site, ready to build and publish. |
| [portfolio-media](skills/portfolio-media/SKILL.md) | Makes the screenshots, before/afters and videos for your pages and slides in one consistent style. |
| [job-application-page](skills/job-application-page/SKILL.md) | Ranks your projects against a job listing and makes a tailored, unlisted page for that application. |

#### The case study: walk them through it in the interview

| Skill | What it does |
|---|---|
| [case-study-presentation](skills/case-study-presentation/SKILL.md) | Turns one case study into interview slides in Figma, with the details and decisions, tailored to the job. Works from your existing deck if you have one. |
| [interview-deck-builder](skills/interview-deck-builder/SKILL.md) | Builds the whole interview deck: about you, your experience, 1 to 3 case studies and why you, with speaker notes. |

### Interview practice

| Skill | What it does |
|---|---|
| [interview-practice-coach](skills/interview-practice-coach/SKILL.md) | Runs mock interviews one question at a time, with STAR feedback. |
| [design-challenge-prep](skills/design-challenge-prep/SKILL.md) | Practice for whiteboard, take-home and portfolio presentation challenges. |

### Job search

| Skill | What it does |
|---|---|
| [job-tracker-email-sync](skills/job-tracker-email-sync/SKILL.md) | Reads your inbox for application confirmations, interview invites and rejections, and keeps your job tracker up to date. |

### Writing

| Skill | What it does |
|---|---|
| [voice-finder](skills/voice-finder/SKILL.md) | Turns a few of your real emails and messages into a personal tone skill, so Claude writes like you. |

### Skills

| Skill | What it does |
|---|---|
| [skill-reviewer](skills/skill-reviewer/SKILL.md) | Checks your skills for gaps, broken links and weak triggers, and explains how they chain together. |

### Training

| Skill | What it does |
|---|---|
| [client-performance-review](skills/client-performance-review/SKILL.md) | Reviews a client's workout data and writes up estimated maxes, next loads, exercise ideas and questions to ask. |
| [workout-programmer](skills/workout-programmer/SKILL.md) | Plans 4 to 6 week training blocks for friends and clients, with injury workarounds. |

## Using them

Copy a skill's folder into `~/.claude/skills/` (Claude Code) or upload it as a skill in the Claude app.
Skills that work on a portfolio site look at how your site is built first, so they fit your setup.

Several research skills started from tools I used at work. They are general versions,
with no company data, product details or participant answers.
