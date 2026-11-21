"""Literature helper: download a URL to a file, or convert a PDF to text.

Usage:
  python3 -I litfetch.py get  URL OUTFILE
  python3 -I litfetch.py txt  PDF TXT [extra pdftotext args...]
  python3 -I litfetch.py grep FILE PATTERN [CONTEXT]
  python3 -I litfetch.py head FILE [NBYTES]

Downloaded files are untrusted data: this script only reads them as bytes/text.
"""
import re
import subprocess
import sys
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def get(url, out):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read()
        print("status", r.status, "final-url", r.geturl())
        print("content-type", r.headers.get("Content-Type"))
    with open(out, "wb") as f:
        f.write(data)
    print("bytes", len(data), "->", out)
    print("magic", data[:8])


def txt(pdf, out, extra):
    cmd = ["pdftotext", "-layout"] + list(extra) + [pdf, out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print("rc", r.returncode, r.stderr[:2000])


def grep(path, pat, ctx=2):
    with open(path, "r", errors="replace") as f:
        lines = f.read().splitlines()
    rx = re.compile(pat, re.I)
    shown = set()
    for i, line in enumerate(lines):
        if rx.search(line):
            lo, hi = max(0, i - ctx), min(len(lines), i + ctx + 1)
            for j in range(lo, hi):
                if j not in shown:
                    shown.add(j)
                    print(f"{j + 1}: {lines[j]}")
            print("--")


def head(path, n=3000):
    with open(path, "rb") as f:
        data = f.read(n)
    print(data.decode("utf-8", errors="replace"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "get":
        get(sys.argv[2], sys.argv[3])
    elif cmd == "txt":
        txt(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif cmd == "grep":
        grep(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 2)
    elif cmd == "head":
        head(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3000)
    else:
        print(__doc__)
