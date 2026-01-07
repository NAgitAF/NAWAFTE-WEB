OWASP_MAP = {
    "X-Powered-By": {
        "owasp": "A05: Security Misconfiguration",
        "reason": "Reveals backend technology and version"
    },
    "PHP-OLD": {
        "owasp": "A06: Vulnerable and Outdated Components",
        "reason": "PHP version is end-of-life"
    },
    "CSP-MISSING": {
        "owasp": "A03: Injection",
        "reason": "Missing CSP increases XSS risk"
    },
    "X-FRAME-MISSING": {
        "owasp": "A05: Security Misconfiguration",
        "reason": "Missing clickjacking protection"
    }
}
