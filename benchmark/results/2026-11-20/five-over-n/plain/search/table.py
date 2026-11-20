"""Print a markdown table of a cover json.  Usage: python3 table.py cover.json > table.md"""
import sys, json

NAMES = dict(A1="e,f,t", A2="e,w,t", A3="a,f,w", B1="a,e,f", B2="e,f,t", B3="a,f,w", B4="a,e,w")
print("| M | r | family | fixed letters |")
print("|---|---|---|---|")
for x in json.load(open(sys.argv[1])):
    k = x["fam"][0]
    p = ", ".join(str(v) for v in x["fam"][1:])
    print("| %d | %d | %s | (%s) = (%s) |" % (x["m"], x["r"], k, NAMES[k], p))
