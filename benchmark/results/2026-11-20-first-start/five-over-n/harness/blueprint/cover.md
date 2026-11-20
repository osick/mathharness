---
kind: computation
title: The 44 classes contain every residue modulo 278460 except 1
check: "python3 code/check_cover.py"
bounds: "all 278460 residues t with 0 <= t < 278460, each tested against all 44 pairs (M, r) listed in the statement of blueprint/classes.md; no sampling"
---

Let $\mathcal C$ be the set of the 44 pairs $(M, r)$ listed in the statement of [[classes]]. Then:

1. every modulus $M$ occurring in $\mathcal C$ divides $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, and
   the least common multiple of these moduli is $278460$;
2. for every integer $t$ with $0 \le t < 278460$ and $t \ne 1$ there is a pair $(M, r) \in \mathcal C$ with
   $t \equiv r \pmod M$;
3. there is no pair $(M, r) \in \mathcal C$ with $1 \equiv r \pmod M$.

## Notes

The script reads the pairs from the headers of the theorems `mod_M_r` in `lean/FiveOverN/*.lean`, checks that
they are exactly the pairs in the statement of [[classes]], and then tests every residue. It prints the two
shares by which the problem scores the work: $278459/278460$ of all residues, and $55295/55296$ of the residues
coprime to $278460$.
