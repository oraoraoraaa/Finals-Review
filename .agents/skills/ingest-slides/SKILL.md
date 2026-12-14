---
name: ingest-slides
description: >-
  Runbook for adding a new course or converting PDF and PPTX lecture/review
  slides into indexed Markdown and compact image assets. Use when the user
  adds new slide decks or wants to set up a new course for finals review.
---

# Slide Ingestion Runbook

Use this workflow whenever new PDF/PPTX slides are added or a new `<Course>` is initialized.

## 1. Prepare Course Directories

Create the standard layout under the repository root:

```text
<Course>/
├── raw_slides/   # .gitignored: put .pdf and/or .pptx here
├── slides_md/    # Git-tracked: generated Markdown, INDEX.md, and assets/
└── study/        # Git-tracked: PROGRESS.md, MISTAKES.md, CHEATSHEET.md
```

- If both `<name>.pdf` and `<name>.pptx` exist with the exact same stem in `raw_slides/`, `convert_slides.py` extracts slide text/diagrams from `.pdf` and automatically merges speaker notes from `.pptx`.
- If only `<name>.pptx` exists, it parses shapes, tables, Office Math XML (`m:oMath`), and speaker notes directly.
- Legacy `.ppt` files without a `.pdf`/`.pptx` companion cannot be parsed by `python-pptx`; convert them first with LibreOffice (`soffice --headless --convert-to pdf <file>.ppt`).

## 2. Run the Converter

From the repository root:

```bash
uv run scripts/convert_slides.py <Course>
```

Or convert every course directory containing `raw_slides/`:

```bash
uv run scripts/convert_slides.py --all
```

Useful flags:
- `--dpi 140` / `--jpeg-quality 82` — tune size vs readability of exported `[IMAGE-ASSET]` JPEGs.
- `--text-threshold 30` — minimum non-whitespace body characters before an image-bearing slide is exported as a JPEG asset.
- `--no-export-images` — skip JPEG export if you only want text Markdown.

## 3. Verify Output & Size

1. Read `<Course>/slides_md/INDEX.md` to verify slide counts, exact `L<start>-L<end>` line ranges, `[IMAGE-ASSET]` entries, and `[NOTES]` speaker-note merges.
2. Check total `slides_md/` size (`du -sh <Course>/slides_md`) to confirm assets stay lightweight for Git.
3. Spot-check one or two sections in `<Course>/slides_md/*.md` for clean UTF-8 Chinese/English text and normalized bullets.

## 4. Initialize Study Files

If `<Course>/study/` does not yet have `PROGRESS.md`, `MISTAKES.md`, and `CHEATSHEET.md`, create them using `<Course>/slides_md/INDEX.md` so the chapter roadmap maps directly to actual deck names, slide numbers, and line ranges.
