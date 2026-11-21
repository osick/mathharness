---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless its residue modulo 43 is one of 9
uses: [solvable, type-one, type-two]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_43
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $43$ is not one of the
$9$ numbers $1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $43$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $43$, so
$0 \le a \le 42$ and $a$ is none of $1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$.

**The case $a = 0$.** Then $n = 43k$ with an integer $k \ge 1$. Put $x = 9k$, $y = 194k$,
$z = 75078k$; these are positive integers. Now $5 \cdot 9 \cdot 194 \cdot 75078 = 655430940$ and
$194 \cdot 75078 + 9 \cdot 75078 + 9 \cdot 194 = 15242580$ with $43 \cdot 15242580 = 655430940$, so

$$5xyz = 655430940\,k^3 = 43k \cdot 15242580\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $33$ numbers from $1$ to $42$ other than
$1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 43 g$, and $g$ divides $278460$ (the values of $g$ that occur are $3$, $5$, $10 = 2 \cdot 5$, $15 = 3 \cdot 5$, $18 = 2 \cdot 3^2$, $30 = 2 \cdot 3 \cdot 5$, $68 = 2^2 \cdot 17$, $90 = 2 \cdot 3^2 \cdot 5$, $170 = 2 \cdot 5 \cdot 17$, $195 = 3 \cdot 5 \cdot 13$, $315 = 3^2 \cdot 5 \cdot 7$, $390 = 2 \cdot 3 \cdot 5 \cdot 13$); so $g$ is coprime to
  $43$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{43}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{43}$. As $g$ and $43$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 3$ (type one): $n = 7310k + 7141$, $c_1 t = (k + 1)(31619) = 31619k + 31619 = (731) + (31619k + 30888) = c_2 + s$, and $nt + 1 = (7310k + 7141)(31619) + 1 = 231134890k + 225791280 = 5 \cdot (731) \cdot (2) \cdot (31619k + 30888) = 5 c_2 q s$. In the row $a = 4$ (type two): $n = 774k + 649$ and $ns + c_1 + c_2 = (774k + 649)(31) + (5) + (31k + 26) = 24025k + 20150 = 5 \cdot (5) \cdot (31k + 26) \cdot (1) \cdot (31) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 7310 | 170 | 7141 | one | $k + 1$ | $731$ | $2$ | $31619$ | $31619k + 30888$ |
