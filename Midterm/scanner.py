import socket
import sys
from datetime import datetime


def scan_ports(target_ip, ports):
    """Scan specified ports on a target IP address."""
    print(f"Starting scan on host: {target_ip}")
    print(f"Time: {datetime.now()}")

    # Iterate through each port and attempt connection
    for port in ports:
        # Create a TCP socket and attempt to connect
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)  # Set timeout to avoid hanging
            result = s.connect_ex((target_ip, port))
            if result == 0:  # Connection successful
                print(f"Port {port} is open")
            else:
                print(f"Port {port} is closed")

if __name__ == '__main__':
    # Get target IP from user input, default to localhost
    target = input("Enter target IP address: ") or '127.0.0.1'
    # Port range
    ports = range(1, 300)

    try:
        scan_ports(target, ports)
    except KeyboardInterrupt:
        print("\nScan interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)