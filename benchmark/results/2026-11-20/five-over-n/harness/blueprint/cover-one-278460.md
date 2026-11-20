---
kind: theorem
title: Every n not congruent to 1 modulo 278460 is solvable
uses: [solvable, four-families, cover-three-278460]
lean: FiveOverN.cover_278460_one
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable ([[solvable]]).

## Proof
**Step 1: a solution from a factorisation of $5b^2d + 1$.** Let $b, c, d, m, k$ be positive integers with
$mk = 5b^2d + 1$, and let $n \ge 1$ be an integer with $n + m = 5bcd$. We show that $n$ is solvable. Put
$a = ck - b$. Then
$$am = cmk - bm = c\,(5b^2d + 1) - bm = b\,(5bcd - m) + c = bn + c > 0,$$
and $m > 0$, so $a$ is a positive integer. Moreover $a + b = ck$, and
$$nk + 1 = (5bcd - m)\,k + 1 = 5bcdk - (mk - 1) = 5bcdk - 5b^2d = 5bd\,(ck - b) = 5abd.$$
These are the hypotheses of case (C) of [[four-families]] for the positive integers $a, b, c, d$ and $k$, so $n$
is solvable.

**Step 2: the class $421 \bmod 1190$.** Let $n \ge 1$ with $n \equiv 421 \pmod{1190}$, and write
$n = 1190t + 421$ with an integer $t \ge 0$. Put
$$b = 34t + 13, \qquad c = 1, \qquad d = 7, \qquad m = 34, \qquad k = 1190t^2 + 910t + 174.$$
All five are positive integers. First, $5bcd = 35\,(34t + 13) = 1190t + 455 = n + m$. Second,
$$5b^2d + 1 = 35\,(34t + 13)^2 + 1 = 35\,(1156t^2 + 884t + 169) + 1 = 40460t^2 + 30940t + 5916
= 34\,(1190t^2 + 910t + 174) = mk.$$
By Step 1, $n$ is solvable. (Here $a = ck - b = 1190t^2 + 876t + 161$.)

**Step 3: the class $701 \bmod 1190$.** Let $n \ge 1$ with $n \equiv 701 \pmod{1190}$, and write
$n = 1190t + 701$ with an integer $t \ge 0$. Put
$$b = 34t + 21, \qquad c = 1, \qquad d = 7, \qquad m = 34, \qquad k = 1190t^2 + 1470t + 454.$$
All five are positive integers. First, $5bcd = 35\,(34t + 21) = 1190t + 735 = n + m$. Second,
$$5b^2d + 1 = 35\,(34t + 21)^2 + 1 = 35\,(1156t^2 + 1428t + 441) + 1 = 40460t^2 + 49980t + 15436
= 34\,(1190t^2 + 1470t + 454) = mk.$$
By Step 1, $n$ is solvable. (Here $a = ck - b = 1190t^2 + 1436t + 433$.)

**Step 4: conclusion.** Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$, and put $e = n \bmod 278460$. If
$e \notin \{98281, 114661\}$, then $e \notin \{1, 98281, 114661\}$ and $n$ is solvable by
[[cover-three-278460]]. Now $278460 = 1190 \cdot 234$, so $n \equiv e \pmod{1190}$. If $e = 98281$, then
$n \equiv 98281 = 1190 \cdot 82 + 701 \equiv 701 \pmod{1190}$ and $n$ is solvable by Step 3. If $e = 114661$,
then $n \equiv 114661 = 1190 \cdot 96 + 421 \equiv 421 \pmod{1190}$ and $n$ is solvable by Step 2.

## Notes
`python3 code/gen_one.py` checks Steps 2 to 4 with exact integers (the two polynomial identities coefficient
by coefficient, and the solutions themselves for $t < 200$); with `--write` it also writes
`lean/FiveOverN/One278460.lean`. That file holds the theorems `mod_1190_421` and `mod_1190_701` in the form
the problem asks for, and `cover_278460_one`. As $1190 = 2 \cdot 5 \cdot 7 \cdot 17$ divides $278460$, the
least common multiple of the moduli stays $278460$.

