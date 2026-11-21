# The comparison: what was measured

Agent program `claude`, model `claude-fable-5-2`, at most $400 and 6 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | $87.68 | 244 | 8 | 605 | 41 | see result.md | - |
| five-over-n | harness | $64.34 | 215 | 10 | 424 | 42 | 14 (14 with everything beneath checked) | no |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.

## What Lean accepts

Each side's Lean project, built from a clean copy with the given files put back (`score.py`). A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` and with the standard axioms only.

| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | yes | 69 | 69 | 99.999981% | 99.999901% | 6 of 6082560 | 32022900 |
| five-over-n | harness | yes | 67 | 67 | 99.999953% | 99.999753% | 3 of 1216512 | 6404580 |
