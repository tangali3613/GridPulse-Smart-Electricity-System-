#!/usr/bin/env python3
"""
=============================================================================
GRIDPULSE - Engine 2 Simultaneous Request Concurrency Test (concurrency_test.py)
Demonstrates ThreadPoolExecutor + Mutex/InnoDB Protection & FIFO Queue Order.
=============================================================================
"""

from concurrent.futures import ThreadPoolExecutor
from e2_engine import E2_ENGINE


def run_demo():
    print("=" * 72)
    print("GRIDPULSE E2 OS CONCURRENCY TEST (CSE 60 kW | ECE 70 kW | MECH 30 kW)")
    print("=" * 72)

    E2_ENGINE.reset_budget(load_preset=True)
    request_ids = ["REQ-101", "REQ-102", "REQ-103"]

    print("\n[1] ThreadPoolExecutor Simultaneous Worker Threads (Lock ON):")
    with ThreadPoolExecutor(max_workers=3, thread_name_prefix="OSDemoThread") as executor:
        results = list(executor.map(E2_ENGINE.approve_request, request_ids))
        for req_id, result in zip(request_ids, results):
            print(f"  Request {req_id} -> {result.get('decision')} | {result.get('msg')}")

    state_after = E2_ENGINE.get_full_state()
    print(f"  Final Remaining Budget: {state_after['remaining_budget_kw']} kW / {state_after['total_capacity_kw']} kW")

    print("\n[2] Resetting to 100 kW and running Strict FIFO queue.Queue Order (A -> B -> C):")
    E2_ENGINE.reset_budget(load_preset=True)
    fifo_res = E2_ENGINE.simulate_concurrent_approvals(request_ids, use_lock=True, mode="fifo")
    for item in fifo_res["results"]:
        print(f"  FIFO {item.get('req_id')} -> {item.get('decision')} | Remaining={item.get('remaining_kw')} kW")
    print(f"  Summary: {fifo_res['summary']}")
    print("=" * 72)


if __name__ == "__main__":
    run_demo()
