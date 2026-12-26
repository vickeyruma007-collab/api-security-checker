# api-security-checker

Simple Python security tool using `urllib.request` to inspect HTTP security headers.

## Usage
```bash
python3 check_headers.py https://example.com
HTTPError
git add README.md
git commit -m "Format README.md usage and error handling notes"
git push
git status
api-security-checker
cat << 'EOF' > README.md
# api-security-checker

Simple Python security tool using `urllib.request` to inspect HTTP security headers.

## Usage
python3 check_headers.py https://example.com

## Error Handling
- Handles `HTTPError`, `URLError`, `TimeoutError`, and `ValueError` (including invalid IPv6 URLs).

## Note
Only test URLs you own or have explicit permission to scan.
- Checks `Referrer-Policy` along with core security headers.
