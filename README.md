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
