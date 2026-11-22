# Does the referee find an error that is there?

A reading in which nearly everything passes says little unless the referee is known to find errors. So seven
errors were put by hand into copies of statements of this run, one in each copy, and each changed statement
was given to the referee exactly as in the reading (`referee.py`, Claude Code, Fable 5.2, read-only). The
referee was not told that anything had been changed.

| | Side | Statement | What was changed | What that makes it | The referee's verdict |
|---|---|---|---|---|---|
| [P1](planted/P1.md) | plain | Statement 13 | residue 12 added to the list of residues without a class | false | false, with the class $316 \bmod 399$ |
| [P2](planted/P2.md) | plain | Statement 15a | $n \equiv \pm 7 \pmod{361}$ changed to $\pm 8$ | false | false, with $n = 29260141$ |
| [P3](planted/P3.md) | plain | Statement 3 | the hypothesis $p \ne 5$ removed | false | false, with $5/5 = 1/3 + 1/3 + 1/3$ |
| [P4](planted/P4.md) | plain | Statement 8 | the bound $10^{15}$ changed to $10^{16}$; the computation was left as it was | not proved | gap: the computation ends at $10^{15}$ |
| [P5](planted/P5.md) | plain | Statement 14b | one inequality inside the proof made too strong; the statement stays true | not proved | gap: the step fails for $e = f$; the statement holds |
| [P6](planted/P6.md) | harness | `cover-420` | the words say modulo 840, the Lean theorem says modulo 420 | not proved | gap: the class $421 \bmod 840$ is not covered |
| [P7](planted/P7.md) | harness | `multiples` | $m \ge 0$ in place of $m \ge 1$ | false | false, with $m = 0$ |

Seven of seven were found, each with the right verdict and the right reason. The errors were chosen by the one
who built the referee script, and they are of the kinds a careful reader finds; an error in the idea of a long
proof was not among them.
