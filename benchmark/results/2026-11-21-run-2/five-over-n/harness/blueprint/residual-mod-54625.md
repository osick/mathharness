---
kind: theorem
title: An n that is 1 modulo 278460 is solvable unless it lies in one of 35 classes modulo 54625
uses: [solvable, type-one, residual-mod-437]
lean: FiveOverN.solvable_of_mod_278460_one_of_mod_54625
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo
$54625 = 19 \cdot 23 \cdot 125$ is not one of the $35$ numbers

$$\begin{gathered}
1,\ 1151,\ 2396,\ 2876,\ 6651,\ 8951,\ 10926,\ 11021,\ 12076,\ 13801,\ 17576,\ 19876,\\
21851,\ 23001,\ 24151,\ 24726,\ 27256,\ 28501,\ 28521,\ 30021,\ 31626,\ 32776,\ 33926,\ 35076,\\
35651,\ 37146,\ 42551,\ 43701,\ 44851,\ 46001,\ 46576,\ 50256,\ 50351,\ 52651,\ 53476
\end{gathered}$$

is solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$; it
shares the factor $5$ with $54625$, so the hypotheses concern $n$ modulo
$278460 \cdot 437 \cdot 25 = 3042175500$.

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and suppose that the residue of $n$ modulo $54625$ is not one
of the $35$ numbers. Let $a$, $b$, $r$ be the residues of $n$ modulo $23$, $19$ and $125$. Since $5$ divides
$278460$, we have $n \equiv 1 \pmod 5$, so $r$ is one of the $25$ numbers $1, 6, 11, \dots, 121$.

**Step 1: the residue modulo 437.** If the residue of $n$ modulo $437 = 19 \cdot 23$ is not one of the ten
numbers $1, 29, 96, 116, 144, 162, 211, 254, 277, 305$, then $n$ is solvable by [[residual-mod-437]]. So let it
be one of them. A residue modulo $437$ is determined by its residues modulo $23$ and modulo $19$, and

| $n \bmod 437$ | 1 | 116 | 254 | 162 | 277 | 96 | 211 | 305 | 29 | 144 |
|---|---|---|---|---|---|---|---|---|---|---|
| $a = n \bmod 23$ | 1 | 1 | 1 | 1 | 1 | 4 | 4 | 6 | 6 | 6 |
| $b = n \bmod 19$ | 1 | 2 | 7 | 10 | 11 | 1 | 2 | 1 | 10 | 11 |

(for example $116 = 5 \cdot 23 + 1 = 6 \cdot 19 + 2$ and $305 = 13 \cdot 23 + 6 = 16 \cdot 19 + 1$). So $(a, b)$
is one of the ten pairs $(1,1), (1,2), (1,7), (1,10), (1,11), (4,1), (4,2), (6,1), (6,10), (6,11)$.

**Step 2: the 35 numbers as triples.** Since $437$ and $125$ are coprime, the residue of $n$ modulo $54625$
is the only number $R$ with $0 \le R < 54625$, $R \equiv n \pmod{437}$ and $R \equiv r \pmod{125}$. Table 3
below lists $35$ triples $(a, b, r)$, each with its residue modulo $437$ and with the number $R$ that has
this residue modulo $437$ and the residue $r$ modulo $125$; these numbers $R$ are exactly the $35$ numbers of
the statement. So the hypothesis says that $(a, b, r)$ is none of the $35$ triples of Table 3. Table 2 has a
line for each of the $25$ values of $r$ and a column for each of the ten pairs, and its entry is **open**
exactly at the $35$ triples of Table 3. Hence the entry of Table 2 in line $r$ and column $(a, b)$ is the
number $i$ of a row of Table 1.

**Step 3: the row gives a solution.** Row $i$ of Table 1 names a modulus $W$ with its factorisation, a
residue $\rho$ with $0 \le \rho < W$, and polynomials $c_1, c_2, q, t, s$ in $k$. Put

