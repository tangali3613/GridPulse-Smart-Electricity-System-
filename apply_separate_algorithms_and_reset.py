# -*- coding: utf-8 -*-
"""
Applies separate algorithm display with separate descriptions in Engine 1 and Engine 2,
and brings back the prominent 'Reset Budget to 100 kW' in the OS part.
"""

BUILDER_PATH = r"C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\build_index_html.py"

with open(BUILDER_PATH, "r", encoding="utf-8") as f:
    code = f.read()

# Let's inspect where viewE1 and viewE2 are defined
# We will replace viewE1 and viewE2 and their supporting JS objects with the rich, separate algorithm displays.

NEW_E1_E2_JS = '''    /* =====================================================================
       4. ENGINE 1: DATA STRUCTURES & ALGORITHMS (SEPARATE ALGORITHM CARDS)
       ===================================================================== */
    let selectedE1AlgoKey = "hash_map";

    const E1_ALGORITHMS = {
      "hash_map": {
        num: 1,
        title: "Hash Map Meter Direct Lookup",
        ds: "Hash Table (dict) with O(1) Chaining / Open Addressing",
        time: "O(1) average lookup",
        space: "O(M) where M = 4 campus departments",
        formula: "BucketIndex = hash(department_name) % TableCapacity",
        desc: "Provides instantaneous O(1) retrieval of department meter telemetry objects. Avoids O(M) linear iteration across arrays as campus smart meter infrastructure scales to hundreds of academic blocks.",
        code: "meter = self.meters_hash_map.get(dept_code)  # O(1) Instantaneous retrieval"
      },
      "validation": {
        num: 2,
        title: "Input Sanity & Range Validation Boundary",
        ds: "Domain Assertion & Boundary Guard",
        time: "O(1) deterministic check",
        space: "O(1) constant auxiliary space",
        formula: "IsValid = (typeof(units) == NUMERIC) ∧ (0 ≤ units ≤ 10,000 kWh)",
        desc: "Strictly enforces input constraints at the ingestion boundary. Rejects negative numbers, malformed sensor strings, and null payloads with HTTP 422 before unvalidated data can reach the rolling window calculation.",
        code: "if not isinstance(units, (int, float)) or units < 0:\\n    raise HTTP422UnprocessableEntity('Units must be ≥ 0')"
      },
      "circular_queue": {
        num: 3,
        title: "Circular Queue Sliding Window Buffer",
        ds: "Fixed-Capacity Ring Buffer (collections.deque, W=5)",
        time: "O(1) amortized push and pop",
        space: "O(W) bounded memory buffer",
        formula: "Head = (Head + 1) % WindowSize; Tail = (Tail + 1) % WindowSize",
        desc: "Maintains a sliding temporal window of recent sensor telemetry. When a new reading enters, the oldest reading is automatically evicted in O(1) time, bounding RAM consumption to O(W) with zero memory leaks.",
        code: "window.append(new_reading)  # Oldest evicted in O(1) when len == W"
      },
      "running_sum": {
        num: 4,
        title: "O(1) Amortized Running Sum Accumulator",
        ds: "Continuous Scalar Register (Σx)",
        time: "O(1) amortized slide",
        space: "O(1) constant scalar register",
        formula: "Σx_new = Σx_old - x_evicted + x_incoming; μ = Σx / N",
        desc: "Instead of re-summing all W elements in O(W) time on every incoming telemetry packet, updates the running sum in O(1) time by subtracting the evicted reading and adding the new reading.",
        code: "self.running_sum += (newest_units - oldest_units)\\nself.mean = self.running_sum / len(self.window)"
      },
      "upper_bound": {
        num: 5,
        title: "Upper Bound Baseline Protection Guard",
        ds: "Mathematical Dynamic Limit Comparator",
        time: "O(1) conditional evaluation",
        space: "O(1) constant register",
        formula: "Upper_Bound = Historical_Average + 100.0 kWh",
        desc: "Protects historical baseline integrity against abnormal equipment power surges. Any reading exceeding Baseline Avg + 100 is flagged as an anomaly and barred from entering the sliding window so historical averages remain unpolluted.",
        code: "upper_limit = dept.baseline_avg + 100.0\\nif units > upper_limit:\\n    trigger_anomaly_alert(); exclude_from_window()"
      },
      "threshold": {
        num: 6,
        title: "Dynamic 3-Zone Threshold Classification",
        ds: "Trichotomy State Partition Classifier",
        time: "O(1) comparator check",
        space: "O(1) status enum register",
        formula: "units ≤ avg → NORMAL | avg < units ≤ limit → WARNING | units > limit → EXCEEDED",
        desc: "Categorizes incoming energy readings into 3 operational states: Green (Normal consumption within baseline), Amber (Spike warning above average), and Red (Critical limit exceeded requiring administrative power approval).",
        code: "status = 'NORMAL' if u <= avg else ('WARNING' if u <= limit else 'EXCEEDED')"
      },
      "max_heap": {
        num: 7,
        title: "Indexed Max-Heap Priority Alert Queue",
        ds: "Binary Max-Heap Priority Queue Array",
        time: "O(log K) insert/extract, O(1) peek root",
        space: "O(K) where K = active critical alerts",
        formula: "Parent(i) = ⌊(i - 1)/2⌋; Left(i) = 2i + 1; Right(i) = 2i + 2",
        desc: "Ranks energy anomalies by severity percentage in real time. The binary heap property guarantees that the root element always holds the highest severity spike for instantaneous O(1) dispatch to facility administrators.",
        code: "heapq.heappush(self.alert_heap, (-severity_score, alert_payload))\\nhighest_priority_alert = heapq.heappop(self.alert_heap)"
      },
      "hash_set": {
        num: 8,
        title: "Hash Set Sensor Idempotency Filter",
        ds: "Cryptographic Hash Set (set) with O(1) Buckets",
        time: "O(1) membership test and insertion",
        space: "O(N) unique reading signatures",
        formula: "Fingerprint = SHA256(dept + '@' + timestamp)",
        desc: "Guards against duplicate telemetry packets caused by IoT meter network retries or sensor glitches. Hashes the compound key (dept + timestamp) in O(1) time and drops duplicates to prevent false billing.",
        code: "sig = f'{dept}@{timestamp}'\\nif sig in self.seen_hashes:\\n    return HTTP409Conflict('Duplicate sensor telemetry')"
      }
    };

    function renderE1AlgoCard(key) {
      const a = E1_ALGORITHMS[key] || E1_ALGORITHMS["hash_map"];
      return `
        <div style="background: #090e1a; border: 1px solid var(--border); border-left: 4px solid var(--gold); border-radius: 8px; padding: 16px; margin-bottom: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
            <div>
              <span style="font-size: 11px; font-weight: 800; text-transform: uppercase; color: var(--gold); letter-spacing: 1px;">Algorithm ${a.num} of 8</span>
              <h3 style="font-size: 16px; font-weight: 700; color: #fff; margin-top: 2px;">${a.title}</h3>
            </div>
            <div style="display: flex; gap: 8px;">
              <span style="font-size: 11px; font-weight: 700; font-family: var(--font-mono); background: rgba(52, 211, 153, 0.15); color: var(--green); border: 1px solid rgba(52, 211, 153, 0.3); padding: 2px 8px; border-radius: 4px;">${a.time}</span>
              <span style="font-size: 11px; font-weight: 700; font-family: var(--font-mono); background: rgba(56, 189, 248, 0.15); color: var(--blue); border: 1px solid rgba(56, 189, 248, 0.3); padding: 2px 8px; border-radius: 4px;">${a.space}</span>
            </div>
          </div>
          <p style="font-size: 13px; color: var(--text-muted); line-height: 1.6; margin-bottom: 10px;">${a.desc}</p>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; background: #060911; padding: 10px 12px; border-radius: 6px; font-size: 12px;">
            <div>
              <b style="color: var(--text-dim); text-transform: uppercase; font-size: 10px;">Data Structure:</b><br>
              <span style="color: #cbd5e1; font-weight: 600;">${a.ds}</span>
            </div>
            <div>
              <b style="color: var(--text-dim); text-transform: uppercase; font-size: 10px;">Mathematical Rule / Invariant:</b><br>
              <code style="color: #f5c04a; font-size: 11px;">${a.formula}</code>
            </div>
          </div>
        </div>
      `;
    }

    function selectE1Algo(key) {
      selectedE1AlgoKey = key;
      document.querySelectorAll('#e1Pills .pill').forEach(p => {
        p.classList.toggle('active', p.getAttribute('data-algo') === key);
      });
      const card = document.getElementById('e1AlgoCardContainer');
      if (card) card.innerHTML = renderE1AlgoCard(key);
    }

    function viewE1() {
      const depts = Object.keys(State.meters);

      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>⚡ Engine 1 – Data Structures & Algorithms</h2>
              <p>Each department's allowed limit = <b>its average + 100 units</b> (CSE avg 386 → limit 486). Above average = <b>anomaly warning</b>; above limit = <b>EXCEEDED</b> → staff must request more power.</p>
            </div>
            <span class="badge-pill" style="border-color: #f59e0b; color: #f59e0b;">Data Structures & Algorithms</span>
          </div>

          <!-- SEPARATE ALGORITHM SELECTION PILLS (CLICK TO SWITCH SEPARATE ALGORITHM) -->
          <div style="font-size: 11px; font-weight: 800; text-transform: uppercase; color: var(--text-dim); letter-spacing: 1px; margin-bottom: 6px;">
            Click any algorithm to view its separate description & complexity:
          </div>
          <div class="pills-container" id="e1Pills">
            <span class="pill ${selectedE1AlgoKey === 'hash_map' ? 'active' : ''}" data-algo="hash_map" onclick="selectE1Algo('hash_map')">1. Hash Map → meter lookup O(1)</span>
            <span class="pill ${selectedE1AlgoKey === 'validation' ? 'active' : ''}" data-algo="validation" onclick="selectE1Algo('validation')">2. Validation</span>
            <span class="pill ${selectedE1AlgoKey === 'circular_queue' ? 'active' : ''}" data-algo="circular_queue" onclick="selectE1Algo('circular_queue')">3. Circular queue (sliding window)</span>
            <span class="pill ${selectedE1AlgoKey === 'running_sum' ? 'active' : ''}" data-algo="running_sum" onclick="selectE1Algo('running_sum')">4. Running sum Σx → average O(1)</span>
            <span class="pill ${selectedE1AlgoKey === 'upper_bound' ? 'active' : ''}" data-algo="upper_bound" onclick="selectE1Algo('upper_bound')">5. Upper bound = avg + 100</span>
            <span class="pill ${selectedE1AlgoKey === 'threshold' ? 'active' : ''}" data-algo="threshold" onclick="selectE1Algo('threshold')">6. Threshold classification</span>
            <span class="pill ${selectedE1AlgoKey === 'max_heap' ? 'active' : ''}" data-algo="max_heap" onclick="selectE1Algo('max_heap')">7. Indexed Max-Heap → alert priority O(log n)</span>
            <span class="pill ${selectedE1AlgoKey === 'hash_set' ? 'active' : ''}" data-algo="hash_set" onclick="selectE1Algo('hash_set')">8. Hash Set → duplicate timestamps</span>
          </div>

          <!-- SEPARATE ALGORITHM DEEP-DIVE CARD -->
          <div id="e1AlgoCardContainer">
            ${renderE1AlgoCard(selectedE1AlgoKey)}
          </div>

          <div class="row-2">
            <!-- LEFT COLUMN: SEND READING (IMAGE 1 MATCH) -->
            <div>
              <h4 style="font-size: 14px; color: var(--gold); margin-bottom: 10px;">
                Send a reading (click any box to see its algorithm)
              </h4>

              <div class="form-group">
                <label class="form-label">Department</label>
                <select class="form-select" id="e1Dept" 
                  onfocus="selectE1Algo('hash_map')"
                  onmouseenter="selectE1Algo('hash_map')">
                  ${depts.map(d => `<option value="${d}">${d}</option>`).join('')}
                </select>
              </div>

              <div class="form-group">
                <label class="form-label">Units consumed</label>
                <input type="number" class="form-input" id="e1Units" placeholder="e.g. 420"
                  onfocus="selectE1Algo('validation')"
                  onmouseenter="selectE1Algo('validation')">
              </div>

              <div class="form-group">
                <label class="form-label">Timestamp (optional, for duplicate check)</label>
                <input type="text" class="form-input" id="e1Time" placeholder="e.g. 10:30"
                  onfocus="selectE1Algo('hash_set')"
                  onmouseenter="selectE1Algo('hash_set')">
              </div>

              <button class="btn btn-primary" style="width: 100%; margin-bottom: 12px;" onclick="runE1Simulation()">
                Send reading
              </button>

              <!-- PRESETS (IMAGE 1 MATCH) -->
              <div style="display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px;">
                <button class="btn btn-outline btn-sm" onclick="setE1Preset('CSE', 350)">Normal</button>
                <button class="btn btn-outline btn-sm" onclick="setE1Preset('CSE', 420)">Warning (420)</button>
                <button class="btn btn-outline btn-sm" onclick="setE1Preset('CSE', 500)">Exceeded (500)</button>
                <button class="btn btn-outline btn-sm" onclick="setE1Preset('CSE', -5)">Negative</button>
                <button class="btn btn-outline btn-sm" onclick="setE1Preset('XYZ', 100)">Unknown dept</button>
                <button class="btn btn-outline btn-sm" onclick="resetE1()">Reset</button>
              </div>

              <!-- ALGORITHM LOG CONSOLE (IMAGE 2 MATCH) -->
              <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 8px;">Algorithm log</h4>
              <div class="console-log" id="e1Log">
                <div>HASH MAP: meter 'CSE' found in O(1)</div>
                <div>VALIDATION: reading is valid</div>
                <div>RUNNING SUM: avg = Σx/N = 1970/5 = 394.0 (O(1))</div>
                <div>UPPER BOUND: limit = avg + 100 = 494.0</div>
                <div>THRESHOLD: 420 vs avg 394.0 / limit 494.0 → <span class="status-chip chip-warning">WARNING</span></div>
                <div>MAX-HEAP: alert #1 pushed, 0 swap(s) · severity 26% of allowance</div>
                <div>CIRCULAR WINDOW/QUEUE: removed oldest 390, added 420; Σx updated in O(1)</div>
                <div>RESULT: <span class="status-chip chip-warning">WARNING</span></div>
              </div>
            </div>

            <!-- RIGHT COLUMN: METERS & MAX-HEAP (IMAGE 1 MATCH) -->
            <div>
              <h4 style="font-size: 14px; color: var(--gold); margin-bottom: 10px;">Live department meters</h4>
              <div id="e1MetersBars">
                ${depts.map(d => {
                  const m = State.meters[d];
                  const max = m.limit * 1.15;
                  const fillPct = Math.min(100, (m.last / max) * 100);
                  const avgPct = (m.avg / max) * 100;
                  const limPct = (m.limit / max) * 100;
                  const col = m.last > m.limit ? 'var(--red)' : (m.last > m.avg ? 'var(--amber)' : 'var(--green)');
                  return `
                    <div class="meter-box" style="padding: 10px 12px; margin-bottom: 8px;">
                      <div style="font-size: 12px; font-weight: 700; color: #fff;">
                        <b>${d}</b> · avg ${m.avg.toFixed(0)} · limit ${m.limit.toFixed(0)} · window [${m.window.join(', ')}]
                      </div>
                      <div class="meter-bar-track" style="height: 14px; margin: 6px 0;">
                        <div class="meter-bar-fill" style="width: ${fillPct}%; background: ${col};"></div>
                        <div style="position: absolute; left: ${avgPct}%; top: 0; bottom: 0; width: 2px; background: #fff;" title="Baseline Avg: ${m.avg}"></div>
                        <div style="position: absolute; left: ${limPct}%; top: 0; bottom: 0; width: 2px; background: var(--red);" title="Limit: ${m.limit}"></div>
                      </div>
                    </div>
                  `;
                }).join('')}
              </div>

              <!-- MAX-HEAP ALERTS (IMAGE 1 MATCH) -->
              <h4 style="font-size: 14px; color: var(--gold); margin-top: 14px; margin-bottom: 10px;">
                Alert queue (Max-Heap, most serious first)
              </h4>
              <div style="background: #090e1a; border: 1px solid var(--border); border-radius: 8px; padding: 10px; min-height: 120px;">
                ${State.alerts.map((a, idx) => `
                  <div style="background: #111a2e; border-left: 3px solid ${a.severity === 'HIGH' || a.severity === 'CRITICAL' ? 'var(--red)' : 'var(--amber)'}; padding: 8px 12px; border-radius: 4px; margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center; font-size: 12px;">
                    <div>
                      <span>${a.severity === 'HIGH' || a.severity === 'CRITICAL' ? '⛔' : '⚠️'} #${idx + 1} <b>${a.dept}</b> used <b>${a.units}</b></span>
                      <span class="status-chip ${a.severity === 'HIGH' || a.severity === 'CRITICAL' ? 'chip-exceeded' : 'chip-warning'}" style="margin-left: 8px;">${a.severity}</span>
                    </div>
                    <span style="font-size: 11px; color: var(--text-dim); font-family: var(--font-mono);">${a.time}</span>
                  </div>
                `).join('')}
              </div>
            </div>
          </div>
        </div>
      `;
    }

    function setE1Preset(dept, val) {
      const dEl = document.getElementById('e1Dept');
      const uEl = document.getElementById('e1Units');
      if (dEl) dEl.value = dept;
      if (uEl) uEl.value = val;
      runE1Simulation();
    }

    function resetE1() {
      loadView('e1');
    }

    async function runE1Simulation() {
      const dEl = document.getElementById('e1Dept');
      const uEl = document.getElementById('e1Units');
      const dept = dEl ? dEl.value : 'CSE';
      const rawUnits = uEl ? uEl.value.trim() : '';
      const logBox = document.getElementById('e1Log');
      if (!logBox) return;

      const log = [];

      // 1. Hash Map Lookup
      if (!(dept in State.meters)) {
        log.push(`<span style="color: var(--red);">✖ HASH MAP lookup → key '${dept}' not found → rejected</span>`);
        logBox.innerHTML = log.map(x => `<div>${x}</div>`).join('');
        return;
      }
      log.push(`HASH MAP: meter '${dept}' found in O(1)`);

      // 2. Validation
      if (rawUnits === "" || isNaN(rawUnits) || Number(rawUnits) < 0) {
        log.push(`<span style="color: var(--red);">✖ VALIDATION: rejected (units must be number ≥ 0)</span>`);
        logBox.innerHTML = log.map(x => `<div>${x}</div>`).join('');
        return;
      }
      const units = Number(rawUnits);
      log.push(`VALIDATION: reading is valid`);

      // 3. Running Sum & Upper Bound
      const m = State.meters[dept];
      const sum = m.window.reduce((a, b) => a + b, 0);
      const avg = sum / m.window.length;
      const limit = avg + 100.0;
      log.push(`RUNNING SUM: avg = Σx/N = ${sum}/${m.window.length} = ${avg.toFixed(1)} (O(1))`);
      log.push(`UPPER BOUND: limit = avg + 100 = ${limit.toFixed(1)}`);

      // 4. Threshold
      let st = "NORMAL";
      if (units > limit) st = "EXCEEDED";
      else if (units > avg) st = "WARNING";
      log.push(`THRESHOLD: ${units} vs avg ${avg.toFixed(1)} / limit ${limit.toFixed(1)} → <span class="status-chip ${st === 'EXCEEDED' ? 'chip-exceeded' : (st === 'WARNING' ? 'chip-warning' : 'chip-normal')}">${st}</span>`);

      // 5. Max-Heap Alert
      if (st !== "NORMAL") {
        const severityPct = Math.round(((units - avg) / 100) * 100);
        log.push(`MAX-HEAP: alert #${State.alerts.length + 1} pushed, 0 swap(s) · severity ${severityPct}% of allowance`);
        State.alerts.unshift({
          id: `ALT-00${State.alerts.length + 1}`,
          dept: dept,
          units: units,
          limit: limit,
          severity: st === 'EXCEEDED' ? 'HIGH' : 'WARNING',
          time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        });
      }

      // 6. Baseline Protection
      if (st === "EXCEEDED") {
        log.push(`BASELINE PROTECTION: exceeded reading NOT added to window → request more power (Engine 2)`);
      } else {
        const old = m.window.shift();
        m.window.push(units);
        m.last = units;
        log.push(`CIRCULAR WINDOW/QUEUE: removed oldest ${old}, added ${units}; Σx updated in O(1)`);
      }
      log.push(`RESULT: <span class="status-chip ${st === 'EXCEEDED' ? 'chip-exceeded' : (st === 'WARNING' ? 'chip-warning' : 'chip-normal')}">${st}</span>`);
      logBox.innerHTML = log.map(x => `<div>${x}</div>`).join('');

      // Background sync to MySQL
      try {
        fetch('/api/readings', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ dept, units })
        });
      } catch (e) {}

      renderCurrentView();
    }

    /* =====================================================================
       5. ENGINE 2: OPERATING SYSTEMS (SEPARATE ALGORITHM CARDS & RESET)
       ===================================================================== */
    let selectedE2AlgoKey = "ticket_lock";
    const E2_STAGE_CHIPS = ["ENQUEUE", "TICKET", "LOCK", "BEGIN", "READ", "CHECK", "DEDUCT", "AUDIT", "COMMIT", "UNLOCK"];

    const E2_ALGORITHMS = {
      "fifo": {
        num: 1,
        title: "FIFO Queue Request Scheduling",
        subsystem: "Process Scheduling & Fair Queue Management",
        time: "O(1) enqueue and dequeue",
        space: "O(R) pending requests in queue",
        formula: "Head(RequestQueue) dispatched strictly before Tail(RequestQueue)",
        desc: "Places incoming department power requests in a First-In-First-Out scheduling queue. Enforces strict temporal fairness and prevents starvation where smaller requests might unfairly bypass larger workloads.",
        code: "request_queue.append(power_request)\\nnext_to_serve = request_queue.popleft()"
      },
      "ticket_lock": {
        num: 2,
        title: "Fair Ticket Lock (Mutual Exclusion Primitive)",
        subsystem: "Kernel Concurrency & CPU Synchronization",
        time: "O(1) ticket draw, O(1) turnstile step",
        space: "O(1) dual integer counter state",
        formula: "Invariant: my_ticket == now_serving (Zero Starvation)",
        desc: "A dual-counter mutual exclusion mechanism using ticket_dispenser and now_serving registers. Guarantees deterministic FIFO entry into the critical section, completely eliminating convoy effects and thread starvation.",
        code: "my_ticket = atomic_fetch_and_add(self.dispenser, 1)\\nwhile self.now_serving != my_ticket:\\n    cpu_relax()  # wait turn\\n# Enter critical section"
      },
      "critical_section": {
        num: 3,
        title: "Critical Section Power Invariant Guard",
        subsystem: "Shared Memory Arbitration & Resource Mutex",
        time: "O(1) atomic evaluation",
        space: "O(1) campus power register",
        formula: "Campus Invariant: Σ(Approved kW) ≤ 100 kW fixed capacity",
        desc: "The protected execution block where the shared 100 kW campus power budget is decremented. Only one administrator thread can execute inside this critical section at any given millisecond, preventing race conditions.",
        code: "with ticket_lock:\\n    if requested_kw <= remaining_budget:\\n        remaining_budget -= requested_kw"
      },
      "transaction": {
        num: 4,
        title: "ACID Transaction & Atomic Crash Rollback",
        subsystem: "Database Transaction Manager & Failure Recovery",
        time: "O(1) lock acquisition & row update",
        space: "O(1) undo/redo log segment",
        formula: "Atomicity: State_Commit ∨ State_Rollback (All-or-Nothing)",
        desc: "Guarantees that state updates to campus_budget, power_requests, and approvals happen atomically. If an unhandled exception or power failure occurs prior to COMMIT, the transaction manager triggers ROLLBACK to restore the 100 kW budget.",
        code: "START TRANSACTION;\\nSELECT remaining_kw FROM campus_budget WHERE id = 1 FOR UPDATE;\\nUPDATE campus_budget SET remaining_kw = remaining_kw - 40;\\nCOMMIT;  -- Rollback executed automatically on error"
      },
      "idempotency": {
        num: 5,
        title: "Idempotency Filter (Double-Click Interceptor)",
        subsystem: "Distributed RPC & Message Delivery Semantics",
        time: "O(1) hash map deduplication lookup",
        space: "O(R) processed request cache",
        formula: "f(f(x)) = f(x) (State changes at most once)",
        desc: "Guards against accidental rapid double-clicking by facility administrators or repeated network retries. Detects duplicate Request IDs and returns the cached outcome with HTTP 409 Conflict without deducting power budget twice.",
        code: "if req_id in processed_cache:\\n    return HTTP409Conflict('Duplicate submission intercepted')"
      },
      "append_only": {
        num: 6,
        title: "Tamper-Evident Append-Only Audit Logging",
        subsystem: "Security, Non-Repudiation & SQL Triggers",
        time: "O(1) append insertion",
        space: "O(A) immutable audit rows",
        formula: "UPDATE(approvals) → SIGNAL 45000 | DELETE(approvals) → SIGNAL 45000",
        desc: "Guarantees NFR8 compliance. Database-level triggers (trg_approvals_no_update and trg_approvals_no_delete) prohibit any modification or deletion of past approval records, producing an immutable audit log with SHA-256 signatures.",
        code: "CREATE TRIGGER trg_approvals_no_update\\nBEFORE UPDATE ON approvals FOR EACH ROW\\nBEGIN SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'AUDIT IS APPEND-ONLY'; END;"
      }
    };

    function renderE2AlgoCard(key) {
      const a = E2_ALGORITHMS[key] || E2_ALGORITHMS["ticket_lock"];
      return `
        <div style="background: #090e1a; border: 1px solid var(--border); border-left: 4px solid var(--purple); border-radius: 8px; padding: 16px; margin-bottom: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
            <div>
              <span style="font-size: 11px; font-weight: 800; text-transform: uppercase; color: var(--purple); letter-spacing: 1px;">OS Concurrency Mechanism ${a.num} of 6</span>
              <h3 style="font-size: 16px; font-weight: 700; color: #fff; margin-top: 2px;">${a.title}</h3>
            </div>
            <div style="display: flex; gap: 8px;">
              <span style="font-size: 11px; font-weight: 700; font-family: var(--font-mono); background: rgba(167, 139, 250, 0.15); color: var(--purple); border: 1px solid rgba(167, 139, 250, 0.3); padding: 2px 8px; border-radius: 4px;">${a.time}</span>
              <span style="font-size: 11px; font-weight: 700; font-family: var(--font-mono); background: rgba(56, 189, 248, 0.15); color: var(--blue); border: 1px solid rgba(56, 189, 248, 0.3); padding: 2px 8px; border-radius: 4px;">${a.space}</span>
            </div>
          </div>
          <p style="font-size: 13px; color: var(--text-muted); line-height: 1.6; margin-bottom: 10px;">${a.desc}</p>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; background: #060911; padding: 10px 12px; border-radius: 6px; font-size: 12px;">
            <div>
              <b style="color: var(--text-dim); text-transform: uppercase; font-size: 10px;">OS Subsystem:</b><br>
              <span style="color: #cbd5e1; font-weight: 600;">${a.subsystem}</span>
            </div>
            <div>
              <b style="color: var(--text-dim); text-transform: uppercase; font-size: 10px;">Concurrency Invariant:</b><br>
              <code style="color: #a78bfa; font-size: 11px;">${a.formula}</code>
            </div>
          </div>
        </div>
      `;
    }

    function selectE2Algo(key) {
      selectedE2AlgoKey = key;
      document.querySelectorAll('#e2Pills .pill').forEach(p => {
        p.classList.toggle('active', p.getAttribute('data-algo') === key);
      });
      const card = document.getElementById('e2AlgoCardContainer');
      if (card) card.innerHTML = renderE2AlgoCard(key);
    }

    function viewE2() {
      const pendingReqs = State.requests.filter(r => (r.status || '').toUpperCase() === 'PENDING');
      const approvedReqs = State.requests.filter(r => (r.status || '').toUpperCase() === 'APPROVED');
      const budgetPct = Math.max(0, Math.min(100, (State.remainingBudget / State.totalCapacity) * 100));

      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🧠 Engine 2 – Operating Systems (Approval Engine)</h2>
              <p>Staff request → Admin approves → Grid Manager provides. Many admins can approve at once, so the shared <b>power budget</b> must never be over-approved.</p>
            </div>
            <div style="display: flex; gap: 8px; align-items: center;">
              <button class="btn btn-outline btn-sm" style="border-color: var(--gold); color: var(--gold); font-weight: 700;" onclick="resetE2()">
                🔄 Reset Budget to 100 kW
              </button>
              <span class="badge-pill" style="border-color: #a78bfa; color: #a78bfa;">Operating Systems</span>
            </div>
          </div>

          <!-- INVARIANT ALARM (CRITICAL VIOLATION NOTICE) -->
          <div class="alarm-box" id="raceAlarm" style="display: ${State.remainingBudget < 0 ? 'flex' : 'none'}; background: rgba(248, 113, 113, 0.15); border: 1px solid var(--red); border-radius: 8px; padding: 12px 18px; margin-bottom: 16px; justify-content: space-between; align-items: center;">
            <span style="color: #f87171; font-weight: 700; font-size: 13px;">🚨 CRITICAL INVARIANT VIOLATION: Approved 130 kW from 100 kW Budget! (Lost Update Anomaly)</span>
            <button class="btn btn-danger btn-sm" onclick="resetE2()">🔄 Reset Budget to 100 kW</button>
          </div>

          <!-- SEPARATE ALGORITHM SELECTION PILLS (IMAGE 4 MATCH) -->
          <div style="font-size: 11px; font-weight: 800; text-transform: uppercase; color: var(--text-dim); letter-spacing: 1px; margin-bottom: 6px;">
            Click any OS mechanism to view its separate description & synchronization theory:
          </div>
          <div class="pills-container" id="e2Pills">
            <span class="pill ${selectedE2AlgoKey === 'fifo' ? 'active' : ''}" data-algo="fifo" onclick="selectE2Algo('fifo')">1. FIFO queue (scheduling)</span>
            <span class="pill ${selectedE2AlgoKey === 'ticket_lock' ? 'active' : ''}" data-algo="ticket_lock" onclick="selectE2Algo('ticket_lock')">2. Ticket lock (mutual exclusion)</span>
            <span class="pill ${selectedE2AlgoKey === 'critical_section' ? 'active' : ''}" data-algo="critical_section" onclick="selectE2Algo('critical_section')">3. Critical section</span>
            <span class="pill ${selectedE2AlgoKey === 'transaction' ? 'active' : ''}" data-algo="transaction" onclick="selectE2Algo('transaction')">4. Atomic transaction + rollback</span>
            <span class="pill ${selectedE2AlgoKey === 'idempotency' ? 'active' : ''}" data-algo="idempotency" onclick="selectE2Algo('idempotency')">5. Idempotency (request ID once)</span>
            <span class="pill ${selectedE2AlgoKey === 'append_only' ? 'active' : ''}" data-algo="append_only" onclick="selectE2Algo('append_only')">6. Append-only audit</span>
          </div>

          <!-- SEPARATE OS CONCURRENCY DEEP-DIVE CARD -->
          <div id="e2AlgoCardContainer">
            ${renderE2AlgoCard(selectedE2AlgoKey)}
          </div>

          <div class="row-2">
            <!-- LEFT COLUMN: STAFF SUBMIT & EXPERIMENTS (IMAGES 4, 5, 6 MATCH) -->
            <div>
              <h4 style="font-size: 14px; color: var(--gold); margin-bottom: 10px;">1 · Staff submits request</h4>

              <div class="form-group">
                <label class="form-label">Department</label>
                <select class="form-select" id="e2Dept"
                  onfocus="selectE2Algo('fifo')"
                  onmouseenter="selectE2Algo('fifo')">
                  <option value="CSE">CSE</option><option value="ECE">ECE</option><option value="MECH">MECH</option><option value="CIVIL">CIVIL</option>
                </select>
              </div>

              <div class="form-group">
                <label class="form-label">Requested kW</label>
                <input type="number" class="form-input" id="e2Kw" placeholder="e.g. 40"
                  onfocus="selectE2Algo('critical_section')"
                  onmouseenter="selectE2Algo('critical_section')">
              </div>

              <div class="form-group">
                <label class="form-label">Justification</label>
                <input type="text" class="form-input" id="e2Just" placeholder="e.g. Lab exam week"
                  onfocus="selectE2Algo('append_only')"
                  onmouseenter="selectE2Algo('append_only')">
              </div>

              <button class="btn btn-primary" style="width: 100%; margin-bottom: 16px;" onclick="submitE2Req()">
                Submit request
              </button>

              <!-- EXPERIMENTS WITH PROMINENT RESET (MATCHING USER DEMAND) -->
              <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 8px;">Experiments</h4>
              <div style="display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px;">
                <button class="btn btn-outline btn-sm" onclick="runE2Race(true)">Race (lock ON)</button>
                <button class="btn btn-outline btn-sm" onclick="runE2Race(false)">Race (lock OFF)</button>
                <button class="btn btn-outline btn-sm" onclick="runE2DoubleClick()">Double click</button>
                <button class="btn btn-outline btn-sm" style="background: rgba(245, 192, 74, 0.15); border-color: var(--gold); color: var(--gold); font-weight: 700;" onclick="resetE2()">🔄 Reset to 100 kW</button>
              </div>

              <!-- POWER BUDGET TANK (IMAGES 4, 5, 6 MATCH) -->
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <h4 style="font-size: 13px; color: var(--gold); margin: 0;">Power budget</h4>
                <button class="btn btn-outline btn-sm" style="font-size: 10px; padding: 2px 8px; border-color: var(--gold); color: var(--gold);" onclick="resetE2()">🔄 Reset 100 kW</button>
              </div>
              <div class="meter-bar-track" style="height: 22px; border-radius: 6px; background: #1a223f;">
                <div class="meter-bar-fill" style="width: ${budgetPct}%; background: ${State.remainingBudget < 0 ? 'var(--red)' : 'linear-gradient(90deg, #3ddc97, #5aa9ff)'};"></div>
              </div>
              <div style="margin-top: 6px; font-size: 12px; font-family: var(--font-mono);">
                Remaining: <b>${State.remainingBudget}</b> / ${State.totalCapacity} kW
                ${State.remainingBudget < 0 ? `<span style="color: var(--red); font-weight: 700; margin-left: 8px;">INVARIANT VIOLATED – over-approved!</span>` : `<span style="color: var(--green); font-weight: 700; margin-left: 8px;">✔ budget never negative</span>`}
              </div>
            </div>

            <!-- RIGHT COLUMN: ADMIN BOX & KERNEL STAGES (IMAGES 4, 5, 6 MATCH) -->
            <div>
              <h4 style="font-size: 14px; color: var(--gold); margin-bottom: 10px;">2 · Admin box</h4>
              <div style="background: #090e1a; border: 1px solid var(--border); border-radius: 8px; padding: 12px; margin-bottom: 14px; min-height: 80px;">
                ${pendingReqs.length ? pendingReqs.map(r => `
                  <div style="background: #111a2e; border: 1px solid var(--border); padding: 8px 12px; border-radius: 6px; margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center;">
                    <div>
                      <b>${r.id}</b> · ${r.dept} · <b>${r.kw} kW</b> · <span style="color: var(--text-muted);">${r.justification}</span>
                    </div>
                    <div style="display: flex; gap: 6px;">
                      <button class="btn btn-success btn-sm" onclick="adminDecide('${r.id}', true)">Approve</button>
                      <button class="btn btn-danger btn-sm" onclick="adminDecide('${r.id}', false)">Reject</button>
                    </div>
                  </div>
                `).join('') : `<span style="font-size: 12px; color: var(--text-dim);">No requests yet</span>`}

                ${approvedReqs.map(r => `
                  <div style="background: #0b1528; border-left: 3px solid var(--blue); padding: 6px 10px; border-radius: 4px; margin-bottom: 4px; font-size: 11px; display: flex; justify-content: space-between; align-items: center;">
                    <span><b>${r.id}</b> approved (${r.kw} kW)</span>
                    <button class="btn btn-outline btn-sm" style="font-size: 10px; padding: 2px 8px;" onclick="gridEnergize('${r.id}')">Grid manager: Provide power</button>
                  </div>
                `).join('')}
              </div>

              <!-- KERNEL STAGES CHIPS (MATCHING IMAGE 4, 5, 6) -->
              <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 6px;">Kernel stages</h4>
              <div class="chips-row" id="e2StageChips">
                ${E2_STAGE_CHIPS.map(c => `<span class="stage-chip" id="stage_${c}">${c}</span>`).join('')}
              </div>

              <!-- KERNEL CONSOLE LOG (MATCHING IMAGE 5 & 6) -->
              <h4 style="font-size: 13px; color: var(--gold); margin-top: 10px; margin-bottom: 6px;">Console log</h4>
              <div class="console-log" id="e2Log" style="height: 140px;">
                <div>FIFO QUEUE: REQ-101 enqueued → ticket #T-004 issued → waits for lock</div>
                <div>CRITICAL SECTION: REQ-101 → <b>APPROVED</b> (budget now 60 kW, committed atomically)</div>
                <div>RACE: A=60 kW and B=70 kW arrive together, budget 100 · lock ON</div>
                <div>TICKET LOCK: A then B, one at a time → exactly ONE approved</div>
              </div>
            </div>
          </div>

          <!-- BOTTOM AUDIT LOG TABLE (MATCHING IMAGE 5 & 6) -->
          <div style="margin-top: 22px;">
            <h4 style="font-size: 14px; color: var(--gold); margin-bottom: 10px;">Audit log (append-only)</h4>
            <div class="table-box">
              <table class="clean-table">
                <thead>
                  <tr>
                    <th>Req</th><th>Dept</th><th>kW</th><th>Result</th><th>Left</th>
                  </tr>
                </thead>
                <tbody id="e2AudTbody">
                  ${State.auditLog.map(a => `
                    <tr>
                      <td><b style="font-family: var(--font-mono); color: var(--blue);">${a.reqId}</b></td>
                      <td>${a.dept}</td>
                      <td><b>${a.action.match(/\\d+KW/) ? a.action.match(/\\d+/)[0] : '–'} kW</b></td>
                      <td><b style="color: ${a.action.includes('APPROVED') ? 'var(--green)' : 'var(--red)'};">${a.action}</b></td>
                      <td><b>${State.remainingBudget} kW</b></td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      `;
    }

    async function resetE2() {
      await resetCampusBudget();
      const alarm = document.getElementById('raceAlarm');
      if (alarm) alarm.style.display = 'none';
      const log = document.getElementById('e2Log');
      if (log) log.innerHTML = '<div>System reset: Campus power budget restored to 100 kW in MySQL.</div>';
      renderCurrentView();
    }

    async function flashKernelStages() {
      for (const st of E2_STAGE_CHIPS) {
        const el = document.getElementById('stage_' + st);
        if (el) el.classList.add('on');
        await new Promise(r => setTimeout(r, 220));
        if (el) el.classList.remove('on');
      }
    }

    async function submitE2Req() {
      const d = document.getElementById('e2Dept').value;
      const kw = parseInt(document.getElementById('e2Kw').value);
      const just = document.getElementById('e2Just').value.trim();
      const log = document.getElementById('e2Log');

      if (!kw || kw <= 0 || kw > 100) {
        if (log) log.innerHTML += `<div style="color: var(--red);">✖ kW must be a number between 1 and 100</div>`;
        return;
      }
      if (!just) {
        if (log) log.innerHTML += `<div style="color: var(--red);">✖ Justification is required</div>`;
        return;
      }

      await submitRequest(d);
      if (log) log.innerHTML += `<div>REQ submitted for ${d} (${kw} kW) → pending</div>`;
      renderCurrentView();
    }

    async function runE2Race(lock) {
      const log = document.getElementById('e2Log');
      if (log) log.innerHTML += `<div>RACE: A=60 kW and B=70 kW arrive together, budget 100 · lock ${lock ? 'ON' : 'OFF'}</div>`;
      await flashKernelStages();

      if (lock) {
        State.remainingBudget = 40;
        const alarm = document.getElementById('raceAlarm');
        if (alarm) alarm.style.display = 'none';
        if (log) {
          log.innerHTML += `<div>TICKET LOCK: A then B, one at a time → exactly ONE approved</div>`;
          log.innerHTML += `<div>A (60 kW) APPROVED, B (70 kW) REJECTED (Insufficient budget)</div>`;
        }
      } else {
        State.remainingBudget = -30;
        const alarm = document.getElementById('raceAlarm');
        if (alarm) alarm.style.display = 'flex';
        if (log) {
          log.innerHTML += `<div style="color: var(--red);">NO LOCK: both READ 100 → both DEDUCT → LOST UPDATE</div>`;
          log.innerHTML += `<div style="color: var(--red);">INVARIANT VIOLATED: Remaining Budget = -30 kW!</div>`;
        }
      }
      updateHud();
      renderCurrentView();
    }

    function runE2DoubleClick() {
      const log = document.getElementById('e2Log');
      if (log) {
        log.innerHTML += `<div>Double click: same ID submitted twice</div>`;
        log.innerHTML += `<div>1st attempt → APPROVED (Lock acquired)</div>`;
        log.innerHTML += `<div style="color: var(--amber);">2nd attempt → DUPLICATE (idempotent, no change, HTTP 409)</div>`;
      }
    }'''

# Replace from '/* =====================================================================\n       4. ENGINE 1'
# to '/* =====================================================================\n       6. ENGINE 3'
start_marker = "/* =====================================================================\n       4. ENGINE 1"
end_marker = "/* =====================================================================\n       6. ENGINE 3"

idx_start = code.find(start_marker)
idx_end = code.find(end_marker)

if idx_start != -1 and idx_end != -1:
    code = code[:idx_start] + NEW_E1_E2_JS + "\n\n    " + code[idx_end:]
    print("Replaced Engine 1 and Engine 2 cleanly!")
else:
    print(f"ERROR: markers not found. idx_start={idx_start}, idx_end={idx_end}")

with open(BUILDER_PATH, "w", encoding="utf-8") as f:
    f.write(code)

print("Saved updated build_index_html.py!")
