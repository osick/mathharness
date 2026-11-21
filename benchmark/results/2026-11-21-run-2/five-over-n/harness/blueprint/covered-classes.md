---
kind: theorem
title: Every n not congruent to 1 modulo 278460 is solvable
uses: [solvable, type-one, type-two, classes-mod-60]
lean: FiveOverN.not_mod_278460_1
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

## Proof
Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$.

**Step 1: a modulus at which $n$ is not 1.** If $n \not\equiv 1 \pmod{60}$, then $n$ is solvable by
[[classes-mod-60]]. So let $n \equiv 1 \pmod{60}$; then $n \equiv 1$ modulo each of $2$, $3$, $4$, $5$. The
least common multiple of $60, 7, 13, 17, 9$ is $2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17 = 278460$. If
$n - 1$ were divisible by each of $7, 13, 17, 9$, it would, being divisible by $60$ as well, be divisible by
$278460$, which is excluded. So there is a $p$ in the list $7, 13, 17, 9$ with $n \not\equiv 1 \pmod p$. Let
$p$ be the first one in this order, so that $n \equiv 1$ modulo every earlier member of the list, and let $a$
be the residue of $n$ modulo $p$; thus $a \ne 1$.

**Step 2: $a = 0$ and $p \in \{7, 13, 17\}$.** Then $n = pk$ with an integer $k \ge 1$, and

$$\frac1{2k} + \frac1{5k} + \frac1{70k} = \frac{35 + 14 + 1}{70k} = \frac5{7k}, \qquad
\frac1{3k} + \frac1{20k} + \frac1{780k} = \frac{260 + 39 + 1}{780k} = \frac5{13k},$$

$$\frac1{4k} + \frac1{23k} + \frac1{1564k} = \frac{391 + 68 + 1}{1564k} = \frac{460}{1564k} = \frac5{17k}$$

(note $1564 = 4 \cdot 17 \cdot 23$ and $460 \cdot 17 = 5 \cdot 1564$). Since $n \ge 1$, by [[solvable]] this
shows that $n$ is solvable.

**Step 3: the remaining residues.** For $p \in \{7, 13, 17\}$ there remain $a \in \{2, \dots, p - 1\}$. For
$p = 9$ we have $n \equiv 1 \pmod 3$, so $a \in \{1, 4, 7\}$, and there remain $a \in \{4, 7\}$. In each case
the tables below have a row for $p$ and $a$. It names a modulus $W$ and a residue $\rho$ with $0 \le \rho < W$,
and one checks for each row:

- $W = g p$ with $g$ coprime to $p$; $g$ divides $60$ if $p \in \{7, 13\}$, $g$ divides $420 = 60 \cdot 7$ if
  $p = 17$, and $g = 1$ if $p = 9$. By the choice of $p$ therefore $n \equiv 1 \pmod g$.
- $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod p$.

So $n \equiv \rho$ modulo $g$ and modulo $p$, hence modulo $W = gp$ because $g$ and $p$ are coprime. As
$0 \le \rho < W$ and $n \ge 0$, we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives
$c_1, c_2, q, s$ and, for type one, $t$ as polynomials in $k$. Their coefficients are non-negative integers,
and the constant terms of $c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are
positive integers and $t$ is a non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. For example, in the row $p = 7$,
$a = 2$: $n = 14k + 9$, and $ns + c_1 + c_2 = 3(14k + 9) + 1 + (3k + 2) = 45k + 30 = 5 \cdot 1 \cdot (3k + 2)
\cdot 1 \cdot 3$. In the row $p = 13$, $a = 10$: $n = 65k + 36$, $c_1 t = 9(k + 2) = 9k + 18 = 13 + (9k + 5)
= c_2 + s$ and $nt + 1 = 9(65k + 36) + 1 = 585k + 325 = 5 \cdot 13 \cdot 1 \cdot (9k + 5)$. In the two rows
with $W = 1190$ the polynomials $t$ and $s$ are quadratic and the second identity has degree 3; for
$p = 17$, $a = 13$: $c_1 t - c_2 = 1190k^2 + 910k + 174 - 34k - 13 = 1190k^2 + 876k + 161 = s$, and
$nt + 1 = (1190k + 421)(1190k^2 + 910k + 174) + 1 = 1416100k^3 + 1583890k^2 + 590170k + 73255
= 35\,(34k + 13)(1190k^2 + 876k + 161) = 5 c_2 q s$.

**Residues modulo 7** ($g$ divides 60).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 14 | 9 | two | $1$ | $3k + 2$ | $1$ |  | $3$ |
| 3 | 35 | 31 | one | $k + 1$ | $1$ | $7$ | $9$ | $9k + 8$ |
| 4 | 14 | 11 | two | $3$ | $k + 1$ | $1$ |  | $1$ |
| 5 | 35 | 26 | one | $k + 1$ | $1$ | $7$ | $4$ | $4k + 3$ |
| 6 | 14 | 13 | two | $1$ | $k + 1$ | $3$ |  | $1$ |

