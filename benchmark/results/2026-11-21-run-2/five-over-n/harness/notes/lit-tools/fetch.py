"""Download one URL to one file. Usage: python3 -I fetch.py URL OUTFILE

Prints the HTTP status, the content type, the final URL and the size.
The output directory is created if it is missing.
"""
import os
import sys
import urllib.request


def main() -> int:
    url, out = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) generic-research-client",
            "Accept": "*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            print("status", r.status)
            print("type", r.headers.get("Content-Type"))
            print("final", r.geturl())
    except Exception as e:  # noqa: BLE001
        print("ERR", repr(e))
        return 1
    with open(out, "wb") as f:
        f.write(data)
    print("bytes", len(data), "->", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
