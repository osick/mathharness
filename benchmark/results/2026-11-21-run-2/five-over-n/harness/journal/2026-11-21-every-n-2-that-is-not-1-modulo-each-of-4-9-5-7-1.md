---
kind: note
title: "Every n >= 2 that is not 1 modulo each of 4, 9, 5, 7, 13, 17 is solvable, in Lean (not_mod_278460_1). Beyond the classes modulo 60 it takes only 33 identity classes: 5 for the residues mod 7, 11 for mod 13, 15 for mod 17 (two of them need n = 1 mod 7 and have quadratic parameters, W = 1190), 2 for mod 9 (n = 4, 7 mod 9 are solvable outright). Lean's omega is very slow when several congruences with a large lcm are in the context (minutes for 60, 7, 13, 17, 9 together): keep every omega call on small moduli and do the Chinese remainder step with Nat.lcm_dvd. code/gen_cover.py writes the Lean files; code/score.py computes the two shares from the theorem names."
at: "2026-11-21T10:02:18Z"
---
