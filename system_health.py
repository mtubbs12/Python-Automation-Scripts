import platform
import socket
import psutil
from datetime import datetime, timedelta


def get_size(bytes_value: float) -> str:
    """Converts bytes to a human-readable GB string."""
    return f"{bytes_value / (1024 ** 3):.2f} GB"


def generate_report() -> str:
    """Collects system health metrics and returns a formatted text report."""
    now = datetime.now()
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    uptime = str(timedelta(seconds=int((now - boot_time).total_seconds())))

    # Basic System & Network Info
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        local_ip = "Unavailable"

    # CPU Info
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_cores = psutil.cpu_count(logical=True)

    # RAM Info
    mem = psutil.virtual_memory()

    # Disk Info (primary drive)
    disk_path = "C:\\" if platform.system() == "Windows" else "/"
    disk = psutil.disk_usage(disk_path)

    report_lines = [
        "=" * 48,
        "         SYSTEM HEALTH SNAPSHOT REPORT          ",
        "=" * 48,
        f"Timestamp    : {now.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Hostname     : {hostname}",
        f"Local IP     : {local_ip}",
        f"OS           : {platform.system()} {platform.release()} ({platform.machine()})",
        f"Uptime       : {uptime}",
        "-" * 48,
        f"CPU Usage    : {cpu_usage}% ({cpu_cores} logical cores)",
        f"RAM Usage    : {get_size(mem.used)} / {get_size(mem.total)} ({mem.percent}%)",
        f"Disk ({disk_path})   : {get_size(disk.used)} / {get_size(disk.total)} ({disk.percent}%)",
        "=" * 48,
    ]
    return "\n".join(report_lines)


def main() -> None:
    print("Gathering system health metrics...")
    report = generate_report()
    print("\n" + report + "\n")

    filename = f"health_snapshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write(report + "\n")

    print(f"Report saved to: {filename}")


if __name__ == "__main__":
    main()