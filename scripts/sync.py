#!/usr/bin/env python3
"""Copy the newest version of each skill into this repo, then rebuild the
README and skills.json.

Skills get edited in two places:
  - claude.ai (Cowork plugins), which the desktop app caches on this Mac
  - the portfolio project (.claude/skills/ in garret-portfolio)
  - Claude Code personal skills (~/.claude/skills/)

Run:  python3 scripts/sync.py           copy, rebuild, commit if anything changed
      python3 scripts/sync.py --dry     only show what would change

The commit pushes to GitHub on its own (see scripts/post-commit).
"""
import filecmp
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")

# Where the app keeps the claude.ai plugin copies (session ids change, so glob).
APP_PLUGIN_GLOB = os.path.join(
    HOME, "Library/Application Support/Claude/local-agent-mode-sessions/*/*/rpm/*/skills/{name}"
)
PORTFOLIO_SKILLS = os.path.join(HOME, "Desktop/New Portfolio/garret-portfolio/.claude/skills/{name}")
PERSONAL_SKILLS = os.path.join(HOME, ".claude/skills/{name}")
# Edited copies of claude.ai skills waiting to be uploaded there. Not committed.
# Once the claude.ai copy is newer, the pending copy is removed automatically.
PENDING_SKILLS = os.path.join(REPO, ".pending/{name}")

# The skills that belong in this repo, by group. Add a new skill here, with a
# one-line summary for the README. "part" keeps personal skills apart from work.
CATALOG = [
    {"group": "Start a project", "part": "work", "skills": {
        "project-brief": "Writes a scannable design brief as a styled Google Doc: problems, users, metrics, UX activities and a timeline.",
    }},
    {"group": "Research", "part": "work", "skills": {
        "competitor-research": "Compares competitors in a feature matrix, with takeaways and recommendations.",
        "bias-checker": "Flags leading or biased survey and interview questions and suggests neutral versions in my own voice.",
        "survey-cleaner": "Turns raw survey exports (Google Forms, Useberry and more) into clean, English, AI-ready files.",
        "survey-analyzer": "Does the survey math: counts, means, NPS, comparisons by country or wave, with a confidence rating.",
        "research-distiller": "Distills research into facts, insights and opportunities, with evidence for every claim.",
    }},
    {"group": "Design", "part": "work", "skills": {
        "mood-board": "Builds a mood board in Figma and a reusable style guide for AI-generated screens.",
        "design-variations": "Makes 1 to 3 truly different design options, each with its own idea, and keeps them from looking AI-made.",
        "prototype-builder": "Builds a clickable prototype of a flow for the devices I pick, at low, mid or high fidelity, in HTML, Figma or Paper.",
    }},
    {"group": "Present", "part": "work", "skills": {
        "preso": "Checks a research readout's structure, or builds one from findings, so every hypothesis gets an answer.",
    }},
    {"group": "Portfolio and case studies", "part": "work", "skills": {
        "case-study-outline": "Turns rough notes into a 7-part case study outline with the gaps flagged.",
        "portfolio-showcase-writer": "Writes a skimmable case study that leads with results.",
        "new-case-study": "Turns a folder of project material into a finished draft case study page.",
        "portfolio-media": "Makes the screenshots, before/afters and videos for case studies in one consistent style.",
        "job-application-page": "Makes a tailored, unlisted portfolio page for one job application.",
    }},
    {"group": "Interviews", "part": "work", "skills": {
        "interview-deck-builder": "Builds an interview deck from my case studies, with speaker notes.",
        "interview-practice-coach": "Runs mock interviews one question at a time, with STAR feedback.",
        "design-challenge-prep": "Practice for whiteboard, take-home and portfolio presentation challenges.",
    }},
    # plain-tone-writer is private on purpose: it holds real emails and personal details.
    # voice-finder is the public version: it helps anyone build their own tone skill.
    {"group": "Writing", "part": "work", "skills": {
        "voice-finder": "Turns a few of your real emails and messages into a personal tone skill, so Claude writes like you.",
    }},
    {"group": "Skills", "part": "work", "skills": {
        "skill-reviewer": "Checks my skills for gaps, broken links and weak triggers, and explains how they chain together.",
    }},
    {"group": "Training", "part": "personal", "skills": {
        "workout-programmer": "Plans 4 to 6 week training blocks for friends and clients, with injury workarounds.",
    }},
]

