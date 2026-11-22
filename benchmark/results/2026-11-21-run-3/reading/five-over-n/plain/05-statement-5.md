{"id": "Statement 5", "title": "Family II3: modulus 5bcd − 1", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the short algebraic proof checks out (coprimality of c and m, the identity, ce = a + b, 5abd = n + e, then Statement 2), and an exhaustive exact check of 5184 cases plus the boundary and example checks found no counterexample.", "usd": 0.5164, "seconds": 32, "error": ""}
---
**Referee report: Statement 5 (family II3, modulus 5bcd − 1)**

**The statement in my words.** Let `n ≥ 1` (the section's standing convention) and `b, c, d ≥ 1`, with `m = 5bcd − 1`. If `m | cn + b`, then there are positive integers `x, y, z` with `5/n = 1/x + 1/y + 1/z`. The proof is on paper and cites only Statement 2 (type II: `5abd = n + e` and `ce = a + b` give the solution `(abd, acdn, bcdn)`), which I take as given.

**Attempts to refute.**
- Exhaustive exact check: all `b, c, d` in `1..12` and all `n` in `1..3m+1` with `m | cn + b`, which is 5184 cases. In every case `a = (cn+b)/m` and `e = (n+5b²d)/m` are integers `≥ 1`, `ce = a + b`, `5abd = n + e`, and `(abd, acdn, bcdn)` satisfies `5xyz = n(yz+xz+xy)` with all entries positive. No failure.
- Boundary `n = 1`: since 1 is not solvable, the hypothesis must never hold there. It would need `m | b + c`, so `5bcd − 1 ≤ b + c`; but `5bcd − 1 ≥ 5bc − 1 > b + c` for all `b, c ≥ 1` (at `b = c = 1` this is 4 > 2). So the hypothesis is never met at `n = 1`, which the enumeration also confirmed (every hit had `n ≥ 2`).
- Smallest modulus: `m = 4` from `(1,1,1)` gives `n ≡ 3 (mod 4)`, e.g. `n = 3` gives `a = 1, e = 2`, solution `(1, 3, 3)`, and `5/3 = 1 + 1/3 + 1/3` is correct.
- The examples after the proof: recomputed over all factorisations of `bcd`, `m = 9` gives `{4, 7, 8}` and `m = 19` gives `{9, 14, 15, 17, 18}`, matching the text.
- The remark "`m` runs over all numbers `≡ 4 (mod 5)`" is correct for `m ≥ 4` (take `c = d = 1`); it is a remark, not part of the claim.

**The proof, step by step.**
1. `a = (cn + b)/m` is an integer by hypothesis, and `a ≥ 1` because `cn + b ≥ 2 > 0`. Holds.
2. `gcd(c, m) = 1`: `m = c·(5bd) − 1`, so any common divisor divides 1. Holds.
3. Identity `c(n + 5b²d) = (cn + b) + b(5bcd − 1)`: the right side expands to `cn + b + 5b²cd − b = cn + 5b²cd`. Holds.
4. So `m | c(n + 5b²d)`, and with step 2, `m | n + 5b²d`. Then `e = (n + 5b²d)/m` is an integer `≥ 1`. Holds.
5. Dividing the identity by `m`: `c·e·m = a·m + b·m`, hence `ce = a + b`. Holds, since `m ≥ 4 > 0`.
6. `m(n + e) = (5bcd − 1)n + n + 5b²d = 5bcdn + 5b²d = 5bd(cn + b) = 5bd·a·m`, hence `5abd = n + e`. Holds.
7. Statement 2 applies with naturals `a, b, c, d, e` and `n ≥ 1`; both of its hypotheses are exactly steps 5 and 6. Its conclusion is a solution in positive integers, which is solvability of `n`. Holds.

**Scope.** The proof covers every `b, c, d ≥ 1` and every `n ≥ 1` satisfying the congruence, with no hidden coprimality or size condition; the only division is by `m ≥ 4`. The statement has no Lean theorem of its own to read back. Statement 2's Lean counterpart `keyII` is used in `lean/FiveOverN/Classes01.lean` with the argument pattern the paper proof produces, but I did not need it, since Statement 2 is taken as given.

**Minor observations (not gaps).**
- "`m ≡ −1 (mod c)`, so `gcd(c, m) = 1`" is terse but is a one-line fact.
- Solvability is defined in `PROBLEM.md` for `n ≥ 2` while the section says `n ≥ 1`; this is harmless, because the hypothesis cannot hold at `n = 1`.

REASON: Every step of the short algebraic proof checks out (coprimality of c and m, the identity, ce = a + b, 5abd = n + e, then Statement 2), and an exhaustive exact check of 5184 cases plus the boundary and example checks found no counterexample.
VERDICT: pass
