{"id": "Statement 14b", "title": "A1 classes through P_x have bounded level", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the elementary proof checks by hand for all q ≠ 5, 2 ≤ x ≤ q−1 and all letters, and two independent exhaustive enumerations (1762 and 2098 triples) found no counterexample.", "usd": 2.0792, "seconds": 221, "error": ""}
---
**Referee report — Statement 14b (A1 classes through P_x have bounded level), `result.md` l. 1047–1079**

**The statement in my words.** Let q ≠ 5 be prime, 2 ≤ x ≤ q−1, and e, f, t ≥ 1 with t | e+f, a = (e+f)/t. Write 5ef = Q·m₂ with Q = q^k, q ∤ m₂, and assume m₂ | a+1 and Q | a+x (this is "the class −a mod 5ef contains P_x", by the definition in l. 1044). Then k ≥ 1, and for some j ≥ 0 with q^j | gcd(e, f, t) the triple (e, f, t)/q^j has the same a, still satisfies the hypotheses, has level k−2j ≥ 1, and q^{k−2j} ≤ 2x²+3x.

**Attempts to refute.**
- Blind brute force over all 1 ≤ e ≤ f ≤ 1200, every prime q | ef (q ≠ 5), every t | e+f: 1762 triples satisfy the hypotheses, 0 violate the conclusion. The largest q^{k−2j}/(2x²+3x) is 0.295, at q=13, x=4, (e,f,t)=(1,26,3).
- Enumeration by prime power (e·i ≤ 3Q/5, a running over all divisors of 5ie²+Q, no bound on f) for all prime powers Q ≤ 600 and all q^k with k ≥ 2 up to 5500, 148 values of Q: 2098 triples, 0 violations. This enumeration relies on steps (1) and (2) of the proof; it agrees exactly with the blind brute force on their common range for q = 3, 7, 11, 13, 17, 19, 23.
- No triple of level ≥ 2 turned up at all in these ranges, and none with q | gcd(e, f). So the numerics test the bound only at level 1; the reduction step and the level ≥ 2 cases rest on the hand check below.
- Intermediate claims (1), (2), (3), "xt ≥ 2Q/5" and "not g = D = 1" were checked on 36 triples for q ≤ 31: no failure.
- For q = 19 the level-1 residues come out as {9, 14, 15, 17, 18}, matching Statement 13 as cited in the corollary. The author's `search/check14.py 19 1500` runs without assertion failure.
- Boundary cases: q = 2 is vacuous (no x); q = 3, x = 2 gives bound 14 and only Q = 3 occurs; x = 1 and x ≡ 0 are excluded by the notation and both exclusions are used (q ∤ i, q ∤ a).

**The proof, step by step.**
- k ≥ 1: if k = 0 then 5ef | a+1, but 0 < a+1 ≤ e+f+1 ≤ 2ef+1 < 5ef. Holds.
- i = (a+1)/m₂ and g = (a+x)/Q are positive integers; a ≡ −x gives q ∤ a and a+1 ≡ 1−x ≢ 0, so q ∤ i. Holds; uses k ≥ 1 and 2 ≤ x ≤ q−1.
- (1): 5ief = Q(a+1) ≤ Q(e+f+1) ≤ 3Qf, using a ≤ e+f and e ≤ f, f ≥ 1. Holds.
- (2): substituting f = at−e into 5ief = Q(a+1) gives a(5iet−Q) = 5ie²+Q > 0, so D ≥ 1. Holds.
- (3): modulo Q, −x·5iet ≡ 5ie², so Q | 5ie(e+xt), and q ∤ 5i gives Q | e(e+xt). Holds; uses q ≠ 5.
- α+β = k because q ≠ 5. The three cases are exhaustive.
- Case α ≥ 1, β = 0: Q | e contradicts ie ≤ 3Q/5 < Q. Holds.
- Case α, β ≥ 1: q | at and q ∤ a give q | t. The triple divided by q has the same a, i, m₂, with Q/q² | a+x, and e/q ≤ f/q. If k−2 = 0 its hypotheses read 5e′f′ | a+1, excluded by the first line. All facts used later are re-derived for the new triple, and the loop terminates. Holds.
- Case α = 0: Q | e+xt, so xt ≥ Q−e ≥ 2Q/5; a = Qg−x ≥ Q−x > 0.
  - If 2ie ≤ x: 5ie² ≤ 5x²/4. g = D = 1 is impossible (Q−x < Q < 5ie²+Q). Otherwise aD ≥ 2Q−2x (checked for g ≥ 2 and for D ≥ 2 separately), so Q ≤ 5x²/4+2x ≤ 2x²+3x. Holds.
  - If 2ie ≥ x+1: D = 5iet−Q ≥ Q(2ie−x)/x and D = (5ie²+Q)/a ≤ Q(3e+1)/(Q−x), so (2ie−x)(Q−x) ≤ x(3e+1) ≤ 4ex. The inequality 2ie−x ≥ 2ie/(x+1) is equivalent to 2ie ≥ x+1. Hence Q−x ≤ 2x(x+1)/i ≤ 2x(x+1). Holds.
  - The two sub-cases cover all integers 2ie.

Every step holds, and the proof establishes the statement for all q, x, e, f, t it quantifies over. It does not rest on Lean or on any computation.

**Attached corollary (l. 1081–1085).** 2·12²+3·12 = 324 < 361, so the reduced level is 1 for x ≤ 12. The reduced class meets the definition of a level-1 core class in Statement 13 (19 ‖ m, r ≡ 1 mod m/19, residue x). The residue list {9, 14, 15, 17, 18} is taken from Statement 13 as allowed, and my enumeration reproduces it. For x = 2 the bound 14 < 19 suffices alone. Correct.

**Remarks (not gaps).**
- The docstring of `check14.py` states the claim for "primitive" triples; the statement's formulation with j is the more careful one and is what is proved.
- The bound is far from sharp in the tested range (ratio ≤ 0.295), and j = 0 in every example found.

REASON: Every step of the elementary proof checks by hand for all q ≠ 5, 2 ≤ x ≤ q−1 and all letters, and two independent exhaustive enumerations (1762 and 2098 triples) found no counterexample.
VERDICT: pass
