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
- *(To be filled during review)*

## Ch 7: Deadlock & Banker's Algorithm
- *(To be filled during review)*

## Ch 8–9: Main Memory & Virtual Memory
- *(To be filled during review)*

## Ch 10 & 12: File Systems & Disk Scheduling
- *(To be filled during review)*

## Ch 13: I/O Systems & Buffering
- *(To be filled during review)*
