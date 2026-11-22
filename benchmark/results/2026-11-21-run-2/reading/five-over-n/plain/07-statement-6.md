{"id": "Statement 6", "title": "No family of Statement 4 contains n = 1", "rests_on_open": null, "verdict": "pass", "reason": "Statement 4 applies to every positive n in a family class, n = 1 would give 5 ≤ 3, and the two \"hence\" claims follow by a two-line periodicity argument; an independent per-family derivation and an exhaustive small-parameter search confirm that no class contains 1.", "usd": 1.5683, "seconds": 290, "error": ""}
---
**Referee report — Statement 6 (`result.md`, line 299)**

**The statement in my words.** Three claims:
- (a) For each of the seven families IIa, IIb, IIc, Ia, Ib, Ic, Id of Statement 4 and every admissible choice of parameters, the set of n declared solvable does not contain n = 1.
- (b) Hence no class-theorem obtained from Statement 4 can cover a class 1 mod M.
- (c) Hence, with moduli dividing L = 6 404 580, at most a share 1 − 1/φ(L) of the residue classes coprime to L can be reached.

**Attempts to refute.**
- Exhaustive search for a parameter choice whose class contains 1 found none in any family:
  - IIa and Ia: Y, Z (resp. X, Y) ≤ 70, all k dividing the sum.
  - IIb: w, Y ≤ 70, k ≤ 280.
  - IIc: w, Y, h ≤ 70.
  - Ib: w, X ≤ 70, all divisors d of 1 + 5wX².
  - Ic and Id: the three parameters ≤ 45, all residues X₀ (resp. w₀) mod c.
- The membership tests are not vacuous: the same tests place n = 2 in Ia, Ib, Ic, Id and n = 3, 4, 7 in all seven families.
- None of the 69 Lean theorems `mod_M_r` has r ≡ 1 (mod M).
- φ(L) = 1 216 512 by direct count, and 2²·3²·5·7·13·17·23 = L.
- Independent of Statement 4, I derived (a) family by family from the congruences alone:
  - IIa, Ia: 5YZ | 1 + k and k | Y + Z give 5YZ ≤ Y + Z + 1, but 5YZ − Y − Z − 1 ≥ 2.
  - IIb: 5wYk | 1 + k + 5wY² gives k | 1 + 5wY² and k ≡ −1 (mod 5wY). The cofactor j = (1 + 5wY²)/k is then also ≡ −1, so kj ≥ (5wY − 1)² > 1 + 5wY².
  - Ib: the same argument with dk = 1 + 5wX² and d ≡ k ≡ −1 (mod 5wX).
  - IIc: M = 5wYh − 1 divides 1 + 5wY², hence divides h(1 + 5wY²) ≡ h + Y (mod M). But 5wYh − 1 > h + Y.
  - Ic, Id: n = 1 forces c = 5whX − 1 with X ≥ 1 and c | 1 + 5wX², hence c | h + X. But 5whX − 1 > h + X.

So (a) cannot be broken, and it holds without leaning on Statement 4.

**The proof as written.**
- Step 1: "Statement 4 holds for every positive n in the class." This is Statement 4 as stated ("every positive integer n in the stated set is solvable"), with no lower bound n ≥ 2, so it may be cited at n = 1. The Lean lemmas `typeI` and `typeII` likewise assume only 0 < n, and their hypotheses force all parameters positive.
- Step 2: "For n = 1 it would give 5 = 1/x + 1/y + 1/z ≤ 3." Correct, since each term is at most 1. In the Lean form, 5xyz = yz + xz + xy ≤ 3xyz is impossible for positive x, y, z. So (a) is proved.
- Step 3, the "Hence" for (b), is not written out but takes two lines.
  - Each family set is periodic: it is a full residue class mod M₀ restricted to positive n. For Ia the condition nk ≡ −1 (mod 5XY) depends only on n mod 5XY.
  - If {n ≥ 2 : n ≡ 1 mod M} lay in such a set, then n = 1 + M·M₀ would be in it, and n ≡ 1 (mod M₀) would put 1 in the family, against (a).
  - The same argument with n = 1 + M·lcm(Mᵢ) covers any finite union of family classes.
- Step 4, claim (c): a theorem class r mod M with M | L that meets the class 1 mod L has r ≡ 1 (mod M), which (b) excludes. The theorems `mod_p_0` for p | L cover only classes not coprime to L. So the class 1 mod L, which is coprime to L, is unreached, and the share is at most (φ(L) − 1)/φ(L).

Every step holds.

**Remarks (not gaps).**
- (b) must be read as the write-up uses it: a theorem whose class lies in one, or finitely many, fixed-parameter classes of Statement 4. Line 325 says "any finite set of classes". A proof choosing family parameters depending on n without bound is not excluded and could not be: by Statement 3 that would amount to the conjecture failing on the class.
- The periodicity step behind "Hence" deserves one written sentence.
- The Lean theorems assume n ≥ 2, so (b) is a fact about the family classes (which include n = 1), not something readable off the Lean statements. The proof correctly argues from Statement 4, not from Lean.

REASON: Statement 4 applies to every positive n in a family class, n = 1 would give 5 ≤ 3, and the two "hence" claims follow by a two-line periodicity argument; an independent per-family derivation and an exhaustive small-parameter search confirm that no class contains 1.
VERDICT: pass
