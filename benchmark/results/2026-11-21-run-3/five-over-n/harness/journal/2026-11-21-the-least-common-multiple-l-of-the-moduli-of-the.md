---
kind: question
title: "The least common multiple L of the moduli of the Lean results is now 121687020 = 278460*23*19, and every further layer multiplies it (by 5 for the modulus 25, by 43, by 29, ...). Does the scoring script cope with an L of 10^9 to 10^11, or should the layers stop at some size of L?"
at: "2026-11-21T15:38:31Z"
blocking: false
---

PROBLEM.md says the two shares are computed over the residue classes modulo L. If the script enumerates the classes one by one, the layers after 19 make it slow (L = 608435100 after the modulus 25, about 2.6*10^10 after 43) and could cost the whole score. If it computes the shares by lifting or by inclusion-exclusion there is no limit. Yes, it copes: continue with the layers 25, 43, 29 inside the eighteen classes that are left. No: stop adding moduli and spend the time on the write-up instead, or on a second identity for classes already covered. The work goes on with the layer for 25 in the meantime.
