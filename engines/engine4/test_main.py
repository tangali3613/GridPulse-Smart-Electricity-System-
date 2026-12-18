#!/usr/bin/env python3
"""
Unit Tests for Engine 4 (Web & Networks)
"""
import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine4_web import Engine4Web, RBACMiddleware

class TestEngine4Web(unittest.TestCase):
    def setUp(self):
        self.e4 = Engine4Web()

    def test_staff_permitted_actions(self):
        self.assertTrue(RBACMiddleware.authorize("staff", "view_dept_usage")[0])
        self.assertTrue(RBACMiddleware.authorize("staff", "submit_power_request")[0])

    def test_staff_blocked_from_admin_action(self):
        allowed, status, _ = RBACMiddleware.authorize("staff", "approve_power_request")
        self.assertFalse(allowed)
        self.assertEqual(status, 403)

    def test_admin_permitted_actions(self):
        self.assertTrue(RBACMiddleware.authorize("admin", "approve_power_request")[0])
        self.assertTrue(RBACMiddleware.authorize("admin", "configure_thresholds")[0])

    def test_grid_manager_permitted_actions(self):
        self.assertTrue(RBACMiddleware.authorize("grid_manager", "provide_power")[0])

    def test_account_lockout_after_five_failures(self):
        email = "test@kletech.ac.in"
        for _ in range(4):
            self.assertFalse(self.e4.auth.record_attempt(email, False)[0])
        # 5th attempt locks account
        res, msg = self.e4.auth.record_attempt(email, False)
        self.assertFalse(res)
        self.assertIn("Security Lockout", msg)

if __name__ == "__main__":
    unittest.main()
