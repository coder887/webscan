from scanner.sqli import scan_sqli
from scanner.xss import scan_xss
from scanner.headers import check_headers
from colorama import Fore, Style, init
from fpdf import FPDF, XPos, YPos
import datetime
import os

init(autoreset=True)

def generate_report(url, sqli_results, xss_results, header_results):
    """Generates a PDF report of the scan results."""
    os.makedirs('reports', exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(15, 15, 15)

    # Title
    pdf.set_font('Helvetica', 'B', 16)
    pdf.cell(0, 10, 'WebScan - Vulnerability Report',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
    pdf.ln(3)

    # Scan info
    pdf.set_font('Helvetica', '', 12)
    pdf.cell(0, 8, f'Target: {url}',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 8, f'Date: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)

    # SQL Injection
    pdf.set_font('Helvetica', 'B', 13)
    pdf.cell(0, 8, 'SQL Injection Results:',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('Helvetica', '', 11)
    for r in (sqli_results if sqli_results else ['No SQL Injection vulnerabilities found']):
        pdf.multi_cell(0, 7, str(r))
    pdf.ln(3)

    # XSS
    pdf.set_font('Helvetica', 'B', 13)
    pdf.cell(0, 8, 'XSS Results:',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('Helvetica', '', 11)
    for r in (xss_results if xss_results else ['No XSS vulnerabilities found']):
        pdf.multi_cell(0, 7, str(r))
    pdf.ln(3)

    # Headers
    pdf.set_font('Helvetica', 'B', 13)
    pdf.cell(0, 8, 'Security Header Issues:',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('Helvetica', '', 11)
    for r in (header_results if header_results else ['All security headers present']):
        pdf.multi_cell(0, 7, str(r))

    # Save report
    filename = f'reports/scan_{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    pdf.output(filename)
    print(Fore.GREEN + f'\n[+] Report saved: {filename}')

def main():
    print(Fore.BLUE + Style.BRIGHT + '='*50)
    print('        WebScan - Web Vulnerability Scanner')
    print('='*50 + Style.RESET_ALL)

    target = input('\nEnter target URL (e.g. http://localhost/dvwa): ').strip()
    if not target.startswith('http'):
        target = 'http://' + target

    print()
    sqli = scan_sqli(target)
    print()
    xss = scan_xss(target)
    print()
    headers = check_headers(target)
    print()
    generate_report(target, sqli, xss, headers)
    print(Fore.BLUE + '\n[+] Scan complete!\n')

if __name__ == '__main__':
    main()