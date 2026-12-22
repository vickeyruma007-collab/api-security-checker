import sys
import urllib.request

HEADERS_TO_CHECK = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
]

def check_url(url: str) -> None:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    req = urllib.request.Request(url, headers={"User-Agent": "api-security-checker/0.1"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        print(f"URL: {url}")
        print(f"Status: {resp.status}")
        for h in HEADERS_TO_CHECK:
            val = resp.headers.get(h)
            print(f"  {h}: {'OK' if val else 'MISSING'}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_headers.py <url>")
        sys.exit(1)
    check_url(sys.argv[1])
