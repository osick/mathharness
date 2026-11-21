# The comparison: what was measured

Agent program `claude`, model `claude-fable-5-2`, at most $400 and 6 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | $79.50 | 233 | 8 | 620 | 36 | see result.md | - |
| five-over-n | harness | $79.80 | 126 | 9 | 370 | 38 | 13 (10 with everything beneath checked) | no |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.

## What Lean accepts

Each side's Lean project, built from a clean copy with the given files put back (`score.py`). A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` and with the standard axioms only.

| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | yes | 2740 | 2740 | 100.000000% | 100.000000% | 1057268 of 107462538999889920000 | 774761126061499176600 |
| five-over-n | harness | yes | 85 | 85 | 99.999985% | 99.999918% | 18 of 21897216 | 121687020 |
