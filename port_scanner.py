#!/usr/bin/env python3
"""
Port Scanner and Service Discovery
Identifies open ports and services on the target
"""

import socket
import threading
import sys
from datetime import datetime
import requests

# Target configuration
TARGET_HOST = "10.124.1.235"

# Common ports to scan
COMMON_PORTS = [
    21,    # FTP
    22,    # SSH
    23,    # Telnet
    25,    # SMTP
    53,    # DNS
    80,    # HTTP
    110,   # POP3
    111,   # RPC
    135,   # RPC
    139,   # NetBIOS
    143,   # IMAP
    443,   # HTTPS
    445,   # SMB
    993,   # IMAPS
    995,   # POP3S
    1723,  # PPTP
    3306,  # MySQL
    3389,  # RDP
    5432,  # PostgreSQL
    5900,  # VNC
    8080,  # HTTP-Alt
    8443,  # HTTPS-Alt
]

# Extended port range for thorough scan
EXTENDED_PORTS = list(range(1, 1001))  # Scan first 1000 ports

open_ports = []
lock = threading.Lock()

def scan_port(host, port, timeout=3):
    """
    Scan a single port
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        
        if result == 0:
            with lock:
                open_ports.append(port)
                print(f"[+] Port {port} is OPEN")
        return result == 0
    except:
        return False

def scan_ports_threaded(host, ports, max_threads=100):
    """
    Scan ports using threading
    """
    print(f"[*] Scanning {len(ports)} ports on {host}")
    
    def worker():
        while True:
            try:
                port = ports.pop(0)
                scan_port(host, port)
            except IndexError:
                break
    
    threads = []
    ports_copy = ports.copy()  # Make a copy to avoid modifying original
    
    # Create and start threads
    for _ in range(min(max_threads, len(ports_copy))):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()
        threads.append(t)
    
    # Wait for all threads to complete
    for t in threads:
        t.join()

def identify_service(host, port):
    """
    Try to identify the service running on a port
    """
    services = {
        21: "FTP",
        22: "SSH", 
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        5900: "VNC",
        8080: "HTTP-Alt",
        8443: "HTTPS-Alt",
    }
    
    service = services.get(port, "Unknown")
    
    # Try to grab banner for better identification
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        sock.connect((host, port))
        
        # Send HTTP request for web services
        if port in [80, 8080, 443, 8443]:
            sock.send(b"HEAD / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n")
            banner = sock.recv(1024).decode('utf-8', errors='ignore')
        else:
            # For other services, just try to receive banner
            banner = sock.recv(1024).decode('utf-8', errors='ignore')
        
        sock.close()
        
        if banner.strip():
            return f"{service} - {banner[:100].strip()}"
    except:
        pass
    
    return service

def test_http_services(host, ports):
    """
    Test HTTP services for additional information
    """
    http_ports = [p for p in ports if p in [80, 8080, 443, 8443]]
    
    for port in http_ports:
        protocol = "https" if port in [443, 8443] else "http"
        url = f"{protocol}://{host}:{port}"
        
        try:
            response = requests.get(url, timeout=5, verify=False)
            print(f"[+] {url} - HTTP {response.status_code}")
            
            # Check for common paths
            common_paths = ["/api/", "/admin/", "/login/", "/dashboard/", "/phpmyadmin/"]
            for path in common_paths:
                try:
                    test_url = f"{url}{path}"
                    test_response = requests.get(test_url, timeout=3, verify=False)
                    if test_response.status_code == 200:
                        print(f"    [+] Found: {test_url}")
                except:
                    pass
                    
        except Exception as e:
            print(f"[-] {url} - Error: {str(e)[:50]}")

def main():
    """
    Main scanning function
    """
    print("=== Port Scanner and Service Discovery ===")
    print(f"Target: {TARGET_HOST}")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Quick scan of common ports first
    print(f"\n[*] Phase 1: Scanning common ports...")
    scan_ports_threaded(TARGET_HOST, COMMON_PORTS.copy())
    
    if open_ports:
        print(f"\n[+] Found {len(open_ports)} open ports in common scan")
        
        # Ask if user wants extended scan
        choice = input("\n[?] Perform extended scan (first 1000 ports)? [y/N]: ")
        if choice.lower() in ['y', 'yes']:
            print(f"\n[*] Phase 2: Extended port scan...")
            remaining_ports = [p for p in EXTENDED_PORTS if p not in open_ports]
            scan_ports_threaded(TARGET_HOST, remaining_ports)
    else:
        print(f"\n[-] No open ports found in common scan")
        print(f"[*] Performing extended scan...")
        scan_ports_threaded(TARGET_HOST, EXTENDED_PORTS.copy())
    
    # Service identification
    if open_ports:
        print(f"\n[*] Phase 3: Service identification...")
        open_ports.sort()
        
        print(f"\n=== RESULTS ===")
        print(f"Open ports on {TARGET_HOST}:")
        
        for port in open_ports:
            service = identify_service(TARGET_HOST, port)
            print(f"    {port:5d}/tcp - {service}")
        
        # Test HTTP services
        print(f"\n[*] Phase 4: Testing HTTP services...")
        test_http_services(TARGET_HOST, open_ports)
        
        # Save results
        with open("port_scan_results.txt", "w") as f:
            f.write(f"Port scan results for {TARGET_HOST}\n")
            f.write(f"Scan completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("Open ports:\n")
            for port in open_ports:
                service = identify_service(TARGET_HOST, port)
                f.write(f"{port}/tcp - {service}\n")
        
        print(f"\n[*] Results saved to port_scan_results.txt")
    else:
        print(f"\n[-] No open ports found on {TARGET_HOST}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n[!] Scan interrupted by user")
        if open_ports:
            print(f"[*] Found ports so far: {sorted(open_ports)}")
        sys.exit(1)
