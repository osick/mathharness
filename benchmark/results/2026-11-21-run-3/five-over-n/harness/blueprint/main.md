---
kind: theorem
title: Every n at least 2 is solvable
---

Every integer $n \ge 2$ is solvable: there are positive integers $x, y, z$ with
$\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

This is the conjecture itself, and it is open. It is the goal as the mathematician set it: a result for part of
the integers is a step on the route to it and does not take its place.

## Proof
Let $n \ge 2$ be an integer. If $n \not\equiv 1 \pmod{278460}$, then $n$ is solvable by [[outside-residual]].
If $n \equiv 1 \pmod{278460}$, then $n$ is solvable by [[residual-class]]. In both cases $n$ is [[solvable]]
in the sense of the definition: there are positive integers $x, y, z$ with $5xyz = n(yz + xz + xy)$, and
dividing by $nxyz > 0$ gives $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

## Notes
The route. The goal is split into one theorem that can be proved completely and one conjecture:

- *Every $n$ outside the class 1 modulo 278460 is solvable* ([[outside-residual]]). It rests on the
  divisor-pair lemma ([[divisor-pair]]) and on six statements about residue classes: the classes 0, 2, 3, 4
  modulo 5 ([[classes-mod-5]]), the multiples of 2, 3, 7, 13, 17 ([[small-prime-multiples]]), and four
  layers inside $n \equiv 1 \pmod 5$, one for each of $36$, $7$, $13$, $17$ ([[layer-36]], [[layer-7]],
  [[layer-13]], [[layer-17]]). Each layer is a finite list of explicit identities - 4, 5, 11 and 15 of them -
  and each identity is one Lean theorem `mod_M_r`.
- *The class 1 modulo 278460* ([[residual-class]]). No identity valid on a residue class reaches all of it.
  What can be done about it is to split it modulo further primes and prove the subclasses that have
  identities. Two such splits are made. Modulo 23 the class falls into a part that is proved
  ([[layer-23]]: every residue modulo 23 except $1, 4, 6, 12$) and the statement [[residual-23]] for the
  four residues $1, 4, 6, 12$. Modulo 19 that statement falls into a part that is proved ([[layer-19]]:
  twelve of the nineteen residues modulo 19, and ten more pairs of residues modulo 23 and 19) and the
  conjecture [[residual-19]] for eighteen pairs of residues modulo 23 and 19. That conjecture is the crux,
  and it is the open conjecture itself on eighteen classes modulo
  $121687020 = 278460 \cdot 23 \cdot 19$: I do not expect to prove it, only to shrink it further in the
  same way (next: the modulus 25 in place of 5, then 43 and 29).

The share of the classes of primes proved after each step of the route (the classes coprime to the modulus):
modulo 5 alone $3/4$; with [[layer-36]] $47/48$; with [[layer-7]] $287/288$; with [[layer-13]] $3455/3456$;
with [[layer-17]] $55295/55296$; with [[layer-23]] $1216508/1216512$; with [[layer-19]]
$21897198/21897216$.
