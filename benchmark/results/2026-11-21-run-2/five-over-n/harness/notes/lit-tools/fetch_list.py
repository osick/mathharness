"""Download the URLs named in a list file. Usage: python3 -I fetch_list.py BASEDIR LISTFILE

LISTFILE has one job per line: RELPATH<space>URL   (lines starting with # are skipped).
Each file goes to BASEDIR/RELPATH. Nothing that is downloaded is executed.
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
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
            print("OK", r.status, r.headers.get("Content-Type"), len(data), r.geturl())
    except Exception as e:  # noqa: BLE001
        print("ERR", url, repr(e))
        return
    with open(out, "wb") as f:
        f.write(data)
    print("   ->", out)


def main() -> int:
    base, listfile = sys.argv[1], sys.argv[2]
    with open(listfile, encoding="utf-8") as f:
        jobs = [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]
    for job in jobs:
        rel, url = job.split(None, 1)
        fetch(url.strip(), os.path.join(base, rel))
        time.sleep(1.0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
