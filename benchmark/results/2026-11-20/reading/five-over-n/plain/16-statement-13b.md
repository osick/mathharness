{"id": "Statement 13b", "title": "Level-1 q-core residue classification for primes q ≤ 59", "rests_on_open": null, "verdict": "pass", "reason": "Every necessary condition and bound holds for general odd q ≠ 5 when re-derived, the program enumerates exactly those ranges and reproduces the table for all 15 primes, and two independent direct searches found no counterexample and matched the lists exactly.", "usd": 3.9544, "seconds": 810, "error": ""}
---
**Referee report — Statement 13b (level-1 q-core residues, odd primes q ≤ 59, q ≠ 5)**

**The statement in my words.** Fix q ∈ {3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59}. A level-1 q-core class is a class r mod m lying inside the n-set of one family of Statement 4 (any positive fixed letters), with q ‖ m, r ≡ 1 (mod m/q) and r ≡ c (mod q). The claim is that the residues c ∈ {2,…,q−1} with no such class are exactly those in the table. Two riders are attached: the "Consequence" (no finite leaf cover of 1 mod 278460, c mod q without q² in a leaf modulus), and the q = 23 uniqueness claim for residues 4 and 6.

**Attempts to refute (all computed in this session).**
- **Table reproduced.** `search/level1q.py q` returns exactly the table row for all 15 primes (q = 59 takes about 5.5 minutes).
- **Independent direct search.** I wrote my own membership test straight from the Statement 4 formulas, checking identity (A)/(B) in exact arithmetic and using none of the parametrisations. Two boxes were searched:
  - Box 1: A1 with e ≤ f ≤ 100; A2 and B2 with letters ≤ 40; A3, B1, B3, B4 with small letters ≤ 40 and a ≤ 40000.
  - Box 2: A1 up to 300; A2 and B2 up to 70; the four a-families with small letters ≤ 130 and a ≤ 20000.
  - Result, every q, every family: no class found has a residue from the table, and the (triple, residue) pairs found in each box coincide exactly with the program's list restricted to that box (extra = 0, missing = 0). For q = 59 in box 2 that is 74 of 102 A3 pairs, 52 of 102 B1 and 56 of 80 B4.
- **Existence side.** Every (family, triple, residue) the program lists, in or out of the boxes, passes my independent test; the residues so verified are exactly the complement of the table for all 15 primes.
- **q = 23.** The list has exactly one triple with residue 4, B4 (1449, 58, 1), and one with residue 6, B4 (1449, 5, 1). The classes 164431 mod 420210 and 20476 mod 36225 lie in their sets (400 terms each), are ≡ 1 mod m/23, and have residues 4 and 6.
- **Inverse closure** of every table row: confirmed.

**The proof, step by step, for general odd q ≠ 5.** The write-up does not repeat the derivations, so I redid each one.
- **Reduction for A1, A2, A3, B2, B3.** The n-set is a single class mod P, so P ∣ m and that class is itself a level-1 core class (q ∣ P by Statement 7). Holds.
- **B2.** For c ≠ 0 one gets e ∣ f + t, so the class is the inverse of the A1 class with letters (f, t, e). Holds; the program's `(t, e, f)` bookkeeping matches.
- **B3.** For c ≠ 0, a/gcd(a, 1 + 5f²w) = 1. Holds.
- **A1.** 5ef ∣ q(a+1) gives e ≤ 3q/5; qa ∣ 5e²iq + q² gives f ≤ qe + (q²+q)/5. Holds; loops match.
- **A2.** m ∣ q(e+t) gives ew ≤ (2q+1)/5; m ∣ 5e²wq + q gives t ≤ qe + (q+1)/5. Holds; loops match.
- **B3 equation.** (jN−1)(j′N−1) = 1 + qfN gives f(5wjj′ − q²) = q(j+j′); then j′(5wj − 2q) ≤ q², or D ∣ q(5wj² + q²). Holds; both a and a′ are tested.
- **A3 equation.** N ∣ q(a+1), a ∣ qS₀ and N ∣ q(b+q) give f(5wii′ − q³) = q²i + qi′. The three cases are exhaustive:
  - (I) D ∣ 5wq²i² + q⁴;
  - (II) D ∣ 5wqi′² + q⁵;
  - (III) (5wi − q)(5wi′ − q²) ≤ q³(5w+1), which forces 5w ≤ q³ + q² + q.
  - Holds; the program's ranges are these.
- **B1.** 5ef ∣ m, a ∣ mf, no prime ≠ q divides a, e and f, a = qˡa′ with a′ ∣ e+f, (i, l) ≠ (0, 0). This gives u(5efs − qⁱ) = q^{i+l}(e+f), es ≤ (2R+P)/5 and D ∣ R(5e²s + P). Holds; the program takes all three (i, l), both orders of (e, f), and all a ∣ q(e+f) with a ≡ −1 mod the q-free part of 5ef.
- **B4.** gcd(a, 5ew) = 1; a ∣ 4c₀ with c₀ = m/(5ew). I re-derived this from second differences of e + 5ew(f₀ + kc₀)²: odd prime powers of a divide c₀, and the 2-part divides 4c₀. Hence a ∣ 4q(1 + 5e²w), 5ew ∣ q(a+1) and e(5wi₁i₂ − 4q³) = 4q²i₁ + qi₂, with cases (I)–(III) as for A3 and constants 20wq²i₁² + 4q⁴, 5wqi₂² + 16q⁵, 4q³(5w+1). Holds; the program matches.
- **Final test for B1 and B4.** The n-set has period P, and it contains a level-1 core class of residue c iff q ∣ P and every n ≡ 1 (mod q-free part of P), n ≡ c (mod q) lies in it. The CRT argument is correct, and `core_residues` tests every representative mod P.
- **Consequence and q = 23 rider.** These follow from 12a, 12b and Statement 7 by the corollary's argument. The counts 6, 9, 14, 11, 16, 3 are table size + 1. For q = 23, any class inside the B4 sets has modulus divisible by 5ew = 290 resp. 25, which does not divide 278460·23.

**Remarks that do not affect the verdict.**
1. The 2-adic step cites "the argument of 6a", which there uses "M even, n₀ odd". Here the oddness of f₀ and f₀ + c₀ instead follows from a even, gcd(a, 5ew) = 1 and a ∣ e + nf; the conclusion a ∣ 4c₀ stands.
2. The text's B1 bound es ≤ (2q²+q)/5 is the (i, l) = (1, 1) case; the program uses the sharper per-case bound, which is what the derivation gives.
3. For q = 19 the general program prints 8/8/12 triples for A1/B2/B3 where Statement 13's program prints 16/16/14. The A1/B2 difference is the two letter orders; I did not trace the B3 difference (14 vs 12). The per-family residue sets are identical.
4. The comparisons with the bounded searches of Statement 9 (10 of 28, 9 of 42) are side remarks, not checked.
5. The proof is not in Lean; it rests on running `level1q.py`, whose loop bounds I checked line by line against the derivations.

REASON: Every necessary condition and bound holds for general odd q ≠ 5 when re-derived, the program enumerates exactly those ranges and reproduces the table for all 15 primes, and two independent direct searches found no counterexample and matched the lists exactly.
VERDICT: pass
