#!/usr/bin/env python3
"""
GridPulse Engine 2 (OS) Standalone Demo Entry Point
Owner: Tangali Haragi (02FE24BCS131)
"""
import sys
import os
import threading

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine2_os import Engine2OS

def main():
    print("=" * 70)
    print("⚡ GRIDPULSE ENGINE 2 (OS): CONCURRENCY & APPROVAL CONTROL")
    print("Owner: Tangali Haragi (SRN: 02FE24BCS131) | Team C13")
    print("=" * 70)

    e2 = Engine2OS(initial_budget_kw=100)
    print(f"\n[INFO] Campus Capacity Pool: {e2.total_capacity_kw} kW")

    print("\n--- Test 1: Single Approval inside Critical Section (CSE, 40 kW) ---")
    res1 = e2.process_approval_locked("REQ-101", "CSE", 40, justification="Lab Exam")
    print(f"Decision: {res1['decision']} | Remaining Budget: {res1['remaining_budget']} kW (Ticket #{res1['ticket']})")

    print("\n--- Test 2: Capacity Limit Rejection (ECE, 70 kW against 60 kW remaining) ---")
    res2 = e2.process_approval_locked("REQ-102", "ECE", 70, justification="Robotics Lab")
    print(f"Decision: {res2['decision']} | Remaining Budget: {res2['remaining_budget']} kW | Reason: {res2['reason']}")

    print("\n--- Test 3: Idempotency Protection (Double-Click REQ-101) ---")
    res3 = e2.process_approval_locked("REQ-101", "CSE", 40)
    print(f"Idempotent: {res3.get('idempotent_repeat')} | Remaining: {res3['remaining_budget']} kW | Message: {res3['message']}")

    print("\n--- Test 4: Atomic Transaction Rollback on Crash ---")
    res4 = e2.process_approval_locked("REQ-103", "MECH", 30, simulate_crash=True)
    print(f"Status: {res4['decision']} | Restored Budget: {res4['budget_restored']} kW")

    print("\n--- Test 5: Concurrent Race Condition (60 kW vs 70 kW) ---")
    print("Running Protected Concurrent Race with Ticket Lock...")
    race_engine = Engine2OS(initial_budget_kw=100)
    
    def worker(req_id, dept, kw):
        race_engine.process_approval_locked(req_id, dept, kw)

    t1 = threading.Thread(target=worker, args=("REQ-RACE-A", "CSE", 60))
    t2 = threading.Thread(target=worker, args=("REQ-RACE-B", "ECE", 70))
    t1.start(); t2.start()
    t1.join(); t2.join()

    approved_count = len([x for x in race_engine.audit_log if x["decision"] == "approved"])
    print(f"Protected Result: Approved Requests = {approved_count} (Expected: exactly 1), Remaining = {race_engine.remaining_budget_kw} kW")
    print(f"Invariant Checked: Remaining >= 0? -> {race_engine.remaining_budget_kw >= 0}")

    print("\n✔ Engine 2 Standalone execution completed successfully.")

if __name__ == "__main__":
    main()
