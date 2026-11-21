---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless its residue modulo 29 is one of 10
uses: [solvable, type-one, type-two]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_29
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $29$ is not one of the
$10$ numbers $1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $29$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $29$, so
$0 \le a \le 28$ and $a$ is none of $1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$.

**The case $a = 0$.** Then $n = 29k$ with an integer $k \ge 1$. Put $x = 6k$, $y = 175k$,
$z = 30450k$; these are positive integers. Now $5 \cdot 6 \cdot 175 \cdot 30450 = 159862500$ and
$175 \cdot 30450 + 6 \cdot 30450 + 6 \cdot 175 = 5512500$ with $29 \cdot 5512500 = 159862500$, so

$$5xyz = 159862500\,k^3 = 29k \cdot 5512500\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $18$ numbers from $1$ to $28$ other than
$1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 29 g$, and $g$ divides $278460$ (the values of $g$ that occur are $1$, $5$, $6 = 2 \cdot 3$, $10 = 2 \cdot 5$, $15 = 3 \cdot 5$, $30 = 2 \cdot 3 \cdot 5$, $210 = 2 \cdot 3 \cdot 5 \cdot 7$); so $g$ is coprime to
  $29$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{29}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{29}$. As $g$ and $29$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 3$ (type one): $n = 290k + 61$, $c_1 t = (2)(145k^2 + 90k + 14) = 290k^2 + 180k + 28 = (29k + 9) + (290k^2 + 151k + 19) = c_2 + s$, and $nt + 1 = (290k + 61)(145k^2 + 90k + 14) + 1 = 42050k^3 + 34945k^2 + 9550k + 855 = 5 \cdot (29k + 9) \cdot (1) \cdot (290k^2 + 151k + 19) = 5 c_2 q s$. In the row $a = 9$ (type two): $n = 29k + 9$ and $ns + c_1 + c_2 = (29k + 9)(3) + (2) + (3k + 1) = 90k + 30 = 5 \cdot (2) \cdot (3k + 1) \cdot (1) \cdot (3) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 290 | 10 | 61 | one | $2$ | $29k + 9$ | $1$ | $145k^2 + 90k + 14$ | $290k^2 + 151k + 19$ |
| 4 | 6090 | 210 | 3571 | one | $7$ | $174k + 107$ | $1$ | $870k^2 + 1070k + 329$ | $6090k^2 + 7316k + 2196$ |
| 7 | 435 | 15 | 181 | one | $k + 1$ | $87$ | $1$ | $149$ | $149k + 62$ |
| 9 | 29 | 1 | 9 | two | $2$ | $3k + 1$ | $1$ |  | $3$ |
| 10 | 435 | 15 | 271 | one | $3$ | $29k + 20$ | $1$ | $145k^2 + 200k + 69$ | $435k^2 + 571k + 187$ |
| 12 | 870 | 30 | 331 | one | $1$ | $29k + 12$ | $6$ | $870k^2 + 720k + 149$ | $870k^2 + 691k + 137$ |
| 13 | 29 | 1 | 13 | two | $3$ | $2k + 1$ | $1$ |  | $2$ |
| 14 | 29 | 1 | 14 | two | $1$ | $2k + 1$ | $3$ |  | $2$ |
| 16 | 145 | 5 | 16 | one | $1$ | $29k + 9$ | $1$ | $145k^2 + 90k + 14$ | $145k^2 + 61k + 5$ |
| 17 | 870 | 30 | 481 | one | $1$ | $29k + 17$ | $6$ | $870k^2 + 1020k + 299$ | $870k^2 + 991k + 282$ |
| 19 | 29 | 1 | 19 | two | $1$ | $3k + 2$ | $2$ |  | $3$ |
| 20 | 174 | 6 | 49 | two | $5$ | $7k + 2$ | $1$ |  | $7$ |
| 23 | 29 | 1 | 23 | two | $6$ | $k + 1$ | $1$ |  | $1$ |
| 24 | 29 | 1 | 24 | two | $1$ | $6k + 5$ | $1$ |  | $6$ |
| 25 | 435 | 15 | 286 | one | $k + 1$ | $87$ | $1$ | $254$ | $254k + 167$ |
| 26 | 29 | 1 | 26 | two | $3$ | $k + 1$ | $2$ |  | $1$ |
| 27 | 29 | 1 | 27 | two | $2$ | $k + 1$ | $3$ |  | $1$ |
| 28 | 29 | 1 | 28 | two | $1$ | $k + 1$ | $6$ |  | $1$ |

## Notes
The proof uses less than $n \equiv 1 \pmod{278460}$: only $n \equiv 1$ modulo $4$, $9$, $5$, $7$.

The $10$ residues left are those for which the search (`code/famlib.py`, the seven one-parameter
families of the two solution types) found no family class with modulus $29 g$, $g$ dividing $278460$.
That is a statement about one search, not a proof that these residues cannot be reached; identities whose
modulus also contains $19$, $23$ or a higher power of $5$ reach some of them for part of the $n$.

In Lean (`lean/FiveOverN/ResidualP29.lean`, written by `python3 code/gen_residual_prime.py 29`, which
also wrote this proof and its table): every row is a theorem `fam_W_ρ`, `multiple_of_29` is the case
$a = 0$, `solvable_of_mod_29` is the case distinction, and `solvable_of_mod_278460_one_of_mod_29` is the
statement. The theorems are not named `mod_M_r`, so they do not enter the least common multiple $L$ of the
scored moduli.
