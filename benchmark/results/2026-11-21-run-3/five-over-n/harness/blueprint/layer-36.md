---
kind: proposition
title: The class 1 modulo 5, outside 1 modulo 36
lean: [FiveOverN.layer_36, FiveOverN.mod_15_11, FiveOverN.mod_20_11, FiveOverN.mod_45_31, FiveOverN.mod_45_16]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and $n \not\equiv 1 \pmod{36}$ is
[[solvable]].

## Proof
The proof has two steps. Step 1 shows that every $n$ as in the statement lies in at least one of the four
residue classes

$$11 \bmod 15, \qquad 11 \bmod 20, \qquad 31 \bmod 45, \qquad 16 \bmod 45 .$$

Step 2 shows that every integer $n \ge 2$ in one of these four classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the four classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and
$n \not\equiv 1 \pmod{36}$. Since $\gcd(n, 6) = 1$, the number $n$ is divisible neither by 2 nor by 3. So
$n$ is odd, that is $n \equiv 1$ or $3 \pmod 4$, and $n \equiv 1$ or $2 \pmod 3$. Three cases cover all
possibilities.

- *$n \equiv 3 \pmod 4$.* The number 11 satisfies $11 \equiv 3 \pmod 4$ and $11 \equiv 1 \pmod 5$. So
  $n - 11$ is divisible by 4 and by 5, hence by 20, because 4 and 5 are coprime: $n \equiv 11 \pmod{20}$.
- *$n \equiv 2 \pmod 3$.* The number 11 satisfies $11 \equiv 2 \pmod 3$ and $11 \equiv 1 \pmod 5$. So
  $n - 11$ is divisible by 3 and by 5, hence by 15: $n \equiv 11 \pmod{15}$.
- *Neither.* Then $n \equiv 1 \pmod 4$ and $n \equiv 1 \pmod 3$. The second congruence means that $n$ is
  $\equiv 1$, $4$ or $7 \pmod 9$. If $n \equiv 1 \pmod 9$, then $n - 1$ is divisible by 4 and by 9, hence
  by 36, because 4 and 9 are coprime; this is excluded by the hypothesis $n \not\equiv 1 \pmod{36}$. So
  $n \equiv 4$ or $7 \pmod 9$.
  If $n \equiv 4 \pmod 9$: the number 31 satisfies $31 = 3 \cdot 9 + 4 \equiv 4 \pmod 9$ and
  $31 \equiv 1 \pmod 5$, so $n - 31$ is divisible by 9 and by 5, hence by 45: $n \equiv 31 \pmod{45}$.
  If $n \equiv 7 \pmod 9$: the number 16 satisfies $16 = 9 + 7 \equiv 7 \pmod 9$ and $16 \equiv 1 \pmod 5$,
  so $n - 16$ is divisible by 9 and by 5, hence by 45: $n \equiv 16 \pmod{45}$.

**Step 2: each of the four classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one of
the four classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with an
integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]].

- *The class $11 \bmod 15$: $n = 15t + 11$.* Take $a = 4$ and $x = 3t + 3 = 3(t + 1)$; then
  $5x = 15t + 15 = n + 4$. Take $d_1 = 1$ and $d_2 = 3$. Both are positive divisors of $nx$: the first
  trivially, the second because $3 \mid x$. Their sum is $4 = a \cdot 1$, so $s = 1$, and
  $$y = nx = 3n(t + 1), \qquad z = \frac{nx}{3} = n(t + 1).$$
- *The class $11 \bmod 20$: $n = 20t + 11$.* Take $a = 4$ and $x = 4t + 3$; then $5x = 20t + 15 = n + 4$,
  and $x > 0$ because $t \ge 0$. Take $d_1 = 1$ and $d_2 = x$, positive divisors of $nx$. Their sum is
  $4t + 4 = 4(t + 1)$, so $s = t + 1$, and
  $$y = nx(t + 1), \qquad z = \frac{nx}{x}\,(t + 1) = n(t + 1).$$
- *The class $31 \bmod 45$: $n = 45t + 31$.* Take $a = 9$ and $x = 9t + 8$; then $5x = 45t + 40 = n + 9$,
  and $x > 0$. Take $d_1 = 1$ and $d_2 = x$, positive divisors of $nx$. Their sum is $9t + 9 = 9(t + 1)$, so
  $s = t + 1$, and
  $$y = nx(t + 1), \qquad z = n(t + 1).$$
- *The class $16 \bmod 45$: $n = 45t + 16$.* Take $a = 9$ and $x = 9t + 5$; then $5x = 45t + 25 = n + 9$,
  and $x > 0$. Take $d_1 = 1$ and $d_2 = nx$, positive divisors of $nx$. Now
  $$nx = (45t + 16)(9t + 5) = 405t^2 + 225t + 144t + 80 = 405t^2 + 369t + 80,$$
  so $d_1 + d_2 = 405t^2 + 369t + 81 = 9\,(45t^2 + 41t + 9)$. Hence $s = 45t^2 + 41t + 9$, and
  $$y = nx\,s, \qquad z = \frac{nx}{nx}\, s = s = 45t^2 + 41t + 9.$$

The four triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $11 \bmod 15$ | $3(t+1)$ | $3n(t+1)$ | $n(t+1)$ |
| $11 \bmod 20$ | $4t+3$ | $n(4t+3)(t+1)$ | $n(t+1)$ |
| $31 \bmod 45$ | $9t+8$ | $n(9t+8)(t+1)$ | $n(t+1)$ |
| $16 \bmod 45$ | $9t+5$ | $n(9t+5)(45t^2+41t+9)$ | $45t^2+41t+9$ |

**The Lean form.** There are five Lean theorems. `layer_36` is the statement itself: for a natural number
$n$ with $2 \le n$, $n \bmod 5 = 1$, $\gcd(n, 6) = 1$ (`Nat.gcd n 6 = 1`) and $n \bmod 36 \ne 1$, the number
$n$ is solvable. It is proved as in Step 1, by reducing to the other four. These are Step 2, one theorem for
each class, named `mod_15_11`, `mod_20_11`, `mod_45_31` and `mod_45_16`: if $2 \le n$ and $n \bmod M = r$,
then $n$ is solvable. Each is proved by writing $n = Mt + r$ with $t = \lfloor n/M \rfloor$ and giving the
triple $x, y, z$ of the table directly, without passing through the divisor-pair lemma.

## Notes
In fractions, with $5/n = 1/x + a/(nx)$: for $n = 15t + 11$, $\dfrac{4}{nx} = \dfrac{1}{nx} + \dfrac{3}{nx}$
and $3 \mid x$; for $n = 20t + 11$ and for $n = 45t + 31$, $\dfrac{a}{nx} = \dfrac{1 + x}{nx(t+1)}$; for
$n = 45t + 16$, $\dfrac{9}{nx} = \dfrac{1 + nx}{nx\,s}$.

The four classes hold for every $n \ge 2$ in them, also for $n$ that are even or divisible by 3 (for example
$n = 16$: $\tfrac5{16} = \tfrac15 + \tfrac1{720} + \tfrac19$); the hypothesis $\gcd(n, 6) = 1$ is used only in
Step 1. The four Lean theorems `mod_M_r` are results in the form the problem asks for.

The table was found by the search in `code/explore_identities.py` and `code/minimal_classes.py`;
`code/check_layer36.py` tries to break Step 1 and Step 2 by exact arithmetic (exploration, not part of the
proof). After this layer the classes of primes that remain are those with $n \equiv 1 \pmod{180}$.
