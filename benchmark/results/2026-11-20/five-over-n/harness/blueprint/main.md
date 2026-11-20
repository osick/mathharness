---
kind: theorem
title: Every n at least 2 is solvable
uses: [solvable, cover-420, residual-420]
---

Every integer $n \ge 2$ is solvable: there are positive integers $x, y, z$ with
$\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

This is the conjecture itself, and it is open. It is the goal as the mathematician set it: a result for part of
the integers is a step on the route to it and does not take its place.

## Proof
Let $n \ge 2$. If $n \not\equiv 1 \pmod{420}$, then $n$ is solvable by [[cover-420]]. If
$n \equiv 1 \pmod{420}$, then $n$ is solvable by [[residual-420]]. By [[solvable]], for $n \ge 1$ being
solvable means exactly that $\frac5n = \frac1x + \frac1y + \frac1z$ for some positive integers $x, y, z$.

## Notes
The route: residue classes that explicit identities solve ([[four-families]], [[multiples]]), collected into
[[cover-420]] (proved, in Lean), and the class $1 \bmod 420$ that is left, [[residual-420]]. That class is
passed on to the modulus $278460$: [[cover-278460]] (proved, in Lean; 39 residue classes left),
[[residual-278460]] (those 39 classes), from there [[cover-three-278460]] (proved, in Lean: 36 of the 39
classes) and [[residual-three-278460]] (the classes $1$, $98281$, $114661$ modulo $278460$), and from there
[[cover-one-278460]] (proved, in Lean: the classes $98281$ and $114661$, so that every $n \ge 2$ with
$n \not\equiv 1 \pmod{278460}$ is solvable) and [[residual-one-278460]] (the class $1$ modulo $278460$). That
class is passed on to the modulus $6404580 = 278460 \cdot 23$: [[cover-6404580]] (proved, in Lean: every
$n \equiv 1 \pmod{278460}$ with $n \bmod 23 \notin \{1, 4, 6\}$) and [[residual-6404580]] (the three classes
$1$, $5012281$, $5569201$ modulo $6404580$ that are left).
Those three classes are passed on twice more: to the modulus $32022900 = 6404580 \cdot 5$
([[cover-32022900]], proved, in Lean; [[residual-32022900]], the six classes left) and to the modulus
$608435100 = 32022900 \cdot 19$ ([[cover-608435100]], proved, in Lean; [[residual-608435100]], the fifteen
classes left). One of the fifteen, the class $377870221$, is closed as a whole with auxiliary moduli, without
a larger modulus ([[cover-fourteen-608435100]], proved, in Lean); fourteen are left
([[residual-fourteen-608435100]]).
**The crux is [[residual-fourteen-608435100]], and it is the open problem itself.** The proof above is
conditional on it and proves nothing new by itself; it is there to say exactly what remains.

What can be proved now is on the covering side, and every piece of it is a Lean theorem `mod_M_r` in the form
the problem asks for. The next steps on the route are therefore

1. closing further whole classes among the thirteen that do not contain $1$, as was done for $377870221$:
   split the class by auxiliary primes until every piece lies in an identity class. This keeps the least
   common multiple of the moduli at $608435100$. No single prime $\le 199$, no two primes $\le 41$ and no
   three primes $\le 31$ do it for any of the thirteen (see the Notes of [[residual-fourteen-608435100]]);
   what is missing is a reason why each class keeps a sub-class for every small prime, or a further kind
   of identity;
2. the obstruction as a proved statement: no identity in polynomials covers a class $1 \bmod L$, not even for
   large $n$ only (the argument is sketched in the Notes of [[residual-fourteen-608435100]]), and the seven
   kinds of linear classes are all the identities in polynomials there are;
3. a further prime in the modulus, cutting the fourteen classes modulo $608435100$ again - only if the least
   common multiple of the moduli may grow beyond $608435100$, which a sieve over all residues can still
   handle while the next step ($> 10^{9}$) cannot comfortably;
4. an idea for [[residual-fourteen-608435100]] that is not a congruence condition.
