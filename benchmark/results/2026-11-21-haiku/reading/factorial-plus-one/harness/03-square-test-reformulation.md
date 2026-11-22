{"id": "square-test-reformulation", "title": "Square test for n!+1 as a pronic condition", "rests_on_open": false, "verdict": "pass", "reason": "Both directions are the exact identity (2a+1)² = 4a(a+1)+1 plus the parity of n!+1 for n ≥ 2, with n = 1 handled separately and correctly; every step checks, and exact computation for n ≤ 399 agrees.", "usd": 0.3813, "seconds": 21, "error": ""}
---
**Referee report: `square-test-reformulation` ("Square test for n!+1 as a pronic condition")**

**Statement in my words.** For every integer n ≥ 1: n!+1 is a perfect square (of some integer m) if and only if there is an integer a with n! = 4a(a+1). It makes no claim about which n satisfy either side. It cites no other statement and does not rest on Lean (there is no `lean/` folder in this checkout, and none is needed).

**Attempts to break it.**
- Exact computation for n = 1..399: for each n I tested P (n!+1 is a square, via integer square root) and Q (the quadratic 4a²+4a−n! = 0 has an integer root, i.e. 1+n! = s² with s odd). They agree for every n. Both hold exactly at n = 4, 5, 7, with a = 2, 5, 35 (4·2·3 = 24, 4·5·6 = 120, 4·35·36 = 5040), and both fail elsewhere in the range.
- Boundary n = 1: P fails since 2 is not a square. Q fails since 4a(a+1) = 1 is impossible (left side divisible by 4, indeed by 8). This is the only case where n!+1 is even, so the only place the parity argument could have gone wrong; it is treated separately and correctly.
- n = 2, 3: n!+1 = 3, 7 are not squares; 4a(a+1) = 2 or 6 is impossible mod 4. Consistent.
- Quantifier on a: "some integer a" allows negative a. This is harmless: a ↦ −1−a preserves a(a+1), and the Q ⇒ P direction is a polynomial identity valid for every integer a. a = 0 or −1 would give n! = 0, which never occurs.
- Quantifier on m: "square of an integer" allows m < 0; the proof reduces to m ≥ 0 via |m|, though that reduction is not even needed.

**The proof, step by step.**
1. Case n = 1. P(1) is false because 2 is not a square. Q(1) is false because a(a+1) is even, so 8 | 4a(a+1), while 8 ∤ 1. Both sides false, so the equivalence holds.
2. Case n ≥ 2. n! contains the factor 2, so n!+1 is odd.
3. P ⇒ Q. If m² = n!+1 is odd then m is odd (an even m gives an even square). So m = 2a+1 with a an integer, and n! = m²−1 = (2a+1)²−1 = 4a²+4a = 4a(a+1). I verified the algebra. The parenthetical "a ≥ 0" follows from m ≥ 0 and m odd, and is not used.
4. Q ⇒ P. If n! = 4a(a+1) then n!+1 = 4a²+4a+1 = (2a+1)², the square of an integer. This direction needs no parity and no case split; it holds for n = 1 too, vacuously.
5. The two cases cover all positive integers n, so the conclusion matches the statement's quantifier exactly.

Every step is a one-line check that I could justify myself. There is no "clearly" or "similarly", no cited statement, and no reliance on computation. The scope of the proof (all n ≥ 1, all integers a and m) matches the statement as written.

**Remarks, not gaps.**
- The n = 1 case split is slightly more than needed: the Q ⇒ P identity is unconditional, and for P ⇒ Q at n = 1 the hypothesis P(1) is simply false.
- The Notes speak of "n!/4 written as a product of two consecutive integers", which presupposes 4 | n! (n ≥ 4). That is commentary outside the statement, and for n ≤ 3 Q is false anyway.

REASON: Both directions are the exact identity (2a+1)² = 4a(a+1)+1 plus the parity of n!+1 for n ≥ 2, with n = 1 handled separately and correctly; every step checks, and exact computation for n ≤ 399 agrees.
VERDICT: pass
