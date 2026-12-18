#!/usr/bin/env python3
"""
=============================================================================
GRIDPULSE: Database Connection & Schema Bootstrap Utility (database.py)
Uses PyMySQL with InnoDB transaction support (autocommit=False) and fast
reachability caching so offline fallback is instantaneous.
=============================================================================
"""

import socket
import time
import pymysql
import pymysql.cursors


DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "gridpulse",
    "cursorclass": pymysql.cursors.DictCursor,
    "autocommit": False,
    "connect_timeout": 1,
}

_offline_until = 0.0


def _mysql_port_open() -> bool:
    global _offline_until
    now = time.time()
    if now < _offline_until:
        return False
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.2)
    try:
        s.connect((DB_CONFIG["host"], DB_CONFIG["port"]))
        s.close()
        return True
    except Exception:
        try:
            s.close()
        except Exception:
            pass
        _offline_until = now + 5.0
        return False


def get_connection():
    """Returns an open PyMySQL connection or None quickly if MySQL is offline."""
    global _offline_until
    if not _mysql_port_open():
        return None
    try:
        return pymysql.connect(**DB_CONFIG)
    except Exception:
        _offline_until = time.time() + 5.0
        return None


def ensure_runtime_tables():
    """
    Safely ensures the approval_logs table and power_requests.building column
    exist when connecting to an already-imported gridpulse database.
    """
    conn = get_connection()
    if not conn:
        return False
    try:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS approval_logs (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    request_id INT NULL,
                    request_code VARCHAR(20) NULL,
                    action VARCHAR(40) NOT NULL,
                    stage VARCHAR(40) NOT NULL DEFAULT 'CRITICAL_SECTION',
                    message VARCHAR(255) NOT NULL,
                    thread_name VARCHAR(60) NOT NULL DEFAULT 'MainThread',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_logs_request (request_code)
                ) ENGINE=InnoDB;
            """)
            cur.execute("""
                SELECT COUNT(*) AS cnt
                FROM information_schema.COLUMNS
                WHERE TABLE_SCHEMA = 'gridpulse'
                  AND TABLE_NAME = 'power_requests'
                  AND COLUMN_NAME = 'building';
            """)
            row = cur.fetchone()
            if row and row.get("cnt", 0) == 0:
                cur.execute("""
                    ALTER TABLE power_requests
                    ADD COLUMN building VARCHAR(100) NOT NULL DEFAULT 'Department Smart Meter' AFTER user_id;
                """)
            conn.commit()
        conn.close()
        return True
    except Exception:
        try:
            conn.close()
        except Exception:
            pass
        return False
