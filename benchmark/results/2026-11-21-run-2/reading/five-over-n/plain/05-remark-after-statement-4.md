{"id": "Remark (after Statement 4)", "title": "Exactly these seven families arise from one polynomial identity", "rests_on_open": null, "verdict": "false", "reason": "Step (iii) concludes \"Ic\" without showing X ≡ X₀ (mod c₀); when 4 | c₀ this fails, and 1361 mod 3040 (w = 19, h = 1, c₀ = 64, X = 32q + 15) comes from one polynomial identity but lies in no single class of the seven families.", "usd": 3.1233, "seconds": 515, "error": ""}
---
**Referee report: Remark after Statement 4 ("why exactly these seven"), `result.md` lines 185–205**

**The statement in my words.** Let n = Mq + r, and let the parameters of Statement 1 (w, Y, Z, h, k) or Statement 2 (w, X, Y, h, k) be polynomials in q with positive leading coefficients satisfying the two equations identically. The Remark claims the identity is then of type IIa, IIb, IIc, Ia, Ib, Ic or Id. It concludes that a search over the seven families of Statement 4 is exhaustive for residue classes obtainable from one such polynomial identity.

**Attempts to break it.**
- I wrote an enumerator of every class of Statement 4 whose modulus divides a given M; this is a finite list for all seven families. A class r mod M lies inside a family class c mod m only if m divides M and r ≡ c mod m, so this decides containment.
- Sanity checks: it reproduces 11 mod 15 (IIa), 36 mod 65 (Ib) and 361 mod 690 (Ic) from the class table, and finds nothing for 1 mod 60 or 1 mod 690, as Statement 6 requires.
- The target was case (iii). The identity only forces c₀ | 1 + 5wX(q)² for every q. Family Ic of Statement 4 demands X ≡ X₀ (mod c). When 4 | c₀ the roots of 5wX² ≡ −1 (mod c₀) are periodic modulo c₀/2, so X = (c₀/2)q + β is allowed.
- Counterexample: w = 19, h = 1, c₀ = 64, X = 32q + 15, k = 1520q² + 1425q + 334, Y = k − X = 1520q² + 1393q + 319, n = 3040q + 1361.
  - All parameters have non-negative integer coefficients.
  - 64k = 1 + 95X², X + Y = hk, nk + 1 = 5wXY and 5xyz = n(xy + yz + zx) hold exactly for q = 0..199. They are polynomial identities of degree at most 3 (the last of degree at most 10 with n ≠ 0), so this many points proves them.
  - So the class 1361 mod 3040 is obtained from one polynomial identity of the shape of Statement 2 (1361 is prime; 3040 = 2⁵·5·19).
- The enumerator finds no class of any of the seven families with modulus dividing 3040 that contains 1361. Family Ic with (w, h, c) = (19, 1, 64) gives only the classes 1361, 1551, 4401, 4591 mod 6080; the identity's class is the union of 1361 and 4401 mod 6080.
- Wider search over such "half-modulus" classes:
  - First run (w ≤ 79, β ≤ 7, h ≤ 9, M ≤ 40000): 1486 classes tested, 4 not inside any single family class, all with even n (906 mod 4180, 2806 mod 12540, 2086 mod 13760, 3526 mod 11220).
  - Second run (odd h, gcd(r, M) = 1, c₀ ≡ 4 mod 5, w ≤ 399, M ≤ 60000): 985 tested, 25 not contained, among them 1361 mod 3040, 5351 mod 9130 and 6131 mod 27170.
  - For c₀ = 4 with odd h the class always falls into the Ib class −4 mod 5wh, so genuine failures need c₀ = 4c₁ with c₁ > 1.

**The proof, step by step.**
- *Type II.* The degree equations a + b + e = max(1, d) and c + d = max(b, e) are right; positive leading coefficients rule out cancellation. For d ≥ 2: a = c = 0, one of Y, Z is constant, and n would have degree e = d ≥ 2 because 5wYh ≥ 5 ≠ 1. This uses that constant parameters are positive integers, which is implicit and fine. So d ≤ 1, exactly one of w, Y, Z is linear, and the three sub-cases give n ≡ −k (mod 5YZ), n ≡ −k − 5wY² (mod 5wYk) and n ≡ −5wY² (mod 5wYh − 1). Every step holds.
- *Type I, set-up.* 1 + d = a + b + e, e = c + d (taking b ≤ e), a + b + c = 1, and identity (7) k(5wXh − n) = 1 + 5wX² are all correct.
- *(i) holds.* The right side of (7) is a non-zero constant, so k and d₀ = 5wXh − n are positive integer constants: Ib.
- *(ii) holds.* The right side is linear. If k is constant, Y is constant: Ia. If k is linear, 5wXh − n = c₀; with w = αq + β, c₀ | 1 + 5βX² and c₀ | 5αX², and gcd(c₀, 5X) = 1 gives c₀ | α, so w ≡ w₀ (mod c₀): Id. The Remark omits this line, but it is two lines.
- *(iii) is the first step that fails.* The degree part is right: 1 + 5wX² has no real root, so k is quadratic and 5wXh − n = c₀ is constant. The conclusion ": Ic" does not follow. With X = αq + β one gets c₀ | α only for the odd part of c₀. If 2ʲ ‖ c₀ with j ≥ 2, only 2ʲ⁻¹ | α is forced when k has integer coefficients, and less if k is merely integer-valued (e.g. c₀ = 8, w ≡ 3 mod 8, X = 2q + 1).
- So the class is in general a union of two Ic classes of twice the modulus (up to four classes of four times the modulus for integer-valued k), not a class of Statement 4.

**Consequence.** The shape classification (the degree patterns, hence "seven shapes") is correct. The final sentence about residue classes is not: 1361 mod 3040 is obtainable from one polynomial identity and is neither a class of the seven families nor inside one. A search over family classes with modulus dividing some L would miss it whenever 3040 | L but 6080 ∤ L.

**Repair.** Either define Ic by "X ≡ X₀ modulo any c′ such that c | 1 + 5wX² on the whole progression", or state "…or a union of at most two (four) Ic classes of modulus 2M (4M)". Pointwise coverage survives: every n reached by such an identity lies in some Ic class. What changes is only anything that bounds the 2-part of the modulus.

REASON: Step (iii) concludes "Ic" without showing X ≡ X₀ (mod c₀); when 4 | c₀ this fails, and 1361 mod 3040 (w = 19, h = 1, c₀ = 64, X = 32q + 15) comes from one polynomial identity but lies in no single class of the seven families.
VERDICT: false
