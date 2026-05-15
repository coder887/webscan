from .crawler import get_all_forms, get_form_details, submit_form
from colorama import Fore, Style

# SQL injection test payloads
SQLI_PAYLOADS = ["'", '"', "' OR '1'='1", "' OR 1=1--", '";']

# Database error strings that reveal a vulnerability
ERRORS = [
    'you have an error in your sql syntax',
    'warning: mysql',
    'unclosed quotation mark',
    'quoted string not properly terminated',
]

def scan_sqli(url):
    """Scans a URL for SQL Injection vulnerabilities."""
    print(Fore.CYAN + f'[*] Scanning for SQL Injection: {url}' + Style.RESET_ALL)
    results = []
    forms = get_all_forms(url)
    print(f'[*] Found {len(forms)} form(s) on page')
    for form in forms:
        form_details = get_form_details(form)
        for payload in SQLI_PAYLOADS:
            response = submit_form(form_details, url, payload)
            if response:
                for error in ERRORS:
                    if error in response.content.decode().lower():
                        result = f'[VULNERABLE] SQLi detected with payload: {payload}'
                        print(Fore.RED + result + Style.RESET_ALL)
                        results.append(result)
                        break
    if not results:
        print(Fore.GREEN + '[SAFE] No SQL Injection vulnerabilities detected' + Style.RESET_ALL)
    return results