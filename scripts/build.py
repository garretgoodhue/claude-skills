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
        "competitor-research": "Compares competitors in a feature matrix, with takeaways and recommendations.",
        "bias-checker": "Flags leading or biased survey and interview questions and suggests neutral versions.",
        "survey-cleaner": "Turns raw survey exports (Google Forms, Useberry and more) into clean, English, AI-ready files.",
        "survey-analyzer": "Does the survey math: counts, means, NPS, comparisons by country or wave, with a confidence rating.",
        "research-distiller": "Distills research into facts, insights and opportunities, with evidence for every claim.",
    }},
    {"group": "Design", "skills": {
        "mood-board": "Builds a mood board in Figma and a reusable style guide for AI-generated screens.",
        "design-variations": "Makes 1 to 3 truly different design options, each with its own idea, and keeps them from looking AI-made.",
        "prototype-builder": "Builds a clickable prototype of a flow for the devices you pick, at low, mid or high fidelity, in HTML, Figma or Paper.",
    }},
    {"group": "Present", "skills": {
        "preso": "Checks a research readout's structure, or builds one from findings, so every hypothesis gets an answer.",
    }},
    {"group": "Portfolio and case studies", "skills": {
        "case-study-outline": "The plan: turns rough notes into a 7-part case study outline that the other portfolio skills build on.",
        "portfolio-showcase-writer": "The teaser: a skimmable case study that leads with results, written to land the interview.",
        "new-portfolio-page": "Turns a folder of project material into a finished draft case study page on your site, ready to build and publish.",
        "portfolio-media": "Makes the screenshots, before/afters and videos for case studies in one consistent style.",
        "job-application-page": "Ranks your projects against a job listing and makes a tailored, unlisted page for that application.",
    }},
    {"group": "Interviews", "skills": {
        "case-study-presentation": "The deep dive: one case study as interview slides in Figma, tailored to the job description.",
        "interview-deck-builder": "Builds the whole interview deck (about me, case studies, why me), with speaker notes.",
        "interview-practice-coach": "Runs mock interviews one question at a time, with STAR feedback.",
        "design-challenge-prep": "Practice for whiteboard, take-home and portfolio presentation challenges.",
    }},
    {"group": "Writing", "skills": {
        "voice-finder": "Turns a few of your real emails and messages into a personal tone skill, so Claude writes like you.",
    }},
    {"group": "Skills", "skills": {
        "skill-reviewer": "Checks your skills for gaps, broken links and weak triggers, and explains how they chain together.",
    }},
    {"group": "Training", "skills": {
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
            lines += [f"### {entry['group']}", "", "| Skill | What it does |", "|---|---|"]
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
