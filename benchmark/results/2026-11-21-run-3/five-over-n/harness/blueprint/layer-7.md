---
kind: proposition
title: The class 1 modulo 10, outside 0 and 1 modulo 7
lean: [FiveOverN.layer_7, FiveOverN.mod_35_16, FiveOverN.mod_35_31, FiveOverN.mod_70_11, FiveOverN.mod_35_26, FiveOverN.mod_35_6]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{10}$ and $n \not\equiv 0, 1 \pmod 7$ is [[solvable]].

## Proof
The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the five residue
classes

$$16 \bmod 35, \qquad 31 \bmod 35, \qquad 11 \bmod 70, \qquad 26 \bmod 35, \qquad 6 \bmod 35 .$$

Step 2 shows that every integer $n \ge 2$ in one of these five classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the five classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{10}$ and
$n \not\equiv 0, 1 \pmod 7$. Then $n \equiv 1 \pmod 5$, because $5 \mid 10$, and the residue of $n$ modulo 7
is one of $2, 3, 4, 5, 6$. Five cases, one for each residue. In each case we use that an integer divisible
by two coprime numbers is divisible by their product; the pairs are $5, 7$ (product 35) and $10, 7$
(product 70).

- *$n \equiv 2 \pmod 7$.* The number 16 satisfies $16 = 2 \cdot 7 + 2 \equiv 2 \pmod 7$ and
  $16 \equiv 1 \pmod 5$. So $n - 16$ is divisible by 7 and by 5, hence by 35: $n \equiv 16 \pmod{35}$.
- *$n \equiv 3 \pmod 7$.* The number 31 satisfies $31 = 4 \cdot 7 + 3 \equiv 3 \pmod 7$ and
  $31 \equiv 1 \pmod 5$. So $n - 31$ is divisible by 7 and by 5, hence by 35: $n \equiv 31 \pmod{35}$.
- *$n \equiv 4 \pmod 7$.* The number 11 satisfies $11 = 7 + 4 \equiv 4 \pmod 7$ and $11 \equiv 1 \pmod{10}$.
  So $n - 11$ is divisible by 7 and by 10, hence by 70: $n \equiv 11 \pmod{70}$.
- *$n \equiv 5 \pmod 7$.* The number 26 satisfies $26 = 3 \cdot 7 + 5 \equiv 5 \pmod 7$ and
  $26 \equiv 1 \pmod 5$. So $n - 26$ is divisible by 7 and by 5, hence by 35: $n \equiv 26 \pmod{35}$.
- *$n \equiv 6 \pmod 7$.* The number 6 satisfies $6 \equiv 6 \pmod 7$ and $6 \equiv 1 \pmod 5$. So $n - 6$
  is divisible by 7 and by 5, hence by 35: $n \equiv 6 \pmod{35}$.

**Step 2: each of the five classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one of
the five classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with an
integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]].

- *The class $16 \bmod 35$: $n = 35t + 16$.* Take $a = 14$ and $x = 7t + 6$; then $5x = 35t + 30 = n + 14$,
  and $x > 0$ because $t \ge 0$. Take $d_1 = n$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = n\,(1 + x) = n\,(7t + 7) = 7\,n\,(t + 1).$$
  The integer $n(t+1)$ is even: if $t$ is even, then $n = 35t + 16$ is even; if $t$ is odd, then $t + 1$
  is even. So $14 \mid 7n(t+1)$, with $s = n(t+1)/2$, a positive integer, and
  $$y = \frac{nx}{n}\, s = x s = (7t + 6)\,\frac{n(t+1)}{2}, \qquad z = \frac{nx}{nx}\, s = s = \frac{n(t+1)}{2}.$$
- *The class $31 \bmod 35$: $n = 35t + 31$.* Take $a = 4$ and $x = 7t + 7 = 7(t + 1)$; then
  $5x = 35t + 35 = n + 4$. Take $d_1 = 1$ and $d_2 = 7$. Both are positive divisors of $nx$: the first
  trivially, the second because $7 \mid x$. Their sum is $8 = 4 \cdot 2$, so $s = 2$, and
  $$y = 2nx = 14n(t + 1), \qquad z = \frac{nx}{7} \cdot 2 = 2n(t + 1).$$
- *The class $11 \bmod 70$: $n = 70t + 11$.* Take $a = 14$ and $x = 14t + 5$; then
  $5x = 70t + 25 = n + 14$, and $x > 0$. Take $d_1 = 1$ and $d_2 = nx$, positive divisors of $nx$. Now
  $$nx = (70t + 11)(14t + 5) = 980t^2 + 350t + 154t + 55 = 980t^2 + 504t + 55,$$
  so $d_1 + d_2 = 980t^2 + 504t + 56 = 14\,(70t^2 + 36t + 4)$. Hence $s = 70t^2 + 36t + 4$, and
  $$y = nx\,s, \qquad z = \frac{nx}{nx}\, s = s = 70t^2 + 36t + 4.$$
