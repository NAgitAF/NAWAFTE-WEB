#!/usr/bin/env python3
import sys
import socket
import subprocess
from urllib.parse import urlparse

from analyzer.headers import check_headers
from analyzer.paths import scan_paths
from analyzer.xss import scan_xss


# =========================
# Colors (Hacker Style)
# =========================
GREEN = "\033[92m"
RED   = "\033[91m"
YELLOW= "\033[93m"
CYAN  = "\033[96m"
RESET = "\033[0m"
#!/usr/bin/env python3
import sys
import socket
import subprocess
from urllib.parse import urlparse

from analyzer.headers import check_headers
from analyzer.paths import scan_paths
from analyzer.xss import scan_xss


# =========================
# Colors (Hacker Theme)
# =========================
GREEN  = "\033[92m"   # معلومات
RED    = "\033[91m"   # ثغرات
YELLOW = "\033[93m"   # شعار
CYAN   = "\033[96m"
RESET  = "\033[0m"


# =========================
# Banner (Hacker Style)
# =========================
def banner():
    print(f"""
{YELLOW}███╗{RED}   ██╗ {YELLOW}█████╗{RED} ██╗    ██╗ {YELLOW}█████╗{RED} ███████╗████████╗███████╗
{RED}████╗{YELLOW}  ██║██╔══██╗{RED}██║    ██║██╔══██╗██╔════╝╚══██╔══╝██╔════╝
{YELLOW}██╔██╗{RED} ██║███████║{YELLOW}██║ █╗ ██║███████║█████╗     ██║   █████╗  
{RED}██║╚██╗{YELLOW}██║██╔══██║{RED}██║███╗██║██╔══██║██╔══╝     ██║   ██╔══╝  
{YELLOW}██║ ╚████║{RED}██║  ██║╚███╔███╔╝██║  ██║██║        ██║   ███████╗
{RED}╚═╝  ╚═══╝{YELLOW}╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝        ╚═╝   ╚══════╝{RESET}

{GREEN}                 NAWAFTE WEB
      Offensive Web & Server Security Scanner
      Academic | Ethical | OWASP Aligned
============================================================{RESET}
""")


# =========================
# Target Information
# =========================
def target_info(target):
    parsed = urlparse(target)
    host = parsed.netloc

    try:
        ip = socket.gethostbyname(host)
    except:
        ip = "Unknown"

    print(f"{CYAN}[1] Target Information{RESET}")
    print("-" * 60)
    print(f"{GREEN}• URL        : {target}{RESET}")
    print(f"{GREEN}• Host       : {host}{RESET}")
    print(f"{GREEN}• IP Address : {ip}{RESET}\n")


# =========================
# Server & Technology Info
# =========================
def server_info(target):
    print(f"{CYAN}[5] Server & Technology Analysis{RESET}")
    print("-" * 60)

    try:
        result = subprocess.check_output(
            ["whatweb", target],
            stderr=subprocess.DEVNULL
        ).decode()

        print(f"{GREEN}{result.strip()}{RESET}")

        if "PHP/5." in result:
            print(f"{RED}[!] PHP 5.x detected (End-of-Life){RESET}")
            print(f"{RED}    OWASP : A06 – Vulnerable & Outdated Components{RESET}\n")

    except:
        print(f"{RED}[!] WhatWeb tool not found{RESET}\n")


# =========================
# Main
# =========================
def main():
    if len(sys.argv) != 2:
        print(f"{RED}Usage: python main.py <target_url>{RESET}")
        sys.exit(1)

    target = sys.argv[1]

    banner()
    target_info(target)

    # [2] Security Headers
    print(f"{CYAN}[2] Security Headers Analysis{RESET}")
    print("-" * 60)
    check_headers(target)

    # [3] Server Detection
    print(f"\n{CYAN}[3] Server Detection{RESET}")
    print("-" * 60)
    server_info(target)

    # [4] XSS Detection
    scan_xss(target)

    # [5] Sensitive Paths
    print(f"\n{CYAN}[7] Sensitive Paths Scan{RESET}")
    print("-" * 60)
    scan_paths(target)

    # Final Summary
    print(f"""
{CYAN}[8] Final Risk Summary{RESET}
------------------------------------------------------------
{RED}• Critical : Injection Risks (XSS / SQL){RESET}
{RED}• High     : Outdated Backend Components{RESET}
{GREEN}• Medium   : Missing Security Headers{RESET}
{GREEN}• Info     : Exposed Sensitive Paths{RESET}

{GREEN}[✔] Scan Completed Successfully{RESET}
============================================================
""")


if __name__ == "__main__":
    main()



