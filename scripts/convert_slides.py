#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24.0",
#   "python-pptx>=1.0.0",
# ]
# ///
"""Convert PDF and PPTX lecture slides into line-indexed Markdown + compact assets."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

# PowerPoint Wingdings / Symbol PUA bullets commonly emitted by PDF extractors.
TOP_LEVEL_BULLETS = {"\uf06e", "\uf0b7", "\uf0d8", "\uf0fc", "\u2022", "\u25cf", "\u25aa", "\u25b6"}
SUB_LEVEL_BULLETS = {"\uf06c", "\uf0a7", "\uf075", "\uf076", "\uf0a8", "\uf06f", "\u25cb", "\u25ab", "\u2013", "\u2043"}
ALL_BULLET_CHARS = TOP_LEVEL_BULLETS | SUB_LEVEL_BULLETS
BULLET_RE = re.compile(r"^([\uf000-\uf8ff\u2022\u25cf\u25cb\u25aa\u25ab\u25b6\u2043\-–•◦▪▫]+)\s*(.*)$")
PURE_SLIDE_NUM_RE = re.compile(r"^\d+(\.\d+)?$")
OMATH_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass
class SlideRecord:
    """Normalized representation of a single extracted slide."""

    number: int
    body_lines: list[str] = field(default_factory=list)
    notes: str = ""
    image_asset_rel: str | None = None
    has_raster_image: bool = False
    preview: str = ""
    start_line: int = 0
    end_line: int = 0

    def tags(self) -> list[str]:
        """Return compact index tags for INDEX.md."""
        result: list[str] = []
        if self.image_asset_rel:
            result.append("[IMAGE-ASSET]")
        elif self.has_raster_image:
            result.append("[IMG]")
        if self.notes:
            result.append("[NOTES]")
        return result


def safe_stem(stem: str) -> str:
    """Normalize a deck filename stem for filesystem paths."""
    return re.sub(r"\s+", "_", stem.strip())


def normalize_bullet_line(line: str) -> str:
    """Convert Wingdings/PUA bullet prefixes into standard Markdown bullets."""
    stripped = line.strip()
    if not stripped:
        return ""
    first_char = stripped[0]
    if first_char in TOP_LEVEL_BULLETS:
        rest = stripped[1:].strip()
        return f"- {rest}" if rest else ""
    if first_char in SUB_LEVEL_BULLETS:
        rest = stripped[1:].strip()
        return f"  - {rest}" if rest else ""
    # Fallback for any other PUA glyph used as a bullet.
    if "\uf000" <= first_char <= "\uf8ff":
        rest = stripped[1:].strip()
        return f"- {rest}" if rest else ""
    return stripped


def normalize_for_boilerplate(line: str) -> str:
    """Collapse digit runs to '#' so page-numbered headers/footers match across slides."""
    return re.sub(r"\d+", "#", line.strip()).rstrip(".,")


def is_boilerplate_candidate(raw_line: str) -> bool:
    """Guard against stripping legitimate short repeated titles."""
    s = raw_line.strip()
    if PURE_SLIDE_NUM_RE.match(s):
        return True
    lower = s.lower()
    if any(tok in lower for tok in ("©", "copyright", "edition", "http://", "https://")):
        return True
    return len(s) >= 20


def detect_boilerplate(pages_lines: list[list[str]]) -> set[str]:
    """Find repetitive header/footer templates across a deck."""
    total = len(pages_lines)
    if total < 3:
        return set()
    threshold = max(3, int(0.35 * total))
    counts: Counter[str] = Counter()
    examples: dict[str, str] = {}
    for lines in pages_lines:
        non_empty = [l.strip() for l in lines if l.strip()]
        if not non_empty:
            continue
        edge_lines = set()
        for l in non_empty[:4] + non_empty[-3:]:
            edge_lines.add(l)
        seen_norms: set[str] = set()
        for raw in edge_lines:
            if not is_boilerplate_candidate(raw):
                continue
            norm = normalize_for_boilerplate(raw)
            if norm and norm not in seen_norms:
                seen_norms.add(norm)
                counts[norm] += 1
                examples.setdefault(norm, raw)
    return {norm for norm, cnt in counts.items() if cnt >= threshold}


def make_preview(lines: list[str], is_image_asset: bool) -> str:
    """Generate a concise single-line preview for INDEX.md."""
    for line in lines:
        cleaned = re.sub(r"^(\s*-\s*|\*+|#+)\s*", "", line).strip()
        cleaned = cleaned.replace("|", "/")
        if cleaned:
            return (cleaned[:57] + "...") if len(cleaned) > 60 else cleaned
    return "*(Image slide)*" if is_image_asset else "*(Empty slide)*"


def extract_pptx_notes(pptx_path: Path) -> list[str]:
    """Extract cleaned speaker notes per slide from a .pptx file."""
    prs = Presentation(str(pptx_path))
    notes: list[str] = []
    for slide in prs.slides:
        text = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            raw = slide.notes_slide.notes_text_frame.text.strip()
            lines = [l.strip() for l in raw.splitlines() if l.strip() and not PURE_SLIDE_NUM_RE.match(l.strip())]
            text = "\n".join(lines).strip()
        notes.append(text)
    return notes


def extract_omath_text(element) -> list[str]:
    """Extract Office Math (m:oMath) text runs from an XML element."""
    formulas: list[str] = []
    for omath in element.iter(f"{{{OMATH_NS}}}oMath"):
        parts = [t.text for t in omath.iter(f"{{{OMATH_NS}}}t") if t.text]
        joined = "".join(parts).strip()
        if joined:
            formulas.append(joined)
    return formulas


def extract_pptx_shape_lines(shape, lines: list[str], has_image_flag: list[bool]) -> None:
    """Recursively extract text, tables, formulas, and image markers from a PPTX shape."""
    if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
        for child in shape.shapes:
            extract_pptx_shape_lines(child, lines, has_image_flag)
        return

    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        has_image_flag[0] = True
        return

    if shape.has_table:
        rows = []
        for row in shape.table.rows:
            cells = [re.sub(r"\s+", " ", cell.text.strip()).replace("|", "\\|") for cell in row.cells]
            rows.append(cells)
        if rows:
            col_count = max(len(r) for r in rows)
            padded = [r + [""] * (col_count - len(r)) for r in rows]
            lines.append("| " + " | ".join(padded[0]) + " |")
            lines.append("| " + " | ".join(["---"] * col_count) + " |")
            for r in padded[1:]:
                lines.append("| " + " | ".join(r) + " |")
        return

    if shape.has_text_frame:
        for para in shape.text_frame.paragraphs:
            text = para.text.strip()
            formulas = extract_omath_text(para._p)
            if formulas and not text:
                text = " ".join(f"`{f}`" for f in formulas)
            elif formulas and text:
                for f in formulas:
                    if f not in text:
                        text = f"{text} `{f}`"
            if not text:
                continue
            indent = "  " * min(para.level or 0, 4)
            cleaned = normalize_bullet_line(text)
            if cleaned.startswith("- ") or cleaned.startswith("  - "):
                lines.append(f"{indent}{cleaned.lstrip()}")
            else:
                lines.append(f"{indent}- {cleaned}" if (para.level or 0) > 0 else cleaned)


def convert_pdf_deck(
    pdf_path: Path,
    assets_root: Path,
    dpi: int,
    jpeg_quality: int,
    text_threshold: int,
    export_images: bool,
    pptx_notes_path: Path | None = None,
) -> tuple[list[SlideRecord], list[str]]:
    """Extract slides from a PDF deck and optionally merge PPTX speaker notes."""
    doc = pymupdf.open(str(pdf_path))
    raw_pages_lines: list[list[str]] = []
    for page in doc:
        text = page.get_text("text") or ""
        raw_pages_lines.append([l for l in text.splitlines() if l.strip()])

    boilerplate = detect_boilerplate(raw_pages_lines)
    stem_dir = safe_stem(pdf_path.stem)
    deck_assets_dir = assets_root / stem_dir

    notes_list: list[str] = []
    extra_warnings: list[str] = []
    trailing_notes: list[str] = []
    if pptx_notes_path is not None:
        notes_list = extract_pptx_notes(pptx_notes_path)
        if len(notes_list) != len(doc):
            extra_warnings.append(
                f"Slide count mismatch for {pdf_path.name} ({len(doc)} PDF pages) vs "
                f"{pptx_notes_path.name} ({len(notes_list)} PPTX slides); appending notes at bottom."
            )
            for idx, note in enumerate(notes_list, 1):
                if note:
                    trailing_notes.append(f"- **PPTX Slide {idx}:** {note}")
            notes_list = []

    records: list[SlideRecord] = []
    for idx, page in enumerate(doc):
        slide_num = idx + 1
        cleaned_lines: list[str] = []
        for raw_line in raw_pages_lines[idx]:
            if normalize_for_boilerplate(raw_line) in boilerplate:
                continue
            norm = normalize_bullet_line(raw_line)
            if norm:
                cleaned_lines.append(norm)

        body_chars = sum(len(re.sub(r"\s+", "", l)) for l in cleaned_lines)
        num_images = len(page.get_images(full=False))
        num_drawings = len(page.get_drawings())
        has_visuals = num_images > 0 or num_drawings > 10

        image_rel: str | None = None
        if body_chars < text_threshold and has_visuals:
            if export_images:
                deck_assets_dir.mkdir(parents=True, exist_ok=True)
                img_name = f"slide_{slide_num:03d}.jpg"
                out_img = deck_assets_dir / img_name
                pix = page.get_pixmap(dpi=dpi, alpha=False)
                pix.save(str(out_img), output="jpeg", jpg_quality=jpeg_quality)
                image_rel = f"assets/{stem_dir}/{img_name}"

        note = notes_list[idx] if idx < len(notes_list) else ""
        rec = SlideRecord(
            number=slide_num,
            body_lines=cleaned_lines,
            notes=note,
            image_asset_rel=image_rel,
            has_raster_image=(num_images > 0),
            preview=make_preview(cleaned_lines, is_image_asset=(image_rel is not None)),
        )
        records.append(rec)

    doc.close()
    return records, extra_warnings + trailing_notes


def convert_pptx_deck(pptx_path: Path) -> list[SlideRecord]:
    """Extract slides directly from a .pptx file when no PDF companion exists."""
    prs = Presentation(str(pptx_path))
    notes = extract_pptx_notes(pptx_path)
    records: list[SlideRecord] = []
    for idx, slide in enumerate(prs.slides):
        slide_num = idx + 1
        lines: list[str] = []
        has_img = [False]
        for shape in slide.shapes:
            extract_pptx_shape_lines(shape, lines, has_img)
        note = notes[idx] if idx < len(notes) else ""
        records.append(
            SlideRecord(
                number=slide_num,
                body_lines=lines,
                notes=note,
                has_raster_image=has_img[0],
                preview=make_preview(lines, is_image_asset=False),
            )
        )
    return records


def write_deck_markdown(
    out_md: Path,
    deck_title: str,
    source_desc: str,
    records: list[SlideRecord],
    trailing_notes: list[str] | None = None,
) -> None:
    """Assemble deck Markdown while tracking exact 1-indexed Start/End lines per slide."""
    lines: list[str] = [
        f"# {deck_title}",
        "",
        f"> Source: `{source_desc}` | Slides: {len(records)}",
        "",
    ]

    for rec in records:
        start_line = len(lines) + 1
        lines.append(f"## [Slide {rec.number}]")
        lines.append("")

        if rec.image_asset_rel:
            img_file = Path(rec.image_asset_rel).name
            lines.append(
                f"> [!IMAGE-SLIDE] Image-heavy/low-text slide. Inspect: [{img_file}]({rec.image_asset_rel})"
            )
            lines.append("")
        elif rec.has_raster_image:
            lines.append("<!-- contains embedded diagram/image -->")
            lines.append("")

        if rec.body_lines:
            lines.extend(rec.body_lines)
        elif not rec.image_asset_rel:
            lines.append("*(No extractable text)*")

        if rec.notes:
            lines.append("")
            for n_idx, n_line in enumerate(rec.notes.splitlines()):
                prefix = "> **Speaker Notes (from .pptx):** " if n_idx == 0 else "> "
                lines.append(f"{prefix}{n_line}")

        lines.append("")
        rec.start_line = start_line
        rec.end_line = len(lines)

    if trailing_notes:
        lines.append("---")
        lines.append("")
        lines.append("## Unmatched PPTX Speaker Notes")
        lines.append("")
        lines.extend(trailing_notes)
        lines.append("")

    out_md.write_text("\n".join(lines), encoding="utf-8")


def write_course_index(
    index_path: Path,
    course_name: str,
    deck_entries: list[tuple[str, str, list[SlideRecord]]],
) -> None:
    """Write <course>/slides_md/INDEX.md with summary and exact line-range tables."""
    lines: list[str] = [
        f"# {course_name} — Slide Index",
        "",
        "Use the `Lines` column with `read_file(StartLine=..., EndLine=...)` to load only 15–30 slides at a time.",
        "",
        "## Decks Summary",
        "",
        "| Deck | Markdown File | Slides | Image Assets | Speaker Notes |",
        "| :--- | :--- | ---: | ---: | ---: |",
    ]

    for deck_name, md_name, recs in deck_entries:
        img_assets = sum(1 for r in recs if r.image_asset_rel)
        notes_cnt = sum(1 for r in recs if r.notes)
        lines.append(f"| {deck_name} | [{md_name}]({md_name}) | {len(recs)} | {img_assets} | {notes_cnt} |")

    lines.append("")
    lines.append("> **Tags:** `[IMAGE-ASSET]` = low-text diagram JPEG exported to `assets/` · "
                 "`[IMG]` = text slide with embedded image · `[NOTES]` = merged `.pptx` speaker notes")
    lines.append("")

    for deck_name, md_name, recs in deck_entries:
        lines.append(f"## {deck_name} (`{md_name}`)")
        lines.append("")
        lines.append("| Slide | Lines | Heading / Preview | Tags |")
        lines.append("| ---: | :--- | :--- | :--- |")
        for rec in recs:
            tags_str = " ".join(rec.tags())
            lines.append(f"| {rec.number} | L{rec.start_line}-L{rec.end_line} | {rec.preview} | {tags_str} |")
        lines.append("")

    index_path.write_text("\n".join(lines), encoding="utf-8")


def process_course(
    course_dir: Path,
    dpi: int,
    jpeg_quality: int,
    text_threshold: int,
    export_images: bool,
) -> int:
    """Convert all decks inside <course_dir>/raw_slides/ into <course_dir>/slides_md/."""
    raw_dir = course_dir / "raw_slides"
    if not raw_dir.is_dir():
        print(f"[ERROR] Missing raw_slides directory: {raw_dir}", file=sys.stderr)
        return 1

    slides_md_dir = course_dir / "slides_md"
    slides_md_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = slides_md_dir / "assets"

    grouped: dict[str, dict[str, Path]] = {}
    for p in sorted(raw_dir.iterdir()):
        if not p.is_file() or p.name.startswith("~$") or p.name.startswith("."):
            continue
        ext = p.suffix.lower()
        if ext in {".pdf", ".pptx", ".ppt"}:
            grouped.setdefault(p.stem, {})[ext] = p

    if not grouped:
        print(f"[WARN] No .pdf/.pptx/.ppt files found in {raw_dir}")
        return 0

    deck_entries: list[tuple[str, str, list[SlideRecord]]] = []

    for stem, variants in grouped.items():
        s_stem = safe_stem(stem)
        out_md = slides_md_dir / f"{s_stem}.md"

        if ".pdf" in variants:
            pdf_path = variants[".pdf"]
            pptx_companion = variants.get(".pptx")
            if ".ppt" in variants and pptx_companion is None:
                print(f"[INFO] {variants['.ppt'].name}: using PDF companion {pdf_path.name}")
            records, notes_info = convert_pdf_deck(
                pdf_path=pdf_path,
                assets_root=assets_dir,
                dpi=dpi,
                jpeg_quality=jpeg_quality,
                text_threshold=text_threshold,
                export_images=export_images,
                pptx_notes_path=pptx_companion,
            )
            trailing = [n for n in notes_info if n.startswith("- **PPTX Slide")]
            for w in notes_info:
                if not w.startswith("- **PPTX Slide"):
                    print(f"[WARN] {w}")
            source_desc = pdf_path.name + (f" + {pptx_companion.name} (notes)" if pptx_companion else "")
            write_deck_markdown(out_md, stem, source_desc, records, trailing or None)
            deck_entries.append((stem, out_md.name, records))
            print(
                f"[OK] {pdf_path.name} -> {out_md.name} "
                f"({len(records)} slides, "
                f"{sum(1 for r in records if r.image_asset_rel)} image-assets, "
                f"{sum(1 for r in records if r.notes)} notes)"
            )
        elif ".pptx" in variants:
            pptx_path = variants[".pptx"]
            records = convert_pptx_deck(pptx_path)
            write_deck_markdown(out_md, stem, pptx_path.name, records)
            deck_entries.append((stem, out_md.name, records))
            print(
                f"[OK] {pptx_path.name} -> {out_md.name} "
                f"({len(records)} slides, {sum(1 for r in records if r.notes)} notes)"
            )
        elif ".ppt" in variants:
            ppt_path = variants[".ppt"]
            print(
                f"[WARN] Legacy .ppt cannot be parsed directly: {ppt_path.name}. "
                f"Convert first with:\n"
                f"  soffice --headless --convert-to pdf \"{ppt_path}\" --outdir \"{raw_dir}\""
            )

    if deck_entries:
        index_path = slides_md_dir / "INDEX.md"
        write_course_index(index_path, course_dir.name, deck_entries)
        print(f"[OK] Wrote index: {index_path}")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert PDF/PPTX course slides into line-indexed Markdown and compact assets."
    )
    parser.add_argument("course", nargs="?", help="Course folder path (e.g., Operating-System)")
    parser.add_argument("--all", action="store_true", help="Convert all course folders containing raw_slides/")
    parser.add_argument("--dpi", type=int, default=140, help="DPI for exported [IMAGE-ASSET] JPEGs (default: 140)")
    parser.add_argument("--jpeg-quality", type=int, default=82, help="JPEG quality 1-100 (default: 82)")
    parser.add_argument(
        "--text-threshold",
        type=int,
        default=30,
        help="Minimum non-whitespace chars before exporting visual slide as JPEG (default: 30)",
    )
    parser.add_argument("--no-export-images", action="store_true", help="Skip JPEG export for low-text visual slides")
    args = parser.parse_args()

    if not args.all and not args.course:
        parser.error("Provide a <course> directory or pass --all")

    targets: list[Path] = []
    if args.all:
        cwd = Path.cwd()
        targets = sorted(p for p in cwd.iterdir() if p.is_dir() and (p / "raw_slides").is_dir())
        if not targets:
            print("[WARN] No course directories with raw_slides/ found in current directory.")
            return 0
    else:
        targets = [Path(args.course).resolve()]

    rc = 0
    for target in targets:
        rc |= process_course(
            course_dir=target,
            dpi=args.dpi,
            jpeg_quality=args.jpeg_quality,
            text_threshold=args.text_threshold,
            export_images=not args.no_export_images,
        )
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
