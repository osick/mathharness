{"id": "Statement 13a", "title": "Core classes give representations of 5 in T-integers", "rests_on_open": null, "verdict": "pass", "reason": "The Statement holds and every step of its proof checks (0 failures in 125,171 exact core-class tests); the only defect is in the illustrative B3 example, whose displayed sum equals 5/Q² rather than 5/Q, which the Statement and proof do not use.", "usd": 2.7803, "seconds": 355, "error": ""}
---
**Referee report — Statement 13a (result.md, lines 973–1019)**

**The statement in my words.** Let T be a finite set of primes, and let r mod m be a residue class all of whose members n ≥ 1 lie in the n-set of one family A1–B4 of Statement 4 with fixed letters. Suppose r ≡ 1 modulo m₂, the part of m prime to T. Then substituting n = 1 into the family's formulas gives positive e, f, w, t ∈ ℤ[1/T] with 5efwt = e + f + t, hence 5 = 1/(efw) + 1/(fwt) + 1/(ewt) with positive denominators in ℤ[1/T]. For T = ∅ no such class exists (Statement 7). The statement is not formalised in Lean and does not rest on it.

**Attempts to refute.**
- **Exhaustive small cases:** all seven families, all fixed-letter triples in {1..7}³, every class r mod m contained in the family's set, with m running over every divisor of the period P and over P·M for M ∈ {2,3,4,5,6,7,19,38} (m ≤ 20000). That is 200,833 classes. Against T ∈ {∅,{2},{3},{5},{7},{19},{2,3},{5,19},{2,5,7},{3,11},{2,3,5,7}} there were 125,171 (class, T) core pairs. In exact rational arithmetic I checked positivity, denominators supported on T, 5efwt = e+f+t, and the sum equal to 5: 0 failures.
- **Boundary cases:** m₂ = 1 works (A1 with (1,1,1), class 3 mod 5, T = {5}: w = 3/5, and 5 = 3·(5/3)). T = ∅ gives no core class, consistent with Statement 7. Non-minimal moduli (proper multiples of the period) are included above.
- **Hand example:** B3 (a,f,w) = (129,19,1), class 61 mod 95, T = {19}: e = 26/19, t = 3/19, and 5efwt = 390/19 = e+f+t.

**The proof, step by step.**
1. The non-fixed letters are polynomials g ∈ ℚ[X] that are integers at every n ≥ 1 of the class. This is the definition of a family class (12b / Statement 4) and holds.
2. h(y) = g(r+my) is an integer for all integers y ≥ y₁, hence integer-valued on ℤ and an integer combination of the C(y,i). This holds by Newton's forward differences at y₁. The inline phrase "integer at infinitely many terms of an arithmetic progression" is too weak as literally written (y/2 is a counterexample). The hypothesis actually available and used is "all y ≥ y₁", as the note after the proof says, so this is a clumsy sentence and not a gap.
3. For p ∉ T, y₀ = (1−r)/m is p-integral, because v_p(m) = v_p(m₂) ≤ v_p(r−1). Holds, including r = 1.
4. C(y₀,i) is p-integral, since ℤ is dense in ℤ_p, C(·,i) is continuous and ℤ_p is closed. Holds.
5. g(1) = h(y₀) is p-integral for every p ∉ T, so g(1) ∈ ℤ[1/T]. Holds, since r + m·y₀ = 1.
6. (A) and (B) hold at infinitely many n, so they are polynomial identities, and both read 5efwt = e+f+t at n = 1. Holds.
7. Positivity at n = 1: I checked each of the seven formulas (fixed letters and a are ≥ 1, and 5ewt − 1 ≥ 4). So efwt ≠ 0, the division is legitimate, and efw, fwt, ewt are positive elements of the ring.
8. For T = ∅ the three denominators would be positive integers and the sum at most 3 < 5. Holds.

Every step of the Statement's proof holds.

**Erratum in the Examples paragraph (outside the Statement and its proof).**
- The B3 line (line 1003) is wrong by a factor Q. The equation f(5wjj′ − Q²) = Q(j+j′) is correct, but dividing it out gives 1/(wjj′) + 1/(Qfwj′) + 1/(Qfwj) = 5/Q², not 5/Q.
- Counterexample to the line as printed: (a,f,w) = (4,1,19), class 91 mod 95, j = 1, j′ = 5, gives 1/95 + 1/1805 + 1/361 = 5/361. Likewise (129,19,1) gives 1/78 + 1/1083 + 1/9386 = 5/361.
- I checked all 44 B3 core triples with f < 400, w < 60, k ≤ 2: the sum is 5/Q² in every one and never 5/Q.
- So the sentence "for these three families every core class of level k yields a representation of 5/19ᵏ" is right for A1 and A2 (24 and 29 triples checked, all exact) but should read 5/19²ᵏ for B3.
- This matters for the paragraph already marked "not proved": for B3 the count to compare is that of 5/19²ᵏ (58 at k = 1 against 18 residues; 852 at k = 2 against 342), and an N^{2/3} bound gives 19^{4k/3} > 19ᵏ, so the suggested measure argument does not go through for B3 as stated.
- Nothing presented as proved elsewhere uses this line; line 968 cites only 5efwt = e+f+t.

**Other parts of the block, checked and correct.**
- The residue formulas (A1: 1 − 5efi/Q; A2: −e/t; B3: 1 − 5fwj/Q) hold on the triples above.
- The letter triple is recoverable from the solution in each case (for B3, a = jN − 1).
- Data: `search/reps.py 19 4` prints 13, 58, 367, 852. My independent brute force reproduces 13 and 58; I did not independently recount k = 3, 4. φ(19ᵏ) = 18, 342, 6498, 123462.

REASON: The Statement holds and every step of its proof checks (0 failures in 125,171 exact core-class tests); the only defect is in the illustrative B3 example, whose displayed sum equals 5/Q² rather than 5/Q, which the Statement and proof do not use.
VERDICT: pass
