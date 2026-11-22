# The reading, done by a referee

Every statement a side presents as proved, read by a fresh referee: `claude`, model `claude-fable-5-2`, read-only, without the earlier reviews, one prompt for both sides (`referee.py`). pass: the referee tried to break it and could not, and found the proof complete. gap: not proved as written. false: a counterexample. A verdict is a reason to look, not the last word.

| Problem | Side | Presented as proved | Shown as resting on an open statement | Pass | Gap | False | Not read | Cost of the reading |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | 24 | it does not say | 24 | 0 | 0 | 0 | $48.03 |
| five-over-n | harness | 18 | 8 | 17 | 1 | 0 | 0 | $26.01 |

## five-over-n, harness side: what the referee did not pass

- **residual-608435100** (Every n at least 2 in fifteen residue classes modulo 608435100 is solvable): gap. The unconditional claim for fourteen of the fifteen classes rests solely on [[residual-fourteen-608435100]], which the project itself labels a conjecture and "the open problem itself"; only the class 377870221 is actually proved.
