{"id": "Statement 15b", "title": "Inversion of T-balls for four families; list mod 209", "rests_on_open": null, "verdict": "pass", "reason": "Every step of both proofs checks by hand, the adaptation of Statement 15 to several primes is sound, and independent enumerations from the definitions reproduce the 101 residues and all quoted classes with no counterexample.", "usd": 2.8284, "seconds": 356, "error": ""}
---
**Referee report — Statement 15b (result.md, lines 1421–1497)**

**The statement, in my words.** T is a finite set of primes. A family covers the ball (d, ρ) (d > 1 built from primes of T, ρ a unit mod d) if for some m₂ prime to T its set S contains every n ≥ 1 with n ≡ ρ (mod d), n ≡ 1 (mod m₂).
- (I) If a family of type A1, A2, B2 or B3 covers (d, ρ), or one of type A3, B1, B4 whose letter a is prime to T, then the family in the right column of the table of Statement 15 covers (d, ρ⁻¹).
- (II) For T = {11, 19}: the residues ρ mod 209 whose ball is covered by an A1, B2, A2 or B3 class whose modulus has T-part exactly 209 are exactly 101 of the 180 units. The set is inversion-closed, contains 86, 125, 163, 192, 102, 159, 135, 48 and not 97, 181.

The "Not proved" and "Experiment" paragraphs are labelled as such and claim no theorem. No Lean theorem is involved.

**Attempts to break it.**
1. (I) from the definitions: for every letter triple ≤ 9 (≤ 12 for {11, 19}) in all seven families and every divisor d₀ > 1 of the T-part of the period, I found the covered balls by testing membership over a full period. I then formed the table image, asserting e ∣ f+t, a ∣ 1+5f²w, a ∣ 1+5e²w, a ∣ e+f, and tested the inverse ball the same way.
   - T = {2,3}: 57 balls (28 with both primes in d); {3,7}: 81 (23); {2,5}: 417 (323); {2,3,7}: 142 (100); {11,19}: 38 (12).
   - No failure and no assertion violated. Balls whose d omits a prime of the period's T-part were included.
2. (II) re-enumerated with my own code, as far as possible from the definitions:
   - A1/B2: two smallest letters with product ≤ 125, largest ≤ 209(x+y), all permutations: 70 classes each, 30 residues each.
   - A2: min(e,t)·w ≤ 83, max(e,t) ≤ 17451: 91 classes, 37 residues.
   - B3: for 5wj < 418 a plain loop over f up to the divisor bound; for 5wj > 418 the j′-bound, with no early break: 157 classes, 91 residues.
   - Class sets are identical to those of `search/pure209.py` in every family; the union is 101 residues, inversion-closed, with the stated members and non-members.
   - A B3 search straight from the definition (all f·w ≤ 300000, a ≡ −1 mod m′, a ∣ 1+5f²w) finds the same 157 classes; the largest f·w among them is 214852.
3. Quoted examples, each tested from the definition on its ball: B4(264,1,19) → 97; A3(28699,133,10) → 181; A3(19,1,11) → 135; B2(1,19,55) → 48; B4(2354,3,19) → 192; A3(12419,57,18) → 102; B4(12419,57,18) → 159; B3(5139,418,514) → 86; B3(3219,77,874) → 125; B3(108099,517,190) → 163. All hold. The hand check at n = 1069121 gives e = 1, t = 86961.

**The proof of (I), step by step.**
- Normalisation: n″ ≡ n (mod P), n″ ≡ ρ (mod d), n″ ≡ 1 (mod m₂) is solvable exactly when n ≡ ρ (mod gcd(d, P_T)) and n ≡ 1 (mod gcd(P₂, m₂)), since gcd(P_T, m₂) = gcd(P₂, d) = 1. Periodicity then puts n in S.
- Among these n, some are prime to every prime of T (choose n ≡ 1 at T-primes not dividing d), hence prime to P.
- A1: S is the class −a mod 5ef. B2: pⁱ ‖ e and p ∤ n give pⁱ ∣ t+f, so S is −s⁻¹ mod 5ft and A1(f,t,e) is −s. A2: S is −e·t⁻¹ mod m. B3: a/gcd(a, 1+5f²w) divides both n and P, so it is 1 and S is −a mod 5fw. Each uses only n prime to P.
- A full class r₀ mod m containing the ball contains n and n + d·m₂, so m ∣ d·m₂, m_T ∣ d, m′ ∣ m₂, r₀ ≡ ρ (mod m_T), r₀ ≡ 1 (mod m′). The inverse class then contains the inverse ball with m₂′ = m′.
- A3, B4, B1 with a prime to T: a ∣ P₂, so n ≡ 1 (mod a). This gives a ∣ 1+5f²w; a ∣ 1+5e²w (after gcd(a, 5ew) = 1 and n² ≡ −5e²w mod a); a ∣ e+f. So S lies in B3(a,f,w), B3(a,e,w), A1(e,f,(e+f)/a), which cover the same ball; the images match the table rows.
- Every step holds.

**The proof of (II), step by step.**
- By (I) a covering class of these types is a full class r₀ mod m = 209·m′ with r₀ ≡ 1 (mod m′). B2 without e ∣ f+t and B3 without a ∣ 1+5f²w cover no ball.
- A1: 5eft·i = Q(e+f+t), hence xyi ≤ 3Q/5 and z = Q(x+y)/(5xyi − Q). Correct.
- B2: the classes are the inverses of the A1 classes with the same modulus. Correct.
- A2: (5ewt−1)g = Q(e+t), so y(5xwg − Q) = Qx + g and g(5xw − 1) ≤ 2Q. Correct (divide g(5xwy−1) ≤ 2Qy by y).
- B3: a = m′j−1, a′ = m′j′−1 give f(5wjj′ − Q²) = Q(j+j′); I expanded this and it is right.
  - For j ≤ j′ and 5wj > 2Q: j′(5wj − 2Q) ≤ Q² bounds everything.
  - 5wj = 418 is impossible.
  - For 5wj < 2Q: D = 5wjf − Q > 0 divides Q(5wj² + Q²); identity checked.
- The script follows these ranges and tests candidates against the class conditions. Both a and a′ are recorded, so taking j ≤ j′ loses nothing.
- Every step holds.

**Remarks, not gaps.**
- The script's case-I loop stops at the first j with j(5·wmin·j − 2Q) > Q². This is not monotone in general, but for Q = 209 it is safe: no stop for j ≤ 83 because 5j² < Q², and j(5j − 418) increases from j = 84. My run without the early stop agrees.
- The text says 5wj < 2Q where the script uses ≤; this is harmless.
- I did not rerun `search/inv2.py`; its counts (2028, 33, 92, 31) are presented as an experiment, not as proof.

REASON: Every step of both proofs checks by hand, the adaptation of Statement 15 to several primes is sound, and independent enumerations from the definitions reproduce the 101 residues and all quoted classes with no counterexample.
VERDICT: pass
