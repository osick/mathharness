{"id": "Statement 11", "title": "Anchored classes yield solutions of 5/P^e; finitely many per base", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the proof (rational identities at n = 1, denominator count via integer polynomials at q₀ = −b/P, finiteness of solutions of 5/P^e and of the constants per triple) checks by hand, and exhaustive exact tests (267,018 anchored pairs; complete lists for twelve values of P) found no counterexample.", "usd": 3.0142, "seconds": 347, "error": ""}
---
**Referee report — Statement 11 (`result.md`, line 482)**

**The statement in my words.** Take a residue class c mod M from one of the seven families of Statement 4, with its family constants. Suppose M = P·M′ with gcd(P, M′) = 1 and c ≡ 1 (mod M′). Substitute n = 1 into the family's formulas for the non-constant parameters, and let (x, y, z) be the three denominators of the Statement 1 or 2 identity at n = 1. Then:
- **(a)** all parameters are positive rationals and 1/x + 1/y + 1/z = 5;
- **(b)** P^e·x, P^e·y, P^e·z are positive integers, with e = 1 for IIa, Ia, IIc, e = 2 for IIb, Ib, Id, and e = 3 for Ic, so they solve 5/P^e = 1/x′ + 1/y′ + 1/z′;
- **(c)** for each fixed P ≥ 2 only finitely many such classes exist, with no restriction on P (prime power, composite, divisible by 5).

**Attempts to break it** (my own code, exact rational arithmetic, independent of `work/spec1.py`).
1. **(a) and (b), all moduli ≤ 4000.** I enumerated all 168,900 (family, constants) classes directly from the definitions in Statement 4. For each class I tried every divisor P of M with c ≡ 1 (mod M/P), not only the S-part as the authors' script does, and including the boundary case P = M, M′ = 1.
   - 267,018 pairs with gcd(P, M/P) = 1: 0 violations of positivity, of the sum being 5, or of the stated e.
   - 91,550 further pairs with gcd(P, M/P) > 1: also 0 violations, so the coprimality hypothesis is harmless but not needed for (b).
   - No class contained 1, consistent with Statement 6.
   - The exponents are upper bounds, not sharp: in this range Ic never needed more than e = 2 and Id never more than e = 1. The statement only claims integrality, so this is not a defect.
2. **(c), by running the proof as an algorithm.** For each P I listed all solutions of 5/P, 5/P², 5/P³, derived the constants exactly as the proof prescribes, kept the classes that really are anchored at level P, and compared with brute force.

   | P | classes in complete list | largest modulus | brute-force bound | brute-force count | mismatches |
   |---|---|---|---|---|---|
   | 2 | 0 | – | 3000 | 0 | 0 |
   | 3 | 12 | 1140 | 3000 | 12 | 0 |
   | 4 | 11 | 420 | 3000 | 11 | 0 |
   | 5 | 104 | 1435 | 3000 | 104 | 0 |
   | 6 | 0 | – | 3000 | 0 | 0 |
   | 7 | 58 | 211,365 | 3000 | 42 | 0 |
   | 9 | 54 | 14,490 | 12000 | 53 | 0 |
   | 10 | 47 | 210 | 12000 | 47 | 0 |
   | 11 | 42 | 64,185 | 12000 | 38 | 0 |
   | 12 | 19 | 90,420 | 12000 | 16 | 0 |
   | 15 | 211 | 1,523,505 | 12000 | 191 | 0 |
   | 23 | 160 | 697,804,245 | 12000 | 95 | 0 |

   In every row, every brute-force class is in the list and every list class under the bound is found by brute force. For P = 23 the largest modulus equals the 697,804,245 reported after Statement 10, which was obtained there by a different method. The rows cover prime, prime-power, multi-prime and 5-divisible P.

**The proof, step by step.**
- **Table of formulas.** It matches Statement 4 family by family; the modulus of IIc is 5wYh − 1 ≥ 4.
- **"Identities in n".** I re-derived each one:
  - IIb: 5wYZ = 5wYk·h − 5wY² = n + k.
  - IIc: 5wYZ = (M+1)k − 5wY² = n + k.
  - Ib: 5wXY = (n+d)k − (dk − 1) = nk + 1.
  - Ic, Id: nk + 1 = 5whXk − c₀k + 1 = 5wX(hk − X).
  - IIa, Ia hold by the definition of w.
  
  These hold for every rational n. The proofs of Statements 1 and 2 are two-line manipulations of fractions, valid for non-zero rationals.
- **(a).** At n = 1 the directly defined parameter is positive in each family, and the other one is positive because 5wYZ = 1 + k > 0 or 5wXY = k + 1 > 0. So nothing is zero and the identity gives the sum 5. The anchoring hypothesis is not used here.
- **(b).** With n = Mq + c the parameters are integer-coefficient polynomials in q. I checked each constant term, for example X₁ = (c + c₀)/(5wh) ≡ X₀ (mod c₀) in Ic and (ck+1)/M in Ia. The degrees are 1, except k and Y in Ic, which are 2. The point n = 1 is q₀ = −b/P with b = (c−1)/M′ an integer, which is exactly where c ≡ 1 (mod M′) enters. A degree-d integer polynomial at q₀ lies in P^(−d)ℤ. Multiplying the factors of x, y, z gives the stated exponents; the worst case is z = w·X·Y in Ic, with 1 + 2 = 3. Positivity comes from (a).
- **(c).**
  - The bound x′ ≤ 3T/5, y′ ≤ 2T·x′, z′ determined, is correct, so finitely many triples occur.
  - IIa, IIb: k = 5x − 1 is fixed; P·w (resp. P·Z) = P(1+k)/(5YZ) (resp. /(5wY)) is a positive integer by (b), which bounds the constants.
  - IIc: whY = y is a fixed integer.
  - Ia, Ib: k = 5z − 1 is fixed, the same divisibility bounds X, Y (resp. w, X), and h (resp. d) follows.
  - Ic, Id: x = (1 + c₀)/5 fixes c₀; P·X (resp. P·w) being an integer bounds w, h (resp. X, h); there are at most c₀ roots X₀, and w₀ is determined.
  
  Each of the seven families therefore contributes finitely many constant tuples, hence finitely many classes. No property of P is used, so the scope "every P ≥ 2" is covered.

Every step holds; I found no gap.

**Minor remarks (not gaps).**
- The letter c denotes both the residue and, in Statement 4's Ic/Id, a constant; the proof renames the latter c₀.
- For Ia a "class" exists only when gcd(k, 5XY) = 1, which the statement presupposes.
- gcd(P, M′) = 1 is never used.
- (c) is proved for (family, constants) tuples, which is stronger than for classes as sets.
- "P ≥ 2" rests on Statement 6, which is cited.

REASON: Every step of the proof (rational identities at n = 1, denominator count via integer polynomials at q₀ = −b/P, finiteness of solutions of 5/P^e and of the constants per triple) checks by hand, and exhaustive exact tests (267,018 anchored pairs; complete lists for twelve values of P) found no counterexample.
VERDICT: pass
