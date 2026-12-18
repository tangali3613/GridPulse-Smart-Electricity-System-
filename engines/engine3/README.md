# Engine 3: Request Workflow & Data Engine (DBMS)
**Owner:** Sampathgouda Patil (`02FE24BCS042`)  
**Foundational Course:** Database Management Systems  
**Relevant Requirements:** FR9, FR15, FR16, NFR6, NFR8  

## Technical Overview
Engine 3 controls the data persistence layer, enforces request lifecycle transitions through a finite state machine, and provides a tamper-evident audit log. The underlying database is fully normalized to 3NF to eliminate insertion, update, and deletion anomalies.

## Relational Schema (3NF)
1. `departments` (`dept_id` PK, `dept_name` UNIQUE, `dept_head`, `avg_units`)
2. `users` (`user_id` PK, `name`, `email`, `role`, `dept_id` FK)
3. `meters` (`meter_id` PK, `dept_id` FK, `meter_code`, `status`)
4. `readings` (`reading_id` PK, `meter_id` FK, `units`, `read_at`, `status`) - Indexed on `(meter_id, read_at)`
5. `alerts` (`alert_id` PK, `reading_id` FK, `severity_score`, `severity_level`)
6. `power_requests` (`request_id` PK, `dept_id` FK, `user_id` FK, `requested_kw`, `status`)
7. `approvals` (`approval_id` PK, `request_id` UNIQUE FK, `admin_id` FK, `decision`, `reason`) - Append-Only Audit Log
8. `campus_budget` (`id` PK, `total_capacity_kw`, `remaining_kw`) - Row-lock target for Engine 2

## Normalization (UNF to 3NF)
- **UNF:** Monolithic table containing repeating groups of department head and admin names.
- **1NF:** Atomic cell values, candidate keys identified.
- **2NF:** Elimination of partial functional dependencies (department details separated from power requests).
- **3NF:** Elimination of transitive functional dependencies (user roles and approval decisions isolated from primary request keys).

## How to Run Standalone
```powershell
python -m engines.engine3.main
python -m unittest engines.engine3.test_main
```
