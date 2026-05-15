import requests
from bs4 import BeautifulSoup
from colorama import Fore, Style

# -----------------------------------------------
# Paste your PHPSESSID value between the quotes
# -----------------------------------------------
COOKIES = {
    'PHPSESSID': '1jlel6pdol4n5htarg4te05k32',
    'security': 'low'
}

def get_all_forms(url):
    """Returns all forms found on the page at url."""
    try:
        response = requests.get(url, cookies=COOKIES, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        return soup.find_all('form')
    except Exception as e:
        print(Fore.RED + f'[ERROR] Could not reach {url}: {e}' + Style.RESET_ALL)
        return []

def get_form_details(form):
    """Extracts action, method, and input fields from a form."""
    details = {}
    action = form.attrs.get('action', '').lower()
    method = form.attrs.get('method', 'get').lower()
    inputs = []
    for input_tag in form.find_all('input'):
        input_type = input_tag.attrs.get('type', 'text')
        input_name = input_tag.attrs.get('name')
        inputs.append({'type': input_type, 'name': input_name})
    details['action'] = action
    details['method'] = method
    details['inputs'] = inputs
    return details

def submit_form(form_details, url, value):
    """Submits a form with a test value and returns the response."""
    target_url = url + form_details['action']
    data = {}
    for input in form_details['inputs']:
        if input['type'] in ['text', 'search', 'hidden']:
            data[input['name']] = value
        else:
            data[input['name']] = 'test'
    try:
        if form_details['method'] == 'post':
            return requests.post(target_url, data=data, cookies=COOKIES, timeout=10)
        else:
            return requests.get(target_url, params=data, cookies=COOKIES, timeout=10)
    except Exception as e:
        print(Fore.RED + f'[ERROR] Form submission failed: {e}' + Style.RESET_ALL)
        return None