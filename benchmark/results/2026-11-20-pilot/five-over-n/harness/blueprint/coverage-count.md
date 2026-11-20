---
kind: computation
title: The 31 classes leave 14 residue classes modulo 180180
check: python3 code/coverage.py
bounds: all 180180 residues s with 0 <= s < 180180, each tested against all 31 pairs (M, r) read from the theorem names mod_M_r in lean/FiveOverN/*.lean
---
Let $\mathcal C$ be the set of the 31 pairs $(M, r)$ of [[covered-classes]]. The least common multiple of
their moduli is $L = 180180 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 13$. Call a residue $s$ with
$0 \le s < L$ *covered* if $s \equiv r \pmod M$ for some $(M, r) \in \mathcal C$. Then exactly 14 residues
are not covered, namely those with

$$s \equiv 1 \pmod{1260} \quad\text{and}\quad s \bmod 143 \in \{1, 5, 14, 27, 31, 53, 70, 83, 92, 105, 109, 122, 131, 135\},$$

that is

$$s \in \{1,\ 27721,\ 32761,\ 49141,\ 60481,\ 65521,\ 76861,\ 81901,\ 93241,\ 109621,\ 131041,\ 147421,\ 158761,\ 175141\}.$$

All 14 are coprime to $L$. Consequently $180166$ of the $180180$ residue classes modulo $L$ are covered (a
share of $1 - 14/180180 \approx 99.9922\,\%$), and $34546$ of the $\varphi(L) = 34560$ classes coprime to $L$
are covered (a share of $1 - 14/34560 \approx 99.9595\,\%$).

## Notes
The script reads the pairs $(M, r)$ from the names of the theorems `mod_M_r` in the Lean files, so it counts
what Lean has proved, and it stops with an error if the uncovered set differs from the one stated here.
The two shares are the two numbers by which `PROBLEM.md` scores the work.

Every integer $n \ge 2$ whose residue modulo $L$ is covered is solvable by [[covered-classes]]. The integers
in the 14 uncovered classes are the subject of [[residual-classes]].
