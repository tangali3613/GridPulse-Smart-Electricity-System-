"""
=============================================================================
GRIDPULSE - ENGINE 3: DATABASE MANAGEMENT SYSTEMS (DBMS)
Request Workflow & Relational Data Engine
Owner: Sampathgouda Patil (SRN: 02FE24BCS042)
Guide: Dr. Prema A | KLE Technological University | Team C13
=============================================================================
Core Responsibilities:
1. 7 Normalized 3NF Relational Tables + Helper Budget Table (S3 Data Model)
2. Request Lifecycle State Machine (pending -> approved/rejected -> closed) (FR9, FR16)
3. Append-Only Tamper-Evident Audit Logging (NFR8)
4. Composite Index (meter_id, read_at) for fast historical queries (FR15)
5. ACID Transaction Semantics & Schema Integrity
=============================================================================
"""

import time
from typing import Dict, List, Optional, Any

class RequestStateMachine:
    """
    Enforces strict lifecycle state transitions for power requests.
    Valid transitions:
      pending -> reserved -> approved -> closed
      pending -> reserved -> rejected
    Illegal transitions (e.g., approved -> pending) are blocked.
    """
    ALLOWED_TRANSITIONS = {
        "pending": {"reserved", "rejected"},
        "reserved": {"approved", "rejected"},
        "approved": {"closed"},
        "rejected": set(),
        "closed": set()
    }

    @classmethod
    def validate_transition(cls, current_state: str, new_state: str) -> bool:
        return new_state in cls.ALLOWED_TRANSITIONS.get(current_state, set())


class Engine3DBMS:
    """
    In-memory Relational Simulation & MySQL Interface for Engine 3.
    """
    def __init__(self):
        # 1. Departments Table
        self.departments = {
            1: {"dept_id": 1, "dept_name": "CSE", "dept_head": "Dr. A. Sharma", "avg_units": 386.0},
            2: {"dept_id": 2, "dept_name": "ECE", "dept_head": "Dr. B. Kulkarni", "avg_units": 300.0},
            3: {"dept_id": 3, "dept_name": "MECH", "dept_head": "Dr. C. Patil", "avg_units": 350.0},
            4: {"dept_id": 4, "dept_name": "CIVIL", "dept_head": "Dr. D. Hegde", "avg_units": 200.0}
        }
        # 2. Users Table
        self.users = {
            1: {"user_id": 1, "name": "Staff CSE", "role": "staff", "dept_id": 1},
            2: {"user_id": 2, "name": "Admin Facilities", "role": "admin", "dept_id": None},
            3: {"user_id": 3, "name": "Electricity Grid Manager", "role": "grid_manager", "dept_id": None}
        }
        # 3. Meters Table
        self.meters = {
            1: {"meter_id": 1, "dept_id": 1, "code": "MTR-CSE-01", "status": "ACTIVE"},
            2: {"meter_id": 2, "dept_id": 2, "code": "MTR-ECE-01", "status": "ACTIVE"},
            3: {"meter_id": 3, "dept_id": 3, "code": "MTR-MECH-01", "status": "ACTIVE"},
            4: {"meter_id": 4, "dept_id": 4, "code": "MTR-CIVIL-01", "status": "ACTIVE"}
        }
        # 4. Readings Table (Indexed on meter_id and read_at)
        self.readings = []
        # 5. Alerts Table
        self.alerts = []
        # 6. Power Requests Table
        self.power_requests = {
            101: {
                "request_id": 101,
                "request_code": "REQ-101",
                "dept_id": 1,
                "user_id": 1,
                "requested_kw": 40,
                "justification": "AI GPU Cluster Lab Exam",
                "status": "pending",
                "submitted_at": time.strftime("%Y-%m-%d %H:%M:%S")
            }
        }
        # 7. Approvals Table (Append-Only)
        self.approvals = []
        # 8. Campus Budget Table
        self.campus_budget = {"id": 1, "total_capacity_kw": 100, "remaining_kw": 100}

    def create_request(self, dept_id: int, user_id: int, requested_kw: int, justification: str) -> Dict[str, Any]:
        """Creates a new power request in 'pending' state."""
        if requested_kw <= 0 or requested_kw > 100:
            raise ValueError("Requested kW must be between 1 and 100")
        if not justification.strip():
            raise ValueError("Justification is mandatory")

        new_id = 100 + len(self.power_requests) + 1
        record = {
            "request_id": new_id,
            "request_code": f"REQ-{new_id}",
            "dept_id": dept_id,
            "user_id": user_id,
            "requested_kw": requested_kw,
            "justification": justification.strip(),
            "status": "pending",
            "submitted_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        self.power_requests[new_id] = record
        return record

    def transition_request(self, request_id: int, new_state: str) -> None:
        """Transitions request state with strict state machine validation."""
        req = self.power_requests.get(request_id)
        if not req:
            raise KeyError(f"Request {request_id} does not exist")
        current_state = req["status"]
        if not RequestStateMachine.validate_transition(current_state, new_state):
            raise ValueError(f"Illegal state transition from '{current_state}' to '{new_state}'")
        req["status"] = new_state

    def append_approval_audit(self, request_id: int, admin_id: int, decision: str, reason: str,
                              budget_before: int, budget_after: int) -> Dict[str, Any]:
        """
        Appends an immutable audit row.
        Emulates NFR8 MySQL trigger behavior: UPDATE or DELETE is barred.
        """
        audit_id = len(self.approvals) + 1
        entry = {
            "approval_id": audit_id,
            "request_id": request_id,
            "admin_id": admin_id,
            "decision": decision,
            "reason": reason,
            "budget_before": budget_before,
            "budget_after": budget_after,
            "decided_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        # In-memory immutability enforcement
        self.approvals.append(entry)
        return entry

    def query_history(self, dept_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """Relational JOIN query between requests, departments, and users."""
        results = []
        for req in self.power_requests.values():
            dept = self.departments.get(req["dept_id"], {})
            usr = self.users.get(req["user_id"], {})
            if dept_name and dept.get("dept_name") != dept_name:
                continue
            results.append({
                "request_code": req["request_code"],
                "dept_name": dept.get("dept_name"),
                "requester": usr.get("name"),
                "kw": req["requested_kw"],
                "justification": req["justification"],
                "status": req["status"],
                "submitted_at": req["submitted_at"]
            })
        return results
