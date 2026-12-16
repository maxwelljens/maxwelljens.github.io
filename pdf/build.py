#!/usr/bin/env python3
"""Build A4 article PDFs with Pandoc + Typst.

This pipeline is deliberately self-contained under pdf/. It reads the Hugo
article sources but never modifies them, and it writes finished PDFs to
static/pdf/<lang>/<slug>.pdf. Removing or breaking this directory cannot
affect the Hugo site build; it only makes `just pdfs` unavailable and the
optional PDF links disappear once the generated PDFs are removed.

Usage:
    python3 pdf/build.py                 # rebuild every article PDF
    python3 pdf/build.py age_of_weimarica # rebuild matching slugs
    python3 pdf/build.py en/atlas_turns   # one language/slug
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

import yaml

try:
    from PIL import Image, ImageOps
except ImportError:  # Pillow is optional; fallback copies images unchanged.
    Image = None
    ImageOps = None

PDF_DIR = Path(__file__).resolve().parent
ROOT = PDF_DIR.parent
CONTENT_DIR = ROOT / "content" / "posts"
PDF_OUTPUT_DIR = ROOT / "static" / "pdf"
TEMPLATE = PDF_DIR / "article.typ"
FILTER = PDF_DIR / "filters" / "shortcodes.lua"
FONTS_DIR = PDF_DIR / "fonts"
SITE_URL = "https://maxwelljensen.eu"

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
SHORTCODE_OPEN_RE = re.compile(r"\{\{[<%]\s*([a-zA-Z0-9_-]+)\b(.*?)[>%]\}\}", re.S)
CALLOUT_RE = re.compile(
    r"\{\{<\s*callout\b(.*?)[>]\}\}(.*?)\{\{<\s*/callout\s*[>]\}\}",
    re.S,
)
FIGURE_RE = re.compile(r"\{\{<\s*figure\b(.*?)[>]\}\}", re.S)
YOUTUBE_RE = re.compile(r"\{\{<\s*youtube\b(.*?)[>]\}\}", re.S)
ARG_RE = re.compile(
    r'([A-Za-z_][\w-]*)\s*=\s*"((?:[^"\\]|\\.)*)"'
    r'|"((?:[^"\\]|\\.)*)"'
    r"|(\S+)"
)
MD_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\((/[^)\s]+)\)")
IMAGE_DEST_RE = re.compile(r"(!\[[^\]]*\]\()(/[^)\s]+)(\))")
DIV_SRC_RE = re.compile(r'(src=")(/[^"]+)(")')

MONTHS_EN = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
MONTHS_PL = [
    "stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
    "lipca", "sierpnia", "września", "października", "listopada", "grudnia",
]


def unescape_value(value: str) -> str:
    return re.sub(r"\\(.)", r"\1", value)


def parse_args(rest: str) -> tuple[dict[str, str], list[str]]:
    attrs: dict[str, str] = {}
    positional: list[str] = []
    for match in ARG_RE.finditer(rest):
        if match.group(1):
            attrs[match.group(1)] = unescape_value(match.group(2))
        elif match.group(3) is not None:
            positional.append(unescape_value(match.group(3)))
        elif match.group(4):
            positional.append(match.group(4))
    return attrs, positional


def attr_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def span_line(text: str, class_name: str) -> str:
    return f"[{text}]{{.{class_name}}}"


def replace_callout(match: re.Match[str]) -> str:
    attrs, _ = parse_args(match.group(1))
    kind = attrs.get("type", "note").lower()
    title = attrs.get("title")
    inner = match.group(2).strip()

    lines = [f'::: {{.pdf-callout type="{attr_escape(kind)}"}}']
    if title:
        lines.extend(["", span_line(title, "pdf-callout-title")])
    if inner:
        lines.extend(["", inner])
    lines.extend(["", ":::"])
    return "\n" + "\n".join(lines) + "\n"


def replace_figure(match: re.Match[str]) -> str:
    attrs, _ = parse_args(match.group(1))
    src = attrs.get("src")
    if not src:
        raise ValueError(f"figure shortcode without src: {match.group(0)}")

    div_attrs = [f'src="{attr_escape(src)}"']
    for key in ("link", "target", "width", "height"):
        value = attrs.get(key)
        if not value:
            continue
        if key == "link" and value.startswith("/") and not value.startswith("//"):
            value = SITE_URL + value
        div_attrs.append(f'{key}="{attr_escape(value)}"')

    lines = [f"::: {{.pdf-figure {' '.join(div_attrs)}}}"]
    if attrs.get("title"):
        lines.extend(["", span_line(attrs["title"], "pdf-figure-title")])
    if attrs.get("caption"):
        lines.extend(["", span_line(attrs["caption"], "pdf-caption")])
    if attrs.get("attr"):
        lines.extend(["", span_line(attrs["attr"], "pdf-attr")])
    lines.extend(["", ":::"])
    return "\n" + "\n".join(lines) + "\n"


def replace_youtube(match: re.Match[str]) -> str:
    attrs, positional = parse_args(match.group(1))
    video_id = attrs.get("id") or (positional[0] if positional else "")
    if not video_id:
        raise ValueError(f"youtube shortcode without id: {match.group(0)}")
    title = attrs.get("title") or "YouTube video"
    return (
        "\n"
        f'::: {{.pdf-youtube id="{attr_escape(video_id)}" title="{attr_escape(title)}"}}\n'
        ":::\n"
    )


def detect_image_ext(path: Path) -> str | None:
    """Return the file extension matching the image bytes, not its filename."""
    head = path.read_bytes()[:16]
    if head.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if head.startswith(b"GIF87a") or head.startswith(b"GIF89a"):
        return ".gif"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return ".webp"
    if head.lstrip().startswith((b"<svg", b"<?xml")):
        return ".svg"
    return None


class AssetMapper:
    """Prepare print-sized copies of article images inside the work dir.

    With Pillow available, raster images are downscaled to 1400px wide and
    re-encoded (JPEG q82, PNG for maps/transparency) so PDFs stay reasonably
    small and Typst gets the right decoder even when a filename extension is
    misleading. Without Pillow, mismatched files are only copied to a path
    with the extension matching their bytes.
    """

    MAX_WIDTH = 1400

    def __init__(self, workdir: Path) -> None:
        self.assets = workdir / "assets"
        self.assets.mkdir(parents=True, exist_ok=True)
        self.prefix = "/" + workdir.relative_to(ROOT).as_posix() + "/assets"
        self._cache: dict[str, str] = {}

    def _optimize(self, static_file: Path, actual_ext: str, digest: str) -> str:
        assert Image is not None and ImageOps is not None
        with Image.open(static_file) as opened:
            opened.seek(0)
            img = ImageOps.exif_transpose(opened)
            if img.width > self.MAX_WIDTH:
                ratio = self.MAX_WIDTH / img.width
                img = img.resize(
                    (self.MAX_WIDTH, max(1, round(img.height * ratio))),
                    Image.Resampling.LANCZOS,
                )
            has_alpha = img.mode in ("RGBA", "LA") or "transparency" in img.info
            keep_png = actual_ext in (".png", ".gif") or has_alpha
            if keep_png:
                target = self.assets / f"{digest}.png"
                if not target.exists():
                    if img.mode == "P":
                        img = img.convert("RGBA")
                    if img.mode not in ("1", "L", "LA", "P", "RGB", "RGBA"):
                        img = img.convert("RGBA")
                    img.save(target, "PNG", optimize=True)
            else:
                target = self.assets / f"{digest}.jpg"
                if not target.exists():
                    if img.mode != "RGB":
                        img = img.convert("RGB")
                    img.save(
                        target,
                        "JPEG",
                        quality=82,
                        optimize=True,
                        progressive=True,
                    )
        return f"{self.prefix}/{target.name}"

    def map(self, src: str) -> str:
        if not src.startswith("/") or src.startswith("//"):
            return src
        if src in self._cache:
            return self._cache[src]
        static_file = ROOT / "static" / src.lstrip("/")
        if not static_file.is_file():
            return src
        actual_ext = detect_image_ext(static_file)
        if actual_ext == ".svg":
            self._cache[src] = src
            return src

        digest = hashlib.sha1(static_file.read_bytes()).hexdigest()[:12]
        if Image is not None and actual_ext in (".jpg", ".png", ".gif", ".webp"):
            mapped = self._optimize(static_file, actual_ext, digest)
            self._cache[src] = mapped
            return mapped

        expected_ext = static_file.suffix.lower()
        if actual_ext is None or actual_ext == expected_ext or (
            actual_ext == ".jpg" and expected_ext == ".jpeg"
        ):
            self._cache[src] = src
            return src
        target = self.assets / f"{digest}{actual_ext}"
        if not target.exists():
            shutil.copyfile(static_file, target)
        mapped = f"{self.prefix}/{digest}{actual_ext}"
        self._cache[src] = mapped
        return mapped


def _rewrite_internal_link(match: re.Match[str]) -> str:
    bang, text, url = match.group(1), match.group(2), match.group(3)
    if bang:
        return match.group(0)
    return f"[{text}]({SITE_URL}{url})"


def expand_shortcodes(body: str, mapper: AssetMapper) -> str:
    body = CALLOUT_RE.sub(replace_callout, body)
    body = FIGURE_RE.sub(replace_figure, body)
    body = YOUTUBE_RE.sub(replace_youtube, body)

    # Make root-relative article links absolute in the printed copy.
    body = MD_LINK_RE.sub(_rewrite_internal_link, body)
    # Map images to root-relative files Typst can decode.
    body = IMAGE_DEST_RE.sub(
        lambda m: m.group(1) + mapper.map(m.group(2)) + m.group(3),
        body,
    )
    body = DIV_SRC_RE.sub(
        lambda m: m.group(1) + mapper.map(m.group(2)) + m.group(3),
        body,
    )

    leftover = SHORTCODE_OPEN_RE.search(body)
    if leftover:
        raise ValueError(f"unsupported shortcode in article: {{{{{leftover.group(1)}...}}}}")
    if "{{<" in body or "{{%" in body:
        raise ValueError("unexpanded shortcode remains after preprocessing")
    return body


def format_date(value, lang: str) -> str:
    if not value:
        return ""
    if isinstance(value, datetime):
        day = value.date()
    elif isinstance(value, date):
        day = value
    else:
        try:
            day = date.fromisoformat(str(value)[:10])
        except ValueError:
            return str(value)
    months = MONTHS_PL if lang == "pl" else MONTHS_EN
    if lang == "pl":
        return f"{day.day} {months[day.month - 1]} {day.year}"
    return f"{day.day} {months[day.month - 1]} {day.year}"


def split_front_matter(text: str) -> tuple[dict, str]:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}, text
    meta = yaml.safe_load(match.group(1)) or {}
    return meta, text[match.end():]


def discover_articles() -> list[tuple[Path, str, str]]:
    articles: list[tuple[Path, str, str]] = []
    for path in sorted(CONTENT_DIR.glob("*.md")):
        if path.name.startswith("_index."):
            continue
        match = re.match(r"^(?P<slug>.+)\.(?P<lang>pl|en)\.md$", path.name)
        if not match:
            continue
        articles.append((path, match.group("lang"), match.group("slug")))
    return articles


def select_articles(
    articles: list[tuple[Path, str, str]], selectors: list[str]
) -> list[tuple[Path, str, str]]:
    if not selectors:
        return articles
    chosen = []
    for article in articles:
        path, lang, slug = article
        names = {slug, f"{lang}/{slug}", f"{slug}.{lang}", path.name}
        if names.intersection(selectors):
            chosen.append(article)
    missing = [s for s in selectors if s not in {slug for _, lang, slug in chosen} and s not in {f"{lang}/{slug}" for _, lang, slug in chosen} and s not in {f"{slug}.{lang}" for _, lang, slug in chosen} and s not in {p.name for p, _, _ in chosen}]
    if missing:
        raise SystemExit(f"No article matched: {', '.join(missing)}")
    return chosen


def build_pdf(
    source: Path,
    lang: str,
    slug: str,
    output: Path,
    workdir: Path,
) -> None:
    text = source.read_text(encoding="utf-8")
    meta, body = split_front_matter(text)

    title = str(meta.get("title", slug))
    description = str(meta.get("description", "") or "")
    tags = meta.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tag_line = " · ".join(str(tag) for tag in tags)

    cover_image = None
    cover = meta.get("cover")
    if isinstance(cover, dict):
        cover_image = cover.get("image")
    elif isinstance(cover, str):
        cover_image = cover

    pdf_meta: dict[str, object] = {
        "title": title,
        "lang": lang,
    }
    if description:
        pdf_meta["description"] = description
    date_line = format_date(meta.get("date"), lang)
    if date_line:
        pdf_meta["pdf-date"] = date_line
    if tag_line:
        pdf_meta["pdf-tags"] = tag_line

    cover_typst_path = None
    if cover_image:
        cover_clean = str(cover_image).lstrip("/")
        if (ROOT / "static" / cover_clean).is_file():
            cover_typst_path = "/" + cover_clean

    mapper = AssetMapper(workdir)
    body = expand_shortcodes(body, mapper).strip() + "\n"
    if cover_typst_path:
        cover_mapped = mapper.map(cover_typst_path)
        body = (
            f'::: {{.pdf-cover src="{attr_escape(cover_mapped)}"}}\n:::\n\n'
            + body
        )
    md_path = workdir / f"{lang}-{slug}.md"
    md_path.write_text(body, encoding="utf-8")

    meta_path = workdir / f"{lang}-{slug}.yaml"
    meta_path.write_text(
        yaml.safe_dump(pdf_meta, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    typ_path = workdir / f"{lang}-{slug}.typ"
    pandoc_cmd = [
        "pandoc",
        str(md_path),
        "--from",
        "markdown-auto_identifiers",
        "--to",
        "typst",
        "--wrap=none",
        "--syntax-highlighting=none",
        "--template",
        str(TEMPLATE),
        "--lua-filter",
        str(FILTER),
        "--metadata-file",
        str(meta_path),
        "--output",
        str(typ_path),
    ]
    result = subprocess.run(
        pandoc_cmd,
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"Pandoc failed for {source.name}:\n{result.stderr.strip()}"
        )
    if result.stderr.strip():
        print(f"  pandoc: {result.stderr.strip()}", file=sys.stderr)

    output.parent.mkdir(parents=True, exist_ok=True)
    typst_cmd = [
        "typst",
        "compile",
        "--root",
        str(ROOT),
        "--font-path",
        str(FONTS_DIR),
        str(typ_path),
        str(output),
    ]
    result = subprocess.run(
        typst_cmd,
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"Typst failed for {source.name}:\n{result.stderr.strip()}"
        )
    if result.stderr.strip():
        print(f"  typst: {result.stderr.strip()}", file=sys.stderr)


def ensure_tools() -> None:
    missing = [tool for tool in ("pandoc", "typst") if not shutil.which(tool)]
    if missing:
        raise SystemExit(
            "Missing required tool(s): "
            + ", ".join(missing)
            + "\nInstall Pandoc >= 3.1 and Typst, then rerun."
        )
    for required in (TEMPLATE, FILTER, FONTS_DIR):
        if not required.exists():
            raise SystemExit(f"Pipeline file missing: {required}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "posts",
        nargs="*",
        help="Optional slug(s), e.g. age_of_weimarica or en/atlas_turns",
    )
    args = parser.parse_args()

    ensure_tools()
    articles = select_articles(discover_articles(), args.posts)
    if not articles:
        print("No articles found.", file=sys.stderr)
        return 1

    stage = Path(tempfile.mkdtemp(prefix=".pdf-stage-", dir=PDF_DIR))
    workdir = Path(tempfile.mkdtemp(prefix=".pdf-work-", dir=PDF_DIR))
    try:
        for index, (source, lang, slug) in enumerate(articles, start=1):
            print(f"[{index}/{len(articles)}] {lang}/{slug}")
            build_pdf(
                source,
                lang,
                slug,
                stage / lang / f"{slug}.pdf",
                workdir,
            )

        # Publish only after every requested PDF compiled successfully.
        if args.posts:
            PDF_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            for source, lang, slug in articles:
                target = PDF_OUTPUT_DIR / lang / f"{slug}.pdf"
                target.parent.mkdir(parents=True, exist_ok=True)
                os.replace(stage / lang / f"{slug}.pdf", target)
        else:
            backup = PDF_OUTPUT_DIR.with_name(".pdf-previous")
            if backup.exists():
                shutil.rmtree(backup)
            if PDF_OUTPUT_DIR.exists():
                PDF_OUTPUT_DIR.rename(backup)
            PDF_OUTPUT_DIR.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(stage), str(PDF_OUTPUT_DIR))
            if backup.exists():
                shutil.rmtree(backup)
    except Exception as exc:
        print(f"PDF build failed: {exc}", file=sys.stderr)
        return 1
    finally:
        if stage.exists():
            shutil.rmtree(stage, ignore_errors=True)
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"Built {len(articles)} PDF(s) in {PDF_OUTPUT_DIR.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
