# Operating-System — Mistakes & Exam Traps Log

> Used for **2–4 question warmup blitzes** at the start of every resumed session.
> Move an entry to `Mastered: Yes` only after answering it cleanly across separate sessions.

## Active Traps

### [2026-12-15] Ready Queue vs Waiting Queue Confusion (`复习1-7章.md Slide 72 & 78`)
- **Question / Context:** Explaining CPU scheduling state transitions when a process terminates or its time slice expires.
- **My Wrong Assumption:** Said the CPU picks the next process from the *waiting queue* on termination and puts a time-slice-expired process into the *waiting queue*.
- **Correct Mechanism / Rule:** The **ready queue (就绪队列)** holds runnable processes waiting only for CPU (destination for `Running → Ready` on time-slice expiry; source when dispatching a new process). The **waiting/blocked queue (等待/阻塞队列)** holds processes blocked on I/O, semaphores, or events (`Running → Waiting`)—they cannot be picked by the CPU scheduler until woken back to the ready queue.
- **Review Count:** 0 | **Mastered:** No

### [2026-12-15] CPU Scheduling Inside a Critical Section (`复习1-7章.md Slide 78`)
- **Question / Context:** 2012 408 question: *"CPU scheduling cannot occur while a process is in a critical section"* (FALSE).
- **My Wrong Assumption:** Unfamiliar with what a critical section is and why scheduling is still allowed inside ordinary critical sections.
- **Correct Mechanism / Rule:** A **critical section (临界区)** accesses a shared resource. Inside an **ordinary/user critical section** (e.g., accessing a shared printer or buffer), CPU preemption/scheduling **IS allowed**—the lock/semaphore protects the shared resource while unrelated processes run on the CPU. Only **kernel critical sections (内核临界区)** (modifying OS scheduling queues/PCB lists) temporarily disable interrupts/scheduling.
- **Review Count:** 0 | **Mastered:** No

---

## Entry Template

```markdown
### [YYYY-MM-DD] <Short Trap Title> (`<Deck> Slide N`)
- **Question / Context:** ...
- **My Wrong Assumption:** ...
- **Correct Mechanism / Rule:** ...
- **Review Count:** 0 | **Mastered:** No
```
