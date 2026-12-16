# Operating-System — Finals Review Progress

> Source index: [INDEX.md](../slides_md/INDEX.md)

## Exam Countdown & Progress
- **Exam Date & Time:** `2027-01-03 19:00` (local time)
- **Progress:** `18.75%` (`3.0 / 16` roadmap units; `46 / 200` slides)
- **Progress Formula:** `([x] * 1.0 + [~] * 0.5) / total_units * 100%`
- **Pacing Note:** Reserve the final 2 days (`2027-01-01`–`2027-01-03`) for full `MISTAKES.md` sweeps, `CHEATSHEET.md` recall, and comprehensive calculation drills (`8-13章复习-2026.md` S83–S86).

## Status Legend
- `[ ]` Not Started
- `[~]` In Progress
- `[x]` Mastered

---

## Chapter & Drill Roadmap

### Part I — `复习1-7章.md` (114 Slides)

| Topic | Deck & Slides | Line Range | Tier | Status | Notes |
| :--- | :--- | :--- | :--- | :---: | :--- |
| Ch 1: OS Intro & Dual-Mode | `复习1-7章.md` S1–S25 | `L5-L253` | Tier 2 | `[ ]` | Features, user/kernel mode, S15–S25 exercises |
| Ch 2: OS Structure & Services | `复习1-7章.md` S26–S37 | `L254-L391` | Tier 3 | `[ ]` | OS services, system calls |
| Ch 3: Processes & PCB | `复习1-7章.md` S38–S56 | `L392-L566` | Tier 1 | `[ ]` | State transitions, PCB, IPC, S51–S56 exercises |
| Ch 4: Multithreading | `复习1-7章.md` S57–S68 | `L567-L711` | Tier 2 | `[ ]` | User vs kernel threads, M:1 / 1:1 / M:N, S67–S68 |
| Ch 5: CPU Scheduling | `复习1-7章.md` S69–S82 | `L712-L950` | Tier 1 | `[x]` | Criteria, FCFS/SJF/RR/Priority/MLQ/MLFQ/HRRN, 408 problems S78–S82 (Mastered 2026-12-15) |
| Ch 6: Synchronization & Semaphores | `复习1-7章.md` S83–S103 | `L951-L1214` | Tier 1 | `[x]` | Critical section, locks, P/V, Producer-Consumer, Reader-Writer, Dining Philosophers, Monitors, S101–S103 (Mastered 2026-12-15) |
| Ch 7: Deadlock & Banker's Algorithm | `复习1-7章.md` S104–S114 | `L1215-L1375` | Tier 1 | `[x]` | 4 conditions, RAG/WFG cycles, Pigeonhole min resources, Banker's vs Detection, S111–S113 (Mastered 2026-12-17) |

### Part II — `8-13章复习-2026.md` (86 Slides)

| Topic | Deck & Slides | Line Range | Tier | Status | Notes |
| :--- | :--- | :--- | :--- | :---: | :--- |
| Ch 8: Main Memory & Paging | `8-13章复习-2026.md` S1–S9 | `L5-L159` | Tier 1 | `[ ]` | Contiguous allocation, paging translation |
| Ch 9: Virtual Memory | `8-13章复习-2026.md` S10–S19 | `L160-L376` | Tier 1 | `[ ]` | Demand paging, page fault flow, replacement |
| Ch 10: File-System Interface | `8-13章复习-2026.md` S20–S26 | `L377-L509` | Tier 1 | `[ ]` | File allocation & directory lookup |
| Ch 12: Mass-Storage & Disk Scheduling | `8-13章复习-2026.md` S27–S30 | `L510-L568` | Tier 1 | `[ ]` | Disk structure, FCFS/SSTF/SCAN/C-SCAN |
| Ch 13: I/O Systems & Buffering | `8-13章复习-2026.md` S31–S37 | `L569-L697` | Tier 2 | `[ ]` | I/O control modes, drivers, buffering |
| Drills: Memory & Page Replacement | `8-13章复习-2026.md` S38–S56 | `L698-L1101` | Tier 1 | `[ ]` | Includes professor notes on S38, S40, S46, S53 |
| Drills: File System & Disk | `8-13章复习-2026.md` S57–S70 | `L1102-L1356` | Tier 1 | `[ ]` | Includes professor note on S66 |
| Drills: I/O & Buffering | `8-13章复习-2026.md` S71–S82 | `L1357-L1563` | Tier 1 | `[ ]` | DMA/Interrupt/Channel/Buffer calculations |
| Comprehensive Calculation Problems | `8-13章复习-2026.md` S83–S86 | `L1564-L1632` | Tier 1 | `[ ]` | Paging, file allocation, disk scheduling, single buffer |

