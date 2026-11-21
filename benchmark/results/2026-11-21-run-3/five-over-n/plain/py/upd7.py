"""Session 7: update the state numbers of result.md from the state recorded in result_nums.json
to a new state, and record the new state.  Every replacement is checked (the old string must occur).

usage: python3 upd7.py T OPEN SHARE_ALL SHARE_COP LEVELS NEXTRA II3 I1 I2 KA KB KC KD MAXMOD IMG23 IMG31
  T = number of theorems, OPEN = open classes, SHARE_* = mantissas like 1.58 and 1.14,
  LEVELS = the 15 level counts, comma separated, NEXTRA = theorems in Extra2.lean,
  II3 ... KD = numbers of classes by family, MAXMOD = largest modulus,
  IMG23, IMG31 = residues of the open classes modulo m23, m31 (images.py).
Strings listed in KEEP (history sentences) are protected.
"""
import json
import sys

names = "T O sa sc levels nextra ii3 i1 i2 ka kb kc kd maxmod img23 img31".split()
new = dict(zip(names, sys.argv[1:17]))
assert len(new) == 16
old = json.load(open("result_nums.json"))
fn = "../result.md"
s = open(fn).read()
KEEP = [
    "1404129 to\n1253704 (by 10.7 %)",
    "2608 theorems of session 6",
    "6128, 18790, 123949, 300861, 1253704.)",
    "from 1253704 to",
    "63 theorems of session 6",
    "1253704 open classes of session 6",
    "(session 6: 235 and 5949)",
    "1192837 of session 7",
    "1192837, by 4.9 %",
    "2665 in session 7",
    "session 7 with 1192837",
    "For the 2665 theorems of session 7",
    "289085, 1192837",
    "1192837 open classes of session 7",
]
for i, k in enumerate(KEEP):
    s = s.replace(k, "@@KEEP%d@@" % i)
log = []


def rep(o, n, need=True):
    global s
    c = s.count(o)
    assert c >= 1 or not need, o
    if o != n:
        s = s.replace(o, n)
    log.append((o[:50].replace("\n", " "), c))


def lvl(d):
    v = d["levels"].split(",")
    assert len(v) == 15 and v[-1] == d["O"], v
    return ("`2³`: %s, `·3³`: %s, `·5²`: %s, `·7²`: %s, `·11`: %s, `·13`: %s, `·17`: %s, `·19`: %s, `·23`: %s,\n"
            "`·29`: %s, `·31`: %s, `·37`: %s, `·41`: %s, `·43`: %s, `·47`: %s. ∎" % tuple(v))


def ksum(d):
    return int(d["ka"]) + int(d["kb"]) + int(d["kc"]) + int(d["kd"])


def ncop(d):
    return int(d["ii3"]) + int(d["i1"]) + int(d["i2"]) + ksum(d)


rep(lvl(old), lvl(new))
rep(str(int(old["O"]) - 1), str(int(new["O"]) - 1))
rep(old["O"], new["O"])
import re
cT = len(re.findall(r"(?<![0-9])" + old["T"] + r"(?![0-9])", s))
assert cT >= 5, cT
s = re.sub(r"(?<![0-9])" + old["T"] + r"(?![0-9])", new["T"], s)
log.append(("T " + old["T"], cT))
rep("≈ 1 − " + old["sa"] + "·10⁻¹⁵", "≈ 1 − " + new["sa"] + "·10⁻¹⁵")
rep("≈ " + old["sa"] + "·10⁻¹⁵", "≈ " + new["sa"] + "·10⁻¹⁵")
rep("≈ 1 − " + old["sc"] + "·10⁻¹⁴", "≈ 1 − " + new["sc"] + "·10⁻¹⁴")
rep("`" + old["sc"] + "·10⁻¹⁴` (now)", "`" + new["sc"] + "·10⁻¹⁴` (now)")
rep("contains " + old["nextra"] + " more (Statement 22)", "contains " + new["nextra"] + " more (Statement 22)")
rep("and %d classes coprime to their modulus" % ncop(old), "and %d classes coprime to their modulus" % ncop(new))
rep("%s × II3,\n%s × I1, %s × I2, and %d instances" % (old["ii3"], old["i1"], old["i2"], ksum(old)),
    "%s × II3,\n%s × I1, %s × I2, and %d instances" % (new["ii3"], new["i1"], new["i2"], ksum(new)))
rep("(%s of shape (a), %s of shape (b), %s of shape (c), %s of shape (d))" % (old["ka"], old["kb"], old["kc"], old["kd"]),
    "(%s of shape (a), %s of shape (b), %s of shape (c), %s of shape (d))" % (new["ka"], new["kb"], new["kc"], new["kd"]))
rep("The largest modulus is %s." % old["maxmod"], "The largest modulus is %s." % new["maxmod"])
rep("`Extra2.lean` contains %s theorems" % old["nextra"], "`Extra2.lean` contains %s theorems" % new["nextra"], need=False)
rep("(%s of them)" % old["img23"], "(%s of them)" % new["img23"], need=False)
rep("exactly %s classes modulo `m₂₃`" % old["img23"], "exactly %s classes modulo `m₂₃`" % new["img23"], need=False)
rep("these %s classes" % old["img23"], "these %s classes" % new["img23"], need=False)
rep("%s classes modulo `m₃₁`" % old["img31"], "%s classes modulo `m₃₁`" % new["img31"], need=False)
for i, k in enumerate(KEEP):
    s = s.replace("@@KEEP%d@@" % i, k)
open(fn, "w").write(s)
json.dump(new, open("result_nums.json", "w"))
for o, c in log:
    print("%3d x  %s" % (c, o))
left = [x for x in (old["O"], str(int(old["O"]) - 1), old["T"]) if x in s and x not in (new["O"], new["T"])]
print("old numbers still present (check that they are history):", {x: s.count(x) for x in left})
print("result.md updated")
