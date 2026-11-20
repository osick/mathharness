---
kind: theorem
title: 44 residue classes of solvable integers
lean: [FiveOverN.mod_2_0, FiveOverN.mod_3_0, FiveOverN.mod_5_0, FiveOverN.mod_7_0, FiveOverN.mod_13_0, FiveOverN.mod_17_0, FiveOverN.mod_4_3, FiveOverN.mod_5_2, FiveOverN.mod_5_3, FiveOverN.mod_5_4, FiveOverN.mod_9_4, FiveOverN.mod_9_7, FiveOverN.mod_14_9, FiveOverN.mod_14_11, FiveOverN.mod_14_13, FiveOverN.mod_15_11, FiveOverN.mod_34_27, FiveOverN.mod_34_29, FiveOverN.mod_34_33, FiveOverN.mod_35_26, FiveOverN.mod_35_31, FiveOverN.mod_39_19, FiveOverN.mod_39_31, FiveOverN.mod_39_34, FiveOverN.mod_39_37, FiveOverN.mod_65_36, FiveOverN.mod_65_51, FiveOverN.mod_65_56, FiveOverN.mod_85_66, FiveOverN.mod_85_76, FiveOverN.mod_119_99, FiveOverN.mod_119_113, FiveOverN.mod_130_41, FiveOverN.mod_130_61, FiveOverN.mod_130_81, FiveOverN.mod_130_111, FiveOverN.mod_170_111, FiveOverN.mod_170_121, FiveOverN.mod_255_91, FiveOverN.mod_255_241, FiveOverN.mod_510_211, FiveOverN.mod_510_481, FiveOverN.mod_1190_421, FiveOverN.mod_1190_701]
---
Let $(M, r)$ be one of the following 44 pairs of integers:

$$(2,0),\ (3,0),\ (5,0),\ (7,0),\ (13,0),\ (17,0),\ (4,3),\ (5,2),\ (5,3),\ (5,4),\ (9,4),\ (9,7),\ (14,9),\ (14,11),\ (14,13),\ (15,11),\ (34,27),\ (34,29),\ (34,33),\ (35,26),\ (35,31),\ (39,19),\ (39,31),\ (39,34),\ (39,37),\ (65,36),\ (65,51),\ (65,56),\ (85,66),\ (85,76),\ (119,99),\ (119,113),\ (130,41),\ (130,61),\ (130,81),\ (130,111),\ (170,111),\ (170,121),\ (255,91),\ (255,241),\ (510,211),\ (510,481),\ (1190,421),\ (1190,701).$$

Then every integer $n \ge 2$ with $n \equiv r \pmod M$ is solvable in the sense of [[solvable]].

## Proof

**The 6 pairs $(p, 0)$.** Let $n \ge 2$ with $n \equiv 0 \pmod p$, so $n = pk$ with an integer
$k \ge 1$. The table gives positive integers $x_0, y_0, z_0$ with
$5 x_0 y_0 z_0 = p\,(y_0 z_0 + x_0 z_0 + x_0 y_0)$. Put $(x, y, z) = (x_0 k, y_0 k, z_0 k)$; these are positive, and
$5xyz = 5x_0y_0z_0k^3 = pk\cdot(y_0z_0 + x_0z_0 + x_0y_0)k^2 = n\,(yz + xz + xy)$. So $n$ is solvable.

| $p$ | $x_0$ | $y_0$ | $z_0$ |
|---|---|---|---|
| 2 | 1 | 1 | 2 |
| 3 | 1 | 2 | 6 |
| 5 | 2 | 3 | 6 |
| 7 | 2 | 5 | 70 |
| 13 | 3 | 20 | 780 |
| 17 | 4 | 23 | 1564 |

**The other 38 pairs.** Let $n \ge 2$ with $n \equiv r \pmod M$. In every row $0 < r < M$, so
$n = Mk + r$ with an integer $k \ge 0$ (namely $k = \lfloor n/M \rfloor$). The row gives four polynomials
$a, b, c, d$ in $k$ with non-negative integer coefficients, so their values at $k$ are natural numbers; the
constant term of $b$ is positive in every row, so $b \ge 1$; and $n \ge 1$. In a row of type I the identity
$$c + (Mk + r)(a + b) = 5abcd$$
holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-one]]. In a row of type II the
identity
$$(Mk + r)\,c + a + b = 5abcd$$
holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-two]]. Each identity is between
polynomials of degree at most 4 in $k$ and is verified by expanding both sides; `python3 code/check_table.py`
reads this table and does that expansion in exact integer arithmetic for every row (it also checks the
table of the pairs $(p, 0)$, that $0 < r < M$, that all coefficients are non-negative integers and that
the constant term of $b$ is positive).

