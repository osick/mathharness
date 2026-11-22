# The reading, done by a referee

Every statement a side presents as proved, read by a fresh referee: `claude`, model `claude-fable-5-2`, read-only, without the earlier reviews, one prompt for both sides (`referee.py`). pass: the referee tried to break it and could not, and found the proof complete. gap: not proved as written. false: a counterexample. A verdict is a reason to look, not the last word.

| Problem | Side | Presented as proved | Shown as resting on an open statement | Pass | Gap | False | Not read | Cost of the reading |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | 21 | it does not say | 20 | 0 | 1 | 0 | $42.97 |
| five-over-n | harness | 14 | 0 | 14 | 0 | 0 | 0 | $15.73 |

## five-over-n, plain side: what the referee did not pass

- **Remark (after Statement 4)** (Exactly these seven families arise from one polynomial identity): false. Step (iii) concludes "Ic" without showing X ≡ X₀ (mod c₀); when 4 | c₀ this fails, and 1361 mod 3040 (w = 19, h = 1, c₀ = 64, X = 32q + 15) comes from one polynomial identity but lies in no single class of the seven families.
