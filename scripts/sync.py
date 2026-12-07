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

# The skills that belong in this repo, by group. Add a new skill here.
CATALOG = {
    "Project setup": [
        "project-brief",
    ],
    "Portfolio": [
        "job-application-page",
        "new-case-study",
        "case-study-outline",
        "portfolio-showcase-writer",
        "portfolio-media",
    ],
    "Interviews": [
        "interview-deck-builder",
        "interview-practice-coach",
        "design-challenge-prep",
    ],
    "Research and design": [
        "competitor-research",
        "mood-board",
    ],
    "Writing and personal": [
        "plain-tone-writer",
        "workout-programmer",
    ],
}

# Things that must never be public. (pattern, replacement)
REDACT = [
    (re.compile(r"https://www\.figma\.com/[^\s)\]]+"), "(private Figma link)"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "(email removed)"),
]


def newest_source(name):
    candidates = glob.glob(APP_PLUGIN_GLOB.format(name=name))
    candidates.append(PORTFOLIO_SKILLS.format(name=name))
    candidates.append(PERSONAL_SKILLS.format(name=name))
    found = [c for c in candidates if os.path.isfile(os.path.join(c, "SKILL.md"))]
    if not found:
        return None
    return max(found, key=lambda d: os.path.getmtime(os.path.join(d, "SKILL.md")))


def redact(text):
    for pattern, repl in REDACT:
        text = pattern.sub(repl, text)
    return text


def copy_skill(src, dest, dry):
    """Mirror src into dest (text files redacted). Returns list of changed paths."""
    changed = []
    wanted = set()
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.startswith("."):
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
    for group, names in CATALOG.items():
        for name in names:
            path = os.path.join(SKILLS_DIR, name, "SKILL.md")
            if not os.path.exists(path):
                continue
            fm = frontmatter(path)
            entries.append({
                "name": name,
                "group": group,
                "description": fm.get("description", ""),
                "path": f"skills/{name}/SKILL.md",
                "url": f"https://github.com/garretgoodhue/claude-skills/tree/main/skills/{name}",
                "updated": last_changed(name),
            })
    with open(os.path.join(REPO, "skills.json"), "w", encoding="utf-8") as fh:
        json.dump({"skills": entries}, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    lines = [
        "# Claude skills by Garret Goodhue",
        "",
        "Skills I built for Claude to help with my design work, portfolio and job search.",
        "Each one is a `SKILL.md` file with plain instructions Claude follows.",
        "",
        "These are working tools from my own setup, shared to show how I work with Claude.",
        "Some point to files in my portfolio repo, so treat them as examples rather than",
        "ready-to-install plugins. To try one, copy its folder into `~/.claude/skills/`",
        "and change the paths first.",
        "",
    ]
    for group, names in CATALOG.items():
        rows = [e for e in entries if e["group"] == group]
        if not rows:
            continue
        lines += [f"## {group}", "", "| Skill | What it does |", "|---|---|"]
        for e in rows:
            desc = e["description"].replace("|", "\\|")
            lines.append(f"| [{e['name']}](skills/{e['name']}/SKILL.md) | {desc} |")
        lines.append("")
    with open(os.path.join(REPO, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def main():
    dry = "--dry" in sys.argv
    report = []
    for names in CATALOG.values():
        for name in names:
            src = newest_source(name)
            if not src:
                report.append(f"  ! {name}: no source found, kept the repo copy")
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
