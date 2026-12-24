# Python-Automation-Scripts
Practical Python scripts for IT troubleshooting, system monitoring, and workflow automation.

## 1. Network Uptime & Latency Logger (`network_logger.py`)
A lightweight, zero-dependency monitoring tool that pings a target host at a set interval, extracts round-trip latency, and logs results to a CSV file for historical review.

- **Use Case:** Diagnosing intermittent ISP drops, packet loss, or Wi-Fi latency spikes without installing third-party monitoring software.
- **How to Run:** `python network_logger.py`
- **Output:** Generates `network_log.csv` with `Timestamp`, `Target`, `Status`, and `Latency_ms`.
- **Cross-Platform:** Automatically adjusts `ping` flags for Windows (`-n`) and Linux/macOS (`-c`).
