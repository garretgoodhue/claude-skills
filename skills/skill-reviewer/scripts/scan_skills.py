#!/usr/bin/env python3
"""Quick mechanical checks on a folder of skills.

Usage:
    python scan_skills.py <skills_root> [--only name1,name2] [--all]

<skills_root> is a folder that holds one sub-folder per skill (each with a SKILL.md).
By default, built-in Anthropic skills are skipped. Pass --all to include them.

Prints JSON: one entry per skill with basic facts and a list of mechanical issues.
These are hints for the reviewer, not the full review. Judgment calls (is the
workflow clear? are examples good?) are left to the model reading the skill.
"""
import json
import re
import sys
from pathlib import Path

BUILT_IN = {
    "artifact-emulator", "built-in-browser", "chrome-browser", "computer-use",
    "deep-research", "docs", "docx", "file-reading", "frontend-design",
    "google-workspace", "import-memory", "learn", "morning", "pdf",
    "pdf-reading", "pptx", "product-self-knowledge", "skill-creator",
    "video-making", "xlsx", "skill-reviewer",
}

DESC_SOFT_MAX = 600   # long descriptions get cut or skimmed
DESC_MIN = 80         # short ones rarely say "when to use"
BODY_SOFT_MAX = 500   # lines; past this, split into references/

TRIGGER_WORDS = re.compile(r"\b(use (this|when|whenever|for|it)|trigger|whenever|when (the user|garret|he|she|they|someone))\b", re.I)
CAPS_RULES = re.compile(r"\b(MUST|NEVER|ALWAYS|DO NOT|IMPORTANT)\b")
PATH_REF = re.compile(r"`?((?:references|scripts|assets|agents)/[\w./-]+)`?")
ABS_PATH = re.compile(r"(?<![\w$~])(/mnt/[\w./<>-]+|/Users/[\w./ -]+|C:\\[\w\\. -]+)")
SKILL_REF = re.compile(r"`?\b([a-z][a-z0-9]+(?:-[a-z0-9]+)+)`?\s+skill\b")
SKILL_PATH_REF = re.compile(r"/([a-z][a-z0-9-]+)/SKILL\.md")


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    raw = text[3:end].strip()
    body = text[end + 4:]
    fm = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            val = m.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            fm[m.group(1)] = val
    return fm, body


def scan_skill(folder: Path, all_names: set):
    issues = []
    skill_md = folder / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm, body = parse_frontmatter(text)
    lines = text.count("\n") + 1
    files = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file())

    if fm is None:
        issues.append("No frontmatter block (--- name / description ---) at the top.")
        fm = {}
    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name:
        issues.append("Frontmatter has no name.")
    elif name != folder.name:
        issues.append(f"name '{name}' does not match folder '{folder.name}'.")
    if not desc:
        issues.append("Frontmatter has no description, so the skill can't trigger.")
    else:
        if len(desc) < DESC_MIN:
            issues.append(f"Description is short ({len(desc)} chars); it may not say when to use it.")
        if len(desc) > DESC_SOFT_MAX:
            issues.append(f"Description is long ({len(desc)} chars); key triggers may get lost.")
        if not TRIGGER_WORDS.search(desc):
            issues.append("Description says what it does but not when to use it (no 'Use when...' part).")

    if lines > BODY_SOFT_MAX:
        issues.append(f"SKILL.md is {lines} lines; consider moving detail into references/.")

    caps = CAPS_RULES.findall(body)
    if len(caps) >= 5:
        issues.append(f"{len(caps)} all-caps rules (MUST/NEVER/ALWAYS); explaining the why usually works better.")

    if "\u2014" in text:
        issues.append(f"Contains {text.count(chr(0x2014))} em dashes (Garret's voice rules say none).")

    # Bundled files mentioned but missing, and bundled files never mentioned.
    mentioned = set()
    for m in PATH_REF.finditer(body):
        ref = m.group(1).rstrip(".,;:)")
        mentioned.add(ref)
        if "<" in ref or "*" in ref:
            continue
        if not (folder / ref).exists():
            # may be a path inside another repo (e.g. scripts/media/tray.py in a project)
            issues.append(f"Mentions '{ref}' but no such file in the skill folder (fine if it lives in a project repo; check).")
    for f in files:
        if f in ("SKILL.md", "LICENSE.txt") or f.startswith("evals/"):
            continue
        if not any(f == r or f.startswith(r.rstrip("/") + "/") or r.startswith(f) for r in mentioned) and f.split("/")[-1] not in body:
            issues.append(f"Bundled file '{f}' is never mentioned in SKILL.md, so it may never be read.")

    abs_paths = sorted(set(m.group(1) for m in ABS_PATH.finditer(body)))
    for p in abs_paths:
        issues.append(f"Hard-coded path '{p}' may not exist in every app (Claude app vs Claude Code).")

    refs = sorted(set(SKILL_REF.findall(body)) | set(SKILL_PATH_REF.findall(body)))
    linked = []
    for r in refs:
        if r in all_names:
            linked.append(r)
        elif r not in {"this-skill"}:
            issues.append(f"Mentions a '{r}' skill that isn't in this folder (fine if it comes from a plugin; check).")

    issues = list(dict.fromkeys(issues))  # drop repeats, keep order
    return {
        "skill": folder.name,
        "lines": lines,
        "description_chars": len(desc),
        "description": desc,
        "files": files,
        "links_to_skills": linked,
        "issues": issues,
    }


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    root = Path(args[0]).expanduser()
    include_all = "--all" in args
    only = None
    if "--only" in args:
        only = set(args[args.index("--only") + 1].split(","))

    folders = sorted(p for p in root.iterdir() if (p / "SKILL.md").is_file())
    all_names = {p.name for p in folders}
    results, skipped = [], []
    for f in folders:
        if only and f.name not in only:
            continue
        if not include_all and not only and f.name in BUILT_IN:
            skipped.append(f.name)
            continue
        results.append(scan_skill(f, all_names))

    # Who links to whom (for the chain map)
    linked_from = {r["skill"]: [] for r in results}
    for r in results:
        for target in r["links_to_skills"]:
            linked_from.setdefault(target, []).append(r["skill"])
    for r in results:
        r["linked_from"] = linked_from.get(r["skill"], [])

    print(json.dumps({"root": str(root), "reviewed": len(results),
                      "skipped_built_in": skipped, "skills": results}, indent=2))


if __name__ == "__main__":
    main()
