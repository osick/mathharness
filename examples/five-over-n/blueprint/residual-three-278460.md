---
kind: theorem
title: Every n in the residue classes 1, 98281, 114661 modulo 278460 is solvable
uses: [solvable, cover-one-278460, residual-one-278460]
---
Every integer $n \ge 2$ with $n \bmod 278460 \in \{1,\ 98281,\ 114661\}$ is solvable ([[solvable]]).

## Proof
Let $n \ge 2$ with $n \bmod 278460 \in \{1, 98281, 114661\}$. If $n \bmod 278460 \ne 1$, then
$n \not\equiv 1 \pmod{278460}$ and $n$ is solvable by [[cover-one-278460]]. If $n \bmod 278460 = 1$, then
$n \equiv 1 \pmod{278460}$ and $n$ is solvable by [[residual-one-278460]].

## Notes
The proof is conditional on [[residual-one-278460]], which is the open problem itself. What is proved
unconditionally is [[cover-one-278460]]: the classes $98281$ and $114661$ are solvable, by an identity for
$n \equiv 1 \pmod{70}$, $n \equiv \pm 4 \pmod{17}$ in which $b$ grows linearly and $a$, $k$ quadratically with
$n$. This statement only passes the question on from three classes to one.

Earlier this statement was the open crux, and its notes said that no class of six kinds of linear identities
with modulus dividing $278460$ contains $98281$ or $114661$. That was true of the six kinds; the identity that
does contain them is a seventh kind, which the count of the kinds had overlooked (see the notes of
[[cover-one-278460]]).