**Residues modulo 13** ($g$ divides 60).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 130 | 41 | one | $k + 1$ | $13$ | $2$ | $19$ | $19k + 6$ |
| 3 | 130 | 81 | one | $k + 1$ | $26$ | $1$ | $69$ | $69k + 43$ |
| 4 | 65 | 56 | one | $k + 1$ | $13$ | $1$ | $94$ | $94k + 81$ |
| 5 | 39 | 31 | two | $8$ | $k + 1$ | $1$ |  | $1$ |
| 6 | 39 | 19 | two | $1$ | $2k + 1$ | $4$ |  | $2$ |
| 7 | 130 | 111 | one | $k + 1$ | $13$ | $2$ | $89$ | $89k + 76$ |
| 8 | 39 | 34 | two | $1$ | $8k + 7$ | $1$ |  | $8$ |
| 9 | 130 | 61 | one | $k + 1$ | $26$ | $1$ | $49$ | $49k + 23$ |
| 10 | 65 | 36 | one | $k + 2$ | $13$ | $1$ | $9$ | $9k + 5$ |
| 11 | 39 | 37 | two | $2$ | $k + 1$ | $4$ |  | $1$ |
| 12 | 65 | 51 | one | $1$ | $1$ | $14k + 11$ | $14$ | $13$ |

**Residues modulo 17** ($g$ divides 420; here $n \equiv 1 \pmod 7$ is used in the rows with $W = 1190$ and
$W = 119$).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 170 | 121 | one | $k + 1$ | $17$ | $2$ | $59$ | $59k + 42$ |
| 3 | 255 | 241 | one | $k + 1$ | $51$ | $1$ | $929$ | $929k + 878$ |
| 4 | 1190 | 701 | one | $1$ | $34k + 21$ | $7$ | $1190k^2 + 1470k + 454$ | $1190k^2 + 1436k + 433$ |
| 5 | 510 | 481 | one | $k + 1$ | $17$ | $6$ | $299$ | $299k + 282$ |
| 6 | 255 | 91 | one | $k + 4$ | $51$ | $1$ | $14$ | $14k + 5$ |
| 7 | 510 | 211 | one | $k + 1$ | $17$ | $6$ | $29$ | $29k + 12$ |
| 8 | 85 | 76 | two | $1$ | $17$ | $k + 1$ |  | $2$ |
| 9 | 170 | 111 | one | $k + 1$ | $17$ | $2$ | $49$ | $49k + 32$ |
| 10 | 34 | 27 | two | $7$ | $k + 1$ | $1$ |  | $1$ |
| 11 | 119 | 113 | two | $6$ | $k + 1$ | $4$ |  | $1$ |
| 12 | 34 | 29 | two | $1$ | $7k + 6$ | $1$ |  | $7$ |
| 13 | 1190 | 421 | one | $1$ | $34k + 13$ | $7$ | $1190k^2 + 910k + 174$ | $1190k^2 + 876k + 161$ |
| 14 | 119 | 99 | two | $1$ | $6k + 5$ | $4$ |  | $6$ |
| 15 | 85 | 66 | one | $2$ | $1$ | $9k + 7$ | $9$ | $17$ |
| 16 | 34 | 33 | two | $1$ | $k + 1$ | $7$ |  | $1$ |

**Residues modulo 9** ($g = 1$).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 4 | 9 | 4 | two | $1$ | $2k + 1$ | $1$ |  | $2$ |
| 7 | 9 | 7 | two | $2$ | $k + 1$ | $1$ |  | $1$ |

## Notes
The proof shows more than the statement: an $n \ge 2$ is solvable unless it is $\equiv 1$ modulo each of
$4, 9, 5, 7, 13, 17$, and each of these six conditions is removed by its own short list of identities. In
particular every $n \equiv 4$ or $7 \pmod 9$ is solvable, whatever its other residues.

In Lean: every row is a theorem `mod_W_ρ` in `lean/FiveOverN/Families.lean` (with `mod_7_0`, `mod_13_0`,
`mod_17_0` for step 2), the four cases of $p$ are `solvable_of_mod_7_ne_one`, …, `solvable_of_mod_9_ne_one` in
`lean/FiveOverN/Cover.lean`, and `not_mod_278460_1` there is the statement. Both files are written by
`python3 code/gen_cover.py`, which searches the seven one-parameter families of [[type-one]] and
[[type-two]] for classes with modulus dividing $278460$ and checks each row with exact polynomial arithmetic
before writing it. The tables above are its output (`notes/cover-table.md`).

For the score: `python3 code/score.py` reads the names of the theorems `mod_M_r` from the Lean files and
computes the two shares. With these theorems $L = 278460$, every class modulo $L$ except the class of $1$ lies
in a class with a theorem, and so do $55295$ of the $55296$ classes coprime to $L$.

This agrees with what is reported for B. M. Stewart, *Theory of Numbers* (2nd ed., Macmillan, 1964): the
conjecture holds for all $n \not\equiv 1 \pmod{278460}$. I have not read that source; it is not used.
