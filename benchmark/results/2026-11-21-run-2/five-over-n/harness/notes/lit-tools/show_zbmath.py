"""Print the useful fields of saved zbMATH Open API answers. Usage: python3 -I show_zbmath.py FILE [FILE ...]"""
import json
import sys


def show(path: str) -> None:
    print("=====", path)
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print("cannot read:", repr(e))
        return
    res = data.get("result")
    if res is None:
        print(json.dumps(data, indent=1)[:3000])
        return
    if isinstance(res, dict):
        res = [res]
    for d in res:
        print("Zbl:", d.get("identifier"), "| id:", d.get("id"), "| year:", d.get("year"))
        t = d.get("title") or {}
        print("title:", t.get("title"), "| original:", t.get("original"))
        print("authors:", [a.get("name") for a in (d.get("contributors") or {}).get("authors", [])])
        src = d.get("source") or {}
        print("source:", src.get("source"), "| pages:", src.get("pages"))
        for e in d.get("editorial_contributions", []) or []:
            print("-- contribution type:", e.get("contribution_type"), "| reviewer:", (e.get("reviewer") or {}).get("name"))
            print(e.get("text"))
        print("links:", [l.get("url") for l in d.get("links", []) or []])
        print()


for p in sys.argv[1:]:
    show(p)
