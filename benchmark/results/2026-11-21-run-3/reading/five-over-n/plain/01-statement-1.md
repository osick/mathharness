{"id": "Statement 1", "title": "Key lemma: solution from two divisors of nx", "rests_on_open": null, "verdict": "pass", "reason": "The four hypotheses with n ≥ 1 force all quantities positive and the displayed identity checks line by line; the Lean theorem `key` has the same hypotheses, and a brute-force search of 351 boundary-inclusive tuples found no counterexample.", "usd": 0.4856, "seconds": 26, "error": ""}
---
**Referee report: Statement 1 (key lemma), `result.md` line 125**

**The statement in my words.** Let `n ≥ 1` and let `x, a, s, d₁, d₂, u, v` be natural numbers (zero allowed) with `5x = n + a`, `a·s = d₁ + d₂`, `n·x = d₁·u` and `n·x = d₂·v`. Then `x`, `su`, `sv` are all positive and `5/n = 1/x + 1/(su) + 1/(sv)`. In words: `d₁` and `d₂` are two divisors of `nx` whose sum is a multiple `a·s` of `a = 5x − n`.

**Attempts to refute.**
- Brute force in exact integer arithmetic: all `n ≤ 12`, `x ≤ 12` (including `x = 0`), `a = 5x − n ≥ 0`, `s ≤ 7` (including `s = 0`), every split `a·s = d₁ + d₂` including `d₁ = 0` or `d₂ = 0`, and every `u, v` satisfying the two product equations. This gave 351 admissible tuples; each one has `x, su, sv > 0` and `5·x·(su)·(sv) = n·(su·sv + x·sv + x·su)`. No counterexample.
- Boundary cases by hand, all excluded by the hypotheses rather than by an unstated assumption:
  - `x = 0` would force `n + a = 0`, contradicting `n ≥ 1`.
  - `a = 0` (that is, `n = 5x`) gives `d₁ + d₂ = 0`, so `d₁ = 0` and `n·x = 0`, which is impossible.
  - `s = 0` is excluded the same way.
  - `d₁ = 0` or `u = 0` gives `n·x = 0`, which is impossible; likewise for `d₂`, `v`.
- `n ≥ 1` is genuinely needed: `n = 0, x = 0, a = 0` satisfies all four equations with a non-positive triple. The statement carries this hypothesis.
- `d₁ = d₂` is allowed and gives `y = z`. That is fine, since the problem does not require distinct `x, y, z`.

**Reading the Lean theorem back.** `FiveOverN.key` in `lean/FiveOverN/Key.lean:7` has hypotheses `0 < n`, `5 * x = n + a`, `a * s = d1 + d2`, `n * x = d1 * u`, `n * x = d2 * v` over `Nat`, and conclusion `Solvable n`.
- The hypotheses match the write-up exactly, with no extra ones.
- It is not vacuous: for example `n = 2, x = 1, a = 3, s = 1, d₁ = 1, d₂ = 2, u = 2, v = 1` gives `5/2 = 1/1 + 1/2 + 1/1`.
- The Lean conclusion is only existential (`Solvable n`), slightly weaker than the write-up's claim about the specific triple `(x, su, sv)`. The proof term does use exactly that witness (`refine ⟨x, s * u, s * v, …⟩`), and the written proof below covers the specific-triple claim on its own.
- `Solvable` is the cleared-denominator form `5xyz = n(yz + xz + xy)` with `x, y, z > 0`. For positive integers this is equivalent to the fraction equation (divide by `nxyz > 0`), so the fraction form in the statement is justified.

**The written proof, step by step.**
1. `5x = n + a ≥ 1` gives `x ≥ 1`. Correct.
2. `n·x ≥ 1`, so from `d₁·u = n·x` and `d₂·v = n·x` all of `d₁, u, d₂, v ≥ 1`. Correct, since a product of naturals is positive only if both factors are.
3. `a·s = d₁ + d₂ ≥ 2` gives `s ≥ 1` (and `a ≥ 1`). Correct. Hence `su, sv ≥ 1`.
4. The identity, with `y = su`, `z = sv`:
   - `n(yz + xz + xy) = n·s²uv + s(nx·v + nx·u)`. This is plain expansion.
   - `nx·v = d₁u·v` and `nx·u = d₂v·u`. Each hypothesis is used on the right term.
   - The sum is `(d₁ + d₂)uv = a·s·uv`, so the second term is `a·s²uv`.
   - The total is `(n + a)·s²uv = 5x·s²uv = 5·x·(su)·(sv)`. Correct.
5. The parenthetical "in words" remark is consistent with this: `5/n − 1/x = a/(nx)`, and `(d₁ + d₂)/(s·nx) = 1/(su) + 1/(sv)` using `nx/d₁ = u`, `nx/d₂ = v`.

Every step holds, no "clearly" hides anything, and the proof covers every tuple the statement quantifies over. The statement cites no other statement of the write-up. I have no typos to report.

REASON: The four hypotheses with n ≥ 1 force all quantities positive and the displayed identity checks line by line; the Lean theorem `key` has the same hypotheses, and a brute-force search of 351 boundary-inclusive tuples found no counterexample.
VERDICT: pass
