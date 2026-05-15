import requests
from colorama import Fore, Style

# Important security headers every website should have
SECURITY_HEADERS = [
    'X-Content-Type-Options',
    'X-Frame-Options',
    'Content-Security-Policy',
    'Strict-Transport-Security',
    'X-XSS-Protection',
]

def check_headers(url):
    """Checks whether important HTTP security headers are present."""
    print(Fore.CYAN + f'[*] Checking security headers: {url}' + Style.RESET_ALL)
    results = []
    try:
        response = requests.get(url, timeout=10)
        for header in SECURITY_HEADERS:
            if header not in response.headers:
                result = f'[MISSING] {header}'
                print(Fore.YELLOW + result + Style.RESET_ALL)
                results.append(result)
            else:
                print(Fore.GREEN + f'[PRESENT] {header}' + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f'[ERROR] {e}' + Style.RESET_ALL)
    return results