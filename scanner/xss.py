from .crawler import get_all_forms, get_form_details, submit_form
from colorama import Fore, Style

# XSS test payloads
XSS_PAYLOADS = [
    '<script>alert(1)</script>',
    '<img src=x onerror=alert(1)>',
    "<svg/onload=alert('xss')>",
]

def scan_xss(url):
    """Scans a URL for Cross-Site Scripting vulnerabilities."""
    print(Fore.CYAN + f'[*] Scanning for XSS: {url}' + Style.RESET_ALL)
    results = []
    forms = get_all_forms(url)
    for form in forms:
        form_details = get_form_details(form)
        for payload in XSS_PAYLOADS:
            response = submit_form(form_details, url, payload)
            if response and payload in response.text:
                result = f'[VULNERABLE] XSS detected with payload: {payload}'
                print(Fore.RED + result + Style.RESET_ALL)
                results.append(result)
                break
    if not results:
        print(Fore.GREEN + '[SAFE] No XSS vulnerabilities detected' + Style.RESET_ALL)
    return results