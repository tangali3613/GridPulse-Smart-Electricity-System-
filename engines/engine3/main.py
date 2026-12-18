#!/usr/bin/env python3
"""
GridPulse Engine 3 (DBMS) Standalone Demo Entry Point
Owner: Sampathgouda Patil (02FE24BCS042)
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine3_dbms import Engine3DBMS, RequestStateMachine

def main():
    print("=" * 70)
    print("⚡ GRIDPULSE ENGINE 3 (DBMS): REQUEST WORKFLOW & DATA ENGINE")
    print("Owner: Sampathgouda Patil (SRN: 02FE24BCS042) | Team C13")
    print("=" * 70)

    db = Engine3DBMS()
    print("\n[INFO] Relational Schema Loaded (7 Tables + Budget Table in 3NF)")
    for tid, d in db.departments.items():
        print(f"  • Dept #{tid}: {d['dept_name']:6} (Head: {d['dept_head']:15}, Avg: {d['avg_units']} kWh)")

    print("\n--- Test 1: Insert New Power Request (ECE, 35 kW) ---")
    new_req = db.create_request(dept_id=2, user_id=1, requested_kw=35, justification="Microcontroller lab equipment")
    print(f"Created: {new_req['request_code']} (Status: {new_req['status']}, kW: {new_req['requested_kw']})")

    print("\n--- Test 2: State Machine Transition (pending -> reserved -> approved) ---")
    req_id = new_req["request_id"]
    db.transition_request(req_id, "reserved")
    print(f"State -> {db.power_requests[req_id]['status']}")
    db.transition_request(req_id, "approved")
    print(f"State -> {db.power_requests[req_id]['status']}")

    print("\n--- Test 3: Block Illegal State Transition (approved -> pending) ---")
    try:
        db.transition_request(req_id, "pending")
        print("FAIL: Illegal transition allowed!")
    except ValueError as e:
        print(f"Blocked as expected: {e}")

    print("\n--- Test 4: Append-Only Immutable Audit Entry (NFR8) ---")
    audit_row = db.append_approval_audit(req_id, admin_id=2, decision="approved", reason="Budget capacity verified",
                                         budget_before=100, budget_after=65)
    print(f"Audit Row #{audit_row['approval_id']}: Req {audit_row['request_id']} -> {audit_row['decision']} ({audit_row['budget_before']}kW -> {audit_row['budget_after']}kW)")

    print("\n--- Test 5: Relational JOIN Query (Usage & Request History) ---")
    history = db.query_history()
    for row in history:
        print(f"  [{row['request_code']}] {row['dept_name']} | Req by: {row['requester']} | {row['kw']} kW | Status: {row['status']}")

    print("\n✔ Engine 3 Standalone execution completed successfully.")

if __name__ == "__main__":
    main()
