# Finals-Review

A lightweight, Git-backed finals study vault designed for seamless handoff between **Arch Linux (home)** and **macOS (school)** without blowing up agent context windows on massive lecture slide decks.

---

## Repository Layout

```text
Finals-Review/
├── AGENTS.md                        # Auto-loaded Antigravity rules (both Arch & Mac)
├── .agents/skills/                  # Reusable runbooks (exam-review-session, ingest-slides)
├── scripts/
│   ├── convert_slides.py            # PDF/PPTX -> indexed Markdown + compact image assets
│   └── render_slide.py              # On-demand single-page PDF -> PNG renderer
└── <Course>/
    ├── raw_slides/                  # .gitignored: heavy PDFs / PPTXs stay local
    ├── slides_md/                   # Git-tracked: lightweight Markdown, INDEX.md, assets/
    └── study/
        ├── PROGRESS.md              # Chapter roadmap + exact "Resume Checkpoint"
        ├── MISTAKES.md              # Logged traps & warmup blitz pool
        └── CHEATSHEET.md            # Condensed exam formulas & rules
```

**Why this works:**
- **Git stays fast:** Giant PDFs/PPTXs in `raw_slides/` are `.gitignored`; only compact Markdown, `INDEX.md`, study logs, and low-text diagram JPEGs are synced.
- **Context stays lean:** The agent reads `INDEX.md` first and loads only 15–30 slides per turn via exact line ranges instead of swallowing 100+ raw PDF pages.
- **Zero amnesia across machines:** All study progress, mistakes, and resume pointers live in `study/`, not local chat history.

---

## First-Time Setup on macOS (School)

1. Install [`uv`](https://docs.astral.sh/uv/) if not already installed:
   ```bash
   brew install uv
   ```
2. Clone this repository and open `/path/to/Finals-Review` as a **Project** in Antigravity (so `AGENTS.md` and `.agents/skills/` load automatically):
   ```bash
   git clone https://github.com/oraoraoraaa/Finals-Review.git
   ```
3. *(Optional)* Sync `raw_slides/` between Arch and Mac with Syncthing or cloud drive if you want on-demand high-res single-page rendering (`render_slide.py`) on Mac too. Even without `raw_slides/`, all text slides, speaker notes, and `[IMAGE-ASSET]` JPEGs in `slides_md/` work offline out of the box.

---

## Daily Arch ↔ Mac Workflow

1. **Before studying (either machine):**
   ```bash
   git pull
   ```
   Open a fresh Antigravity chat in `Finals-Review` and say:
   > `Resume Operating-System`
   *(Keep one chat per chapter/topic; never drag one mega-thread across the whole semester.)*
2. **After studying / before switching machines:**
   Say:
   > `checkpoint`
   The agent updates `PROGRESS.md`, `MISTAKES.md`, and `CHEATSHEET.md`. Then push:
   ```bash
   git add -A && git commit -m "study(OS): chapter X checkpoint" && git push
   ```

---

## Adding New Courses or Slide Decks

1. Create `<Course>/raw_slides/` and copy your `.pdf` and/or `.pptx` decks there.
   - If a `.pdf` and `.pptx` share the same filename stem, the converter uses `.pdf` for layout/diagrams and merges speaker notes from `.pptx`.
2. Run the converter (`uv` resolves `pymupdf` and `python-pptx` automatically via PEP 723 metadata):
   ```bash
   uv run scripts/convert_slides.py <Course>
   ```
   Or convert all courses at once:
   ```bash
   uv run scripts/convert_slides.py --all
   ```
3. Ask the agent to initialize `<Course>/study/{PROGRESS.md,MISTAKES.md,CHEATSHEET.md}` from `<Course>/slides_md/INDEX.md`.

---

## Inspecting Specific Diagram Slides On-Demand

When `raw_slides/` is present locally and you or the agent need a crisp PNG of specific slides (e.g., page 42 or pages 40–43):

```bash
uv run scripts/render_slide.py Operating-System/raw_slides/复习1-7章.pdf 42
uv run scripts/render_slide.py Operating-System/raw_slides/复习1-7章.pdf 40-43 --dpi 180
```

Rendered PNGs are written to `.cache/rendered/` (`.gitignored`).
