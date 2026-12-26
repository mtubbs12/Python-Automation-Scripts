# Python-Automation-Scripts
Practical Python scripts for IT troubleshooting, system monitoring, and workflow automation.

## 1. Network Uptime & Latency Logger (`network_logger.py`)
A lightweight, zero-dependency monitoring tool that pings a target host at a set interval, extracts round-trip latency, and logs results to a CSV file for historical review.

- **Use Case:** Diagnosing intermittent ISP drops, packet loss, or Wi-Fi latency spikes without installing third-party monitoring software.
- **How to Run:** `python network_logger.py`
- **Output:** Generates `network_log.csv` with `Timestamp`, `Target`, `Status`, and `Latency_ms`.
- **Cross-Platform:** Automatically adjusts `ping` flags for Windows (`-n`) and Linux/macOS (`-c`).

## 2. Downloads Folder Organizer (`folder_organizer.py`)
An automated file-sorting utility that scans a target directory (defaulting to `Downloads`) and organizes loose files into categorized subfolders by extension.

- **Use Case:** Quickly clearing cluttered user workstations or shared drop folders while maintaining a clean directory structure.
- **Safety Features:** Includes a `DRY_RUN` preview mode and automatic filename collision protection (`_1`, `_2`, etc.) to prevent overwriting existing files.
- **How to Run:** `python folder_organizer.py`

## 3. System Health Snapshot (`system_health.py`)
A lightweight IT diagnostic script that collects key system metrics—OS version, hostname, local IP, uptime, CPU, RAM, and primary disk usage—displays a clean console summary, and exports a timestamped `.txt` report.

- **Use Case:** Rapidly capturing baseline workstation health to attach to helpdesk tickets or diagnose sluggish endpoints.
- **Dependencies:** `psutil` (`pip install psutil`)
- **How to Run:** `python system_health.py`

## 4. Log File Error Parser (`log_parser.py`)
A regex-based log triage script that scans `.log` or `.txt` files for critical keywords (`ERROR`, `CRITICAL`, `FAILED`, `WARNING`), tallies counts by severity, extracts matching entries with line numbers, and exports a timestamped summary report.

- **Use Case:** Rapidly isolating root-cause errors in verbose system or application logs during helpdesk and sysadmin troubleshooting.
- **Built-in Demo:** Automatically generates `sample_system.log` on first run if no source file is present.
- **How to Run:** `python log_parser.py`

## 5. Password Generator & Strength Checker (`password_tool.py`)
A lightweight security utility that generates cryptographically secure random passwords using Python's `secrets` module or evaluates existing passwords against common complexity standards without storing input.

- **Use Case:** Promoting strong password hygiene and quick security auditing during user onboarding or helpdesk support.
- **How to Run:** `python password_tool.py`

## 6. Local Network Port Scanner (`port_scanner.py`)
A multi-threaded TCP port scanner that checks common IT and sysadmin service ports (`21`, `22`, `23`, `25`, `53`, `80`, `110`, `135`, `139`, `143`, `443`, `445`, `3389`, `8080`) on a target IP or hostname.

- **Use Case:** Rapidly verifying open services, firewall rules, and network connectivity on local hosts.
- **How to Run:** `python port_scanner.py`

## 7. Automated Backup & Integrity Checker (`backup_checker.py`)
A backup utility that compresses a target directory into a timestamped `.zip` archive and verifies every archived file against its original **SHA-256 checksum**.

- **Use Case:** Ensuring critical configuration files and documentation are backed up cleanly without silent data corruption.
- **Built-in Demo:** Automatically creates `backup_demo_source/` on first run if no source directory is present.
- **How to Run:** `python backup_checker.py`
