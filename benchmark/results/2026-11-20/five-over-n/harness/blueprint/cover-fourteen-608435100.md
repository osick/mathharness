---
kind: theorem
title: Every n outside fourteen residue classes modulo 608435100 is solvable
uses: [solvable, four-families, cover-608435100]
lean: FiveOverN.cover_608435100_fourteen
---
Every integer $n \ge 2$ whose residue $n \bmod 608435100$ is not one of the fourteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
is solvable ([[solvable]]).

Compared with [[cover-608435100]], the residue $377870221$ is no longer excluded: every integer $n \ge 2$
with $n \equiv 377870221 \pmod{608435100}$ is solvable.

## Proof
Write $L = 608435100 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$.

**Step 1: five residue classes.** Each row of the table names a residue class $r \bmod M$. We claim that
every integer $n \ge 1$ in such a class is solvable. Write $n = Mt + r$ with an integer $t \ge 0$; the column
"$n$" repeats this. The entries $a, b, c, d, k$ of the row are positive integers or polynomials in $t$ with
non-negative integer coefficients and positive constant term, so $a, b, c, d$ are positive integers. The
column "$a + b = ck$" gives the common value of $a + b$ and $ck$, the last column the common value of
$nk + 1$ and $5abd$. So $n$ is solvable by case (C) of [[four-families]].

| class | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $nk + 1 = 5abd$ |
|---|---|---|---|---|---|---|---|---|
| $171 \bmod 250$ | $250t+171$ | $19t+13$ | $25$ | $t+2$ | $2$ | $19$ | $19t+38$ | $4750t+3250$ |
| $346 \bmod 375$ | $375t+346$ | $194t+179$ | $15$ | $t+1$ | $5$ | $194$ | $194t+194$ | $72750t+67125$ |
| $1321 \bmod 1500$ | $1500t+1321$ | $419t+369$ | $50$ | $t+1$ | $6$ | $419$ | $419t+419$ | $628500t+553500$ |
| $1496 \bmod 1625$ | $1625t+1496$ | $4094t+3769$ | $325$ | $t+1$ | $1$ | $4094$ | $4094t+4094$ | $6652750t+6124625$ |
| $2021 \bmod 4750$ | $4750t+2021$ | $369t+157$ | $950$ | $t+3$ | $1$ | $369$ | $369t+1107$ | $1752750t+745750$ |

**Step 2: the class $377870221 \bmod L$.** Let $n \ge 1$ be an integer with $n \equiv 377870221 \pmod L$.
The numbers $4$, $3$, $13$, $19$ and $25$ divide $L$, and
$$377870221 = 12 \cdot 31489185 + 1 = 13 \cdot 29066940 + 1 = 19 \cdot 19887906 + 7 = 25 \cdot 15114808 + 21 .$$
So $n \equiv 1 \pmod{12}$, $n \equiv 1 \pmod{13}$, $n \equiv 7 \pmod{19}$ and $n \equiv 21 \pmod{25}$; in
particular $n$ is odd and $n \equiv 1 \pmod 3$. As $n \equiv 21 \pmod{25}$, the residue $j = n \bmod 125$ is one
of $21, 46, 71, 96, 121$. In each of the five cases $n$ lies in a class of Step 1:

| $j$ | what is used besides $n \equiv j \pmod{125}$ | class $r \bmod M$ | $M$ | $r$ |
|---|---|---|---|---|
| $21$ | $n \equiv 1 \pmod 2$, $n \equiv 7 \pmod{19}$ | $2021 \bmod 4750$ | $125 \cdot 38$ | $125 \cdot 16 + 21 = 38 \cdot 53 + 7$ |
| $46$ | $n \equiv 1 \pmod 2$ | $171 \bmod 250$ | $125 \cdot 2$ | $125 \cdot 1 + 46 = 2 \cdot 85 + 1$ |
| $71$ | $n \equiv 1 \pmod{12}$ | $1321 \bmod 1500$ | $125 \cdot 12$ | $125 \cdot 10 + 71 = 12 \cdot 110 + 1$ |
| $96$ | $n \equiv 1 \pmod 3$ | $346 \bmod 375$ | $125 \cdot 3$ | $125 \cdot 2 + 96 = 3 \cdot 115 + 1$ |
| $121$ | $n \equiv 1 \pmod{13}$ | $1496 \bmod 1625$ | $125 \cdot 13$ | $125 \cdot 11 + 121 = 13 \cdot 115 + 1$ |

