---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless it lies in one of ten classes modulo 437
uses: [solvable, type-one, type-two, residual-mod-23]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_437
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $437 = 19 \cdot 23$ is not one of
the ten numbers

$$1,\ 29,\ 96,\ 116,\ 144,\ 162,\ 211,\ 254,\ 277,\ 305$$

is solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which
is coprime to $437$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, let $a$ be the residue of $n$ modulo $23$ and $b$ the residue
of $n$ modulo $19$, and suppose that the residue of $n$ modulo $437$ is not one of the ten numbers.

**The ten numbers as pairs.** Since $19$ and $23$ are coprime, the residue of $n$ modulo $437$ is the only
number $r$ with $0 \le r < 437$, $r \equiv a \pmod{23}$ and $r \equiv b \pmod{19}$. For the ten numbers the
pairs (residue modulo $23$, residue modulo $19$) are

| $r$ | 1 | 116 | 254 | 162 | 277 | 96 | 211 | 305 | 29 | 144 |
|---|---|---|---|---|---|---|---|---|---|---|
| $r \bmod 23$ | 1 | 1 | 1 | 1 | 1 | 4 | 4 | 6 | 6 | 6 |
| $r \bmod 19$ | 1 | 2 | 7 | 10 | 11 | 1 | 2 | 1 | 10 | 11 |

(for example $116 = 5 \cdot 23 + 1 = 6 \cdot 19 + 2$ and $29 = 23 + 6 = 19 + 10$). So the hypothesis says that
$(a, b)$ is none of the ten pairs

$$(1,1),\ (1,2),\ (1,7),\ (1,10),\ (1,11),\ (4,1),\ (4,2),\ (6,1),\ (6,10),\ (6,11). \tag{$*$}$$

**The case $a \notin \{1, 4, 6\}$.** Then $n$ is solvable by [[residual-mod-23]].

**The case $a \in \{1, 4, 6\}$ and $b = 0$.** Then $n = 19k$ with an integer $k \ge 1$, and

$$\frac1{4k} + \frac1{77k} + \frac1{5852k} = \frac{1463 + 76 + 1}{5852k} = \frac{1540}{5852k} = \frac5{19k},$$

because $5852 = 4 \cdot 1463 = 77 \cdot 76$ and $1540 \cdot 19 = 29260 = 5 \cdot 5852$. Since $n \ge 1$, by
[[solvable]] this shows that $n$ is solvable.

**The case $a \in \{1, 4, 6\}$ and $b \ne 0$.** If $b$ is one of the thirteen numbers
$3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18$, then Table 1 below has a row for $b$. Otherwise
$b \in \{1, 2, 7, 10, 11\}$; then by $(*)$ we have $a \ne 1$, and $(a, b)$ is one of $(4, 7)$, $(4, 10)$,
$(4, 11)$, $(6, 2)$, $(6, 7)$, and Table 2 has a row for $(a, b)$. A row names a modulus $W$, a number $g$ and
a residue $\rho$, and one checks for each row:

- $g$ divides $278460$ (the values of $g$ that occur are $1$, $5$, $10$, $20$, $21$, $35$ and $105$), so $g$
  is coprime to $19$ and to $23$;
- in Table 1, $W = 19 g$, $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv b \pmod{19}$;
- in Table 2, $W = 437 g$, $0 \le \rho < W$, $\rho \equiv 1 \pmod g$, $\rho \equiv b \pmod{19}$ and
  $\rho \equiv a \pmod{23}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv b \equiv \rho \pmod{19}$,
and for a row of Table 2 in addition $n \equiv a \equiv \rho \pmod{23}$. As $g$, $19$ and $23$ are pairwise
coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we get $n = Wk + \rho$ with an integer
$k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$ as polynomials in $k$. Their coefficients
are non-negative integers, and the constant terms of $c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers
$c_1, c_2, q, s$ are positive integers and $t$ is a non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. Three examples.

- Table 1, $b = 9$: $n = 19k + 9$ and
  $ns + c_1 + c_2 = 2(19k + 9) + 1 + (2k + 1) = 40k + 20 = 5 \cdot 1 \cdot (2k + 1) \cdot 2 \cdot 2$.
- Table 1, $b = 3$: $n = 190k + 41$, $c_2 + s = (19k + 6) + (190k^2 + 101k + 13) = 190k^2 + 120k + 19 = c_1 t$,
  and
  $$nt + 1 = (190k + 41)(190k^2 + 120k + 19) + 1 = 36100k^3 + 30590k^2 + 8530k + 780
  = 10\,(19k + 6)(190k^2 + 101k + 13) = 5 c_2 q s.$$
- Table 2, $(a, b) = (4, 7)$: $n = 4370k + 2971$, $c_2 + s = 46 + (10580k + 7193) = 10580k + 7239 = c_1 t$, and
  $$nt + 1 = (4370k + 2971)(10580k + 7239) + 1 = 46234600k^2 + 63067610k + 21507070
  = 230\,(19k + 13)(10580k + 7193) = 5 c_2 q s.$$

