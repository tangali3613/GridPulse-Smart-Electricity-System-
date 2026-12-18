#!/usr/bin/env python3
"""
Unit Tests for Engine 3 (DBMS)
"""
import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine3_dbms import Engine3DBMS, RequestStateMachine

class TestEngine3DBMS(unittest.TestCase):
    def setUp(self):
        self.db = Engine3DBMS()

    def test_create_request_success(self):
        req = self.db.create_request(1, 1, 30, "Server upgrade")
        self.assertEqual(req["status"], "pending")
        self.assertEqual(req["requested_kw"], 30)

    def test_state_machine_valid_transitions(self):
        req = self.db.create_request(1, 1, 20, "Testing")
        rid = req["request_id"]
        # pending -> reserved
        self.db.transition_request(rid, "reserved")
        self.assertEqual(self.db.power_requests[rid]["status"], "reserved")
        # reserved -> approved
        self.db.transition_request(rid, "approved")
        self.assertEqual(self.db.power_requests[rid]["status"], "approved")
        # approved -> closed
        self.db.transition_request(rid, "closed")
        self.assertEqual(self.db.power_requests[rid]["status"], "closed")

    def test_state_machine_blocks_illegal_transitions(self):
        req = self.db.create_request(1, 1, 20, "Testing")
        rid = req["request_id"]
        with self.assertRaises(ValueError):
            self.db.transition_request(rid, "closed") # pending -> closed illegal

    def test_append_only_audit_log(self):
        entry = self.db.append_approval_audit(101, 2, "approved", "OK", 100, 60)
        self.assertEqual(entry["request_id"], 101)
        self.assertEqual(len(self.db.approvals), 1)

if __name__ == "__main__":
    unittest.main()