| 4 | 774 | 18 | 649 | two | $5$ | $31k + 26$ | $1$ |  | $31$ |
| 6 | 3870 | 90 | 1081 | one | $k + 1$ | $129$ | $6$ | $179$ | $179k + 50$ |
| 7 | 2924 | 68 | 953 | two | $65$ | $3k + 1$ | $3$ |  | $3$ |
| 8 | 8385 | 195 | 3706 | one | $1$ | $129k + 59$ | $13$ | $8385k^2 + 7670k + 1754$ | $8385k^2 + 7541k + 1695$ |
| 9 | 645 | 15 | 181 | one | $1$ | $129k + 62$ | $1$ | $645k^2 + 620k + 149$ | $645k^2 + 491k + 87$ |
| 11 | 774 | 18 | 613 | two | $31$ | $5k + 4$ | $1$ |  | $5$ |
| 12 | 8385 | 195 | 7021 | one | $13$ | $129k + 110$ | $1$ | $645k^2 + 1100k + 469$ | $8385k^2 + 14171k + 5987$ |
| 14 | 430 | 10 | 401 | two | $1$ | $86$ | $k + 1$ |  | $3$ |
| 15 | 129 | 3 | 58 | two | $13$ | $2k + 1$ | $1$ |  | $2$ |
| 16 | 16770 | 390 | 1951 | one | $2$ | $129k + 16$ | $13$ | $8385k^2 + 2080k + 129$ | $16770k^2 + 4031k + 242$ |
| 17 | 129 | 3 | 103 | two | $26$ | $k + 1$ | $1$ |  | $1$ |
| 18 | 1290 | 30 | 61 | one | $2$ | $129k + 19$ | $1$ | $645k^2 + 190k + 14$ | $1290k^2 + 251k + 9$ |
| 19 | 215 | 5 | 191 | one | $k + 1$ | $1$ | $43$ | $9$ | $9k + 8$ |
| 21 | 129 | 3 | 64 | two | $1$ | $2k + 1$ | $13$ |  | $2$ |
| 23 | 129 | 3 | 109 | two | $2$ | $13k + 11$ | $1$ |  | $13$ |
| 24 | 16770 | 390 | 8581 | one | $26$ | $129k + 67$ | $1$ | $645k^2 + 670k + 174$ | $16770k^2 + 17291k + 4457$ |
| 25 | 1290 | 30 | 541 | one | $2$ | $129k + 67$ | $1$ | $645k^2 + 670k + 174$ | $1290k^2 + 1211k + 281$ |
| 27 | 16770 | 390 | 8971 | one | $2$ | $129k + 70$ | $13$ | $8385k^2 + 9100k + 2469$ | $16770k^2 + 18071k + 4868$ |
| 29 | 7310 | 170 | 4931 | one | $k + 5$ | $731$ | $2$ | $169$ | $169k + 114$ |
| 30 | 13545 | 315 | 13231 | one | $k + 1$ | $387$ | $7$ | $16694$ | $16694k + 16307$ |
| 31 | 8385 | 195 | 3901 | one | $13$ | $129k + 62$ | $1$ | $645k^2 + 620k + 149$ | $8385k^2 + 7931k + 1875$ |
| 32 | 215 | 5 | 161 | one | $k + 1$ | $1$ | $43$ | $4$ | $4k + 3$ |
| 33 | 13545 | 315 | 10396 | one | $k + 2$ | $387$ | $7$ | $314$ | $314k + 241$ |
| 34 | 215 | 5 | 206 | one | $k + 1$ | $1$ | $43$ | $24$ | $24k + 23$ |
| 35 | 8385 | 195 | 7216 | one | $1$ | $129k + 113$ | $13$ | $8385k^2 + 14690k + 6434$ | $8385k^2 + 14561k + 6321$ |
| 36 | 3870 | 90 | 3691 | one | $k + 1$ | $129$ | $6$ | $2789$ | $2789k + 2660$ |
| 37 | 2924 | 68 | 2789 | two | $3$ | $65k + 62$ | $3$ |  | $65$ |
| 38 | 129 | 3 | 124 | two | $1$ | $26k + 25$ | $1$ |  | $26$ |
| 39 | 215 | 5 | 211 | one | $k + 1$ | $1$ | $43$ | $54$ | $54k + 53$ |
| 40 | 430 | 10 | 341 | one | $3$ | $1$ | $29k + 23$ | $29$ | $86$ |
| 41 | 129 | 3 | 127 | two | $2$ | $k + 1$ | $13$ |  | $1$ |
| 42 | 215 | 5 | 171 | one | $1$ | $1$ | $44k + 35$ | $44$ | $43$ |

## Notes
The proof uses all of $n \equiv 1 \pmod{278460}$: each of $4$, $9$, $5$, $7$, $13$, $17$ shares a factor with
the number $g$ of some row.

The $9$ residues left are those for which the search (`code/famlib.py`, the seven one-parameter
families of the two solution types) found no family class with modulus $43 g$, $g$ dividing $278460$.
That is a statement about one search, not a proof that these residues cannot be reached; identities whose
modulus also contains $19$, $23$ or a higher power of $5$ reach some of them for part of the $n$.

In Lean (`lean/FiveOverN/ResidualP43.lean`, written by `python3 code/gen_residual_prime.py 43`, which
also wrote this proof and its table): every row is a theorem `fam_W_ρ`, `multiple_of_43` is the case
$a = 0$, `solvable_of_mod_43` is the case distinction, and `solvable_of_mod_278460_one_of_mod_43` is the
statement. The theorems are not named `mod_M_r`, so they do not enter the least common multiple $L$ of the
scored moduli.
