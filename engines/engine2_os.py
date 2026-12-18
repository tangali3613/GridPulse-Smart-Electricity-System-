"""
=============================================================================
GRIDPULSE - ENGINE 2: OPERATING SYSTEMS (OS)
Concurrency & Approval Control Engine
Owner: Tangali Haragi (SRN: 02FE24BCS131)
Guide: Dr. Prema A | KLE Technological University | Team C13
=============================================================================
Core Responsibilities:
1. Fair Ticket Lock (FIFO Mutual Exclusion) - eliminates thread starvation (FR12)
2. Critical Section for shared remaining budget access (FR10)
3. Atomic Transaction (BEGIN -> READ -> CHECK -> DEDUCT -> COMMIT / ROLLBACK) (FR11)
4. Race Condition & Lost Update Prevention (FR12, NFR3)
5. Idempotent Execution via Request ID hash cache (FR17)
6. Append-Only In-Memory Audit Trail (NFR8)
=============================================================================
"""

import threading
import time
from typing import Dict, List, Optional, Tuple, Any

class FairTicketLock:
    """
    Ticket Lock algorithm for fair mutual exclusion.
    Guarantees strict First-Come-First-Served (FCFS) ordering.
    Unlike standard mutex locks, no thread can starve.
    """
    def __init__(self):
        self._next_ticket = 0
        self._now_serving = 0
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)

    def acquire(self, timeout: Optional[float] = None) -> int:
        with self._lock:
            my_ticket = self._next_ticket
            self._next_ticket += 1

            start_time = time.time()
            while self._now_serving != my_ticket:
                remaining = None
                if timeout is not None:
                    elapsed = time.time() - start_time
                    remaining = timeout - elapsed
                    if remaining <= 0:
                        raise TimeoutError(f"Ticket #{my_ticket} timed out waiting for turnstile")
                self._cond.wait(timeout=remaining)
            return my_ticket

    def release(self) -> None:
        with self._lock:
            self._now_serving += 1
            self._cond.notify_all()

    @property
    def state(self) -> Dict[str, int]:
        with self._lock:
            return {
                "next_ticket": self._next_ticket,
                "now_serving": self._now_serving
            }


class Engine2OS:
    """
    Engine 2 Facade for Concurrency, Ticket Locking, Atomic Budget Deduction,
    and Idempotent Approvals.
    """
    def __init__(self, initial_budget_kw: int = 100):
        self.total_capacity_kw = initial_budget_kw
        self.remaining_budget_kw = initial_budget_kw
        self.ticket_lock = FairTicketLock()
        self.idempotency_cache: Dict[str, Dict[str, Any]] = {}
        self.audit_log: List[Dict[str, Any]] = []
        self._lock = threading.Lock() # Internal protection for data collections

    def process_approval_locked(self, request_id: str, dept: str, requested_kw: int,
                                admin_user: str = "Admin", justification: str = "",
                                simulate_crash: bool = False) -> Dict[str, Any]:
        """
        Executes a power approval inside the Ticket Lock Critical Section.
        Guarantees:
        1. Atomic verification and deduction of remaining capacity
        2. Automatic rollback if any crash or error is injected
        3. Idempotent result if request_id was previously executed
        """
        # Idempotency Check (FR17)
        with self._lock:
            if request_id in self.idempotency_cache:
                cached = self.idempotency_cache[request_id]
                return {
                    "success": True,
                    "idempotent_repeat": True,
                    "decision": cached["decision"],
                    "remaining_budget": self.remaining_budget_kw,
                    "message": "Duplicate request detected; returned cached decision without double deduction."
                }

        # Acquire Fair Ticket Lock (Mutual Exclusion)
        ticket = self.ticket_lock.acquire(timeout=5.0)
        budget_before = self.remaining_budget_kw
        decision = "rejected"
        reason = ""

        try:
            # --- BEGIN CRITICAL SECTION ---
            # 1. Read & Check Capacity Invariant: requested <= remaining
            if requested_kw > self.remaining_budget_kw:
                decision = "rejected"
                reason = f"Insufficient power capacity (requested {requested_kw} kW, available {self.remaining_budget_kw} kW)."
            else:
                # 2. Deduct Budget
                self.remaining_budget_kw -= requested_kw

                # 3. Fault Injection Test
                if simulate_crash:
                    raise RuntimeError("Simulated OS worker crash before transaction COMMIT!")

                decision = "approved"
                reason = f"Power budget allocated successfully ({requested_kw} kW assigned to {dept})."

            # 4. Write to Append-Only Audit Trail
            audit_entry = {
                "request_id": request_id,
                "ticket_num": ticket,
                "dept": dept,
                "requested_kw": requested_kw,
                "decision": decision,
                "reason": reason,
                "budget_before": budget_before,
                "budget_after": self.remaining_budget_kw,
                "decided_by": admin_user,
                "timestamp": time.strftime("%H:%M:%S")
            }
            with self._lock:
                self.audit_log.append(audit_entry)
                self.idempotency_cache[request_id] = audit_entry

            return {
                "success": True,
                "ticket": ticket,
                "decision": decision,
                "reason": reason,
                "budget_before": budget_before,
                "remaining_budget": self.remaining_budget_kw
            }

        except Exception as e:
            # Atomic Rollback (FR11)
            self.remaining_budget_kw = budget_before
            rollback_entry = {
                "request_id": request_id,
                "ticket_num": ticket,
                "dept": dept,
                "requested_kw": requested_kw,
                "decision": "ROLLED_BACK",
                "reason": f"Atomic Rollback: {str(e)}",
                "budget_before": budget_before,
                "budget_after": self.remaining_budget_kw,
                "decided_by": "SYSTEM_ROLLBACK",
                "timestamp": time.strftime("%H:%M:%S")
            }
            with self._lock:
                self.audit_log.append(rollback_entry)
            return {
                "success": False,
                "error": str(e),
                "decision": "ROLLED_BACK",
                "budget_restored": self.remaining_budget_kw
            }
        finally:
            # Release Ticket Lock
            self.ticket_lock.release()

    def simulate_unprotected_race(self, req_a: Dict[str, Any], req_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Demonstrates the classic Lost Update / Over-Allocation concurrency bug
        when NO locking protection is present.
        """
        # Both read the same initial budget concurrently
        read_budget = self.remaining_budget_kw
        approved = []

        if req_a["kw"] <= read_budget:
            self.remaining_budget_kw -= req_a["kw"]
            approved.append(req_a["id"])

        if req_b["kw"] <= read_budget:
            self.remaining_budget_kw -= req_b["kw"]
            approved.append(req_b["id"])

        invariant_violated = self.remaining_budget_kw < 0 or len(approved) > 1
        return {
            "lock_enabled": False,
            "approved_requests": approved,
            "final_budget": self.remaining_budget_kw,
            "invariant_violated": invariant_violated,
            "explanation": "LOST UPDATE BUG: Both worker threads read 100 kW simultaneously and deducted without synchronization!"
        }
