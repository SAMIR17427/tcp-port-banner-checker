import socket

def scan_port(target_ip, port, timeout=1.0):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                banner = "No banner returned"
                try:
                    s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                    raw = s.recv(1024).decode("utf-8", errors="ignore").strip()
                    if raw:
                        banner = raw.splitlines()[0]
                except Exception:
                    pass
                print(f"[OPEN] Port {port:<5} | Banner: {banner}")
    except socket.error:
        pass

if __name__ == "__main__":
    print("=== TCP Port & Service Banner Checker ===")
    print("Note: Only scan localhost or systems you have explicit permission to test.\n")
    host = input("Enter target host (e.g., 127.0.0.1): ").strip() or "127.0.0.1"
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]

    try:
        target_ip = socket.gethostbyname(host)
        print(f"\nScanning {host} ({target_ip})...\n")
        for port in common_ports:
            scan_port(target_ip, port)
        print("\nScan complete.")
    except socket.gaierror:
        print("Error: Could not resolve hostname.")
