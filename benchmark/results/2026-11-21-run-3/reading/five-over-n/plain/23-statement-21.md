{"id": "Statement 21", "title": "Polynomial solutions reduce to integer families on odd n", "rests_on_open": null, "verdict": "pass", "reason": "Every step of (a), (b) and the 6 mod 35 example was verified by hand, given Statements 9, 10, 11 and 14, and independent computations (682 and 379 cases, plus the folder's 1831 classes) found no violation.", "usd": 1.5299, "seconds": 168, "error": ""}
---
**Referee report — Statement 21 (`result.md`, line 688)**

**The statement in my words.** The seven congruence families with fixed positive integer parameters each define an "integer family set" F, a union of residue classes modulo the nominal modulus m_F.
- (a) If gcd(r, M) = 1 and the class r mod M has a polynomial solution (x, y, z ∈ ℚ[t], positive integer values for t ≥ t₀), then one F contains every odd n ≡ r (mod M). For families II3, I1, I2 it contains every n in the class. For I-bck and I-cdk, k is prime to 5bc resp. 5cd.
- (b) For even L and gcd(ρ, L) = 1: ρ mod L lies in a class r mod M, M | L, with a polynomial solution if and only if some F contains a whole class ρ mod g with g | L. Then m_F | g for six families, and for I-cdk g is a multiple of 5cd·(k/2ʲ)·2^μ, with μ = 0, 1, 1, 1 for j = 0..3 and μ = j − 1 for j ≥ 4.
- Side claim: the restriction to odd n is necessary; 6 mod 35 has a polynomial solution but lies in no F.

**Attempts to break it.**
- Own test of (a) for I-cdk with non-reduced parameters: c ≤ 4, d ≤ 9, k ≤ 24, integrality of the rational formulas over the full period 10c²dk, all M ≤ 300 dividing it. 682 coprime classes lay in the integrality set; on every odd n of every one the hypothesis of I-cdk(c', d', k) holds. 0 violations.
- Own test of (b) for I-cdk: c, d ≤ 4, k ≤ 129, gcd(k, 5cd) = 1, 379 non-empty sets. Every g | 5cdk for which F contains a full class mod g is a multiple of the predicted number, and that number is itself attained in all 379 cases. 0 violations.
- `py/check21.py 600 60 3`: 1831 classes over the seven families, 0 violations on odd n. Even n fall outside F only in families 1, 3, 5, 7 (128, 83, 82, 82 classes), as claimed.
- `py/check_6mod35.py`: OK; no parameter set up to 60 (third up to 240) has 6, 41, 76 in its set.
- Boundary cases: M = 1 is vacuous by 14(c); M odd (P contains even n) is handled by the Chinese remainder remark; p = 2 ∤ M is exactly where the "odd n" restriction enters; empty F cannot contain a class.

**The proof, step by step.**
- (F1)–(F3): F1 is 14(b). F2 uses the proof of Statement 14, not just its statement: the parameters at t ∈ T₁ are the integers of Statement 10, where a, b are y'/g, z'/g with g the gcd, so coprime. I read that proof and this holds; constant parameters and k = 5bcd − n are therefore integers.
- Lemma 5, Lemma S and the reduction d = d'g², b' = bg: each verified in two lines; v_p(b'd') = ⌈v_p(b²d)/2⌉ because v_p(d') ∈ {0, 1}.
- Family 1: the formulas for x, y, z are right; ab | nx from gcd(c, ab) = 1; for p ∤ M, n ≡ ±1 forces pʲ = 2 and e odd, so x is even for odd n. Holds.
- Family 2: cn + b = c(n + 5b²d) − bm. Holds for all n ∈ P.
- Family 3: z = n(n+f)/(5e), y = n(n+e)(n+f)/(25b²de), x = eC − b²d and y = nxC/(b²d) all recomputed. p | 2M via n ≡ 1, 2 (mod p); p ∤ e via n = 5x − e; Lemma S applies with U = x, V = C, E = e. Holds.
- Family 4: 5 | M from n ≡ 1, 2 (mod 5); gcd(c, ab) = 1 gives 5ab | ne + 1 on all of P. Holds.
- Family 5: gcd(b, c) = 1 from a = ce − b and gcd(a, b) = 1 on T₁. Sub-steps (i)–(iii) checked, including p ∤ 5bc for p | k and the p = 2 parities. Holds.
- Family 6: U = (en+1)/5 is an integer because 5 ∤ n (implicit in the text); eV = U + b²d; Lemma S. Holds on all of P.
- Family 7: y = (c²d + nV)/k and x = ynV/(c²d) recomputed. gcd(k, cd) = 1; an n ≢ 0, −k (mod p) exists for odd p ∤ M; Lemma S with E = n. Finally k and c'd' are coprime and both divide c²d + nV, so k | c' + b'n. Holds.
- (b) "if": the Section 2 solutions are fixed polynomials in n, so the class ρ mod g has a polynomial solution. "Only if": g = lcm(M, 2) divides L, and every n ≡ ρ (mod g) is odd.
- (b) moduli: one linear congruence with invertible coefficient gives m_F | g. For I-cdk, pʲ | g(2n + g) and g(2n + 3g) gives pʲ | g for odd p. For p = 2, v₂ = μ + 1 + v₂(n + g/2); μ ≥ 2 forces μ ≥ j − 1, and μ = 1 forces j ≤ 3. Pairwise coprimality of the three factors holds.
- 6 mod 35: the identity 70/(n(n+14)) + 5/(n+14) = 5/n and integrality are verified. All seven exclusions rechecked by hand, including the divisor lists of 6, 36, 246 and 245, and gcd(41² − 6², 76² − 41²) = gcd(1645, 4095) = 35.

Every step holds. Remarks that are not gaps:
- "gcd(b, e) = 1" in Family 3 is unused.
- Statement 14 needs r ≥ 1, which is a harmless choice of representative.
- The result inherits Dirichlet's theorem through Statement 14; that is cited, not proved here, and belongs to that statement's referee.
- The paragraph "In words …" also asserts that `py/step.py` and `py/step16.py` enumerate everything; that is about the scripts and is not part of (a) or (b). I did not referee it.

REASON: Every step of (a), (b) and the 6 mod 35 example was verified by hand, given Statements 9, 10, 11 and 14, and independent computations (682 and 379 cases, plus the folder's 1831 classes) found no violation.
VERDICT: pass
