{"id": "Statement 11a", "title": "Reformulation as a covering system of j-classes", "rests_on_open": null, "verdict": "pass", "reason": "The claim is the standard solution of a linear congruence (gcd(L/g, m/g) = 1) plus a correct application of Statement 10 with Q = lcm of the moduli; every step checks and no counterexample turned up in 200,000 random cases or on the real Statement 10 data.", "usd": 1.4679, "seconds": 165, "error": ""}
---
**Referee report: Statement 11a (reformulation as a covering system of j-classes), `result.md` lines 534–544**

**The statement in my words.** Fix a class n₀ mod L with gcd(n₀, L) = 1 and write n = n₀ + L·j. Let r mod m be a residue class whose positive members all lie in the n-set of one family of Statement 4, and put g = gcd(m, L), m′ = m/g.
- (i) If g ∤ r − n₀, the classes r mod m and n₀ mod L are disjoint.
- (ii) If g ∣ r − n₀, then n₀ + L·j ≡ r (mod m) holds exactly for j ≡ j₀ (mod m′), with j₀ = ((r − n₀)/g)·(L/g)⁻¹ mod m′.
- (iii) For a prime p ∤ L, the j with p ∣ n₀ + L·j form one class mod p.
- (iv) If finitely many such j-classes cover ℤ, and the primes used are solvable, then every n ≥ 2 with n ≡ n₀ (mod L) is solvable.

The statement does not rest on Lean; it is a paper argument citing Statements 4 and 10.

**Attempts to break it.**
- Random brute force on (i) and (ii): 200,000 tuples with L ≤ 60, m ≤ 90, n₀ ∈ [−50, 200], r ∈ [−100, 300], comparing the solution set of n₀ + L·j ≡ r (mod m) over j ∈ [−2m−5, 2m+5] with the predicted class. This included m ∣ L (m′ = 1), g = 1, L = 1, m = 1, negative r and r < n₀. In 147,123 meeting cases and 52,877 non-meeting cases there were 0 mismatches, and gcd(L/g, m′) = 1 held every time.
- Brute force on (iii): p ∈ {2, 3, 5, 7, 11, 13, 101}, all L < 80 with p ∤ L, n₀ < 40. Always exactly one class mod p.
- Real data for (ii) and (iv): L = 121687020, n₀ = 17821441, the five leaves of the Statement 10 table.

  | family class | g | m′ | j₀ |
  |---|---|---|---|
  | 91 mod 225 | 45 | 5 | 0 |
  | 211 mod 350 | 70 | 5 | 1 |
  | 581 mod 950 | 190 | 5 | 2 |
  | 20476 mod 36225 | 7245 | 5 | 3 |
  | 771 mod 3325 (B2 with (2,133,5), i.e. 69n ≡ −1) | 665 | 5 | 4 |

  Each j₀ agrees with direct enumeration, and together they cover j mod 5, matching the table. For 300 values of j in each class I built x, y, z from the family formulas and checked 5/n = 1/x + 1/y + 1/z in exact rationals: all 1,500 hold.
- Non-meeting case on real data: for n₀ = 56248921 the classes 581 mod 950 and 771 mod 3325 fail g ∣ r − n₀ and indeed never meet the class; the other three give j₀ = 1, 2, 4.
- Boundary n = 1: if n₀ ≡ 1 (mod L), the j with n₀ + L·j = 1 cannot be covered. A family class through 1 contradicts Statement 7, and no prime divides 1. So the hypothesis of (iv) is never met and (iv) is vacuously true, as the text says after the proof.

**The proof, step by step.**
1. n₀ + L·j ≡ r (mod m) ⇔ L·j ≡ r − n₀ (mod m). Trivial.
2. "Solvable iff g ∣ r − n₀." This is the standard linear-congruence criterion: necessity because g divides L·j and m, sufficiency by Bézout. It gives (i).
3. Dividing by g gives (L/g)·j ≡ (r − n₀)/g (mod m′), and gcd(L/g, m/g) = gcd(L, m)/g = 1, so L/g is invertible mod m′. This gives (ii) with the stated j₀.
4. (iii) is not argued separately ("likewise"), but it is the case m = p, r = 0, g = 1 of steps 1–3.
5. (iv), "the rest is Statement 10". Let N be the lcm of the moduli m′ and p used, and take Q = N in Statement 10. For 0 ≤ j < N, j lies in some class of the system, and since that class's modulus divides N, the whole class n₀ + L·j mod L·N has all its j in the same j-class. So it lies either in r mod m, hence in one family's n-set, or in the multiples of a solvable prime p. This is exactly the hypothesis of Statement 10, which yields the conclusion. A direct argument also works: n ≥ 2 gives an integer j, which lies in some class, so n is in a family class (Statement 4, n ≥ 1) or is a multiple of a solvable p.

Every step holds.

**Minor remarks, none of them a gap.**
- The text writes "j ≥ 0" but covers "all integers j". This is harmless: a finite system covers ℤ iff it covers j ≥ 0, and (ii) holds for all integers j.
- The hypothesis gcd(n₀, L) = 1 is not used in the proof. It only explains why primes p ∣ L need not be considered.
- "Residue class contained in the set of n" must be read as "its members n ≥ 1", since the family sets consist of n ≥ 1. Statement 7 uses the same convention.
- The sentence after ∎ ("the question … is exactly …") is commentary outside the statement. Its converse is true for trees with family leaves: a leaf class mod L·Q′ has g = L and m′ = Q′, so the leaves themselves form a covering system. For leaves that are "multiples of a solvable number s" with s composite, one would have to allow solvable integers s coprime to L in place of primes. This does not affect 11a.

REASON: The claim is the standard solution of a linear congruence (gcd(L/g, m/g) = 1) plus a correct application of Statement 10 with Q = lcm of the moduli; every step checks and no counterexample turned up in 200,000 random cases or on the real Statement 10 data.
VERDICT: pass
