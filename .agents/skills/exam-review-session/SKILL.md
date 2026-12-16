---
name: exam-review-session
description: >-
  Runbook for starting, resuming, drilling, and checkpointing a finals exam
  review session for any course in Finals-Review. Use when the user asks to
  review, study, resume, quiz, or checkpoint a course for finals.
---

# Exam Review Session Runbook

Follow this procedure whenever the user starts, resumes, or checkpoints a finals study session.

## 1. Open or Resume a Session (Minimal Context Load)

1. Identify the target `<Course>` folder (e.g., `Operating-System`).
2. Read ONLY these three files first:
   - `<Course>/study/PROGRESS.md`
   - `<Course>/study/MISTAKES.md`
   - `<Course>/slides_md/INDEX.md`
3. Check `## Exam Countdown & Progress` and `## Resume Checkpoint` in `PROGRESS.md`. Compare `Exam Date & Time` against the real current date/time, and display a compact status line before teaching:
   - **Progress:** `XX%` (`([x] * 1.0 + [~] * 0.5) / total_units * 100%`, plus slides covered)
   - **Countdown:** remaining days/hours until the final exam
   - **Pace & Mode:** required units/slides per remaining study day (keeping a 2-day final buffer when possible) and active mode (`Comfortable` >10d, `Tight` 4–10d or behind pace, `Crunch` <4d).
   Adjust explanation depth and problem selection to match the active mode.

## 2. Warmup Blitz (If `MISTAKES.md` Has Unmastered Entries)

1. Pick 2–4 active (unmastered) items from `<Course>/study/MISTAKES.md`.
2. Give a quick blitz quiz before loading new slides.
3. If the user answers cleanly, increment their review/mastery status in `MISTAKES.md`; if they stumble again, re-explain from a simpler angle and keep the item active.

## 3. Load Bounded Slide Chunks

1. Locate the target subtopic's line range (`L<start>-L<end>`) in `<Course>/slides_md/INDEX.md`.
2. Call `read_file` on `<Course>/slides_md/<deck>.md` using `StartLine` and `EndLine` covering roughly **15–30 slides** at a time. Never read the full deck file.
3. For slides tagged `[IMAGE-ASSET]`, call `read_file` on the linked `<Course>/slides_md/assets/<deck>/slide_<NNN>.jpg` directly.
4. For text slides tagged `[IMG]` where a diagram matters and `<Course>/raw_slides/` exists locally, render just that page:
   ```bash
   uv run scripts/render_slide.py <Course>/raw_slides/<deck>.pdf <page>
   ```
   Then call `read_file` on the generated PNG path under `.cache/rendered/`.

## 4. Active Recall Micro-Loops

1. Triage the chunk: highlight **Tier 1** (must-master calculations/mechanisms) vs **Tier 2** (key distinctions) vs **Tier 3** (skip/skim).
2. **Teach from first principles (`Final-Preview` Mode):** Assume the user is encountering the topic for the first time. Explain the intuition/analogy first, define all new terms/symbols/diagram conventions citing `[<Deck> Slide N]`, and walk through **one small concrete worked example** step-by-step before quizzing.
3. Ask 1–2 targeted prediction or calculation questions that test **only** what was just taught (never blind-test untaught formulas or distinctions), and wait for the user's attempt.
4. Review the user's answer:
   - Confirm what is correct.
   - Pinpoint the exact conceptual or arithmetic flaw and why it happened.
   - Log recurring traps or misunderstandings into `<Course>/study/MISTAKES.md`.
   - Record high-yield formulas, algorithms, and exam rules into `<Course>/study/CHEATSHEET.md`.

## 5. Checkpoint & Cross-Device Handoff

When pausing, finishing a topic, or when the user says `"checkpoint"`:
1. Update `<Course>/study/PROGRESS.md`:
   - Mark completed chapters/topics (`[x]` or `[~]`).
   - Recalculate and update the completion percentage and slide count under `## Exam Countdown & Progress`.
   - Rewrite `## Resume Checkpoint` with exact course, deck filename, next slide number, `INDEX.md` line range, and next question/subtopic.
2. Ensure `<Course>/study/MISTAKES.md` and `<Course>/study/CHEATSHEET.md` reflect the session.
3. **Sync to Notion (`Miku's CS & AI Vault` → `Class Notes`):**
   - Check `AGENTS.md` (`Course Notion Registry`) and `<Course>/study/PROGRESS.md` (`Notion Sync Map`) for the course's target parent page(s) and language rule (e.g., `Operating-System` uses dual English + Chinese pages).
   - Read `notion://docs/notion-flavored-markdown-spec` before writing Notion content.
   - **Consolidate pages:** Prefer appending to the matching existing thematic child page (`notion-update-page` with `insert_content`). Create a new child page only when starting a new thematic group, and record its page ID/URL in `<Course>/study/PROGRESS.md`.
   - If Notion MCP is unavailable or fails, mark `Pending Notion Sync` in `PROGRESS.md` and warn the user.
4. Check `git status --short` to confirm no stray untracked files are swept in, then stage `<Course>/study/` (plus `<Course>/slides_md/` if newly generated/updated), commit, and push:
   ```bash
   git add <Course>/study/ && git commit -m "study(<Course>): <short summary>" && git push
   ```
5. If `git push` fails (e.g., offline school Wi-Fi or non-fast-forward), keep the local commit and clearly warn the user to pull/push once back online (never force-push).
