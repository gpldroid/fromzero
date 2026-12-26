#!/usr/bin/env python3
"""Derive Hugo categories and tags from each article's language_stack metadata."""
from __future__ import annotations
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORY_DIR = ROOT / "content" / "categories"
ARTICLE_DIRS = (ROOT / "content" / "errors", ROOT / "content" / "guides")
FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)

def scalar(value: str) -> str:
    value = value.strip()
    return value[1:-1] if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'} else value

def main() -> int:
    mapping: dict[str, str] = {}
    for category_file in CATEGORY_DIR.glob("*/_index.md"):
        match = re.search(r"(?m)^stacks:\s*\[([^\]]*)\]", category_file.read_text(encoding="utf-8"))
        if match:
            for stack in re.findall(r"""["']([^"']+)["']""", match.group(1)):
                mapping[stack] = category_file.parent.name
    changed = 0
    for folder in ARTICLE_DIRS:
        for article in folder.glob("*.md"):
            if article.name == "_index.md":
                continue
            raw = article.read_text(encoding="utf-8")
            match = FRONT_MATTER.match(raw)
            if not match:
                raise SystemExit(f"Invalid front matter: {article}")
            front = match.group(1)
            stack_match = re.search(r"(?m)^language_stack:\s*(.+?)\s*$", front)
            if not stack_match:
                raise SystemExit(f"Missing language_stack: {article}")
            stack = scalar(stack_match.group(1))
            front = re.sub(r"(?m)^categories:\s*.*\n?", "", front)
            front = re.sub(r"(?m)^tags:\s*.*\n?", "", front)
            front += f"\ncategories: [{json.dumps(mapping.get(stack, 'general'))}]"
            front += f"\ntags: [{json.dumps(stack, ensure_ascii=False)}]"
            updated = f"---\n{front.strip()}\n---\n{raw[match.end():]}"
            if updated != raw:
                article.write_text(updated, encoding="utf-8")
                changed += 1
    print(f"Taxonomy metadata synchronized for {changed} articles.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())