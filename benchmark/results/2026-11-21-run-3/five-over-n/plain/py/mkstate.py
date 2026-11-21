"""Session 7: write a state json {L, todo, found} of the PRESENT theorem set.

usage: python3 mkstate.py BASE.json OUT.json ROWS1.json [ROWS2.json ...]
found = found(BASE) + the rows of ROWS*.json (deduplicated by (M, r)),
todo  = the open residues of uncovered_all.txt (written by score3.py ../lean --no-axioms --all).
So lowlevel.py / step.py / step16.py work on the present state.
"""
import json
import sys

st = json.load(open(sys.argv[1]))
found = list(st["found"])
seen = {(r[0], r[1]) for r in found}
for fn in sys.argv[3:]:
    for r in json.load(open(fn)):
        if (r[0], r[1]) not in seen:
            seen.add((r[0], r[1]))
            found.append(r)
todo = [int(line) for line in open("uncovered_all.txt") if line.strip() and not line.startswith("#")]
st["found"] = found
st["todo"] = todo
st["chain"] = st.get("chain", []) + ["mkstate"]
json.dump(st, open(sys.argv[2], "w"))
print("L", st["L"], "found", len(found), "todo", len(todo))
