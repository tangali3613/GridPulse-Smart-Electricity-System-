# ⚡ GridPulse: Smart Electricity Meter Monitoring & Approval System

> **Foundation Integration Course Project • Theme 1: Role-Based Workflow Management System**  
> **Team No:** C13  
> **Institution:** KLE Technological University's Dr. M. S. Sheshgiri College of Engineering & Technology, Belagavi  
> **Department:** Computer Science and Engineering  
> **Project Guide:** Dr. Prema A  

---

## 👥 Team Members & Engine Ownership

| Engine ID | Focus Area | Primary Student Owner | SRN | Core Algorithms & Mechanisms |
| :--- | :--- | :--- | :--- | :--- |
| **Engine 1** | **DSA** | **Sanjeev Kulkarni** | `02FE24BCS140` | Hash Map, Guard Validation, Hash Set, Circular Queue, Running Sums $O(1)$, Baseline Rule (Avg + 100), Max-Heap Priority Queue |
| **Engine 2** | **Operating Systems** | **Tangali Haragi** | `02FE24BCS131` | Fair Ticket Lock Mutex, Critical Section, FIFO Scheduling, ACID Transaction, Rollback, Idempotency Cache |
| **Engine 3** | **DBMS** | **Sampathgouda Patil** | `02FE24BCS042` | 7 Normalized Tables, 3NF Normalization, Request Lifecycle State Machine, Append-Only Triggers (`NFR8`) |
| **Engine 4** | **Web Tech & Networks** | **Megha A Imagoudanavar** | `02FE24BCS128` | Server-Side RBAC Middleware, REST API Surface, WebSocket Pub-Sub Channels ($\le 3$ s latency) |

---

## 📁 Project Directory Structure

```text
GridPulse/
├── index.html        # Complete interactive Web Portal with live Algorithm Inspector & visual animations
├── schema.sql        # MySQL relational schema (8 tables, constraints, seed data & NFR8 append-only triggers)
├── server.py         # Standalone Python HTTP & REST API server (zero dependencies required)
├── test_suite.py     # Automated test runner executing all 10 acceptance test cases (100% pass)
└── README.md         # Full project handbook and viva evaluation guide
```

---

## 🚀 How to Run the Project

### Method 1: Instant Browser View (Zero Setup)
1. Open the `GridPulse` folder in **VS Code**.
2. Right-click `index.html` and select **Open with Live Server** (or double-click `index.html` in Windows Explorer).
3. The interactive web portal opens in your default browser.
4. No web server or Python installation is required to view and test all 4 engines and the 10 test cases!

---

### Method 2: Running via Python Backend Server
1. Open terminal in the `GridPulse` folder.
2. Run:
   ```powershell
   py server.py
   # Or with explicit Python path:
   python server.py
   ```
3. Open your browser to: **`http://localhost:8001`**.

---

### Method 3: Running the 10 Formal Acceptance Test Cases
To verify all requirements (`TC-FR3-01` through `TC-NFR8-01`) with terminal evidence:
```powershell
py test_suite.py
```
**Expected Output:**
```text
===========================================================================
[TEST SUITE] GRIDPULSE: EXECUTING 10 FORMAL ACCEPTANCE TEST CASES
===========================================================================
[PASS] TC-FR3-01: Reading Validation & Duplicate Rejection
[PASS] TC-FR4-01: Sliding Window Rolling Mean (11.60) & Sigma (1.02)
[PASS] TC-FR6-01: Statistical Spike Detection (mu + 3*sigma = 14.66)
[PASS] TC-DEPT-01: Dept Baseline Rule (CSE 386 -> Limit 486: Normal/Warn/Exceeded)
[PASS] TC-FR7-01: Max-Heap Priority Queue (Highest Severity Alert on Top)
[PASS] TC-FR10-01: Budget Capacity Check (60 kW requested on 40 kW refused)
[PASS] TC-FR11-01: Atomic Transaction Rollback on Failure
[PASS] TC-FR12-01: 1,000 Concurrent Trials (0 Over-Approvals Enforced by Lock)
[PASS] TC-FR17-01: Idempotent Request Execution (Deducted Exactly Once)
[PASS] TC-NFR8-01: Server-Side RBAC Enforcement (Staff HTTP 403 on Approve)
===========================================================================
[SUCCESS] 10 OF 10 ACCEPTANCE TEST CASES PASSED (100% SUCCESS)!
===========================================================================
```

