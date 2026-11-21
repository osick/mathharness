"""Print the sections and theorem-like environments of a TeX file with their line numbers.

Usage: python3 -I outline_tex.py FILE.tex [ENCODING]
"""
import re
import sys

PAT = re.compile(
    r"\\(section|subsection|appendix)\b|\\begin\{(theorem|thm|teo|prop|proposition|lemma|lem|"
    r"corollary|cor|remark|rmk|conjecture|definition|example)\}|\\newtheorem|\\numberwithin"
)


def main() -> None:
    path = sys.argv[1]
    enc = sys.argv[2] if len(sys.argv) > 2 else "utf-8"
    with open(path, encoding=enc, errors="replace") as f:
        for i, line in enumerate(f, 1):
            if PAT.search(line):
                print(i, line.rstrip()[:150])


if __name__ == "__main__":
    main()
