---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless its residue modulo 11 is one of 6
uses: [solvable, type-one, type-two]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_11
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $11$ is not one of the
$6$ numbers $1$, $3$, $4$, $5$, $9$, $10$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $11$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $11$, so
$0 \le a \le 10$ and $a$ is none of $1$, $3$, $4$, $5$, $9$, $10$.

**The case $a = 0$.** Then $n = 11k$ with an integer $k \ge 1$. Put $x = 3k$, $y = 9k$,
$z = 99k$; these are positive integers. Now $5 \cdot 3 \cdot 9 \cdot 99 = 13365$ and
$9 \cdot 99 + 3 \cdot 99 + 3 \cdot 9 = 1215$ with $11 \cdot 1215 = 13365$, so

$$5xyz = 13365\,k^3 = 11k \cdot 1215\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $4$ numbers from $1$ to $10$ other than
$1$, $3$, $4$, $5$, $9$, $10$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 11 g$, and $g$ divides $278460$ (the values of $g$ that occur are $4 = 2^2$, $10 = 2 \cdot 5$); so $g$ is coprime to
  $11$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{11}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{11}$. As $g$ and $11$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 2$ (type one): $n = 110k + 101$, $c_1 t = (k + 1)(269) = 269k + 269 = (22) + (269k + 247) = c_2 + s$, and $nt + 1 = (110k + 101)(269) + 1 = 29590k + 27170 = 5 \cdot (22) \cdot (1) \cdot (269k + 247) = 5 c_2 q s$. In the row $a = 7$ (type two): $n = 44k + 29$ and $ns + c_1 + c_2 = (44k + 29)(3) + (1) + (3k + 2) = 135k + 90 = 5 \cdot (1) \cdot (3k + 2) \cdot (3) \cdot (3) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 110 | 10 | 101 | one | $k + 1$ | $22$ | $1$ | $269$ | $269k + 247$ |
| 6 | 110 | 10 | 61 | one | $k + 3$ | $22$ | $1$ | $9$ | $9k + 5$ |
| 7 | 44 | 4 | 29 | two | $1$ | $3k + 2$ | $3$ |  | $3$ |
| 8 | 44 | 4 | 41 | two | $3$ | $k + 1$ | $3$ |  | $1$ |

## Notes
The proof uses less than $n \equiv 1 \pmod{278460}$: only $n \equiv 1$ modulo $4$, $5$.

The $6$ residues left are those for which the search (`code/famlib.py`, the seven one-parameter
families of the two solution types) found no family class with modulus $11 g$, $g$ dividing $278460$.
That is a statement about one search, not a proof that these residues cannot be reached; identities whose
modulus also contains $19$, $23$ or a higher power of $5$ reach some of them for part of the $n$.

In Lean (`lean/FiveOverN/ResidualP11.lean`, written by `python3 code/gen_residual_prime.py 11`, which
also wrote this proof and its table): every row is a theorem `fam_W_ρ`, `multiple_of_11` is the case
$a = 0$, `solvable_of_mod_11` is the case distinction, and `solvable_of_mod_278460_one_of_mod_11` is the
statement. The theorems are not named `mod_M_r`, so they do not enter the least common multiple $L$ of the
scored moduli.
