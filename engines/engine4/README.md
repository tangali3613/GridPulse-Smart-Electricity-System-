# Engine 4: Real-Time Delivery & Access Control (Web & Networks)
**Owner:** Megha A Imagoudanavar (`02FE24BCS128`)  
**Foundational Course:** Computer Networks & Web Technologies  
**Relevant Requirements:** FR1, FR2, FR5, FR13, FR14, NFR1, NFR4, NFR5  

## Technical Overview
Engine 4 enforces server-side Role-Based Access Control (RBAC), provides REST API routing, coordinates real-time WebSocket pub-sub channels, and handles credential security with salted hashing and a 5-attempt brute-force lockout defense.

## Role Permissions (RBAC Matrix)
- **Department Staff (`staff`):**
  - Allowed: `view_dept_usage`, `submit_power_request`, `view_my_requests`
  - Blocked: `approve_power_request` (Returns HTTP 403 Forbidden)
- **Admin Facilities (`admin`):**
  - Allowed: All monitoring, threshold configuration (`k`, `N`), and request approval/rejection
- **Electricity Grid Manager (`grid_manager`):**
  - Allowed: High-voltage grid load monitoring, viewing approved requests, providing power (`Closed`)

## Real-Time Latency Target (NFR1)
- New reading ingestion to dashboard broadcast $\le 3\text{ seconds}$ (95th percentile).
- WebSocket pub-sub architecture separates broadcasts by department channels (`CSE`, `ECE`, `MECH`, `CIVIL`).

## How to Run Standalone
```powershell
python -m engines.engine4.main
python -m unittest engines.engine4.test_main
```
