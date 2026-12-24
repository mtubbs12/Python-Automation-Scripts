import csv
import os
import platform
import re
import subprocess
import time
from datetime import datetime

# --- CONFIGURATION ---
TARGET_HOST = "8.8.8.8"       # Google DNS (or change to your router IP, e.g. 192.168.1.1)
CHECK_INTERVAL = 5            # Seconds between pings
LOG_FILE = "network_log.csv"


def ping_host(host: str) -> tuple[bool, float | None]:
    """Pings a host once and returns (is_up, latency_ms)."""
    is_windows = platform.system().lower() == "windows"
    # Windows uses '-n' for count; Linux/macOS use '-c'
    param = "-n" if is_windows else "-c"
    command = ["ping", param, "1", host]

    try:
        output = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5,
        )
        if output.returncode != 0:
            return False, None

        # Extract latency (e.g., "time=14ms" or "time<1ms" or "time=14.2 ms")
        match = re.search(r"time[=<]\s*([\d.]+)\s*ms", output.stdout, re.IGNORECASE)
        latency = float(match.group(1)) if match else None
        return True, latency

    except subprocess.TimeoutExpired:
        return False, None


def init_csv(filepath: str) -> None:
    """Creates the CSV file with headers if it doesn't already exist."""
    if not os.path.exists(filepath):
        with open(filepath, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Target", "Status", "Latency_ms"])


def log_result(filepath: str, host: str, is_up: bool, latency: float | None) -> None:
    """Appends a single ping result to the CSV and prints it to the console."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "UP" if is_up else "DOWN"
    latency_str = f"{latency:.1f}" if latency is not None else "N/A"

    with open(filepath, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, host, status, latency_str])

    print(f"[{timestamp}] {host} | Status: {status:<4} | Latency: {latency_str} ms")


def main() -> None:
    init_csv(LOG_FILE)
    print(f"Monitoring {TARGET_HOST} every {CHECK_INTERVAL}s -> logging to {LOG_FILE}")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            is_up, latency = ping_host(TARGET_HOST)
            log_result(LOG_FILE, TARGET_HOST, is_up, latency)
            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("\nMonitoring stopped. Log saved.")


if __name__ == "__main__":
    main()