In every row $M = 125\,g$ with $g \in \{38, 2, 12, 3, 13\}$ coprime to $125$, and the last column shows
$r \equiv j \pmod{125}$ and $r \equiv n \pmod g$: for $g = 2, 12, 3, 13$ because $r \equiv 1 \equiv n \pmod g$,
and for $g = 38$ because $n$ is odd with $n \equiv 7 \pmod{19}$, so $n \equiv 7 \pmod{38}$, and
$r = 2021 \equiv 7 \pmod{38}$. Hence $n \equiv r$ modulo $125$ and modulo $g$, and so modulo $125\,g = M$.
By Step 1, $n$ is solvable.

**Step 3: conclusion.** Let $n \ge 2$ be an integer whose residue $\rho = n \bmod L$ is not one of the
fourteen numbers of the statement. If $\rho = 377870221$, then $n$ is solvable by Step 2. Otherwise $\rho$
is none of the fifteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,\ 377870221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
(the fourteen of the statement and $377870221$), and $n$ is solvable by [[cover-608435100]].

## Notes
**A whole class, without a larger modulus.** The five classes of Step 1 have moduli that do *not* divide
$L$ (they contain $5^3$). No class of the seven kinds of linear identities with modulus dividing $L$ contains
the class $377870221 \bmod L$ (exploration); but its five sub-classes modulo $5L$ each lie in one with modulus
dividing $5L$,
and together they give back the whole class modulo $L$. So the result is a theorem `mod_608435100_377870221`
in the form the problem asks for, and the least common multiple of the moduli of the results stays
$608435100$.

`python3 code/gen_close.py` checks Steps 1 to 3 with exact integers (the identities of the table coefficient
by coefficient, the solutions themselves for $t < 60$, all five residues modulo $5L$ over the class); with
`--write` it also writes `lean/FiveOverN/Closed.lean`. That file holds the result
`mod_608435100_377870221`, the theorem `cover_608435100_fourteen`, and the five classes of Step 1 as
auxiliary lemmas `aux_250_171`, `aux_375_346`, `aux_1500_1321`, `aux_1625_1496`, `aux_4750_2021`. These five
are deliberately *not* named `mod_M_r`: as results they would raise the least common multiple of the moduli
to $5L = 3042175500$. (If that is acceptable, renaming them adds them as results: see below.)

**What it changes in the scoring.** Fourteen residue classes modulo $608435100$ are left, all coprime to the
modulus; the share of the primes proved solvable becomes $1 - 14/109486080$ (before: $1 - 15/109486080$),
the share of the integers $1 - 14/608435100$.

**The class** is $(n \bmod 23,\ n \bmod 25,\ n \bmod 19) = (1, 21, 7)$ with $n \equiv 1 \pmod{278460}$. The
rows $j = 46, 71, 96, 121$ of Step 2 use only $n \equiv 1 \pmod{156}$ and $n \equiv 21 \pmod{25}$: they hold for
all six leftover classes with $n \equiv 21 \pmod{25}$. For the other five of them - $95233321$, $121687021$,
$280409221$, $543553921$, $570007621$ - exactly the sub-class $n \equiv 21 \pmod{125}$ is left modulo $5L$.

**The search behind it** (exploration, exact arithmetic, not statements of the blueprint):
`python3 code/explore_tree.py 608435100 <classes> <levels>` splits a class by auxiliary primes $p_1, p_2,
\dots$ and looks for a multiplier $j = p_1 p_2 \cdots$ such that every sub-class modulo $Lj$ lies in a class
of the seven kinds with modulus dividing $Lj$ (or consists of multiples of a new prime). For the other
thirteen classes different from that of $1$: no single prime $p \le 199$ and no product of two primes
$\le 41$ does it. The numbers of sub-classes left modulo $Lp$ are small for small $p$ (for $p = 5$: one
sub-class for seven of the thirteen classes; for $p = 29$: one of $28$ for two of them) and grow with $p$
(about half of the sub-classes are left for $p \approx 100$, three quarters for $p \approx 200$).

**If the least common multiple may grow by the factor 5:** with all classes of the seven kinds with modulus
dividing $5L$ as results, the sub-classes left modulo $5L$ over the thirteen classes are
$1, 1, 5, 5, 1, 1, 3, 3, 3, 1, 1, 1, 4$ in number (in the order of the statement, without the class of $1$),
$30$ of $65$ (exploration).
