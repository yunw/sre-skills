#!/usr/bin/env python3
"""Check skill structure, eval coverage, and accidental leaks. Makes no model calls."""
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["When to use", "Inputs", "Workflow", "Stop conditions", "Output", "Guardrails"]
LEAKS = {
    "AWS access key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "API token": r"\b(?:gh[pousr]_\w{36,}|github_pat_\w{20,}|glpat-[\w-]{20,}|xox[abprs]-[\w-]{10,}|sk-[\w-]{20,})",
    "private IP": r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    "internal hostname": r"\b[\w-]+\.(?:corp|internal|intranet)\b",
    "email address": r"\b[\w.+-]+@(?!example\.(?:com|org|net)\b)[\w-]+\.[\w.-]+\b",
}
errors = []


def error(path, message):
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def check_skill(folder):
    path = folder / "SKILL.md"
    if not path.is_file():
        return error(folder, "missing SKILL.md")
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    try:
        meta = yaml.safe_load(match[1]) if match else None
    except yaml.YAMLError as exc:
        return error(path, f"invalid frontmatter: {exc}")
    if not isinstance(meta, dict):
        return error(path, "missing frontmatter")
    description = str(meta.get("description", ""))
    if meta.get("name") != folder.name:
        error(path, "name must match the folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name) or len(folder.name) > 64:
        error(path, "name must be kebab-case, at most 64 characters")
    if len(description) > 1024:
        error(path, "description exceeds 1024 characters")
    for phrase in ("Use when", "Do not use"):
        if phrase not in description:
            error(path, f'description must contain "{phrase}"')
    if len(text.splitlines()) > 500:
        error(path, "exceeds 500 lines; move detail to references/")
    headings = re.findall(r"^## (.+)$", text, re.M)
    for section in SECTIONS:
        if section not in headings:
            error(path, f'missing section "{section}"')


def check_links(path):
    root = ROOT
    if path.is_relative_to(ROOT / "skills"):
        root = ROOT / "skills" / path.relative_to(ROOT / "skills").parts[0]
    for link in re.findall(r"\]\(([^)#\s]+)", path.read_text(encoding="utf-8")):
        if re.match(r"[a-z]+:", link):
            continue
        target = (path.parent / link).resolve()
        if not target.exists():
            error(path, f"broken link {link}")
        elif not target.is_relative_to(root):
            error(path, f"link leaves its self-contained folder: {link}")


def check_evals(skills):
    tags = {name: set() for name in skills}
    names = set()
    for path in sorted((ROOT / "evals").glob("*/*/case.yaml")):
        skill = path.parent.parent.name
        if skill not in tags:
            error(path, "no matching skill")
            continue
        try:
            case = yaml.safe_load(path.read_text(encoding="utf-8"))
            prompt, graders = case["execution"]["prompt"], case["graders"]
            name, case_tags = case["name"], set(case["tags"])
        except (yaml.YAMLError, KeyError, TypeError) as exc:
            error(path, f"invalid case: {exc!r}")
            continue
        if not prompt or not graders:
            error(path, "prompt and graders must not be empty")
        if name in names:
            error(path, f"duplicate case name {name}")
        names.add(name)
        tags[skill] |= case_tags
    for skill, found in tags.items():
        for tag in sorted({"positive", "negative"} - found):
            error(ROOT / "skills" / skill, f"needs at least one {tag} eval case")


def check_leaks(files):
    patterns = {label: re.compile(pattern) for label, pattern in LEAKS.items()}
    denylist = ROOT / ".denylist.local"
    if denylist.is_file():
        for term in filter(None, map(str.strip, denylist.read_text(encoding="utf-8").splitlines())):
            patterns[f'denylisted term "{term}"'] = re.compile(re.escape(term), re.I)
    for path in files:
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(lines, 1):
            for label, pattern in patterns.items():
                if pattern.search(line):
                    error(path, f"line {number}: possible {label}")


def main():
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    files = [ROOT / name for name in listed.split("\0") if name and (ROOT / name).is_file()]
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    for folder in skills:
        check_skill(folder)
    for path in files:
        if path.suffix == ".md":
            check_links(path)
        elif path.suffix == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                error(path, f"invalid JSON: {exc}")
    portable, claude = (
        json.loads((ROOT / name).read_text(encoding="utf-8")) for name in ("plugin.json", ".claude-plugin/plugin.json")
    )
    portable.pop("$schema", None)
    if portable != claude:
        error(ROOT / "plugin.json", "must match .claude-plugin/plugin.json apart from $schema")
    if (ROOT / "AGENTS.md").exists():
        error(ROOT / "AGENTS.md", "would be injected into every installer's sessions; use CONTRIBUTING.md")
    check_evals([p.name for p in skills])
    check_leaks(files)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {len(skills)} skills, {len(files)} files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
