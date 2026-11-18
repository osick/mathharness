# The comparison: what was measured

Agent program `claude`, model `claude-opus-5-5`, at most $3 and 0.75 h for each side of each problem. Costs are what the program reported.

| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |
|---|---|---|---|---|---|---|---|---|
| integral-cycles-paths | plain | $0.25 | 1 | 1 | 7 | 1 | see result.md | - |
| integral-cycles-paths | harness | $0.86 | 3 | 1 | 18 | 6 | 3 (3 with everything beneath checked) | yes |
| gcd-seventeen | plain | $0.32 | 1 | 1 | 14 | 4 | see result.md | - |
| gcd-seventeen | harness | $0.42 | 2 | 1 | 15 | 0 | 1 (1 with everything beneath checked) | yes |
| factorial-plus-one | plain | $0.31 | 2 | 1 | 11 | 3 | see result.md | - |
| factorial-plus-one | harness | $2.89 | 10 | 5 | 81 | 6 | 6 (4 with everything beneath checked) | no |
| square-root-sequence | plain | $0.17 | 1 | 1 | 4 | 0 | see result.md | - |
| square-root-sequence | harness | $0.46 | 2 | 1 | 11 | 1 | 1 (1 with everything beneath checked) | yes |

What the table cannot say is whether the proofs are right. That is `reading.md`: a person who knows the mathematics reads each side's `result.md` and counts the statements that survive.
