---
kind: question
title: "Up to which least common multiple L may the scored theorems go: 6404580 (now), 32022900 (times 5), 160114500 (times 25), 121687020 (times 19) or 3042175500 (times 475)?"
at: "2026-11-21T12:41:09Z"
blocking: false
---

The proofs exist in Lean for all five; only the names decide what is scored. Classes coprime to L that are not covered: L = 6404580: 3 of 1216512 (now). Times 5, with the five identity classes of modulus 25, 1725, 12075, 36225 named mod_M_r: 6 of 6082560. Times 25, with the fourteen classes that do not use 19: 13 of 30412800. Times 19 (the file Residual19.lean, python3 code/gen_residual19.py --scored): 10 of 21897216. Times 475, everything: 35 of 547430400. A script that walks through all residues modulo L needs time and memory proportional to L; if it does that, times 5 is the cautious step. No class modulo 6404580 can be expected to close without a larger L (see the notes of the open statement on the 35 classes). On an answer the generator code/gen_residual125.py gets the option to write the chosen names.
