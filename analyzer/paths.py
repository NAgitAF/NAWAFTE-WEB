import requests

COMMON_PATHS = [
    "/admin/",
    "/login.php",
    "/phpinfo.php",
    "/config.php",
    "/.env",
    "/backup.zip"
]

def scan_paths(target):
    print("\n[*] Scanning common sensitive paths...\n")
    found = []

    for path in COMMON_PATHS:
        url = target.rstrip("/") + path
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"[!] Found: {url}")
                found.append(url)
        except requests.RequestException:
            pass

    if not found:
        print("[+] No sensitive paths found")

    return found

