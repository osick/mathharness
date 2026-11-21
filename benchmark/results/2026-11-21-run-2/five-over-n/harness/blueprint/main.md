---
kind: theorem
title: Every n at least 2 is solvable
uses: [solvable, covered-classes, residual-mod-54625, residual-mod-11, residual-mod-29, residual-mod-43, residual-class]
---

Every integer $n \ge 2$ is solvable: there are positive integers $x, y, z$ with
$\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

This is the conjecture itself, and it is open. It is the goal as the mathematician set it: a result for part of
the integers is a step on the route to it and does not take its place.

## Plan
Let $n \ge 2$. If $n \not\equiv 1 \pmod{278460}$, then $n$ is solvable by [[covered-classes]]. Let
$n \equiv 1 \pmod{278460}$. If the residue of $n$ modulo $54625 = 19 \cdot 23 \cdot 125$ is not one of the $35$
numbers listed in [[residual-mod-54625]], then $n$ is solvable by [[residual-mod-54625]]. If the residue of
$n$ modulo $11$ is not one of $1, 3, 4, 5, 9, 10$, then $n$ is solvable by [[residual-mod-11]]; if its residue
modulo $29$ is not one of $1, 2, 5, 6, 8, 11, 15, 18, 21, 22$, by [[residual-mod-29]]; if its residue modulo
$43$ is not one of $1, 2, 5, 10, 13, 20, 22, 26, 28$, by [[residual-mod-43]]. Otherwise $n$ satisfies the four
conditions of [[residual-class]], which lists the same $35$ numbers and the same residues modulo $11$, $29$
and $43$, and is solvable by it. By [[solvable]], for $n \ge 1$ solvable means exactly that
$\frac5n = \frac1x + \frac1y + \frac1z$ has a solution in positive integers.

## Notes
The route splits the goal in four.

- [[covered-classes]] is the part that polynomial identities with modulus dividing $278460$ reach. It is
  proved, in Lean as well: beyond [[classes-mod-60]] it needs 33 identity classes, and it shows that $n$ is
  solvable unless $n \equiv 1$ modulo each of $4, 9, 5, 7, 13, 17$.
- [[residual-mod-54625]] goes into the class of $1$ modulo $278460$ with the primes $23$ and $19$ and with
  the residue modulo $125$. It rests on [[residual-mod-437]], which rests on [[residual-mod-23]]: nineteen
  identity classes with modulus dividing $278460 \cdot 23$ leave the residues $1, 4, 6$ modulo $23$; eighteen
  more with modulus dividing $278460 \cdot 437$ leave ten classes modulo $437$; twenty-four more with modulus
  dividing $278460 \cdot 437 \cdot 25$ leave $35$ classes modulo $54625$.
- [[residual-mod-11]], [[residual-mod-29]] and [[residual-mod-43]] each use one further prime $p$ by itself:
  the identities with modulus $p g$, $g$ dividing $278460$, leave $6$ of the $10$ non-zero residues modulo
  $11$, $10$ of $28$ modulo $29$ and $9$ of $42$ modulo $43$, whatever the residues of $n$ modulo $19$, $23$
  and $125$ are. Together they cut the open share by the factor $9/196$.
- [[residual-class]] is the crux and is open: it is the conjecture restricted to
  $35 \cdot 6 \cdot 10 \cdot 9 = 18900$ residue classes modulo
  $278460 \cdot 437 \cdot 25 \cdot 11 \cdot 29 \cdot 43 = 41729521333500$, a share of about
  $1.6 \cdot 10^{-4}$ of the classes over $1$ modulo $278460$ that are coprime to
  $19 \cdot 23 \cdot 11 \cdot 29 \cdot 43$. Its notes say what further moduli do (new primes multiply the
  number of open classes by about three each; powers of $5$ do much better; no class closes), and why: a
  class can only close if its subclass that is $1$ modulo every further prime lies in a family class, and
  such family classes are sporadic.

What is scored are the Lean theorems `mod_M_r`. Those of [[classes-mod-60]], [[covered-classes]] and
[[residual-mod-23]] together have $L = 6404580 = 278460 \cdot 23$ and contain every class modulo $L$ except
three: all but $3$ of the $1216512$ classes coprime to $L$ (`python3 code/score.py`). The theorems of
[[residual-mod-437]], [[residual-mod-54625]], [[residual-mod-11]], [[residual-mod-29]] and
[[residual-mod-43]] are in Lean but are deliberately not named `mod_M_r`, so that
$L$ does not grow before the mathematician has said whether the scoring copes with it. The explorations
recorded in the notes of [[residual-class]] make it unlikely that one of the three classes can be closed
without a larger $L$.