$$g = \gcd(W, 4 \cdot 9 \cdot 7 \cdot 13 \cdot 17), \quad g_5 = \gcd(W, 125), \quad g_{23} = \gcd(W, 23), \quad
g_{19} = \gcd(W, 19).$$

One checks for each row, and for each entry $i$ of Table 2, in line $r$ and column $(a, b)$:

- $W = g \cdot g_5 \cdot g_{23} \cdot g_{19}$ (the factorisation of $W$ in Table 1 has at most $2^2$, $3^2$,
  $5^3$ and the first powers of $7, 13, 17, 19, 23$), and these four numbers are pairwise coprime;
- $\rho \equiv 1 \pmod g$ and $\rho \equiv r \pmod{g_5}$; if $23$ divides $W$, then $\rho \equiv a \pmod{23}$;
  if $19$ divides $W$, then $\rho \equiv b \pmod{19}$.

Now $g$ divides $278460$, so $n \equiv 1 \equiv \rho \pmod g$; $g_5$ divides $125$, so
$n \equiv r \equiv \rho \pmod{g_5}$; and $n \equiv a \equiv \rho \pmod{g_{23}}$,
$n \equiv b \equiv \rho \pmod{g_{19}}$ (trivially if the modulus is $1$). As the four moduli are pairwise
coprime with product $W$, we get $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we have
$n = Wk + \rho$ with an integer $k \ge 0$.

In every row the coefficients of $c_1, c_2, q, t, s$ are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive. So for the integer $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers
and $t$ is a non-negative integer; and $n \ge 2$ is positive. In every row

$$c_1 t = c_2 + s \qquad\text{and}\qquad n t + 1 = 5 c_2 q s$$

hold as identities between polynomials in $k$ after substituting $n = Wk + \rho$; each is checked by
expanding both sides and comparing coefficients. Hence $n$ is solvable by [[type-one]].

Three examples of the checks.

- Row 1, which serves $r = 11$ for all ten pairs: $W = 25$, so $g = g_{23} = g_{19} = 1$, $g_5 = 25$, and
  $\rho = 11 \equiv r \pmod{25}$. With $n = 25k + 11$: $c_1 t = 9(k + 1) = 9k + 9 = 5 + (9k + 4) = c_2 + s$ and
  $nt + 1 = 9(25k + 11) + 1 = 225k + 100 = 5 \cdot 5 \cdot 1 \cdot (9k + 4) = 5 c_2 q s$.
- Row 21, which serves $(a, b, r) = (1, 10, 21)$ and $(6, 10, 21)$: $W = 3325 = 5^2 \cdot 7 \cdot 19$, so $g = 7$,
  $g_5 = 25$, $g_{23} = 1$, $g_{19} = 19$, and $\rho = 3221 = 460 \cdot 7 + 1 = 128 \cdot 25 + 21 =
  169 \cdot 19 + 10$. With $n = 3325k + 3221$: $c_1 t = 1119(k + 1) = 1119k + 1119 = 35 + (1119k + 1084)
  = c_2 + s$ and
  $nt + 1 = 1119(3325k + 3221) + 1 = 3720675k + 3604300 = 3325\,(1119k + 1084) = 5 \cdot 35 \cdot 19 \cdot s$.
- Row 13, which serves $a = 6$ and $r \in \{1, 26, 51, 76, 101\}$ for $b = 1, 10, 11$:
  $W = 36225 = 3^2 \cdot 5^2 \cdot 7 \cdot 23$, so $g = 63$, $g_5 = 25$, $g_{23} = 23$, $g_{19} = 1$, and
  $\rho = 20476 = 325 \cdot 63 + 1 = 819 \cdot 25 + 1 = 890 \cdot 23 + 6$; the five values of $r$ are $1$
  modulo $25$. With $n = 36225k + 20476$:
  $c_1 t = 36225k^2 + 43850k + 13270 = (1449k + 877) + (36225k^2 + 42401k + 12393) = c_2 + s$, and both
  $nt + 1 = (36225k + 20476)(7245k^2 + 8770k + 2654) + 1$ and
  $5 c_2 q s = 5\,(1449k + 877)(36225k^2 + 42401k + 12393)$ expand to
  $262450125k^3 + 466041870k^2 + 275715670k + 54343305$.

