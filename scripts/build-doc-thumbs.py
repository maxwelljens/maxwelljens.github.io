#!/usr/bin/env python3
"""Generate WebP page thumbnails for PDFs linked by the documents shortcode.

Scans content/ for {{< documents >}} blocks, reads the PDF paths from their
YAML lists and renders the first up to three pages of each PDF to
static/images/documents/<key>-pN.webp, where <key> is the PDF path under
static/ without the .pdf suffix and with slashes replaced by hyphens.
Existing thumbnails newer than their PDF are left untouched, and thumbnails
whose PDF is no longer referenced are removed.

Missing tools (PyYAML, Pillow, poppler-utils) are reported and skipped so the
Hugo build still works without them.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
OUT_DIR = STATIC / "images" / "documents"
MAX_PAGES = 3
WIDTH = 360

BLOCK_RE = re.compile(
    r"\{\{<\s*documents(?:\s[^>]*)?>\}\}(.*?)\{\{<\s*/documents\s*>\}\}",
    re.S,
)


def collect_pdfs():
    try:
        import yaml
    except ImportError:
        print("doc-thumbs: PyYAML missing, skipping")
        return None

    files = []
    for md in sorted(CONTENT.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        for match in BLOCK_RE.finditer(text):
            try:
                items = yaml.safe_load(match.group(1))
            except yaml.YAMLError as exc:
                print(f"doc-thumbs: invalid YAML in {md.relative_to(ROOT)}: {exc}")
                continue
            if not isinstance(items, list):
                items = [items]
            for item in items:
                if isinstance(item, dict) and item.get("file"):
                    url = str(item["file"]).split("?", 1)[0]
                    if url not in files:
                        files.append(url)
    return files


def key_for(url: str) -> str:
    rel = url.lstrip("/")
    if rel.lower().endswith(".pdf"):
        rel = rel[:-4]
    return rel.replace("/", "-")


def page_count(pdf: Path) -> int:
    out = subprocess.run(
        ["pdfinfo", str(pdf)], check=True, capture_output=True, text=True
    ).stdout
    match = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(match.group(1)) if match else MAX_PAGES


def main() -> int:
    files = collect_pdfs()
    if files is None:
        return 0
    if not files:
        print("doc-thumbs: no documents found")
        return 0
    if not shutil.which("pdftoppm") or not shutil.which("pdfinfo"):
        print("doc-thumbs: poppler-utils missing, skipping")
        return 0
    try:
        from PIL import Image
    except ImportError:
        print("doc-thumbs: Pillow missing, skipping")
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    expected = set()
    updated = 0
    fresh = 0

    for url in files:
        pdf = STATIC / url.lstrip("/")
        if not pdf.is_file():
            print(f"doc-thumbs: missing PDF {url}")
            continue
        key = key_for(url)
        pages = min(MAX_PAGES, page_count(pdf))
        with tempfile.TemporaryDirectory() as tmp:
            for page in range(1, pages + 1):
                dst = OUT_DIR / f"{key}-p{page}.webp"
                expected.add(dst.name)
                if dst.is_file() and dst.stat().st_mtime >= pdf.stat().st_mtime:
                    fresh += 1
                    continue
                prefix = Path(tmp) / f"{key}-p{page}"
                subprocess.run(
                    [
                        "pdftoppm", "-png", "-r", "150",
                        "-f", str(page), "-l", str(page),
                        str(pdf), str(prefix),
                    ],
                    check=True,
                )
                rendered = Path(f"{prefix}-{page}.png")
                with Image.open(rendered) as im:
                    im = im.convert("RGB")
                    height = round(im.height * WIDTH / im.width)
                    im = im.resize((WIDTH, height), Image.LANCZOS)
                    im.save(dst, "WEBP", quality=80, method=6)
                updated += 1
                print(f"doc-thumbs: wrote {dst.relative_to(ROOT)}")

    for stale in sorted(OUT_DIR.glob("*-p*.webp")):
        if stale.name not in expected:
            stale.unlink()
            print(f"doc-thumbs: removed {stale.relative_to(ROOT)}")

    print(f"doc-thumbs: {updated} updated, {fresh} up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
