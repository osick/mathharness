"""Session 7: fill the @@...@@ placeholders of result.md from fill7.json (a dict name -> text).
Every placeholder of the json must occur; reports placeholders that are left.

usage: python3 fill7.py [FILE.json]
"""
import json
import re
import sys

d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "fill7.json"))
fn = "../result.md"
s = open(fn).read()
for k, v in d.items():
    key = "@@" + k + "@@"
    assert key in s, key
    print(key, s.count(key))
    s = s.replace(key, v)
open(fn, "w").write(s)
print("placeholders left:", sorted(set(re.findall(r"@@[A-Z0-9]+@@", s))))
