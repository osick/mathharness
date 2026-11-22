{"id": "Statement 12", "title": "Classes covered modulo 278460 and modulo L", "rests_on_open": null, "verdict": "pass", "reason": "An independent recount from the literal Lean theorem statements reproduces the 44 theorems, the single open class 1 mod 278460, L, φ(L), all 15 level counts and the 1057268 open classes, all coprime to L, and each step of the proof is justified.", "usd": 1.4178, "seconds": 152, "error": ""}
---
**Referee report: Statement 12 (classes covered modulo 278460 and modulo L)**

**The statement in my words.**
- (a) Among the Lean theorems `mod_M_r`, exactly 44 have a modulus dividing 278460 = 2²·3²·5·7·13·17. Their classes contain every residue mod 278460 except 1, so every n ≥ 2 with n ≢ 1 (mod 278460) is solvable.
- (b) The 2740 theorems have lcm of moduli L = 774761126061499176600. The residues mod L lying in no theorem class number exactly 1057268, all coprime to L, and φ(L) = 107462538999889920000.
- The proof also gives a table of open-class counts level by level.

**Reading the Lean back.** I did not build the project; that it builds with standard axioms is taken as given.
- `Solvable` is the problem's definition, with no notation, macro or redefinition in `Solvable.lean`, `Key.lean`, `Results.lean`, `Classes*.lean`, `Extra*.lean`.
- All 2740 declarations named `mod_M_r` are literally `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n` inside `namespace FiveOverN`, with the M and r of the name and r < M.
- Count by file: 2542 in `Classes01..22`, 1 in `Results`, 2 in `Extra`, 195 in `Extra2`; no duplicates.
- All files are imported through `FiveOverN.lean`; `sorry`, `native_decide` and `axiom` occur only in two comments.
- The statements are not vacuous: `n % M = r` with r < M and n ≥ 2 holds for infinitely many n.
- So "n ≥ 2 lies in a theorem class implies n solvable" is exactly what Lean certifies.

**Attempts to break it.** I recomputed everything with my own code, which shares nothing with `py/score3.py` or `py/check_small.py`.
- L: the lcm of the 2740 moduli is 774761126061499176600 = 2³·3³·5²·7²·11·13·17·19·23·29·31·37·41·43·47, and φ(L) = 107462538999889920000. Both match.
- (a): direct sieve over the 278460 residues with the theorems whose modulus divides 278460. Exactly 44 are used and the only uncovered residue is 1.
- (a), theorem list: the 44 pairs are `mod_p_0` for p = 2, 3, 5, 7, 13, 17 plus 38 coprime classes, identical to the list printed after the statement.
- (a), boundary: n = 1 is excluded by n ≥ 2, and n = 278461 is correctly not claimed.
- (b): my own refinement, one full prime power at a time, with residues carried by explicit CRT recombination. Open counts were 2, 24, 14, 44, 111, 100, 93, 207, 248, 1074, 6126, 18101, 116942, 260775, 1057268, identical to the table at all 15 levels.
- (b), coprimality: 0 of the 1057268 open residues share a factor with L.
- (b), cross-checks: my 2000 smallest open residues equal `py/uncovered.txt` line for line (1, 249614150385601, 2310664322666701, …). For 5000 open residues (3000 random, 2000 smallest) I tested directly against all 2740 pairs that none lies in a theorem class.
- Structure: the 15 theorems with r = 0 are exactly the primes ≤ 47; every other theorem has gcd(r, M) = 1; the largest modulus is 103347047700, as the text says.

**The proof, step by step.**
1. "Each theorem is proved in Lean": given, and the literal statements were read back above.
2. "Coverage is a finite computation": correct. A residue ρ mod L lies in the class r mod M (M | L) iff ρ mod M = r, so coverage of a class mod L is well defined and decidable.
3. The level-by-level refinement is sound. A class mod `cur·q^e` is covered by a theorem with modulus dividing that level iff its residue mod M equals r. Classes already covered at a lower level stay covered in all lifts. So the open set at level L is exactly the set of uncovered classes. My recount confirms the numbers.
4. "Hence every n ≥ 2 with n ≢ 1 (mod 278460) is solvable": such an n has a residue ρ ≠ 1, some theorem (M, r) with M | 278460 has ρ ≡ r (mod M), hence n % M = r and the theorem applies.

Every step holds.

**Remarks that are not gaps.**
- The proof cites "the log at the end of `NOTES.md`" and the text cites `py/uncovered_all.txt` and `py/gen.py`. None of these is in the folder. The axiom status is among the things I may take as given, and the full open list is not needed for the count, which I reproduced.
- The parenthetical counts for sessions 5–7 and the family breakdown (325 × II3 and so on) are history or preamble, not part of Statement 12. I did not check them.
- (b) by itself proves nothing about solvability of the 1057268 open classes, and the statement does not claim it.

REASON: An independent recount from the literal Lean theorem statements reproduces the 44 theorems, the single open class 1 mod 278460, L, φ(L), all 15 level counts and the 1057268 open classes, all coprime to L, and each step of the proof is justified.
VERDICT: pass