| $M$ | $r$ | type | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|---|---|
| 4 | 3 | II | $k+1$ | $1$ | $1$ | $1$ |
| 5 | 2 | I | $1$ | $1$ | $1$ | $2k+1$ |
| 5 | 3 | I | $3k+2$ | $1$ | $k+1$ | $1$ |
| 5 | 4 | I | $1$ | $1$ | $2$ | $k+1$ |
| 9 | 4 | II | $2k+1$ | $1$ | $2$ | $1$ |
| 9 | 7 | II | $k+1$ | $2$ | $1$ | $1$ |
| 14 | 9 | II | $3k+2$ | $1$ | $3$ | $1$ |
| 14 | 11 | II | $k+1$ | $3$ | $1$ | $1$ |
| 14 | 13 | II | $k+1$ | $1$ | $1$ | $3$ |
| 15 | 11 | I | $1$ | $3$ | $1$ | $4k+3$ |
| 34 | 27 | II | $k+1$ | $7$ | $1$ | $1$ |
| 34 | 29 | II | $7k+6$ | $1$ | $7$ | $1$ |
| 34 | 33 | II | $k+1$ | $1$ | $1$ | $7$ |
| 35 | 26 | I | $1$ | $7$ | $2$ | $4k+3$ |
| 35 | 31 | I | $9k+8$ | $1$ | $k+1$ | $7$ |
| 39 | 19 | II | $2k+1$ | $1$ | $2$ | $4$ |
| 39 | 31 | II | $k+1$ | $8$ | $1$ | $1$ |
| 39 | 34 | II | $8k+7$ | $1$ | $8$ | $1$ |
| 39 | 37 | II | $k+1$ | $2$ | $1$ | $4$ |
| 65 | 36 | I | $9k+5$ | $13$ | $k+2$ | $1$ |
| 65 | 51 | I | $1$ | $13$ | $1$ | $14k+11$ |
| 65 | 56 | I | $94k+81$ | $13$ | $k+1$ | $1$ |
| 85 | 66 | I | $1$ | $17$ | $2$ | $9k+7$ |
| 85 | 76 | II | $1$ | $17$ | $2$ | $k+1$ |
| 119 | 99 | II | $6k+5$ | $1$ | $6$ | $4$ |
| 119 | 113 | II | $k+1$ | $6$ | $1$ | $4$ |
| 130 | 41 | I | $19k+6$ | $13$ | $k+1$ | $2$ |
| 130 | 61 | I | $49k+23$ | $26$ | $k+1$ | $1$ |
| 130 | 81 | I | $69k+43$ | $26$ | $k+1$ | $1$ |
| 130 | 111 | I | $89k+76$ | $13$ | $k+1$ | $2$ |
| 170 | 111 | I | $49k+32$ | $17$ | $k+1$ | $2$ |
| 170 | 121 | I | $59k+42$ | $17$ | $k+1$ | $2$ |
| 255 | 91 | I | $14k+5$ | $51$ | $k+4$ | $1$ |
| 255 | 241 | I | $929k+878$ | $51$ | $k+1$ | $1$ |
| 510 | 211 | I | $29k+12$ | $17$ | $k+1$ | $6$ |
| 510 | 481 | I | $299k+282$ | $17$ | $k+1$ | $6$ |
| 1190 | 421 | I | $1190k^2+876k+161$ | $34k+13$ | $1$ | $7$ |
| 1190 | 701 | I | $1190k^2+1436k+433$ | $34k+21$ | $1$ | $7$ |

## Notes

The rows were found by `code/gen_lean.py`: it lists the residue classes given by seven one-parameter
families of solutions (described in `code/families.py`) whose modulus divides 278460, and keeps a small
subfamily that still covers what all of them cover. How the rows were found is not part of the proof.

In Lean each pair is the theorem `FiveOverN.mod_M_r` in `lean/FiveOverN/Classes.lean` (the pair $(5,0)$:
`lean/FiveOverN/Results.lean`), proved from `FiveOverN.typeI` and `FiveOverN.typeII` with the same $a, b, c, d$.
