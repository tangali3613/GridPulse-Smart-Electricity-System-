# ⚡ GridPulse: System Architecture & Engineering Blueprint

> **Team C13 • Foundation Integration Course • KLE Technological University**  
> **Theme 1: Role-Based Workflow Management System**  
> **Project Guide:** Dr. Prema A  

---

## 1. Executive Summary

GridPulse is a smart electricity monitoring and power approval platform built for a university campus with fixed substation capacity ($100\text{ kW}$). It addresses three critical operational failures identified during the Stage S0 problem study:
1. **Lack of Live Visibility:** Power usage is historically reviewed only once per month upon utility billing, allowing equipment anomalies to go undetected for weeks.
2. **Undocumented Power Approval Process:** Departmental requests for extra power capacity are communicated informally via phone or email without auditable records.
3. **Over-Allocation Risk:** Two or more concurrent approvals can approve more power than the campus electrical grid can supply, risking electrical fires, transformer overload, and brownouts.

---

## 2. Four Engines Decomposition

The system is decomposed into four modular, independently testable engines aligned with foundational computer science disciplines:

```
[Simulated Meters: CSE, ECE, MECH, CIVIL]
                   │
                   ▼ (Meter Readings)
┌────────────────────────────────────────────────────────┐
│  ENGINE 1: Ingestion & Anomaly Detection (DSA)         │
│  • O(1) Hash Map lookup & Input Validation Guards       │
│  • Circular Buffer Queue (N readings)                   │
│  • Running Sums (Σx, Σx²) for O(1) Mean & StdDev        │
│  • Baseline Rule: Limit = Average + 100 kWh             │
│  • Max-Heap Priority Queue for alert severity ranking  │
└──────────────────────────┬─────────────────────────────┘
                           │ (Anomalies & Baseline Breaches)
                           ▼
┌────────────────────────────────────────────────────────┐
│  ENGINE 2: Concurrency & Approval Control (OS)         │
│  • FIFO Command Queue & Fair Ticket Lock Mutex         │
│  • Critical Section: Σ Approved Power ≤ 100 kW         │
│  • Atomic Transaction (Read -> Check -> Deduct -> Log) │
│  • Automatic Rollback on System Failure                │
│  • Idempotency Hash Cache (Double-Click Protection)    │
└──────────────────────────┬─────────────────────────────┘
                           │ (Committed State Transitions)
                           ▼
┌────────────────────────────────────────────────────────┐
│  ENGINE 3: Request Workflow & Data Persistence (DBMS)  │
│  • 7 Normalized 3NF Relational Tables + Budget Helper  │
│  • Request State Machine: Pending -> Approved -> Closed│
│  • Composite Index on (meter_id, read_at)              │
│  • NFR8 Tamper-Proof Append-Only Audit Triggers        │
└──────────────────────────┬─────────────────────────────┘
                           │ (Live Push & REST Responses)
                           ▼
┌────────────────────────────────────────────────────────┐
│  ENGINE 4: Real-Time Delivery & Access Control (Web)   │
│  • Server-Side RBAC Middleware (Staff / Admin / Grid)  │
│  • REST API Endpoints with HTTP 403 Security Guards    │
│  • WebSocket Pub-Sub Channels (<= 3s latency)          │
│  • Salted Password Hashing & 5-Attempt Lockout Defense │
└────────────────────────────────────────────────────────┘
```

---

## 3. Mathematical Models & Invariants

### 3.1 Department Baseline Rule (College Campus Formula)
$$\text{Department Limit} = \mu_{\text{dept}} + 100\text{ kWh}$$
Where $\mu_{\text{dept}}$ is the rolling average maintained over the last $N$ readings.
- Reading $x \le \mu$: **NORMAL**
- $\mu < x \le \mu + 100$: **WARNING** (Anomaly spike detected, but within departmental buffer)
- $x > \mu + 100$: **EXCEEDED** (Severe spike; rejected from sliding window to prevent baseline drift)

### 3.2 O(1) Rolling Statistics (Running Sums)
$$\mu = \frac{\Sigma x}{N}, \quad \sigma = \sqrt{\max\left(0, \frac{\Sigma x^2}{N} - \mu^2\right)}$$
When new reading $x_{\text{new}}$ enters and oldest $x_{\text{old}}$ leaves:
$$\Sigma x \leftarrow \Sigma x + x_{\text{new}} - x_{\text{old}}$$
$$\Sigma x^2 \leftarrow \Sigma x^2 + x_{\text{new}}^2 - x_{\text{old}}^2$$
Both mean and standard deviation update in pure $O(1)$ constant time.

### 3.3 Core Concurrency Invariant (Operating Systems)
$$\sum_{i=1}^{M} \text{ApprovedPower}(R_i) \le \text{CampusGridCapacity} = 100\text{ kW}$$
Enforced via a Fair Ticket Lock critical section:
- Dispenser: `next_ticket`
- Turnstile: `now_serving`
A request is granted admission if and only if $\text{RequestedPower} \le \text{RemainingBudget}$.

---

## 4. Stakeholder Roles & Access Boundaries

1. **Department Staff (`staff`):**
   - Access limited to their own department's meters and requests.
   - May submit power-increase requests ($1$ to $100\text{ kW}$) with mandatory justification.
   - Any attempt to call `/api/approve` or administrative endpoints triggers **HTTP 403 Forbidden**.
2. **Facilities Administrator (`admin`):**
   - Campus-wide visibility into all meters, anomalous alerts, and pending requests.
   - Authority to approve or reject requests inside the critical section.
   - Capability to tune threshold parameters ($k$ and $N$) without system redeployment.
3. **Electricity Grid Manager (`grid_manager`):**
   - Oversees high-voltage campus substation load versus sanctioned capacity ($100\text{ kW}$).
   - Executes the final physical connection: reviews approved requests and clicks **"Provide Power"**, transitioning the request to `Closed`.
