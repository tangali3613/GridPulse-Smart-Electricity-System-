# 📡 GridPulse: REST API Matrix & Communication Contracts

| Method | Endpoint Path | Authorized Roles | Request Payload | Response Payload | Status Codes | Description |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/auth/login` | Public | `{"email", "password"}` | `{"token", "role", "name"}` | 200, 401, 423 | Authenticates user; locks account after 5 failed tries. |
| **GET** | `/api/usage` | Staff, Admin, Grid | Query: `?dept=CSE` | `{"dept", "readings", "avg", "limit"}` | 200, 403 | Staff receives own department; Admin/Grid receives all. |
| **POST** | `/api/readings` | Simulator | `{"dept", "units", "ts"}` | `{"status", "alert", "steps"}` | 201, 400 | Ingests reading through 8-stage DSA pipeline. |
| **POST** | `/api/requests` | Staff, Admin | `{"dept", "kw", "justification"}` | `{"request_id", "status": "pending"}` | 201, 400, 403 | Submits formal power request. |
| **GET** | `/api/requests` | Staff, Admin, Grid | Query: `?status=pending` | `[{"id", "dept", "kw", "status"}]` | 200, 403 | Lists power requests filtered by role permissions. |
| **PUT** | `/api/requests/{id}/approve` | Admin | `{"admin_id"}` | `{"decision": "approved", "remaining"}` | 200, 403, 409 | Executes atomic deduction inside Ticket Lock. |
| **PUT** | `/api/requests/{id}/reject` | Admin | `{"reason": "..."}` | `{"decision": "rejected"}` | 200, 400, 403 | Rejects request with mandatory justification. |
| **PUT** | `/api/requests/{id}/provide` | Grid Manager | None | `{"status": "closed"}` | 200, 403 | Energizes circuit and marks request closed. |
| **PUT** | `/api/config` | Admin | `{"k", "N", "allowance"}` | `{"updated": true}` | 200, 400, 403 | Modifies statistical anomaly thresholds live. |
| **GET** | `/api/audit` | Admin, Grid Manager | None | `[{"id", "decision", "who", "time"}]` | 200, 403 | Queries append-only tamper-evident audit trail. |
| **WS** | `/ws/grid-feed` | All Authenticated | WebSocket handshake | Streaming JSON meter events | 101 Switching | Subscribes to live department push channels ($\le 3$ s). |