- *The class $26 \bmod 35$: $n = 35t + 26$.* Take $a = 9$ and $x = 7t + 7 = 7(t + 1)$; then
  $5x = 35t + 35 = n + 9$. Take $d_1 = t + 1$ and $d_2 = n$. Both are positive divisors of $nx$: $t + 1$ is
  positive because $t \ge 0$, and it divides $x = 7(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (35t + 26) = 36t + 27 = 9\,(4t + 3),$$
  so $s = 4t + 3$, and
  $$y = \frac{nx}{t + 1}\, s = 7n\,(4t + 3), \qquad z = \frac{nx}{n}\, s = x s = 7(t + 1)(4t + 3).$$
- *The class $6 \bmod 35$: $n = 35t + 6$.* Take $a = 14$ and $x = 7t + 4$; then $5x = 35t + 20 = n + 14$,
  and $x > 0$. Take $d_1 = x$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = x\,(1 + n) = x\,(35t + 7) = 7\,x\,(5t + 1).$$
  The integer $x(5t+1) = (7t+4)(5t+1)$ is even: if $t$ is even, then $7t + 4$ is even; if $t$ is odd, then
  $5t + 1$ is even. So $14 \mid 7x(5t+1)$, with $s = x(5t+1)/2$, a positive integer, and
  $$y = \frac{nx}{x}\, s = n s = n\,\frac{(7t+4)(5t+1)}{2}, \qquad z = \frac{nx}{nx}\, s = s = \frac{(7t+4)(5t+1)}{2}.$$

The five triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $16 \bmod 35$ | $7t+6$ | $(7t+6) \cdot n(t+1)/2$ | $n(t+1)/2$ |
| $31 \bmod 35$ | $7(t+1)$ | $14n(t+1)$ | $2n(t+1)$ |
| $11 \bmod 70$ | $14t+5$ | $n(14t+5)(70t^2+36t+4)$ | $70t^2+36t+4$ |
| $26 \bmod 35$ | $7(t+1)$ | $7n(4t+3)$ | $7(t+1)(4t+3)$ |
| $6 \bmod 35$ | $7t+4$ | $n \cdot (7t+4)(5t+1)/2$ | $(7t+4)(5t+1)/2$ |

**The Lean form.** There are six Lean theorems. `layer_7` is the statement itself: for a natural number
$n$ with $2 \le n$, $n \bmod 10 = 1$, $n \bmod 7 \ne 0$ and $n \bmod 7 \ne 1$, the number $n$ is solvable.
It is proved as in Step 1, by reducing to the other five. These are Step 2, one theorem for each class,
named `mod_35_16`, `mod_35_31`, `mod_70_11`, `mod_35_26` and `mod_35_6`: if $2 \le n$ and $n \bmod M = r$,
then $n$ is solvable. Each is proved by giving the triple $x, y, z$ of the table directly, without passing
through the divisor-pair lemma. For the classes $31 \bmod 35$, $11 \bmod 70$ and $26 \bmod 35$ the triple is
written in $t = \lfloor n/M \rfloor$. For the two classes with a division by 2 the Lean proof splits by the
parity of $t$, that is by the residue of $n$ modulo 70, and writes the triple in $u = \lfloor n/70 \rfloor$:

| class of $n$ | $t$ | $n$ | $x$ | $s$ |
|---|---|---|---|---|
| $16 \bmod 35$ | $2u$ | $70u+16$ | $14u+6$ | $(35u+8)(2u+1)$ |
| $16 \bmod 35$ | $2u+1$ | $70u+51$ | $14u+13$ | $(70u+51)(u+1)$ |
| $6 \bmod 35$ | $2u$ | $70u+6$ | $14u+4$ | $(7u+2)(10u+1)$ |
| $6 \bmod 35$ | $2u+1$ | $70u+41$ | $14u+11$ | $(14u+11)(5u+3)$ |

with $y = xs$, $z = s$ in the class $16 \bmod 35$ and $y = ns$, $z = s$ in the class $6 \bmod 35$.

## Notes
In fractions, with $5/n = 1/x + a/(nx)$: for $n = 35t + 16$, $\dfrac{14}{nx} = \dfrac{1 + x}{x\,s}$ because
$1 + x = 7(t+1)$ and $2s = n(t+1)$; for $n = 35t + 31$, $\dfrac{4}{nx} = \dfrac{1 + 7}{2nx}$ and $7 \mid x$;
for $n = 70t + 11$, $\dfrac{14}{nx} = \dfrac{1 + nx}{nx\,s}$; for $n = 35t + 26$,
$\dfrac{9}{nx} = \dfrac{(t+1) + n}{nx\,s}$; for $n = 35t + 6$, $\dfrac{14}{nx} = \dfrac{1 + n}{n\,s}$ because
$1 + n = 7(5t+1)$ and $2s = x(5t+1)$.

The five classes hold for every $n \ge 2$ in them; the four classes modulo 35 contain even $n$ as well (for
example $n = 6$: $\tfrac56 = \tfrac14 + \tfrac1{12} + \tfrac12$). The class for the residue 4 modulo 7 is a
class modulo 70, not modulo 35: this is where the hypothesis $n \equiv 1 \pmod{10}$ (rather than modulo 5)
is used. The same choice $a = 14$, $d_1 = 1$, $d_2 = nx$ fails for the even numbers $n \equiv 46 \pmod{70}$
with this residue, because then $x = (n + 14)/5$ is even and $1 + nx$ is odd. The five Lean theorems
`mod_M_r` are results in the form the problem asks for.

The table was found by the search in `code/minimal_classes.py`; `code/check_layer7.py` tries to break
Step 1 and Step 2 by exact arithmetic (exploration, not part of the proof). Together with the classes
modulo 5, the multiples of 2, 3 and 7, and the class 1 modulo 5 outside 1 modulo 36, this layer leaves the
classes of primes with $n \equiv 1 \pmod{1260}$: the range of Palamà's theorem of 1958 quoted in the notes
of the statement "Every n outside the class 1 modulo 278460 is solvable".
