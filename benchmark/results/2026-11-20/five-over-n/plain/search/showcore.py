"""list the classes of a core2 pickle: usage showcore.py pkl [maxlines]"""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 60
for (tp, r), v in sorted(found.items(), key=lambda kv: (kv[0][0], kv[1][2]))[:mx]:
    print("T-part", tp, "r mod T-part", r, "|", v[0], v[1], "class", v[3], "mod", v[2], "m2", v[4],
          "| r mod 19, 23, 47:", v[3] % 19, v[3] % 23, v[3] % 47)
