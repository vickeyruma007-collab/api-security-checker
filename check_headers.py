import argparse
import json
from pathlib import Path
import urllib.error
import urllib.request

HEADERS_TO_CHECK = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy",
]

def check_url(url: str, timeout: int = 10, as_json: bool = False, output_path=None) -> None:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "api-security-checker/0.2"},
    )
    result = {
        "url": url,
        "status": None,
        "headers": {},
        "error": None,
    }
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            result["status"] = resp.status
            for h in HEADERS_TO_CHECK:
                val = resp.headers.get(h)
                result["headers"][h] = "OK" if val else "MISSING"
    except ValueError as e:
        result["error"] = f"Invalid URL: {e}"
    except urllib.error.HTTPError as e:
        result["status"] = e.code
        result["error"] = f"HTTP Error: {e.code} {e.reason}"
    except urllib.error.URLError as e:
        result["error"] = f"URL Error: {e.reason}"
    except TimeoutError:
        result["error"] = "Request timed out"

    if output_path:
        out_file = Path(output_path)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        if out_file.suffix.lower() == '.md':
            lines = ['# Security Header Report: ' + str(result['url']), '', '- Status: ' + str(result['status']), '- Error: ' + str(result['error']), '', '| Header | Status |', '| --- | --- |']
            for h, state in result['headers'].items():
                lines.append('| `' + h + '` | ' + str(state) + ' |')
            out_file.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        else:
            out_file.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
        print('Saved report to', out_file)
    if as_json:
        print(json.dumps(result, indent=2))
        return

    print(f"URL: {result['url']}")
    if result["status"] is not None:
        print(f"Status: {result['status']}")
        for h, state in result["headers"].items():
            print(f"  {h}: {state}")
    if result["error"]:
        print(f"Error: {result['error']}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Check HTTP security headers.")
    parser.add_argument("url", help="Target URL (authorized testing only)")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    parser.add_argument("--output", "-o", default=None, help="Save report to .json or .md file")
    args = parser.parse_args()
    check_url(args.url, timeout=args.timeout, as_json=args.json, output_path=args.output)

if __name__ == "__main__":
    main()