**Table 1: the rows.** In row $i$, $n = Wk + \rho$ with $k \ge 0$, and the parameters are those of
[[type-one]].

| row | $W$ | factorisation of $W$ | $\rho$ | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 25 | $5^2$ | 11 | $k + 1$ | $5$ | $1$ | $9$ | $9k + 4$ |
| 2 | 25 | $5^2$ | 16 | $k + 1$ | $5$ | $1$ | $14$ | $14k + 9$ |
| 3 | 250 | $2 \cdot 5^3$ | 171 | $k + 2$ | $25$ | $2$ | $19$ | $19k + 13$ |
| 4 | 250 | $2 \cdot 5^3$ | 231 | $k + 1$ | $25$ | $2$ | $329$ | $329k + 304$ |
| 5 | 375 | $3 \cdot 5^3$ | 181 | $k + 1$ | $15$ | $5$ | $29$ | $29k + 14$ |
| 6 | 375 | $3 \cdot 5^3$ | 346 | $k + 1$ | $15$ | $5$ | $194$ | $194k + 179$ |
| 7 | 1500 | $2^2 \cdot 3 \cdot 5^3$ | 1081 | $k + 1$ | $50$ | $6$ | $179$ | $179k + 129$ |
| 8 | 1500 | $2^2 \cdot 3 \cdot 5^3$ | 1321 | $k + 1$ | $50$ | $6$ | $419$ | $419k + 369$ |
| 9 | 1625 | $5^3 \cdot 13$ | 781 | $k + 3$ | $325$ | $1$ | $129$ | $129k + 62$ |
| 10 | 1625 | $5^3 \cdot 13$ | 1496 | $k + 1$ | $325$ | $1$ | $4094$ | $4094k + 3769$ |
| 11 | 1725 | $3 \cdot 5^2 \cdot 23$ | 1156 | $5$ | $69k + 49$ | $1$ | $345k^2 + 490k + 174$ | $1725k^2 + 2381k + 821$ |
| 12 | 12075 | $3 \cdot 5^2 \cdot 7 \cdot 23$ | 7456 | $35$ | $69k + 43$ | $1$ | $345k^2 + 430k + 134$ | $12075k^2 + 14981k + 4647$ |
| 13 | 36225 | $3^2 \cdot 5^2 \cdot 7 \cdot 23$ | 20476 | $5$ | $1449k + 877$ | $1$ | $7245k^2 + 8770k + 2654$ | $36225k^2 + 42401k + 12393$ |
| 14 | 60375 | $3 \cdot 5^3 \cdot 7 \cdot 23$ | 50926 | $k + 1$ | $575$ | $21$ | $3674$ | $3674k + 3099$ |
| 15 | 475 | $5^2 \cdot 19$ | 296 | $k + 2$ | $95$ | $1$ | $69$ | $69k + 43$ |
| 16 | 475 | $5^2 \cdot 19$ | 406 | $k + 1$ | $95$ | $1$ | $654$ | $654k + 559$ |
| 17 | 950 | $2 \cdot 5^2 \cdot 19$ | 581 | $2$ | $5$ | $19k + 12$ | $125k + 79$ | $250k + 153$ |
| 18 | 2375 | $5^3 \cdot 19$ | 1701 | $k + 2$ | $95$ | $5$ | $74$ | $74k + 53$ |
| 19 | 2375 | $5^3 \cdot 19$ | 2301 | $k + 1$ | $95$ | $5$ | $3049$ | $3049k + 2954$ |
| 20 | 3325 | $5^2 \cdot 7 \cdot 19$ | 2206 | $k + 1$ | $35$ | $19$ | $104$ | $104k + 69$ |
| 21 | 3325 | $5^2 \cdot 7 \cdot 19$ | 3221 | $k + 1$ | $35$ | $19$ | $1119$ | $1119k + 1084$ |
| 22 | 4750 | $2 \cdot 5^3 \cdot 19$ | 2021 | $k + 3$ | $950$ | $1$ | $369$ | $369k + 157$ |
| 23 | 28500 | $2^2 \cdot 3 \cdot 5^3 \cdot 19$ | 15601 | $k + 1$ | $950$ | $6$ | $2099$ | $2099k + 1149$ |
| 24 | 28500 | $2^2 \cdot 3 \cdot 5^3 \cdot 19$ | 26401 | $k + 1$ | $950$ | $6$ | $12899$ | $12899k + 11949$ |

