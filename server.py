#!/usr/bin/env python3
"""
=============================================================================
GRIDPULSE: Smart Electricity Meter Monitoring & Approval System (server.py)
Team C13 | KLE Technological University | Guide: Dr. Prema A
=============================================================================
Flask Multi-Threaded Web & REST API Server with Live MySQL (XAMPP) & Engine E2
=============================================================================
"""

import os
import sys
from flask import Flask, jsonify, request, send_from_directory

if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

PORT = 8001
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

from e2_engine import E2_ENGINE

app = Flask(__name__, static_folder=DIRECTORY)


@app.after_request
def add_cors_headers(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return resp


@app.route("/")
def serve_index():
    return send_from_directory(DIRECTORY, "index.html")


@app.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory(DIRECTORY, filename)


# =====================================================================
# Core Full-Stack State & Stakeholder Endpoints
# =====================================================================
@app.route("/api/state", methods=["GET"])
def api_state():
    return jsonify(E2_ENGINE.get_full_state())


@app.route("/api/status", methods=["GET"])
def api_status():
    st = E2_ENGINE.get_full_state()
    return jsonify({
        "system": "GridPulse Smart Electricity System",
        "team": "C13",
        "guide": "Dr. Prema A",
        "db_connected": st["db_connected"],
        "db_source": st["db_source"],
        "total_capacity_kw": st["total_capacity_kw"],
        "remaining_budget_kw": st["remaining_budget_kw"],
        "allocated_kw": st["allocated_kw"],
        "lock_state": st["lock_state"],
    })


@app.route("/api/requests", methods=["GET", "POST"])
def api_requests():
    if request.method == "GET":
        return jsonify(E2_ENGINE.get_full_state()["requests"])
    data = request.get_json(silent=True) or {}
    dept = data.get("dept", "CSE")
    kw = int(data.get("kw", 25))
    just = data.get("justification", "") or data.get("reason", "")
    building = data.get("building", "")
    return jsonify(E2_ENGINE.submit_power_request(dept, kw, just, building=building))


@app.route("/api/approve", methods=["POST"])
def api_approve():
    data = request.get_json(silent=True) or {}
    req_id = data.get("req_id", "REQ-101")
    decision = data.get("decision", "approved")
    reason = data.get("reason", "")
    use_lock = bool(data.get("use_lock", True))
    return jsonify(E2_ENGINE.approve_request(req_id, decision=decision, reason=reason, use_lock=use_lock))


@app.route("/api/energize", methods=["POST"])
def api_energize():
    data = request.get_json(silent=True) or {}
    req_id = data.get("req_id", "REQ-101")
    return jsonify(E2_ENGINE.energize_request(req_id))


@app.route("/api/readings", methods=["POST"])
def api_readings():
    data = request.get_json(silent=True) or {}
    dept = data.get("dept", "CSE")
    units = float(data.get("units", 380))
    return jsonify(E2_ENGINE.ingest_reading(dept, units))


@app.route("/api/reset_budget", methods=["POST"])
def api_reset_budget():
    data = request.get_json(silent=True) or {}
    load_preset = bool(data.get("preset", False))
    return jsonify(E2_ENGINE.reset_budget(load_preset=load_preset))


# =====================================================================
# Engine 2 (OS Concurrency & Approval Control) Endpoints
# =====================================================================
@app.route("/api/os/requests", methods=["GET", "POST"])
def api_os_requests():
    if request.method == "GET":
        return jsonify(E2_ENGINE.get_full_state()["requests"])
    data = request.get_json(silent=True) or {}
    dept = data.get("dept", "CSE")
    kw = int(data.get("kw", 25))
    reason = data.get("reason", "") or data.get("justification", "")
    building = data.get("building", "")
    return jsonify(E2_ENGINE.submit_power_request(dept, kw, reason, building=building))


@app.route("/api/os/approve/<req_id>", methods=["POST"])
def api_os_approve(req_id):
    return jsonify(E2_ENGINE.approve_request(req_id, decision="approved", use_lock=True))


@app.route("/api/os/reject/<req_id>", methods=["POST"])
def api_os_reject(req_id):
    data = request.get_json(silent=True) or {}
    reason = data.get("reason", "Rejected by Facilities Administrator")
    return jsonify(E2_ENGINE.approve_request(req_id, decision="rejected", reason=reason, use_lock=True))


@app.route("/api/os/simulate", methods=["POST"])
def api_os_simulate():
    data = request.get_json(silent=True) or {}
    req_ids = data.get("request_ids", [])
    use_lock = bool(data.get("use_lock", True))
    mode = data.get("mode", "threadpool")
    return jsonify(E2_ENGINE.simulate_concurrent_approvals(req_ids, use_lock=use_lock, mode=mode))


@app.route("/api/os/preset", methods=["POST"])
def api_os_preset():
    return jsonify(E2_ENGINE.reset_budget(load_preset=True))


@app.route("/api/os/budget", methods=["GET"])
def api_os_budget():
    st = E2_ENGINE.get_full_state()
    return jsonify({
        "total_capacity_kw": st["total_capacity_kw"],
        "remaining_budget_kw": st["remaining_budget_kw"],
        "allocated_kw": st["allocated_kw"],
        "utilization_pct": st["utilization_pct"],
        "lock_state": st["lock_state"],
    })


@app.route("/api/os/logs", methods=["GET"])
def api_os_logs():
    return jsonify(E2_ENGINE.get_full_state()["execution_logs"])


@app.route("/api/os/queue", methods=["GET"])
def api_os_queue():
    return jsonify(E2_ENGINE.get_full_state()["fifo_queue"])


@app.route("/api/os/test_idempotency", methods=["POST"])
def api_os_test_idempotency():
    data = request.get_json(silent=True) or {}
    req_id = data.get("req_id", "REQ-101")
    return jsonify(E2_ENGINE.test_idempotency(req_id))


@app.route("/api/os/test_rollback", methods=["POST"])
def api_os_test_rollback():
    data = request.get_json(silent=True) or {}
    req_id = data.get("req_id", "REQ-101")
    return jsonify(E2_ENGINE.test_atomic_rollback(req_id))


@app.route("/api/os/test_timeout", methods=["POST"])
def api_os_test_timeout():
    return jsonify(E2_ENGINE.test_lock_timeout())


@app.route("/api/os/stress_test", methods=["POST"])
def api_os_stress_test():
    data = request.get_json(silent=True) or {}
    trials = int(data.get("trials", 100))
    return jsonify(E2_ENGINE.run_stress_test(trials=trials))


@app.route("/api/os/dispatch_next", methods=["POST"])
def api_os_dispatch_next():
    return jsonify(E2_ENGINE.dispatch_next_fifo())


# =====================================================================
# Engine 3 (DBMS) & Engine 4 (Web/RBAC) Verification Endpoints
# =====================================================================
@app.route("/api/dbms/snapshot", methods=["GET"])
def api_dbms_snapshot():
    return jsonify(E2_ENGINE.get_dbms_snapshot())


@app.route("/api/dbms/join_query", methods=["GET"])
def api_dbms_join_query():
    return jsonify(E2_ENGINE.run_dbms_join_query())


@app.route("/api/dbms/test_triggers", methods=["POST"])
def api_dbms_test_triggers():
    return jsonify(E2_ENGINE.test_dbms_triggers())


@app.route("/api/dbms/test_constraints", methods=["POST"])
def api_dbms_test_constraints():
    return jsonify(E2_ENGINE.test_dbms_constraints())


@app.route("/api/web/test_rbac", methods=["POST"])
def api_web_test_rbac():
    data = request.get_json(silent=True) or {}
    role = data.get("role", "staff")
    action = data.get("action", "approve_power_request")
    return jsonify(E2_ENGINE.test_web_rbac(role, action))


@app.route("/api/web/test_lockout", methods=["POST"])
def api_web_test_lockout():
    return jsonify(E2_ENGINE.test_web_lockout())


if __name__ == "__main__":
    print("=" * 72)
    print("[GRIDPULSE] FLASK MULTI-THREADED SERVER STARTED ON PORT 8001")
    st = E2_ENGINE.get_full_state()
    print(f"[DATABASE] {st['db_source']}")
    print(f"[HTTP] Web URL: http://localhost:{PORT} | http://127.0.0.1:{PORT}")
    print("=" * 72)
    app.run(host="0.0.0.0", port=PORT, threaded=True, use_reloader=False)
