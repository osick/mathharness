---
kind: question
title: "How large may L, the least common multiple of the moduli of the theorems mod_M_r, become before the scoring script can no longer compute the two shares?"
at: "2026-11-20T16:19:18Z"
blocking: false
---

Every further prime factor in the moduli (23, 29, 19, 47, 43, 37, ...) lets the identity families cover a fixed further share of the class 1 mod 420, so the share of the primes proved solvable grows with L. With moduli dividing 278460 the share is 1 - 39/55296; with 278460*19*23*29 (about 3.5e9) it would be roughly 1 - 39*0.22/55296. If the script enumerates the classes mod L, L must stay small (say below 1e7) and the work should stop at 278460 or one more prime; if it counts by the Chinese remainder theorem, many more primes can be added and the work should go there. Until answered, the work keeps L at 278460 or a small multiple.
