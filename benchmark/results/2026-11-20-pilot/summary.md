# The comparison: what was measured

Agent program `claude`, model `claude-fable-5-2`, at most $100 and 0.75 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | $7.52 | 23 | 1 | 113 | 16 | see result.md | - |
| five-over-n | harness | $6.64 | 10 | 1 | 40 | 10 | 2 (2 with everything beneath checked) | no |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.

## What Lean accepts

Each side's Lean project, built from a clean copy with the given files put back (`score.py`). A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` and with the standard axioms only.

| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | yes | 88 | 88 | 99.9944% | 99.9692% | 341 of 1105920 | 6126120 |
| five-over-n | harness | yes | 31 | 31 | 99.9922% | 99.9595% | 14 of 34560 | 180180 |
