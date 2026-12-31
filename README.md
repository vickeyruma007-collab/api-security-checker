# api-security-checker

Simple Python 3 CLI tool (using standard library `urllib` and `argparse`) to inspect HTTP security headers on authorized targets.

## Checked Headers
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Strict-Transport-Security
- Referrer-Policy
- Permissions-Policy

## Usage
python3 check_headers.py https://example.com
python3 check_headers.py https://example.com --timeout 5
python3 check_headers.py https://example.com --timeout 5 --json

## Scope & Ethics
Use only on domains or APIs you own or have explicit written authorization to test.
