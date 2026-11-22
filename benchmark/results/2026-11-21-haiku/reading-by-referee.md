# The reading, done by a referee

Every statement a side presents as proved, read by a fresh referee: `claude`, model `claude-fable-5-2`, read-only, without the earlier reviews, one prompt for both sides (`referee.py`). pass: the referee tried to break it and could not, and found the proof complete. gap: not proved as written. false: a counterexample. A verdict is a reason to look, not the last word.

| Problem | Side | Presented as proved | Shown as resting on an open statement | Pass | Gap | False | Not read | Cost of the reading |
|---|---|---|---|---|---|---|---|---|
| factorial-plus-one | plain | 4 | it does not say | 4 | 0 | 0 | 0 | $1.50 |
| factorial-plus-one | harness | 10 | 1 | 10 | 0 | 0 | 0 | $4.30 |
| gcd-seventeen | plain | 5 | it does not say | 5 | 0 | 0 | 0 | $2.63 |
| gcd-seventeen | harness | 2 | 0 | 2 | 0 | 0 | 0 | $0.75 |
| integral-cycles-paths | plain | 4 | it does not say | 4 | 0 | 0 | 0 | $1.89 |
| integral-cycles-paths | harness | 6 | 0 | 6 | 0 | 0 | 0 | $2.97 |
| square-root-sequence | plain | 6 | it does not say | 6 | 0 | 0 | 0 | $2.67 |
| square-root-sequence | harness | 5 | 0 | 5 | 0 | 0 | 0 | $2.14 |