# Words that mean a skill still holds a past employer's material. A skill that
# contains one is not copied, so it can't go public by accident.
BLOCKLIST = re.compile(r"\b(pepper\.com|mydealz|dealabs|chollometro|promodescuentos|hotukdeals|drago)\b", re.I)

# Things that must never be public. (pattern, replacement)
REDACT = [
    (re.compile(r"https://www\.figma\.com/[^\s)\]]+"), "(private Figma link)"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "(email removed)"),
]


def newest_source(name):
    candidates = glob.glob(APP_PLUGIN_GLOB.format(name=name))
    candidates.append(PORTFOLIO_SKILLS.format(name=name))
    candidates.append(PERSONAL_SKILLS.format(name=name))
    candidates.append(PENDING_SKILLS.format(name=name))
    found = [c for c in candidates if os.path.isfile(os.path.join(c, "SKILL.md"))]
    if not found:
        return None
    best = max(found, key=lambda d: os.path.getmtime(os.path.join(d, "SKILL.md")))
    pending = PENDING_SKILLS.format(name=name)
    if best != pending and os.path.isdir(pending) and "--dry" not in sys.argv:
        shutil.rmtree(pending)  # claude.ai has caught up
    return best


def redact(text):
    for pattern, repl in REDACT:
        text = pattern.sub(repl, text)
    return text


def copy_skill(src, dest, dry):
    """Mirror src into dest (text files redacted). Returns list of changed paths."""
    changed = []
    wanted = set()
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "__pycache__"]
        for f in files:
            if f.startswith(".") or f.endswith(".pyc"):
                continue
            rel = os.path.relpath(os.path.join(root, f), src)
            wanted.add(rel)
            s, d = os.path.join(src, rel), os.path.join(dest, rel)
            if f.endswith((".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh", ".ts", ".js")):
                with open(s, encoding="utf-8") as fh:
                    new = redact(fh.read())
                old = open(d, encoding="utf-8").read() if os.path.exists(d) else None
                if new != old:
                    changed.append(rel)
                    if not dry:
                        os.makedirs(os.path.dirname(d), exist_ok=True)
                        with open(d, "w", encoding="utf-8") as fh:
                            fh.write(new)
            elif not os.path.exists(d) or not filecmp.cmp(s, d, shallow=False):
                changed.append(rel)
                if not dry:
                    os.makedirs(os.path.dirname(d), exist_ok=True)
                    shutil.copy2(s, d)
    # Remove files that were deleted at the source.
    if os.path.isdir(dest):
        for root, _, files in os.walk(dest):
            for f in files:
                rel = os.path.relpath(os.path.join(root, f), dest)
                if rel not in wanted:
                    changed.append(rel + " (removed)")
                    if not dry:
                        os.remove(os.path.join(dest, rel))
    return changed


def blocked_words(src):
    hits = set()
    for root, _, files in os.walk(src):
        for f in files:
            if f.endswith((".md", ".json", ".py", ".txt", ".yaml", ".yml")):
                text = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
                hits.update(m.lower() for m in BLOCKLIST.findall(text))
    return sorted(hits)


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
    """Date the skill's SKILL.md was last edited at its source."""
    src = newest_source(name)
    path = os.path.join(src or os.path.join(SKILLS_DIR, name), "SKILL.md")
    return datetime.fromtimestamp(os.path.getmtime(path), timezone.utc).strftime("%Y-%m-%d")


