#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24.0",
# ]
# ///
"""Render specific 1-indexed PDF slide pages on demand to PNG for diagram inspection."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pymupdf


def parse_pages(spec: str, total_pages: int) -> list[int]:
    """Parse specs like '42', '40-43', or '12,15-17' into sorted unique 1-indexed pages."""
    pages: set[int] = set()
    for part in spec.split(","):
        token = part.strip()
        if not token:
            continue
        if "-" in token:
            bounds = token.split("-", 1)
            start, end = int(bounds[0]), int(bounds[1])
            if start > end:
                start, end = end, start
            for p in range(start, end + 1):
                if 1 <= p <= total_pages:
                    pages.add(p)
                else:
                    print(f"[WARN] Page {p} out of range (1..{total_pages}), skipping", file=sys.stderr)
        else:
            p = int(token)
            if 1 <= p <= total_pages:
                pages.add(p)
            else:
                print(f"[WARN] Page {p} out of range (1..{total_pages}), skipping", file=sys.stderr)
    return sorted(pages)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render specific PDF pages to PNG.")
    parser.add_argument("pdf_path", help="Path to the PDF slide deck")
    parser.add_argument("pages", help="Page numbers or ranges, e.g. '42' or '12,15-17'")
    parser.add_argument("--dpi", type=int, default=160, help="Render DPI (default: 160)")
    parser.add_argument("--out-dir", default=".cache/rendered", help="Output directory (default: .cache/rendered)")
    args = parser.parse_args()

    pdf_path = Path(args.pdf_path).resolve()
    if not pdf_path.is_file():
        print(f"[ERROR] PDF not found: {pdf_path}", file=sys.stderr)
        return 1

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_stem = re.sub(r"\s+", "_", pdf_path.stem.strip())

    doc = pymupdf.open(str(pdf_path))
    pages = parse_pages(args.pages, len(doc))
    if not pages:
        print("[ERROR] No valid pages selected.", file=sys.stderr)
        doc.close()
        return 1

    for page_num in pages:
        page = doc[page_num - 1]
        pix = page.get_pixmap(dpi=args.dpi, alpha=False)
        out_path = out_dir / f"{safe_stem}_p{page_num:03d}.png"
        pix.save(str(out_path))
        print(out_path)

    doc.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
