---
kind: question
title: "Does the scoring script cope with a large least common multiple L of the moduli? Each further prime in the moduli multiplies L by that prime."
at: "2026-11-21T10:33:57Z"
blocking: false
---

L is now 6404580 = 278460*23, with three classes coprime to L left. The next primes by effect are 19 (would leave 10 of 396 classes over 1 mod 278460 with L = 121687020) and 43 (L about 5.2e9 with both). If the script enumerates the residues modulo L, such an L may be out of its reach; if it does not, further primes can be added without limit, each one a Lean file written by code/gen_residual.py. Until this is answered I keep L small: yes means go on with 19, 43 and further primes; no means stop at a bound you name and work on the obstruction instead.
