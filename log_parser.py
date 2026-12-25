import re
from collections import Counter
from datetime import datetime
from pathlib import Path

# --- CONFIGURATION ---
LOG_FILE = Path("sample_system.log")
KEYWORDS = ["ERROR", "CRITICAL", "FAILED", "WARNING"]


def create_sample_log(filepath: Path) -> None:
    """Generates a realistic sample log file for immediate testing."""
    sample_lines = [
        "2026-12-24 22:01:12 [INFO] Service 'AuthDaemon' started successfully.",
        "2026-12-24 22:04:33 [WARNING] Disk usage on /var/log reached 82%.",
        "2026-12-24 22:07:19 [ERROR] Database connection timed out after 30s (db-prod-01).",
        "2026-12-24 22:07:21 [INFO] Retrying database connection (attempt 1/3)...",
        "2026-12-24 22:07:51 [CRITICAL] Database unreachable; switching to read-only mode.",
        "2026-12-24 22:12:04 [FAILED] Scheduled backup job 'nightly_sync' exited with code 1.",
        "2026-12-24 22:15:40 [INFO] Health check passed for gateway 192.168.68.1.",
        "2026-12-24 22:19:02 [ERROR] Failed to write session token for user 'jdoe'.",
        "2026-12-24 22:25:18 [WARNING] High memory usage detected: 88.4% utilized.",
    ]
    filepath.write_text("\n".join(sample_lines) + "\n", encoding="utf-8")
    print(f"Created sample log file: {filepath}")


def parse_log(filepath: Path, keywords: list[str]) -> None:
    """Scans a log file for target keywords and exports a summary report."""
    if not filepath.exists():
        create_sample_log(filepath)

    pattern = re.compile(r"\b(" + "|".join(re.escape(k) for k in keywords) + r")\b", re.IGNORECASE)
    counts = Counter()
    matches = []

    with filepath.open("r", encoding="utf-8", errors="ignore") as f:
        for line_num, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            found = pattern.search(line)
            if found:
                level = found.group(1).upper()
                counts[level] += 1
                matches.append(f"[Line {line_num:>4}] [{level:<8}] {line}")

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_lines = [
        "=" * 60,
        "                 LOG FILE ERROR SUMMARY",
        "=" * 60,
        f"Source File  : {filepath}",
        f"Generated    : {now_str}",
        f"Total Matches: {len(matches)}",
        "-" * 60,
        "Breakdown by Keyword:",
    ]

    for kw in keywords:
        report_lines.append(f"  {kw:<10}: {counts.get(kw.upper(), 0)}")

    report_lines.extend([
        "-" * 60,
        "Matched Entries:",
        *(matches if matches else ["  No matching entries found."]),
        "=" * 60,
    ])

    report_text = "\n".join(report_lines)
    print("\n" + report_text + "\n")

    output_file = Path(f"log_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
    output_file.write_text(report_text + "\n", encoding="utf-8")
    print(f"Summary saved to: {output_file}")


if __name__ == "__main__":
    parse_log(LOG_FILE, KEYWORDS)