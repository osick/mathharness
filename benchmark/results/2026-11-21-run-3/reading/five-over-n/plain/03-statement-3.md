{"id": "Statement 3", "title": "Type I solution (abdn, acd, bcd)", "rests_on_open": null, "verdict": "pass", "reason": "The two hypotheses force a, b, c, d ≥ 1 and the identity n(yz+xz+xy) = 5a²b²c²d³n = 5xyz checks by direct expansion, confirmed by 309 exact cases, a zero-parameter enumeration, and the matching Lean theorem `keyI`.", "usd": 0.5428, "seconds": 34, "error": ""}
---
**Referee report: Statement 3 (type I solution), `result.md` line 146**

**The statement in my words.** Let `n ≥ 1` and let `a, b, c, d, e` be natural numbers (0 allowed) with `5abd = ne + 1` and `ce = a + b`. Then `x = abdn`, `y = acd`, `z = bcd` are positive integers and `5/n = 1/x + 1/y + 1/z`. In the problem's form this is `5xyz = n(yz + xz + xy)`.

**Attempts to break it.**
- Exact rational check: for `1 ≤ n < 60` and `1 ≤ a, b, d < 25`, I took every case where `e = (5abd − 1)/n` is a positive integer dividing `a + b`, with `c = (a + b)/e`. That gave 309 parameter tuples, and `1/x + 1/y + 1/z = 5/n` held exactly in every one.
- Zero and boundary parameters: for `1 ≤ n ≤ 7`, `a, b, c, d ∈ [0, 5]`, `e ∈ [0, 39]`, I enumerated all tuples satisfying the two hypotheses. There were 11; all had `a, b, c, d > 0` and all satisfied the integer identity. No tuple with a zero parameter slips through.
- `n = 1`, which is not solvable since three unit fractions sum to at most 3: the statement would be false if the hypotheses were satisfiable there. They are not, and no hit occurred in the search.
  - The hypotheses force `e = 5abd − 1 ≥ 5ab − 1 > a + b` for `a, b ≥ 1`, because `5ab − a − b − 1 ≥ 2`.
  - Then `ce = a + b` would need `c = 0`, giving `a + b = 0`, which contradicts `a, b ≥ 1`.
  - So the statement is vacuous at `n = 1`, not false.
- `e = 0`: this would require `5abd = 1`, which is impossible, so `e ≥ 1` automatically. It is not needed for the conclusion anyway.

**Lean read-back.** `FiveOverN.keyI` in `lean/FiveOverN/Key.lean:34` reads:
`(n a b c d e : Nat) (hn : 0 < n) (h1 : 5*a*b*d = n*e + 1) (h2 : c*e = a + b) : Solvable n`.
- The hypotheses match the statement exactly, with naturals, `n ≥ 1`, and no hidden extras.
- The proof term supplies the witnesses `a*b*d*n, a*c*d, b*c*d`, the same triple as in the write-up.
- The theorem's conclusion is only `Solvable n` (existence), which is weaker than "this triple is a solution". The specific triple is therefore covered by the paper proof and my checks below, not by the Lean statement itself.
- It is not vacuous: for example `n = 2, a = b = d = 1, e = 2, c = 1` gives `(2, 1, 1)` and `1/2 + 1 + 1 = 5/2`.

**The proof, step by step.**
1. Positivity ("as before", i.e. as in Statement 2): `5abd = ne + 1 ≥ 1` gives `a, b, d ≥ 1`. Then `ce = a + b ≥ 2` gives `c ≥ 1`. With `n ≥ 1`, all of `x, y, z` are positive. Holds.
2. `yz = abc²d²`, `xz = ab²cd²n`, `xy = a²bcd²n`, so `yz + xz + xy = abcd²(c + bn + an)`. Holds.
3. `c + (a + b)n = c + cen = c(1 + en)` by `ce = a + b`. Holds.
4. `1 + en = 5abd` by the first hypothesis, so `n(yz + xz + xy) = n·abc²d²·5abd = 5a²b²c²d³n`. Holds.
5. `5xyz = 5·abdn·acd·bcd = 5a²b²c²d³n`. The two sides are equal. Holds.
6. Since `x, y, z, n > 0`, dividing by `nxyz` gives `5/n = 1/x + 1/y + 1/z`. Holds.

Every step is a one-line polynomial identity over the naturals, with no subtraction and no division, and I verified each by hand. The scope matches: the proof covers all `n ≥ 1` and all natural parameters satisfying the two hypotheses, which is exactly what is quantified.

**Minor remarks (not gaps).**
- "Positivity as before" is a back-reference to the proof of Statement 2; the argument transfers verbatim with `ne + 1` in place of `n + e`.
- The first displayed line of the proof has a leading factor `n·` on each side that is carried along consistently.

REASON: The two hypotheses force a, b, c, d ≥ 1 and the identity n(yz+xz+xy) = 5a²b²c²d³n = 5xyz checks by direct expansion, confirmed by 309 exact cases, a zero-parameter enumeration, and the matching Lean theorem `keyI`.
VERDICT: pass
