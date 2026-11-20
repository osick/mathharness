# The comparison: what was measured

Agent program `claude`, model `claude-fable-5-2`, at most $400 and 6 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| five-over-n | harness | $13.08 | 19 | 1 | 85 | 11 | 5 (5 with everything beneath checked) | yes | 1 of 8 cycles done, go on with --resume

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.

## What Lean accepts

Each side's Lean project, built from a clean copy with the given files put back (`score.py`). A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` and with the standard axioms only.

| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |
|---|---|---|---|---|---|---|---|---|
| five-over-n | harness | yes | 44 | 44 | 99.9996% | 99.9982% | 1 of 55296 | 278460 |
