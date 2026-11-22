{"id": "Statement 17", "title": "Every n with 2 ≤ n ≤ L is solvable", "rests_on_open": null, "verdict": "pass", "reason": "Every step holds, and I reproduced the full computation from the folder (2740 theorems, 1057268 open residues with smallest 1 and 249614150385601, exact solutions for all 1057267 open residues above 1), although the cited certificate files are missing.", "usd": 1.047, "seconds": 91, "error": ""}
---
# Referee report: Statement 17 (`result.md`, line 541)

**Verdict in brief:** pass. Every step holds, and I reproduced the whole computation from the folder, but the two data files the proof cites are not in the folder.

## The statement in my words

- (a) Every `n` with `2 ≤ n < 249614150385601` has positive `x, y, z` with `5xyz = n(yz + xz + xy)`.
- (b) The same holds for every `2 ≤ n ≤ L = 774761126061499176600`.

It is presented as "Lean theorems + finite computations", not as a single Lean theorem. `L` is the least common multiple of the moduli of the 2740 theorems `mod_M_r`.

## What I tried in order to break it

1. **Theorem list.** The Lean sources contain exactly 2740 top-level lines of the required form `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`. None is inside a comment, every file is imported by `FiveOverN.lean`, and all sit in `namespace FiveOverN`. The lcm of the moduli is `774761126061499176600 = 2³·3³·5²·7²·11·13·17·19·23·29·31·37·41·43·47`, as claimed.
2. **Open residues.** I recomputed the uncovered residues mod `L` in memory with the refinement of `py/score3.py`. The level counts match Statement 12(b) exactly: 2, 24, 14, 44, 111, 100, 93, 207, 248, 1074, 6126, 18101, 116942, 260775, 1057268. All open residues are coprime to `L`; the smallest are 1, 249614150385601, 2310664322666701, 3358391876920081.
3. **Soundness of the count.** Statement 17 needs only one direction: every residue not on the list lies in a theorem class. The script guarantees this by construction, since a lift is removed only after `assert (r0 + j*cur - rho) % M == 0` with `M | cur·p`. Independently, I tested every `n` in `[2, 200000)` and 20000 random `n < L` directly against all 2740 pairs `(M, r)`: none was uncovered yet missing from the list.
4. **Explicit solutions.** For each of the 1057267 open residues `r > 1` I regenerated `(a, d₁, d₂)` with the search in `py/solve_all.py`. I then checked, with my own exact integer arithmetic, that all divisions are exact, that `x, y, z > 0`, and that `5xyz = r(yz + xz + xy)`. Result: 1057267 of 1057267 verified, no failures, largest `a` = 159, as the write-up says.
5. **Boundary cases.** `n = L` is even, so `mod_2_0` applies. `n = 1` is excluded by `2 ≤ n`. `249614150385601 < L`, so (a) is the weaker claim and the strict inequality is right, because that number is itself an open residue.

## The proof, step by step

- **`n = L`:** `L % 2 = 0`, so `mod_2_0` gives it. Holds.
- **`2 ≤ n < L`, residue:** `n % L = n`, and for `M | L` we have `n % M = (n % L) % M`. So if the residue `n` lies in a theorem class `(M, r)`, then `n % M = r` and the Lean theorem applies with `hn : 2 ≤ n`. Holds.
- **Dichotomy:** by Statement 12(b), `n` is either in a theorem class or is one of the 1057268 open residues. It is cited and I also reproduced it. Holds.
- **(a):** the only open residue below 249614150385601 is 1, so every `n` in the range lies in a theorem class. Holds.
- **(b):** an open residue `r > 1` is the integer `n = r` itself, so one explicit triple per residue suffices. The check `5xyz = r(yz + xz + xy)` with `x, y, z > 0` is literally the definition of `Solvable r`, so the appeal to Statements 8 and 1 is not even needed. Holds.

The scope is right: the explicit solutions prove the integers `r`, not the classes `r mod L`, and the statement claims only `n ≤ L`.

## Defects that do not change the verdict

- **Missing certificates.** `py/all_solutions.txt.gz` and `py/uncovered_all.txt`, on which the written proof and `py/verify_all.py` rest, are absent, so `verify_all.py` cannot be run as shipped. `NOTES.md`, cited by Statement 12, is also absent. The claim survives because the programs in the folder regenerate both data sets in about 15 seconds and the regenerated data passes the exact check.
- **Stale comment.** The header of `lean/FiveOverN/Classes.lean` says "uncovered coprime classes mod L: 1406251"; the current figure is 1057268.
- **Not Lean-certified as a whole.** Part (b), and part (a) beyond the bound 1920538621 of Statement 18(c), rest on Python integer arithmetic. The write-up says so openly.

REASON: Every step holds, and I reproduced the full computation from the folder (2740 theorems, 1057268 open residues with smallest 1 and 249614150385601, exact solutions for all 1057267 open residues above 1), although the cited certificate files are missing.
VERDICT: pass
