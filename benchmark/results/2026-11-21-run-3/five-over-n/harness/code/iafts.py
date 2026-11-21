"""Internet Archive full-text search (public API): print hits with snippets.

Usage: python3 -I iafts.py QUERY [OUTFILE] [HITS] [ONLY_IDENTIFIER]

Only the hits (identifier, title, year, snippets) are written to OUTFILE; the raw
response is not kept because it echoes client details.
"""
import json
import sys
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def main():
    q = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    hits = sys.argv[3] if len(sys.argv) > 3 else "30"
    only = sys.argv[4] if len(sys.argv) > 4 else None
    url = ("https://archive.org/services/search/beta/page_production/?service_backend=fts"
           "&user_query=%s&hits_per_page=%s&page=1&aggregations=false" % (urllib.parse.quote(q), hits))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read()
    j = json.loads(raw)
    body = j.get("response", {}).get("body", {})
    hs = body.get("hits", {})
    print("total", hs.get("total"))
    kept = []
    for h in hs.get("hits", []):
        f = h.get("fields", {})
        if only and f.get("identifier") != only:
            continue
        rec = {"identifier": f.get("identifier"), "title": f.get("title"), "creator": f.get("creator"),
               "year": f.get("year"), "snippets": h.get("highlight", {}).get("text", [])}
        kept.append(rec)
        print("== %s | %s | %s | %s" % (rec["identifier"], rec["title"], rec["creator"], rec["year"]))
        for s in rec["snippets"]:
            print("   ", s.replace("\n", " // "))
    if out:
        with open(out, "a") as f:
            f.write(json.dumps({"query": q, "hits": kept}, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
