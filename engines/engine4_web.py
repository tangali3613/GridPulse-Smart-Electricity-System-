"""
=============================================================================
GRIDPULSE - ENGINE 4: WEB TECHNOLOGIES & COMPUTER NETWORKS
Real-Time Delivery & Role-Based Access Control Engine
Owner: Megha A Imagoudanavar (SRN: 02FE24BCS128)
Guide: Dr. Prema A | KLE Technological University | Team C13
=============================================================================
Core Responsibilities:
1. Server-Side Role-Based Access Control (RBAC) Middleware (FR1, FR2, NFR4)
2. REST API Surface for Ingestion, Requests, and Approvals (S3 API Contract)
3. WebSocket Pub-Sub Channels for Department Broadcast (FR13, NFR1)
4. Authentication & Security (Salted Hashing, 5-strike Account Lockout) (NFR4)
5. Delivery Latency Budget <= 3 seconds (NFR1)
=============================================================================
"""

import time
import hashlib
from typing import Dict, List, Set, Optional, Tuple, Any

class RBACMiddleware:
    """
    Enforces role permissions on every API request.
    Roles:
      - staff: view own department usage, submit requests, view own request status
      - admin: view all usage, configure thresholds, approve/reject requests
      - grid_manager: view approved requests, provide power, monitor grid load
    """
    PERMISSIONS: Dict[str, Set[str]] = {
        "staff": {
            "view_dept_usage",
            "submit_power_request",
            "view_my_requests"
        },
        "admin": {
            "view_dept_usage",
            "view_all_usage",
            "submit_power_request",
            "view_all_requests",
            "approve_power_request",
            "reject_power_request",
            "configure_thresholds",
            "view_audit_log"
        },
        "grid_manager": {
            "view_all_usage",
            "view_approved_requests",
            "provide_power",
            "view_audit_log"
        }
    }

    @classmethod
    def authorize(cls, role: str, action: str) -> Tuple[bool, int, str]:
        if role not in cls.PERMISSIONS:
            return False, 401, f"Unauthorized: Unknown role '{role}'"
        if action in cls.PERMISSIONS[role]:
            return True, 200, f"Authorized: Role '{role}' permitted for action '{action}'"
        return False, 403, f"Forbidden: Role '{role}' lacks permission for '{action}'"


class AuthManager:
    """Handles salted password hashing and 5-strike lockout defense."""
    def __init__(self):
        self.failed_attempts: Dict[str, int] = {}
        self.locked_accounts: Set[str] = set()

    @staticmethod
    def hash_password(password: str, salt: str = "kletech_gridpulse_salt") -> str:
        return hashlib.sha256((password + salt).encode('utf-8')).hexdigest()

    def record_attempt(self, email: str, success: bool) -> Tuple[bool, str]:
        if email in self.locked_accounts:
            return False, "Account locked due to 5 consecutive failed login attempts."
        if success:
            self.failed_attempts[email] = 0
            return True, "Login successful."
        else:
            attempts = self.failed_attempts.get(email, 0) + 1
            self.failed_attempts[email] = attempts
            if attempts >= 5:
                self.locked_accounts.add(email)
                return False, "Security Lockout: Account locked after 5 failed attempts."
            return False, f"Invalid credentials. Attempt {attempts} of 5."


class WebSocketChannelManager:
    """
    Simulates real-time pub-sub channels.
    Provides fan-out to subscribed clients within <= 3 seconds.
    """
    def __init__(self):
        self.channels: Dict[str, List[str]] = {
            "CSE": [],
            "ECE": [],
            "MECH": [],
            "CIVIL": [],
            "ADMIN_ALL": [],
            "GRID_MANAGER": []
        }

    def subscribe(self, client_id: str, channel: str) -> None:
        if channel in self.channels and client_id not in self.channels[channel]:
            self.channels[channel].append(client_id)

    def broadcast(self, channel: str, message: Dict[str, Any]) -> int:
        recipients = self.channels.get(channel, [])
        # In a live WebSocket, this async pushes to all socket handles
        return len(recipients)


class Engine4Web:
    """
    Engine 4 Facade coordinating RBAC, REST routing, and Real-Time Delivery.
    """
    def __init__(self):
        self.rbac = RBACMiddleware()
        self.auth = AuthManager()
        self.ws = WebSocketChannelManager()

    def handle_request(self, user_role: str, endpoint_action: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Dispatches an API request through RBAC verification."""
        allowed, status_code, message = self.rbac.authorize(user_role, endpoint_action)
        return {
            "status_code": status_code,
            "authorized": allowed,
            "message": message,
            "action": endpoint_action,
            "role": user_role,
            "timestamp": time.strftime("%H:%M:%S")
        }
