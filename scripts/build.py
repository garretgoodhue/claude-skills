#!/usr/bin/env python3
"""Rebuild README.md and skills.json from the skills in skills/, and check
that no skill holds personal details.

The skills here are the universal versions: written for anyone, with no
personal voice, names, paths or employer material. Edit them in place.

Run:  python3 scripts/build.py          check, rebuild, commit if anything changed
      python3 scripts/build.py --dry    only check and show what would change

The commit pushes to GitHub on its own (see scripts/post-commit).
"""
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")

# The skills in this repo, by group, with a one-line summary for the README.
CATALOG = [
    {"group": "Start a project", "skills": {
        "project-brief": "Writes a scannable design brief as a styled Google Doc: problems, users, metrics, UX activities and a timeline.",
    }},
    {"group": "Research", "skills": {
        "ux-research-plan": "Turns rough notes, boards or a brief into a research plan people can sign off on, with outreach copy ready to paste.",
        "competitor-research": "Compares competitors in a feature matrix, with takeaways and recommendations.",
        "bias-checker": "Flags leading or biased survey and interview questions and suggests neutral versions.",
        "survey-cleaner": "Turns raw survey exports (Google Forms, Useberry and more) into clean, English, AI-ready files.",
        "survey-analyzer": "Does the survey math: counts, means, NPS, comparisons by country or wave, with a confidence rating.",
        "research-distiller": "Distills research into facts, insights and opportunities, with evidence for every claim.",
    }},
    {"group": "Map and scope", "skills": {
        "user-journey-map": "Maps a user journey from research or notes on an editable board: stages, actions, thoughts, an emotion curve, pain points and ideas.",
        "scope-and-roadmap": "Writes the notes for a journey map: gaps, open questions, opportunities, scope options for you to choose from, and a roadmap.",
        "user-flow": "Maps one task screen by screen, with decisions, errors and empty states, ready for wireframes.",
    }},
    {"group": "Design", "skills": {
        "inspiration-board": "Puts real app icons and logos next to your own draft at the same sizes, with concrete moves to improve it.",
        "mood-board": "Builds a mood board in Figma and a reusable style guide for AI-generated screens.",
        "design-variations": "Makes 1 to 3 truly different design options, each with its own idea, and keeps them from looking AI-made.",
        "prototype-builder": "Builds a clickable prototype of a flow for the devices you pick, at low, mid or high fidelity, in HTML, Figma or Paper.",
    }},
    {"group": "Present", "skills": {
        "preso": "Checks a research readout's structure, or builds one from findings, so every hypothesis gets an answer.",
    }},
    {"group": "Portfolio and case studies", "intro": [
        "A portfolio project does two different jobs, so these skills are split in two.",
        "",
        "- **The showcase is the teaser.** It's what a recruiter or hiring manager skims on your site.",
        "  It shows the problem, the result and a few strong visuals, so they want to talk to you. Short is the point.",
        "- **The case study is the full story.** It's what you walk through in the interview: how you found",
        "  the problem, the decisions you made and why, what you ruled out, what went wrong and what you learned.",
        "",
        "Both start from the same outline, so they tell the same story.",
    ], "skills": {
        "case-study-outline": "Start here. Turns rough notes into a 7-part outline that the showcase and the case study both build on.",
    }},
    {"group": "The showcase: get the interview", "level": 4, "skills": {
        "portfolio-showcase-writer": "Writes the teaser: a short, skimmable write-up that leads with results.",
        "new-portfolio-page": "Turns a folder of project material into a finished draft page on your site, ready to build and publish.",
        "portfolio-media": "Makes the screenshots, before/afters and videos for your pages and slides in one consistent style.",
        "job-application-page": "Ranks your projects against a job listing and makes a tailored, unlisted page for that application.",
    }},
    {"group": "The case study: walk them through it in the interview", "level": 4, "skills": {
        "case-study-presentation": "Turns one case study into interview slides in Figma, with the details and decisions, tailored to the job. Works from your existing deck if you have one.",
        "interview-deck-builder": "Builds the whole interview deck: about you, your experience, 1 to 3 case studies and why you, with speaker notes.",
    }},
    {"group": "Interview practice", "skills": {
        "interview-practice-coach": "Runs mock interviews one question at a time, with STAR feedback.",
        "design-challenge-prep": "Practice for whiteboard, take-home and portfolio presentation challenges.",
    }},
    {"group": "Job search", "skills": {
        "job-tracker-email-sync": "Reads your inbox for application confirmations, interview invites and rejections, and keeps your job tracker up to date.",
    }},
    {"group": "Writing", "skills": {
        "voice-finder": "Turns a few of your real emails and messages into a personal tone skill, so Claude writes like you.",
    }},
    {"group": "Skills", "skills": {
        "skill-reviewer": "Checks your skills for gaps, broken links and weak triggers, and explains how they chain together.",
    }},
    {"group": "Training", "skills": {
        "client-performance-review": "Reviews a client's workout data and writes up estimated maxes, next loads, exercise ideas and questions to ask.",
        "workout-programmer": "Plans 4 to 6 week training blocks for friends and clients, with injury workarounds.",
    }},
]

