"""Download several URLs. Usage: python3 -I fetch_many.py BASEDIR URL=RELPATH [URL=RELPATH ...]

Each file goes to BASEDIR/RELPATH (the split is at the LAST '=' sign).
"""
import os
import sys
import time
import urllib.request


def fetch(url: str, out: str) -> None:
    os.makedirs(os.path.dirname(out), exist_ok=True)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) generic-research-client",
            "Accept": "*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
            print("OK", r.status, r.headers.get("Content-Type"), len(data), r.geturl())
    except Exception as e:  # noqa: BLE001
        print("ERR", url, repr(e))
        return
    with open(out, "wb") as f:
        f.write(data)
    print("   ->", out)


def main() -> int:
    base = sys.argv[1]
    for arg in sys.argv[2:]:
        url, rel = arg.rsplit("=", 1)
        fetch(url, os.path.join(base, rel))
        time.sleep(1.0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