---

## Notion Sync Map

- **Rule (`Operating-System` only):** Bilingual dual-page under `Miku's CS & AI Vault / Class Notes` — English in `Operating System Concepts` (`436286c2-044a-8026-b946-de8736c512f9`), Chinese in `操作系统原理` (`436286c2-044a-80db-9ad7-f4ff3caca7f5`). Append to existing thematic child pages whenever appropriate.

| Thematic Group | English Subpage (`Operating System Concepts`) | Chinese Subpage (`操作系统原理`) |
| :--- | :--- | :--- |
| Ch 1–5: OS Basics, Processes & CPU Scheduling | [OS Basics, Processes & CPU Scheduling (Ch 1–5)](https://app.notion.com/p/436286c2044a81668b24eba8a248041b) (`436286c2-044a-8166-8b24-eba8a248041b`) | [操作系统基础、进程与处理机调度（第1–5章）](https://app.notion.com/p/436286c2044a8125b4dde6d980040c6a) (`436286c2-044a-8125-b4dd-e6d980040c6a`) |
| Ch 6–7: Sync & Deadlock | [Synchronization & Deadlock (Ch 6–7)](https://app.notion.com/p/437286c2044a8143b143d263c1b621c0) (`437286c2-044a-8143-b143-d263c1b621c0`) | [进程同步、信号量与死锁（第6–7章）](https://app.notion.com/p/437286c2044a816c9ffbceb63cffb6aa) (`437286c2-044a-816c-9ffb-ceb63cffb6aa`) |
| Ch 8–9: Memory & Virtual Memory | *(create on first checkpoint)* | *(create on first checkpoint)* |
| Ch 10, 12–13: File Systems, Disk & I/O | *(create on first checkpoint)* | *(create on first checkpoint)* |

---

## Resume Checkpoint

- **Current Phase:** Completed **Ch 7: Deadlock & Banker's Algorithm** (`复习1-7章.md` S104–S114). Next up: **Ch 8: Main Memory & Paging** (Tier 1 core; starts Part II calculation half).
- **Next Chunk:** `8-13章复习-2026.md` Slides 1–9 (`L5-L159`) — Contiguous allocation, fragmentation, paging address translation, and basic memory management summary. *(Alternative: Ch 3 Processes & PCB `复习1-7章.md` S38–S56 `L392-L566` if finishing Part I Tier 1 first.)*
- **Warmup Quiz Ready:** 4 active traps in `MISTAKES.md` (Ch 6 Precedence Graph Branching & Negative Semaphore Init `[Review 1]`; Ch 6 Monitor Expressive Power `[Review 1]`; Ch 7 Multi-Instance vs. Multi-Type & Wait-For Graph Scope `[Review 0]`; Ch 7 Deadlock Detection Verdict "Some" vs. "All" & Banker's Row Indexing `[Review 0]`).
- **Next Action:** Run a 2–4 question warmup blitz from `MISTAKES.md`, then start Ch 8 (`8-13章复习-2026.md` S1–S9, `L5-L159`) in Final-Preview first-principles mode.