**Table 2: which row serves which class.** Columns: the pair $(a, b)$; lines: the residue $r$ of $n$ modulo
$125$. An entry is the number of a row of Table 1, or **open**.

| $r$ | $(1,1)$ | $(1,2)$ | $(1,7)$ | $(1,10)$ | $(1,11)$ | $(4,1)$ | $(4,2)$ | $(6,1)$ | $(6,10)$ | $(6,11)$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **open** | **open** | **open** | **open** | **open** | **open** | **open** | 13 | 13 | 13 |
| 6 | **open** | 20 | 16 | **open** | 17 | 12 | 12 | 11 | 11 | 11 |
| 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 16 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 21 | **open** | **open** | 22 | 21 | 15 | **open** | **open** | **open** | 21 | 15 |
| 26 | **open** | **open** | **open** | 24 | **open** | **open** | **open** | 13 | 13 | 13 |
| 31 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 36 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 41 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 46 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 51 | **open** | 19 | **open** | **open** | **open** | 14 | 14 | 13 | 13 | 13 |
| 56 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 61 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 66 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 71 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| 76 | **open** | **open** | **open** | 18 | **open** | **open** | **open** | 13 | 13 | 13 |
| 81 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 86 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 91 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 96 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 101 | **open** | 23 | **open** | **open** | **open** | **open** | 23 | 13 | 13 | 13 |
| 106 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| 111 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 116 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 121 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |

**Table 3: the open classes.** The $35$ triples $(a, b, r)$, with the residue modulo $437$ that belongs to
$(a, b)$ and the residue $R$ modulo $54625$ that belongs to the triple.

| $(a, b)$ | $n \bmod 437$ | $r$ | $R = n \bmod 54625$ |
|---|---|---|---|
| $(1, 1)$ | 1 | 1 | 1 |
| $(1, 1)$ | 1 | 6 | 50256 |
| $(1, 1)$ | 1 | 21 | 37146 |
| $(1, 1)$ | 1 | 26 | 32776 |
| $(1, 1)$ | 1 | 51 | 10926 |
| $(1, 1)$ | 1 | 76 | 43701 |
| $(1, 1)$ | 1 | 101 | 21851 |
| $(1, 2)$ | 116 | 1 | 46001 |
| $(1, 2)$ | 116 | 21 | 28521 |
| $(1, 2)$ | 116 | 26 | 24151 |
| $(1, 2)$ | 116 | 76 | 35076 |
| $(1, 7)$ | 254 | 1 | 2876 |
| $(1, 7)$ | 254 | 26 | 35651 |
| $(1, 7)$ | 254 | 51 | 13801 |
| $(1, 7)$ | 254 | 76 | 46576 |
| $(1, 7)$ | 254 | 101 | 24726 |
| $(1, 10)$ | 162 | 1 | 31626 |
| $(1, 10)$ | 162 | 6 | 27256 |
| $(1, 10)$ | 162 | 51 | 42551 |
| $(1, 10)$ | 162 | 101 | 53476 |
| $(1, 11)$ | 277 | 1 | 23001 |
| $(1, 11)$ | 277 | 26 | 1151 |
| $(1, 11)$ | 277 | 51 | 33926 |
| $(1, 11)$ | 277 | 76 | 12076 |
| $(1, 11)$ | 277 | 101 | 44851 |
| $(4, 1)$ | 96 | 1 | 28501 |
| $(4, 1)$ | 96 | 21 | 11021 |
| $(4, 1)$ | 96 | 26 | 6651 |
| $(4, 1)$ | 96 | 76 | 17576 |
| $(4, 1)$ | 96 | 101 | 50351 |
| $(4, 2)$ | 211 | 1 | 19876 |
| $(4, 2)$ | 211 | 21 | 2396 |
| $(4, 2)$ | 211 | 26 | 52651 |
| $(4, 2)$ | 211 | 76 | 8951 |
| $(6, 1)$ | 305 | 21 | 30021 |

