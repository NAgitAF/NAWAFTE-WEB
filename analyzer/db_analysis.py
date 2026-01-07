import requests
from analyzer.colors import Colors

# أخطاء SQL عامة
SQL_ERRORS = [
    "you have an error in your sql syntax",
    "warning: mysql",
    "mysql_fetch",
    "sqlstate",
    "syntax error",
    "unclosed quotation mark",
    "quoted string not properly terminated"
]

# مؤشرات خاصة بـ MySQL
MYSQL_INDICATORS = [
    "mysql",
    "mysqli",
    "phpmyadmin",
    "access denied for user",
    "unknown database",
    "table doesn't exist"
]

def analyze_database_vulns(target):
    print(f"\n{Colors.BLUE}[*] Database Vulnerability Analysis (SQL Injection){Colors.RESET}\n")

    test_urls = [
        f"{target}/index.php?id=1",
        f"{target}/index.php?id=test",
        f"{target}/product.php?id=1",
        f"{target}/product.php?id='"
    ]

    sql_vuln = False
    mysql_detected = False

    for url in test_urls:
        try:
            r = requests.get(url, timeout=5)
            content = r.text.lower()

            # فحص SQL Injection
            for err in SQL_ERRORS:
                if err in content:
                    print(f"{Colors.RED}[!] Possible SQL Injection:{Colors.RESET} {url}")
                    print(f"    {Colors.YELLOW}[OWASP]{Colors.RESET} A03: Injection")
                    sql_vuln = True
                    break

            # فحص MySQL
            for m in MYSQL_INDICATORS:
                if m in content:
                    mysql_detected = True

        except requests.RequestException:
            pass

    if not sql_vuln:
        print(f"{Colors.GREEN}[+] No SQL Injection indicators found{Colors.RESET}")

    print(f"\n{Colors.MAGENTA}[*] MySQL Analysis:{Colors.RESET}")

    if mysql_detected:
        print(f"{Colors.YELLOW}[!] MySQL Backend Detected{Colors.RESET}")
        print("    - Possible exposure via error messages")
        print(f"    {Colors.YELLOW}[OWASP]{Colors.RESET} A06: Vulnerable and Outdated Components")
    else:
        print(f"{Colors.GREEN}[+] No direct MySQL indicators exposed{Colors.RESET}")

    return {
        "sql_injection": sql_vuln,
        "mysql_detected": mysql_detected
    }