In the scoring this raises the share of the primes proved solvable from $1 - 3/55296$ to
$1 - 1/55296 \approx 99.9982\%$, and the share of all integers to $1 - 1/278460$. One residue class modulo
$278460$ is left, the class of $1$, and no identity for a residue class can contain it (it would solve
$n = 1$). This is the result that R. K. Guy, *Unsolved Problems in Number Theory*, section D11, attributes to
B. M. Stewart (solvable for all $n$ not of the form $278460k + 1$); I have not seen Stewart's proof, the proof
above is this project's own.

**The identity.** The two classes are much larger than the two residues they were needed for: every $n$ with
$n \equiv 1 \pmod{70}$ and $n \equiv \pm 4 \pmod{17}$ is solvable, by
$$\frac5n = \frac1{abdn} + \frac1{acd} + \frac1{bcd}, \qquad b = \frac{n + 34}{35},\quad c = 1,\quad d = 7,\quad
k = \frac{35b^2 + 1}{34},\quad a = k - b .$$
It works because $n \equiv \pm 4 \pmod{17}$ and $n \equiv 1 \pmod{70}$ make $b \equiv \pm 13 \pmod{34}$, and
$\pm 13$ are the square roots of $-1$ modulo $34$, so that $34 \mid 35b^2 + 1$.

**The seventh linear cut.** In general: fix $c, d, m$ and a residue $b_0$ with $5db_0^2 \equiv -1 \pmod m$;
then every $n \equiv 5cd\,b_0 - m \pmod{5cdm}$ is solvable, with $b = (n + m)/(5cd)$ linear in $n$ and
$k = (5db^2 + 1)/m$, $a = ck - b$ quadratic. The notes of "Every n outside three residue classes modulo
278460 is solvable" count six ways to make $n$ linear in a parameter $t$ while the other letters are
polynomials in $t$, and suggest that there are no more. That count is wrong: it overlooked this one. The
count again, for $nk + 1 = 5abd$, $a + b = ck$ with $\deg a \ge \deg b$: comparing degrees gives
$\deg b + \deg c + \deg d = 1$ and $\deg a = \deg c + \deg k$, and $k\,(5bcd - n) = 5b^2d + 1$ bounds
$\deg k$. So $d$ is linear ($\deg k = 0$: case (C) with $a, b, k$ fixed; $\deg k = 1$: case (D)), or $c$ is
linear ($\deg k = 0$: Step 1 with $b, d, k$ fixed), or $b$ is linear: then $5b^2d + 1$ is a quadratic without
rational roots, so $5bcd - n$ is a constant $m$ and $\deg k = 2$ - the cut above. For
$n + k = 5abd$, $a + b = ck$ the same count gives three cuts, as before. This is still a heuristic, not a
statement of the blueprint.

**What a further prime $q$ in the modulus buys now** (exploration `python3 code/explore_seven.py q`, exact
arithmetic, unchecked): the residues modulo $q$ that the seven kinds of classes with modulus dividing
$278460\,q$ leave inside the class $1 \bmod 278460$:

| $q$ | left inside $1 \bmod 278460$ | |
|---|---|---|
| $11$ | $1, 3, 4, 5, 9, 10$ | 6 of 10 |
| $19$ | $1, 2, 7, 10, 11$ | 5 of 18 |
| $23$ | $1, 4, 6$ | 3 of 22 |
| $29$ | $1, 2, 5, 6, 8, 11, 15, 18, 21, 22$ | 10 of 28 |
| $43$ | $1, 2, 5, 10, 13, 20, 22, 26, 28$ | 9 of 42 |

($31$: 18 of 30; $37$: 21 of 36; $41$: 20 of 40; $47$: 17 of 46.) For $q = 19, 29, 43, 47$ some of the residues
are covered by the seventh kind only.
