#!/usr/bin/env python3
"""Validate FromZero article metadata and local image references."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content" / "errors"
STATIC = ROOT / "static"
FRONT_MATTER = re.compile(r"\\A---\\s*\\n(.*?)\\n---\\s*\\n", re.DOTALL)
FIELD = re.compile(
    r"^(title|summary|image|image_alt|language_stack|verified_versions|date|lastmod):\\s*(.*?)\\s*$",
    re.MULTILINE,
)


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1].strip()
    return value


def valid_date(value: str) -> bool:
    try:
        date.fromisoformat(value[:10])
        return len(value) >= 10
    except ValueError:
        return False


def main() -> int:
    failures: list[str] = []
    articles = sorted(p for p in CONTENT.glob("*.md") if p.name != "_index.md")
    if not articles:
        print("ERROR: no article markdown files found")
        return 1

    for article in articles:
        relative = article.relative_to(ROOT)
        raw = article.read_text(encoding="utf-8")
        match = FRONT_MATTER.match(raw)
        if not match:
            failures.append(f"{relative}: missing YAML front matter")
            continue

        metadata = {key: unquote(value) for key, value in FIELD.findall(match.group(1))}
        for required in ("title", "summary", "language_stack", "verified_versions", "date", "lastmod"):
            if not metadata.get(required):
                failures.append(f"{relative}: missing {required}")

        for key in ("date", "lastmod"):
            value = metadata.get(key, "")
            if value and not valid_date(value):
                failures.append(f"{relative}: {key} must be a valid ISO date")

        image = metadata.get("image", "").strip()
        if image:
            if image.startswith(("http://", "https://", "//")):
                failures.append(f"{relative}: image must be a local repository asset")
            else:
                normalized = image.lstrip("/")
                if not normalized.startswith("images/articles/") or ".." in Path(normalized).parts:
                    failures.append(f"{relative}: image must use /images/articles/<filename>")
                else:
                    target = STATIC / normalized
                    if not target.is_file():
                        failures.append(f"{relative}: image file not found: {image}")

            if not metadata.get("image_alt"):
                failures.append(f"{relative}: custom image requires image_alt")

    fallback = STATIC / "images" / "article-cover.svg"
    if not fallback.is_file():
        failures.append("static/images/article-cover.svg: required fallback cover is missing")

    if failures:
        print("\\n".join(f"FAIL: {item}" for item in failures))
        print(f"\\n{len(failures)} validation error(s) across {len(articles)} article(s).")
        return 1

    print(f"Content validation passed: {len(articles)} articles; dates, local image paths, alt text, and fallback cover are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
