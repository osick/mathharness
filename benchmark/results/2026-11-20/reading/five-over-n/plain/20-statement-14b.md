{"id": "Statement 14b′", "title": "B2 classes through P_x reduce to level 1 (q=19)", "rests_on_open": null, "verdict": "pass", "reason": "Every inequality and identity of the proof checks by hand and on 801 958 exact test cases, the bounds k ≤ 6, ih ≤ 17, T ≤ 27 make the search finite, and the cited program plus two independent enumerations find only the 8 level-1 triples for x ∈ {9, 14, 15, 17, 18}.", "usd": 2.1646, "seconds": 765, "error": ""}
---
**Referee report — Statement 14b′ (B2 classes through P_x, q = 19)**

**The statement in my words.** Let (e, f, t) be B2 letters, so the family set is {n : 5eft ∣ n(t+f) + e}. Suppose a residue class inside this set contains the point P_x (x at 19, 1 at every other prime), with 2 ≤ x ≤ 18. Then e, f, t share a factor 19^j such that (e, f, t)/19^j is again a B2 triple through P_x whose modulus 5ft is divisible by 19 exactly once. Such classes exist precisely for x ∈ {9, 14, 15, 17, 18}; in particular none contains P_2, P_7, P_10 or P_11.

**Attempts to break it.**
1. Raw definition of B2, without using 12b: all e ≤ 40, f ≤ 80, f ≤ t ≤ 2000 (6.2·10⁶ triples). I solved n(t+f) ≡ −e (mod 5eft) and tested the class against P_x. Exactly 8 triples appear, all with Q = 19, modulus 5ft and e ∣ f+t, for x = 9, 14, 15, 17, 18. No class contains the point 1.
2. A parametrisation the write-up does not use. In the primitive case F = Qu, a = 5iEu − 1 and u(5iET − Q) = E + T, so Q = 5iET − (E+T)/u. I enumerated all (i, E, T, u) with iET ≤ 1.5·10⁶ (Q up to 7.5·10⁶, so 19⁵ is partly covered), kept those where Q is a power of 19, and tested from the definition. The same 8 triples appear and nothing at level ≥ 2.
3. The proof's inequalities on general moduli. On 801 958 solutions with arbitrary integer Q ≥ 3, gcd(Q, 5iE) = 1 and any 2 ≤ x ≤ Q − 1, I checked every step in exact arithmetic: (1), (2), Q ∣ T + xE, identity (4), h(Q−1) ≤ 1.5xE, ih ≤ 0.9xQ/(Q−1), T ≤ h + 0.6x, Q(gA − C) = gB − B′, gA ≠ C, A ≥ 1, g ≤ 2C + |B′| when Q ≥ 2B, and the final bound on Q. There were 0 violations.
4. The final enumeration with my own code and wider bounds (k ≤ 12; i, h, T ≤ 60). Only 8 parameter tuples pass D ≥ 1 and D ∣ 5iE² + Q, and they are the 8 listed triples, all with Q = 19.
5. `python3 search/check14b.py 19 1500 8 40` reproduces the list in the write-up, in both the brute-force part and the parametrised part.

No counterexample found.

**The proof, step by step.**
- **Reduction to (E, F, T) = (f, t, e).** This is 12b, cited within its hypotheses (T = {19}, residue x ∉ {0, 1} mod 19). I also re-derived it: e ∣ f+t, the set is the class −s⁻¹ mod 5ft, any sub-class has modulus divisible by 5ft, so P_x lies in a B2 class iff m₂ ∣ a+1 and Q ∣ xa+1. Holds.
- **k ≥ 1.** 5EF ∣ a+1 ≤ 2EF + 1 < 5EF is impossible. Holds.
- **19 ∤ i and 19 ∤ a.** These follow from xa ≡ −1 and x ≢ 1 (mod 19). Holds.
- **(1)** 5iEF = Q(a+1) ≤ Q(E+F+1) ≤ 3QF, using E ≤ F. Holds.
- **(2)** Substituting F = aT − E gives a(5iET − Q) = 5iE² + Q, so D ≥ 1. Holds.
- **(3)** Multiplying by x and reducing mod Q gives 5iE(T + xE) ≡ 0; since 19 ∤ 5i, Q ∣ E(T + xE). Holds.
- **Cases.** If 19 ∣ E and 19 ∤ F, then Q ∣ E contradicts (1). If 19 ∣ E and 19 ∣ F, then 19 ∣ aT with 19 ∤ a, so 19 ∣ T; the triple divided by 19 has the same a, m₂ and x, level k − 2, and k − 2 ≥ 1 by the first step; the order E ≤ F is kept. Otherwise 19 ∤ E and T + xE = Qh with h ≥ 1. The cases are exhaustive. Holds.
- **(4)** QgD = (xa+1)D = x(5iE² + Q) + 5iET − Q = 5iE·Qh + (x−1)Q. Holds.
- **Bounds on i, h.** g ≥ 1 gives D ≤ Y + x − 1, and D = Q(Y−1) − 5ixE², so (Q−1)(Y−1) ≤ x(5iE² + 1) ≤ 6xiE². With Y − 1 ≥ 4iEh this gives h(Q−1) ≤ 1.5xE, and with (1), ih ≤ 0.9xQ/(Q−1) ≤ 0.95x ≤ 17.1. Holds.
- **Bound on T.** 5iE(T − h) ≤ Q + x − 1 and E ≥ 2h(Q−1)/(3x) give T − h ≤ 0.6x, so T ≤ 27. Holds.
- **Bound on Q.** I recomputed xD = QA − B and x(Y + x − 1) = QC − B′; both are correct. If gA = C, then gT − h would be both positive and negative, so gA ≠ C and Q ≤ gB + |B′|. A ≥ 1 because QA = xD + B > 0. If Q ≥ 2B then g ≤ 2C/A + 2|B′|/(QA) ≤ 2C + |B′|. With B ≤ 61965, C ≤ 1445, |B′| ≤ 2295 this gives Q ≤ 321 290 820 < 19⁷ = 893 871 739, so k ≤ 6. Holds.
- **Finite check.** I read `check14b.py`. Part (ii) loops over k ≤ 8, x = 2..18 and h, T, i ≤ 40, which contains the proved box. It reconstructs E, D, a, F exactly as forced by the proof and tests each candidate from the definition (exact 19-part of 5EF, m₂ ∣ a+1, −a⁻¹ mod Q ∈ [2, 18]). A genuine primitive triple of level k is necessarily generated and accepted at its own (k, x, h, T, i). The output contains only Q = 19. Holds.
- **Conclusion.** Every triple reduces to a primitive one; primitive ones have level 1 and x ∈ {9, 14, 15, 17, 18}. The 8 listed triples show existence for each of these x. Holds.

**Remarks that are not gaps.**
- "i, h ≤ 17" is really ih ≤ 17, which is what the bound on C uses; the conclusion is unaffected.
- The program's docstring says bound 2000, the text says 1500; the brute-force part is only a cross-check.
- The statement does not rest on Lean; its computer part is a Python enumeration of a finite box, which I re-implemented.
- The symmetric B2 triples with f and t exchanged are covered by "let E ≤ F".

REASON: Every inequality and identity of the proof checks by hand and on 801 958 exact test cases, the bounds k ≤ 6, ih ≤ 17, T ≤ 27 make the search finite, and the cited program plus two independent enumerations find only the 8 level-1 triples for x ∈ {9, 14, 15, 17, 18}.
VERDICT: pass
