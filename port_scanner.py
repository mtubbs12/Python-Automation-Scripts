import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

# --- CONFIGURATION ---
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
    8080: "HTTP-Alt",
}
TIMEOUT_SECONDS = 0.5


def scan_port(target_ip: str, port: int, service: str) -> tuple[int, str, bool]:
    """Attempts a TCP connection to a single port."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(TIMEOUT_SECONDS)
        result = sock.connect_ex((target_ip, port))
        return port, service, (result == 0)


def run_scan(target: str) -> None:
    """Resolves host and scans common TCP ports concurrently."""
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{target}'.")
        return

    print("=" * 48)
    print(f"Scanning Target : {target} ({target_ip})")
    print(f"Started At      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 48)

    open_ports = []
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [
            executor.submit(scan_port, target_ip, port, svc)
            for port, svc in COMMON_PORTS.items()
        ]
        for future in as_completed(futures):
            port, service, is_open = future.result()
            if is_open:
                open_ports.append((port, service))

    open_ports.sort()
    if open_ports:
        print(f"{'PORT':<10}{'SERVICE':<15}{'STATUS'}")
        print("-" * 35)
        for port, service in open_ports:
            print(f"{port:<10}{service:<15}OPEN")
    else:
        print("No common open ports detected.")

    print("=" * 48)
    print(f"Scan complete. Found {len(open_ports)} open port(s).")


if __name__ == "__main__":
    host = input("Enter IP or hostname to scan (default 127.0.0.1): ").strip()
    if not host:
        host = "127.0.0.1"
    run_scan(host)
