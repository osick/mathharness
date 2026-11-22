{"id": "Statement 4", "title": "Seven one-parameter families of solvable residue classes", "rests_on_open": null, "verdict": "pass", "reason": "Each of the seven substitutions yields positive integers satisfying both hypotheses of Statement 1 or 2 by a short exact identity, verified by hand and by about 163,000 exact instances with no failure, and n = 1 never lies in a stated set.", "usd": 1.4502, "seconds": 143, "error": ""}
---
**Referee report — Statement 4 (seven families of solvable residue classes), `result.md` l. 152–178**

**The statement in my words.** For seven parameter shapes, every positive integer n in a stated congruence set has 5/n = 1/x + 1/y + 1/z with positive integers. All parameters are integers ≥ 1 (X₀, w₀ are arbitrary integers).
- IIa: Y+Z = hk; n ≡ −k (mod 5YZ).
- IIb: n ≡ −k − 5wY² (mod 5wYk).
- IIc: n ≡ −5wY² (mod 5wYh − 1).
- Ia: X+Y = hk; nk ≡ −1 (mod 5XY).
- Ib: dk = 1 + 5wX²; n ≡ −d (mod 5wX).
- Ic: c | 1 + 5wX₀²; n ≡ 5whX₀ − c (mod 5whc).
- Id: c | 1 + 5w₀X²; n ≡ 5w₀Xh − c (mod 5Xhc).

The proof substitutes explicit parameters into Statement 1 (type II) or Statement 2 (type I), which I take as given. It is a paper proof; the write-up says so.

**Read-back of what it cites.** Statements 1 and 2 require n, w, Y/X, Z/Y, h, k positive with two equations. The Lean versions `typeII`/`typeI` in `lean/FiveOverN/Families.lean` (l. 50, 64) assume only `0 < n` and the two equations over `Nat` and conclude `Solvable n`. They are slightly stronger than the paper versions and not vacuous (n=3, w=Y=Z=h=1, k=2 satisfies the hypotheses).

**Attempts to break it (exact integer arithmetic, `python3 -c`).** For each family I enumerated the parameters, took every n in the stated set below a bound, built the proof's parameters, and asserted integrality, positivity, both side equations, and 5xyz = n(yz+xz+xy).

| Family | Parameter range | n range | Instances | Failures | Smallest n |
|---|---|---|---|---|---|
| IIa | Y, Z ≤ 12, all h dividing Y+Z | < 400 | 2101 | 0 | 3 |
| IIb | w, Y ≤ 12, k ≤ 24 | < 400 | 2415 | 0 | 3 |
| IIc | w, Y, h ≤ 12 | < 400 | 2219 | 0 | 3 |
| Ia | X, Y ≤ 12, all h dividing X+Y | < 400 | 1680 | 0 | 2 |
| Ib | w, X ≤ 12, all d dividing 1+5wX² | < 400 | 3161 | 0 | 2 |
| Ic | w, h ≤ 7, c ≤ 39, X₀ from −c−3 to 2c+3 | < 3000 | 76042 | 0 | 2 |
| Id | X, h ≤ 7, c ≤ 39, w₀ from −c−3 to 2c+3 | < 3000 | 75546 | 0 | 2 |

- **The "i.e." in Ic and Id.** For all 8344 parameter tuples, the set {n = 5whX − c > 0, X ≡ X₀ mod c} equals {n > 0, n ≡ 5whX₀ − c mod 5whc} below 3000, and likewise for Id. This includes zero and negative X₀, w₀.
- **Boundary n = 1.** "Solvable" is defined for n ≥ 2, and 5 = 1/x+1/y+1/z is impossible, so the statement would be false if any set contained 1. None does in the search. The proof itself rules it out, since its construction works for every positive n and would otherwise produce a decomposition of 5 (this is what Statement 6 uses).
- **Degenerate cases.** Ia with gcd(k, 5XY) > 1 gives the empty set (vacuous); otherwise it is one class mod 5XY. IIc has M = 5wYh − 1 ≥ 4. c = 1 with X₀ = 0 or w₀ = 0 is fine.

**The proof, step by step.** In every case the congruence makes the quotient an integer, and n > 0 with positive parameters makes its numerator positive.
- IIa: w = (n+k)/(5YZ) ≥ 1; Y+Z = hk is assumed and n+k = 5wYZ by definition. ✓
- IIb: h = (n+k+5wY²)/(5wYk) ≥ 1, Z = hk − Y. Then 5wYZ = 5wYkh − 5wY² = n + k > 0, so Z ≥ 1, and Y+Z = hk. ✓
- IIc: k = (n+5wY²)/M ≥ 1, Z = hk − Y. Then 5wYZ = (M+1)k − 5wY² = n + k > 0, so Z ≥ 1. ✓
- Ia: w = (nk+1)/(5XY) ≥ 1; both equations are immediate. ✓
- Ib: h = (n+d)/(5wX) ≥ 1, Y = hk − X. Then 5wXY = (n+d)k − (dk−1) = nk + 1 > 0, so Y ≥ 1. ✓
- Ic: n + c ≡ 5whX₀ (mod 5whc) gives n + c = 5wh(X₀ + cj), so X = X₀ + cj, and X ≥ 1 because n + c > 0. Then 1 + 5wX² ≡ 1 + 5wX₀² ≡ 0 (mod c), so k ≥ 1 is an integer. With Y = hk − X: nk + 1 = 5whXk − ck + 1 = 5wX(hk − X) = 5wXY > 0, so Y ≥ 1. ✓
- Id: the same with w = w₀ + cj ≥ 1; 1 + 5wX² is linear in w, so c divides it; the computation is identical. ✓

Every step holds. The steps left implicit (positivity and integrality of the quotients, and the "i.e." in Ic/Id) each take one line, as shown above.

**Scope.** The statement quantifies over all positive parameters and all positive n in the set, and the proof is a uniform algebraic identity, so nothing rests on enumeration; my computations are only a refutation attempt. The paragraph after ∎ (parameters are polynomials in q with non-negative coefficients) is commentary on the Lean generator, not part of the statement. I checked it by hand anyway and it holds; in Ic the linear coefficient of Y is 2r + c > 0.

**Nits, not gaps.** "One-parameter" in the title refers to the single parameter that grows with q; each family has three or four free parameters. X₀ and w₀ are tacitly arbitrary integers. In Ic the letter c is reused later for a residue class.

REASON: Each of the seven substitutions yields positive integers satisfying both hypotheses of Statement 1 or 2 by a short exact identity, verified by hand and by about 163,000 exact instances with no failure, and n = 1 never lies in a stated set.
VERDICT: pass
