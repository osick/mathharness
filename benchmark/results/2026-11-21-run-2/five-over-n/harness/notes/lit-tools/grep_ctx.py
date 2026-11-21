"""Print every occurrence of a word in a text file with some context.

Usage: python3 -I grep_ctx.py FILE WORD [CONTEXT_CHARS] [ENCODING]
"""
import re
import sys


def main() -> None:
    path, word = sys.argv[1], sys.argv[2]
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    enc = sys.argv[4] if len(sys.argv) > 4 else "utf-8"
    text = open(path, encoding=enc, errors="replace").read()
    hits = list(re.finditer(re.escape(word), text))
    print(len(hits), "occurrence(s) of", repr(word))
    for m in hits:
        s = text[max(0, m.start() - ctx): m.end() + ctx].replace("\n", " ")
        print("  @%d: ...%s..." % (m.start(), s))


if __name__ == "__main__":
    main()
