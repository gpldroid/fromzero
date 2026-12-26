#!/usr/bin/env python3
"""Validate FromZero article metadata and local image references."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content" / "errors"
STATIC = ROOT / "static"
FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FIELD = re.compile(r"^(title|summary|image|image_alt|language_stack|verified_versions):\s*(.*?)\s*$", re.MULTILINE)


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def main() -> int:
    failures: list[str] = []
    articles = sorted(p for p in CONTENT.glob("*.md") if p.name != "_index.md")
    if not articles:
        print("ERROR: no article markdown files found")
        return 1

    for article in articles:
        raw = article.read_text(encoding="utf-8")
        match = FRONT_MATTER.match(raw)
        if not match:
            failures.append(f"{article.relative_to(ROOT)}: missing YAML front matter")
            continue

        metadata = {key: unquote(value) for key, value in FIELD.findall(match.group(1))}
        for required in ("title", "summary", "language_stack", "verified_versions"):
            if not metadata.get(required):
                failures.append(f"{article.relative_to(ROOT)}: missing {required}")

        image = metadata.get("image", "").strip()
        if image:
            if image.startswith(("http://", "https://", "//")):
                failures.append(f"{article.relative_to(ROOT)}: image must be a local repository asset")
            else:
                relative = image.lstrip("/")
                if relative.startswith("images/"):
                    target = STATIC / relative
                else:
                    target = ROOT / relative
                if not target.is_file():
                    failures.append(f"{article.relative_to(ROOT)}: image file not found: {image}")

        if metadata.get("image") and not metadata.get("image_alt"):
            failures.append(f"{article.relative_to(ROOT)}: custom image requires image_alt")

    fallback = STATIC / "images" / "article-cover.svg"
    if not fallback.is_file():
        failures.append("static/images/article-cover.svg: required fallback cover is missing")

    if failures:
        print("\n".join(f"FAIL: {item}" for item in failures))
        print(f"\n{len(failures)} validation error(s) across {len(articles)} article(s).")
        return 1

    print(f"Content validation passed: {len(articles)} articles; local image paths and fallback cover are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
