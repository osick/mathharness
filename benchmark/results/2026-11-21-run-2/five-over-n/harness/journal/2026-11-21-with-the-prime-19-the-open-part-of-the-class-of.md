---
kind: note
title: "With the prime 19 the open part of the class of 1 mod 278460 falls from three classes mod 23 to ten classes mod 437 (residues 1, 29, 96, 116, 144, 162, 211, 254, 277, 305), in Lean as solvable_of_mod_278460_one_of_mod_437: 13 identity classes with modulus 19g serve every residue mod 23, 5 with modulus 437g are specific; only n = 1 mod 4, 9, 5, 7 is used. The Lean names are fam_W_r and multiple_of_19, not mod_M_r, so L stays 6404580 and the score is unchanged; python3 code/gen_residual19.py --scored writes the same file with the scored names (L = 121687020, 10 of 21897216 coprime classes left). code/famlib.py now factors with Pollard rho: the search for 19*23 takes 2 seconds instead of ten minutes. The Chinese remainder step in Lean is done without omega on large moduli (dvd_add_of_mod, Nat.lcm_dvd, mod_eq_of_dvd_add): the whole file builds in 5 seconds."
at: "2026-11-21T10:56:07Z"
---
