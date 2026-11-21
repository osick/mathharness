---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless it is 1, 4 or 6 modulo 23
uses: [solvable, type-one, type-two]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_23
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $23$ is not $1$, $4$ or $6$ is
solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which
is coprime to $23$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $23$, so
$0 \le a \le 22$ and $a \notin \{1, 4, 6\}$.

**The case $a = 0$.** Then $n = 23k$ with an integer $k \ge 1$, and

$$\frac1{5k} + \frac1{58k} + \frac1{6670k} = \frac{1334 + 115 + 1}{6670k} = \frac{1450}{6670k} = \frac5{23k},$$

because $6670 = 5 \cdot 1334 = 58 \cdot 115$ and $1450 \cdot 23 = 33350 = 5 \cdot 6670$. Since $n \ge 1$, by
[[solvable]] this shows that $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the nineteen numbers $2, 3, 5, 7, 8, \dots, 22$, and the table
below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue $\rho$, and one checks for
each row:

- $W = 23 g$, and $g$ divides $278460$ (the values of $g$ that occur are $3$, $5$, $13$, $30 = 2 \cdot 3
  \cdot 5$ and $63 = 3^2 \cdot 7$); $g$ is coprime to $23$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{23}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{23}$. As $g$ and $23$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we get
$n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$ as
polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of $c_1, c_2, q, s$
are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a non-negative
integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. For example, in the row $a = 3$:
$n = 69k + 49$ and $ns + c_1 + c_2 = 7(69k + 49) + 2 + (7k + 5) = 490k + 350 = 5 \cdot 2 \cdot (7k + 5) \cdot 1
\cdot 7$. In the row $a = 5$: $n = 115k + 51$, $c_1 t = 9(k + 3) = 9k + 27 = 23 + (9k + 4) = c_2 + s$ and
$nt + 1 = 9(115k + 51) + 1 = 1035k + 460 = 5 \cdot 23 \cdot 1 \cdot (9k + 4)$. In the row $a = 16$ the
polynomials $t$ and $s$ are quadratic: $c_1 t = 690k^2 + 860k + 268 = (69k + 43) + (690k^2 + 791k + 225)
= c_2 + s$, and

$$nt + 1 = (690k + 361)(345k^2 + 430k + 134) + 1 = 238050k^3 + 421245k^2 + 247690k + 48375
= 5\,(69k + 43)(690k^2 + 791k + 225) = 5 c_2 q s .$$

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 299 | 13 | 209 | two | $3$ | $10k + 7$ | $2$ |  | $10$ |
| 3 | 69 | 3 | 49 | two | $2$ | $7k + 5$ | $1$ |  | $7$ |
| 5 | 115 | 5 | 51 | one | $k + 3$ | $23$ | $1$ | $9$ | $9k + 4$ |
| 7 | 690 | 30 | 421 | one | $k + 1$ | $23$ | $6$ | $59$ | $59k + 36$ |
| 8 | 69 | 3 | 31 | two | $7$ | $2k + 1$ | $1$ |  | $2$ |
| 9 | 69 | 3 | 55 | two | $14$ | $k + 1$ | $1$ |  | $1$ |
| 10 | 690 | 30 | 631 | one | $k + 1$ | $23$ | $6$ | $269$ | $269k + 246$ |
| 11 | 69 | 3 | 34 | two | $1$ | $2k + 1$ | $7$ |  | $2$ |
| 12 | 299 | 13 | 196 | two | $10$ | $3k + 2$ | $2$ |  | $3$ |
| 13 | 1449 | 63 | 1324 | two | $5$ | $58k + 53$ | $1$ |  | $58$ |
| 14 | 115 | 5 | 106 | one | $k + 1$ | $23$ | $1$ | $294$ | $294k + 271$ |
| 15 | 115 | 5 | 61 | one | $k + 1$ | $23$ | $1$ | $49$ | $49k + 26$ |
| 16 | 690 | 30 | 361 | one | $2$ | $69k + 43$ | $1$ | $345k^2 + 430k + 134$ | $690k^2 + 791k + 225$ |
| 17 | 115 | 5 | 86 | one | $k + 1$ | $1$ | $23$ | $4$ | $4k + 3$ |
| 18 | 69 | 3 | 64 | two | $1$ | $14k + 13$ | $1$ |  | $14$ |
| 19 | 115 | 5 | 111 | one | $k + 1$ | $1$ | $23$ | $29$ | $29k + 28$ |
| 20 | 115 | 5 | 66 | one | $k + 1$ | $23$ | $1$ | $54$ | $54k + 31$ |
| 21 | 69 | 3 | 67 | two | $2$ | $k + 1$ | $7$ |  | $1$ |
| 22 | 115 | 5 | 91 | one | $1$ | $1$ | $24k + 19$ | $24$ | $23$ |

## Notes
The proof uses less than $n \equiv 1 \pmod{278460}$: only $n \equiv 1$ modulo $4$, $9$, $5$, $7$ and $13$
(the rows with $g = 30$ need $n$ odd, the row with $g = 63$ needs $n \equiv 1$ modulo $9$ and $7$).

In Lean: every row is a theorem `mod_W_ρ` in `lean/FiveOverN/Residual.lean`, `mod_23_0` is the case $a = 0$,
`solvable_of_mod_23` is the case distinction, and `solvable_of_mod_278460_one_of_mod_23` is the statement.
The file is written by `python3 code/gen_residual.py`, which searches the seven one-parameter families of
[[type-one]] and [[type-two]] (`code/famlib.py`) for classes with modulus dividing $278460 \cdot 23$ and
checks each row with exact polynomial arithmetic before writing it. The table is its output
(`notes/residual-table.md`).

For the score: with these theorems $L = 278460 \cdot 23 = 6404580$. Of the $22$ classes modulo $L$ that lie
over $1$ modulo $278460$ and are coprime to $23$, nineteen now lie in a class with a theorem; the three that
remain are the classes of $1$, $4$, $6$ modulo $23$.

The search found no family class with modulus dividing $278460 \cdot 23$ for $a = 1, 4, 6$. That is a
statement about one search, not a proof that these classes cannot be reached.
