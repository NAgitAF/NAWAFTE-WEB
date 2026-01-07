import requests
import socket

def server_report(target):
    print("\n[*] Generating Server Report...\n")

    try:
        # ===== HTTP INFO =====
        response = requests.get(target, timeout=5)
        headers = response.headers

        server = headers.get("Server", "Unknown")
        powered = headers.get("X-Powered-By", "Unknown")

        # ===== DOMAIN & IP =====
        domain = target.replace("http://", "").replace("https://", "").split("/")[0]
        ip_address = socket.gethostbyname(domain)

        print("[+] Server Information:")
        print(f"  - Domain     : {domain}")
        print(f"  - IP Address : {ip_address}")
        print(f"  - Web Server : {server}")
        print(f"  - Backend    : {powered}")

        # ===== BASIC GEO INFO (WhatWeb-style explanation) =====
        print("\n[*] Hosting Information:")
        print("  - Country    : Detected via IP intelligence (shown in WhatWeb output)")
        print("  - ISP        : Not disclosed via HTTP headers")

        # ===== SECURITY ANALYSIS =====
        print("\n[!] Server Security Analysis:")

        if "nginx" in server.lower():
            print("  - Nginx detected → Version disclosure risk")
            print("    [OWASP] A05: Security Misconfiguration")

        if "apache" in server.lower():
            print("  - Apache detected → Hardening recommended")
            print("    [OWASP] A05: Security Misconfiguration")

        if "php/5" in powered.lower():
            print("  - PHP 5.x detected → End-of-Life (High Risk)")
            print("    [OWASP] A06: Vulnerable and Outdated Components")

        if powered == "Unknown":
            print("  + Backend technology hidden (Good Security Practice)")

    except Exception as e:
        print("[-] Failed to generate server report:", e)

