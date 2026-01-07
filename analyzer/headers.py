import requests
from analyzer.owasp_map import OWASP_MAP

SECURITY_HEADERS = {
    "Content-Security-Policy": "Prevents XSS",
    "X-Frame-Options": "Clickjacking protection",
    "X-Content-Type-Options": "MIME sniffing protection",
    "Strict-Transport-Security": "Enforces HTTPS",
    "Referrer-Policy": "Controls referrer info",
    "Permissions-Policy": "Controls browser features"
}

def check_headers(target):
    print("[*] Checking Security Headers...\n")

    response = requests.get(target, timeout=5)
    headers = response.headers

    present = []
    missing = []

    for header, risk in SECURITY_HEADERS.items():
        if header in headers:
            present.append(header)
        else:
            missing.append((header, risk))

    if present:
        print("[+] Present Headers:")
        for h in present:
            print(f"  ✔ {h}")

    if missing:
        print("\n[!] Missing Headers:")
        for h, risk in missing:
            print(f"  ✖ {h}  --> Risk: {risk}")

            # OWASP Mapping (هنا المكان الصحيح)
            if h == "Content-Security-Policy":
                o = OWASP_MAP["CSP-MISSING"]
                print(f"    [OWASP] {o['owasp']} - {o['reason']}")

