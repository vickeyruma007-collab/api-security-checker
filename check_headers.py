import argparse
import sys
import urllib.error
import urllib.request

HEADERS_TO_CHECK = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
]

def check_url(url: str, timeout: int = 10) -> None:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "api-security-checker/0.1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            print(f"URL: {url}")
            print(f"Status: {resp.status}")
            for h in HEADERS_TO_CHECK:
                val = resp.headers.get(h)
                print(f"  {h}: {'OK' if val else 'MISSING'}")
    except ValueError as e:
        print(f"URL: {url}")
        print(f"Invalid URL: {e}")
    except urllib.error.HTTPError as e:
        print(f"URL: {url}")
        print(f"HTTP Error: {e.code} {e.reason}")
    except urllib.error.URLError as e:
        print(f"URL: {url}")
        print(f"URL Error: {e.reason}")
    except TimeoutError:
        print(f"URL: {url}")
        print("Error: Request timed out")

def main() -> None:
    parser = argparse.ArgumentParser(description="Check HTTP security headers.")
    parser.add_argument("url", help="Target URL (authorized testing only)")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds")
    args = parser.parse_args()
    check_url(args.url, timeout=args.timeout)

if __name__ == "__main__":
    main()
