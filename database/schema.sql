-- =====================================================================
-- GRIDPULSE: Smart Electricity Meter Monitoring & Approval System
-- Team C13 | Theme 1: Role-Based Workflow Management System
-- Guide: Dr. Prema A | KLE Technological University
-- Engine 3: Request Workflow & Data Engine (DBMS) + Engine 2 (OS Logs)
-- =====================================================================

CREATE DATABASE IF NOT EXISTS gridpulse;
USE gridpulse;

-- Drop in dependency order
DROP TABLE IF EXISTS approval_logs;
DROP TABLE IF EXISTS approvals;
DROP TABLE IF EXISTS alerts;
DROP TABLE IF EXISTS readings;
DROP TABLE IF EXISTS power_requests;
DROP TABLE IF EXISTS meters;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS campus_budget;
DROP TABLE IF EXISTS departments;

-- 1. Departments Table
CREATE TABLE departments (
    dept_id INT AUTO_INCREMENT PRIMARY KEY,
    dept_name VARCHAR(30) UNIQUE NOT NULL,
    dept_head VARCHAR(60) NOT NULL,
    avg_units DECIMAL(8, 2) NOT NULL DEFAULT 350.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 2. Users Table (Role-Based Access Control)
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(60) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    role ENUM('staff', 'admin', 'grid_manager') NOT NULL,
    dept_id INT NULL,
    password_hash VARCHAR(255) NOT NULL DEFAULT 'pbkdf2_sha256$mockhash',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- 3. Meters Table
CREATE TABLE meters (
    meter_id INT AUTO_INCREMENT PRIMARY KEY,
    dept_id INT NOT NULL,
    meter_code VARCHAR(20) UNIQUE NOT NULL,
    building_name VARCHAR(100) NOT NULL DEFAULT 'Academic Block',
    installation_date DATE NOT NULL,
    status ENUM('ACTIVE', 'FAULT', 'MAINTENANCE') DEFAULT 'ACTIVE',
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 4. Readings Table (Indexed by meter_id and read_at for O(log N) historical lookups)
CREATE TABLE readings (
    reading_id INT AUTO_INCREMENT PRIMARY KEY,
    meter_id INT NOT NULL,
    units DECIMAL(8, 2) NOT NULL CHECK (units >= 0),
    read_at DATETIME NOT NULL,
    status ENUM('NORMAL', 'WARNING', 'EXCEEDED') NOT NULL,
    rolling_avg DECIMAL(8, 2) NOT NULL,
    upper_bound DECIMAL(8, 2) NOT NULL,
    UNIQUE KEY uq_meter_timestamp (meter_id, read_at),
    INDEX idx_meter_read_at (meter_id, read_at),
    FOREIGN KEY (meter_id) REFERENCES meters(meter_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 5. Alerts Table (Max-Heap Priority Queue mirror in DB)
CREATE TABLE alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    reading_id INT NOT NULL,
    severity_score DECIMAL(5, 2) NOT NULL,
    severity_level ENUM('LOW', 'MEDIUM', 'HIGH') NOT NULL,
    message VARCHAR(255) NOT NULL,
    acknowledged BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (reading_id) REFERENCES readings(reading_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 6. Power Requests Table (State Machine lifecycle)
CREATE TABLE power_requests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    request_code VARCHAR(20) UNIQUE NOT NULL,
    dept_id INT NOT NULL,
    user_id INT NOT NULL,
    building VARCHAR(100) NOT NULL DEFAULT 'Department Smart Meter',
    requested_kw INT NOT NULL CHECK (requested_kw > 0 AND requested_kw <= 100),
    justification VARCHAR(255) NOT NULL,
    status ENUM('pending', 'reserved', 'approved', 'rejected', 'closed') DEFAULT 'pending',
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 7. Approvals Table (Append-Only Audit Trail)
CREATE TABLE approvals (
    approval_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL,
    admin_id INT NOT NULL,
    decision ENUM('approved', 'rejected') NOT NULL,
    reason VARCHAR(255) NOT NULL,
    budget_before INT NOT NULL,
    budget_after INT NOT NULL,
    decided_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_approvals_request (request_id),
    FOREIGN KEY (request_id) REFERENCES power_requests(request_id) ON DELETE CASCADE,
    FOREIGN KEY (admin_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 8. Campus Power Budget Table (Row-level lock target for Engine 2 Concurrency)
CREATE TABLE campus_budget (
    id INT PRIMARY KEY,
    total_capacity_kw INT NOT NULL DEFAULT 100,
    remaining_kw INT NOT NULL CHECK (remaining_kw >= 0),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 9. Engine 2 OS Execution & Concurrency Step Logs
CREATE TABLE approval_logs (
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

-- =====================================================================
-- SEED DATA
-- =====================================================================

-- Campus Initial Budget (100 kW fixed pool)
INSERT INTO campus_budget (id, total_capacity_kw, remaining_kw) VALUES (1, 100, 100);

-- Departments with baseline averages (CSE avg = 386 -> limit = 486)
INSERT INTO departments (dept_id, dept_name, dept_head, avg_units) VALUES
(1, 'CSE', 'Dr. A. Sharma', 386.00),
(2, 'ECE', 'Dr. B. Kulkarni', 300.00),
(3, 'MECH', 'Dr. C. Patil', 350.00),
(4, 'CIVIL', 'Dr. D. Hegde', 200.00);

-- System Users with designated roles
INSERT INTO users (user_id, name, email, role, dept_id) VALUES
(1, 'Sanjeev Kulkarni (Staff CSE)', 'staff.cse@kletech.ac.in', 'staff', 1),
(2, 'Tangali Haragi (Staff ECE)', 'staff.ece@kletech.ac.in', 'staff', 2),
(3, 'Dr. Prema A (Administrator)', 'admin@kletech.ac.in', 'admin', NULL),
(4, 'Sampathgouda (Grid Manager)', 'grid.manager@kletech.ac.in', 'grid_manager', NULL);

-- Smart Meters assigned to departments
INSERT INTO meters (meter_id, dept_id, meter_code, building_name, installation_date, status) VALUES
(1, 1, 'MTR-CSE-01', 'CSE Block & AI GPU Cluster', '2026-01-10', 'ACTIVE'),
(2, 2, 'MTR-ECE-01', 'ECE VLSI & Embedded Lab', '2026-01-10', 'ACTIVE'),
(3, 3, 'MTR-MECH-01', 'Mechanical CNC Workshop', '2026-01-11', 'ACTIVE'),
(4, 4, 'MTR-CIVIL-01', 'Civil Structural Testing Wing', '2026-01-12', 'ACTIVE');

-- Initial 3 classic pending power requests for OS Engine demonstration (60, 70, 30 kW)
INSERT INTO power_requests (request_id, request_code, dept_id, user_id, building, requested_kw, justification, status) VALUES
(101, 'REQ-101', 1, 1, 'CSE Block (MTR-CSE-01)', 60, 'Annual Hackathon & AI GPU Cluster Lab Exam', 'pending'),
(102, 'REQ-102', 2, 2, 'ECE Lab (MTR-ECE-01)', 70, 'VLSI Microelectronics Fabrication & Testing', 'pending'),
(103, 'REQ-103', 3, 1, 'Mechanical Workshop (MTR-MECH-01)', 30, 'Heavy CNC Lathe & Robotics Demonstration', 'pending');

-- =====================================================================
-- TRIGGERS: NFR8 TAMPER-EVIDENT APPEND-ONLY AUDIT LOG
-- Prevents UPDATE or DELETE on the approvals table to guarantee non-repudiation
-- =====================================================================

DELIMITER $$

CREATE TRIGGER trg_approvals_no_update
BEFORE UPDATE ON approvals
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'SECURITY VIOLATION [NFR8]: approvals audit log is strictly APPEND-ONLY. UPDATE operations are prohibited.';
END$$

CREATE TRIGGER trg_approvals_no_delete
BEFORE DELETE ON approvals
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'SECURITY VIOLATION [NFR8]: approvals audit log is strictly APPEND-ONLY. DELETE operations are prohibited.';
END$$

DELIMITER ;
