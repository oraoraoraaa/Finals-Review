# Operating-System — Exam Cheatsheet

> Condensed high-yield formulas, algorithms, and tricky distinctions accumulated during review.

## Ch 1–2: OS Introduction & Structure
- *(To be filled during review)*

## Ch 3–4: Processes & Threads
- *(To be filled during review)*

## Ch 5: CPU Scheduling
- **4 Scheduling Transitions (`复习1-7章.md Slide 72–73`):** (1) `Running → Waiting`, (2) `Running → Ready`, (3) `Waiting → Ready`, (4) `Terminates`. **1 & 4 only = Nonpreemptive**; adding **2 & 3 = Preemptive**.
- **7 Scheduling Triggers (`Slides 71, 78–79`):** Process terminates; voluntary block; `P()` blocks / `V()` wakes waiting process; I/O request blocks; time slice expires; syscall finishes and returns to user mode; interrupt handling ends / ready process priority exceeds running process. *(Preemption IS allowed in ordinary user critical sections; only kernel critical sections block scheduling.)*
- **Metrics (`Slides 74–75`):**
  - $\text{Turnaround Time} = \text{Finish} - \text{Submit} = \text{Total Waiting} + \text{Total Execution}$
  - $\text{Waiting Time} = \sum \text{time in ready queue}$ (`Turnaround − Burst` for pure CPU-bound traces)
  - $\text{Response Time} = \text{First Response} - \text{Submit}$ (time-sharing systems; *not* completion)
- **Algorithms (`Slides 77, 80–82`):**
  - **FCFS:** Nonpreemptive; no starvation; convoy effect (long avg wait).
  - **SJF / SRTF:** Nonpreemptive / preemptive; optimal minimum avg waiting time; hard to predict burst; long jobs can starve.
  - **Priority:** Preemptive or nonpreemptive; starvation / indefinite blocking fixed by **Aging (老化)**.
  - **RR:** Preemptive, for time-sharing; quantum $q \gg \text{context-switch time}$ (too large → degrades to FCFS).
  - **MLQ vs MLFQ:** **MLQ** permanently assigns processes to queues; **MLFQ** dynamically migrates processes (exhaust time slice → demote priority `[Slide 81]`; I/O-bound / quick block → keep/boost high priority; long wait in low queue → promote via aging).
  - **HRRN (`Slides 80, 82`):** Nonpreemptive; $R_p = 1 + \frac{\text{Waiting Time}}{\text{Service Time}}$; favors short jobs **and** prevents starvation.

## Ch 6: Synchronization & Semaphores
- **Critical Section 4 Parts & 3+1 Rules (`复习1-7章.md Slides 85–87, 89–90`):** Structure: `entry → critical → exit → remainder`. Rules: (1) **Mutual Exclusion (互斥)**, (2) **Progress (有空让进)** — remainder section cannot block others, (3) **Bounded Waiting (有限等待)** — no starvation, (4) **No Busy-Waiting (让权等待)**.
- **Lock Implementations (`Slides 88–90`):**
  - **Disable Interrupts:** **Uniprocessor ONLY** (fails on multi-core because other cores keep executing).
  - **Hardware Atomic (`TestAndSet`):** Single- & multi-core; locks cache line briefly for a normal RAM variable.
  - **Spinlock (busy-wait)** wastes CPU cycles with no context switch vs. **Blocking lock (non-busy-wait)** sleeps in wait queue `q` (`wakeup(t)` on `Release()`) to save CPU.
- **Record Semaphore `P`/`V` (`Slides 91–94, 101–103`):** Atomic kernel primitives: `P(S)` (`S--`; block in `S.L` if `S < 0`) and `V(S)` (`S++`; wake one from `S.L` if `S <= 0`). `S < 0` → `|S|` blocked; blocked on `P` → `S < 0`; woke another on `V` → `S <= 0`. Range for $m$ processes sharing 1 resource (`S = 1`): `[-(m-1), 1]`.
- **Two Golden Rules & Precedence Graphs (`Slides 92–93`):**
  - **互斥在一起:** `mutex = 1`; `P(mutex)` and `V(mutex)` in the **same process**.
  - **同步分两边:** `S12 = 0`; `V(S12)` after `C1` in `P1`, `P(S12)` before `C2` in `P2`.
  - **Precedence Graph:** **1 arrow = 1 semaphore initialized to `0`** (never initialize `< 0`).
- **Producer-Consumer (`Slide 95`):** `mutex = 1, empty = N, full = 0`. Sync `P` (`P(empty)` / `P(full)`) **strictly outside** `P(mutex)` (swapping `P`s causes deadlock; swapping `V`s does not).
- **Readers-Writers (`Slide 96`):** Mutual exclusion only (`Rmutex = 1, Wmutex = 1, Rcount = 0`); first reader locks `Wmutex`, last unlocks. Reader-First starves writers → add `queue = 1` (Reader calls `V(queue)` before `read;`) for Fair Readers-Writers.
- **Dining Philosophers (`Slides 97–98`):** Naive `P(left); P(right);` deadlocks. Fixes: (1) all-or-nothing (AND-semaphore), (2) limit to $N - 1 = 4$ diners (`room = 4`), (3) odd/even asymmetric pickup order.
- **Monitors (`Slides 99–100`):** `monitor = lock + condition variables`. Compiler enforces mutual exclusion; `x.wait()` unconditionally releases lock & sleeps (re-check with **`while`**, not `if`); `x.signal()` is a no-op if nobody waits; equivalent expressive power to semaphores via internal integer counters.

## Ch 7: Deadlock & Banker's Algorithm
- *(To be filled during review)*

## Ch 8–9: Main Memory & Virtual Memory
- *(To be filled during review)*

## Ch 10 & 12: File Systems & Disk Scheduling
- *(To be filled during review)*

## Ch 13: I/O Systems & Buffering
- *(To be filled during review)*
