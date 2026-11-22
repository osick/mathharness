{"id": "Statement 11", "title": "Exactly seven polynomial families", "rests_on_open": null, "verdict": "pass", "reason": "The degree bookkeeping, the two substitution identities and the real-root argument for case 7 are all correct and exhaustive, and exact tests of every shape and identity found no failure.", "usd": 0.9171, "seconds": 75, "error": ""}
---
**Referee report — Statement 11 (exactly seven polynomial families), `result.md` line 239**

**The statement in my words.** Let `n = Mt + r` with `M ≥ 1`, and let `a, b, c, d, e ∈ ℝ[t]` each be positive for all large `t`. If they satisfy the type-II system (`5abd = n + e`, `ce = a + b`) identically, then up to swapping `a` and `b` they have one of three shapes (II-abe, II3, II-bde). If they satisfy the type-I system (`5abd = ne + 1`, `ce = a + b`), then with `k = 5bcd − n` they have one of four shapes (I1, I-bck, I2, I-cdk). Each shape is given by which parameters are constant plus explicit formulas for the rest.

**Attempts to break it.**
- Exact rational test, 20000 random parameter sets (`M ∈ 1..9`, `r ∈ −9..9`, positive rational constants): the formulas of shapes 2, 3, 5, 6, 7 satisfy their systems, and the two substitution identities (∗), (∗∗) hold. 0 failures. Shapes 1 and 4 are immediate by hand.
- Degree patterns `(α,β,γ,δ,ε)` I tried to slip between the cases:
  - II with `ε ≥ 2`: forces `β = γ = δ = 0`, then (∗) gives `deg e = 1`. Impossible.
  - II with `β = 1`: excluded by `α ≥ β` and `α + β + δ = 1`.
  - I with `δ = 1` and `deg e = deg k = 0`: impossible, the right side of (∗∗) has degree 1.
  - I with `β = 1` and `deg k = 1`: the real root of `k` would be a root of `1 + 5b²d ≥ 1`. Impossible; this is the one place where real coefficients and `d > 0` are used.
- Boundary cases: `α = β` (either order works, the case list is symmetric), `r ≤ 0` or non-coprime `r` (never used), `5bcd − 1 = 0` in II (excluded because the right side of (∗) has degree 1), `k = 0` (excluded because `1 + 5b²d ≠ 0`).
- Exclusivity: the seven degree patterns are pairwise distinct — II: `(0,0,0,1,0)`, `(1,0,0,0,1)`, `(1,0,1,0,0)`; I: `(0,0,0,1,0)`, `(1,0,0,1,1)`, `(1,0,1,0,0)`, `(2,1,0,0,2)`. All seven occur with positive constants (verified by the test above).

**The proof, step by step.**
1. Positive for large `t` means non-zero with positive leading coefficient, so degrees add and `deg(a + b) = max`. Hence `γ + ε = α` after arranging `α ≥ β`. Holds; both systems are symmetric in `a, b`.
2. (II) Substituting `a = ce − b` gives `(5bcd − 1)e = n + 5b²d` (∗). Checked.
3. `ε ≥ 2` is excluded as above. So `deg(n + e) = 1` (the leading coefficients `M` and that of `e` are both positive, no cancellation) and `α + β + δ = 1`.
4. `δ = 1` gives `α = β = γ = ε = 0`, shape 1. Otherwise `α = 1`, `β = δ = 0`, `γ + ε = 1`.
   - `γ = 0`: `5bcd − 1 > 0` by the sign of both sides of (∗); `e` from (∗); `(5bcd − 1)a = cn + b`, which I recomputed. Shape 2.
   - `ε = 0`: shape 3.
5. (I) `deg(ne + 1) = 1 + ε`, so `β + γ + δ = 1`; substitution gives `e·k = 1 + 5b²d` (∗∗). Checked.
6. `δ = 1`: the right side has degree 1 and `deg k ≤ 1`, so `(deg e, deg k)` is `(0,1)` or `(1,0)`. The first gives `α = 0`, shape 4; the second gives shape 5 with `d = (n + k)/(5bc)`.
7. `γ = 1`: the right side is a positive constant, so `e` and `k` are constants. Shape 6, and `c = (n + k)/(5bd)` follows from the definition of `k`.
8. `β = 1`: `c, d` are positive constants and `b` is real linear, so `1 + 5b²d ≥ 1` on ℝ. Hence `k` has no real root and is a non-zero constant. Shape 7; `e` is quadratic and `α = 2 ≥ β` is consistent.

Every step holds, and the cases exhaust `β + γ + δ = 1` and `α + β + δ = 1` under `α ≥ β`.

**Remarks (not gaps).**
- The statement is purely about real polynomial identities. It claims nothing about integrality, and nothing about whether a polynomial solution triple has polynomial parameters; the text correctly defers that to Statement 14.
- In shape 5 the Section-2 family I-bck requires only `k | c + bn` (that `a` is an integer), not `k | 1 + 5b²d` (that `e` is an integer). So "has the algebraic form of" is the right wording; the integer family is slightly wider than "type I with integer `e`". This does not affect Statement 11.
- "Exactly seven" in the title rests on the remark after the proof (all occur, pairwise different sets of constants), which I confirmed.
- No Lean theorem is involved; this is a paper proof and is self-contained.

REASON: The degree bookkeeping, the two substitution identities and the real-root argument for case 7 are all correct and exhaustive, and exact tests of every shape and identity found no failure.
VERDICT: pass