**Table 1** ($W = 19g$; the row serves every $a \in \{1, 4, 6\}$).

| $b$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 190 | 10 | 41 | one | $1$ | $19k + 6$ | $2$ | $190k^2 + 120k + 19$ | $190k^2 + 101k + 13$ |
| 4 | 95 | 5 | 61 | one | $k + 2$ | $19$ | $1$ | $14$ | $14k + 9$ |
| 5 | 95 | 5 | 81 | one | $k + 1$ | $19$ | $1$ | $129$ | $129k + 110$ |
| 6 | 380 | 20 | 101 | one | $2$ | $19k + 6$ | $2$ | $190k^2 + 120k + 19$ | $380k^2 + 221k + 32$ |
| 8 | 399 | 21 | 274 | two | $5$ | $16k + 11$ | $1$ |  | $16$ |
| 9 | 19 | 1 | 9 | two | $1$ | $2k + 1$ | $2$ |  | $2$ |
| 12 | 399 | 21 | 316 | two | $16$ | $5k + 4$ | $1$ |  | $5$ |
| 13 | 380 | 20 | 241 | one | $2$ | $19k + 13$ | $2$ | $190k^2 + 260k + 89$ | $380k^2 + 501k + 165$ |
| 14 | 19 | 1 | 14 | two | $1$ | $4k + 3$ | $1$ |  | $4$ |
| 15 | 19 | 1 | 15 | two | $4$ | $k + 1$ | $1$ |  | $1$ |
| 16 | 190 | 10 | 111 | one | $1$ | $19k + 13$ | $2$ | $190k^2 + 260k + 89$ | $190k^2 + 241k + 76$ |
| 17 | 19 | 1 | 17 | two | $2$ | $k + 1$ | $2$ |  | $1$ |
| 18 | 19 | 1 | 18 | two | $1$ | $k + 1$ | $4$ |  | $1$ |

**Table 2** ($W = 437g$).

| $a$, $b$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 4, 7 | 4370 | 10 | 2971 | one | $1$ | $46$ | $19k + 13$ | $10580k + 7239$ | $10580k + 7193$ |
| 4, 10 | 15295 | 35 | 9871 | one | $k + 1$ | $161$ | $19$ | $454$ | $454k + 293$ |
| 4, 11 | 4370 | 10 | 3431 | one | $46$ | $1$ | $19k + 15$ | $5k + 4$ | $230k + 183$ |
| 6, 2 | 15295 | 35 | 14841 | one | $k + 1$ | $161$ | $19$ | $5424$ | $5424k + 5263$ |
| 6, 7 | 45885 | 105 | 13231 | one | $133$ | $69k + 20$ | $1$ | $345k^2 + 200k + 29$ | $45885k^2 + 26531k + 3837$ |

## Notes
The proof uses less than $n \equiv 1 \pmod{278460}$ in the new cases: only $n \equiv 1$ modulo $4$, $9$, $5$
and $7$. Table 1 does not use the residue modulo $23$ at all: it shows that an $n \ge 2$ that is $1$ modulo
$4, 9, 5, 7$ is solvable unless its residue modulo $19$ is $1$, $2$, $7$, $10$ or $11$. Table 2 is where the
two primes work together: its five rows have moduli divisible by $437$ and reach five of the fifteen classes
that $19$ and $23$ leave separately.

Together with the theorem for the classes other than $1$ modulo $278460$, this leaves ten residue classes
modulo $278460 \cdot 437 = 121687020$: of the $396$ classes over $1$ modulo $278460$ that are coprime to
$437$, ten remain. Before, three of the $22$ classes coprime to $23$ remained, so the density of what is open
falls from $3/22$ to $10/396$ of the class of $1$ modulo $278460$, a factor of $5.4$.

In Lean (`lean/FiveOverN/Residual19.lean`, written by `python3 code/gen_residual19.py`): every row is a
theorem `fam_W_ρ`, `multiple_of_19` is the case $b = 0$, `solvable_of_mod_23_eq_1`, `…_eq_4`, `…_eq_6` are the
case distinctions over $b$ for the three values of $a$, `crt_437_r` are the ten entries of the table of pairs,
and `solvable_of_mod_278460_one_of_mod_437` is the statement. The generator searches the seven one-parameter
families of [[type-one]] and [[type-two]] (`code/famlib.py`) and checks each row with exact polynomial
arithmetic before writing it; the tables are its output (`notes/residual19-table.md`).

**For the score nothing changes, on purpose.** The theorems of this file are not named `mod_M_r`, so the
least common multiple of the scored moduli stays $L = 6404580$ and the two shares stay as they were (all but
$3$ of the $1216512$ classes coprime to $L$). Named `mod_M_r` they would make $L = 121687020$ and leave $10$
of $21897216$ coprime classes; whether the scoring copes with that $L$ is a question recorded for the
mathematician.

The search found no family class with modulus dividing $278460 \cdot 437$ for the ten pairs $(*)$. That is a
statement about one search, not a proof that these classes cannot be reached.
