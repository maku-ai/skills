#!/usr/bin/env python3
"""Checks every JSON file parses and every SKILL.md has valid frontmatter.

A SKILL.md needs a YAML frontmatter block with a string `name` and
`description`; `name` must match its directory (lowercase letters, digits and
hyphens). Run from anywhere: python3 .github/scripts/validate.py
"""
import json
import pathlib
import re
import sys

import yaml

root = pathlib.Path(__file__).resolve().parents[2]
errors = []

for path in sorted(root.rglob("*.json")):
    if ".git" in path.parts:
        continue
    try:
        json.loads(path.read_text())
    except ValueError as e:
        errors.append(f"{path.relative_to(root)}: {e}")

skills = sorted(p for p in root.rglob("SKILL.md") if ".git" not in p.parts)
for path in skills:
    rel = path.relative_to(root)
    text = path.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{rel}: no frontmatter block")
        continue
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        errors.append(f"{rel}: frontmatter is not valid YAML: {e}")
        continue
    if not isinstance(fm, dict):
        errors.append(f"{rel}: frontmatter is not a mapping")
        continue
    for field in ("name", "description"):
        if not isinstance(fm.get(field), str) or not fm[field].strip():
            errors.append(f"{rel}: `{field}` must be a non-empty string")
    name = fm.get("name")
    if isinstance(name, str):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            errors.append(f"{rel}: name {name!r} is not lowercase letters, digits and hyphens")
        if name != path.parent.name:
            errors.append(f"{rel}: name {name!r} does not match directory {path.parent.name!r}")
    desc = fm.get("description")
    if isinstance(desc, str) and len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} characters (max 1024)")

for e in errors:
    print(f"::error::{e}")
if errors:
    sys.exit(1)
print(f"{len(skills)} SKILL.md files and every JSON file are valid.")
