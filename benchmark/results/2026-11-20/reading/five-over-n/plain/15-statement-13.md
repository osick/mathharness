{"id": "Statement 13", "title": "No level-1 19-core class with residue 2, 7, 10, 11", "rests_on_open": null, "verdict": "pass", "reason": "Every derivation and bound checks by hand, the programs enumerate exactly the bounded candidate sets, and an independent definition-level search reproduces the lists with no residue 2, 7, 10 or 11; the only error is the miscount 14 instead of 12 for B3.", "usd": 3.1176, "seconds": 442, "error": ""}
---
**Referee report: Statement 13 (no level-1 19-core class with residue 2, 7, 10, 11)**

**The statement in my words.** Take one family of Statement 4 with fixed positive letters and let S be its set of n. A level-1 core class is a class r mod m inside S with 19 ‖ m and r ≡ 1 (mod m/19); its residue is c = r mod 19. The claim is that such classes exist exactly for c ∈ {3,4,5,6,8,9,12,13,14,15,16,17,18}, and never for c ∈ {2,7,10,11}, in any of the seven families. It also claims they come from finitely many letter triples, with stated counts per family. The proof is by hand-derived bounds plus a finite enumeration; it is not in Lean and does not claim to be.

**Attempts to refute.** I wrote my own search using only the membership conditions of the Statement 4 table, with none of the proof's parametrisations. For each triple I tested, for every c in 2..18, whether all n ≡ 1 mod the 19-free part of the period and ≡ c mod 19 lie in S, checking every residue mod the period.
- Unfiltered: A1 with e, f ≤ 300 and all t; A2 with e, t ≤ 250, w ≤ 20; B2 with e, f, t ≤ 100; A3, B1, B3, B4 with small letters ≤ 40 and a ≤ 1000.
- Wider, with only the trivial filter a ≡ −1 mod the 19-free part of 5uv: A3, B1, B3, B4 with u, v ≤ 150 and a ≤ 300000.
- Result: no class with residue 2, 7, 10 or 11. The pairs (triple, residue) found are 16 (A1), 16 (B2), 20 (A2), 32 (A3), 36 (B1), 24 (B4) and 12 (B3), with the same residue sets as the write-up; the largest letter is 1539.
- Existence, checked by hand: 41 and 111 mod 190 from B4 (19,1,2); 61 and 81 mod 95 from B3 (129,19,1) and (14,19,1), since 1806 = 129·14; 101 and 241 mod 380 from B4 (19,2,2); 274 and 316 mod 399 from A2 (5,1,16) and (16,1,5); 9, 14, 15, 17, 18 mod 19 from A2 with m = 19.
- Both of the write-up's programs (`level1.py`, `level1b.py`) run and report the residue sets stated.

**The proof, step by step.** Every step holds.
- Reduction to the full class (A1, A2, A3, B2, B3): P ∣ m, and 19 ∤ P would put the class 1 mod P inside S, against Statement 7. B3 with a ∤ 1+5f²w forces c = 0 or a₁ = 1, as in 12b.
- A1: 5ef ∣ 19(a+1) and a ≤ 2f give e ≤ 11; 19a ∣ 95e²i + 361 gives f ≤ 285.
- B2: e ∣ f+t and S = −s⁻¹ mod 5ft is the inverse of the A1 class (f,t,e); inversion preserves level 1, and {9,14,15,17,18} is closed under inversion mod 19.
- A2: m ∣ 19(e+t) gives ew ≤ 7; m ∣ 95e²w + 19 gives t ≤ 19e + 4.
- B3: I re-derived f(5wjj′ − 361) = 19(j+j′), the bounds wj ≤ 79 and j′ ≤ 361/(5wj − 38), and in the other case D ∣ 19(5wj² + 361) ≤ 11514.
- A3: I re-derived f(5wii′ − 6859) = 361i + 19i′, the three cases with constants 146566 and 2968579, the product identity for (III), and w ≤ 1447.
- B1: the prime-by-prime argument gives a = 19ˡa′ with a′ ∣ e+f and M′ ∣ a+1; (i,l) ≠ (0,0); the equation u(5efs − 19ⁱ) = 19^{i+l}(e+f); es ≤ 148; D ∣ R(5e²s + P).
- B4: gcd(a,5ew) = 1. The 6a argument carries over, because "f odd" follows from a even and e, w odd, without needing M even. Hence a ∣ 4m/(5ew), a ∣ 76(1+5e²w), 5ew ∣ 19(a+1), the bold equation, the three cases and w ≤ 5779.
- The periodicity test for B1 and B4 is a correct equivalence (pairwise-compatible CRT, then Statement 7 for k = 0).
- Programs against proof: every loop bound covers the derived bound (A2 uses 140 ≥ 137, B3 uses 80//w ≥ 79/w), and every hit is retested from the definition. The B1/B4 test checks all 19^{k−1} residues.
- Corollary: the four n₀ are 2, 3, 13, 16 times 6404580 plus 1, with residues 7, 10, 2, 11 mod 19. Given 12a, 12b and Statement 7, the 19 points force 19 distinct leaves with 19² ∣ m.

**Defect found (not a gap in the main claim).** The count "14 for B3" is wrong; the correct number is 12. `level1.py` lists (39,4,19) and (39,2,76) twice, because there a = a′ = 39 (1 + 5f²w = 1521 = 39²) and the loop adds both a and a′. The write-up's own "Checks" paragraph says 12. The residue set and the non-existence claim are unaffected.

**Scope.** The statement concerns only classes with 19 exactly to the first power in the modulus and c ≠ 0, 1. The write-up says so, and says it does not exclude a covering tree using 19².

REASON: Every derivation and bound checks by hand, the programs enumerate exactly the bounded candidate sets, and an independent definition-level search reproduces the lists with no residue 2, 7, 10 or 11; the only error is the miscount 14 instead of 12 for B3.
VERDICT: pass
