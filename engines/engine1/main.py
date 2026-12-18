#!/usr/bin/env python3
"""
GridPulse Engine 1 (DSA) Standalone Demo Entry Point
Owner: Sanjeev Kulkarni (02FE24BCS140)
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine1_dsa import Engine1DSA

def main():
    print("=" * 70)
    print("⚡ GRIDPULSE ENGINE 1 (DSA): INGESTION & ANOMALY DETECTION")
    print("Owner: Sanjeev Kulkarni (SRN: 02FE24BCS140) | Team C13")
    print("=" * 70)

    e1 = Engine1DSA(allowance=100.0, k=3.0)
    print("\n[INFO] Initialized Smart Meters (Baseline: Limit = Avg + 100 kWh)")
    for dept, meter in e1.meters.items():
        avg = meter.get_mean()
        limit = avg + e1.allowance
        print(f"  • {dept:6}: Window={meter.window} -> Avg={avg:.1f} kWh, Limit={limit:.1f} kWh")

    print("\n--- Test 1: Normal Ingestion (CSE, 350 kWh) ---")
    res1 = e1.ingest_reading("CSE", 350.0, "10:00")
    print(f"Status: {res1['status']} | Avg: {res1['rolling_avg']} | Window: {res1['window']}")

    print("\n--- Test 2: Warning Spike (CSE, 420 kWh) ---")
    res2 = e1.ingest_reading("CSE", 420.0, "10:05")
    print(f"Status: {res2['status']} | Alert: {res2['alert']}")

    print("\n--- Test 3: Exceeded Upper Bound (CSE, 520 kWh) ---")
    res3 = e1.ingest_reading("CSE", 520.0, "10:10")
    print(f"Status: {res3['status']} | Alert: {res3['alert']}")
    print(f"Baseline Protection Active: Window preserved -> {res3['window']}")

    print("\n--- Test 4: Invalid Negative Input (CSE, -15 kWh) ---")
    res4 = e1.ingest_reading("CSE", -15.0, "10:15")
    print(f"Rejected: {res4['error']}")

    print("\n--- Test 5: Max-Heap Priority Alert Queue ---")
    print("Pending Alerts (Ordered by Severity):")
    for alert in e1.alert_queue.get_sorted_list():
        print(f"  • [#{alert['alert_id']}] {alert['dept']} - {alert['units']} kWh (Level: {alert['level']}, Score: {alert['severity_score']:.2f})")

    print("\n✔ Engine 1 Standalone execution completed successfully.")

if __name__ == "__main__":
    main()
