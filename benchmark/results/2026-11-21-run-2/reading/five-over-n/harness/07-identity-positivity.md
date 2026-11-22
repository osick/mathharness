{"id": "identity-positivity", "title": "In a polynomial identity of type one or two the parameters are positive wherever n is positive", "rests_on_open": false, "verdict": "pass", "reason": "The degree analysis is exhaustive and each case yields explicit positive formulas on n > 0; every step checks by hand, and independent exact searches (1221 type-two and 1272 type-one box identities, plus 20000 random rational draws for each of the seven shapes) found no counterexample.", "usd": 1.6213, "seconds": 289, "error": ""}
---
**Referee report: `blueprint/identity-positivity.md`**

**The statement, in my words.** Let n = Wk + ρ in Q[k] with W > 0. Call a polynomial "eventually positive" if it is non-zero with positive leading coefficient.
- Type two: if c1, c2, q, s are eventually positive and n·s + c1 + c2 = 5·c1·c2·q·s holds identically, then all four are positive at every real κ with n(κ) > 0.
- Type one: if c1, c2, q, s are eventually positive, t is any polynomial, and c1·t = c2 + s and n·t + 1 = 5·c2·q·s hold identically, then all five are positive at every such κ.

The lemma has no `lean:` field, so it is a paper proof and there is no Lean theorem to read back. It cites [[type-one]] and [[type-two]] only to say where the equations come from; the proof uses neither.

**Attempts to break it** (exact rational arithmetic, positivity on the open ray n > 0 decided by Sturm sequences, no pruning by the proof's degree classification):
1. Type two, box search. c1, c2, q, s ran over 33 polynomials each: constants 1..3, linear a·k+b with a in 1..3 and b in −3..3, monic quadratics with coefficients in −1..1. I solved for n and kept it when it had degree 1 with W > 0. Result: 1221 identities, 0 counterexamples. Degree shapes (c1, c2, q, s) found: (0,0,1,0), (0,1,0,0), (0,1,0,1), which are exactly the three shapes of the proof; nothing with degree sum ≥ 2 or 0.
2. Type one, box search. Same box for c1, c2, q; t ran over the box, its negatives and 0 (the statement does not assume t eventually positive); s = c1·t − c2. Result: 1272 identities, 0 counterexamples, no identity with t = 0 or negative leading coefficient. Shapes (c1, c2, q, s, t): (0,0,1,0,0), (1,0,0,1,0), (1,1,0,0,0).
3. Random rational instances. The integer box missed two type-one shapes (q, t, s linear; c2 linear with s, t quadratic), so I built all seven shapes from the hypotheses with random rational W, ρ and constants, and e of either sign and very small. 20000 draws per shape; the identity was verified in each. Whenever the eventual-positivity hypotheses held (5770 to 13360 instances per shape), every parameter was positive on n > 0: 0 counterexamples. Instances with e < 0 always violated a hypothesis, as the proof predicts.
4. Boundary cases by hand. W > 0 gives deg n = 1 exactly, which is used. Constants are covered by the definition. t = 0 is excluded because c2 + s ≠ 0. A parameter root exactly at n = 0 would be harmless, and none occurs (the proof gives positivity even at ν = 0).

**The proof, step by step.**
- F1–F3 are correct: positive leading coefficients do not cancel, leading coefficients multiply, and a degree-0 eventually positive polynomial is a positive constant.
- Type two.
  - (1) e·s = c1 + c2 is the hypothesis rearranged, so e ≠ 0 and deg e + deg s = μ ≤ δ.
  - δ ≥ 2: deg e = δ forces deg s = 0 and min(deg c1, deg c2) + deg q = 0. Then n·s = (5·c1·q·s − 1)·c2 − c1 has degree 1 on the left and degree δ ≥ 2 or 0 on the right. Correct.
  - δ = 0: deg(e·s) ≥ 1 against a constant. Correct.
  - δ = 1, deg q = 1: e and s are constants, s > 0, e = (c1 + c2)/s > 0, q = (n + e)/(5·c1·c2). Correct.
  - δ = 1, deg c2 = 1, deg s = 0: the k-coefficient gives (5·c1·q·s − 1)·lc(c2) = W·s > 0, so the divisor is positive. Correct.
  - δ = 1, deg c2 = 1, deg s = 1: e·lc(s) = lc(c2) gives e > 0, then c2 = (n + e)/(5·c1·q) and s = (c1 + c2)/e. Correct.
  - The sub-cases are exhaustive, since deg e + deg s = 1.
- Type one.
  - t is eventually positive by F1 and F2. I re-derived (2) e·s = n·c2 + c1 and (3) e·t = 5·c2²·q + 1; both are right.
  - The right side of (3) is eventually positive, so e is, by F2.
  - Degree count: deg c1 + deg t = max(deg c2, deg s) and 1 + deg t = deg c2 + deg q + deg s give (4). Correct.
  - The swap c2 ↔ s preserves both hypotheses and the claim. Equations (2), (3) and e are written before the swap, but they are consequences of the hypotheses for the renamed tuple, so this is harmless.
  - Case (i): the right side of (3) is a positive constant, so e and t are positive constants; c1 = (n + e)/(5·c2·q), s(κ) = (ν·c2 + c1(κ))/e. Correct.
  - Case (ii): deg e + deg t = 1. With t constant, s = c1·t − c2 is a constant and positive by F3, and q = (n·t + 1)/(5·c2·s). With e constant, the formulas for q, t, s are positive. Correct and exhaustive.
  - Case (iii): e ≠ 0 has degree 0 or 1. Degree 0 gives positive formulas. Degree 1 gives a rational root κ0 with 5·q·c2(κ0)² + 1 = 0, impossible. Correct.
- Scope: the argument is for arbitrary rational W > 0, ρ and arbitrary polynomials meeting the hypotheses, and κ is an arbitrary real with n(κ) > 0. That matches the statement as written. The computation in the Notes is labelled a test and is not used.

**Finding.** Every step holds; I found no gap and no counterexample. The one cosmetic point is the order of the swap relative to (2) and (3), noted above.

REASON: The degree analysis is exhaustive and each case yields explicit positive formulas on n > 0; every step checks by hand, and independent exact searches (1221 type-two and 1272 type-one box identities, plus 20000 random rational draws for each of the seven shapes) found no counterexample.
VERDICT: pass
