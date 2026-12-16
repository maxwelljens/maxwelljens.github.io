# Article PDF pipeline (Pandoc + Typst)

This directory is a self-contained, optional publishing pipeline. It reads
article Markdown from `content/posts/` and writes A4 PDFs to
`static/pdf/<lang>/<slug>.pdf` for Hugo to serve and link from the article rail
(above the table of contents, opening in a new tab).

Nothing in the normal Hugo site build (`just build`) depends on this folder.
Deleting or breaking `pdf/` leaves the website intact; its optional PDF links
simply disappear when the generated PDFs are removed from `static/pdf/`.

## Requirements

- Python 3 with PyYAML (`yaml`) and preferably Pillow (`PIL`) for downscaling
  and re-encoding images. Without Pillow, images are embedded unchanged.
- Pandoc >= 3.1
- Typst

Fonts (Instrument Sans, Instrument Serif, JetBrains Mono; SIL OFL) live in
`pdf/fonts/` so the pipeline does not depend on fonts installed on the system.

## Usage

```sh
just pdfs                         # rebuild every article PDF
python3 pdf/build.py age_of_weimarica
python3 pdf/build.py en/atlas_turns pl/atlas_turns
```

The script stages all outputs in a temporary directory and only replaces
`static/pdf/` after every PDF compiles successfully. Run `just build`
afterwards so Hugo copies new PDFs into `docs/` and validates the site.

## Layout

```text
pdf/
  build.py                  driver: content preprocessing, Pandoc, Typst, publish
  article.typ               Pandoc Typst template (A4 styling, helpers)
  filters/shortcodes.lua    turns Hugo shortcode divs into Typst helper calls
  fonts/                    bundled OFL font files for Typst
  README.md
```

## Content support

- YAML front matter: `title`, `description`, `date`, `tags`, `cover.image`
- Shortcodes: `figure`, `callout`, `youtube`
- Markdown: headings, lists, tables, blockquotes, footnotes, code blocks,
  links, images
- Root-relative images resolve against `static/`; mismatched/misnamed image
  formats and oversized images are normalised into the temporary work dir
- Root-relative article links are made absolute in the PDF

If a new shortcode is added to site content, extend `expand_shortcodes` in
`build.py` and `Div` handling in `filters/shortcodes.lua`, plus a helper in
`article.typ`.
