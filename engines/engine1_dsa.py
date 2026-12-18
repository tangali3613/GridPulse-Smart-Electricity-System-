"""
=============================================================================
GRIDPULSE - ENGINE 1: DATA STRUCTURES & ALGORITHMS (DSA)
Reading Ingestion & Real-Time Anomaly Detection Engine
Owner: Sanjeev Kulkarni (SRN: 02FE24BCS140)
Guide: Dr. Prema A | KLE Technological University | Team C13
=============================================================================
Core Responsibilities:
1. Hash Map for O(1) meter lookups (FR3)
2. Guard Clauses for input validation (FR3, UC6)
3. Hash Set for duplicate timestamp filtering (FR3)
4. Circular Buffer Queue for sliding window of size N (FR4)
5. Running Sums (SumX, SumXX) for O(1) rolling mean and std-dev (FR4, NFR2)
6. Department Baseline Rule: Limit = Average + 100 kWh (College Rule)
7. Statistical Threshold: mu + k * sigma (FR6, FR8)
8. Baseline Protection: Exceeded values are barred from inflating the window
9. Max-Heap Priority Queue for ranking simultaneous anomaly alerts (FR7)
=============================================================================
"""

import math
import heapq
import time
from typing import Dict, List, Optional, Tuple, Any

class MaxHeapAlertQueue:
    """
    Max-Heap Priority Queue for ranking simultaneous anomaly alerts by severity.
    Severity Score S = (reading - average) / allowance.
    Highest severity anomaly is always maintained at the root (top) in O(1).
    Insertion and extraction take O(log N) time.
    """
    def __init__(self):
        self._heap = []
        self._counter = 0

    def push(self, alert_id: int, dept: str, units: float, severity_score: float, level: str) -> None:
        # Python heapq is min-heap; negate severity_score to implement max-heap
        self._counter += 1
        heapq.heappush(self._heap, (-severity_score, self._counter, {
            "alert_id": alert_id,
            "dept": dept,
            "units": units,
            "severity_score": severity_score,
            "level": level,
            "timestamp": time.strftime("%H:%M:%S")
        }))

    def pop(self) -> Optional[Dict[str, Any]]:
        if not self._heap:
            return None
        _, _, item = heapq.heappop(self._heap)
        return item

    def peek(self) -> Optional[Dict[str, Any]]:
        if not self._heap:
            return None
        return self._heap[0][2]

    def get_sorted_list(self) -> List[Dict[str, Any]]:
        # Non-destructive sort copy
        copy_heap = list(self._heap)
        sorted_items = []
        while copy_heap:
            _, _, item = heapq.heappop(copy_heap)
            sorted_items.append(item)
        return sorted_items

    def __len__(self) -> int:
        return len(self._heap)


class MeterSlidingWindow:
    """
    Maintains a sliding window of the last N readings using a circular buffer queue.
    Calculates rolling mean and standard deviation in O(1) time using running sums.
    """
    def __init__(self, initial_values: List[float], max_size: int = 5):
        self.max_size = max_size
        self.window = list(initial_values[-max_size:])
        self.sum_x = sum(self.window)
        self.sum_xx = sum(x * x for x in self.window)

    def get_mean(self) -> float:
        if not self.window:
            return 0.0
        return self.sum_x / len(self.window)

    def get_std_dev(self) -> float:
        n = len(self.window)
        if n < 2:
            return 0.0
        mean = self.get_mean()
        variance = (self.sum_xx / n) - (mean * mean)
        return math.sqrt(max(0.0, variance))

    def update(self, new_val: float) -> Tuple[float, float, float]:
        """
        Dequeues the oldest value and enqueues the new value.
        Updates running sums in O(1) time.
        """
        if len(self.window) >= self.max_size:
            oldest = self.window.pop(0)
            self.sum_x -= oldest
            self.sum_xx -= (oldest * oldest)
        else:
            oldest = 0.0

        self.window.append(new_val)
        self.sum_x += new_val
        self.sum_xx += (new_val * new_val)
        return oldest, self.get_mean(), self.get_std_dev()


