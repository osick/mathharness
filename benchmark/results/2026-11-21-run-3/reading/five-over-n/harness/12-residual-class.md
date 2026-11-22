{"id": "residual-class", "title": "The class 1 modulo 278460", "rests_on_open": true, "verdict": "gap", "reason": "The deduction is valid bookkeeping, but case 2 rests through [[residual-23]] on [[residual-19]], an open conjecture with no proof and no Lean theorem, as the file's own notes admit, so the statement is not proved as presented.", "usd": 0.7271, "seconds": 50, "error": ""}
---
**Referee report: `blueprint/residual-class.md` ("The class 1 modulo 278460")**

**The statement, in my words.** Every natural number n ≥ 2 with n ≡ 1 (mod 278460) admits positive integers x, y, z with 5xyz = n(yz + xz + xy). This is a full residue class of the open conjecture for 5/n. By the file's own notes it is the one class modulo 278460 that no polynomial identity can reach.

**Attempts to refute.**
- Arithmetic: 278460 = 102 · 2730 with remainder 0, gcd(278460, 23) = 1, 278460 · 23 = 6404580 and 278460 · 23 · 19 = 121687020. All are as the file says.
- Exact search for n = 278460K + 1, K = 1..60 (n up to about 1.67 · 10^7): for each n I tried x in (n/5, n/5 + 400) and solved (ay − b)(az − b) = b² over the divisors of b². Every one of the 60 values has a solution, each re-checked against 5xyz = n(yz + xz + xy). No counterexample.
- Nine of these 60 fall in case 2 (n mod 23 ∈ {1, 4, 6, 12}): K = 12, 18, 20, 23, 35, 41, 43, 46, 58. All are solvable, but a finite check proves nothing about the class.
- Boundary: n = 1 lies in the class and is excluded by n ≥ 2, so the smallest member is 278461. No edge-case problem.

**Lean read-back.** The statement's front matter has no `lean:` field, and a grep of `lean/FiveOverN/` finds no `mod_278460_1`, `residual_23` or `residual_19`. Lean therefore certifies nothing about this statement. What Lean does have is `layer_23` (n ≥ 2, n % 2730 = 1, n % 23 ∉ {1, 4, 6, 12} ⟹ Solvable n) and `layer_19`. These cover only case 1 here and part of [[residual-23]].

**The proof, step by step.**
1. "n ≡ 1 (mod 278460) ⟹ n ≡ 1 (mod 2730)": correct, since 2730 divides 278460.
2. Case k ∉ {1, 4, 6, 12}: the hypotheses of [[layer-23]] are exactly n ≥ 2, n ≡ 1 (mod 2730), n ≢ 1, 4, 6, 12 (mod 23). They match, so this step holds given [[layer-23]], which is Lean-backed.
3. Case k ∈ {1, 4, 6, 12}: the hypotheses of [[residual-23]] are n ≥ 2, n ≡ 1 (mod 278460), n ≡ 1, 4, 6 or 12 (mod 23). They match.
4. The two cases are exhaustive. As a deduction from its two citations, the argument is valid.

**Where it fails.** Step 3 is the first step that fails as a proof.
- [[residual-23]] is not an independent proved result. Its own case 3 invokes [[residual-19]], whose front matter reads `kind: conjecture` and whose notes say "it is open: it is the conjecture itself, restricted to eighteen residue classes modulo 121687020".
- The file under review admits this in its notes: "Until that conjecture is proved this statement is not proved."
- I was allowed to take cited statements as given, but that cannot stretch to an acknowledged open conjecture two links down. What the text establishes is the implication [[residual-19]] ⟹ this statement.
- The unproved part is concrete: the eighteen classes modulo 121687020 listed in [[residual-19]] (1, 11416861, 12809161, …) lie inside the class 1 mod 278460 and no argument in the folder covers them. The class of 1 mod 121687020 is among them, and by the cited Schinzel theorem no polynomial identity reaches it.
- The numerical evidence quoted in the notes (Stewart; Pomerance–Weingartner to 10^18) is bounded verification and, as the notes say, "neither proves a residue class".

**Minor.** The statement would be correct and passable if retitled as conditional ("If [[residual-19]] holds, then…") or reclassified as a conjecture; the bookkeeping itself has no error.

REASON: The deduction is valid bookkeeping, but case 2 rests through [[residual-23]] on [[residual-19]], an open conjecture with no proof and no Lean theorem, as the file's own notes admit, so the statement is not proved as presented.
VERDICT: gap
