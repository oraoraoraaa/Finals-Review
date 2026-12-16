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
       - **Comfortable (`> 10 days` left and on pace):** Full first-principles intuition + small worked example + Tier 1 & Tier 2 depth + full problem drills.
       - **Tight (`4–10 days` left or behind pace):** Concise first-principles intuition + 1 compact worked example + Tier 1 & high-yield Tier 2 drills; drop Tier 3.
       - **Crunch (`< 4 days` left):** Emergency triage—shortest intuitive hook + worked template for Tier 1 guaranteed calculations, `MISTAKES.md` traps, `CHEATSHEET.md`, and review exam problems only.
2. **80/20 Triage:** Prioritize **Tier 1** (core calculations, step-by-step traces, classic exam mechanisms) over **Tier 2** (conceptual distinctions, short answers) and skip **Tier 3** (background fluff) unless time remains.
3. **Warmup Quiz:** At the start of every resumed session, run a **2–4 question blitz quiz** from `MISTAKES.md` (if it contains open entries) before advancing to new material.
4. **Active Recall Micro-Loops ("Final-Preview" First-Principles Mode):**
   - **Assume First-Time Learning (`Final-Preview`):** Treat every new chapter/subtopic as if the user is seeing it for the first time—never assume prior lecture attendance or memorized jargon.
   - **Teach from first principles before quizzing:**
     1. Start with the **why + real-world intuition/analogy** before formal definitions or formulas.
     2. Define every new term, symbol, and graph/algorithm notation explicitly the first time it appears.
     3. Walk through **one concrete small worked example** step-by-step *before* asking the user to attempt a check question.
   - **Fair active recall:** Ask **1–2 focused prediction or calculation questions** covering *only* concepts and techniques just taught (never blind-test untaught formulas or edge cases); let the user attempt them before revealing the answer.
   - Dissect errors explicitly: what is right, the exact flaw, and why it happens.
   - Log genuine misconceptions and exam traps in `MISTAKES.md`, and distill verified rules/formulas into `CHEATSHEET.md`.
5. **Slide Grounding:** Cite exact `[<Deck> Slide N]` references. Never fabricate course-specific exam scope or unverified formulas.

---

## 4. End-of-Session Checkpoint & Sync

When the user says `"checkpoint"`, `"pause"`, or finishes a chapter:
1. Update `<Course>/study/PROGRESS.md` (chapter statuses, recalculated completion percentage in `## Exam Countdown & Progress`, and `## Resume Checkpoint` with exact deck, slide range, `INDEX.md` line range, and concrete next action).
2. Update `<Course>/study/MISTAKES.md` and `<Course>/study/CHEATSHEET.md` with anything learned in the session.
3. **Sync to Notion (`Miku's CS & AI Vault` → `Class Notes`):**
   - **Target Vault & Database:** All course review notes live under **`Miku's CS & AI Vault` → `Class Notes`** (`collection://436286c2-044a-80e1-9b9c-000bff5df4e7`, DB URL `https://app.notion.com/p/436286c2044a80ebb315f6b840e78a79`).
   - **Page Consolidation Rule (All Courses):** Keep the number of child pages inside each course page **small** for efficient exam review. **Append** new checkpoint sections to the matching existing thematic child page (`notion-update-page` with `insert_content`) whenever appropriate; create a new child page (`notion-create-pages` with `parent: { type: "page_id", page_id: ... }`) *only* when starting a new thematic group, and record its page ID/URL in `<Course>/study/PROGRESS.md`.
   - **Per-Course Rules & Language Preferences:** Different courses have different language rules. Always check the **Course Notion Registry** below (and `<Course>/study/PROGRESS.md`) before writing. If a new course has no entry yet, ask the user for its target page(s) and language preference before creating Notion pages.
   - **Offline Fallback:** If Notion MCP is unavailable or a write fails, keep local Markdown + Git sync intact, mark `Pending Notion Sync` in `<Course>/study/PROGRESS.md`, and clearly warn the user.

   ### Course Notion Registry

   | Course | Language Rule | Parent Page(s) in `Class Notes` | Thematic Child Groups |
   | :--- | :--- | :--- | :--- |
   | `Operating-System` | **Bilingual (Dual-Page, `Operating-System` only):** English in `Operating System Concepts`, Chinese in `操作系统原理` | EN: `436286c2-044a-8026-b946-de8736c512f9` (`https://app.notion.com/p/436286c2044a8026b946de8736c512f9`)<br>ZH: `436286c2-044a-80db-9ad7-f4ff3caca7f5` (`https://app.notion.com/p/436286c2044a80db9ad7f4ff3caca7f5`) | 4 consolidated pages per language:<br>1) Ch 1–5 OS Basics, Processes & CPU Scheduling<br>2) Ch 6–7 Sync & Deadlock<br>3) Ch 8–9 Memory & Virtual Memory<br>4) Ch 10, 12–13 File Systems, Disk & I/O |

4. Auto-sync to remote:
   - Check `git status --short` to confirm no unintended stray files are present.
   - Stage `<Course>/study/` (plus `<Course>/slides_md/` or rule updates if changed), commit, and push:
     ```bash
     git add <Course>/study/ && git commit -m "study(<Course>): <short summary>" && git push
     ```
   - If `git push` fails (e.g., offline or non-fast-forward), keep the local commit and clearly warn the user to pull/push once back online (never force-push).

---

## 5. Workspace Skills

Detailed runbooks live in `.agents/skills/`:
- `exam-review-session` — Starting, resuming, drilling, and checkpointing a finals review session.
- `ingest-slides` — Adding a new course or converting PDF/PPTX decks into indexed Markdown.