# Words that should never appear in a public skill: personal details, private
# paths and past employers. A hit stops the build.
PERSONAL = re.compile(
    r"\b(garret|goodhue|berlin|lizenz|garret-portfolio|selected-work|pepper\.com|mydealz|dealabs|"
    r"chollometro|promodescuentos|hotukdeals|drago)\b|Desktop/New Portfolio",
    re.I,
)
TEXT = (".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh", ".ts", ".js")


def personal_hits():
    hits = []
    for root, _, files in os.walk(SKILLS_DIR):
        for f in files:
            if not f.endswith(TEXT):
                continue
            path = os.path.join(root, f)
            for n, line in enumerate(open(path, encoding="utf-8", errors="ignore"), 1):
                m = PERSONAL.search(line)
                if m:
                    hits.append(f"  ! {os.path.relpath(path, REPO)}:{n} mentions '{m.group(0)}'")
    return hits


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            if v:
                data[k.strip()] = v.strip().strip('"').replace('\\"', '"')
    return data


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True)


def last_changed(name):
    out = git("log", "-1", "--format=%cs", "--", f"skills/{name}").stdout.strip()
    return out or None


def build_index():
    entries = []
    for entry in CATALOG:
        for name, summary in entry["skills"].items():
            path = os.path.join(SKILLS_DIR, name, "SKILL.md")
            if not os.path.exists(path):
                continue
            entries.append({
                "name": name,
                "group": entry["group"],
                "summary": summary,
                "description": frontmatter(path).get("description", ""),
                "path": f"skills/{name}/SKILL.md",
                "url": f"https://github.com/garretgoodhue/claude-skills/tree/main/skills/{name}",
                "updated": last_changed(name),
            })
    with open(os.path.join(REPO, "skills.json"), "w", encoding="utf-8") as fh:
        json.dump({"skills": entries}, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    lines = [
        "# Claude skills for product designers",
        "",
        f"{len(entries)} skills that help Claude work the way a product designer does:",
        "from the first brief, through research and design, to the case study and the interview.",
        "Each one is a `SKILL.md` file of plain instructions, some with small scripts.",
        "",
        "These are general versions of the skills I use every day. My own copies have my voice,",
        "my site and my files built in. These ones are written for anyone.",
        "",
        "## How they fit together",
        "",
        "```",
        "Start      project-brief",
        "               │",
        "Research   competitor-research     survey-cleaner → survey-analyzer",
        "               │                          └──────→ research-distiller",
        "Map        user-journey-map → scope-and-roadmap           │",
        "               │              └──→ user-flow              │",
        "Design     mood-board → prototype-builder                 │",
        "               │                                          ▼",
        "Build      Claude Code reads the brief            Present   preso",
        "               │",
        "Portfolio  case-study-outline → portfolio-showcase-writer → new-portfolio-page",
        "                                                          + portfolio-media",
        "Job hunt   job-application-page · case-study-presentation → interview-deck-builder · interview-practice-coach",
        "```",
        "",
        "None of them makes up numbers, quotes or results. Gaps get flagged instead.",
        "Start with `voice-finder` if you want everything Claude writes to sound like you.",
        "",
        "## The skills",
        "",
    ]
    for entry in CATALOG:
        rows = [e for e in entries if e["group"] == entry["group"]]
        if rows:
            lines += ["#" * entry.get("level", 3) + " " + entry["group"], ""]
            if entry.get("intro"):
                lines += entry["intro"] + [""]
            lines += ["| Skill | What it does |", "|---|---|"]
            lines += [f"| [{e['name']}](skills/{e['name']}/SKILL.md) | {e['summary']} |" for e in rows]
            lines.append("")
    lines += [
        "## Using them",
        "",
        "Copy a skill's folder into `~/.claude/skills/` (Claude Code) or upload it as a skill in the Claude app.",
        "Skills that work on a portfolio site look at how your site is built first, so they fit your setup.",
        "",
        "Several research skills started from tools I used at work. They are general versions,",
        "with no company data, product details or participant answers.",
        "",
    ]
    with open(os.path.join(REPO, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def main():
    dry = "--dry" in sys.argv
    hits = personal_hits()
    if hits:
        print("Personal details found. Remove them first:\n" + "\n".join(hits))
        sys.exit(1)
    listed = {n for e in CATALOG for n in e["skills"]}
    for name in sorted(os.listdir(SKILLS_DIR)):
        if os.path.isdir(os.path.join(SKILLS_DIR, name)) and name not in listed:
            print(f"  ! {name}: not in CATALOG, so it's missing from the README")
    if dry:
        print("Check passed.")
        return
    build_index()
    git("add", "-A")
    if git("diff", "--cached", "--quiet").returncode == 0:
        print("Nothing to commit.")
        return
    git("commit", "-q", "-m", "Rebuild index")
    print("Committed. Pushing to GitHub in the background.")


if __name__ == "__main__":
    main()
