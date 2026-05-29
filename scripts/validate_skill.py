#!/usr/bin/env python3
"""Basic validator for an Agent Skills folder."""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter must end with ---")
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line or line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"')
    return meta


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", type=pathlib.Path)
    args = parser.parse_args()
    skill_dir = args.skill_dir.resolve()
    skill_file = skill_dir / "SKILL.md"
    errors: list[str] = []
    if not skill_file.exists():
        errors.append("Missing SKILL.md")
    else:
        try:
            meta = frontmatter(skill_file.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(str(exc))
            meta = {}
        name = meta.get("name", "")
        desc = meta.get("description", "")
        if not name:
            errors.append("Missing name")
        elif not NAME_RE.match(name):
            errors.append("Invalid name format")
        elif name != skill_dir.name:
            errors.append(f"Directory name must match skill name: {name}")
        if not desc:
            errors.append("Missing description")
        elif len(desc) > 1024:
            errors.append("Description exceeds 1024 characters")
    if errors:
        print("Validation failed:", file=sys.stderr)
        for e in errors:
            print(f"- {e}", file=sys.stderr)
        return 1
    print("Validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