---

## 🐬 Database Setup in XAMPP & phpMyAdmin (Engine 3)

1. Open the **XAMPP Control Panel** and click **Start** next to **Apache** and **MySQL** (both will turn green).
2. Open your web browser and navigate to:  
   👉 **`http://localhost/phpmyadmin`**
3. Click the **Import** tab on the top menu bar.
4. Click **Choose File** and select `schema.sql` from your `GridPulse` folder.
5. Scroll to the bottom and click **Import / Go**.
6. The database **`gridpulse`** will be created with all 8 tables and initial seed data:
   - `departments` (CSE, ECE, MECH, CIVIL baselines)
   - `users` (Staff, Admin, Grid Manager accounts)
   - `meters` (Smart meters assigned to departments)
   - `readings` (Indexed on `(meter_id, read_at)`)
   - `alerts` (Ranked anomalies)
   - `power_requests` (Lifecycle states: pending $\to$ reserved $\to$ approved/rejected $\to$ closed)
   - `approvals` (Tamper-evident append-only audit trail)
   - `campus_budget` (Row-locked 100 kW shared pool)
7. Click the **Designer** tab inside phpMyAdmin to display the complete relational ER Diagram to your faculty!

### Verifying Concurrency Row Lock in MySQL
In the phpMyAdmin **SQL** tab, run:
```sql
START TRANSACTION;
SELECT remaining_kw FROM campus_budget WHERE id = 1 FOR UPDATE;
UPDATE campus_budget SET remaining_kw = remaining_kw - 40 WHERE id = 1;
COMMIT;
```
Check with `SELECT * FROM campus_budget;` $\to$ remaining becomes `60 kW`.

### Verifying NFR8 Append-Only Audit Trigger
Try to tamper with or modify an approval row:
```sql
UPDATE approvals SET decision = 'rejected' WHERE approval_id = 1;
```
**Result:** MySQL immediately raises error:
```text
#45000 - SECURITY VIOLATION [NFR8]: approvals audit log is strictly APPEND-ONLY. UPDATE operations are prohibited.
```

---

## 🔬 Interactive Features in the Web Portal

1. **Algorithm Inspector:**
   - Click or hover **any input box, dropdown, button, or pipeline chip**.
   - The right inspector panel immediately lights up showing:
     - Algorithm Name
     - Time & Space Complexity ($O(1)$, $O(\log N)$)
     - Mapped SRS Requirement ID (FR/NFR)
     - Why this algorithm was selected
     - Clean source code implementation snippet
2. **Engine 1 Anomaly Lab:**
   - Presets for Normal (350 kWh), Warning Spike (420 kWh), and Exceeded Limit (500 kWh).
   - Baseline Protection: Readings exceeding the upper bound are barred from entering the sliding window queue so they do not corrupt the rolling baseline.
   - Live visual meters with animated fills, Mean marker lines, and Upper Bound Limit lines.
   - Max-Heap Priority Queue visualizer ranking alerts into LOW, MEDIUM, and HIGH severity.
3. **Engine 2 OS Concurrency Lab:**
   - Remaining Power Budget Liquid Tank (100 kW total pool).
   - Ticket Lock Visualizer: Dispenser ticket (`next_ticket`) and Turnstile (`now_serving`).
   - **Race Condition Toggle**:
     - **Lock ON:** Exactly one request is approved (e.g. 60 kW), second request is rejected (40 kW left $\le$ 70 kW). Invariant satisfied!
     - **Lock OFF:** Both requests read 100 kW simultaneously, both approve, budget drops to -30 kW $\to$ Red alarm: **INVARIANT VIOLATED: LOST UPDATE BUG DETECTED!**
   - **Crash Before COMMIT Test:** Simulates failure mid-transaction; budget automatically rolls back.
   - **Double-Click Test:** Idempotency key catches duplicate request ID; power is deducted only once.
4. **Engine 4 RBAC Simulator:**
   - Select role (`staff`, `admin`, `grid_manager`) and endpoint.
   - Proves server-side role enforcement: Staff attempting to approve returns **HTTP 403 Forbidden**.
5. **10 Acceptance Test Cases:**
   - Click **Run All 10 Tests Live** in the portal to execute browser-side assertions with real-time green badges.
