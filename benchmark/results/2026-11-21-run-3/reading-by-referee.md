# The reading, done by a referee

Every statement a side presents as proved, read by a fresh referee: `claude`, model `claude-fable-5-2`, read-only, without the earlier reviews, one prompt for both sides (`referee.py`). pass: the referee tried to break it and could not, and found the proof complete. gap: not proved as written. false: a counterexample. A verdict is a reason to look, not the last word.

| Problem | Side | Presented as proved | Shown as resting on an open statement | Pass | Gap | False | Not read | Cost of the reading |
|---|---|---|---|---|---|---|---|---|
| five-over-n | plain | 26 | it does not say | 23 | 3 | 0 | 0 | $22.46 |
| five-over-n | harness | 13 | 3 | 10 | 3 | 0 | 0 | $8.68 |

## five-over-n, plain side: what the referee did not pass

- **Statement 15** (Divisor ≡ 4 mod 5 of n+1; provable share tends to 1): gap. Part (a) and the finite counting in (b) are correct, but "both products tend to 0" (hence "share exceeds 1 − ε") rests entirely on the divergence of Σ 1/q over primes q ≡ 4 (mod 5), a literature result (Dirichlet) with no proof and no source in the folder.
- **Statement 19** (Non-solvable n and non-solvable primes have density zero): gap. Part (a) is complete, but part (b) rests on the prime number theorem for arithmetic progressions, which is neither proved in the write-up nor present as a source in the folder.
- **Statement 22** (Unbounded scans of sub-levels: new classes, levels exhausted): gap. Every claim was independently reproduced, but the written proof of (b)/(d) rests on step.py's exhaustiveness, which depends on an uncertified 12-base Miller–Rabin test (applied up to 1.16·10²⁷), and on scan files absent from the folder.

## five-over-n, harness side: what the referee did not pass

- **residual-23** (The class 1 modulo 278460 with residue 1, 4, 6 or 12 modulo 23): gap. The case analysis is correct, but case 3 (eighteen pairs of residues mod 23 and 19) rests solely on [[residual-19]], which the project itself labels an open conjecture with no proof and no Lean theorem, so the statement as written is unproved.
- **residual-class** (The class 1 modulo 278460): gap. The deduction is valid bookkeeping, but case 2 rests through [[residual-23]] on [[residual-19]], an open conjecture with no proof and no Lean theorem, as the file's own notes admit, so the statement is not proved as presented.
- **main** (Every n at least 2 is solvable): gap. The proof's second case rests on `residual-class`, which by the project's own text is unproved because it reduces to the open conjecture `residual-19` (eighteen classes modulo 121687020), so the statement is established only conditionally.
