import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

# ألوان
GREEN = "\033[92m"
RED   = "\033[91m"
YELLOW= "\033[93m"
RESET = "\033[0m"

XSS_PAYLOADS = [
    "<script>alert(1)</script>",
    "\"><svg/onload=alert(1)>",
    "<img src=x onerror=alert(1)>"
]

COMMON_PARAMS = ["q", "search", "id", "page", "test"]

def build_url(base_url, params):
    parsed = urlparse(base_url)
    query = urlencode(params, doseq=True)
    return urlunparse(parsed._replace(query=query))

def scan_xss(target):
    print("\n[6] XSS Detection (Reflected)")
    print("-" * 60)

    vulnerable = False

    for param in COMMON_PARAMS:
        for payload in XSS_PAYLOADS:
            params = {param: payload}
            test_url = build_url(target, params)

            try:
                r = requests.get(test_url, timeout=6)
                if payload in r.text:
                    vulnerable = True
                    print(f"{RED}[!] Potential XSS Detected{RESET}")
                    print(f"  {YELLOW}Parameter{RESET} : {param}")
                    print(f"  {YELLOW}Payload  {RESET} : {payload}")
                    print(f"  {YELLOW}URL      {RESET} : {test_url}")
                    print(f"  {YELLOW}OWASP    {RESET} : A03 – Injection\n")
                    return  # نكتفي بأول نتيجة لإظهار الاحتراف
            except requests.RequestException:
                continue

    if not vulnerable:
        print(f"{GREEN}[✔] No Reflected XSS Detected (Basic Test){RESET}")

