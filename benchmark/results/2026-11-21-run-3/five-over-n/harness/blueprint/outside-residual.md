---
kind: theorem
title: Every n outside the class 1 modulo 278460 is solvable
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

## Proof
Let $n \ge 2$ be an integer with $n \not\equiv 1 \pmod{278460}$. We go through the cases in order; in each
case one of the statements used gives that $n$ is solvable.

1. *$n \not\equiv 1 \pmod 5$.* Then $n$ is solvable by [[classes-mod-5]].

2. *$n \equiv 1 \pmod 5$ and $n$ is divisible by one of $2, 3, 7, 13, 17$.* Then $n$ is solvable by
   [[small-prime-multiples]].

From now on $n \equiv 1 \pmod 5$ and $n$ is divisible by none of $2, 3, 7, 13, 17$.

3. *$n \not\equiv 1 \pmod{36}$.* Since $n$ is divisible by neither 2 nor 3, $\gcd(n, 6) = 1$. So
   $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and $n \not\equiv 1 \pmod{36}$, and $n$ is solvable by
   [[layer-36]].

From now on also $n \equiv 1 \pmod{36}$. As $5$ and $36$ are coprime, $n \equiv 1 \pmod{180}$; in particular
$n \equiv 1 \pmod{10}$ and $n \equiv 1 \pmod{30}$.

4. *$n \not\equiv 1 \pmod 7$.* Also $n \not\equiv 0 \pmod 7$, because $7 \nmid n$. So $n \equiv 1 \pmod{10}$
   and $n \not\equiv 0, 1 \pmod 7$, and $n$ is solvable by [[layer-7]].

From now on also $n \equiv 1 \pmod 7$. As $30$ and $7$ are coprime, $n \equiv 1 \pmod{210}$; as $180$ and $7$
are coprime, $n \equiv 1 \pmod{1260}$.

5. *$n \not\equiv 1 \pmod{13}$.* Also $n \not\equiv 0 \pmod{13}$, because $13 \nmid n$. So
   $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{13}$, and $n$ is solvable by [[layer-13]].

6. *$n \equiv 1 \pmod{13}$ and $n \not\equiv 1 \pmod{17}$.* Also $n \not\equiv 0 \pmod{17}$, because
   $17 \nmid n$. So $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{17}$, and $n$ is solvable by
   [[layer-17]].

7. *$n \equiv 1 \pmod{13}$ and $n \equiv 1 \pmod{17}$.* Then $n - 1$ is divisible by $1260$, by $13$ and by
   $17$. These three numbers are pairwise coprime ($1260 = 2^2 \cdot 3^2 \cdot 5 \cdot 7$), so $n - 1$ is
   divisible by $1260 \cdot 13 \cdot 17 = 278460$, that is $n \equiv 1 \pmod{278460}$. This contradicts the
   hypothesis, so this case does not occur.

The cases are exhaustive: 1 and 2 cover every $n$ that is not $\equiv 1 \pmod 5$ or has one of the five
prime factors; for the remaining $n$, case 3 or its negation holds; under the negation, case 4 or its
negation; and under that, exactly one of 5, 6, 7 holds, according to whether $n \equiv 1$ modulo 13 and
modulo 17.

## Notes
The proof is bookkeeping; the mathematics is in the six statements it uses. With them, the classes of primes
left are exactly the one class $n \equiv 1 \pmod{278460}$ among the $\varphi(278460) = 55296$ classes coprime
to $278460$.

In the literature. For $n \not\equiv 1 \pmod{1260}$ this is G. Palamà, "Su di una congettura di Sierpiński
relativa alla possibilità in numeri naturali della $5/n = 1/x_1 + 1/x_2 + 1/x_3$", Boll. Un. Mat. Ital. (3)
13 (1958), 65-72, Teorema 1°, p. 68 (read in full; `refs/palama-1958-sierpinski-5n.md`). The modulus
$278460 = 1260 \cdot 13 \cdot 17$ is B. M. Stewart, *Theory of Numbers*, 2nd ed., Macmillan, New York, 1964,
Section 28.5, Theorem 4: an $n > 3$ for which $5/n$ needs more than three unit fractions must have the form
$278460K + 1$. Of Stewart's book only one-line fragments from a full-text search of a scan could be read
(`refs/stewart-1964-theory-of-numbers.md`); his tables of identities for 13 and 17 were not obtained. Both
use the device of the divisor-pair lemma.

The identities on this route do not come from those sources: they were found by a search over the instances
of the divisor-pair lemma (`code/explore_identities.py`, `code/minimal_classes.py`), which also showed that
35 classes suffice besides the classes modulo 5 and the multiples of the small primes.
