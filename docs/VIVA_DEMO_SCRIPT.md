# 🎙️ GridPulse: Viva Defense Script & Faculty Demonstration Guide

> **Team C13 • Guide: Dr. Prema A • KLE Technological University**  
> **Evaluation: Gate 2 / Review 3 Technical Defense**  

---

## 🕒 Recommended 10-Minute Viva Defense Flow

### Minute 0–2: Problem Statement & Stakeholder Context
- **Speaker:** Team Lead / Any member
- **Key Points:**
  - Introduce **GridPulse: Smart Electricity Meter Monitoring & Approval System**.
  - Highlight the 3 distinct stakeholders:
    1. **Department Staff:** Needs live visibility into their own building/lab usage and a structured way to request more capacity.
    2. **Admin / Facilities Team:** Needs campus-wide real-time data to make fair, data-backed approval decisions without over-allocating the grid.
    3. **Electricity Grid Manager:** Oversees electrical safety, total load versus sanctioned substation capacity ($100\text{ kW}$), and executes the physical connection when approved requests are closed.
  - Highlight our core invariant: **Total Approved Power can NEVER exceed the 100 kW Campus Grid Capacity**.

---

### Minute 2–4: Engine 1 (DSA) Demonstration
- **Speaker:** **Sanjeev Kulkarni (02FE24BCS140)**
- **Demo Actions in Browser:**
  1. Open the portal and click the **Staff Portal** or **E1 DSA Engine** tab.
  2. Click on the **Department** selector $\to$ Point to the right-hand **Algorithm Inspector**: *"Sir/Madam, look at the inspector: it immediately shows this is an $O(1)$ Hash Map lookup."*
  3. Click **Preset: Normal (350 kWh)** $\to$ Explain the green gauge.
  4. Point to the Department Baseline Rule: **Limit = Average + 100 kWh**.
     - CSE average = $386.0\text{ kWh} \to \text{Limit} = 486.0\text{ kWh}$.
  5. Click **Preset: Warning Spike (420 kWh)** $\to$ Explain why the gauge turns amber and how the reading is pushed into the **Max-Heap Priority Queue**.
  6. Click **Preset: Limit Exceeded (520 kWh)** $\to$ Demonstrate **Baseline Protection**: The reading is barred from entering the sliding window queue so that an acute spike does not corrupt the department's baseline average!
  7. **Core Viva Question:** *"Why use running sums $\Sigma x$ and $\Sigma x^2$?"*
     - **Answer:** *"Recalculating rolling average and variance from history takes $O(N)$ per reading. Running sums update in $O(1)$ constant time, allowing our system to easily process 50+ readings per second without CPU latency."*

---

### Minute 4–6: Engine 2 (OS) Concurrency Demonstration
- **Speaker:** **Tangali Haragi (02FE24BCS131)**
- **Demo Actions in Browser:**
  1. Open the **Admin Portal** or **E2 OS Engine** tab.
  2. Point to the **Campus Budget Tank**: Currently at $100\text{ kW}$.
  3. Submit a staff request for $40\text{ kW}$ $\to$ Click **Approve**.
  4. Watch the animated **Ticket Dispenser** (`next_ticket`) and **Turnstile** (`now_serving`) advance. The budget drops to $60\text{ kW}$.
  5. **The Showstopper Test (Race Condition):**
     - Untick **Ticket Lock Protection** $\to$ Click **Race Bug: 60 kW vs 70 kW**.
     - Point out the flashing red alert: **`INVARIANT VIOLATED: LOST UPDATE BUG DETECTED!`**
     - Explain: *"Without a lock, Thread A and Thread B both read $100\text{ kW}$ at the exact same millisecond. Both deducted, resulting in $130\text{ kW}$ approved from a $100\text{ kW}$ budget, causing transformer brownout!"*
     - Re-enable the lock $\to$ Click **Reset** $\to$ Click **Race Bug** again.
     - Exactly **one** is approved ($60\text{ kW}$), the second is rejected ($40\text{ kW} < 70\text{ kW}$). The budget stays $\ge 0\text{ kW}$ (`✔ INVARIANT SATISFIED`).
  6. Click **Crash Before COMMIT** $\to$ Show how automatic transaction rollback restores the budget to $100\text{ kW}$.
  7. **Core Viva Question:** *"Why a Ticket Lock instead of a standard mutex?"*
     - **Answer:** *"Standard mutex locks do not guarantee FIFO arrival order and can starve waiting threads. A Ticket Lock dispenses numbered tickets and serves them strictly in sequence, guaranteeing fair, starvation-free scheduling."*

---

### Minute 6–8: Engine 3 (DBMS) & Engine 4 (Web) Demonstration
- **Speakers:** **Sampathgouda Patil (02FE24BCS042)** & **Megha A Imagoudanavar (02FE24BCS128)**
- **Demo Actions:**
  1. Click the **E3 DBMS Engine** tab $\to$ Show the **Normalization Tabs**:
     - Walk through **UNF $\to$ 1NF $\to$ 2NF $\to$ 3NF**.
     - Explain: *"In 3NF, department details are decoupled from power requests, eliminating insertion, deletion, and update anomalies."*
  2. Show the **XAMPP MySQL setup**:
     - Mention the `BEFORE UPDATE` and `BEFORE DELETE` triggers in `schema.sql` that make the `approvals` table strictly append-only (`NFR8`).
  3. Switch to the **Grid Manager Portal**:
     - Point out the approved request from CSE ($40\text{ kW}$).
     - Click **"Provide Power / Energize Circuit"** $\to$ The request status updates to `Closed`.
  4. Switch to the **E4 Web Engine** tab:
     - Select role `staff` and action `approve_power_request` $\to$ Click **Invoke REST Endpoint** $\to$ Shows **`HTTP 403 FORBIDDEN`**.
     - Explain: *"Role-Based Access Control is enforced on the server, not just hidden in the frontend."*

---

### Minute 8–10: Test Suite Verification & Code Defense
- **Speaker:** Whole Team
- **Demo Actions:**
  1. Click the **10 Acceptance Tests** tab in the browser $\to$ Click **"Run All 10 Tests Live"** $\to$ Show all 10 tests passing green `✔ PASS`.
  2. Switch to the terminal and execute:
     ```powershell
     python -m tests.run_all_engine_tests
     ```
  3. Show the faculty the terminal output: **`[SUCCESS] ALL 19 ENGINE TESTS PASSED WITH 0 ERRORS / 0 FAILURES!`**
  4. Conclude confidently and invite questions.
