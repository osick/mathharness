"""Apply exact text replacements listed in a JSON file.

Usage: python3 -I patch.py SPEC.json

SPEC.json is a list of objects {"file": PATH, "old": TEXT, "new": TEXT}. Each "old" must occur exactly once in
its file; otherwise nothing is written for that entry and the problem is reported.
"""
import json
import sys


def main() -> int:
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    bad = 0
    for i, e in enumerate(spec):
        path, old, new = e["file"], e["old"], e["new"]
        text = open(path, encoding="utf-8").read()
        n = text.count(old)
        if n != 1:
            print("entry %d: 'old' occurs %d times in %s - skipped" % (i, n, path))
            bad += 1
            continue
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print("entry %d: replaced in %s" % (i, path))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
