#!/usr/bin/env python3
"""
Unit Tests for Engine 1 (DSA)
"""
import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from engines.engine1_dsa import Engine1DSA, MeterSlidingWindow, MaxHeapAlertQueue

class TestEngine1DSA(unittest.TestCase):
    def setUp(self):
        self.e1 = Engine1DSA(allowance=100.0, k=3.0)

    def test_rolling_statistics_o1(self):
        m = MeterSlidingWindow([10.0, 12.0, 11.0, 13.0, 12.0], max_size=5)
        self.assertAlmostEqual(m.get_mean(), 11.6, places=2)
        self.assertAlmostEqual(m.get_std_dev(), 1.0198, places=2)

    def test_department_baseline_classification(self):
        # CSE avg 386 -> limit 486
        r_normal = self.e1.ingest_reading("CSE", 350.0, "09:01")
        self.assertEqual(r_normal["status"], "NORMAL")

        r_warn = self.e1.ingest_reading("CSE", 420.0, "09:02")
        self.assertEqual(r_warn["status"], "WARNING")

        r_exceed = self.e1.ingest_reading("CSE", 520.0, "09:03")
        self.assertEqual(r_exceed["status"], "EXCEEDED")

    def test_baseline_protection(self):
        # An exceeded reading must not enter window
        orig_win = list(self.e1.meters["CSE"].window)
        self.e1.ingest_reading("CSE", 550.0, "09:04")
        self.assertEqual(self.e1.meters["CSE"].window, orig_win)

    def test_validation_guard(self):
        res = self.e1.ingest_reading("CSE", -50.0)
        self.assertFalse(res["success"])
        self.assertIn("Invalid consumption units", res["error"])

    def test_max_heap_severity_ranking(self):
        heap = MaxHeapAlertQueue()
        heap.push(1, "CSE", 400.0, 0.20, "LOW")
        heap.push(2, "ECE", 480.0, 1.40, "HIGH")
        heap.push(3, "MECH", 420.0, 0.60, "MEDIUM")
        top = heap.pop()
        self.assertEqual(top["alert_id"], 2)
        self.assertEqual(top["level"], "HIGH")

if __name__ == "__main__":
    unittest.main()
