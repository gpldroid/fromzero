#!/usr/bin/env python3
"""Validate FromZero article metadata, author attribution, categories, and images."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLE_DIRS = (ROOT / "content" / "errors", ROOT / "content" / "guides")
CATEGORIES = ROOT / "content" / "categories"
STATIC = ROOT / "static"
HUGO_CONFIG = ROOT / "hugo.toml"
FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FIELD = re.compile(
    r"^(title|summary|image|image_alt|language_stack|verified_versions|date|lastmod):\s*(.*?)\s*$",
    re.MULTILINE,
)
CORE_PAGES = ("about.md", "contact.md", "privacy.md", "terms.md", "editorial-policy.md", "verification.md")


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
    articles = sorted(p for folder in ARTICLE_DIRS for p in folder.glob("*.md") if p.name != "_index.md")
    if not articles:
        failures.append("content: no article markdown files found")
    guide_articles = [p for p in (ROOT / "content" / "guides").glob("*.md") if p.name != "_index.md"]
    if len(guide_articles) < 90:
        failures.append(f"content/guides: expected at least 90 second-batch guides, found {len(guide_articles)}")

    config = HUGO_CONFIG.read_text(encoding="utf-8") if HUGO_CONFIG.is_file() else ""
    if not re.search(r'(?m)^\s*name\s*=\s*"عماد لمراني"\s*$', config):
        failures.append('hugo.toml: global author must be "عماد لمراني"')

    for page in CORE_PAGES:
        if not (ROOT / "content" / page).is_file():
            failures.append(f"content/{page}: required core page is missing")

    category_files = sorted(CATEGORIES.glob("*/_index.md"))
    if not category_files:
        failures.append("content/categories: no category pages found")

    category_stacks: set[str] = set()
    for category_file in category_files:
        raw = category_file.read_text(encoding="utf-8")
        match = re.search(r"(?m)^stacks:\s*\[([^\]]*)\]\s*$", raw)
        if not match:
            failures.append(f"{category_file.relative_to(ROOT)}: missing stacks list")
            continue
        category_stacks.update(re.findall(r"""["']([^"']+)["']""", match.group(1)))

    for article in articles:
        relative = article.relative_to(ROOT)
        raw = article.read_text(encoding="utf-8")
        match = FRONT_MATTER.match(raw)
        if not match:
            failures.append(f"{relative}: missing YAML front matter")
            continue

        metadata = {key: unquote(value) for key, value in FIELD.findall(match.group(1))}
        if article.parent.name == "guides":
            required_sections = ("## لماذا يستحق هذا الموضوع الانتباه؟", "## قبل البدء", "## خطوات عملية للتنفيذ", "## التحقق من النتيجة", "## خلاصة: تعلّم الطريقة قبل حفظ الحل", "## مرجع للتوسع")
            for section in required_sections:
                if section not in raw:
                    failures.append(f"{relative}: missing editorial section: {section}")
            if "batch: 2" not in match.group(1):
                failures.append(f"{relative}: second-batch marker is missing")
            if len([paragraph for paragraph in raw.split("\n\n") if len(paragraph.strip()) > 80]) < 8:
                failures.append(f"{relative}: article body is too short or lacks developed paragraphs")
            if any(marker in raw for marker in ("TODO", "write logic here", "add rest of code")):
                failures.append(f"{relative}: placeholder text is not allowed")
        for required in ("title", "summary", "language_stack", "verified_versions", "date", "lastmod"):
            if not metadata.get(required):
                failures.append(f"{relative}: missing {required}")

        for key in ("date", "lastmod"):
            value = metadata.get(key, "")
            if value and not valid_date(value):
                failures.append(f"{relative}: {key} must be a valid ISO date")

        stack = metadata.get("language_stack", "")
        if stack and stack not in category_stacks:
            failures.append(f"{relative}: language_stack '{stack}' is not assigned to any category")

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

    if not (STATIC / "images" / "article-cover.svg").is_file():
        failures.append("static/images/article-cover.svg: required social fallback cover is missing")

    head_template = ROOT / "layouts" / "partials" / "head.html"
    head_markup = head_template.read_text(encoding="utf-8") if head_template.is_file() else ""
    footer_template = ROOT / "layouts" / "partials" / "footer.html"
    footer_markup = footer_template.read_text(encoding="utf-8") if footer_template.is_file() else ""
    if "fonts.googleapis.com/css2?family=Noto+Sans+Arabic" not in head_markup:
        failures.append("layouts/partials/head.html: Noto Sans Arabic font stylesheet is missing")
    if "FromZero تطوير عماد لمراني جميع الحقوق محفوظة" not in footer_markup:
        failures.append("layouts/partials/footer.html: exact copyright notice is missing")

    cover_template = ROOT / "layouts" / "partials" / "article-image.html"
    cover_markup = cover_template.read_text(encoding="utf-8") if cover_template.is_file() else ""
    if "<foreignObject" not in cover_markup or "Noto Sans Arabic" not in cover_markup:
        failures.append("layouts/partials/article-image.html: generated covers must use Arabic-aware wrapped typography")
    if "textLength=" in cover_markup or "lengthAdjust=" in cover_markup:
        failures.append("layouts/partials/article-image.html: avoid compressing Arabic cover titles horizontally")

    contact_form = ROOT / "layouts" / "shortcodes" / "contact-form.html"
    contact_markup = contact_form.read_text(encoding="utf-8") if contact_form.is_file() else ""
    if "formsubmit.co/info@larache.xyz" not in contact_markup or "name=\"_honey\"" not in contact_markup:
        failures.append("layouts/shortcodes/contact-form.html: configured contact form or honeypot is missing")
    contact_page = ROOT / "content" / "contact.md"
    if contact_page.is_file() and "info@larache.xyz" in contact_page.read_text(encoding="utf-8"):
        failures.append("content/contact.md: receiving email must not be printed in page content")

    if (STATIC / "admin" / "index.html").exists() or (STATIC / "admin" / "config.yml").exists():
        failures.append("static/admin: CMS dashboard files must not be present")

    if failures:
        print("\n".join(f"FAIL: {item}" for item in failures))
        print(f"\n{len(failures)} validation error(s) across {len(articles)} article(s).")
        return 1

    print(
        f"Content validation passed: {len(articles)} articles, {len(category_files)} categories, "
        "author attribution, core pages, dates, and local image paths."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
