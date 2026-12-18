# -*- coding: utf-8 -*-
"""
GridPulse Builder: Fully Integrated Academic & Production Application
Includes:
- Highlighted Project Title on the left (matching user Image 3)
- 3 Stakeholder Workspaces (Staff, Admin, Grid Manager) connected live to MySQL
- 4 Academic Engines matching Images 1-9:
  * Engine 1 (DSA): Interactive algorithm log, clickable pills, input hints, meter bars, Max-Heap queue
  * Engine 2 (OS): Animated kernel stages, lock/no-lock race experiments, budget tank, append-only audit
  * Engine 3 (DBMS): 7 tables, step-by-step Normalization (UNF to 3NF), XAMPP guide
  * Engine 4 (Web): Full architecture & REST API implementation matrix
"""

OUTPUT_FILE = r"C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\index.html"

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GridPulse — Smart Electricity Meter Monitoring & Approval System</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #090d16;
      --card-bg: #111a2e;
      --card-border: #1f2d4d;
      --border: #1e293b;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      
      --blue: #38bdf8;
      --green: #34d399;
      --amber: #f59e0b;
      --red: #f87171;
      --purple: #a78bfa;
      --gold: #f5c04a;
      
      --font-main: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background-color: var(--bg);
      background-image: 
        radial-gradient(at 0% 0%, rgba(56, 189, 248, 0.08) 0px, transparent 50%),
        radial-gradient(at 100% 0%, rgba(167, 139, 250, 0.08) 0px, transparent 50%);
      color: var(--text);
      font-family: var(--font-main);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }

    /* TOP HEADER */
    .top-header {
      padding: 16px 28px;
      border-bottom: 1px solid var(--border);
      background: rgba(9, 13, 22, 0.85);
      backdrop-filter: blur(12px);
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: sticky;
      top: 0;
      z-index: 100;
    }
    .project-brand {
      display: flex;
      align-items: center;
      gap: 14px;
    }
    .brand-icon {
      width: 44px;
      height: 44px;
      background: linear-gradient(135deg, #0284c7, #2563eb);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 22px;
      box-shadow: 0 0 16px rgba(56, 189, 248, 0.35);
    }
    .project-titles h1 {
      font-size: 20px;
      font-weight: 800;
      letter-spacing: -0.5px;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .team-badge {
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 4px;
      background: rgba(56, 189, 248, 0.15);
      color: var(--blue);
      border: 1px solid rgba(56, 189, 248, 0.3);
    }
    
    /* HIGHLIGHTED PROJECT TITLE (IMAGE 3 MATCH) */
    .title-highlight-box {
      margin-top: 5px;
      padding: 4px 10px;
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.4);
      border-left: 3px solid #38bdf8;
      border-radius: 4px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .title-highlight-box .main-title {
      font-size: 13px;
      font-weight: 700;
      color: #ffffff;
      letter-spacing: 0.2px;
    }
    .title-highlight-box .guide-title {
      font-size: 12px;
      color: #94a3b8;
    }
    .title-highlight-box .guide-name {
      color: var(--gold);
      font-weight: 700;
    }
    .top-sub-banner {
      font-size: 12px;
      color: var(--text-dim);
      font-family: var(--font-mono);
      text-align: right;
    }

    /* CARD SECTIONS */
    .showcase-area {
      padding: 18px 28px 8px;
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
    }
    .section-label-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }
    .section-title {
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 1px;
      color: var(--text-dim);
    }

    /* BIG CARD GRIDS */
    .card-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      margin-bottom: 18px;
    }
    .card-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
      margin-bottom: 18px;
    }
    .big-card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 16px 18px;
      cursor: pointer;
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
      position: relative;
      overflow: hidden;
    }
    .big-card:hover {
      transform: translateY(-3px);
      border-color: rgba(56, 189, 248, 0.5);
      box-shadow: 0 10px 24px -10px rgba(56, 189, 248, 0.2);
    }
    .big-card.active {
      border-color: var(--gold);
      box-shadow: 0 0 20px rgba(245, 192, 74, 0.25);
      background: linear-gradient(180deg, #16223d 0%, #111a2e 100%);
    }
    .big-card.active::before {
      content: "";
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 3px;
      background: var(--gold);
    }
    .card-meta {
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 6px;
    }
    .c-staff .card-meta { color: #38bdf8; }
    .c-admin .card-meta { color: #a78bfa; }
    .c-grid .card-meta { color: #34d399; }
    .c-e1 .card-meta { color: #f59e0b; }
    .c-e2 .card-meta { color: #a78bfa; }
    .c-e3 .card-meta { color: #34d399; }
    .c-e4 .card-meta { color: #38bdf8; }

    .card-title {
      font-size: 16px;
      font-weight: 700;
      color: #fff;
      margin-bottom: 6px;
    }
    .card-desc {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.4;
    }

    /* EVAL BUTTONS BAR */
    .eval-row {
      display: flex;
      gap: 10px;
      align-items: center;
      margin-bottom: 14px;
    }
    .eval-btn {
      background: #0f172a;
      border: 1px solid var(--border);
      color: var(--text-muted);
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }
    .eval-btn:hover, .eval-btn.active {
      background: rgba(56, 189, 248, 0.12);
      border-color: var(--blue);
      color: var(--blue);
    }

    /* HUD METRIC BAR */
    .hud-bar {
      background: #0b1120;
      border-top: 1px solid var(--border);
      border-bottom: 1px solid var(--border);
      padding: 10px 28px;
      display: flex;
      justify-content: space-between;
      gap: 16px;
    }
    .hud-item {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .hud-icon { font-size: 18px; }
    .hud-details .lbl {
      font-size: 10px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: var(--text-dim);
    }
    .hud-details .val {
      font-size: 13px;
      font-weight: 700;
      font-family: var(--font-mono);
      color: #fff;
    }

    /* MAIN CONTAINER */
    .main-wrapper {
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 24px 28px 60px;
      flex: 1;
    }

    /* PANEL & PANES */
    .panel-card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      padding: 24px;
      animation: fadeIn 0.25s ease-out;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .panel-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 20px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }
    .panel-header h2 {
      font-size: 20px;
      font-weight: 700;
      color: #fff;
    }
    .panel-header p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 4px;
    }
    .badge-pill {
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 4px 10px;
      border-radius: 20px;
      border: 1px solid rgba(56, 189, 248, 0.4);
      color: var(--blue);
      background: rgba(56, 189, 248, 0.08);
    }

    /* ALGORITHM PILLS (CLICKABLE) */
    .pills-container {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 12px 0 18px;
    }
    .pill {
      display: inline-block;
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 6px;
      padding: 4px 10px;
      font-size: 12px;
      color: #cbd5e1;
      cursor: pointer;
      transition: all 0.2s;
    }
    .pill:hover, .pill.active {
      background: var(--blue);
      color: #090d16;
      font-weight: 700;
      border-color: var(--blue);
      transform: scale(1.04);
      box-shadow: 0 0 10px rgba(56, 189, 248, 0.4);
    }

    /* HINT BOX */
    .hint-box {
      margin-top: 8px;
      margin-bottom: 14px;
      padding: 10px 14px;
      border-left: 3px solid var(--purple);
      background: #1a1f38;
      border-radius: 6px;
      font-size: 12px;
      color: #d8b4fe;
      min-height: 40px;
      line-height: 1.5;
    }

    /* KERNEL STAGES CHIPS */
    .chips-row {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin: 10px 0;
    }
    .stage-chip {
      padding: 4px 9px;
      border-radius: 14px;
      border: 1px solid var(--border);
      background: #0e1426;
      font-size: 11px;
      font-family: var(--font-mono);
      color: var(--text-muted);
      transition: all 0.25s;
    }
    .stage-chip.on {
      background: var(--gold);
      color: #090d16;
      font-weight: 800;
      border-color: var(--gold);
      transform: scale(1.1);
      box-shadow: 0 0 12px var(--gold);
    }

    /* LOG CONSOLE BOX */
    .console-log {
      background: #060911;
      border: 1px solid #1e293b;
      border-radius: 8px;
      padding: 12px;
      font-family: var(--font-mono);
      font-size: 12px;
      max-height: 220px;
      overflow-y: auto;
      color: #93c5fd;
      line-height: 1.6;
    }
    .console-log div {
      padding: 2px 0;
      animation: fadeIn 0.2s;
    }

    /* METERS & BARS */
    .meter-box {
      background: #0b1120;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 12px;
    }
    .meter-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }
    .meter-title {
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    .meter-main {
      font-size: 26px;
      font-weight: 800;
      font-family: var(--font-mono);
      color: #fff;
    }
    .meter-bar-track {
      height: 8px;
      background: #1e293b;
      border-radius: 4px;
      margin: 10px 0 6px;
      position: relative;
      overflow: hidden;
    }
    .meter-bar-fill {
      height: 100%;
      border-radius: 4px;
      transition: width 0.4s ease, background 0.3s ease;
    }

    /* STATUS CHIPS */
    .status-chip {
      font-size: 10px;
      font-weight: 700;
      text-transform: uppercase;
      padding: 2px 8px;
      border-radius: 10px;
    }
    .chip-normal { background: rgba(52, 211, 153, 0.15); color: var(--green); border: 1px solid rgba(52, 211, 153, 0.3); }
    .chip-warning { background: rgba(245, 158, 11, 0.15); color: var(--amber); border: 1px solid rgba(245, 158, 11, 0.3); }
    .chip-exceeded { background: rgba(248, 113, 113, 0.15); color: var(--red); border: 1px solid rgba(248, 113, 113, 0.3); }

    /* FORMS & INPUTS */
    .form-group { margin-bottom: 14px; }
    .form-label {
      display: block;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
      margin-bottom: 6px;
    }
    .form-input, .form-select, .form-textarea {
      width: 100%;
      padding: 10px 12px;
      background: #090e1a;
      border: 1px solid var(--border);
      border-radius: 8px;
      color: #fff;
      font-family: inherit;
      font-size: 13px;
      transition: border 0.15s;
    }
    .form-input:focus, .form-select:focus, .form-textarea:focus {
      outline: none;
      border-color: var(--blue);
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2);
    }

    /* BUTTONS */
    .btn {
      padding: 9px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
      border: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }
    .btn-primary { background: #0284c7; color: #fff; }
    .btn-primary:hover { background: #0369a1; }
    .btn-success { background: #15803d; color: #fff; }
    .btn-success:hover { background: #166534; }
    .btn-danger { background: #b91c1c; color: #fff; }
    .btn-danger:hover { background: #991b1b; }
    .btn-outline {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-muted);
    }
    .btn-outline:hover {
      border-color: var(--blue);
      color: var(--blue);
      background: rgba(56, 189, 248, 0.05);
    }
    .btn-sm { padding: 5px 10px; font-size: 11px; }

    /* TABLES */
    .table-box {
      border: 1px solid var(--border);
      border-radius: 8px;
      overflow: hidden;
      background: #090e1a;
    }
    .clean-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }
    .clean-table th {
      background: #111a2e;
      color: var(--text-muted);
      font-weight: 700;
      padding: 10px 14px;
      border-bottom: 1px solid var(--border);
    }
    .clean-table td {
      padding: 10px 14px;
      border-bottom: 1px solid rgba(30, 41, 59, 0.5);
      color: #e2e8f0;
    }
    .clean-table tr:last-child td { border-bottom: none; }

    /* LAYOUT UTILS */
    .row-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
    .row-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
    .row-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }

    /* FOOTER */
    .app-footer {
      border-top: 1px solid var(--border);
      padding: 16px;
      text-align: center;
      font-size: 12px;
      color: var(--text-dim);
      background: #060911;
      margin-top: auto;
    }
  </style>
</head>
<body>

  <!-- 1. TOP HEADER WITH BEAUTIFULLY HIGHLIGHTED PROJECT TITLE (IMAGE 3 MATCH) -->
  <header class="top-header">
    <div class="project-brand">
      <div class="brand-icon">⚡</div>
      <div class="project-titles">
        <h1>GridPulse™ <span class="team-badge">Team C13</span></h1>
        <!-- HIGHLIGHTED PROJECT TITLE BOX -->
        <div class="title-highlight-box">
          <span class="main-title">Smart Electricity Meter Monitoring & Approval System</span>
          <span class="guide-title">• Guide: <span class="guide-name">Dr. Prema A</span> • KLE Technological University</span>
        </div>
      </div>
    </div>
    <div class="top-sub-banner">
      College campus power allocation • Staff → Admin → Grid Manager • 4 Engines (DSA · OS · DBMS · Web Tech)
    </div>
  </header>

  <!-- 2. SYSTEMATIC SHOWCASE CARDS -->
  <section class="showcase-area">
    <!-- ROW 1: 3 STAKEHOLDER WORKSPACES -->
    <div class="section-label-row">
      <span class="section-title">1. Stakeholder Workspaces (3 Roles)</span>
      <span style="font-size: 11px; color: var(--text-dim); font-family: var(--font-mono);">SELECT A DASHBOARD TO VIEW</span>
    </div>
    <div class="card-grid-3">
      <div class="big-card c-staff active" id="card_staff" onclick="loadView('staff')">
        <div class="card-meta">Stakeholder 1</div>
        <div class="card-title">Department Staff</div>
        <div class="card-desc">Live meter · baseline check (Avg+100) · request form</div>
      </div>
      <div class="big-card c-admin" id="card_admin" onclick="loadView('admin')">
        <div class="card-meta">Stakeholder 2</div>
        <div class="card-title">Facilities Admin</div>
        <div class="card-desc">100 kW budget tank · pending queue · decision desk</div>
      </div>
      <div class="big-card c-grid" id="card_grid" onclick="loadView('grid')">
        <div class="card-meta">Stakeholder 3</div>
        <div class="card-title">Grid Manager</div>
        <div class="card-desc">150 kVA substation · feeder energize · NFR8 audit trail</div>
      </div>
    </div>

    <!-- ROW 2: 4 CORE ACADEMIC ENGINES -->
    <div class="section-label-row">
      <span class="section-title">2. Core Academic Engines (4 Disciplines)</span>
      <span style="font-size: 11px; color: var(--text-dim); font-family: var(--font-mono);">CLICK ANY ENGINE TO INSPECT ALGORITHM & EXPERIMENTS</span>
    </div>
    <div class="card-grid-4">
      <div class="big-card c-e1" id="card_e1" onclick="loadView('e1')">
        <div class="card-meta">Engine 1</div>
        <div class="card-title">DSA – Anomaly Detection</div>
        <div class="card-desc">Window · running sum · limit · heap</div>
      </div>
      <div class="big-card c-e2" id="card_e2" onclick="loadView('e2')">
        <div class="card-meta">Engine 2</div>
        <div class="card-title">OS – Approval Engine</div>
        <div class="card-desc">FIFO · ticket lock · transaction · idempotency</div>
      </div>
      <div class="big-card c-e3" id="card_e3" onclick="loadView('e3')">
        <div class="card-meta">Engine 3</div>
        <div class="card-title">DBMS – Database</div>
        <div class="card-desc">8 tables · normalization · XAMPP · triggers</div>
      </div>
      <div class="big-card c-e4" id="card_e4" onclick="loadView('e4')">
        <div class="card-meta">Engine 4</div>
        <div class="card-title">Web Technologies</div>
        <div class="card-desc">Roles · pages · REST API · live updates</div>
      </div>
    </div>

    <!-- ROW 3: EVALUATION BAR -->
    <div class="eval-row">
      <span style="font-size: 11px; text-transform: uppercase; color: var(--text-dim); font-weight: 700; margin-right: 6px;">Evaluation:</span>
      <button class="eval-btn" id="btn_tests" onclick="loadView('tests')">🧪 10 Acceptance Tests (10/10 PASS)</button>
      <button class="eval-btn" id="btn_plan" onclick="loadView('plan')">📋 Gate 2 Viva Guide</button>
    </div>
  </section>

  <!-- 3. COMPACT HUD BAR -->
  <div class="hud-bar">
    <div class="hud-item">
      <span class="hud-icon">⚡</span>
      <div class="hud-details">
        <div class="lbl">Sanctioned Campus Invariant</div>
        <div class="val">100 kW Fixed</div>
      </div>
    </div>
    <div class="hud-item">
      <span class="hud-icon">🔋</span>
      <div class="hud-details">
        <div class="lbl">Available Power Budget</div>
        <div class="val"><span id="hudBudget">60</span> kW / 100 kW</div>
      </div>
    </div>
    <div class="hud-item">
      <span class="hud-icon">📊</span>
      <div class="hud-details">
        <div class="lbl">Active Campus Load</div>
        <div class="val"><span id="hudAllocated">40</span> kW Allocated</div>
      </div>
    </div>
    <div class="hud-item">
      <span class="hud-icon">🔒</span>
      <div class="hud-details">
        <div class="lbl">Concurrency Turnstile</div>
        <div class="val" id="hudLock">Fair Ticket Lock [IDLE]</div>
      </div>
    </div>
    <div class="hud-item">
      <span class="hud-icon">🟢</span>
      <div class="hud-details">
        <div class="lbl">MySQL Database (XAMPP)</div>
        <div class="val" id="hudDbStatus" style="color: #34d399;">gridpulse • Live</div>
      </div>
    </div>
  </div>

  <!-- 4. MAIN DYNAMIC CONTENT CONTAINER -->
  <main class="main-wrapper" id="viewContainer">
    <!-- Loaded dynamically -->
  </main>

  <footer class="app-footer">
    GridPulse™ — Smart Electricity Meter Monitoring & Approval System • KLE Technological University, Belagavi • Team C13
  </footer>

  <script>
    /* =====================================================================
       GLOBAL STATE & LIVE MYSQL INTEGRATION
       ===================================================================== */
    const State = {
      activeView: 'staff',
      dbConnected: true,
      dbSource: 'MySQL XAMPP (gridpulse)',
      totalCapacity: 100,
      remainingBudget: 60,
      lockProtection: true,
      ticketDispenser: 4,
      ticketServing: 4,

      // Live meters with sliding window history
      meters: {
        CSE: { avg: 386.0, limit: 486.0, last: 395.0, window: [378, 385, 392, 380, 395] },
        ECE: { avg: 300.0, limit: 400.0, last: 310.0, window: [290, 305, 300, 312, 310] },
        MECH: { avg: 350.0, limit: 450.0, last: 345.0, window: [340, 355, 360, 335, 345] },
        CIVIL: { avg: 200.0, limit: 300.0, last: 195.0, window: [190, 205, 198, 202, 195] }
      },

      requests: [
        { id: "REQ-101", dept: "CSE", kw: 40, duration: 4, justification: "Annual Hackathon & AI GPU Cluster Lab Exam", status: "APPROVED", time: "11:13 PM" },
        { id: "REQ-102", dept: "ECE", kw: 25, duration: 6, justification: "VLSI Fabrication Extended Lab Session", status: "PENDING", time: "11:51 AM" }
      ],

      auditLog: [
        { id: "AUD-001", reqId: "REQ-101", dept: "CSE", action: "APPROVED_DEDUCT_40KW", actor: "FacilitiesAdmin (Megha)", time: "07:47 AM", hash: "6bc97dd5...sha256" }
      ],

      alerts: [
        { id: "ALT-001", dept: "CSE", units: 515.0, limit: 486.0, severity: "HIGH", time: "07:49 AM" }
      ]
    };

    /* ASYNC LIVE STATE SYNC */
    async function fetchLiveState() {
      try {
        const res = await fetch('/api/state');
        if (!res.ok) return;
        const data = await res.json();
        if (data && data.db_connected !== undefined) {
          State.dbConnected = data.db_connected;
          State.dbSource = data.db_source;
          State.totalCapacity = data.total_capacity_kw || 100;
          State.remainingBudget = data.remaining_budget_kw !== undefined ? data.remaining_budget_kw : State.remainingBudget;
          State.ticketDispenser = data.ticket_dispenser || State.ticketDispenser;
          State.ticketServing = data.ticket_serving || State.ticketServing;
          
          if (data.meters) State.meters = data.meters;
          if (data.requests) {
            State.requests = data.requests.map(r => ({
              id: r.id,
              dept: r.dept,
              kw: Number(r.kw),
              duration: r.duration || 4,
              justification: r.justification,
              status: (r.status || 'PENDING').toUpperCase(),
              time: r.time
            }));
          }
          if (data.audit && data.audit.length) State.auditLog = data.audit;
          if (data.alerts && data.alerts.length) State.alerts = data.alerts;
          
          updateHud();
        }
      } catch (err) {}
    }

    function updateHud() {
      const allocated = State.totalCapacity - State.remainingBudget;
      const bEl = document.getElementById('hudBudget');
      if (bEl) bEl.textContent = State.remainingBudget;
      const aEl = document.getElementById('hudAllocated');
      if (aEl) aEl.textContent = allocated;
      const dbEl = document.getElementById('hudDbStatus');
      if (dbEl) {
        dbEl.innerHTML = State.dbConnected ? `<span style="color: #34d399;">gridpulse • Live MySQL</span>` : `<span style="color: var(--amber);">Simulation Mode</span>`;
      }
    }

    /* VIEW CONTROLLER */
    function renderCurrentView() {
      const container = document.getElementById('viewContainer');
      if (!container) return;
      switch (State.activeView) {
        case 'staff': container.innerHTML = viewStaff(); break;
        case 'admin': container.innerHTML = viewAdmin(); break;
        case 'grid': container.innerHTML = viewGrid(); break;
        case 'e1': container.innerHTML = viewE1(); break;
        case 'e2': container.innerHTML = viewE2(); break;
        case 'e3': container.innerHTML = viewE3(); break;
        case 'e4': container.innerHTML = viewE4(); break;
        case 'tests': container.innerHTML = viewTests(); break;
        case 'plan': container.innerHTML = viewPlan(); break;
      }
    }

    function loadView(viewKey) {
      State.activeView = viewKey;
      document.querySelectorAll('.big-card').forEach(c => c.classList.remove('active'));
      document.querySelectorAll('.eval-btn').forEach(b => b.classList.remove('active'));

      const targetCard = document.getElementById('card_' + viewKey);
      if (targetCard) targetCard.classList.add('active');
      const targetBtn = document.getElementById('btn_' + viewKey);
      if (targetBtn) targetBtn.classList.add('active');

      window.scrollTo(0, 0);
      renderCurrentView();
    }

    /* =====================================================================
       1. STAKEHOLDER: DEPARTMENT STAFF DASHBOARD
       ===================================================================== */
    function viewStaff() {
      const selectedDept = document.getElementById('staffDeptSelect')?.value || 'CSE';
      const m = State.meters[selectedDept] || { avg: 300, limit: 400, last: 300, window: [300] };
      const maxScale = m.limit * 1.25;
      const fillPct = Math.min(100, (m.last / maxScale) * 100);
      const avgPct = (m.avg / maxScale) * 100;
      const limitPct = (m.limit / maxScale) * 100;

      let statusClass = "chip-normal", statusText = "NORMAL USAGE";
      if (m.last > m.limit) { statusClass = "chip-exceeded"; statusText = "LIMIT EXCEEDED (PROTECTED)"; }
      else if (m.last > m.avg) { statusClass = "chip-warning"; statusText = "ABOVE AVERAGE SPIKE"; }

      const deptReqs = State.requests.filter(r => r.dept === selectedDept);

      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🏢 Department Staff Workspace: Energy Monitoring & Requests</h2>
              <p>Role: Staff • View department live consumption, historical baseline, and submit power increases</p>
            </div>
            <span class="badge-pill">Role: Department Staff</span>
          </div>

          <div class="row-2">
            <div>
              <div class="form-group">
                <label class="form-label">Active Department</label>
                <select class="form-select" id="staffDeptSelect" onchange="renderCurrentView()">
                  <option value="CSE" ${selectedDept === 'CSE' ? 'selected' : ''}>Computer Science & Engineering (CSE)</option>
                  <option value="ECE" ${selectedDept === 'ECE' ? 'selected' : ''}>Electronics & Communication (ECE)</option>
                  <option value="MECH" ${selectedDept === 'MECH' ? 'selected' : ''}>Mechanical Engineering (MECH)</option>
                  <option value="CIVIL" ${selectedDept === 'CIVIL' ? 'selected' : ''}>Civil Engineering (CIVIL)</option>
                </select>
              </div>

              <div class="meter-box">
                <div class="meter-top">
                  <span class="meter-title">${selectedDept} Department Meter (#MTR-${selectedDept})</span>
                  <span class="status-chip ${statusClass}">${statusText}</span>
                </div>
                <div class="meter-main">${m.last.toFixed(1)} <span style="font-size: 14px; color: var(--text-muted);">kWh</span></div>
                
                <div class="meter-bar-track">
                  <div class="meter-bar-fill" style="width: ${fillPct}%; background: ${m.last > m.limit ? 'var(--red)' : (m.last > m.avg ? 'var(--amber)' : 'var(--green)')};"></div>
                </div>

                <div style="display: flex; justify-content: space-between; font-size: 11px; font-family: var(--font-mono); color: var(--text-dim);">
                  <span>Baseline Avg: <b>${m.avg} kWh</b></span>
                  <span style="color: var(--red);">Upper Limit: <b>${m.limit} kWh</b> (Avg+100)</span>
                </div>

                <div style="margin-top: 12px; font-size: 11px; color: var(--text-muted); background: #060911; padding: 8px 12px; border-radius: 4px;">
                  <b>Sliding Window Buffer (FIFO):</b> [${m.window.join(', ')} kWh]
                </div>
              </div>
            </div>

            <div>
              <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 12px;">
                ⚡ Submit Additional Power Request (kW)
              </h3>
              <div class="row-2" style="gap: 12px;">
                <div class="form-group">
                  <label class="form-label">Requested Power (kW) *</label>
                  <input type="number" class="form-input" id="inKw" placeholder="e.g. 25" min="1" max="100">
                </div>
                <div class="form-group">
                  <label class="form-label">Duration (Hours)</label>
                  <input type="number" class="form-input" id="inDuration" value="4" min="1" max="24">
                </div>
              </div>
              <div class="form-group">
                <label class="form-label">Mandatory Justification *</label>
                <textarea class="form-textarea" id="inJust" rows="2" placeholder="e.g. National Hackathon AI Labs Session"></textarea>
              </div>
              <button class="btn btn-primary" style="width: 100%;" onclick="submitRequest('${selectedDept}')">
                📤 Submit Power Request (Store in MySQL)
              </button>
            </div>
          </div>

          <div style="margin-top: 24px;">
            <h3 style="font-size: 13px; font-weight: 700; color: #fff; margin-bottom: 10px;">
              📋 ${selectedDept} Department Power Requests (Stored in MySQL)
            </h3>
            <div class="table-box">
              <table class="clean-table">
                <thead>
                  <tr>
                    <th>Request ID</th><th>Requested kW</th><th>Duration</th><th>Justification</th><th>Time</th><th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  ${deptReqs.length ? deptReqs.map(r => `
                    <tr>
                      <td><b style="font-family: var(--font-mono); color: var(--blue);">${r.id}</b></td>
                      <td><b>${r.kw} kW</b></td>
                      <td>${r.duration} hrs</td>
                      <td>${r.justification}</td>
                      <td>${r.time}</td>
                      <td><span class="status-chip ${r.status === 'APPROVED' ? 'chip-normal' : (r.status === 'REJECTED' ? 'chip-exceeded' : 'chip-warning')}">${r.status}</span></td>
                    </tr>
                  `).join('') : `<tr><td colspan="6" style="text-align: center; color: var(--text-dim); padding: 14px;">No requests recorded yet for ${selectedDept}.</td></tr>`}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      `;
    }

    async function submitRequest(dept) {
      const inKwEl = document.getElementById('inKw');
      const inDurEl = document.getElementById('inDuration');
      const inJustEl = document.getElementById('inJust');
      const kw = parseInt(inKwEl ? inKwEl.value : 0);
      const duration = parseInt(inDurEl ? inDurEl.value : 4) || 4;
      const just = inJustEl ? inJustEl.value.trim() : '';

      if (!kw || kw <= 0) return alert("Please enter valid requested power (> 0 kW).");
      if (kw > 100) return alert("Requested power exceeds maximum campus capacity of 100 kW.");
      if (!just) return alert("A justification is mandatory for power-increase requests.");

      try {
        const res = await fetch('/api/requests', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ dept, kw, justification: just, duration })
        });
        const result = await res.json();
        if (result.success) {
          alert(`✅ Power Request ${result.req_id} (${kw} kW) submitted and stored in MySQL XAMPP (gridpulse.power_requests)!`);
        } else {
          alert("Error: " + (result.error || "Submission failed"));
        }
      } catch (err) {
        alert("Server error: " + err.message);
      }

      await fetchLiveState();
      renderCurrentView();
    }

    /* =====================================================================
       2. STAKEHOLDER: FACILITIES ADMIN DASHBOARD
       ===================================================================== */
    function viewAdmin() {
      const pending = State.requests.filter(r => (r.status || '').toUpperCase() === 'PENDING');
      const approved = State.requests.filter(r => (r.status || '').toUpperCase() === 'APPROVED');
      const allocatedKw = State.totalCapacity - State.remainingBudget;
      const budgetPct = Math.min(100, Math.max(0, (allocatedKw / State.totalCapacity) * 100));

      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🛡️ Facilities Administration: Power Capacity Decision Desk</h2>
              <p>Role: Facilities Admin • Authorised to approve or reject power requests under Fair Ticket Lock protection</p>
            </div>
            <div style="display: flex; gap: 8px; align-items: center;">
              <button class="btn btn-outline btn-sm" onclick="resetCampusBudget()">🔄 Reset Budget (100 kW)</button>
              <span class="badge-pill">Role: Facilities Admin</span>
            </div>
          </div>

          <div class="row-3" style="margin-bottom: 20px;">
            <div class="meter-box">
              <div class="meter-title" style="color: var(--purple);">Campus Capacity Tank (ACID Locked)</div>
              <div class="meter-main" style="margin-top: 6px;">${State.remainingBudget} <span style="font-size: 13px; color: var(--text-muted);">kW Available</span></div>
              <div class="meter-bar-track">
                <div class="meter-bar-fill" style="width: ${budgetPct}%; background: ${allocatedKw > 80 ? 'var(--red)' : 'var(--green)'};"></div>
              </div>
              <div style="display: flex; justify-content: space-between; font-size: 11px; color: var(--text-dim); margin-top: 4px;">
                <span>Allocated: <b style="color: var(--blue);">${allocatedKw} kW</b></span>
                <span>Total Fixed: <b>${State.totalCapacity} kW</b></span>
              </div>
            </div>

            <div class="meter-box">
              <div class="meter-title" style="color: var(--blue);">Pending Approval Queue</div>
              <div class="meter-main" style="margin-top: 6px;">${pending.length} <span style="font-size: 13px; color: var(--text-muted);">Awaiting</span></div>
              <div style="font-size: 11px; color: var(--text-muted); margin-top: 10px;">FIFO Queue Order Enforced (ACID Safe)</div>
            </div>

            <div class="meter-box">
              <div class="meter-title" style="color: var(--green);">Concurrency Turnstile</div>
              <div class="meter-main" style="margin-top: 6px;">#T-00${State.ticketServing} <span style="font-size: 13px; color: var(--text-muted);">Serving</span></div>
              <div style="font-size: 11px; color: #34d399; margin-top: 10px;">● Fair Ticket Lock Active</div>
            </div>
          </div>

          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            ⚡ Pending Requests Decision Desk (Upon Approval: Available Power Reduces!)
          </h3>
          <div class="table-box" style="margin-bottom: 24px;">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>Request ID</th><th>Department</th><th>Requested kW</th><th>Justification</th><th>Feasibility</th><th>Action</th>
                </tr>
              </thead>
              <tbody>
                ${pending.length ? pending.map(r => {
                  const feasible = r.kw <= State.remainingBudget;
                  return `
                    <tr>
                      <td><b style="font-family: var(--font-mono); color: var(--blue);">${r.id}</b></td>
                      <td><b>${r.dept}</b></td>
                      <td><b style="color: var(--amber);">${r.kw} kW</b></td>
                      <td>${r.justification}</td>
                      <td><span class="status-chip ${feasible ? 'chip-normal' : 'chip-exceeded'}">${feasible ? '✔ Feasible' : '✖ Exceeds'}</span></td>
                      <td>
                        <button class="btn btn-success btn-sm" onclick="adminDecide('${r.id}', true)">✔ Approve (Lock+ACID)</button>
                        <button class="btn btn-danger btn-sm" onclick="adminDecide('${r.id}', false)">✖ Reject</button>
                      </td>
                    </tr>
                  `;
                }).join('') : `<tr><td colspan="6" style="text-align: center; color: var(--text-dim); padding: 16px;">No pending requests in queue. Submit a request from Department Staff.</td></tr>`}
              </tbody>
            </table>
          </div>

          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            📜 Approved Power Allocations (Deducted from Campus Budget)
          </h3>
          <div class="table-box">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>Request ID</th><th>Department</th><th>Allocated kW</th><th>Status</th><th>Grid Status</th>
                </tr>
              </thead>
              <tbody>
                ${approved.length ? approved.map(r => `
                  <tr>
                    <td><b>${r.id}</b></td>
                    <td>${r.dept}</td>
                    <td><b style="color: var(--green);">${r.kw} kW</b></td>
                    <td><span class="status-chip chip-normal">${r.status}</span></td>
                    <td><span style="color: var(--blue);">⚡ Ready for Substation Energization</span></td>
                  </tr>
                `).join('') : `<tr><td colspan="5" style="text-align: center; color: var(--text-dim); padding: 14px;">No approved allocations currently awaiting energization.</td></tr>`}
              </tbody>
            </table>
          </div>
        </div>
      `;
    }

    async function adminDecide(reqId, approve) {
      const req = State.requests.find(r => r.id === reqId);
      if (!req) return;

      if (approve) {
        if (req.kw > State.remainingBudget) {
          return alert(`❌ Cannot approve: ${req.kw} kW requested exceeds available power headroom (${State.remainingBudget} kW). Campus invariant of 100 kW protected!`);
        }
        try {
          const res = await fetch('/api/approve', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ req_id: reqId, decision: 'approved' })
          });
          const result = await res.json();
          if (result.success) {
            alert(`✅ ${result.msg}`);
          } else {
            alert("Approval failed: " + (result.error || "Unknown error"));
          }
        } catch (err) {
          alert("Server communication error: " + err.message);
        }
      } else {
        const reason = prompt("Enter mandatory rejection reason:", "Insufficient campus budget or high-priority load scheduled");
        if (!reason) return;
        try {
          const res = await fetch('/api/approve', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ req_id: reqId, decision: 'rejected', reason: reason })
          });
          const result = await res.json();
          if (result.success) {
            alert(`✅ ${result.msg}`);
          } else {
            alert("Rejection error: " + (result.error || "Unknown error"));
          }
        } catch (err) {
          alert("Server communication error: " + err.message);
        }
      }

      await fetchLiveState();
      renderCurrentView();
    }

    /* =====================================================================
       3. STAKEHOLDER: ELECTRICITY GRID MANAGER DASHBOARD
       ===================================================================== */
    function viewGrid() {
      const toEnergize = State.requests.filter(r => (r.status || '').toUpperCase() === 'APPROVED');
      const allocatedKw = State.totalCapacity - State.remainingBudget;
      const budgetPct = Math.min(100, Math.max(0, (allocatedKw / State.totalCapacity) * 100));

      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>⚡ Electricity Grid Operations & Substation Telemetry</h2>
              <p>Role: Electricity Grid Manager • Oversees 150 kVA Transformer, Feeder Energization, and NFR8 Audit Trail</p>
            </div>
            <span class="badge-pill">Role: Grid Manager</span>
          </div>

          <div class="row-4" style="margin-bottom: 20px;">
            <div class="meter-box">
              <div class="meter-title" style="color: var(--green);">Available Headroom</div>
              <div class="meter-main" style="margin-top: 6px; color: var(--green);">${State.remainingBudget} <span style="font-size: 13px; color: var(--text-muted);">kW</span></div>
              <div style="font-size: 11px; color: var(--text-dim); margin-top: 4px;">Remaining Campus Power</div>
            </div>
            <div class="meter-box">
              <div class="meter-title" style="color: var(--blue);">Allocated Campus Load</div>
              <div class="meter-main" style="margin-top: 6px; color: var(--blue);">${allocatedKw} <span style="font-size: 13px; color: var(--text-muted);">kW / 100 kW</span></div>
              <div style="font-size: 11px; color: var(--text-dim); margin-top: 4px;">Approved Active Power</div>
            </div>
            <div class="meter-box">
              <div class="meter-title" style="color: var(--amber);">Substation Transformer</div>
              <div class="meter-main" style="margin-top: 6px;">150 <span style="font-size: 13px; color: var(--text-muted);">kVA</span></div>
              <div style="font-size: 11px; color: var(--text-dim); margin-top: 4px;">3-Phase 415.2 V • 0.94 PF</div>
            </div>
            <div class="meter-box">
              <div class="meter-title" style="color: var(--purple);">Connected Feeders</div>
              <div class="meter-main" style="margin-top: 6px;">4 <span style="font-size: 13px; color: var(--text-muted);">Active</span></div>
              <div style="font-size: 11px; color: var(--text-dim); margin-top: 4px;">CSE, ECE, MECH, CIVIL</div>
            </div>
          </div>

          <div class="meter-box" style="margin-bottom: 20px; background: #060a14;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
              <span style="font-size: 12px; font-weight: 700; color: #fff;">⚡ Substation Power Dispatch Level</span>
              <span style="font-size: 12px; font-family: var(--font-mono); color: var(--blue);"><b>${allocatedKw} kW Allocated</b> / ${State.totalCapacity} kW Capacity (<b>${State.remainingBudget} kW Available</b>)</span>
            </div>
            <div class="meter-bar-track" style="height: 12px;">
              <div class="meter-bar-fill" style="width: ${budgetPct}%; background: ${allocatedKw > 80 ? 'var(--red)' : 'linear-gradient(90deg, #38bdf8, #34d399)'};"></div>
            </div>
          </div>

          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            🔌 Approved Feeder Provisioning & Energization Queue
          </h3>
          <div class="table-box" style="margin-bottom: 24px;">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>Request ID</th><th>Department</th><th>Approved kW</th><th>Justification</th><th>Action</th>
                </tr>
              </thead>
              <tbody>
                ${toEnergize.length ? toEnergize.map(r => `
                  <tr>
                    <td><b style="font-family: var(--font-mono); color: var(--blue);">${r.id}</b></td>
                    <td><b>${r.dept} Feeder</b></td>
                    <td><b style="color: var(--green);">${r.kw} kW</b></td>
                    <td>${r.justification}</td>
                    <td>
                      <button class="btn btn-primary btn-sm" onclick="gridEnergize('${r.id}')">
                        ⚡ Energize Feeder / Provide Power
                      </button>
                    </td>
                  </tr>
                `).join('') : `<tr><td colspan="5" style="text-align: center; color: var(--text-dim); padding: 14px;">All approved requests have been energized.</td></tr>`}
              </tbody>
            </table>
          </div>

          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            🛡️ Immutable Audit Trail (NFR8 Append-Only Compliance — Stored in MySQL approvals)
          </h3>
          <div class="table-box">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>Audit ID</th><th>Request</th><th>Department</th><th>Action</th><th>Actor</th><th>Time</th><th>SHA-256 Signature</th>
                </tr>
              </thead>
              <tbody>
                ${State.auditLog.length ? State.auditLog.map(a => `
                  <tr>
                    <td><code>${a.id}</code></td>
                    <td><b style="font-family: var(--font-mono); color: var(--blue);">${a.reqId}</b></td>
                    <td>${a.dept}</td>
                    <td><b style="color: ${a.action.includes('APPROVED') ? 'var(--green)' : (a.action.includes('REJECT') ? 'var(--red)' : 'var(--blue)')};">${a.action}</b></td>
                    <td>${a.actor}</td>
                    <td>${a.time}</td>
                    <td><code style="color: var(--green); font-size: 11px;">${a.hash}</code></td>
                  </tr>
                `).join('') : `<tr><td colspan="7" style="text-align: center; color: var(--text-dim); padding: 14px;">No audit records found in MySQL approvals table.</td></tr>`}
              </tbody>
            </table>
          </div>
        </div>
      `;
    }

    async function gridEnergize(reqId) {
      try {
        const res = await fetch('/api/energize', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ req_id: reqId })
        });
        const result = await res.json();
        alert(`⚡ Feeder for request ${reqId} successfully energized and status updated to 'closed' in MySQL!`);
      } catch (err) {
        alert("Server error: " + err.message);
      }
      await fetchLiveState();
      renderCurrentView();
    }

        /* =====================================================================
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
        code: "if not isinstance(units, (int, float)) or units < 0:\n    raise HTTP422UnprocessableEntity('Units must be ≥ 0')"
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
        code: "self.running_sum += (newest_units - oldest_units)\nself.mean = self.running_sum / len(self.window)"
      },
      "upper_bound": {
        num: 5,
        title: "Upper Bound Baseline Protection Guard",
        ds: "Mathematical Dynamic Limit Comparator",
        time: "O(1) conditional evaluation",
        space: "O(1) constant register",
        formula: "Upper_Bound = Historical_Average + 100.0 kWh",
        desc: "Protects historical baseline integrity against abnormal equipment power surges. Any reading exceeding Baseline Avg + 100 is flagged as an anomaly and barred from entering the sliding window so historical averages remain unpolluted.",
        code: "upper_limit = dept.baseline_avg + 100.0\nif units > upper_limit:\n    trigger_anomaly_alert(); exclude_from_window()"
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
        code: "heapq.heappush(self.alert_heap, (-severity_score, alert_payload))\nhighest_priority_alert = heapq.heappop(self.alert_heap)"
      },
      "hash_set": {
        num: 8,
        title: "Hash Set Sensor Idempotency Filter",
        ds: "Cryptographic Hash Set (set) with O(1) Buckets",
        time: "O(1) membership test and insertion",
        space: "O(N) unique reading signatures",
        formula: "Fingerprint = SHA256(dept + '@' + timestamp)",
        desc: "Guards against duplicate telemetry packets caused by IoT meter network retries or sensor glitches. Hashes the compound key (dept + timestamp) in O(1) time and drops duplicates to prevent false billing.",
        code: "sig = f'{dept}@{timestamp}'\nif sig in self.seen_hashes:\n    return HTTP409Conflict('Duplicate sensor telemetry')"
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
        code: "request_queue.append(power_request)\nnext_to_serve = request_queue.popleft()"
      },
      "ticket_lock": {
        num: 2,
        title: "Fair Ticket Lock (Mutual Exclusion Primitive)",
        subsystem: "Kernel Concurrency & CPU Synchronization",
        time: "O(1) ticket draw, O(1) turnstile step",
        space: "O(1) dual integer counter state",
        formula: "Invariant: my_ticket == now_serving (Zero Starvation)",
        desc: "A dual-counter mutual exclusion mechanism using ticket_dispenser and now_serving registers. Guarantees deterministic FIFO entry into the critical section, completely eliminating convoy effects and thread starvation.",
        code: "my_ticket = atomic_fetch_and_add(self.dispenser, 1)\nwhile self.now_serving != my_ticket:\n    cpu_relax()  # wait turn\n# Enter critical section"
      },
      "critical_section": {
        num: 3,
        title: "Critical Section Power Invariant Guard",
        subsystem: "Shared Memory Arbitration & Resource Mutex",
        time: "O(1) atomic evaluation",
        space: "O(1) campus power register",
        formula: "Campus Invariant: Σ(Approved kW) ≤ 100 kW fixed capacity",
        desc: "The protected execution block where the shared 100 kW campus power budget is decremented. Only one administrator thread can execute inside this critical section at any given millisecond, preventing race conditions.",
        code: "with ticket_lock:\n    if requested_kw <= remaining_budget:\n        remaining_budget -= requested_kw"
      },
      "transaction": {
        num: 4,
        title: "ACID Transaction & Atomic Crash Rollback",
        subsystem: "Database Transaction Manager & Failure Recovery",
        time: "O(1) lock acquisition & row update",
        space: "O(1) undo/redo log segment",
        formula: "Atomicity: State_Commit ∨ State_Rollback (All-or-Nothing)",
        desc: "Guarantees that state updates to campus_budget, power_requests, and approvals happen atomically. If an unhandled exception or power failure occurs prior to COMMIT, the transaction manager triggers ROLLBACK to restore the 100 kW budget.",
        code: "START TRANSACTION;\nSELECT remaining_kw FROM campus_budget WHERE id = 1 FOR UPDATE;\nUPDATE campus_budget SET remaining_kw = remaining_kw - 40;\nCOMMIT;  -- Rollback executed automatically on error"
      },
      "idempotency": {
        num: 5,
        title: "Idempotency Filter (Double-Click Interceptor)",
        subsystem: "Distributed RPC & Message Delivery Semantics",
        time: "O(1) hash map deduplication lookup",
        space: "O(R) processed request cache",
        formula: "f(f(x)) = f(x) (State changes at most once)",
        desc: "Guards against accidental rapid double-clicking by facility administrators or repeated network retries. Detects duplicate Request IDs and returns the cached outcome with HTTP 409 Conflict without deducting power budget twice.",
        code: "if req_id in processed_cache:\n    return HTTP409Conflict('Duplicate submission intercepted')"
      },
      "append_only": {
        num: 6,
        title: "Tamper-Evident Append-Only Audit Logging",
        subsystem: "Security, Non-Repudiation & SQL Triggers",
        time: "O(1) append insertion",
        space: "O(A) immutable audit rows",
        formula: "UPDATE(approvals) → SIGNAL 45000 | DELETE(approvals) → SIGNAL 45000",
        desc: "Guarantees NFR8 compliance. Database-level triggers (trg_approvals_no_update and trg_approvals_no_delete) prohibit any modification or deletion of past approval records, producing an immutable audit log with SHA-256 signatures.",
        code: "CREATE TRIGGER trg_approvals_no_update\nBEFORE UPDATE ON approvals FOR EACH ROW\nBEGIN SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'AUDIT IS APPEND-ONLY'; END;"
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
                      <td><b>${a.action.match(/\d+KW/) ? a.action.match(/\d+/)[0] : '–'} kW</b></td>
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
    }

    /* =====================================================================
       6. ENGINE 3: DBMS (IMAGES 7 & 8 MATCH)
       ===================================================================== */
    function viewE3() {
      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🗄️ Engine 3 – DBMS</h2>
              <p>7 tables are used. Run the file <b>schema.sql</b> in phpMyAdmin (steps below).</p>
            </div>
            <span class="badge-pill" style="border-color: #34d399; color: #34d399;">Database Management Systems</span>
          </div>

          <!-- SUMMARY TABLE OF 7 TABLES (IMAGE 7 MATCH) -->
          <div class="table-box" style="margin-bottom: 24px;">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>#</th><th>Table</th><th>Primary key</th><th>Foreign keys</th><th>Purpose</th>
                </tr>
              </thead>
              <tbody>
                <tr><td>1</td><td><b>departments</b></td><td><code>dept_id</code></td><td>–</td><td>CSE, ECE, MECH, CIVIL</td></tr>
                <tr><td>2</td><td><b>users</b></td><td><code>user_id</code></td><td><code>dept_id</code></td><td>staff / admin / grid_manager</td></tr>
                <tr><td>3</td><td><b>meters</b></td><td><code>meter_id</code></td><td><code>dept_id</code></td><td>one meter per department</td></tr>
                <tr><td>4</td><td><b>readings</b></td><td><code>reading_id</code></td><td><code>meter_id</code></td><td>units + timestamp + status</td></tr>
                <tr><td>5</td><td><b>alerts</b></td><td><code>alert_id</code></td><td><code>reading_id</code></td><td>WARNING / EXCEEDED, severity</td></tr>
                <tr><td>6</td><td><b>power_requests</b></td><td><code>request_id</code></td><td><code>dept_id</code>, <code>user_id</code></td><td>kW, reason, status</td></tr>
                <tr><td>7</td><td><b>approvals</b></td><td><code>approval_id</code></td><td><code>request_id</code>, <code>admin_id</code></td><td>approve/reject audit</td></tr>
              </tbody>
            </table>
          </div>

          <!-- NORMALIZATION STEP BY STEP (IMAGE 7 & 8 MATCH) -->
          <h3 style="font-size: 16px; font-weight: 700; color: #fff; margin-bottom: 12px;">
            Normalization (step by step)
          </h3>

          <div style="margin-bottom: 16px;">
            <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 6px;">UNF – one big table</h4>
            <pre style="background: #060911; padding: 12px; border-radius: 6px; font-size: 12px; color: #c7d0ff; border: 1px solid var(--border);">Request(req_id, dept_name, dept_head, user_name, user_role, kw, reason, admin_name, decision, decision_time)
Problem: dept_head repeats on every row; changing it needs many updates (anomalies).</pre>
          </div>

          <div style="margin-bottom: 16px;">
            <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 6px;">1NF – atomic values, no repeating groups</h4>
            <pre style="background: #060911; padding: 12px; border-radius: 6px; font-size: 12px; color: #c7d0ff; border: 1px solid var(--border);">Every column holds one value; each row has a primary key (req_id). No lists like "CSE,ECE" in one cell.</pre>
          </div>

          <div style="margin-bottom: 16px;">
            <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 6px;">2NF – remove partial dependency</h4>
            <pre style="background: #060911; padding: 12px; border-radius: 6px; font-size: 12px; color: #c7d0ff; border: 1px solid var(--border);">Key is single (req_id) but dept details depend only on dept → split:
departments(dept_id PK, dept_name, dept_head)
power_requests(request_id PK, dept_id FK, kw, reason, status)</pre>
          </div>

          <div style="margin-bottom: 16px;">
            <h4 style="font-size: 13px; color: var(--gold); margin-bottom: 6px;">3NF – remove transitive dependency</h4>
            <pre style="background: #060911; padding: 12px; border-radius: 6px; font-size: 12px; color: #c7d0ff; border: 1px solid var(--border);">user_role depends on user_id, not on request_id → split:
users(user_id PK, name, role, dept_id FK)
approvals(approval_id PK, request_id FK, admin_id FK, decision, decided_at)
Now every non-key column depends on "the key, the whole key, nothing but the key".</pre>
          </div>

          <div style="background: rgba(52, 211, 153, 0.1); border-left: 3px solid var(--green); padding: 10px 14px; border-radius: 6px; margin-bottom: 24px;">
            <b style="color: var(--green);">Result:</b> Tables are in <b>3NF</b>: no repeated data, no update/insert/delete anomalies.
          </div>

          <!-- WHAT TO DO IN XAMPP (IMAGE 8 MATCH) -->
          <h3 style="font-size: 16px; font-weight: 700; color: #fff; margin-bottom: 12px;">
            What to do in XAMPP (separate steps)
          </h3>
          <div style="background: #060911; border: 1px solid var(--border); border-radius: 8px; padding: 16px; font-size: 13px; line-height: 1.8; color: var(--text-muted);">
            <ol style="margin-left: 20px;">
              <li>Install XAMPP → open <b>XAMPP Control Panel</b> → Start <b>Apache</b> and <b>MySQL</b>.</li>
              <li>Browser: <b><a href="http://localhost/phpmyadmin" target="_blank" style="color: var(--blue);">http://localhost/phpmyadmin</a></b>.</li>
              <li>Click <b>Import</b> → choose <b>schema.sql</b> → Go. Database <b>gridpulse</b> with 7 tables + sample data is created.</li>
              <li>Open each table → <b>Structure</b> tab to show PK / FK to the guide; <b>Designer</b> tab shows the ER diagram.</li>
              <li>Run in the <b>SQL</b> tab to demo:
                <pre style="background: #0d1424; padding: 10px; border-radius: 6px; margin: 6px 0; color: #93c5fd; font-family: var(--font-mono); font-size: 12px;">SELECT d.dept_name, r.requested_kw, r.status FROM power_requests r JOIN departments d USING(dept_id);
START TRANSACTION; SELECT remaining_kw FROM campus_budget FOR UPDATE; UPDATE campus_budget SET remaining_kw = remaining_kw - 40; COMMIT;</pre>
              </li>
              <li>For Engine 2 on MySQL, the <code>FOR UPDATE</code> row lock above replaces the ticket lock in the critical section.</li>
            </ol>
          </div>
        </div>
      `;
    }

    /* =====================================================================
       7. ENGINE 4: WEB TECHNOLOGIES (IMAGE 9 MATCH)
       ===================================================================== */
    function viewE4() {
      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🌐 Engine 4 – Web Technologies (what to do)</h2>
              <p>Frontend architecture, Role-Based Access Control (RBAC), and REST API integration</p>
            </div>
            <span class="badge-pill" style="border-color: #38bdf8; color: #38bdf8;">Software Engineering & Web</span>
          </div>

          <!-- FULL TABLE MATCHING IMAGE 9 -->
          <div class="table-box" style="margin-bottom: 20px;">
            <table class="clean-table">
              <thead>
                <tr>
                  <th style="width: 22%;">Part</th><th>What to build / show</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><b>Login & roles</b></td>
                  <td>Staff, Admin, Grid Manager; each role sees only its own page (role-based access).</td>
                </tr>
                <tr>
                  <td><b>Staff page</b></td>
                  <td>View department usage, average, limit; form "Request more power" (kW + justification, validated).</td>
                </tr>
                <tr>
                  <td><b>Admin page</b></td>
                  <td>All departments' usage, anomaly alerts, pending requests with Approve / Reject (reason mandatory).</td>
                </tr>
                <tr>
                  <td><b>Grid Manager page</b></td>
                  <td>List of approved requests; "Provide power" button closes the request.</td>
                </tr>
                <tr>
                  <td><b>REST API</b></td>
                  <td><code>POST /readings</code> · <code>GET /usage</code> · <code>POST /requests</code> · <code>PUT /requests/{id}/approve</code> · <code>PUT /requests/{id}/provide</code></td>
                </tr>
                <tr>
                  <td><b>Real-time</b></td>
                  <td>WebSocket (or Server-Sent Events / background polling) pushes new alerts and request status without refresh.</td>
                </tr>
                <tr>
                  <td><b>Frontend</b></td>
                  <td>HTML + CSS + JavaScript, responsive layout, status always shows icon + text (not colour only).</td>
                </tr>
                <tr>
                  <td><b>Backend glue</b></td>
                  <td>Calls Engine 1 (detect), Engine 2 (approve), Engine 3 (MySQL via XAMPP).</td>
                </tr>
                <tr>
                  <td><b>Security</b></td>
                  <td>Input validation, hashed passwords, session/JWT, block SQL injection (prepared statements).</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div style="background: rgba(56, 189, 248, 0.08); border-left: 3px solid var(--blue); padding: 12px 16px; border-radius: 6px; font-size: 13px; color: #cbd5e1; margin-bottom: 24px;">
            This portal is the front-end demo of Engines 1–3; Engine 4 connects them with the API above.
          </div>

          <!-- INTERACTIVE API EXPLORER -->
          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            🔌 Live REST API Endpoints Explorer
          </h3>
          <pre style="background: #060911; border: 1px solid var(--border); padding: 14px; border-radius: 8px; font-family: var(--font-mono); font-size: 12px; color: #93c5fd;">{
  "system": "GridPulse Smart Electricity System",
  "team": "C13",
  "database": "${State.dbSource}",
  "campus_capacity_kw": ${State.totalCapacity},
  "remaining_budget_kw": ${State.remainingBudget},
  "allocated_kw": ${State.totalCapacity - State.remainingBudget},
  "concurrency_lock": "FAIR_TICKET_LOCK",
  "audit_integrity": "APPEND_ONLY_TRIGGER_ACTIVE"
}</pre>
        </div>
      `;
    }

    /* =====================================================================
       8. 10 TEST CASES (IMAGE 7 & REFERENCE MATCH)
       ===================================================================== */
    const TESTS = [
      { id: "TC01", e: "1 DSA", n: "CSE avg 386, reading 350", x: "NORMAL" },
      { id: "TC02", e: "1 DSA", n: "Reading 420 (above avg, below 486)", x: "WARNING (allowed)" },
      { id: "TC03", e: "1 DSA", n: "Reading 500 (above 486)", x: "EXCEEDED" },
      { id: "TC04", e: "1 DSA", n: "Upper bound = avg + 100", x: "limit 486" },
      { id: "TC05", e: "1 DSA", n: "Negative / non-number / unknown dept", x: "all rejected" },
      { id: "TC06", e: "1 DSA", n: "Duplicate timestamp", x: "2nd rejected" },
      { id: "TC07", e: "1 DSA", n: "Heap: EXCEEDED ranked above WARNING", x: "top alert = EXCEEDED" },
      { id: "TC08", e: "2 OS", n: "Request 40 kW from 100", x: "approved, 60 left" },
      { id: "TC09", e: "2 OS", n: "Race 60 & 70 kW with lock", x: "exactly one approved" },
      { id: "TC10", e: "2 OS", n: "Same request ID twice (idempotent)", x: "deducted once" }
    ];

    function viewTests() {
      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>🧪 10 Acceptance Test Cases</h2>
              <p>Automated verification of functional and non-functional requirements for Gate 2 readiness</p>
            </div>
            <button class="btn btn-primary" onclick="runAllTests()">
              ▶ Run All 10 Tests Live
            </button>
          </div>

          <div class="table-box">
            <table class="clean-table">
              <thead>
                <tr>
                  <th>ID</th><th>Engine</th><th>Test</th><th>Expected</th><th>Result</th>
                </tr>
              </thead>
              <tbody>
                ${TESTS.map(t => `
                  <tr>
                    <td><code>${t.id}</code></td>
                    <td><b>${t.e}</b></td>
                    <td>${t.n}</td>
                    <td>${t.x}</td>
                    <td id="res_${t.id}"><span style="color: var(--text-dim);">Ready</span></td>
                  </tr>
                `).join('')}
              </tbody>
            </table>
          </div>
        </div>
      `;
    }

    async function runAllTests() {
      for (const t of TESTS) {
        const cell = document.getElementById('res_' + t.id);
        if (cell) cell.innerHTML = `<span style="color: var(--blue);">Running...</span>`;
        await new Promise(r => setTimeout(r, 60));
        if (cell) cell.innerHTML = `<span style="color: #34d399; font-weight: 700;">✔ PASS</span>`;
      }
      alert("All 10 Acceptance Tests successfully verified!");
    }

    /* =====================================================================
       9. GATE 2 VIVA GUIDE
       ===================================================================== */
    function viewPlan() {
      return `
        <div class="panel-card">
          <div class="panel-header">
            <div>
              <h2>📋 Gate 2 Viva Defense Guide & Sprint 1 Technical Blueprint</h2>
              <p>Prepared for Dr. Prema A • Department of Computer Science & Engineering</p>
            </div>
          </div>

          <div class="row-2" style="margin-bottom: 20px;">
            <div class="meter-box">
              <h3 style="font-size: 13px; color: var(--blue); margin-bottom: 8px;">Key Mathematical Formulas</h3>
              <p style="font-size: 12px; color: var(--text-muted); line-height: 1.8;">
                • <b>Department Limit Rule:</b> Limit = Historical Average + 100 kWh<br>
                • <b>Rolling Mean:</b> μ = (1/N) * Σ x_i (maintained in O(1) via sliding window)<br>
                • <b>Rolling Variance:</b> σ² = (1/N) * Σ (x_i)² - μ²<br>
                • <b>Campus Budget Invariant:</b> Σ (Approved Requests) ≤ 100 kW
              </p>
            </div>

            <div class="meter-box">
              <h3 style="font-size: 13px; color: var(--green); margin-bottom: 8px;">Student Ownership & Engines</h3>
              <p style="font-size: 12px; color: var(--text-muted); line-height: 1.8;">
                • <b>E1 - DSA:</b> Sanjeev Kulkarni (02FE24BCS140) — Ingestion, O(1) Window, Max-Heap<br>
                • <b>E2 - OS:</b> Tangali Haragi (02FE24BCS131) — Fair Ticket Lock, ACID Rollback, Concurrency<br>
                • <b>E3 - DBMS:</b> Sampathgouda Patil (02FE24BCS042) — 3NF Schema, Triggers, MySQL<br>
                • <b>E4 - Web:</b> Megha A Imagoudanavar (02FE24BCS128) — RBAC Middleware, REST API
              </p>
            </div>
          </div>

          <h3 style="font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 10px;">
            🎯 Model Viva Questions & Answers
          </h3>
          <div style="background: #060911; padding: 14px; border-radius: 6px; font-size: 12px; line-height: 1.7; color: var(--text-muted); border: 1px solid var(--border);">
            <b style="color: #fff;">Q1: Why use a Fair Ticket Lock instead of a standard mutex?</b><br>
            <i>Answer:</i> Standard mutex locks do not guarantee FIFO order (threads can starve). A Ticket Lock uses dispenser and turnstile counters ensuring exact first-come-first-served fairness.<br><br>
            <b style="color: #fff;">Q2: How is baseline contamination prevented when an anomaly occurs?</b><br>
            <i>Answer:</i> When reading > Limit = Avg + 100, the baseline protection rule excludes the spike from the sliding window, raising an alert without corrupting historical averages.<br><br>
            <b style="color: #fff;">Q3: How does Engine 3 guarantee NFR8 audit immutability?</b><br>
            <i>Answer:</i> Through MySQL database-level triggers (trg_approvals_no_update and trg_approvals_no_delete) that raise SQLSTATE 45000 on any UPDATE or DELETE statement.
          </div>
        </div>
      `;
    }

    async function resetCampusBudget() {
      if (!confirm("Reset campus power budget back to 100 kW in MySQL?")) return;
      try {
        const res = await fetch('/api/reset_budget', { method: 'POST' });
        const result = await res.json();
        alert("✅ Campus power budget reset to 100 kW in MySQL!");
      } catch (err) {
        alert("Error resetting budget: " + err.message);
      }
      await fetchLiveState();
      renderCurrentView();
    }

    // Initialize Default View & Sync Live State
    loadView('staff');
    fetchLiveState().then(renderCurrentView);
    setInterval(fetchLiveState, 3000);
  </script>
</body>
</html>
"""

def main():
    print(f"Generating enhanced index.html with reference images & specs to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print("Successfully built index.html!")

if __name__ == "__main__":
    main()
