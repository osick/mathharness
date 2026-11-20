---
kind: definition
title: The 39 residues left over modulo 278460
---
Let $L_1 = 278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, and let $E_1$ be the following set of 39
residues modulo $L_1$:

$$\begin{aligned}
E_1 = \{\, & 1,\ 13861,\ 22681,\ 25201,\ 32761,\ 46621,\ 47881,\ 64261,\ 65521,\ 71821,\ 88201,\ 90721,\ 97021,\\
& 98281,\ 107101,\ 114661,\ 120961,\ 128521,\ 129781,\ 131041,\ 139861,\ 153721,\ 161281,\ 162541,\ 163801,\\
& 172621,\ 194041,\ 195301,\ 196561,\ 219241,\ 221761,\ 228061,\ 235621,\ 238141,\ 243181,\ 259561,\ 260821,\\
& 262081,\ 270901 \,\}.
\end{aligned}$$

## Notes
Every element of $E_1$ is $\equiv 1 \pmod{420}$ and coprime to $L_1$. The set is what
`python3 code/leftover.py 278460` prints: the residue classes modulo $L_1$ that contain no multiple of
$2, 3, 5, 7, 13, 17$ and lie in no class of the four families ([[four-families]]) whose modulus divides $L_1$.
Equivalently: $n \equiv 1 \pmod{1260}$, $n \bmod 13 \in \{1, 2, 3, 7, 9\}$,
$n \bmod 17 \in \{1, 2, 3, 4, 5, 6, 7, 9, 13\}$, without the six pairs
$(n \bmod 13, n \bmod 17) = (2, 13), (3, 4), (3, 9), (7, 4), (9, 2), (9, 4)$.
That every $n \ge 2$ outside these classes is solvable is proved in "Every n outside 39 residue classes
modulo 278460 is solvable". Of the 39 classes, 36 are solvable as well, by residue classes that the search
described here did not see ("Every n outside three residue classes modulo 278460 is solvable"), and so are the
classes $98281$ and $114661$ ("Every n not congruent to 1 modulo 278460 is solvable"); for the class $1$ it is
open.
