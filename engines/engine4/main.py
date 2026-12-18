#!/usr/bin/env python3
"""
GridPulse Engine 4 (Web & Networks) Standalone Demo Entry Point
Owner: Megha A Imagoudanavar (02FE24BCS128)
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine4_web import Engine4Web, RBACMiddleware

def main():
    print("=" * 70)
    print("⚡ GRIDPULSE ENGINE 4 (WEB): ACCESS CONTROL & REAL-TIME DELIVERY")
    print("Owner: Megha A Imagoudanavar (SRN: 02FE24BCS128) | Team C13")
    print("=" * 70)

    e4 = Engine4Web()

    print("\n--- Test 1: Staff Authorized Action (submit_power_request) ---")
    res1 = e4.handle_request("staff", "submit_power_request")
    print(f"Status: {res1['status_code']} | Authorized: {res1['authorized']} | {res1['message']}")

    print("\n--- Test 2: Staff Unauthorized Action (approve_power_request) ---")
    res2 = e4.handle_request("staff", "approve_power_request")
    print(f"Status: {res2['status_code']} | Authorized: {res2['authorized']} | {res2['message']}")

    print("\n--- Test 3: Admin Authorized Action (approve_power_request) ---")
    res3 = e4.handle_request("admin", "approve_power_request")
    print(f"Status: {res3['status_code']} | Authorized: {res3['authorized']} | {res3['message']}")

    print("\n--- Test 4: Grid Manager Action (provide_power) ---")
    res4 = e4.handle_request("grid_manager", "provide_power")
    print(f"Status: {res4['status_code']} | Authorized: {res4['authorized']} | {res4['message']}")

    print("\n--- Test 5: Security Lockout Defense (5 Failed Logins) ---")
    email = "intruder@kletech.ac.in"
    for i in range(1, 6):
        ok, msg = e4.auth.record_attempt(email, success=False)
        print(f"  Attempt {i}: {msg}")

    print("\n✔ Engine 4 Standalone execution completed successfully.")

if __name__ == "__main__":
    main()
