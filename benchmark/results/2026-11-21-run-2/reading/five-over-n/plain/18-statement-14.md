{"id": "Statement 14", "title": "5-adic tree: complete {5}-anchored class lists up to 5^7", "rests_on_open": null, "verdict": "pass", "reason": "Every paper step of (a), (b), (d), (e) checks, the search regions used in (c) are proved exhaustive and correctly coded, and the full table reproduces (independently at levels 25–625, by re-run at 5^5–5^7); only a non-load-bearing remark is wrong.", "usd": 4.4587, "seconds": 618, "error": ""}
---
**Referee report — Statement 14 (5-adic tree, {5}-anchored classes up to 5^7)**

**The statement in my words.** A class c mod 5^v·M' of Statement 4 (5 ∤ M', c ≡ 1 mod M') "reaches" c mod 5^v.
- (a) For residues ≡ 1 mod 5, family IIc contributes nothing, level 5 contributes nothing, and every anchored Ic or IIb class lies inside an anchored Ib class of the same level.
- (b) Anchored Ib classes of level 5^v (v ≥ 2) are parametrised by triples (w, α, β) in an explicit finite box.
- (c) A table of reached and open residues for levels 25 to 78125, obtained by enumeration.
- (d) Any finite cover of an open residue's branch needs a modulus divisible by 5^(v+1); for the open classes (1,6) and (1,21) this means 5^8.
- (e) For fixed δ = v − v_5(c−1) there are only finitely many anchored classes.

**Attempts to break it.**
- **Independent brute force from the definitions of Statement 4 (my own code, all families except IIc).**
  - Level 25: Ib gives 2 parameter tuples reaching {11, 16}, complete up to the cofactor bound 1252 of Statement 9(c).
  - Level 125: Ib gives 26 tuples and exactly the 12 listed residues, complete up to the bound 31252.
  - Level 625: Ib gives 58 tuples and 26 residues (cofactors ≤ 20000, largest 521).
  - IIa, Ia, IIb, Ic, Id with cofactors ≤ 1500 / 700 / 250 reach no residue ≡ 1 mod 5 outside the Ib set. No class reaches 6 or 21 mod 25, or any of 1, 6, 21, 26, 51, 76, 101 mod 125.
- **Re-run of `work/tree5.py 7` and `work/ib_fast.py 7`** (3 min and 28 s). Every number in the table is reproduced:
  - Ib classes 2, 26, 58, 138, 312, 538; residues reached 2, 12, 26, 68, 144, 338; open 3, 7, 31, 153, 757, 3761.
  - New hits [131, 176, 396, 451], [776, 2976], the eight residues at 15625 (four above 21 and four above 6 mod 125), and 24 at 78125.
  - Open counts by residue mod 125 at level 7: 625 / 474 / 474 / 596 / 498 / 498 / 596.
  - The four and twenty residues reached only by IIa/Ia/Id are as stated, and none is a lift of an open residue.
  - 6 and 21 are in no hit list at any level, so they are open mod 78125.
- **Hand checks of the named classes.** 494·854 = 421876 = 1+5·15·75²; 449·174 = 78126 = 1+5·125²; 117974·149 = 17578126 = 1+5·1875². Residues 5131→131, 4771→396, 3901→776, 9226→2976, each ≡ 1 mod the cofactor (9 or 3). The two identities for 625q+176 and 625q+451 check: 108750q+30625 = 625(174q+49) and 280625q+202500 = 625(449q+324).
- **Lean.** The six lemmas `branch_625_176`, `branch_625_451`, `branch_5625_5131`, `branch_5625_4771`, `branch_9375_3901`, `branch_9375_9226` literally state `2 ≤ n → n % M = r → Solvable n`, which is not vacuous; `Anchors.lean` is imported by `FiveOverN.lean`.

**The proof, step by step.**
- **(a)(i)** holds: an anchored class with 5-part 1, or with level 5 and c ≡ 1 mod 5, contains n = 1, contradicting Statement 6.
- **(a)(ii)** holds: gcd(c0, 5wX0) = 1 puts every prime power of c0 in M'; then 5whX0 ≡ 1 and 5wX0² ≡ −1 give X0 ≡ −h, so c0 | 1+5wh². The Ib class −c0 mod 5wh contains the Ic class, has 5-part P, and is anchored because M'' divides both c−1 and 5wh.
- **(a)(iii)** holds the same way; c ≡ 1 mod 5 is needed and used to get 5 ∤ k.
- **(b)** holds: d ≡ k ≡ −1 mod 5m; expanding gives 5mαβ − (α+β) = 5^(v−1)X, and multiplying by w gives 5m(wαβ − T) = w(α+β). I checked the converse and the inverse maps. The inequality gives 3wαβ ≤ 5T, so the box is finite.
- **(c), Ib region.** `ib_fast.py` implements (b) exactly: w ≤ 5T/3, α ≤ β with w(5α²−2α) ≤ 5T, β from ⌊T/(wα)⌋+1 to ⌊(5T+wα)/(w(5α−1))⌋, both orders emitted, each class asserted.
- **(c), IIa/Ia region.** The justification is two lines in C5: M'(5Yha − P) = 5Y(Y+h) and Yha ≤ 4P/5, using only aM' ≥ 2. I re-derived it for 5 | P; the loop runs over Yha ≤ P without assuming Y ≤ Z, so it is exhaustive.
- **(c), Id region.** Statement 9(d) is stated for 5 ∤ P, but its proof never uses that. For P = 5^v I re-derived B = c0, A·P = 5Xh, B+1 = As, X+h = Bt, mt ≤ 4P/5 and (5mts − P)·m2 = P(m+t); the loop bounds on s and t match.
- **(c), IIb/Ic/IIc** need no enumeration, by (a). I did not audit the IIb/Ic loops of `level5.py`; nothing in the table depends on them.
- **(d)** holds: Statement 7 with S = {5}, N = 5^v, u = a gives an anchored class with c ≡ a mod 5^v'. v' = 1 is excluded by (a)(i), and 2 ≤ v' ≤ v by openness. The class (1,6) is {n ≡ 6 mod 25, n ≡ 1 mod 1280916}, as claimed.
- **(e)** holds given Statement 11: q0 = (1−c)/(5^v M') lies in 5^(−δ)ℤ, and each step of 11(c) uses only integrality of P·(w, X, Y or Z), which survives with 5^δ. The data on δ = 1, 2, 3 and "no j ≥ 3" follow from the tree: every lift of 1 mod 125 stays open (1, 5, 25, 125, 625).

**Inaccuracies, none load-bearing.**
1. The Remark after (b) is false as written: replacing (w, X) by (5^i w, 5^j X) keeps d only if 5^(i+2j) ≡ 1 mod d. Example: 494 ∤ 1+5·15·375² = 10546876. Nothing uses it.
2. In (b), "classes correspond bijectively" should read "parameter tuples (w, X, d, k)"; the "Ib classes" column counts tuples.
3. In (e), "u ≡ 1 mod 5^j" should be the exact valuation, or V taken monotone.
4. The IIa/Ia region argument sits in the "Computations" section C5 rather than in the statement.

**Limits of my check.** Levels 5^5 to 5^7 are confirmed only by re-running the authors' programs, which I read line by line. My independent code covers levels 25, 125 and 625 within the cofactor bounds above. The Lean build is taken as given.

REASON: Every paper step of (a), (b), (d), (e) checks, the search regions used in (c) are proved exhaustive and correctly coded, and the full table reproduces (independently at levels 25–625, by re-run at 5^5–5^7); only a non-load-bearing remark is wrong.
VERDICT: pass
