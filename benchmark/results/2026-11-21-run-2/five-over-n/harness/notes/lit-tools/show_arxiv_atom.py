"""Print id, date, title and authors of the entries of saved arXiv API answers.

Usage: python3 -I show_arxiv_atom.py FILE.xml [FILE.xml ...]
"""
import re
import sys


def main() -> None:
    for path in sys.argv[1:]:
        text = open(path, encoding="utf-8", errors="replace").read()
        print("=====", path)
        entries = re.findall(r"<entry>(.*?)</entry>", text, flags=re.S)
        if not entries:
            print("  no entries")
        for e in entries:
            ident = re.search(r"<id>(.*?)</id>", e).group(1)
            title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, flags=re.S).group(1))
            pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
            authors = ", ".join(re.findall(r"<name>(.*?)</name>", e))
            print("  %s | %s | %s | %s" % (ident, pub, title, authors))


if __name__ == "__main__":
    main()
