#!/usr/bin/env python3
"""
Unit Tests for Engine 2 (OS)
"""
import unittest
import threading
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine2_os import Engine2OS, FairTicketLock

class TestEngine2OS(unittest.TestCase):
    def setUp(self):
        self.e2 = Engine2OS(initial_budget_kw=100)

    def test_single_approval_success(self):
        res = self.e2.process_approval_locked("REQ-1", "CSE", 40)
        self.assertEqual(res["decision"], "approved")
        self.assertEqual(self.e2.remaining_budget_kw, 60)

    def test_insufficient_budget_rejected(self):
        self.e2.process_approval_locked("REQ-1", "CSE", 60)
        res = self.e2.process_approval_locked("REQ-2", "ECE", 50)
        self.assertEqual(res["decision"], "rejected")
        self.assertEqual(self.e2.remaining_budget_kw, 40)

    def test_idempotent_double_click(self):
        self.e2.process_approval_locked("REQ-1", "CSE", 30)
        self.assertEqual(self.e2.remaining_budget_kw, 70)
        # Duplicate
        dup_res = self.e2.process_approval_locked("REQ-1", "CSE", 30)
        self.assertTrue(dup_res.get("idempotent_repeat"))
        self.assertEqual(self.e2.remaining_budget_kw, 70) # Unchanged

    def test_atomic_rollback_on_crash(self):
        res = self.e2.process_approval_locked("REQ-CRASH", "MECH", 40, simulate_crash=True)
        self.assertEqual(res["decision"], "ROLLED_BACK")
        self.assertEqual(self.e2.remaining_budget_kw, 100)

    def test_1000_pair_concurrency_invariant(self):
        # 1,000 iterations of simultaneous 60 kW and 70 kW requests
        over_approvals = 0
        for _ in range(1000):
            eng = Engine2OS(initial_budget_kw=100)
            t1 = threading.Thread(target=eng.process_approval_locked, args=("A", "CSE", 60))
            t2 = threading.Thread(target=eng.process_approval_locked, args=("B", "ECE", 70))
            t1.start(); t2.start()
            t1.join(); t2.join()

            if eng.remaining_budget_kw < 0 or len([x for x in eng.audit_log if x["decision"] == "approved"]) > 1:
                over_approvals += 1

        self.assertEqual(over_approvals, 0, "Race condition detected! Over-approvals must be strictly 0.")

if __name__ == "__main__":
    unittest.main()
