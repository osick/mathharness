---
kind: question
title: "How large may the least common multiple L of the moduli of the theorems mod_M_r become before the scoring script has trouble enumerating the residues modulo L?"
at: "2026-11-20T16:00:14Z"
blocking: false
---

The goal at L = 278460 is done (only the class of 1 is left). Each further prime in the modulus removes part of that class: with 11 the unsolved share of the residues coprime to L drops from 1/55296 to 6/552960, and L becomes 3063060; with 11, 19, 23, 29 together L would be about 3.9e10. If the script enumerates all residues, a large L could make it fail and then nothing counts. Without an answer I will keep L below about 10^8 (the primes 11 and 19 or 23), which is safe for a plain enumeration.
