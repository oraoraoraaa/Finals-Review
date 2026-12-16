# Operating-System — Mistakes & Exam Traps Log

> Used for **2–4 question warmup blitzes** at the start of every resumed session.
> Move an entry to `Mastered: Yes` only after answering it cleanly across separate sessions.

## Active Traps

### [2026-12-15] Precedence Graph Branching & Negative Semaphore Init (`复习1-7章.md Slide 93–94`)
- **Question / Context:** Enforcing parallel precedence constraints (`A → B` & `A → C`, and `A → C` & `B → C`) across concurrent processes `P1`, `P2`, `P3`.
- **My Wrong Assumption:** Initially chained `P2 → P3` with `S23` (forcing `B → C` unnecessarily), and later initialized `S_AB_C = -1` so both `A` and `B` call `V(S_AB_C)` to wake `C`.
- **Correct Mechanism / Rule:** **Never initialize a semaphore `< 0`:** `V(S)` wakes a sleeping process whenever `S.value <= 0`, so the first predecessor (`A`) brings `-2 → -1 <= 0` and wakes `C` prematurely before `B` runs. Always use **one semaphore initialized to `0` per precedence arrow** (`S_AC = 0`, `S_BC = 0`; `V()` right after predecessor, `P()` right before successor).
- **Review Count:** 1 | **Mastered:** No

### [2026-12-15] Monitor Expressive Power vs. Counting Semaphores (`复习1-7章.md Slide 99–100`)
- **Question / Context:** Comparing Monitors (`condition.wait()` / `condition.signal()`) against Semaphores (`P(S)` / `V(S)`).
- **My Wrong Assumption:** Assumed a Monitor cannot replace a counting semaphore (`S > 1`) because condition variables have no counter and `x.signal()` does nothing when nobody is waiting.
- **Correct Mechanism / Rule:** Monitors and Semaphores have **equal expressive power**. A raw condition variable has no internal counter, **but** a Monitor stores normal shared integer variables (e.g., `int count`) protected by its compiler-enforced lock (`while (count == 0) cond.wait(); count--;` and `count++; cond.signal();`).
- **Review Count:** 1 | **Mastered:** No

### [2026-12-17] Multi-Instance vs. Multi-Type & Wait-For Graph Scope (`复习1-7章.md Slide 108–109`)
- **Question / Context:** Distinguishing when to use a Wait-For Graph vs. Banker's / Multi-Instance Deadlock Detection.
- **My Wrong Assumption:** Confused "multi-instance" with "multiple resource types" and forgot why a Wait-For Graph cannot handle multi-instance resources.
- **Correct Mechanism / Rule:** **Multi-type** means different kinds of resources (`A, B, C`); **multi-instance** means multiple *identical copies* (dots) of the same resource type (`≥ 2` dots). A **Wait-For Graph** collapses `P_i → R → P_j` into `P_i → P_j` and works **only for single-instance resources**; with multiple instances, a requester only needs *any one* holder to release an instance (OR-dependency), so a cycle is necessary but **not sufficient** for deadlock—requiring Banker's (Avoidance) or the Deadlock Detection matrix algorithm.
- **Review Count:** 0 | **Mastered:** No

### [2026-12-17] Deadlock Detection "Some" vs. "All" Verdict & Banker's Trial Indexing (`复习1-7章.md Slide 109–110`)
- **Question / Context:** Concluding deadlock status from `Finish[]` in Deadlock Detection and updating trial state for `Request[2]` in Banker's Algorithm.
- **My Wrong Assumption:** Thought deadlock already exists only when *all* `Finish[i] == false` (and that partial `false` only means "will deadlock later"); also wrote `<= Available` instead of `<= Work` and accidentally subtracted `Request[2]` from row `Need[1]` instead of `Need[2]`.
- **Correct Mechanism / Rule:** In **Deadlock Detection**, if **`Finish[i] == false` for *SOME* `i`**, the system is **ALREADY deadlocked right now**, and the exact deadlocked set is `{ P_i | Finish[i] == false }` (other processes can finish cleanly with `Finish == true`). Always compare `Need[i] <= Work` (Banker's) / `Request[i] <= Work` (Detection) against the growing scratchpad `Work`, and verify the requesting process row index `i` when updating `Allocation[i]` and `Need[i]`.
- **Review Count:** 0 | **Mastered:** No

---

## Mastered Traps

### [2026-12-15] Ready Queue vs Waiting Queue Confusion (`复习1-7章.md Slide 72 & 78`)
- **Question / Context:** Explaining CPU scheduling state transitions when a process terminates or its time slice expires.
- **My Wrong Assumption:** Said the CPU picks the next process from the *waiting queue* on termination and puts a time-slice-expired process into the *waiting queue*.
- **Correct Mechanism / Rule:** The **ready queue (就绪队列)** holds runnable processes waiting only for CPU (destination for `Running → Ready` on time-slice expiry; source when dispatching a new process). The **waiting/blocked queue (等待/阻塞队列)** holds processes blocked on I/O, semaphores, or events (`Running → Waiting`)—they cannot be picked by the CPU scheduler until woken back to the ready queue.
- **Review Count:** 2 | **Mastered:** Yes

### [2026-12-15] CPU Scheduling Inside a Critical Section (`复习1-7章.md Slide 78`)
- **Question / Context:** 2012 408 question: *"CPU scheduling cannot occur while a process is in a critical section"* (FALSE).
- **My Wrong Assumption:** Unfamiliar with what a critical section is and why scheduling is still allowed inside ordinary critical sections.
- **Correct Mechanism / Rule:** A **critical section (临界区)** accesses a shared resource. Inside an **ordinary/user critical section** (e.g., accessing a shared printer or shared buffer), CPU preemption/scheduling **IS allowed**—the lock/semaphore protects the shared resource while unrelated processes run on the CPU. Only **kernel critical sections (内核临界区)** (modifying OS scheduling queues/PCB lists) temporarily disable interrupts/scheduling. *(Do not confuse ordinary shared buffers with kernel scheduling queues.)*
- **Review Count:** 2 | **Mastered:** Yes

---

## Entry Template

```markdown
### [YYYY-MM-DD] <Short Trap Title> (`<Deck> Slide N`)
- **Question / Context:** ...
- **My Wrong Assumption:** ...
- **Correct Mechanism / Rule:** ...
- **Review Count:** 0 | **Mastered:** No
```
