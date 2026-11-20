---
kind: theorem
title: Every n in the 39 residue classes modulo 278460 is solvable
uses: [solvable, leftover-278460, cover-three-278460, residual-three-278460]
---
Let $L_1 = 278460$ and $E_1$ be as in [[leftover-278460]]. Every integer $n \ge 2$ with
$n \bmod L_1 \in E_1$ is solvable ([[solvable]]).

## Proof
Let $n \ge 2$ with $n \bmod L_1 \in E_1$. The residue $n \bmod L_1$ either is not in $\{1, 98281, 114661\}$ or
is in it. In the first case $n$ is solvable by [[cover-three-278460]], in the second case by
[[residual-three-278460]].

## Notes
The proof is conditional on [[residual-three-278460]], which in turn rests on the open problem itself (the
class $1 \bmod 278460$, "Every n at least 2 congruent to 1 modulo 278460 is solvable"). What is proved
unconditionally: 36 of the 39 classes are solvable by [[cover-three-278460]], by ten residue classes that come
from one of the four families with a different parameter growing, and two more, $98281$ and $114661$, by
"Every n not congruent to 1 modulo 278460 is solvable"; so 38 of the 39. The hypothesis
$n \bmod L_1 \in E_1$ is not used; this statement only passes the question on from 39 classes to three.

**What larger moduli bought with the four families alone** (fixed small parameters; exploration with
`code/explore_moduli.py`, exact arithmetic, unchecked): among the residue classes coprime to $L$, the family
classes with modulus dividing $L$ leave

| $L$ | coprime classes | left over |
|---|---|---|
| $420$ | 96 | 1 |
| $5460 = 420 \cdot 13$ | 1152 | 5 |
| $7140 = 420 \cdot 17$ | 1536 | 9 |
| $278460 = 420 \cdot 3 \cdot 13 \cdot 17$ | 55296 | 39 |
| $835380 = 278460 \cdot 3$ | 165888 | 97 |

With the classes of [[cover-three-278460]] the row for $278460$ reads 3 instead of 39, and with the two
classes modulo $1190$ of "Every n not congruent to 1 modulo 278460 is solvable" it reads 1.
