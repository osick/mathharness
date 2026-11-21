import sys
p = sys.argv[1]
s = open(p).read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)
rep("seven families were computed up to the level $5^6$ (14 (c))", "seven families were computed up to the level $5^7$ (14 (c))")
rep("classes $(1,6)$ or $(1,21)$ by finitely many congruence identities must use a modulus divisible by\n$5^7 = 78125$**", "classes $(1,6)$ or $(1,21)$ by finitely many congruence identities must use a modulus divisible by\n$5^8 = 390625$**")
rep("## Statement 14 (the 5-adic tree: all $\\{5\\}$-anchored classes at the levels $25, \\dots, 3125$; session 5)", "## Statement 14 (the 5-adic tree: all $\\{5\\}$-anchored classes at the levels $25, \\dots, 78125$; session 5)")
rep("(above 6 mod 125) | 757 of 3125 |\n", "(above 6 mod 125) | 757 of 3125 |\n| 78125 | 538 | 338 of 15625 | 24 residues (list in `work/tree5_7.log`) | 3761 of 15625 |\n")
rep("so the tree is that of Ib alone.", "so the tree is that of Ib alone. The same happens at the level 78125: IIa, Ia, Id reach 32 residues, 20 of them\nnot reached by Ib at that level, none of them a lift of an open residue. Of the 3761 open residues modulo\n78125, 625 lie above $1 \\bmod 125$ (again all of them), 474 above each of 6 and 21, 596 above each of 26 and 101,\n498 above each of 51 and 76.")
rep("Let $2 \\le v \\le 6$, let $a$ be a", "Let $2 \\le v \\le 7$, let $a$ be a")
rep("In particular ($v = 6$; the residues 6 and 21 modulo 15625 are open)", "In particular ($v = 7$; the residues 6 and 21 modulo 78125 are open)")
rep("must use a modulus divisible by $5^7 = 78125$.**", "must use a modulus divisible by $5^8 = 390625$.**")
rep("contain open residues\nmodulo 15625.", "contain open residues\nmodulo 78125.")
rep("$a = 6$ resp. $21$, $v = 6$, $N' = L_5/25$", "$a = 6$ resp. $21$, $v = 7$, $N' = L_5/25$")
rep("at the levels $5^v$, $v \\le 6$\n", "at the levels $5^v$, $v \\le 7$\n")
rep("IIb, Ic), and for Ib at $5^7$; these lists", "IIb, Ic); these lists")
rep("the lists of the $\\{5\\}$-anchored classes are now complete for all seven families up to the level $5^6$, so a\n   proof of either class by finitely many classes of Statement 4 needs a modulus divisible by $5^7$\n   (computer-assisted); and up to level $5^7$ (family Ib, hence also IIb, Ic) 76 % of the 5-adic ball above",
    "the lists of the $\\{5\\}$-anchored classes are now complete for all seven families up to the level $5^7$, so a\n   proof of either class by finitely many classes of Statement 4 needs a modulus divisible by $5^8$\n   (computer-assisted); and up to level $5^7$ 76 % of the 5-adic ball above")
rep("**C7. The 5-adic tree below level $5^7$, and what a proof of non-closure would need (session 5).**\n`work/ib_fast.py 7` (family Ib, complete by Statement 14 (b); by 14 (a) this includes IIb and Ic; IIa, Ia, Id are\ncomplete only up to level $5^6$, `work/tree5.py 6`, where they add nothing to the tree):",
    "**C7. The 5-adic tree up to level $5^7$, and what a proof of non-closure would need (session 5).**\n`work/tree5.py 7` (all seven families: Ib by Statement 14 (b), IIb and Ic by 14 (a), IIa, Ia, Id by exhaustive\nloops; the last three add nothing to the tree at any level up to $5^7$), `work/ib_fast.py 7` for the first row:")
rep("all seven families, then the measure left uncovered is at least $474\\cdot5^{-7} - \\sum_{v \\ge 8} N_v 5^{-v}$\n(taking the level-7 data for Ib as they stand, i.e. assuming IIa, Ia, Id add nothing at level 7 either), so",
    "all seven families, then the measure left uncovered is at least $474\\cdot5^{-7} - \\sum_{v \\ge 8} N_v 5^{-v}$, so")
open(p, 'w').write(s)
print('patched')
