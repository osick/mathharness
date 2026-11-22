{"id": "four-families", "title": "Four linear families of solutions", "rests_on_open": false, "verdict": "pass", "reason": "Each of the four triples satisfies 5xyz = n(yz+xz+xy) by an explicit identity in the ideal of the hypotheses, positivity follows from the listed positivity, the Lean lemmas state exactly these hypotheses, and exhaustive small-case checks found no failure.", "usd": 1.1407, "seconds": 104, "error": ""}
---
# Referee report: `blueprint/four-families.md` ("Four linear families of solutions")

**The statement, in my words.** For a positive integer n and natural-number parameters, each of four certificates gives an explicit triple (x, y, z) of positive integers with 5xyz = n(yz + xz + xy), so n is solvable in the sense of [[solvable]].
- (A) a, b, c, d > 0, a + b = ck, n + k = 5abd: triple (abd, acdn, bcdn).
- (C) a, b, c, d > 0, a + b = ck, nk + 1 = 5abd: triple (abdn, acd, bcd).
- (B) w, s > 0, w = e₁f₁ = e₂f₂, e₁ + ne₂ + s = 5ws: triple (nw, snf₁, sf₂).
- (D) x, s > 0, 5x = n + m, x = e₁f₁ = e₂f₂, e₁ + ne₂ = ms: triple (x, snf₁, sf₂).

**Lean read-back** (`lean/FiveOverN/Families.lean`, lines 19–59).
- `familyA`, `familyC`, `familyB`, `familyD` carry exactly the hypotheses above, all variables in `Nat`, plus `0 < n`.
- The positivity they ask for is exactly what the statement lists: a, b, c, d in A and C; w, s in B; x, s in D.
- The conclusion is `Solvable n`, with the same witness triples as the blueprint.
- The file has no `sorry`, `axiom`, `native_decide`, notation or attribute tricks; only additions and products appear, so truncated subtraction plays no role.
- The Lean conclusion is existential only. The displayed fraction identities for the specific triples rest on the written proof, which I checked separately below.
- None of the four is vacuous: A (a=b=c=d=1, k=2) gives n=3; C (same, k=2) gives n=2; B (all 1) gives n=3; D (x=1, n=2, m=3, s=1) gives n=2.

**Attempts to refute.**
1. Exhaustive small-parameter enumeration with exact `Fraction` arithmetic. Each instance was tested for positivity of x, y, z, the cleared equation, and 5/n = 1/x + 1/y + 1/z.
   - A: a, b, c ≤ 8, d ≤ 4, k from 0 to 19 — 696 instances.
   - C: same box — 208 instances.
   - B: e₁, f₁, e₂, f₂ from 0 to 8 (zeros included), s ≤ 39 — 2161 instances.
   - D: same e, f box, every n from 1 to 5x, s ≤ 199 — 824 instances.
   - Failures: 0.
2. Sanity check against a known non-solvable number: n = 1 (and n = 0) never arises from any certificate in those ranges, as it must not, since 1 is not solvable.
3. Degenerate values of the unconstrained letters.
   - k = 0 in A or C forces a + b = 0, impossible.
   - e_i = 0 or f_i = 0 in B or D forces w = 0 or x = 0, excluded.
   - m = 0 in D forces e₁ = 0, hence x = 0, excluded.
   - So no hypothesis is missing; these sub-cases are merely empty.
4. Ideal membership. I wrote the defect n(yz + xz + xy) − 5xyz explicitly as a combination of the hypotheses and tested each identity at 20000 random integer points in [−10⁹, 10⁹]: 0 nonzero defects.
   - A: abcd²n²·[(a+b−ck) + c(n+k−5abd)]
   - C: abcd²n·[n(a+b−ck) + c(nk+1−5abd)]
   - B: n²s·[f₂(w−e₁f₁) + nf₁(w−e₂f₂) + f₁f₂(s+e₁+ne₂−5ws)]
   - D: ns·[f₂(x−e₁f₁) + nf₁(x−e₂f₂) + f₁f₂((e₁+ne₂−ms) + s(n+m−5x))]

**The proof, step by step.**
- Positivity. In A and C the entries are products of the positive a, b, c, d, n. In B and D, e₁f₁ = e₂f₂ equals w (resp. x) > 0, so f₁, f₂ > 0, and then snf₁ and sf₂ are positive; x = nw (resp. x) is positive. Holds.
- (A) yz = abc²d²n², xz = ab²cd²n, xy = a²bcd²n; the sum is abcd²n(cn + a + b) = abc²d²n(n + k) = 5a²b²c²d³n. Multiplying by n gives 5a²b²c²d³n² = 5·abd·acdn·bcdn. Holds.
- (C) yz = abc²d², xz = ab²cd²n, xy = a²bcd²n; the sum is abcd²(c + (a+b)n) = abc²d²(1 + kn) = 5a²b²c²d³. Multiplying by n gives 5·abdn·acd·bcd. Holds.
- (B) yz = s²nf₁f₂, xz = ne₁f₁·sf₂, xy = ne₂f₂·snf₁; the sum is snf₁f₂(s + e₁ + ne₂) = 5ws²nf₁f₂. Multiplying by n gives 5·nw·snf₁·sf₂. Holds.
- (D) yz = s²nf₁f₂, xz = e₁f₁·sf₂, xy = e₂f₂·snf₁; the sum is sf₁f₂(sn + e₁ + ne₂) = s²f₁f₂(n + m) = 5xs²f₁f₂. Multiplying by n gives 5·x·snf₁·sf₂. Holds.
- Passage to fractions. For n ≥ 1 and x, y, z > 0 the cleared equation and 5/n = 1/x + 1/y + 1/z differ by the positive factor nxyz, as [[solvable]] states. So each displayed fraction identity follows. I also checked them directly: for example in B, multiplying the right side by nws gives s + e₁ + ne₂ = 5ws.

Every step holds and the scope matches: all n ≥ 1 and all natural parameters satisfying the stated hypotheses, with nothing enumerated standing in for a general claim.

**Remarks that do not affect the verdict.**
- The front matter lists the Lean lemmas in the order A, C, B, D; immaterial.
- The "Notes" section is outside the statement. Its residue-class reformulations, read through, are consistent with the lemma, and the "every solution for prime n has one of these shapes" remark is explicitly flagged as unproved and unused.
- I did not rebuild the Lean project; that it builds is taken as given, as permitted.

REASON: Each of the four triples satisfies 5xyz = n(yz+xz+xy) by an explicit identity in the ideal of the hypotheses, positivity follows from the listed positivity, the Lean lemmas state exactly these hypotheses, and exhaustive small-case checks found no failure.
VERDICT: pass
