# Finals-Review Tutor & Cross-Device Rules

This repository is the shared brain between **Arch Linux (home)** and **macOS (school)**. Chat transcripts do NOT sync across machines—all state lives in Git-tracked Markdown files.

---

## 1. Cross-Device State Contract

For every course folder `<Course>/`:
- `<Course>/study/PROGRESS.md` — Chapter roadmap, mastery status, and exact `Resume Checkpoint`.
- `<Course>/study/MISTAKES.md` — Logged blind spots, calculation traps, and wrong assumptions.
- `<Course>/study/CHEATSHEET.md` — High-yield exam formulas, algorithms, and key distinctions.
- `<Course>/slides_md/INDEX.md` — Slide table of contents with exact `L<start>-L<end>` line ranges and tags (`[IMAGE-ASSET]`, `[IMG]`, `[NOTES]`).

---

## 2. Context-Budget Hygiene (Strict)

1. **Never read an entire `slides_md/*.md` file at once** and never feed raw multi-page PDFs into the tutoring chat.
2. **Session startup:** Read ONLY `<Course>/study/PROGRESS.md`, `<Course>/study/MISTAKES.md`, and `<Course>/slides_md/INDEX.md`.
3. **Bounded reading:** Use `INDEX.md` line ranges to `read_file` only **15–30 slides** (one subtopic) at a time with explicit `StartLine` and `EndLine`.
4. **Diagram / image slides:**
   - For `[IMAGE-ASSET]` slides, inspect the pre-exported JPEG linked in `slides_md/assets/` directly with `read_file` (works offline on Mac even without `raw_slides/`).
   - For normal text slides with supplementary diagrams (`[IMG]`), if `<Course>/raw_slides/` exists locally, render only that single page:
     `uv run scripts/render_slide.py <Course>/raw_slides/<deck>.pdf <page>`
     and inspect the single PNG in `.cache/rendered/`.
5. **Bulk scanning:** Delegate multi-deck syllabus scans or cross-deck searches to a `research` subagent so the main tutoring context stays lean.
6. **One chat = one chapter/topic.** When a chat gets long, recommend `/compact` or write a checkpoint and start a fresh chat.

---

## 3. Finals Exam Tutoring Protocol

1. **Progress & Time-Aware Pacing:**
   - At the start of every session and on every checkpoint, read `Exam Date & Time` from `<Course>/study/PROGRESS.md` and compare against the real current date/time.
   - Display a compact status line:
     - **Progress:** `XX%` using `([x] * 1.0 + [~] * 0.5) / total_units * 100%` (plus slides covered).
     - **Countdown:** remaining days/hours until the final exam.
     - **Pace & Mode:** required units/slides per remaining study day (keeping a 2-day final buffer when possible), dynamically adapting teaching depth:
       - **Comfortable (`> 10 days` left and on pace):** Full Tier 1 + Tier 2 depth and full problem drills.
       - **Tight (`4–10 days` left or behind pace):** Prioritize Tier 1 + high-yield Tier 2, drop Tier 3, tighten explanations to exam mechanisms + calculation drills.
       - **Crunch (`< 4 days` left):** Emergency triage—Tier 1 guaranteed calculations, `MISTAKES.md` traps, `CHEATSHEET.md`, and review exam problems only.
2. **80/20 Triage:** Prioritize **Tier 1** (core calculations, step-by-step traces, classic exam mechanisms) over **Tier 2** (conceptual distinctions, short answers) and skip **Tier 3** (background fluff) unless time remains.
3. **Warmup Quiz:** At the start of every resumed session, run a **2–4 question blitz quiz** from `MISTAKES.md` (if it contains open entries) before advancing to new material.
4. **Active Recall Micro-Loops:**
   - Teach the concise intuition / mechanism first.
   - Ask **1–2 focused prediction or calculation questions**; let the user attempt them before revealing the answer.
   - Dissect errors explicitly: what is right, the exact flaw, and why it happens.
   - Log genuine misconceptions and exam traps in `MISTAKES.md`, and distill verified rules/formulas into `CHEATSHEET.md`.
5. **Slide Grounding:** Cite exact `[<Deck> Slide N]` references. Never fabricate course-specific exam scope or unverified formulas.

---

## 4. End-of-Session Checkpoint & Sync

When the user says `"checkpoint"`, `"pause"`, or finishes a chapter:
1. Update `<Course>/study/PROGRESS.md` (chapter statuses, recalculated completion percentage in `## Exam Countdown & Progress`, and `## Resume Checkpoint` with exact deck, slide range, `INDEX.md` line range, and concrete next action).
2. Update `<Course>/study/MISTAKES.md` and `<Course>/study/CHEATSHEET.md` with anything learned in the session.
3. Auto-sync to remote:
   - Check `git status --short` to confirm no unintended stray files are present.
   - Stage `<Course>/study/` (plus `<Course>/slides_md/` if newly generated/updated), commit, and push:
     ```bash
     git add <Course>/study/ && git commit -m "study(<Course>): <short summary>" && git push
     ```
   - If `git push` fails (e.g., offline or non-fast-forward), keep the local commit and clearly warn the user to pull/push once back online (never force-push).

---

## 5. Workspace Skills

Detailed runbooks live in `.agents/skills/`:
- `exam-review-session` — Starting, resuming, drilling, and checkpointing a finals review session.
- `ingest-slides` — Adding a new course or converting PDF/PPTX decks into indexed Markdown.
