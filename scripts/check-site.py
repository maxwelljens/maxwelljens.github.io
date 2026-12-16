#!/usr/bin/env python3
"""Static checks for the built site in docs/.

Run after `hugo --gc`. Exits non-zero if any check fails.
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
errors: list[str] = []
warnings: list[str] = []

REDIRECT_MARKER = 'http-equiv="refresh"'


def target_exists(url: str) -> bool:
    path = url.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return True
    candidate = DOCS / unquote(path).lstrip("/")
    if path.endswith("/"):
        return (candidate / "index.html").is_file()
    return (
        candidate.is_file()
        or (candidate / "index.html").is_file()
        or candidate.with_suffix(".html").is_file()
    )


def check_html() -> None:
    pages = sorted(DOCS.rglob("*.html"))
    for page in pages:
        rel = page.relative_to(DOCS)
        text = page.read_text(errors="ignore")
        is_redirect = REDIRECT_MARKER in text

        for value in re.findall(r'\b(?:href|src)="([^"]+)"', text):
            if value.startswith("/") and not value.startswith("//"):
                if not target_exists(value):
                    errors.append(f"{rel}: broken internal link {value}")

        for canonical in re.findall(r'<link rel="canonical" href="([^"]+)"', text):
            if not canonical.startswith("https://") or "localhost" in canonical:
                errors.append(f"{rel}: invalid canonical URL {canonical}")

        if is_redirect:
            match = re.search(r'http-equiv="refresh" content="0; url=([^"]+)"', text)
            if not match:
                errors.append(f"{rel}: redirect page without meta refresh URL")
            else:
                target = re.sub(r"^https?://[^/]+", "", match.group(1))
                if not target_exists(target):
                    errors.append(f"{rel}: redirect target does not exist: {target}")
            continue

        if len(re.findall(r"<h1\b", text)) != 1:
            errors.append(f"{rel}: expected exactly one <h1>")
        for tag in re.findall(r"<img\b[^>]*>", text):
            if " alt=" not in tag:
                errors.append(f"{rel}: <img> without alt attribute")
        ids = re.findall(r'\bid="([^"]+)"', text)
        duplicates = sorted({value for value in ids if ids.count(value) > 1})
        if duplicates:
            errors.append(f"{rel}: duplicate ids {', '.join(duplicates)}")


def check_search_indexes() -> None:
    for rel in ("index.json", "en/index.json"):
        path = DOCS / rel
        if not path.is_file():
            errors.append(f"missing search index {rel}")
            continue
        try:
            items = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid JSON ({exc})")
            continue
        if not isinstance(items, list) or not items:
            errors.append(f"{rel}: expected a non-empty JSON array")
            continue
        required = {"title", "permalink", "description", "date", "tags"}
        for item in items:
            if not required.issubset(item):
                errors.append(f"{rel}: item missing keys {sorted(required - set(item))}")
                break


def check_xml() -> None:
    for path in sorted(DOCS.rglob("*.xml")):
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"{path.relative_to(DOCS)}: invalid XML ({exc})")


def main() -> int:
    if not DOCS.is_dir():
        print("docs/ does not exist; run `hugo --gc` first.", file=sys.stderr)
        return 1

    check_html()
    check_search_indexes()
    check_xml()

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")

    if errors:
        print(f"\n{len(errors)} problem(s) found.")
        return 1
    print(f"OK — {len(list(DOCS.rglob('*.html')))} HTML pages checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
