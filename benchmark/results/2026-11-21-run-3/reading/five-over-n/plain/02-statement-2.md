{"id": "Statement 2", "title": "Type II solution (abd, acdn, bcdn)", "rests_on_open": null, "verdict": "pass", "reason": "Positivity follows from the two hypotheses, the identity `n(yz+xz+xy) = abc²d²n²(n+e) = 5xyz` checks term by term, the Lean theorem `keyII` has the same hypotheses, and 1680 small cases including the boundary show no counterexample.", "usd": 0.5146, "seconds": 29, "error": ""}
---
**Referee report: Statement 2 (type II), `result.md` line 139**

**The statement in my words.** Let `n ≥ 1` and let `a, b, c, d, e` be natural numbers (zero allowed) with `5abd = n + e` and `ce = a + b`. Then `x = abd`, `y = acdn`, `z = bcdn` are positive integers and `5/n = 1/x + 1/y + 1/z`; equivalently `5xyz = n(yz + xz + xy)`, the form used in `Solvable`.

**Attempts to refute.**
- Brute force in exact arithmetic over `a, b, d ∈ [0,8]`, `c ∈ [0,19]`, `e ∈ [0,39]`, with `n = 5abd − e ≥ 1` and `ce = a + b`: 1680 admissible tuples, 0 failures. Each was checked for positivity of `x, y, z`, for the rational identity, and for the integer identity.
- Zero parameters: "natural numbers" allows `a, b, c, d, e = 0`, so I checked whether the hypotheses exclude this.
  - `a`, `b` or `d = 0` gives `5abd = 0 = n + e ≥ 1`, a contradiction.
  - `c = 0` or `e = 0` gives `ce = 0 = a + b ≥ 2`, a contradiction.
  - So no degenerate tuple satisfies the hypotheses, and the enumeration (which included zeros) confirms it.
- Boundary `n = 1`: the statement allows it, yet `n = 1` is not solvable, since `1/x + 1/y + 1/z ≤ 3 < 5`. The statement is therefore true at `n = 1` only if the hypotheses are unsatisfiable there, and they are.
  - With `e = 5abd − 1` and `c ≥ 1`, we would need `a + b = ce ≥ 5abd − 1 ≥ 5ab − 1`.
  - But `5ab − 1 − a − b = (a−1)(b−1) + 4ab − 2 ≥ 2 > 0` for `a, b ≥ 1`.
  - The enumeration agrees: 0 tuples with `n = 1`. The statement is vacuous there, not false.
- Non-vacuity for `n ≥ 2`: for example `(a,b,c,d,e) = (1,1,2,1,1)` gives `n = 4` and `(x,y,z) = (1,8,8)`, with `1 + 1/8 + 1/8 = 5/4`.

**Lean read-back.** `FiveOverN.keyII` in `lean/FiveOverN/Key.lean:20` reads:
`(n a b c d e : Nat) (hn : 0 < n) (h1 : 5 * a * b * d = n + e) (h2 : c * e = a + b) : Solvable n`.
- The hypotheses match the write-up exactly: `Nat` parameters, `0 < n`, and the same two equations.
- The conclusion is `Solvable n`, which is literally weaker than the sentence because it does not name the triple. The proof term does supply the witness `⟨a*b*d, a*c*d*n, b*c*d*n, …⟩`, but the theorem's type does not record it.
- The specific triple therefore rests on the written proof, which I checked independently below.

**The proof, step by step.**
1. Positivity. `5abd = n + e ≥ n ≥ 1` forces `a, b, d ≥ 1`. Then `ce = a + b ≥ 2` forces `c ≥ 1` (and `e ≥ 1`). With `n ≥ 1`, all of `x = abd`, `y = acdn`, `z = bcdn` are at least 1. This holds.
2. The products:
   - `yz = abc²d²n²`
   - `xz = ab²cd²n`
   - `xy = a²bcd²n`
   - The sum is `abcd²n·(cn + b + a)`. This matches the write-up.
3. `n(yz + xz + xy) = abcd²n²(cn + a + b) = abcd²n²(cn + ce) = abc²d²n²(n + e)`, using `ce = a + b`. This holds.
4. Substituting `n + e = 5abd` gives `abc²d²n²·5abd = 5a²b²c²d³n²`. Directly, `5xyz = 5·abd·acdn·bcdn = 5a²b²c²d³n²`. The two are equal.
5. Since `x, y, z, n > 0`, dividing `5xyz = n(yz + xz + xy)` by `nxyz` gives `5/n = 1/x + 1/y + 1/z`. So "solution" holds in both the Lean sense and the fractional sense.

Every step holds and none is deferred to "clearly" or "similarly". The proof covers all objects quantified over, including zero-valued parameters and `n = 1`, which the hypotheses exclude. The statement cites no other statement.

**Remarks (not gaps).**
- The proof does not say that `e ≥ 1` also follows; it is not needed.
- The statement does not point out that it is vacuous at `n = 1`; this is harmless.

REASON: Positivity follows from the two hypotheses, the identity `n(yz+xz+xy) = abc²d²n²(n+e) = 5xyz` checks term by term, the Lean theorem `keyII` has the same hypotheses, and 1680 small cases including the boundary show no counterexample.
VERDICT: pass
