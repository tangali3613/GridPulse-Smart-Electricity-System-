# Engine 2: Concurrency & Approval Control (Operating Systems)
**Owner:** Tangali Haragi (`02FE24BCS131`)  
**Foundational Course:** Operating Systems  
**Relevant Requirements:** FR10, FR11, FR12, FR17, NFR3  

## Technical Overview
Engine 2 guarantees that concurrent power approval decisions can never together exceed the fixed campus electrical capacity ($100\text{ kW}$). It serializes critical section access using a fair Ticket Lock mutex, executes all-or-nothing atomic transactions with automatic rollback, and eliminates double-approvals using idempotency keys.

## Core Mechanisms
1. **Fair Ticket Lock Mutex ($O(1)$):**
   - Dispenses sequential tickets (`next_ticket`) and serves them in order (`now_serving`).
   - Guarantees First-In-First-Out (FIFO) mutual exclusion and completely eliminates thread starvation.
2. **Critical Section Protection:**
   - Enforces the core invariant: $\Sigma \text{ Approved Power} \le 100\text{ kW}$.
   - Reads, checks, and updates the shared budget atomically.
3. **Atomic Transaction & Rollback:**
   - Any hardware fault or server crash before commit restores the previous budget without side effects.
4. **Idempotency Hash Cache ($O(1)$):**
   - Repeated submissions with the same request ID return the cached outcome with zero double deductions.
5. **Append-Only In-Memory Audit Trail:**
   - Every approval or rejection is recorded with mandatory justification.

## How to Run Standalone
```powershell
python -m engines.engine2.main
python -m unittest engines.engine2.test_main
```