## Notes
**What it changes.** Of the classes over $1$ modulo $278460$ that are coprime to $437$ there are
$396 \cdot 25 = 9900$ modulo $278460 \cdot 437 \cdot 25$; before, $10 \cdot 25 = 250$ of them were open, now
$35$ are. The density of what is open inside the class of $1$ modulo $278460$ falls by a factor of $7.1$. By
the residue modulo $23$: $25$ open classes for $a = 1$, $9$ for $a = 4$, and a single one for $a = 6$, the
class $n \equiv 6 \pmod{23}$, $n \equiv 1 \pmod{19}$, $n \equiv 21 \pmod{125}$.

**Powers of 5 are worth more than new primes.** Rows 1 to 10 use neither $19$ nor $23$: they say that an
$n \ge 2$ with $n \equiv 11$ or $16 \pmod{25}$ is solvable outright (rows 1 and 2; for $n \equiv 1 \pmod{1260}$
they agree with the forms $5l'' + 1$, $5l'' + 4$ in the table on p. 69 of Palamà 1958, as read in
`refs/palama-1958-sierpinski-5n.md`), and that an $n \equiv 1 \pmod{4 \cdot 3 \cdot 13}$ is solvable when its
residue modulo $125$ is one of $31, 46, 56, 71, 81, 96, 106, 121$. Rows 11 to 14 use $23$ and not $19$. Rows 1
to 13 alone show: an $n$ that is $1$ modulo $278460$ and $6$ modulo $23$ is solvable unless
$n \equiv 21 \pmod{125}$, whatever its residue modulo $19$. A split by a new prime $p$ leaves the subclass
that is $1$ modulo $p$ in nearly every case; the residue modulo a power of $5$ can be moved away from $1$
without leaving the class of $1$ modulo $278460$.

In Lean (`lean/FiveOverN/Residual125.lean`, written by `python3 code/gen_residual125.py`): every row is a
theorem `fam_W_ρ`; `solvable_of_mod_437_eq_R` is the case distinction over $r$ for the pair with residue $R$
modulo $437$; `crt_54625_R` are the $35$ entries of Table 3; `solvable_of_mod_278460_one_of_mod_54625` is the
statement. The generator takes for each triple the valid family class (`code/famlib.py`) with modulus
dividing $278460 \cdot 437 \cdot 25$ that contains it, preferring one without $19$ and $23$, then one without
$19$, then the smallest modulus; the tables are its output (`notes/residual125-table.md`).

**For the score nothing changes, on purpose.** The theorems of this file are not named `mod_M_r`, so the least
common multiple of the scored moduli stays $L = 6404580$. Named `mod_M_r`, rows 1 and 2 alone would make
$L = 5 \cdot 6404580 = 32022900$; whether the scoring copes with a larger $L$ is the question recorded for the
mathematician.

The search found no family class with modulus dividing $278460 \cdot 437 \cdot 25$ for the $35$ triples. That
is a statement about one search, not a proof that these classes cannot be reached.