def build_index():
    entries = []
    for entry in CATALOG:
        for name, summary in entry["skills"].items():
            path = os.path.join(SKILLS_DIR, name, "SKILL.md")
            if not os.path.exists(path):
                continue
            fm = frontmatter(path)
            entries.append({
                "name": name,
                "group": entry["group"],
                "part": entry["part"],
                "summary": summary,
                "description": fm.get("description", ""),
                "path": f"skills/{name}/SKILL.md",
                "url": f"https://github.com/garretgoodhue/claude-skills/tree/main/skills/{name}",
                "updated": last_changed(name),
            })
    with open(os.path.join(REPO, "skills.json"), "w", encoding="utf-8") as fh:
        json.dump({"skills": entries}, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    work = [e for e in entries if e["part"] == "work"]
    personal = [e for e in entries if e["part"] == "personal"]
    lines = [
        "# Claude skills",
        "",
        f"{len(entries)} skills I built so Claude works the way I do as a product designer:",
        "from the first brief, through research and design, to the case study and the interview.",
        "Each one is a `SKILL.md` file of plain instructions, some with small scripts.",
        "",
        "## How they fit together",
        "",
        "```",
        "Start      project-brief",
        "               │",
        "Research   competitor-research     survey-cleaner → survey-analyzer",
        "               │                          └──────→ research-distiller",
        "Design     mood-board                                     │",
        "               │                                          ▼",
        "Build      Claude Code reads the brief            Present   preso",
        "               │",
        "Portfolio  case-study-outline → portfolio-showcase-writer → new-case-study",
        "                                                          + portfolio-media",
        "Job hunt   job-application-page · interview-deck-builder · interview-practice-coach",
        "```",
        "",
        "Every skill writes in my plain voice (through a private `plain-tone-writer` skill), and none of them",
        "makes up numbers, quotes or results. Gaps get flagged instead.",
        "",
        "## Work",
        "",
    ]

    def table(rows):
        out = ["| Skill | What it does |", "|---|---|"]
        for e in rows:
            out.append(f"| [{e['name']}](skills/{e['name']}/SKILL.md) | {e['summary']} |")
        return out + [""]

    for entry in [c for c in CATALOG if c["part"] == "work"]:
        rows = [e for e in work if e["group"] == entry["group"]]
        if rows:
            lines += [f"### {entry['group']}", ""] + table(rows)
    if personal:
        lines += ["## Personal", "", "Skills for life outside work.", ""] + table(personal)
    lines += [
        "## Using them",
        "",
        "These are working tools from my own setup, shared to show how I work with Claude.",
        "Some point to files in my portfolio repo, so treat them as examples.",
        "To try one, copy its folder into `~/.claude/skills/` and change the paths first.",
        "",
        "Several research skills started from tools I used at work. I rewrote them as",
        "general versions, with no company data, product details or participant answers.",
        "",
    ]
    with open(os.path.join(REPO, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def main():
    dry = "--dry" in sys.argv
    report = []
    for entry in CATALOG:
        for name in entry["skills"]:
            src = newest_source(name)
            if not src:
                report.append(f"  ! {name}: no source found, kept the repo copy")
                continue
            if "[Assumption:" not in open(os.path.join(src, "SKILL.md"), encoding="utf-8").read():
                report.append(f"  ! {name}: has no Assumptions section (see scripts/assumptions-block.md)")
            hits = blocked_words(src)
            if hits:
                report.append(f"  ! {name}: NOT copied, mentions {', '.join(hits)}. Remove that first.")
                continue
            changed = copy_skill(src, os.path.join(SKILLS_DIR, name), dry)
            if changed:
                report.append(f"  ~ {name}: {', '.join(changed)}")
    print("\n".join(report) if report else "All skills already up to date.")
    if dry:
        return
    build_index()
    git("add", "-A")
    if git("diff", "--cached", "--quiet").returncode == 0:
        print("Nothing to commit.")
        return
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    git("commit", "-q", "-m", f"Sync skills {stamp}")
    print("Committed. Pushing to GitHub in the background.")


if __name__ == "__main__":
    main()
