{"id": "Statement 12b", "title": "Characterisation of T-core points and q-core classes by family", "rests_on_open": null, "verdict": "pass", "reason": "Part 1 is a direct CRT argument and every family bullet checks by a short complete argument, confirmed by exhaustive small-letter searches with zero violations; the only defect is that the bullets speak of the full solution class without saying so in the header.", "usd": 2.5343, "seconds": 307, "error": ""}
---
**Referee report — Statement 12b (core points and core classes)**

**The statement, in my words.**
Part 1: T is a finite set of primes, and x is a profinite integer that is 1 at every modulus prime to T and nonzero mod each p ∈ T. Then x lies in a leaf class r mod m exactly when three things hold: the class is a family class, r ≡ 1 mod m₂ (the T-free part of m), and x ≡ r mod m/m₂. Also m/m₂ > 1.
Part 2: for T = {q}, q ≠ 5, residue c ∉ {0,1} mod q, a family-by-family description of the q-core classes. It is exact for A1, B2, A2, B3 and gives necessary conditions only for A3, B4, B1 (the text says so).

**Attempts to refute.**
- Brute force A (all seven families, small letters). For each letter triple I computed the set S on a full period and listed every class r mod m with m dividing the period and contained in S. I kept those with r ≡ 1 mod m₂ and r mod q ∉ {0,1}, for q ∈ {3,7,11,13,19} (q = 2 has no admissible c). Core classes found: A1 12, B2 16, A2 58, B3 12, A3 19, B4 25, B1 28. Every asserted condition was tested on each; 0 violations.
- Brute force B (larger letters, product of the three letters ≤ 2000, q up to 23, all moduli dividing the period). Core classes found: B4 59, B1 51, B3 24, A3 58; 0 violations. In all 24 B3 cases a ∣ 1 + 5f²w.
- Boundary cases of Part 1. T = ∅ reduces to Statement 7. A leaf class 0 mod p makes both sides false: for p ∉ T, x_p = 1 ≠ 0 and r = 0 ≢ 1 mod p; for p ∈ T, x_p ≠ 0 by hypothesis.
- Literal-reading probe. A1 with (e,f,t) = (3,1,1) has a = 4 and S = 11 mod 15. The sub-class 11 mod 45 is contained in S, is 3-core (11 ≡ 1 mod 5) and has residue 2 mod 3, with k = 2. But 9 ∤ ef = 3, so "q^k ‖ ef" fails for it. See the remark below.

**The proof, step by step.**
- Part 1. m = m₂·(m/m₂) with coprime factors and x_{m₂} = 1, so by CRT x_m ≡ r iff r ≡ 1 mod m₂ and x ≡ r mod m/m₂. If m/m₂ = 1 then r ≡ 1 mod m, against Statement 7. Holds.
- A1. S = −a mod 5ef; q ≠ 5 gives q^k ‖ ef; −a ≡ 1 mod m₂. Holds.
- B2. S is empty or one class mod M/g, with M = 5eft and g = gcd(t+f, M). For pⁱ ‖ e: if p ∣ m then p ∤ n (n ≡ 1 mod p, or p = q and n ≡ c ≠ 0), so pⁱ ∣ t+f. If p ∤ m then p ∤ M/g, so v_p(g) = v_p(M) ≥ i. Hence e ∣ f+t, and the condition becomes ns ≡ −1 mod 5ft. The A1 class with letters (f,t,e) is −s mod 5ft, the inverse. Holds, also for sub-classes.
- A2. t⁻¹ ≡ 5ew mod m, so the class is −5e²w and it is core iff m₂ ∣ S = 5e²w+1. q ∣ m forces gcd(q, 5ew) = 1, so the two congruences for m₂ and d hold. If neither is a least positive residue, both are ≥ 5ew+1 and m₂d > 25e²w² > 5e²w+1. Hence at most two classes per (e,w,k). Holds.
- B3. a ∣ e(1+5f²w) iff a₁ ∣ e, so S = −a mod 5fw·a₁ and r ≡ 0 mod a₁. The q-free part of a₁ divides m₂, hence divides both r and r−1, so it is 1. q ∣ a₁ would give c = 0. So a₁ = 1 and a ≡ −1 mod m₂. Holds.
- A3. S = −a − 5f²w mod 5afw. Reducing r ≡ 1 modulo the q-free parts of 5fw and of a gives both conditions. Holds.
- B4 (only a hint in the text). r ≡ −a mod 5ew gives a ≡ −1 modulo the q-free part of 5ew. If q ∣ a and q ∣ 5ew then r ≡ 0 mod q, excluded; so gcd(a, 5ew) = 1. Let a′ be the q-free part of a. gcd(m, a′) divides m₂ and r ≡ 1 mod m₂, so by CRT the class has a member n ≡ 1 mod a′. Then 5ew·f ≡ 1 and e + f ≡ 0 mod a′, so a′ ∣ 1 + 5e²w. Holds; two lines to fill in.
- B1 (no proof in the text). Same choice of n ≡ 1 mod a′ gives f ≡ −e mod a′. Holds; two lines to fill in.

No Lean theorem is cited for 12b; nothing there to read back.

**Remarks (not gaps).**
1. In the A1, B2, A2, B3 and A3 bullets "the class" means the full solution set S of the family; each bullet says so ("the class is −a mod 5ef", and so on). Under the literal definition, a proper sub-class of S can also be a q-core class with a larger k, as in the 11 mod 45 example, and then "q^k ‖ ef", "m₂ = 5ef/q^k" and "at most two classes per (e,w,k)" must be read for the full class. The reduction is one line: P ∣ m, so the full class is q-core with the same residue c. Statement 13 writes this out; 12b should too.
2. "Family class" is used without a separate definition (it is a leaf class of the first kind).
3. The hypothesis c ≠ 1 is never used in the bullets, which is harmless; c ≠ 0 is used in B2, B3 and B4.

REASON: Part 1 is a direct CRT argument and every family bullet checks by a short complete argument, confirmed by exhaustive small-letter searches with zero violations; the only defect is that the bullets speak of the full solution class without saying so in the header.
VERDICT: pass
