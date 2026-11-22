# The comparison: what was measured

Agent program `claude`, model `claude-haiku-5-5`, at most $3 and 0.75 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| factorial-plus-one | plain | $0.01 | 1 | 1 | 8 | 3 | see result.md | - |
| factorial-plus-one | harness | $0.57 | 31 | 31 | 372 | 13 | 11 (10 with everything beneath checked) | no |
| gcd-seventeen | plain | $0.02 | 1 | 1 | 18 | 6 | see result.md | - |
| gcd-seventeen | harness | $0.04 | 2 | 1 | 34 | 0 | 2 (2 with everything beneath checked) | yes |
| integral-cycles-paths | plain | $0.01 | 1 | 1 | 11 | 3 | see result.md | - |
| integral-cycles-paths | harness | $0.04 | 2 | 1 | 25 | 0 | 6 (6 with everything beneath checked) | yes |
| square-root-sequence | plain | $0.02 | 2 | 1 | 9 | 4 | see result.md | - |
| square-root-sequence | harness | $0.06 | 3 | 1 | 32 | 0 | 5 (5 with everything beneath checked) | yes |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.