class Engine1DSA:
    """
    Complete Engine 1 Facade for Ingestion, Validation, Rolling Statistics,
    and Anomaly Alert Detection.
    """
    def __init__(self, allowance: float = 100.0, k: float = 3.0):
        self.allowance = allowance
        self.k = k
        self.seen_timestamps = set()
        self.alert_queue = MaxHeapAlertQueue()
        self.alert_seq = 0

        # Department smart meters (Hash Map)
        # CSE baseline: avg = 386.0 -> limit = 486.0 kWh
        self.meters = {
            "CSE": MeterSlidingWindow([380.0, 390.0, 386.0, 384.0, 390.0]),
            "ECE": MeterSlidingWindow([300.0, 305.0, 295.0, 300.0, 300.0]),
            "MECH": MeterSlidingWindow([350.0, 345.0, 355.0, 350.0, 350.0]),
            "CIVIL": MeterSlidingWindow([200.0, 205.0, 195.0, 200.0, 200.0])
        }

    def ingest_reading(self, dept: str, units_raw: Any, timestamp: Optional[str] = None) -> Dict[str, Any]:
        """
        Ingests, validates, classifies and detects anomalies in a meter reading.
        Follows the 8-stage algorithmic pipeline.
        """
        pipeline_log = []
        pipeline_steps = []

        # Stage 1: Hash Map Meter Lookup - O(1)
        if dept not in self.meters:
            return {
                "success": False,
                "error": f"Unknown department/meter key '{dept}'",
                "steps": ["HASH_MAP_MISS"],
                "logs": ["Stage 1 [Hash Map]: Key not found in meter registry. Rejected in O(1)."]
            }
        meter = self.meters[dept]
        pipeline_steps.append("HASH_MAP_LOOKUP")
        pipeline_log.append(f"Stage 1 [Hash Map]: Resolved '{dept}' meter state in O(1) time.")

        # Stage 2: Guard Clause Validation - O(1)
        try:
            units = float(units_raw)
            if math.isnan(units) or units < 0.0 or units > 5000.0:
                raise ValueError("Out of range")
        except (ValueError, TypeError):
            return {
                "success": False,
                "error": f"Invalid consumption units '{units_raw}'. Must be numeric >= 0.",
                "steps": pipeline_steps + ["VALIDATION_FAIL"],
                "logs": pipeline_log + ["Stage 2 [Validation]: Input validation guard rejected malformed reading."]
            }
        pipeline_steps.append("GUARD_VALIDATION")
        pipeline_log.append(f"Stage 2 [Validation]: Units {units:.2f} kWh verified valid [0, 5000].")

        # Stage 3: Duplicate Timestamp Suppression - O(1)
        if timestamp:
            ts_key = f"{dept}@{timestamp}"
            if ts_key in self.seen_timestamps:
                return {
                    "success": False,
                    "error": f"Duplicate timestamp '{timestamp}' for {dept}",
                    "steps": pipeline_steps + ["DUPLICATE_REJECT"],
                    "logs": pipeline_log + [f"Stage 3 [Hash Set]: Timestamp key '{ts_key}' already exists. Deduplicated in O(1)."]
                }
            self.seen_timestamps.add(ts_key)
        pipeline_steps.append("HASH_SET_DEDUP")
        pipeline_log.append("Stage 3 [Hash Set]: Timestamp verified unique.")

        # Stage 4: Rolling Statistics via Running Sums - O(1)
        current_avg = meter.get_mean()
        current_sigma = meter.get_std_dev()
        pipeline_steps.append("RUNNING_SUMS")
        pipeline_log.append(f"Stage 4 [Running Sums]: Rolling Mean = {current_avg:.2f} kWh, StdDev = {current_sigma:.2f} kWh.")

        # Stage 5: Department Upper Bound & Threshold Evaluation - O(1)
        dept_limit = current_avg + self.allowance
        stat_limit = current_avg + (self.k * current_sigma)
        pipeline_steps.append("UPPER_BOUND")
        pipeline_log.append(f"Stage 5 [Upper Bound]: Ceiling = {current_avg:.2f} + {self.allowance:.2f} = {dept_limit:.2f} kWh (mu + {self.k}*sigma = {stat_limit:.2f} kWh).")

        # Stage 6: Three-Tier Classification
        if units <= current_avg:
            status = "NORMAL"
        elif units <= dept_limit:
            status = "WARNING"
        else:
            status = "EXCEEDED"
        pipeline_steps.append("THRESHOLD_CLASSIFY")
        pipeline_log.append(f"Stage 6 [Classification]: Reading classified as '{status}'.")

        # Stage 7: Max-Heap Priority Alert Queue - O(log N)
        alert_info = None
        if status != "NORMAL":
            severity_score = (units - current_avg) / self.allowance
            level = "HIGH" if severity_score > 1.0 else ("MEDIUM" if severity_score > 0.4 else "LOW")
            self.alert_seq += 1
            self.alert_queue.push(self.alert_seq, dept, units, severity_score, level)
            alert_info = {
                "id": self.alert_seq,
                "dept": dept,
                "units": units,
                "status": status,
                "score": round(severity_score, 2),
                "level": level
            }
            pipeline_steps.append("MAX_HEAP_PQ")
            pipeline_log.append(f"Stage 7 [Max-Heap]: Alert #{self.alert_seq} ({level}, Score: {severity_score:.2f}) sifted into priority queue.")

        # Stage 8: Circular Buffer Window Update
        if status == "EXCEEDED":
            pipeline_log.append(f"Stage 8 [Baseline Protection]: Reading {units:.2f} kWh exceeds department limit! Barred from sliding window to prevent mean corruption. Staff must request power.")
        else:
            oldest, new_avg, new_sd = meter.update(units)
            pipeline_steps.append("CIRCULAR_WINDOW")
            pipeline_log.append(f"Stage 8 [Circular Buffer]: Evicted oldest value {oldest:.2f}, appended {units:.2f}. New Mean: {new_avg:.2f} kWh.")

        return {
            "success": True,
            "dept": dept,
            "units": units,
            "status": status,
            "rolling_avg": round(current_avg, 2),
            "upper_bound": round(dept_limit, 2),
            "stat_threshold": round(stat_limit, 2),
            "alert": alert_info,
            "window": list(meter.window),
            "steps": pipeline_steps,
            "logs": pipeline_log
        }
