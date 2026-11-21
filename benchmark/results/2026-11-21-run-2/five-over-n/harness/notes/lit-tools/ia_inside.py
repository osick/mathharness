"""Search inside an archive.org book and print the matching snippets.

Usage: python3 -I ia_inside.py OUTDIR ITEM_ID QUERY [QUERY ...]

For each query the raw JSON answer of the "search inside" service is saved to
OUTDIR/ITEM_ID--<query>.json and the snippets are printed with their page numbers.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) generic-research-client", "Accept": "*/*"}


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main() -> int:
    outdir, item = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    meta = json.loads(get("https://archive.org/metadata/" + item))
    server, d = meta.get("server"), meta.get("dir")
    md = meta.get("metadata", {})
    print("item", item, "| title:", md.get("title"), "| creator:", md.get("creator"),
          "| date:", md.get("date"), "| publisher:", md.get("publisher"), "| isbn:", md.get("isbn"))
    with open(os.path.join(outdir, item + "--metadata.json"), "w", encoding="utf-8") as f:
        json.dump(md, f, indent=1)
    for q in sys.argv[3:]:
        url = ("https://" + server + "/fulltext/inside.php?item_id=" + item + "&doc=" + item
               + "&path=" + urllib.parse.quote(d) + "&q=" + urllib.parse.quote('"' + q + '"'))
        try:
            raw = get(url)
        except Exception as e:  # noqa: BLE001
            print("ERR", q, repr(e))
            continue
        safe = re.sub(r"[^A-Za-z0-9]+", "_", q)
        with open(os.path.join(outdir, item + "--" + safe + ".json"), "wb") as f:
            f.write(raw)
        try:
            ans = json.loads(raw)
        except ValueError:
            print("not JSON for", q, raw[:200])
            continue
        ms = ans.get("matches", [])
        print("== query:", q, "| matches:", len(ms))
        for m in ms:
            pages = [str(p.get("page")) for p in m.get("par", [])]
            print("  [leaf/page", ",".join(pages), "]", m.get("text", "").replace("\n", " "))
        time.sleep(1.0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
