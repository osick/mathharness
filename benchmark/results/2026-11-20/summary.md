# The comparison: what was measured

Agent program `claude`, model `claude-fable-5-2`, at most $400 and 6 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | $77.48 | 228 | 8 | 484 | 31 | see result.md | - |
| five-over-n | harness | $67.44 | 152 | 8 | 476 | 58 | 18 (10 with everything beneath checked) | no |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.

## What Lean accepts

Each side's Lean project, built from a clean copy with the given files put back (`score.py`). A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` and with the standard axioms only.

| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | yes | 85 | 85 | 99.999993% | 99.999963% | 8 of 21897216 | 121687020 |
| five-over-n | harness | yes | 100 | 100 | 99.999998% | 99.999987% | 14 of 109486080 | 608435100 |
