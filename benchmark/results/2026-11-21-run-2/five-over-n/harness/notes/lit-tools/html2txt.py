"""Turn a saved HTML page (or a MediaWiki REST JSON) into plain text.

Usage: python3 -I html2txt.py INFILE OUTFILE

- *.json: writes the value of the key "source" (MediaWiki REST API page source).
- otherwise: strips tags, scripts and styles; keeps the text in reading order.
"""
import html
import json
import re
import sys
from html.parser import HTMLParser


class Stripper(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip += 1
        if tag in ("p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "dd", "dt", "table"):
            self.out.append("\n")
        if tag == "img":
            alt = dict(attrs).get("alt")
            if alt:
                self.out.append(alt)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip:
            self.skip -= 1
        if tag in ("p", "div", "li", "tr", "h1", "h2", "h3", "h4", "table"):
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def main() -> int:
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, "rb").read()
    if src.endswith(".json"):
        text = json.loads(raw.decode("utf-8"))["source"]
    else:
        s = Stripper()
        s.feed(raw.decode("utf-8", errors="replace"))
        text = html.unescape("".join(s.out))
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n\s*\n+", "\n\n", text)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    print(len(text), "chars ->", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
