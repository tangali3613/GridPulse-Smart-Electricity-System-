#!/usr/bin/env python3
"""
=============================================================================
GRIDPULSE: MASTER INTEGRATION TEST RUNNER
Runs all 4 Engine Unit Tests & Integration Regression
Team C13 | KLE Technological University | Guide: Dr. Prema A
=============================================================================
"""

import unittest
import sys
import os

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from engines.engine1.test_main import TestEngine1DSA
from engines.engine2.test_main import TestEngine2OS
from engines.engine3.test_main import TestEngine3DBMS
from engines.engine4.test_main import TestEngine4Web

def run_suite():
    print("=" * 75)
    print("GRIDPULSE: EXECUTING ALL 4 ENGINE TEST SUITES")
    print("=" * 75)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTest(loader.loadTestsFromTestCase(TestEngine1DSA))
    suite.addTest(loader.loadTestsFromTestCase(TestEngine2OS))
    suite.addTest(loader.loadTestsFromTestCase(TestEngine3DBMS))
    suite.addTest(loader.loadTestsFromTestCase(TestEngine4Web))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("=" * 75)
    if result.wasSuccessful():
        print(f"[SUCCESS] ALL {result.testsRun} ENGINE TESTS PASSED WITH 0 ERRORS / 0 FAILURES!")
    else:
        print(f"[FAIL] Tests failed: {len(result.failures)} failures, {len(result.errors)} errors.")
    print("=" * 75)
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_suite()
    sys.exit(0 if success else 1)
