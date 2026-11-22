{"id": "main", "title": "Every n at least 2 is solvable", "rests_on_open": true, "verdict": "gap", "reason": "The proof's second case rests on `residual-class`, which by the project's own text is unproved because it reduces to the open conjecture `residual-19` (eighteen classes modulo 121687020), so the statement is established only conditionally.", "usd": 0.6728, "seconds": 54, "error": ""}
---
**Referee report: `blueprint/main.md` ("Every n at least 2 is solvable")**

**The statement.** For every integer n ≥ 2 there are positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. This is the full conjecture of PROBLEM.md, which describes it as open, and the statement's own text says "This is the conjecture itself, and it is open."

**Attempts to refute.**
- Exhaustive search over x ≤ y ≤ z for every n from 2 to 599 found a solution each time.
- I targeted the part with no identities: the eighteen residue pairs (n mod 23, n mod 19) of `residual-19` inside n ≡ 1 (mod 278460). I tested the 107 such n among n = 1 + 278460k, 1 ≤ k < 2622 (up to 729 843 661). Each has a solution, found by taking x just above n/5 and a divisor d of (nx)² with d ≡ −nx (mod 5x − n), and verified against the exact equation 5xyz = n(yz + xz + xy).
- Arithmetic checks: 278460 = 2²·3²·5·7·13·17, and 278460·23·19 = 121 687 020.
- No counterexample turned up. This is evidence only, since a computation proves what it enumerated.

**The proof, step by step.**
1. The case split, n ≢ 1 or n ≡ 1 (mod 278460), is exhaustive.
2. The first case cites `outside-residual` ("every n ≥ 2 with n ≢ 1 mod 278460 is solvable"). The hypotheses match exactly, and I take it as given.
3. The second case cites `residual-class` ("every n ≥ 2 with n ≡ 1 mod 278460 is solvable"). The hypotheses match exactly.
4. Passing from `solvable` (5xyz = n(yz + xz + xy) with x, y, z > 0) to the fraction form by dividing by nxyz > 0 is correct, and it matches the Lean definition `Solvable`.

As a deduction from its two citations, the argument is formally valid. The step that fails is step 3.

**First failing step: the citation of `residual-class`.** The project itself does not present this as an established result:
- The notes of `residual-class.md` say "Until that conjecture is proved this statement is not proved."
- Its proof reduces to `residual-23`, whose proof reduces to `residual-19`.
- `residual-19` is filed as `kind: conjecture`, and the notes of `main.md` call it "the open conjecture itself on eighteen classes modulo 121687020: I do not expect to prove it".

The licence to take cited statements as given cannot cover a dependency the project declares to be a conjecture. No further referee is needed to settle whether it is proved; the blueprint says it is not. So the chain main → residual-class → residual-23 → residual-19 ends in an unproved conjecture, and `main.md` proves only "if `residual-19` holds, then every n ≥ 2 is solvable."

**Lean read-back.** `main.md` has no `lean:` field. The Lean folder contains `mod_M_r` theorems and layer theorems, each carrying a residue hypothesis. I scanned the theorem headers and the head of `Layer19.lean`: I saw no theorem of the form `∀ n, 2 ≤ n → Solvable n`, and none covering the eighteen residual pairs. Lean therefore certifies nothing beyond the layers. This agrees with the blueprint's own count: 21 897 198 of 21 897 216 coprime classes are proved and 18 remain.

**What is established.** Assuming the cited layers hold, solvability is proved for every n ≥ 2 outside the eighteen classes modulo 121 687 020 named in `residual-19`. That is a strict subset of what the statement claims.

**Minor remark.** The notes of `main.md` are candid about all this. The defect is only that the statement is listed among those presented as proved; it should be marked as a conjecture, or as conditional on `residual-19`.

REASON: The proof's second case rests on `residual-class`, which by the project's own text is unproved because it reduces to the open conjecture `residual-19` (eighteen classes modulo 121687020), so the statement is established only conditionally.
VERDICT: gap
